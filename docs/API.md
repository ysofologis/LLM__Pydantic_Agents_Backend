# Pydantic AI Agent Framework - API Documentation

## Overview

This document provides comprehensive API documentation for the Pydantic AI Agent Framework.

## Package Structure

```
pydantic_agents/
├── agent/              # Agent core functionality
├── tools/              # Tool definitions
├── toolsets/           # Tool grouping
├── context/            # Dependency injection
├── mcp/                # MCP integration
├── embeddings/         # Embedding models
├── models/             # Output models
└── exceptions.py       # Custom exceptions
```

## Main Classes and Functions

### BaseAgent

The core agent class that wraps Pydantic AI's Agent with additional features.

#### Constructor

```python
BaseAgent(
    model: str = "openai:gpt-4o",
    system_prompt: str = "You are a helpful assistant.",
    output_type: Optional[Type[BaseModel]] = None,
    tools: Optional[list[Callable]] = None,
    tool_sets: Optional[list[FunctionToolSet]] = None,
    tool_timeout: float = 30.0,
    retries: int = 3,
    dependencies_type: Optional[Type[Any]] = None,
)
```

#### Methods

##### run()

```python
async def run(
    user_message: str,
    message_history: Optional[list] = None,
    dependencies: Optional[Any] = None,
    output_type: Optional[Type[BaseModel]] = None,
) -> Any
```

Run the agent asynchronously.

##### run_sync()

```python
def run_sync(
    user_message: str,
    message_history: Optional[list] = None,
    dependencies: Optional[Any] = None,
    output_type: Optional[Type[BaseModel]] = None,
) -> Any
```

Run the agent synchronously.

##### run_stream()

```python
async def run_stream(
    user_message: str,
    message_history: Optional[list] = None,
    delta: bool = True,
)
```

Run the agent with streaming response.

##### register_tool()

```python
def register_tool(self, tool_func: Callable) -> Callable
```

Register a tool function using decorator pattern.

##### add_toolset()

```python
def add_toolset(tool_set: FunctionToolSet) -> None
```

Add a toolset to the agent.

##### set_system_prompt()

```python
def set_system_prompt(new_prompt: str) -> None
```

Update the agent's system prompt.

### AgentConfig

Configuration class for agent initialization.

```python
AgentConfig(
    model: str,
    system_prompt: str,
    output_type: Optional[Type[BaseModel]] = None,
    tools: Optional[list[Callable]] = None,
    tool_sets: Optional[list[FunctionToolSet]] = None,
    tool_timeout: Optional[float] = None,
    retries: Optional[int] = None,
    dependencies_type: Optional[Type[Any]] = None,
)
```

### ConversationManager

Manages multi-turn conversations with message history.

#### Methods

- `add_message(role, content, tool_call_id=None, tool_name=None)`
- `add_user_message(content)`
- `add_assistant_message(content)`
- `add_system_message(content)`
- `add_tool_call(tool_name, tool_input, tool_call_id)`
- `add_tool_result(tool_call_id, result, success=True)`
- `get_recent_messages(n=None)`
- `get_context(mode="all_messages")`
- `clear_history()`
- `to_dict()` - Convert to dictionary
- `from_dict(data)` - Create from dictionary

### StreamHandler

Handles streaming responses with various modes.

#### Constructor

```python
StreamHandler(
    mode: StreamMode = StreamMode.DELTA,
    output_callback: Optional[Callable[[str], None]] = None,
    progress_callback: Optional[Callable[[StreamStatus], None]] = None,
    max_buffer_size: int = 10000,
)
```

#### Methods

- `handle_stream(stream)` - Process a streaming response
- `get_accumulated_content()` - Get full accumulated content
- `get_status()` - Get current streaming status
- `cancel()` - Cancel the streaming operation
- `reset()` - Reset handler for new stream

### PromptBuilder

Builds dynamic prompts with variable substitution.

#### Methods

- `add_template(name, template)`
- `add_role(role, system_prompt)`
- `build_prompt(template_name, role=None, **kwargs)`
- `get_role_prompt(role)`

### MCPServerManager

Manages MCP server connections.

#### Methods

- `add_server(server_url, name=None)`
- `connect(server_name)`
- `get_connection(server_name)`
- `disconnect(server_name)`
- `reconnection(server_name)`
- `get_healthy_servers()`
- `get_unhealthy_servers()`

