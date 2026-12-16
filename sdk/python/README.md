# Fizland Python SDK (`fizland`)

Zero-dependency Python SDK for **[Fizland](https://fizland.com)** — US Smart Money & primary SEC disclosures intelligence.

- **No API key required** (`$0`, read-only public endpoint `https://fizland.com/api/mcp`)
- **20 MCP tools** covering 11,400+ US stocks & ETFs, 9,570+ SEC Form 13F hedge funds, Form 4 open-market corporate insider trades (`Code P`, non-10b5-1), US Congress STOCK Act disclosures, FOMC rate odds, and Smart Money Score (`0–100`, Grades `A+..F`)
- **6 locales supported** (`en`, `ru`, `uk`, `es`, `pt-BR`, `de`)

## Installation

```bash
pip install fizland
```

Or directly from GitHub:

```bash
pip install "git+https://github.com/fizland-com/fizland-mcp.git#subdirectory=sdk/python"
```

## Quick Start

```python
from fizland import FizlandClient

client = FizlandClient()

# Search entities (stocks, hedge funds, politicians)
print(client.search_entities("NVDA"))

# Get full stock overview (13F funds, Form 4 insiders, Congress trades)
print(client.get_stock_overview("NVDA"))

# Get Smart Money 3/3 Overlap (funds + insiders + Congress buying together)
print(client.get_smart_money_overlap())
```

## Links

- **Website:** https://fizland.com
- **MCP Endpoint:** https://fizland.com/api/mcp
- **AI & MCP Documentation:** https://fizland.com/docs/ai
- **Smart Money Score Leaderboard:** https://fizland.com/smart-money-score
- **GitHub Repository:** https://github.com/fizland-com/fizland-mcp
