"""The exact description of phone_agent/versions.py (task versions)."""
import unittest

from phone_agent.versions import newer, best


class Versions(unittest.TestCase):
    def test_numbers_compare_as_numbers(self):
        self.assertTrue(newer("1.10.0", "1.9.9"))
        self.assertFalse(newer("1.9.9", "1.10.0"))

    def test_the_same_is_not_newer(self):
        self.assertFalse(newer("1.2", "v1.2.0"))
        self.assertFalse(newer("v1.2.0", "1.2"))

    def test_a_trial_is_older_than_its_version(self):
        self.assertTrue(newer("2.0.0", "2.0.0-rc.1"))
        self.assertTrue(newer("2.0.0-rc.1", "1.9"))

    def test_trials_among_themselves(self):
        order = ["1.0-1", "1.0-2", "1.0-10", "1.0-alpha", "1.0-alpha.1", "1.0-beta.2", "1.0-beta.11", "1.0-rc", "1.0"]
        for a, b in zip(order, order[1:]):
            self.assertTrue(newer(b, a), (b, a))
            self.assertFalse(newer(a, b), (a, b))

    def test_what_is_no_version(self):
        for bad in ("", "latest", "1..2", "1.x", "1.0-", None):
            with self.assertRaises(ValueError, msg=repr(bad)):
                newer(bad, "1.0")

    def test_best(self):
        self.assertEqual(best(["v1.2", "1.10", "2.0-beta", "latest"]), "1.10")
        self.assertEqual(best(["v1.2", "1.10", "2.0-beta", "latest"], trials=True), "2.0-beta")
        self.assertIsNone(best(["2.0-beta", "x"]))
        self.assertIsNone(best([]))


if __name__ == "__main__":
    unittest.main()
