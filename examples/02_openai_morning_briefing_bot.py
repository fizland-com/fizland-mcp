"""Recipe 2: Automated Morning Smart Money Briefing Bot with OpenAI + Fizland SDK.

Requires:
    pip install openai
    export OPENAI_API_KEY="sk-..."
    PYTHONPATH=sdk/python python3 examples/02_openai_morning_briefing_bot.py
"""

import os
from fizland import FizlandClient


def main() -> None:
    fiz = FizlandClient()
    leaderboard = fiz.get_smart_money_leaderboard(limit=10)
    overlap = fiz.get_smart_money_overlap()
    ceo_buys = fiz.get_ceo_cfo_insider_buys()

    raw_brief = "\n\n".join([leaderboard.markdown[:1500], overlap.markdown[:1200], ceo_buys.markdown[:1200]])
    if not os.environ.get("OPENAI_API_KEY"):
        print("[No OPENAI_API_KEY set — printing raw Fizland Morning Smart Money Brief]\n")
        print(raw_brief[:2500])
        return

    from openai import OpenAI

    client = OpenAI()
    resp = client.responses.create(
        model="gpt-4.1-mini",
        input=(
            "Summarize today's US Smart Money briefing into 4 plain-English takeaways for retail investors "
            "(include exact tickers, Smart Money Scores, and Fizland links):\n\n" + raw_brief
        ),
    )
    print(resp.output_text)


if __name__ == "__main__":
    main()
