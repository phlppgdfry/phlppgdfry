import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
from datetime import date
from scripts import build_toolbox, check_freshness as freshness, update_activity as activity

ROOT = Path(__file__).resolve().parents[1]

class ActivityTests(unittest.TestCase):
    def test_preserves_editorial_content(self):
        source='intro\n'+activity.START+'\nold\n'+activity.END+'\noutro'
        result=activity.replace_block(source,'new')
        self.assertEqual(result,'intro\n'+activity.START+'\nnew\n'+activity.END+'\noutro')
        for bad in ['no markers',source+activity.START,source+activity.END]:
            with self.assertRaises(ValueError): activity.replace_block(bad,'new')

    def test_public_filter_and_release_scope(self):
        repos=[dict(name=n,private=private,fork=fork,archived=False) for n,private,fork in [('project',False,False),('secret',True,False),('fork',False,True),('phlppgdfry',False,False)]]
        release=dict(draft=False,prerelease=False,published_at='2026-09-01',tag_name='v1',html_url='https://github.com/example')
        def fake(path):
            if path.startswith('users/'):return repos
            if '/ClickTrack/' in path:return [release,dict(release,draft=True,published_at='2026-09-03'),dict(release,prerelease=True,published_at='2026-09-02',tag_name='v2')]
            return []
        with patch.object(activity,'api',side_effect=fake):
            found,releases=activity.collect()
        self.assertEqual([r['name'] for r in found],['project'])
        self.assertEqual([(r['project'],r['tag_name']) for r in releases],[('ClickTrack','v2')])
        block,_=activity.render([],releases,'2026-09-09')
        self.assertIn('v2](https://github.com/example) (preview)',block)

    def test_curated_counts_and_empty_release_state(self):
        showcase=json.loads((ROOT/'data/showcase.json').read_text())
        block,svg=activity.render([],[],'2026-09-09',showcase)
        ET.fromstring(svg)
        for kind in ['app','browser_demo','recorded_workflow']:
            self.assertIn(f'>{sum(x["kind"]==kind for x in showcase)}</text>',svg)
        self.assertIn('Browser demos',svg)
        self.assertIn('No releases published',block)
        for item in showcase:self.assertIn(item['url'],block)
        self.assertEqual(len({x['url'] for x in showcase}),len(showcase))
        self.assertTrue(all(x['url'].startswith('https://') for x in showcase))

    def test_metadata_is_escaped(self):
        release={'project':'test|name','tag_name':'[click]','html_url':'https://github.com/example','published_at':'2026-09-09'}
        block,_=activity.render([], [release], '2026-09-09')
        self.assertIn('test\\|name',block)
        self.assertIn('\\[click\\]',block)

class OssTests(unittest.TestCase):
    def search(self):
        item=lambda repo,n,title,state,merged=None:{'repository_url':'https://api.github.com/repos/'+repo,'number':n,'title':title,'html_url':f'https://github.com/{repo}/pull/{n}','state':state,'pull_request':{'merged_at':merged}}
        return {'items':[
            item('supabase/storage',1,'fix(file): honor upload cancellation signals','closed','2026-11-16T10:00:00Z'),
            item('github/advisory-database',2,'[GHSA-p6vx-979v-rg4c] Seroval: fromJSON() issue','closed','2026-12-01T10:00:00Z'),
            item('github/advisory-database',3,'[GHSA-x5fp-wj9c-mxmx] qs: range','open'),
            item('python-poetry/poetry-core',4,'Accept markers','open'),
            item('someone/else',5,'Rejected idea','closed'),
            item('octocat/Spoon-Knife',6,'practice','open')]}

    def test_collect_and_render(self):
        with patch.object(activity,'api',return_value=self.search()):
            prs=activity.collect_oss()
        self.assertEqual(sorted(p['number'] for p in prs),[1,2,3,4])
        block=activity.render_oss(prs,'2026-12-01')
        self.assertIn('**2 merged upstream** · **2 in review**',block)
        self.assertIn('[supabase/storage#1](https://github.com/supabase/storage/pull/1)',block)
        self.assertIn('[GHSA-p6vx-979v-rg4c](https://github.com/advisories/GHSA-p6vx-979v-rg4c) (Seroval)',block)
        self.assertIn('on 1 reviewed GitHub security advisory:',block)
        self.assertNotIn('Rejected idea',block)
        self.assertNotIn('Spoon-Knife',block)
        self.assertNotIn('Merged code |',activity.render_oss([p for p in prs if p['repo']!='supabase/storage'],'2026-12-01'))

    def test_both_marker_pairs_present(self):
        text=(ROOT/'README.md').read_text()
        for start,end in [(activity.START,activity.END),(activity.OSS_START,activity.OSS_END)]:
            self.assertEqual((text.count(start),text.count(end)),(1,1))
        result=activity.replace_block('a\n'+activity.OSS_START+'\nold\n'+activity.OSS_END,'new',activity.OSS_START,activity.OSS_END)
        self.assertIn('\nnew\n',result)

