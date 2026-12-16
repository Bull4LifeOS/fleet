# piece: summary-delta — the world summary delta against the previous read

The delta line for two world-summary reads: same bounded template family as the landed `world-summary` (G-32) piece,
every slot a signed change (`after − before`), a gap on either side rendered as the gap marker and counted —
never an invented zero. Pure, deterministic, no clock of its own, no I/O, no DOM.

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

- **ASKS:** (1) One delta line for two world-summary reads, in the landed `world-summary` output shape, with per-slot
  signed changes for the seats working count, the quest counts by stage, the fires worst size class and the three
  oldest-age slots. (2) `delta(x,x)` all-zero and `delta(b,a)` the exact slot-for-slot negation of `delta(a,b)`,
  age slots included. (3) A gap on either side renders the marker and increments the gap count; the other slots still
  delta exactly. (4) Every number in the line reconciles with the two reads. (5) The line length bounded by the stated
  template, planted extremes asserted. (6) A bench printing one JSON line: pairs diffed, slots changed, gaps counted,
  ms per 1,000 deltas. (7) Nothing invented: no package outside `world_lab/package.json`, no edit outside
  `world_lab/pieces/summary-delta/` and `world_lab/test/summary-delta.test.mjs`.
  Not asked, so not built: a cap on the number of pairs, a truncating `capLine`, a trend over a sequence of reads
  (`diff-trend` owns that row), any new contract field.

- **BEST:** reuse, never rebuild (K12; searched 2026-12-16 with `git ls-files world_lab/pieces` — 63 piece folders,
  no `summary-delta` — and grep for `summary[-_ ]?delta` across the repo: 0 hits, so this piece is unclaimed):
  - **`pieces/world-summary/world-summary.mjs:217` `summaryData`** is the read this piece consumes — imported, never
    edited. Its `line` slots (`world-summary.mjs:389-404`) are exactly this piece's delta slots, so the two lines are
    readable side by side and every delta reconciles with the same fields the summary line renders.
  - **`pieces/snapshot-diff/snapshot-diff.mjs:6-8`** — "a missing or malformed section is counted in `gaps` … never
    as a silent zero (an absent collection is not an empty one)": the gap grammar this delta inherits (a null on
    either side is a gap, never 0).
  - **`pieces/region-compare/README.md:126-127`** — `DECIDED (delta sign): delta = B − A`, "swapping the arguments
    negates every delta and mirrors every winner": this piece's sign law, and its test
    (`test/region-compare.test.mjs:148-167`, including the mirrored-`winner` swap) is the shape of the swap test here.
  - **`pieces/weather-line/weather-line.mjs:25-31`** — the export shape (`TEMPLATE`, frozen `SLOTS`, `GAP`,
    `MAX_LINE_CHARS`, a `slots` map per slot with a rendered `text`) this piece mirrors, so a Suite port is a copy.
  - **`pieces/hud/format.js:15-34` `ageLabel`** — the age word vocabulary (`now/Ns/Nm/Nh/Nd`) the transition tokens
    reuse, and the "never rounded up" rule the age-delta word copies.
  - `trim1` is reimplemented locally (3 lines) because `world-summary`'s copy is module-private; every other number
    comes from the two reads themselves.

- **DATA:** measured on the real snapshot (`world_lab/data/snapshot/world.json`, 77 units, 239 jobs, 76 meters,
  5 machines, 100 open rows, cut 2026-12-15T19:34:26Z) with `summaryData(snap)`:
  `seats {total 24, working 15, alive 20, silent 9, oldestSilentAge '?'}` (the 9 silent seats are undated in the cut),
  `quests {open 100, byStage {todo 67, claimed 33, blocked 0}, oldestAge '12d', oldestAgeS 4320000}`,
  `fires {open 24, byLevel {RED 3, AMBER 21}, worstLevel 'RED', oldestAge '?'}` (all 24 fires undated in the cut),
  `machines {total 5, reporting 4, loadPct 54.51989097585562, loadBand 'busy'}`, `units {total 77}`, `gapCount 0`.
  Environment measured 2026-12-16: node v22.23.5, npm 10.9.9. Load-bearing absence: the cut's silent seats and fires
  carry no timestamp, so the identity delta on the real read keeps two markers (`silent=?`, `fold=?`) while every
  resolvable slot reads `0` — that is the honest read, and it is asserted, not hidden.

