"""The exact description of phone_agent/battery.py (task battery)."""
import unittest

from phone_agent.battery import read, line


DUMP = """Current Battery Service state:
  AC powered: %s
  USB powered: %s
  Wireless powered: false
  Max charging current: 500000
  status: %s
  health: 2
  present: true
  level: %s
  scale: %s
  voltage: 4200
  temperature: %s
  technology: Li-ion
"""


class Battery(unittest.TestCase):
    def test_dumpsys(self):
        self.assertEqual(read(DUMP % ("true", "false", 2, 57, 100, 384)), {"percent": 57, "temp_c": 38.4, "plugged": "ac", "charging": True})
        self.assertEqual(read(DUMP % ("false", "false", 3, 19, 100, 250)), {"percent": 19, "temp_c": 25.0, "plugged": None, "charging": False})

    def test_full_on_usb(self):
        r = read(DUMP % ("false", "true", 5, 100, 100, 300))
        self.assertEqual((r["plugged"], r["charging"]), ("usb", True))

    def test_another_scale(self):
        self.assertEqual(read(DUMP % ("true", "false", 2, 100, 200, 300))["percent"], 50)

    def test_termux(self):
        r = read('{"health": "GOOD", "percentage": 81, "plugged": "PLUGGED_USB", "status": "CHARGING", "temperature": 31.2999, "current": -5}')
        self.assertEqual(r, {"percent": 81, "temp_c": 31.3, "plugged": "usb", "charging": True})
        r = read('{"percentage": 40, "plugged": "UNPLUGGED", "status": "DISCHARGING", "temperature": 28.0}')
        self.assertEqual((r["plugged"], r["charging"]), (None, False))

    def test_what_makes_no_sense_is_none(self):
        r = read(DUMP % ("true", "false", 2, 57, 0, "unknown"))
        self.assertEqual((r["percent"], r["temp_c"]), (None, None))
        self.assertIsNone(read(DUMP % ("true", "false", 2, 300, 100, 300))["percent"])

    def test_an_empty_or_a_foreign_text(self):
        none = {"percent": None, "temp_c": None, "plugged": None, "charging": None}
        for t in ("", "Can't find service: battery", "{broken", "[1]"):
            self.assertEqual(read(t), none, t)

    def test_the_line(self):
        self.assertEqual(line({"percent": 57, "temp_c": 38.4, "plugged": "ac", "charging": True}), "57 %, 38.4 C, charging (ac)")
        self.assertEqual(line({"percent": 19, "temp_c": None, "plugged": None, "charging": False}), "19 %, heat unknown, on battery")
        self.assertEqual(line({"percent": None, "temp_c": 25.0, "plugged": "usb", "charging": False}), "battery unknown, 25.0 C, plugged in, not charging (usb)")


if __name__ == "__main__":
    unittest.main()
