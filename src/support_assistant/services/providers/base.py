"""Provider contract shared by the mock and real adapters."""

from __future__ import annotations

from typing import Iterator, Protocol


class ProviderError(RuntimeError):
    """Raised when the provider cannot serve the request."""


class ModelProvider(Protocol):
    name: str

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        """Return the full completion as text."""

    def stream(self, prompt: str, *, system: str | None = None) -> Iterator[str]:
        """Yield completion chunks as they arrive."""
