# piece: labels — CSS2D label budget, at most 40 visible by priority

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`ls tools/test_study_door.py` -> absent, the same absence the fires and picking pieces record
(`world_lab/pieces/fires/README.md:7-11`, `world_lab/pieces/picking/README.md:7-11`). Per that precedent the note
ships inside the deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite
and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the label budget as its own piece in `world_lab/pieces/labels/`: a pure ranker with priority
  fires first, then working units, then ready quests, then the rest, with distance and overlap culling and at
  most 40 labels; a CSS2D layer that shows only the ranked set and updates only on change or camera move end.
  Tests for cap, order rules and overlap culling in `world_lab/test/labels.test.mjs`, a bench ranking 500
  candidates in under 2 ms, this README, and `GATES.md`. No edit outside the row's FILES; a contract change
  becomes a CONTRACT ASK below, never an edit to `src/feed/`.
- **BEST:** Reuse, never rebuild. Fires come from the engine's own `firesFrom` (`src/feed/contract.js:102-119`:
  "a piece may show fires better, never find fewer"); anchors come from `pieces/layout` (regions as rects,
  units as `{x, y, r}` discs - the contract carries no position at all, `contract.js:33-49`). The three part
  follows the units piece's injection pattern (`createUnitLayer(THREE, ...)`): the caller passes three's
  `CSS2DObject`/`CSS2DRenderer` from `three/addons/renderers/CSS2DRenderer.js` (pinned three 0.186.1,
  `world_lab/package.json:19`; import verified headless 2026-12-16), so the Suite port is an import, not a
  rewrite. Rest behaviour mirrors `pieces/rest`: nothing schedules itself; the layer updates only when the
  ranked set changes or a camera move ends, and rendering stays the explicit call the rest loop makes.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z)
  on 2026-12-16: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests; `firesFrom` yields 24 fires (18 meters
  = 3 RED + 15 AMBER, 4 stopped units, 2 machines forced to R7 by `contract.js:113`, 0 blocked quests). No quest
  carries a ready status - the contract enum is `todo|claimed|blocked|done|void` (`contract.js:29`) - so the
  ready tier is DECIDED here as `todo` quests (open and ready to claim) and asked for properly below.
  Environment measured 2026-12-16: node v22.x, `npm ci --ignore-scripts` exit 0.
- **PLAN:** TDD in `world_lab/test/labels.test.mjs`, one rule at a time. (1) `labels.mjs`: `rankLabels`
  (tier, RED before AMBER, score, focus distance, input order; focus/`maxDistance` and viewport culling;
  greedy overlap culling over centre-based boxes; cap `MAX_LABELS = 40` enforced even above a larger ask),
  `boxesOverlap`, `tierOf`, and `candidatesFrom(snapshot, layout)` joining fires, units, quests, meters and
  machines onto layout anchors (a fire is labelled once, jobs never). (2) `css2d.mjs`: `createCss2dLabels`
  with injected three classes - `setLabels` diffs by id/text/position, `setWorld`/`setCandidates` rank then
  show, `onCameraMoveEnd` re-ranks against the new focus and touches the DOM only on a real change, `render`
  is explicit. (3) `bench.mjs`: 500 candidates, guard on the count and the cap, median-of-9 per rank, must be
  under 2 ms. (4) This README with the measured line, then the gates.
- **DONE-10/10:** (1) cap holds at 40 at 500 candidates and under an explicit larger max - tests + gate G1.
  (2) order rules fires > working > ready > rest, RED > AMBER, score, then distance - tests + gate G2.
  (3) overlap culling drops a shadowed label, keeps an abutting one; distance and viewport culling - tests +
  gate G3. (4) the CSS2D layer shows only the ranked set, no-ops on an identical set, re-ranks only on camera
  move end, draws nothing by itself - tests + gate G4. (5) bench ranks 500 under 2 ms - gate G5. (6) whole
  `node --test` suite and `python3 -m pytest -q` pass with no edit outside FILES - gates G6/G7/G8.

## API

`world_lab/pieces/labels/labels.mjs` (pure: no DOM, no three, no clock):

