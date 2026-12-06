# AI Starter Kit

Bootstrap repository for the **AI for Software Developers** course
([course materials](https://github.com/nirgeier/Sherut-Hataasuka-AI-Course)).
It is the support-assistant project that Labs 1–3 build on.

[![ci](https://github.com/nirgeier/ai-starter-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nirgeier/ai-starter-kit/actions/workflows/ci.yml)

A small, working FastAPI service with a deterministic mock model provider, so
every lab runs offline. No API key is required to start.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

pytest                                   # 15+ tests, no network
uvicorn support_assistant.main:app --reload --port 8000
```

Then open <http://127.0.0.1:8000/docs> for the generated API docs, or:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/api/tickets
curl -X POST http://127.0.0.1:8000/api/tickets/tkt_seed02/extract
```

## What is here

| Area | Path | Purpose |
| --- | --- | --- |
| HTTP layer | `src/support_assistant/api/` | Validate input, map errors to status codes |
| Business rules | `src/support_assistant/services/` | Ticket rules and the AI service |
| Providers | `src/support_assistant/services/providers/` | `ModelProvider` contract, mock and adapter skeleton |
| Prompts | `prompts/extract_ticket_v1.md` | Versioned prompt, loaded by the AI service |
| Synthetic data | `data/seed_tickets.json` | No real customer data |
| Tests | `tests/` | API, service, schema and characterization tests |
| AI tooling | `CLAUDE.md`, `.claude/` | Project instructions and one path-scoped rule |

### API

| Method | Path | Status |
| --- | --- | --- |
| `GET` | `/health` | ready |
| `GET` | `/api/tickets` | ready |
| `POST` | `/api/tickets` | ready |
| `GET` | `/api/tickets/{id}` | ready |
| `POST` | `/api/tickets/{id}/extract` | ready with the mock provider |
| `POST` | `/api/tickets/{id}/extract/stream` | `501` — Lab 3 task |

## Configuration

Copy `.env.example` to `.env` (never commit it):

| Variable | Default | Meaning |
| --- | --- | --- |
| `AI_PROVIDER` | `mock` | `mock` or `anthropic` |
| `AI_MODEL` | `mock-extractor-v1` | Model name passed to the provider |
| `AI_TIMEOUT_SECONDS` | `20` | Provider timeout |
| `AI_API_KEY` | — | Required only for a real provider |
| `MAX_INPUT_CHARS` | `4000` | Input budget checked before the call |
| `PROMPT_VERSION` | `v1` | Which `prompts/extract_ticket_*.md` to load |

## Labs 1–3

| Lab | Theme | Guide | What you produce |
| --- | --- | --- | --- |
| 1 | Work foundations: Claude Code, project structure, Skills and Agents | [docs/labs/lab-01.md](docs/labs/lab-01.md) | Project instructions, path-scoped rules, three Skills and two Agents with evidence |
| 2 | AI-assisted development | [docs/labs/lab-02.md](docs/labs/lab-02.md) | Reproduced defect, failing test, minimal fix, regression test, review and commit |
| 3 | Architecture and API | [docs/labs/lab-03.md](docs/labs/lab-03.md) | Real provider adapter, streaming endpoint, versioned prompt and validated structured output |

The starter deliberately ships **one small defect in ticket creation** and
**duplicated formatting logic**. Lab 2 is where you reproduce the defect with a
failing test, fix it minimally and refactor safely behind characterization
tests. Lab 3 ships a working mock provider plus TODO skeletons for the real
adapter and streaming.

Labs 4–8 continue in the same project: RAG and data, tools/MCP, agents and
automation, production quality, then the final project and Demo Day.

## Development notes

- Keep provider SDK calls behind `ModelProvider`; handlers never import an SDK.
- Validate model output with Pydantic before any business action.
- Treat the model's claim as data, not as evidence: run the command and keep the output.
- Never commit `.env`, keys or real customer data.
- CI runs `pytest` on every push and pull request.
