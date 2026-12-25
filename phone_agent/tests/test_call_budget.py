"""The exact description of phone_agent/call_budget.py (task call-budget)."""
import unittest

from phone_agent.call_budget import wait, trim


class CallBudget(unittest.TestCase):
    def test_a_free_way(self):
        self.assertEqual(wait([], 100, [(1, 60)]), 0)
        self.assertEqual(wait([1, 2, 3], 100, []), 0)

    def test_a_full_minute(self):
        self.assertEqual(wait([50, 70, 90], 100, [(3, 60)]), 10)
        self.assertEqual(wait([50, 70, 90], 110, [(3, 60)]), 0)

    def test_the_order_of_the_moments_does_not_matter(self):
        self.assertEqual(wait([90, 50, 70], 100, [(3, 60)]), 10)

    def test_more_calls_than_the_limit(self):
        self.assertEqual(wait([50, 60, 70, 90], 100, [(3, 60)]), 20)
        self.assertEqual(wait([50, 60, 70, 90], 100, [(1, 60)]), 50)

    def test_the_longest_wait_counts(self):
        self.assertEqual(wait([50, 90], 100, [(1, 20), (2, 100)]), 50)

    def test_a_limit_of_nothing(self):
        self.assertIsNone(wait([], 100, [(5, 60), (0, 60)]))

    def test_trim(self):
        self.assertEqual(trim([95, 10, 40, 41], 100, [(3, 60), (1, 10)]), [41, 95])
        self.assertEqual(trim([1, 2], 100, []), [])

    def test_after_the_wait_the_call_is_allowed(self):
        times, limits = [3, 9, 14, 27, 31, 44], [(2, 30), (4, 50)]
        w = wait(times, 45, limits)
        self.assertGreater(w, 0)
        self.assertEqual(wait(times, 45 + w, limits), 0)
        self.assertGreater(wait(times, 45 + w - 1, limits), 0)


if __name__ == "__main__":
    unittest.main()
