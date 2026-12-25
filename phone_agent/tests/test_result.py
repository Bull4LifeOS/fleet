"""The exact description of phone_agent/result.py (task result)."""
import unittest

from phone_agent.result import counts, ending, verdict

UNIT = "test_a (x.T.test_a) ... ok\n\n----------------------------------------------------------------------\nRan 11 tests in 0.004s\n\nOK\n"
UNIT_RED = "Ran 11 tests in 0.1s\n\nFAILED (failures=2, errors=1, skipped=1)\n"
UNIT_SKIP = "Ran 11 tests in 0.1s\n\nOK (skipped=3)\n"


class Result(unittest.TestCase):
    def test_the_last_result_line_counts(self):
        self.assertEqual(ending("RESULT: blocked no net\nwork\nRESULT: done the keeper"), ("done", "the keeper"))
        self.assertEqual(ending("RESULT: done x\nRESULT: blocked the test hangs\nbye\n"), ("blocked", "the test hangs"))

    def test_letters_and_edges_do_not_matter(self):
        self.assertEqual(ending("  result: DONE  all of it \n"), ("done", "all of it"))
        self.assertEqual(ending("RESULT: done"), ("done", ""))

    def test_no_result_line_or_another_word_is_none(self):
        self.assertEqual(ending("I am done"), ("none", ""))
        self.assertEqual(ending("the RESULT: done"), ("none", ""))
        self.assertEqual(ending("RESULT: perhaps later")[0], "none")
        self.assertEqual(ending("RESULT: donefinally")[0], "none")
        self.assertEqual(ending(""), ("none", ""))

    def test_a_last_line_that_says_neither_takes_back_the_one_before(self):
        self.assertEqual(ending("RESULT: done x\nRESULT: perhaps later")[0], "none")

    def test_one_test_is_a_summary_too(self):
        self.assertEqual(counts("Ran 1 test in 0.1s\n\nOK\n"), {"ran": 1, "failed": 0, "skipped": 0})
        self.assertIs(verdict("RESULT: done", "Ran 1 test in 0.1s\n\nOK\n")["ok"], True)

    def test_only_the_runners_own_line_is_a_summary(self):
        self.assertIsNone(counts("Ran 3 tests in 0.1s\n\nthe TOKEN is gone\n"), "it never said how they ended")
        self.assertIsNone(counts("the kit says: Ran 3 tests in all, OK"))

    def test_errors_alone_and_a_success_nobody_expected_are_failures(self):
        self.assertEqual(counts("==== 1 error in 0.12s ===="), {"ran": 1, "failed": 1, "skipped": 0})
        self.assertEqual(counts("==== 2 errors in 0.12s ===="), {"ran": 2, "failed": 2, "skipped": 0})
        self.assertEqual(counts("Ran 4 tests in 0.1s\n\nFAILED (unexpected successes=1)\n"), {"ran": 4, "failed": 1, "skipped": 0})

    def test_unittest_counts(self):
        self.assertEqual(counts(UNIT), {"ran": 11, "failed": 0, "skipped": 0})
        self.assertEqual(counts(UNIT_RED), {"ran": 11, "failed": 3, "skipped": 1})
        self.assertEqual(counts(UNIT_SKIP), {"ran": 11, "failed": 0, "skipped": 3})

    def test_pytest_counts(self):
        self.assertEqual(counts("....\n==== 12 passed in 0.31s ====\n"), {"ran": 12, "failed": 0, "skipped": 0})
        self.assertEqual(counts("== 1 failed, 9 passed, 2 skipped, 1 error in 3.10s =="), {"ran": 11, "failed": 2, "skipped": 2})
        self.assertEqual(counts("4 passed, 1 warning in 0.02s"), {"ran": 4, "failed": 0, "skipped": 0})

    def test_the_last_summary_of_a_long_log_counts(self):
        self.assertEqual(counts(UNIT_RED + "again\n" + UNIT)["failed"], 0)
        self.assertEqual(counts(UNIT + "again\n" + UNIT_RED)["failed"], 3)

    def test_a_log_without_a_summary_is_none(self):
        self.assertIsNone(counts("Traceback (most recent call last):\nImportError: no\n"))
        self.assertIsNone(counts(""))
        self.assertIsNone(counts("I think 5 passed"))

    def test_done_with_a_green_log_is_ok(self):
        v = verdict("RESULT: done the keeper", UNIT)
        self.assertIs(v["ok"], True)
        self.assertIn("11", v["why"])

    def test_done_against_a_red_log_is_named_as_that(self):
        v = verdict("RESULT: done", UNIT_RED)
        self.assertIs(v["ok"], False)
        self.assertIn("said done", v["why"])
        self.assertIn("3", v["why"])

    def test_skipped_nothing_run_and_no_summary_are_not_ok(self):
        for log in (UNIT_SKIP, "Ran 0 tests in 0.000s\n\nOK\n", "no summary"):
            v = verdict("RESULT: done", log)
            self.assertIs(v["ok"], False, log)
            self.assertTrue(v["why"])

    def test_blocked_or_silent_is_not_ok_even_when_the_log_is_green(self):
        v = verdict("RESULT: blocked no compiler", UNIT)
        self.assertIs(v["ok"], False)
        self.assertIn("no compiler", v["why"])
        self.assertIs(verdict("", UNIT)["ok"], False)


if __name__ == "__main__":
    unittest.main()
