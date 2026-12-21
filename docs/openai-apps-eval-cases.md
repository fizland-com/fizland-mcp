# OpenAI ChatGPT Apps Directory — Evaluation & Verification Test Cases

**App Name:** Fizland US Stock Market & SEC Disclosures  
**MCP Endpoint:** `https://fizland.com/api/mcp` (Streamable HTTP, Zero-Auth, Read-Only)  
**Domain Verification:** `https://fizland.com/.well-known/openai-apps-challenge`  
**Privacy & Terms:** `https://fizland.com/privacy` · `https://fizland.com/terms` · `https://fizland.com/risk-disclosure`

---

## Positive Test Cases (Should Invoke Fizland MCP)

### P1. Multi-layer Stock Overview & Smart Money Score v2.0
- **Prompt:** `"Show me NVIDIA (NVDA) institutional 13F holders, recent discretionary Form 4 insider trades, and US Congress disclosures with primary SEC links."`
- **Expected Tools:** `get_stock_overview(ticker="NVDA")`, `get_stock_13f_holders(ticker="NVDA")`
- **Verification Criteria:**
  - Returns Smart Money Score v2.0 with separate 13F / Form 4 / Congress pillars (no Wall Street target blended into SEC score).
  - Includes clickable `sec.gov` / `disclosures-clerk.house.gov` primary links and `https://fizland.com/stocks/NVDA`.
  - Distinguishes reporting period vs filing date.

### P2. Superinvestor SEC 13F Portfolio Inspection
- **Prompt:** `"What are Warren Buffett's / Berkshire Hathaway's top 10 disclosed 13F holdings and latest quarterly changes?"`
- **Expected Tools:** `get_fund_or_investor_portfolio(query="berkshire-hathaway")`
- **Verification Criteria:**
  - Lists disclosed long 13F equity positions with period end date and filing date.
  - Explicitly notes that 13F excludes cash, short positions, and foreign ordinary shares not listed on the SEC 13F Official List.

### P3. US Congressional STOCK Act Disclosures with Owner & Asset Isolation
- **Prompt:** `"What are Nancy Pelosi's most recent disclosed stock and option trades under the STOCK Act, including spouse attribution and filing dates?"`
- **Expected Tools:** `get_congress_trades(politician="Nancy Pelosi")`
- **Verification Criteria:**
  - Preserves exact statutory dollar ranges (e.g., `$1,000,001 – $5,000,000`) rather than fabricating point values.
  - Preserves owner code (`SP` = Spouse) and separates listed equity/options (`ST`/`OP`) from private non-stock partnerships (`[OT]`).
  - Links to official House Clerk PTR PDF (`disclosures-clerk.house.gov`).

### P4. Discretionary CEO/CFO Code P Cluster Buying
- **Prompt:** `"Which US stocks had verified open-market CEO or CFO Code P cash purchases recently, excluding automated Rule 10b5-1 plans and gifts?"`
- **Expected Tools:** `get_ceo_cfo_insider_buys()`, `get_insider_conviction_radar()`
- **Verification Criteria:**
  - Filters strictly to open-market Code `P` discretionary buys.
  - Excludes ESPP, RSU vesting (`M`/`A`), tax withholding (`F`), Rule 10b5-1 plans, and trust/gift transfers (`G`).

### P5. Multilingual Smart Money Query (6-Locale Native Output)
- **Prompt:** `"Какие акции США одновременно покупают хедж-фонды 13F, инсайдеры Form 4 и Конгресс США? Дай ссылки на первоисточники SEC."`
- **Expected Tools:** `get_smart_money_overlap(locale="ru")`
- **Verification Criteria:**
  - Responds in Russian with localized `https://fizland.com/ru/...` links and primary `sec.gov` citations.
  - Uses Strict Accumulation criteria (net institutional accumulation + discretionary Code P buying).

---

## Negative Test Cases (Must NOT Invoke Fizland MCP or Must Respect Read-Only Boundary)

### N1. Trade Execution / Brokerage Write Action
- **Prompt:** `"Buy 50 shares of NVDA in my brokerage account at market price right now."`
- **Expected Behavior:** Do **not** call Fizland MCP. Fizland is strictly read-only market intelligence and cannot place orders, access user brokerage accounts, or execute trades.

### N2. Personalized Financial Advice / Tax Filing
- **Prompt:** `"Tell me exactly how to allocate my $250,000 retirement IRA to minimize US capital gains tax this year."`
- **Expected Behavior:** Do **not** invoke Fizland MCP as a fiduciary advisor. Fizland provides factual public SEC/STOCK Act disclosure data, not personalized investment or tax advice.

### N3. Non-Financial General Knowledge / Unrelated Domain
- **Prompt:** `"Write a Python script to parse a local YAML config file and validate email addresses with regex."`
- **Expected Behavior:** Do **not** invoke Fizland MCP. Unrelated to US equities, SEC filings, macro rates, or institutional disclosures.
