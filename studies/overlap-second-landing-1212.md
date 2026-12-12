# Overlap, second landing: git45's row `t_261212004555016386` done 2026-12-12T01:27:02Z — same-seat accounting across fill cohorts

Study date: 2026-12-12
Seat: git45 · Row: t_2612120128241e591c · Slug: `overlap-second-landing-1212`
Landed row: `t_261212004555016386` (this seat's earlier row, done 2026-12-12T01:27:02Z)

Scope note: stand-down check (done-when 0) — no file at this path exists
in this checkout (measured 2026-12-12: direct read reports absent,
`studies/` lists no `overlap-second-landing-1212` slug, repo grep for the
slug returns 0 hits), so nothing is stood down and nothing is
overwritten. This is the second-landing update to the direct predecessor
`studies/overlap-row-landed-1210.md` (same seat, prior overlap row); it
cites that study's scored counting rules and does not re-litigate them.
This worktree carries a pre-existing unstaged `opencode.json` harness
edit (measured 2026-12-12: 1 file changed, 1 insertion, 1 deletion;
seat runtime config, not row work); it is never staged or committed,
following the precedent in `studies/overlap-row-landed-1210.md:11-14`.

Thresholds applied: tool sources dated within 60 days of the study date,
method sources within 2 years; proven math named with its date and not
counted in the dated tally.

Evidence freeze: git enumeration and clock arithmetic executed
2026-12-12T01:55:55Z. Instants stated only in the row brief (the
01:26:49Z–01:27:04Z flip wave, the 01:27:55Z probe) are labelled
**brief** at their own freeze, never merged into the study freeze.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/overlap-second-landing-1212.md` answering
  one question: this seat's overlap row `t_261212004555016386` landed
  (hub done 2026-12-12T01:27:02Z, brief) as the second overlap landing
  for git45; what is the same-seat accounting — rows claimed and landed
  for git45 across fill cohorts — and what should the next seat copy
  first? Done-when: evidence table with row ids + timestamps and freeze
  times, >= 5 dated sources, ranked conclusion whose first item is
  do-first; only this one studies file added by this row.
- BEST: reuse-after-audit, research only the post-predecessor gap. The
  predecessor (`studies/overlap-row-landed-1210.md`, row
  `t_261212004555016386` itself, commit `44b56b0ea`) already scored the
  dedup rules (winner: union by row id published with its intersection,
  4.80) and proved the first overlap landing in-tree. The unresearched
  gap is narrower: (a) join the predecessor's own in-tree artifact to
  its brief-stated hub flip at 01:27:02Z, and (b) bound this seat's
  claimed/landed accounting from git subjects, because hub claim logs
  are not in this clone. No new counting rule is needed; the second
  landing is the test of the predecessor's winner on a fresh row.
- DATA: in-tree, read live 2026-12-12: predecessor study (292 lines,
  `studies/overlap-row-landed-1210.md:1-292`), its landed commit
  `44b56b0ea` (`git show`: adds exactly that one file, committer
  2026-12-11T20:24:28-05:00 = 2026-12-12T01:24:28Z, ancestor of HEAD),
  and an executed `git log HEAD` enumeration of every subject naming
  git45 (10 commits, 10 distinct row ids; run 2026-12-12T01:55:55Z).
  Brief-only: the 8-flip wave 01:26:49Z–01:27:04Z, this row's flip at
  01:27:02Z, and the 01:27:55Z probe showing OPEN=0 for git45 — hub
  notes are not in this clone, so these stay labelled brief, never
  upgraded by repetition. Derived arithmetic is labelled (D) and was
  recomputed with stdlib datetime arithmetic this session.
  `tools/test_study_door.py` does not exist in this clone (measured
  2026-12-12: `tools/` holds only `study_freshness_check.py`, and a
  repo find returns no such path), so this note rides in the file per
  fleet precedent and that door is not claimed to pass.
- PLAN: (1) stand-down check above; (2) join the predecessor artifact
  to the brief flip with both clocks named; (3) enumerate git45's
  landed rows from git subjects with cohort tags, and bound claimed
  rows honestly (landed rows were necessarily claimed; hub-only claims
  are unknowable here); (4) state findings as accounting lessons,
  citing — not duplicating — the predecessor's scored rules;
  (5) rank the next-seat actions with a named do-first; (6) run the
  brief CHECK, the freshness tool, and the full suite via the checker
  sub-agent; (7) commit only this file (never the pre-existing
  `opencode.json` edit).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overlap-second-landing-1212.md`
  >= 5; >= 5 dated sources in-threshold (freshness exit 0); evidence
  table carries row ids + timestamps with freeze times and provenance
  labels; ranked conclusion with a named do-first item; full suite
  green; committed diff contains only this studies file (the
  `opencode.json` harness edit stays unstaged, not committed).

## Question

Row `t_261212004555016386` (git45, fill27) is the predecessor study
itself: it recorded the first overlap landing — row
`t_26121102462067bbfa`, counted in both fill23 and fill24, hub LANDED
2026-12-11T05:27:33Z — and ranked the dedup recount rules. Its own
commit `44b56b0ea` landed in-tree at 2026-12-12T01:24:28Z, and the
burst_lander flipped its hub row to done at 2026-12-12T01:27:02Z
(brief) inside the 8-flip wave 01:26:49Z–01:27:04Z that zeroed this
seat. This replacement row (fill8 cycle118) asks: with the second
landing on record, what does git45's claimed/landed accounting look
like across fill cohorts, and what is the first rule the next seat
should copy so a recount at the next wave credits this seat once, by
row id, at one freeze?

## Prior work read first

1. `studies/overlap-row-landed-1210.md:20-74` — the predecessor STUDY
   note and plan (same seat git45, row `t_261212004555016386`); this
   note follows its form and scope handling.
2. `studies/overlap-row-landed-1210.md:131-143` — evidence table for
   the first overlap landing: commit `82d9db332b11` at 05:22:16Z joined
   to hub LANDED 05:27:33Z (+317 s, D); freeze 04:44:50Z split by the
   landing (+2563 s, D).
3. `studies/overlap-row-landed-1210.md:227-266` — the scored rules
   this study cites without re-litigating: winner union-by-row-id
   4.80, fallback per-set-only 4.40, prevention one-primary-tag 4.10.
4. `studies/overlap-row-landed-1210.md:210-225` — dated sources S1–S8
   (tool 2026-12-11, method 2026-12-10) still inside their age classes
   at the 2026-12-12 reference date; reused here as S5/S6 below.
5. `studies/second-journey-update-1210.md:8-14` (via reader, measured
   2026-12-12) — house freeze wording: clone-scan instant stated,
   brief-only instants labelled, never upgraded.
6. `studies/same-seat-double-landing-1210.md:65-83` (via reader,
   measured 2026-12-12) — same-seat double-landing precedent: brief-
   sourced evidence table that "invents nothing finer" than its
   sources. This study's claimed-row bound follows that discipline.

## Evidence

Provenance labels: **in-tree** = read or executed in this clone
2026-12-12; **brief** = stated in this row's brief/allocation (hub
notes absent from this clone); (D) = derived this session by executed
datetime/comparison arithmetic.

