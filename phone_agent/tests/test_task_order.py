"""The exact description of phone_agent/task_order.py (task task-order)."""
import unittest

from phone_agent.task_order import order, ready


def t(i, needs=(), rank=0):
    return {"id": i, "needs": list(needs), "rank": rank}


class TaskOrder(unittest.TestCase):
    def test_without_needs_the_rank_decides(self):
        self.assertEqual(order([t("a", rank=2), t("b", rank=1), t("c", rank=1)]), ["b", "c", "a"])

    def test_needs_come_first(self):
        self.assertEqual(order([t("a", ["b"], 0), t("b", ["c"], 9), t("c", [], 9)]), ["c", "b", "a"])

    def test_a_task_that_becomes_free_competes_at_once(self):
        self.assertEqual(order([t("a", [], 1), t("b", [], 5), t("c", ["a"], 2)]), ["a", "c", "b"])

    def test_missing_fields(self):
        self.assertEqual(order([{"id": "x"}, {"id": "y", "rank": -1}]), ["y", "x"])
        self.assertEqual(order([]), [])

    def test_an_unknown_need(self):
        with self.assertRaises(ValueError) as e:
            order([t("a", ["ghost"])])
        self.assertIn("ghost", str(e.exception))

    def test_the_same_id_twice(self):
        with self.assertRaises(ValueError) as e:
            order([t("twin"), t("twin")])
        self.assertIn("twin", str(e.exception))

    def test_a_ring_is_named_without_the_innocent(self):
        with self.assertRaises(ValueError) as e:
            order([t("free"), t("ring1", ["ring2"]), t("ring2", ["ring1"]), t("behind", ["ring1"])])
        said = str(e.exception)
        self.assertTrue("ring1" in said and "ring2" in said)
        self.assertNotIn("free", said)
        self.assertNotIn("behind", said)

    def test_ready(self):
        ts = [t("a", [], 3), t("b", ["a"], 1), t("c", [], 2), t("d", ["b", "c"])]
        self.assertEqual(ready(ts, [], []), ["c", "a"])
        self.assertEqual(ready(ts, ["a"], ["c"]), ["b"])
        self.assertEqual(ready(ts, ["a", "b", "c"], []), ["d"])


if __name__ == "__main__":
    unittest.main()
