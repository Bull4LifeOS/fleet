# E-model-score-cluster-retire.md: retire the dead model-scoring pair nothing ranks with

## INTENT
Retire the dead pair that turns public numbers into a per-model score as one cluster (r7): superleader/model_score.py
(scores models by score per cost, free above paid) and superleader/models_dev.py (reads a models.dev api.json into
flat per-model records). Nothing in the live harness computes a score per cost: burst/supervisor.py takes each seat's
chain pre-ranked from burst/model_chain.json (load_chain at burst/supervisor.py:532, the seat walking it in run_row),
generated outside this repo from the free-model census by public rating, and no file in burst/, study/ or .github/
imports either module. Their only kit importers are the guarded try-blocks at superleader/model_filter.py:19-25 and
superleader/model_pick.py:6-12, which already end in the `_model_score = None` / `_model_score_mod = None` fallback
for an absent module, so swapping those try-blocks for the same fallback line keeps both files on exactly today's
missing-module behaviour while the dead imports go. None of the measured gaps (47 % of seat-hours left a commit,
41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing scorer.
This re-files the round-70 E-model-score-retire row (fed to the board 12-19 by feed 32535e18): its runner row
t_2612190658019c7868 deleted the pair but the lander reverted its out-of-scope examples/docs edits (lander round 3,
commit 02a11093, branch never merged), and the round-70 brief missed that examples/howto_models.py and
examples/howto_models_csv.py import the pair. The landed D-leaderboard-cluster-retire row has since deleted the
shared howto pin (docs/howto/models.md plus tests/test_howto_models.py, tests/test_howto_models_csv.py and
tests/test_howto_models_filter.py), so this row needs no examples/ file: examples/ is not a path the feeder admits
in FILES, and the two examples stay as orphan demos no test runs, the way E-notice-cluster-retire left
examples/howto_notify.py.

## OPEN ROWS
- D-leaderboard-cluster-retire (round 83, landed): it deleted docs/howto/models.md and the three test_howto_models*
  files this row would otherwise have to carry, and its DONE WHEN already treats superleader/model_score.py as the
  file this row deletes; disjoint from this row's FILES, and already on main.
- E-model-score-retire (round 70, fed 32535e18, runner row t_2612190658019c7868 voided after the lander reverted its
  out-of-scope edits): the voided row is not open, so the pair is unowned and this row re-files it under the r7 rule.
- tests/test_validate_next_rows.py is never edited by a retire (r7): the embedded manifest entry
  `- superleader/model_score.py` (line 551) is pinned absent through tests/retired_modules.txt, and the 97-entry
  count stays; models_dev.py is not a manifest entry at all.
- None: no other open row names superleader/model_score.py, superleader/models_dev.py or their test files.

## DONE WHEN
- superleader/model_score.py and superleader/models_dev.py are deleted, and `grep -rn --include=*.py "import model_score\|import models_dev" superleader/` prints nothing: model_filter.py and model_pick.py carry only their None-fallback lines.
- superleader/model_filter.py:19-25 and superleader/model_pick.py:6-12 each swap their guarded try/except import for the same `_model_score = None` / `_model_score_mod = None` line they already fall back to, with a one-line comment naming this row; `python3 -c "import superleader.model_filter, superleader.model_pick"` prints nothing.
- The pair's five test files are deleted: tests/test_model_score.py, tests/test_model_score_edge.py, tests/test_models_dev.py, tests/test_models_dev_edge.py, tests/test_models_dev_windows.py.
- tests/test_model_filter.py's `test_filter_accepts_models_dev_records` no longer imports models_dev: its records become an inline list of the flat record shape models_dev.read used to return (id, name, provider, cost dict, modalities, context_limit, free flag); `python3 -m pytest -q tests/test_model_filter.py` passes.
- tests/test_model_filter_edge.py's `test_injected_scoring_failures_fall_back_to_local_fields` drops its three `monkeypatch.setattr(model_filter._model_score, ...)` calls (the delegate is None now) and pins the same cost / free_only / min_score decisions on the local fallback; it passes.
- tests/test_model_pick_edge.py's `test_model_score_failure_falls_back` drops the `delegate is not None` assertion and the boom monkeypatches (`mp._model_score_mod` is None now) and keeps the fallback picks; it passes.
- tests/retired_modules.txt gains the two lines `superleader/model_score.py` and `superleader/models_dev.py`, one per line; `python3 -m pytest -q tests/test_validate_next_rows.py` passes with the file never edited.
- `grep -rn "howto_models" tests` prints nothing (the landed D row deleted the three files that ran the examples), and examples/howto_models.py and examples/howto_models_csv.py stay untouched as orphan demos.
- The retire branch's commit message carries the line `TEST-CHANGE-OK: retires model_score, models_dev` (three tests of surviving modules are edited, not deleted).
- `python3 -m pytest -q` passes whole.

## FILES
- superleader/model_score.py (deleted), superleader/models_dev.py (deleted)
- superleader/model_filter.py (guarded import swapped for the None fallback), superleader/model_pick.py (guarded import swapped for the None fallback)
- tests/test_model_score.py, tests/test_model_score_edge.py, tests/test_models_dev.py, tests/test_models_dev_edge.py, tests/test_models_dev_windows.py (deleted)
- tests/test_model_filter.py (inline record fixture replaces the models_dev import), tests/test_model_filter_edge.py (score-delegate monkeypatches dropped), tests/test_model_pick_edge.py (score-delegate assertions dropped)
- tests/retired_modules.txt (two lines added)

## CHECK
python -m pytest -q tests/
