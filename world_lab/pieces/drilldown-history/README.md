# Drilldown history: back/forward over the drill-down stack (W-world-g47)

The stack of regions the user has drilled into (world -> region -> sub-view),
with back/forward navigation over the landed drilldown piece's transitions.
It builds on drilldown(g10)'s shapes/states and never edits its folder.

History is plain serialisable data: each entry is a region id plus a camera
snapshot exactly as the drilldown piece carries it (drilldown.state() at
entry time). Browser semantics:
- push() on drill-in: appended at the current position; the forward cache
  (everything ahead of the current position) is dropped first, so a fresh
  drill-in from mid-stack clears forward;
- back() moves one step toward the root; at the root it is a no-op that
  returns the current state — never throws, never underflows;
- forward() moves one step toward the tip; at the tip it is a no-op that
  returns the current state;
- cycles (A->B->A) are kept as visited, never silently deduped;
- stack depth is capped at the stated maximum (DEFAULT_MAX_DEPTH = 50,
  overridable per instance): when a push exceeds it the oldest entries are
  dropped from the bottom, the drop count is recorded, and the current
  position is preserved (shifted down with the stack).

No DOM, no three.js, no render loop, no I/O: a seat stores and restores it
with JSON.parse/JSON.stringify.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

- **ASKS:** Build world_lab/pieces/drilldown-history/ (history.mjs,
  bench.mjs, README.md) + world_lab/test/drilldown-history.test.mjs: a
  serialisable visit-history stack over drill-down transitions; push on
  drill-in, back/forward with browser semantics (forward cleared on a fresh
  drill-in from mid-stack; cycles A->B->A kept as visited), back at the root
  and forward at the tip no-ops returning the current state, stack depth
  capped at the stated maximum with the oldest dropped from the bottom,
  counted, and the current position preserved, serialise/restore round-tripping
  the full stack (region ids + camera snapshots) with a corrupted entry
  refused and its index named. A bench printing one JSON line
  {"piece":"drilldown-history", pushes, backs, forwards, dropped,
  ms_per_1000_ops, ...}. Nothing outside FILES; a contract change goes under
  CONTRACT ASK, never into src/feed/ or data/.
- **BEST:** Build on drilldown(g10): its state() is the camera snapshot a
  history entry carries; the history piece itself is pure data and imports
  nothing at runtime, with a duck-typed captureDrilldown(drilldown) adapter
  ({regionId, camera: drilldown.state()}). Conventions: node:test +
  node:assert/strict tests (world_lab/test/drilldown.test.mjs, read
  2026-12-16), one-JSON-line bench (pieces/drilldown/bench.mjs), README +
  GATES gates per piece. No existing back/forward visit stack exists in the
  repo (replay, journal-bookmarks, journal-export and scrubbar checked — none
  is one), so this is a new piece, not a duplicate.
- **DATA:** Region ids R1..R10 from src/feed/contract.js (engine 12-15
  contract, read 2026-12-16); the piece reads no snapshot and consults no
  external source, so no freshness window applies. Measured numbers are
  wall-clock milliseconds per 1,000 operations via node:perf_hooks on this
  laptop.
- **PLAN:** TDD: tests red first (the module does not exist yet), then
  history.mjs (push/back/forward/state/serialise/restore/captureDrilldown),
  then bench.mjs, then this README's measured numbers, then
  `node --test "test/*.test.mjs"` (world_lab) and `python3 -m pytest -q`
  (repo root), then commit.
- **DONE-10/10:** (1) browser semantics on planted walks incl. mid-stack
  drill-in clearing forward and cycles kept — test; (2) back at the root and
  forward at the tip no-ops returning the current state, never throwing —
  test; (3) serialise/restore round-trip exact (regions + camera snapshots),
  corrupted entry refused with its index named — test; (4) cap drops the
  oldest from the bottom, drop count reported, current position preserved —
  test; (5) `node pieces/drilldown-history/bench.mjs` prints one JSON line
  with pushes, backs, forwards, dropped-oldest count and ms per 1,000
  operations — run; (6) full world_lab suite and repo pytest green, no file
  outside FILES — gates G1–G10.

## API

```js
import {
  DEFAULT_MAX_DEPTH,   // 50: the stated maximum stack depth
  HISTORY_VERSION,     // 1: version of serialised state
  createVisitHistory,  // the back/forward visit stack: pure serialisable data
  captureDrilldown,    // {regionId, camera} from a drilldown controller, or null at the map
} from './history.mjs';
```

createVisitHistory({ maxDepth = DEFAULT_MAX_DEPTH }) -> history

State snapshot (state(), also returned by push/back/forward/restore):
{ version, maxDepth, position, dropped, canBack, canForward,
  current: { regionId, camera } | null,
  entries: [{ regionId, camera }] }

- push(regionId, camera) -> state: drill in (semantics above). Throws
  TypeError if regionId is not a string, RangeError if it is empty.
- back() -> state: one step toward the root; no-op at the root/empty stack.
- forward() -> state: one step toward the tip; no-op at the tip/empty stack.
- serialise() -> { version, maxDepth, dropped, position, entries }: JSON-safe.
- restore(serialised) -> state: replaces the stack from a serialised snapshot;
  refuses a corrupted entry naming its index ("history entry at index 2 is
  corrupted: ..."), and refuses a corrupted position/maxDepth/entries.

captureDrilldown(drilldown): duck-typed — needs drilldown.state() returning
{ regionId, ... }. Returns { regionId, camera: drilldown.state() } while a
region is drilled in, null at the map. Throws TypeError for anything that is
not a drilldown controller.

## Bench (measured)

`cd world_lab && node pieces/drilldown-history/bench.mjs` prints one JSON line:

{"piece":"drilldown-history", ...}   (measured 2026-12-16 on this laptop)

Measured 2026-12-16 on this laptop (121 pushes, 40 backs, 20 forwards over a
cap-50 stack that walks past the cap once):

{"piece":"drilldown-history","max_depth":50,"pushes":121,"backs":40,"forwards":20,"dropped":70,"ops":181,"ms":1.23,"ms_per_1000_ops":6.794}

## Tests

world_lab/test/drilldown-history.test.mjs — node:test +
node:assert/strict; one test per rule above.

Run: `cd world_lab && node --test test/drilldown-history.test.mjs`
Whole lab: `cd world_lab && node --test "test/*.test.mjs"` (must stay green).

## CONTRACT ASK

NONE. The piece reads drilldown state only through duck typing
(drilldown.state()); it never reads or writes src/feed/ or data/.

## History

landing row t_261216100221768c1d: initial build.

## Fixes

- 2026-12-17: restore() now applies the serialised maxDepth to the receiving instance (source cap, not receiver cap), so a restored stack reports and enforces the source history's recorded cap instead of silently over-shooting it on the next push.
- 2026-12-17: phone review (row t_26121704014828b0f9) claimed restore() rejects a valid serialised history whose entries outnumber the receiver's old cap because the recorded cap is applied after entries validation; reproduced live and the claim is not real — restore() validates each entry's shape and the position against entries.length, never against maxDepth, so the late assignment cannot reject a valid over-cap restore, and moving that assignment above the entries loop instead lets a refused restore overwrite the receiver's cap (both directions are tested in world_lab/test/drilldown-history.test.mjs).
