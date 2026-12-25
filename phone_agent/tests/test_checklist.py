"""The exact description of phone_agent/checklist.py (task checklist)."""
import unittest

from phone_agent.checklist import read, progress, next_open


PLAN = """# Plan
- [x] read the code
- [ ] build
  - [x] the door
  - [ ] the loop
    * [X] first try
    * [ ] second try
\t- [x] the check
text between
3. [ ] ship it
- not an item
-[ ] nor this
- [y] nor that
"""


class Checklist(unittest.TestCase):
    def setUp(self):
        self.i = read(PLAN)

    def test_reading(self):
        self.assertEqual([(x["text"], x["done"], x["depth"]) for x in self.i], [
            ("read the code", True, 0), ("build", False, 0), ("the door", True, 1), ("the loop", False, 1), ("first try", True, 2),
            ("second try", False, 2), ("the check", True, 1), ("ship it", False, 0)])

    def test_only_the_lowest_items_count(self):
        self.assertEqual(progress(self.i), (4, 6))

    def test_a_ticked_heading_does_not_count_for_its_items(self):
        self.assertEqual(progress(read("- [x] a\n  - [ ] b\n")), (0, 1))

    def test_next_open_is_no_heading(self):
        self.assertEqual(next_open(self.i), "second try")

    def test_all_done(self):
        i = read("- [ ] a\n  - [x] b\n")
        self.assertIsNone(next_open(i))
        self.assertEqual(progress(i), (1, 1))

    def test_nothing(self):
        self.assertEqual(read("no plan"), [])
        self.assertEqual(progress([]), (0, 0))
        self.assertIsNone(next_open([]))


if __name__ == "__main__":
    unittest.main()