### Embedder

Generates text embeddings.

#### Constructor

```python
Embedder config: EmbedderConfig = EmbedderConfig(
    model_name: str = "openai:text-embedding-3-small",
    dimensions: Optional[int] = None,
    timeout: float = 60.0,
    batch_size: int = 100,
)
```

#### Methods

- `embed_query(text)` - Embed single query
- `embed_many(texts)` - Embed multiple texts

### InMemoryVectorStore

In-memory vector storage for embeddings.

#### Methods

- `add(id, vector, metadata=None)`
- `add_many(ids, vectors, metadata=None)`
- `search(query_vector, k=5, threshold=None)`
- `get(id)`
- `delete(id)`
- `clear()`
- `len(vector_store)` - Number of vectors
- `ids()` - List all IDs

## Output Models

### TextResponse

```python
class TextResponse(BaseModel):
    content: str
    confidence: Optional[float] = None
```

### AnalysisResult

```python
class AnalysisResult(BaseModel):
    summary: str
    key_findings: list[str]
    metadata: dict[str, Any]
```

### QueryResult

```python
class QueryResult(BaseModel):
    results: list[dict[str, Any]]
    row_count: int
    execution_time_ms: float
```

### ToolCallResult

```python
class ToolCallResult(BaseModel):
    tool_name: str
    success: bool
    result: Any
    error: Optional[str] = None
```

### AgentResponse

```python
class AgentResponse(BaseModel):
    content: str
    tool_calls: list[dict[str, Any]]
    tool_results: list[dict[str, Any]]
    metadata: dict[str, Any]
```

## Context and Dependencies

### RunContext

```python
class RunContext(BaseModel, Generic[T]):
    deps: T
    
    def get(key: str) -> Any:
```

## Toolsets

### ToolsetManager

```python
class ToolsetManager(BaseModel):
    def create_datetime_toolset() -> FunctionToolSet
    def create_math_toolset() -> FunctionToolSet
    def create_text_toolset() -> FunctionToolSet
    def create_all_default_toolsets() -> list[FunctionToolSet]
```

## Custom Exceptions

### AgentError (base exception)

- `message` - Error message
- `error_code` - Error code for categorization

### Derived Exceptions

- `AgentInitializationError` - Agent initialization failed
- `ToolExecutionError` - Tool execution failed
- `TimeoutError` - Operation timed out
- `ValidationError` - Validation failed
- `MCPServerError` - MCP server error
- `MissingApiKeyError` - Missing API key
- `StreamingError` - Streaming operation error
- `DependencyInjectionError` - Dependency injection failed

## Configuration

### pyproject.toml

```toml
[project]
name = "pydantic-ai-agents"
version = "0.1.0"
dependencies = [
    "pydantic-ai>=0.1.0",
    "python-dotenv>=1.0.0",
    "pydantic>=2.0.0",
    "httpx>=0.27.0",
]

[project.optional-dependencies]
dev = [
    "jupyterlab",
    "pytest",
    "pytest-asyncio",
    "httpx",
    "loguru",
]
```

### .env Configuration

```bash
# Required
OPENAI_API_KEY=your-api-key

# Optional
ANTHROPIC_API_KEY=your-anthropic-key
DEFAULT_MODEL=openai:gpt-4o
EMBEDDING_MODEL=openai:text-embedding-3-small
```

## Testing

### Running Tests

```bash
# Unit tests
pytest tests/unit

# Integration tests
pytest tests/integration

# All tests
pytest

# With coverage
pytest --cov=src --cov-report=html
```

### Test Fixtures

The `tests/fixtures/` directory contains reusable fixtures:
- `mock_api_key` - Sets up mock API keys
- `simple_agent` - Basic agent for testing
- `complex_agent` - Agent with complex output
- `agent_with_tools` - Agent with sample tools
- `stream_handler` - Stream handler instance
- `prompt_builder` - Prompt builder instance

## Examples

See the `examples/` directory for complete examples:
- `basic_agent.py` - Simple Q&A bot
- `tool_assistant.py` - Tool-augmented agent
- `multi_agent.py` - Multi-agent system
- `rag_app.py` - RAG application

## Versioning

This project follows Semantic Versioning (SemVer).
Current version: 0.1.0

## License

MIT License
