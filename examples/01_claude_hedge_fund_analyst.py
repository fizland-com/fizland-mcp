"""Recipe 1: Build an AI Hedge Fund Analyst Agent in 20 lines with Claude + Fizland SDK.

Requires:
    pip install anthropic
    export ANTHROPIC_API_KEY="sk-ant-..."
    PYTHONPATH=sdk/python python3 examples/01_claude_hedge_fund_analyst.py NVDA
"""

import os
import sys
from fizland import FizlandClient


def main() -> None:
    ticker = (sys.argv[1] if len(sys.argv) > 1 else "NVDA").upper()
    fiz = FizlandClient()

    overview = fiz.get_stock_overview(ticker)
    holders = fiz.get_stock_13f_holders(ticker, limit=10)
    insiders = fiz.get_insider_trades(ticker=ticker, limit=10)
    congress = fiz.get_congress_trades(ticker=ticker, limit=10)

    context = "\n\n---\n\n".join([overview.markdown, holders.markdown, insiders.markdown, congress.markdown])
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(f"[No ANTHROPIC_API_KEY set — printing live Fizland SEC briefing for {ticker}]\n")
        print(context[:2400])
        return

    import anthropic

    client = anthropic.Anthropic()
    msg = client.messages.create(
        model="claude-3-7-sonnet-latest",
        max_tokens=900,
        messages=[
            {
                "role": "user",
                "content": (
                    f"Act as a senior buy-side equity analyst. Using ONLY the live SEC 13F, Form 4, and STOCK Act "
                    f"disclosures below from Fizland, write a concise 5-bullet investment memo on {ticker} "
                    f"with source links.\n\n{context}"
                ),
            }
        ],
    )
    print(msg.content[0].text)


if __name__ == "__main__":
    main()
