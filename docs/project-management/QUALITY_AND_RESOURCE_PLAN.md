# Quality, Resource and Budget Plan

> **EF-AB-002 / PP-005 amendment:** The founder is accountable for material decisions; Codex contributes development and documentation, not engineering sign-off. Specialist reviewers and human availability TBD. Resource breakdown: human effort/review, AI quota/model/hardware, local computing/storage, toolchains and optional professional tools, data/reference rights, verification and maintenance. Allocate by WBS, level against verified capacity, separate cash spend from imputed labor/device costs and opportunity cost; USD 0 extra monetary expenditure remains binding. PP-006–PP-015 detailed planning pending. For desktop quality use identical benchmark workload/rubric and record actual platform/environment/limits; see [M1-R2 plan](milestones/M1_R2_IMPLEMENTATION_PLAN.md).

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

The founder approved pytest, Ruff, uv/`uv.lock`, one static type checker, and progressive Hypothesis adoption. M0 selects mypy rather than Pyright to keep a Python-only development toolchain and avoid Node. Hypothesis is deferred because M0 has no scientific invariants or domain behavior to exercise; introduce it with justified scientific tests later. `uv audit` is available in the installed uv but documented as experimental; this session's advisory check reported no known vulnerabilities/adverse statuses in the 13 locked development packages. This point-in-time result is not a security guarantee. CycloneDX export was inspected but omitted license fields, so no SBOM license claims are made. Coverage.py, pre-commit, Bandit, pip-audit, Playwright and GitHub Actions are not needed for the current package skeleton and remain deferred. CI use must have least privilege, pinned actions, no secrets for untrusted contributions and explicit quota control.

### Reference practices

Tailor recognized practices rather than claiming certification or requiring paid standards. PMI's WBS guidance describes a deliverable-oriented decomposition and appropriate progressive detail; ISO 21502 gives general project-management guidance across approaches, scale and cost. ISO publications are copyrighted and may be paid; this plan uses public abstracts/catalog information, not reproduced standard text. [PMI WBS Practice Standard](https://www.pmi.org/shop/p-/book/practice-standard-for-work-breakdown-structures---third-edition/00101616801), [ISO 21502:2020](https://www.iso.org/standard/74947.html), [ISO TC 258 revision status](https://committee.iso.org/sites/tc258/home/projects/ongoing/iso-21502-ed-2.html).

## Development environment and tools

### M0 foundation (accepted; historical evidence)

Local inspection found Python 3.14.3 and uv 0.13.7 available; Python 3.11 and 3.9 interpreters are also discoverable. The founder's 2026-12-08 technical closure authorization approves project-local installation of reviewed free M0 foundation dependencies. M0 selected bounded direct constraints and resolved exact transitive versions into the lock. The project virtual environment contains 13 development packages: mypy 2.4.1, pytest 9.2.0, Ruff 0.17.6 and their locked transitives; no runtime dependencies are declared. This is an M0-only selection, not blanket approval of the scientific candidate ecosystem. No skills, runtime models, engineering libraries or external AI services were installed or activated. Python 3.12 and 3.13 were unavailable; only Python 3.14.3 is runtime-tested.

The environment is project-local (`.venv`, ignored by Git), with `requires-python = ">=3.12,<3.15"`, `.python-version` selecting 3.14.3, and `uv.lock` pinning exact package distributions and hashes. Initial `uv sync --locked --reinstall` removed and reinstalled all 13 packages from the locked graph; this used uv's cache and did not prove recreation into an empty directory. Separately, a new Windows clone with a new empty uv cache completed `uv sync --locked` and `uv lock --check`. The virtual project sets `package = false`; no build backend was added because M0 neither builds nor distributes the package. A universal resolver result is compatibility-resolution evidence, not executed runtime evidence. Independently executed OS coverage is Windows x64 CPython 3.14.3, where Ruff format check failed under Git's CRLF checkout; Linux x86_64 CPython 3.12.16 clean installation is founder-reported, not independently verified in this session; macOS is untested. Other architectures and Python versions remain unverified. Package availability and binary support also depend on platform and architecture. [uv Python version requirement](https://docs.astral.sh/uv/concepts/projects/config/), [uv universal resolution](https://docs.astral.sh/uv/concepts/resolution/).

The locked development package licenses were reviewed from upstream and PyPI metadata: MIT, BSD-family, Apache-2.0 OR BSD-2-Clause, PSF-2.0, and MPL-2.0 (pathspec). This review is not legal advice or a substitute for shipped license notices. uv.lock contains artifact hashes, but publisher provenance was not fully verified for every distribution. Reassess exact artifacts, notices, vulnerabilities, and provenance before product distribution. The security audit communicates package coordinates to the OSV service; it used public dependency metadata only and sent no project/private data. The check is experimental and detects only issues represented in its advisory/status sources.

### M1 workspace dependency and verification update

M1 adds Flask 3.1.3 as the direct runtime package, Playwright 1.66.0 as a development-only browser automation package, and Hatchling 1.33.0 plus Editables 0.6.0 for the local editable package and locked build workflow. Their license and package metadata review is summarized in `milestones/M1_IMPLEMENTATION_PLAN.md`; exact artifacts and transitive dependencies are in `uv.lock`. The earlier M0 `uv audit` result covered the M0 graph and does not apply to this expanded 27-package M1 graph. An M1 advisory scan and complete provenance assessment remain unverified. No browser binary, model, external AI provider, or paid service was installed or activated. The M1 checks actually run on Windows are recorded in `M1_ACCEPTANCE.md`.

## Resource and budget controls

| Resource | M0 policy | Recorded status |
|---|---|---|
| Monetary budget | USD 0 total authorized; no paid API, subscription, package, hardware or infrastructure purchase | Actual spend this session: USD 0 |
| Compute | Use existing local machine and already installed tools only | CPU/GPU/RAM/storage capacity not inventoried beyond available interpreter/tool commands |
| AI inference | No local model download or remote model activation in M0 without separate approval | None used for product; no credentials created |
| Network | Public documentary research only; no private project content transferred | No external AI or GitHub mutation |
| Human effort | Track actual effort when founder chooses; no capacity baseline supplied | Planned/actual/remaining person-hours TBD |
| CI/cloud | No workflow activation, hosting, database or cloud provisioning | None |

The founder separately authorized M1 with the same USD 0 cap. M1 uses only local compute/storage and reviewed free package downloads; it activated no external service or provider. The M1 spend remains USD 0. Its selected runtime, test tools, and security limitations are documented in the M1 plan and acceptance record.

Local compute has electricity, hardware, maintenance and storage costs even with no API invoice. A remote free tier is not a permanent zero-cost guarantee. Any change to the USD 0 cap requires an explicit founder decision and an updated record before activation.
