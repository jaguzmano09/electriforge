# Requirements Traceability

Traceability is maintained by stable IDs; this table points to authoritative records rather than copying their full content. Acceptance requires evidence links to tests, benchmark records, independent reviews or approval records when implementation is authorized.

| Requirement / decision | Design or management control | WBS / milestone | Verification evidence / status |
|---|---|---|---|
| DT-001, DI-004, DI-005 | Local core, optional remote adapters, zero monetary budget, SQLite/local artifact direction | M1.1/M1.3 | Windows local SQLite/artifact workflow and restart recovery tested; no external provider; M1 acceptance pending |
| DT-002 | Jurisdiction/version/provenance and qualified review | M0.3; future M3/M6 | Regulatory source register and applicability review required; not implemented |
| DT-003, DI-007 | PV energy assessment; professional tools are optional and staged | M0.3, M1–M5 | Demonstration specification and synthetic/reference cases; not run |
| DT-004, DI-008 | Hybrid validation; B1–B7 categories with independent references | M0.6; future M2–M5 | Acceptance criteria and benchmark design in `VALIDATION.md`; no benchmark executed |
| DT-005, DI-005 | Project/revision as source of truth; project management as transversal capability | M1.1/M1.2 | Project metadata/activities/input persisted and browser-restart recovery checked; full revision history is not in M1 scope; acceptance pending |
| DT-006 | Dependency invalidation/recompute/revalidate | M1/M2 design; M3/M5 behavior | Mutation→descendant invalidation and approval-staleness evidence required; not run |
| DT-007, DI-003 | Application-controlled AI lifecycle and provider adapter; deterministic core without AI | M1.4/M3 | Disabled assistant port and visible AI-off state tested; no model/provider used in M1; provider comparison deferred |
| DT-008, DI-007 | Selective reuse, native APIs, narrow allowlisted adapters | M0.3; M4 | Exact tool/version/license and artifact tests required; no integrations run |
| DT-009, DI-001, DI-006 | Python-first modular monolith, hexagonal boundaries, presentation independence, local browser workspace | M1.1/M1.2 | Domain, application port, SQLite adapter and presentation packages implemented; SQL workflow queries remain in Flask module; Windows checks only |
| DT-010, DI-009, DI-011 | Least privilege, L1–L4 policy, private default, telemetry off, consent and legal gates | M1.3/M1.5 | CSRF, host, headers, size/name limits and cross-project checks passed; not an application security audit |
| DI-002 | Select dependencies from the approved scientific candidate ecosystem | M0.3 | Individual requirement/license/maintenance/compatibility assessment; no bulk installation |
| DI-010 | Development quality and skills governance; pytest/Ruff/mypy for M0 foundation | M0.4–M0.6; all milestones | Lock, smoke tests, formatting/lint, type-check and dependency audit evidence; no third-party skill installed |
| DI-012 | Evidence-based milestone plan; M0 accepted, M1 separately authorized on Windows | M0.7, M1.1–M1.5 | M0 acceptance record and Windows M1 evidence in `M1_ACCEPTANCE.md`; M1 acceptance remains pending |
| M0-D5 / M0 environment | Project-local Python `>=3.12,<3.15`, uv lock, minimal src package, no speculative scientific runtime dependencies | M0.3/M0.4 | Exact lock, 3.14.3 execution checks, 3.12/3.13 resolution/runtime distinction and locked reinstall evidence in `M0_ACCEPTANCE.md`; pristine-directory recreation remains unverified |
| FR-01–FR-12 | Product requirements in `../REQUIREMENTS.md` | M1–M7 | Requirement-specific tests/benchmark evidence to be defined at authorized milestone planning |
| FR-13–FR-15 | Engineering project-management intelligence and tool-artifact lifecycle | M1 and later authorized milestones | User-reviewed/versioned plans; evidence-based status; revision-bound tool/artifact records |
| NFR-01–NFR-09 | Security, privacy, reproducibility, accessibility, cost and persistence constraints in `../REQUIREMENTS.md` | M1–M7 | M1 loopback/CSRF/isolation and browser-flow evidence in `M1_ACCEPTANCE.md`; no security audit or accessibility conformance claim |
| PM-01–PM-07 | Formal development project management and M0 acceptance | M0.1–M0.7 | Charter, scope, WBS, schedule, status, registers and founder review |

**Traceability rule:** decision/requirement → work package → design/change → test or independent review → evidence → designated acceptance. A documentation claim must state whether evidence is documentary, locally checked, experimentally executed or independently engineering-reviewed.

M1 evidence is limited to Windows x64 CPython 3.14.3 and the specific workflow in `M1_ACCEPTANCE.md`. It does not establish Linux/macOS execution, project revision history, application security, accessibility conformance, engineering correctness or production readiness.
