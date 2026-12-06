"""Deterministic provider used by the labs and the test suite.

It needs no API key and makes no network calls, so every exercise can run
offline. Swap it for a real adapter in Lab 3 without changing the service.
"""

from __future__ import annotations

import json
import re
import time
from typing import Iterator

from .base import ProviderError

_CATEGORY_HINTS = {
    "billing": "billing",
    "invoice": "billing",
    "charge": "billing",
    "חיוב": "billing",
    "חשבונית": "billing",
    "password": "account",
    "login": "account",
    "account": "account",
    "סיסמה": "account",
    "התחברות": "account",
    "error": "technical",
    "crash": "technical",
    "bug": "technical",
    "שגיאה": "technical",
    "קורס": "technical",
}

_URGENCY_HINTS = {
    "critical": "critical",
    "urgent": "high",
    "asap": "high",
    "cannot": "high",
    "blocked": "high",
    "דחוף": "high",
    "קריטי": "critical",
    "לא מצליח": "high",
    "later": "low",
}


def _ticket_part(prompt: str) -> str:
    return prompt.split("Ticket:", 1)[-1].strip() if "Ticket:" in prompt else prompt.strip()


class MockProvider:
    name = "mock"

    def __init__(self, model: str = "mock-extractor-v1", latency_seconds: float = 0.0) -> None:
        self.model = model
        self.latency_seconds = latency_seconds

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        if not prompt.strip():
            raise ProviderError("prompt is empty")
        if self.latency_seconds:
            time.sleep(self.latency_seconds)

        ticket = _ticket_part(prompt)
        text = ticket.lower()
        category = next((value for hint, value in _CATEGORY_HINTS.items() if hint in text), None)
        urgency = next((value for hint, value in _URGENCY_HINTS.items() if hint in text), "normal")
        title = next(
            (line.split(":", 1)[1].strip() for line in ticket.splitlines() if line.lower().startswith("title:")),
            None,
        )
        summary = title or " ".join(ticket.split())[:160]
        has_name = bool(re.search(r"(^|\n)\s*(customer[_ ]?name|name)\s*:", ticket, re.I))
        missing_fields = [] if has_name else ["customer_name"]
        payload = {
            "customer_name": None,
            "category": category,
            "urgency": urgency,
            "summary": summary,
            "missing_fields": missing_fields,
            "needs_clarification": bool(missing_fields),
        }
        return json.dumps(payload, ensure_ascii=False)

    def stream(self, prompt: str, *, system: str | None = None) -> Iterator[str]:
        for chunk in re.findall(r"\S+\s*", self.complete(prompt, system=system)):
            yield chunk
