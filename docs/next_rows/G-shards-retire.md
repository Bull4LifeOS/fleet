# G-shards-retire

## INTENT

Retire superleader/shards.py (area shards that bound a coordinator's span and kept a silent shard moving) together with superleader/scale_sim.py, the only module that imports it. On main, shards is called only from scale_sim, and scale_sim itself is called by nothing outside its own test, so the pair serves only code that never runs. The live harness does the job its own way: study/worker.py runs study shards by its own run-log keys, and burst/supervisor.py has an area-shard loop nowhere; none of the measured seat-time gaps (commit share, no-change doors, first write) names a shard span, so there is nothing to wire.

## OPEN ROWS

none touching these files: docs/research/sl-q14.md and docs/research/sl-q21.md cite superleader/shards.Shard as an existing mechanism for a future area-shard build, but those rows' only files are the notes themselves, disjoint from this delete, and RUNNER-HOUR-CUT does not touch them.

## DONE WHEN

- superleader/shards.py and superleader/scale_sim.py are deleted; scale_sim's imports of files_disjoint, queue, shards and stall go with it, and a grep over superleader/, burst/, study/ and .github/ finds no remaining import of either module.
- tests/test_sl_kit_k4_shards.py and tests/test_sl_kit_k7_scale_sim.py are deleted with them.
- `python -m pytest -q tests/` passes as the whole suite.

## FILES

- superleader/shards.py (deleted)
- superleader/scale_sim.py (deleted)
- tests/test_sl_kit_k4_shards.py (deleted)
- tests/test_sl_kit_k7_scale_sim.py (deleted)

## CHECK

`python -m pytest -q tests/`
