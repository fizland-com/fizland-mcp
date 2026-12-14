"""Screen discretionary SEC Form 4 Code P CEO buys (excluding Rule 10b5-1 plans)
and inspect audited post-disclosure +30d/+90d/+180d track records using Fizland.

Run (zero API keys, zero external dependencies):
    python3 examples/06_non_10b5_1_ceo_screener.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk" / "python"))

from fizland import FizlandClient


def main() -> None:
    fiz = FizlandClient()

    print("=== 1. Market-Wide Rule 10b5-1 vs Discretionary Code P Mix (365d) ===")
    mix = fiz.get_insider_signal_mix(days=365)
    sm = mix.get("signalMix", {})
    print(
        f"Discretionary Code P buys: {sm.get('discretionaryBuys', {}).get('count', 0)} "
        f"({sm.get('discretionaryBuySharePct')}% of open-market buys)"
    )
    print(
        f"Scheduled Rule 10b5-1 sales: {sm.get('plannedSales10b51', {}).get('count', 0)} "
        f"({sm.get('plannedSaleSharePct')}% of open-market sales)\n"
    )

    print("=== 2. Live Biggest Discretionary CEO/CFO Insider Buys (Markdown) ===")
    ceo_md = fiz.fetch_top_ranking("biggest-ceo-insider-buys")
    print("\n".join(ceo_md.splitlines()[:28]))
    print()

    print("=== 3. Audited Post-Disclosure Track Record for NVDA Insiders ===")
    nvda = fiz.get_ticker_insider_track_record("NVDA")
    d90 = nvda.get("discretionaryBuysTrackRecord", {}).get("d90", {})
    print(
        f"NVDA discretionary Code P buys (+90d post-disclosure): "
        f"evaluated={d90.get('evaluatedCount')} avg={d90.get('avgReturnPct')}% winRate={d90.get('winRatePct')}%"
    )


if __name__ == "__main__":
    main()
