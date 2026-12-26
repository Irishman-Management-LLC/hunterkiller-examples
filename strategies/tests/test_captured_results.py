"""Checks the published losing results and repeats the grid route on made-up numbers."""
import csv
from decimal import Decimal
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import grid_replay
from test_core import fixture, T

STRATEGIES = Path(__file__).resolve().parents[1]
RESULTS = STRATEGIES / "data/20261105-20261107/results"


def summary(name):
    return json.loads((RESULTS / name).read_text())


def table_row(label):
    """The cells of the one row in RESULTS.md that starts with this label."""
    rows = [line for line in (STRATEGIES / "RESULTS.md").read_text().splitlines()
            if line.startswith("| " + label)]
    if len(rows) != 1:
        raise AssertionError("Expected one table row: " + label)
    return [cell.strip() for cell in rows[0].strip("|").split("|")][1:]


class TestCapturedResults(unittest.TestCase):
    def test_native_record_adds_up_to_the_published_loss(self):
        record = summary("freqtrade.summary.json")
        positions = [row["net_quote"] for row in record["positions"]]
        days = [row["net_quote"] for row in record["daily_realized_quote"]]
        self.assertAlmostEqual(sum(positions), record["net_quote"])
        self.assertAlmostEqual(sum(days), record["net_quote"])
        self.assertAlmostEqual(record["final_quote"] - record["initial_quote"], record["net_quote"])
        self.assertEqual(len(positions), record["closed_positions"])
        self.assertEqual(sum(net < 0 for net in positions), record["losing_positions"])
        self.assertEqual(table_row("Native Freqtrade"),
                         [f"{record['net_quote']:.2f}", f"{len(positions)} closed positions",
                          f"All {record['losing_positions']} positions"])
        self.assertEqual([table_row(f"November {day}")[0] for day in (5, 6)], [f"{net:.2f}" for net in days])

    def test_grid_record_adds_up_to_the_published_loss(self):
        record = summary("grid.summary.json")
        sales = [fill["realized_net_quote"] for fill in record["fills"] if fill["side"] == "sell"]
        days = [row["net_quote"] for row in record["daily_equity_change"]]
        self.assertAlmostEqual(sum(sales), record["net_quote"])
        self.assertAlmostEqual(sum(days), record["net_quote"])
        self.assertAlmostEqual(sum(fill["fee_quote"] for fill in record["fills"]), record["fees_quote"])
        self.assertEqual(sum(net < 0 for net in sales), record["sell_fills_at_a_loss"])
        self.assertEqual(table_row("Grid quote model"),
                         [f"{record['net_quote']:.2f}", f"{len(record['fills'])} fill events",
                          f"{record['sell_fills_at_a_loss']} sell fills"])
        self.assertEqual([table_row(f"November {day}")[1] for day in (5, 6)], [f"{net:.2f}" for net in days])

    def test_no_exchange_price_data_is_included(self):
        self.assertEqual(sorted(path.name for path in (STRATEGIES / "data").rglob("*") if path.is_file()),
                         ["freqtrade.summary.json", "grid.summary.json"])

        def names(value):
            if isinstance(value, dict):
                return set(value).union(*map(names, value.values()))
            return set().union(*map(names, value)) if isinstance(value, list) else set()

        # An amount together with its fee would give the price back.
        for name in ("freqtrade.summary.json", "grid.summary.json"):
            self.assertFalse(names(summary(name)) & {"price", "mark", "amount", "open_rate", "close_rate",
                                                     "open", "high", "low", "close", "enter_tag"})

    def test_own_receipts_and_candles_run_through_the_grid_command(self):
        # Made-up numbers only: 40 receipts and 40 candles that end below the lower wall.
        closes = ([100, 99, 100, 102] * 10)[:-1] + [97]
        with tempfile.TemporaryDirectory() as folder:
            receipts, candles, output = [Path(folder) / name for name in ("r.jsonl", "c.csv", "result.json")]
            with receipts.open("w") as stream:
                for index in range(40):
                    payload = {**fixture(), "as_of": T - 7200 + 300 * index}
                    stream.write(json.dumps({"received_at": T + 300 * index, "payload": payload}) + "\n")
            with candles.open("w", newline="") as stream:
                rows, last = csv.writer(stream), 100
                rows.writerow(["timestamp", "open", "high", "low", "close"])
                for index, close in enumerate(closes):
                    rows.writerow([int(T) - 300 + 300 * index, last, max(last, close) + 0.3,
                                   min(last, close) - 0.3, close])
                    last = close
            command = ["grid_replay.py", str(receipts), str(candles), str(output), "--source-url", "made-up"]
            with patch.object(sys, "argv", command):
                self.assertEqual(grid_replay.main(), 0)
            result = json.loads(output.read_text())
        self.assertEqual(result["input_basis"], "exact_api_receipts")
        self.assertEqual({fill["reason"] for fill in result["fills"]},
                         {"bid_cross", "ask_cross", "bid_before_stop", "wall_stop"})
        cash, inventory = Decimal(1000), Decimal(0)
        for fill in result["fills"]:
            price, amount, fee = [Decimal(str(fill[key])) for key in ("price", "amount", "fee_quote")]
            self.assertLessEqual(fill["wall_receipt_at"], fill["bar_open"])
            self.assertAlmostEqual(float(fee), float(price * amount) * result["fee_each_side"])
            sign = 1 if fill["side"] == "sell" else -1
            cash += sign * price * amount - fee
            inventory -= sign * amount
            self.assertGreater(inventory, Decimal("-1e-10"))
        self.assertLess(abs(inventory), Decimal("1e-10"))
        self.assertAlmostEqual(float(cash), result["final_quote"])
        self.assertAlmostEqual(float(cash) - 1000, result["net_quote"])


if __name__ == "__main__":
    unittest.main()
