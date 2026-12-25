"""The exact description of phone_agent/settings_merge.py (task settings-merge)."""
import unittest

from phone_agent.settings_merge import merge, changed


class SettingsMerge(unittest.TestCase):
    OWN = {"a": 1, "b": {"c": 2, "d": [1, 2]}, "e": {"f": {"g": 1}}}

    def test_merge(self):
        self.assertEqual(merge(self.OWN, {"a": 5, "b": {"d": [3]}, "e": {"f": {"h": 2}}, "n": 0}),
                         {"a": 5, "b": {"c": 2, "d": [3]}, "e": {"f": {"g": 1, "h": 2}}, "n": 0})

    def test_none_takes_out(self):
        self.assertEqual(merge(self.OWN, {"a": None, "b": {"c": None}, "x": None}), {"b": {"d": [1, 2]}, "e": {"f": {"g": 1}}})

    def test_a_dict_over_a_value_and_back(self):
        self.assertEqual(merge({"a": 1}, {"a": {"b": 1, "c": None, "d": {"e": None}}}), {"a": {"b": 1, "d": {}}})
        self.assertEqual(merge({"a": {"b": 1}}, {"a": 0}), {"a": 0})

    def test_nothing_is_changed_or_shared(self):
        own, over = {"a": {"b": [1]}, "k": {"z": [0]}}, {"c": {"d": [2]}, "l": [[1]]}
        out = merge(own, over)
        out["a"]["b"].append(9)
        out["k"]["z"].append(9)
        out["c"]["d"].append(9)
        out["l"][0].append(9)
        self.assertEqual((own, over), ({"a": {"b": [1]}, "k": {"z": [0]}}, {"c": {"d": [2]}, "l": [[1]]}))

    def test_changed(self):
        self.assertEqual(changed(self.OWN, {"a": 5, "b": {"c": 2, "d": [3]}, "e": {"f": {"h": 2}}}), ["a", "b.d", "e.f.h"])

    def test_the_same_value_is_no_change(self):
        self.assertEqual(changed(self.OWN, {"a": 1, "b": {"c": 2}, "x": None}), [])
        self.assertEqual(changed(self.OWN, {}), [])

    def test_a_dict_that_comes_or_goes_is_one_place(self):
        self.assertEqual(changed(self.OWN, {"b": None, "n": {"o": {"p": 1}}, "a": {"q": 1}}), ["a", "b", "n"])

    def test_true_is_not_one(self):
        self.assertEqual(changed({"a": 1}, {"a": True}), ["a"])

    def test_a_name_with_a_point(self):
        self.assertEqual(changed({"a": {"b.c": 1}}, {"a": {"b.c": 2}}), ['a."b.c"'])


if __name__ == "__main__":
    unittest.main()
