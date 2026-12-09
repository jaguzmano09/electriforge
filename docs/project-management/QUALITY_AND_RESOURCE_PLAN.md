# Quality, Resource and Budget Plan

## Quality management

Quality is evidence-based and risk-proportionate. For all milestones, acceptance requires: requirement traceability; reviewed scope; reproducible artifacts/environment; known limitations; security/privacy/licensing review; and an explicit owner decision. Critical engineering, authorization, privacy or security failures block acceptance of the affected capability and cannot be averaged away.

### Verification layers

| Layer | Method | When applicable |
|---|---|---|
| Documentation/configuration | Diff review, internal-reference checks, format/schema checks using available tools | M0 and every change |
| Unit and property-based | Independent formulas, invariants, dimensional/data contracts, generated adverse inputs | Scientific modules after M2 authorization |
| Integration | Project persistence, adapter contracts, migrations, artifact lifecycle | M1+ after approval |
| System/end-to-end | User workflow, restart/recovery, approvals, reporting | M1+ and integrated review |
| Scientific/engineering | Analytical and independently implemented/reference comparison, physical consistency, uncertainty and qualified review | M2–M6; thresholds frozen first |
| Security/privacy | Threat-driven permission, injection, traversal, symlink, isolation, egress, resource, credential, retention tests | Before enabling protected capability |
| Tool/artifact | Versioned test environment, allowlisted operation, output inspection and independent artifact validation | M4+ only for approved tool |
| Accessibility/usability | Keyboard, focus, semantic structure, contrast, zoom, assistive technology; set target before acceptance | UI milestone |

Candidate tools already in technical research include pytest, Hypothesis, Ruff, mypy or Pyright, Coverage.py, pre-commit, Bandit, pip-audit, Playwright and GitHub Actions. None is installed or selected. Choose one type checker and one lock/environment workflow to avoid redundant tools. CI use must have least privilege, pinned actions, no secrets for untrusted contributions and explicit quota control.

### Reference practices

Tailor recognized practices rather than claiming certification or requiring paid standards. PMI's WBS guidance describes a deliverable-oriented decomposition and appropriate progressive detail; ISO 21502 gives general project-management guidance across approaches, scale and cost. ISO publications are copyrighted and may be paid; this plan uses public abstracts/catalog information, not reproduced standard text. [PMI WBS Practice Standard](https://www.pmi.org/shop/p-/book/practice-standard-for-work-breakdown-structures---third-edition/00101616801), [ISO 21502:2020](https://www.iso.org/standard/74947.html), [ISO TC 258 revision status](https://committee.iso.org/sites/tc258/home/projects/ongoing/iso-21502-ed-2.html).

## Development environment and tools

Local inspection found Python 3.14.3 and uv 0.13.7 available. uv declares MIT OR Apache-2.0 and its official docs support project dependency locking; it is a reasonable proposed single Python environment/lock tool, subject to exact binary provenance/version pinning and founder review. `ruff`, `pytest`, `mypy`, `pyright`, and `markdownlint` were not found in the command path. This is an observation of this machine/session, not a portable prerequisite or approved version policy. No package/skill/runtime installation occurred. The code toolchain can be initialized only after exact compatibility/package choices and founder's separate installation authorization.

M0 may add repository-level editor and ignore configuration that installs or executes nothing. Avoid choosing Python version floor, build backend, dependency lock or CI workflow until the scientific candidate set and compatibility matrix are reviewed. Python 3.14 compatibility exists for current NumPy/pandas/SciPy releases according to primary release notes, but every candidate must be checked individually; `pvlib` and domain packages may narrow the practical matrix. [NumPy release notes](https://numpy.org/news/), [pandas 2.3.3 notes](https://pandas.pydata.org/docs/whatsnew/v2.3.3.html), [SciPy release notes](https://scipy.org/news/).

## Resource and budget controls

| Resource | M0 policy | Recorded status |
|---|---|---|
| Monetary budget | USD 0 total authorized; no paid API, subscription, package, hardware or infrastructure purchase | Actual spend this session: USD 0 |
| Compute | Use existing local machine and already installed tools only | CPU/GPU/RAM/storage capacity not inventoried beyond available interpreter/tool commands |
| AI inference | No local model download or remote model activation in M0 without separate approval | None used for product; no credentials created |
| Network | Public documentary research only; no private project content transferred | No external AI or GitHub mutation |
| Human effort | Track actual effort when founder chooses; no capacity baseline supplied | Planned/actual/remaining person-hours TBD |
| CI/cloud | No workflow activation, hosting, database or cloud provisioning | None |

Local compute has electricity, hardware, maintenance and storage costs even with no API invoice. A remote free tier is not a permanent zero-cost guarantee. Any change to the USD 0 cap requires an explicit founder decision and an updated record before activation.
