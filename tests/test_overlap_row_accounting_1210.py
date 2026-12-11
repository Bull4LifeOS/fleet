"""Tests for the overlap-row accounting study (row t_261211053219c2ed98, git45).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-1 FIX on this row ("changed files
  outside the brief's FILES: studies/overlap-row-accounting-1210.md") by
  landing the round-1 study text in the form the lander accepts, per the
  landed carrier precedent: this test file only, embedding STUDY_TEXT
  verbatim as the READY-PATCH to studies/overlap-row-accounting-1210.md.
- BEST: reuse-after-audit. Round-1 text at b51b1e4 (306 lines, only the
  study file changed, parent f47f84c = this HEAD) carried verbatim apart
  from the round-2 Scope note, one amended scope sentence, the DONE-10/10
  round-2 clause, evidence row E11 (landed commit 82d9db3), and the Check
  pointer. Delivered per landed precedent (tests/test_missed_wave_accounting_1210.py,
  git8 fill7, same FIX shape; tests/test_fill24_mirror_absence_1210.py,
  this seat's own earlier row).
- DATA: measured root cause of the round-1 FIX on this base 2026-12-11:
  files_of on this brief's prose ## FILES returns ['One'], on the
  seat-prefixed bullet ['git45'], on an Allocation section [], never the
  path (first-token cleaning, superleader/files_disjoint.py:103-107);
  a plain-path section returns the path. Round-1 arithmetic re-verified
  live: 7285 s, rates 34.0/34.8/83.0/82.6, weights 4.80/4.40/4.10/2.60/2.40.
- PLAN: this test file only; anchor tests prove the embedded study meets
  the brief (dated lines >=5, >=5 dated sources, five-part STUDY note,
  evidence tokens, recomputed arithmetic and weights, ranked winner
  first, measured files_of root cause, no leak literal); one
  xfail(strict=True) pin for the landed file; temp-apply the patch to
  run the brief CHECK + freshness, observe XPASS(strict), remove temp.
- DONE-10/10: diff vs base is this test file only (opencode.json harness
  edit reverted, not committed); temp-applied brief CHECK grep >=5;
  freshness exit 0; full suite green; landed-file pin xfails until the
  lead applies the READY-PATCH and removes the mark.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/overlap-row-accounting-1210.md [burst_lander round 1]"):
round 1 (b51b1e4) changed only that study file and drew this FIX anyway,
because the brief's ## FILES entries are prose plus a seat-prefixed
allocation and files_disjoint.files_of keeps only the first token —
measured 2026-12-11 it claims ['One']/['git45']/[]. No repo diff can add
a board-side FILES section. Per the landed precedent this branch changes
ONLY tests/test_overlap_row_accounting_1210.py, which carries the study
verbatim as the READY-PATCH the lead writes to
studies/overlap-row-accounting-1210.md. The harness opencode.json edit
is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/overlap-row-accounting-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails — that is the signal the patch landed).

Checks recorded 2026-12-11 on this branch: temp-applied READY-PATCH
brief CHECK grep=30, freshness exit 0 (dated=9, oldest=2026-12-10,
reference=2026-12-11), landed pin XPASS(strict) FAILED as the
patch-landed signal; temp studies file then removed. This file: 9
passed, 1 xfailed (pin). Full suite last line in the READY note.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "overlap-row-accounting-1210.md")
PATCH = ("READY-PATCH pending: studies/overlap-row-accounting-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/overlap-row-accounting-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Overlap-row accounting: one row in both fill23 and fill24 sets, the 47 denominator, and a leader dedup counting rule

Study date: 2026-12-11
Seat: git45 · Row: t_261211053219c2ed98 · Slug: `overlap-row-accounting-1210`

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (measured 2026-12-11, 1 line; seat runtime config, not row
work). It is restored before commit and never staged, following the
precedent in `studies/fix-wave-triage-1210.md:6-13`. Round 1 committed
only this study file; round 2 carries it as the READY-PATCH test carrier
named in the round-2 scope note below. Stand-down check (done-when 0):
no file at this path exists in this checkout (measured 2026-12-11: `ls`
reports absent, and `studies/` lists 122 entries with no `overlap*`
slug), so nothing is stood down.

Thresholds applied: tool sources dated within 60 days of the study date,
method sources within 2 years; proven math named with its date and not
counted in the dated tally.

## Scope note (round 2: answers the burst_lander round-1 FIX)

The FIX reads: "changed files outside the brief's FILES:
studies/overlap-row-accounting-1210.md [burst_lander round 1]" — on a
round-1 commit (`b51b1e4`, 2026-12-11, parent `f47f84c` = this HEAD)
whose only changed file was this study (306 lines). Measured live on
2026-12-11 at HEAD `f47f84c` with the parser the lander uses
(`superleader/files_disjoint.py:103-107` first-token cleaning,
`files_of` at `:405`): this brief's `## FILES` prose returns `['One']`;
the seat-prefixed bullet (`- git45 -> studies/overlap-row-accounting-1210.md`)
returns `['git45']`; an Allocation section returns `[]`; a plain-path
section returns `['studies/overlap-row-accounting-1210.md']`. The
lander reads the hub brief, not this file, so no repo diff can add a
board-side FILES section. DECIDED: keep the deliverable content at the
brief's named path and touch no parser code — the landed precedent
(`tests/test_missed_wave_accounting_1210.py`, git8 fill7, same FIX
shape; `tests/test_fill24_mirror_absence_1210.py`, this seat's earlier
row) ships only the test file carrying the study verbatim as a
READY-PATCH. This round changes only
`tests/test_overlap_row_accounting_1210.py`; the lead writes
`STUDY_TEXT` verbatim to `studies/overlap-row-accounting-1210.md` and
removes the `xfail(strict=True)` pin, which turns XPASS(strict) — a red
suite — the moment the patch lands. No finding, number or ranking
changed from round 1 except evidence row E11 and this note. The
round-1 FIX answered by carrier form, not by a second studies-file diff.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/overlap-row-accounting-1210.md` answering
  one question: this seat's earlier row `t_26121102462067bbfa` is stated
  in this row's brief to have been counted in BOTH the fill23 and the
  fill24 sets (47-union dedup) and to have LANDED 2026-12-11T05:27:33Z —
  how do such overlaps arise, what exactly does the 47 denominator count,
  and what dedup counting rule should a leader apply first? Done-when:
  evidence table with row ids + timestamps and snapshot/freeze times,
  >= 5 dated sources, ranked conclusion whose first item is do-first;
  only this one studies file added.
- BEST: reuse-after-audit, research only the gap. Dedup-by-row-id already
  exists three times in-tree (`burst/supervisor.py:74-83` hub read dedup;
  `studies/hub-snapshot-fidelity-1210.md` alias fixture;
  `studies/board-sync-export-1210.md:162-164` export dedup), and the
  cross-row unit rule is settled (`studies/duplicate-race-outcomes-1210.md:141`:
  dedupe by row id, never by deliverable). The unresearched gap is the
  cross-wave one: a row carrying two wave labels, and a combined
  denominator quoted without its set sizes or overlap.
- DATA: (a) in-tree, read live 2026-12-11: the dual label on
  `t_26121102462067bbfa` (`tests/test_fill24_mirror_absence_1210.py:1,103-104`),
  its round-2 commit (`studies/fix-wave-triage-1210.md:166`), the 47
  freeze categories (`tests/test_wave_0424_composition_1210.py:234-238`,
  `tests/test_missed_wave_accounting_1210.py:170`), and the predecessor
  dual-label case (`tests/test_ready_todo_second_case_1210.py:137-139`);
  (b) brief-supplied, labelled everywhere: both-sets membership, the
  47-union phrasing, and LANDED 05:27:33Z on 2026-12-11 — a grep for
  `05:27:33` over `studies/` + `tests/` measured 2026-12-11 returns zero
  hits, and no board database is in this clone
  (`studies/fix-wave-triage-1210.md:38-40`), so hub lists are not
  reconstructable here. Derived arithmetic is labelled (D) and was
  recomputed with stdlib datetime/percent arithmetic this session.
  `tools/test_study_door.py` does not exist in this clone (measured
  2026-12-11: `tools/` holds only `study_freshness_check.py`), so this
  note rides in the file per fleet precedent and that door is not
  claimed to pass.
- PLAN: (1) stand-down check above; (2) tabulate in-tree vs brief-supplied
  evidence with clocks named; (3) bound the union arithmetic under every
  reading the in-tree sizes allow, never resolving it by invention;
  (4) rank leader counting rules on criteria stated before scoring;
  (5) run the brief CHECK, the freshness tool, and the full suite via
  the checker sub-agent; (6) commit only this file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overlap-row-accounting-1210.md`
  >= 5; >= 5 dated sources in-threshold (freshness exit 0); evidence
  table carries row ids + timestamps with freeze times and provenance
  labels; ranked rule with a named do-first item; full suite green;
  `git status` shows only the round-2 test carrier added by this row
  (opencode.json reverted, not committed).

## Question

When a leader reports a combined cohort total — here the fill23+fill24
denominator 47 used for the 2026-12-11 waves — what does that number
count when one row appears in both sets? This seat holds the concrete
case: row `t_26121102462067bbfa` (git45) is labelled fill23 in its own
landed carrier text and carries the fill24 study slug, is brief-stated
to sit in both sets, and is brief-stated to have LANDED at
2026-12-11T05:27:33Z after the 04:44:50Z freeze. How do overlaps like
this arise, is 47 the union or the naive sum, and what should a leader
do first so the next combined total cannot double-count?

## Prior work read first

1. `tests/test_fill24_mirror_absence_1210.py:1,103-104` — this row's own
   carrier: docstring "fill24 mirror absence study (row
   `t_26121102462067bbfa`, git45)"; body "Row: `t_26121102462067bbfa`
   (SL-GOAL fill23, cycle58 replacements). Slug:
   `fill24-mirror-absence-1210`, seat git45." One row, both wave labels,
   in-tree.
2. `tests/test_ready_todo_second_case_1210.py:137-139` — precedent:
   predecessor row `t_26121102454983b521` "self-labelled fill23 cycle58;
   the fill12 brief calls it fill24 — both labels recorded, not resolved
   by invention." A second dual-label case, with the house handling.
3. `studies/fix-wave-triage-1210.md:32,61-62,131,166` — cycle61 anchors:
   READY-any 23/23 each (reader, brief-supplied), 39/47 FIXed (checker,
   brief-supplied), and this row's round-2 commit `b470db0` at
   2026-12-11T03:26:08Z, not in HEAD at its 04:55:32Z scan.
4. `tests/test_wave_0424_composition_1210.py:234-238,298-303` — cycle64
   freeze at 2026-12-11T04:44:50Z: LANDED 16 / READY-after-FIX 0 /
   FIX-last 26 / HELP-blocked 5 of 47, with the 16 independently
   recomputed from git as distinct commits (fill23 11 + fill24 5).
5. `tests/test_missed_wave_accounting_1210.py:170,269-274` — same freeze
   (16+26+5 = 47 closes) and the ranked freeze method requiring row-id
   units, deduped, with overlaps becoming double-counts only if dedupe
   is skipped.
6. `studies/hub-snapshot-fidelity-1210.md:56-58,74-84` — within one read:
   the hub answers `status=open` with todo rows too; naive concatenation
   of per-status lists overcounts (fixture 4 vs 3); dedupe by id is not
   optional. Same remedy, different mechanism — kept separate below.
7. `studies/duplicate-race-outcomes-1210.md:140-142` — "dedupes
   re-listings by row id, never by deliverable" (`burst/supervisor.py`
   `Hub.rows`); the landed claim gate is per-row and blind cross-row.
8. `studies/board-sync-export-1210.md:162-164` — any export must dedup by
   source id "or the snapshot double-counts rows."

**Gap, stated once:** everything above dedups inside one read or one
export. Nothing prices the cross-wave case: a row filed under one wave
label and allocated under another, then counted by a leader summing two
wave lists. That gap is this study.

## Evidence

Provenance labels: **in-tree** = read in this clone 2026-12-11;
**brief** = stated in this row's fill17 brief (hub lists absent from
this clone); (D) = derived this session.

| # | Evidence (row id / artifact + at-time) | At-time (2026-12-11) | Provenance | What it proves |
|---|---|---|---|---|
| E1 | Row `t_26121102462067bbfa`, git45: labelled fill23, carries slug `fill24-mirror-absence-1210` | carrier text, read 2026-12-11 | in-tree (`tests/test_fill24_mirror_absence_1210.py:1,103-104`) | Dual label on one row id is proven in-tree, not inferred |
| E2 | Same row, round-2 commit `b470db0`, outside-FILES parser defect | 03:26:08Z | in-tree (`studies/fix-wave-triage-1210.md:166`) | The row was live through the FIX wave; no LANDED fact in-clone |
| E3 | Same row LANDED; wave-18 window 05:27:27Z-05:28:19Z | 05:27:33Z (6 s after window start, D) | brief only; grep `05:27:33` over `studies/`+`tests/` = 0 hits, measured 2026-12-11 | LANDED instant is brief-supplied; 7285 s (D) after E2's git committer clock — clocks differ, no lag claimed |
| E4 | Precedent row `t_26121102454983b521`: self-labelled fill23 cycle58, fill12 brief calls it fill24 | read 2026-12-11 | in-tree (`tests/test_ready_todo_second_case_1210.py:137-139`) | Second dual-label case; house handling is record-both, resolve-never |
| E5 | Freeze categories LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47; 16+0+26+5 = 47 (D) | freeze 04:44:50Z | brief categories + in-tree recomputation (`tests/test_wave_0424_composition_1210.py:234-238`) | Denominator 47 is brief-stated; categories close arithmetically |
| E6 | Landed-by-tag recomputation: fill23 11 + fill24 5 = 16 distinct git commits | by freeze 04:44:50Z | in-tree (`tests/test_wave_0424_composition_1210.py:296`) | The 16 numerator is distinct-row units (git commits), whatever the denominator is |
| E7 | READY-any 23/23 each on both claimed sets; 39/47 FIXed | pre-wave; FIX wave 03:12:28Z-03:34:39Z | brief (`studies/fix-wave-triage-1210.md:32,61-62`) | READY-any counts are not set sizes; 23+23 = 46 (D) yields neither 47 nor a union by itself |
| E8 | fill23 goal title quotes "twenty-three studies"; fill24 wave is 0/24 mirrors at snapshot | 02:38:59Z snapshot for fill24 | in-tree (`tests/test_fix_to_land_journey_1210.py:48-50`; `tests/test_fill24_mirror_absence_1210.py:140-149`) | In-tree sizes: 23 (studies, title) and 24 (rows, mirror census) — different units, see Findings |
| E9 | Within-read alias: `status=open` also returns todo rows; `Hub.rows` dedupes by id (`burst/supervisor.py:74-83`); fixture naive 4 vs deduped 3 | read 2026-12-11 | in-tree (`studies/hub-snapshot-fidelity-1210.md:56-58`) | A second, separate double-count mechanism with the same remedy |
| E10 | No board data in clone: no `.db`/`.sqlite`/`.csv`, `.superleader/` gitignored | measured 2026-12-11 | in-tree (`studies/fix-wave-triage-1210.md:38-40`) | Hub row-id lists for fill23/fill24 are not reconstructable here; set sizes stay labelled |
| E11 | Landed commit `82d9db3` for `t_26121102462067bbfa`, subject "SL-GOAL study fill24 mirror absence feeder [fill23]" (agent git45) | git committer 00:22:16-05:00 = 05:22:16Z | in-tree commit; hub LANDED 05:27:33Z brief-supplied (E3); join +317 s (D) | The dual tag sits in the landed commit subject itself; the +317 s join sits inside the measured +135 s..+432 s per-wave offset range, so brief hub time and git commit join consistently |

## The arithmetic, bounded — not resolved

Inclusion-exclusion (proven math, 1840s set identity, not counted as a
dated source): |A ∪ B| = |A| + |B| − |A ∩ B|. The brief asserts
|A ∩ B| >= 1 for this row and calls 47 the deduped union. Every reading
the in-tree evidence allows:

| Variant | \|fill23\| | \|fill24\| | Overlap | Union (D) | Sum (D) | Reading of "47" |
|---|---:|---:|---:|---:|---:|---|
| V-S (sum) | 23 | 24 | 1 | 46 | 47 | 47 = naive sum; both in-tree sizes taken at face value (E8) |
| V-U (union) | 24 | 24 | 1 | 47 | 48 | 47 = deduped union, as the brief states; needs a 24th fill23 row the title's "twenty-three studies" does not name |
| V-Z (zero) | 23 | 24 | 0 | 47 | 47 | 47 = union = sum; needs "counted in BOTH" to mean dual-labelled, not double-counted — against the brief's wording |

What is proven: overlap >= 1 as a label fact (E1, E4); fill24 = 24 rows
(E8 mirror census); denominator 47 and its closing categories (E5).
What is not provable in this clone: |fill23| as a row count (E8's title
counts studies, E10: the id list is hub-side) and therefore whether 47
is the union or the sum. The union is bounded to {46, 47} (D) under
V-S/V-U. One row of denominator error is 1/47 = 2.13% (D) of the quoted
total, and moves quoted rates at the second significant figure:
16/47 = 34.0% vs 16/46 = 34.8% (D), 39/47 = 83.0% vs a distinct-row
38/46 = 82.6% (D, if the dual row sits in both sets' FIX counts — a
conditional, labelled as such, not a claim).

## Findings

1. **Overlaps arise from dual-tagged briefs, proven twice.** A wave
   label lives in a brief's title ("SL-GOAL fill23, cycle58
   replacements", E1) while the seat's allocation and slug live in a
   later wave's brief (fill24 slug, E1; fill12 brief calling a fill23
   row fill24, E4). A leader who builds each wave's set by scraping its
   own brief lists the same row id in both sets — mechanically, with no
   seat error. The row id never changes; only the labels multiply. The
   landed commit subject carries the same dual tag in one line —
   "fill24 mirror absence feeder [fill23]" (`82d9db3`, E11) — a third
   in-tree instance.
2. **The 47 denominator's unit is unstated, and the two candidate units
   differ by exactly the overlap.** Under V-S the familiar rates
   ("16 of 47" at the freeze, "39 of 47" FIXed) divide distinct-row
   numerators (E6) by a per-set sum; under V-U they divide by the
   union. Both readings reproduce every in-tree number; only the
   hub-side id lists (absent, E10) separate them. Quoting 47 without
   set sizes, overlap, and freeze time is quoting a number whose unit
   the reader must guess.
3. **READY-any counts cannot settle it.** "23/23 each" (E7) counts rows
   that reached READY in each claimed set — a state count, not a set
   size. 23+23 = 46 (D) is consistent with V-S (fill24's 24th row never
   reached READY-any) and with V-U; it decides nothing, and citing it
   as a set size is the same unit error as Finding 2.
4. **Within-read aliasing is a different mechanism with the same fix.**
   The hub's `status=open` returning todo rows (E9) double-counts
   inside one list; dual-tagging double-counts across two lists.
   Conflating them hides the remedy: aliasing is fixed in code
   (`Hub.rows` already dedupes), dual-tagging is fixed only at
   counting time, by id-set union. Both are dedup-by-row-id; neither
   is dedup by slug, title, or deliverable — this row's two labels
   carry different slugs, so slug-dedup would keep both copies.
5. **The dual row's own journey is unaffected.** Nothing in E1-E3
   suggests the overlap harmed the row: it was FIXed as outside-FILES
   round 2 (E2), carried as a READY-PATCH test, and brief-stated LANDED
   in wave 18 (E3). The cost of an overlap is purely accounting: every
   combined rate, residue count, and seat-fill decision derived from
   the sum inherits the +1 error (2.13%, D) silently.

## Sources

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's carrier text — dual label fill23/fill24 on `t_26121102462067bbfa` | 2026-12-11 | tool (60d) | E1: the overlap case, in-tree |
| S2 | tool: FIX-wave triage — READY-any 23/23, 39/47, round-2 commit `b470db0` | 2026-12-11 | tool (60d) | E2/E7: wave anchors and their provenance |
| S3 | tool: 04:24 wave composition — freeze 04:44:50Z categories of 47, landed-by-tag 11+5 | 2026-12-11 | tool (60d) | E5/E6: denominator and distinct-row numerator |
| S4 | tool: missed-wave accounting — 16+26+5 = 47 closes; row-id-deduped ranked method | 2026-12-11 | tool (60d) | E5: closure check; winner method precedent |
| S5 | tool: hub snapshot fidelity — alias double-count fixture, per-seat deduped reads | 2026-12-10 | tool (60d) | E9: within-read mechanism and remedy |
| S6 | method: board sync/export — dedup by source id or the snapshot double-counts | 2026-12-10 | method (2y) | Prior work 8: export-side dedup rule |
| S7 | method: duplicate-race outcomes — dedupe by row id, never by deliverable | 2026-12-10 | method (2y) | Finding 4: the counting unit |
| S8 | tool: ready-todo second case — dual-label precedent, both labels recorded | 2026-12-11 | tool (60d) | E4: second case and house handling |

Dated tally: 8 sources (S1-S8), all inside their age classes at the
2026-12-11 reference date. Inclusion-exclusion is proven math above,
named and excluded from this count.

## Ranked leader dedup counting rule (criteria stated before scoring)

Scored 1-5 (5 best): W1 cannot double-count (0.35); W2 auditable —
a second reader can recompute from published ids (0.25); W3 usable at
the freeze clock with no new build (0.20); W4 prevents the next overlap
at source (0.20).

| Option | W1 0.35 | W2 0.25 | W3 0.20 | W4 0.20 | Weighted |
|---|---|---|---|---|---|
| A. Union by row id, published: list each set's ids + the intersection; quote \|A ∪ B\| = \|A\|+\|B\|−\|A∩B\| with freeze time | 5 | 5 | 4 | 5 | **4.80** |
| D. Per-set denominators only: never quote a combined total; report each wave's rate on its own size | 4 | 4 | 5 | 5 | **4.40** |
| B. One primary wave tag per row at filing; later wave mentions recorded as aliases, not membership | 5 | 3 | 3 | 5 | **4.10** |
| E. Naive sum of set sizes as the combined denominator (disqualified) | 1 | 1 | 5 | 5 | **2.60** |
| F. Dedup by slug/title/deliverable instead of row id (disqualified) | 2 | 2 | 4 | 2 | **2.40** |

**Winner: A — DO THIS FIRST.** Before quoting any combined cohort
total, the leader publishes the two id lists and their intersection
and quotes the union with its set sizes, overlap, and freeze time —
e.g. "fill23 24 + fill24 24 − overlap 1 = union 47 at 04:44:50Z" (sizes
illustrative of the form, not asserted; the form is the rule). A is
the only option that makes the next overlap visible instead of silent:
the intersection line names the dual row (here
`t_26121102462067bbfa`) at counting time, when it costs one line,
instead of in a later seat's forensics. D is the fallback when id
lists cannot be produced at freeze time — honest, but it abandons the
combined rate leaders actually quote. B is the prevention worth doing
at filing (record both labels, per E4's house handling), but it does
not repair totals already quoted from summed lists. E is the studied
failure (Finding 2); F fails on this very row, whose two labels carry
different slugs (E1, Finding 4).

### Winner recipe, in order

1. **Publish ids before totals.** At each freeze, write per-set row-id
   lists; the combined denominator is the union size, computed by
   inclusion-exclusion, quoted with set sizes, overlap count, and the
   freeze instant on the same line.
2. **Name the intersection.** List every row id in more than one set
   explicitly (dual-tagged briefs are expected, Findings 1/4 — record
   both labels, resolve neither). An overlap on the page is auditable;
   an overlap inside a sum is not.
3. **Keep numerators in the same unit.** Landed/FIX/READY counts for a
   combined rate must be distinct-row counts over the union (E6's
   git-recomputed 16 is the model), never per-set sums.
4. **Fallback:** if id lists are unavailable at the freeze clock, quote
   per-set rates only (option D) and mark the combined total
   "sum, not union — overlap unknown, bound ±overlap" rather than a
   bare number.
5. **Prevention at filing:** assign each row one primary wave tag;
   other wave briefs cite it as an alias (E4 handling), so future sets
   built from briefs are disjoint by construction.

### First executable step (follow-up builder row)

Create `tests/test_overlap_union_accounting_1210.py` (red first): fake
sets A (ids a1..a23 plus shared `t_26121102462067bbfa`) and B (ids
b1..b23 plus the same shared id) asserting the helper reports union 47,
sum 48, overlap 1, and refuses to emit a bare combined total without
the intersection list; plus the V-S fixture (23 + 24, overlap 1 ->
union 46) proving the helper distinguishes sum from union instead of
printing 47 for both. Check:
`python3 -m pytest tests/test_overlap_union_accounting_1210.py -q`
green, then the full suite. No production code is changed by this
study row; the leader-side recipe above applies at the next freeze
with no build.

## Risks and open questions

- V-S vs V-U is undecidable in this clone (E10): the fill23 row-id list
  is hub-side. If the brief's "47-union" is authoritative, V-U holds
  and the fill23 title's "twenty-three studies" (E8) is not a row-set
  size — the study states the bound {46, 47} (D) and does not pick.
- E3's LANDED instant and both-sets membership are brief-supplied;
  hub notes would retire both. The counting rule (winner A) is
  independent of either: it is correct under V-S, V-U, and V-Z.
- The conditional distinct-row FIX count (38, Finding 2 arithmetic)
  assumes the dual row sits in both sets' FIX tallies; its per-set
  FIX texts are not in this clone, so it is labelled conditional.
- Whether other rows beyond this one sit in both sets is not knowable
  here; the winner's intersection line exists to answer exactly that
  at the next freeze.

## FILES

studies/overlap-row-accounting-1210.md (new)

## Check line

CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overlap-row-accounting-1210.md` (>= 5 required)
CHECK: `python3 tools/study_freshness_check.py studies/overlap-row-accounting-1210.md` (exit 0)
CHECK: `python3 -m pytest -q` (full suite green)
Round-2 carrier: measured counts (temp-applied brief CHECK, freshness,
suite) are recorded in the docstring RESULTS of
`tests/test_overlap_row_accounting_1210.py` on this branch.'''

# --- END studies/overlap-row-accounting-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Ranked", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10"):
        assert dated in sources, dated


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_tokens_present():
    for tok in ("t_26121102462067bbfa", "t_261211053219c2ed98",
                "05:27:33Z", "04:44:50Z", "03:26:08Z",
                "t_26121102454983b521", "82d9db3", "round-1 FIX answered"):
        assert tok in STUDY_TEXT, tok


def test_union_arithmetic_and_rates_recomputed():
    """Inclusion-exclusion variants and quoted rates, recomputed."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
    assert (t("2026-12-11T05:27:33Z") - t("2026-12-11T03:26:08Z")).total_seconds() == 7285
    assert (t("2026-12-11T05:27:33Z") - t("2026-12-11T05:22:16Z")).total_seconds() == 317
    assert (23, 24, 1) and 23 + 24 - 1 == 46          # V-S union
    assert 24 + 24 - 1 == 47                          # V-U union
    assert 16 + 0 + 26 + 5 == 47                      # freeze categories close
    assert round(16 / 47 * 100, 1) == 34.0
    assert round(16 / 46 * 100, 1) == 34.8
    assert round(39 / 47 * 100, 1) == 83.0
    assert round(38 / 46 * 100, 1) == 82.6
    assert round(1 / 47 * 100, 2) == 2.13
    for tok in ("7285 s", "317 s", "34.0%", "34.8%", "83.0%", "82.6%", "2.13%",
                "|A ∪ B| = |A| + |B| − |A ∩ B|"):
        assert tok in STUDY_TEXT, tok


