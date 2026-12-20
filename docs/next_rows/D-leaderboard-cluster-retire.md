INTENT: Retire dead modules in line D (leaderboard.py, leaderboard_csv.py, lesson_packet.py, memory_pages.py, model_match.py, model_pipeline.py) which have no callers in burst/, study/, .github/, or superleader/ and are already replaced or unused, closing dead code gaps as required by the SL-PLAN objective.

OPEN: none

DONE WHEN:
- The dead modules leaderboard.py, leaderboard_csv.py, lesson_packet.py, memory_pages.py, model_match.py, and model_pipeline.py are deleted from superleader/ along with their test files.
- All imports of these modules inside superleader/ are removed.
- `python3 -m pytest -q` passes for the whole suite.

FILES:
- superleader/leaderboard.py
- superleader/leaderboard_csv.py
- superleader/lesson_packet.py
- superleader/memory_pages.py
- superleader/model_match.py
- superleader/model_pipeline.py
- tests/retired_modules.txt

CHECK:
python3 -m pytest -q
