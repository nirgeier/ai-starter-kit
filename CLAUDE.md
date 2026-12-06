# Support Assistant

Starter project for the **AI for Software Developers** course. Read this file,
the README and one nearby test before changing code.

## Conventions

- HTTP handlers stay in `src/support_assistant/api/`; business rules stay in
  `src/support_assistant/services/`; provider SDK calls stay behind the
  `ModelProvider` contract in `src/support_assistant/services/providers/`.
- Use synthetic data only. Never put real customer data, API keys or secrets in
  code, tests, prompts, fixtures or git.
- Before editing, identify the affected contract and its existing tests. Run the
  relevant test and report the actual command and result.
- A model claim is not evidence. Keep the failing output before a fix and the
  passing output after it.
- Keep changes small and reviewable: one behaviour change or one refactor at a
  time, with tests.
- Do not deploy, push or change customer records as part of a lab.

## Commands

```bash
make install      # create .venv and install dependencies
make test         # run pytest
make run          # uvicorn on http://127.0.0.1:8000
```
