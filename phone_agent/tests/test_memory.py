"""The exact description of phone_agent/memory.py (task memory)."""
import unittest

from phone_agent.memory import read, room


INFO = """MemTotal:        7840012 kB
MemFree:          212340 kB
MemAvailable:    2097152 kB
Buffers:            1234 kB
SwapTotal:       4194300 kB
SwapFree:        1048576 kB
"""


class Memory(unittest.TestCase):
    def test_reading(self):
        self.assertEqual(read(INFO), {"total_mb": 7656, "available_mb": 2048, "swap_free_mb": 1024})

    def test_free_memory_is_not_available_memory(self):
        self.assertIsNone(read("MemTotal: 1024 kB\nMemFree: 512 kB\n")["available_mb"])

    def test_a_foreign_text(self):
        self.assertEqual(read("no such file"), {"total_mb": None, "available_mb": None, "swap_free_mb": None})
        self.assertIsNone(read("MemTotal: many kB\n")["total_mb"])

    def test_room(self):
        r = read(INFO)
        self.assertEqual(room(r, 500, 1000), 2)
        self.assertEqual(room(r, 1048, 1000), 1)
        self.assertEqual(room(r, 1049, 1000), 0)

    def test_less_than_what_has_to_stay_is_no_room(self):
        self.assertEqual(room(read(INFO), 100, 5000), 0)

    def test_unknown_memory_is_no_room(self):
        self.assertEqual(room(read(""), 1, 0), 0)

    def test_an_agent_that_needs_nothing_is_a_mistake(self):
        for need in (0, -5):
            with self.assertRaises(ValueError):
                room(read(INFO), need, 0)


if __name__ == "__main__":
    unittest.main()
