# G-shards-retire.md: retire the area-shard span cap nothing runs

## INTENT
superleader/shards.py bounds a coordinator wake to a configurable span of ranked rows per area and lets a builder self-dispatch the top unclaimed row in that area after a timeout (span cap, atomic self-dispatch) — the mechanism copied into docs/research/sl-q14.md. Its only importer is superleader/scale_sim.py, which imports it unguarded at scale_sim.py:31 and which has no caller in burst/, study/ or .github/; the open row F-scale-sim (t_2612191827324c7080) deletes superleader/scale_sim.py. The live harness never runs area shards: burst/supervisor.py works one row per seat at a time and study/worker.py runs study shards on its own run-log keys. The measured gaps (47 percent of seat-hours left a commit, 41 percent went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing shard span, so this dead leaf and its test are retired.

## OPEN ROWS
F-scale-sim (open, t_2612191827324c7080) names superleader/scale_sim.py and deletes it; this row touches no path scale_sim.py owns (FILES names no scale_sim.py path) and lands only after that row deletes scale_sim.py. scale_sim.py imports shards unguarded (scale_sim.py:31), so the row cannot land before it. RUNNER-HOUR-CUT is open on burst/supervisor.py and forbids naming run_row or run_agent; this row touches no file in burst/supervisor.py.

## DONE WHEN
- F-scale-sim has retired superleader/scale_sim.py (it no longer exists and no file imports shards); if it has not, stop and report blocked — deleting shards.py before then turns the suite red via scale_sim.py:31's unguarded import.
- superleader/shards.py and tests/test_sl_kit_k4_shards.py are deleted.
- No import of shards remains under superleader/ outside comments and docstrings: `git grep -n "shards" -- superleader` prints only the word in comments and docstrings.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/shards.py (deleted)
- tests/test_sl_kit_k4_shards.py (deleted)

## CHECK
python -m pytest -q tests/
