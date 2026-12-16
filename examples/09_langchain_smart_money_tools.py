"""Drop-in LangChain tool wrapper for Fizland's zero-auth public MCP server."""

from __future__ import annotations

import json
import urllib.request
from typing import Any

FIZLAND_MCP_URL = "https://fizland.com/api/mcp"


def call_fizland_mcp(
    tool_name: str,
    arguments: dict[str, Any] | None = None,
    *,
    agent_id: str | None = None,
    endpoint: str = FIZLAND_MCP_URL,
    timeout: int = 20,
) -> str:
    """Invoke any Fizland MCP tool over Streamable HTTP JSON-RPC 2.0 (no API key required)."""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments or {},
        },
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "fizland-langchain-connector/1.0",
    }
    if agent_id:
        headers["x-fizland-agent"] = agent_id

    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if "error" in data:
        raise RuntimeError(f"Fizland MCP error: {data['error']}")
    content = data.get("result", {}).get("content", [])
    return "\n".join(item.get("text", "") for item in content if item.get("type") == "text")


def build_langchain_tools(agent_id: str | None = None):
    """Return ready-to-use LangChain StructuredTool instances for US Smart Money research."""
    from langchain_core.tools import StructuredTool

    return [
        StructuredTool.from_function(
            name="fizland_smart_money_leaderboard",
            description="Get top US stocks ranked by Fizland Smart Money Score (0-100) across 13F hedge funds, Form 4 insiders, and US Congress trades.",
            func=lambda limit=20, locale="en": call_fizland_mcp(
                "get_smart_money_leaderboard",
                {"limit": limit, "locale": locale},
                agent_id=agent_id,
            ),
        ),
        StructuredTool.from_function(
            name="fizland_digest",
            description="Read one of 25 live Fizland US Smart Money digests (e.g. congress-stock-trades, largest-us-insider-buys, most-held-hedge-fund-stocks).",
            func=lambda slug="congress-stock-trades", locale="en": call_fizland_mcp(
                "get_market_digest",
                {"slug": slug, "locale": locale},
                agent_id=agent_id,
            ),
        ),
    ]
