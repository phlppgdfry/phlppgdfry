"""Fail loudly when hand-written profile sections go stale or the catalog misses a public repository.

Editorial sections carry a marker such as <!-- reviewed: 2026-12-01 -->. The daily workflow runs this
after refreshing activity, so a stale "latest" section turns into a failed run (and an e-mail) instead
of quietly ageing on the profile.

    python3 scripts/check_freshness.py              # markers only
    python3 scripts/check_freshness.py --catalog    # also compare PROJECTS.md with public repositories
"""
from datetime import date
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MARKER = re.compile(r'<!--\s*reviewed:\s*(\d{4}-\d{2}-\d{2})\s*(?:·\s*([^>]*?))?\s*-->')
MAX_AGE_DAYS = 45


def markers(text):
    """Yield (date, label) for every review marker in a Markdown text."""
    for m in MARKER.finditer(text):
        yield date.fromisoformat(m.group(1)), (m.group(2) or '').strip()


def stale(files, today, max_age=MAX_AGE_DAYS):
    """Return human-readable problems for markers older than max_age days."""
    problems = []
    for name, text in files.items():
        for reviewed, label in markers(text):
            age = (today - reviewed).days
            if age > max_age:
                problems.append(f'{name}: "{label or "section"}" last reviewed {reviewed} ({age} days ago)')
    return problems


def uncatalogued(repos, catalog, owner='phlppgdfry'):
    """Public, owned, non-fork, non-archived repositories that PROJECTS.md does not link."""
    linked = set(re.findall(rf'github\.com/{owner}/([A-Za-z0-9._-]+?)(?=[/)#"?\s]|$)', catalog))
    return sorted(r['name'] for r in repos
                  if not r.get('private') and not r.get('fork') and not r.get('archived')
                  and r['name'].lower() != owner and r['name'] not in linked)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--catalog', action='store_true', help='also check PROJECTS.md against the GitHub API')
    parser.add_argument('--max-age', type=int, default=MAX_AGE_DAYS)
    args = parser.parse_args(argv)
    files = {p.name: p.read_text() for p in sorted(ROOT.glob('*.md'))}
    problems = stale(files, date.today(), args.max_age)
    if args.catalog:
        from update_activity import api, OWNER
        repos = []
        for page in range(1, 11):
            batch = api(f'users/{OWNER}/repos?per_page=100&type=owner&page={page}')
            repos += batch
            if len(batch) < 100:
                break
        missing = uncatalogued(repos, files['PROJECTS.md'], OWNER)
        if missing:
            problems.append('PROJECTS.md does not list: ' + ', '.join(missing))
    for problem in problems:
        print('::warning::' + problem)
    print(f'{len(problems)} freshness problem(s).' if problems else 'Profile content is fresh.')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).parent))
    sys.exit(main())
