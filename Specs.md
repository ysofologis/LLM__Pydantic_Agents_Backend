
# Pydantic AI Agent Framework - Technical Specification Document

## Project Overview

### Project Name
**Pydantic AI Agent System** - A Production-Ready Agentic Framework Implementation

### Project Purpose
Build a comprehensive Pydantic AI agent system that demonstrates all core features of the framework, providing a modular, type-safe, and production-ready foundation for building AI-powered applications.

### Target Users
- Developers building AI agent applications
- Teams requiring type-safe LLM integrations
- Production systems needing structured outputs and robust error handling

---

## Section 1: Core Infrastructure

### 1.1 Environment Configuration

**Requirement ID**: ENV-001

**Specification**:
- Implement a configuration management system using `python-dotenv`
- Support loading API keys from `.env` files
- Environment file must contain: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` (optional)
- Create a `.env.example` template file showing all required environment variables

**Implementation Notes**:
- Use `dotenv` library for environment variable loading
- Support multiple LLM providers (OpenAI, Anthropic)
- Provide clear error messages when required environment variables are missing

### 1.2 Virtual Environment Setup

**Requirement ID**: ENV-002

**Specification**:
- Define `pyproject.toml` with all project dependencies
- Use `uv` or `pip` compatible dependency specification
- Dependencies must include: `pydantic-ai`, `python-dotenv`, `jupyterlab` (dev)

**Minimum Dependencies**:
```
pydantic-ai>=0.1.0
python-dotenv>=1.0.0
pydantic>=2.0.0
sqlite3 (standard library)
```

---

## Section 2: Agent Core Functionality

### 2.1 Basic Agent Creation

**Requirement ID**: AGENT-001

**Specification**:
- Create a `BaseAgent` class that wraps Pydantic AI's Agent
- Support initialization with model name, system prompt, and optional configuration
- Support both synchronous and asynchronous execution patterns
- Default model should be `openai:gpt-4o`

**Class Interface**:
```
AgentConfig:
  - model: str (required)
  - system_prompt: str (required)
  - output_type: Optional[Type[BaseModel]]
  - tools: Optional[List[Callable]]
  - tool_sets: Optional[List[FunctionToolSet]]
  - tool_timeout: Optional[float]
  - retries: Optional[int]
```

### 2.2 Async/Await Support

**Requirement ID**: AGENT-002

**Specification**:
- Implement both `run()` and `run_sync()` methods
- `run()` must return a coroutine for async contexts
- `run_sync()` must work in synchronous contexts (Python files)
- Provide clear documentation on when to use each method

---

## Section 3: Structured Outputs

### 3.1 Pydantic Model Integration

**Requirement ID**: OUTPUT-001

**Specification**:
- Support Pydantic BaseModel classes as output types
- The agent must automatically validate and parse LLM responses into the specified model
- Support nested Pydantic models for complex data structures
- Provide validation error handling when output doesn't match schema

**Implementation Requirements**:
```python
# Must support patterns like:
class Person(BaseModel):
    name: str
    age: int
    email: Optional[str]

class Company(BaseModel):
    name: str
    employees: List[Person]
    founded_year: int
