# STUDY note — fix row t_2612160952412679aa (phone-review defect, before the first code edit)

Row: t_2612160952412679aa · Piece: world_lab/pieces/label-resolver · Tests: world_lab/test/label-resolver.test.mjs
Scope: the one defect named below, in `resolveLabelCollisions` — nothing else, so the piece stays what the world
already builds on. The kit names `tools/test_study_door.py` as this note's check; measured in this checkout
on 2026-12-16 (`ls tools/test_study_door.py` → absent), the same absence the build row recorded
(`pieces/label-resolver/README.md:16-22`), so per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, `node --test test/label-resolver.test.mjs`, the whole
`world_lab` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

## ASKS

A phone seat reviewed the landed diff (build row t_261216071624874b66, fleet main b8b32ad76910) and named one
defect; a code judge checked its QUOTE is a real line of that diff and a second seat did not refute it. The
QUOTE, confirmed verbatim at `label-resolver.mjs:239`:

```js
const anchorBox = { x: item.anchorX, y: item.anchorY, w: item.w, h: item.h };
```

The ask: `resolveLabelCollisions` crashes on a sparse `labels` array. `Array.prototype.map` skips holes and
preserves them, so `normalise` never sees the missing slot; `items.sort` moves the hole to the end; and
`for (const item of items)` yields `undefined` for it, so the first property access (`item.anchorX`, the
quoted line) throws a raw `TypeError` — after earlier labels have already been placed — instead of refusing
the feed with the refusal the piece already carries, `label-resolver: label <index> must be an object`.
Done when: a node test in the piece's test file that is RED on the old line (the raw TypeError) and GREEN on
the fix (the named refusal at the hole's own index), every other test green, and one line in the piece
README saying what was fixed. If the defect were not real after reproduction, the row would instead ship the
test showing why the line is right; it is real (see DATA), so that branch does not apply.

## BEST

`normalise` already refuses every non-object slot with the exact required message, naming the slot's index
(`label-resolver.mjs:43-46`: `label-resolver: label ${inputIndex} must be an object`) — the one satisfied
implementation of this ask. The defect is only that `labels.map` never delivers a hole to it. The minimal
repair is therefore to stop reading the feed through `map`: read every slot by index so a hole arrives at
`normalise` as `undefined` and is refused there. The repo already carries the slot-by-index idiom for
holes — `pieces/snapshot-diff/snapshot-diff.mjs:72-76`, an explicit index walk that names "a hole in a
sparse array" in its comment — so the fix follows an established one-site pattern rather than inventing one.
Rejected alternatives: (a) a filter/compact before or after the map — it would silently drop the hole, so
`counts.in` (documented as "the input length", `README.md:159-160`) would under-report and a caller
reconciling counts against its own array length would disagree; (b) a guard inside the placement loop
(`if (item === undefined) continue`) — same silent-drop problem, and it refuses a malformed feed after
placing labels instead of before; (c) `Array.from(labels, ...)` — it also visits holes, but it reads the
feed through the iterator, where an index read is what the quote's context asks for; the index loop keeps
every other read byte-identical and refuses the same instant. No new cap, limit or rule is added: the
refusal already exists, the fix only makes it reachable.

## DATA

Measured live in this checkout (node v22.23.5, npm 10.9.9, after `npm ci --ignore-scripts`), before any edit:

- Baseline: `node --test test/label-resolver.test.mjs` → 19 pass, 0 fail (the landed piece is green).
- Reproduction, four hole shapes against the current `label-resolver.mjs`, each throwing:
  `TypeError: "Cannot read properties of undefined (reading 'anchorX')"` — a hole at index 0 (`[,
  {id…}]`), a hole in the middle after a valid first label (so the crash lands after earlier labels were
  already placed), a trailing hole (`[a, b, ,]`), and `new Array(3)`. The defect is real, exactly as named:
  the raw property read at the quoted line, not the built-in refusal.
- Callers read for blast radius: the only runtime importers are `bench.mjs:19-33` (a dense 40-label
  `rankLabels` feed, asserted `=== MAX_LABELS`) and the test file; the Suite port feed (README:7) is the
  hypothetical sparse source. No caller passes a hole today, so the fix changes no existing feed — it turns
  a latent raw crash into the documented refusal for any feed that does.
- The budget piece's normaliser refuses a missing candidate the same way, by index
  (`pieces/labels/labels.mjs:68-70`: `labels: candidate ${index} must be an object`) — the sibling shape
  this fix reuses, with this piece's own noun and prefix.

## PLAN

TDD, test first, watched RED. (1) Add one test to `test/label-resolver.test.mjs`: a hole at the front, in
the middle (after a label that would already be placed) and at the end, plus `new Array(3)` and an explicit
`undefined` slot, each asserted to throw `/label-resolver: label <index> must be an object/` naming that
slot's index; plus a not-over-refusing positive (a dense feed still resolves). (2) Watch it RED on the
current piece (the raw `anchorX` TypeError), capture the output. (3) Fix `label-resolver.mjs`: read every
slot of `labels` by index into `items`, so a hole reaches `normalise` and is refused — one comment naming
the defect and row, no other line changed. (4) Watch the test GREEN; re-run the file (20 tests), the whole
`world_lab` suite (`npm ci --ignore-scripts` already run), `node pieces/label-resolver/bench.mjs`
(unchanged JSON line: the fix touches no dense feed), and `python3 -m pytest -q`. (5) Record: one
`Fixed:` line in the piece README, this note, and a fix ledger in GATES.md with the RED/GREEN evidence.
(6) Commit scoped to the row's FILES only.

## DONE-10/10

1. The defect is reproduced RED with the quoted line in place (the raw `anchorX` TypeError, captured).
2. The new test names the hole's own index and message, and is GREEN on the fix.
3. The fix routes every slot to `normalise` — the refusal the piece already carries, at its own index.
4. A dense feed still resolves identically (no over-refusal; same JSON for the snapshot case and bench).
5. `counts.in` still equals the input length for every array shape (the refusal fires before counts exist;
   no filter, no skip).
6. The piece test file is fully green (20/20) and the whole `world_lab` suite is green (`# fail 0`).
7. `python3 -m pytest -q` passes at the repo root; `npm ci --ignore-scripts` re-run clean.
8. This STUDY note ships before the first code line (ASKS/BEST/DATA/PLAN/DONE-10/10, quote with file:line).
9. The README carries exactly one `Fixed:` line naming the fix; GATES.md carries the RED/GREEN ledger.
10. An independent checker runs the row's checks and a reviewer re-reads the diff against the brief (scope:
    only `world_lab/pieces/label-resolver/` and `world_lab/test/label-resolver.test.mjs`), each with quoted
    output, before READY.