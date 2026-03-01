"""
Test fixtures for integration tests.
"""

import pytest
from typing import Any

from pydantic import BaseModel


class IntegrationResponse(BaseModel):
    """Response model for integration tests."""

    content: str


@pytest.fixture
def api_key_required() -> bool:
    """Marker for tests that require API keys."""
    return True
