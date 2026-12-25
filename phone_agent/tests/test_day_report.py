"""The exact description of phone_agent/day_report.py (task day-report)."""
import unittest

from phone_agent.day_report import report


D = (100000, 186400)


def t(i, end, began, ended, **k):
    return dict({"id": i, "end": end, "began": began, "ended": ended}, **k)


class DayReport(unittest.TestCase):
    def test_nothing(self):
        self.assertEqual(report([], D), "Nothing happened.")
        self.assertEqual(report([t("a", "done", 1, 99999)], D), "Nothing happened.")

    def test_the_lines_and_their_order(self):
        got = report([t("wrap", "done", 100000, 100480), t("lease", None, 186100, None), t("keeper", "failed", 101000, 101720, why="the test hangs")], D)
        self.assertEqual(got, "1 done, 1 failed, 1 running\nfailed: keeper after 12 min - the test hangs\nrunning: lease for 5 min\ndone: wrap in 8 min")

    def test_the_edges_of_the_day(self):
        got = report([t("a", "done", 5, 100000), t("b", "done", 5, 186400), t("c", None, 186400, None), t("d", None, 186399, None)], D)
        self.assertEqual([x.split()[1] for x in got.split("\n")[1:]], ["d", "a"])

    def test_the_order_they_began_in(self):
        got = report([t("a", "done", 100300, 100400), t("b", "done", 100100, 100900)], D)
        self.assertEqual([x.split()[1] for x in got.split("\n")[1:]], ["b", "a"])

    def test_minutes(self):
        for s, text in ((0, "1 min"), (60, "1 min"), (61, "2 min"), (3540, "59 min"), (3541, "1 h"), (3900, "1 h 5 min"), (7200, "2 h")):
            self.assertEqual(report([t("a", "done", 100000, 100000 + s)], D).split("\n")[1], "done: a in " + text)

    def test_a_why_is_short(self):
        line = lambda why: report([t("a", "failed", 100000, 100060, why=why)], D).split("\n")[1]
        self.assertEqual(line("one\ntwo"), "failed: a after 1 min - one")
        self.assertEqual(line("x" * 60), "failed: a after 1 min - " + "x" * 60)
        self.assertEqual(line("x" * 61), "failed: a after 1 min - " + "x" * 59 + "\u2026")
        self.assertEqual(line(""), "failed: a after 1 min")
        self.assertEqual(line(None), "failed: a after 1 min")

    def test_many_tasks(self):
        many = [t("t%d" % i, "done", 100000 + i, 100100 + i) for i in range(11)] + [t("f", "failed", 100000, 100060)]
        lines = report(many, D).split("\n")
        self.assertEqual((len(lines), lines[0], lines[1], lines[-1]), (9, "11 done, 1 failed", "failed: f after 1 min", "and 5 more done"))
        self.assertEqual(len(report(many[:8], D).split("\n")), 9)

    def test_the_rest_names_each_kind(self):
        many = [t("f%d" % i, "failed", 100000 + i, 100060 + i) for i in range(9)] + [t("d", "done", 100000, 100060), t("r", None, 100000, None)]
        self.assertEqual(report(many, D).split("\n")[-1], "and 2 more failed, 1 more running, 1 more done")


if __name__ == "__main__":
    unittest.main()
