# ElectriForge

**Open Engineering Intelligence**
*Built on knowledge. Forged through discovery.*

ElectriForge is an open-source ecosystem of intelligence applied to electrical engineering. Its approved direction combines AI-assisted reasoning, scientific knowledge, reusable engineering skills, deterministic computation, external tools, persistent engineering projects, independent validation, and human supervision.

> **Status:** M0 — Technical Foundation accepted on 2026-12-10. M1 — Intelligent Project Workspace is authorized for local Windows implementation with a USD 0 budget and remains in progress; it is not accepted. M2–M7 are unauthorized. No engineering calculation capability, completed scientific benchmark, regulatory assessment, or production deployment is claimed.

## Approved technical baseline

Founder-approved decisions DT-001 through DT-010 establish the technical baseline. Decisions DI-001 through DI-012 establish the Python-first direction, zero-spend constraint, SQLite/local artifact direction, browser workspace, project management, validation, authorization, licensing, and milestone gates. See the [decision register](docs/DECISIONS.md) and [project-management records](docs/project-management/README.md).

Python, SQLite/local artifact storage, and a local browser workspace are approved directions. M1 currently uses a server-rendered local browser interface; the optional assistant is disabled and no AI provider is active. See [M1 implementation plan](docs/project-management/milestones/M1_IMPLEMENTATION_PLAN.md) and [project status](docs/project-management/PROJECT_STATUS.md). M1 acceptance remains for founder review; M2–M7 require separate authorization.

## Project scope

Photovoltaics is the first specialization, not the final boundary. Future specializations may include power systems, substations, protection, installations, grounding, storage, power quality, electrical machines, controls, and energy markets. ElectriForge is intended to remain an engineering ecosystem rather than only a chatbot, calculator set, LLM wrapper, PV simulator, or static knowledge base.

## Run the local M1 workspace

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
- [Technical architecture proposal](docs/ARCHITECTURE.md)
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
