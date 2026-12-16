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

---

# STUDY note — fix row t_26121614003218ddc1 (second phone-review of this piece, before the first code edit)

Row: t_26121614003218ddc1 · Piece: world_lab/pieces/label-resolver · Tests: world_lab/test/label-resolver.test.mjs
Scope: the one defect named below, in `resolveLabelCollisions` — nothing else, so the piece stays what the world
already builds on. The kit names `tools/test_study_door.py` as this note's check; measured in this checkout
on 2026-12-16 (`ls tools/test_study_door.py` → absent), the same absence the build row and the previous fix row
recorded, so per that precedent the note ships inside the deliverable (this file) and the operative checks are the
row CHECK, the whole `world_lab` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

## ASKS

A phone seat reviewed the landed piece (fleet main adbb1aa322e6, previous fix row t_2612160952412679aa) and named
one defect; a code judge checked its QUOTE is a real line of the diff and a second seat did not refute it. The
QUOTE, confirmed verbatim at `label-resolver.mjs:228`:

```js
for (let i = 0; i < labels.length; i += 1) {
```

The ask: `resolveLabelCollisions` silently returns a successful empty result — dropping the whole feed with no
error — whenever `labels` is not an array (a `Set`, a `Map`, a generator/iterator result, or any object without a
numeric `length`), because the replacement loop needs only a *readable* `length` and `0 < undefined` is `false`.
Done when (brief): a test that fails on the old line and passes on the fix; every other test green; the piece
README says in one line what was fixed. The brief's fallback branch: if the defect is not real after reproduction,
ship the test that shows why the line is right, put the one-line reason in the piece README, and say so on the
row. Measured DATA decides which branch applies.

## BEST

The guard that already sits immediately above the quoted loop, `label-resolver.mjs:205`
`if (!Array.isArray(labels)) throw new TypeError('label-resolver: labels must be an array');`, is the one
satisfied implementation of this ask: it refuses every non-array feed loudly, before the first loop iteration,
so the `length` read the quote names can never turn a wrong-typed feed into a successful empty. It landed with
the build row (present at `b8b32ad7:world_lab/pieces/label-resolver/label-resolver.mjs:205`, alongside the old
`labels.map(...)` at :222) and the previous fix row did not touch it — its diff changed only the loop line and
its comment ("no other line changed", STUDY-fix.md:73-76 above). No new cap, limit or rule is added and no
existing line is changed: the deliverable is the test that pins the guard's protection of the quoted line plus
the README's one-line disposition.

## DATA

Measured live in this checkout (node v22.23.5, `npm ci --ignore-scripts` clean, suite deps installed), before
any edit:

- Baseline: `node --test test/label-resolver.test.mjs` → 20 pass, 0 fail (the landed piece is green).
- Reproduction against the CURRENT piece — every shape the report names, fed to `resolveLabelCollisions`:
  `new Set([a,b])`, `new Map([...])`, a generator object, `[a,b].values()`, an array-like `{length: 2, 0: a,
  1: b}`, a plain `{a, b}` and `{length: 0}`. EVERY shape throws `TypeError: label-resolver: labels must be an
  array` at the guard (`:205`) — none returns the silent successful empty the report names. The defect does not
  reproduce on the shipped piece, so the brief's fallback branch applies.
- The mechanism the report names is real only for the bare loop in isolation: over the same shapes with the
  guard removed, `for (let i = 0; i < feed.length; i += 1)` runs ZERO iterations for Set/Map/generator/
  iterator/plain object (`length` reads `undefined`, `0 < undefined` is `false`) — exactly the silent-empty
  drop the phone seat described — and TWO iterations for the array-like (which would resolve, not refuse). The
  shipped code is safe only because the guard precedes the loop; the line is right *where it stands*, and this
  row's job is to pin that.
- Callers read for blast radius: the only runtime importers are `bench.mjs` (a dense 40-label `rankLabels`
  feed, asserted `=== MAX_LABELS`) and the test file; the Suite port feed (README:7) is the hypothetical
  source. No caller passes a Set, Map, generator or array-like today, so nothing changes for any existing
  feed — the guard turns any future such feed into a loud refusal.
- RED counterpart measured after writing the test (guard removed for one run, the quoted loop then reachable
  with a non-array): the new test is RED — each shape drops the feed silently (or resolves the array-like)
  instead of throwing — and GREEN again the instant the guard is restored byte-identically.

## PLAN

(1) This note, before the first code edit. (2) Add one test to `test/label-resolver.test.mjs` pinning the
guard's refusal for the non-array shapes the report names (Set, Map, generator, iterator result, array-like
carrying a numeric length, plain object, `{length: 0}`), plus a no-over-refusal positive (a real array still
resolves). (3) Watch it GREEN on the current piece (the defect does not reproduce), then prove the test's
teeth with a RED watch: remove the guard for one run so the quoted loop is reachable with a non-array (the
report's exact defect), capture the RED output, restore the guard byte-identically, capture GREEN. (4) Record:
one line in the piece README stating this row's disposition, this note, and a fix ledger in GATES.md with the
RED/GREEN evidence. (5) Run the row CHECK (`npm ci --ignore-scripts && node --test "test/*.test.mjs"`), the
bench (its JSON line must be unchanged but timing — the guarded feed path is untouched) and
`python3 -m pytest -q` at the repo root. (6) Independent checker + reviewer re-read the diff against the
brief. (7) Commit scoped to the row's FILES only.

## DONE-10/10

1. The report is reproduced as named — and measured NOT to reproduce on the shipped piece (every non-array
   shape throws at the guard; captured).
2. The new test pins the guard's refusal for each named shape, and the array-like-with-length shape too.
3. The test is RED with the guard removed (the report's exact silent-empty drop) and GREEN with it in place.
4. A real array feed still resolves identically — no over-refusal, no behavior change anywhere else.
5. The piece test file is fully green (21 tests) and the whole `world_lab` suite is green (`# fail 0`).
6. `python3 -m pytest -q` passes at the repo root.
7. The bench prints its one JSON line unchanged but timing (the guard and loop are untouched).
8. This STUDY note ships before the first code line (ASKS/BEST/DATA/PLAN/DONE-10/10, quote with file:line).
9. The README carries exactly one line stating this row's disposition; GATES.md carries the RED/GREEN ledger.
10. An independent checker runs the row's checks and a reviewer re-reads the diff against the brief (scope:
    only `world_lab/pieces/label-resolver/` and `world_lab/test/label-resolver.test.mjs`), each with quoted
    output, before READY.