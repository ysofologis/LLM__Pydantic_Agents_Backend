"""
Pydantic AI Agent Framework - Main Package

This package provides a production-ready implementation of the Pydantic AI
framework for building AI-powered applications with structured outputs,
tool integration, and dependency injection.
"""

# Global constants for OpenAI configuration
OPENAI_BASE_URL: str = "http://litellm-proxy:4000"

# Global constants for model names
# OpenAI Models
OPENAI_GPT_4O = "openai:gpt-4o"
OPENAI_GPT_4_TURBO = "openai:gpt-4-turbo"
OPENAI_GPT_35_TURBO = "openai:gpt-3.5-turbo"

# Anthropic Models
ANTHROPIC_CLAUDE_3_OPUS = "anthropic:claude-3-opus"
ANTHROPIC_CLAUDE_3_SONNET = "anthropic:claude-3-sonnet"
ANTHROPIC_CLAUDE_3_HAiku = "anthropic:claude-3-haiku"

# Embedding Models
OPENAI_EMBEDDING_3_SMALL = "openai:text-embedding-3-small"
OPENAI_EMBEDDING_3_LARGE = "openai:text-embedding-3-large"
OPENAI_EMBEDDING_ADA_002 = "openai:text-embedding-ada-002"

from pydantic_agents.agent import (
    BaseAgent,
    AgentConfig,
    ConversationManager,
    MessageHistory,
    StreamHandler,
    StreamMode,
    stream_with_display,
    PromptBuilder,
    PromptTemplate,
    RolePrompt,
)
from pydantic_agents.tools import (
    datetime_tools,
    math_tools,
    text_tools,
)
from pydantic_agents.toolsets import ToolsetManager
from pydantic_agents.context import RunContext
from pydantic_agents.mcp import MCPServerManager
from pydantic_agents.embeddings import Embedder, InMemoryVectorStore
from pydantic_agents.models import (
    TextResponse,
    AnalysisResult,
    QueryResult,
    ToolCallResult,
    AgentResponse,
)
from pydantic_agents.exceptions import (
    AgentError,
    AgentInitializationError,
    ToolExecutionError,
    TimeoutError,
    ValidationError,
    MCPServerError,
    MissingApiKeyError,
    StreamingError,
    DependencyInjectionError,
)

__version__ = "0.1.0"

__all__ = [
    # Configuration Constants
    "OPENAI_BASE_URL",
    "OPENAI_GPT_4O",
    "OPENAI_GPT_4_TURBO",
    "OPENAI_GPT_35_TURBO",
    "ANTHROPIC_CLAUDE_3_OPUS",
    "ANTHROPIC_CLAUDE_3_SONNET",
    "ANTHROPIC_CLAUDE_3_HAiku",
    "OPENAI_EMBEDDING_3_SMALL",
    "OPENAI_EMBEDDING_3_LARGE",
    "OPENAI_EMBEDDING_ADA_002",
    # Agent System
    "BaseAgent",
    "AgentConfig",
    "ConversationManager",
    "MessageHistory",
    "StreamHandler",
    "StreamMode",
    "stream_with_display",
    "PromptBuilder",
    "PromptTemplate",
    "RolePrompt",
    # Tools
    "datetime_tools",
    "math_tools",
    "text_tools",
    "ToolsetManager",
    # Context & Dependencies
    "RunContext",
    # MCP
    "MCPServerManager",
    # Embeddings
    "Embedder",
    "InMemoryVectorStore",
    # Output Models
    "TextResponse",
    "AnalysisResult",
    "QueryResult",
    "ToolCallResult",
    "AgentResponse",
    # Exceptions
    "AgentError",
    "AgentInitializationError",
    "ToolExecutionError",
    "TimeoutError",
    "ValidationError",
    "MCPServerError",
    "MissingApiKeyError",
    "StreamingError",
    "DependencyInjectionError",
    # Version
    "__version__",
]
