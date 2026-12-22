# Profile maintenance

[← Profile](README.md)

## Measure public reach

Run `python3 scripts/measure_reach.py` with the existing authenticated GitHub CLI to update [the reach report](REACH.md) and a dated JSON snapshot in `data/reach/`. It collects public owned stars, followers and merged contributions, counting each upstream repository's stars once. Collection failure preserves previous files; incomplete searches stop rather than publishing partial totals. This manual tool does not refresh GitRanks or create commits, stars, issues or messages. Compare dated snapshots alongside actual user feedback; the metrics do not measure code quality or establish an official rank.

## Content map

- `README.md`: curated front page, seven featured projects, a generated open-source block and generated public activity.
- `INDIE_DEV.md`, `BA_PROFILE.md`, `PROFESSIONAL.md`, `PERSONAL.md`: four reading routes.
- `PROJECTS.md`: catalog of **every** public, non-archived repository. Add each new public repository the day it goes public; the daily check fails until you do.
- `TOOLBOX.md`: full technology list, generated from `data/toolbox.json`.
- `assets/`: repository-owned banners, original GIFs, activity card and project evidence.

## What updates itself, and what you must update

| Section | Who updates it | How you notice it is stale |
| :--- | :--- | :--- |
| Dispatch log (`ACTIVITY` markers) and `assets/activity.svg` | Daily workflow | Never; it rewrites itself |
| Open source & security (`OSS` markers) | Daily workflow, from GitHub search | Never; merges and new PRs appear by themselves |
| Now shipping, Side quest, Milestones (README) | You | `<!-- reviewed: YYYY-MM-DD -->` older than 45 days fails the daily run |
| `MILESTONES.md`, `PROJECTS.md` | You | Same marker rule; `PROJECTS.md` also fails on a missing public repository |

When you touch a dated section, update its `reviewed` marker to the day you checked it. Run `python3 scripts/check_freshness.py --catalog` locally to see what the daily run will say.

## Update activity

The daily GitHub Actions workflow is scheduled for 06:23 UTC. GitHub starts scheduled runs late under load; in practice the snapshot usually lands between 11:00 and 14:00 UTC. It can also be started with **Actions → Refresh profile activity → Run workflow**.

Locally, run `python3 scripts/update_activity.py` with an authenticated GitHub CLI, or provide `GH_TOKEN`. The script uses only public repositories, excludes forks and this profile, and retains the previous snapshot if collection fails. It updates the marked activity section, the open-source section and `assets/activity.svg`.

The open-source section comes from one search request: pull requests by this account to repositories it does not own. Merged code PRs are listed in a table, merged `github/advisory-database` corrections become analyst credits, and open PRs are grouped by repository. Closed-unmerged PRs and the practice repositories in `OSS_IGNORE` are left out. After the run, `check_freshness.py --catalog` reports stale editorial sections and uncatalogued repositories as a failed step, so GitHub sends a notification.

The release watchlist is the `WATCHLIST` constant in the script; the README footnote is generated from it. It shows the newest published release per repository, marked *(preview)* when GitHub flags it as a pre-release. The project catalog, featured selection, maturity labels and workbench are editorial; they are not silently inferred from commits.

## Projects and packages

`PROJECTS_AND_PACKAGES_NL.md` explains the two public Projects and three packages to Dutch-speaking visitors. Update its versions, test counts and issue counts when a package or board changes.

Working the boards:

1. Pick one Ready issue and move it to In progress only when work starts.
2. Work in the linked repository and reference the issue from the change.
3. Check the acceptance criteria, tests and documentation.
4. Add the evidence to the issue, close it and move it to Done.
5. Add an issue to the relevant Project for each new capability; new repository issues are not added automatically.
6. Keep the **Next three tasks** view to exactly three selected items.

Releasing a package: bump the version and documentation, let the tests pass, then publish a GitHub release. The workflows upload the package:

- NuGet: tag `contracts-vX.Y.Z`; the version must match the project file.
- npm: tag `vX.Y.Z`; the version must match `package.json`.
- Container: tag `package-vX.Y.Z`; publication follows the tests and the container smoke check.

Use version tags for reproducible installation; Docker `latest` moves with the next package release. Never re-tag a published version with different software. The earlier private Projects are kept separately and stay private.

## Rebuild artwork

