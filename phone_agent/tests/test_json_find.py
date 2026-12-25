"""The exact description of phone_agent/json_find.py (task json-find)."""
import unittest

from phone_agent.json_find import find, find_all


class JsonFind(unittest.TestCase):
    def test_among_words(self):
        self.assertEqual(find('Sure! {"a": 1} is it.'), {"a": 1})

    def test_in_a_fenced_block(self):
        f = chr(96) * 3
        self.assertEqual(find("Here:\n" + f + 'json\n{"a": {"b": [1, 2]}}\n' + f + "\nDone."), {"a": {"b": [1, 2]}})

    def test_only_the_outermost(self):
        self.assertEqual(find_all('{"a": {"b": 1}} {"c": 2}'), [{"a": {"b": 1}}, {"c": 2}])

    def test_braces_that_are_no_json(self):
        self.assertEqual(find_all('use {x} or {"a": 1,} but {"b": 2}'), [{"b": 2}])
        self.assertEqual(find('{{"a": 1}}'), {"a": 1})
        self.assertEqual(find('f() { return {"a": 1}; }'), {"a": 1})

    def test_braces_inside_texts(self):
        self.assertEqual(find_all('{"a": "} {"} x'), [{"a": "} {"}])

    def test_inside_a_list(self):
        self.assertEqual(find_all('[{"a": 1}, {"b": 2}, 3]'), [{"a": 1}, {"b": 2}])

    def test_the_names_it_needs(self):
        text = '{"thought": 1} {"tool": "x"} {"tool": "y", "args": {}}'
        self.assertEqual(find(text, ["tool", "args"]), {"tool": "y", "args": {}})
        self.assertEqual(find(text, ["tool"]), {"tool": "x"})
        self.assertIsNone(find(text, ["none"]))

    def test_nothing(self):
        for t in ("", "no", "[1, 2]", "{", '{"a": '):
            self.assertIsNone(find(t), t)
            self.assertEqual(find_all(t), [], t)

    def test_brackets_that_go_very_deep(self):
        self.assertEqual(find('{"a": ' + "[" * 200000 + ' {"b": 1}'), {"b": 1})


if __name__ == "__main__":
    unittest.main()
