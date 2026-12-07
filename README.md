<div align="center">

# Fizland MCP

### Public Read-Only Model Context Protocol Server for US Market & SEC Disclosures

[![Endpoint](https://img.shields.io/badge/MCP_Endpoint-fizland.com%2Fapi%2Fmcp-FF573F?style=flat-square)](https://fizland.com/docs/ai)
[![Tools](https://img.shields.io/badge/Tools-11_Read--Only-18181B?style=flat-square)](#available-mcp-tools-11-read-only-tools)
[![Auth](https://img.shields.io/badge/Auth-None_Required-18181B?style=flat-square)](#quick-connect)
[![License](https://img.shields.io/badge/License-MIT-18181B?style=flat-square)](./LICENSE)

[Documentation](https://fizland.com/docs/ai) · [Discovery Card](https://fizland.com/.well-known/mcp.json) · [Data Methodology](https://fizland.com/methodology) · [Fizland Platform](https://fizland.com)

</div>

---

Free, public, read-only **Model Context Protocol (MCP)** server and agent skill for [**Fizland**](https://fizland.com) — query **9,400+ US stocks & ETFs**, **8,100+ SEC Form 13F institutional portfolios**, **SEC Form 4 corporate insider trades**, **US Congressional STOCK Act disclosures**, **Federal Reserve rate odds**, earnings calendars, and IPOs directly from Claude Code, Cursor, Codex, Windsurf, Antigravity, or any MCP-compatible client.

- **Endpoint (Streamable HTTP JSON-RPC 2.0):** `https://fizland.com/api/mcp`
- **Discovery Card:** `https://fizland.com/.well-known/mcp.json`
- **Authentication:** None required (public, read-only)
- **Markdown Negotiation:** Send `Accept: text/markdown` to any public `https://fizland.com/...` URL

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

## Available MCP Tools (11 Read-Only Tools)

| Tool | Description | Key Parameters |
| --- | --- | --- |
| `search_entities` | Search 9,400+ US stocks/ETFs, 8,100+ 13F funds, superinvestors & US politicians | `query`, `type?`, `limit?` |
| `get_stock_overview` | Full research snapshot: 13F holders, 12m Form 4 & STOCK Act summaries, earnings | `ticker`, `locale?` |
| `get_stock_13f_holders` | Top institutional SEC Form 13F holders ranked by reported USD position value | `ticker`, `limit?` |
| `get_insider_trades` | Open-market SEC Form 4 corporate insider buys/sales with SEC EDGAR links | `ticker?`, `direction?`, `limit?` |
| `get_congress_trades` | US House, Senate & Executive STOCK Act stock trades with filing links | `ticker?`, `politician?`, `direction?`, `limit?` |
| `get_fund_or_investor_portfolio` | Disclosed 13F portfolio or STOCK Act trading profile by slug or name | `query`, `locale?` |
| `get_market_digests` | Access all 12 live auto-updated quantitative Smart Money digests | `slug?`, `locale?` |
| `get_smart_money_overlap` | Multi-layer Smart Money confluence across 13F funds, Form 4 insiders & Congress | `locale?` |
| `get_fed_rate_outlook` | Live NY Fed EFFR, official FOMC schedule & market-implied rate decision odds | `locale?` |
| `get_hedge_fund_rankings` | Daily performance leaderboard of disclosed SEC 13F hedge fund portfolios | `locale?` |
| `get_ipo_and_fundraising` | Upcoming/recent US IPO calendar entries and major corporate financing rounds | `locale?` |

## Direct JSON-RPC & Markdown Examples

```bash
# JSON-RPC 2.0 tool call
curl -sX POST https://fizland.com/api/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_stock_overview","arguments":{"ticker":"NVDA"}}}'

# Markdown content negotiation on any public Fizland URL
curl -sH "Accept: text/markdown" https://fizland.com/stocks/NVDA
curl -sH "Accept: text/markdown" https://fizland.com/digests/smart-money-overlap
```

## Agent Skill

See [`SKILL.md`](./SKILL.md) for a drop-in agent skill covering tool selection, `Accept: text/markdown` fallback, and regulatory citation standards.

## Data Sources & Links

All figures originate from public primary disclosures: **SEC EDGAR (Form 13F, Form 4, Form ADV, 10-K/10-Q/8-K)**, **U.S. House & Senate STOCK Act**, and **Federal Reserve Bank of New York (EFFR)**.

[Website](https://fizland.com) · [AI & MCP Docs](https://fizland.com/docs/ai) · [Methodology](https://fizland.com/methodology) · [X (@fizland_com)](https://x.com/fizland_com) · [Telegram](https://t.me/fizlandcom) · [LinkedIn](https://www.linkedin.com/company/fizlandcom/)

## License

MIT — see [`LICENSE`](./LICENSE).
