"""Domain models shared by the API and the services."""

from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    CLOSED = "closed"


class TicketCreate(BaseModel):
    customer_id: str = Field(min_length=1, max_length=64)
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(default="", max_length=4000)


class Ticket(BaseModel):
    id: str
    customer_id: str
    title: str
    description: str = ""
    status: TicketStatus = TicketStatus.OPEN
    created_at: datetime
