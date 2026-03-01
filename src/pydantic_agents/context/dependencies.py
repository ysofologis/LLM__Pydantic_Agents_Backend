"""
RunContext wrapper and dependency types for Pydantic AI Agents.
"""

from typing import Any, Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")


class RunContext(BaseModel, Generic[T]):
    """
    Context for dependency injection in Pydantic AI agents.

    This is used to pass dependencies to agents and tools.

    Example:
        @dataclass
        class UserContext:
            username: str
            user_id: int

        @agent.tool
        async def get_user_data(ctx: RunContext[UserContext]) -> str:
            return f"User: {ctx.deps.username}"
    """

    deps: T

    def get(self, key: str) -> Any:
        """
        Get a dependency by attribute name.

        Args:
            key: Attribute name to retrieve

        Returns:
            The dependency value
        """
        return getattr(self.deps, key)
