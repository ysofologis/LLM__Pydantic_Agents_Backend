"""
Test fixtures for Pydantic AI Agents.
"""

import pytest
from typing import Any
from dataclasses import dataclass

from pydantic import BaseModel
from pydantic_agents import (
    BaseAgent,
    AgentConfig,
    RunContext,
    StreamHandler,
    PromptBuilder,
)


class SimpleResponse(BaseModel):
    """Simple response model for testing."""

    content: str
    confidence: float


class ComplexResponse(BaseModel):
    """Complex nested response model for testing."""

    title: str
    items: list[dict[str, Any]]
    metadata: dict[str, Any]


# Sample tools for testing
def sample_add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def sample_multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


def sample_greeting(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


# Sample dependencies for testing
@dataclass
class TestContext:
    """Test context for dependency injection."""

    username: str
    user_id: int
    api_key: str


@pytest.fixture
def mock_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set up mock API key for tests."""
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-12345")


@pytest.fixture
def simple_agent(mock_api_key: None) -> BaseAgent:
    """Create a simple test agent."""
    return BaseAgent(
        model="openai:gpt-4o",
        system_prompt="You are a helpful assistant.",
        output_type=SimpleResponse,
    )


@pytest.fixture
def complex_agent(mock_api_key: None) -> BaseAgent:
    """Create an agent with complex output."""
    return BaseAgent(
        model="openai:gpt-4o",
        system_prompt="You are a data analyzer.",
        output_type=ComplexResponse,
    )


@pytest.fixture
def agent_with_tools(mock_api_key: None) -> BaseAgent:
    """Create an agent with sample tools."""
    return BaseAgent(
        model="openai:gpt-4o",
        system_prompt="You are a helpful assistant with tools.",
        tools=[sample_add, sample_multiply, sample_greeting],
    )


@pytest.fixture
def agent_with_dependencies(mock_api_key: None) -> BaseAgent:
    """Create an agent with dependency injection."""
    return BaseAgent(
        model="openai:gpt-4o",
        system_prompt="You are a contextual assistant.",
        dependencies_type=TestContext,
    )


@pytest.fixture
def stream_handler() -> StreamHandler:
    """Create a stream handler for testing."""
    return StreamHandler()


@pytest.fixture
def prompt_builder() -> PromptBuilder:
    """Create a prompt builder for testing."""
    builder = PromptBuilder()
    builder.add_template("greeting", "Hi {name}, welcome to {place}!")
    return builder


@pytest.fixture
def test_context() -> TestContext:
    """Create a test context."""
    return TestContext(
        username="testuser",
        user_id=123,
        api_key="test-key",
    )