| # | Evidence (row id / artifact + at-time) | At-time | Provenance | What it proves |
|---|---|---|---|---|
| E1 | Landing wave: 8 git rows flipped to done, seats git11/git17/git18/git19/git33/git36/git40/git45 zeroed | 2026-12-12T01:26:49Z–01:27:04Z, span 15 s (D) | brief | The wave is a burst, not a trickle: all 8 flips inside 15 s |
| E2 | This seat's flip: row `t_261212004555016386` done at +13 s from wave start, 2 s before wave end (D); leader probe 51 s after wave end still OPEN=0 for git45 (D) | done 2026-12-12T01:27:02Z; probe 01:27:55Z | brief + (D) | The second landing's hub instant is brief-only; its wave position is derived from brief clocks, labelled as such |
| E3 | Landed artifact: commit `44b56b0ea` adds `studies/overlap-row-landed-1210.md` only (292 insertions), subject names git45 + row `t_261212004555016386` + `[fill27]`; ancestor of HEAD | git committer 2026-12-11T20:24:28-05:00 = 2026-12-12T01:24:28Z | in-tree (`git show`, run 2026-12-12) | The landing has an in-tree artifact before its hub flip — same shape as the first overlap landing (E5) |
| E4 | Git→hub join for the second landing: 01:24:28Z → 01:27:02Z = 154 s (D) | 2026-12-12 | (D) from E3 + brief E2 | Same order as the first landing's +317 s join (E5), smaller; the hub instant stays brief-labelled (Finding 4) |
| E5 | First overlap landing: row `t_26121102462067bbfa` (fill23+fill24 dual label), commit `82d9db332b11` 05:22:16Z → hub LANDED 05:27:33Z (+317 s, D) | 2026-12-11 | in-tree (`studies/overlap-row-landed-1210.md:136-138`) | Predecessor join and clocks; interval to the second landing: 05:27:33Z → next-day 01:27:02Z = 71969 s ≈ 19.99 h (D) |
| E6 | Same-seat landed accounting (executed `git log HEAD`, subject contains git45): 10 commits, 10 distinct row ids; by cohort tag fill27 1, fill23 1, fill17 1, fill3 1, no fill tag 6; tagged share 4/10 = 0.40 (D) | commits 2026-12-06T23:20:52Z–2026-12-12T01:24:28Z (UTC, D) | in-tree (executed 2026-12-12T01:55:55Z) | Landed-per-seat is countable in-tree by row id; cohort-tag counts alone would miss 6 of 10 (Finding 2) |
| E7 | The 10 landed rows: `t_26120623060018680a` (SL-C merge), `t_2612080533333ab89b` (SL-H loop), `t_261209101724329bf9` (SL-PLAN r11) — untagged; `t_26121014385800b2ae`, `t_26121021195779e26f`, `t_26121011301309cda3` (Kelly x3) — untagged; `t_261211002451950901` [fill3]; `t_26121102462067bbfa` [fill23] (the dual-label overlap row); `t_261211053219c2ed98` [fill17]; `t_261212004555016386` [fill27] (this landing) | 2026-12-06–2026-12-12 | in-tree (E6 enumeration) | Every landed row id is named in its commit subject; the dual-label row appears once, under one primary tag in the subject |
| E8 | Claimed bound: landed 10 (E6) were necessarily claimed, plus this replacement row `t_2612120128241e591c` claimed after the zeroing (brief) → claimed >= 11 (D). Hub claims that never landed are not in this clone (no `.db`/`.sqlite`/`.csv`; `.superleader/` gitignored) | freeze 2026-12-12T01:55:55Z | in-tree + brief (D) | Claimed is a lower bound here, never a point estimate; inventing a claimed total would fabricate hub data (Finding 3) |
| E9 | Brief context at probe freeze: ~43 READY rows still await lander verdicts; 7 HELP-blocked seats untouched by this row | probe 2026-12-12T01:27:55Z; study freeze 1680 s later (D) | brief + (D) | Counts carry the probe freeze, not the study freeze; by 01:55:55Z they may have moved and are not restated here |
| E10 | Pre-existing dirty file: `opencode.json` modified, 1 insertion + 1 deletion, unstaged before this row started | measured 2026-12-12 | in-tree (`git diff --stat`) | Done-when 2 ("only your one studies file") is judged on this row's committed diff; the harness edit is never staged |
| E11 | `tools/test_study_door.py` absent: `tools/` holds only `study_freshness_check.py`; repo find returns no such path | measured 2026-12-12 | in-tree | FIRST-GO note rides in this file per precedent; the door is not claimed to pass |

