"""Provider adapters. The service depends on the contract, never on an SDK."""

from .base import ModelProvider, ProviderError

__all__ = ["ModelProvider", "ProviderError"]
