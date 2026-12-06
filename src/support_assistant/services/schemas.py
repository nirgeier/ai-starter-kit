"""Structured output contract for ticket extraction."""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class TicketCategory(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    ACCOUNT = "account"
    OTHER = "other"


class Urgency(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


class TicketExtraction(BaseModel):
    """Validated model output. A valid schema is not a guarantee of truth."""

    customer_name: str | None = None
    category: TicketCategory | None = None
    urgency: Urgency | None = None
    summary: str | None = None
    missing_fields: list[str] = Field(default_factory=list)
    needs_clarification: bool = False
