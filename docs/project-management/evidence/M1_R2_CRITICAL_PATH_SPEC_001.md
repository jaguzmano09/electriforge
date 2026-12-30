# Experimental critical-path model and reference cases (preregistered)

Defined before implementation evaluation, 2026-12-30. Scope: synthetic projects and M1-R2 only. The founder explicitly authorized this bounded calculation; M2–M7 remain gated.

A directed edge is a finish-to-start relationship with zero lag. All activities begin no earlier than abstract time zero. Use continuous elapsed minutes, no resource constraints, no dates or calendars: 1 h = 60 min and 1 day = 1,440 min (24 elapsed hours, not a working day). These are explicit experimental assumptions, not inferred working schedules. Every activity must have a known duration; absent or null durations stop calculation and identify missing IDs. Explicit zero is valid. The empty project is not a valid calculation.

Input permits four decimal places; convert exactly to integer ten-thousandths of one minute (0.0001 min), including unit conversion. Forward pass gives earliest start/finish; backward pass uses a shared virtual project finish and gives latest start/finish and total float. No rounding or tolerance is used; output minutes as exact decimal strings with trailing zeros removed. A critical activity has zero total float; a critical edge connects critical activities where the predecessor finish equals successor start. All critical paths are represented as the resulting critical subgraph and its exact source-to-sink path count, not by enumerating potentially exponentially many paths. All components share abstract time zero and one virtual finish: disconnected shorter work has float; tied longest components are all critical.

Independent hand-derived references, in minutes, exact equality; each is evaluated with synthetic IDs and no rounding:

| Case | Durations and finish-to-start edges | Expected project duration | Expected critical activities / paths |
|---|---|---:|---|
| Chain | A=2, B=3; A→B | 5 | A,B; A→B (1 path) |
| Parallel | A=2, B=3, C=5, D=1; A→B→D, A→C→D | 8 | A,C,D; A→C→D (1); B has float 2 |
| Tie | A=2, B=3, C=3, D=1; A→B→D, A→C→D | 6 | A,B,C,D; A→B→D and A→C→D (2) |
| Zero | A=0, B=2; A→B | 2 | A,B; A→B (1), A is explicitly zero |
| Disconnected | A=2→B=3 and C=3; no other edges | 5 | A,B; A→B (1); C float 2 |
| Unknown | A=2, B unknown; A→B | no result | identify B; never substitute zero |

Additional checks: tied disconnected components, zero-only chains, different unit conversions including fractional precision, invalid graph/empty input, changed revision, no persistence, and preservation of WBS/dictionary. Independent expected values are arithmetic derived above, not outputs of this implementation. No scientific, professional or production validation is implied.
