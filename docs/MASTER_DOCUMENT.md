# ElectriForge — Master Conceptual Document

**Version:** 1.2, English conceptual foundation. **State:** founder review; no implementation or verified benchmark.

## 1. Identity and motivation
ElectriForge is an open ecosystem of intelligence applied to electrical engineering. Its name combines electrical engineering with the idea of forging: researching, designing, building, checking, and improving engineering solutions. It is not intended to be merely a chatbot that produces plausible technical text.

The motivating experience comes from iterative photovoltaic engineering: incomplete inputs, changing equipment, coupled calculations, multiple design alternatives, and deliverables that must remain consistent. These lessons inform the vision but are not independently verified benchmark results.

## 2. Mission and vision
**Mission:** make capable electrical engineering workflows more accessible through open tools, critical reasoning, transparent assumptions, reproducible computations, and human oversight.

**Vision:** a sustainable, extensible ecosystem of agents, engineering skills, deterministic engines, validated knowledge, and project workspaces, progressively supported by an open community.

## 3. Users and scope
Potential users include students, professional engineers, researchers, educators, organizations, and developers. Academic, professional, and research operating modes have been proposed but are not approved features. Nothing in the platform removes the need for licensed professional judgment where required.

The initial discipline is electrical engineering. The first specialization is photovoltaic engineering; future candidates include power systems, substations, protection, storage, grounding, installations, and power quality.

## 4. Agency and human oversight
The approved role is a **critical engineering collaborator**. It should challenge contradictions and unsafe assumptions, recommend alternatives, explain computations, and disclose uncertainty.

The approved long-term autonomy **goal** is internally described as level 4, supervised semiautonomy; the level is not an external industry standard. Early releases may have substantially less autonomy. Human approval is mandatory for critical assumptions, material scope changes, final design selections, safety decisions, publication, spending, and any physical action.

## 5. Methodology
Engineering workflows are **dynamic and supervised** rather than fixed linear checklists. A project may include scoping, characterization, feasibility, conceptual design, basic design, detailed design, economic evaluation, verification, documentation, and closure. The agent can adapt order and revisit phases without bypassing mandatory safety, normative, or approval gates.

Every engineering activity should capture: input values and provenance; units; assumptions; methods and tool versions; calculation artifacts; alternatives; validation evidence; unresolved risks; decisions; and approval status.

## 6. Core concepts
**Project:** persistent goals, requirements, data, alternatives, decisions, calculations, dependencies, approvals, and deliverables. Using a project as the fundamental work unit is a proposal to ratify.

**Agent:** plans, delegates, reasons, and coordinates within authority.

**Skill:** versioned, reusable engineering procedure with contracts and validation.

**Tool:** executable capability with declared permissions, input/output schema, errors, and traceable executions.

**Knowledge:** versioned scientific, technical, and normative foundations, clearly separated from private project memory.

A changing input must invalidate affected downstream results or produce a documented reason why those results remain valid.

## 7. Conceptual architecture
An **approved hierarchical hybrid architecture** has one project-level coordinating agent and task-specific engineering specialists. It combines AI reasoning with deterministic calculation, explicit project memory, controlled tools, human approvals, and independent verification. A specialist is a logical role, not necessarily a separate process or model. See [architecture](ARCHITECTURE.md).

## 8. Learning and governance
**Supervised hybrid learning** is approved. Distinguish universal scientific foundations, specialization knowledge, private project records, personal experience, and reviewed shared knowledge. Project-specific lessons must never automatically become universal rules. Proposed improvements require privacy checks, experimentation, validation, human review, versioning, and the possibility of rollback. See [governance](GOVERNANCE.md).

## 9. Initial photovoltaic demonstration
The proposed first reference workflow is a grid-connected rooftop commercial or industrial self-consumption project without storage. Its final scope remains to be approved. It should cover consumption, resource assessment, geometry, layout, components, energy simulation, electrical dimensioning, grid exchange, economics, alternatives, documentation, and evidence-based review. See [photovoltaic specialization](specializations/PHOTOVOLTAIC.md).

## 10. Quality, safety, and responsibility
Verify input data, mathematical reasoning, software behavior, physical plausibility, applicable standards, and cross-document coherence. Treat external information as untrusted. Protect credentials and private engineering data; isolate execution; require human review of critical decisions. The platform does not certify, commission, or operate electrical facilities by default. See [validation](VALIDATION.md) and [security](SECURITY.md).

## 11. Open ecosystem and economics
The approved license for original software is **Apache-2.0**. Initially, the ecosystem aims to be free of ElectriForge subscription charges; external computational, hosting, model, or data costs must be disclosed and cannot be assumed to be zero. Future business models require a new explicit decision. Open-source software does not mean open user projects or unrestricted redistribution of standards.

## 12. Implementation boundary
A centralized repository and future implementation through Codex are approved. This version is documentation only. Technical stack, infrastructure, computational budget, security threat model, precise acceptance thresholds, and deployment model remain undecided. Codex should first inspect, critique, and propose the technical architecture; implementation requires a separate instruction.

## 13. Status and next gates
The conceptual foundation awaits founder review. A safe implementation transition requires: documented decisions, English-only repository files, correct software license, scoped requirements, privacy-aware reference data, technical architecture proposal, risk review, and explicit authorization. See [decisions](DECISIONS.md), [requirements](REQUIREMENTS.md), [roadmap](ROADMAP.md), [brand](BRAND.md), and [glossary](GLOSSARY.md).

This document is a planning source of truth, **not** a claim of functioning software, completed simulation, formal compliance assessment, or professional validation.
