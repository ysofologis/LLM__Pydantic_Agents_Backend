# Pydantic AI Agent Framework

A Production-Ready Agentic Framework Implementation using Pydantic AI.

## Overview

This project implements a comprehensive Pydantic AI agent system that demonstrates all core features of the framework, providing a modular, type-safe, and production-ready foundation for building AI-powered applications.

## Features

- **Structured Outputs**: Full Pydantic model integration with validation
- **Streaming Support**: Real-time response streaming with delta mode
- **Tool System**: Flexible tool registration with decorators and direct passing
- **Dependency Injection**: Context-based dependency injection for tools
- **Message History**: Conversation state management and persistence
- **Toolsets**: Predefined tool groupings for common use cases
- **Built-in Tools**: Web search and code execution integration
- **Embeddings**: Text embedding generation and similarity search
- **MCP Integration**: Model Context Protocol server support
- **Error Handling**: Custom exceptions with retry logic and logging

## Installation

```bash
pip install -e .
```

For development:
```bash
pip install -e ".[dev]"
```

## Configuration

Copy the `.env.example` file to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

### Custom OpenAI Base URL

By default, this framework uses `http://litellm-proxy:4000` as the OpenAI base URL instead of the default `https://api.openai.com`. This can be reconfigured by changing the `OPENAI_BASE_URL` constant in `src/pydantic_agents/__init__.py`.

#### Using LiteLLM Proxy

This configuration is designed to work with a LiteLLM proxy for:
- Unified API access across multiple LLM providers
- Cost monitoring and tracking
- Rate limiting management
- Load balancing

## Usage

See the `examples/` directory for sample implementations.

### Quick Start Example

```python
from pydantic import BaseModel
from pydantic_agents import BaseAgent, OPENAI_GPT_4O

class Response(BaseModel):
    content: str

agent = BaseAgent(
    model=OPENAI_GPT_4O,  # Uses constant for model name
    system_prompt="You are a helpful assistant.",
    output_type=Response
)

result = agent.run_sync("Hello, world!")
print(result.content)
```

## Documentation

Refer to the `docs/` directory for detailed API documentation and user guides.

## Project Structure

```
src/pydantic_agents/
├── __init__.py          # Global constants (OPENAI_BASE_URL, model names)
├── agent/               # Agent core functionality
│   ├── __init__.py
│   ├── base_agent.py
│   ├── conversation.py
│   └── prompt_builder.py
├── tools/               # Tool definitions
│   ├── __init__.py
│   ├── base.py
│   ├── datetime_tools.py
│   ├── math_tools.py
│   └── text_tools.py
├── toolsets/            # Tool grouping
│   ├── __init__.py
│   └── manager.py
├── context/             # Dependency injection
│   ├── __init__.py
│   └── dependencies.py
├── mcp/                 # MCP integration
│   ├── __init__.py
│   └── server_manager.py
├── embeddings/          # Embedding models
│   ├── __init__.py
│   └── vector_store.py
└── models/              # Output models
    ├── __init__.py
    └── output_models.py
```

## Global Constants

The framework provides global constants for easy configuration:

- `OPENAI_BASE_URL`: Custom OpenAI base URL (default: `http://litellm-proxy:4000`)
- `OPENAI_GPT_4O`, `OPENAI_GPT_4_TURBO`, `OPENAI_GPT_35_TURBO`: Model names
- `ANTHROPIC_CLAUDE_3_OPUS`, `ANTHROPIC_CLAUDE_3_SONNET`: Anthropic model names
- `OPENAI_EMBEDDING_3_SMALL`, `OPENAI_EMBEDDING_3_LARGE`: Embedding model names

## Requirements

- Python 3.10+
- Pydantic 2.0+
- Pydantic AI 0.1.0+

## License

MIT License
