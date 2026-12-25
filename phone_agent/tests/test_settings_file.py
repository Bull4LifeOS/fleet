"""The exact description of phone_agent/settings_file.py (task settings-file)."""
import unittest

from phone_agent.settings_file import read, write


class SettingsFile(unittest.TestCase):
    def test_plain_lines(self):
        self.assertEqual(read("A=1\n b_2 = two words \n\n# no\nexport C=x\nD=\n"), ({"A": "1", "b_2": "two words", "C": "x", "D": ""}, []))

    def test_remarks(self):
        self.assertEqual(read("A=1 # one\nB=a#b\nC='x' # y\n")[0], {"A": "1", "B": "a#b", "C": "x"})

    def test_quotes(self):
        self.assertEqual(read("A='a\\n # b'")[0], {"A": "a\\n # b"})
        self.assertEqual(read('A="a\\n\\t\\"b\\" \\\\ \\x # c"')[0], {"A": 'a\n\t"b" \\ \\x # c'})

    def test_an_equals_sign_in_a_value(self):
        self.assertEqual(read("A=b=c")[0], {"A": "b=c"})

    def test_the_last_one_counts(self):
        self.assertEqual(read("A=1\nA=2"), ({"A": "2"}, []))

    def test_problems_name_the_line_and_never_the_value(self):
        got, bad = read("A=1\nsecret1\n2B=secret2\nC='secret3\nD=\"secret4\" secret5\nE=5")
        self.assertEqual(got, {"A": "1", "E": "5"})
        self.assertEqual([b.split(":")[0] for b in bad], ["line 2", "line 3", "line 4", "line 5"])
        self.assertNotIn("secret", " ".join(bad))

    def test_write(self):
        self.assertEqual(write({"B": "x", "A": "1"}), "A=1\nB=x\n")
        self.assertEqual(write({}), "")

    def test_there_and_back(self):
        s = {"A": "", "B": " a ", "C": "it's \"so\"", "D": "a\nb\tc", "E": "a # b", "F": "\\n", "G": "#x", "H": "'q'", "I": "\\", "J": "a\\\"b\n"}
        self.assertEqual(read(write(s)), (s, []))

    def test_a_wrong_name(self):
        for n in ("", "1A", "a b", "a-b", "A\nB"):
            with self.assertRaises(ValueError, msg=repr(n)):
                write({n: "x"})


if __name__ == "__main__":
    unittest.main()
