# Read a CSV leaderboard numbers file

INTENT: Add a CSV reader for public leaderboard numbers, using only the standard library csv module, so a numbers file published as comma-separated text can feed the same picking flow as the JSON form. Expose `parse(source)` for a path, file-like object or CSV text, accepting wide form (first column is the model, one column per task kind) and long form (model, task kind and score columns) and returning a `{model: {task_kind: score}}` mapping in the same shape leaderboard.parse returns. Quoted fields and a utf-8 BOM are handled, blank and non-numeric scores are skipped, and no network is used.

OPEN ROWS: Complements the landed JSON reader in superleader/leaderboard.py by sharing its output mapping, which the landed model_match.match consumes unchanged. It imports none of the other F-r2 briefs' modules and shares no files with them.

DONE WHEN:
- tests/test_leaderboard_csv.py loads wide-form and long-form CSV fixtures from tmp_path and checks the exact mapping each returns
- tests/test_leaderboard_csv.py checks a quoted model name containing a comma and a BOM header parse correctly, and blank or non-numeric scores are skipped without raising
- tests/test_leaderboard_csv.py checks the mapping feeds model_match.match and attaches the expected score to the matching model
- `python3 -m pytest -q tests/test_leaderboard_csv.py` passes

FILES:
- superleader/leaderboard_csv.py (new)
- tests/test_leaderboard_csv.py (new)

CHECK: python3 -m pytest -q tests/test_leaderboard_csv.py
