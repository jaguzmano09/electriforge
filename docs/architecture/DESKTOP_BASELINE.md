# EF-AB-002 — Master Desktop Architecture Baseline

**Conceptual status:** Founder approved, 2026-12-19. **Implementation:** not yet verified. **Source:** [decision register](../DECISIONS.md). **Delivery:** [M1-R2](../project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md). Existing M0/M1 code and evidence are retained; this is a controlled evolution.

## Product architecture

ElectriForge is a local-first, original agentic engineering IDE: a desktop workbench for engineering projects with a project explorer, artifact/document editors or viewers, engineering tools, task/activity and status views, a supervised assistant, and an auditable decision/evidence panel. The interaction model is inspired by IDE workflows, not a reproduction of a proprietary user interface. The first user journey is opening/creating an actual project folder and performing structured project intake and planning with optional AI, preserving work across restart. Work without AI or network remains possible. No CAD editing or scientific correctness claim is implied by a file explorer.

~~~mermaid
flowchart LR
  User[Engineer] --> Shell[Desktop shell / workbench]
  Shell --> Bridge[Versioned request and event bridge]
  Bridge --> UseCases[Python application use cases]
  UseCases --> Domain[Independent project domain]
  UseCases --> Workspace[Project/file and structured metadata ports]
  Workspace --> Files[User-controlled project roots]
  Workspace --> DB[SQLite metadata/index]
  UseCases --> Policy[Authorization / approval / audit]
  UseCases --> Agent[Application-controlled agent orchestrator]
  Agent --> Policy
  Agent --> Providers[Optional local, external or remote adapters]
  Policy --> Gateway[Allowlisted tools and skills]
  Gateway --> Science[Deterministic scientific core - later]
  Gateway --> Professional[Professional API / CLI / file adapters - later]
~~~

## Desktop shell and framework experiment (AD-001, AD-002)

Evaluate Tauri and Electron using equivalent small synthetic prototypes; freeze the comparison rubric before measuring. Candidate evaluation is not a dependency authorization. Use the same Windows x64 hardware and test workload, toolchain/account rights, project folder size, Python process integration and startup state. Measure cold/warm startup, idle and active memory, disk footprint, packaging/installation and uninstall, accessibility, filesystem UX, offline operation, bridge cancellation, process cleanup and default network/capability exposure. Record versions, reproducibility commands, licenses, required prerequisites, raw measurements, limitations and failure cases. Compare hard security/offline/zero-spend gates first; score only remaining feasible options. Select neither until evidence and founder review. Consider low-memory/no discrete GPU devices; no unmeasured performance promise.

## Filesystem-first (AD-003)

- A project root is selected explicitly by the user. Project files stay legible, portable and user-controlled. Structured metadata/indexes may use SQLite with migrations; project manifests and schema are versioned. Define which data are authoritative and which are rebuildable caches.
- Existing app-managed attachments and SQLite data remain readable through the historical workspace until a backed-up, independently tested migration is approved. Never overwrite originals, silently move files, or infer authority from a filename.
- Canonical path checks, symlinks/junctions, traversal, hidden sensitive files, path case, collision, external changes, concurrent edits, atomic writes and recovery are required design/test cases. Project identity must not leak across roots. All file contents are untrusted.
- User-approved external links/references are distinct from files writable within a project. Store provenance and revision/hash; no automatic upload or wholesale document indexing.

## Asynchronous communication (AD-004)

Use a framework-independent application boundary with versioned typed request/response and event contracts: request ID, capability, project ID/revision, payload schema, correlation ID, status, progress, cancellation, structured error and result reference. The shell never queries SQLite or bypasses authorization. Compare secure local IPC options during the desktop experiment; bind any localhost transport only to loopback and require authenticated/session-scoped calls. No arbitrary shell/eval or general filesystem access through the renderer. Handle timeout, restart, crash, backpressure, version mismatch and cancellation without losing the last accepted state. Keep Python-first modular monolith/hexagonal design and make transport replaceable.

## AI and knowledge (AD-005, AD-006; CA-006, CA-009)

- One application-controlled coordinating workflow with logical specialist roles first. Separate development-agent skills from runtime engineering skills. Evaluate local inference, user-provided compatible endpoints and external agents behind capability-scoped provider ports. Model output is an untrusted proposal, never authority.
- USD 0 additional cash: no paid fallback, no automatic download, no mandatory subscription/API key, no implicit cloud routing. User-supplied keys, if approved, use a host credential mechanism; never commit or log secrets. Review exact terms, data retention, outputs, licenses, hardware fit, limits and task evidence before enabling any adapter. Offline/no-AI mode remains usable; external transfer requires explicit granular approval.
- Project memory is private and project-scoped; distinguish facts, inferred statements, decisions, evidence, sessions, and derived search indexes. Store only authorized context; citations/provenance and revision, retention/deletion/export, and cross-project adversarial tests are required. Shared knowledge promotion is opt-in, abstracted, rights-reviewed and independently validated.
- Evaluate Agent Skills for portable procedure metadata, MCP for narrow tool/resource interfaces, and ACP for external agent interaction, as appropriate to verified versions and compatibility. Do not assume implementations are compatible or install frameworks blindly. Validate manifests, pin versions, restrict capabilities, inspect code and enforce the same application/OS policy.

## Science and professional tools (AD-007; CA-007)

Use deterministic, typed, versioned methods with explicit units, source, missing-data policy, algorithm/version and independent validation. AI cannot certify results. Begin with grid-connected PV energy assessment without storage after M2/M3 authorization; physical layout, sizing, economic/regulatory work are later capabilities. Use the [validation levels and benchmarks](../VALIDATION.md). Native documented interfaces, narrow CLI wrappers, and standard file formats (e.g. CSV, DXF where suitable) are candidates; actual AutoCAD/Revit and proprietary formats require license/API/compatibility review. Treat CAD sources as read-only until specific writes are authorized, versioned, recoverable and independently checked. Never control real equipment.

## Security and distribution (AD-008, AD-009; CA-008)

Enforce least privilege outside the model, private defaults, telemetry off, deny-by-default network/process/filesystem permissions, explicit egress consent, project-isolated memory, risk L1–L4, revision-bound human approval, auditable and recoverable actions. Threat-model desktop bridge, renderer, child processes, untrusted CAD/documents, symlinks/junctions, prompt injection, credentials and update chain. Ship an inspectable modular core with optional reviewed capabilities; document dependency hashes, licenses/SBOM limitations, install/uninstall, offline startup, migrations, rollback, stability and accessibility. No release or distribution claim until tested. Source code remains Apache-2.0; data, standards and documentation rights are separate.

## Reconciliation (AD-010; CA-003)

Preserve existing Python packaging, domain input invariants, SQLite adapter, opaque-file retrieval and disabled assistant contract where useful. Existing Flask routes still own SQL; extract presentation-independent application use cases and storage ports incrementally while maintaining regression tests and the existing startup path. Do not rewrite verified components just to match a diagram. M1-R1 historical evidence does not demonstrate desktop, a safe provider, native project roots, commercial CAD integration, full lifecycle management or engineering correctness. Those are gated separately.

## Implementation sequence

Start with equivalent desktop experiments and a regression baseline. Freeze acceptance criteria; record raw evidence and founder choice. Then establish shell/bridge, filesystem-first workspace, security, reviewed AI, basic intelligent project management, and packaging. Later milestones retain their separate authorization. See [current scope](../project-management/SCOPE_BASELINE.md), [requirements](../REQUIREMENTS.md), and [execution guide](../AGENT_GUIDE.md).
