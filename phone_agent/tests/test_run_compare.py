"""The exact description of phone_agent/run_compare.py (task run-compare)."""
import unittest

from phone_agent.run_compare import compare, worse, line


class RunCompare(unittest.TestCase):
    B = {"a": "pass", "b": "fail", "c": "pass", "d": "fail", "e": "skip", "f": "skip", "g": "pass", "h": "pass"}
    A = {"a": "fail", "b": "pass", "c": "skip", "e": "fail", "f": "pass", "g": "pass", "n": "fail", "o": "pass"}

    def test_compare(self):
        self.assertEqual(compare(self.B, self.A), {"broken": ["a"], "fixed": ["b", "f"], "silenced": ["c", "d", "h"], "new_red": ["e", "n"]})

    def test_the_same_run(self):
        c = compare(self.B, self.B)
        self.assertEqual(c, {"broken": [], "fixed": [], "silenced": [], "new_red": []})
        self.assertFalse(worse(c))
        self.assertEqual(line(c), "no change")

    def test_worse(self):
        self.assertTrue(worse(compare({"a": "pass"}, {"a": "fail"})))
        self.assertTrue(worse(compare({"a": "pass"}, {})))
        self.assertTrue(worse(compare({}, {"a": "fail"})))
        self.assertFalse(worse(compare({"a": "fail"}, {"a": "pass"})))

    def test_a_new_green_or_skipped_test_is_no_change(self):
        self.assertEqual(line(compare({}, {"a": "pass", "b": "skip"})), "no change")

    def test_a_red_test_that_stays_red(self):
        self.assertFalse(worse(compare({"a": "fail"}, {"a": "fail"})))

    def test_the_line(self):
        self.assertEqual(line(compare(self.B, self.A)), "1 broken: a; 2 fixed: b, f; 3 silenced: c, d, h; 2 new and red: e, n")

    def test_many_names(self):
        b = {x: "fail" for x in "edcba"}
        self.assertEqual(line(compare(b, dict.fromkeys(b, "pass"))), "5 fixed: a, b, c and 2 more")


if __name__ == "__main__":
    unittest.main()
