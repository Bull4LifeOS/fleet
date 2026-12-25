"""The exact description of phone_agent/wrap.py (task wrap)."""
import unittest

from phone_agent.wrap import wrap


class Wrap(unittest.TestCase):
    def test_a_short_text_stays(self):
        self.assertEqual(wrap("one two\n\nthree", 20), "one two\n\nthree")
        self.assertEqual(wrap("", 20), "")

    def test_breaking_at_spaces(self):
        self.assertEqual(wrap("aaa bbb ccc ddd", 8), "aaa bbb\nccc ddd")

    def test_exactly_the_width(self):
        self.assertEqual(wrap("aaaa bbb cc", 8), "aaaa bbb\ncc")

    def test_several_spaces(self):
        self.assertEqual(wrap("  a   b ", 20), "a b")

    def test_a_point_goes_on_below_its_text(self):
        self.assertEqual(wrap("- aaa bbb ccc", 9), "- aaa bbb\n  ccc")

    def test_a_long_word(self):
        self.assertEqual(wrap("ab abcdefghijklmnopqr st", 8), "ab\nabcdefgh\nijklmnop\nqr st")

    def test_a_long_word_in_a_point(self):
        self.assertEqual(wrap("- abcdefghijkl mn", 8), "- abcdef\n  ghijkl\n  mn")

    def test_no_line_is_longer(self):
        text = "- " + " ".join("x" * (i % 13 + 1) for i in range(60)) + "\nplain " + "y" * 50
        for width in (8, 9, 17, 40):
            self.assertLessEqual(max(len(x) for x in wrap(text, width).split("\n")), width)

    def test_no_letter_gets_lost(self):
        text = "a bb ccc dddddddddddddddd e fffffffffff"
        self.assertEqual(wrap(text, 8).replace("\n", "").replace(" ", ""), text.replace(" ", ""))

    def test_too_narrow(self):
        with self.assertRaises(ValueError):
            wrap("a", 7)


if __name__ == "__main__":
    unittest.main()
