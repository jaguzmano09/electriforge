# ElectriForge — Master Conceptual and Technical Design

**Version:** 1.3 — conceptual foundation and proposed technical design.
**Status:** DT-001 through DT-010 approved on 2026-12-08; technology selection and implementation remain unapproved. No implemented product, executed benchmark, regulatory assessment, or professional validation is claimed.

## 1. Identity and purpose

ElectriForge is an open-source ecosystem of intelligence applied to electrical engineering. It combines AI-assisted reasoning with scientific knowledge, reusable engineering skills, deterministic computation, external tools, persistent projects, independent validation, and human supervision. It is not merely a chatbot, a calculator collection, an LLM wrapper, a PV simulator, or a static knowledge repository.

**Brand:** ElectriForge. **Descriptor:** Open Engineering Intelligence. **Motto:** Built on knowledge. Forged through discovery.

## 2. Vision and scope

The long-term aim is to support engineering project lifecycles for engineers, students, researchers, educators, technical professionals, and organizations. Electrical engineering is the initial domain; photovoltaic engineering is the first specialization, not the boundary of the ecosystem. Future candidate areas include power systems, substations, protection, installations, grounding, power quality, storage, transients, machines, control, automation, and energy markets.

The motivating PV experience informs the problem space, but private project materials are not validated public evidence or authorized benchmark inputs.

## 3. Approved technical design baseline

The founder-approved baseline is DT-001–DT-010 in the [decision register](DECISIONS.md): local-first and web-ready; Colombia-first regulatory structure; AI-assisted PV energy assessment first; hybrid progressive benchmarking; persistent project-centered state; supervised dependency invalidation and recomputation; progressive provider-independent AI; selective technology reuse with an independent engineering core; evolutionary modular monolith with hexagonal architecture; and security/privacy by design with defense in depth.

These decisions do not select a language, framework, model, provider, database, UI, hosting service, numerical tolerance, or final PV scope. They also do not authorize implementation. Earlier conceptual decisions remain in the history and are interpreted through DT-001–DT-010 where relevant.

## 4. Engineering intelligence and human responsibility

The principal agent should progressively support the cycle **Understand -> Plan -> Execute -> Verify -> Reflect -> Adapt -> Document**. Initially, specialist capabilities may be logical roles invoked by an application-controlled workflow; independent agents or distributed orchestration require demonstrated value. The system should challenge contradictions, surface uncertainty, explain evidence, and decline unsupported or unsafe conclusions.

Autonomy is supervised and progressive. Proposed authorization categories are: Category I, routine reversible operations within approved scope; Category II, operations within explicit constraints and budgets; Category III, critical engineering decisions, sensitive data transfers, external consequential actions, installations, publication, or other high-impact operations requiring human approval. Approval must bind to an action, parameters, scope, and project revision. Execution approval does not approve engineering design. The model is not the enforcement mechanism.

ElectriForge does not certify engineering, sign on behalf of a professional, or control real electrical equipment by default.

## 5. Engineering concepts and knowledge

An **agent** reasons and coordinates authorized actions; a **skill** is a versioned reusable procedure; a **tool** executes a declared capability; **knowledge** provides traceable scientific, technical, or regulatory foundations; a **project** stores authoritative engineering context and results. Full definitions are in the [glossary](GLOSSARY.md).

The project is the fundamental unit of execution. Conversation history is supporting context, not authoritative engineering state. General foundations, specialized knowledge, private project information, individual experience, and reviewed collective knowledge remain separate. Private project lessons never become shared rules automatically.

## 6. Proposed architecture

The proposed design is an evolutionary modular monolith with hexagonal boundaries. Its domain and deterministic computation remain independent from presentation, persistence, external providers, and tools. Application use cases enforce project revision checks, authorization, and human approvals. Typed ports make local and future remote adapters replaceable without introducing distributed services prematurely. See the [technical architecture proposal](ARCHITECTURE.md).

Project revisions, provenance, assumptions, calculations, dependencies, approvals, validation records, and artifacts are authoritative. AI sessions may be stored separately as private supporting records. Input origin, calculation method, consistency/quality, and validation state should be represented as separate dimensions; existing terms are preserved pending a detailed data-contract decision.

## 7. First photovoltaic demonstration

Approved DT-003 requires an AI-assisted photovoltaic **energy assessment** that interprets objectives, characterizes demand and solar resource, assesses input quality and uncertainty, plans a method, invokes deterministic simulation and energy balance calculations, supports independent checks, documents evidence, and keeps a human in the loop.

The proposed initial boundary is a synchronized, grid-connected PV/load energy balance without storage, clipping/export constraints, or electrical design. Whether this is the founder-approved project type, dataset format, model complexity, and report scope remains open. Detailed layout, electrical dimensioning, regulatory assessment, and economic analysis are progressive extensions. The private REF-PV-001 case is not an authorized executable public benchmark. See [PV specialization](specializations/PHOTOVOLTAIC.md) and [benchmark plan](benchmarks/REFERENCE_PV_001.md).

## 8. Validation, safety, and privacy

Use six evidence levels: data, mathematics, computation, physical plausibility, applicable standards, and integrated engineering consistency. A numerical solver run, software test, second LLM answer, or matching annual total is not by itself independent engineering validation. Acceptance thresholds are to be agreed before evaluation. See [validation](VALIDATION.md).

Security and privacy apply from the start: private by default, least privilege, deny-by-default tool access, explicit data egress, project isolation, protected credentials, defense in depth, safe failure, traceability, user-controlled data access/export/deletion, telemetry off by default, and consent for collective learning. External agents, providers, plugins, and sandboxes are not the sole security boundary. Colombian privacy/legal requirements and professional responsibility need qualified review before public operation. See [security](SECURITY.md).

## 9. Open source, economics, governance, and brand

Apache License 2.0 applies to original software. It does not grant redistribution rights to standards, third-party software, datasets, project information, or ElectriForge trademarks. The original documentation license remains undecided. Free access is an aim, not a claim that local computation, APIs, storage, hosting, or maintenance cost nothing. See [governance](GOVERNANCE.md) and [brand](BRAND.md).

## 10. Implementation boundary and next gates

This repository remains in technical design. The [roadmap](ROADMAP.md) proposes complete functional milestones, and the [technical design evaluation](TECHNICAL_DESIGN.md) compares candidate technologies and records evidence. Schedule, effort, budget, stack, providers, model/hardware targets, and acceptance thresholds are unresolved. Implementation requires separate explicit founder authorization. Documentation consolidation does not constitute that authorization.
