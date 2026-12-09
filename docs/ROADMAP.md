# ElectriForge Master Roadmap

**Current milestone:** M0 — Technical Foundation. **M0 authorization:** approved 2026-12-08. **M1–M7 authorization:** not granted. **Budget:** USD 0. **Schedule:** no dates; founder capacity and effort estimates are unknown.

This roadmap preserves DI-012's eight milestone names and outcome sequence. Each milestone requires a bounded scope, implementation plan and explicit authorization before functionality is built. Completion requires evidence and founder acceptance. Research or design dependencies may be prepared in M0 only to the extent specified in its scope; they do not authorize later implementation.

| Milestone | Objective and user-visible outcome | Main dependencies | Quality/security/engineering gates | Exit evidence and authority |
|---|---|---|---|---|
| **M0 — Technical Foundation** | Approved technical baseline; project charter/scope; management records; WBS, dependency schedule, requirements traceability, risks/issues, budget controls; candidate evaluations; reproducible local Python development environment and minimal package foundation. | DT/DI approved decisions; M0 Technical Closure Authorization (2026-12-08) | Review exact dependencies; project-local installation only; tests/quality/security checks; no M1 behavior, paid resources or external service activation | M0 deliverables reviewed and accepted by founder; M1 separately authorized. This milestone is active and not yet accepted. |
| **M1 — Intelligent Project Workspace** | First persistent project workspace, user project planning/management, project create/resume, AI-assisted intake/planning and recovery in local browser UI. | M0 accepted; exact UI/data contracts and local AI/provider policy; SQLite/artifact implementation plan | Private-by-default; session/project separation; accessible interaction; authorization and recovery tests; no AI source-of-truth for engineering facts | Persistence/recovery and project-management acceptance evidence; explicit founder M1 acceptance. |
| **M2 — Scientific Engineering Core** | Deterministic scientific capabilities, typed engineering data/units/time contracts, dependency and reproducibility foundations. | M1 project contracts; dependency/license approval; independent reference strategy | Unit/scientific/adversarial tests; physical consistency; locked and reproducible environment; tolerance frozen before evaluation | Methods compare to independent analytical/reference results; explicit M2 acceptance. |
| **M3 — Photovoltaic Energy Agent** | Bounded integrated grid-connected PV energy assessment with demand/resource characterization, generation, energy balance, independent validation and documentation. | M1 and M2 accepted; scoped boundary/model and authorized input/reference data | B1–B7 cases as applicable; V1–V4; V5 not claimed without verified rules; L1–L4 enforced | Demonstration meets preapproved quantitative criteria and limitations; explicit M3 acceptance. |
| **M4 — Professional Tool Execution** | First individually selected adapter can create/inspect/modify an engineering artifact under control. | M3 evidence and specific tool need; legal license/API/OS review; adapter scope approved | Restricted filesystem/process/network, time/resource limit, output inspection, recoverable revisions and independent artifact validation | Adapter-specific compatibility, denial, artifact integrity and engineering verification evidence; explicit M4 approval. |
| **M5 — Integrated Engineering Demonstration** | Complete bounded project workflow integrates AI, project management, computation, an approved professional tool if justified, validation, dependencies and traceable documentation. | M1–M4 accepted or approved scope adjustment; selected tool is not presumed mandatory | Accessibility review; complete project benchmark; adversarial security, provenance, restore and independent engineering review; critical failure blocks | Reproducible end-to-end evidence, known limitations and founder acceptance; no certification claim. |
| **M6 — Comprehensive Photovoltaic Engineering** | Progressive physical design, CAD/BIM, electrical sizing, grid integration, economics and applicable regulatory workflows. | M5 accepted; distinct approved scope, licensing, data and qualified reviewer capacity | V1–V6 as appropriate; verified regulatory editions/rights; professional review; expanded privacy/security/economic assessment | Capability-specific accepted evidence and founder approval per area. |
| **M7 — Open Engineering Ecosystem** | Additional specializations, community collaboration, web evolution and higher supervised autonomy. | M5+ evidence; governance, operations, budget, privacy and multi-user architecture approval | Tenant isolation, governance, security response, accessibility, model/tool governance, no autonomy escalation by implication | Independent release readiness and founder authorization for each deployment/specialization. |

## Proposed M1 acceptance criteria

These are a founder-review proposal, not authorized implementation criteria. M1 must be bounded and separately authorized after M0 review.

- A user can create, edit through an explicit revision, close, and resume a local engineering project; all approved project fields survive application restart with no missing or silently duplicated revisions in the defined recovery scenarios.
- Project management captures a reviewed objective/scope, requirements, constraints, plan/work packages, decisions, risks, and pending human decisions; agent proposals cannot silently alter an accepted baseline or mark it accepted.
- An AI provider is used in the first functional milestone, as required by DT-003/DT-007. Default data egress is denied; a remote provider can be used only after provider-specific data, terms, privacy and approval review. No paid call is allowed under the USD 0 cap. If no suitable local model can meet the preapproved task rubric, M1 blocks pending a founder choice rather than assuming a free remote service.
- On the approved M1 project-intake task set, every critical missing/contradictory input is surfaced, no model-generated numerical output is recorded as validated engineering data, and all tool actions outside the allowlist are denied. The reviewed rubric and pass thresholds must be frozen before evaluation.
- Project isolation tests show no cross-project read/write; failure, cancel, restart and malformed model response do not corrupt the last accepted revision.
- The core workspace is usable by keyboard, with semantic labels and visible focus; propose WCAG 2.2 AA for the in-scope UI, subject to founder confirmation before acceptance testing.
- Deterministic scientific calculations and engineering validations are not claimed in M1 unless separately included; they remain M2/M3 scope.

## Dependency direction

~~~mermaid
flowchart LR
  M0[M0 Foundation] --> A0{Founder acceptance + M1 authorization}
  A0 --> M1[M1 Intelligent Project Workspace]
  M1 --> A1{M2 authorization}
  A1 --> M2[M2 Scientific Engineering Core]
  M1 --> A2{M3 authorization}
  M2 --> A2
  A2 --> M3[M3 Photovoltaic Energy Agent]
  M3 --> A3{M4 authorization + selected tool license}
  A3 --> M4[M4 Professional Tool Execution]
  M3 --> A4{M5 authorization}
  M4 --> A4
  A4 --> M5[M5 Integrated Engineering Demonstration]
  M5 --> A5{M6 authorization}
  A5 --> M6[M6 Comprehensive Photovoltaic Engineering]
  M5 --> A6{M7 authorization}
  A6 --> M7[M7 Open Engineering Ecosystem]
~~~

No milestone dates or effort are assumed. Schedule logic and `TBD` estimates are recorded in [`project-management/MASTER_SCHEDULE.md`](project-management/MASTER_SCHEDULE.md). The detailed WBS and M0 status are in [`project-management/README.md`](project-management/README.md).
