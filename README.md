<p align="center">
  <img src="assets/banner.gif" width="100%" alt="Philippe Godfroy — I turn operational chaos into software. Sometimes it becomes a product. Animated harbor with a moving crane, container ship and waves.">
</p>

<p align="center">
  <a href="https://philippegodfroy.com"><img src="https://img.shields.io/badge/WEBSITE-c8f135?style=for-the-badge&logo=safari&logoColor=0b1119" alt="Website"></a>
  <a href="https://linkedin.com/in/philippe-godfroy"><img src="https://img.shields.io/badge/LINKEDIN-163448?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://dev.to/phlppgdfry"><img src="https://img.shields.io/badge/DEV.TO-163448?style=for-the-badge&logo=devdotto&logoColor=white" alt="Writing on dev.to"></a>
  <a href="mailto:philippe.godfroy@hotmail.com"><img src="https://img.shields.io/badge/SAY_HELLO-163448?style=for-the-badge&logo=gmail&logoColor=55ddec" alt="Email Philippe"></a>
</p>

<p align="center">
<a href="https://github.com/phlppgdfry/ClickTrack/releases"><img src="assets/action-download.svg" width="258" alt="Download a Mac app — ClickTrack releases"></a>
<a href="https://phlppgdfry.github.io/terminal-operating-system-sim/?tour"><img src="assets/action-demo.svg" width="258" alt="Try a browser demo — terminal operations simulator"></a>
<a href="https://dev.to/phlppgdfry/the-vulnerable-releases-dependabot-never-warns-you-about-2leg"><img src="assets/action-read.svg" width="258" alt="Read the research — the advisory says you're safe, the code says otherwise"></a>
</p>

<p align="center"><b><a href="#now-shipping">Now shipping</a> · <a href="#open-source--security">Open source</a> · <a href="#featured-projects">Featured</a> · <a href="#project-arcade">Project arcade</a> · <a href="#the-toolbox">Toolbox</a> · <a href="#side-quest">Side quest</a> · <a href="#dispatch-log">Activity</a> · <a href="#off-duty">Off duty</a></b></p>

## Hi, I'm Philippe 👋

A self-taught builder from **Flanders, Belgium**. I like turning vague things into working things: a port operations desk, an offline mobile workflow, a tiny Mac utility, a data migration that refuses to lie, or a security advisory that finally matches the code.

**Half business brain, half terminal window.** I enjoy the space where software meets operations: understanding the problem, shaping the workflow, building a useful first version, and finding out what breaks.

```yaml
philippe:
  home_base: Flanders, Belgium
  building_since: "~2010"
  interests: [logistics, data, AI, native apps, business analysis, open-source security]
  default_mode: "understand → prototype → test → improve"
  side_quests: enabled
  scope_creep: investigating
```

## Start here

