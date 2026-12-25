"""The exact description of phone_agent/task_form.py (task task-form)."""
import unittest

from phone_agent.task_form import Task, TaskError, read, write

GOOD = """TASK keeper-rules
GOAL Decide once a minute what the agent does.
It rests before the phone gets hot.
FILES phone_agent/keeper.py, phone_agent/words.py
TEST python3 -m unittest phone_agent.tests.test_keeper
MINUTES 40
"""


class Form(unittest.TestCase):
    def wrong(self, text):
        with self.assertRaises(TaskError) as e:
            read(text)
        self.assertTrue(e.exception.problems)
        return " | ".join(e.exception.problems)

    def test_a_whole_task(self):
        t = read(GOOD)
        self.assertEqual(t.id, "keeper-rules")
        self.assertEqual(t.goal, "Decide once a minute what the agent does.\nIt rests before the phone gets hot.")
        self.assertEqual(t.files, ("phone_agent/keeper.py", "phone_agent/words.py"))
        self.assertEqual(t.test, "python3 -m unittest phone_agent.tests.test_keeper")
        self.assertEqual(t.minutes, 40)

    def test_minutes_may_be_left_out(self):
        self.assertEqual(read(GOOD.replace("MINUTES 40\n", "")).minutes, 60)
        self.assertEqual(Task("a-task", "g", ("a.py",), "t").minutes, 60)

    def test_the_order_of_the_fields_is_free_and_edges_are_trimmed(self):
        t = read("\n  TEST  run it \nFILES  a.py ,b.py\nGOAL  do it  \n\nTASK  one-task\n\n")
        self.assertEqual(t, Task("one-task", "do it", ("a.py", "b.py"), "run it"))

    def test_there_and_back(self):
        t = read(GOOD)
        self.assertEqual(read(write(t)), t)
        self.assertEqual(read(write(Task("x1", "g", ("a.py",), "t"))), Task("x1", "g", ("a.py",), "t"))

    def test_a_line_of_the_goal_may_begin_with_a_small_word_like_a_field(self):
        t = read(GOOD.replace("It rests before", "Files are few. It rests before"))
        self.assertIn("Files are few.", t.goal)

    def test_every_missing_field_is_named_at_once(self):
        said = self.wrong("MINUTES 10\n")
        for f in ("TASK", "GOAL", "FILES", "TEST"):
            self.assertIn(f, said)

    def test_a_field_twice_names_its_line(self):
        self.assertIn("line 7", self.wrong(GOOD + "TASK other\n"))

    def test_text_before_the_first_field_names_its_line(self):
        self.assertIn("line 1", self.wrong("please do this\n" + GOOD))

    def test_wrong_values_name_their_line(self):
        self.assertIn("line 6", self.wrong(GOOD.replace("MINUTES 40", "MINUTES soon")))
        self.assertIn("line 6", self.wrong(GOOD.replace("MINUTES 40", "MINUTES 0")))
        self.assertIn("line 1", self.wrong(GOOD.replace("keeper-rules", "Keeper Rules")))

    def test_a_path_may_not_leave_the_repository(self):
        for p in ("/etc/passwd", "../x.py", "a/../../x.py", "a//b.py", ""):
            self.assertIn("line 4", self.wrong(GOOD.replace("phone_agent/words.py", p)), p)


if __name__ == "__main__":
    unittest.main()
