"""
Custom Exception Classes for Pydantic AI Agents.
"""

from typing import Optional


class AgentError(Exception):
    """Base exception for agent-related errors."""

    def __init__(self, message: str, error_code: Optional[str] = None):
        """
        Initialize AgentError.

        Args:
            message: Error message
            error_code: Optional error code for categorization
        """
        self.message = message
        self.error_code = error_code or "AGENT_ERROR"
        super().__init__(self.message)


class AgentInitializationError(AgentError):
    """Exception raised when agent initialization fails."""

    def __init__(self, message: str, missing_keys: Optional[list[str]] = None):
        """
        Initialize AgentInitializationError.

        Args:
            message: Error message
            missing_keys: Optional list of missing configuration keys
        """
        self.missing_keys = missing_keys or []
        super().__init__(message, "INIT_ERROR")


class ToolExecutionError(AgentError):
    """Exception raised when tool execution fails."""

    def __init__(self, tool_name: str, message: str, cause: Optional[Exception] = None):
        """
        Initialize ToolExecutionError.

        Args:
            tool_name: Name of the tool that failed
            message: Error message
            cause: Optional original exception
        """
        self.tool_name = tool_name
        self.cause = cause
        super().__init__(f"Tool '{tool_name}' failed: {message}", "TOOL_ERROR")


class TimeoutError(AgentError):
    """Exception raised when operation times out."""

    def __init__(self, operation: str, timeout: float):
        """
        Initialize TimeoutError.

        Args:
            operation: Operation that timed out
            timeout: Timeout duration in seconds
        """
        self.operation = operation
        self.timeout = timeout
        super().__init__(f"Operation '{operation}' timed out after {timeout}s", "TIMEOUT")


class ValidationError(AgentError):
    """Exception raised when validation fails."""

    def __init__(self, model_name: str, errors: list[str]):
        """
        Initialize ValidationError.

        Args:
            model_name: Name of the model that failed validation
            errors: List of validation error messages
        """
        self.model_name = model_name
        self.errors = errors
        super().__init__(f"Validation failed for '{model_name}': {'; '.join(errors)}", "VALIDATION")


class MCPServerError(AgentError):
    """Exception raised when MCP server operations fail."""

    def __init__(self, server_url: str, message: str, error_code: Optional[str] = None):
        """
        Initialize MCPServerError.

        Args:
            server_url: URL of the MCP server
            message: Error message
            error_code: Optional error code
        """
        self.server_url = server_url
        super().__init__(f"MCP server '{server_url}' error: {message}", error_code or "MCP_ERROR")


class MissingApiKeyError(AgentError):
    """Exception raised when required API key is missing."""

    def __init__(self, api_key_name: str):
        """
        Initialize MissingApiKeyError.

        Args:
            api_key_name: Name of the missing API key
        """
        self.api_key_name = api_key_name
        super().__init__(f"Missing required API key: {api_key_name}", "API_KEY_MISSING")


class StreamingError(AgentError):
    """Exception raised during streaming operations."""

    def __init__(self, message: str, stream_id: Optional[str] = None):
        """
        Initialize StreamingError.

        Args:
            message: Error message
            stream_id: Optional stream identifier
        """
        self.stream_id = stream_id
        super().__init__(message, "STREAMING_ERROR")


class DependencyInjectionError(AgentError):
    """Exception raised during dependency injection failures."""

    def __init__(self, message: str, missing_dependency: Optional[str] = None):
        """
        Initialize DependencyInjectionError.

        Args:
            message: Error message
            missing_dependency: Optional name of missing dependency
        """
        self.missing_dependency = missing_dependency
        super().__init__(message, "DEPENDENCY_ERROR")
