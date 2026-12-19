# G-shards-retire.md: retire the area-shard span cap nothing runs

## INTENT
superleader/shards.py bounds a coordinator wake to a configurable span of ranked rows per area and lets a builder self-dispatch the top unclaimed row after a timeout, copying NatureSwarm, Compose and Learning Self-Orchestration. Nothing needs it live: its only importer is superleader/scale_sim.py, which has no caller in burst/, study/ or .github/, and the live harness never shards coordinators (burst/supervisor.py works rows the board gives it one at a time, study/worker.py runs study shards on its own). The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing shard span, so this dead module and its test are retired.

## OPEN ROWS
none among filed rows for the files this row names. F-scale-sim is planned in the F line and may also touch superleader/scale_sim.py; if that row lands first the import is already gone and this row's scale_sim.py edit becomes a no-op.

## DONE WHEN
- superleader/shards.py and tests/test_sl_kit_k4_shards.py are deleted.
- superleader/scale_sim.py no longer imports shards: its guarded import resolves to None and `python -m pytest -q tests/test_sl_kit_k7_scale_sim.py` passes with no test file changed.
- No import of shards remains under superleader/: `git grep -n "shards" -- superleader` prints only the word in comments and docstrings.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/shards.py (deleted)
- tests/test_sl_kit_k4_shards.py (deleted)
- superleader/scale_sim.py (edited)

## CHECK
python -m pytest -q tests/