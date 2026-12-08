# Conceptual Architecture

**Approved direction:** hierarchical hybrid architecture. The decomposition below remains proposed and must not be confused with a selected technology stack.

~~~mermaid
flowchart TD
  H[Human engineer] <--> A[Coordinating agent]
  A <--> P[Persistent project workspace]
  A --> E[On-demand specialist roles]
  A --> S[Versioned engineering skills]
  E --> S
  S --> T[Tools and deterministic engines]
  S --> K[Versioned knowledge]
  T --> V[Independent verification]
  V --> A
  V --> P
~~~

## Responsibilities
The coordinating agent maintains a project-wide view, orchestrates tasks, tracks assumptions, and requests approvals. Specialist roles may include research, normative analysis, computation, design, economics, documentation, and independent audit. Roles are not necessarily separate models, services, or processes.

## Proposed conceptual contracts
**Project:** ID, owner, purpose, scope, requirements, constraints, raw data, provenance, units, alternatives, plan, decisions, calculation artifacts, dependencies, validations, approvals, and deliverables.

**Skill:** ID, version, engineering objective, required inputs and units, preconditions, procedure, applicable domain, permitted tools, outputs, failure modes, references, and independent test cases.

**Tool:** ID, version, capability and permission declaration, input/output contract, environment, reproducibility metadata, resource limits, error handling, and execution record.

**Knowledge entry:** source, license, edition/date, applicability, uncertainty, scope, validation status, and revision history.

## Uncertainty, provenance, and validation
Do not flatten independent dimensions into one ambiguous status. Track at least (1) provenance, e.g., measured or supplied; (2) method, e.g., calculated, estimated, or assumed; and (3) validation state, e.g., pending, verified within scope, or contradictory.

When an input changes, identify affected outputs through a dependency graph. Preserve historical versions; invalidate downstream results and require recalculation or a documented, reviewed justification for retaining them.

## Human authorization model — proposed
- **Class I:** reversible, low-risk routine operations within an approved scope.
- **Class II:** justified engineering choices within explicit, preauthorized limits.
- **Class III:** material scope changes, critical assumptions, final design selections, normative conflicts, physical risk, publication, spending, or third-party data transfer require explicit approval.

The effective autonomy must be reduced when confidence, tool reliability, permissions, or validation coverage are insufficient. Never silently escalate permissions. Never control physical electrical equipment by default.

## Engineering cycle
Understand -> plan -> execute -> verify -> reflect -> adapt. The process is iterative, evidence-bearing, and interruptible. Human approval gates remain in force. Separate deterministic engineering engines from AI-generated reasoning so computations can be independently tested and reused without a language model.

Interfaces, execution environments, storage technologies, model orchestration, and supplier choices belong to a **future technical architecture decision**.
