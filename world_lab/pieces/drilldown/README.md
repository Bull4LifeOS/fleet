# drilldown: region drill-down with a frame budget

Click a region on the world map, land in that region's own detail view — its units, quests and fires
from the snapshot, every other region dimmed and frozen — then back to the exact map state. The trip
both ways is frame-counted (18 frames in, 12 out, inside a 30-frame budget per transition) and at rest
the piece draws nothing.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

- **ASKS:** Build `world_lab/pieces/drilldown/` + `world_lab/test/drilldown.test.mjs`: a transition
  model from the map to one region and back, N frames max (budget asserted in the bench, <= 30 frames
  per transition), the other regions dimmed and frozen while drilled in, detail lists (units, quests,
  fires) from `data/snapshot/world.json`. Tests: transition frames within budget, back restores the
  map state, detail lists match the snapshot counts. Nothing outside the piece folder and its test
  file; a contract change goes under CONTRACT ASK, never into `src/feed/` or `data/`.
- **BEST:** Build on the pieces that exist, measured 2026-12-16: `rest` owns the only render loop —
  `createRenderLoop` + `createManualClock` (`pieces/rest/rest.js`), continuation = render returns true
  or the animating flag is set, 0 frames at rest proven there; drilldown steps its transition once per
  drawn frame inside that render callback instead of owning a loop. There is no camera tween, focus or
  dimming state anywhere in `layout`/`picking`/`contract` (read 2026-12-16), so the stepper, opacity
  and freeze rules are new here; dimming applies through the scene objects passed in (per-region
  groups, material opacity + `matrixAutoUpdate`), never through a shared material. Fires come from the
  contract's `firesFrom` (`src/feed/contract.js:102`), never re-derived.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json`: 77 units, 239 jobs, 76 meters,
  5 machines, 100 quests, 10 regions (R1..R10), 24 derived fires. Every record links to its region by
  its own `region` field, so detail lists are per-region filters of the snapshot collections plus
  `firesFrom` filtered the same way (machine fires are attributed to R7 by the contract rule itself).
  Per-region counts are asserted against independent filters in the test.
- **PLAN:** TDD, tests red first. (1) Pure `detailForRegion(snapshot, regionId)` — frozen copied lists
  plus counts for all five collections and fires. (2) `createDrilldown()` stepper: map -> entering
  (18 frames) -> detail -> exiting (12 frames) -> map, progress eased, other regions' opacity lerped
  to `dimOpacity` and frozen; interruption reverses with a proportionally shorter leg; entering a
  different region while drilled in is refused. (3) Click resolution helpers `regionIdForUnit`
  (picked unit id -> region, the bridge `picking` does not provide) and `regionIdAtPoint` (layout
  rect under a point). (4) `createDrilldownDriver` driving the stepper through a rest loop: one
  `advance` per drawn frame, invalidate on enter/back, transition frame counts recorded. (5)
  `applyDrilldownOpacity(objectsByRegion, drilldown)` for real three.js groups passed in. Bench on
  the real snapshot through a manual clock, one JSON line; then README numbers and commit.
- **DONE-10/10:** (1) every region's enter (18) and exit (12) settle within the 30-frame budget,
  asserted in test and bench; (2) back restores the exact initial map state (mode, progress, opacity,
  freeze, detail) — test; (3) detail lists and counts match independent snapshot filters for all
  10 regions (77 units / 100 quests / 24 fires in total) — test; (4) 60 s at rest after settling
  draws 0 frames — test and bench; (5) full `node --test "test/*.test.mjs"` and `python3 -m pytest -q`
  green, no file outside the piece touched — gates G5–G8 in `GATES.md`.

## STUDY note (fix row t_261216073236452c81, five parts, written before the first code edit)

