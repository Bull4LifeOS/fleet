"""The exact description of phone_agent/processes.py (task processes)."""
import unittest

from phone_agent.processes import read, family, count_children


PS = """  PID  PPID   RSS ARGS
    1     0  9000 /system/bin/init
  100     1 50000 com.termux
  200   100  4000 /data/data/com.termux/files/usr/bin/bash -l
  300   200 90000 node agent.js --task a b
  400   300  2000 sh -c python3 -m unittest
  401   300  1000 [defunct]
  500     1  3000 logd
"""


class Processes(unittest.TestCase):
    def setUp(self):
        self.p = read(PS)

    def test_reading(self):
        self.assertEqual(len(self.p), 7)
        self.assertEqual(self.p[3], {"pid": 300, "ppid": 200, "rss_kb": 90000, "args": "node agent.js --task a b"})

    def test_lines_that_are_no_process(self):
        self.assertEqual(read("ps: bad option\n\n  7 x 1 y\n"), [])
        self.assertEqual(read(" 7 1 0 \n"), [{"pid": 7, "ppid": 1, "rss_kb": 0, "args": ""}])

    def test_children_come_before_their_parents(self):
        f = family(self.p, 100)
        self.assertEqual(set(f), {100, 200, 300, 400, 401})
        for child, parent in ((400, 300), (401, 300), (300, 200), (200, 100)):
            self.assertLess(f.index(child), f.index(parent))

    def test_a_leaf_and_a_stranger(self):
        self.assertEqual(family(self.p, 400), [400])
        self.assertEqual(family(self.p, 999), [])

    def test_a_ring_ends(self):
        ring = [{"pid": 5, "ppid": 6, "rss_kb": 1, "args": ""}, {"pid": 6, "ppid": 5, "rss_kb": 1, "args": ""}, {"pid": 0, "ppid": 0, "rss_kb": 0, "args": ""}]
        self.assertEqual(sorted(family(ring, 5)), [5, 6])
        self.assertEqual(family(ring, 0), [0])

    def test_counting(self):
        self.assertEqual(count_children(self.p, 100), 4)
        self.assertEqual(count_children(self.p, 500), 0)
        self.assertEqual(count_children(self.p, 999), 0)


if __name__ == "__main__":
    unittest.main()
