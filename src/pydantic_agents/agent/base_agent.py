"""
Pydantic AI Agent Framework - Agent Core Module
"""

from typing import Any, Callable, Optional, Type, get_type_hints
from pydantic import BaseModel

from pydantic_ai import Agent
from pydantic_ai.toolsets.function import FunctionToolset
from pydantic_ai.tools import Tool

from pydantic_agents import OPENAI_GPT_4O
from pydantic_agents.models.output_models import TextResponse


class AgentConfig(BaseModel):
    """Configuration for Pydantic AI Agent."""

    model: str
    system_prompt: str
    output_type: Optional[Type[BaseModel]] = None
    tools: Optional[list[Callable]] = None
    tool_sets: Optional[list[Any]] = None  # FunctionToolset instances are stored here
    tool_timeout: Optional[float] = None
    retries: Optional[int] = None
    dependencies_type: Optional[Type[Any]] = None


class BaseAgent:
    """
    A wrapper around Pydantic AI's Agent class with additional features.

    Provides:
    - Unified async/sync interface
    - Stream support
    - Message history management
    - Dependency injection
    - Configurable tool timeouts and retries
    """

    def __init__(
        self,
        model: str = OPENAI_GPT_4O,
        system_prompt: str = "You are a helpful assistant.",
        output_type: Optional[Type[BaseModel]] = None,
        tools: Optional[list[Callable]] = None,
        tool_sets: Optional[list[FunctionToolset]] = None,
        tool_timeout: float = 30.0,
        retries: int = 3,
        dependencies_type: Optional[Type[Any]] = None,
    ):
        """
        Initialize the BaseAgent.

        Args:
            model: Model identifier (e.g., OPENAI_GPT_4O default)
            system_prompt: System prompt for the agent
            output_type: Optional Pydantic model for structured output
            tools: List of tool functions
            tool_sets: List of FunctionToolSet instances
            tool_timeout: Default timeout for tool execution (seconds)
            retries: Number of retry attempts on failure
            dependencies_type: Type for dependency injection context
        """
        self.model = model
        self.system_prompt = system_prompt
        self.output_type = output_type
        self.tools = tools or []
        self.tool_sets = tool_sets or []
        self.tool_timeout = tool_timeout
        self.retries = retries
        self.dependencies_type = dependencies_type

        # Initialize the underlying Pydantic AI Agent
        # Convert None to empty list for tools parameter
        tools_list = tools if tools is not None else []
        toolsets_list = tool_sets if tool_sets is not None else []

        self._agent = Agent(
            model=model,
            system_prompt=system_prompt,
            output_type=output_type,
            tools=tools_list,
            toolsets=toolsets_list,
        )

    async def run(
        self,
        user_message: str,
        message_history: Optional[list] = None,
        dependencies: Optional[Any] = None,
        output_type: Optional[Type[BaseModel]] = None,
    ) -> Any:
        """
        Run the agent asynchronously.

        Args:
            user_message: User's input message
            message_history: Previous conversation messages
            dependencies: Dependencies for injection
            output_type: Override output type for this run

        Returns:
            Agent response with structured output if specified
        """
        from pydantic_ai import RunContext

        # Create context for dependency injection
        ctx = RunContext(deps=dependencies) if dependencies else None

        # Run the agent
        result = await self._agent.run(
            user_message,
            message_history=message_history,
            deps=dependencies,
        )
        return result

    def run_sync(
        self,
        user_message: str,
        message_history: Optional[list] = None,
        dependencies: Optional[Any] = None,
        output_type: Optional[Type[BaseModel]] = None,
    ) -> Any:
        """
        Run the agent synchronously (for use in Python files).

        Args:
            user_message: User's input message
            message_history: Previous conversation messages
            dependencies: Dependencies for injection
            output_type: Override output type for this run

        Returns:
            Agent response with structured output if specified
        """
        import asyncio

        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()

        return loop.run_until_complete(
            self.run(user_message, message_history, dependencies, output_type)
        )

    async def run_stream(
        self,
        user_message: str,
        message_history: Optional[list] = None,
        delta: bool = True,
    ):
        """
        Run the agent with streaming response.

        Args:
            user_message: User's input message
            message_history: Previous conversation messages
            delta: If True, return only new content (preferred)
                  If False, return full accumulated content at each chunk

        Yields:
            Stream chunks from the agent
        """
        from ..context.dependencies import RunContext

        async with self._agent.run_stream(
            user_message,
            message_history=message_history,
        ) as stream:
            async for chunk in stream:
                if delta:
                    # Return only new content
                    if hasattr(chunk, "delta"):
                        yield chunk.delta
                    else:
                        yield chunk
                else:
                    # Return full accumulated content
                    yield chunk

    def register_tool(self, tool_func: Callable) -> Callable:
        """
        Register a tool function with the agent.

        Use this decorator pattern for tool registration:
        @agent.register_tool
        def my_tool(param: str) -> str:
            '''Tool description.'''
            return result

        Args:
            tool_func: The tool function to register

        Returns:
            The same function (decorator pattern)
        """
        self.tools.append(tool_func)
        return tool_func

    def register_tool_plain(self, tool_func: Callable) -> Callable:
        """
        Register a tool function without context injection.

        Use this when the tool doesn't need RunContext:
        @agent.register_tool_plain
        def my_tool(param: str) -> str:
            '''Tool description.'''
            return result

        Args:
            tool_func: The tool function to register

        Returns:
            The same function (decorator pattern)
        """
        return self.register_tool(tool_func)

    def add_toolset(self, tool_set: FunctionToolset) -> None:
        """
        Add a toolset to the agent.

        Args:
            tool_set: FunctionToolset instance containing grouped tools
        """
        self.tool_sets.append(tool_set)

    def set_system_prompt(self, new_prompt: str) -> None:
        """
        Update the agent's system prompt.

        Args:
            new_prompt: The new system prompt
        """
        self.system_prompt = new_prompt
        self._agent.system_prompt = new_prompt

    def get_message_history(self) -> list:
        """
        Get the current message history.

        Returns:
            List of messages from the last run
        """
        return self._agent.messages

    def clear_history(self) -> None:
        """Clear the agent's message history."""
        self._agent.messages = []
