# Master Schedule and Dependency Model

> **Current EF-AB-002 scheduling status:** PP-004 approved dependency-based activities/network and PP-005 resource approach; PP-006 was proposed but not approved, weekly availability unknown. The [M1-R2 plan](milestones/M1_R2_IMPLEMENTATION_PLAN.md) defines the G0–G7 control chain and preserves the 51 aggregated activity count for detailed reconstruction. No calculated CPM, PERT estimate, calendar forecast or approved timing baseline is claimed. Prior M1 network below is historical; future scientific gates unchanged. Use actual estimates, dependency checks and resource leveling before forecasting.

**Baseline date:** 2026-12-08. **Calendar dates:** not established. **Effort estimates:** not established. Founder capacity, availability and review turnaround are unknown; no dates are inferred from the milestone order.

## Dependency network

~~~mermaid
flowchart LR
  M0[M0 Technical Foundation] --> G0{Founder accepts M0 and authorizes M1}
  G0 --> M1[M1 Intelligent Project Workspace]
  G0 --> R2[Scientific method and reference research]
  M1 --> G1{M2 authorization}
  R2 --> G1
  G1 --> M2[M2 Scientific Engineering Core]
  M1 --> G2{M3 authorization}
  M2 --> G2
  G2 --> M3[M3 Photovoltaic Energy Agent]
  M3 --> G3{M4 authorization and tool/license approval}
  G3 --> M4[M4 Professional Tool Execution]
  M3 --> G4{M5 authorization}
  M4 --> G4
  G4 --> M5[M5 Integrated Engineering Demonstration]
  M5 --> G5{M6 authorization}
  G5 --> M6[M6 Comprehensive Photovoltaic Engineering]
  M5 --> G6{M7 authorization}
  G6 --> M7[M7 Open Engineering Ecosystem]
~~~

R2 is research and benchmark preparation only; it does not authorize scientific engine implementation before M2. M3 depends on M1 and M2. M5 requires M1–M4 capabilities or explicit approved scope adjustment. Each gate is independent and requires recorded founder authorization; the diagram does not grant it.

## Current execution state

The M0 acceptance and M1 authorization gate was completed by founder decision on 2026-12-10. M1 is in review after a Windows x64 implementation and browser restart/isolation checks. No calendar forecast or effort estimate is available; M2–M7 remain unauthorized and are not active schedule work.

## Planning and forecasting rules

- Track `planned effort`, `actual effort`, `remaining effort`, `planned dates`, `actual dates`, and `forecast dates` separately for each active package.
- Use `TBD` until estimates are based on package scope and available capacity. Do not publish target dates now.
- The critical path is logically M0 acceptance → M1 workspace → M2 scientific core plus independent references → M3 PV agent → M4 required adapter only if in M5 scope → M5 acceptance review. Reassess when scopes are approved.
- Parallel work is allowed only where it does not depend on an unauthorized milestone and does not create product functionality. M1 is currently authorized within the Windows-local scope; M2–M7 remain unauthorized.
- A milestone is complete only after deliverable evidence and the designated founder acceptance gate, not by elapsed calendar time.
