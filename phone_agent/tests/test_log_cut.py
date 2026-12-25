"""The exact description of phone_agent/log_cut.py (task log-cut)."""
import unittest

from phone_agent.log_cut import cut


class LogCut(unittest.TestCase):
    LONG = "\n".join("line %03d" % i for i in range(200))

    def test_a_text_that_fits_stays_as_it_is(self):
        self.assertEqual(cut("a\nb\n", 100), "a\nb\n")
        self.assertEqual(cut("", 100), "")
        self.assertEqual(cut("x" * 100, 100), "x" * 100)

    def test_never_longer_than_allowed(self):
        for most in (60, 100, 333, 1000, 1798):
            self.assertLessEqual(len(cut(self.LONG, most)), most, most)

    def test_the_first_and_the_last_line_stay(self):
        out = cut(self.LONG, 400).split("\n")
        self.assertEqual((out[0], out[-1]), ("line 000", "line 199"))

    def test_the_missing_lines_are_counted_right(self):
        out = cut(self.LONG, 400).split("\n")
        kept = [x for x in out if x.startswith("line ")]
        note = [x for x in out if not x.startswith("line ")]
        self.assertEqual(note, ["[%d lines left out]" % (200 - len(kept))])

    def test_the_end_gets_about_three_quarters(self):
        out = cut(self.LONG, 1000).split("\n")
        at = next(i for i, x in enumerate(out) if x.startswith("["))
        self.assertTrue(0.65 < (len(out) - at - 1) / (len(out) - 1) < 0.85, (at, len(out)))

    def test_the_room_is_used(self):
        self.assertGreater(len(cut(self.LONG, 1000)), 900)

    def test_one_line_that_is_too_long_is_cut_in_its_middle(self):
        out = cut("a" * 500 + "b" * 500, 101)
        self.assertLessEqual(len(out), 101)
        self.assertTrue(out.startswith("aaaa") and out.endswith("bbbb") and " ... " in out)

    def test_too_little_room_is_a_mistake(self):
        with self.assertRaises(ValueError):
            cut(self.LONG, 59)


if __name__ == "__main__":
    unittest.main()
