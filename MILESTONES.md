# Milestones from the public build log

[← Profile](README.md) · [Engineering notes](BUILD_NOTES.md)

These are dated releases, commits and documented validation events. Dates describe the linked public evidence, not an assumed project start or first-ever achievement.

<!-- reviewed: 2026-12-30 · Milestone log -->

## 7 June 2026 — A public Mac download

**ClickTrack v1.0.2** was published as the notarized legacy Pro build. The release distinguishes it from the newer license-key implementation.

[Release and downloadable artifact](https://github.com/phlppgdfry/ClickTrack/releases/tag/v1.0.2)

## 28 July 2026 — Android runtime evidence

DocuRelay's Android emulator workflow was documented: APK installation, launch, API access and queue interaction.

[Documentation commit](https://github.com/phlppgdfry/docurelay-field/commit/5b7d5e1c9477864c03f202b2b63aed2efa4012cb)

## 29 July 2026 — Fix, rebuild, verify

A fresh DocuRelay runtime check documented the post-fix SQLite query and a document reaching **Completed** through the API, outbox and worker.

[Runtime validation](https://github.com/phlppgdfry/docurelay-field/blob/main/docs/runtime-validation.md) · [Existing recorded walkthrough](assets/docurelay-demo.gif)

## 8 September 2026 — Reviewable operational actions

PortOps added procedure retrieval and durable human-reviewed action proposals. The prototype keeps operational evidence, draft preparation and approval distinct.

[Implementation commit](https://github.com/phlppgdfry/portops-ai/commit/e622656fdd6baf717e5a5c986f9c73382e2f8058)

## 12 October 2026 — Three packages and two public boards

PortOps.Contracts (NuGet), Logistics KPI Utils (npm) and the Shipment Tracking API (container) were published as previews, each with documentation, automated checks and a release. Two public Projects track the work from issue to release.

[NuGet release](https://github.com/phlppgdfry/portops-ai/releases/tag/contracts-v0.1.0) · [npm release](https://github.com/phlppgdfry/logistics-kpi-utils/releases/tag/v0.1.0) · [Container release](https://github.com/phlppgdfry/shipment-tracking-platform/releases/tag/package-v0.1.0) · [Logistics Operations Roadmap](https://github.com/users/phlppgdfry/projects/6)

## 12 October 2026 — Packages working together in Shipment Desk

Version 0.2.0 of all three packages powers one connected demo: create a synthetic shipment, record arrival evidence and a hold, upload a document, release the hold and read the KPIs, through the real API and SQL Server. Customer scope is enforced across queries, caches, documents and replays.

[Demo and recording](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/DEMO.md) · [Verification and limitations](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/VERIFICATION.md) · [Repeatable CI run](https://github.com/phlppgdfry/shipment-tracking-platform/actions/runs/38315102599)

## 12 October 2026 — Yard Pulse v1.0.0

The first stable release of a Power Apps code component that draws a whole yard as one live heatmap, shipped as a Dataverse solution with tests and a live demo.

[Release](https://github.com/phlppgdfry/pcf-yard-pulse/releases/tag/v1.0.0) · [Live demo](https://phlppgdfry.github.io/pcf-yard-pulse/)

## 12 October 2026 — Storm Night, a business analysis you can run

A disruption case for a fictional RoRo operator, backed by a simulation of 200 storm nights and 16 executable allocation rules. CI checks that the numbers in the documents match the model.

[Case](https://github.com/phlppgdfry/storm-night-disruption-business-analysis) · [War room tour](https://phlppgdfry.github.io/storm-night-disruption-business-analysis/war-room/?tour)

## 13 October 2026 — An AI mailbox design tested in CI

The logistics AI and automation case compares a naive agent with a guarded design on a 48-email evaluation set. The guarded design (the model reads, the rules decide) passes all 48 with zero harmful replies, and CI enforces it.

[Case](https://github.com/phlppgdfry/logistics-ai-automation-case-study) · [2-minute demo](https://phlppgdfry.github.io/logistics-ai-automation-case-study/demo/?tour)

## 22 October 2026 — A terminal-event contract you can run

PortFlow gained an executable gate → yard → hold → departure scenario, runnable with one Python command. Fourteen new acceptance tests cover ordering, holds and replay; all 52 PortFlow tests and CI checks pass.

[Event contract](https://github.com/phlppgdfry/portflow-terminal-case-study/blob/main/integrations/terminal-event-contract.md) · [CI run](https://github.com/phlppgdfry/portflow-terminal-case-study/actions/runs/39774929932)

## 27 October 2026 — A container terminal in the browser

The terminal operations simulator was rebuilt around a deterministic engine: vessels, yard, gate and the UN/EDIFACT messages each move produces, with a strategy comparison over the same 72 hours.

[Open the simulator](https://phlppgdfry.github.io/terminal-operating-system-sim/?tour) · [Repository](https://github.com/phlppgdfry/terminal-operating-system-sim)

## 31 October 2026 — Storage Doctor v0.3.0

A local-first CLI for Supabase REST, S3 and TUS: ten bounded checks, baseline comparison and a verifiable reproduction bundle.

[Release](https://github.com/phlppgdfry/storage-doctor/releases/tag/v0.3.0) · [Showcase](https://phlppgdfry.github.io/storage-doctor/)

## 5 November 2026 — Excel Hell v1.0.0

A legacy master-data cleansing pipeline for an ERP migration: rules as data, decision sheets per owner, measured detection and a reconciliation that refuses to sign off.

[Release](https://github.com/phlppgdfry/excel-hell/releases/tag/v1.0.0) · [Walk the descent](https://phlppgdfry.github.io/excel-hell/)

## 16 November 2026 — First merged upstream bug fix

Supabase Storage now honours upload cancellation signals. The bug was reproduced and pinned down in a separate lab before the pull request.

[supabase/storage#1616](https://github.com/supabase/storage/pull/1616) · [Storage Engineering Lab](https://github.com/phlppgdfry/storage-engineering-lab)

## 18 November 2026 — First merged ElevenLabs SDK pull request

Documentation and tests showing how to contract-test agent tools offline, merged by an ElevenLabs maintainer.

[elevenlabs-js#484](https://github.com/elevenlabs/elevenlabs-js/pull/484)

## 1 December 2026 — Three advisory corrections merged

GitHub merged three corrections to the *Affected versions* of reviewed advisories (Seroval, Snipe-IT, music-metadata) and credits me as analyst on each. The same day, a census of the whole database found 60 more stale displayed ranges confirmed by the code; the four criticals are submitted.

[GHSA-p6vx-979v-rg4c](https://github.com/advisories/GHSA-p6vx-979v-rg4c) · [GHSA-fc33-6w3q-538h](https://github.com/advisories/GHSA-fc33-6w3q-538h) · [GHSA-53v6-4h7p-p4gj](https://github.com/advisories/GHSA-53v6-4h7p-p4gj) · [Census](https://github.com/phlppgdfry/github-security-intelligence/blob/main/docs/research/stale-range-census.md)

## 3 December 2026 — Second merged Supabase Storage fix

Savepoint names now use a per-transaction counter instead of a UUID, so PostgreSQL 15 and 16 no longer collect a new statement-statistics entry per transaction.

[supabase/storage#1758](https://github.com/supabase/storage/pull/1758)

## 7 December 2026 — Five advisory corrections merged

The fourth and fifth corrections (music-metadata ID3v2, ammonia) were merged, bringing the analyst credits on reviewed GitHub advisories to five.

[GHSA-jjpr-9cvf-cq55](https://github.com/advisories/GHSA-jjpr-9cvf-cq55) · [GHSA-m6mh-2hw2-555x](https://github.com/advisories/GHSA-m6mh-2hw2-555x)

## 20 December 2026 — First merged fix in Python packaging

poetry-core now accepts valid markers with the quoted value on the left of a comparison. The bug was found by a differential test of `packaging`, uv and poetry-core.

[python-poetry/poetry-core#1006](https://github.com/python-poetry/poetry-core/pull/1006) · [python-packaging-differential](https://github.com/phlppgdfry/python-packaging-differential)

## 21 December 2026 — Codegeist 2026 submission

Advisory Range Check, a Jira app with a Rovo agent and a companion GitHub Action, was submitted to Atlassian Codegeist 2026 with a public demo video. No result yet; winners are announced on 15 February 2027.

[Repository](https://github.com/phlppgdfry/advisory-range-check) · [Demo video](https://www.youtube.com/watch?v=wgMy5rrF9vc) · [GitHub Action](https://github.com/phlppgdfry/advisory-range-action)

## 23 December 2026 — Five external GitHub repositories with accepted work

RustSec merged the correction separating aliases belonging to two different Wasmtime advisories. Together with ElevenLabs JS, Supabase Storage, GitHub Advisory Database and Poetry Core, this brings the verified inventory to eleven merged PRs in five external GitHub repositories.

[rustsec/advisory-db#3813](https://github.com/rustsec/advisory-db/pull/3813) · [Verified inventory](https://github.com/phlppgdfry/oss-contribution-portfolio/blob/main/contributions.json)

## 29 December 2026 — Twelfth accepted upstream PR

GitHub Advisory Database merged the Craft CMS displayed-range correction, preserving the structured reviewed range. The accepted inventory reaches twelve GitHub PRs in the same five repositories; this does not add another unique repository to the contribution star sum.

[github/advisory-database#13188](https://github.com/github/advisory-database/pull/13188)

## 30 December 2026 — Local visit-data workflow shipped

PortPulse now imports completed-visit CSVs locally, filters UTC arrival dates/shifts, calculates waiting-time summaries and exports CSV plus a printable HTML report. Imported data stays separate from the synthetic terminal scenarios. Both the standalone source and Logistics-Master snapshot passed 14 unit and 14 desktop/mobile browser checks. Real human usability sessions remain unperformed.

[PortPulse #6](https://github.com/phlppgdfry/portpulse/pull/6) · [Logistics-Master #38](https://github.com/phlppgdfry/Logistics-Master/pull/38) · [Verification](https://github.com/phlppgdfry/portpulse/blob/master/docs/VERIFICATION-2026-12-29.md)

## What belongs here next?

A merged code fix in a second ecosystem, a real-mailbox run of the AI case, a published app update, or the Fabric stage of the data platform — once there is a release, test report or other evidence to link.
