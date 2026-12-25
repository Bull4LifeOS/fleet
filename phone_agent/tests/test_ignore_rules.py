"""The exact description of phone_agent/ignore_rules.py (task ignore-rules)."""
import unittest

from phone_agent.ignore_rules import ignored


class IgnoreRules(unittest.TestCase):
    def test_a_name_at_any_depth(self):
        self.assertTrue(ignored("a.log", ["*.log"]))
        self.assertTrue(ignored("x/y/a.log", ["*.log"]))
        self.assertFalse(ignored("a.logs", ["*.log"]))

    def test_empty_lines_and_remarks(self):
        self.assertFalse(ignored("a", ["", "# a", "   "]))

    def test_from_the_top(self):
        self.assertTrue(ignored("build", ["/build"]))
        self.assertFalse(ignored("x/build", ["/build"]))
        self.assertTrue(ignored("docs/a.txt", ["docs/*.txt"]))
        self.assertFalse(ignored("x/docs/a.txt", ["docs/*.txt"]))

    def test_a_star_does_not_go_over_a_slash(self):
        self.assertFalse(ignored("docs/x/a.txt", ["docs/*.txt"]))
        self.assertTrue(ignored("a1.txt", ["a?.txt"]))
        self.assertFalse(ignored("a/.txt", ["a?.txt"]))

    def test_a_folder_leaves_out_all_below_it(self):
        self.assertTrue(ignored("node_modules/x/y.js", ["node_modules"]))
        self.assertTrue(ignored("a/node_modules/x/y.js", ["node_modules/"]))

    def test_folders_only(self):
        self.assertFalse(ignored("build", ["build/"]))
        self.assertTrue(ignored("build/x", ["build/"]))

    def test_two_stars(self):
        for p in ("a/x", "a/b/x", "a/b/c/x"):
            self.assertTrue(ignored(p, ["a/**/x"]), p)
        self.assertTrue(ignored("q/r/x", ["**/x"]))
        self.assertFalse(ignored("ab/x", ["a/**/x"]))

    def test_taken_in_again(self):
        self.assertFalse(ignored("keep.log", ["*.log", "!keep.log"]))
        self.assertTrue(ignored("keep.log", ["!keep.log", "*.log"]))

    def test_nothing_comes_back_out_of_a_folder_left_out(self):
        self.assertTrue(ignored("logs/keep.log", ["logs/", "!logs/keep.log"]))
        self.assertFalse(ignored("logs/keep.log", ["logs/*", "!logs/keep.log"]))

    def test_other_signs_are_only_signs(self):
        self.assertFalse(ignored("axb", ["a.b"]))
        self.assertTrue(ignored("a+(b)", ["a+(b)"]))


if __name__ == "__main__":
    unittest.main()
