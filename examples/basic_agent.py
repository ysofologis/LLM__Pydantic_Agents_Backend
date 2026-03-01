"""
Basic Agent Example - Simple Q&A Bot

This example demonstrates creating a basic agent that uses structured output.
"""

from pydantic import BaseModel
from pydantic_agents import BaseAgent, OPENAI_GPT_4O


class Response(BaseModel):
    """Response model for the agent."""

    answer: str
    confidence: float


def main():
    """Run the basic agent example."""
    # Create agent with structured output using the global constant
    agent = BaseAgent(
        model=OPENAI_GPT_4O,
        system_prompt="You are a helpful assistant that answers questions.",
        output_type=Response,
    )

    # Run agent synchronously
    result = agent.run_sync("What is the capital of France?")

    print(f"Answer: {result.answer}")
    print(f"Confidence: {result.confidence:.2%}")

    # Run agent asynchronously
    import asyncio

    async def async_run():
        result = await agent.run("What is the Pythagorean theorem?")
        print(f"Answer: {result.answer}")
        print(f"Confidence: {result.confidence:.2%}")

    asyncio.run(async_run())


if __name__ == "__main__":
    main()
