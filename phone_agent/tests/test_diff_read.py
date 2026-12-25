"""The exact description of phone_agent/diff_read.py (task diff-read)."""
import unittest

from phone_agent.diff_read import read, outside


DIFF = """diff --git a/a.py b/a.py
index 111..222 100644
--- a/a.py
+++ b/a.py
@@ -1,3 +1,3 @@
 one
-two
+TWO
+three
--- not a header
diff --git a/new file.txt b/new file.txt
new file mode 100644
index 000..333
--- /dev/null
+++ b/new file.txt
@@ -0,0 +1,2 @@
+x
+++ y
diff --git a/old.py b/old.py
deleted file mode 100644
index 444..000
--- a/old.py
+++ /dev/null
@@ -1 +0,0 @@
-gone
diff --git a/was.py b/is.py
similarity index 100%
rename from was.py
rename to is.py
diff --git a/p.png b/p.png
index 555..666 100644
Binary files a/p.png and b/p.png differ
"""


class DiffRead(unittest.TestCase):
    def setUp(self):
        self.f = {x["path"]: x for x in read(DIFF)}

    def test_every_file_once_in_order(self):
        self.assertEqual([x["path"] for x in read(DIFF)], ["a.py", "new file.txt", "old.py", "is.py", "p.png"])

    def test_a_changed_file(self):
        self.assertEqual(self.f["a.py"], {"path": "a.py", "change": "changed", "old": None, "added": 2, "removed": 2, "binary": False})

    def test_content_that_looks_like_a_header(self):
        self.assertEqual((self.f["new file.txt"]["added"], self.f["new file.txt"]["removed"]), (2, 0))

    def test_new_gone_moved(self):
        self.assertEqual(self.f["new file.txt"]["change"], "new")
        self.assertEqual((self.f["old.py"]["change"], self.f["old.py"]["removed"]), ("gone", 1))
        self.assertEqual((self.f["is.py"]["change"], self.f["is.py"]["old"]), ("moved", "was.py"))

    def test_a_binary_file(self):
        self.assertEqual((self.f["p.png"]["binary"], self.f["p.png"]["added"]), (True, 0))

    def test_nothing(self):
        self.assertEqual(read(""), [])
        self.assertEqual(outside("", []), [])

    def test_outside(self):
        self.assertEqual(outside(DIFF, ["a.py", "is.py", "p.png", "new file.txt"]), ["old.py", "was.py"])
        self.assertEqual(outside(DIFF, ["a.py", "is.py", "p.png", "new file.txt", "old.py", "was.py"]), [])


if __name__ == "__main__":
    unittest.main()
