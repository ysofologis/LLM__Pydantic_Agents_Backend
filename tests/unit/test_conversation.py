"""
Unit tests for conversation management in Pydantic AI Agents.
"""

from pydantic_agents.agent.conversation import (
    ConversationManager,
    MessageHistory,
)


class TestMessageHistory:
    """Tests for MessageHistory model."""

    def test_create_message_history(self) -> None:
        """Test creating a MessageHistory."""
        history = MessageHistory()

        assert len(history.system_messages) == 0
        assert len(history.user_messages) == 0
        assert len(history.assistant_responses) == 0


class TestConversationManager:
    """Tests for ConversationManager class."""

    def test_create_conversation_manager(self) -> None:
        """Test creating a ConversationManager."""
        manager = ConversationManager()

        assert manager.max_history_size == 100
        assert manager.memory_limit == 50

    def test_add_user_message(self) -> None:
        """Test adding a user message."""
        manager = ConversationManager()
        manager.add_user_message("Hello")

        assert len(manager.messages) == 1
        assert manager.messages[0]["role"] == "user"
        assert manager.messages[0]["content"] == "Hello"

    def test_add_assistant_message(self) -> None:
        """Test adding an assistant message."""
        manager = ConversationManager()
        manager.add_assistant_message("Hi there!")

        assert len(manager.messages) == 1
        assert manager.messages[0]["role"] == "assistant"

    def test_add_system_message(self) -> None:
        """Test adding a system message."""
        manager = ConversationManager()
        manager.add_system_message("You are a helpful assistant.")

        assert len(manager.messages) == 1
        assert manager.messages[0]["role"] == "system"

    def test_get_recent_messages(self) -> None:
        """Test getting recent messages."""
        manager = ConversationManager()
        manager.add_user_message("Message 1")
        manager.add_assistant_message("Message 2")
        manager.add_user_message("Message 3")

        recent = manager.get_recent_messages(2)

        assert len(recent) == 2

    def test_get_context_all_messages(self) -> None:
        """Test getting all messages as context."""
        manager = ConversationManager()
        manager.add_user_message("Hello")
        manager.add_assistant_message("Hi")

        context = manager.get_context("all_messages")

        assert len(context) == 2

    def test_get_context_new_messages(self) -> None:
        """Test getting new messages as context."""
        manager = ConversationManager()
        manager.add_user_message("Old message")
        manager.add_assistant_message("Old response")
        manager.add_user_message("New message")

        context = manager.get_context("new_messages")
        # Should get last 2 messages
        assert len(context) == 2

    def test_clear_history(self) -> None:
        """Test clearing history."""
        manager = ConversationManager()
        manager.add_user_message("Hello")
        manager.add_assistant_message("Hi")

        manager.clear_history()

        assert len(manager.messages) == 0

    def test_to_dict(self) -> None:
        """Test converting to dictionary."""
        manager = ConversationManager()
        manager.add_user_message("Hello")

        data = manager.to_dict()

        assert "messages" in data
        assert len(data["messages"]) == 1

    def test_from_dict(self) -> None:
        """Test creating from dictionary."""
        data = {
            "messages": [{"role": "user", "content": "Hello"}],
            "tool_calls": [],
            "tool_results": [],
        }

        manager = ConversationManager.from_dict(data)

        assert len(manager.messages) == 1
        assert manager.messages[0]["content"] == "Hello"

    def test_history_pruning(self) -> None:
        """Test automatic history pruning."""
        manager = ConversationManager(max_history_size=3)
        manager.add_user_message("1")
        manager.add_user_message("2")
        manager.add_user_message("3")
        manager.add_user_message("4")  # Should trigger pruning

        assert len(manager.messages) == 3
