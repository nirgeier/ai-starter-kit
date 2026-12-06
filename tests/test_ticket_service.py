from datetime import datetime, timedelta, timezone

import pytest

from support_assistant.models import Ticket, TicketCreate, TicketStatus
from support_assistant.services.tickets import (
    DuplicateTicketError,
    TicketService,
    format_ticket_card,
    format_ticket_line,
    normalize_title,
)
from support_assistant.store import TicketStore


def ticket(status: TicketStatus, *, minutes_ago: int = 0) -> Ticket:
    return Ticket(
        id=f"tkt_{status.value}",
        customer_id="cust_1",
        title="Sample ticket",
        description="A synthetic description for characterization tests.",
        status=status,
        created_at=datetime.now(timezone.utc) - timedelta(minutes=minutes_ago),
    )


@pytest.fixture()
def service(tmp_path) -> TicketService:
    return TicketService(TicketStore(seed_path=tmp_path / "missing.json"))


def test_normalize_title_collapses_whitespace():
    assert normalize_title("  Printer   offline  ") == "Printer offline"


def test_exact_duplicate_is_rejected(service):
    payload = TicketCreate(customer_id="cust_1", title="Printer offline")
    service.create(payload)
    with pytest.raises(DuplicateTicketError):
        service.create(payload)


def test_duplicate_window_expires(service, monkeypatch):
    service.store.add(ticket(TicketStatus.OPEN, minutes_ago=11))
    created = service.create(TicketCreate(customer_id="cust_1", title="Sample ticket"))
    assert created.id != "tkt_open"


# Characterization tests: these must keep passing through the Lab 2 refactor.
@pytest.mark.parametrize(
    ("status", "label"),
    [
        (TicketStatus.OPEN, "פתוח"),
        (TicketStatus.IN_PROGRESS, "בטיפול"),
        (TicketStatus.CLOSED, "סגור"),
    ],
)
def test_format_ticket_line_labels(status, label):
    assert format_ticket_line(ticket(status)).startswith(f"[{label}]")


@pytest.mark.parametrize(
    ("status", "label"),
    [
        (TicketStatus.OPEN, "פתוח"),
        (TicketStatus.IN_PROGRESS, "בטיפול"),
        (TicketStatus.CLOSED, "סגור"),
    ],
)
def test_format_ticket_card_labels(status, label):
    assert format_ticket_card(ticket(status)).splitlines()[0] == label
