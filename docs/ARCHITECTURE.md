# Technical Architecture Proposal

> **Current architectural authority:** [EF-AB-002 master desktop baseline](architecture/DESKTOP_BASELINE.md), approved conceptually 2026-12-19. The original component proposal below is retained where compatible. Desktop presentation, native filesystem-first project workspace, asynchronous transport-independent boundary, early reviewed AI, open extensions and modular distribution supersede historical browser-first targets. Tauri was selected for the initial experimental desktop workflow. Desktop project and management features are implemented experimentally; the assistant remains synthetic. A bounded synthetic AC PV balance is authorized separately. See the current project status for evidence and limitations.

**Status:** architecture direction under EF-AB-002, with Tauri selected for an experimental desktop increment and Python-first core. Specific implementation evidence and outstanding scope are recorded in project status; proposed future capabilities are not automatically implemented.

## Design constraints

- Start as a local-first evolutionary modular monolith with hexagonal architecture (DT-001, DT-009).
- Keep scientific computation independent of AI, persistence, presentation, and external tools (DT-007, DT-008).
- Make the project revision, not chat history, the authoritative engineering state (DT-005).
- Enforce security and approval policy outside the model (DT-010).
- Use logical specialist roles first; add independent agents only after a measured need (DT-007).
- Keep photovoltaic details in a specialization module, not the shared project kernel.
- Treat engineering project management as a cross-cutting application capability that owns plans, requirements, dependencies, risks, decisions, evidence and progress; it is not merely a task list.
- Keep M0 delivery management for ElectriForge itself separate from future project-management records managed by the product.

## Proposed component view

~~~mermaid
flowchart TB
  Human[Engineer / reviewer] <--> UI[Local presentation adapter]
  UI --> App[Application use cases]
  App --> Domain[Project and engineering domain]
  App --> Orchestrator[AI orchestration boundary]
  Orchestrator --> Provider[LLM provider ports]
  Provider --> Local[Local model adapter]
  Provider --> Remote[Remote provider adapter]
  Orchestrator --> Tools[Policy-enforced tool gateway]
  Tools --> Skills[Versioned engineering procedures]
  Skills --> Compute[Deterministic computation ports]
  Skills --> External[Allowlisted external application adapters]
  Compute --> Verify[Independent validation]
  App --> ProjectPort[Project persistence port]
  ProjectPort --> LocalStore[Local project store]
  App --> ArtifactPort[Artifact and provenance port]
  App --> Approval[Authorization and human approval]
  App --> Audit[Audit/provenance record]
  Domain --> PV[Photovoltaic specialization]
~~~

The diagram shows conceptual ports and adapters, not one package per box. For the first milestone, implement only boundaries needed by an end-to-end flow. The application controls dependency wiring; domain code must not import web, database, provider SDK, or external application packages.

## Dependency direction

`Presentation -> Application -> Domain` is allowed. Application use cases depend on domain contracts and outbound ports. Infrastructure adapters implement those ports and depend inward on contracts. Deterministic calculation may depend on scientific libraries and versioned calculation contracts, but not on agents or provider clients. The AI layer requests typed application operations; it cannot call adapters directly or mutate persistence outside use cases. Security policy wraps each operation and is enforced at the application/tool gateway.

No dynamic plugin system is required initially. Prefer explicit registration of a small set of built-in capabilities. Add extension loading only after an identified use case, threat model, and safe lifecycle are approved.

## Proposed module responsibilities and contracts

