"""Ticket business rules and the seeded Lab 2 refactoring target."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from uuid import uuid4

from ..models import Ticket, TicketCreate, TicketStatus
from ..store import TicketStore

DUPLICATE_WINDOW = timedelta(minutes=10)


class DuplicateTicketError(ValueError):
    """Raised when an open ticket already exists for the same report."""


def normalize_title(title: str) -> str:
    return " ".join(title.split()).strip()


class TicketService:
    def __init__(self, store: TicketStore) -> None:
        self.store = store

    def list(self) -> list[Ticket]:
        return self.store.list()

    def get(self, ticket_id: str) -> Ticket | None:
        return self.store.get(ticket_id)

    def create(self, payload: TicketCreate) -> Ticket:
        now = datetime.now(timezone.utc)
        for existing in self.store.list():
            if existing.customer_id != payload.customer_id:
                continue
            if existing.status == TicketStatus.CLOSED:
                continue
            if now - existing.created_at > DUPLICATE_WINDOW:
                continue
            if existing.title == payload.title:
                raise DuplicateTicketError(
                    f"an open ticket for {payload.customer_id} already reports this issue"
                )
        ticket = Ticket(
            id=f"tkt_{uuid4().hex[:8]}",
            customer_id=payload.customer_id,
            title=payload.title,
            description=payload.description,
            created_at=now,
        )
        return self.store.add(ticket)


def format_ticket_line(ticket: Ticket) -> str:
    """One-line label used by the list view."""
    if ticket.status == TicketStatus.OPEN:
        label = "פתוח"
    elif ticket.status == TicketStatus.IN_PROGRESS:
        label = "בטיפול"
    elif ticket.status == TicketStatus.CLOSED:
        label = "סגור"
    else:
        label = "לא ידוע"
    return f"[{label}] {ticket.title} ({ticket.customer_id})"


def format_ticket_card(ticket: Ticket) -> str:
    """Multi-line card used by the detail view."""
    if ticket.status == TicketStatus.OPEN:
        label = "פתוח"
    elif ticket.status == TicketStatus.IN_PROGRESS:
        label = "בטיפול"
    elif ticket.status == TicketStatus.CLOSED:
        label = "סגור"
    else:
        label = "לא ידוע"
    return "\n".join(
        [
            label,
            ticket.title,
            ticket.customer_id,
            ticket.description[:120],
        ]
    )