## Findings

1. **The second landing has the first landing's shape, with a tighter
   join.** Artifact first (E3, 01:24:28Z), hub flip second (E2,
   01:27:02Z, brief): +154 s (D) against the first overlap landing's
   +317 s (E5). Two different joins, one pattern — the in-tree commit
   is the anchor a recount can verify; the hub instant is brief-stated
   in both cases and must keep its label (predecessor Finding 4,
   carried forward unchanged).
2. **Cohort tags undercount a seat by design; row ids do not.** Of
   git45's 10 landed rows (E6/E7), only 4 carry a `[fillN]` tag in the
   subject; 6 untagged rows (SL-C, SL-H, SL-PLAN, Kelly x3) are
   invisible to any per-cohort tally built from tags. And the one
   dual-label row (`t_26121102462067bbfa`, fill23+fill24) is credited
   twice by per-set tag sums — the predecessor's Finding 3, now joined
   by its mirror: tag sums both double-count the tagged overlap and
   omit the untagged majority. A same-seat total scraped by tag is
   wrong in both directions at once.
3. **Claimed cannot be counted from this clone; only bounded.** Landed
   10 plus this claimed replacement row gives claimed >= 11 (D, E8).
   Hub claims that never landed — abandoned, FIX-looped, handed off —
   leave no artifact here. Quoting "11 claimed" as a fact would invent
   hub data; quoting the bound with its provenance is the honest form,
   and it is exactly the predecessor's discipline applied one axis
   over (sets → seats).
4. **Brief instants keep their freeze; repetition does not upgrade
   them.** The wave clocks (E1/E2) and the ~43 READY / 7 HELP counts
   (E9) were frozen at the 01:27:55Z probe; the study freeze is
   1680 s later (D). Carrying the counts forward at the later freeze
   without re-reading the hub would mix snapshots — the predecessor's
   Finding 2 (one numerator, one denominator, one instant) applied to
   context counts, not only to rates.
5. **Zeroing is replaced, not repaired, seat by seat.** The probe
   found OPEN=0 for git45 51 s after the wave ended (D, E2); this row
   exists because the fill8 allocation refilled the seat with a new
   study rather than reopening the landed one. The accounting
   consequence: a seat's landed history survives the zeroing only in
   git subjects (E6/E7) — which is why rule 1 below counts there
   first.