- `MAX_LABELS` = 40, the hard budget. `TIERS` = `{fire: 0, working: 1, ready: 2, rest: 3}`.
- `rankLabels(candidates, options?)` -> the survivors, best first, at most 40. Each candidate is
  `{id, x, y, text?, tier?|kind?|alive?|status?, level?, priority?|score?, w?|width?, h?|height?}` in 2D
  layout coordinates. Order: tier, RED before AMBER, higher `priority`/`score`, nearer the focus when one is
  given, then input order. Options: `max` (honoured below 40, clamped at 40), `focus`/`camera` (`{x, y}` or a
  ground `{x, z}` point), `maxDistance`/`radius` (drops anything farther from the focus; needs a focus to
  bite), `viewport`
  (centre-based `{x, y, w, h}`; a centre outside it is dropped), `labelW`/`labelH` (default box 96x22 for
  candidates without a size), `gap` (clearance the overlap culler requires). A missing id, a non-finite
  position, a duplicate id or a bad option throws `TypeError`. Inputs are never mutated; each survivor is a
  copy carrying its resolved `tier`, `tierName`, `score`, `w`/`h` and `dist` (null without a focus).
- `boxesOverlap(a, b, gap?)` -> whether two centre-based boxes `{x, y, w, h}` overlap; touching edges do not.
- `tierOf(candidate)` -> 0..3: an explicit `tier` (an own name or integer) wins, else a fire, a working
  unit (`alive: 'working'`), a ready quest (`ready: true` or `status: 'todo'|'ready'`), else the rest.
  A name outside the table - including an inherited one (`'toString'`, `'constructor'`,
  `'__proto__'`) - is a bad tier: `TypeError`, never an inherited member.
- `candidatesFrom(snapshot, layoutResult, options?)` -> candidates for `rankLabels`, joining the pieces:
  fires from `firesFrom` (a unit fire anchors on its unit from layout; other fires anchor on their region
  centre with a deterministic per-region spread so the culler, not the anchor, decides), then units (working
  tier when `alive` is `working`, score from `rating` else `score`), quests (`todo` is the ready tier, text is
  the title cut to 40 characters), meters and machines at their region centres. A record already burning as a
  fire is labelled once, as that fire. Jobs are not labelled: they have no place on the map.

`world_lab/pieces/labels/css2d.mjs` (the three.js part; three, scene, container and DOM are passed in):

- `createCss2dLabels({CSS2DObject, CSS2DRenderer, container, scene, createElement?, width?, height?,
  rankOptions?})` -> the layer. It appends the renderer's `domElement` to the container (pointer-events off,
  full-size) and returns:
  - `setLabels(ranked)` - show exactly this list (refuses more than the budget); unchanged labels keep their
    object, a changed text/position reuses it, vanished labels are removed from the scene. Returns
    created + removed (0 when nothing changed).
  - `setCandidates(candidates, options?)` - rank with `rankLabels`, then show; the candidates are kept for
    camera-move-end re-ranking.
  - `setWorld(snapshot, layoutResult, options?)` - `candidatesFrom` + rank + show, kept for re-ranking.
  - `onCameraMoveEnd(camera?)` - re-rank the stored candidates against the new focus and update the DOM only
    if the set changed. Before any `setCandidates`/`setWorld` it returns 0. This, never a loop, is the
    layer's update trigger.
  - `render(camera)` - one explicit hand-off to `CSS2DRenderer.render(scene, camera)` (the rest loop calls
    it); `setSize(w, h)`; `visible()` (ids shown); `objects()`; `stats()` (`{updates, created, removed,
    renders}`); `clear()`; `destroy()` (detach everything; the layer is then unusable).
- There is no `requestAnimationFrame` anywhere in the piece: at rest the layer draws nothing and schedules
  nothing, proven by test (renders stay 0 until `render` is called).

Suite use:

```js
import { CSS2DObject, CSS2DRenderer } from 'three/addons/renderers/CSS2DRenderer.js';
import { layout } from './pieces/layout/layout.mjs';
import { createCss2dLabels } from './pieces/labels/css2d.mjs';

const labels = createCss2dLabels({ CSS2DObject, CSS2DRenderer, container, scene });
labels.setWorld(snapshot, layout(snapshot));
// on a finished camera move (controls 'end', a rest-loop invalidate, ...):
labels.onCameraMoveEnd(camera.position);
```

## Bench

