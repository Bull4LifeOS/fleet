# Read a public leaderboard numbers file

INTENT: Parse a public leaderboard numbers file into a mapping from model name or id to numeric scores per task kind, so model quality can be joined to cost without inventing our own task set. Supports JSON object and list shapes. No leaderboard module exists yet.

OPEN ROWS: Needs F-models-dev.md for model records; if that row has not landed, skip its import with pytest.importorskip and parse the leaderboard alone.

DONE WHEN:
- tests/test_leaderboard.py loads a small fixture and checks scores per task kind.
- `python3 -m pytest -q tests/test_leaderboard.py` passes.
- Missing or non-numeric scores are skipped, not crashed.

FILES:
- superleader/leaderboard.py (new)
- tests/test_leaderboard.py (new)

CHECK: `python3 -m pytest -q tests/test_leaderboard.py`