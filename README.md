# Fizland MCP — US Stock Market & SEC Disclosures Server

Free, public, read-only **Model Context Protocol (MCP)** server and AI agent skill for [**Fizland**](https://fizland.com) — query **9,400+ US stocks & ETFs**, **8,100+ SEC Form 13F institutional portfolios**, **SEC Form 4 corporate insider trades**, **US Congressional STOCK Act disclosures**, and live market digests directly from Claude Code, Cursor, Codex, Windsurf, Antigravity, or any MCP-compatible client.

- **MCP Endpoint (Streamable HTTP JSON-RPC 2.0):** `https://fizland.com/api/mcp`
- **Discovery Card:** `https://fizland.com/.well-known/mcp.json`
- **Authentication:** None required (public, read-only)
- **Markdown Negotiation:** Send `Accept: text/markdown` to any public `https://fizland.com/...` URL
- **LLMs Guides:** [`/llms.txt`](https://fizland.com/llms.txt) · [`/llms-full.txt`](https://fizland.com/llms-full.txt) · [`/llms-ru.txt`](https://fizland.com/llms-ru.txt)

---

## Quick Connect

### Claude Code
```bash
claude mcp add --transport http fizland https://fizland.com/api/mcp
```

### Cursor / Windsurf / Antigravity / Generic MCP JSON
Add to your MCP configuration (e.g. `.cursor/mcp.json`):
```json
{
  "mcpServers": {
    "fizland": {
      "url": "https://fizland.com/api/mcp"
    }
  }
}
```

### OpenAI Codex CLI
```bash
codex mcp add fizland --url https://fizland.com/api/mcp
```

---

## Available MCP Tools (7 Read-Only Tools)

| Tool | Description | Key Parameters |
| --- | --- | --- |
| `search_entities` | Search 9,400+ US stocks/ETFs, 8,100+ 13F funds, superinvestors & politicians | `query`, `type?`, `limit?` |
| `get_stock_overview` | Full research snapshot: 13F holders, 12m Form 4 & STOCK Act summaries, earnings | `ticker`, `locale?` (`en`\|`ru`) |
| `get_stock_13f_holders` | Top institutional SEC Form 13F holders ranked by reported USD value | `ticker`, `limit?` |
| `get_insider_trades` | Open-market SEC Form 4 corporate insider buys/sales with SEC EDGAR links | `ticker?`, `direction?`, `limit?` |
| `get_congress_trades` | US House, Senate & Executive STOCK Act stock trades with official filing links | `ticker?`, `politician?`, `direction?`, `limit?` |
| `get_fund_or_investor_portfolio` | Disclosed 13F portfolio or STOCK Act trading profile by slug or name | `query`, `locale?` (`en`\|`ru`) |
| `get_market_digests` | Live quantitative digests (`largest-us-insider-buys`, `cluster-insider-buys`, `largest-us-insider-sales`, `congress-stock-trades`, `most-held-hedge-fund-stocks`) | `slug?`, `locale?` (`en`\|`ru`) |

## Available MCP Resources (8 Resources)
- `fizland://llms.txt` — Concise English platform guide
- `fizland://llms-full.txt` — Detailed English reference (top 150 stocks, top 100 13F funds, Form 4 & STOCK Act)
- `fizland://llms-ru.txt` — Russian market reference
- `fizland://digests/<slug>` — Live Markdown digests for all 5 SEC/STOCK Act rankings

---

## Direct JSON-RPC & Markdown Examples

```bash
# JSON-RPC 2.0 tool call
curl -sX POST https://fizland.com/api/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_stock_overview","arguments":{"ticker":"NVDA"}}}'

# Markdown content negotiation on any public Fizland URL
curl -sH "Accept: text/markdown" https://fizland.com/stocks/NVDA
curl -sH "Accept: text/markdown" https://fizland.com/digests/cluster-insider-buys
```

---

## Agent Skill
See [`SKILL.md`](./SKILL.md) for a drop-in agent skill covering tool selection, `Accept: text/markdown` fallback, and SEC/STOCK Act citation standards.

## Data Sources & Citation
All figures originate from public regulatory disclosures: **SEC EDGAR Form 13F**, **SEC EDGAR Form 4**, **U.S. House & Senate STOCK Act**, and **SEC 10-K/10-Q/8-K** filings. See [Fizland Data Methodology](https://fizland.com/methodology).

## License
MIT — see [`LICENSE`](./LICENSE).
