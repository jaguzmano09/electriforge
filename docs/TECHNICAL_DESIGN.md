# Technical Design Evaluation and Decision Proposal

> **EF-AB-002 update:** The earlier 2026-12-08 technology investigation remains historical. Desktop-first replaces the local-browser target. The [desktop architecture](architecture/DESKTOP_BASELINE.md) specifies equivalent Tauri/Electron evaluation, filesystem-first workspace, transport-independent asynchronous contracts and controlled AI/provider integration. Neither framework, model, new package nor external tool is preselected. Reuse the locked Python foundation and M1-R1 prototype; execute the [M1-R2 plan](project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md).

**Research date:** 2026-12-08. **Status:** recommendations for founder review, not approved technology decisions. Local repository and project were documentation-only at the time of audit. Research below is documentary; no candidate software, dependency, model, integration or benchmark was installed or executed. The founder-provided GitHub URL could not be independently opened through the web viewer due to access restrictions; local checkout at the supplied workspace path was reviewed instead.

## 1. Recommendation summary

1. Retain the approved evolutionary modular monolith with hexagonal ports/adapters (DT-009); start with one application-controlled workflow, not a distributed multi-agent system.
2. **Approved direction:** Python-first (DI-001), with a broad scientific candidate ecosystem (DI-002). **Still proposed:** a minimal initial package set such as NumPy and selected data/schema/PV libraries, with exact versions pinned only after compatibility and license review. Add only dependencies required by an approved capability.
3. SQLite and local artifact storage are the approved initial architectural direction (DI-005), behind replaceable ports. Exact schema, artifact format, encryption/backup approach and package/version are still design work. PostgreSQL remains a future evolution only when multi-user concurrency and operating capacity justify it.
4. Start AI with a small application-owned state machine/agent loop and one provider adapter plus a mock provider; do not adopt LangGraph or DeepSeek Harness as the core before a proof shows necessary lifecycle complexity. Agency Agents inform selective role prompts. CLI-Anything remains optional for individual application wrappers.
5. A modular local browser workspace is approved direction (DI-006); frontend framework and local serving/security design are not selected. Accessibility and clear engineering artifact views are requirements, not a framework choice.
6. Keep all external commands behind a typed, allowlisted gateway with operating-system isolation and fail-closed authorization. Framework sandboxing is not the sole security control.

## 2. Evidence and revision register

Research was performed 2026-12-08 against official product docs/source repositories or project owners where available. Branch-tip pages often did not expose immutable commit SHAs in the rendered source; do not treat these as pinned reproducible audits. Before any adoption, record exact tag/SHA, package artifact hash, license files and date. Candidate links and evidence quality:

