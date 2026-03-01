"""
Unit tests for stream handling in Pydantic AI Agents.
"""

from pydantic_agents.agent.stream_handler import (
    StreamHandler,
    StreamMode,
    StreamStatus,
)


class TestStreamStatus:
    """Tests for StreamStatus class."""

    def test_stream_status_creation(self) -> None:
        """Test creating a StreamStatus."""
        status = StreamStatus()

        assert status.is_active is False
        assert status.chunks_received == 0
        assert status.content_length == 0
        assert status.cancelled is False
        assert status.error is None

    def test_to_dict(self) -> None:
        """Test converting to dictionary."""
        status = StreamStatus(is_active=True, chunks_received=5, content_length=100)

        data = status.to_dict()

        assert data["is_active"] is True
        assert data["chunks_received"] == 5
        assert data["content_length"] == 100


class TestStreamHandler:
    """Tests for StreamHandler class."""

    def test_handler_creation_delta_mode(self) -> None:
        """Test creating handler in delta mode."""
        handler = StreamHandler(mode=StreamMode.DELTA)

        assert handler.mode == StreamMode.DELTA

    def test_handler_creation_full_mode(self) -> None:
        """Test creating handler in full mode."""
        handler = StreamHandler(mode=StreamMode.FULL)

        assert handler.mode == StreamMode.FULL

    def test_accumulated_content(self) -> None:
        """Test getting accumulated content."""
        handler = StreamHandler()
        handler._accumulator = "test content"

        assert handler.get_accumulated_content() == "test content"

    def test_get_status(self) -> None:
        """Test getting status."""
        handler = StreamHandler()
        status = handler.get_status()

        assert status is not None
        assert isinstance(status, StreamStatus)

    def test_reset(self) -> None:
        """Test resetting handler."""
        handler = StreamHandler()
        handler._accumulator = "some content"
        handler._status.is_active = True

        handler.reset()

        assert handler.get_accumulated_content() == ""
        assert handler._status.is_active is False

    def test_cancel(self) -> None:
        """Test cancelling stream."""
        handler = StreamHandler()
        handler.cancel()

        assert handler._status.cancelled is True
