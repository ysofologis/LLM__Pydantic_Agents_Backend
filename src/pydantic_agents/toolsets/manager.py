"""
Toolsets Manager for Pydantic AI Agents.
"""

from typing import Any
from pydantic import BaseModel

from pydantic_agents import OPENAI_GPT_4O
from pydantic_agents.tools import datetime_tools, math_tools, text_tools


class ToolsetManager(BaseModel):
    """
    Manages collections of tools for Pydantic AI agents.

    Provides methods to:
    - Create toolsets from tool modules
    - Register toolsets with agents
    - Manage tool dependencies
    """

    name: str = "default"
    tools: list[Any] = []
    tool_sets: list[Any] = []  # Use list[Any] for FunctionToolset instances

    def add_tool(self, tool: Any) -> None:
        """
        Add a tool to the manager.

        Args:
            tool: Tool function or callable
        """
        self.tools.append(tool)

    def add_toolset(self, tool_set: Any) -> None:
        """
        Add a toolset to the manager.

        Args:
            tool_set: A toolset instance
        """
        self.tool_sets.append(tool_set)

    def create_datetime_toolset(self) -> Any:
        """
        Create a DateTimeTools toolset.

        Returns:
            Toolset with date/time tools
        """
        tools = [
            datetime_tools.get_current_date,
            datetime_tools.get_current_time,
            datetime_tools.get_current_weekday,
            datetime_tools.calculate_days_between,
            datetime_tools.add_days_to_date,
            datetime_tools.is_leap_year,
            datetime_tools.get_days_in_month,
        ]
        return tools

    def create_math_toolset(self) -> Any:
        """
        Create a MathTools toolset.

        Returns:
            Toolset with math tools
        """
        tools = [
            math_tools.add,
            math_tools.subtract,
            math_tools.multiply,
            math_tools.divide,
            math_tools.power,
            math_tools.square_root,
            math_tools.modulo,
            math_tools.abs_value,
            math_tools.factorial,
            math_tools.percentage,
        ]
        return tools

    def create_text_toolset(self) -> Any:
        """
        Create a TextTools toolset.

        Returns:
            Toolset with text tools
        """
        tools = [
            text_tools.word_count,
            text_tools.char_count,
            text_tools.reverse_text,
            text_tools.upper_case,
            text_tools.lower_case,
            text_tools.capitalize,
            text_tools.strip_whitespace,
            text_tools.replace_text,
            text_tools.count_occurrences,
            text_tools.truncate_text,
            text_tools.extract_emails,
            text_tools.extract_urls,
        ]
        return tools

    def create_all_default_toolsets(self) -> list[Any]:
        """
        Create all default toolsets.

        Returns:
            List of all default toolsets
        """
        return [
            self.create_datetime_toolset(),
            self.create_math_toolset(),
            self.create_text_toolset(),
        ]
