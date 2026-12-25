"""The exact description of phone_agent/quiet_hours.py (task quiet-hours)."""
import unittest

from phone_agent.quiet_hours import parse, quiet, until_loud


class QuietHours(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse("22:30-7:00"), (1350, 420))
        self.assertEqual(parse(" 07:05 - 23:59 "), (425, 1439))

    def test_what_is_no_span(self):
        for bad in ("", "22:30", "24:00-7:00", "22:60-7:00", "22-7", "22:30-7:00-8:00", "-1:00-7:00"):
            with self.assertRaises(ValueError, msg=bad) as e:
                parse(bad)
            self.assertIn(repr(bad), str(e.exception))

    def test_a_span_inside_one_day(self):
        s = (60, 120)
        self.assertEqual([quiet(s, m) for m in (59, 60, 119, 120)], [False, True, True, False])

    def test_a_span_over_midnight(self):
        s = (1350, 420)
        self.assertEqual([quiet(s, m) for m in (1349, 1350, 1439, 0, 419, 420, 720)], [False, True, True, True, True, False, False])

    def test_an_empty_span_is_never_quiet(self):
        self.assertFalse(quiet((60, 60), 60))
        self.assertEqual(until_loud((60, 60), 60), 0)

    def test_until_loud(self):
        s = (1350, 420)
        self.assertEqual([until_loud(s, m) for m in (1350, 0, 419, 420)], [510, 420, 1, 0])
        self.assertEqual(until_loud((60, 120), 60), 60)


if __name__ == "__main__":
    unittest.main()
