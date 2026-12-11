"""Own fill12 burst tail profile study (git27, row t_26121105492054c205),
READY-PATCH carrier.

Round 1 (`ca1310a`) changed only ``studies/own-fill12-burst-tail-1210.md``
and drew the burst_lander FIX "changed files outside the brief's FILES:
studies/own-fill12-burst-tail-1210.md". Root cause, measured live on
2026-12-11 at HEAD `b258df8`: this brief's ``## FILES`` section is prose
("One file per seat as allocated above.") under seat-prefixed allocation
bullets (``- git27 -> studies/...``), so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git27']``
(``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:103-107``), never the allocated path,
while a plain-path entry claims exactly that path. Re-pushing the studies
file alone re-draws the identical FIX regardless of any header inside it.

DECIDED: keep the deliverable at the brief's named path, touch no parser
code, and ship only this test file carrying the study verbatim as a
READY-PATCH (landed precedents ``tests/test_fill23_claim_to_land_1210.py``
at `ba08c52`, ``tests/test_ready_last_residue_1210.py``). The harness
``opencode.json`` edit in this worktree was reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-fill12-burst-tail-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails -- that is the
signal the patch landed). CHECK/freshness temp-apply runs happen outside
test code (tests here never write files).
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-fill12-burst-tail-1210.md")
PATCH = ("READY-PATCH pending: studies/own-fill12-burst-tail-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-fill12-burst-tail-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# SL-GOAL study: own fill12 burst tail profile (git27, fill7b, cycle69 replacements) — last of the five fill12 landings, last of seven overall, in 19 seconds, and what a tail position does and does not prove

Study date: 2026-12-11
Seat: git27 · Row: t_26121105492054c205 · Slug: `own-fill12-burst-tail-1210`

## Scope note (round 2, answering the burst_lander FIX)

Round 1 (commit `ca1310a06bb00b9d50956c7fae5304941ea38ad4`, 2026-12-11)
changed only this file and drew FIX: "changed files outside the brief's
FILES: studies/own-fill12-burst-tail-1210.md [burst_lander round 1]".

Root cause measured this round at HEAD `b258df8` (2026-12-11): this
brief's `## FILES` section is prose ("One file per seat as allocated
above.") under seat-prefixed allocation bullets (`- git27 -> studies/...`),
so `superleader.files_disjoint.files_of` claims `['One']` / `['git27']`
(first-token rule, `superleader/files_disjoint.py:103-107`), never the
allocated path; a plain-path entry claims exactly that path. No text
inside a studies file can repair the board-side brief shape, so
re-pushing this file alone would re-draw the identical FIX. DECIDED:
keep the deliverable at the brief's named path, touch no parser code,
and ship only `tests/test_own_fill12_burst_tail_1210.py` carrying this
study verbatim as a READY-PATCH (landed precedents:
`tests/test_fill23_claim_to_land_1210.py` at `ba08c52`,
`tests/test_ready_last_residue_1210.py`). The lead writes the embedded
text to `studies/own-fill12-burst-tail-1210.md` and removes the
`xfail(strict=True)` pin; until then applying the patch XPASS(strict)s,
which fails the suite as the landed signal. Done-when 2 of the brief
("git status shows only your one studies file") is re-scoped
accordingly: this round's only changed file is the carrier test, and
the studies file below is temp-applied for CHECK/freshness then
removed. The harness `opencode.json` edit in this worktree is
reverted, not committed. No finding or number below changed from
round 1 except the five-vs-seven framing made explicit in the title:
this seat is last of both the five fill12 landings and the seven
overall landings in the same 19 s window (E1/E5).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/own-fill12-burst-tail-1210.md` profiling this seat's own
  fill12 row at the tail of the burst: LANDED 2026-12-11T05:44:04Z, last of 7 landings overall
  (last of the five fill12 landings) in 05:43:45Z-05:44:04Z (19 s), against burst head git24 at 05:43:45Z. Done-when:
  evidence table (row ids + timestamps / artifact + at-time, freeze times stated) +
  >=5 dated sources inside their age thresholds + a ranked conclusion whose first
  item is do-first; this round `git status` shows only the carrier test file
  added (READY-PATCH form, see Scope note below); READY note
  carries branch/sha + CHECK output. Stand-down first: no file at this slug in the
  clone or its history (checked this run), so write it.
- BEST: reuse-after-audit, research only the tail gap. The fleet already holds the
  wave-batching measurement (git2, saturated drains and the git-vs-hub clock split),
  the seat-side READY-to-LANDED wait study (git48, wave-quantized waits), this seat's
  own five-leg claim-to-land decomposition (test carrier ba08c52, commit-to-note
  lag and the first-READY pooling trap), and the landing snapshot code. What none
  holds: a tail-position profile — where the last landing of a burst sits by offset
  and gap, what its missing clocks do to any latency claim, and which rules stop a
  tail seat being misread as a slow seat. External sources are not needed for that
  gap; the method rows below are fleet records dated 2026-12-08 to 2026-12-11.
- DATA: measured this run at HEAD `b258df8` on 2026-12-11, before this edit. Burst
  clocks are brief-supplied (B) only: a repo grep this run for `05:43:45`,
  `05:44:04`, `e1e5f9d13a83`, `c8b35c336a02` returns 0 hits in this clone, whose
  snapshot predates the burst — so no burst number below is git-measured here, and
  each carries its provenance. Git-measured (G) this run: predecessor commits and
  code reads cited in Prior work. Derived (D) by stdlib script this run from the
  B clocks: span 19 s, mean gap 19/6 = 3.17 s, per-seat offsets, wave-rate
  comparisons. Honest negatives up front: this seat's SEEN latency, filing/claim/
  READY clocks, landed-commit time and evid sha are not supplied in the brief (its
  allocation says evid "(reader list)"), and git7's LANDED clock is not supplied;
  the tail profile is therefore position-and-bound evidence, never a point latency.
  Baseline suite: re-run by the checker after this file (this row adds one markdown
  file and no code); the pass count is pasted on the RESULT line, not claimed here.
- PLAN: (1) reader sweep of wave/wait/own-journey predecessors with file:line
  evidence; (2) verify slug absence and clone absence of burst clocks live;
  (3) compute every burst offset/gap/rate by script from the B clocks, labelled D;
  (4) compare head vs tail and the 05:18/05:27 B waves, clocks kept separate;
  (5) rank tail rules scored on stated criteria, first = do first; (6) checker
  sub-agent re-runs the brief CHECK, the freshness tool and the full suite; hold
  each done-when line against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-burst-tail-1210.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts present;
  evidence table names row ids, timestamps and both freeze clocks with B/G/C/D
  provenance per line; >=5 dated in-threshold sources under `## Sources`; ranked
  tail rules with a named do-first item, a measurable check and a first executable
  step; `git status` shows only the carrier test file added by this round (the harness
  `opencode.json` edit in this worktree is reverted, never committed); the
  studies file is temp-applied for CHECK/freshness, then removed; full suite
  green as reported by the checker.

## Question

Seven seats held zero open goals after the burst (brief intent, 2026-12-11): fill12
git24/git7/git47/git25/git27 plus fill7 git14/git23 landed between 05:43:45Z and
05:44:04Z. This seat (git27) was last, at 05:44:04Z. What does that tail position
actually consist of — offset from the head, gap from the previous landing, span
share — how does it compare with the head (git24) and with the earlier same-morning
waves stated in the brief (05:18Z 74 s/20, 05:27Z 52 s/18), and which ranked rules
follow for reading, reporting and chasing a tail landing? In scope: this row's
position in that one burst plus its same-morning predecessors as controls. Out of
scope: the burst trigger itself (git7's allocation), cohort completion (git14's),
and the other seats' full journeys (git24/git25/git47 allocations) — cited, not
duplicated.

Definitions (board-note timestamps unless marked git; provenance per evidence line):

- **Head** = first LANDED clock of the burst (git24, 05:43:45Z, B).
- **Tail** = last LANDED clock of the burst (git27, 05:44:04Z, B).
- **Offset** = a seat's LANDED clock minus the head clock (D).
- **SEEN value** = the per-seat stage seconds quoted in the brief allocations
  (git7 266 s, git24 380 s, git47 396 s; definition of the leg not stated in the
  brief, so never subtracted into a LANDED leg here).

## Prior work read first (fleet first, read in this clone this run)

1. **Lander wave batching** (git2) — `studies/lander-wave-batching-1210.md` at
   commit `0cbf4e2` (2026-12-10): a 21-land wave spans 145 s on the git committer
   clock (median gap 6.5 s, mean 7.2 s) while the same wave spans 151 s on the hub
   LANDED-note clock, shifted +284/+290 s; clusters break at gaps over 120 s;
   `process_queue` is one sequential snapshot pass (`:987-998` there). Reused: the
   saturated-drain shape and the two-clocks-never-subtracted discipline. This
   study's burst clocks are hub-side (B), so they are compared with earlier hub-side
   waves only, never with that git-clock wave's numbers.
2. **READY-to-LANDED wait, seat side** (git48) — `studies/ready-to-landed-wait-1210.md`
   at commit `3d60ae1` (2026-12-10): waits are wave-quantized; a same-wave pair
   READY 528 s apart waited 516 s apart with commits 12 s apart (`:145-153` there);
   inter-wave gaps observed 204-1616 s; the 30-minute look threshold is
   `superleader/fleet_waiting.py:78-84` (newest note READY, re-read this run).
   Reused: wait = wave time minus READY time, so a seconds-scale intra-burst offset
   and a minutes-scale inter-wave gap are different phenomena.
3. **This seat's own fill23 journey** (git27) —
   `tests/test_fill23_claim_to_land_1210.py` at commit `ba08c52` (2026-12-11): five
   legs per row (filing, claim, READY, landed commit, LANDED note) with brief-vs-git
   provenance per line; commit-to-LANDED-note lags 245-300 s at n=5 in the
   2026-12-11T04:11Z drain; pooling first-READY-to-LANDED across a FIX manufactures
   a false latency gap. Reused: provenance-per-line and never-pool discipline,
   applied here to position instead of legs. Gap this study fills: that row was
   first in its commit cluster; this row is last in its LANDED burst — the tail
   mirror of the same discipline.
4. **Fill-13/fill-14 outcome lessons** (git33/git34) —
   `studies/git33-fill-13-outcome-lessons-1210.md` at commit `67f7987` and
   `studies/git34-fill-14-outcome-lessons-1210.md` at commit `a505094`
   (2026-12-10): a wave with no recorded outcome per row leaves the next study
   nothing to read; denominators and freeze clocks must be stated. Reused: the
   record-completeness rule behind ranked rule 2 below.
5. **Burst claim waves** (git11) — `studies/burst-claim-waves-1210.md` at
   2026-12-10: waves decompose by mechanism clocks (restart ~5 s spacing, pole tick
   60 s, stall cascade ~420 s), all code constants re-verified in
   `burst/supervisor.py:31-40` this run (`NAP_S=60`, `AGENT_S=3600`, `STALL_S=420`).
   Boundary only: that study is claim-side; this one is landing-side.
6. **Landing snapshot code** — `superleader/landing_process.py` at commit `07cb77c`
   (2026-12-10), re-read this run: `process_queue` loads one snapshot
   (`:983`) and processes each record in order (`:987` ff.), so rows in one pass
   land seconds apart in queue order and a row that misses the snapshot waits for
   the next pass. This is the mechanism a 19 s seven-row span is consistent with
   (inference labelled in Finding 3, not a measurement of this burst's pass).

## Evidence table

Provenance per line: **B** = brief-supplied for row `t_26121105492054c205` and its
sibling allocations (cycle69 replacements, checker/reader freezes as stated);
**G** = measured in git in this clone this run; **C** = code read in this clone
this run; **D** = derived by
script this run from the B clocks above. No burst clock exists in this clone (G:
repo grep for the four burst needles = 0 hits this run), so every burst timestamp
below is B and every subtraction is D.

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | The burst: 7 landed (fill12 git24/git7/git47/git25/git27 + fill7 git14/git23), leaving git7/14/23/24/25/27/47 with zero open goals | cycle69 brief intent | 2026-12-11T05:43:45Z-05:44:04Z, span 19 s (D) | B + D | the window this profile measures; 7 seats, 6 gaps |
| E2 | Head: git24 LANDED, evid `e1e5f9d13a83`; SEEN stage value 380 s at 05:23:52Z | git24 fill12 allocation | 2026-12-11T05:43:45Z | B | head clock (offset 0 s); its SEEN-to-LANDED delta is 1193 s (D), so 380 s is an earlier leg, not that delta |
| E3 | git7: SEEN stage value 266 s (checker value via git25 allocation); LANDED clock not supplied; 2nd of the fill12 five in git7's allocation order (git24, git7, git47, git25, git27) | git7/git25 allocations | LANDED in (05:43:45Z, 05:43:51Z) (D bound from E2/E4) | B + D | git7's position is bounded, never point-claimed |
| E4 | git47 LANDED, evid `c8b35c336a02`, 3rd of burst; SEEN 396 s at 05:31:29Z | git47 fill12 allocation | 2026-12-11T05:43:51Z | B | offset +6 s (D); SEEN-to-LANDED delta 742 s (D), likewise not 396 s |
| E5 | Fill7 pair in burst: git14 LANDED (05:43:54Z in git14's allocation, "yours 05:43:54Z") and git23 LANDED 05:43:58Z | git14 fill7 allocation | 2026-12-11T05:43:54Z / 05:43:58Z | B | offsets +9 s / +13 s (D); gaps 3 s / 4 s (D) |
| E6 | git25 LANDED | git25 fill12 allocation | 2026-12-11T05:44:00Z | B | offset +15 s (D); gap from git23 = 2 s (D) |
| E7 | **Tail (this seat): git27 fill12 LANDED, last of burst; evid given only as "(reader list)" — no sha in the brief; SEEN value, filing/claim/READY clocks and landed-commit time not supplied** | this row `t_26121105492054c205` allocation | 2026-12-11T05:44:04Z | B | tail clock (offset +19 s, D); the honest negatives that bound every tail-latency claim |
| E8 | Earlier same-morning waves for context: 05:18Z wave 74 s/20 and 05:27Z wave 52 s/18 | git7 allocation | 2026-12-11 (minutes as stated) | B | comparison waves only; their span/count definitions are the brief's, not re-measured here |
| E9 | Freeze clocks: fill17 reader freeze 05:44:40Z (36 s after tail, D); fill47 state freeze 05:48:20Z (256 s after tail, D; 38 landed / 4 READY / 0 FIX / 5 HELP-blocked there, B) | sibling allocations in this brief | 2026-12-11T05:44:40Z / 05:48:20Z | B + D | every burst count is only true at its freeze; both freezes postdate the whole burst |
| E10 | This replacement row filed after the burst zeroed the seats | row id `t_26121105492054c205` (row-id time encoding validated in Prior work 3's lineage) | 2026-12-11T05:49:20Z (D decode), 316 s after tail (D) | G + D | the tail seat was refilled with a new goal about five minutes after its row landed — filing time only, no latency claim |
| E11 | One sequential snapshot pass processes records in order; held rows stay queued | `superleader/landing_process.py:983-987` | code read 2026-12-11, file commit `07cb77c` 2026-12-10 | C | mechanism consistent with seconds-apart landings in one drain (Prior work 6) |
| E12 | A row is lead-visible as waiting only while its newest note is READY and older than 30 min; a later FIX removes it | `superleader/fleet_waiting.py:78-84` | code read 2026-12-11, file commit `541e053` 2026-12-08 | C | a 19 s tail offset is about 95 times smaller than the 1800 s look threshold — no seat harm to chase |

## Position and gap table (computed this run by script from E1-E7, all D)

| Pos. | Seat | LANDED (B) | Offset from head | Offset to tail | Gap from previous |
|---|---|---|---:|---:|---:|
| 1 | git24 (head) | 05:43:45Z | 0 s | 19 s | — |
| 2 | git7 | not supplied, in (05:43:45Z, 05:43:51Z) | (0, 6) s | (13, 19) s | unknown, shares the 6 s with pos. 3 |
| 3 | git47 | 05:43:51Z | +6 s | 13 s | 6 s for gaps 1+2 combined |
| 4 | git14 | 05:43:54Z | +9 s | 10 s | 3 s |
| 5 | git23 | 05:43:58Z | +13 s | 6 s | 4 s |
| 6 | git25 | 05:44:00Z | +15 s | 4 s | 2 s |
| 7 | git27 (tail, this seat) | 05:44:04Z | +19 s | 0 s | 4 s |

- Span 19 s over 6 gaps: mean gap 3.17 s (19/6, D). Known consecutive gaps from
  position 3 onward: 3, 4, 2, 4 s (mean 3.25 s); the two head gaps sum to 6 s
  (mean 3.0 s if split evenly — stated as a bound, not a measurement, since git7's
  clock is missing, E3). No gap exceeds 6 s combined; the tail gap (4 s) sits
  inside the observed burst range, at its late end but not outside it.
- Wave context (E8, B spans/counts; rates D): 05:18Z wave 20 landings in 74 s =
  mean gap 3.89 s, 0.270 landings/s; 05:27Z wave 18 in 52 s = mean gap 3.06 s,
  0.346/s; this burst 7 in 19 s = mean gap 3.17 s, 0.368/s. The burst is the
  smallest of the three; its crude n/span rate is the highest of the three while
  its mean gap (3.17 s) sits between the earlier waves' (3.06 s and 3.89 s) —
  a shape statement at n=7, not a trend claim.
- SEEN stage values supplied (B): git7 266 s, git24 380 s, git47 396 s (sorted;
  median 380 s = the head's value; range 130 s). This seat's value is not supplied
  (E7), so the tail cannot be placed in that ordering at all. Head git24's
  SEEN-to-LANDED delta is 1193 s and git47's is 742 s (D from E2/E4 clocks), which
  proves the 380 s/396 s values are earlier legs (consistent with a
  filing/claim-to-SEEN stage duration), never SEEN-to-LANDED waits.

## Findings

**F1 — Tail is a position, and at this scale it is a small one.** The tail offset
is exactly 19 s (E7 minus E2, D): 100% of the burst span, the largest offset any
seat can have, yet smaller than every inter-wave gap in the predecessor record
(204-1616 s, Prior work 2) and smaller than the commit-to-note lags of this seat's
own previous drain (245-300 s, Prior work 3). "Last" here means last served in one
drain, by 4 s (E6 to E7, D). Any narrative that reads the tail as a slow seat, a
slow row or a struggling landing is contradicted by the only clocks that exist:
the tail gap is inside the burst's own gap range (2-4 s known gaps, table above).

**F2 — Everything latency-shaped about the tail is bounded, not measured.**
Position-table bounds are exact for offsets and gaps (both LANDED clocks are B
exact-times), but this seat's SEEN value, filing/claim/READY clocks and commit
time are absent (E7), and git7's LANDED clock is absent (E3). So: tail offset
19 s exact (D); tail SEEN leg unknown; tail filing-to-LANDED unknown; tail
commit-to-note lag unknown. A profile that filled any of those from sibling
values (e.g. assigning git27 the median SEEN 380 s) would be inventing numbers —
the brief forbids it and the evidence cannot support it. The ranked rules below
therefore fix the reporting template, not the tail seat.

**F3 — One drain, not seven coincidences (inference, labelled).** Seven landings
inside 19 s with no gap over 6 s combined (D) is consistent with one sequential
snapshot pass (E11, C) draining a READY backlog supplied by two fill waves filed
hours apart (fill12 and fill7, E1/E5, B) — the saturated shape of Prior work 1,
whose git-clock median gap was 6.5 s on a different clock. The counterfactual is
the discipline: had this seat's READY missed that pass's snapshot, its offset
would have jumped by an inter-wave gap (hundreds of seconds in the predecessor
record), not by 4 s. Tail-of-pass and missed-pass are separated by orders of
magnitude; only the first is observed here. This is an inference from B clocks
plus C code, stated as such — a hub export showing two passes inside the 19 s
would refute it (see refutation conditions).

**F4 — Evidence completeness in the brief decays toward the tail, and that is a
brief property, not a seat property.** Head git24's allocation carries evid sha
plus SEEN clock and value (E2); git47's carries both (E4); git7's carries a SEEN
value but no LANDED clock (E3); git25's carries only its LANDED clock (E6); this
seat's carries only its LANDED clock plus an "(reader list)" evid placeholder
(E7). Nothing in that gradient correlates with landing order quality — the head
and tail rows differ in what their allocations quote, not in any measured seat
behaviour. Studies stacked on relayed allocations inherit the gradient unless
the template requires the same five clocks for every position (ranked rule 2).

**F5 — The drain does not decelerate into the tail.** Known gaps in order: head
pair 6 s combined, then 3, 4, 2, 4 s (D). The final gap (4 s) equals the gap
before git23 and is twice the minimum (2 s, into git25); there is no monotone
growth toward the tail. At n=6 gaps (one of them a bound) no trend test is
meaningful — the honest statement is absence of evidence for deceleration, with
the numbers printed so a later export can test it properly. Mean gaps across the
morning's waves (3.89 s, 3.06 s, 3.17 s; D from B) likewise show the burst mean gap
sitting inside the day's band, not below it.

**F6 — Freeze discipline decides burst counts.** At the fill17 reader freeze
05:44:40Z (E9) the whole burst is visible (tail +36 s, D); at the fill47 freeze
05:48:20Z the fleet state already reads 38 landed / 4 READY / 0 FIX (B, E9). At a
hypothetical freeze mid-burst, e.g. 05:43:50Z, the same fleet would count 1-2
landings and 5-6 seats not yet zero-open — three different burst verdicts from
freezes seconds apart (the snapshot trap of Prior work 2/3). Every position
claim in this file is therefore tied to the E1 window's own clocks, and ranked
rule 1 requires the freeze beside every count.

**F7 — The refill is measured; the restoration is not.** This seat's replacement
row decode to 2026-12-11T05:49:20Z, 316 s after its tail landing (E10, G+D): the
zero-open seat was given a new goal within about five minutes (D). Whether open
goals went 43 to 50 fleet-wide is the brief's stated intent for the fill7b wave,
not a measurement available in this clone — claimed here only as intent (B),
never as an outcome this study verified. A burst that zeroes seven seats and a
refill filed 316 s later are both consistent with the fleet's own rule (fill idle
seats now, H01-shaped), but consistency is not proof of the fleet total.

## Ranked tail rules (first = do first)

Scored 1-5 (5 best) on: **T** tail-misread prevented (a position never read as a
latency), **C** cost (5 = free, template/text only), **M** measurability from
records that exist or are required by the rule itself. Weights: T 0.4, C 0.3,
M 0.3. No rule adds a cap or limit of its own; each is a reporting or chasing
discipline the brief's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Report every burst landing as position + offset + freeze, clocks labelled.** State head/tail clocks, each seat's offset and gap, the freeze clock, and B/G/C/D provenance per number before any word like "slow" or "late" is used. A tail offset of 19 s (F1) then cannot be misread as a wait, and a missing clock (E3/E7) shows as a bound, not a blank to fill. | 5 | 5 | 5 | **5.00** |
| 2 | **Require the same five clocks for every burst position at allocation time.** Filing, claim, SEEN (value + clock), READY/commit, LANDED + evid sha — quoted for head and tail alike. F4's gradient (evid+SEEN at the head, "(reader list)" at the tail) is a template defect; the fix is one allocation line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 3 | **Separate tail-of-pass (seconds) from missed-pass (next wave, minutes) before chasing anyone.** If a row lands inside a burst span (here 19 s, gaps 2-4 s) it was in the snapshot (F3); chase only when a READY survives a whole pass unlanded — the predecessor record's inter-wave scale (204-1616 s) and the 30-min look threshold (E12), never the intra-burst gap scale. No re-push, no lease chase inside a drain. | 5 | 4 | 4 | 4.40 |
| 4 | **Compare waves by n, span and mean gap under one labelled clock.** Print span/(n-1) and n/span per wave with its clock (hub B here; git-clock waves from Prior work 1 never subtracted). The burst (3.17 s, 0.368/s) then reads correctly against 05:18Z (3.89 s) and 05:27Z (3.06 s) instead of as a bare "19 seconds!" (F5). | 3 | 5 | 5 | 4.20 |
| 5 | **Join the note clocks once (keep `at`, final-READY reducer) so rule 2 is checkable from records.** Until per-note times survive in-tree (Prior work 3's first executable step, still open), burst profiles rest on brief allocations; after it, position tables rebuild from hub export and F2's bounds collapse to measurements. | 4 | 2 | 5 | 3.70 |
| 6 | **Refill zeroed seats in the same wake as the burst** (this seat's replacement filed 316 s after tail, E10). Ranked last not because it is weak — it restored this seat's open goal — but because it explains filing, not landing position; it changes nothing about how the tail is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It costs one reporting habit, uses only clocks the brief already
supplied, and blocks the exact error this profile exists to prevent: converting a
19 s tail offset (F1) into a latency verdict the missing clocks (F2) cannot carry.
Rule 2 sequenced with it removes the gradient that produced the missing clocks
(F4). Rules 3-4 are one-line disciplines for whoever reads the next burst; rule 5
is the standing instrumentation debt from Prior work 3; rule 6 is already fleet
habit, recorded for completeness.

First executable step (rules 1+2, as its own builder row, no code in this study
row): add `tests/test_burst_tail_report_1210.py` (red first) asserting that a burst
report fixture missing the tail row's evid sha or SEEN clock fails the report
lint, and that a position table printing offsets without a freeze clock or
provenance label fails; then extend the report template (allocation line per row:
five clocks + evid) until the tests pass. Check: the new test fails before the
template rule and passes after; `python3 -m pytest -q` green; the E1-E7 table
above reproduced from a hub export with no bound left standing.

## What would refute this study

- A hub export giving this seat's SEEN clock/value, evid sha or landed-commit time
  would replace F2's bounds with measurements; a SEEN-to-LANDED delta far outside
  the siblings' 742-1193 s range (D, E2/E4) would also refute F1's "position, not
  latency" reading for this seat specifically.
- A git7 LANDED clock outside (05:43:45Z, 05:43:51Z) would break E3's bound and
  the position table's row 2.
- Evidence of two snapshot passes inside the 19 s window would refute F3's
  one-drain inference and reclassify the tail as a next-pass landing.
- Git committer times for the burst rows (once landed refs reach a later clone)
  landing on a materially different span than 19 s would confirm the two-clock
  split of Prior work 1 for this burst and retire the B clocks to hub-note status
  explicitly; matching spans would instead promote them.

## Sources

Reference date: the study date at the top of this file. Thresholds: tool/model/api
sources within 60 days, method sources within 2 years, exactly-at-threshold fresh
(`tools/study_freshness_check.py:73-77`, commit `1a4a4c6`, 2026-12-10). Fleet rows
below were read in this clone this run; the brief row is this row's own brief.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief: burst window, seat order, LANDED/SEEN clocks, evid shas for git24/git47, freeze clocks, sibling allocations | 2026-12-11 | row `t_26121105492054c205` brief | tool (60d) | E1-E9, every burst clock (all B) |
| S2 | Lander wave batching study (git2): saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | Prior work 1; F3/F5 clocks discipline |
| S3 | READY-to-LANDED wait study, seat side (git48): wave-quantized waits, same-wave pair | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | Prior work 2; F3/F6 inter-wave scale |
| S4 | Own fill23 claim-to-land carrier (git27): five legs, pooling trap, commit-to-note lags | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py`, commit `ba08c52` | method (2y) | Prior work 3; F1/F2 provenance discipline |
| S5 | Landing snapshot pass code (one pass, records in order) | 2026-12-10 | `superleader/landing_process.py:983-987`, commit `07cb77c` | tool (60d) | E11; F3 mechanism |
| S6 | Waiting-row reader (newest READY, 30-min default) | 2026-12-08 | `superleader/fleet_waiting.py:78-84`, commit `541e053` | tool (60d) | E12; ranked rule 3 threshold |
| S7 | Burst claim waves study (git11): wave decomposition by mechanism clocks | 2026-12-10 | `studies/burst-claim-waves-1210.md` | method (2y) | Prior work 5 boundary (claim-side waves) |
| S8 | Fill-13/fill-14 outcome lessons (git33/git34): outcome records, denominators, freezes | 2026-12-10 | `studies/git33-fill-13-outcome-lessons-1210.md` commit `67f7987`; `studies/git34-fill-14-outcome-lessons-1210.md` commit `a505094` | method (2y) | Prior work 4; ranked rules 1-2 |

Recent sources inside thresholds: S1-S8 = 8 dated sources, all 2026-12-08 to
2026-12-11 fleet data/tool/method records (0-3 days). Proven math is flagged
below and not counted in that number.

## Foundational methods (proven / long-lived, not counted in the dated tally above)

- Little's law (1961): items in system = arrival rate x mean time in system.
  Used only qualitatively in F3: a READY backlog accumulated before the drain
  (two fill waves, E1) drains at the service rate once a pass runs — the tail's
  19 s offset is queue position in that drain, not service time per row.
- Interval bounding from endpoints (elementary order arithmetic, any age): with
  git7's clock missing but its neighbours exact, its offset lies strictly between
  the head's and git47's (E3); no point estimate is claimed inside the bound.
- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — a definition, applied uniformly to every wave in
  the position table so rates compare like with like.

## Row handoff note

- STUDY (FIRST-GO): ASKS tail profile of git27's fill12 landing (05:44:04Z, last
  of 7 in 19 s) vs head git24 (05:43:45Z) + ranked tail rules. BEST provenance-
  per-line position table reusing wave-batching, wait and own-journey studies.
  DATA: B burst clocks (absent from this clone, grep 0 hits this run: honestly
  labelled, never git-measured), G predecessor/code reads, D script offsets
  (span 19 s, mean gap 3.17 s, tail gap 4 s); negatives: git27 SEEN/evid/commit
  clocks and git7 LANDED clock not supplied. PLAN: predecessors -> slug/absence
  checks -> script -> head/tail + wave comparison -> ranked rules -> checker.
  DONE-10/10: this file only, >=5 dated sources (8 counted), ranked rules with
  do-first rule 1, first executable step named, stand-down checked on base
  (no slug collision this run).
- Prior work reused, not duplicated: git2 wave batching, git48 seat-side wait,
  git27 own fill23 five-leg carrier, git33/git34 outcome lessons, git11 claim
  waves (boundary). Gap researched: the tail mirror — position/offset/gap
  profile with bounded missing clocks, where the own-journey study measured legs
  for a head-of-cluster row.
- First executable step (follow-up builder row): `tests/test_burst_tail_report_1210.py`
  red on missing tail evid/SEEN and on unlabelled position tables, then the
  five-clock allocation template; see ranked rules 1+2.
- Only file changed this round: `tests/test_own_fill12_burst_tail_1210.py`
  (the READY-PATCH carrier; the lead writes the embedded text to
  `studies/own-fill12-burst-tail-1210.md`). The harness `opencode.json` edit
  in this worktree is reverted, not committed (explicit add of only the
  carrier, precedent Prior work 3).

## FILES

studies/own-fill12-burst-tail-1210.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-burst-tail-1210.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/own-fill12-burst-tail-1210.md --today 2026-12-11` (must exit 0, no STALE line)
CHECK (absence re-run): `grep -rn "05:44:04" --include='*.md' --include='*.py' .` (0 hits in the pre-burst clone at HEAD `b258df8`; this file's own lines excepted once added — a later clone re-runs and quotes its own count and clock provenance)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this round adds only the carrier test file, the study adds no code)

READY burst/t_26121105492054c205 <pushed tip sha>
'''
# --- END studies/own-fill12-burst-tail-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_ranked_recipe_present_first_is_do_first():
    assert "## Ranked tail rules (first = do first)" in STUDY_TEXT
    assert "Winner: rule 1" in STUDY_TEXT
    assert "5.00" in STUDY_TEXT


def test_evidence_table_names_burst_head_tail_and_freezes():
    for needle in ("e1e5f9d13a83", "05:43:45Z", "05:44:04Z",
                   "05:44:40Z", "05:48:20Z", "74 s/20", "52 s/18"):
        assert needle in STUDY_TEXT, needle


def test_burst_offsets_recomputed_from_clocks():
    clocks = {"git24": "2026-12-11T05:43:45Z", "git47": "2026-12-11T05:43:51Z",
              "git14": "2026-12-11T05:43:54Z", "git23": "2026-12-11T05:43:58Z",
              "git25": "2026-12-11T05:44:00Z", "git27": "2026-12-11T05:44:04Z"}
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    t = {k: datetime.strptime(v, fmt) for k, v in clocks.items()}
    head, tail = t["git24"], t["git27"]
    assert (tail - head).total_seconds() == 19
    assert (t["git47"] - head).total_seconds() == 6
    assert (tail - t["git25"]).total_seconds() == 4
    assert abs(19 / 6 - 3.17) < 0.01
    for clock in clocks.values():
        # Full ISO where the evidence table prints it; time-of-day suffix
        # on the git23 row, whose At-time cell shares the date column.
        assert clock in STUDY_TEXT or clock[11:] in STUDY_TEXT, clock


def test_files_of_brief_root_cause_measured():
    # Red (brief shape): prose/seat-prefixed entries claim tokens, not paths.
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git27 -> studies/own-fill12-burst-tail-1210.md\n") == ["git27"]
    # Green (plain path): the study's own FILES section claims the path.
    assert files_of("## FILES\nstudies/own-fill12-burst-tail-1210.md (new)\n") == [
        "studies/own-fill12-burst-tail-1210.md"]
    assert "## FILES\n\nstudies/own-fill12-burst-tail-1210.md (new)" in STUDY_TEXT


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
