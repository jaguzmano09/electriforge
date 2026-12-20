# Security, Privacy, and Professional Responsibility — Design Proposal

> **EF-AB-002 current direction:** AD-008 and CA-008 approve zero trust, defense in depth, supervised autonomy and modular distribution. The existing controls below remain required. Desktop-specific threat controls (renderer/bridge, project roots, symlinks/junctions, process lifecycle, credentials, model/agent egress and update/rollback chain) are specified in the [desktop baseline](architecture/DESKTOP_BASELINE.md). Technical evidence is not yet available for those controls; historical M1-R1 tests are not a desktop security audit.

**Status:** DT-010 is approved; controls below are design requirements and are not implemented or legally certified. Do not claim compliance before qualified review and evidence.

The comparative technology study and phased adoption gates are in [`TECHNICAL_DESIGN.md`](TECHNICAL_DESIGN.md).

## Security objectives and trust boundaries

Treat the language model, prompts, retrieved web pages, uploaded files, engineering documents, standards excerpts, generated plans, external tools, plugins, skills and provider responses as untrusted. Their content cannot change authorization policy. The application and operating-system boundary enforce permissions independently of model behavior.

~~~mermaid
flowchart LR
  U[User / engineer] --> App[Application use cases + policy]
  App --> Project[Project-scoped state]
  App --> Model[Provider adapter / untrusted model]
  Model -->|typed proposal only| App
  App --> Approval[Revision-bound human approval]
  App --> Gateway[Allowlisted tool gateway]
  Gateway --> Isolation[OS-enforced restricted process]
  Isolation --> Tool[Deterministic engine / external app]
  Tool --> Verify[Independent validation]
  Verify --> App
  App --> Audit[Private audit and provenance]
~~~

Codex development permissions are not ElectriForge product-agent permissions. Access an agent grants only the product capabilities explicitly authorized by user/project policy and the host isolation boundary. No generic shell, arbitrary filesystem, unrestricted network, real equipment control, or automatic publish capability is exposed by default.

## Threat and control register

| Threat | Required design control | Evidence required before enabling capability |
|---|---|---|
| Prompt injection in file, web page, standard, or tool output | Treat retrieved text as data; separate system policy from content; typed proposals; human confirmation for consequential actions | Adversarial corpus and tool-call authorization tests |
| Arbitrary command or malicious skill/plugin | No product-facing shell by default; explicit allowlisted capability registry; signed/pinned dependency provenance; code review; isolated execution | Deny-by-default and malicious-package tests; SBOM/license review |
| Path traversal, symlink, race or unauthorized file access | Resolve and enforce canonical project roots at open/use time; safe file APIs; restrict mounts; avoid following untrusted links | Traversal/symlink/race tests on each supported OS |
| Credential exposure | Secret store/environment isolation; never add secrets to prompts, logs, project artifacts or sandbox mounts; short-lived scoped credentials | Secret scanning and confined-process visibility tests |
| Unauthorized network/data transfer | Network denied by default for tools; explicit per-provider and per-operation egress; disclose destination and data categories; user approval for sensitive transfer | Network capture/allowlist tests; provider data-flow review |
| Malicious or compromised dependency | Lock versions and hashes; verify source/license/advisories; least-privilege build; update review and rollback | Reproducible dependency audit and update evidence |
| Resource exhaustion or runaway agent | Step, time, memory, file-size, recursion, token and monetary limits; cancellation; bounded queues | Exhaustion and cancellation tests |
| Forged/stale approval or project revision | Approval service validates authenticated actor, action digest, parameters, scope, expiry and current revision at execution; model cannot mint approval | Mutation, replay, stale-revision and bypass tests |
| Incorrect/forged engineering artifact | Content hashes, typed schema, provenance, independent calculation checks, explicit state and version transitions | Tamper and cross-check tests; reviewer record |
| Cross-project/current future cross-user leakage | Project-level access checks on every operation; tenant boundary before multi-user release; separate private/shared stores | Cross-project and cross-tenant isolation tests |
| Data breach, unsafe retention or deletion failure | Minimize and classify data; configurable retention; export and deletion lifecycle; encrypted backup where appropriate; recovery process | Data inventory, backup restore, deletion and incident exercises |
| Unauthorized publication or collective learning | No auto-publish; explicit rights, privacy, technical validation and human review gates | Publication workflow denial tests and audit record |
| Incorrect engineering outcome or normative conflict | Independent verification; uncertainty; applicability tracking; block affected approval on unresolved safety conflict; qualified reviewer | Seeded faults, independent reference and V1–V6 evidence as applicable |

## Authorization model

DI-009 approves a four-level operational direction. **L1** covers specifically authorized low-risk autonomous actions. **L2** covers supervised, bounded and reversible operations. **L3** requires explicit human approval for critical/consequential operations. **L4** is prohibited in the initial phase. Concrete operation mappings, approver roles, and implementation controls require design and acceptance before enabling any action. The model cannot grant permissions or alter the level.

The initial-phase L4 prohibition includes physical control of real electrical infrastructure, professional certification/signature, agent self-authorization, unrestricted arbitrary shell/filesystem/network access, unreviewed external publication, and any action that would exceed the USD 0 budget. This list reinforces existing policy; any later change requires a founder decision and new risk review.

Every approval records actor, timestamp, project revision, action identifier, canonical parameters, scope, purpose, decision, expiry and relevant evidence. Any material parameter/revision change invalidates the approval. A user approving execution does not approve the engineering result. Safety-critical contradiction or compliance failure blocks the affected operation pending qualified review.

## Isolation strategy

The initial tool gateway should invoke only a small allowlist of typed operations. Process isolation should use an OS-enforced boundary with explicit filesystem roots, restricted identities, resource/time limits and a denied network by default. A Python virtual environment, package container, model prompt, or third-party harness sandbox alone is not the security boundary. If the required isolation backend is unavailable, fail closed. Exact mechanisms and supported operating systems require a separate security test and founder decision.

Sensitive data sent to a remote model is an external transfer. Require provider-specific disclosure and explicit authorization; minimize/redact data before transmission. Local inference reduces provider egress but does not remove local process, model, dependency, or hardware risks.

## Privacy by design

Private project/conversation data is separate from shared engineering knowledge. Optional telemetry is disabled by default. Record only operational evidence required for security, reproducibility and user-facing project history; document retention, export, deletion, backup, legal hold and access control. Never use project data for training or collective learning without informed opt-in and rights review.

Before public or multi-user operation, obtain qualified Colombian legal review of applicable personal-data protection obligations (including Law 1581 of 2012 and its regulations as applicable), privacy notices, consent/legal basis, data processor/controller roles, data subject rights, retention, security incidents, international transfers and provider agreements. Applicability depends on the actual processing and should not be inferred here. Also review professional responsibility, consumer-facing claims, copyright/standards access and jurisdiction-specific engineering obligations.

## Security gates

1. Threat model and data-flow inventory before selecting providers/tools.
2. Dependency, license, provenance and vulnerability review before installation.
3. Permission and isolation testing before enabling tool execution.
4. Provider egress review and consent before remote model use with project data.
5. Independent engineering validation before describing outputs as validated.
6. Qualified privacy/legal and security review before public or multi-user operation.
7. Incident response, vulnerability reporting, backup/restore and deletion evidence before release.

These are proposed gates, not evidence of current compliance or controls.