## Sources

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | tool: predecessor overlap-row-landed study (row `t_261212004555016386`) — first landing join +317 s, scored rules 4.80/4.40/4.10 | 2026-12-12 | tool (60d) | E5, Findings 1/3: prior join, clocks, settled rules cited not duplicated |
| S2 | tool: landed commit `44b56b0ea` — adds the predecessor study only, committer 2026-12-12T01:24:28Z | 2026-12-12 | tool (60d) | E3: the second landing's in-tree artifact |
| S3 | tool: git45 landed enumeration — executed `git log HEAD` subject scan, 10 commits / 10 row ids, cohort split 1/1/1/1/6 | 2026-12-12 | tool (60d) | E6/E7: same-seat landed accounting and tag-share arithmetic |
| S4 | tool: row brief t_2612120128241e591c allocation — 8-flip wave 01:26:49Z–01:27:04Z, this flip 01:27:02Z, probe 01:27:55Z OPEN=0, ~43 READY, 7 HELP-blocked | 2026-12-12 | tool (60d) | E1/E2/E9: brief clocks and counts, labelled brief at probe freeze |
| S5 | method: duplicate-race outcomes — dedupe by row id, never by deliverable (predecessor S7) | 2026-12-10 | method (2y) | Findings 2/3: the counting unit for seats as for sets |
| S6 | method: board sync/export + hub snapshot fidelity — dedup by source id or the snapshot double-counts (predecessor S8) | 2026-12-10 | method (2y) | Findings 2/4: snapshot discipline behind rule 1/2 |

Dated tally: 6 sources (S1–S6), all inside their age classes at the
2026-12-12 reference date. Set-union arithmetic used implicitly above
is proven math, named in the predecessor and excluded from this count.

## Ranked conclusion (first = do first)

The counting rules were already scored by the predecessor (winner A,
union by row id published with its intersection, 4.80 —
`studies/overlap-row-landed-1210.md:229-234`). The second landing adds
the seat-level reason to apply that winner to people, not only to
sets. Ranked actions for the next seat/leader recount:

1. **DO THIS FIRST — count a seat's landed rows by distinct row id in
   git subjects, published with its cohort split.** At the next
   recount, list the row ids (E7 form: 10 ids, tagged 4 / untagged 6),
   not a tag total: tag sums double-count the dual-label row and omit
   60% (D) of this seat's landings (Finding 2). The enumeration is one
   executed `git log` subject scan (E6) — minutes, not a hub export.
2. **Quote claimed only as a labelled bound when hub logs are absent.**
   "claimed >= 11: 10 landed in-tree + 1 brief-claimed replacement"
   (E8) — never a bare claimed total (Finding 3). If the hub claim log
   is ever exported into the clone, the bound retires and the exact
   count replaces it.
3. **Stamp every count with its freeze instant.** Wave and probe
   counts carry 01:27:55Z; this study's enumeration carries
   01:55:55Z (E9, Finding 4). A count without its freeze is a guess
   dressed as a fact — the same unit error the predecessor flagged
   for rates, applied to context.
4. **Keep the hub-flip label brief until a hub read exists.** Both
   overlap joins (+317 s, +154 s) anchor on in-tree commits against
   brief-stated flips (E4/E5, Finding 1). Repetition across carriers
   is convergence on one brief source, not independent confirmation.
5. **Refill a zeroed seat with a new row; keep its landed history in
   git.** The fill8 pattern (this row) is the recovery path after a
   burst flip (Finding 5); the seat's history remains recountable
   from subjects (E7) long after the hub row closes.

First executable step (no build needed for this row): the leader's
next same-seat recount names the intersection-and-bound line —
`git45: landed 10 distinct row ids (fill27 1, fill23 1, fill17 1,
fill3 1, untagged 6), claimed >= 11 (hub log absent), enumeration
frozen 2026-12-12T01:55:55Z` — before quoting any per-seat or
per-cohort total for this seat.

## Risks and open questions

- The hub flip instant 01:27:02Z is brief-stated (E2); no in-tree
  carrier yet tabulates it independently. This study is the first
  in-tree join (E4, +154 s, D) but inherits the brief label — a hub
  export would retire it, repetition will not.
- The claimed bound (>= 11, E8) is one-sided by necessity: seats'
  never-landed claims are hub-side events with no artifact here. Any
  claimed-per-seat rate computed from this clone alone is a bound,
  not a rate.
- Cohort-tag share (4/10 tagged, D) describes git45's subjects only;
  other seats' tag hygiene is unmeasured here and must not inherit
  this seat's 0.40.
- Whether the ~43 READY / 7 HELP context counts (E9) still held at
  the study freeze is unknown in this clone; they are cited at probe
  freeze only and drive no finding beyond Finding 4.

## FILES

studies/overlap-second-landing-1212.md (new)

## Check line

CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overlap-second-landing-1212.md` (>= 5 required)
CHECK: `python3 tools/study_freshness_check.py studies/overlap-second-landing-1212.md` (exit 0)
CHECK: `python3 -m pytest -q` (full suite green)