class FreshnessTests(unittest.TestCase):
    def test_stale_markers(self):
        files={'README.md':'<!-- reviewed: 2026-12-01 · Now shipping -->\n<!-- reviewed: 2026-09-01 · Side quest -->'}
        problems=freshness.stale(files,date(2026,12,10))
        self.assertEqual(len(problems),1)
        self.assertIn('Side quest',problems[0])
        self.assertEqual(freshness.stale(files,date(2026,9,2)),[])

    def test_uncatalogued(self):
        repos=[dict(name=n,private=p,fork=f,archived=a) for n,p,f,a in [('listed',False,False,False),('new-one',False,False,False),('secret',True,False,False),('fork',False,True,False),('old',False,False,True),('phlppgdfry',False,False,False)]]
        self.assertEqual(freshness.uncatalogued(repos,'[listed](https://github.com/phlppgdfry/listed)'),['new-one'])

    def test_dated_sections_carry_markers(self):
        readme=(ROOT/'README.md').read_text()
        labels=[label for _,label in freshness.markers(readme)]
        self.assertEqual(labels,['Now shipping','Side quest','Milestones'])
        for name in ['PROJECTS.md','MILESTONES.md']:
            self.assertEqual(len(list(freshness.markers((ROOT/name).read_text()))),1,name)

class ContentTests(unittest.TestCase):
    def test_local_links_images_and_svg(self):
        for path in ROOT.glob('*.md'):
            text=path.read_text()
            links=re.findall(r'\]\(([^)]+)\)',text)+re.findall(r'(?:href|src)="([^"]+)"',text)
            for link in links:
                if not link.startswith(('https://','http://','mailto:','#')):
                    self.assertTrue((ROOT/link.split('#')[0]).exists(),f'{path.name}: {link}')
            for image in re.findall(r'<img\b[^>]*>',text):self.assertIn('alt=',image)
            self.assertNotIn('giphy.com',text,path.name)
            self.assertIsNone(re.search(r'Knokke|Bruges|Brugge',text),path.name)
            self.assertEqual(text.count('<details>'),text.count('</details>'),path.name)
        for svg in (ROOT/'assets').glob('*.svg'):ET.parse(svg)

    def test_covers_and_harbor_destinations(self):
        text=(ROOT/'README.md').read_text()
        self.assertNotIn('<td width="50%"',text)
        self.assertEqual(len(re.findall(r'src="assets/cover-',text)),7)
        for cover in re.findall(r'src="(assets/cover-[^"]+)"',text):self.assertTrue((ROOT/cover).exists(),cover)
        self.assertEqual(len(re.findall(r'<a href="[^"]+"><img src="assets/district-',text)),4)

class ToolboxTests(unittest.TestCase):
    def test_toolbox_matches_registry(self):
        registry=json.loads((ROOT/'data/toolbox.json').read_text())
        self.assertEqual((ROOT/'TOOLBOX.md').read_text(),build_toolbox.render(registry),'run python3 scripts/build_toolbox.py')
        tools=[t for s in registry['sections'] for t in s['tools']]
        self.assertTrue(all(s['tools'] for s in registry['sections']))
        self.assertEqual(len({t['name'].lower() for t in tools}),len(tools))
        for tool in tools:
            self.assertRegex(tool['color'],r'^[0-9A-Fa-f]{6}$',tool['name'])
            if 'repo' in tool:self.assertRegex(tool['repo'],r'^[\w.-]+$',tool['name'])
            if 'detect' in tool:re.compile(tool['detect'])

if __name__=='__main__':unittest.main()
