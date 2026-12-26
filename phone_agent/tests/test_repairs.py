"""What the thirty tools' own tests did not ask: every case here was wrong in an accepted answer of a run, found by a second reader."""
import time
import unittest

from phone_agent import (backoff, battery, command_check, day_report, diff_read, duration, edit_apply, ignore_rules, journal, mask, memory, safe_path, settings_file,
                         task_form)


class Repairs(unittest.TestCase):
    def test_a_shell_quote_with_a_dollar_in_front_hides_no_command(self):
        # in $'..' a backslash works, so the quote ends later than in '..', and what looks like text is a command
        for sly in ("echo $'\\'' ; rm -rf x #'", 'echo $"a"', "$'\\x6c\\x73'"):
            ok, why = command_check.check(sly, ["echo"])
            self.assertFalse(ok, sly)
            self.assertIn("$", why)
        self.assertEqual(command_check.check("echo '$' \"$HOME\" a$", ["echo"]), (True, ""))

    def test_git_writes_a_name_with_other_letters_in_quotes(self):
        name = '\\303\\244 \\"b\\"\\t.txt'
        got = diff_read.read('diff --git "a/%s" "b/%s"\n--- "a/%s"\n+++ "b/%s"\n@@ -1 +1 @@\n-a\n+b\n' % ((name,) * 4))
        self.assertEqual([(f["path"], f["change"], f["added"], f["removed"]) for f in got], [('\u00e4 "b"\t.txt', "changed", 1, 1)])
        self.assertEqual(diff_read.outside('diff --git a/x "b/\\303\\244"\nsimilarity index 100%\nrename from x\nrename to "\\303\\244"\n', []), ["x", "\u00e4"])
        self.assertEqual(diff_read.read('diff --git "a/\\303\\244" b/x\nold mode 100644\nnew mode 100755\n')[0]["path"], "x")
        self.assertEqual(diff_read.read('diff --git "a/\\303\\244" "b/\\303\\244"\nnew file mode 100644\nBinary files /dev/null and "b/\\303\\244" differ\n')[0]["path"], "\u00e4")

    def test_a_sign_that_is_no_line_end_for_git_ends_no_line(self):
        got = diff_read.read("diff --git a/x b/x\n--- a/x\n+++ b/x\n@@ -1,2 +1,2 @@\n a\x0cdiff --git a/no b/no\n-b\u2028+++ b/no\n+c\n")
        self.assertEqual([(f["path"], f["added"], f["removed"]) for f in got], [("x", 1, 1)])

    def test_a_diary_line_with_a_number_json_does_not_know_is_damaged(self):
        for word in ("NaN", "Infinity", "-Infinity"):
            bad = '{"a": %s}\n' % word
            self.assertEqual(journal.read(bad + '{"b":1}\n'), ([{"b": 1}], 1))
            self.assertEqual(journal.repair(bad + '{"b":1}\n'), '{"b":1}\n')

    def test_a_diary_line_however_deep_raises_nothing(self):
        deep = "[" * 200000 + "\n{}\n"
        self.assertEqual((journal.read(deep), journal.repair(deep)), (([{}], 1), "{}\n"))

    def test_a_secret_hides_behind_other_names_too(self):
        self.assertEqual(mask.mask("apikey=abcdef123 APIKey: hunter2"), "apikey=[hidden] APIKey: [hidden]")
        self.assertEqual(mask.mask("Authorization: Basic dXNlcjpwdw== end"), "Authorization: Basic [hidden] end")
        self.assertEqual(mask.mask("monkey=banana tokens: 12"), "monkey=banana tokens: 12")

    def test_two_known_values_that_overlap_leave_no_rest(self):
        self.assertEqual(mask.mask("x abcdefghijklmnop y", ("abcdefghij", "ghijklmnop")), "x [hidden] y")
        self.assertEqual(mask.mask("abababab-", ("ababab",)), "[hidden]-")

    def test_a_remark_right_after_the_sign_is_no_value(self):
        self.assertEqual(settings_file.read("X= #a\nY=#b\nZ=  c #d"), ({"X": "", "Y": "#b", "Z": "c"}, []))

    def test_only_plain_digits_make_a_number(self):
        for no in ("\u0665m", "\u00b2"):
            with self.assertRaises(ValueError):
                duration.parse(no)
        self.assertIsNone(backoff.retry_after("1_0", 0))
        self.assertIsNone(backoff.retry_after("\u0665", 0))
        with self.assertRaises(task_form.TaskError):
            task_form.read("TASK a\nGOAL g\nFILES f.py\nTEST t\nMINUTES \u0665")

    def test_a_rule_with_many_stars_is_no_slower_than_another(self):
        t0 = time.time()
        self.assertFalse(ignore_rules.ignored("a" * 60 + "b", ["*a" * 12 + "*c"]))
        self.assertTrue(ignore_rules.ignored("x/" * 40 + "a" * 60 + "c", ["/" + "**/" * 6 + "*a" * 12 + "*c"]))
        self.assertLess(time.time() - t0, 5)

    def test_stars_still_mean_what_they_meant(self):
        for path, rule, out in (("a/b/c.py", "a/**/c.py", True), ("a/c.py", "a/**/c.py", True), ("ab/c.py", "a**/c.py", True), ("a/b/c.py", "a**/c.py", False), ("a/b", "a/*", True), ("a.b", "a?b", True),
                                ("a/b/c", "/a/*/c", True), ("a/b/d/c", "/a/*/c", False), ("x[1].py", "x[1].py", True)):
            self.assertIs(ignore_rules.ignored(path, [rule]), out, (path, rule))

    def test_a_path_through_git_is_refused_and_one_that_comes_back_in_is_not(self):
        for no in ("/project/.git/../file", ".git/../file", "a/.GIT/../../file", "../other/file", "..", "../project"):
            with self.assertRaises(ValueError, msg=no):
                safe_path.inside("/project", no)
        self.assertEqual(safe_path.inside("/a/b", "../b/x"), "x")
        self.assertEqual(safe_path.inside("/a", "/a/../../a/b"), "b")
        self.assertEqual(safe_path.inside("/x/.git/work/", "/x/.git/work/f"), "f")

    def test_a_number_of_four_hundred_digits_is_no_reading(self):
        nothing = {"percent": None, "temp_c": None, "plugged": None, "charging": None}
        for name in ("percentage", "temperature"):
            self.assertEqual(battery.read('{"%s": 1%s}' % (name, "0" * 400)), nothing)

    def test_a_line_of_meminfo_without_a_value_says_nothing(self):
        self.assertEqual(memory.read("MemTotal: \nMemAvailable:\t\nSwapFree: 2048 kB\n"), {"total_mb": None, "available_mb": None, "swap_free_mb": 2})

    def test_a_why_with_the_line_ends_of_windows(self):
        task = {"id": "t1", "end": "failed", "began": 0, "ended": 60, "why": "alpha\r\nbeta"}
        self.assertEqual(day_report.report([task], (0, 100)), "1 failed\nfailed: t1 after 1 min - alpha")

    def test_an_old_text_that_overlaps_itself_stands_there_twice(self):
        with self.assertRaisesRegex(ValueError, "2 times"):
            edit_apply.apply("aaa", [("aa", "b")])


if __name__ == "__main__":
    unittest.main()
