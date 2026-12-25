"""The exact description of phone_agent/prompt_fit.py (task prompt-fit)."""
import unittest

from phone_agent.prompt_fit import size, fit


def m(role, n, tag=""):
    return {"role": role, "text": tag + "x" * (4 * n - len(tag))}


class PromptFit(unittest.TestCase):
    def test_size(self):
        self.assertEqual([size("x" * n) for n in (0, 1, 4, 5, 400)], [0, 1, 1, 2, 100])

    def test_what_fits_stays(self):
        ms = [m("system", 10), m("user", 10), m("assistant", 10), m("user", 10)]
        self.assertEqual(fit(ms, 40), (ms, 0))

    def test_the_oldest_go_first(self):
        ms = [m("system", 10), m("user", 10, "1"), m("user", 10, "2"), m("user", 10, "3")]
        self.assertEqual(fit(ms, 39), ([ms[0], ms[2], ms[3]], 1))

    def test_no_holes(self):
        ms = [m("user", 1, "1"), m("user", 50, "2"), m("user", 5, "3"), m("user", 5, "4")]
        self.assertEqual(fit(ms, 20), (ms[2:], 2))

    def test_it_does_not_begin_with_an_answer(self):
        ms = [m("system", 5), m("user", 10), m("assistant", 5), m("assistant", 5), m("user", 5)]
        self.assertEqual(fit(ms, 20), ([ms[0], ms[4]], 3))

    def test_the_last_message_stays_though_it_is_an_answer(self):
        ms = [m("user", 10), m("assistant", 5)]
        self.assertEqual(fit(ms, 5), ([ms[1]], 1))

    def test_without_a_system_message(self):
        ms = [m("user", 5), m("system", 5), m("user", 5)]
        self.assertEqual(fit(ms, 10), (ms[1:], 1))

    def test_what_must_stay_is_too_big(self):
        with self.assertRaises(ValueError):
            fit([m("system", 10), m("user", 10)], 19)

    def test_one_and_none(self):
        self.assertEqual(fit([], 5), ([], 0))
        only = [m("system", 5)]
        self.assertEqual(fit(only, 5), (only, 0))


if __name__ == "__main__":
    unittest.main()
