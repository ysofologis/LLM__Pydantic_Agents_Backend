"""
Unit tests for Pydantic AI Agents.
"""

import pytest
from dataclasses import dataclass
from pydantic import BaseModel

from pydantic_agents import BaseAgent, RunContext, AgentConfig
from pydantic_agents.context.dependencies import RunContext as RunContextImpl


class TestAgentCreation:
    """Tests for BaseAgent creation and initialization."""

    def test_agent_creation_with_defaults(self) -> None:
        """Test agent creation with default values."""
        agent = BaseAgent(
            model="openai:gpt-4o",
            system_prompt="Test prompt",
        )

        assert agent.model == "openai:gpt-4o"
        assert agent.system_prompt == "Test prompt"
        assert agent.output_type is None

    def test_agent_creation_with_custom_model(self) -> None:
        """Test agent creation with custom model."""
        agent = BaseAgent(
            model="openai:gpt-3.5-turbo",
            system_prompt="Test prompt",
        )

        assert agent.model == "openai:gpt-3.5-turbo"

    def test_agent_creation_with_output_type(self) -> None:
        """Test agent creation with output type."""

        class Response(BaseModel):
            content: str

        agent = BaseAgent(
            model="openai:gpt-4o",
            system_prompt="Test prompt",
            output_type=Response,
        )

        assert agent.output_type == Response


class TestAgentConfig:
    """Tests for AgentConfig class."""

    def test_config_creation(self) -> None:
        """Test AgentConfig creation."""
        config = AgentConfig(
            model="openai:gpt-4o",
            system_prompt="Test prompt",
        )

        assert config.model == "openai:gpt-4o"
        assert config.system_prompt == "Test prompt"
        assert config.output_type is None

    def test_config_with_optional_fields(self) -> None:
        """Test AgentConfig with all optional fields."""

        class Response(BaseModel):
            content: str

        def sample_tool() -> str:
            return "result"

        config = AgentConfig(
            model="openai:gpt-4o",
            system_prompt="Test prompt",
            output_type=Response,
            tools=[sample_tool],
            tool_timeout=60.0,
            retries=5,
        )

        assert len(config.tools) == 1
        assert config.tool_timeout == 60.0
        assert config.retries == 5


class TestRunContext:
    """Tests for RunContext class."""

    def test_context_creation(self) -> None:
        """Test RunContext creation."""
        from pydantic_agents.context.dependencies import RunContext

        class MyDeps:
            value: str = "test"

        ctx = RunContext(deps=MyDeps())

        assert ctx.deps.value == "test"

    def test_context_get_method(self) -> None:
        """Test RunContext.get() method."""
        from pydantic_agents.context.dependencies import RunContext

        class MyDeps:
            username: str = "testuser"

        ctx = RunContext(deps=MyDeps())

        assert ctx.get("username") == "testuser"
