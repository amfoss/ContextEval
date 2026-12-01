import pytest
from pydantic import ValidationError

from src.context_extractor.context_extractor import (
    ApplicationContext,
    extract_context,
    validate_context,
)
from src.context_extractor.llm_client import MockLLMClient


def test_valid_context_extraction():
    description = """
    I am building a fraud detection system.
    Missing fraudulent transactions is very costly.
    """

    context = extract_context(description, MockLLMClient())

    assert context.application_domain == "fraud detection"
    assert context.false_negative_cost == "high"


def test_empty_description():
    with pytest.raises(ValueError):
        extract_context("")


def test_incomplete_response():
    response = {
        "application_domain": "healthcare",
        "application_objective": ["diagnosis"]
    }

    with pytest.raises(ValidationError):
        validate_context(response)


def test_invalid_error_cost():
    response = {
        "application_domain": "healthcare",
        "application_objective": ["diagnosis"],
        "false_positive_cost": "extreme",
        "false_negative_cost": "high",
        "constraints": [],
        "missing_information": []
    }

    with pytest.raises(ValidationError):
        validate_context(response)