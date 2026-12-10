# Risk and Issue Register

Scores are qualitative, not probability estimates. `P0` blocks affected capability or milestone; `P1` needs mitigation before the related design gate; `P2` can be handled progressively. Safety, privacy, authorization, security, licensing or critical engineering failure is a hard gate even if likelihood is low.

## Risks

| ID | Risk / cause | Consequence | Priority | Mitigation / trigger | Owner | Status |
|---|---|---|---|---|---|---|
| R-001 | Model or agent output is mistaken for an engineering result or approved project fact | Incorrect design decisions or unsafe reliance | P0 | Typed contracts; separate deterministic computation and provenance; human review; independent references; trigger: any value enters authoritative state | Founder / engineering reviewer TBD | Open |
| R-002 | Prompt injection or malicious document causes unauthorized tool or data access | Data compromise, command execution, false approval | P0 | Treat content as untrusted; capability allowlist; OS isolation; explicit policy outside model; adversarial tests before enabling tools | Security reviewer TBD | Open |
| R-003 | Dependency supply-chain compromise or unmaintained package | Code execution, data exfiltration, unreproducible results | P0 | M0 lock pins artifact hashes; exact development package metadata/licenses were reviewed; advisory audit run; repeat source/provenance/license/advisory review for every change. Do not treat uv audit as exhaustive; SBOM license fields were incomplete | Founder / maintainer TBD | Open; initial M0 mitigation completed, residual risk remains |
| R-004 | External provider transfer/retention or model behavior conflicts with privacy and USD 0 budget | Confidentiality loss or unauthorized cost | P0 | Local option, deny external egress by default, user consent, spend caps (when permitted), provider-term review; no provider activation now | Founder | Open |
| R-005 | Numerical model/input semantics produce plausible but wrong PV output | Engineering misjudgment | P0 | Explicit boundaries, units/time contracts, analytic and independent reference cases, uncertainty and qualified review | PV reviewer TBD | Open |
| R-006 | Stale calculations or approvals survive upstream changes | User sees obsolete result as current | P0 | Explicit dependency graph, revision binding, invalidation, revalidation and regression tests | Product engineering | Open |
| R-007 | Professional tool requires proprietary license, paid module, unsupported API or OS | Budget violation / adapter infeasible | P1 | Optional adapter; documented API check; user-provided legitimate install; no mandatory paid software; test compatibility before commitment | Founder / adapter owner TBD | Open |
| R-008 | Standards/text/data rights prevent redistribution or reproducibility | Copyright violation or unusable benchmark | P0 | Record edition, access/use rights; use permitted metadata/reference; legal review; synthetic alternative | Founder/legal reviewer TBD | Open |
| R-009 | Multi-user/project isolation and legal duties are underestimated during web evolution | Cross-tenant disclosure or noncompliance | P0 for public/web milestone | Keep local-first; tenant threat model, privacy review and penetration tests before remote operation | Founder/security/legal reviewer TBD | Open |
| R-010 | Founder availability and hardware unknown | Schedule/cost estimate is fictitious | P1 | Keep dates/effort TBD; gather capacity and hardware before forecast | Founder | Open |
| R-011 | Third-party skills/frameworks grant excessive permissions or contain conflicting instructions | Development environment compromise | P1 | Inventory/review source, permissions, license and maintenance; install only after separate approval | Founder / Codex | Open |
| R-012 | Public status/issue/benchmark reveals private project details | Privacy, contractual or reputational harm | P0 | Public disclosure review; never publish raw case data; REF-PV-001 gates | Founder | Open |

## Issues and blockers

| ID | Issue | Impact | Required action | Priority | Status |
|---|---|---|---|---|---|
| I-001 | M1–M7 implementation is not authorized | Prevents product functionality work | Obtain separate bounded milestone authorization | P0 | Open / authorization gate |
| I-002 | M0 authorization is limited to reviewed free foundation dependencies, not skills, agent frameworks, scientific feature packages, or proprietary tools | Limits the environment to the minimal Python foundation | Keep lock and review evidence; defer out-of-scope tools | P1 | Resolved for M0 scope; ongoing dependency governance required |
| I-007 | Python 3.12/3.13 executables and non-Windows test hosts were unavailable during M0 closure | Declared range is broader than executed runtime evidence | Obtain interpreters/hosts under a future authorized verification plan; do not claim tested compatibility in the interim | P1 | Open / recorded limitation in M0 acceptance |
| I-008 | Fresh Windows clone with system Git `core.autocrlf=true` checks out Python files as CRLF; required Ruff format check fails on all five Python files | Windows contributor verification is not reproducible with the documented command under this Git configuration | Review repository `.gitattributes` LF policy versus Ruff line-ending configuration and contributor Git settings; then rerun the exact command in a clean Windows clone. No fix is authorized by the current verification-only scope | P1 | Open / reproduced 2026-12-10; evidence in M0 acceptance |
| I-003 | Exact PV system boundary, source data and quantitative tolerances unresolved | Blocks scientific benchmark acceptance | Founder and qualified reviewer choose boundaries/reference/tolerances before M2/M3 | P0 | Open |
| I-004 | Developer hardware capacity not recorded | Blocks local model feasibility and schedule estimates | Founder to state available OS/CPU/RAM/GPU/storage if local model evaluation is needed | P1 | Open |
| I-005 | Original documentation license undecided | Clarifies reuse of docs beyond repo terms | Founder/legal review | P1 | Open |
| I-006 | Full skill manifest/security/license audit incomplete | Cannot recommend installation of specific skills | Inspect relevant manifests and upstream source before any installation request | P2 | Open |
