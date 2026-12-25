"""The exact description of phone_agent/edit_apply.py (task edit-apply)."""
import unittest

from phone_agent.edit_apply import apply


class EditApply(unittest.TestCase):
    def test_one_and_several(self):
        self.assertEqual(apply("a b c", [("b", "x")]), "a x c")
        self.assertEqual(apply("a b c", [("b", "x"), ("a x", "y")]), "y c")
        self.assertEqual(apply("a", []), "a")

    def test_signs_are_only_text(self):
        self.assertEqual(apply("f(x) = \\1", [("f(x)", "\\g<0>$1")]), "\\g<0>$1 = \\1")

    def test_not_there(self):
        with self.assertRaises(ValueError) as e:
            apply("a b", [("a", "x"), ("zz", "y")])
        self.assertIn("edit 2", str(e.exception))
        self.assertIn("0 times", str(e.exception))

    def test_there_more_than_once(self):
        with self.assertRaises(ValueError) as e:
            apply("a a a", [("a", "x")])
        self.assertIn("edit 1", str(e.exception))
        self.assertIn("3 times", str(e.exception))

    def test_an_empty_or_a_useless_edit(self):
        for e in (("", "x"), ("a", "a")):
            with self.assertRaises(ValueError):
                apply("a", [e])

    def test_spaces_at_the_ends_of_lines(self):
        text = "def f():  \n    return 1\t\n\nend\n"
        self.assertEqual(apply(text, [("def f():\n    return 1\n", "def f():\n    return 2\n")]), "def f():\n    return 2\n\nend\n")
        self.assertEqual(apply(text, [("def f():\n    return 1", "x")]), "x\n\nend\n")
        self.assertEqual(apply("a\nb", [("a \nb ", "c")]), "c")

    def test_only_whole_lines_are_compared_that_way(self):
        with self.assertRaises(ValueError):
            apply("xdef f(): \n  1\n", [("def f():\n  1\n", "y")])

    def test_spaces_in_front_always_count(self):
        with self.assertRaises(ValueError):
            apply("  a \nb\n", [("a\nb\n", "y")])

    def test_twice_without_the_spaces(self):
        with self.assertRaises(ValueError) as e:
            apply("a \nb\na\t\nb\n", [("a\nb\n", "y")])
        self.assertIn("2 times", str(e.exception))


if __name__ == "__main__":
    unittest.main()
