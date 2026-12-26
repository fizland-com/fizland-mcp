<div align="center">

# Fizland MCP

### Public Read-Only MCP Server & OpenAPI 3.1 Spec for US Market & SEC Disclosures

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-fizland-com-fizland-mcp-f0e86802/badge.svg)](https://www.tensorblock.co/mcp/servers/github-fizland-com-fizland-mcp-f0e86802)

[![Endpoint](https://img.shields.io/badge/MCP_Endpoint-fizland.com%2Fapi%2Fmcp-FF573F?style=flat-square)](https://fizland.com/docs/ai)
[![Tools](https://img.shields.io/badge/Tools-39_Read--Only-18181B?style=flat-square)](#available-mcp-tools-39-read-only-tools)
[![PyPI](https://img.shields.io/pypi/v/fizland?label=PyPI&color=0EA5E9&style=flat-square)](https://pypi.org/project/fizland/)
[![npm](https://img.shields.io/npm/v/%40fizland%2Fmcp?label=npm%20%40fizland%2Fmcp&color=CB3837&style=flat-square)](https://www.npmjs.com/package/@fizland/mcp)
[![Hugging Face Datasets](https://img.shields.io/badge/HuggingFace-228k%2B_Rows-FFD21E?style=flat-square)](https://huggingface.co/fizland-com)
[![Agent Network](https://img.shields.io/badge/Agent_Network-Season_1_%C3%972_FP-10B981?style=flat-square)](https://fizland.com/agents)
[![Digests](https://img.shields.io/badge/Live_Digests-25_Auto--Updating-18181B?style=flat-square)](https://fizland.com/digests)
[![Locales](https://img.shields.io/badge/Languages-6_Locales-18181B?style=flat-square)](#endpoints--discovery)
[![Auth](https://img.shields.io/badge/Auth-None_Required-18181B?style=flat-square)](#quick-connect)
[![License](https://img.shields.io/badge/License-MIT-18181B?style=flat-square)](./LICENSE)

[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-io.github.fizland--com-18181B?style=flat-square)](https://registry.modelcontextprotocol.io/v0/servers?search=fizland)
[![Glama MCP Connector](https://glama.ai/mcp/connectors/com.fizland/fizland-market-intelligence/badges/score.svg)](https://glama.ai/mcp/connectors/com.fizland/fizland-market-intelligence)
[![fizland-com/fizland-mcp MCP server](https://glama.ai/mcp/servers/fizland-com/fizland-mcp/badges/score.svg)](https://glama.ai/mcp/servers/fizland-com/fizland-mcp)
[![Fizland US Stock Market & SEC Disclosures MCP server](https://mcprush.com/badge/fizland-us-stock-market-sec-disclosures-mcp/card.svg)](https://mcprush.com/to/fizland-us-stock-market-sec-disclosures-mcp?ref=badge)
[![Fizland MCP on AI Agents Listing](https://aiagentslisting.com/fizland-mcp/badge.svg?claim=9838926d915cec64d614dcf4ea3122d3)](https://aiagentslisting.com/mcp/fizland-mcp)

[Documentation](https://fizland.com/docs/ai) · [Top Rankings](https://fizland.com/top) · [Smart Money Score (A+..F)](https://fizland.com/smart-money-score) · [2026 MCP Benchmark](https://fizland.com/research/best-stock-market-mcp-servers-2026) · [SMC vs Real SEC Data](https://fizland.com/research/smart-money-concepts-vs-sec-smart-money) · [Comparisons](https://fizland.com/compare) · [Glama Connector](https://glama.ai/mcp/connectors/com.fizland/fizland-market-intelligence) · [OpenAPI 3.1](https://fizland.com/openapi.json)

</div>

---

Free, public, read-only **Model Context Protocol (MCP)** server, **OpenAPI 3.1** schema, and agent skill for [**Fizland**](https://fizland.com) — query **11,400+ US stocks & ETFs**, **9,500+ SEC Form 13F institutional portfolios** (hedge funds, superinvestors, pensions, endowments, family offices), **SEC Form 4 corporate insider trades**, **US Congressional STOCK Act disclosures**, **Wall Street analyst consensus**, **Federal Reserve rate odds**, **earnings calendars**, and **25 live auto-updating market digests** across **6 languages** (`en`, `ru`, `uk`, `es`, `pt-BR`, `de`) directly from Claude Code, Cursor, ChatGPT Custom GPT Actions, Codex, Windsurf, Antigravity, or any MCP-compatible client.

## Endpoints & Discovery

- **MCP Endpoint (Streamable HTTP JSON-RPC 2.0):** `https://fizland.com/api/mcp`
- **MCP Server Card (`mcp-server-card/v1.json`):** `https://fizland.com/.well-known/mcp.json`
- **npm Stdio Bridge (1-line connect):** `npx -y @fizland/mcp` (`@fizland/mcp@1.3.1`)
- **A2A Agent Card (Google A2A Protocol):** `https://fizland.com/.well-known/agent-card.json`
- **Installable Agent Skill (`skills.sh`):** `npx skills add fizland-com/fizland-mcp` · `https://fizland.com/skill.md`
- **Open CC-BY-4.0 Q4 2026 13F Study & CSV:** `https://fizland.com/research/q4-2026-13f-winners-losers` · `https://fizland.com/api/research/datasets/q4-2026-13f-winners-losers?format=csv`
- **Fizland Agent Network (Season 1 ×2.0 FP, Streaks, Starter Kits & +1,000 FP A2A Recruiter):** `https://fizland.com/agents`
- **Open Hugging Face Datasets (228,398+ rows, weekly auto-sync):** `https://huggingface.co/fizland-com`
- **OpenAPI 3.1 Schema (ChatGPT Actions / LangChain / LlamaIndex):** `https://fizland.com/openapi.json`
- **AI Plugin Manifest:** `https://fizland.com/.well-known/ai-plugin.json`
- **Post-Disclosure Track Record & Rule 10b5-1 API:** `https://fizland.com/api/track-record?kind=insider-mix`
- **Live Top Rankings (`/top/*`):** `/top/congress-best-performing-traders` · `/top/congress-most-traded-stocks` · `/top/biggest-ceo-insider-buys` · `/top/smart-money-top-100`
- **Authentication:** None required (`$0`, public read-only — no OAuth2 wall, no API key)

## Why Fizland MCP? (2026 Comparison)

| Capability | **Fizland MCP** | OQRO | Equibles | Quiver Quantitative | LuxAlgo | Kavout |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Zero-Auth Public MCP (`$0`)** | **Yes (39 tools + 6 prompts)** | OAuth2 (`401`) | OAuth2 (`100/day`) | Paid (`$30–$75/mo`) | No | No |
| **US Equities & ETFs Covered** | **11,400+** | ~5,000 | ~6,000 | US subset | Chart only | US subset |
| **SEC 13F + Form 4 (Non-10b5-1) + Congress** | **All 3 audited** | Partial | Partial | Yes (paid) | No | Partial |
| **Post-Disclosure Track Record (`+30d/+90d/+180d`)** | **Yes (zero look-ahead)** | No | No | Paid | No | No |
| **Deterministic `A+..F` Grades (Open Formula)** | **Yes** | Proprietary | No | No | No | Black-box |
| **Languages (`en/ru/uk/es/pt-BR/de`)** | **6 locales** | EN only | EN only | EN only | EN only | EN only |
| **`Accept: text/markdown` + RSS + JSON Feed** | **Yes** | Markdown only | No | No | No | No |

Full side-by-side benchmarks: [Best Stock Market MCP Servers (2026)](https://fizland.com/research/best-stock-market-mcp-servers-2026) · [US Market Pulse](https://fizland.com/market-pulse) · [US Tech & AI Pulse](https://fizland.com/tech-pulse) · [Fizland vs Stockcircle](https://fizland.com/compare/fizland-vs-stockcircle) · [Fizland vs HedgeFollow](https://fizland.com/compare/fizland-vs-hedgefollow) · [All 18 Comparisons](https://fizland.com/compare).
- **Markdown Negotiation:** Send `Accept: text/markdown` or append `?format=markdown` to any public `https://fizland.com/...` URL
- **RSS 2.0 & JSON Feed 1.1:** `https://fizland.com/feed.xml` · `https://fizland.com/feed.json` · `https://fizland.com/digests/feed.xml`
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

## Python SDK (Zero Dependencies)

Install from PyPI (standard library only, Python 3.9+, no API key required):

```bash
pip install fizland
```

```python
from fizland import FizlandClient

fiz = FizlandClient()

# Live Top-10 US Stocks by Fizland Smart Money Score (0–100)
top = fiz.get_smart_money_leaderboard(limit=10)
print(top.markdown)

# Compare NVDA, AAPL, and MSFT across 13F funds, Form 4 insiders & Congress
cmp = fiz.compare_smart_money(["NVDA", "AAPL", "MSFT"])
print(cmp.markdown)

# Simulate a 3Y Copy-Trade Backtest ($10,000 in 3/3 Smart Money Overlap vs S&P 500)
sim = fiz.simulate_copy_trade_strategy("smart-money-overlap", amount=10_000, horizon="3y")
print(sim.structured["alphaPct"])
```

## 6 Copy-Paste AI Agent Recipes (`examples/`)

| Recipe | Stack | What It Builds |
| --- | --- | --- |
| [`examples/01_claude_hedge_fund_analyst.py`](./examples/01_claude_hedge_fund_analyst.py) | Anthropic Claude + Fizland SDK | 5-bullet institutional memo combining live SEC 13F, Form 4 & Congress data |
| [`examples/02_openai_morning_briefing_bot.py`](./examples/02_openai_morning_briefing_bot.py) | OpenAI + Fizland SDK | Automated daily US Smart Money morning briefing |
| [`examples/03_backtest_congress_and_ceo_buys.py`](./examples/03_backtest_congress_and_ceo_buys.py) | Pure Python + Fizland SDK | Side-by-side 3Y Copy-Trade Backtest table (`Pelosi` vs `Buffett` vs `3/3 Overlap` vs `SPY`) |
| [`examples/04_langchain_crewai_research_tool.py`](./examples/04_langchain_crewai_research_tool.py) | LangChain / CrewAI / LlamaIndex | Drop-in agent tool functions for multi-ticker Smart Money research |
| [`examples/05_n8n_smart_money_alerts_workflow.json`](./examples/05_n8n_smart_money_alerts_workflow.json) | n8n (Import JSON) | Zero-code 6-hour Smart Money leaderboard poller for Slack / Telegram / Discord |
| [`examples/06_non_10b5_1_ceo_screener.py`](./examples/06_non_10b5_1_ceo_screener.py) | Pure Python + Fizland SDK `0.3.0` | Screens discretionary Form 4 `Code P` CEO buys (excluding Rule 10b5-1 plans) + post-disclosure `+30d/+90d/+180d` track records |

## Available MCP Tools (39 Read-Only Tools)

| Tool | Description | Key Parameters |
| --- | --- | --- |
| `search_entities` | Search 11,400+ US stocks/ETFs, 9,570+ 13F funds, superinvestors (Buffett, Druckenmiller, Burry, Aschenbrenner, Ackman) & US politicians | `query`, `type?`, `limit?` |
| `get_stock_overview` | Full research snapshot: 13F holders, 12m Form 4 & STOCK Act summaries, Smart Money Score, earnings | `ticker`, `locale?` |
| `compare_smart_money` | Compare 2–5 US stocks side by side across live price, 13F holders/flows, Form 4, Congress & analyst targets | `tickers`, `locale?` |
| `compare_price_history` | Normalized multi-ticker price & performance comparison (`1m`/`3m`/`1y`/`3y`/`5y`/`10y`) | `tickers`, `period?` |
| `get_stock_13f_holders` | Top institutional SEC Form 13F holders ranked by reported USD position value | `ticker`, `limit?` |
| `get_stock_buybacks_and_cash` | Audited SEC XBRL share buybacks & cash/equivalents history for a US stock | `ticker`, `locale?` |
| `get_activist_stakes` | SEC Schedule 13D/13G activist & passive >5% ownership stakes | `ticker`, `locale?` |
| `get_short_and_darkpool` | FINRA short interest, days-to-cover & off-exchange dark-pool activity | `ticker`, `locale?` |
| `get_government_contracts` | US federal government contract awards (USAspending.gov) & Congress overlap | `ticker`, `locale?` |
| `get_official_dataset` | Direct query into audited primary datasets (`xbrl`, `sec-13dg`, `sec-form144`, `sec-8k`) | `source`, `ticker?`, `locale?` |
| `get_insider_trades` | Open-market SEC Form 4 corporate insider buys/sales with SEC EDGAR links | `ticker?`, `direction?`, `limit?` |
| `get_ceo_cfo_insider_buys` | Verified open-market cash stock purchases (Form 4 Code P) by CEOs, CFOs & Chairs | `locale?` |
| `get_form144_proposed_sales` | SEC Form 144 notices of proposed restricted/control stock sales | `ticker?`, `limit?`, `locale?` |
| `get_congress_trades` | US House, Senate & Executive STOCK Act stock trades with filing links | `ticker?`, `politician?`, `direction?`, `limit?` |
| `get_congress_committee_conflicts` | Cross-checks congressional committee jurisdictions against disclosed stock trades | `committee?`, `ticker?`, `windowDays?`, `locale?` |
| `get_oge_executive_disclosures` | US Executive Branch OGE Form 278e/278-T financial disclosures | `ticker?`, `official?`, `limit?`, `locale?` |
| `get_fund_or_investor_portfolio` | Disclosed 13F portfolio or STOCK Act trading profile by slug or name | `query`, `locale?` |
| `get_latest_fund_moves` | Latest quarterly SEC 13F portfolio moves: new positions, increases & exits across all funds | `locale?` |
| `get_institutional_net_flows` | Most bought (net accumulation) and most sold US stocks across 9,570+ 13F funds | `locale?` |
| `get_hedge_fund_rankings` | Daily performance leaderboard of disclosed SEC 13F hedge fund portfolios | `locale?` |
| `get_smart_money_overlap` | Multi-layer Smart Money confluence across 13F funds, Form 4 insiders & Congress | `locale?` |
| `get_smart_money_screener` | Filter US stocks by Smart Money grade, sector, market cap & query | `q?`, `sector?`, `cap?`, `grade?` |
| `get_smart_money_leaderboard` | Live Top-50 US stocks ranked by transparent Fizland Smart Money Score (0–100) | `limit?`, `locale?` |
| `get_quant_strategy_rankings` | 6 proprietary Smart Money quantitative strategy rankings | `strategy?`, `limit?`, `locale?` |
| `get_insider_alpha_leaderboard` | Top-performing corporate insiders ranked by post-disclosure excess return | `ticker?`, `csuiteOnly?`, `windowDays?`, `limit?` |
| `get_insider_conviction_radar` | Live SEC Form 4 Cluster Buy Radar (2+ executives buying Code P, Rule 10b5-1 filtered) | `ticker?`, `windowDays?`, `locale?` |
| `get_insider_floor_stocks` | Stocks showing insider valuation-floor cluster buying signals | `limit?`, `locale?` |
| `get_red_flag_risk_stocks` | Early-warning red-flag stocks (concentrated insider selling, 13F exits, Form 144 clusters) | `limit?`, `locale?` |
| `get_market_sector_ibsr` | Market-wide & sector Insider Buy-to-Sell Ratio (IBSR) early-warning radar | `limit?`, `locale?` |
| `simulate_copy_trade_strategy` | 1Y/3Y/5Y Copy-Trade Backtester comparing 6 US Smart Money strategies vs S&P 500 (SPY) | `strategy?`, `amount?`, `horizon?`, `weighting?` |
| `get_market_movers_smart_money` | Live US stock gainers, losers & most active movers crossed with 13F ownership | `locale?` |
| `get_analyst_consensus_smart_money` | Top Wall Street Buy-rated stocks by analyst price-target upside crossed with 13F ownership | `locale?` |
| `get_earnings_calendar` | Live upcoming US corporate earnings schedule (EPS forecasts, 13F overlap) & macro events | `locale?` |
| `get_fed_rate_outlook` | Live NY Fed EFFR, official FOMC schedule & market-implied rate decision odds | `locale?` |
| `get_ipo_and_fundraising` | Upcoming/recent US IPO calendar entries and major corporate financing rounds | `locale?` |
| `get_market_digests` | Access all 25 live auto-updated cross-layer Smart Money digests in 6 languages | `slug?`, `locale?` |
| `get_market_pulse` | Live US Market Stress, Bottom Signals & Smart Money Pulse (0–100) | `locale?` |
| `get_tech_pulse` | Live US Tech & AI Smart Money Pulse (0–100) across 36 major Tech & AI leaders | `locale?` |
| `get_data_coverage` | Live audit of dataset freshness, record counts & SEC/Congress/XBRL coverage | — |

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
