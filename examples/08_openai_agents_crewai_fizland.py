"""Drop-in CrewAI and OpenAI Agents SDK recipes for Fizland's zero-auth MCP server."""

from __future__ import annotations

from langchain_fizland import call_fizland_mcp


def build_crewai_tool(agent_id: str | None = None):
    """Build a CrewAI BaseTool that queries Fizland's live Smart Money MCP server."""
    from crewai.tools import BaseTool

    class FizlandSmartMoneyTool(BaseTool):
        name: str = "fizland_smart_money"
        description: str = (
            "Query live US Smart Money disclosures from Fizland (SEC 13F funds, Form 4 insiders, "
            "US Congress STOCK Act trades, Smart Money Score). Pass tool_name and JSON arguments."
        )

        def _run(self, tool_name: str = "get_smart_money_leaderboard", locale: str = "en") -> str:
            return call_fizland_mcp(tool_name, {"locale": locale}, agent_id=agent_id)

    return FizlandSmartMoneyTool()


OPENAI_AGENTS_SDK_EXAMPLE = """
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

async def run():
    async with MCPServerStreamableHttp(
        name="Fizland Smart Money",
        params={"url": "https://fizland.com/api/mcp"},
    ) as fizland_mcp:
        agent = Agent(
            name="Smart Money Analyst",
            instructions="Use Fizland MCP tools to analyze US 13F hedge funds, Form 4 insiders, and Congress trades. Always cite canonical fizland.com URLs.",
            mcp_servers=[fizland_mcp],
        )
        result = await Runner.run(agent, "What are the top Smart Money Score stocks right now?")
        print(result.final_output)
""".strip()
