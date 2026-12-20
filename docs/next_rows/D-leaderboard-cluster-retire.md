# INTENT
This row retires the `leaderboard.py`, `leaderboard_csv.py`, `lesson_packet.py`, `memory_pages.py`, `model_filter.py`, `model_match.py`, `model_pick.py`, and `model_pipeline.py` modules. These are unused kit modules.

# OPEN ROWS
none

# DONE WHEN
1. Deleted the listed modules and their associated tests.
2. Removed all imports from `superleader/`.
3. Updated `tests/retired_modules.txt`.
4. All tests in `tests/` pass.

# FILES
- superleader/leaderboard.py
- superleader/leaderboard_csv.py
- superleader/lesson_packet.py
- superleader/memory_pages.py
- superleader/model_filter.py
- superleader/model_match.py
- superleader/model_pick.py
- superleader/model_pipeline.py
- tests/test_leaderboard.py
- tests/test_leaderboard_csv.py
- tests/test_lesson_packet.py
- tests/test_memory_pages.py
- tests/test_model_filter.py
- tests/test_model_match.py
- tests/test_model_pick.py
- tests/test_model_pipeline.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
