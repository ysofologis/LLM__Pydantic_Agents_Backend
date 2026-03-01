"""
Output Models for Pydantic AI Agents.
"""

from typing import Any, Optional
from pydantic import BaseModel


class TextResponse(BaseModel):
    """
    Simple text output wrapper.

    Use this for basic text responses from the agent.

    Attributes:
        content: The response text
        confidence: Optional confidence score (0.0-1.0)
    """

    content: str
    confidence: Optional[float] = None


class AnalysisResult(BaseModel):
    """
    Result for analysis-type queries.

    Attributes:
        summary: A concise summary of the analysis
        key_findings: List of key findings or insights
        metadata: Additional metadata about the analysis
    """

    summary: str
    key_findings: list[str]
    metadata: dict[str, Any]


class QueryResult(BaseModel):
    """
    Result for database/query operations.

    Attributes:
        results: List of result dictionaries
        row_count: Number of rows returned
        execution_time_ms: Query execution time in milliseconds
    """

    results: list[dict[str, Any]]
    row_count: int
    execution_time_ms: float


class ToolCallResult(BaseModel):
    """
    Result from a tool call.

    Attributes:
        tool_name: Name of the tool that was called
        success: Whether the tool execution was successful
        result: The result of the tool execution
        error: Error message if execution failed
    """

    tool_name: str
    success: bool
    result: Any
    error: Optional[str] = None


class AgentResponse(BaseModel):
    """
    Complete agent response with all components.

    Attributes:
        content: Main response content
        tool_calls: List of tool calls made
        tool_results: List of tool call results
        metadata: Response metadata
    """

    content: str
    tool_calls: list[dict[str, Any]]
    tool_results: list[dict[str, Any]]
    metadata: dict[str, Any]