| Responsibility | Owns / interface | Dependencies and allowed direction | Failure and security boundary | Initial testing / extension |
|---|---|---|---|---|
| Engineering domain | Project, revision, scope, assumptions, artifact and lifecycle concepts; no I/O | Domain value types and invariants only | Reject invalid transitions; no secrets or external side effects | Unit and property tests; specialization-specific aggregates only when necessary |
| Application use cases | Create/resume project; ingest dataset; request assessment; approve; recalculate; export | Domain + outbound ports | Validate authorization and revision before effects; typed errors | Use-case tests with fake ports; add use cases, not service processes |
| Engineering project management | Objectives, requirements, constraints, WBS/activities, dependencies, risks/issues, decisions, resource/budget, progress, change control and acceptance evidence | Application use cases + project domain/persistence ports | Agent may draft/track/forecast but cannot silently baseline scope, approve design, assign authority or mark acceptance | Plan/dependency/resource consistency tests; compare agent proposals to authorized baseline; report evidence not code volume |
| Project lifecycle/persistence | Revisioned authoritative state, transaction boundary, migrations | Persistence port implemented by local adapter | Project isolation, integrity checks, safe migration/backup | Repository contract tests; swap adapter later |
| AI orchestration | Interpret, plan, request structured tool operations, explain outputs | Application ports + provider-neutral model interface | Treat responses as untrusted; schema-validate; no direct shell/db | Recorded/mock model tests and provider contract tests |
| AI provider adapters | Translate provider requests/responses and capabilities | Provider interface; external SDK/API only | Data egress consent; credential isolation; timeouts/rate limits | Adapter contract tests; add provider by implementation of interface |
| Skills | Versioned procedures with typed inputs, preconditions, methods, tools, outputs, limitations, validation, references, authorization | Application and domain contracts; may request compute/tool ports | Skill content is data, not policy authority; allowlist capabilities | Schema/lint and case tests; register explicitly |
| Scientific computation | Deterministic numerical methods and calculation records | Typed data + numerical libraries | Resource bounds; explicit missing/error behavior; no model output as numeric authority | Analytical, property, regression and independent comparison tests |
| Dependency management | Input/output links, content/revision identity, invalidation and recompute plan | Domain/application use cases | Fail closed on unknown graph or stale result; no implicit approval | Graph invariants, mutation and invalidation tests |
| Validation | V1–V6 evidence, independent methods, status and findings | Calculation results and reference criteria | A failed/blocked check prevents relevant validated state | Independent reference, seeded faults, adversarial cases |
| Regulatory knowledge | Jurisdiction, source citation, edition, date, applicability, permitted excerpt/reference | Knowledge port and reviewer workflow | Copyright/provenance controls; unresolved conflicts block affected conclusion | Source/provenance checks; jurisdiction packs added only after review |
| Tool registry/execution | Allowlisted typed operations, capabilities, schemas, limits, execution record | Application gateway and approved adapters | OS isolation and authorization are external enforcement layers; deny by default | Contract and adversarial permission tests; no generic shell tool |
| Authorization/approval | Approved L1–L4 direction; decision, approver, exact action/parameters/scope/project revision | Application use cases; independent of LLM | L4 denied; invalid/expired/revision-mismatched approval denied | Positive/negative authorization matrix and bypass tests |
| Artifact/provenance | Input/output hashes, source, versions, execution environment, links, export | Artifact port; project lifecycle | Access control, retention, safe paths and export | Integrity, isolation, restore and traceability tests |
| Presentation | Accessible project views, plan/approval/results status | Application APIs only | Session authorization, CSRF/auth when remotely exposed | Keyboard/screen-reader and responsive acceptance later |
| PV specialization | Demand/resource characterization, PV simulation and energy balance contracts | Shared domain, skills, computation and validation ports | No unsupported compliance, storage, or final design claim | Synthetic PV contract and independent benchmark cases |

The error model should distinguish invalid input, missing data, unsupported method, authorization denial, approval required, provider failure, tool timeout, computation failure, validation failure, stale artifact, and persistence conflict. Preserve diagnostic detail privately while presenting understandable messages. Never turn unknown or contradictory data into a plausible default.

## Proposed initial domain model

The minimal model should include:

- **Project:** stable identifier, owner/access scope, objective, jurisdiction, declared scope, created/updated metadata.
- **ProjectRevision:** immutable revision identifier, parent, content digest, timestamp, author/actor, change summary.
- **InputDataset:** schema and version, data reference, units, time basis, provenance, permission, quality findings, missing-value policy.
- **Assumption / Constraint:** value or expression, units, source/owner, scope, uncertainty, status, and project revision.
- **MethodologyPlan:** versioned tasks, required evidence, selected method, limitations, and approval needs.
- **CalculationRequest / Result:** typed parameters, algorithm and software version, environment, output quantities, numerical diagnostics, provenance and input revision set.
- **DependencyEdge:** source artifact/version to derived artifact, dependency type, invalidation rule; cycles rejected for ordinary computations.
- **ValidationRecord:** validation level, criteria version, method, expected/observed values, tolerance, evidence, reviewer and status.
- **Approval:** approver, action identifier, exact canonical parameters, scope, project revision, expiry and decision.
- **EngineeringArtifact:** content reference/digest, media/schema type, lifecycle state, dependencies, permissions.
- **AuditEvent:** actor, action, target revision, policy result, timestamp and correlation id.

