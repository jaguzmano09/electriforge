# ElectriForge

**Open Engineering Intelligence**
*Built on knowledge. Forged through discovery.*

ElectriForge is an open-source ecosystem of intelligence applied to electrical engineering. Its approved direction combines AI-assisted reasoning, scientific knowledge, reusable engineering skills, deterministic computation, external tools, persistent engineering projects, independent validation, and human supervision.

> **Status:** EF-AB-002 desktop-first architecture conceptually approved; M0 accepted on 2026-12-10. M1-R1 (local browser workspace) implemented and checked on Windows, founder acceptance pending. M1-R2 — Intelligent Desktop Workspace — is the active controlled implementation direction with USD 0 additional cash. An experimental Tauri desktop workflow exists, the assistant is synthetic and no AI model is active. A narrowly authorized synthetic AC PV balance is under development; general M2–M7 scopes require separate authorization.

## Approved technical baseline

The 65 numbered founder-approved decisions (DT, DI, AD, ML, VI, CA, PP-001–005) define EF-AB-002. ElectriForge is evolving toward an open, local-first agentic engineering desktop workbench with native project files, Python engineering services, asynchronous communication, supervised optional AI, scientific verification, professional tool adapters, and project management. See the [decision register](docs/DECISIONS.md), [desktop baseline](docs/architecture/DESKTOP_BASELINE.md), [project formulation](docs/project-management/PROJECT_FORMULATION.md) and [M1-R2 implementation plan](docs/project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md). Tauri is selected for the initial experimental desktop workflow; security, distribution, offline and accessibility evidence remain incomplete.

Python and SQLite/local artifacts are retained. The previous local browser UI is historical M1-R1 evidence and remains runnable while the desktop workbench is built. Its optional assistant is disabled and no AI provider is active. See [historical implementation plan](docs/project-management/milestones/M1_IMPLEMENTATION_PLAN.md) and [project status](docs/project-management/PROJECT_STATUS.md).

## Project scope

Photovoltaics is the first specialization, not the final boundary. Future specializations may include power systems, substations, protection, installations, grounding, storage, power quality, electrical machines, controls, and energy markets. ElectriForge is intended to remain an engineering ecosystem rather than only a chatbot, calculator set, LLM wrapper, PV simulator, or static knowledge base.

## Run the existing historical M1-R1 workspace

On the verified Windows x64 environment, install the locked project environment and start the loopback-only workspace:

```powershell
uv sync --locked
uv run electriforge
```

Open `http://127.0.0.1:5000` in a browser. Project data and attachments stay in the local user directory at `~/.electriforge` by default; set `ELECTRIFORGE_DATA_DIR` before startup to choose a different local storage directory. The server is a development prototype, not suitable for network exposure or production deployment. The optional assistant is disabled. M1 has not been verified on Linux or macOS and has not been accepted by the founder; see the [M1 evidence record](docs/project-management/M1_ACCEPTANCE.md).


## Start here

- [Master conceptual and technical design](docs/MASTER_DOCUMENT.md)
- [Approved decisions and open questions](docs/DECISIONS.md)
- [Requirements](docs/REQUIREMENTS.md)
- [Technical architecture](docs/ARCHITECTURE.md) and [desktop baseline](docs/architecture/DESKTOP_BASELINE.md)
- [Guide for AI development agents](docs/AGENT_GUIDE.md)
- [Security and privacy proposal](docs/SECURITY.md)
- [Validation and benchmark proposal](docs/VALIDATION.md)
- [Roadmap](docs/ROADMAP.md)
- [Project management, M0 acceptance, and M1 review status](docs/project-management/README.md)
- [Photovoltaic specialization](docs/specializations/PHOTOVOLTAIC.md)
- [REF-PV-001 restricted-input benchmark plan](docs/benchmarks/REFERENCE_PV_001.md)
- [Contributor guidance](CONTRIBUTING.md)
- [Agent instructions](AGENTS.md)

## License and rights

The [Apache License 2.0](LICENSE) applies to original software. The license for original documentation remains undecided. Standards, datasets, trademarks, external tools, and private project materials retain their respective rights. Open-source software does not make user projects public.
