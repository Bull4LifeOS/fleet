"""The exact description of phone_agent/backoff.py (task backoff)."""
import unittest

from phone_agent.backoff import retry_after, wait


class Backoff(unittest.TestCase):
    def test_seconds(self):
        self.assertEqual(retry_after("30", 0), 30)
        self.assertEqual(retry_after(" 0 ", 0), 0)

    def test_a_date(self):
        self.assertEqual(retry_after("Fri, 25 Dec 2026 12:00:30 GMT", 1798200000), 30)
        self.assertEqual(retry_after("Fri, 25 Dec 2026 11:00:00 GMT", 1798200000), 0)

    def test_nothing_readable_is_none(self):
        for v in (None, "", "soon", "-3", "1.5", "Fri, 99 Dec 2026"):
            self.assertIsNone(retry_after(v, 0), v)

    def test_the_wait_doubles_up_to_fifteen_minutes(self):
        self.assertEqual([wait(n, None, 0) for n in (1, 2, 3, 8, 9, 5000)], [5, 10, 20, 640, 900, 900])

    def test_no_failure_is_no_wait(self):
        self.assertEqual(wait(0, None, 0.9), 0)

    def test_the_servers_wish_wins_when_it_is_longer(self):
        self.assertEqual(wait(1, 60, 0), 60)
        self.assertEqual(wait(5, 10, 0), 80)
        self.assertEqual(wait(1, 90000, 0), 3600)

    def test_the_share_adds_up_to_a_quarter(self):
        self.assertEqual(wait(3, None, 1), 25)
        self.assertEqual(wait(1, 100, 0.5), 112.5)


if __name__ == "__main__":
    unittest.main()
