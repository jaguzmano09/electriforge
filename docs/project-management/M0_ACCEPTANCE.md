# M0 — Technical Foundation Acceptance Record

**Founder authorization:** Technical baseline and M0 completion authorized, 2026-12-08.
**Acceptance authority:** Founder.
**Current work state:** Accepted by founder on 2026-12-10 (see acceptance evidence below).
**Current authorization:** M1 is separately authorized on Windows; M2–M7 are not authorized.
**Authorized monetary budget:** USD 0; actual recorded spend USD 0.

## Historical baseline and evidence

The earlier M0 documentation session began from `fadfb98413208544250947101001f358d8cbfdfc`. The first published M0 baseline was `3f9b8ae14a44aad5c6fe61d5f359e40e8530a85c`. The founder correction session began from `3f9b8ae`; the current technical closure session began from clean local and remote `main` at `508ab3e448d6975db7588082f9cc00a3c3834c1d`. These are distinct historical states, not interchangeable baselines.

The technical foundation was published as commit `e72de9ed812cd766b0f0e5589f71b829fd20ba15` (`Build reproducible M0 Python foundation`) on `main`; local tracking and live remote refs were verified after push. This publication does not constitute M0 acceptance.

The cross-platform verification baseline for this session is commit `94560ba31ef6a2e1500d85a08f0db1206b235b6e`. At verification time, local `main`, `origin/main`, and live `refs/heads/main` all matched this commit. The remote base did not change from the Linux evidence commit supplied by the founder, so Linux was not rerun.

For the correction session, the local starting `main` and live remote both matched `e710f4599b085fa59c3cd727ca4bee74b345f63a`. The narrowly scoped `.gitattributes` fix was committed locally as `0cc8079a4aa2a89f24903ff9faa015c1dbbef962` (`Enforce LF for Python files`) before testing that exact revision. This verification copy was cloned with `--no-local` from the local repository because the correction commit had not yet been published at test time. The base `.python-version`, `pyproject.toml`, and `uv.lock` were not changed.

## Clean-copy platform verification

| Operating system | Architecture | Python | uv | Commit | Result and evidence quality |
|---|---|---|---|---|---|
| Windows 10 (version 10.0.19045-SP0) | AMD64 / x86_64; uv target `x86_64-pc-windows-msvc` | CPython 3.14.3 | 0.13.7 (`316c827e0`, Windows x86_64) | `94560ba31ef6a2e1500d85a08f0db1206b235b6e` | Fresh clone and separate empty uv cache. `uv sync --locked`, `uv lock --check`, pytest, Ruff lint, mypy, and `git diff --check` passed. `ruff format --check src tests` **failed**: system Git has `core.autocrlf=true`, checkout files were `i/lf w/crlf`, and Ruff reported all five Python files would be reformatted. Working tree remained clean. |
| Linux (founder-reported) | x86_64; distribution not provided | CPython 3.12.16 | 0.13.13; build details not provided | `94560ba31ef6a2e1500d85a08f0db1206b235b6e` | Founder reports that a clean installation passed. This evidence was not independently executed in this session; the exact distribution, clean-copy/cache procedure, quality-command results, and outputs were not supplied. Do not infer that the full command matrix passed. |
| macOS | Not available | Not run | Not run | Target: `94560ba31ef6a2e1500d85a08f0db1206b235b6e` | Pending: no macOS host or remote macOS execution environment was available. No compatibility claim is made. |

### Corrected revision matrix (`0cc8079a4aa2a89f24903ff9faa015c1dbbef962`)

| Operating system | Architecture | Python | uv | Result |
|---|---|---|---|---|
| Windows 10 (version 10.0.19045-SP0) | AMD64 / x86_64 | CPython 3.14.3 | 0.13.7 (`316c827e0`, Windows x86_64) | Clean detached clone, `core.autocrlf=true`, and a new uv cache. All requested commands passed. `git ls-files --eol '*.py'` showed `i/lf w/lf attr/text eol=lf` for all five Python files. |
| Linux | x86_64 | — | — | Not available in this execution environment; only the WSL `docker-desktop` utility distribution was listed, and no Linux test host was started. The founder-reported Linux installation remains tied to original SHA `94560ba31ef6a2e1500d85a08f0db1206b235b6e`; corrected SHA testing is pending. |
| macOS | — | — | — | No authorized Mac host or remote Mac executor available. Corrected SHA testing is pending. |

### Windows commands and results

The checkout was created at a new temporary path using `git clone --no-checkout`, then `git checkout --detach 94560ba31ef6a2e1500d85a08f0db1206b235b6e`. A separate, initially empty `UV_CACHE_DIR` was created for the test. No prior `.venv` or uv cache was used; `uv sync --locked` downloaded and installed the 13 locked development packages into a new project `.venv`. No project files were changed.

