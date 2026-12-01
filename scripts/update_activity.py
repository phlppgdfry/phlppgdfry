"""Refresh public GitHub activity and a repository-owned SVG. No dependencies."""
from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'phlppgdfry'
START, END = '<!-- ACTIVITY:START -->', '<!-- ACTIVITY:END -->'
OSS_START, OSS_END = '<!-- OSS:START -->', '<!-- OSS:END -->'
WATCHLIST = {'ClickTrack': 'ClickTrack', 'excel-hell': 'Excel Hell', 'storage-doctor': 'Storage Doctor', 'pcf-yard-pulse': 'Yard Pulse',
             'portops-ai': 'PortOps', 'shipment-tracking-platform': 'Shipment Tracking', 'logistics-kpi-utils': 'Logistics KPI Utils'}
# Practice pull requests that say nothing about upstream work.
OSS_IGNORE = {'octocat/Spoon-Knife'}
ADVISORY_DB = 'github/advisory-database'
OSS_SEARCH = f'https://github.com/search?q=is%3Apr+author%3A{OWNER}+-user%3A{OWNER}&type=pullrequests&s=created&o=desc'

def api(path):
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not token:
        return json.loads(subprocess.check_output(['gh', 'api', path], text=True))
    req = Request('https://api.github.com/' + path, headers={
        'Authorization': 'Bearer ' + token,
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
        'User-Agent': 'phlppgdfry-profile-updater',
    })
    with urlopen(req, timeout=30) as response:
        return json.load(response)

def md(value):
    return re.sub(r'([\\`*_{}\[\]()<>|])', r'\\\1', str(value).replace('\n', ' '))

def replace_block(text, block, start=START, end=END):
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f'Expected exactly one {start} / {end} marker pair')
    before, rest = text.split(start)
    old, after = rest.split(end)
    return before + start + '\n' + block + '\n' + end + after

def collect_oss():
    """Pull requests opened outside this account, newest first. One search request."""
    result=api(f'search/issues?q=is:pr+author:{OWNER}+-user:{OWNER}&per_page=100&sort=created&order=desc')
    prs=[]
    for item in result.get('items', []):
        repo=item['repository_url'].split('/repos/',1)[1]
        if repo in OSS_IGNORE: continue
        merged=(item.get('pull_request') or {}).get('merged_at')
        state='merged' if merged else item['state']
        if state=='closed': continue  # closed without merge: not a contribution worth listing
        prs.append(dict(repo=repo, number=item['number'], title=item['title'], url=item['html_url'], state=state, merged_at=merged or ''))
    return prs

def render_oss(prs, date):
    merged=sorted([p for p in prs if p['state']=='merged'], key=lambda p:p['merged_at'], reverse=True)
    open_=[p for p in prs if p['state']=='open']
    code=[p for p in merged if p['repo']!=ADVISORY_DB]
    advisories=[p for p in merged if p['repo']==ADVISORY_DB]
    rows=[f'**{len(merged)} merged upstream** · **{len(open_)} in review** · [all pull requests]({OSS_SEARCH})', '']
    if code:
        rows += ['| Merged code | Change | Merged |', '| :--- | :--- | :--- |']
        rows += [f"| [{md(p['repo'])}#{p['number']}]({p['url']}) | {md(p['title'])} | {p['merged_at'][:10]} |" for p in code]
        rows.append('')
    if advisories:
        ids=[]
        for p in advisories:
            m=re.match(r'\[(GHSA(?:-[a-z0-9]{4}){3})\]\s*(.*)', p['title'])
            ids.append(f"[{m.group(1)}](https://github.com/advisories/{m.group(1)}) ({md(m.group(2).split(':')[0].split(' ')[0])})" if m else f"[{md(p['title'])}]({p['url']})")
        rows += [f"**Credited as analyst** on {len(advisories)} reviewed GitHub security advisor{'y' if len(advisories)==1 else 'ies'}: " + ' · '.join(ids), '']
    if open_:
        counts=Counter(p['repo'] for p in open_)
        link=lambda r,n:f"[{md(r)}{f' ({n})' if n>1 else ''}](https://github.com/{r}/pulls?q=is%3Apr+author%3A{OWNER})"
        rows.append('**In review:** ' + ' · '.join(link(r,n) for r,n in sorted(counts.items(), key=lambda x:(-x[1],x[0]))))
        rows.append('')
    rows.append(f'<sub>Snapshot: {date} UTC · Pull requests to repositories I do not own, from GitHub search. Closed-unmerged and practice PRs are left out; advisory credits come from merged Advisory Database corrections.</sub>')
    return '\n'.join(rows)