Install Pillow in a virtual environment, then run `python3 scripts/build_visuals.py`. The generator uses Menlo on macOS or DejaVu Sans Mono on Linux. Banners are SVG; animations are small looping GIFs. All essential content also appears as text.

## Update the toolbox

Edit `data/toolbox.json`, never `TOOLBOX.md`, then run `python3 scripts/build_toolbox.py`. Each tool has a badge colour, an optional Simple Icons `logo`, an optional `repo` (a public repository the badge links to) and an optional `detect` regex. Tools without `detect` (Git, Figma, Jira, BRDs and similar) are editorial and not checked.

Run `python3 scripts/scan_toolbox.py` with an authenticated GitHub CLI every few months or after a new project. It sparse-clones every repository into a temporary cache (about a minute) and reports tools no repository uses any more, `repo` links that stopped matching, and npm or NuGet packages used in three or more repositories without an entry. `--fill` also sets `repo` for tools that have public evidence but no link. The wall includes well-known libraries (MediatR, Zod, Zustand and similar); the unlisted-package report is a prompt, not a to-do list. Brand icons removed from Simple Icons (Microsoft, Oracle, OpenAI) render without a logo, so leave `logo` empty for them.

## Asset provenance

- `banner.svg`, the four page banners, `harbor.gif`, `terminal.gif`, `pipeline.gif`, `radar.gif` and `coast.gif`: original geometric artwork generated by `scripts/build_visuals.py` for this profile.
- `activity.svg`: generated from public GitHub metadata.
- `clicktrack.png`: copied from `phlppgdfry/ClickTrack/assets/screenshots/clicktrack-live-today.png`.
- `mirrormate.png`: copied from `phlppgdfry/MirrorMate-App/assets/screenshot-appearance.png`.
- `docurelay-demo.gif`: copied from `phlppgdfry/docurelay-field/docs/assets/android-runtime-postfix-demo.gif`, a recorded Android emulator workflow.
- `virtual-universe-26.gif`: the animated completion badge GitHub generated for @phlppgdfry at Virtual Universe '26, unaltered.
- No externally hosted GIFs remain; every image except the Shipment Desk screenshot and the shields.io badges lives in this repository.

## Pinned repositories

Pins follow the featured selection: **github-security-intelligence**, **logistics-ai-automation-case-study**, **excel-hell**, **terminal-operating-system-sim**, **portops-ai**, **ClickTrack**. GitHub's pin selection is separate from this repository and has no API; change it under *Customize your pins* on the profile page when the featured list changes.

## Review before publishing

Check local links, Markdown tables, image alt text, GIF frame counts, SVG validity and the rendered page in light/dark themes and at narrow widths. Keep factual claims aligned with source project READMEs, especially release status and portfolio/scaffold distinctions.

## Exploration layout

`BUILD_NOTES.md` holds sourced design notes; `MILESTONES.md` holds dated evidence. Update these manually when their source projects change.

`data/showcase.json` is the curated list counted by the activity card. Its categories are `app`, `browser_demo` and `recorded_workflow`. Counts describe linked destinations, not live service health. Pick a new side quest when the old one is a month old; the previous pick moves to the one-line footnote.

Run `cd scripts && python3 build_preview_visuals.py` to rebuild the seven code-native SVG covers, four harbor district tiles, the three action buttons and two editorial GIFs. The harbor uses individually linked images because embedded SVG image links are not a reliable navigation mechanism in a GitHub README. No JavaScript or custom CSS is required.

New asset provenance: `docurelay.png` is an unaltered copy of `phlppgdfry/docurelay-field/docs/assets/android-runtime-postfix.png`. All `action-*.svg`, `cover-*.svg`, `district-*.svg`, `query-plot-twist.gif` and `release-checklist.gif` assets are original generated illustrations, not screenshots or recordings.

Run `python3 -m unittest discover -s tests -v` before publishing. `Profile preview checks` runs the same read-only validation on pull requests.

## Animated harbor and bonus jokes

Run `python3 scripts/build_fun_visuals.py` (Pillow) to rebuild `banner.gif`, `one-small-feature.gif` and `production-surprise.gif`. These are original code-drawn illustrations. The header keeps its text static while the crane, ship and water move. `banner.svg` remains available as a static alternative. The two additional jokes sit in the museum's bonus disclosure.
