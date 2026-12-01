# Notes from the build

[← Profile](README.md) · [Milestones](MILESTONES.md) · [Professional](PROFESSIONAL.md)

Six engineering lessons, linked to the work that prompted them. The “next time” notes below are design takeaways from that evidence.

## 01 — Offline is a workflow

**Project:** [DocuRelay Field](https://github.com/phlppgdfry/docurelay-field)

A field worker should be able to capture a document, see that it is queued, and retry its upload when connectivity returns. This makes persistence and status part of the user experience.

The project uses SQLite for durable local state and a visible upload queue. The local API, outbox and worker give the document a traceable path to completion.

**The awkward case:** an enum `ToString()` expression was translated into a SQLite function that did not exist. Passing the enum value as a query parameter addressed the translation problem. A new Android capture then demonstrated the corrected workflow.

**Next time:** inspect the generated query and exercise the actual runtime path early. A successful build alone cannot establish that a mobile database query works.

[Runtime validation and correction](https://github.com/phlppgdfry/docurelay-field/blob/main/docs/runtime-validation.md) · [Offline sync design](https://github.com/phlppgdfry/docurelay-field/blob/main/docs/offline-sync.md)

## 02 — The archive is part of the product

**Project:** [ClickTrack](https://github.com/phlppgdfry/ClickTrack)

Code, packaging and distribution are separate milestones. The public v1.0.2 download is a notarized legacy Pro build. The newer license-key implementation needs its own signed and notarized archive before it replaces that download.

**The trade-off:** keep a known downloadable artifact available while describing the newer workstream precisely. That means release notes, download links and feature claims must describe the same build.

**Next time:** treat the release artifact and its installation path as acceptance criteria. “Implemented” and “available in the current download” deserve different checkboxes.

[Public release notes](https://github.com/phlppgdfry/ClickTrack/releases/tag/v1.0.2) · [Distribution notes](https://github.com/phlppgdfry/ClickTrack/blob/main/docs/DISTRIBUTION.md)

## 03 — Readiness needs a definition

**Project:** [PortOps AI](https://github.com/phlppgdfry/portops-ai)

A vehicle can be discharged without being ready for pickup. Loading readiness is another decision again. Observations can be stale or contradictory, and a model should not smooth those differences into a reassuring sentence.

**The design choice:** explicit domain rules, separate readiness decisions, source IDs, timestamps and scoped tools. Drafting an action is separate from approving it, and the current delivery adapter is simulated.

**Next time:** define evidence and approval boundaries before adding more conversational features. Test conflicting and missing records, not only the happy path.

[Architecture decisions](https://github.com/phlppgdfry/portops-ai/blob/main/docs/architecture.md) · [Current implementation](https://github.com/phlppgdfry/portops-ai)

## 04 — Let the data story be inspectable

**Project:** [Fabric Data Platform](https://github.com/phlppgdfry/fabric-lottery-data-platform)

A data platform is easier to understand when its raw inputs, transformations and business outputs are distinct. This learning build uses synthetic lottery-style events and a Bronze/Silver/Gold architecture.

**The design choice:** publish the architecture and staged build plan, and label honestly what runs today. The Bronze → Silver → Gold pipeline now runs locally on DuckDB with injected faults (0%, 1% and 5%), rejects with reasons, tests and CI. Fabric pipelines, PySpark notebooks, Power BI and dbt are still the plan, not the build.

**Next time:** show the data contract, quality checks and lineage alongside the diagram as the implementation develops.

[Architecture, synthetic data and current scope](https://github.com/phlppgdfry/fabric-lottery-data-platform)

## 05 — An advisory range is a claim, not a fact

**Project:** [github-security-intelligence](https://github.com/phlppgdfry/github-security-intelligence)

A reviewed GitHub advisory stores its affected versions twice: the machine range that Dependabot reads, and the *Affected versions* string the advisory page shows. When the displayed range stops too early, a person reading the page is told a vulnerable release is safe.

**The design choice:** the tool only produces leads. Each one is checked against git tags, the fix commit and the published package before a correction is submitted. Two early leads could only be confirmed by unpacking the npm tarball and diffing the vulnerable function. Three corrections were merged on 1 December 2026, with analyst credit.

**Next time:** correct a wrong field instead of removing it. The package maintainer asked for exactly that on the first round, and every later correction follows it.

[The census: 9,228 entries → 60 confirmed by the code](https://github.com/phlppgdfry/github-security-intelligence/blob/main/docs/research/stale-range-census.md)

## 06 — Totals that match can still be wrong

**Project:** [Excel Hell](https://github.com/phlppgdfry/excel-hell)

In a data migration, a cleansing script that repairs everything it touches will also "repair" values only the business can confirm.

**The design choice:** every rule is data with an action, an owner and a rationale. What a machine may not decide goes to the owner as a decision sheet, and the final reconciliation fails on purpose while the totals still disagree. CI fails if the engine reads the planted ground truth it is measured against.

**Next time:** agree on the owners before writing the first rule. The rules are easy; the routing is the work.

[Walk the descent](https://phlppgdfry.github.io/excel-hell/) · [Audit report](https://phlppgdfry.github.io/excel-hell/audit-report.html)

---

[Back to the museum](README.md#how-i-build) · [Browse all projects](PROJECTS.md)

## Connected packages and a real operational desk

Shipment Desk consumes the released PortOps.Contracts and Logistics KPI Utils 0.2.0 packages. Source observations and actual/forecast times remain distinct; the dashboard shows denominators and excludes unknown/conflicting data instead of presenting false certainty. The API enforces customer scope across queries, caches, documents and replays.

A complete status cycle uncovered an existing EF history-insert problem: manually assigned history GUIDs needed explicit non-generated key semantics. The fix is verified in HTTP and real SQL tests, including upgrade of older ownership records.

[Working scenario and recording](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/DEMO.md) · [Checks and limitations](https://github.com/phlppgdfry/shipment-tracking-platform/blob/master/docs/VERIFICATION.md) · [Successful repeatable CI](https://github.com/phlppgdfry/shipment-tracking-platform/actions/runs/38315102599)