**Try something useful:** [PortPulse: analyse a visit CSV locally](https://phlppgdfry.github.io/portpulse/) · [logistics demos & source](https://github.com/phlppgdfry/Logistics-Master#try-a-project-in-your-browser) · [Storage Doctor: reproduce a storage regression](https://phlppgdfry.github.io/storage-doctor/) · [merged upstream work and evidence](https://github.com/phlppgdfry/oss-contribution-portfolio).

Found a confusing step or an incorrect result? A short report with what you tried, expected and observed helps me improve it. Use the relevant project's issue tracker; the source and contribution guides are linked from each project.

| If you're here for… | Take this route |
| :--- | :--- |
| 🛡 Open source, security research and upstream fixes | [Open source & security](#open-source--security) |
| 🍎 Apps, product decisions and indie development | [The indie workshop](INDIE_DEV.md) |
| 🧠 Requirements, processes and business cases | [Business analysis portfolio](BA_PROFILE.md) |
| 🛠 Engineering, experience and collaboration | [Professional profile](PROFESSIONAL.md) |
| 🌊 The human behind the repositories | [Off-duty Philippe](PERSONAL.md) |
| 🗂 Everything I've put on the public shelf | [Full project catalog](PROJECTS.md) |

## Now shipping

<!-- reviewed: 2026-12-30 · Now shipping -->

**30 December 2026 · [PortPulse](https://github.com/phlppgdfry/portpulse/pull/6): local CSV analysis and reports.** Import completed visits, filter UTC arrival dates/shifts, inspect waiting times and download CSV or a printable HTML report. Imported data stays in browser memory and is separate from the synthetic terminal scenarios. Desktop/mobile browser checks pass; independent human usability testing remains unperformed.

**29 December 2026 · [Craft CMS advisory correction #13188](https://github.com/github/advisory-database/pull/13188) merged.** The displayed affected range now includes 5.5.7 while preserving the structured reviewed range. Accepted GitHub work now totals **12 merged PRs across 5 external repositories**. [Verified inventory →](https://github.com/phlppgdfry/oss-contribution-portfolio)

**23 December 2026 · [RustSec #3813](https://github.com/rustsec/advisory-db/pull/3813) merged.** Two different Wasmtime advisories had acquired each other's CVE/GHSA aliases. The correction separates their identities so downstream consumers can distinguish the bugs and their release boundaries. This was the fifth external repository with accepted GitHub work.

**Review follow-up, 27 December:** [pytest #15523](https://github.com/pytest-dev/pytest/pull/15523) now handles an exception whose `__str__` raises without crashing the debugger. Two new subprocess regressions cover safe representation and multiline hints; all 37 hosted headchecks were green at the 30 December check. Maintainer re-review and merge remain pending.

**21 December 2026 · Advisory Range Check entered in Codegeist 2026.** A GitHub advisory stores its affected versions twice: the machine range Dependabot reads, and the text people read on the page. When they disagree, a release still missing the fix looks safe. [Advisory Range Check](https://github.com/phlppgdfry/advisory-range-check) is a Jira app with a Rovo agent that scans lockfiles or a repository, checks every pinned version live against OSV.dev, flags that drift and files one fix issue per vulnerable dependency. The same check runs in CI as a [GitHub Action](https://github.com/marketplace/actions/advisory-range-check). [Watch the 4-minute demo →](https://www.youtube.com/watch?v=wgMy5rrF9vc) · [Paper (DOI)](https://doi.org/10.5281/zenodo.24747190)

**20 December · [poetry-core#1006](https://github.com/python-poetry/poetry-core/pull/1006) merged.** Markers with the value on the left (`"linux" == sys_platform`) are valid, but Poetry rejected them. Found by the [pip/uv/Poetry differential suite](https://github.com/phlppgdfry/python-packaging-differential).

**Earlier this month**

- **7 Dec** · fifth GitHub Advisory Database correction merged (ammonia); credited as **analyst** on 5 reviewed advisories.
- **6 Dec** · [AEGIS](https://phlppgdfry.github.io/aegis-ai-security-lab-site/): a security scan lab that reports what each scanner really covered, including the run where Semgrep skipped 16 of 44 files.
- **3 Dec** · [supabase/storage#1758](https://github.com/supabase/storage/pull/1758) merged: savepoint names no longer flood `pg_stat_statements`.
- **1 Dec** · first three advisory corrections merged (Seroval, Snipe-IT, music-metadata), plus a [census](https://github.com/phlppgdfry/github-security-intelligence/blob/main/docs/research/stale-range-census.md) of the whole database: 59 records where the page calls a vulnerable release safe, confirmed in the code.
- **Nov** · [elevenlabs-js#484](https://github.com/elevenlabs/elevenlabs-js/pull/484) and [supabase/storage#1616](https://github.com/supabase/storage/pull/1616) merged; [Excel Hell v1.0.0](https://github.com/phlppgdfry/excel-hell/releases/tag/v1.0.0); [HarborVoice AI](https://github.com/phlppgdfry/harborvoice-ai).

[All merged contributions with their evidence →](https://github.com/phlppgdfry/oss-contribution-portfolio) · [Every dated milestone →](MILESTONES.md)

## Open source & security

**Small, proven fixes to software other people depend on.** Every pull request comes with a reproduction and tests. When the bug is in data instead of code, the correction comes with the registry artifact that proves it.

[![GitLab Contributor Stats](https://contributors.gitlab.com/users/phlppgdfry/banner.svg)](https://contributors.gitlab.com/users/phlppgdfry)

<!-- OSS:START -->
**12 merged upstream** · **46 in review** · [all pull requests](https://github.com/search?q=is%3Apr+author%3Aphlppgdfry+-user%3Aphlppgdfry&type=pullrequests&s=created&o=desc)

| Merged code | Change | Merged |
| :--- | :--- | :--- |
| [rustsec/advisory-db#3813](https://github.com/rustsec/advisory-db/pull/3813) | wasmtime: separate the aliases of RUSTSEC-2022-0096 and RUSTSEC-2022-0101 | 2026-12-23 |
| [python-poetry/poetry-core#1006](https://github.com/python-poetry/poetry-core/pull/1006) | Accept markers with the quoted value on the left of a comparison | 2026-12-20 |
| [supabase/storage#1758](https://github.com/supabase/storage/pull/1758) | fix: name savepoints with a per-transaction counter instead of a UUID | 2026-12-03 |
| [elevenlabs/elevenlabs-js#484](https://github.com/elevenlabs/elevenlabs-js/pull/484) | docs\(agents\): demonstrate offline application tool contract testing | 2026-11-18 |
| [supabase/storage#1616](https://github.com/supabase/storage/pull/1616) | fix\(file\): honor upload cancellation signals | 2026-11-16 |

**Credited as analyst** on 7 reviewed GitHub security advisories: [GHSA-x684-96hh-833x](https://github.com/advisories/GHSA-x684-96hh-833x) (craftcms/cms) · [GHSA-vwmf-pq79-vjvx](https://github.com/advisories/GHSA-vwmf-pq79-vjvx) (langflow) · [GHSA-m6mh-2hw2-555x](https://github.com/advisories/GHSA-m6mh-2hw2-555x) (ammonia) · [GHSA-jjpr-9cvf-cq55](https://github.com/advisories/GHSA-jjpr-9cvf-cq55) (music-metadata) · [GHSA-fc33-6w3q-538h](https://github.com/advisories/GHSA-fc33-6w3q-538h) (Snipe-IT) · [GHSA-p6vx-979v-rg4c](https://github.com/advisories/GHSA-p6vx-979v-rg4c) (Seroval) · [GHSA-53v6-4h7p-p4gj](https://github.com/advisories/GHSA-53v6-4h7p-p4gj) (music-metadata)

**In review:** [github/advisory-database (30)](https://github.com/github/advisory-database/pulls?q=is%3Apr+author%3Aphlppgdfry) · [pypa/advisory-database (6)](https://github.com/pypa/advisory-database/pulls?q=is%3Apr+author%3Aphlppgdfry) · [badger/home (2)](https://github.com/badger/home/pulls?q=is%3Apr+author%3Aphlppgdfry) · [elevenlabs/elevenlabs-python (2)](https://github.com/elevenlabs/elevenlabs-python/pulls?q=is%3Apr+author%3Aphlppgdfry) · [elevenlabs/elevenlabs-js](https://github.com/elevenlabs/elevenlabs-js/pulls?q=is%3Apr+author%3Aphlppgdfry) · [elevenlabs/showcase](https://github.com/elevenlabs/showcase/pulls?q=is%3Apr+author%3Aphlppgdfry) · [mahmoud/boltons](https://github.com/mahmoud/boltons/pulls?q=is%3Apr+author%3Aphlppgdfry) · [primer/react](https://github.com/primer/react/pulls?q=is%3Apr+author%3Aphlppgdfry) · [pytest-dev/pytest](https://github.com/pytest-dev/pytest/pulls?q=is%3Apr+author%3Aphlppgdfry) · [standard-webhooks/standard-webhooks](https://github.com/standard-webhooks/standard-webhooks/pulls?q=is%3Apr+author%3Aphlppgdfry)

<sub>Snapshot: 2027-01-01 UTC · Pull requests to repositories I do not own, from GitHub search. Closed-unmerged and practice PRs are left out; advisory credits come from merged Advisory Database corrections.</sub>
<!-- OSS:END -->

| My own open tooling | What it does |
| :--- | :--- |
| [github-security-intelligence](https://github.com/phlppgdfry/github-security-intelligence) | `ghsi`: finds, verifies and drafts evidence-backed corrections to the GitHub Advisory Database. Open to contributors, with [good first issues](https://github.com/phlppgdfry/github-security-intelligence/labels/good%20first%20issue). |
| [advisory-range-check](https://github.com/phlppgdfry/advisory-range-check) | Jira app + Rovo agent (Codegeist 2026) and a [GitHub Action](https://github.com/phlppgdfry/advisory-range-action): catch dependency versions an advisory page shows as safe while they are still vulnerable. |
| [python-packaging-differential](https://github.com/phlppgdfry/python-packaging-differential) | 15,455 version and marker inputs through `packaging`, uv and poetry-core, with every difference explained and sourced. It found the bug behind [poetry-core#1006](https://github.com/python-poetry/poetry-core/pull/1006). |
| [elevenlabs-webhook-conformance](https://github.com/phlppgdfry/elevenlabs-webhook-conformance) | The same 30 signed webhook inputs against the hand-written verifier of all eight official ElevenLabs SDKs. |
| [standard-webhooks-vectors](https://github.com/phlppgdfry/standard-webhooks-vectors) | Prototype: shared test vectors for every Standard Webhooks library. |
| [storage-doctor](https://github.com/phlppgdfry/storage-doctor) | Local REST, S3 and TUS diagnostics for Supabase Storage, with verified regression evidence and a GitHub Action. |

**Writing:** [The advisory says you're safe. The code says otherwise.](https://dev.to/phlppgdfry/the-vulnerable-releases-dependabot-never-warns-you-about-2leg) · [168 repositories, 899 Dependabot alerts, one sweep](https://dev.to/phlppgdfry/168-repositories-899-dependabot-alerts-one-sweep-382k)

## Featured projects

Seven projects, each with a different job to do. Open the stories behind the builds for a closer look.

### 🛡 Advisory corrections — github-security-intelligence

<a href="https://github.com/phlppgdfry/github-security-intelligence"><img src="assets/cover-security.svg" width="100%" alt="🛡 Advisory corrections — open-source security research · The advisory says safe. The code disagrees."></a>

A Python CLI that compares reviewed GitHub advisories with what npm, PyPI and the other registries actually published, flags contradictions, and builds an evidence pack for a human to check before anything is submitted.

**Open-source CLI · Python / GitHub API / registry forensics.** [Repository →](https://github.com/phlppgdfry/github-security-intelligence) · [Census →](https://github.com/phlppgdfry/github-security-intelligence/blob/main/docs/research/stale-range-census.md)

<details>
<summary><b>Behind the build: a lead is a question, not a finding</b></summary>

**Problem:** an advisory stores its affected versions twice: the machine range that Dependabot reads, and the range the advisory page displays. When they disagree, a person reading the page is told a vulnerable release is safe.

**Design choice:** the tool only generates leads. Each correction is checked against tags, fix commits and the published tarball before submission. Two of the first seven leads could only be confirmed by unpacking the npm package and diffing the vulnerable function.

**Next iteration:** crates.io, RubyGems and Packagist checks, which are open as starter issues for contributors.

</details>

### 📬 Where is my delivery? — AI & automation case

<a href="https://github.com/phlppgdfry/logistics-ai-automation-case-study"><img src="assets/cover-mailbox.svg" width="100%" alt="📬 Where is my delivery? — AI & automation case study · Copilot Studio / Power Automate"></a>

A logistics mailbox where half the emails ask what the transport system already knows. A Copilot Studio agent reads each email, a Power Automate flow checks the TMS and 18 policy rules, and the reply goes out in minutes, never to the wrong person.

**Portfolio case study · Copilot Studio / Power Automate / Dataverse / Azure AI Foundry.** [2-minute demo →](https://phlppgdfry.github.io/logistics-ai-automation-case-study/demo/?tour) · [Case →](https://github.com/phlppgdfry/logistics-ai-automation-case-study)

<details>
<summary><b>Behind the build: the model reads, the rules decide</b></summary>

**Problem:** the quick demo gives a model the mailbox, a TMS tool and a send button. On a 48-email evaluation set that design causes harm in 23 cases: data to strangers, stale answers, cheerful status lines to angry customers, reply loops.

**Design choice:** an agent without tools that only returns JSON; a flow with a read-only connector, sender authorisation per shipment and named rules; approved templates instead of generated text. Result: 48/48, zero harm, enforced in CI. The agent and flows are built in a Power Platform developer environment, and the reading step is measured on a real model in Azure AI Foundry and on the live agent, including 24 emails nobody tuned on.

**Next iteration:** connect a real shared mailbox. The browser demo uses a deterministic stand-in for the reading step; the company and figures are fictional.

[Read the business case: capacity is not cash](https://github.com/phlppgdfry/logistics-ai-automation-case-study/blob/main/docs/05-business-case/business-case.md)

</details>

### 🧭 PortOps AI

<a href="https://github.com/phlppgdfry/portops-ai"><img src="assets/cover-portops.svg" width="100%" alt="🧭 PortOps AI — Working local prototype · C# / .NET"></a>

Investigate RoRo readiness, conflicting evidence and booking exceptions. Prepare an action draft for human review.

**Working local prototype · C# / .NET.** [Explore the prototype →](https://github.com/phlppgdfry/portops-ai) · [Live overview →](https://phlppgdfry.github.io/portops-ai/)

<details>
<summary><b>Behind the build: an answer needs a source</b></summary>

**Problem:** an operational record can look complete while pickup readiness, loading readiness and the latest observations disagree.

**Design choice:** separate readiness rules, keep source IDs and timestamps visible, and make proposed actions reviewable. A confident sentence should never erase conflicting evidence.

**Next iteration:** real-model validation, production identity and integration. The current implementation uses synthetic scenarios and simulated delivery.

[Read the project decisions](https://github.com/phlppgdfry/portops-ai/blob/main/docs/architecture.md)

</details>

### 🔥 Excel Hell — ERP data migration

<a href="https://github.com/phlppgdfry/excel-hell"><img src="assets/cover-excelhell.svg" width="100%" alt="🔥 Excel Hell — ERP data migration case · Nine circles of dirty data. One honest verdict."></a>

A fictional Flemish wholesaler replaces an ERP from 1996. Its master data lives in twelve spreadsheets that disagree with each other. **DANTE** descends through nine circles of dirty data, repairs what it can prove, routes the rest to the person who owns the answer, and then refuses to sign off.

**Released case · Python / rules as data / reconciliation.** [Walk the descent →](https://phlppgdfry.github.io/excel-hell/) · [Repository →](https://github.com/phlppgdfry/excel-hell)

<details>
<summary><b>Behind the build: the totals only look right</b></summary>

**Problem:** a cleansing script that fixes everything it touches will happily "fix" a customer number that only finance can confirm.

**Design choice:** the rules live in a registry as data, each with an action, an owner and a written rationale. What a machine may not decide goes out as one decision sheet per owner and comes back filled in; an owner can answer a question but cannot overturn a rejection. The run ends with a reconciliation that fails on purpose while the totals still disagree.

**Guard rail:** detection is measured against a planted ground truth, and CI fails if the engine ever reads that file or imports the scorer.

[Open the audit report](https://phlppgdfry.github.io/excel-hell/audit-report.html)

</details>

### 📱 DocuRelay Field

<a href="https://github.com/phlppgdfry/docurelay-field"><img src="assets/cover-docurelay.svg" width="100%" alt="📱 DocuRelay Field — Working portfolio demo · .NET MAUI / SQLite"></a>

Capture evidence offline, keep it in a durable SQLite queue, then sync to an ASP.NET Core processing workflow.

**Working portfolio demo · .NET MAUI / SQLite.** [Project →](https://github.com/phlppgdfry/docurelay-field) · [Recorded walkthrough →](assets/docurelay-demo.gif)

<details>
<summary><b>View the real product screenshot</b></summary>

<img src="assets/docurelay.png" width="300" alt="📱 DocuRelay Field — screenshot from the project repository">

</details>

<details>
<summary><b>Behind the build: offline is a workflow, not an error message</b></summary>

**Problem:** a field worker must be able to retain evidence when connectivity disappears.

**Design choice:** durable SQLite state, an explicit upload queue and visible retry/processing status. Android runtime testing also exposed a query translation issue that needed a real fix.

**Next iteration:** physical-device checks and iOS validation. The recorded Android emulator flow is the evidence for the current milestone.

[Read the runtime evidence](https://github.com/phlppgdfry/docurelay-field/blob/main/docs/runtime-validation.md)

</details>

### 🖱 ClickTrack

<a href="https://github.com/phlppgdfry/ClickTrack"><img src="assets/cover-clicktrack.svg" width="100%" alt="🖱 ClickTrack — macOS app · Direct download"></a>

Local analytics for clicks, keystroke counts, scrolls and focus rhythm. Data stays on your Mac.

**macOS app · Direct download.** [Downloads →](https://github.com/phlppgdfry/ClickTrack/releases) · [Website →](https://clicktrackapp.com) · [Project →](https://github.com/phlppgdfry/ClickTrack)

<details>
<summary><b>View the real product screenshot</b></summary>

<img src="assets/clicktrack.png" width="720" alt="🖱 ClickTrack — screenshot from the project repository">

</details>

<details>
<summary><b>Behind the build: the release is its own product</b></summary>

**Problem:** source code and the version a user downloads can move at different speeds.

**Design choice:** make the public notarized v1.0.2 legacy Pro build distinguishable from the newer license-key workstream.

**Next iteration:** a fresh signed and notarized archive for the license-key flow before it replaces the public download. Packaging belongs on the roadmap alongside features.

[Read the release notes](https://github.com/phlppgdfry/ClickTrack/releases/tag/v1.0.2)

</details>

### 🪞 MirrorMate & friends — apps in the stores

<a href="INDIE_DEV.md"><img src="assets/cover-mirrormate.svg" width="100%" alt="🪞 MirrorMate & friends — apps in the stores · One Mac app, two iPhone apps, all shipped."></a>

Three small apps that made it through App Store review:

| App | Platform | What it does |
| :--- | :--- | :--- |
| [MirrorMate](https://apps.apple.com/us/app/mirrormate-menubar-mirror/id6752225278) | macOS | A floating camera mirror with keyboard shortcuts and appearance controls. [Showcase →](https://github.com/phlppgdfry/MirrorMate-App) |
| [ReflectBuddy](https://apps.apple.com/us/app/hand-mirror-hd-light-zoom/id6738931920) | iPhone & iPad | A pocket mirror with a ring-light border, zoom and freeze frame. Nothing is saved. |
| [RingSizer](https://apps.apple.com/us/app/ringsizer-ring-size-tool/id6798043494) | iPhone | Measure a ring or finger on a true-to-scale screen guide; measurements stay on the device. |

<details>
<summary><b>View the real MirrorMate screenshot</b></summary>

<img src="assets/mirrormate.png" width="720" alt="🪞 MirrorMate — screenshot from the project repository">

</details>

## Project arcade

Pick a lane. Over a hundred public repositories, from shipped apps to learning labs; these are the good places to start.

| Lane | Good places to start |
| :--- | :--- |
| 🛡 **Security & open source** | [github-security-intelligence](https://github.com/phlppgdfry/github-security-intelligence) · [Packaging differential](https://github.com/phlppgdfry/python-packaging-differential) · [Webhook conformance](https://github.com/phlppgdfry/elevenlabs-webhook-conformance) · [Storage Doctor](https://github.com/phlppgdfry/storage-doctor) · [Storage Engineering Lab](https://github.com/phlppgdfry/storage-engineering-lab) |
| 🚢 **Ports & logistics** | [Where is my delivery?](https://github.com/phlppgdfry/logistics-ai-automation-case-study) · [TOS simulator](https://github.com/phlppgdfry/terminal-operating-system-sim) · [PortOps AI](https://github.com/phlppgdfry/portops-ai) · [HarborVoice AI](https://github.com/phlppgdfry/harborvoice-ai) · [PortFlow](https://github.com/phlppgdfry/portflow-terminal-case-study) · [Vessel ETA tracker](https://github.com/phlppgdfry/vessel-eta-tracker) · [Logistics Master](https://github.com/phlppgdfry/Logistics-Master) |
| 📊 **Data & analytics** | [Excel Hell](https://github.com/phlppgdfry/excel-hell) · [FinRisk AI](https://github.com/phlppgdfry/finrisk-ai) · [Fabric data platform](https://github.com/phlppgdfry/fabric-lottery-data-platform) · [Harbor Pulse](https://github.com/phlppgdfry/harbor-pulse) · [Sensor data platform](https://github.com/phlppgdfry/environmental-sensor-data-platform) · [Sales & CRM data quality](https://github.com/phlppgdfry/sales-analytics-crm-data-quality-case) |
| 🏢 **Enterprise & .NET** | [Shipment tracking](https://github.com/phlppgdfry/shipment-tracking-platform) · [Business Central operations](https://github.com/phlppgdfry/business-central-agentic-operations) · [DocuRelay](https://github.com/phlppgdfry/docurelay-field) · [Workwear ERP lab](https://github.com/phlppgdfry/workwear-erp-lab) · [VoltYard](https://github.com/phlppgdfry/VoltYard) · [QuayReady](https://github.com/phlppgdfry/quayready) |
| 🍎 **Apps** | [ClickTrack](https://github.com/phlppgdfry/ClickTrack) · [MirrorMate](https://github.com/phlppgdfry/MirrorMate-App) · [ReflectBuddy](https://apps.apple.com/us/app/hand-mirror-hd-light-zoom/id6738931920) · [RingSizer](https://apps.apple.com/us/app/ringsizer-ring-size-tool/id6798043494) · [Health intake case study](https://github.com/phlppgdfry/health-intake-pipeline) |
| 🤖 **AI engineering** | [SkillDraft](https://github.com/phlppgdfry/skills-inference-product-case) · [AI evals & governance](https://github.com/phlppgdfry/enterprise-ai-evals-governance) · [Agentic workflow platform](https://github.com/phlppgdfry/agentic-workflow-platform) · [Azure RAG assistant](https://github.com/phlppgdfry/azure-ai-rag-knowledge-assistant) · [LocalMind](https://github.com/phlppgdfry/LocalMind) · [Stack rules](https://github.com/phlppgdfry/stack-rules) |
| 🧠 **Business analysis & transformation** | [Storm Night](https://github.com/phlppgdfry/storm-night-disruption-business-analysis) · [Shipment exceptions](https://github.com/phlppgdfry/shipment-exception-management-business-analysis) · [Short-sea booking](https://github.com/phlppgdfry/shortsea-booking-functional-analysis) · [ERP migration programme](https://github.com/phlppgdfry/manufacturing-erp-migration-programme) · [Business Central implementation](https://github.com/phlppgdfry/business-central-implementation-case) · [AI transformation](https://github.com/phlppgdfry/enterprise-ai-transformation) |
| 🎨 **Product design** | [Studio Noord](https://github.com/phlppgdfry/studio-noord-design-case-study): a Figma product design case across FigJam, Design, Slides and Make, with a [two-minute tour](https://phlppgdfry.github.io/studio-noord-design-case-study/?tour#playground) and a [Figma pitch](https://www.figma.com/slides/tZ9ynsDG41cgBAsAAk4Bjd) |

**[Browse the complete catalog, including labs and archived work →](PROJECTS.md)**

<details>
<summary><b>🗺 Prefer a map? Explore the harbor</b></summary>

Four districts, one slightly overcommitted builder. **Click a district to enter.**

<a href="INDIE_DEV.md"><img src="assets/district-apps.svg" width="100%" alt="App Dock — explore Mac and iPhone apps and indie development"></a>
<a href="PROJECTS.md#data-engineering--analytics"><img src="assets/district-data.svg" width="100%" alt="Data Warehouse — explore pipelines and analytics"></a>
<a href="PROJECTS.md#ai-agents--evaluation"><img src="assets/district-ai.svg" width="100%" alt="AI & Security Lab — explore agents, evaluations and open-source security"></a>
<a href="PROJECTS.md#ports-logistics--operations"><img src="assets/district-operations.svg" width="100%" alt="Operations Tower — explore ports and operational software"></a>

</details>

<details>
<summary><b>📦 Published packages & public delivery boards</b></summary>

One working demo, three reusable pieces. **Shipment Desk** connects a SQL-backed API, shared .NET evidence contracts and JavaScript KPI calculations, all public **0.2.0 previews**. [Try the demo](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/DEMO.md) · [Watch 22 seconds](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/assets/shipment-desk-walkthrough.mp4) · [Inspect the checks](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/VERIFICATION.md)

| Published package | Use it for |
| :--- | :--- |
| [Shipment Tracking API · Docker](https://github.com/users/phlppgdfry/packages/container/package/shipment-tracking-api) | Run the SQL-backed API with synthetic demo data ([docs](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/PACKAGE.md)) |
| [PortOps.Contracts · NuGet](https://github.com/users/phlppgdfry/packages/nuget/package/PortOps.Contracts) | Reuse evidence, bookings, vehicle observations and readiness read models in .NET ([docs](https://github.com/phlppgdfry/portops-ai/blob/main/src/PortOps.Contracts/README.md)) |
| [Logistics KPI Utils · npm](https://github.com/users/phlppgdfry/packages/npm/package/logistics-kpi-utils) | Calculate dwell time, signed delay and completed-arrival on-time rates ([docs](https://github.com/phlppgdfry/logistics-kpi-utils)) |

The work is planned in public on two boards: [Logistics Operations Roadmap](https://github.com/users/phlppgdfry/projects/6) and [Data Platform Delivery](https://github.com/users/phlppgdfry/projects/7). GitHub's npm and NuGet registries require authentication for installation; both releases also provide downloadable artifacts. Examples use synthetic data. [Uitleg in het Nederlands →](PROJECTS_AND_PACKAGES_NL.md)

<a href="https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/DEMO.md"><img src="https://raw.githubusercontent.com/phlppgdfry/shipment-tracking-platform/master/docs/assets/shipment-desk-desktop.png" width="900" alt="Actual Shipment Desk baseline: synthetic records, real API, SQL persistence, source evidence and package-powered KPIs"></a>

</details>

## The toolbox

<p>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/C%23_%2F_.NET-512BD4?style=flat-square&logo=dotnet&logoColor=white" alt="C# and .NET">
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Swift-FA7343?style=flat-square&logo=swift&logoColor=white" alt="Swift">
<img src="https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="SQL">
<img src="https://img.shields.io/badge/React-163448?style=flat-square&logo=react&logoColor=55ddec" alt="React">
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
<img src="https://img.shields.io/badge/Azure-163448?style=flat-square" alt="Azure">
<img src="https://img.shields.io/badge/CodeQL-163448?style=flat-square&logo=github&logoColor=white" alt="CodeQL">
</p>

| Work | Tools in context |
| :--- | :--- |
| Security research | GitHub Advisory Database, OSV ranges, registry tarballs, git ancestry and CodeQL in [github-security-intelligence](https://github.com/phlppgdfry/github-security-intelligence) |
| Native apps | SwiftUI, AVFoundation and StoreKit in [MirrorMate](https://github.com/phlppgdfry/MirrorMate-App) and two iPhone apps in the App Store |
| APIs & mobile workflows | ASP.NET Core, MAUI and SQLite in [DocuRelay](https://github.com/phlppgdfry/docurelay-field) |
| Data & migration | Python, rules as data and reconciliation in [Excel Hell](https://github.com/phlppgdfry/excel-hell); pandas, SQL and Plotly in [Sales Analytics](https://github.com/phlppgdfry/python-data-analytics-project) |
| Voice & agents | ElevenLabs agents, tool contracts and evaluation in [HarborVoice AI](https://github.com/phlppgdfry/harborvoice-ai); Copilot Studio and Power Automate in [Where is my delivery?](https://github.com/phlppgdfry/logistics-ai-automation-case-study) |
| Business analysis | Process maps, requirements, user stories and prioritisation in [the BA portfolio](BA_PROFILE.md) |

**[See the tools I use every day →](https://github.com/stars/phlppgdfry/lists/my-stack)** · The rest of my stars are sorted into [themed lists](https://github.com/phlppgdfry?tab=stars), from port tech to Swift.

<details>
<summary><b>More tools, frameworks and things I've experimented with</b></summary>

Web: Next.js, Tailwind CSS, Angular, Vue, Blazor, Node.js, FastAPI and ASP.NET Core with Entity Framework Core.

Mobile: SwiftUI, SwiftData, StoreKit 2, WidgetKit, .NET MAUI and Jetpack Compose.

Enterprise: Java with Jakarta EE on WildFly, Oracle and SQL Server, Azure Service Bus, Business Central (AL) and EDI.

Data: PostgreSQL, Supabase, DuckDB, pandas, scikit-learn, Jupyter, dbt, Streamlit, Power BI with DAX, Excel and Power Query.

AI: Claude, OpenAI, Ollama, Azure AI Foundry, ElevenLabs, the Vercel AI SDK, LangChain and Firecrawl.

Security: CodeQL, Dependabot, secret scanning, the GitHub Advisory Database and OSV.

Delivery: GitHub Actions, Docker, Azure Container Apps with Bicep, Vercel, Playwright, pytest, xUnit, k6, Grafana and OpenTelemetry.

Product: BPMN, Gherkin acceptance criteria, BRDs, MoSCoW, user stories, Figma, Jira, Confluence, Miro and Notion.

**[Open the full badge wall →](TOOLBOX.md)** · Linked badges open a public repository that uses the tool.

</details>

## How I build

**Understand the operation → define the smallest useful workflow → build it → exercise the awkward cases → improve it.**

I'm interested in the details that make a tool usable: what happens offline, where an answer came from, who approves an action, what a KPI actually means, and what a user should do when something fails.

<p align="center"><img src="assets/harbor.gif" width="100%" alt="Animated crane shipping ideas, data and apps"></p>
<p align="center"><sub>Shipping software: now with a literal shipping department.</sub></p>

**Things I learned the hard way**

- **An advisory range is a claim, not a fact.** The published package gets the final word, so unpack it.
- **An ORM expression still has to become valid SQL.** DocuRelay's enum `ToString()` translation needed to become a query parameter.
- **A feature in source is not a feature in the download.** ClickTrack's release status must follow the actual distributed artifact.
- **"Ready" needs a definition.** PortOps separates pickup readiness, loading readiness and conflicting observations.
- **Totals that match can still be wrong.** Excel Hell's reconciliation refuses to sign off until the owners have answered.

[Read the engineering notes and their evidence →](BUILD_NOTES.md)

<details>
<summary><b>🏛 Museum of questionable decisions</b></summary>

<details>
<summary><b>🐛 Exhibit 01 — "Surely SQLite speaks ToString."</b></summary>

It did not. A DocuRelay query translated an enum conversion into a SQLite function that did not exist. The fix passed the enum value as a parameter, followed by a fresh Android runtime check.

<img src="assets/query-plot-twist.gif" width="600" alt="Illustrated debugging loop: unsupported SQLite function becomes a query parameter">

**Souvenir:** inspect the generated query before questioning reality. [The documented bug and validation](https://github.com/phlppgdfry/docurelay-field/blob/main/docs/runtime-validation.md)

</details>

<details>
<summary><b>📦 Exhibit 02 — "It works in the source code."</b></summary>

A useful sentence for developers. Less useful to the person downloading a ZIP. ClickTrack's public release and newer license-key implementation need distinct status labels until the new archive is ready.

<img src="assets/release-checklist.gif" width="600" alt="Illustrated release sequence: build, sign, notarize, release">

**Souvenir:** the ZIP gets the final vote. [The release notes](https://github.com/phlppgdfry/ClickTrack/releases/tag/v1.0.2)

</details>

<details>
<summary><b>🧭 Exhibit 03 — "Let's just add one ready flag."</b></summary>

Pickup-ready and loading-ready are different questions. Add stale observations and conflicting records, and a single green badge starts doing a suspicious amount of work.

**Souvenir:** a small Boolean can conceal a large business process. [The PortOps readiness model](https://github.com/phlppgdfry/portops-ai)

</details>

<details>
<summary><b>🍿 Bonus exhibits — scope creep & the production gremlin</b></summary>

<img src="assets/one-small-feature.gif" width="600" alt="Developer joke: one tiny button grows into settings, sync, an API, a dashboard and a new repository">

<img src="assets/production-surprise.gif" width="600" alt="Fictional developer joke: local checks pass, then a bug appears in production and requests a sea view">

</details>

<sub>Playful captions around documented engineering issues and design trade-offs. Animations are original illustrations, not recordings or incident reports.</sub>

</details>

## Side quest

<!-- reviewed: 2026-12-01 · Side quest -->

<img src="assets/virtual-universe-26.gif" align="right" width="200" alt="Animated GitHub Virtual Universe '26 completion badge: a handheld console with the Octocat that reads 'Congratulations! @phlppgdfry — You finished Virtual Universe '26'">

**December 2026 · GitHub Virtual Universe '26 ✅**

I finished GitHub's [Virtual Universe '26](https://github.com/octodemo/virtual-universe-26), a set of hands-on cookbooks in three tracks: the modern GitHub experience (stacked pull requests, images on issues from the terminal, maintainer controls), agentic software development with GitHub Copilot, and the Universe keynote highlights.

The badge on the right is the one GitHub hands out at the finish line. It is animated, which is more than can be said for most certificates.

**Try this:** open the cookbooks in a Codespace and build your first Copilot automation.

<sub>Previous side quest: [Git Personality Profiler](https://github.com/phlppgdfry/git-personality-profiler) (September 2026), commit history with a cyberpunk identity crisis.</sub>

<br clear="right">

## Milestones

<!-- reviewed: 2026-12-21 · Milestones -->

- **21 December 2026:** Advisory Range Check submitted to Codegeist 2026 (Jira app, Rovo agent, GitHub Action). [Demo](https://www.youtube.com/watch?v=wgMy5rrF9vc)
- **20 December 2026:** first merged fix in the Python packaging ecosystem. [poetry-core#1006](https://github.com/python-poetry/poetry-core/pull/1006)
- **1–7 December 2026:** five GitHub Advisory Database corrections merged, credited as analyst on each. [Census](https://github.com/phlppgdfry/github-security-intelligence/blob/main/docs/research/stale-range-census.md)
- **18 November 2026:** first merged pull request to an ElevenLabs SDK. [elevenlabs-js#484](https://github.com/elevenlabs/elevenlabs-js/pull/484)
- **16 November 2026:** first merged upstream bug fix, in Supabase Storage. [supabase/storage#1616](https://github.com/supabase/storage/pull/1616)

Earlier: Excel Hell v1.0.0 (November), the terminal operations simulator (October), the AI mailbox design passing 48/48 in CI (October), three packages working together in Shipment Desk (October), ClickTrack v1.0.2 (June).

[Open the milestone log →](MILESTONES.md)

## Dispatch log

<!-- ACTIVITY:START -->
![Ways to explore the portfolio](assets/activity.svg)

**Try the featured work:** [ClickTrack](https://github.com/phlppgdfry/ClickTrack/releases) · [MirrorMate](https://apps.apple.com/us/app/mirrormate-menubar-mirror/id6752225278) · [ReflectBuddy](https://apps.apple.com/us/app/hand-mirror-hd-light-zoom/id6738931920) · [RingSizer](https://apps.apple.com/us/app/ringsizer-ring-size-tool/id6798043494) · [Terminal Operations Simulator](https://phlppgdfry.github.io/terminal-operating-system-sim/?tour) · [Excel Hell](https://phlppgdfry.github.io/excel-hell/) · [Where is my delivery?](https://phlppgdfry.github.io/logistics-ai-automation-case-study/demo/?tour) · [Storm Night war room](https://phlppgdfry.github.io/storm-night-disruption-business-analysis/war-room/?tour) · [HarborVoice workspace](https://phlppgdfry.github.io/harborvoice-ai/app.html) · [DocuRelay Android walkthrough](https://github.com/phlppgdfry/docurelay-field/blob/main/docs/assets/android-runtime-postfix-demo.gif) · [Shipment Desk in 22 seconds](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/assets/shipment-desk-walkthrough.mp4) · [Storage Doctor catching a regression](https://phlppgdfry.github.io/storage-doctor/)

**Recently pushed repositories**

| Repository | Latest push (UTC) |
| :--- | :--- |
| [real-estate-automation-workbench](https://github.com/phlppgdfry/real-estate-automation-workbench) | 2027-01-01 |
| [Logistics-Master](https://github.com/phlppgdfry/Logistics-Master) | 2026-12-30 |
| [portpulse](https://github.com/phlppgdfry/portpulse) | 2026-12-30 |
| [langgraph-multi-agent-system](https://github.com/phlppgdfry/langgraph-multi-agent-system) | 2026-12-30 |
| [oss-contribution-portfolio](https://github.com/phlppgdfry/oss-contribution-portfolio) | 2026-12-30 |

**Latest releases from the release watchlist**

- [Excel Hell · v1.0.0](https://github.com/phlppgdfry/excel-hell/releases/tag/v1.0.0) — 2026-11-05
- [Storage Doctor · v0.3.0](https://github.com/phlppgdfry/storage-doctor/releases/tag/v0.3.0) — 2026-10-31
- [Yard Pulse · v1.0.0](https://github.com/phlppgdfry/pcf-yard-pulse/releases/tag/v1.0.0) — 2026-10-12
- [Shipment Tracking · package-v0.2.0](https://github.com/phlppgdfry/shipment-tracking-platform/releases/tag/package-v0.2.0) (preview) — 2026-10-12
- [Logistics KPI Utils · v0.2.0](https://github.com/phlppgdfry/logistics-kpi-utils/releases/tag/v0.2.0) (preview) — 2026-10-12

<sub>Snapshot: 2027-01-01 UTC · Public, owned, non-fork repositories; profile repository excluded. Release watchlist: ClickTrack, Excel Hell, Storage Doctor, Yard Pulse, PortOps, Shipment Tracking and Logistics KPI Utils. Preview marks a GitHub pre-release.</sub>
<!-- ACTIVITY:END -->

<sub>Generated daily from public GitHub data. Repository activity reflects code pushes; releases link to their original notes.</sub>

## Off duty

**Golf, kitesurfing, chess, and a healthy respect for the wind forecast.** Based in Flanders, Belgium. Dutch (native), English (professional) and some French.

<details>
<summary><b>Bonus: the unofficial operating manual</b></summary>

```text
A small idea       → a note
An interesting bug → a late evening
A messy workflow   → a prototype
A wrong advisory   → a pull request
A windy day        → check the forecast
One more feature   → famous last words
```

[More about the person behind the code →](PERSONAL.md)

</details>

## Let's build something useful

Interested in **operational software, data products, native apps, open-source security or turning a business problem into a working prototype**? I'd enjoy comparing notes.

**[Website](https://philippegodfroy.com) · [LinkedIn](https://linkedin.com/in/philippe-godfroy) · [dev.to](https://dev.to/phlppgdfry) · [Email](mailto:philippe.godfroy@hotmail.com)**

<p align="center"><img src="assets/coast.gif" width="100%" alt="Animated waves and a kite"></p>
<p align="center"><sub>Built in Flanders, Belgium. Usually with a terminal open.</sub></p>