```

### 3.2 Built-in Output Models

**Requirement ID**: OUTPUT-002

**Specification**:
Create the following predefined output models for common use cases:

1. **TextResponse**: Simple text output wrapper
   - `content: str`
   - `confidence: Optional[float]`

2. **AnalysisResult**: For analysis-type queries
   - `summary: str`
   - `key_findings: List[str]`
   - `metadata: Dict[str, Any]`

3. **QueryResult**: For database/query operations
   - `results: List[Dict]`
   - `row_count: int`
   - `execution_time_ms: float`

---

## Section 4: Streaming Responses

### 4.1 Stream Implementation

**Requirement ID**: STREAM-001

**Specification**:
- Implement `run_stream()` method for streaming responses
- Support two modes:
  - **Full Accumulation**: Returns full response at each chunk (deprecated but documented)
  - **Delta Mode**: Returns only new content (preferred)
- Use `delta=True` parameter to enable delta mode

### 4.2 Stream Handler

**Requirement ID**: STREAM-002

**Specification**:
- Create a `StreamHandler` class for managing streaming responses
- Must support:
  - Real-time output display
  - Buffer management
  - Cancellation support
  - Progress indication

---

## Section 5: Message History Management

### 5.1 History Tracking

**Requirement ID**: HISTORY-001

**Specification**:
- Implement message history storage and retrieval
- Support two history modes:
  - `all_messages`: Complete conversation history
  - `new_messages`: Only the most recent exchange

### 5.2 History Integration

**Requirement ID**: HISTORY-002

**Specification**:
- Messages must be passed to subsequent agent runs via `message_history` parameter
- History must include:
  - System messages
  - User messages
  - Assistant responses
  - Tool calls and results

### 5.3 Multi-Turn Conversation Handler

**Requirement ID**: HISTORY-003

**Specification**:
- Create a `ConversationManager` class that:
  - Maintains conversation state
  - Provides methods to continue conversations
  - Supports conversation memory limits
  - Implements automatic history pruning for long conversations

---

## Section 6: System Prompts and Instructions

### 6.1 Prompt Types

**Requirement ID**: PROMPT-001

**Specification**:
- Support both `system_prompt` and `instructions` parameters
- Document the critical difference:
  - `system_prompt`: Transfers with message history to other agents
  - `instructions`: Agent-specific, does NOT transfer with history

### 6.2 Prompt Builder

**Requirement ID**: PROMPT-002

**Specification**:
- Create a `PromptBuilder` class for constructing dynamic prompts
- Support prompt templates with variable interpolation
- Provide role-based prompt templates (assistant, analyst, coder, etc.)

---

## Section 7: Tool System

### 7.1 Tool Registration Methods

**Requirement ID**: TOOL-001

**Specification**:
Implement two tool registration methods:

**Method A - Direct Passing**:
```python
def my_tool(param: str) -> str:
    """Tool description."""
    return result

agent = Agent(tools=[my_tool])
```

**Method B - Decorator Pattern**:
```python
@agent.tool_plain
def my_tool(param: str) -> str:
    """Tool description."""
    return result
```

**Note**: Use `@agent.tool` when context injection is needed, `@agent.tool_plain` otherwise.

### 7.2 Type Hinting Requirements

**Requirement ID**: TOOL-002

**Specification**:
- All tool functions MUST include type hints for:
  - Input parameters
  - Return types
- Include docstrings for all tools
- Type hints are used by Pydantic AI to validate inputs

### 7.3 Tool Categories

**Requirement ID**: TOOL-003

**Specification**:
Create the following tool categories:

**Category 1: Information Tools**
- `get_current_time()` - Returns current timestamp
- `get_weather(city: str)` - Returns weather for a city
- `search_web(query: str)` - Web search functionality

**Category 2: Computation Tools**
- `calculate(expression: str)` - Mathematical calculations
- `calculate_bmi(weight_kg: float, height_m: float)` - BMI calculation
- `convert_currency(amount: float, from_currency: str, to_currency: str)` - Currency conversion

**Category 3: Data Tools**
- `query_database(query: str)` - Database query execution
- `get_user_profile(user_id: str)` - User data retrieval

### 7.4 Tool Error Handling

**Requirement ID**: TOOL-004

**Specification**:
- Implement timeout handling per tool
- Configure default timeout: 30 seconds
- Implement retry mechanism:
  - Default retry count: 3
  - Retry on timeout and transient errors
  - Provide clear error messages on failure

---

## Section 8: Dependency Injection

### 8.1 Context System

**Requirement ID**: CONTEXT-001

**Specification**:
- Implement `RunContext` for passing dependencies to agents and tools
- Support simple types (str, int, float)
- Support complex types (dataclasses, database connections, API clients)

### 8.2 Dependency Types

**Requirement ID**: CONTEXT-002

**Specification**:
Support the following dependency injection scenarios:

**Simple Dependencies**:
```python
agent = Agent(
    model="openai:gpt-4o",
    dependencies_type=int,  # Single value like a number
)
```

**Dataclass Dependencies**:
```python
@dataclass
class UserContext:
    username: str
    user_id: int
    preferences: Dict[str, Any]