| Command | Result |
|---|---|
| `uv sync --locked --python <CPython 3.14.3 path>` | Passed; created `.venv`, downloaded and installed all 13 locked packages |
| `uv lock --check --python <CPython 3.14.3 path>` | Passed; 14 total lock entries resolved |
| `\.venv\Scripts\python.exe -m pytest` | Passed; 1 test passed, pytest 9.2.0 |
| `\.venv\Scripts\ruff.exe check src tests` | Passed |
| `\.venv\Scripts\ruff.exe format --check src tests` | **Failed**; five files reported as needing formatting after Git's CRLF checkout conversion |
| `\.venv\Scripts\mypy.exe src tests` | Passed; no issues in 5 source files |
| `git diff --check` | Passed; clean checkout |

Git reported `core.autocrlf=true` from `C:/Program Files/Git/etc/gitconfig`; `git ls-files --eol` showed index LF and working-tree CRLF for Python files, with no `.gitattributes` override. This is a reproducibility issue for the requested exact Ruff command on this Windows Git configuration. No line-ending setting or repository file was changed during this verification-only authorization.

### Corrected Windows commands and results

This clean clone used `git clone --no-local --no-checkout` from the local repository, checked out detached at the corrected SHA, and set `core.autocrlf=true` only in the clone's local Git config. It used a new, initially empty `UV_CACHE_DIR`; no prior `.venv` or uv cache was reused. Host metadata: `Windows-10-10.0.19045-SP0`, AMD64, CPython 3.14.3, uv 0.13.7 (`316c827e0`); Git 2.47.0.windows.2.

| Command / check | Result |
|---|---|
| `uv sync --locked --python <CPython 3.14.3 path>` | Passed; created `.venv`, downloaded and installed 13 locked development packages |
| `uv lock --check --python <CPython 3.14.3 path>` | Passed; 14 lock entries resolved |
| `\.venv\Scripts\python.exe -m pytest` | Passed; 1 test passed with pytest 9.2.0 |
| `\.venv\Scripts\ruff.exe check src tests` | Passed |
| `\.venv\Scripts\ruff.exe format --check src tests` | Passed; 5 files already formatted |
| `\.venv\Scripts\mypy.exe src tests` | Passed; no issues in 5 source files |
| `git diff --check` | Passed; clean test copy |
| `git ls-files --eol '*.py'` | Passed; all five Python files show index LF and working-tree LF with `attr/text eol=lf` |

The original clone at SHA `94560ba...` remains evidence of the CRLF/Ruff failure under the same Git setting. The corrected clone confirms the scoped attribute rule fixes that Windows case without modifying global Git configuration or dependencies.

### Reproduction procedure for macOS

Run on the target Mac using a fresh path and fresh uv cache. Record the macOS version, `uname -m`, the exact CPython version selected within `>=3.12,<3.15`, `uv --version`, and the resulting commit before evaluating output. Ensure both paths do not already exist.

```sh
git clone --no-checkout https://github.com/jaguzmano09/electriforge.git /tmp/electriforge-m0-macos-0cc8079
git -C /tmp/electriforge-m0-macos-0cc8079 checkout --detach 0cc8079a4aa2a89f24903ff9faa015c1dbbef962
git -C /tmp/electriforge-m0-macos-0cc8079 config core.autocrlf true
export UV_CACHE_DIR=/tmp/electriforge-uv-cache-macos-0cc8079
mkdir "$UV_CACHE_DIR"
cd /tmp/electriforge-m0-macos-0cc8079
export PYTHON=python3.14 # Choose another available python3.12, python3.13, or python3.14 if needed.
"$PYTHON" --version
uname -m
uv --version
git ls-files --eol '*.py'
uv sync --locked --python "$PYTHON"
uv lock --check --python "$PYTHON"
.venv/bin/python -m pytest
.venv/bin/ruff check src tests
.venv/bin/ruff format --check src tests
.venv/bin/mypy src tests
git diff --check
git rev-parse HEAD
git status --short
```

Select a CPython release within `>=3.12,<3.15`; report its exact patch version. If Python or uv is absent, do not install globally as part of this evidence procedure; report the platform as blocked or use an explicitly authorized isolated interpreter/tool installation. Test each Mac architecture separately; results on Apple Silicon do not establish Intel macOS compatibility, or vice versa.

