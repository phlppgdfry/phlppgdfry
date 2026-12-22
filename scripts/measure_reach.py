"""Read public GitHub reach metrics; collect fully before replacing any snapshot.

Run manually with an authenticated gh CLI. This does not refresh GitRanks,
create activity or send messages. Uses only Python's standard library.
"""

from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[1]
OWNER = "phlppgdfry"
PRACTICE_REPOS = {"octocat/spoon-knife"}


def api(path):
    result = subprocess.run(
        ["gh", "api", "--method", "GET", path],
        capture_output=True, text=True, timeout=60, check=False,
    )
    if result.returncode:
        raise RuntimeError("GitHub API request failed; check gh authentication and connectivity")
    return json.loads(result.stdout)


def search_merged():
    query = f"is:pr is:merged is:public author:{OWNER} -user:{OWNER}"
    found = {}
    total = None
    for page in range(1, 11):
        response = api("search/issues?" + urlencode({
            "q": query, "per_page": 100, "page": page,
            "sort": "created", "order": "asc",
        }))
        if response["incomplete_results"] or response["total_count"] > 1000:
            raise ValueError("Incomplete search or more than 1,000 matches; snapshot preserved")
        if total is None:
            total = response["total_count"]
        elif total != response["total_count"]:
            raise ValueError("Search changed during collection; retry later")
        for item in response["items"]:
            found[item["id"]] = item
        if len(found) == total:
            return list(found.values())
        if len(response["items"]) < 100:
            break
    raise ValueError("Search pagination did not yield every match; snapshot preserved")


def collect():
    profile = api(f"users/{OWNER}")
    owned = {}
    for page in range(1, 101):
        batch = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        for repo in batch:
            if not repo["private"] and repo["owner"]["login"].lower() == OWNER:
                owned[repo["id"]] = repo
        if len(batch) < 100:
            break
    else:
        raise ValueError("Repository pagination limit reached; snapshot preserved")
    if not owned:
        raise ValueError("Unexpected empty repository list; snapshot preserved")

    counts = Counter()
    for pr in search_merged():
        match = re.fullmatch(
            r"https://api\.github\.com/repos/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)",
            pr["repository_url"],
        )
        if not match:
            raise ValueError("Unexpected repository URL in search response")
        name = match[1].lower()
        if name.split("/")[0] != OWNER and name not in PRACTICE_REPOS:
            counts[name] += 1

    upstream = []
    for name, count in sorted(counts.items()):
        repo = api(f"repos/{name}")
        if repo["private"] or repo["owner"]["login"].lower() == OWNER:
            raise ValueError("Search repository visibility or ownership changed; retry later")
        upstream.append({
            "repository": repo["full_name"], "stars": repo["stargazers_count"],
            "merged_prs": count,
        })

    projects = sorted([
        {"repository": r["full_name"], "stars": r["stargazers_count"],
         "fork": r["fork"], "archived": r["archived"]}
        for r in owned.values()
    ], key=lambda r: (-r["stars"], r["repository"].lower()))
    return {
        "schema_version": 1,
        "collected_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "account": OWNER,
        "followers": profile["followers"],
        "public_owned_repository_stars": sum(r["stars"] for r in projects),
        "public_owned_repositories": len(projects),
        "merged_upstream_prs": sum(r["merged_prs"] for r in upstream),
        "unique_upstream_repositories": len(upstream),
        "unique_upstream_repository_stars": sum(r["stars"] for r in upstream),
        "owned_repositories": projects,
        "upstream_repositories": upstream,
    }


def render(snapshot, previous=None):
    fields = [
        ("Public owned repository stars", "public_owned_repository_stars"),
        ("Followers", "followers"),
        ("Merged upstream PRs", "merged_upstream_prs"),
        ("Unique upstream repositories", "unique_upstream_repositories"),
        ("Stars across unique upstream repositories", "unique_upstream_repository_stars"),
    ]
    rows = [
        "# Public reach snapshot", "", "[← Profile](README.md)", "",
        f"Collected: {snapshot['collected_at']}. Source: public GitHub API data.", "",
        "These are reach indicators, not a measure of code quality or an official GitRanks score. "
        "GitRanks has its own discovery, review and refresh rules; no tier is inferred here.", "",
        "| Indicator | Current | Change since previous snapshot |", "| --- | ---: | ---: |",
    ]
    for label, key in fields:
        delta = f"{snapshot[key] - previous[key]:+,}" if previous else "—"
        rows.append(f"| {label} | {snapshot[key]:,} | {delta} |")
    rows += ["", f"Comparison: {previous['collected_at'] if previous else 'first snapshot; no comparison yet'}.", "",
             "## Most-starred owned repositories", "", "| Repository | Stars |", "| --- | ---: |"]
    for repo in snapshot["owned_repositories"][:5]:
        name = repo["repository"]
        rows.append(f"| [{name}](https://github.com/{name}) | {repo['stars']:,} |")
    rows += ["", "## Merged contributions", "", "Each public upstream repository counts once in the star sum, even when several PRs merged.", "",
             "| Repository | Merged PRs | Repository stars |", "| --- | ---: | ---: |"]
    for repo in snapshot["upstream_repositories"]:
        name = repo["repository"]
        rows.append(f"| [{name}](https://github.com/{name}) | {repo['merged_prs']} | {repo['stars']:,} |")
    if not snapshot["upstream_repositories"]:
        rows.append("| No matching merged contributions | 0 | 0 |")
    rows += ["", "## Collection scope", "",
             "- Public repositories owned by this account, including forks and archived repositories; private repositories are excluded.",
             "- Merged public pull requests authored by this account, excluding its own repositories and the Spoon-Knife practice repository. Closed unmerged PRs and open PRs do not count.",
             "- Search must return every match. Incomplete responses and queries exceeding GitHub's 1,000-result limit stop collection before files are changed.",
             "- Stars and followers can rise or fall. API requests are sequential observations, not a transaction at a single instant.",
             "- Refresh manually with `python3 scripts/measure_reach.py`; authentication uses the existing GitHub CLI login. Collection uses GET requests only.",
             "- Dated JSON snapshots live in `data/reach/`. Repeating a run on the same UTC day replaces that day's snapshot; comparison uses the latest earlier day.", ""]
    return "\n".join(rows)


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(text)
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    snapshot = collect()
    day = snapshot["collected_at"][:10]
    history = ROOT / "data" / "reach"
    previous_paths = sorted(p for p in history.glob("????-??-??.json") if p.stem < day)
    previous = json.loads(previous_paths[-1].read_text()) if previous_paths else None
    report = render(snapshot, previous)
    serialized = json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n"
    atomic_write(history / f"{day}.json", serialized)
    atomic_write(ROOT / "REACH.md", report)
    print(f"Updated REACH.md and data/reach/{day}.json from public GitHub data")


if __name__ == "__main__":
    main()
