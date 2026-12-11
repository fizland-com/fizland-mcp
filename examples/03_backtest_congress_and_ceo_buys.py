"""Recipe 3: Compare Copy-Trade Backtests (Pelosi vs Buffett vs 3/3 Overlap vs S&P 500).

Run with zero external dependencies:
    PYTHONPATH=sdk/python python3 examples/03_backtest_congress_and_ceo_buys.py
"""

from fizland import FizlandClient

STRATEGIES = [
    "smart-money-overlap",
    "smart-money-score-top10",
    "pelosi-disclosures",
    "berkshire-13f",
    "ceo-cluster-buys",
    "congress-top-buys",
]


def main() -> None:
    fiz = FizlandClient()
    print("Fizland 3-Year Copy-Trade Backtest Comparison ($10,000 initial capital)\n")
    print(f"{'Strategy':<26} {'Final ($)':>12} {'Return':>10} {'Alpha vs SPY':>14} {'Max DD':>10}")
    print("-" * 76)
    for strat in STRATEGIES:
        res = fiz.simulate_copy_trade_strategy(strat, amount=10_000, horizon="3y")
        s = res.structured
        print(
            f"{strat:<26} "
            f"${s.get('strategyFinalValue', 0):>11,} "
            f"{s.get('strategyTotalReturnPct', 0):>+9.1f}% "
            f"{s.get('alphaPct', 0):>+13.1f}% "
            f"{s.get('maxDrawdownPct', 0):>9.1f}%"
        )


if __name__ == "__main__":
    main()
