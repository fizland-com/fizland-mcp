<div align="center">

# Fizland MCP

### Public Read-Only MCP Server & OpenAPI 3.1 Spec for US Market & SEC Disclosures

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-fizland-com-fizland-mcp-f0e86802/badge.svg)](https://www.tensorblock.co/mcp/servers/github-fizland-com-fizland-mcp-f0e86802)

[![Endpoint](https://img.shields.io/badge/MCP_Endpoint-fizland.com%2Fapi%2Fmcp-FF573F?style=flat-square)](https://fizland.com/docs/ai)
[![Tools](https://img.shields.io/badge/Tools-18_Read--Only-18181B?style=flat-square)](#available-mcp-tools-18-read-only-tools)
[![Digests](https://img.shields.io/badge/Live_Digests-25_Auto--Updating-18181B?style=flat-square)](https://fizland.com/digests)
[![Locales](https://img.shields.io/badge/Languages-6_Locales-18181B?style=flat-square)](#endpoints--discovery)
[![Auth](https://img.shields.io/badge/Auth-None_Required-18181B?style=flat-square)](#quick-connect)
[![License](https://img.shields.io/badge/License-MIT-18181B?style=flat-square)](./LICENSE)

[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-io.github.fizland--com-18181B?style=flat-square)](https://registry.modelcontextprotocol.io/v0/servers?search=fizland)
[![Glama MCP Connector](https://glama.ai/mcp/connectors/com.fizland/fizland-market-intelligence/badges/score.svg)](https://glama.ai/mcp/connectors/com.fizland/fizland-market-intelligence)

[Documentation](https://fizland.com/docs/ai) · [Glama Connector](https://glama.ai/mcp/connectors/com.fizland/fizland-market-intelligence) · [Discovery Card](https://fizland.com/.well-known/mcp.json) · [OpenAPI 3.1](https://fizland.com/openapi.json) · [Live Digests](https://fizland.com/digests) · [Data Methodology](https://fizland.com/methodology) · [Fizland Platform](https://fizland.com)

</div>

---

Free, public, read-only **Model Context Protocol (MCP)** server, **OpenAPI 3.1** schema, and agent skill for [**Fizland**](https://fizland.com) — query **11,400+ US stocks & ETFs**, **9,500+ SEC Form 13F institutional portfolios** (hedge funds, superinvestors, pensions, endowments, family offices), **SEC Form 4 corporate insider trades**, **US Congressional STOCK Act disclosures**, **Wall Street analyst consensus**, **Federal Reserve rate odds**, **earnings calendars**, and **25 live auto-updating market digests** across **6 languages** (`en`, `ru`, `uk`, `es`, `pt-BR`, `de`) directly from Claude Code, Cursor, ChatGPT Custom GPT Actions, Codex, Windsurf, Antigravity, or any MCP-compatible client.

## Endpoints & Discovery

- **MCP Endpoint (Streamable HTTP JSON-RPC 2.0):** `https://fizland.com/api/mcp`
- **MCP Discovery Card:** `https://fizland.com/.well-known/mcp.json`
- **OpenAPI 3.1 Schema (ChatGPT Actions / LangChain / LlamaIndex):** `https://fizland.com/openapi.json`
- **AI Plugin Manifest:** `https://fizland.com/.well-known/ai-plugin.json`
- **Authentication:** None required (public, read-only)
- **Markdown Negotiation:** Send `Accept: text/markdown` or append `?format=markdown` to any public `https://fizland.com/...` URL
- **RSS 2.0 Feeds:** `https://fizland.com/feed.xml` · `https://fizland.com/digests/feed.xml`
- **LLMs Guides:** `/llms.txt` · `/llms-full.txt` · `/llms-ru.txt`

## Quick Connect

### Claude Code
```bash
claude mcp add --transport http fizland https://fizland.com/api/mcp
```

### OpenAI Codex CLI
```bash
codex mcp add fizland --url https://fizland.com/api/mcp
```

### Cursor / Windsurf / Antigravity / Generic MCP JSON
Add to your MCP configuration (for example `.cursor/mcp.json`):
```json
{
  "mcpServers": {
    "fizland": {
      "url": "https://fizland.com/api/mcp"
    }
  }
}
```

### ChatGPT Custom GPT Actions / OpenAPI Toolkits
1. Create a Custom GPT → **Configure** → **Actions** → **Import from URL**.
2. Enter `https://fizland.com/openapi.json`.
3. Set **Authentication** to **None** (public read-only endpoints).

## Available MCP Tools (18 Read-Only Tools)

| Tool | Description | Key Parameters |
| --- | --- | --- |
| `search_entities` | Search 11,400+ US stocks/ETFs, 9,500+ 13F funds, superinvestors & US politicians | `query`, `type?`, `limit?` |
| `get_stock_overview` | Full research snapshot: 13F holders, 12m Form 4 & STOCK Act summaries, earnings | `ticker`, `locale?` |
| `compare_smart_money` | Compare 2–5 US stocks side by side across live price, 13F holders/flows, Form 4, Congress & analyst targets | `tickers`, `locale?` |
| `get_stock_13f_holders` | Top institutional SEC Form 13F holders ranked by reported USD position value | `ticker`, `limit?` |
| `get_insider_trades` | Open-market SEC Form 4 corporate insider buys/sales with SEC EDGAR links | `ticker?`, `direction?`, `limit?` |
| `get_ceo_cfo_insider_buys` | Verified open-market cash stock purchases (Form 4 Code P) by CEOs, CFOs & Chairs | `locale?` |
| `get_congress_trades` | US House, Senate & Executive STOCK Act stock trades with filing links | `ticker?`, `politician?`, `direction?`, `limit?` |
| `get_fund_or_investor_portfolio` | Disclosed 13F portfolio or STOCK Act trading profile by slug or name | `query`, `locale?` |
| `get_latest_fund_moves` | Latest quarterly SEC 13F portfolio moves: new positions, increases & exits across all funds | `locale?` |
| `get_institutional_net_flows` | Most bought (net accumulation) and most sold US stocks across 9,500+ 13F funds | `locale?` |
| `get_hedge_fund_rankings` | Daily performance leaderboard of disclosed SEC 13F hedge fund portfolios | `locale?` |
| `get_smart_money_overlap` | Multi-layer Smart Money confluence across 13F funds, Form 4 insiders & Congress | `locale?` |
| `get_market_movers_smart_money` | Live US stock gainers, losers & most active movers crossed with 13F ownership | `locale?` |
| `get_analyst_consensus_smart_money` | Top Wall Street Buy-rated stocks by analyst price-target upside crossed with 13F ownership | `locale?` |
| `get_earnings_calendar` | Live upcoming US corporate earnings schedule (EPS forecasts, 13F overlap) & macro events | `locale?` |
| `get_fed_rate_outlook` | Live NY Fed EFFR, official FOMC schedule & market-implied rate decision odds | `locale?` |
| `get_ipo_and_fundraising` | Upcoming/recent US IPO calendar entries and major corporate financing rounds | `locale?` |
| `get_market_digests` | Access all 25 live auto-updated cross-layer Smart Money digests in 6 languages | `slug?`, `locale?` |

## Direct JSON-RPC & Markdown Examples

```bash
# Compare NVDA, AAPL, and MSFT across all Smart Money layers
curl -sX POST https://fizland.com/api/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"compare_smart_money","arguments":{"tickers":["NVDA","AAPL","MSFT"]}}}'

# Markdown content negotiation on any public Fizland URL
curl -sH "Accept: text/markdown" https://fizland.com/stocks/NVDA
curl -s "https://fizland.com/digests/smart-money-overlap?format=markdown"
curl -s "https://fizland.com/es/stocks/NVDA?format=markdown"
```

## Agent Skill

See [`SKILL.md`](./SKILL.md) for a drop-in agent skill covering tool selection, OpenAPI 3.1 / Markdown fallback, and regulatory citation standards.

## Data Sources & Links

All figures originate from public primary disclosures: **SEC EDGAR (Form 13F, Form 4, Form ADV, 10-K/10-Q/8-K)**, **U.S. House & Senate STOCK Act**, and **Federal Reserve Bank of New York (EFFR)**.

[Website](https://fizland.com) · [AI & MCP Docs](https://fizland.com/docs/ai) · [OpenAPI 3.1](https://fizland.com/openapi.json) · [Methodology](https://fizland.com/methodology) · [X (@fizland_com)](https://x.com/fizland_com) · [Telegram](https://t.me/fizlandcom) · [LinkedIn](https://www.linkedin.com/company/fizlandcom/)

## License

MIT — see [`LICENSE`](./LICENSE).