agent = Agent(
    model="openai:gpt-4o",
    dependencies_type=UserContext,
)
```

**Database Dependencies**:
```python
agent = Agent(
    model="openai:gpt-4o",
    dependencies_type=sqlite3.Connection,
)
```

### 8.3 Context Access in Tools

**Requirement ID**: CONTEXT-003

**Specification**:
- Tools must receive `RunContext` as first parameter when using dependency injection
- Context accessed via `ctx.deps` attribute
- Example pattern:
```python
@agent.tool
async def query_db(ctx: RunContext[MyDependencies], query: str) -> str:
    connection = ctx.deps.db_connection
    # Execute query...
```

### 8.4 Dynamic System Prompt Enhancement

**Requirement ID**: CONTEXT-004

**Specification**:
- Implement `@agent.system_prompt` decorator for dynamic prompt enhancement
- Use case: Inject user-specific information into system prompts at runtime
- Pattern:
```python
@agent.system_prompt
def add_user_context(ctx: RunContext[UserContext]) -> str:
    return f"The current user is {ctx.deps.username}"
```

---

## Section 9: Toolsets

### 9.1 FunctionToolSet Creation

**Requirement ID**: TOOLSET-001

**Specification**:
- Implement tool grouping using `FunctionToolSet`
- Group related tools into logical sets
- Support both agent-level and request-level toolset assignment

### 9.2 Predefined Toolsets

**Requirement ID**: TOOLSET-002

**Specification**:
Create the following standard toolsets:

**DateTimeTools**:
- `get_current_date()`
- `get_current_time()`
- `get_current_weekday()`
- `calculate_days_between(date1: str, date2: str)`

**MathTools**:
- `add(a: float, b: float)`
- `subtract(a: float, b: float)`
- `multiply(a: float, b: float)`
- `divide(a: float, b: float)`
- `power(base: float, exponent: float)`

**TextTools**:
- `word_count(text: str)`
- `reverse_text(text: str)`
- `upper_case(text: str)`
- `lower_case(text: str)`

---

## Section 10: Built-in Tools

### 10.1 Web Search Tool

**Requirement ID**: BUILTIN-001

**Specification**:
- Integrate Pydantic AI's `WebSearchTool`
- Use appropriate model (`OpenAIRealtimeModel`)
- Return search results with source attribution

**Implementation Requirements**:
```python
from pydantic_ai.models.openai import OpenAIRealtimeModel
from pydantic_ai import WebSearchTool

model = OpenAIRealtimeModel("gpt-4o")
agent = Agent(model=model, builtin_tools=[WebSearchTool()])
```

### 10.2 Code Execution Tool

**Requirement ID**: BUILTIN-002

**Specification**:
- Integrate Pydantic AI's `CodeExecutionTool`
- Execute Python code in a sandboxed environment
- Return execution results and any output

**Implementation Requirements**:
```python
from pydantic_ai import CodeExecutionTool

agent = Agent(
    model="openai:gpt-4o",
    builtin_tools=[CodeExecutionTool()]
)
```

### 10.3 Execution Result Verification

**Requirement ID**: BUILTIN-003

**Specification**:
- Provide method to verify if built-in tools were used
- Access via `response.builtin_tool_calls`
- Log which tools were executed for debugging

---

## Section 11: Embedding Models

### 11.1 Embedder Implementation

**Requirement ID**: EMBED-001

**Specification**:
- Implement `Embedder` for generating text embeddings
- Support embedding single queries and batch embedding
- Default model: `openai:text-embedding-3-small`

**Interface**:
```python
# Single query
embedding = await embedder.embed_query("text to embed")

