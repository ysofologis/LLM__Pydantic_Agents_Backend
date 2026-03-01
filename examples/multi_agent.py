"""
Multi-Agent System Example

This example demonstrates how to create a multi-agent system where agents
coordinate to solve complex tasks.
"""

from pydantic import BaseModel
from pydantic_agents import BaseAgent, OPENAI_GPT_4O
from pydantic_agents.agent.conversation import ConversationManager


class ResearchResult(BaseModel):
    """Result model for research tasks."""

    topic: str
    summary: str
    key_points: list[str]


class AnalysisResult(BaseModel):
    """Result model for analysis tasks."""

    topic: str
    insights: list[str]
    recommendations: list[str]


def main():
    """Run the multi-agent example."""
    # Create researcher agent using the global constant
    researcher = BaseAgent(
        model=OPENAI_GPT_4O,
        system_prompt="You are a research assistant. Provide factual information on any topic.",
        output_type=ResearchResult,
    )

    # Create analyst agent using the global constant
    analyst = BaseAgent(
        model=OPENAI_GPT_4O,
        system_prompt="You are an analyst. Analyze information and provide insights.",
        output_type=AnalysisResult,
    )

    # Execute multi-agent workflow
    search_topic = "Artificial Intelligence in Healthcare"

    print(f"Researching: {search_topic}\n")

    # Step 1: Research phase
    research_result = researcher.run_sync(f"Research and provide information about {search_topic}.")

    print(f"Research Summary: {research_result.summary}")
    print(f"Key Points: {', '.join(research_result.key_points)}\n")

    # Step 2: Analysis phase (pass research to analyst)
    conversation = ConversationManager()
    conversation.add_user_message(f"Topic: {search_topic}")
    conversation.add_assistant_message(f"Research: {research_result.summary}")

    analysis_result = analyst.run_sync(
        f"Analyze the research on {search_topic}.",
        message_history=conversation.get_recent_messages(),
    )

    print("Analysis Insights:")
    for insight in analysis_result.insights:
        print(f"  - {insight}")

    print("\nRecommendations:")
    for rec in analysis_result.recommendations:
        print(f"  - {rec}")


if __name__ == "__main__":
    main()
