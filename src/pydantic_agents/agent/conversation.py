"""
Message History Management for Pydantic AI Agents.
"""

from typing import Any, Optional
from collections import deque
from pydantic import BaseModel


class MessageHistory(BaseModel):
    """Represents the message history for an agent."""

    system_messages: list[str] = []
    user_messages: list[str] = []
    assistant_responses: list[str] = []
    tool_calls: list[dict[str, Any]] = []
    tool_results: list[dict[str, Any]] = []


class ConversationManager(BaseModel):
    """
    Manages multi-turn conversations with message history.

    Features:
    - Maintains conversation state
    - Supports message memory limits
    - Automatic history pruning for long conversations
    - Context preservation across turns
    """

    max_history_size: int = 100
    memory_limit: int = 50
    messages: deque[dict[str, Any]] = deque()
    tool_calls: list[dict[str, Any]] = []
    tool_results: list[dict[str, Any]] = []

    def add_message(
        self,
        role: str,
        content: str,
        tool_call_id: Optional[str] = None,
        tool_name: Optional[str] = None,
    ) -> None:
        """
        Add a message to the conversation history.

        Args:
            role: Message role ('system', 'user', 'assistant', 'tool')
            content: Message content
            tool_call_id: Optional tool call ID for tool messages
            tool_name: Optional tool name for tool messages
        """
        message = {
            "role": role,
            "content": content,
            "tool_call_id": tool_call_id,
            "tool_name": tool_name,
        }
        self.messages.append(message)

        # Prune old messages if needed
        self._prune_history()

    def add_user_message(self, content: str) -> None:
        """Add a user message to history."""
        self.add_message("user", content)

    def add_assistant_message(self, content: str) -> None:
        """Add an assistant message to history."""
        self.add_message("assistant", content)

    def add_system_message(self, content: str) -> None:
        """Add a system message to history."""
        self.add_message("system", content)

    def add_tool_call(self, tool_name: str, tool_input: dict[str, Any], tool_call_id: str) -> None:
        """Add a tool call to history."""
        self.add_message(
            "tool",
            f"Tool {tool_name} called",
            tool_call_id=tool_call_id,
            tool_name=tool_name,
        )
        self.tool_calls.append(
            {
                "tool_name": tool_name,
                "tool_input": tool_input,
                "tool_call_id": tool_call_id,
            }
        )

    def add_tool_result(self, tool_call_id: str, result: Any, success: bool = True) -> None:
        """Add a tool result to history."""
        self.add_message(
            "tool_result",
            f"Tool result: {result}",
            tool_call_id=tool_call_id,
        )
        self.tool_results.append(
            {
                "tool_call_id": tool_call_id,
                "result": result,
                "success": success,
            }
        )

    def _prune_history(self) -> None:
        """Remove old messages when history exceeds limits."""
        while len(self.messages) > self.max_history_size:
            self.messages.popleft()

    def get_recent_messages(self, n: int | None = None) -> list[dict[str, Any]]:
        """
        Get the most recent messages.

        Args:
            n: Number of messages to retrieve (default: all)

        Returns:
            List of recent messages
        """
        if n is None:
            return list(self.messages)
        return list(self.messages)[-n:]

    def get_context(self, mode: str = "all_messages") -> list[dict]:
        """
        Get_messages for passing to agent.

        Args:
            mode: "all_messages" for complete history,
                  "new_messages" for most recent exchange only

        Returns:
            List of messages for agent input
        """
        if mode == "new_messages":
            # Get last user message and assistant response
            recent = self.get_recent_messages(2)
            return recent
        return list(self.messages)

    def clear_history(self) -> None:
        """Clear all conversation history."""
        self.messages.clear()
        self.tool_calls.clear()
        self.tool_results.clear()

    def to_dict(self) -> dict[str, Any]:
        """Convert history to dictionary."""
        return {
            "messages": list(self.messages),
            "tool_calls": self.tool_calls,
            "tool_results": self.tool_results,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ConversationManager":
        """Create ConversationManager from dictionary."""
        history = cls(
            max_history_size=data.get("max_history_size", 100),
            memory_limit=data.get("memory_limit", 50),
        )
        history.messages = deque(data.get("messages", []))
        history.tool_calls = data.get("tool_calls", [])
        history.tool_results = data.get("tool_results", [])
        return history
