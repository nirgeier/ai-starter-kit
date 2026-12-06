"""Ticket endpoints. Validation and HTTP concerns only; rules live in services."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import StreamingResponse

from ..models import Ticket, TicketCreate
from ..services.ai import (
    AIService,
    InputTooLarge,
    InvalidModelOutput,
    StreamingNotImplemented,
)
from ..services.providers.base import ProviderError
from ..services.schemas import TicketExtraction
from ..services.tickets import DuplicateTicketError, TicketService

router = APIRouter(prefix="/api/tickets", tags=["tickets"])


def get_ticket_service(request: Request) -> TicketService:
    return request.app.state.ticket_service


def get_ai_service(request: Request) -> AIService:
    return request.app.state.ai_service


def _ticket_or_404(ticket_id: str, service: TicketService) -> Ticket:
    ticket = service.get(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail=f"ticket not found: {ticket_id}")
    return ticket


@router.get("", response_model=list[Ticket])
def list_tickets(service: TicketService = Depends(get_ticket_service)) -> list[Ticket]:
    return service.list()


@router.post("", response_model=Ticket, status_code=201)
def create_ticket(
    payload: TicketCreate,
    service: TicketService = Depends(get_ticket_service),
) -> Ticket:
    try:
        return service.create(payload)
    except DuplicateTicketError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(
    ticket_id: str,
    service: TicketService = Depends(get_ticket_service),
) -> Ticket:
    return _ticket_or_404(ticket_id, service)


@router.post("/{ticket_id}/extract", response_model=TicketExtraction)
def extract_ticket(
    ticket_id: str,
    request: Request,
    service: TicketService = Depends(get_ticket_service),
    ai: AIService = Depends(get_ai_service),
) -> TicketExtraction:
    ticket = _ticket_or_404(ticket_id, service)
    try:
        return ai.extract_ticket(ticket)
    except InputTooLarge as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except ProviderError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except InvalidModelOutput as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.post("/{ticket_id}/extract/stream")
def stream_extraction(
    ticket_id: str,
    service: TicketService = Depends(get_ticket_service),
    ai: AIService = Depends(get_ai_service),
) -> StreamingResponse:
    ticket = _ticket_or_404(ticket_id, service)
    try:
        chunks = ai.stream_ticket(ticket)
    except StreamingNotImplemented as exc:
        raise HTTPException(status_code=501, detail=str(exc)) from exc
    except InputTooLarge as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return StreamingResponse(chunks, media_type="text/plain; charset=utf-8")
