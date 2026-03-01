"""
Agent module for Pydantic AI Agents.
"""

from pydantic_agents.agent.base_agent import BaseAgent, AgentConfig
from pydantic_agents.agent.conversation import ConversationManager, MessageHistory
from pydantic_agents.agent.stream_handler import StreamHandler, StreamMode, stream_with_display
from pydantic_agents.agent.prompt_builder import PromptBuilder, PromptTemplate, RolePrompt

__all__ = [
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
]
