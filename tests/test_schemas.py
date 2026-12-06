import pytest
from pydantic import ValidationError

from support_assistant.services.schemas import TicketCategory, TicketExtraction


def test_unknown_category_is_rejected():
    with pytest.raises(ValidationError):
        TicketExtraction.model_validate({"category": "sales"})


def test_missing_facts_stay_null():
    result = TicketExtraction.model_validate(
        {"customer_name": None, "category": None, "urgency": None, "summary": None}
    )
    assert result.missing_fields == []
    assert result.needs_clarification is False


def test_category_enum_accepts_known_value():
    result = TicketExtraction.model_validate({"category": "technical"})
    assert result.category == TicketCategory.TECHNICAL