- **PLAN:** TDD, tests first, watched red (`ERR_MODULE_NOT_FOUND` before `summary-delta.mjs` exists). (1) The module:
  a pure `summaryDelta(before, after)` over two `summaryData` reports, the slot table, the sign law, the gap map and
  the bounded line, plus `renderSummaryDelta` (line only) and `readSummaryDelta` (two snapshots, one pinned read
  time). (2) Tests for every rule above in `test/summary-delta.test.mjs`. (3) The bench: planted pair set over the
  real read plus mutations, a guard that recounts before timing, one JSON line. (4) This README + GATES.md with the
  measured numbers, then a checker sub-agent for the row's checks and a reader sub-agent for the diff against the
  brief, then commit.

- **DONE-10/10:** 1 delta template pinned slot-for-slot against `world-summary`'s line slots. 2 identity all-zero on
  dated planted pairs. 3 swap negates every slot (numbers negated, transitions mirrored). 4 gap on either side:
  marker + count, other slots exact. 5 every line number reconciles with the two reads. 6 line length bounded by the
  stated template, planted extremes. 7 no free text in the line. 8 pure, deterministic, refuses a non-read input.
  9 bench prints one JSON line with pairs, slots changed, gaps, ms per 1,000 deltas, guarded. 10 no edit outside
  FILES; whole `node --test "test/*.test.mjs"` green and `python3 -m pytest -q` green.

## API

Module: `world_lab/pieces/summary-delta/summary-delta.mjs` (pure; imports `summaryData` from the landed
`world-summary` piece and nothing else).

### Exports

