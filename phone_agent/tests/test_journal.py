"""The exact description of phone_agent/journal.py (task journal)."""
import unittest

from phone_agent.journal import line, read, repair


class Journal(unittest.TestCase):
    def test_a_line(self):
        self.assertEqual(line({"b": 1, "a": "gr\u00fcn"}), '{"a":"gr\u00fcn","b":1}\n')

    def test_a_text_with_line_ends_stays_one_line(self):
        self.assertEqual(line({"a": "x\ny"}).count("\n"), 1)

    def test_what_cannot_be_written(self):
        for bad in ([1], "x", None, {"a": float("nan")}, {"a": [float("inf")]}):
            with self.assertRaises(ValueError, msg=repr(bad)):
                line(bad)

    def test_what_was_written_can_be_read(self):
        rs = [{"n": i, "t": "a\u2028b\n"} for i in range(5)]
        self.assertEqual(read("".join(line(r) for r in rs)), (rs, 0))

    def test_a_piece_cut_off_at_the_end(self):
        self.assertEqual(read('{"a":1}\n{"a":2'), ([{"a": 1}], 0))
        self.assertEqual(read('{"a":1}\n{"a":2}'), ([{"a": 1}], 0))

    def test_damage_in_the_middle_is_counted(self):
        self.assertEqual(read('{"a":1}\n{"a":\n[1]\n\n7\n{"a":2}\n'), ([{"a": 1}, {"a": 2}], 3))

    def test_nothing(self):
        self.assertEqual(read(""), ([], 0))
        self.assertEqual(repair(""), "")

    def test_repair(self):
        self.assertEqual(repair('{"b":1, "a":2}\nx\n\n{"c":3}\n{"d"'), '{"b":1, "a":2}\n{"c":3}\n')


if __name__ == "__main__":
    unittest.main()
