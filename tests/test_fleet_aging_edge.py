"""Edge cases for superleader.fleet_aging: None/empty/malformed rows, missing
and wrong-typed timestamps, unicode, and hostile collaborators.

Tests whose docstring says "Bug found" pin behaviour that was wrong or could
raise before a fix in superleader/fleet_aging.py; the rest pin behaviour that
already held, so a future refactor cannot silently lose it.
"""

import math
import time

from superleader import fleet_aging, status

NOW = 1000.0
MIN = 60.0
HOUR = 3600.0


def _ids(entries):
    return [e["id"] for e in entries]


def test_bytes_status_counts_as_finished():
    """Bug found: a bytes status (b"landed") was aged as open work because
    _is_finished only accepted str, while status decodes bytes. Finished work
    must be left out whichever text type the board stored."""
    rows = [{"id": "b", "status": b"landed", "updated_at": NOW - 30 * MIN}]
    assert fleet_aging.ages(rows, NOW) == []