| Export | What |
|---|---|
| `TEMPLATE` | the fixed delta line template (below) |
| `SLOTS` | frozen slot names, in template order (`gaps` last: it is this delta's own count) |
| `GAP` | the gap marker `'?'` |
| `MAX_LINE_CHARS` | the computed length bound (derivation below) |
| `summaryDelta(before, after)` | the delta report for two world-summary reads; `@throws {TypeError}` when a read is missing or not an object |
| `renderSummaryDelta(before, after)` | the delta line alone |
| `readSummaryDelta(beforeSnapshot, afterSnapshot, opts)` | reads two snapshots with one pinned read time (`opts.at`, else each snapshot's own `at`), then deltas the two reads |

### The delta line template

```
seats working={working} alive={alive} total={total} | quests todo={todo} claimed={claimed} blocked={blocked} | fires open={open} RED={RED} AMBER={AMBER} worst={worst} | silent={silent} | qold={qold} | fold={fold} | machines loaded={loaded} | gaps={gaps}
```

It is `world-summary`'s template verbatim — same labels, same order — with every slot holding the **signed change**
`after − before`:

| Slot | Token shape | Meaning |
|---|---|---|
| `working`, `alive`, `total` | `+2` / `-1` / `0` / `?` | seats working, alive (working+waiting), total |
| `todo`, `claimed`, `blocked` | `+2` / `-1` / `0` / `?` | open quests by stage |
| `open`, `RED`, `AMBER` | `+2` / `-1` / `0` / `?` | open fires, by level |
| `worst` | `RED` / `AMBER` / `none` (unchanged) or `A>B` (moved, e.g. `none>RED`) | the worst fire size class |
| `silent`, `qold`, `fold` | `+3600` / `-3600` / `0` / `?` (signed seconds) or `A>B` (one side has no oldest age, e.g. `none>12d`, `12d>none`) | the oldest silent seat / open quest / open fire age |
| `loaded` | `+5.5` / `-0.5` / `0` / `?` | mean machine load percent, one decimal |
| `gaps` | digits | this delta's own gap count (never the difference of the two reads' gap counts) |

`?` on either side of a slot — a null in the read, an undated oldest, an unresolvable pin, an absent collection — is
a gap: the marker renders, the slot is counted in `gapCount`, and the other slots still delta exactly. No slot ever
reads `0` because one side was missing.

### The delta report

```js
{
  at:   { before: string|null, after: string|null, same: boolean },
  line: string,                          // the template above, fully rendered
  slots: { [slot]: { slot, kind, text, before, after, delta, gap } },
  changed: number,                       // slots that moved (a gap is unknown, never counted as moved)
  gaps: [{ slot, side }],                // side: 'before' | 'after' | 'both'
  gapCount: number,                      // gaps.length
  inputGaps: { before: number, after: number },
  sections: { before: object, after: object },
}
```

`kind` is `count`, `age`, `pct`, `word` or `gaps`. For a `count`/`age`/`pct` slot, `delta` is the signed number the
text renders (`before`/`after` are the two reads' own values, `null` on a gap). For a `word` slot (the worst class),
`before`/`after` are the two words and `delta` is `null`. For an `age` slot that moved between a number and `none`,
`delta` is `null` and `text` is the transition; `gaps[i].side` says which read was missing.

### Bounded length

`MAX_LINE_CHARS` = the template's fixed text plus the widest token each slot can render (a count/age/pct token is a
sign, digits and at most 3 decimals; a `word` token is at most `none>AMBER`; an age transition is at most
`none>9999999d`). Nothing outside that vocabulary can enter the line, so its length is bounded by the template
whatever the data.

## Fix (phone review)

The `worst` slot's `of` no longer fabricates the empty class `'none'` for a fires section marked complete but carrying no `worstLevel` at all: an absent field is a gap (`?`, counted), while an explicit `null` (zero fires) still reads `'none'`.

## DECIDED

- **Sign law:** `delta = after − before` (the `region-compare` law), so `delta(b,a)` is the exact negation: numbers
  negate, a `word`/transition token mirrors (from and to swap), a gap stays a gap (it is symmetric), `gapCount` is
  identical under the swap.
- **All-zero:** `delta(x,x)` renders `0` in every numeric and age slot and the unchanged word in the worst slot.
  Where the read itself does not resolve (the real cut's undated silent seats and fires) the markers stay — the
  identity law is over the slots the two reads resolve, never over a gap.
- **A gap is per slot, either side:** a `null` in either read, an undated oldest, an unresolvable pin or an absent
  collection makes that slot `?` and counts one gap. The fires slots are owned jointly by all four collections
  (`world-summary`'s rule), so one absent collection gaps the seats, the fires and the ages it owns together.
- **An absent oldest age is not a zero:** when one read has no silent seat at all (`oldestSilentAge === 'none'`) and
  the other has one, there is no number to subtract, so the slot renders the transition (`none>12d` / `12d>none`),
  never `+4320000`. When both read `none` the absence did not change, so the slot renders `0`.
- **Age deltas are signed seconds, not age words:** a delta is a difference, not an age. The hud `ageLabel` ladder
  rounds to whole units and would lose the exact change (`+3h` hides 3h0m59s), so the slot carries the signed
  seconds (exact to the millisecond, trailing zeros dropped, `+0` for a nonzero change that rounds to nothing) and
  the breakdown carries the same number.
- **A sub-tenth load change renders `+0`/`-0`:** the same rounding rule as `world-summary`'s `trim1`, never rounded
  up; the exact value stays in `slots.loaded.delta`.
- **Pins:** the two reads are pinned by the caller; when they differ the report says so (`at.same === false`) and the
  age slots still follow the stated rule. `readSummaryDelta` pins both reads at one time so a pure age delta is the
  default.
- **Never counted as moved:** a gap slot is unknown, not unchanged; `changed` counts only slots with a nonzero delta
  or a moved `word`.

## Bench (measured 2026-12-16, run in world_lab/)

<!-- BENCH -->

## Tests

<!-- TESTS -->

## CONTRACT ASK

<!-- CONTRACT-ASK -->