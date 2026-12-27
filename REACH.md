# Public reach snapshot

[← Profile](README.md)

Collected: 2026-12-27T01:49:28+00:00. Source: public GitHub API data.

These are reach indicators, not a measure of code quality or an official GitRanks score. GitRanks has its own discovery, review and refresh rules; no tier is inferred here.

| Indicator | Current | Change since previous snapshot |
| --- | ---: | ---: |
| Public owned repository stars | 43 | +1 |
| Followers | 17 | +0 |
| Merged upstream PRs | 11 | +2 |
| Unique upstream repositories | 5 | +1 |
| Stars across unique upstream repositories | 6,150 | +1,243 |

Comparison: 2026-12-22T02:53:31+00:00.

## Most-starred owned repositories

| Repository | Stars |
| --- | ---: |
| [phlppgdfry/Logistics-Master](https://github.com/phlppgdfry/Logistics-Master) | 37 |
| [phlppgdfry/breakfast-delivery-platform](https://github.com/phlppgdfry/breakfast-delivery-platform) | 1 |
| [phlppgdfry/enterprise-ai-transformation](https://github.com/phlppgdfry/enterprise-ai-transformation) | 1 |
| [phlppgdfry/fabric-lottery-data-platform](https://github.com/phlppgdfry/fabric-lottery-data-platform) | 1 |
| [phlppgdfry/phlppgdfry](https://github.com/phlppgdfry/phlppgdfry) | 1 |

## Merged contributions

Each public upstream repository counts once in the star sum, even when several PRs merged.

| Repository | Merged PRs | Repository stars |
| --- | ---: | ---: |
| [elevenlabs/elevenlabs-js](https://github.com/elevenlabs/elevenlabs-js) | 1 | 457 |
| [github/advisory-database](https://github.com/github/advisory-database) | 6 | 2,611 |
| [python-poetry/poetry-core](https://github.com/python-poetry/poetry-core) | 1 | 483 |
| [rustsec/advisory-db](https://github.com/rustsec/advisory-db) | 1 | 1,236 |
| [supabase/storage](https://github.com/supabase/storage) | 2 | 1,363 |

## Collection scope

- Public repositories owned by this account, including forks and archived repositories; private repositories are excluded.
- Merged public pull requests authored by this account, excluding its own repositories and the Spoon-Knife practice repository. Closed unmerged PRs and open PRs do not count.
- Search must return every match. Incomplete responses and queries exceeding GitHub's 1,000-result limit stop collection before files are changed.
- Stars and followers can rise or fall. API requests are sequential observations, not a transaction at a single instant.
- Refresh manually with `python3 scripts/measure_reach.py`; authentication uses the existing GitHub CLI login. Collection uses GET requests only.
- Dated JSON snapshots live in `data/reach/`. Repeating a run on the same UTC day replaces that day's snapshot; comparison uses the latest earlier day.
