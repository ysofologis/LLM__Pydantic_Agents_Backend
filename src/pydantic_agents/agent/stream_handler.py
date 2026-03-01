"""
Streaming Response Handlers for Pydantic AI Agents.
"""

import asyncio
from typing import Any, Callable, Optional
from dataclasses import dataclass
from enum import Enum


class StreamMode(Enum):
    """Streaming modes for responses."""

    DELTA = "delta"  # Return only new content
    FULL = "full"  # Return full accumulated content (deprecated)


@dataclass
class StreamStatus:
    """Status of a streaming operation."""

    is_active: bool = False
    chunks_received: int = 0
    content_length: int = 0
    cancelled: bool = False
    error: Optional[str] = None

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        return {
            "is_active": self.is_active,
            "chunks_received": self.chunks_received,
            "content_length": self.content_length,
            "cancelled": self.cancelled,
            "error": self.error,
        }


class StreamHandler:
    """
    Manages streaming responses with real-time output display.

    Features:
    - Real-time output display
    - Buffer management
    - Cancellation support
    - Progress indication
    - Delta and full mode support
    """

    def __init__(
        self,
        mode: StreamMode = StreamMode.DELTA,
        output_callback: Optional[Callable[[str], None]] = None,
        progress_callback: Optional[Callable[[StreamStatus], None]] = None,
        max_buffer_size: int = 10000,
    ):
        """
        Initialize the StreamHandler.

        Args:
            mode: Streaming mode (delta or full)
            output_callback: Callback for each output chunk
            progress_callback: Callback for progress updates
            max_buffer_size: Maximum buffer size in characters
        """
        self.mode = mode
        self.output_callback = output_callback
        self.progress_callback = progress_callback
        self.max_buffer_size = max_buffer_size
        self._buffer: list[str] = []
        self._status = StreamStatus()
        self._accumulator: str = ""
        self._loop: Optional[asyncio.AbstractEventLoop] = None

    async def handle_stream(self, stream):
        """
        Handle a streaming response.

        Args:
            stream: The stream to process

        Yields:
            Stream chunks
        """
        self._status.is_active = True
        self._status.cancelled = False

        try:
            async for chunk in stream:
                if self._status.cancelled:
                    break

                # Process chunk based on mode
                if self.mode == StreamMode.DELTA:
                    chunk_content = self._process_delta(chunk)
                else:
                    chunk_content = self._process_full(chunk)

                # Keep buffer size in check
                self._manage_buffer()

                # Update status
                self._status.chunks_received += 1
                self._status.content_length += len(str(chunk))

                # Call progress callback if configured
                if self.progress_callback:
                    self.progress_callback(self._status)

                # Call output callback if configured
                if self.output_callback:
                    self.output_callback(chunk_content)

                yield chunk_content

        except asyncio.CancelledError:
            self._status.cancelled = True
            self._status.error = "Stream cancelled"
            raise
        except Exception as e:
            self._status.error = str(e)
            raise
        finally:
            self._status.is_active = False

    def _process_delta(self, chunk: Any) -> str:
        """
        Process a delta chunk (new content only).

        Args:
            chunk: The incoming chunk

        Returns:
            The new content
        """
        # Extract delta content from chunk
        if hasattr(chunk, "delta"):
            delta = chunk.delta
        elif isinstance(chunk, str):
            delta = chunk
        else:
            delta = str(chunk)

        self._buffer.append(delta)
        self._accumulator += delta

        return delta

    def _process_full(self, chunk: Any) -> str:
        """
        Process a full chunk (accumulated content).

        Args:
            chunk: The incoming chunk

        Returns:
            The accumulated content so far
        """
        if hasattr(chunk, "full_content"):
            content = chunk.full_content
        elif isinstance(chunk, str):
            content = chunk
        else:
            content = str(chunk)

        self._accumulator = content
        self._buffer.append(content)

        return content

    def _manage_buffer(self) -> None:
        """Manage buffer size to prevent memory issues."""
        if len("".join(self._buffer)) > self.max_buffer_size:
            # Keep recent content, discard Old
            keep_percentage = 0.5
            keep_chars = int(self.max_buffer_size * keep_percentage)
            current = "".join(self._buffer)
            self._buffer = [current[-keep_chars:]]

    def get_accumulated_content(self) -> str:
        """Get the full accumulated content."""
        return self._accumulator

    def get_status(self) -> StreamStatus:
        """Get current streaming status."""
        return self._status

    def cancel(self) -> None:
        """Cancel the streaming operation."""
        self._status.cancelled = True

    def reset(self) -> None:
        """Reset the handler for a new stream."""
        self._buffer = []
        self._accumulator = ""
        self._status = StreamStatus()


async def stream_with_display(
    stream,
    display_func: Optional[Callable[[str], None]] = None,
    end_char: str = "",
) -> str:
    """
    Utility function to stream and display output.

    Args:
        stream: The stream to process
        display_func: Function to display each chunk
        end_char: Character to print at the end

    Returns:
        The full accumulated content
    """
    handler = StreamHandler(output_callback=display_func)
    full_content = ""

    async for chunk in handler.handle_stream(stream):
        full_content += chunk

    if display_func and end_char:
        display_func(end_char)

    return handler.get_accumulated_content()
