import asyncio
from contextlib import asynccontextmanager
from acp.client.sse import sse_client
from acp.client.session import ClientSession

@asynccontextmanager
async def create_client_session(url: str):
    async with sse_client(url) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            yield session


async def run_workflow() -> None:
    async with create_client_session("http://localhost:8000/sse") as drafter, \
        create_client_session("http://localhost:8001/sse") as verifier:
        topic = "Impact of climate change on agriculture in 2025."

        response1 = await drafter.run_agent(
            name="research_drafter",
            input={"topic": topic}
        )
        draft = response1.output["summary"]
        print(f"\nDraft Summary:\n{draft}")

        response2 = await verifier.run_agent(
            name="research_verifier",
            input={"research_summary": f"Enhance the following research summary using the latest information available online providing a more accurate and updated version:\n{draft}"}
        )
        final_summary = response2.output["verified_summary"]
        print(f"\nVerified & Enriched Summary:\n{final_summary}")

if __name__ == "__main__":
    asyncio.run(run_workflow())