def collect():
    repos=[]
    for page in range(1, 101):
        batch=api(f'users/{OWNER}/repos?per_page=100&type=owner&page={page}')
        repos.extend(batch)
        if len(batch)<100: break
    else:
        raise ValueError('Unexpected repository pagination limit')
    repos=[r for r in repos if not r.get('private') and not r.get('fork') and r['name'].lower()!=OWNER]
    releases=[]
    # A fixed, explicit selection keeps the scheduled API budget modest. Newest published release per repository.
    for name in WATCHLIST:
        published=[r for r in api(f'repos/{OWNER}/{name}/releases?per_page=5') if not r['draft'] and r.get('published_at')]
        if published:
            releases.append(dict(project=WATCHLIST[name], **max(published,key=lambda r:r['published_at'])))
    return repos, sorted(releases,key=lambda r:r['published_at'],reverse=True)[:5]

def render(repos,releases,date,showcase=None):
    showcase = showcase or []
    offered = Counter(item["kind"] for item in showcase)
    active=[r for r in repos if not r['archived']]
    recent=sorted([r for r in active if r.get('pushed_at')],key=lambda r:r['pushed_at'],reverse=True)[:5]
    rows=['![Ways to explore the portfolio](assets/activity.svg)', '', '**Try the featured work:** ' + ' · '.join(f"[{md(item['name'])}]({item['url']})" for item in showcase), '', '**Recently pushed repositories**', '', '| Repository | Latest push (UTC) |', '| :--- | :--- |']
    rows += [f"| [{md(r['name'])}]({r['html_url']}) | {r['pushed_at'][:10]} |" for r in recent]
    rows += ['', '**Latest releases from the release watchlist**', '']
    rows += [f"- [{md(r['project'])} · {md(r['tag_name'])}]({r['html_url']}){' (preview)' if r.get('prerelease') else ''} — {r['published_at'][:10]}" for r in releases] or ['No releases published in the watched repositories yet.']
    watched=', '.join(list(WATCHLIST.values())[:-1])+' and '+list(WATCHLIST.values())[-1]
    rows += ['', f'<sub>Snapshot: {date} UTC · Public, owned, non-fork repositories; profile repository excluded. Release watchlist: {watched}. Preview marks a GitHub pre-release.</sub>']
    langs=f'{len(active)} non-archived repos / {len(repos)-len(active)} archived / {len(releases)} recent releases shown'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="194" viewBox="0 0 960 194" role="img" aria-label="Ways to explore the curated portfolio">
<rect width="960" height="194" rx="16" fill="#0b1119"/>
<text x="28" y="31" font-family="monospace" font-size="13" fill="#a2b2c4">EXPLORE THE WORK / {escape(date)} UTC</text>
<g font-family="Arial,sans-serif" font-size="38" font-weight="bold" fill="#c8f135">
<text x="28" y="87">{offered["app"]}</text><text x="338" y="87">{offered["browser_demo"]}</text><text x="648" y="87">{offered["recorded_workflow"]}</text></g>
<g font-family="Arial,sans-serif" font-size="16" fill="#edf4fa"><text x="28" y="117">Apps to install</text><text x="338" y="117">Browser demos to try</text><text x="648" y="117">Recorded walkthroughs</text></g>
<text x="28" y="160" font-family="monospace" font-size="13" fill="#55ddec">{escape(langs)}</text>
<text x="28" y="181" font-family="Arial,sans-serif" font-size="11" fill="#a2b2c4">Curated destinations, linked below. Counts describe this selection; they are not live uptime checks.</text></svg>'''
    return '\n'.join(rows),svg

def main():
    # Collect everything before writing: API failure preserves the last good snapshot.
    repos,releases=collect()
    prs=collect_oss()
    if not repos: raise ValueError('Empty repository response; keeping existing snapshot')
    showcase=json.loads((ROOT/'data/showcase.json').read_text())
    date=datetime.now(timezone.utc).strftime('%Y-%m-%d')
    block,svg=render(repos,releases,date,showcase)
    readme=ROOT/'README.md'
    updated=replace_block(readme.read_text(),block)
    updated=replace_block(updated,render_oss(prs,date),OSS_START,OSS_END)
    (ROOT/'assets/activity.svg').write_text(svg)
    readme.write_text(updated)

if __name__=='__main__': main()
