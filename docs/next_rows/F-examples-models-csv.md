INTENT: Add a runnable example that picks models from a CSV leaderboard numbers file, exercising leaderboard_csv end to end.

OPEN: examples/howto_models.py exists for the JSON leaderboard flow; superleader/leaderboard_csv.py exists; no example reads CSV leaderboard data yet.

DONE WHEN:
- examples/howto_models_csv.py runs with exit code 0
- tests/test_howto_models_csv.py passes

FILES: examples/howto_models_csv.py (new), tests/test_howto_models_csv.py (new)

CHECK: python3 -m pytest tests/test_howto_models_csv.py -q