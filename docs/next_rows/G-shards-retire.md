## INTENT
Retire superleader/shards.py (area shards that bound a coordinator's span and keep a silent shard moving) together with superleader/scale_sim.py, the only module that imports it (scale_sim.py:31 imports shards, stall, queue and files_disjoint). On main, shards is called only from scale_sim, and scale_sim itself is called by nothing outside its own test, so the pair serves only code that never runs. The live harness does the job its own way: study/worker.py runs study shards by its own run-log keys (study/worker.py:15,75,85) and burst/supervisor.py has no area-shard loop, and none of the measured seat-time gaps (only 47 percent of seat-hours left a commit, 41 percent went to doors that ended with no change, a good turn's first write came after a median 1560 s) names a shard span, so there is nothing to wire.

## OPEN ROWS
none touching these files: the research notes docs/research/sl-q14.md and docs/research/sl-q21.md mention superleader/shards as a mechanism for a future area-shard build (sl-q21.md:27 cites Shard), but those rows' only files are the notes themselves, disjoint from this delete, and RUNNER-HOUR-CUT does not touch them.

## DONE WHEN
- superleader/shards.py and superleader/scale_sim.py are deleted; scale_sim's imports of files_disjoint, queue, shards and stall go with it, and a grep over superleader/, burst/, study/ and .github/ finds no remaining import of either module.
- tests/test_sl_kit_k4_shards.py and tests/test_sl_kit_k7_scale_sim.py are deleted with them.
- `python -m pytest -q tests/` passes as the whole suite.

## FILES
- superleader/shards.py
- superleader/scale_sim.py
- tests/test_sl_kit_k4_shards.py
- tests/test_sl_kit_k7_scale_sim.py

## CHECK
python -m pytest -q tests/
