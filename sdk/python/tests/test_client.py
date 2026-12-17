import json
from io import BytesIO
import unittest
from unittest.mock import patch

from fizland import FizlandClient, FizlandError


class _FakeResponse:
    def __init__(self, body: str) -> None:
        self._buf = BytesIO(body.encode("utf-8"))

    def read(self) -> bytes:
        return self._buf.read()

    def __enter__(self) -> "_FakeResponse":
        return self

    def __exit__(self, *args: object) -> None:
        return None


class FizlandClientTests(unittest.TestCase):
    def test_parses_json_and_sse_tool_responses(self) -> None:
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "result": {
                "content": [{"type": "text", "text": "# Top 10 Smart Money Score\nTSM 95/100"}],
                "structuredContent": {"leaderboard": [{"ticker": "TSM", "score": 95}]},
            },
        }
        sse = f"event: message\ndata: {json.dumps(payload)}\n\n"
        with patch("urllib.request.urlopen", return_value=_FakeResponse(sse)) as mock_open:
            client = FizlandClient()
            res = client.get_smart_money_leaderboard(limit=10)
            self.assertEqual(res.tool, "get_smart_money_leaderboard")
            self.assertIn("TSM 95/100", res.markdown)
            self.assertEqual(res.structured["leaderboard"][0]["ticker"], "TSM")
            req = mock_open.call_args[0][0]
            body = json.loads(req.data.decode("utf-8"))
            self.assertEqual(body["params"]["name"], "get_smart_money_leaderboard")
            self.assertEqual(body["params"]["arguments"]["limit"], 10)

    def test_simulate_copy_trade_strategy_payload(self) -> None:
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "result": {
                "content": [{"type": "text", "text": "Alpha +50%"}],
                "structuredContent": {"alphaPct": 50.0},
            },
        }
        with patch("urllib.request.urlopen", return_value=_FakeResponse(json.dumps(payload))) as mock_open:
            client = FizlandClient()
            res = client.simulate_copy_trade_strategy("pelosi-disclosures", amount=25000, horizon="5y", weighting="conviction")
            self.assertEqual(res.structured["alphaPct"], 50.0)
            body = json.loads(mock_open.call_args[0][0].data.decode("utf-8"))
            self.assertEqual(body["params"]["arguments"]["strategy"], "pelosi-disclosures")
            self.assertEqual(body["params"]["arguments"]["amount"], 25000)
            self.assertEqual(body["params"]["arguments"]["weighting"], "conviction")

    def test_raises_fizland_error_on_rpc_error(self) -> None:
        payload = {"jsonrpc": "2.0", "id": 1, "error": {"code": -32602, "message": "Unknown tool"}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(json.dumps(payload))):
            with self.assertRaises(FizlandError):
                FizlandClient().call_tool("nonexistent_tool")

    def test_track_record_and_top_ranking_helpers(self) -> None:
        mix_payload = {
            "lookbackDays": 365,
            "signalMix": {
                "discretionaryBuys": {"count": 420},
                "plannedSales10b51": {"count": 1800},
                "plannedSaleSharePct": 72.5,
            },
        }
        with patch("urllib.request.urlopen", return_value=_FakeResponse(json.dumps(mix_payload))) as mock_open:
            client = FizlandClient()
            res = client.get_insider_signal_mix(days=180)
            self.assertEqual(res["signalMix"]["discretionaryBuys"]["count"], 420)
            req = mock_open.call_args[0][0]
            self.assertIn("/api/track-record?kind=insider-mix&days=180", req.full_url)

        with patch("urllib.request.urlopen", return_value=_FakeResponse("# Biggest CEO Buys\n")) as mock_open:
            md = FizlandClient().fetch_top_ranking("biggest-ceo-insider-buys", locale="ru")
            self.assertIn("Biggest CEO Buys", md)
            req = mock_open.call_args[0][0]
            self.assertTrue(req.full_url.endswith("/ru/top/biggest-ceo-insider-buys"))
            self.assertEqual(req.get_header("Accept"), "text/markdown")

    def test_market_pulse_tech_pulse_and_conviction_radar(self) -> None:
        for method_name, tool_name, kwargs in [
            ("get_market_pulse", "get_market_pulse", {"locale": "de"}),
            ("get_tech_pulse", "get_tech_pulse", {"locale": "es"}),
            ("get_insider_conviction_radar", "get_insider_conviction_radar", {"ticker": "NVDA", "window_days": 60, "locale": "en"}),
        ]:
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "result": {
                    "content": [{"type": "text", "text": f"# {tool_name}"}],
                    "structuredContent": {"ok": True},
                },
            }
            with patch("urllib.request.urlopen", return_value=_FakeResponse(json.dumps(payload))) as mock_open:
                client = FizlandClient()
                res = getattr(client, method_name)(**kwargs)
                self.assertEqual(res.tool, tool_name)
                body = json.loads(mock_open.call_args[0][0].data.decode("utf-8"))
                self.assertEqual(body["params"]["name"], tool_name)


if __name__ == "__main__":
    unittest.main()
