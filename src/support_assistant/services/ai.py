"""AI service: prompt loading, provider call, parsing and validation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterator

from pydantic import ValidationError

from ..config import Settings
from ..models import Ticket
from .providers.base import ModelProvider
from .schemas import TicketExtraction

PROMPTS_DIR = Path(__file__).resolve().parents[3] / "prompts"


class InputTooLarge(ValueError):
    """Raised before a provider call when the ticket exceeds the budget."""


class InvalidModelOutput(ValueError):
    """Raised when the provider returns text that is not valid extraction JSON."""


class StreamingNotImplemented(RuntimeError):
    """Lab 3: replace this with a real streaming implementation."""


def _parse_json(raw: str) -> dict:
    text = raw.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise InvalidModelOutput("provider response is not valid JSON") from exc
    if not isinstance(data, dict):
        raise InvalidModelOutput("provider response must be a JSON object")
    return data


class AIService:
    def __init__(self, provider: ModelProvider, settings: Settings) -> None:
        self.provider = provider
        self.settings = settings

    def _prompt(self, ticket: Ticket) -> str:
        path = PROMPTS_DIR / f"extract_ticket_{self.settings.prompt_version}.md"
        if not path.exists():
            raise FileNotFoundError(f"prompt version not found: {path.name}")
        ticket_text = (
            f"Customer: {ticket.customer_id}\n"
            f"Title: {ticket.title}\n"
            f"Description: {ticket.description}"
        )
        if len(ticket_text) > self.settings.max_input_chars:
            raise InputTooLarge(
                f"ticket text is {len(ticket_text)} chars; limit is {self.settings.max_input_chars}"
            )
        return path.read_text(encoding="utf-8").replace("{{ticket_text}}", ticket_text)

    def extract_ticket(self, ticket: Ticket) -> TicketExtraction:
        prompt = self._prompt(ticket)
        raw = self.provider.complete(prompt)
        try:
            return TicketExtraction.model_validate(_parse_json(raw))
        except ValidationError as exc:
            raise InvalidModelOutput("provider response does not match the extraction schema") from exc

    def stream_ticket(self, ticket: Ticket) -> Iterator[str]:
        """Lab 3: stream chunks from the provider instead of raising."""
        self._prompt(ticket)
        raise StreamingNotImplemented("Lab 3: implement AIService.stream_ticket")
