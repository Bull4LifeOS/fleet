"""The exact description of phone_agent/table.py (task table)."""
import unittest

from phone_agent.table import show


class Table(unittest.TestCase):
    def test_left_and_right(self):
        self.assertEqual(show(["name", "n"], [["a", 5], ["bcd", 120]], 40), "name    n\na       5\nbcd   120")

    def test_none(self):
        self.assertEqual(show(["a", "b"], [[None, 1], ["x", None]], 40), "a  b\n-  1\nx  -")

    def test_a_column_of_nothing_is_text(self):
        self.assertEqual(show(["ab", "c"], [[None, "d"]], 40), "ab  c\n-   d")

    def test_no_spaces_at_the_end(self):
        for ln in show(["a", "long header"], [["x", "y"], ["z", ""]], 40).split("\n"):
            self.assertEqual(ln, ln.rstrip())

    def test_the_widest_column_gives_way(self):
        out = show(["id", "title"], [["t1", "a rather long title"], ["t2", "short"]], 14)
        self.assertEqual(out, "id  title\nt1  a rather \u2026\nt2  short")

    def test_two_wide_columns_share(self):
        out = show(["a", "b"], [["x" * 20, "y" * 20]], 12)
        self.assertEqual(out, "a      b\nxxxx\u2026  yyyy\u2026")

    def test_too_narrow(self):
        with self.assertRaises(ValueError):
            show(["aaaa", "bbbb"], [["x", "y"]], 7)

    def test_a_number_is_never_cut(self):
        with self.assertRaises(ValueError):
            show(["n"], [[123456]], 5)

    def test_only_headers(self):
        self.assertEqual(show(["a", "b"], [], 10), "a  b")


if __name__ == "__main__":
    unittest.main()