| Criterion | Documentary completion | Technical evidence verified | Founder decision | Remaining blocker or limitation |
|---|---|---|---|---|
| DT-001–DT-010 and DI-001–DI-012 | Consolidated in `../DECISIONS.md`; authority is retained by founder | Decision references and scope checked | Technical baseline approved; milestone acceptance pending at that historical report point | No later-milestone authorization at that historical report point |
| M0 authorization and change control | Authorization recorded in `CHANGE_REGISTER.md` as CR-003 before environment setup | Approval scope reviewed against actual changes | M0 only approved | No agent frameworks, product features, services, or proprietary software included |
| Python/toolchain selection | Python `>=3.12,<3.15`; `.python-version` prefers 3.14.3; uv, pytest, Ruff, mypy selected | Universal lock resolution succeeded for declared Python range | Baseline direction approved; M0 founder acceptance pending | Lock resolution is not runtime support evidence for each interpreter/platform |
| Dependency set and exact versions | `pyproject.toml` describes direct development dependencies; `uv.lock` pins complete graph and artifact hashes | 13 development packages installed from lock; no ElectriForge runtime dependencies | Package set is M0-only | Exact licenses reviewed from project and PyPI metadata; publisher provenance is not fully attested |
| Reproducible local environment | Project-local `.venv`, `uv.lock`, `.python-version`, documented setup commands | `uv sync --locked --reinstall` removed/reinstalled all locked packages; `uv lock --check` passed | Pending milestone acceptance | Directory was not deleted and recreated; reinstall used local cache. A pristine-path reconstruction was not demonstrated |
| Minimal package boundary | `src/electriforge` namespaces for domain, application and adapters; no future product logic | Smoke test imported package and namespaces, 1 passed | Pending milestone acceptance | Package is a scaffold only; no persistence, AI, PV computation, UI, or tool integration |
| Test and quality checks | pytest, Ruff format/lint, mypy configured | Initial local checkout checks passed on Windows x64 CPython 3.14.3. In the new clean Windows clone, pytest, Ruff lint, mypy, and diff check passed, but Ruff format check failed after Git converted LF files to CRLF | Pending milestone acceptance | Resolve cross-platform line-ending behavior; no application behavior exists beyond import smoke test |
| Python compatibility | Target range and matrix limitations documented in quality plan | Clean Windows environment installed and ran on CPython 3.14.3. Founder reports Linux x86_64 clean installation on CPython 3.12.16; independently unverified | Pending milestone acceptance | macOS untested; Linux quality command details not supplied; do not generalize beyond tested/reported combinations |
| Vulnerability and license review | Direct/transitive package review and security limitations documented | `uv audit --locked` reported no known vulnerabilities/adverse project statuses for 13 packages at audit time | Evidence available for review | Audit command is experimental and network-backed; clean result is not a security guarantee. CycloneDX export omitted license fields and is not used as license evidence |
| Documentation and project controls | WBS, schedule, traceability, risk/issues, budget, quality, change and status records updated | Repository links/format checks and `git diff --check` final checks recorded below | Pending milestone acceptance | Human effort/capacity and dates remain TBD |
| Monetary budget | USD 0 cap documented | No paid service or infrastructure activated; no monetary expenditure | USD 0 remains approved | Local compute, electricity and maintenance still have non-monetary costs |
| Skills and external frameworks | Adoption review gates documented | No skills, AI framework, model, provider, proprietary tool or third-party installation script installed or executed | No adoption approved | Full skill manifest audit remains incomplete; not required for this foundation |
| M1 proposal | M1 boundaries and dependencies recorded in roadmap/WBS | No M1 behavior implemented or tested | Separate authorization pending | M1 remains prohibited until explicit founder approval |

## Exact dependency inventory

`pyproject.toml` declares three direct development dependencies. All remaining packages below are transitives in the locked graph. All are development-only; the ElectriForge package has no runtime dependency.

| Package | Version | Role | License metadata reviewed |
|---|---:|---|---|
| mypy | 2.4.1 | Static type checker | MIT |
| pytest | 9.2.0 | Test runner | MIT |
| Ruff | 0.17.6 | Linter and formatter | MIT |
| ast-serialize | 0.13.1 | mypy transitive | MIT |
| colorama | 0.4.6 | pytest transitive | BSD license classifier |
| iniconfig | 2.3.1 | pytest transitive | MIT |
| librt | 0.17.0 | mypy transitive | MIT |
| mypy-extensions | 1.2.0 | mypy transitive | MIT |
| packaging | 26.4 | pytest transitive | Apache-2.0 OR BSD-2-Clause |
| pathspec | 1.1.1 | mypy transitive | MPL-2.0 |
| pluggy | 1.7.0 | pytest transitive | MIT |
| Pygments | 2.21.0 | pytest transitive | BSD-2-Clause |
| typing-extensions | 4.16.0 | mypy transitive | PSF-2.0 |