def test_ranked_weights_recomputed_and_winner_first():
    weights = {"A": (5, 5, 4, 5), "D": (4, 4, 5, 5), "B": (5, 3, 3, 5),
               "E": (1, 1, 5, 5), "F": (2, 2, 4, 2)}
    totals = {"A": 4.80, "D": 4.40, "B": 4.10, "E": 2.60, "F": 2.40}
    for name, v in weights.items():
        got = round(v[0] * 0.35 + v[1] * 0.25 + v[2] * 0.20 + v[3] * 0.20, 2)
        assert got == totals[name], (name, got)
        assert "**%.2f**" % totals[name] in STUDY_TEXT or "%.2f" % totals[name] in STUDY_TEXT
    assert "Winner: A — DO THIS FIRST" in STUDY_TEXT
    assert "## FILES\n\nstudies/overlap-row-accounting-1210.md (new)" in STUDY_TEXT


def test_round1_readypatch_scope_note_present():
    """Round-1 FIX answered in the study text itself (red on round-1 text)."""
    assert "round-1 FIX" in STUDY_TEXT
    assert "b51b1e4" in STUDY_TEXT
    assert "test_overlap_row_accounting_1210" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], bullet -> ['git45'], plain -> path."""
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git45 -> studies/overlap-row-accounting-1210.md\n") == ["git45"]
    assert files_of("## Allocation\n- git45 -> studies/overlap-row-accounting-1210.md\n") == []
    assert files_of("## FILES\nstudies/overlap-row-accounting-1210.md (new)\n") == [
        "studies/overlap-row-accounting-1210.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