Measured 2026-12-16 in `world_lab/` with `node pieces/labels/bench.mjs` (median of 9 ranks of the same 500
candidates, after 20 warmup ranks; the bench throws before printing unless all 500 were ranked, exactly 40
survived, and the median is under 2 ms):

```json
{"piece":"labels","candidates":500,"labels":40,"rank_ms":0.186,"max_labels":40,"snapshot_units":77,"snapshot_fires":24}
```

At the real snapshot size the same ranker over `candidatesFrom` (24 fires + 77 units + 100 quests + meters +
machines, minus the records already labelled as fires) keeps at most 40 labels with every fire ahead of every
non-fire (test-gated); the 500-candidate median above is the row's timed number.

## Tests

`world_lab/test/labels.test.mjs` (node --test, fakes for the CSS2D classes - no DOM, no WebGL): the cap at 40
(including under an explicit larger max), the order rules (tier, RED/AMBER, score, distance), overlap culling
(plus the abutting-edge rule), distance and viewport culling, malformed-input refusals and input immutability,
`candidatesFrom` over the real snapshot (24 fires, working units tier 1, todo quests tier 2, a stopped unit
labelled once as its fire, no jobs), and the CSS2D layer (shows only the ranked set, no-ops on an identical
set, re-ranks only on camera move end, renders 0 by itself, refuses over-budget lists, cleans up on destroy).
The phone-review fix (2026-12-16, row t_261216083229646de8) adds the inherited-name cases: `tierOf` throws
the bad-tier `TypeError` for `'toString'`/`'constructor'`/`'__proto__'`-style names instead of returning
`Object.prototype.toString`, and `rankLabels` refuses such a candidate so it cannot outrank a fire.

## Builds on

- `src/feed/contract.js` - `firesFrom` is the fire floor (never fewer fires), and the region list; read only.
- `pieces/layout/layout.mjs` - `layout(snapshot)` supplies every anchor: unit `{x, y, r}` discs and region
  rects. Positions exist nowhere in the contract, so layout is the only anchor source.
- `pieces/units/units.mjs` - the injection pattern this layer copies (three passed in, unit `alive`/rating
  semantics for the working tier and score).
- `pieces/rest/rest.js` - the rest contract: this layer schedules nothing; the rest loop's explicit render
  is the only draw.
- `pieces/hud/format.js` - not imported: label text here is identity-led (id, fire level, quest title), and a
  HUD-style source/age tail would blow the box size the culler assumes. Quoted in the CONTRACT ASK below.

## CONTRACT ASK

None required to land. Two asks for engine, in order of value:

1. A ready mark on quests. The contract's quest statuses (`todo|claimed|blocked|done|void`) have no ready
   state, so this piece DECIDED: the ready tier is `todo` (open and ready to claim). If engine adds an
   explicit `ready` flag or status to the Quest shape, `tierOf` already honours `status: 'ready'` and
   `ready: true`; only `candidatesFrom`'s quest tier mapping would change.
2. A per-record position or region-relative slot for meters, machines and quests. Layout places only units;
   everything else anchors on its region centre (fires spread deterministically so the culler can choose).
   A contract position for those records would make their labels exact instead of culled-by-spacing.

Proposal (outside this piece's FILES, for a later row): the same `in`-against-a-frozen-table class the phone
review found here sits in `pieces/notifications/notifications.mjs:111` (`explicit in SEVERITY_RANK`) and
`pieces/snapshot-diff/snapshot-diff.mjs:263` (`from/to in STAGE_RANK`); both are fixed by the same
`Object.hasOwn(TABLE, key)` idiom this row applied to `TIERS`.

## History

- 2026-12-16 (row t_261216083229646de8, W-world-fix): phone-review fix — `tierOf` now reads an inherited tier name (`'toString'`, `'constructor'`, `'__proto__'`, …) as the bad tier it is (one `Object.hasOwn` lookup on TIERS) instead of returning `Object.prototype.toString`, so an invalid candidate can never outrank a fire in the rank order; the same one-line fix repairs `pieces/label-resolver`, this piece's other `tierOf` caller. STUDY-fix.md holds the row's note; GATES.md G13-G19 its ledger.
- 2026-12-16 (row SL-X W-world-g06, t_261216031616cc571d): this piece is new — the label budget above.
