"""The exact description of phone_agent/command_check.py (task command-check)."""
import unittest

from phone_agent.command_check import check


OK = {"ls", "grep", "python3", "git", "echo"}


class CommandCheck(unittest.TestCase):
    def yes(self, c):
        self.assertEqual(check(c, OK), (True, ""), c)

    def no(self, c, word=""):
        ok, why = check(c, OK)
        self.assertFalse(ok, c)
        self.assertTrue(why and word in why, (c, why))

    def test_plain(self):
        self.yes("ls -la src")
        self.yes("python3 -m unittest 'a b'")

    def test_another_program(self):
        self.no("rm -rf x", "rm")
        self.no("/bin/ls", "/bin/ls")

    def test_every_part_counts(self):
        self.yes("ls && grep x y | python3 z ; git status || echo no")
        for c in ("ls && curl x", "ls | curl x", "ls;curl x", "ls || curl x", "ls&&curl x"):
            self.no(c, "curl")

    def test_settings_in_front(self):
        self.yes("LANG=C A_1='x y' ls")
        self.no("PATH=/tmp rm", "rm")

    def test_commands_inside_commands(self):
        for c in ("echo $(rm x)", "echo `rm x`", 'echo "$(rm x)"', 'echo "`rm`"'):
            self.no(c)

    def test_signs_in_quotes_are_text(self):
        self.yes("grep 'a > b | $(c) ; d' x")
        self.yes('grep "a > b | c & d" x')
        self.yes(r"grep a\|b\>c x")
        self.yes('echo "\\$(x)"')

    def test_redirections_and_background(self):
        for c in ("ls > x", "grep a <x", "ls 2>&1", "ls &", "ls & git status", "ls |& grep x"):
            self.no(c)

    def test_line_ends_groups_and_open_quotes(self):
        for c in ("ls\nrm x", "(ls)", "{ ls; }", "ls 'x", 'ls "x', "ls \\"):
            self.no(c)

    def test_nothing_to_run(self):
        for c in ("", "  ", "ls &&", "| ls", "ls ;; ls", "A=1", "ls ;"):
            self.no(c)

    def test_a_program_in_quotes(self):
        self.yes("'ls' x")
        self.no("'r'm x", "rm")
        self.no("$SHELL x", "$SHELL")


if __name__ == "__main__":
    unittest.main()
