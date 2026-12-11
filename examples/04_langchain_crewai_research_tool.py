"""Recipe 4: Drop-in LangChain / CrewAI / LlamaIndex Smart Money Research Tool.

Works standalone or wrapped with `@langchain_core.tools.tool` / `crewai.tools.tool`.
"""

from fizland import FizlandClient

_CLIENT = FizlandClient()


def fizland_compare_stocks(tickers_csv: str) -> str:
    """Compare 2-5 US stock tickers (comma-separated, e.g. 'NVDA,AAPL,MSFT') across SEC 13F hedge funds, Form 4 insiders, Congress trades & Fizland Smart Money Score."""
    tickers = [t.strip().upper() for t in tickers_csv.split(",") if t.strip()][:5]
    return _CLIENT.compare_smart_money(tickers).markdown


def fizland_smart_money_leaderboard(limit: int = 10) -> str:
    """Return the live Top US stocks ranked by Fizland Smart Money Score (0-100)."""
    return _CLIENT.get_smart_money_leaderboard(limit=limit).markdown


if __name__ == "__main__":
    print(fizland_smart_money_leaderboard(limit=5))
