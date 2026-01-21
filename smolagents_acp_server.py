from collections.abc import AsyncGenerator
from acp import SamplingMessage
from acp.server.highlevel import Server
from smolagents import CodeAgent, LiteLLMModel, DuckDuckGoSearchTool
from pydantic import BaseModel
from typing import List, Dict, Any
from acp.types import ImageContent
import warnings

warnings.filterwarnings("ignore")

server = Server(name="Smolagents Research Verifier", port=8001)

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5-coder:1.5b",
    api_base="http://localhost:11434",
    # api_key="your-api-key",
    num_ctx=8192
)

# Define input/output models for the agent

class VerificationInput(BaseModel):
    research_summary: str

class VerificationOutput(BaseModel):
    verified_summary: str

@server.agent(
    name="research_verifier",
    description="Agent that fact-checks and enhances a research summary using web search.",
    input=VerificationInput,
    output=VerificationOutput,
)
async def research_verifier(input: VerificationInput, **kwargs) -> VerificationOutput:
    """Agent that fact-checks and enhances a research summary using web search."""

    agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=model)
    response = agent.run(input.research_summary)
    return VerificationOutput(verified_summary=str(response))

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--sse":
        server.run(transport="sse")
    else:
        server.run(transport="stdio")
