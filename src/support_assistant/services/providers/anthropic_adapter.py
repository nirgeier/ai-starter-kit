"""Anthropic adapter skeleton for Lab 3.

Keep the `ModelProvider` contract unchanged: the service and the HTTP layer
must not know which provider is active. Implement `complete` and `stream`
against the current Anthropic SDK, then set AI_PROVIDER=anthropic.

Acceptance checks for the lab:
- no key in code or logs;
- bounded timeout and one explicit error type;
- the same tests pass with the mock and with the real adapter.
"""

from __future__ import annotations

from typing import Iterator

from .base import ProviderError


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, model: str, api_key: str | None, timeout_seconds: float) -> None:
        self.model = model
        self.api_key = api_key
        self.timeout_seconds = timeout_seconds
        if not api_key:
            raise ProviderError("AI_API_KEY is required when AI_PROVIDER=anthropic")

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        raise NotImplementedError("Lab 3: implement AnthropicProvider.complete")

    def stream(self, prompt: str, *, system: str | None = None) -> Iterator[str]:
        raise NotImplementedError("Lab 3: implement AnthropicProvider.stream")
