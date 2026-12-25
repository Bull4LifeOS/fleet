"""The exact description of phone_agent/usage.py (task usage)."""
import unittest

from phone_agent.usage import total, line


class Usage(unittest.TestCase):
    CALLS = [{"model": "big", "ok": True, "tokens_in": 1000000, "tokens_out": 200000}, {"model": "small", "ok": True, "tokens_in": 900, "tokens_out": 50},
             {"model": "big", "ok": False, "tokens_in": None}, {"model": "small", "ok": True, "tokens_in": 40, "tokens_out": 9}]

    def test_total(self):
        self.assertEqual(total(self.CALLS, {"big": (0.25, 1.0)}), {
            "big": {"calls": 2, "failed": 1, "tokens_in": 1000000, "tokens_out": 200000, "cost": 0.45},
            "small": {"calls": 2, "failed": 0, "tokens_in": 940, "tokens_out": 59, "cost": None}})

    def test_a_free_model_costs_nothing_and_that_is_known(self):
        self.assertEqual(total(self.CALLS, {"small": (0, 0)})["small"]["cost"], 0)

    def test_the_cost_is_rounded(self):
        self.assertEqual(total([{"model": "m", "ok": True, "tokens_in": 1, "tokens_out": 1}], {"m": (0.1, 0.45)})["m"]["cost"], 0.000001)

    def test_nothing(self):
        self.assertEqual(total([], {}), {})
        self.assertEqual(line({}), "no calls")

    def test_the_line(self):
        self.assertEqual(line(total(self.CALLS, {"big": (0.25, 1.0)})), "big 1.2M tokens, 2 calls (1 failed), $0.45; small 999 tokens, 2 calls, price unknown")

    def test_one_call_and_round_numbers(self):
        r = total([{"model": "m", "ok": True, "tokens_in": 1500, "tokens_out": 500}], {"m": (1, 1)})
        self.assertEqual(line(r), "m 2k tokens, 1 call, $0.00")

    def test_a_number_never_reads_a_thousand_k(self):
        r = total([{"model": "m", "ok": True, "tokens_in": 999960, "tokens_out": 0}], {"m": (0, 0)})
        self.assertEqual(line(r), "m 1M tokens, 1 call, $0.00")

    def test_the_order(self):
        cs = [{"model": m, "ok": True, "tokens_in": n, "tokens_out": 0} for m, n in (("b", 5), ("a", 5), ("c", 9))]
        self.assertEqual([x.split()[0] for x in line(total(cs, {})).split("; ")], ["c", "a", "b"])


if __name__ == "__main__":
    unittest.main()
