"""Small in-memory store so the labs need no database."""

from __future__ import annotations

import json
from pathlib import Path
from threading import Lock

from .models import Ticket

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "seed_tickets.json"


class TicketStore:
    def __init__(self, seed_path: Path | None = None) -> None:
        self._lock = Lock()
        self._tickets: dict[str, Ticket] = {}
        self._load(seed_path or DATA_FILE)

    def _load(self, path: Path) -> None:
        if not path.exists():
            return
        rows = json.loads(path.read_text(encoding="utf-8"))
        for row in rows:
            ticket = Ticket.model_validate(row)
            self._tickets[ticket.id] = ticket

    def list(self) -> list[Ticket]:
        with self._lock:
            return sorted(self._tickets.values(), key=lambda ticket: ticket.created_at)

    def get(self, ticket_id: str) -> Ticket | None:
        with self._lock:
            return self._tickets.get(ticket_id)

    def add(self, ticket: Ticket) -> Ticket:
        with self._lock:
            self._tickets[ticket.id] = ticket
            return ticket

    def reset(self, tickets: list[Ticket] | None = None) -> None:
        with self._lock:
            self._tickets = {ticket.id: ticket for ticket in (tickets or [])}
