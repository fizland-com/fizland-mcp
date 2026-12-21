"""Zero-dependency Python client for Fizland's public read-only MCP & Markdown API."""

from __future__ import annotations

from dataclasses import dataclass
import json
from typing import Any
from urllib import error, parse, request

DEFAULT_BASE_URL = "https://fizland.com"
DEFAULT_MCP_ENDPOINT = "https://fizland.com/api/mcp"
DEFAULT_USER_AGENT = "fizland-python-sdk/0.5.0 (+https://fizland.com)"


class FizlandError(RuntimeError):
    """Raised when a Fizland MCP or Markdown request fails."""


@dataclass(frozen=True)
class ToolResponse:
    """Structured result from a Fizland MCP tool call."""

    tool: str
    markdown: str
    structured: dict[str, Any]
    raw: dict[str, Any]


def _parse_mcp_payload(raw_text: str) -> dict[str, Any]:
    text = raw_text.strip()
    if not text:
        raise FizlandError("Empty response from Fizland MCP endpoint")
    if text.startswith("event:"):
        for line in text.splitlines():
            if line.startswith("data:"):
                return json.loads(line.split("data:", 1)[1].strip())
    return json.loads(text)


class FizlandClient:
    """Public read-only client for Fizland US Smart Money & SEC Filings (no API key required)."""

    def __init__(
        self,
        *,
        base_url: str = DEFAULT_BASE_URL,
        mcp_url: str | None = None,
        timeout: float = 20.0,
        user_agent: str = DEFAULT_USER_AGENT,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.mcp_url = (mcp_url or f"{self.base_url}/api/mcp").rstrip("/")
        self.timeout = timeout
        self.user_agent = user_agent
        self._req_id = 0

    def _rpc(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self._req_id += 1
        payload: dict[str, Any] = {"jsonrpc": "2.0", "id": self._req_id, "method": method}
        if params is not None:
            payload["params"] = params
        req = request.Request(
            self.mcp_url,
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                "User-Agent": self.user_agent,
            },
        )
        try:
            with request.urlopen(req, timeout=self.timeout) as resp:
                data = _parse_mcp_payload(resp.read().decode("utf-8"))
        except error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:300]
            raise FizlandError(f"HTTP {exc.code} from Fizland MCP: {body}") from exc
        except error.URLError as exc:
            raise FizlandError(f"Network error contacting Fizland MCP: {exc}") from exc

        if "error" in data and data["error"]:
            err = data["error"]
            raise FizlandError(f"MCP error {err.get('code')}: {err.get('message')}")
        return data.get("result", {})

    def list_tools(self) -> list[dict[str, Any]]:
        """Return all available read-only MCP tool definitions."""
        return list(self._rpc("tools/list").get("tools", []))

    def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> ToolResponse:
        """Invoke any Fizland MCP tool by name and return Markdown + structured data."""
        result = self._rpc("tools/call", {"name": name, "arguments": arguments or {}})
        content = result.get("content") or []
        markdown = "\n\n".join(
            item.get("text", "") for item in content if isinstance(item, dict) and item.get("type") == "text"
        ).strip()
        structured = result.get("structuredContent") if isinstance(result.get("structuredContent"), dict) else {}
        return ToolResponse(tool=name, markdown=markdown, structured=structured, raw=result)

    def fetch_markdown(self, path: str) -> str:
        """Fetch any public Fizland page directly in clean Markdown (`Accept: text/markdown`)."""
        clean_path = path if path.startswith("/") else f"/{path}"
        req = request.Request(
            f"{self.base_url}{clean_path}",
            headers={"Accept": "text/markdown", "User-Agent": self.user_agent},
        )
        with request.urlopen(req, timeout=self.timeout) as resp:
            return resp.read().decode("utf-8")

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """Fetch a public read-only Fizland JSON endpoint."""
        clean_path = path if path.startswith("/") else f"/{path}"
        query = f"?{parse.urlencode(params)}" if params else ""
        req = request.Request(
            f"{self.base_url}{clean_path}{query}",
            headers={"Accept": "application/json", "User-Agent": self.user_agent},
        )
        try:
            with request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:300]
            raise FizlandError(f"HTTP {exc.code} from Fizland API: {body}") from exc
        except error.URLError as exc:
            raise FizlandError(f"Network error contacting Fizland API: {exc}") from exc

    def fetch_top_ranking(self, slug: str, *, locale: str = "en") -> str:
        """Fetch a live /top/* Smart Money leaderboard in compact Markdown."""
        prefix = "" if locale == "en" else f"/{locale.lower()}"
        return self.fetch_markdown(f"{prefix}/top/{slug}")

    def get_insider_signal_mix(self, *, days: int = 365) -> dict[str, Any]:
        """Return market-wide Rule 10b5-1 vs discretionary Code P open-market signal mix."""
        return self.get_json("/api/track-record", {"kind": "insider-mix", "days": days})

    def get_ticker_insider_track_record(self, ticker: str) -> dict[str, Any]:
        """Return Rule 10b5-1 signal mix and post-disclosure +30d/+90d/+180d returns for a ticker."""
        return self.get_json("/api/track-record", {"kind": "ticker-insiders", "ticker": ticker.upper()})

    def get_politician_track_record(self, person_id: str) -> dict[str, Any]:
        """Return audited post-disclosure +30d/+90d/+180d track record for a US politician."""
        return self.get_json("/api/track-record", {"kind": "politician", "id": person_id})

    # --- High-level typed shortcuts for the most popular Fizland MCP tools ---

    def search_entities(self, query: str, *, entity_type: str | None = None, limit: int = 10) -> ToolResponse:
        args: dict[str, Any] = {"query": query, "limit": limit}
        if entity_type:
            args["type"] = entity_type
        return self.call_tool("search_entities", args)

    def get_stock_overview(self, ticker: str, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_stock_overview", {"ticker": ticker.upper(), "locale": locale})

    def compare_smart_money(self, tickers: list[str], *, locale: str = "en") -> ToolResponse:
        return self.call_tool("compare_smart_money", {"tickers": [t.upper() for t in tickers], "locale": locale})

    def get_stock_13f_holders(self, ticker: str, *, limit: int = 20) -> ToolResponse:
        return self.call_tool("get_stock_13f_holders", {"ticker": ticker.upper(), "limit": limit})

    def get_insider_trades(
        self, *, ticker: str | None = None, direction: str | None = None, limit: int = 20
    ) -> ToolResponse:
        args: dict[str, Any] = {"limit": limit}
        if ticker:
            args["ticker"] = ticker.upper()
        if direction:
            args["direction"] = direction
        return self.call_tool("get_insider_trades", args)

    def get_ceo_cfo_insider_buys(self, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_ceo_cfo_insider_buys", {"locale": locale})

    def get_congress_trades(
        self,
        *,
        ticker: str | None = None,
        politician: str | None = None,
        direction: str | None = None,
        limit: int = 20,
    ) -> ToolResponse:
        args: dict[str, Any] = {"limit": limit}
        if ticker:
            args["ticker"] = ticker.upper()
        if politician:
            args["politician"] = politician
        if direction:
            args["direction"] = direction
        return self.call_tool("get_congress_trades", args)

    def get_fund_or_investor_portfolio(self, query: str, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_fund_or_investor_portfolio", {"query": query, "locale": locale})

    def get_smart_money_overlap(self, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_smart_money_overlap", {"locale": locale})

    def get_smart_money_leaderboard(self, *, limit: int = 20, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_smart_money_leaderboard", {"limit": limit, "locale": locale})

    def simulate_copy_trade_strategy(
        self,
        strategy: str = "smart-money-overlap",
        *,
        amount: float = 10_000,
        horizon: str = "3y",
        weighting: str = "equal",
    ) -> ToolResponse:
        return self.call_tool(
            "simulate_copy_trade_strategy",
            {"strategy": strategy, "amount": amount, "horizon": horizon, "weighting": weighting},
        )

    def get_fed_rate_outlook(self, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_fed_rate_outlook", {"locale": locale})

    def get_market_digests(self, *, slug: str | None = None, locale: str = "en") -> ToolResponse:
        args: dict[str, Any] = {"locale": locale}
        if slug:
            args["slug"] = slug
        return self.call_tool("get_market_digests", args)

    def get_insider_conviction_radar(
        self,
        *,
        ticker: str | None = None,
        window_days: int = 90,
        locale: str = "en",
    ) -> ToolResponse:
        args: dict[str, Any] = {"windowDays": window_days, "locale": locale}
        if ticker:
            args["ticker"] = ticker
        return self.call_tool("get_insider_conviction_radar", args)

    def get_market_pulse(self, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_market_pulse", {"locale": locale})

    def get_tech_pulse(self, *, locale: str = "en") -> ToolResponse:
        return self.call_tool("get_tech_pulse", {"locale": locale})
