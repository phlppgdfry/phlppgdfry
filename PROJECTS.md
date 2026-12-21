# Project catalog

[← Profile](README.md) · [Apps](INDIE_DEV.md) · [Business analysis](BA_PROFILE.md) · [Professional](PROFESSIONAL.md)

<!-- reviewed: 2026-12-21 · Project catalog -->

**Every public repository I own, 122 in total, reviewed on 21 December 2026.** Each repository is the source of truth for its implementation, limitations and licensing. A daily check fails when a new public repository is missing here.

Apps, prototypes, case studies, experiments and learning labs sit together. Companies in case studies are fictional unless a README says otherwise, and figures are illustrative. **Scope** says how far a project got: an *experiment* or *learning build* is practice, a *case study* is analysis with working parts, a *release* has a tagged version.

Jump to: [Security & open source](#security--open-source) · [Product design & Figma](#product-design--figma) · [Ports, logistics & operations](#ports-logistics--operations) · [Data engineering & analytics](#data-engineering--analytics) · [Enterprise, ERP & .NET](#enterprise-erp--net) · [Automation platforms & low-code](#automation-platforms--low-code) · [Native apps](#native-apps) · [AI, agents & evaluation](#ai-agents--evaluation) · [Developer tools & learning](#developer-tools--learning) · [Business analysis & transformation](#business-analysis--transformation) · [Archived work](#archived-work)

## Security & open source

Upstream fixes, advisory corrections and the tools that find them. Merged and open pull requests are listed live on the [profile](README.md#open-source--security).

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [github-security-intelligence](https://github.com/phlppgdfry/github-security-intelligence) | Open-source CLI | `ghsi`: finds, verifies and drafts evidence-backed corrections to the GitHub Advisory Database; a census of stale displayed ranges; starter issues for contributors. |
| [python-packaging-differential](https://github.com/phlppgdfry/python-packaging-differential) | Differential test suite | 15,455 version and marker inputs through `packaging`, uv and poetry-core, with every difference explained; one bug found and fixed upstream. |
| [elevenlabs-webhook-conformance](https://github.com/phlppgdfry/elevenlabs-webhook-conformance) | Conformance suite | The same 30 signed webhook inputs against the hand-written verifier of all eight official ElevenLabs SDKs. Unofficial. |
| [standard-webhooks-vectors](https://github.com/phlppgdfry/standard-webhooks-vectors) | Prototype | Shared test vectors for every Standard Webhooks library, proposed in standard-webhooks#10. |
| [storage-doctor](https://github.com/phlppgdfry/storage-doctor) | Released CLI (v0.3.0) | Local REST, S3 and TUS diagnostics for Supabase Storage with verified regression evidence and a GitHub Action. [Live →](https://phlppgdfry.github.io/storage-doctor/) |
| [storage-engineering-lab](https://github.com/phlppgdfry/storage-engineering-lab) | Research lab | Reproducible Supabase Storage upload-cancellation experiments and regression tests behind the merged supabase/storage#1616. [Live →](https://phlppgdfry.github.io/storage-engineering-lab/) |
| [production-grade-supabase-architecture](https://github.com/phlppgdfry/production-grade-supabase-architecture) | Reference lab | Supabase Storage reliability reference: TUS resumability, S3 multipart checks, atomic quotas and RLS tests, with a browser lab. |
| [codeql-required-check-repro](https://github.com/phlppgdfry/codeql-required-check-repro) | Reproduction | Minimal repository reproducing CodeQL default setup with required checks on docs-only pull requests (GitHub Community discussion 212236). |
| [advisory-range-check](https://github.com/phlppgdfry/advisory-range-check) | Forge app (Codegeist 2026 entry) | Jira issue panel and Rovo agent: scans lockfiles or a repository, flags versions an advisory page shows as safe while the machine range says vulnerable, and files one fix issue per dependency. [Demo video →](https://www.youtube.com/watch?v=wgMy5rrF9vc) |
| [advisory-range-action](https://github.com/phlppgdfry/advisory-range-action) | GitHub Action (v1) | Fails CI when a pinned dependency is in the census of advisory pages that show a vulnerable release as safe. No network, no token. [Marketplace →](https://github.com/marketplace/actions/advisory-range-check) |
| [aegis-ai-security-lab-site](https://github.com/phlppgdfry/aegis-ai-security-lab-site) | Research site | Dutch-language public site for a private security scan lab: method, a fixed synthetic demo and first runs reported with their scope gaps and false positives. [Live →](https://phlppgdfry.github.io/aegis-ai-security-lab-site/) |
| [oss-contribution-portfolio](https://github.com/phlppgdfry/oss-contribution-portfolio) | Evidence index | Every merged upstream contribution with the review, the validation and its limits, verified against the GitHub API. |

## Product design & Figma

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [studio-noord-design-case-study](https://github.com/phlppgdfry/studio-noord-design-case-study) | Independent practice case | Four Figma products, native Draw/Motion, a six-slide case pitch and an interactive portfolio with booking-rule tests and design tradeoffs. AI-assisted; no completed user study. [Live →](https://phlppgdfry.github.io/studio-noord-design-case-study/) |

## Ports, logistics & operations

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [logistics-ai-automation-case-study](https://github.com/phlppgdfry/logistics-ai-automation-case-study) | Portfolio case study | Customer email automation for a fictional logistics company: Copilot Studio agent, Power Automate flow on a TMS API, 18 policy rules, 48-email evaluation set and a business case. [Live →](https://phlppgdfry.github.io/logistics-ai-automation-case-study/) |
| [terminal-operating-system-sim](https://github.com/phlppgdfry/terminal-operating-system-sim) | Browser simulator | A fictional container terminal you can run: vessels, yard, gate, UN/EDIFACT messages (BAPLIE, COPARN, CODECO, COARRI) and side-by-side strategy comparison. [Live →](https://phlppgdfry.github.io/terminal-operating-system-sim/) |
| [portops-ai](https://github.com/phlppgdfry/portops-ai) | Local prototype | Investigate RoRo readiness and exceptions with evidence and reviewable action drafts; publishes the PortOps.Contracts NuGet package. [Live →](https://phlppgdfry.github.io/portops-ai/) |
| [harborvoice-ai](https://github.com/phlppgdfry/harborvoice-ai) | Voice-agent workbench | ElevenLabs voice agents for a fictional port terminal: grounded shipment tools, human review, scripted evaluations and re-runnable evidence. [Live →](https://harborvoice-ai.vercel.app) |
| [portflow-terminal-case-study](https://github.com/phlppgdfry/portflow-terminal-case-study) | Case study | Terminal application and integration case for a fictional vehicle terminal: requirements, REST and EDI integration, Oracle in CI and operations. [Live →](https://phlppgdfry.github.io/portflow-terminal-case-study/) |
| [quayready](https://github.com/phlppgdfry/quayready) | Case study | Synthetic logistics readiness reconciliation with independent review and resilient HTTP integration. [Live →](https://phlppgdfry.github.io/quayready/) |
| [VoltYard](https://github.com/phlppgdfry/VoltYard) | Case study | EV yard operations on a car terminal: battery inspections, charging and quarantine in C#/.NET, with an interactive demo. [Live →](https://phlppgdfry.github.io/VoltYard/) |
| [pcf-yard-pulse](https://github.com/phlppgdfry/pcf-yard-pulse) | Power Apps component (v1.0.0) | PCF dataset control that draws a whole yard as one live heatmap, with tests and a Dataverse solution. [Live →](https://phlppgdfry.github.io/pcf-yard-pulse/) |
| [logistics-kpi-utils](https://github.com/phlppgdfry/logistics-kpi-utils) | Published package | Dependency-free logistics KPI library: dwell time, signed delay, on-time rate and explicit missing-data rules, with TypeScript declarations. [Live →](https://phlppgdfry.github.io/logistics-kpi-utils/) |
| [Logistics-Master](https://github.com/phlppgdfry/Logistics-Master) | Portfolio hub | Central portfolio of logistics prototypes, operational tools and research. |
| [cargo-dwell-time-analysis](https://github.com/phlppgdfry/cargo-dwell-time-analysis) | Case study | Reproducible container dwell-time analysis with an interactive dashboard and KPI definitions. [Live →](https://phlppgdfry.github.io/cargo-dwell-time-analysis/) |
| [portpulse](https://github.com/phlppgdfry/portpulse) | Portfolio project | Interactive terminal dead-time analytics: wait times, congestion and their causes. [Live →](https://phlppgdfry.github.io/portpulse/) |
| [vessel-eta-tracker](https://github.com/phlppgdfry/vessel-eta-tracker) | Portfolio project | Vessel ETA and berth-planning dashboard on simulated AIS data: arrival deviations, alerts and a local API. [Live →](https://phlppgdfry.github.io/vessel-eta-tracker/) |
| [port-container-tracker](https://github.com/phlppgdfry/port-container-tracker) | Portfolio project | Terminal operations demo: ISO 6346 container-number validation and customs-gated release. [Live →](https://phlppgdfry.github.io/port-container-tracker/) |
| [zeebrugge-logistics-intel](https://github.com/phlppgdfry/zeebrugge-logistics-intel) | Research & dashboard | Commercial intelligence dashboard for port logistics: public sources, company datasets and tech-stack signals. [Live →](https://phlppgdfry.github.io/zeebrugge-logistics-intel/) |
| [csp-zeebrugge-toolkit](https://github.com/phlppgdfry/csp-zeebrugge-toolkit) | Case study | Terminal IT patterns: tested Navis N4 Groovy extensions, a gate-analytics dashboard and Oracle SQL reporting. [Live →](https://phlppgdfry.github.io/csp-zeebrugge-toolkit/) |
| [ico-job-blueprint](https://github.com/phlppgdfry/ico-job-blueprint) | Role preparation | Dutch-language preparation for an IT Development Officer role at a vehicle terminal: playbook, scenarios and learning roadmap. [Live →](https://phlppgdfry.github.io/ico-job-blueprint/) |
| [ico-role-execution](https://github.com/phlppgdfry/ico-role-execution) | Role preparation | Dutch-language companion: a working Java WAR, integration chain, incidents, changes and releases in a verifiable simulation. |

## Data engineering & analytics

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [excel-hell](https://github.com/phlppgdfry/excel-hell) | Released case (v1.0.0) | DANTE: legacy master-data cleansing for an ERP migration. Rules as data, decision sheets per owner, measured detection and a reconciliation that refuses to sign off. [Live →](https://phlppgdfry.github.io/excel-hell/) |
| [finrisk-ai](https://github.com/phlppgdfry/finrisk-ai) | ML portfolio | Invoice payment-risk model: a real Random Forest running in the browser, a decision-tree explorer, FastAPI and honest baselines. Synthetic data. [Live →](https://phlppgdfry.github.io/finrisk-ai/) |
| [fabric-lottery-data-platform](https://github.com/phlppgdfry/fabric-lottery-data-platform) | Working local pipeline | Bronze → Silver → Gold on DuckDB with fault injection, tests and CI. Fabric, PySpark and dbt are the planned next stage, not built yet. [Live →](https://phlppgdfry.github.io/fabric-lottery-data-platform/) |
| [harbor-pulse](https://github.com/phlppgdfry/harbor-pulse) | Portfolio case | Synthetic terminal analytics: audited incremental pipeline, Power BI and DAX, data quality and a randomised pilot design. [Live →](https://phlppgdfry.github.io/harbor-pulse/) |
| [sales-analytics-crm-data-quality-case](https://github.com/phlppgdfry/sales-analytics-crm-data-quality-case) | Portfolio case | Junior data analyst case: SQL star schema, Power BI model (TMDL), CRM data-quality workflow and Excel reconciliation for a fictional wholesaler. |
| [environmental-sensor-data-platform](https://github.com/phlppgdfry/environmental-sensor-data-platform) | Portfolio project | Python data platform: CSV asset provisioning, ThingsBoard IoT integration, sensor telemetry pipeline and Plotly reporting. [Live →](https://phlppgdfry.github.io/environmental-sensor-data-platform/) |
| [belgium-mobility-weather-etl](https://github.com/phlppgdfry/belgium-mobility-weather-etl) | Portfolio project | ETL pipeline for Belgian city weather and mobility signals. [Live →](https://phlppgdfry.github.io/belgium-mobility-weather-etl/) |
| [belgium-pulse](https://github.com/phlppgdfry/belgium-pulse) | Portfolio project | Belgian city observatory: weather, air quality and an explainable 0–100 pressure score from a Python Open-Meteo pipeline. [Live →](https://phlppgdfry.github.io/belgium-pulse/) |
| [python-data-analytics-project](https://github.com/phlppgdfry/python-data-analytics-project) | Portfolio project | Sales analytics dashboard with Python, pandas, Plotly, Streamlit, PostgreSQL and Docker. [Live →](https://sales-analytics-phlppgdfry.streamlit.app/) |
| [python-data-analytics-lab](https://github.com/phlppgdfry/python-data-analytics-lab) | Learning lab | Python data analytics practice: NumPy, pandas, cleaning, visualisation, SQL and PostgreSQL. [Live →](https://sales-analytics-phlppgdfry.streamlit.app/) |
| [hr-analytics-segmentation](https://github.com/phlppgdfry/hr-analytics-segmentation) | Case study | HR analytics and workforce segmentation with clustering and churn signals. [Live →](https://phlppgdfry.github.io/hr-analytics-segmentation/) |
| [customer-churn-analysis](https://github.com/phlppgdfry/customer-churn-analysis) | Case study | Synthetic SaaS retention case: mature cohorts, explainable drivers and a proposed retention roadmap. [Live →](https://phlppgdfry.github.io/customer-churn-analysis/) |

## Enterprise, ERP & .NET

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [shipment-tracking-platform](https://github.com/phlppgdfry/shipment-tracking-platform) | Portfolio platform | .NET shipment tracking API with Clean Architecture, CQRS and SQL Server, a MAUI client and the Shipment Desk demo; published as a Docker package. [Live →](https://phlppgdfry.github.io/shipment-tracking-platform/) |
| [business-central-agentic-operations](https://github.com/phlppgdfry/business-central-agentic-operations) | Portfolio project | AI-assisted Dynamics 365 Business Central order workflow with human approval and an audit trail. [Live →](https://phlppgdfry.github.io/business-central-agentic-operations/) |
| [docurelay-field](https://github.com/phlppgdfry/docurelay-field) | Portfolio demo | Offline-first .NET MAUI field documentation app with a SQLite sync queue and an ASP.NET Core API. |
| [workwear-erp-lab](https://github.com/phlppgdfry/workwear-erp-lab) | ERP lab | Multi-brand Business Central integration lab: AL extensions and an idempotent webshop-to-BC integration. [Live →](https://phlppgdfry.github.io/workwear-erp-lab/) |
| [enterprise-ai-automation-hub](https://github.com/phlppgdfry/enterprise-ai-automation-hub) | Prototype | ASP.NET Core workflow prototype: request routing, human approvals, API design, persistence and automated tests. [Live →](https://phlppgdfry.github.io/enterprise-ai-automation-hub/) |
| [enterprise-ai-accounting-copilot](https://github.com/phlppgdfry/enterprise-ai-accounting-copilot) | Portfolio case | Invoice review with Azure extraction adapters, independent approval and an idempotent mock ERP outbox. Synthetic data. [Live →](https://phlppgdfry.github.io/enterprise-ai-accounting-copilot/) |
| [compliance-connector-poc](https://github.com/phlppgdfry/compliance-connector-poc) | Proof of concept | One signed-document event fans out to independent compliance reporters with per-regime retries and failure isolation. |
| [compliance-pitch](https://github.com/phlppgdfry/compliance-pitch) | Presentation | Dutch-language pitch site for a compliance connector framework. [Live →](https://phlppgdfry.github.io/compliance-pitch/) |
| [ledgerflow-belgium](https://github.com/phlppgdfry/ledgerflow-belgium) | Portfolio project | Financial operations cockpit for Belgian sole proprietors with guarded state changes. [Live →](https://phlppgdfry.github.io/ledgerflow-belgium/) |
| [accessflow-dotnet](https://github.com/phlppgdfry/accessflow-dotnet) | Portfolio project | Human-in-the-loop accessibility and content quality workflow built with .NET. [Live →](https://phlppgdfry.github.io/accessflow-dotnet/) |
| [fieldops-360](https://github.com/phlppgdfry/fieldops-360) | Portfolio case | Dutch-language digital operations case: mobile registration, real OCR, independent approval and a simulated ERP handover. |

## Automation platforms & low-code

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [make-enterprise-showcase](https://github.com/phlppgdfry/make-enterprise-showcase) | Automation showcase | Make.com workbench: a Make knowledge agent, website research flows and persistent, auditable execution records. |
| [airtable-enterprise-platform](https://github.com/phlppgdfry/airtable-enterprise-platform) | Platform lab | Airtable engineering lab: a custom extension, Metadata API schema migrations, webhook change capture, batch upserts and an MCP server. [Live →](https://phlppgdfry.github.io/airtable-enterprise-platform/) |
| [microsoft-copilot-studio-automation](https://github.com/phlppgdfry/microsoft-copilot-studio-automation) | Reference | Copilot Studio connector reference that keeps proposal, human review and execution separate. [Live →](https://phlppgdfry.github.io/microsoft-copilot-studio-automation/) |
| [real-estate-automation-workbench](https://github.com/phlppgdfry/real-estate-automation-workbench) | Portfolio case | Dutch-language real-estate workflow with source checks, human review and recovery: TypeScript, SQLite and five Dify flows. [Live →](https://phlppgdfry.github.io/real-estate-automation-workbench/) |

## Native apps

Two iPhone apps have private source and no repository: [ReflectBuddy](https://apps.apple.com/us/app/hand-mirror-hd-light-zoom/id6738931920) and [RingSizer](https://apps.apple.com/us/app/ringsizer-ring-size-tool/id6798043494). See the [indie workshop](INDIE_DEV.md).

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [ClickTrack](https://github.com/phlppgdfry/ClickTrack) | Downloadable app | Local macOS activity and productivity analytics, with direct downloads. [Live →](https://clicktrackapp.com) |
| [MirrorMate-App](https://github.com/phlppgdfry/MirrorMate-App) | App showcase | Native macOS camera mirror in the App Store; public showcase with private application source. [Live →](https://mirrormateapp.com) |
| [health-intake-pipeline](https://github.com/phlppgdfry/health-intake-pipeline) | Case-study app | iOS case study: consent-gated health intake with a quality-gated camera scan and an offline-aware advice engine. [Live →](https://phlppgdfry.github.io/health-intake-pipeline/) |

## AI, agents & evaluation

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [skills-inference-product-case](https://github.com/phlppgdfry/skills-inference-product-case) | Portfolio case | SkillDraft: from an ambiguous HR request to a calibrated skills-inference API with PII masking, fairness evaluations and a browser demo. [Live →](https://phlppgdfry.github.io/skills-inference-product-case/) |
| [enterprise-ai-evals-governance](https://github.com/phlppgdfry/enterprise-ai-evals-governance) | Portfolio lab | Reproducible AI evaluation gates, security test cases and auditable release reports. [Live →](https://phlppgdfry.github.io/enterprise-ai-evals-governance/) |
| [enterprise-ai-agent-governance](https://github.com/phlppgdfry/enterprise-ai-agent-governance) | Experiment | Policy-assistant case exploring grounded answers, evaluation, guardrails and safe automation boundaries. [Live →](https://phlppgdfry.github.io/enterprise-ai-agent-governance/) |
| [agentic-workflow-platform](https://github.com/phlppgdfry/agentic-workflow-platform) | Prototype | Durable AI tool proposals with scoped execution, checkpoints, retries and independent human approval. [Live →](https://phlppgdfry.github.io/agentic-workflow-platform/) |
| [azure-ai-rag-knowledge-assistant](https://github.com/phlppgdfry/azure-ai-rag-knowledge-assistant) | Prototype | Tenant-scoped knowledge retrieval with source citations and optional Azure hybrid search. [Live →](https://phlppgdfry.github.io/azure-ai-rag-knowledge-assistant/) |
| [micro-foundry-lab](https://github.com/phlppgdfry/micro-foundry-lab) | Learning lab | Microsoft Foundry learning lab and grounded document assistant. [Live →](https://phlppgdfry.github.io/micro-foundry-lab/) |
| [langgraph-multi-agent-system](https://github.com/phlppgdfry/langgraph-multi-agent-system) | Learning build | LangGraph multi-agent research workflow with reflection, SQLite state, LangSmith tracing and human approval. |
| [pinecone-vector-forge](https://github.com/phlppgdfry/pinecone-vector-forge) | Learning build | Pinecone hybrid search and RAG reference with a browser vector visualiser and an offline mode. |
| [MongoDB-lab-1](https://github.com/phlppgdfry/MongoDB-lab-1) | Learning build | MongoDB Atlas and local Ollama RAG demo with a TypeScript API, source-grounded answers and CI. [Live →](https://phlppgdfry.github.io/MongoDB-lab-1/) |
| [LocalMind](https://github.com/phlppgdfry/LocalMind) | Experiment | Private ChatGPT-style interface for Ollama on the Mac: streaming and saved conversations. [Live →](https://phlppgdfry.github.io/LocalMind/) |
| [enterprise-ai-product-design-studio](https://github.com/phlppgdfry/enterprise-ai-product-design-studio) | Experiment | Dutch-language requirements-to-prototype workflow with Magic Patterns and an automated UX/WCAG check. [Live →](https://enterprise-ai-product-design-studio.vercel.app) |
| [enterprise-ai-content-studio](https://github.com/phlppgdfry/enterprise-ai-content-studio) | Experiment | Release-to-video workflow with Descript, ElevenLabs, GitHub and Buffer, plus a free-tier quota guard. |
| [enterprise-ai-executive-briefing-engine](https://github.com/phlppgdfry/enterprise-ai-executive-briefing-engine) | Experiment | Turns structured data into presentation drafts via the Gamma API, with KPI checks before generation. |
| [enterprise-ai-workflow-manager](https://github.com/phlppgdfry/enterprise-ai-workflow-manager) | Experiment | Dutch-language workflow manager with risk scoring, human approval and a hashed audit log, built on Replit. |
| [buffer-ai-content-operations](https://github.com/phlppgdfry/buffer-ai-content-operations) | Experiment | Turns GitHub releases into LinkedIn drafts via the Buffer API, with verification and human approval before anything is posted. |
| [ai-money-playbook](https://github.com/phlppgdfry/ai-money-playbook) | Research workbook | Dutch-language, test-driven knowledge base and workbook on real AI income: opportunity scoring, patterns and pitfalls. |
| [reviewell-ai-search-optimization](https://github.com/phlppgdfry/reviewell-ai-search-optimization) | Prototype | Dutch-language AI search visibility (AEO/GEO) toolkit and audit for a small business website. [Live →](https://reviewell-ai-search-optimization.vercel.app) |

## Developer tools & learning

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [stack-rules](https://github.com/phlppgdfry/stack-rules) | Developer resource | Curated AI coding rules per stack (CLAUDE.md, .cursorrules) with the reason behind every rule. [Live →](https://phlppgdfry.github.io/stack-rules/) |
| [git-personality-profiler](https://github.com/phlppgdfry/git-personality-profiler) | Fun tool | A playful Python report on commit patterns, vocabulary and developer archetypes. Entertainment, not psychology. |
| [devdna](https://github.com/phlppgdfry/devdna) | Experiment | A playful GitHub identity lab: developer traits, language palette and push rhythm, with a web version. [Live →](https://devdna-xi.vercel.app) |
| [grafana-observability-lab](https://github.com/phlppgdfry/grafana-observability-lab) | Portfolio lab | Node.js API observability with OpenTelemetry, Grafana, Docker and k6: incident recovery and load tests. [Live →](https://phlppgdfry.github.io/grafana-observability-lab/) |
| [founder-os](https://github.com/phlppgdfry/founder-os) | Demo app | Focus, tasks, product portfolio, decisions and weekly reviews in private browser storage; fictional public demo. [Live →](https://phlppgdfry.github.io/founder-os/) |
| [beehiiv-growth-os](https://github.com/phlppgdfry/beehiiv-growth-os) | Workspace | Newsletter and personal publishing workspace for Beehiiv. |
| [copilot-leerpad](https://github.com/phlppgdfry/copilot-leerpad) | Learning lab | Dutch-language path to AI-assisted Python development with GitHub Copilot, pytest and Git. |
| [GH-900-foundations-lab](https://github.com/phlppgdfry/GH-900-foundations-lab) | Learning lab | Dutch-language GitHub Foundations (GH-900) lab: Git, collaboration, Actions, security and Codespaces. |
| [git-advanced-lab](https://github.com/phlppgdfry/git-advanced-lab) | Learning lab | Dutch-language Git practice: rebase, reset and revert, reflog recovery, cherry-pick and bisect. |
| [bicep-lab](https://github.com/phlppgdfry/bicep-lab) | Learning lab | Azure Bicep lab: modular storage and Key Vault with a validate → what-if → deploy workflow. |
| [management-methoden-nl](https://github.com/phlppgdfry/management-methoden-nl) | Learning lab | Dutch-language workshop on PRINCE2, PMI, IPMA, PM², AgilePM, Scrum, SAFe and ITIL. |
| [royal-skills-academy](https://github.com/phlppgdfry/royal-skills-academy) | Learning app | Dutch-language entrepreneurship course I built for myself: seven academies, 156 lessons, scenarios, fictional cases, exams and a capstone, progress kept in the browser. [Live →](https://phlppgdfry.github.io/royal-skills-academy/) |
| [open-source-licenses-guide](https://github.com/phlppgdfry/open-source-licenses-guide) | Reference guide | Practical guide to choosing an open-source license for a GitHub project. |

## Business analysis & transformation

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [storm-night-disruption-business-analysis](https://github.com/phlppgdfry/storm-night-disruption-business-analysis) | Case study | A storm strands 859 trailers at a fictional RoRo operator: 200 simulated nights, 16 executable allocation rules and a playable war room. [Live →](https://phlppgdfry.github.io/storm-night-disruption-business-analysis/) |
| [shipment-exception-management-business-analysis](https://github.com/phlppgdfry/shipment-exception-management-business-analysis) | Case study | Shipment exceptions handled before the customer calls: business case, event storming, BPMN, WSJF backlog and a control-tower demo. [Live →](https://phlppgdfry.github.io/shipment-exception-management-business-analysis/) |
| [shortsea-booking-functional-analysis](https://github.com/phlppgdfry/shortsea-booking-functional-analysis) | Functional analysis | One short-sea booking feature from event storming to support handover: rules, a decision table and Given/When/Then. |
| [manufacturing-erp-migration-programme](https://github.com/phlppgdfry/manufacturing-erp-migration-programme) | Case study | Client-side SAP to Business Central migration at a fictional food manufacturer: partner selection, fit-gap, tested data migration and go/no-go (Dutch). [Live →](https://phlppgdfry.github.io/manufacturing-erp-migration-programme/) |
| [manufacturing-quality-replanning-case](https://github.com/phlppgdfry/manufacturing-quality-replanning-case) | Case study | Operations analysis: quality holds, capacity recovery, ERP boundaries and executable acceptance evidence. [Live →](https://phlppgdfry.github.io/manufacturing-quality-replanning-case/case.html) |
| [business-central-implementation-case](https://github.com/phlppgdfry/business-central-implementation-case) | Case study | Business Central implementation for a fictional wholesaler: workshops, fit-gap, reconciled data migration and hypercare (Dutch). [Live →](https://phlppgdfry.github.io/business-central-implementation-case/) |
| [construction-digital-transformation](https://github.com/phlppgdfry/construction-digital-transformation) | Case study | Three digitalisation cases for a fictional construction group, running in a real Power Platform environment (Dutch). [Live →](https://phlppgdfry.github.io/construction-digital-transformation/) |
| [enterprise-ai-transformation](https://github.com/phlppgdfry/enterprise-ai-transformation) | Case study | AI transformation for a fictional client: readiness, use-case portfolio, business case, a measured document-AI pilot and EU AI Act governance. [Live →](https://phlppgdfry.github.io/enterprise-ai-transformation/) |
| [ai-transformation-scale-case](https://github.com/phlppgdfry/ai-transformation-scale-case) | Case study | AI transformation at enterprise scale for a fictional retailer: triage, governance, orchestration and pilot to production. |
| [skills-intelligence-implementation-case](https://github.com/phlppgdfry/skills-intelligence-implementation-case) | Case study | A skills intelligence layer in a merged enterprise: readiness scan, governance, validation, write-back and evaluations. Synthetic data. [Live →](https://phlppgdfry.github.io/skills-intelligence-implementation-case/) |
| [skillsbridge-showcase](https://github.com/phlppgdfry/skillsbridge-showcase) | Product case | Enterprise product case with an interactive browser demo, product decisions and reviewed evidence. Synthetic data. [Live →](https://phlppgdfry.github.io/skillsbridge-showcase/) |
| [ai-transformation-playbook](https://github.com/phlppgdfry/ai-transformation-playbook) | Consulting case | AI consulting exercises: traceable business scenarios, use-case prioritisation, adoption and governance. [Live →](https://phlppgdfry.github.io/ai-transformation-playbook/) |
| [ai-transformation-consulting-playbook](https://github.com/phlppgdfry/ai-transformation-consulting-playbook) | Consulting case | Fictional enterprise transformation: BPMN, financial modelling, automation strategy and AI governance. [Live →](https://phlppgdfry.github.io/ai-transformation-consulting-playbook/) |
| [sme-copilot-agent-automation-case](https://github.com/phlppgdfry/sme-copilot-agent-automation-case) | Case study | From Copilot licences to a trusted Copilot Studio agent for a fictional SME: workshop, approval flow and a 40-question test set. [Live →](https://phlppgdfry.github.io/sme-copilot-agent-automation-case/) |
| [occupational-health-analysis-case](https://github.com/phlppgdfry/occupational-health-analysis-case) | Case study | Software analysis for a fictional prevention service: requirements, BPMN, executable rules and acceptance tests (Dutch). [Live →](https://phlppgdfry.github.io/occupational-health-analysis-case/) |
| [manufacturing-process-architecture-case](https://github.com/phlppgdfry/manufacturing-process-architecture-case) | Process architecture | Process catalogue, capability map and a BPMN modelling convention checked in CI (Dutch). |
| [buildflow-digital-transformation](https://github.com/phlppgdfry/buildflow-digital-transformation) | Case study | Digital transformation for a fictional construction supplier: BPMN, ERP/API integration, Power Automate and human-reviewed AI. [Live →](https://phlppgdfry.github.io/buildflow-digital-transformation/application-kit/) |
| [digital-transformation-analyst-portfolio](https://github.com/phlppgdfry/digital-transformation-analyst-portfolio) | Portfolio | Dutch-language analyst portfolio: ERP, process automation, integration and AI cases with working prototypes. [Live →](https://phlppgdfry.github.io/digital-transformation-analyst-portfolio/) |
| [signal-trust-network](https://github.com/phlppgdfry/signal-trust-network) | Product concept | Dutch-language concept for a confidential reporting network: strategy, architecture, legal and ethical framework and a demo. |
| [breakfast-delivery-platform](https://github.com/phlppgdfry/breakfast-delivery-platform) | Case study | Breakfast reservation demo: server-side pricing and atomic delivery capacity, with requirements and KPIs. [Live →](https://phlppgdfry.github.io/breakfast-delivery-platform/) |
| [gymlabb-platform-spec](https://github.com/phlppgdfry/gymlabb-platform-spec) | Product specification | Coaching platform demo and specification: workout logging, weekly check-ins and coach review. [Live →](https://phlppgdfry.github.io/gymlabb-platform-spec/) |

## Archived work

Earlier experiments and concept pitches, kept read-only for context. Related work may now live in [Logistics Master](https://github.com/phlppgdfry/Logistics-Master).

| Project | Scope | What you will find |
| :--- | :--- | :--- |
| [ecs-digital-twin](https://github.com/phlppgdfry/ecs-digital-twin) | Archived | Interactive strategic pitch: a digital twin of an intermodal supply chain. |
| [ecs-ecoload](https://github.com/phlppgdfry/ecs-ecoload) | Archived | Supply-chain concept: trailer load optimisation, reefer monitoring and customs validation. |
| [delay-dna](https://github.com/phlppgdfry/delay-dna) | Archived | Concept: logistics delay prediction. [Live →](https://delay-dna.vercel.app) |
| [port-logistics-optimization](https://github.com/phlppgdfry/port-logistics-optimization) | Archived | Illustrative terminal process redesign and business case. |
| [YardEx](https://github.com/phlppgdfry/YardEx) | Archived | Anonymous B2B capacity marketplace for seaport terminals. |
| [YardExx](https://github.com/phlppgdfry/YardExx) | Archived | Marketing landing page for a terminal-capacity marketplace. |
| [eco-match-engine](https://github.com/phlppgdfry/eco-match-engine) | Archived | Empty-mileage optimiser for intermodal logistics (Python, FastAPI). |
| [warehouse-optimization-advisor](https://github.com/phlppgdfry/warehouse-optimization-advisor) | Archived | Warehouse operations analysis with bottleneck detection and scenario simulation. [Live →](https://warehouse-optimization-advisor.vercel.app) |
| [gdpr-compliance-checker](https://github.com/phlppgdfry/gdpr-compliance-checker) | Archived | GDPR and compliance self-check for logistics companies with scoring and an action plan. |
| [enterprise-tech-stack](https://github.com/phlppgdfry/enterprise-tech-stack) | Archived | Enterprise technology reference material. |

---

Looking for the short version? [Return to the seven featured projects](README.md#featured-projects).
