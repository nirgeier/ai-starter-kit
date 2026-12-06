from datetime import datetime, timezone

import pytest

from support_assistant.config import Settings
from support_assistant.models import Ticket
from support_assistant.services.ai import (
    AIService,
    InputTooLarge,
    InvalidModelOutput,
    StreamingNotImplemented,
)
from support_assistant.services.providers.mock import MockProvider
from support_assistant.services.schemas import TicketCategory, TicketExtraction


def settings(**overrides) -> Settings:
    values = {
        "provider": "mock",
        "model": "mock-extractor-v1",
        "timeout_seconds": 20.0,
        "max_input_chars": 4000,
        "prompt_version": "v1",
        "api_key": None,
    }
    values.update(overrides)
    return Settings(**values)


def sample_ticket(**overrides) -> Ticket:
    values = {
        "id": "tkt_ai",
        "customer_id": "cust_ai",
        "title": "Invoice charged twice",
        "description": "The customer was charged twice for the same invoice.",
        "created_at": datetime.now(timezone.utc),
    }
    values.update(overrides)
    return Ticket(**values)


class FixedProvider:
    name = "fixed"

    def __init__(self, payload: str) -> None:
        self.payload = payload

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        return self.payload

    def stream(self, prompt: str, *, system: str | None = None):
        yield self.payload


def test_extract_returns_validated_schema():
    service = AIService(MockProvider(), settings())
    result = service.extract_ticket(sample_ticket())
    assert isinstance(result, TicketExtraction)
    assert result.category == TicketCategory.BILLING


def test_input_over_budget_is_rejected_before_provider_call():
    service = AIService(MockProvider(), settings(max_input_chars=10))
    with pytest.raises(InputTooLarge):
        service.extract_ticket(sample_ticket())


def test_invalid_json_is_reported_as_invalid_output():
    service = AIService(FixedProvider("not json"), settings())
    with pytest.raises(InvalidModelOutput):
        service.extract_ticket(sample_ticket())


def test_schema_mismatch_is_reported_as_invalid_output():
    service = AIService(FixedProvider('{"category": "not-a-category"}'), settings())
    with pytest.raises(InvalidModelOutput):
        service.extract_ticket(sample_ticket())


def test_streaming_is_a_lab_task():
    service = AIService(MockProvider(), settings())
    with pytest.raises(StreamingNotImplemented):
        service.stream_ticket(sample_ticket())


def test_extract_endpoint_uses_mock_provider(client):
    response = client.post("/api/tickets/tkt_seed02/extract")
    assert response.status_code == 200
    body = response.json()
    assert body["category"] == "billing"
    assert "missing_fields" in body


def test_stream_endpoint_is_not_implemented_yet(client):
    response = client.post("/api/tickets/tkt_seed02/extract/stream")
    assert response.status_code == 501