License information was assessed from upstream project metadata and PyPI metadata, not from a license-identified SBOM. Recheck applicable notices before redistribution or product packaging. `uv.lock` contains hashes for resolved distributions; this provides integrity checking but does not establish every publisher's provenance.

## Commands and results

Historical initial M0 setup in the original Windows checkout, using CPython 3.14.3 and uv 0.13.7 (not the fresh-copy matrix below):

| Command / check | Result |
|---|---|
| `uv lock --python <explicit CPython 3.14.3 path>` | Passed; universal resolution of 14 total projects/packages |
| `uv sync --locked` | Passed; installed 13 packages into project-local `.venv` |
| `uv sync --locked --reinstall` | Passed; uninstalled/reinstalled the exact locked 13 packages |
| `uv lock --check --python <explicit CPython 3.14.3 path>` | Passed; lock consistent, 14 resolved entries |
| `python -m pytest` using `.venv` interpreter | Passed; 1 test passed on Windows, CPython 3.14.3, pytest 9.2.0 |
| `ruff check src tests` | Passed; all checks passed |
| `ruff format --check src tests` | Passed; 5 files already formatted |
| `mypy src tests` | Passed; no issues in 5 source files |
| `uv audit --locked --python-version 3.14 --python-platform x86_64-pc-windows-msvc` | Passed; no known vulnerabilities or adverse project statuses found across 13 packages at audit time |
| `git diff --check` and repository Markdown internal-link/structure checks | Passed; final result recorded in project status |

uv emitted a cross-filesystem cache warning and fell back from hardlinks to copying package files; installation succeeded. uv's Python discovery initially encountered an invalid `C:\Windows\System32\python.exe` PATH entry; explicit interpreter selection and a project-venv-first PATH resolved the command execution. No global Python installation was modified. The forced reinstall reused uv's local cache; it was not a fresh empty-directory recreation.

## Scope exclusions and deferred work

NumPy, SciPy, pandas, SymPy, Pint, Pydantic, pvlib, Hypothesis and other scientific/runtime packages are deferred because M0 contains no scientific engine or domain behavior. Hypothesis is better introduced with scientific properties/invariants under M2/M3. No build backend was added: `uv` manages this virtual project with `package = false`, and the package is not built or distributed in M0. This avoids a build dependency for an unused capability.

No runtime security controls, scientific accuracy, regulatory compliance, professional engineering validation, or production readiness are established by these checks. No API/service was activated and no private engineering data was transferred.

## Historical pre-acceptance report state

The following statement reflected the earlier report and was superseded by the founder's recorded acceptance on 2026-12-10 below. It is preserved to keep the original evidence chronology.

**M0 acceptance at that report point:** `Pending`.
**Founder/date at that report point:** `TBD`.
**M1 authorization at that report point:** `Not granted`.

This report snapshot predates final M0 acceptance. Its historical evidence and limitations remain, while the founder's later decision and exact acceptance scope are recorded below.

# Founder acceptance — 2026-12-10

**Disposition:** Accepted as the M0 technical foundation. This records the founder's milestone decision; it does not claim broader product, engineering, regulatory, security, or production readiness.

| Platform evidence | Attribution | Revision | Environment | Result |
|---|---|---|---|---|
| Windows x64 | Independently recorded in the repository | `0cc8079a4aa2a89f24903ff9faa015c1dbbef962`; report subsequently published at `666c5eda3ec6e7aa95fdbee3f53f5e7d4947092c` | Windows 10 x64, CPython 3.14.3, uv 0.13.7 | Clean install and requested lock, test, Ruff, mypy and diff checks passed after Python LF enforcement. |
| Linux x86-64 | Founder-supplied evidence; not executed by Codex | `0cc8079a4aa2a89f24903ff9faa015c1dbbef962` | CPython 3.12.16, uv 0.13.13; fresh clone and uv cache | `uv sync --locked`, `uv lock --check`, pytest (1 test), Ruff lint/format, mypy and `git diff --check` passed. |
| macOS | Deferred by founder | Not tested | No authorized macOS host used | No compatibility claim. |

**Scope of acceptance:** M0 is accepted as the technical foundation based on the cited evidence. This does not establish the full `>=3.12,<3.15` Python matrix, application security, scientific or regulatory validity, or production readiness. USD 0 spent. M1 authorization is a separate founder decision and is recorded in CR-006; M1 remains subject to its own acceptance.

**Historical evidence:** Earlier M0 session reports in this file are preserved as historical snapshots. This acceptance supersedes their then-current “pending/not accepted” status; it does not rewrite who performed or supplied each platform check.
