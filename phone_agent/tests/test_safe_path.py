"""The exact description of phone_agent/safe_path.py (task safe-path)."""
import unittest

from phone_agent.safe_path import inside


class SafePath(unittest.TestCase):
    def test_relative(self):
        self.assertEqual(inside("/home/a", "src/x.py"), "src/x.py")
        self.assertEqual(inside("/home/a/", "./src//x.py"), "src/x.py")

    def test_absolute(self):
        self.assertEqual(inside("/home/a", "/home/a/src/x.py"), "src/x.py")

    def test_dots_that_stay_inside(self):
        self.assertEqual(inside("/home/a", "src/../b.txt"), "b.txt")
        self.assertEqual(inside("/home/a", "..data/f"), "..data/f")

    def test_what_leads_outside(self):
        for p in ("../b", "src/../../b", "/etc/passwd", "/home/ab/x", "/home/a/../b", "/"):
            with self.assertRaises(ValueError, msg=p) as e:
                inside("/home/a", p)
            self.assertIn(repr(p), str(e.exception))

    def test_the_folder_itself(self):
        for p in ("", ".", "src/..", "/home/a", "/home/a/"):
            with self.assertRaises(ValueError, msg=p):
                inside("/home/a", p)

    def test_what_is_never_right(self):
        for p in ("~/x", "~root/x", ".git/config", "sub/.GIT/hooks/x", "a\0b", "a\nb", "a\\b"):
            with self.assertRaises(ValueError, msg=repr(p)):
                inside("/home/a", p)

    def test_a_name_that_only_looks_like_git(self):
        self.assertEqual(inside("/home/a", ".gitignore"), ".gitignore")
        self.assertEqual(inside("/home/a", "a~b"), "a~b")

    def test_the_root_of_the_disk(self):
        self.assertEqual(inside("/", "/etc/x"), "etc/x")


if __name__ == "__main__":
    unittest.main()