Represent data origin, engineering method and validation as separate dimensions. Existing conceptual statuses such as **verified, calculated, estimated, assumed, pending, contradictory** must not be collapsed into one enum. Proposed dimensions: provenance (measured/supplied/derived/external), method (calculated/estimated/assumed), quality/consistency (accepted/incomplete/contradictory), and validation (not evaluated/pending/verified within scope/rejected/blocked). Preserve the existing vocabulary as user-facing labels or mappings only after founder review; do not silently redefine it.

## Data contracts

- Quantities carry a numeric value, a unit identifier, and a defined physical meaning; reject unitless ambiguous engineering inputs.
- Time-series metadata explicitly carries timestamp convention, timezone (prefer an unambiguous UTC instant plus declared source zone), interval semantics, sampling duration, and whether timestamps label interval start/end.
- Missing values are explicit null/quality flags, never silently zero-filled. Duplicate, out-of-order, and irregular samples generate defined errors or documented transformations.
- Numerical algorithms declare supported domains, precision behavior, convergence criteria where applicable, version, and known limitations.
- Record hashes/versions for input datasets, algorithms, software, configuration, and derived artifacts.
- Uncertainty should retain source and method (measurement, data coverage, model, or assumption); avoid false precision. Exact representation is an open design decision.
- External outputs include source and license/provenance; standards content is referenced rather than redistributed unless licensed.
- Time and audit records use a consistent UTC representation while retaining source timezone context where relevant.

## Dependency and artifact lifecycle proposal

An ordinary calculation dependency graph must be acyclic. Iterative solvers or engineering design loops are modeled as explicit workflow executions with bounded iterations, convergence/failure criteria, and a versioned final result—not as hidden cyclic artifact edges. A material upstream revision marks descendants `outdated`; recomputation creates new artifacts, retaining previous ones. Approvals refer to exact revision and action digest and become inapplicable if material inputs change.

Candidate lifecycle: `draft -> current -> pending_validation -> validated_within_scope`; alternative terminal/side states `rejected`, `blocked`, `outdated`, `superseded`. These are proposals, not approved implementation enums. A validated artifact may become outdated; it must never be displayed as current validated output after a relevant dependency changes.

## AI operating boundary

The principal engineering agent is initially a logical role in an application-controlled loop. It can interpret objectives, identify missing evidence, propose a plan, request typed calculations, explain returned results, and prepare documentation. The application validates inputs, authorization, approvals, tool scopes, project revisions, and result state. Numerical calculations and validation remain deterministic or independently implemented. Provider-neutral adapters support local and remote models, but provider behavior, structured output and data transfer must be explicitly tested and disclosed.

Categories I–III are approval-policy concepts, not permissions inferred by the model. Each tool operation declares required capability, risk class, reversibility, project scope, network/data egress, resource budget, and approval requirements. No physical-control tool is enabled by default.

## Persistence and deployment evolution

Use outbound interfaces for project storage, artifacts, AI providers, regulatory sources and tools. A local adapter can support a single-user application; future remote operation adds authenticated application/API adapters and a multi-user persistence implementation without changing engineering domain contracts. Multi-user identity, authorization, concurrency and tenant isolation require separate design and review before that transition.

Do not equate session history with project history. Persist approved project facts and artifacts independently; store AI conversation/session records as private, access-controlled, retention-managed supporting records.

## Validation strategy

Test domain invariants and pure calculations first; add port contract tests, use-case integration tests, dependency invalidation tests, provider/tool adapters, migration/backup tests, and end-to-end workflows. Security tests include path traversal, symlinks, cross-project access, forged/stale approvals, prompt-injected tool requests, credential visibility, network denial and resource exhaustion. Detailed tests and thresholds are specified in `VALIDATION.md`; do not claim execution before implementation.

## Technology research register

External candidate studies (Python/scientific stack, agent orchestration options including LangGraph and DeepSeek Harness, local inference, persistence, UI, and security controls) belong in a linked technical report or decision records with pinned revisions. Agency Agents may inform human-readable development roles; CLI-Anything may inform individual application adapters. Neither establishes engineering correctness or the ElectriForge security boundary. DeepSeek Harness remains a research reference, not an approved runtime.
