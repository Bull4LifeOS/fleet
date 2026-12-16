# piece: label-resolver — de-collision nudging for the label budget's visible set (W-world-g39)

Given the landed label-budget piece's visible set (`pieces/labels/labels.mjs`
`rankLabels` output shape), nudge each label's anchor by the smallest
deterministic offset that stops its box overlapping any already-placed label,
within a stated maximum nudge distance. Labels no offset within that budget
can free — because higher-priority labels already placed block every in-budget
candidate — are dropped-by-collision, counted and named by id. Pure geometry:
no DOM, no renderer, no clock, no randomness — the
same input always yields the same placement, and a placed label is never moved
by a later one. Builds ON the budget piece (imports its `tierOf` priority and
`boxesOverlap` geometry); never edits its folder.

## Fix (row t_2612160952412679aa, PHONE-REVIEW)

Fixed: `resolveLabelCollisions` no longer crashes on a sparse `labels` array — every slot is read by index, so a hole reaches `normalise` and the feed is refused as `label <index> must be an object` (the refusal this piece already carried) instead of a raw `TypeError` at `item.anchorX` thrown after earlier labels had already been placed.

Reviewed (row t_26121614003218ddc1, PHONE-REVIEW): the reported silent-empty defect does not reproduce — a non-array feed (a `Set`, a `Map`, a generator/iterator result, an array-like, or any object without an array length) is refused with `TypeError: label-resolver: labels must be an array` at the guard above the index loop, so `for (let i = 0; i < labels.length; i += 1)` can never turn a wrong-typed feed into a successful empty; the new test pins that refusal for every shape the report named (RED with the guard removed, GREEN with it in place).

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
in this checkout on 2026-12-16: that path does not exist (`ls` → absent), the
same absence the labels, region-compare and coverage pieces record
(`pieces/labels/README.md:7-11`, `pieces/region-compare/README.md:15-21`). Per
that precedent the note ships inside the deliverable (this file) and the
operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build `world_lab/pieces/label-resolver/` and
  `world_lab/test/label-resolver.test.mjs` (nothing else): a resolver taking the
  budget piece's visible candidates (centre-based boxes `{id, x, y, w, h}` plus
  tier/level/priority/score/dist/index as `rankLabels` emits), placing them in
  budget priority order at the nearest non-overlapping offset within a stated
  `maxNudge`, dropping the rest as dropped-by-collision (counted, named by id).
  Done when: (1) placed boxes pairwise non-overlapping over planted sets incl.
  a full cluster and a chain; (2) every placed label within max nudge, others
  dropped-by-collision; (3) dropping follows budget priority, proven by a
  planted priority inversion; (4) deterministic, and removing one label never
  moves already-placed higher-priority labels; (5) bench prints one JSON line
  `{"piece": "label-resolver", ...}` with labels in, placed,
  dropped-by-collision and ms for 100 resolves of the max-budget set (40);
  (6) `node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass with no
  edit outside FILES.
- **BEST:** Reuse the budget piece wherever it exports the rule. Tier
  resolution is its exported `tierOf` (`pieces/labels/labels.mjs:32-44`) and
  overlap its exported `boxesOverlap` (`:54-57`, centre-based, touching edges
  do not overlap), both imported. The sort comparator itself is mirrored
  verbatim from `labels.mjs:164-169` (tier fire<working<ready<rest, RED before
  AMBER, higher `priority`/`score`, nearer `dist`, then the carried `index`)
  because `LEVEL_RANK` is not exported — a stated one-site drift risk if the
  budget rule ever changes. Box/size defaults mirror its normaliser
  (`:73-76,127-130`: `w` else `width`, else 96; `priority` else `score` else
  0); the 40 cap is its `MAX_LABELS` (`:14`), imported by the bench rather
  than re-stated. Greedy
  priority-order placement (place each label against already-placed boxes only,
  never move a placed label — the same greedy shape as the budget piece's own
  overlap cull at `:171-176`, extended with an offset search) is what makes
  DONE-WHEN 4's removal-stability true by construction; a force/relaxation
  solver would violate it. Candidate offsets are edge-aligned to placed boxes
  (plus the anchor's own axes), searched nearest-first — exact for
  abutting placements and bounded by the 40-label budget, unlike a fixed-step
  grid scan.
- **DATA:** Head data read 2026-12-16 in this checkout: the budget piece
  (`pieces/labels/labels.mjs`, 270 lines) and its tests
  (`test/labels.test.mjs`: cap 40 at 500 candidates, tier/RED/score order,
  abutting-edge rule at 60px, real-snapshot fires-first ranking); the real
  snapshot (`data/snapshot/world.json`, cut 2026-12-15T19:34:26Z: 77 units,
  239 jobs, 76 meters, 5 machines, 100 quests; `candidatesFrom` yields 24
  fires) via `pieces/layout` anchors — the contract carries no positions
  (`pieces/labels/README.md:132-134`). Sibling pure pieces surveyed for shape:
  `region-compare`, `route-planner`, `snapshot-diff` (single `<name>.mjs` lib +
  `bench.mjs` + `README.md` + `GATES.md`, tests in `test/<name>.test.mjs`,
  bench prints one JSON line and guards before timing). No existing
  collision/offset resolver exists in `world_lab/` (grep `label-resolver|
  resolveLabels|collid` over label code: only the budget piece's overlap cull).
  DECIDED (nudge metric): Euclidean distance from the anchor, stated once here
  and in the API; `DEFAULT_MAX_NUDGE = 48` layout units (just over two default
  label heights of 22, so a stacking label can clear its neighbours without
  wandering a full label width) stands unless the caller states another.
  DECIDED (box): centre-based `{x, y, w, h}` exactly as the budget piece
  defines it — the Suite port reads the same numbers with no conversion.
  DECIDED (input assumption): the resolver does not assume anchor positions are
  already non-overlapping — `rankLabels` survivors are the zero-nudge special
  case, and a budget set ranked before its overlap cull (the port's likely
  feed) is the general case this piece exists for.
- **PLAN:** TDD, tests first, each watched red. (1) `label-resolver.mjs`:
  `resolveLabelCollisions(labels, options)` — normalise (id, finite anchor from
  `anchor` or `x`/`y`, positive box, budget tier/score), sort by the budget
  priority rule, then greedy nearest-candidate placement within `maxNudge`
  (candidates: anchor, cross-products of edge-aligned x/y values from placed
  boxes, nudge-disk axis extremes, and edge-line/circle intersections,
  filtered to the nudge disk, tried nearest-first with a documented
  tie-break); refusals `TypeError` `label-resolver: …`.
  (2) Tests pinning every DONE-WHEN line: planted full cluster (40 at one
  anchor), planted chain, max-nudge drops named by id, two priority
  inversions (tier and RED/AMBER, input order reversed both ways),
  determinism + input immutability, removal stability, gap, defaults/refusals,
  and the real-snapshot max-budget set. (3) `bench.mjs`: priority top-40 from
  the real snapshot at realistic 96x22 boxes, guards (counts reconcile,
  pairwise non-overlap, nudge bound) before timing 100 resolves, one JSON line.
  (4) This README's measured numbers, `GATES.md`, full suites, independent
  checker + reviewer, commit scoped to FILES.
- **DONE-10/10:** (1) pairwise non-overlap over cluster + chain + snapshot
  sets — gate G1, G6. (2) max-nudge bound and named dropped-by-collision
  counts — gate G2. (3) priority dropping proven by planted inversions —
  gate G3. (4) determinism and removal stability — gates G4, G5. (5) bench
  one-line JSON with labels in / placed / dropped / ms x100 — gate G7.
  (6) full `node --test` suite — gate G8. (7) `python3 -m pytest -q`, no edit
  outside FILES — gates G9, G13. (8) STUDY note before code — gate G10.
  (9) API/bench/tests/CONTRACT ASK sections with measured numbers — gate G11.
  (10) independent checker + reviewer re-read against the brief — gate G14.

## API

`world_lab/pieces/label-resolver/label-resolver.mjs` (pure: no DOM, no three,
no clock, no randomness; inputs are never mutated):

- `DEFAULT_MAX_NUDGE = 48` — the stated maximum nudge (Euclidean layout units)
  when the caller does not pass `maxNudge`; `DEFAULT_LABEL_W = 96`,
  `DEFAULT_LABEL_H = 22` — the budget piece's default box size.
- `resolveLabelCollisions(labels, options?)` -> `{placed, droppedByCollision, counts}`:
  - Input: the budget piece's output shape — each label
    `{id, x, y, text?, tier?|kind?|alive?|status?, level?, priority?|score?, dist?, w?|width?, h?|height?}`
    (an `{anchor: {x, y}}` object is accepted instead of `x`/`y`). Anchors are
    layout coordinates, box centres before nudging.
  - Options: `{maxNudge? (default 48, finite >= 0), gap? (default 0, extra
    clearance required between boxes, the budget piece's semantics),
    labelW?/labelH? (default box size for labels without one, defaults
    96x22; an invalid value falls back to the default, as in the budget
    piece)}`. A missing/empty id, a non-finite anchor, a non-positive box, a
    duplicate id, a bad `maxNudge`/`gap`, or a bad tier (the budget piece's
    own `tierOf` refusal) throws `TypeError`; this piece's refusals carry the
    `label-resolver: …` prefix.
  - Priority (placement and dropping order): the budget piece's rule —
    tier (fire, working, ready, rest, via its `tierOf`), RED before AMBER,
    higher `priority` else `score`, then smaller `dist` (missing dist counts
    as 0, mirroring the budget piece), then the carried budget `index`
    (assigned by `rankLabels` from input order, so a shuffled ranked output
    still ties in budget order), then array position.
  - Placement: in priority order, each label takes the candidate offset of
    smallest Euclidean nudge (ties: smaller `dy`, then smaller `dx`) whose
    centre-based box overlaps no already-placed box. Candidates are the
    anchor, every position edge-aligned to a placed box (abutting it, plus
    `gap`) crossed over every edge-aligned y, the nudge-disk extremes on the
    anchor's axes, and where an edge-aligned line meets the nudge circle —
    all within `maxNudge` (a 1e-9 floating-point tolerance on the bound).
    A label already clear at its anchor places there with zero nudge. Placed
    labels never move again.
  - `placed`: one copy per placed label, in priority order, carrying the
    input fields with `x`/`y` replaced by the placed centre and `w`/`h`
    resolved, plus `anchorX`/`anchorY` (its pre-nudge anchor), `dx`/`dy`
    (placed − anchor), `nudge` (Euclidean |d|), `tier`/`tierName`/`score`
    (budget-resolved), `priorityRank` (0-based priority order) and `index`
    (the input's `index` if it carried one, else its input position).
  - `droppedByCollision`: one entry per label no candidate within `maxNudge`
    could free, in priority (attempt) order — the normalised budget fields
    (`id`, `text`, `tier`, `tierName`, `level`, `score`, `dist`, `index`, …)
    with `x`/`y` left at the anchor, `anchorX`/`anchorY`, `w`/`h`,
    `priorityRank` and `reason: 'dropped-by-collision'`. Dropped entries
    carry no `dx`/`dy`/`nudge`: they were not placed anywhere. (A dropped
    label is not necessarily the priority tail — a clear low-priority label
    far away still places; dropping is per-label, against the boxes already
    placed when it is attempted.)
  - `counts`: `{in, placed, droppedByCollision}` — `in` is the input length
    and `placed + droppedByCollision === in` always.
- Re-exported geometry/priority from the budget piece is used internally only;
  callers who need `boxesOverlap`/`tierOf` import them from
  `pieces/labels/labels.mjs` as before (one source of truth).

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/label-resolver/bench.mjs`)