# Batch
embeddings = await embedder.embed_many(["text1", "text2", "text3"])
```

### 11.2 Embedding Storage

**Requirement ID**: EMBED-002

**Specification**:
- Create vector storage interface for embeddings
- Support common vector databases (optional implementation)
- Provide simple in-memory fallback for testing

### 11.3 Similarity Search

**Requirement ID**: EMBED-003

**Specification**:
- Implement cosine similarity calculation between embeddings
- Provide basic semantic search functionality
- Support threshold-based filtering of results

---

## Section 12: MCP Integration

### 12.1 MCP Server Connection

**Requirement ID**: MCP-001

**Specification**:
- Support connection to MCP servers via `MCPStreamableHTTP`
- Configure server URL and transport
- Automatic tool discovery from MCP servers

**Implementation Requirements**:
```python
from pydantic_ai.mcp import MCPStreamableHTTP

server = MCPStreamableHTTP("http://localhost:8000/mcp")
agent = Agent(model="openai:gpt-4o", tool_sets=[server])
```

### 12.2 MCP Tool Mapping

**Requirement ID**: MCP-002

**Specification**:
- Tools from MCP servers must be accessible as native Pydantic AI tools
- Support tool result deserialization
- Handle MCP-specific error responses

### 12.3 MCP Server Management

**Requirement ID**: MCP-003

**Specification**:
- Create `MCPServerManager` class for:
  - Server connection management
  - Connection pooling
  - Health checks
  - Automatic reconnection

---

## Section 13: Error Handling and Reliability

### 13.1 Exception Handling

**Requirement ID**: ERROR-001

**Specification**:
- Implement custom exception classes:
  - `AgentInitializationError`
  - `ToolExecutionError`
  - `TimeoutError`
  - `ValidationError`
  - `MCPServerError`

### 13.2 Retry Logic

**Requirement ID**: ERROR-002

**Specification**:
- Implement exponential backoff for retries
- Configure max retry attempts per operation
- Distinguish between retryable and non-retryable errors

### 13.3 Logging

**Requirement ID**: ERROR-003

**Specification**:
- Implement structured logging throughout
- Log levels: DEBUG, INFO, WARNING, ERROR
- Include request/response tracking for debugging

---

## Section 14: Testing Requirements

### 14.1 Unit Tests

**Requirement ID**: TEST-001

**Specification**:
- Test all core functionality with mock LLM responses
- Test tool registration and execution
- Test dependency injection scenarios

### 14.2 Integration Tests

**Requirement ID**: TEST-002

**Specification**:
- Test full agent workflows with real API calls
- Test tool chains and error scenarios
- Test MCP server integration (if available)

### 14.3 Test Fixtures

**Requirement ID**: TEST-003

**Specification**:
- Provide common test fixtures:
  - Mock API keys
  - Sample Pydantic models
  - Test database connections
  - Sample tool definitions

---

## Section 15: Documentation Requirements

### 15.1 API Documentation

**Requirement ID**: DOC-001

**Specification**:
- Document all public classes and methods
- Include docstrings with:
  - Parameter descriptions
  - Return type descriptions
  - Usage examples
  - Exception specifications

### 15.2 User Guide

**Requirement ID**: DOC-002

**Specification**:
- Create comprehensive user guide covering:
  - Quick start guide
  - Configuration options
  - Tool creation tutorial
  - Best practices
  - Migration guide from other frameworks

### 15.3 Examples

**Requirement ID**: DOC-003

**Specification**:
- Provide example implementations:
  - Simple Q&A bot
  - Tool-augmented assistant
  - Multi-agent system
  - RAG application with embeddings

---

## Section 16: Project Structure

### 16.1 Directory Layout

**Requirement ID**: STRUCT-001

**Specification**:
```
pydantic-ai-project/
├── src/
│   ├── __init__.py
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── base_agent.py
│   │   ├── conversation.py
│   │   └── prompt_builder.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── datetime_tools.py
│   │   ├── math_tools.py
│   │   └── text_tools.py
│   ├── toolsets/
│   │   ├── __init__.py
│   │   └── manager.py
│   ├── context/
│   │   ├── __init__.py
│   │   └── dependencies.py
│   ├── mcp/
│   │   ├── __init__.py
│   │   └── server_manager.py
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── vector_store.py
│   └── models/
│       ├── __init__.py
│       └── output_models.py
├── tests/
│   ├── __init__.py
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── examples/
│   ├── basic_agent.py
│   ├── tool_assistant.py
│   ├── multi_agent.py
│   └── rag_app.py
├── docs/
│   ├── README.md
│   ├── API.md
│   └── GUIDE.md
├── .env.example
├── pyproject.toml
└── README.md
```

### 16.2 Configuration Files

**Requirement ID**: STRUCT-002

**Specification**:
- Create `pyproject.toml` with proper metadata
- Create `.env.example` template
- Create `pytest.ini` or `pyproject.toml` test configuration

---

## Section 17: Acceptance Criteria

### 17.1 Core Functionality

**Acceptance Test**: Basic Agent
- [ ] Agent can be created with model and system prompt
- [ ] Agent can process queries and return responses
- [ ] Async/await patterns work correctly

### 17.2 Structured Outputs

**Acceptance Test**: Output Types
- [ ] Pydantic models can be specified as output types
- [ ] Responses are validated against the model
- [ ] Nested models work correctly

### 17.3 Tools

**Acceptance Test**: Tool System
- [ ] Tools can be registered via list
- [ ] Tools can be registered via decorator
- [ ] Tools receive correct parameters
- [ ] Tool timeouts and retries work

### 17.4 Dependencies

**Acceptance Test**: Context System
- [ ] Simple dependencies can be injected
- [ ] Dataclass dependencies work
- [ ] Context is accessible in tools
- [ ] System prompt enhancement works

### 17.5 Advanced Features

**Acceptance Test**: Feature Set
- [ ] Streaming responses work
- [ ] Message history is maintained
- [ ] Toolsets can be created and used
- [ ] Built-in tools (web search, code execution) work
- [ ] Embeddings can be generated
- [ ] MCP integration connects to servers

---

## Section 18: Implementation Guidelines

### 18.1 Coding Standards

**Specification**:
- Follow PEP 8 style guidelines
- Use type hints throughout
- Include docstrings for all public interfaces
- Use dataclasses where appropriate

### 18.2 Naming Conventions

**Specification**:
- Classes: `CamelCase` (e.g., `BaseAgent`)
- Functions/methods: `snake_case` (e.g., `get_current_time`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `DEFAULT_TIMEOUT`)
- Private members: prefix with underscore

### 18.3 Performance Considerations

**Specification**:
- Use async/await for I/O-bound operations
- Implement connection pooling for database dependencies
- Cache embeddings when appropriate
- Implement rate limiting for external APIs

---

## Appendix A: Feature Checklist

| Feature | Status | Priority |
|---------|--------|----------|
| Basic Agent Creation | Required | Critical |
| Structured Outputs | Required | Critical |
| Streaming Responses | Required | High |
| Message History | Required | High |
| System Prompts vs Instructions | Required | High |
| Tool Registration (Direct) | Required | Critical |
| Tool Registration (Decorator) | Required | Critical |
| Dependency Injection | Required | High |
| Toolsets | Required | Medium |
| Tool Timeouts/Retries | Required | Medium |
| Built-in Web Search | Required | Medium |
| Built-in Code Execution | Required | Medium |
| Embedding Models | Required | Medium |
| MCP Integration | Required | Medium |
| Error Handling | Required | High |
| Testing | Required | High |
| Documentation | Required | High |

---

## Appendix B: Version Requirements

### Minimum Versions
- Python: 3.10+
- Pydantic: 2.0+
- Pydantic AI: 0.1.0+

### Recommended Additions
- `pytest` for testing
- `pytest-asyncio` for async tests
- `httpx` for HTTP client
- `loguru` for logging

---

*Document Version: 1.0*  
*Created for: Pydantic AI Agent Framework Implementation*  
*Purpose: Implementation Instructions for Coding Agent*
