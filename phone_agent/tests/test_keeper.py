"""The exact description of phone_agent/keeper.py (task keeper)."""
import copy
import unittest

from phone_agent.keeper import decide

MIN = 60
T = 1_000_000


def reading(**kw):
    return dict({"battery_pct": 80, "temp_c": 30.0, "alive": True, "last_output_at": T}, **kw)


class Keeper(unittest.TestCase):
    def act(self, state=None, now=T, **kw):
        action, why, new = decide({} if state is None else state, reading(**kw), now)
        self.assertIn(action, ("run", "rest", "start", "restart", "wait"))
        self.assertTrue(isinstance(why, str) and why.strip(), "why is never empty")
        self.assertIsInstance(new, dict)
        return action, why, new

    def test_a_healthy_agent_runs(self):
        self.assertEqual(self.act()[0], "run")

    def test_it_rests_at_40_degrees_and_not_at_39_9(self):
        self.assertEqual(self.act(temp_c=40.0)[0], "rest")
        self.assertEqual(self.act(temp_c=39.9)[0], "run")

    def test_it_rests_under_20_percent_and_not_at_20(self):
        self.assertEqual(self.act(battery_pct=19)[0], "rest")
        self.assertEqual(self.act(battery_pct=20)[0], "run")

    def test_an_unreadable_sensor_is_a_rest(self):
        action, why, _ = self.act(temp_c=None)
        self.assertEqual(action, "rest")
        self.assertIn("sensor", why.lower())

    def test_the_reason_names_heat_or_battery_with_its_number(self):
        self.assertIn("41", self.act(temp_c=41.0)[1])
        self.assertIn("12", self.act(battery_pct=12)[1])

    def test_once_it_rests_it_comes_back_one_step_later(self):
        hot = self.act(temp_c=40.0)[2]
        self.assertEqual(self.act(hot, temp_c=39.0)[0], "rest")
        self.assertEqual(self.act(hot, temp_c=38.9)[0], "run")
        low = self.act(battery_pct=19)[2]
        self.assertEqual(self.act(low, battery_pct=20)[0], "rest")
        self.assertEqual(self.act(low, battery_pct=21)[0], "run")

    def test_after_the_rest_the_old_edge_counts_again(self):
        hot = self.act(temp_c=40.0)[2]
        back = self.act(hot, temp_c=38.0)[2]
        self.assertEqual(self.act(back, temp_c=39.5)[0], "run")

    def test_a_missing_process_is_started_but_never_during_a_rest(self):
        self.assertEqual(self.act(alive=False)[0], "start")
        self.assertEqual(self.act(alive=False, temp_c=42.0)[0], "rest")

    def test_twenty_quiet_minutes_are_fine_and_a_second_more_is_a_restart(self):
        self.assertEqual(self.act(last_output_at=T - 20 * MIN)[0], "run")
        self.assertEqual(self.act(last_output_at=T - 20 * MIN - 1)[0], "restart")

    def test_the_fourth_start_within_ten_minutes_waits(self):
        state = {}
        for i in range(3):
            action, _, state = self.act(state, now=T + i * MIN, alive=False)
            self.assertEqual(action, "start")
        action, why, state = self.act(state, now=T + 3 * MIN, alive=False)
        self.assertEqual(action, "wait")
        self.assertEqual(self.act(state, now=T + 10 * MIN, alive=False)[0], "wait", "the first start is exactly ten minutes old")
        self.assertEqual(self.act(state, now=T + 10 * MIN + 1, alive=False)[0], "start")
        self.assertEqual(self.act(state, now=T + 4 * MIN, last_output_at=T - 60 * MIN)[0], "wait", "a restart counts like a start")

    def test_a_battery_that_cannot_be_read_is_a_rest_too(self):
        action, why, new = self.act(battery_pct=None)
        self.assertEqual(action, "rest")
        self.assertIn("battery", why.lower())
        self.assertEqual(self.act(new, battery_pct=20)[0], "rest")

    def test_the_state_does_not_grow_with_the_days(self):
        state, longest = {}, 0
        for i in range(3000):
            _, _, state = self.act(state, now=T + i * 4 * MIN, last_output_at=T - 60 * MIN)
            longest = max(longest, len(repr(state)))
        self.assertLess(longest, 300)

    def test_the_state_it_was_given_stays_as_it_was(self):
        state = self.act(alive=False)[2]
        before = copy.deepcopy(state)
        self.act(state, now=T + MIN, alive=False)
        self.act(state, now=T + MIN, temp_c=45.0)
        self.assertEqual(state, before)


if __name__ == "__main__":
    unittest.main()
