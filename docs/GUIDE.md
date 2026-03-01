# Pydantic AI Agent Framework - User Guide

## Overview

This guide covers the core concepts and usage patterns for the Pydantic AI Agent Framework.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Agent Configuration](#agent-configuration)
3. [Structured Outputs](#structured-outputs)
4. [Tools](#tools)
5. [Dependency Injection](#dependency-injection)
6. [Streaming](#streaming)
7. [Conversation Management](#conversation-management)
8. [Toolsets](#toolsets)
9. [Embeddings](#embeddings)
10. [MCP Integration](#mcp-integration)

## Quick Start

### Installing

```bash
pip install pydantic-ai-agents
```

For development:
```bash
pip install -e ".[dev]"
```

### Basic Usage

```python
from pydantic import BaseModel
from pydantic_agents import BaseAgent

class Response(BaseModel):
    content: str

# Create agent
agent = BaseAgent(
    model="openai:gpt-4o",
    system_prompt="You are a helpful assistant.",
    output_type=Response
)

# Run agent
result = agent.run_sync("Hello, how are you?")
print(result.content)
```

## Agent Configuration

### AgentConfig

The `AgentConfig` class provides comprehensive configuration options:

```python
from pydantic_agents import AgentConfig

config = AgentConfig(
    model="openai:gpt-4o",
    system_prompt="You are a helpful assistant.",
    output_type=Response,
    tools=[my_tool],
    tool_sets=[my_toolset],
    tool_timeout=30.0,
    retries=3,
)
```

### Model Selection

- `openai:gpt-4o` - OpenAI GPT-4o
- `openai:gpt-4-turbo` - OpenAI GPT-4 Turbo
- `openai:gpt-3.5-turbo` - OpenAI GPT-3.5 Turbo
- `anthropic:claude-3` - Anthropic Claude

## Structured Outputs

### Pydantic Model Integration

Define response models using Pydantic:

```python
from pydantic import BaseModel

class Person(BaseModel):
    name: str
    age: int
    email: Optional[str]

class Company(BaseModel):
    name: str
    employees: List[Person]
    founded_year: int
```

### Built-in Output Models

The framework provides several built-in models:

- `TextResponse` - Simple text output with confidence
- `AnalysisResult` - Analysis with summary and findings
- `QueryResult` - Database query results
- `ToolCallResult` - Tool execution results
- `AgentResponse` - Complete response with all components

Example:

```python
from pydantic_agents import BaseAgent, TextResponse

agent = BaseAgent(
    model="openai:gpt-4o",
    system_prompt="You are a helpful assistant.",
    output_type=TextResponse
)

result = agent.run_sync("What is Python?")
print(result.content)
print(result.confidence)
```

## Tools

### Registration Methods

**Method 1: Direct Passing**

```python
def my_tool(param: str) -> str:
    """Description of the tool."""
    return result

agent = BaseAgent(tools=[my_tool])
```

**Method 2: Decorator**

```python
@agent.tool_plain
def my_tool(param: str) -> str:
    """Description of the tool."""
    return result
```

### Built-in Tool Categories

**Date/Time Tools:**
- `get_current_date()` - Current date
- `get_current_time()` - Current time
- `get_current_weekday()` - Day of week
- `calculate_days_between(date1, date2)` - Days between dates
- `add_days_to_date(date, days)` - Add days to date

**Math Tools:**
- `add(a, b)` - Addition
- `subtract(a, b)` - Subtraction
- `multiply(a, b)` - Multiplication
- `divide(a, b)` - Division
- `power(base, exponent)` - Exponentiation
- `square_root(x)` - Square root

**Text Tools:**
- `word_count(text)` - Count words
- `reverse_text(text)` - Reverse string
- `upper_case(text)` - Uppercase
- `lower_case(text)` - Lowercase
- `truncate_text(text, max_length)` - Truncate string

### ToolTimeout and Retries

Configure tool behavior:

```python
agent = BaseAgent(
    model="openai:gpt-4o",
    tool_timeout=60.0,  # 60 second timeout
    retries=3,          # 3 retry attempts
)
```

## Dependency Injection

### Context System

Use `RunContext` to pass dependencies:

```python
from pydantic_agents import BaseAgent, RunContext

@dataclass
class UserContext:
    username: str
    user_id: int
    api_key: str

# Create agent with dependencies
agent = BaseAgent(
    model="openai:gpt-4o",
    dependencies_type=UserContext,
)

# Use context in tools
@agent.tool
async def get_user_data(ctx: RunContext[UserContext]) -> str:
    user = ctx.deps
    return f"User: {user.username} (ID: {user.user_id})"

# Run with dependencies
result = agent.run_sync("Get user data", dependencies=UserContext(...))
```

### Dynamic System Prompt Enhancement

```python
@agent.system_prompt
def add_user_context(ctx: RunContext[UserContext]) -> str:
    return f"The current user is {ctx.deps.username}"
```

## Streaming

### Stream Mode

```python
from pydantic_agents import StreamMode, StreamHandler

# Delta mode - only new content (recommended)
handler = StreamHandler(mode=StreamMode.DELTA)

# Full mode - accumulated content
handler = StreamHandler(mode=StreamMode.FULL)
```

### Real-time Streaming

```python
async def handle_streaming_response():
    async for chunk in agent.run_stream("讲个笑话"):
        print(chunk, end="", flush=True)
    print()
```

### Stream Handler with Progress

```python
async def stream_with_progress():
    def display(chunk):
        print(chunk, end="", flush=True)
    
    async for chunk in agent.run_stream("Tell me a story"):
        display(chunk)

    handler = StreamHandler(output_callback=display)
```

## Conversation Management

### ConversationManager

```python
from pydantic_agents import ConversationManager

# Create conversation manager
manager = ConversationManager()

# Add messages
manager.add_user_message("Hello")
manager.add_assistant_message("Hi there!")

# Get context for next turn
context = manager.get_context(mode="all_messages")
```

### Multi-turn Conversations

```python
def chat_loop():
    manager = ConversationManager()
    agent = BaseAgent(
        model="openai:gpt-4o",
        system_prompt="You are a helpful assistant."
    )
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        
        result = agent.run_sync(user_input, message_history=manager.get_recent_messages())
        print(f"Assistant: {result.content}")
        
        manager.add_user_message(user_input)
        manager.add_assistant_message(result.content)
```

### History Modes

- `all_messages` - Complete conversation history
- `new_messages` - Most recent exchange only

## Toolsets

### Creating Toolsets

```python
from pydantic_agents import ToolsetManager

manager = ToolsetManager()

# Create predefined toolsets
datetime_toolset = manager.create_datetime_toolset()
math_toolset = manager.create_math_toolset()
text_toolset = manager.create_text_toolset()

# Add to agent
agent = BaseAgent(
    model="openai:gpt-4o",
    tool_sets=[datetime_toolset, math_toolset, text_toolset]
)
```

### All Default Toolsets

```python
# Create all defaults at once
toolsets = manager.create_all_default_toolsets()
agent = BaseAgent(tool_sets=toolsets)
```

## Embeddings

### Using the Embedder

```python
from pydantic_agents import Embedder, InMemoryVectorStore

embedder = Embedder()

# Single embedding
embedding = await embedder.embed_query("some text")

# Batch embeddings
embeddings = await embedder.embed_many(["text1", "text2"])
```

### Vector Search

```python
vector_store = InMemoryVectorStore()

# Add vectors
vector_store.add(id="doc1", vector=embedding1, metadata={"title": "Doc 1"})

# Search
results = vector_store.search(query_embedding, k=5, threshold=0.5)

for doc_id, similarity, metadata in results:
    print(f"Match: {doc_id} (similarity: {similarity:.2f})")
```

## MCP Integration

### Server Connection

```python
from pydantic_agents import MCPServerManager

manager = MCPServerManager()
manager.add_server("http://localhost:8000/mcp", name="local_server")
manager.connect("local_server")
```

### Using MCP Toolsets

```python
server = manager.get_connection("local_server")
toolset = manager.get_toolset("local_server")

agent = BaseAgent(
    model="openai:gpt-4o",
    tool_sets=[toolset]
)
```

## Best Practices

1. **Use Structured Outputs**: Always specify an `output_type` for type safety.

2. **Set Appropriate Timeouts**: Configure `tool_timeout` based on your tools' expectedduration.

3. **Manage Conversation History**: Use `ConversationManager` for multi-turn conversations.

4. **Validate Inputs**: Always validate tool inputs before execution.

5. **Handle Errors**: Use try/except blocks and check for `AgentError` exceptions.

6. **Use Context for Secrets**: Pass sensitive data via `RunContext` instead of hardcoding.

7. **Cache Embeddings**: Use `InMemoryVectorStore` to cache frequently accessed embeddings.

## Error Handling

### Common Exceptions

```python
from pydantic_agents import (
    AgentError,
    AgentInitializationError,
    ToolExecutionError,
    TimeoutError,
    ValidationError,
)

try:
    result = agent.run_sync("Hello")
except TimeoutError as e:
    print(f"Request timed out: {e}")
except ValidationError as e:
    print(f"Validation failed: {e}")
```
