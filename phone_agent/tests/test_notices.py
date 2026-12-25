"""The exact description of phone_agent/notices.py (task notices)."""
import unittest

from phone_agent.notices import pick


def e(kind, task, at, text="x"):
    return {"kind": kind, "task": task, "at": at, "text": text}


T = 1_000_000


class Notices(unittest.TestCase):
    def kinds(self, *a):
        return [(m["kind"], m["task"]) for m in pick(*a)]

    def test_the_most_urgent_first(self):
        self.assertEqual(self.kinds([e("done", "a", T), e("stopped", "b", T - 50), e("question", "c", T)], [], T), [("stopped", "b"), ("question", "c"), ("done", "a")])

    def test_the_newest_first_within_a_kind(self):
        self.assertEqual(self.kinds([e("failed", "a", T - 9), e("failed", "b", T - 1)], [], T), [("failed", "b"), ("failed", "a")])

    def test_another_kind_is_no_message(self):
        self.assertEqual(pick([e("started", "a", T)], [], T), [])
        self.assertEqual(pick([], [], T), [])

    def test_the_same_kind_and_task_become_one(self):
        self.assertEqual(pick([e("failed", "a", T - 5, "new"), e("failed", "a", T - 60, "old")], [], T), [{"kind": "failed", "task": "a", "text": "new", "count": 2}])

    def test_what_was_told_within_the_hour_is_left_out(self):
        self.assertEqual(self.kinds([e("failed", "a", T)], [{"kind": "failed", "task": "a", "at": T - 3599}], T), [])
        self.assertEqual(self.kinds([e("failed", "a", T)], [{"kind": "failed", "task": "a", "at": T - 3600}], T), [("failed", "a")])
        self.assertEqual(self.kinds([e("failed", "a", T)], [{"kind": "done", "task": "a", "at": T}, {"kind": "failed", "task": "b", "at": T}], T), [("failed", "a")])

    def test_a_question_is_always_told(self):
        self.assertEqual(self.kinds([e("question", "a", T)], [{"kind": "question", "task": "a", "at": T - 1}], T), [("question", "a")])

    def test_yesterdays_events_are_left_out(self):
        self.assertEqual(self.kinds([e("done", "a", T - 86401), e("done", "b", T - 86400)], [], T), [("done", "b")])
        self.assertEqual(pick([e("done", "a", T - 86401), e("done", "a", T)], [], T)[0]["count"], 1)

    def test_three_are_three(self):
        self.assertEqual(self.kinds([e("done", x, T) for x in "abc"], [], T)[2][0], "done")

    def test_more_than_three(self):
        out = pick([e("done", x, T - i) for i, x in enumerate("abcdef")] + [e("done", "f", T - 7), e("stopped", "z", T - 99)], [], T)
        self.assertEqual([(m["kind"], m["task"]) for m in out], [("stopped", "z"), ("done", "a"), ("more", "")])
        self.assertEqual((out[2]["text"], out[2]["count"]), ("5 more", 5))


if __name__ == "__main__":
    unittest.main()