- **ASKS:** Fix one phone-reviewed defect and nothing else: `regionIdForUnit(snapshot, null)`
  throws `TypeError` instead of returning null for an empty-ground/no-unit click, crashing the
  click-to-region bridge. Files: `pieces/drilldown/drilldown.mjs` + `test/drilldown.test.mjs`
  (plus this README and the piece's `GATES.md`); every other piece, test and the feed untouched.
- **BEST:** The contract was already written twice — the function's own docstring ("a click on
  empty ground that a scene resolved to no unit — returns null") and the API list here ("picked
  unit id → its region, or null"); the value it refused is produced by the picking piece, whose
  `pick`/`pickHit` answer null on empty ground by contract and by its own gate. So the guard is
  the defect: it read "no unit" as "wrong type". No other piece reimplements this bridge (the only
  references to `regionIdForUnit` are this piece's README and test), so the fix is local, and the
  sibling `regionIdAtPoint` already returns null for "nothing under the point".
- **DATA:** In `data/snapshot/world.json` every unit carries a string `id` and a `region`;
  `pick` returns that string id on a hit and null on a miss; a present non-string id (a numeric
  instanceId from an id-less mesh, or an object) is a genuine wrong-type call the existing test
  pins as TypeError. The one input the landing row never tested was the miss itself — no
  `regionIdForUnit(snap, null)` assertion existed anywhere, which is why the suite stayed green.
- **PLAN:** (1) RED: a node test in `test/drilldown.test.mjs` asserting the empty-ground click
  reads as no region, failing on the current line with `unit id must be a string (null)` at
  `drilldown.mjs:85`. (2) Fix: the snapshot stays validated first on every input; a missing unit
  id (null or absent) returns null; only a present id that is not a string refuses. (3) GREEN: the
  file, the whole world_lab suite, the bench, then `python3 -m pytest -q`. (4) Ledger: fix gates
  F1–F7 in `GATES.md` with the RED and GREEN runs as evidence, and this note plus a one-line fix
  note in `## History`.
- **DONE-10/10:** (1) a test that fails on the old line and passes on the fix — gates F1/F2;
  (2) every other test green — F3 (world_lab 1021 → 1022) and F4 (repo pytest); (3) no file
  outside the row's FILES touched — F5; (4) the README says in one line what was fixed — F6;
  (5) the fix removes only the wrong refusal: a hit still maps to its region, an unknown id and a
  region-less unit still read null, a wrong type still refuses, the bench numbers are unchanged.

## API

```js
import {
  FRAME_BUDGET,               // 30: max drawn frames for any one transition leg
  createDrilldown,            // the pure transition model (no DOM, no three, no loop)
  createDrilldownDriver,      // steps a drilldown through a rest render loop
  detailForRegion,            // snapshot + region id -> frozen detail lists + counts
  regionIdForUnit,            // picked unit id (picking piece) -> its region, or null
  regionIdAtPoint,            // layout rect under a point -> its region id, or null
  applyDrilldownOpacity,      // apply dim/freeze to three.js region groups passed in
} from './drilldown.mjs';

const dd = createDrilldown({ frameBudget = 30, enterFrames = 18, exitFrames = 12, dimOpacity = 0.18 });
dd.enter('R4', snapshot);     // map -> entering; detail lists are computed now
dd.advance(1);                // one drawn frame; advance(n) clamps at the settle
dd.mode;                      // 'map' | 'entering' | 'detail' | 'exiting'
dd.regionId; dd.progress;     // focused region (null at the map); focus amount 0..1
dd.detail;                    // detailForRegion result while drilled in / exiting, else null
dd.opacityFor('R1');          // 1 at the map and for the focused region; lerps to dimOpacity
dd.isFrozen('R1');            // true for every non-focused region while drilled in
dd.frozenRegions();           // those ids, in contract order
dd.back();                    // detail/entering -> exiting -> the exact map state
dd.state();                   // { mode, regionId, progress, frame, transitionFrames, detail }
```

- **Frame budget.** A transition is counted in drawn frames, not milliseconds (the rest loop's
  `dt` is 0 on a run's first frame and after idle gaps, so a time-based tween would jump). A full
  enter leg is `enterFrames` frames (18) and a full exit leg `exitFrames` (12), each asserted
  `<= frameBudget` (30) at construction; the budget is per leg, and the defaults sum to it, so the
  default round trip is also 30 frames (a caller setting both legs to the budget gets twice that
  round trip — by construction, and asserted per leg). Progress eases (smoothstep)
  within a leg. Interrupting a leg reverses it with a proportionally shorter leg
  (`ceil(progress * exitFrames)` out, `ceil((1 - progress) * enterFrames)` back in), still inside
  the budget. Extra `advance()` steps past a settle clamp and draw nothing new.
- **Dimmed and frozen.** While `progress > 0` every non-focused region's opacity lerps from 1 to
  `dimOpacity` (0.18) and `isFrozen` is true for it: the caller skips applying deltas to frozen
  regions (the units layer applies per region subset) and `applyDrilldownOpacity` turns their
  nodes' `matrixAutoUpdate` off. The focused region is never dimmed or frozen. At the map every
  region is opacity 1 and unfrozen — `back()` settles to a state deep-equal to the initial one.
- **Detail lists.** `detailForRegion(snapshot, regionId)` returns frozen copied lists for all five
  contract collections plus `fires` (via the contract's `firesFrom`, so machine fires land in R7
  exactly as the contract attributes them), with `counts` alongside. Records are shared with the
  snapshot read-only, as everywhere in the feed. A missing collection reads as `[]`; a present
  non-array, a malformed snapshot or an unknown region refuses (TypeError / RangeError).
- **Click to region.** `regionIdForUnit(snapshot, unitId)` maps a picked unit id to its region
  (`null` on a miss) — the bridge the picking piece does not provide today. A click that hit no
  unit is a null (or absent) id and reads as no region: `null`, never a throw; only a present id
  that is not a string refuses (TypeError). `regionIdAtPoint(rects, x, y)` maps a point to the
  layout piece's region rect containing it (left/top inclusive, right/bottom exclusive).
- **Driver.** `createDrilldownDriver({ drilldown, loop, draw })` wires the model to a rest loop:
  the caller builds the loop with `render: () => driver.frame()` and passes its own `draw(state)`
  closure — that closure is where the caller's scene/renderer/camera live
  (`applyDrilldownOpacity(groups, dd)` then `renderer.render(scene, camera)` in the bench).
  `frame()` advances one step and draws, returning true while transitioning so the loop keeps
  framing; `enter`/`back` invalidate the loop, a settled `invalidate()` draws exactly one frame
  (a delta for the focused region), and a map-level `back()` schedules nothing. `stats()` records
  each completed leg's drawn frames (`transitions`, `maxTransitionFrames`); an interrupted leg is
  discarded, not counted as completed. `destroy()` stops the driver drawing/scheduling without
  destroying the caller's loop. At rest the driver draws nothing: the loop has nothing pending.
- **`applyDrilldownOpacity(objectsByRegion, drilldown)`** takes three.js groups keyed by region id
  (Map or plain object): dimmed regions get material `opacity` set, `transparent` on while
  dimmed, `depthWrite` restored at full opacity, and `matrixAutoUpdate` off while frozen; the
  focused region and the map state restore all of it. It duck-types `traverse`/`material`, so it
  works on the Suite's real groups unchanged.

## Bench (measured 2026-12-16)

`bench.mjs` drills into and back out of all 10 regions of the real snapshot through a rest loop on
a manual clock (20 ms frames), drawing real three.js region groups through a stand-in renderer,
plus one enter interrupted after 5 frames and reversed. It throws before printing on any guard
failure (detail counts vs independent filters, leg frames over budget, map not restored, any frame
drawn during 60 s at rest). Run in `world_lab/` with `node pieces/drilldown/bench.mjs`:

```
{"piece":"drilldown","frame_budget":30,"enter_frames":18,"exit_frames":12,"transitions":21,"max_transition_frames":18,"total_transition_frames":303,"round_trip_frames":30,"interrupted_exit_frames":3,"idle_frames":0,"simulated_ms":66160,"regions":10,"detail_counts":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100,"fires":24},"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100,"fires":24}}
```

21 completed legs = 10 enters (18 each) + 10 exits (12 each) + the interrupted trip's 3-frame exit
(the interrupted enter is not a completed leg). Round trip 30 frames; 60 s at rest drew 0.

## Tests

`world_lab/test/drilldown.test.mjs` (node:test, manual clock from the rest piece, real snapshot,
real three.js groups): detail lists and counts match independent snapshot filters for every region
(totals 77 units / 239 jobs / 76 meters / 5 machines / 100 quests / 24 fires); lists are frozen
copies and the snapshot is byte-identical after a full trip; refusals (unknown region, malformed
snapshot, bad steps, legs over budget, bad dim opacity); every region's enter settles in exactly
18 drawn frames and exit in 12 through the driver+loop rig, all inside the 30-frame budget;
`back()` restores the initial map state deep-equal (opacity 1 and unfrozen everywhere, detail
null, detail still present during the exit leg); dim/freeze mid-leg, in detail and mid-exit;
interrupt-reverse and resume-during-exit legs stay in budget; entering another region while
drilled in refuses until `back()` settles; a map-level `back()` schedules no frame; 60 s at rest
after settling draws 0 frames (18 + 12 = 30 drawn for the round trip, then silence); a driver
`invalidate()` in detail draws exactly one frame and `destroy()` stops all drawing;
`applyDrilldownOpacity` on real three.js groups dims/freezes the nine other regions, restores
them at the map, and accepts both Map and plain-object inputs; `regionIdForUnit` and
`regionIdAtPoint` hit/miss/edge cases, including an empty-ground click (a null unit id) reading
as no region instead of a TypeError; the exported frame constants against the defaults; a
same-region re-enter and a map-level `back()` scheduling no frame; a loop-less driver stepped by
hand; enter without a snapshot; destroy mid-transition; null records skipped in detail lists.

## CONTRACT ASK

- **Region picking.** The picking piece returns a unit id, never a region (`pieces/picking/picking.js`
  `pick`/`makePicker`). Until it (or the Suite scene) resolves a click to a region, callers use
  this piece's `regionIdForUnit(snapshot, unitId)` for unit clicks and `regionIdAtPoint(rects, x, y)`
  against the layout piece's rects for region ground. No contract change is needed for either
  helper — both read shapes that already exist.
- **Per-instance dimming (proposal, not needed by this piece).** `applyDrilldownOpacity` dims
  per-region groups. If the Suite scene keeps one shared `InstancedMesh` for all units (the shape
  the units piece builds), per-region opacity needs the units layer to darken non-focused
  instances via `setColorAt` instead; that is a units-piece extension (a `setDimmed(ids)`-style
  method on the layer), proposed here rather than built, since this row owns only `drilldown/`.
- No other contract change is needed: detail lists are filters over the existing collections plus
  the existing `firesFrom` rule.

## History

- 2026-12-16 (review fix t_261216073236452c81): `regionIdForUnit(snapshot, null)` threw
  `TypeError: unit id must be a string (null)` instead of returning null for an empty-ground click,
  crashing the click-to-region bridge; a missing unit id (null, or no id at all) now reads as no
  region (`null`, as an unknown id already did), the snapshot is still validated first, and only a
  present id that is not a string refuses. Tests 26 → 27, all green.