```
{"piece":"label-resolver","labels_in":40,"placed":30,"dropped_by_collision":10,"dropped_ids":["unit:engine_standin","unit:deneb","unit:altair","unit:engine_helper2","unit:lyra","unit:rigel","unit:antares","unit:atlas","unit:capella","unit:polaris"],"max_nudge":48,"reps":100,"ms_for_100_resolves":110.938,"ms_per_resolve":1.109}
```

The workload is the max-budget set (40) priority-ranked from the real snapshot
at the budget piece's cap with 1x1 boxes (its anchor-overlap cull shrunk to
sub-unit coincidences), then given the realistic default 96x22 box. On this
cut 30 labels place within the default 48-unit nudge and 10 are
dropped-by-collision (named in `dropped_ids`, in priority attempt order —
crowded region-centre units whose in-budget candidates were all blocked by
higher-priority placements). One full resolve of the 40 takes roughly 1.1 ms idle
(110.9–142.4 ms per 100 resolves across runs on this machine, node v22.23.5);
the bench guard refuses to print unless counts reconcile, every id is placed
xor dropped exactly once, placed boxes are pairwise non-overlapping under an
independent check, and every nudge is inside the stated budget.

## Tests

`world_lab/test/label-resolver.test.mjs` (node --test): every DONE-WHEN line
against planted sets (full cluster, chain, priority inversions both input
orders), determinism and input immutability, removal stability, gap and
default-box behaviour, refusals, and the real snapshot (priority top-40 at
96x22 boxes resolved within the default nudge; already-ranked survivors place
at zero nudge).

## CONTRACT ASK

None required to land. One ask for engine, in order of value:

1. A per-record anchor slot for labels beyond units. Layout places only units;
   everything else anchors on its region centre (the budget piece's standing
   CONTRACT ASK, `pieces/labels/README.md:150-152`), so same-region labels
   arrive stacked at one anchor and this resolver spends its nudge budget —
   and drops labels — on collisions a spread anchor would never create. If
   engine adds a region-relative slot per record, the resolver needs no
   change: better anchors in, fewer nudges out.
