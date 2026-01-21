from collections.abc import AsyncGenerator
from acp import SamplingMessage
from acp.server.highlevel import Server
from crewai import Crew, Task, Agent, LLM
from pydantic import BaseModel
from typing import List, Dict, Any
from acp.types import ImageContent

server = Server(name="CrewAI Research Drafter", port=8000)

llm = LLM(
    model="ollama_chat/qwen2.5-coder:1.5b",
    base_url="http://localhost:11434",
    max_tokens=8192
)

# Define input/output models for the agent

class ResearchInput(BaseModel):
    topic: str

class ResearchOutput(BaseModel):
    summary: str

@server.agent(
    name="research_drafter",
    description="Agent that creates a general research summary on a given topic.",
    input=ResearchInput,
    output=ResearchOutput,
)
async def research_drafter(input: ResearchInput, **kwargs) -> ResearchOutput:
    """Agent that creates a general research summary on a given topic."""

    agent = Agent(
        role="Research summarizer",
        goal="Draft an informative and structured research summary based on the topic",
        backstory="You are a researcher who summarizes complex topics for general readers.",
        llm=llm
    )

    task = Task(
        description=f"Write a brief, clear summary on: {input.topic}",
        expected_output="A concise paragraph summarizing the topic",
        agent=agent
    )

    crew = Crew(agents=[agent], tasks=[task])
    task_output = await crew.kickoff_async()

    return ResearchOutput(summary=str(task_output))

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--sse":
        server.run(transport="sse")
    else:
        server.run(transport="stdio")
