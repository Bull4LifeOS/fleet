"""The exact description of phone_agent/lease.py (task lease)."""
import unittest

from phone_agent.lease import take, give_back, holders


class Lease(unittest.TestCase):
    def test_a_free_task(self):
        self.assertEqual(take({}, "t", "a", 100, 60), (True, {"t": {"who": "a", "until": 160}}))

    def test_a_task_somebody_holds(self):
        book = {"t": {"who": "a", "until": 160}}
        self.assertEqual(take(book, "t", "b", 159, 60), (False, book))

    def test_a_lease_that_has_run_out(self):
        book = {"t": {"who": "a", "until": 160}}
        self.assertEqual(take(book, "t", "b", 160, 60), (True, {"t": {"who": "b", "until": 220}}))

    def test_the_holder_takes_it_again(self):
        book = {"t": {"who": "a", "until": 160}}
        self.assertEqual(take(book, "t", "a", 150, 60)[1]["t"]["until"], 210)
        self.assertEqual(take(book, "t", "a", 150, 5), (True, book))

    def test_giving_back(self):
        book = {"t": {"who": "a", "until": 160}, "u": {"who": "b", "until": 1}}
        self.assertEqual(give_back(book, "t", "a"), (True, {"u": {"who": "b", "until": 1}}))
        self.assertEqual(give_back(book, "t", "b"), (False, book))
        self.assertEqual(give_back(book, "x", "a"), (False, book))
        self.assertTrue(give_back(book, "u", "b")[0])

    def test_holders(self):
        book = {"t": {"who": "a", "until": 160}, "u": {"who": "b", "until": 100}}
        self.assertEqual(holders(book, 100), {"t": "a"})

    def test_a_lease_without_time_is_a_mistake(self):
        for s in (0, -1):
            with self.assertRaises(ValueError):
                take({}, "t", "a", 0, s)

    def test_the_book_handed_in_stays(self):
        book = {"t": {"who": "a", "until": 160}}
        take(book, "t", "a", 159, 60)
        take(book, "u", "b", 159, 60)
        give_back(book, "t", "a")
        self.assertEqual(book, {"t": {"who": "a", "until": 160}})


if __name__ == "__main__":
    unittest.main()
