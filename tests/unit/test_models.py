"""
Unit tests for output models in Pydantic AI Agents.
"""

from pydantic import BaseModel

from pydantic_agents.models import (
    TextResponse,
    AnalysisResult,
    QueryResult,
    ToolCallResult,
    AgentResponse,
)


class TestTextResponse:
    """Tests for TextResponse model."""

    def test_create_text_response(self) -> None:
        """Test creating a TextResponse."""
        response = TextResponse(content="Hello, world!")

        assert response.content == "Hello, world!"
        assert response.confidence is None

    def test_create_text_response_with_confidence(self) -> None:
        """Test creating a TextResponse with confidence."""
        response = TextResponse(content="Hello, world!", confidence=0.95)

        assert response.confidence == 0.95


class TestAnalysisResult:
    """Tests for AnalysisResult model."""

    def test_create_analysis_result(self) -> None:
        """Test creating an AnalysisResult."""
        result = AnalysisResult(
            summary="Test summary",
            key_findings=["Finding 1", "Finding 2"],
            metadata={"source": "test"},
        )

        assert result.summary == "Test summary"
        assert len(result.key_findings) == 2
        assert result.metadata["source"] == "test"


class TestQueryResult:
    """Tests for QueryResult model."""

    def test_create_query_result(self) -> None:
        """Test creating a QueryResult."""
        result = QueryResult(
            results=[{"id": 1, "name": "test"}],
            row_count=1,
            execution_time_ms=15.3,
        )

        assert len(result.results) == 1
        assert result.row_count == 1
        assert result.execution_time_ms == 15.3


class TestToolCallResult:
    """Tests for ToolCallResult model."""

    def test_create_tool_call_result_success(self) -> None:
        """Test creating a successful ToolCallResult."""
        result = ToolCallResult(tool_name="test_tool", success=True, result="Success")

        assert result.tool_name == "test_tool"
        assert result.success is True
        assert result.result == "Success"
        assert result.error is None

    def test_create_tool_call_result_error(self) -> None:
        """Test creating a failed ToolCallResult."""
        result = ToolCallResult(
            tool_name="test_tool",
            success=False,
            result=None,
            error="Failed to execute",
        )

        assert result.success is False
        assert result.error == "Failed to execute"


class TestAgentResponse:
    """Tests for AgentResponse model."""

    def test_create_agent_response(self) -> None:
        """Test creating an AgentResponse."""
        response = AgentResponse(
            content="Main response",
            tool_calls=[{"name": "tool1", "args": {}}],
            tool_results=[{"tool_name": "tool1", "success": True}],
            metadata={"version": "1.0"},
        )

        assert response.content == "Main response"
        assert len(response.tool_calls) == 1
        assert len(response.tool_results) == 1
