"""The exact description of phone_agent/mask.py (task mask)."""
import unittest

from phone_agent.mask import mask


class Mask(unittest.TestCase):
    def test_known_values_go_everywhere(self):
        self.assertEqual(mask("a hunter2x b hunter2x", ["hunter2x"]), "a [hidden] b [hidden]")

    def test_a_short_known_value_would_hide_half_the_text(self):
        self.assertEqual(mask("on and on", ["on", ""]), "on and on")

    def test_the_longer_known_value_goes_first(self):
        self.assertEqual(mask("abcdef123456", ["abcdef", "abcdef123456"]), "[hidden]")

    def test_values_after_a_name(self):
        self.assertEqual(mask("GROQ_API_KEY=abc123 next"), "GROQ_API_KEY=[hidden] next")
        self.assertEqual(mask("password: p4ss, user: bob"), "password: [hidden], user: bob")
        self.assertEqual(mask('{"access_token": "abc def", "n": 1}'), '{"access_token": "[hidden]", "n": 1}')
        self.assertEqual(mask("Secret = 'x y'"), "Secret = '[hidden]'")

    def test_bearer(self):
        self.assertEqual(mask("Authorization: Bearer abc.def-1\nHost: x"), "Authorization: Bearer [hidden]\nHost: x")
        self.assertEqual(mask("curl -H 'authorization: bearer zz9'"), "curl -H 'authorization: bearer [hidden]'")

    def test_words_that_look_like_keys(self):
        for k in ("sk-abcdefghijkl", "ghp_ABCDEFGHIJ1234", "github_pat_11AAAAAAAAAA", "AIzaSyA1234567890", "xoxb-1234567890"):
            self.assertEqual(mask("use " + k + " now"), "use [hidden] now")

    def test_ordinary_words_stay(self):
        for t in ("the key is under the mat", "tokens: 512 in, 20 out", "monkey=1", "sk-short", "ask-me-anything-you-like", "keyboard: qwerty"):
            self.assertEqual(mask(t), t)

    def test_twice_is_the_same_as_once(self):
        once = mask("TOKEN=abc Bearer q1w2e3 sk-abcdefghijkl")
        self.assertEqual(mask(once), once)


if __name__ == "__main__":
    unittest.main()
