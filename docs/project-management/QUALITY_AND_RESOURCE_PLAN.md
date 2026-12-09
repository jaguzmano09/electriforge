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

Local inspection found Python 3.14.3 and uv 0.13.7 available; Python 3.11 and 3.9 interpreters are also discoverable. `ruff`, `pytest`, `mypy`, `pyright`, `markdownlint`, and `pandoc` were not found in the command path. This is a machine/session observation, not a portable prerequisite or approved version policy. No package/skill/runtime installation occurred. The focused readiness assessment in `../TECHNICAL_DESIGN.md` proposes `>=3.12,<3.15` with checks on 3.12–3.14, uv plus a committed lock, pytest, Ruff, one type checker, and optionally Hypothesis and pip-audit; these remain subject to founder selection. A package manifest/lock is deferred until the package set is approved and installation is separately authorized.

M0 may add repository-level editor and ignore configuration that installs or executes nothing. The documentary compatibility review finds a plausible Python 3.12–3.14 intersection for current NumPy, SciPy, and pvlib metadata; it is not a successful dependency resolution or platform matrix. In particular, native package wheels, pandas releases, transitive dependencies, and supported OS/architectures must be verified against an approved exact package set before claiming support. [Python version lifecycle](https://devguide.python.org/versions/), [NumPy 2.5 release notes](https://numpy.org/doc/stable/release/2.5.0-notes.html), [SciPy 1.17 release notes](https://docs.scipy.org/doc/scipy/release/1.17.0-notes.html), [pandas installation requirements](https://pandas.pydata.org/docs/getting_started/install.html), [pvlib metadata](https://github.com/pvlib/pvlib-python/blob/main/pyproject.toml).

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
