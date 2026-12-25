"""The exact description of phone_agent/duration.py (task duration)."""
import unittest

from phone_agent.duration import parse, show


class Duration(unittest.TestCase):
    def test_a_bare_number_is_seconds(self):
        self.assertEqual(parse("90"), 90)
        self.assertEqual(parse(" 0 "), 0)

    def test_units_with_and_without_spaces(self):
        self.assertEqual(parse("1h 20m"), 4800)
        self.assertEqual(parse("1h20m5s"), 4805)
        self.assertEqual(parse("2d"), 172800)
        self.assertEqual(parse("1D 1H"), 90000)

    def test_a_big_number_of_a_small_unit_is_fine(self):
        self.assertEqual(parse("90m"), 5400)

    def test_everything_else_is_an_error_that_names_the_text(self):
        for bad in ("", "h", "1x", "20m 1h", "1h 1h", "-5", "1.5h", "1h 20"):
            with self.assertRaises(ValueError, msg=bad) as e:
                parse(bad)
            self.assertIn(repr(bad), str(e.exception))

    def test_show_takes_the_two_biggest_units(self):
        self.assertEqual(show(4805), "1h 20m")
        self.assertEqual(show(90061), "1d 1h")
        self.assertEqual(show(59), "59s")
        self.assertEqual(show(3600), "1h")

    def test_a_unit_that_is_zero_is_left_out(self):
        self.assertEqual(show(86400 + 5), "1d 5s")
        self.assertEqual(show(0), "0s")


if __name__ == "__main__":
    unittest.main()
