"""
Tool Assistant Example - Tool-Augmented Agent

This example demonstrates how to create an agent with custom tools.
"""

from pydantic import BaseModel
from pydantic_agents import BaseAgent, OPENAI_GPT_4O
from pydantic_agents.tools import math_tools, datetime_tools


class CalculationResult(BaseModel):
    """Result model for calculations."""

    operation: str
    result: float


def main():
    """Run the tool assistant example."""
    # Create agent with tools using the global constant
    agent = BaseAgent(
        model=OPENAI_GPT_4O,
        system_prompt="You are a helpful assistant with access to calculation and time tools.",
        tools=[math_tools.add, math_tools.multiply, datetime_tools.get_current_date],
    )

    # Run agent with a question that requires tools
    result = agent.run_sync("What is 15 times 27, and what is today's date?")

    print(f"Response: {result.content}")


if __name__ == "__main__":
    main()
