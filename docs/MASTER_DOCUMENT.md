# ElectriForge — Master Conceptual and Technical Design

> **Current baseline: EF-AB-002 (2026-12-19).** The original v1.3 material below is retained for traceability; where inconsistent, the approved later decisions and [desktop baseline](architecture/DESKTOP_BASELINE.md) control. ElectriForge now targets a local-first desktop agentic engineering IDE, filesystem-first workspace, asynchronous bridge, optional supervised AI early in M1-R2, full logical-framework/management rubrics and controlled professional/scientific expansion. M0 remains accepted; M1-R1 is historical Windows-checked browser work, acceptance pending. [M1-R2](project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md) is the execution direction; M2–M7 remain gated. See [65 numbered decisions](DECISIONS.md), [formulation](project-management/PROJECT_FORMULATION.md) and [agent guide](AGENT_GUIDE.md).

**Version:** 1.3 — conceptual foundation and proposed technical design.
**Status:** DT-001–DT-010 and DI-001–DI-012 approved on 2026-12-08; M0 accepted 2026-12-10; bounded M1 workspace implementation authorized on Windows and in progress; M2–M7 not authorized. No scientific benchmark, regulatory assessment, or professional engineering validation is claimed.

## 1. Identity and purpose

ElectriForge is an open-source ecosystem of intelligence applied to electrical engineering. It combines AI-assisted reasoning with scientific knowledge, reusable engineering skills, deterministic computation, external tools, persistent projects, independent validation, and human supervision. It is not merely a chatbot, a calculator collection, an LLM wrapper, a PV simulator, or a static knowledge repository.

**Brand:** ElectriForge. **Descriptor:** Open Engineering Intelligence. **Motto:** Built on knowledge. Forged through discovery.

## 2. Vision and scope

The long-term aim is to support engineering project lifecycles for engineers, students, researchers, educators, technical professionals, and organizations. Electrical engineering is the initial domain; photovoltaic engineering is the first specialization, not the boundary of the ecosystem. Future candidate areas include power systems, substations, protection, installations, grounding, power quality, storage, transients, machines, control, automation, and energy markets.

The motivating PV experience informs the problem space, but private project materials are not validated public evidence or authorized benchmark inputs.

## 3. Approved technical design baseline

The founder-approved baseline includes DT-001–DT-010 and DI-001–DI-012 in the [decision register](DECISIONS.md). M0 was accepted based on Windows and founder-supplied Linux evidence, with macOS deferred. M1 is separately authorized for the bounded private Windows-local workspace documented in the [implementation plan](project-management/milestones/M1_IMPLEMENTATION_PLAN.md); M2–M7 require later approval.

The decisions establish directions, not exact package versions, frontend framework, model/provider, database schema, host, professional application, numerical tolerance or final PV scope. The zero-dollar cap is binding; no paid service is allowed. Earlier conceptual decisions remain in history and yield to the approved technical and implementation baseline where applicable.

## 4. Engineering intelligence and human responsibility

The principal agent should progressively support the cycle **Understand -> Plan -> Execute -> Verify -> Reflect -> Adapt -> Document**. Initially, specialist capabilities may be logical roles invoked by an application-controlled workflow; independent agents or distributed orchestration require demonstrated value. The system should challenge contradictions, surface uncertainty, explain evidence, and decline unsupported or unsafe conclusions.

Autonomy is supervised and progressive. DI-009 approves L1 authorized low-risk autonomous operations, L2 supervised reversible operations, L3 critical actions requiring explicit human approval, and L4 operations prohibited in the initial phase. Concrete operation mappings remain to be designed. Approval must bind to action, parameters, scope and project revision. Execution approval does not approve engineering design. The model is not the enforcement mechanism.

ElectriForge does not certify engineering, sign on behalf of a professional, or control real electrical equipment by default.

## 5. Engineering concepts and knowledge

An **agent** reasons and coordinates authorized actions; a **skill** is a versioned reusable procedure; a **tool** executes a declared capability; **knowledge** provides traceable scientific, technical, or regulatory foundations; a **project** stores authoritative engineering context and results. Full definitions are in the [glossary](GLOSSARY.md).

The project is the fundamental unit of execution and its management is a transversal intelligence capability: planning scope, requirements, work packages, dependencies, risks, decisions, resources, change, progress and acceptance evidence. Conversation history is supporting context, not authoritative engineering state. General foundations, specialized knowledge, private project information, individual experience, and reviewed collective knowledge remain separate. Private project lessons never become shared rules automatically.

## 6. Proposed architecture

The proposed design is an evolutionary modular monolith with hexagonal boundaries. Its domain and deterministic computation remain independent from presentation, persistence, external providers, and tools. Application use cases enforce project revision checks, authorization, and human approvals. Typed ports make local and future remote adapters replaceable without introducing distributed services prematurely. See the [technical architecture proposal](ARCHITECTURE.md).

Project revisions, provenance, assumptions, calculations, dependencies, approvals, validation records, and artifacts are authoritative. AI sessions may be stored separately as private supporting records. Input origin, calculation method, consistency/quality, and validation state should be represented as separate dimensions; existing terms are preserved pending a detailed data-contract decision.

## 7. First photovoltaic demonstration

Approved DT-003 requires an AI-assisted photovoltaic **energy assessment** that interprets objectives, characterizes demand and solar resource, assesses input quality and uncertainty, plans a method, invokes deterministic simulation and energy balance calculations, supports independent checks, documents evidence, and keeps a human in the loop.

The approved high-level project direction is a grid-connected photovoltaic energy assessment without storage (DI-007). A minimal synchronized PV/load balance is a proposed starting method, not a complete method decision. Metering boundary, clipping/export assumptions, input format, model complexity, jurisdictional claims and report scope remain open. Detailed layout, electrical dimensioning, regulatory assessment and economic analysis are progressive extensions. The private REF-PV-001 case is not an authorized executable public benchmark. See [PV specialization](specializations/PHOTOVOLTAIC.md) and [benchmark plan](benchmarks/REFERENCE_PV_001.md).

## 8. Validation, safety, and privacy

Use six evidence levels: data, mathematics, computation, physical plausibility, applicable standards, and integrated engineering consistency. A numerical solver run, software test, second LLM answer, or matching annual total is not by itself independent engineering validation. Acceptance thresholds are to be agreed before evaluation. See [validation](VALIDATION.md).

Security and privacy apply from the start: private by default, least privilege, deny-by-default tool access, explicit data egress, project isolation, protected credentials, defense in depth, safe failure, traceability, user-controlled data access/export/deletion, telemetry off by default, and consent for collective learning. External agents, providers, plugins, and sandboxes are not the sole security boundary. Colombian privacy/legal requirements and professional responsibility need qualified review before public operation. See [security](SECURITY.md).

## 9. Open source, economics, governance, and brand

Apache License 2.0 applies to original software. It does not grant redistribution rights to standards, third-party software, datasets, project information, or ElectriForge trademarks. The original documentation license remains undecided. Free access is an aim, not a claim that local computation, APIs, storage, hosting, or maintenance cost nothing. See [governance](GOVERNANCE.md) and [brand](BRAND.md).

## 10. Project management and implementation boundary

The project is in M1. The [roadmap](ROADMAP.md) and [project-management records](project-management/README.md) define scope, WBS, sequencing, risks, requirements traceability and current status. M1 is limited to local project intake and management, private SQLite/file persistence and the disabled-assistant workflow. No dates or effort estimates are invented while founder availability is unknown. M2+ functionality remains unauthorized, and no external service, provider, CI, or spending is authorized.