| Candidate/source | Revision evidence | License / documented capability | Evidence quality and limitation |
|---|---|---|---|
| [NumPy](https://numpy.org/doc/stable/), [license](https://numpy.org/doc/stable/license.html) | Docs version 2.5 as served 2026-12-08 | Modified BSD; array numerical computing | Primary docs; no runtime test here. |
| [SciPy](https://docs.scipy.org/doc/scipy/), [license note](https://docs.scipy.org/doc/scipy/dev/core-dev/index.html#licensing) | Current docs served 2026-12-08 | Modified BSD; scientific algorithms/optimization | Primary docs; exact application method still to choose. |
| [pandas](https://pandas.pydata.org/pandas-docs/stable/), [governance/license](https://pandas.pydata.org/about/governance.html) | Docs 3.1.2 dated 2026-11-30 | BSD-family; labeled data manipulation and time series | Primary docs; data-frame coercion/semantics still need careful contracts. |
| [pvlib-python](https://github.com/pvlib/pvlib-python), [metadata](https://github.com/pvlib/pvlib-python/blob/main/pyproject.toml) | `main`, viewed 2026-12-08; SHA not exposed | BSD-3-Clause; PV performance modeling modules | Primary repo metadata; not itself a validated project result or selected model. |
| [Pydantic](https://pydantic.dev/docs/validation/latest/), [license](https://github.com/pydantic/pydantic/blob/main/LICENSE) | Docs v2.14.4 served 2026-12-08 | MIT; typed parsing/schema validation, JSON Schema | Primary docs/source; validates shape/constraints, not engineering truth. |
| [Pint](https://pint.readthedocs.io/en/stable/) | Docs served 2026-12-08; changelog shows 0.26.2 | Unit-aware quantities | Primary docs; exact license and compatibility need artifact check before adoption. |
| [LangGraph](https://langchain-ai.github.io/langgraph/), [persistence](https://langchain-ai.github.io/langgraph/concepts/persistence/), [interrupts](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/), [license](https://github.com/langchain-ai/langgraph/blob/main/LICENSE) | `main`, package metadata observed as v1.2.25 2026-12-08; SHA not exposed | MIT; graph/state/checkpoint and interrupt workflow | Primary docs/source; persistence and callbacks do not replace project authority or application security. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness), [SAFETY.md](https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.md) | `master`, 2026-12-08; reported prerelease issue discussed for 0.2.0-rc.2 and 0.2.1-rc.2 | MIT; plugin-based agent runtime/SDKs; self-describes as experimental and unaudited | Primary repository docs and issue discussion; current fix status not established. No runtime validation. |
| [Agency Agents](https://github.com/msitarzewski/agency-agents) | `main`, 2026-12-08; SHA not exposed | MIT; Markdown agent definitions and conversion/install scripts | Primary repository; prompt claims are not independently validated engineering performance. |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything), [license](https://github.com/HKUDS/CLI-Anything/blob/main/LICENSE) | `main`, viewed 2026-12-08; SHA not exposed | Apache-2.0; methodology/generation for application CLIs | Primary repo; only individual advertised harnesses are candidates; no generated adapter executed. |
| [Ollama API](https://github.com/ollama/ollama/blob/main/docs/api.md), [local/cloud docs](https://github.com/ollama/ollama/blob/main/docs/cloud.mdx) | `main`, 2026-12-08; SHA not exposed | Runtime/API for local models; some cloud routes also exist | Primary project docs; model weights have independent licenses and hardware-specific resource needs. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `master`, viewed 2026-12-08 | MIT project; local inference on supported hardware | Primary project; per-model license/quality and hardware not audited. |
| [SQLite](https://sqlite.org/about.html), [when to use](https://www.sqlite.org/whentouse.html) | Official docs served 2026-12-08 | Public-domain dedication; embedded, transactional, local DB | Primary docs; multiple networked writers favor client/server DB. |
| [PostgreSQL](https://www.postgresql.org/about/licence/), [transactions](https://www.postgresql.org/docs/current/transaction-iso.html) | Current official docs served 2026-12-08 | PostgreSQL License; server database/transaction isolation | Primary docs; requires service operations, backup, upgrades and access control. |
| [FreeCAD API](https://www.freecad.org/api/), [license](https://www.freecad.org/download/) | Docs generated from branch `docs`, commit shown 2022; app status as 2026-12-08 | LGPL-2.0-or-later; C++ core with extensive Python access | Primary project docs; scripting compatibility varies by version/workbench. |
| [QGIS PyQGIS cookbook](https://docs.qgis.org/4.4/en/docs/pyqgis_developer_cookbook/), [license](https://github.com/qgis/QGIS) | QGIS docs 4.4 served 2026-12-08 | GPL-2.0-or-later; PyQGIS/processing APIs | Primary docs; plugin/runtime dependencies and GPL obligations require review. |
| [LibreOffice UNO SDK](https://api.libreoffice.org/), [CLI params](https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html), [license](https://www.libreoffice.org/licenses/) | SDK 26.8 docs served 2026-12-08 | MPL-2.0 product with many third-party licenses; UNO/Python bindings/headless mode | Primary docs; isolate office process/profile and review content parsing attack surface. |
| [MATLAB Engine API](https://www.mathworks.com/help/matlab/matlab_external/get-started-with-matlab-engine-for-python.html), [limitations](https://www.mathworks.com/help/matlab/matlab_external/limitations-to-the-matlab-engine-for-python.html) | MathWorks R2026b docs | Proprietary product and release-compatible Python API; requires installed MATLAB | Primary vendor docs; license costs, supported Python, deployment rights are constraints. |
| [AutoCAD .NET API](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-DevGuide-Managed/files/GUID-390A47DB-77AF-433A-994C-2AFBBE9996AE.htm) | Autodesk docs 2026 | Proprietary AutoCAD; .NET/ActiveX/ObjectARX APIs | Primary vendor docs; OS/product/license/version specifics need review. |
| [DIgSILENT scripting](https://www.digsilent.de/en/scripting-and-automation.html) | Official page served 2026-12-08 | Proprietary PowerFactory; Python, DPL and C++ API; licensed modules | Primary vendor docs; license/module/version/hardware are project-specific. |
| [OpenDSS API](https://opendss.epri.com/COMInterface.html), [Python APIs](https://github.com/dss-extensions/dss-extensions/blob/main/docs/python_apis.md) | Official docs/current repo served 2026-12-08 | Official COM plus third-party compatible Python engines with differing platforms/extensions | EPRI/DSS-Extensions sources; implementation and feature parity must be distinguished. |
| [ATPDraw documentation](https://www.atpdraw.net/help7/html_what_is_atpdraw.html), [run integration](https://www.atpdraw.net/help/run_atp_from_atpdraw.htm) | Official help pages served 2026-12-08 | GUI preprocessor, configured external ATP solver command; licensing depends on solver distribution | Official user docs; documented CLI support mainly opens circuit files/launches configured solver, not a general stable automation API. |
| [OWASP ASVS](https://asvs.owasp.org/), [OWASP GenAI risks](https://genai.owasp.org/glossary/prompt-injection/) | ASVS 5.0.0; OWASP page served 2026-12-08 | Security verification guidance | Primary project sources; use as input to a scoped test plan, not as certification. |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | W3C Recommendation; errata page updated 2026-12-03 | Accessibility requirements | Primary normative source; choose and test a conformance target. |
| [Colombia Law 1581 of 2012](https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php/norma.php?i=49981) | Official legal text | Personal data protection law | Primary source; applicability, regulations, transfers and obligations require qualified legal review. |

Additional primary application documents consulted on 2026-12-08: Autodesk Revit API 2026; GNU Octave 11.1 command options; LibreCAD 2.2 command-line documentation and its GPLv2 license file; IfcOpenShell 0.9.0post1 Python documentation/repository license; current official Bonsai extension listing; current KiCad IPC Python API documentation and source license summary; Microsoft Office Scripts documentation; and the LaTeX Project Public License pages. These are documentation observations only; exact binaries/commits, host-app versions, API availability and redistribution obligations must be pinned and rechecked before any adapter decision. Links are in the tool integration matrix.

The repository's `main` HEAD was locally verified as `9d1f56a` (2026-12-08), with clean worktree at audit start. External source revisions listed as branch tips require pinning before adoption.

## 3. Language and scientific computation

### Python (approved primary language direction; details proposed)

**Pros:** directly fits the scientific ecosystem and `pvlib-python`; convenient local scripting/application development; one runtime can support domain logic, data processing, tests and adapters. Python itself uses PSF licensing; package licenses vary. NumPy/SciPy/pandas/pvlib are BSD-family; Pydantic is MIT. These permissive dependencies are compatible in principle with distributing an Apache-2.0 ElectriForge application, subject to exact notices/transitive inventory.

**Risks/costs:** dynamic behavior, packaging/native wheels, dependency supply chain, data coercion and time-series semantics. It does not guarantee numerical accuracy or safety. Use explicit typing, validation, version locks/hashes, reproducible environments, small dependency set and independent numerical tests. RAM/time costs scale with input arrays and selected models; no actual profile or hardware benchmark exists.

**Adoption stage:** DI-001 approves Python-first. Select supported version/source layout/build tooling in M0; do not install packages until separately authorized.

### NumPy, pandas, SciPy, pvlib

- **NumPy:** array primitives and numerical operations, modified BSD. Prefer for controlled vectorized computation; do not let array coercion obscure units or missing-value state.
- **pandas:** time-indexed and tabular processing, BSD-family. Useful for import/alignment/report preparation. Risks include implicit timezone/index/conversion behavior and memory copies; wrap it behind explicit validated domain contracts.
- **SciPy:** numerical algorithms/optimization, modified BSD. Add only where a selected, reviewed method requires it; broad inclusion up front increases footprint and maintenance.
- **pvlib-python:** PV modeling modules, BSD-3-Clause, depends on NumPy/pandas/SciPy versions as declared by repository metadata. Strong candidate for research/implementation comparison, not a black-box authority. Pin model inputs and versions; independently check selected calculations and licensing/data-source terms.

### DI-002 scientific ecosystem review

The founder approved the ecosystem as a set of candidates to evaluate, not as an instruction to install every package. License labels below reflect upstream project declarations known/documented during this review; exact release metadata, bundled components and transitive licenses must be rechecked for the chosen version before installation/distribution.

| Candidate | Likely role | License family declared upstream | Initial-stage recommendation / trade-off |
|---|---|---|---|
| [NumPy](https://github.com/numpy/numpy) | Arrays, vectorized numeric operations | BSD-3-Clause | Foundation candidate; retain explicit units and missing-data contracts outside arrays. |
| [SciPy](https://github.com/scipy/scipy) | Numerical algorithms, optimization/statistics | BSD-3-Clause | Add only for an approved method; broad surface and native binaries add maintenance. |
| [pandas](https://github.com/pandas-dev/pandas) | Tabular/time-series import and alignment | BSD-3-Clause | Conditional; convenient but memory/coercion/timezone semantics need controlled boundary. |
| [SymPy](https://github.com/sympy/sympy) | Symbolic algebra, formula derivation | BSD-3-Clause | Research/verification tool, not necessarily runtime dependency. |
| [Pint](https://github.com/hgrecco/pint) | Unit-aware quantities/conversion | BSD-3-Clause | Prototype before adoption; strong dimensional help but requires serialization/conversion policy. |
| [Pydantic](https://github.com/pydantic/pydantic) | Runtime parsing/schema validation | MIT | Candidate at trust boundaries; not physical truth, and avoid duplicate domain constraints. |
| [Matplotlib](https://github.com/matplotlib/matplotlib) | Static scientific plots | Matplotlib license (PSF-derived plus notices) | Candidate for local report figures; confirm notices/transitives. |
| [Plotly.py](https://github.com/plotly/plotly.py) | Interactive plots | MIT for core; distribution/renderer details vary | Later UI candidate; overlaps with frontend visualization and may affect offline/privacy/asset packaging. |
| [NetworkX](https://github.com/networkx/networkx) | Graph algorithms | BSD-3-Clause | Defer until dependency graph needs exceed standard-library DAG primitives. |
| [pvlib-python](https://github.com/pvlib/pvlib-python) | PV performance models | BSD-3-Clause | Key method candidate for M2/M3, with independently checked methods and versioned inputs. |
| [pandapower](https://github.com/e2nIEE/pandapower) | Power-system analysis | BSD-3-Clause | Later grid/power studies; unnecessary for bounded energy balance. |
| [PyPSA](https://github.com/PyPSA/PyPSA) | Energy-system/network optimization | MIT | Later system planning; model scope/data complexity too broad for initial PV assessment. |
| [Pyomo](https://github.com/Pyomo/pyomo) | Algebraic optimization modeling | BSD-3-Clause | Later optimization; solver licenses and solver binaries are separately governed. |
| [CVXPY](https://github.com/cvxpy/cvxpy) | Convex optimization modeling | Apache-2.0 | Later constrained optimization; solver choice/license remains separate. |
| [statsmodels](https://github.com/statsmodels/statsmodels) | Statistical models/time-series analysis | BSD-3-Clause | Add only for a defined estimation/uncertainty task; not needed for deterministic balance. |
| [Shapely](https://github.com/shapely/shapely) | Planar geometry | BSD-3-Clause | Later roof/site geometry; invalid geometry/CRS need explicit validation. |
| [pyproj](https://github.com/pyproj4/pyproj) | Coordinate reference transformations | MIT | Pair with geospatial requirements; datum/grid data and external data rights need review. |

Selection should score requirement fit, independent scientific evidence, license compatibility, supported Python versions/platforms, release/maintenance health, dependency depth, binary footprint, security history, reproducibility, hardware impact and total operating cost. Do not put a library in the base install solely because it is in DI-002. In M0, define the candidate evaluation and compatibility matrix; installation and runtime PoCs require separate authorization.

### Typed input and units

Pydantic (MIT) can parse and validate boundary schemas and generate JSON Schema; its own docs distinguish schema validation from broader truth, and coercion must be configured carefully. A lightweight dataclass + explicit validation is an alternative with fewer dependencies but more hand-written schema/error work. Pint can represent/conversion-check physical quantities, but adds complexity and exact package licensing/version should be confirmed; alternatively use canonical unit identifiers plus explicit conversions at boundaries. Recommendation: typed boundary schemas first; unit library only after a narrow prototype demonstrates benefit and acceptable performance/serialization.

### Julia, Rust, C++

| Alternative | Benefits | Costs/risks | Recommendation |
|---|---|---|---|
| Julia (MIT) | Scientific/numerical focus, performance and multiple dispatch | Smaller electrical engineering integration pool; second ecosystem/runtime; compilation/package/network profile | Defer; reconsider for measured performance or method ecosystem gap. |
| Rust (MIT/Apache-2.0 ecosystem) | Strong memory/thread safety, high performance, useful for hardened isolated utility | More implementation/FFI complexity; less direct `pvlib` integration; second language doubles skill/build/release burden | Defer to a proven hotspot or security-critical native boundary. |
| C++ (toolchain/runtime licenses vary; GCC compiler is GPL, but compiler output licensing is a separate legal issue) | Mature numerical and simulation ecosystems; performance | Memory safety/toolchain/ABI burden and integration cost | Do not use for initial application core. Integrate an external solver if a justified need emerges. |

One primary language reduces packaging, skill, testing, and contribution costs. Python-first is approved; whether M1/M2 use Python exclusively remains an implementation proposal. The local interpreter responds as Python 3.14.3, but that local observation is not a project compatibility commitment.

### M0 focused Python technology-readiness assessment

**Status:** This section records the M0 technical baseline approved by the founder on 2026-12-08 and the local M0 verification. It does not approve future runtime/scientific dependencies or establish product readiness. Python-first is approved by DI-001; the M0 target range and tool configuration below are implemented for the foundation, with support limited to verified evidence recorded in `project-management/M0_ACCEPTANCE.md`.

#### Supported Python range

The approved M0 project declaration is `requires-python = ">=3.12,<3.15"`, with Python 3.14.3 as the preferred local interpreter candidate. Do not claim runtime support for Python 3.12/3.13 or other platforms until tested. Do not claim Python 3.15 support until the selected scientific stack publishes compatible releases and ElectriForge verifies it. As of the research date, Python 3.12 remains in security-fix support through October 2028; 3.13 through October 2029; and 3.14 through October 2030. Current NumPy 2.5 supports 3.12–3.14, while SciPy 1.17 documents Python 3.11–3.14. Current pvlib metadata declares Python `>=3.11` and minimum NumPy/pandas/SciPy versions; this is upstream metadata compatibility, not tested ElectriForge compatibility. [Python version lifecycle](https://devguide.python.org/versions/), [NumPy 2.5 release notes](https://numpy.org/doc/stable/release/2.5.0-notes.html), [SciPy 1.17 release notes](https://docs.scipy.org/doc/scipy/release/1.17.0-notes.html), [pvlib project metadata](https://github.com/pvlib/pvlib-python/blob/main/pyproject.toml).

Alternative A, `>=3.12,<3.15`, prioritizes a current and supportable scientific runtime, with three interpreter versions to verify. Alternative B, `>=3.13,<3.15`, reduces the compatibility matrix and avoids supporting the oldest candidate, but shortens the user compatibility range and leaves out Python 3.12 environments. Supporting `<3.16` now would be premature because the present scientific stack evidence does not establish 3.15 compatibility. In all cases, support also depends on OS/architecture wheels, selected transitive dependencies, and CI coverage; declaring a range alone does not prove it.

#### Scientific package compatibility and initial scope

| Candidate | Readiness evidence | M0 recommendation |
|---|---|---|
| NumPy | Current 2.5 release states Python 3.12–3.14 support; modified BSD license | Core numeric candidate for a later approved calculation capability. |
| pandas | Current 3.1 documentation gives NumPy 2.0.2+ and python-dateutil 2.9.0+ as required dependencies; upstream publishes its own platform/version support policy | Add only if structured time-series ingestion/alignment is selected; define timezone, missing-data, and precision semantics outside implicit dataframe behavior. |
| SciPy | Current 1.17 release supports Python 3.11–3.14 and NumPy >=1.26.4; modified BSD | Do not include in the minimal environment until a selected method uses it. If selected with NumPy 2.x, resolve the complete constraints together. |
| pvlib | Current repository metadata declares Python >=3.11, NumPy >=1.23.2, pandas >=1.5, SciPy >=1.9.2, plus pytz, requests, h5py, tzdata; BSD-3-Clause | Keep as a focused PV method candidate for M2/M3. Its larger mandatory dependency set makes it inappropriate for a generic M0 base environment; assess required features and all transitive/platform artifacts first. |
| Pydantic / Pint | Shape/schema validation and unit-aware quantity candidates, respectively; neither establishes physical truth | Defer both until boundary-contract and unit prototypes establish need. A standard-library dataclass plus explicit validation is the lower-dependency alternative; canonical unit identifiers and checked conversions are the alternative to a runtime unit library. |

Compatibility claims for scientific candidates above are upstream declarations or documentation; they are not installed or validated in ElectriForge. The M0 development tool lock was resolved, installed and tested on Windows x64 CPython 3.14.3 only. Prefer a small base dependency group and explicit optional groups for domain-specific capabilities. Do not install the full DI-002 ecosystem.

#### Dependency management, testing, and quality tools

| Concern | Preferred proposal | Alternative and trade-off |
|---|---|---|
| Project metadata, environment, lock | `pyproject.toml` plus `uv` and a committed `uv.lock`; pin/document the `uv` tool version separately. uv documents a cross-platform resolution, exact locked distributions, and `--locked` checks. Its lock format is uv-specific, although export to standardized `pylock.toml` is documented. uv is MIT OR Apache-2.0. | `venv` + pip + pip-tools (BSD-3-Clause) is narrower and uses familiar Python packaging primitives, but project metadata and environment operations are split across tools. Poetry provides integrated metadata/locking, but adds a tool-specific workflow. A requirements file alone is insufficient as the only project metadata and does not by itself specify a reproducible interpreter/platform contract. [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/), [uv project layout](https://docs.astral.sh/uv/concepts/projects/layout/), [pip-tools](https://github.com/jazzband/pip-tools). |
| Tests | pytest (MIT) for examples, unit/integration tests; add Hypothesis (MPL-2.0) for invariant/property tests once deterministic calculation contracts exist. | `unittest` ships with Python and minimizes dependencies, but property-based generation and test reporting require more custom work. Never treat coverage as correctness. [pytest license](https://github.com/pytest-dev/pytest/blob/main/LICENSE), [Hypothesis license](https://github.com/HypothesisWorks/hypothesis/blob/master/LICENSE.txt). |
| Lint/format | Ruff (MIT) as a single fast lint/format tool after version and policy review. | Separate Flake8 plus Black is established but overlaps tool responsibilities and increases configuration/update burden. [Ruff repository](https://github.com/astral-sh/ruff). |
| Static typing | Choose one of mypy (MIT) or Pyright (MIT) after evaluating contributor/editor workflow; begin at public module boundaries. | Running both by default duplicates findings and configuration. Runtime validation is still required for user/file/model inputs. [mypy license](https://github.com/python/mypy/blob/master/LICENSE), [Pyright license](https://github.com/microsoft/pyright/blob/main/LICENSE). |
| Security/license review | Before the first package selection, define a local lockfile audit and notice/SBOM review; consider pip-audit (Apache-2.0) for known Python advisories. Pin and review any CI actions by immutable SHA only after CI authorization. | No scanner catches all malicious packages, license obligations, or unknown vulnerabilities; manual transitive review and update ownership remain necessary. [pip-audit](https://github.com/pypa/pip-audit). |

The M0 development baseline uses pytest, Ruff, mypy and uv. Exact direct constraints and resolved transitives are recorded in `pyproject.toml`, `uv.lock` and `project-management/M0_ACCEPTANCE.md`. Hypothesis, scientific runtime packages and separate audit/SBOM packages remain deferred. A later first runtime calculation group may begin with NumPy if required; pandas and pvlib should be added only when an approved workflow needs them. SciPy should remain optional. Reassess exact versions, licenses, artifact provenance, hashes and platform support before later dependency changes.

#### Reproducibility and local execution controls

- Declare the supported Python range and an exact development interpreter in project metadata/configuration; do not confuse a developer's installed patch version with supported range.
- Commit the selected lockfile and fail CI on lock drift (`uv lock --check` or equivalent). Regenerate only through reviewed dependency changes; do not manually edit generated locks.
- Record operating system, architecture, Python version, package lock digest, calculation-method/version, input dataset revision, timezone/database assumptions, and deterministic settings with each engineering result.
- Test the claimed OS/Python matrix. Prefer published wheels for routine developer installs; source builds of compiled numeric packages add compiler/BLAS variability and maintenance burden.
- Keep environments isolated and project-local; do not mutate system Python. Do not allow package installation or lock resolution to execute during normal application operations.
- For offline reproducibility, document cache/artifact acquisition and verify hashes. A lockfile supports repeatable resolution but cannot guarantee package availability, bitwise-identical floating-point outputs across hardware/BLAS, or scientific validity.
- Establish scheduled dependency updates, vulnerability triage, license review, and a named maintainer before release; preserve historical lockfiles/metadata for result replay.

#### M0 decision status

| Decision | Recommendation | Approval/status |
|---|---|---|
| Supported Python versions | Declare `>=3.12,<3.15`; preferred local interpreter 3.14.3 | Founder-approved M0 target. Executed only on Windows x64 CPython 3.14.3; full range not runtime-verified. |
| Dependency manager and lock | uv project workflow, `pyproject.toml`, committed `uv.lock` | Founder-approved baseline; uv 0.13.7 used, locked reinstall and lock check passed. |
| Minimal test/quality tools | pytest, Ruff, mypy; introduce Hypothesis with justified scientific properties | Installed and passed M0 checks; Hypothesis deferred. |
| Initial scientific dependencies | Requirement-driven; NumPy candidate first, pandas/pvlib only for approved PV workflow, SciPy only when needed | No package set approved. |
| Build backend and runtime architecture | M0 virtual project uses `package = false`; no build backend | M0 does not build/distribute a package. Reassess when a concrete application/distribution use case is authorized. |

## 4. Application and AI orchestration

### Lightweight application-controlled loop (preferred initial approach)

Implement an explicit finite set of steps and typed state in the application: interpret -> propose plan -> validate proposal -> ask user -> invoke approved use case -> verify -> document. Keep each transition observable and persist project changes through project use cases. This minimizes framework lock-in and permits exact authorization. Risks: ElectriForge must own retries, cancellation, checkpointing, provider quirks and observability; keep the initial graph small.

### Explicit state machine

Represent allowed states/transitions and approval gates with a small state-machine abstraction or plain typed transition functions. Helps auditable workflow/failure paths; risks premature abstraction. Use once the flow has branching, resumability or durable approvals that justify it; keep domain state separate.

### LangGraph

LangGraph docs provide checkpointed thread state and human interrupts, and package license is MIT. Pros: mature graph/persistence patterns and pause/resume. Risks: another state model/checkpointer/dependencies, thread memory can be confused with DT-005 project truth, interruptions require idempotent side effects and still need application-owned authorization. **Recommendation:** research candidate for later POC if the simple loop’s lifecycle is inadequate, not a first dependency.

### DeepSeek Harness and Agency Agents

DSH's plugin runtime offers broad lifecycle/tool/session capabilities but its own SAFETY.md says experimental, unaudited and not production-ready; security issue remediation remains unresolved in this review. Do not adopt as runtime; use architectural reference only. Agency Agents (MIT) may be manually adapted as prompts; no prompt establishes validated engineering capability. Compare prompt workflow against baseline and preserve attribution.

### Provider interfaces and model behavior

Use an ElectriForge-owned provider port for structured requests/responses, streaming/cancel, token/resource/error reporting, model ID, capability declaration and data-egress metadata. Implement an adapter per provider and maintain provider-specific behavior tests. OpenAI-compatible API does not guarantee tool-call, JSON schema, context, safety, reasoning or error parity.

Local execution (Ollama or llama.cpp) can reduce data transfer and recurring API fees, but requires model-specific RAM/VRAM, disk, latency, power and maintenance. Quantization changes output quality and tool behavior; open weights still have individual license and acceptable-use terms. API providers may need little local hardware but introduce network, privacy, rate limits and variable/paid use; never assume free tiers. Hybrid mode gives user choice but increases settings, test matrix and disclosure burden. Start with mock provider and one chosen target only after budget/privacy decision; add second provider in a swap test. Do not activate paid service now.

## 5. Persistence and artifacts

| Option | Advantages | Disadvantages / risks | Stage |
|---|---|---|---|
| Structured JSON/YAML files only | Human readable, easy export/versioning, no server | Transaction/migration/concurrent-write complexity; large time series and referential integrity awkward | Use for export/import and simple configs, not the only authoritative store once edits/approvals/dependencies interact. |
| SQLite (public domain) | Embedded, transactional, portable local file, no server/admin, suitable local-first project store | Single writer; direct network-filesystem/multi-machine concurrent access unsuitable; file backup/encryption/access handling remains app responsibility | Preferred initial persistence candidate for local single-user after schema/backup review. Store large artifacts separately with hashes. |
| PostgreSQL (PostgreSQL License) | Client/server concurrency, transactions, constraints, multi-user extension path | Service deployment, backup/upgrades/monitoring/network security; operating cost and more operations | Future remote/multi-user only when requirement and budget justify. Do not provision now. |

The persistence port should expose project/revision transactions, artifact references, graph updates and audit events; session logs remain separate. Use migrations, immutable revisions and tested backup/restore. Do not persist model-generated text as an approved numeric fact without extraction review.

## 6. Presentation options

| Option | Trade-off | Proposal |
|---|---|---|
| CLI | Cheapest/simple local development; poor discoverability for project artifacts and accessible approval workflows | Useful early developer interface and debugging surface, not necessarily the final user experience. |
| Local web app | Aligns local-first with later remote browser model; cross-platform; browser security/session boundary must be designed even on loopback | Preferred user-facing candidate after core use cases are known. Framework undecided. |
| Desktop application | Integrates local files/offline; packaging, updates, OS permissions and large distribution footprint | Defer unless local application integration demands it. |
| Streamlit/Gradio or similar | Rapid Python UI and demos | Useful throwaway research prototypes; may couple domain/backend/UI and require framework-specific state/security, so not recommended as committed architecture without boundary proof. |
| TypeScript SPA + Python API | Clear frontend/backend separation; richer web UX | Additional language/build/test toolchain and local service operations; use only if demonstrated UI complexity warrants. |

Accessibility: use WCAG 2.2 as a reference; select a conformance target and test keyboard access, focus, contrast, zoom, semantics, errors, timeouts and screen-reader operation. Do not declare conformance from a palette check.

## 7. Application/tool integration strategy

Apply DT-008 in this order: scientific library -> official API -> documented CLI -> custom adapter -> GUI automation only if justified. Every adapter receives typed input and emits typed output plus software/version/exit diagnostics; run with least privileges and bounded workspace/network/time/resources. CLI-Anything may help generate consistency, tests and docs for a specific adapter, but must be reviewed and owned by ElectriForge.

| Application | Documented automation candidates | License/cost/compatibility notes | Recommendation |
|---|---|---|---|
| FreeCAD | Python API and scripting; CLI-Anything harness reported in prior research | FreeCAD LGPL-2.0-or-later; add-ons have own licenses; version/workbench compatibility varies | Prefer native Python API for deliberate CAD functions; CLI wrapper for narrow user-facing actions. Not needed for energy-only demo. |
| QGIS | PyQGIS, processing APIs and `qgis_process`; CLI-Anything harness reported | GPL-2.0-or-later; plugin/license obligations; GIS runtime paths are platform-specific | Integrate only for geospatial/site workflows later; compare API/CLI before generated harness. |
| LibreOffice | UNO API with Python binding, documented `--headless`/remote API | MPL-2.0 product with many other licenses; headless process/profile must be isolated | Relevant for report/spreadsheet output; first prefer native document generation or direct ODF/CSV; use UNO only when document fidelity/automation needs it. |
| MATLAB | Official MATLAB Engine API for Python, same-machine and release/Python compatibility constraints | Proprietary licensed MATLAB required; engine/data transfer limits and license cost; no zero-cost assumption | Optional adapter where a user-authorized MATLAB method/project exists; never a mandatory dependency. |
| AutoCAD | Official .NET API, ActiveX/COM, ObjectARX; platform/product constraints vary | Proprietary and likely paid; APIs and plugin signing/deployment need vendor review | Defer; no dedicated CLI-Anything adapter evidence from previous review. Prefer official API if user license and need exist. |
| [Revit](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-API/files/Revit_API_Developers_Guide/Introduction/Getting_Started/Revit_API_Revit_API_Developers_Guide_Introduction_Getting_Started_Using_the_Autodesk_Revit_API_html.html) | Official .NET API and SDK/add-in model | Proprietary Autodesk application/API; requires compatible installed Revit and release-specific SDK | BIM/MEP artifact use only; defer until PV scope needs it, never a mandatory dependency. |
| [LibreCAD](https://docs.librecad.org/en/latest/guides/cmdline.html) | GUI command line and command-file input; structured DXF interchange | GPL-2.0; command interface is interactive and not a fully documented general automation API | Prefer direct DXF library/file exchange for narrow operations; GUI automation only after safety and artifact tests. |
| [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | C++/Python IFC APIs, CLI tools; supports IFC parsing/authoring workflows | LGPL-3.0-or-later for library components; bundled ecosystem includes separately licensed components | Strong openBIM interoperability candidate for future; check component license and IFC schema/profile for each adapter. |
| [Bonsai](https://extensions.blender.org/add-ons/bonsai/) (Blender add-on) | Python-enabled IFC authoring workflow built on Blender/IfcOpenShell | GPL-3.0-or-later; Blender and add-on release/API compatibility apply | Optional BIM authoring path; assess copyleft integration model and substantial model/artifact test burden. |
| [GNU Octave](https://docs.octave.org/interpreter/Command-Line-Options.html) | M-language scripts and CLI execution, with MATLAB-oriented compatibility | GPL-3.0-or-later; compatibility is not full MATLAB parity | Potential zero-license-cost numerical alternative for user-provided scripts; do not add a second runtime unless a concrete validated need justifies it. |
| DIgSILENT PowerFactory | Official Python/DPL and C++ application APIs, version/module/license dependent | Proprietary, licensed modules can affect method availability and costs | Future power-system specialization only. Keep generated scripts under human review; no unsupported universal API assumptions. |
| ATPDraw / ATP | ATPDraw opens files and invokes configured external ATP solver command; GUI preprocessor emits ATP input | Solver licensing/distribution and user setup vary; ATPDraw CLI is not a general API based on reviewed docs | Treat as later narrow integration, separate model authoring from solver invocation, verify authorized solver/version and output semantics. |
| OpenDSS (future power-system candidate) | EPRI documents COM; Python bindings include official COM and distinct community engines | Multiple implementations/platform support and API extension differences | Evaluate separately for distribution studies; pin implementation and compare compatibility. |
| MATPOWER (future power-system candidate) | MATLAB/Octave M-file functions; BSD-3-Clause from v5.1 onward | Requires MATLAB or compatible GNU Octave; case files have separate terms | Useful later for power flow/OPF reference or studies, irrelevant to first PV energy assessment. |
| [KiCad IPC Python API](https://docs.kicad.org/kicad-python/) | Officially maintained Python bindings to the KiCad IPC API | GPL-3.0-or-later for most application source; Python API/version and enabled IPC server constraints | Future electrical schematics/PCB specialization; versioned fixture tests and license boundary review required. |
| [Excel Office Scripts](https://learn.microsoft.com/en-us/office/dev/scripts/overview/excel) | Office Scripts API (TypeScript) and platform-dependent Office automation | Proprietary Microsoft 365/Office license and cloud-account/storage policies may apply; Power Automate requires business licensing | Prefer open file formats/CSV/ODS and validated import/export; Excel is optional for user-provided licensed installations. Avoid cloud scripts for private project data without explicit transfer approval. |
| [LaTeX](https://www.latex-project.org/get/) | Document build through TeX distribution command-line tools and source files | Core LaTeX uses LPPL; TeX distributions and packages include mixed licenses | Strong reproducible technical-report candidate; pin distribution/packages and treat generated PDF separately from engineering validation. |

Tooling and skill-discovery sources reviewed 2026-12-08: [uv repository license and metadata](https://github.com/astral-sh/uv) (current repository; local executable reported 0.13.7, built 2026-11-03, exact binary provenance not independently verified), [uv locking documentation](https://docs.astral.sh/uv/pip/compile/), and [Skill Issue catalog](https://skill-issue.in/) plus its [privacy policy](https://skill-issue.in/privacy) (policy dated 2026-10-13). Skill Issue has no single license covering catalog entries; each original skill governs. Catalog labels include “unverified”; the upstream repository is the source of truth.

Documented compatibility is not independently tested compatibility. The license of an application wrapper does not settle the application, solver, add-on, data or model license.

## 8. Testing, CI, dependencies and documentation

### Proposed development tools (not installed)

| Tool/practice | Role | License/maintenance notes | Recommendation |
|---|---|---|---|
| pytest | Unit/integration test runner | MIT; mature project | Adopt if Python approved. |
| Hypothesis | Property-based/adversarial input generation | Exact package license/version to confirm during selection; actively documented | Add for invariant/data contract tests, not as replacement for explicit cases. |
| Ruff | Lint/format Python | Confirm exact release license/package metadata before adoption; active official docs | Prefer one tool for routine lint/format if accepted. |
| mypy or pyright | Static type checking | Choose one and pin/configure gradually | Add at module boundaries; annotations do not validate runtime/user data. |
| [`uv`](https://github.com/astral-sh/uv) or `pip-tools` | Environment management and reproducible resolution | uv declares MIT OR Apache-2.0 and supports project lock/sync; supply chain and platform binaries still matter | Preferred candidate for one Python project workflow because it combines project metadata, resolution and locking; version 0.13.7 is already available on this machine. Do not install/sync packages until authorized; pin tool version, review license/artifact provenance and lock selected deps. `pip-tools` is simpler/narrower but requires a more explicit environment workflow. |
| GitHub Actions or another CI | Reproducible checks on PRs | Free quotas have limits and may change; code/metadata execution is supply-chain risk | Select only after repository hosting/quotas decision; pin actions by immutable SHA, minimize permissions, avoid secrets on untrusted PRs. |
| SBOM and vulnerability scanning | Dependency provenance/known vulnerability discovery | Tool/database coverage is incomplete; scanning can transfer metadata | Require an approved local/CI process and review findings. |
| Architecture boundary tests | Prevent domain importing adapters and policy bypass | Custom tests | Required with modular monolith. |
| Docs link/spelling checks | Catch broken refs and language drift | Lightweight CI | Run non-destructive check in this turn; external links need not be fetched in CI by default. |

Testing hierarchy: formula/units and analytical cases; property invariants; independent implementation/reference; adapter contract tests; project migration/restore; application workflow; permission/security adversarial suite; benchmark and usability/accessibility review. Tests can prove behavior against criteria, not certify a design.

## 9. Economic scenarios

No prices, usage quotas, hardware specifications or budgets were authorized or verified. Monetary values are therefore intentionally not fabricated.

| Scenario | Direct monetary drivers | Non-monetary/operational constraints |
|---|---|---|
| Fully local development/runtime | Existing hardware/software; no hosted AI charge if no paid provider; optional compute/storage upgrades | CPU/GPU/RAM/disk, power, model downloads, latency, model license, updates, backup and user support. Local is not cost-free. |
| Local computation + remote AI | API input/output tokens, possible egress or gateway; provider subscription/usage policy | Network, quota/rate/availability, privacy/data transfer, provider retention/training policy, model drift. Need explicit spend cap and consent. |
| Future single-user web operation | Domain/hosting/storage/backup/monitoring if hosted; API; support | Data processor/security operations, availability, TLS, patching, restore, logs. A local-hosted browser avoids some remote hosting but still needs security maintenance. |
| Future multi-user operation | Compute, database, object storage, network/egress, monitoring, backups, email/auth, AI per tenant, incident response | Tenant isolation, concurrency, abuse controls, regulatory/legal obligations, uptime and support. Operational costs dominate “free software.” |

Local LLM memory and speed depend on model size, quantization, context length, runtime and hardware. A small model may be affordable but fail structured planning/tool calls; a larger one may require GPU memory or run slowly on CPU. Measure quality and latency on the same task benchmark before hardware decisions. Remote models shift compute to vendor and data out of local boundary. Hybrid choice should be user-configurable and cost-visible. No service or spend is authorized.

## 10. Security/privacy and standards

Use `docs/SECURITY.md` as the threat model proposal. OWASP GenAI material highlights prompt injection and excessive agency; architectural response is capability separation and external policy enforcement, not prompt wording alone. OWASP ASVS can inform future web security requirements. WCAG 2.2 informs accessibility design. Colombian Law 1581 of 2012 is a primary legal source for review, not sufficient to conclude compliance. Applicability, subsequent regulations, international transfers and contractual duties need qualified legal advice.

## 11. Codex skills and specialist workflows

### Inventory inspected

Read-only discovery found local filesystem skills in `C:\Users\lenovo\.codex\skills` and `C:\Users\lenovo\.agents\skills`. Relevant possibilities include `webapp-testing`, `frontend-design`, `responsive-design`, `testing-for-xss-vulnerabilities`, `cli-hub-meta-skill`, `impeccable`, `agents-sdk`, and `sandbox-stable`. Most installed `.agents` skills focus Cloudflare/Supabase/Vercel-specific technologies not approved for ElectriForge; do not apply them absent a matching approved stack. The public [Skill Issue catalog](https://skill-issue.in/) is a discovery index, not a trust authority: it links upstream skills and visibly labels some listings “unverified”; inspect the original repository, exact revision, license, scripts and permissions before use. Its privacy page says browsing needs no account, while favorites require account data; account creation is unnecessary for discovery. No package/skill instructions were executed or installed. Local skill manifests were enumerated but not all contents, provenance, licenses and version sources were audited, so availability is not an adoption recommendation.

### Recommended staged skill use

| Workflow/skill | Source and purpose | Permission/risk | Stage |
|---|---|---|---|
| Architecture reviewer | Hand-curated Agency Agents-style role; map DT -> requirement -> boundary and challenge overengineering | Read-only docs/code context; external definitions treated as untrusted; MIT notices if copied | M0/M1, after manually reviewing exact source/version |
| Scientific computation reviewer | Custom prompt/checklist based on units, domain ranges, independent methods, uncertainty; not Agency role competence | Read-only test/data artifacts; no external side effects | M0/M2; human review required |
| Security reviewer | Existing installed `testing-for-xss-vulnerabilities` only if web stack chosen; OWASP ASVS threat checklist | Penetration-testing workflow requires explicit scope and safe target; do not run on production without permission | Web design/security gates |
| Test engineer | `webapp-testing` only after a local UI exists; pytest/Hypothesis as project dev dependencies after approval | Browser can interact/change test environment; isolate fixtures; never send real data | M1+ |
| UX/accessibility reviewer | Installed `frontend-design`, `responsive-design` and possibly `impeccable` only when designing UI; WCAG 2.2 review | Read-only/design unless implementation separately authorized; assess skill instructions/provenance before use | UI milestone |
| Technical researcher/documenter | Curated source/citation and documentation checklist; no need to install broad agent catalogue | Treat websites and retrieved specs as untrusted evidence | M0 onward |
| CLI/tool evaluator | CLI-Anything methodology plus native API comparison | Generator/scripts can execute code, write files; audit before isolated experiment approval | Specific external adapter milestone |

For every external skill, record repository/revision, owner, license, release and maintenance signals, contents/permissions, network/data behavior, dependencies and value. Do not copy instructions that conflict with AGENTS.md/DTs. Agency Agents remains selective manual adaptation only; no skill installations are proposed for approval now.

## 12. Proof-of-concept experiments (future, each needs approval)

1. **Data contract/calculation benchmark:** pure transparent interval balance and input validation on synthetic cases. Acceptance values/tolerances preapproved; independent reference not sharing implementation.
2. **Python method study:** compare selected pvlib method(s), analytical cases and an independent established software reference for a fixed synthetic/authorized case; record version, boundaries, error and uncertainty.
3. **Agent loop comparison:** generic single-model baseline vs small logical role prompts vs simple state-machine plan. Use blinded task rubric for missing-data detection, tool choice, uncertainty, and refusal. No claims of electrical competence from role prompt.
4. **Provider substitution:** mock provider, one local candidate and one remote candidate only after approved data policy; compare schema adherence, tool-call errors, repeatability, latency, memory/token costs and data egress. No credentials/real data in preliminary security test.
5. **Storage portability:** SQLite-backed project revisions and artifact references, export/import, crash recovery and migration; only consider PostgreSQL if measured concurrency requirement emerges.
6. **One external tool adapter:** choose only a user-visible need; compare native API, documented CLI and CLI-Anything-generated wrapper; audit code/dependencies and isolate files/network; test permission denial and exact output artifacts.
7. **Security red-team harness:** in disposable environment, test prompt injection, path traversal/symlinks, forged approval, cross-project read, credential visibility, network egress and resource limits before any untrusted tool/model execution.

None of these experiments was performed during this documentation phase.

## 13. Decision register and implementation readiness

### Approved

DT-001–DT-010 and DI-001–DI-012 in `DECISIONS.md`; M0 only is currently authorized. Python-first, broad scientific candidate ecosystem, SQLite/local artifacts, local browser workspace and USD 0 are approved directions/constraints. English repository docs required by DC-026; English source conventions extend that policy.

### Proposed for founder review

- Python supported-version range, packaging/build backend and exact initial package set from the DI-002 candidate ecosystem.
- NumPy/pandas/pvlib/Pydantic as candidates, with SciPy/Pint and the other DI-002 libraries selected only against use cases.
- SQLite/local artifact schema, file formats, encryption, backup and restore details.
- Application-owned single-agent loop with explicit state transitions; no initial LangGraph or DSH runtime.
- Local browser workspace as approved direction; exact UI framework and security mechanism open.
- OS-enforced isolated execution, typed tools and denied network by default.
- Model-provider adapter contract; one provider at a time; no required API spend.
- M0–M7 sequence and bounded energy-balance demonstration proposal.
- Project-management record structure and status vocabulary, subject to founder review of M0 evidence.
- WCAG 2.2-informed accessibility target; exact conformance level open.

### Rejected/deferred alternatives

- **Early microservices/distributed agent processes:** reject for initial stage under DT-009/DT-007; operational complexity before evidence.
- **DeepSeek Harness as current runtime:** defer/reject current adoption due self-described experimental unaudited state and unresolved public security report.
- **Large dynamic plugin marketplace:** defer under DT-009/DT-010; supply-chain and permission surface without initial demonstrated need.
- **Prompt-only engineering specialists as validators:** reject; prompts do not independently verify calculations or confer professional competence.
- **Arbitrary shell/filesystem/network for model:** reject by default; narrow typed operations and OS policy required.
- **MATLAB/AutoCAD/PowerFactory mandatory dependencies:** reject as initial requirements due proprietary licensing/platform/module costs; allow optional adapters for authorized user environments later.
- **Julia/Rust/C++ as initial second language:** defer unless benchmarked performance, library or security requirement justifies extra toolchain.
- **Cloud/multi-tenant platform in initial milestone:** defer until privacy, operational ownership, cost and multi-user authorization are approved.

### Open decisions ranked by implementation impact

**P0 — blocks implementation scope:** exact first PV workflow, system boundary and model complexity; supported Python version/initial package set; local-vs-remote provider/data policy; execution isolation mechanism and authorized tool classes; numerical benchmark reference/tolerances; founder M0 acceptance and bounded M1 authorization.

**P1 — blocks public/credible engineering claims:** Colombian normative sources/editions and rights; qualified reviewer roles; privacy/legal processing and retention; provider terms and international transfers; vulnerability response; license for original documentation; target accessibility criterion; backup/export/deletion guarantees.

**P2 — progressive:** multi-user identity and PostgreSQL, external CAD/GIS/simulation tools, regulatory packs beyond initial scope, specialist independent agents, collective learning, cost model/business support, deployment platform; developer hardware and calendar capacity needed for model/schedule estimates.

## 14. Unresolved risks and limitations

- No exact external project SHA recorded for multiple branch-tip reviews; re-pin before adoption.
- No runtime installation, security reproduction or performance/resource measurement performed.
- Model capability, licensing, API pricing/quotas and local hardware fit remain untested.
- Numerical PV method, weather/demand data quality and uncertainty budget remain open.
- Specific Colombian regulatory edition/applicability not researched in this design report; legal and qualified engineering review required.
- Original document license, brand clearance, contribution/legal governance, and professional liability posture remain open.
- CI quotas, free tiers and commercial terms can change; verify when a decision is made.
- Architecture documentation cannot establish security controls; implementation and independent security testing are required before protected features are enabled.

## 15. M0 technical closure selection

**Authority:** Founder-approved M0 Technical Closure Authorization dated 2026-12-08. This section defines only the M0 local development foundation; it does not approve M1 functionality or scientific runtime dependencies.

### Selected M0 toolchain

| Component | M0 selection | Reason and boundary |
|---|---|---|
| Interpreter target | `>=3.12,<3.15`; prefer installed CPython 3.14.3 locally; declare `.python-version` as `3.14.3` | Target range is approved, not a support claim. This host has 3.14.3; 3.12/3.13 execution remains unverified. Do not alter system-wide interpreters. |
| Project and lock | `pyproject.toml`, uv 0.13.7 already available, committed `uv.lock` | Approved tools; universal resolution, locked artifacts and local environment. The uv lock format is tool-specific; exact uv tool version should be documented for reconstruction. |
| Package build/install behavior | uv virtual project (`[tool.uv] package = false`) for M0 | The source namespaces are imported by pytest from `src`; no build backend is needed for an internal smoke test. This avoids an untracked isolated build dependency and packaging work before distribution is a requirement. Select a backend when packaging/release becomes an authorized objective. [uv virtual project setting](https://docs.astral.sh/uv/reference/settings/#package). |
| Tests | pytest `>=9.2,<10` | MIT, mature Python test runner; current upstream package metadata declares Python >=3.10 and Windows/POSIX classifiers. [pytest metadata](https://github.com/pytest-dev/pytest/blob/main/pyproject.toml). |
| Formatting and linting | Ruff `>=0.17,<0.18` | MIT; one maintained tool handles both tasks and supports `pyproject.toml`; avoids separate Black/isort/Flake8 stack. [Ruff repository](https://github.com/astral-sh/ruff). |
| Static type checking | mypy `>=2.4,<3` | MIT; upstream metadata declares Python >=3.10, with classifiers through 3.15. Chosen over Pyright to avoid a Node runtime in the minimal local toolchain. Static typing does not validate runtime inputs or engineering correctness. [mypy metadata](https://github.com/python/mypy/blob/master/pyproject.toml). |
| Property-based tests | Defer Hypothesis | No scientific behavior or nontrivial domain invariant exists in the M0 package skeleton. Add when a later authorized deterministic computation provides meaningful properties to test. |
| Scientific runtime dependencies | None for M0 | NumPy, pandas, SciPy, SymPy, Pint, Pydantic, pvlib and other DI-002 candidates remain deferred until a concrete authorized capability requires them. |

Ranges in `pyproject.toml` express acceptable update windows; `uv.lock` pins exact versions and artifact hashes. Before environment sync, inspect the generated lock for Python markers, package source, licenses, hashes, transitive packages and compatibility. Updating within a range still requires reviewing lock changes. No dependency is an engineering validation authority.

### M0 package boundary

Use a `src/electriforge` source tree with small `domain`, `application`, and `adapters` namespaces, each limited to boundary documentation and initialization. Configure uv as a virtual project (`package = false`) and pytest's `pythonpath` to load the source tree. No build backend or package distribution is established in M0. No database, provider, UI, engineering calculation, PV model, tool integration, project persistence or orchestration behavior is part of this package skeleton. A single smoke test verifies source importability and namespace presence; it does not claim that the complete hexagonal architecture has been implemented.

### Security, licensing and reproducibility gates

- uv, pytest, Ruff, mypy and setuptools are reviewed under their upstream project licensing declarations; the exact resolved artifacts and any bundled/transitive notices must be checked from lock and distribution metadata before sync. Known vulnerability checks and SBOM output are evidence aids, not a complete supply-chain guarantee.
- Use uv's `audit-command` only if exposed by the installed uv version; it is documented as preview and requires network access to vulnerability data. This sends public package coordinates, not ElectriForge project content. `uv export --format cyclonedx1.5` is an optional local SBOM output; do not commit generated reports unless explicitly requested.
- Keep `.venv`, caches, audit output, credentials and local artifacts out of Git. Installation and tests operate only in the repository's project-local environment. Do not permit normal application workflows to install or update packages.
- No external AI, private data transfer, paid service, or remote infrastructure is involved in this M0 setup.

### Compatibility evidence boundaries

`uv lock --check` and universal resolution establish that metadata constraints resolve for the declared Python range; only actual `uv sync --locked` and test/type/lint runs on an interpreter establish execution evidence for that interpreter and current host platform. This host's verified Python 3.14.3 run cannot establish 3.12/3.13 runtime support, Linux/macOS compatibility, other architectures, scientific-package compatibility, or scientific validity.
