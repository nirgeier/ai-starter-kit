"""FastAPI application factory."""

from __future__ import annotations

from fastapi import FastAPI

from .api import health, tickets
from .config import Settings, get_settings
from .services.ai import AIService
from .services.providers.anthropic_adapter import AnthropicProvider
from .services.providers.base import ModelProvider
from .services.providers.mock import MockProvider
from .services.tickets import TicketService
from .store import TicketStore


def build_provider(settings: Settings) -> ModelProvider:
    if settings.provider == "mock":
        return MockProvider(model=settings.model)
    if settings.provider == "anthropic":
        return AnthropicProvider(
            model=settings.model,
            api_key=settings.api_key,
            timeout_seconds=settings.timeout_seconds,
        )
    raise ValueError(f"unsupported AI_PROVIDER: {settings.provider!r}")


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="Support Assistant", version="0.1.0")
    app.state.settings = settings
    app.state.store = TicketStore()
    app.state.ticket_service = TicketService(app.state.store)
    app.state.ai_service = AIService(build_provider(settings), settings)
    app.include_router(health.router)
    app.include_router(tickets.router)
    return app


app = create_app()
