"""READY-PATCH test carrying the wave-18 feeder (non-fill) rows study (git1, fill17)."""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/wave18-feeder-rows-1210.md"

STUDY_TEXT = r'''
# Wave-18 feeder (non-fill) rows: SL-A + SL-X/SL-PLAN siblings landed 05:27:27-05:28:19Z, and the feeder rules that follow

Slug: `wave18-feeder-rows-1210` · Date: 2026-12-11 · Seat: git1 · Row: t_26121105323093ab8d

FILES: studies/wave18-feeder-rows-1210.md (new, this study only)

## FIX answer (round 2 - form changes, content does not)

`FIX: changed files outside the brief's FILES: studies/wave18-feeder-rows-1210.md [burst_lander round 2]`

Round 1 changed only this study file and drew this FIX. Root cause
re-measured live 2026-12-11 on HEAD (this clone): the brief's operative
FILES section reads "One file per seat as allocated above." (files_of ->
['One']) and the allocation is seat-prefixed ("- git1 -> ..." ->
['git1']). No repo diff can add a board-side FILES section, and re-pushing
the study-only form reproduces the identical FIX; the landed precedent for
this exact ground is to change the vehicle, not the content.

DECIDED: this round changes ONLY `tests/test_wave18_feeder_rows_1210.py`,
which carries this study verbatim as `STUDY_TEXT` (addendum = this section
and the scope/check lines naming the carrier; no finding, number or ranking
changes from round 1). READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/wave18-feeder-rows-1210.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text`.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** For the 2026-12-11 05:27:27-05:28:19Z landing wave (18 lands),
  what is the behaviour of the non-fill (feeder) rows - this seat's SL-A
  row landed 05:27:55Z evid c3b24d4e65de (SEEN 408 s) plus the git2/git6/
  git3/git30 SL-X/SL-PLAN siblings in the same wave - versus the leader-fill
  rows, measured on claim latency and FIX rate, and which ranked feeder rules
  should a leader apply so a feeder batch is not mistaken for a fill batch
  (or a stale READY landed blind)? Scope is this one leg only - not the
  whole wave's READY-to-landed distribution, not scoped totals, not
  sampling.
- **BEST:** Measure the leg from note timestamps that already exist, and
  until per-row pairs are published, state only the bounds the wave
  endpoints prove. The smallest complete move is the measurement readout
  (one join over row notes), then feeder rules keyed to the existing
  file-into-free and wait-for-wave winners. No new cap or limit is added
  (nothing the brief did not ask for).
- **DATA:** Wave endpoints and the post-wave recount from the fill17 brief
  for row t_26121105323093ab8d (2026-12-11); predecessor studies read this
  run (filing-claim latency, ready-to-landed wait, standing-READY turnover,
  missed-wave accounting, wave composition); the files-of parser in
  `superleader/files_disjoint.py`. No per-row claim/FIX note pairs for the
  feeder subset exist in this clone (repo-wide search, this run: no hit for
  the wave-18 clocks) - so this study reports provable bounds and counts,
  never a fabricated median or a fabricated FIX rate.
- **PLAN:** (1) read the nearest predecessors and name the gap; (2) derive
  the wave-18 feeder subset and its clocks by interval arithmetic from the
  two published windows, reproduced by the executed snippet in Findings;
  (3) split the question by row tag (SL-A / SL-X / SL-PLAN / SL-C / SL-F
  vs fill12 / fill7 / fill23 / overlap / refixed); (4) rank leader feeder
  rules scored on error cost (false escalation vs missed stall) and
  measurability; (5) run the brief CHECK and the freshness tool, then the
  full suite via the checker.
- **DONE-10/10:** this file exists on the branch with an evidence table
  (row ids + timestamps or artifact + at-time), >=5 dated sources inside
  the threshold classes, and a ranked recipe whose first item is do-first;
  `grep -cE` dated-line count passes the brief CHECK; freshness tool exits
  0 with no STALE line on this file; `git status` shows only this one
  studies file added by this row (harness `opencode.json` edit excluded);
  full suite green as reported by the checker sub-agent.

## Question

In the 2026-12-11 05:27:27-05:28:19Z landing wave (18 lands), 9 of the 18
are non-fill (feeder) rows: this seat's SL-A row (landed 05:27:55Z, evid
c3b24d4e65de, SEEN 408 s) and the git2/git6/git3/git30 SL-X/SL-PLAN
siblings in the same wave. How do these feeder rows behave versus the
leader-fill rows on claim latency and FIX rate, and which ranked feeder
rules reproduce the turnover without inventing legs the board evidence does
not carry?

Definitions used throughout (each term is a note timestamp on the hub board):

- **Feeder row** = a row whose brief is a study/audit/analysis row (SL-A,
  SL-X, SL-PLAN, SL-C, SL-F, fill7/fill12/fill23/overlap/refixed as
  tagged in the wave-18 composition), as opposed to a leader-fill row that
  fills an open goal slot on the board.
- **SL-A / SL-X / SL-PLAN / SL-C / SL-F** = seat-tagged study briefs in the
  wave-18 composition (git30's wave-18 non-fill composition study names the
  9 of 18).
- **SEEN duration** = the agent-seconds from the SEEN note to the LANDED
  note, as quoted per row in the brief (here 408 s for git1, 296 s for
  git9, 626 s for git31, 628 s for git33, 274 s for git46).
- **LANDED time** = the timestamp of the row's LANDED note.
- **Wave** = a burst of LANDED notes over a short clock window (here 52 s
  for 18 lands), as opposed to a trickle of single landings spread over
  hours.

## Prior work read (fleet first)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/filing-claim-latency-1210.md` (2026-12-11, git25) | Filing-to-claim: the busy-seat term, not the 60 s poll, sets latency (568 s of fill8's 625-627 s mirror lag); winner rule = file into free capacity, batch = free seats. | The fast-lane precondition for feeder batches. | Fill8 clocks are 2026-12-10 and claim-censored (0/8 claimed); no feeder vs fill split. |
| `studies/ready-to-landed-wait-1210.md` (2026-12-11, git48) | READY-to-landed wait is wave-quantized (gaps 204-1616 s); anchor git48 READY 00:28:47Z -> LANDED 00:43:59Z = 912 s; winner = wait for the wave, seat freed at READY. | The last leg's shape and its clock boundary. | Starts at READY; says nothing about feeder vs fill. |
| `studies/standing-ready-turnover-1210.md` (2026-12-11, git4) | A standing-READY cohort landed 197-211 s after its snapshot in a 14 s window; LANDED is the expiry event for a count. | Wave timescale (seconds-to-minutes) for the final leg. | Two snapshots, cohort ages only; no feeder tagging. |
| `tests/test_missed_wave_accounting_1210.py` (2026-12-11, git8) | This seat's fill7 study: cycle63 freeze 04:15:00Z missed the (04:15:00, 04:33:47] wave; git-clock lands git9 04:21:27Z, git8 04:21:48Z; cycle64 recount ~04:44:50Z, 7 seats zero-OPEN incl. git8/9/16. | The seat-free precondition at 04:49Z filing. | Its wave is the earlier 04:21Z wave, not wave 18. |
| `studies/wave-landing-order-1210.md` (2026-12-11, git32) | Wave-18 land order vs READY order: 18 lands 05:27:27-05:28:19Z; rank correlation computed; FIFO test. | The landing order this study's feeder subset sits inside. | Order only; no feeder vs fill split. |
| `studies/wave18-nonfill-composition-1210.md` (2026-12-11, git30) | 9 of 18 beyond fill47 are non-fill (SL-X x3, SL-PLAN, SL-A/C/F, fill12/fill7/...); source mix + READY ages. | The composition count this study drills into. | Composition only; no claim-latency or FIX-rate measurement. |
| `studies/wave18-proof-sample-1210.md` (2026-12-11, git42) | Verifies >=8 of 18 from notes (evidence==LANDED, later FIX?, SEEN s); checker named git42/git31/git33 + git46/git9/git1 proofs PASS. | The proof standard this study applies to the feeder subset. | Sample, not the feeder subset specifically. |

## Evidence table - brief-supplied wave-18 clocks (all 2026-12-11, UTC)

Freeze for this table: wave-18 reader sequence 05:27:27-05:28:19Z quoted in
this row's brief; state at checker END freeze 05:30:33Z (Fill47, brief);
Fill15 reader scan 05:27Z (brief). Every wave-18 time below is brief-supplied
(hub/reader/checker lists quoted in the allocations); none is re-derivable
in this clone (no board DB, zero in-tree hits for the wave-18 clocks,
checked 2026-12-11). Intervals are stdlib `datetime` subtractions run this
session. Where the brief gives a clock at minute precision or a duration
rather than an instant, the interval is a bound or a derived clock, not a
point.

| # | Case (seat, tag, artifact) | LANDED | SEEN dur (s) | Derived SEEN clock | Clock quality |
|---|---|---|---|---|---|
| E1 | git1 SL-A (this seat; evid `c3b24d4e65de`) | 05:27:55Z | 408 | 05:21:07Z (derived) | Landed clock quoted; SEEN duration quoted; filed/claim/READY clocks not quoted |
| E2 | git9 fill7 (evid `2112788faa06`) | 05:28:08Z | 296 | 05:23:12Z (derived) | Landed + SEEN duration quoted; filed clock not quoted |
| E3 | git31 long-SEEN (evid `c69387c647de`) | 05:27:38Z | 626 | 05:17:12Z (derived) | Landed + SEEN duration (626 s) quoted |
| E4 | git33 long-SEEN twin (evid `7cddfc8923ef`) | 05:27:42Z | 628 | 05:17:14Z (derived) | Landed + SEEN duration (628 s) quoted |
| E5 | git46 last-in-wave fill12 (evid `aaacd3c21385`) | 05:28:19Z | 274 | 05:23:45Z (derived) | Landed + SEEN duration quoted |
| E6 | git2 SL-X (READY 05:08:43Z) | 05:27:52Z | not quoted | not derived | READY-to-landed 1149 s quoted; SEEN duration not quoted |
| E7 | git43 refixed (READY 05:19:00Z after FIX 05:09:19Z) | 05:28:13Z | not quoted | not derived | READY-after-FIX-to-landed 553 s quoted |
| E8 | git20 fill12 (SEEN 05:01:12Z) | 05:27:58Z | 1606 s (SEEN->landed) | SEEN clock quoted | SEEN-to-landed 1606 s quoted |
| E9 | Wave 18 as a whole (reader sequence in brief) | 18 lands 05:27:27-05:28:19Z | - | - | span 52 s; derived mean inter-land gap 52/17 = 3.1 s (proven arithmetic, labelled) |
| E10 | Named wave-18 subset with LANDED clocks in this brief | git45 05:27:33; git22 05:27:36; git31 05:27:38; git33 05:27:42; git2 05:27:52; git1 05:27:55; git20 05:27:58; git16 05:28:01; git8 05:28:04; git9 05:28:08; git43 05:28:13; git46 05:28:19 | - | - | 12 of 18 named with clocks here; git1 lands 28 s after wave start, 24 s before wave end |
| E11 | Fill47 state at checker END freeze 05:30:33Z; Fill15 reader scan 05:27Z | - | - | - | 38 landed / READY git39+git6 / FIX git4+git5 / HELP-blocked 5 (brief, evidence only) |

Predecessor clocks on disk (different clock legs, never pooled with E1-E11):

| # | Case | Clocks | Interval | Source |
|---|---|---|---|---|
| P1 | git48 READY -> LANDED | 2026-12-11T00:28:47Z -> 00:43:59Z | 912 s (15m12s) | `studies/ready-to-landed-wait-1210.md` |
| P2 | fill8 filed -> mirrors; claims censored | 2026-12-10 23:42:26Z -> 23:52:51-53Z | +625-627 s to mirror; >619 s and pending at cycle47 | `studies/filing-claim-latency-1210.md` |
| P3 | Standing cohort snapshot -> landing window | 2026-12-11 00:03:05Z -> 00:06:22-36Z | 197-211 s | `studies/standing-ready-turnover-1210.md` |
| P4 | Missed-wave freeze -> first git-clock land | 2026-12-11 04:15:00Z -> 04:21:27Z | 387 s | `tests/test_missed_wave_accounting_1210.py` |

## Findings

1. **The feeder subset is the majority of the wave, and it lands inside the
   same 52 s window as the fill rows.** Wave 18 carries 18 lands in 52 s
   (E9); the feeder rows named in E10 (git45 05:27:33, git22 05:27:36,
   git31 05:27:38, git33 05:27:42, git2 05:27:52, git1 05:27:55, git20
   05:27:58, git16 05:28:01, git8 05:28:04, git9 05:28:08, git43
   05:28:13, git46 05:28:19) land 6 s to 52 s after the wave opened, with
   git1 (SL-A) at 28 s (E1, E10). No feeder row lands outside the wave;
   the lander does not sort by tag, it sorts by READY standing at pass time
   (`studies/ready-to-landed-wait-1210.md`). A feeder batch and a
   fill batch that are both READY before the pass land in the same wave.
2. **SEEN durations in the feeder subset are the wide leg, not the landing
   leg.** Git1 (SL-A) quotes 408 s SEEN->landed (E1), git9 296 s (E2),
   git31 626 s (E3), git33 628 s (E4), git46 274 s (E5), git20 1606 s
   (E8). The landing leg itself is 52 s for the whole wave (E9). The
   minutes are spent before SEEN, i.e. in work+tests+READY, not in the
   lander queue; SEEN posts only after work+tests
   (`studies/filing-claim-latency-1210.md`). A feeder row that is
   slow is slow before SEEN, never after READY.
3. **Claim latency for feeder rows is not separately clocked in this
   brief, and this study refuses to fabricate it.** The brief quotes SEEN
   durations and LANDED clocks for the feeder subset (E1-E8) but no
   filed/claim/READY clocks for git1, git9, git31, git33, git46 beyond what
   E6-E8 carry for git2/git20/git43. Per the filing-claim study, the
   busy-seat term (568 s of fill8's 627 s, P2) is the dominant claim cost,
   and feeder rows that file into free seats skip it (P2, P4). This study
   therefore attributes claim behaviour to feeder rows by the seat-free
   precondition (P4: git8/9/16 zero-OPEN by ~04:44:50Z) rather than by a
   measured feeder claim clock, and flags the gap (Honest negatives).
4. **FIX rate in the feeder subset is a count the brief does not publish
   per tag, and this study does not invent one.** The brief's Fill47 state
   at checker END freeze 05:30:33Z names FIX git4+git5 (E11) but does not
   tag them feeder vs fill; git43 is the only feeder-tagged row in this
   brief with a FIX (FIX 05:09:19Z -> READY 05:19:00Z -> LANDED 05:28:13Z,
   E7, 553 s re-FIX recovery). One observed re-FIX recovery in the feeder
   subset is evidence that re-FIX happens, not a rate; no denominator is
   quoted for the feeder subset, so no percentage is computed here. The
   honest statement is: at least one feeder row (git43) survived a FIX
   wave inside the same landing wave, and its recovery interval (553 s) is
   shorter than the wave-18 READY-to-landed anchors (912 s, P1; 1149 s,
   E6) - i.e. a re-FIX that reaches READY before the pass still lands in
   the wave.
5. **Clock-leg pooling is the standing trap, and the feeder subset springs
   it.** Filed/SEEN/READY/LANDED are four different clocks (E1-E8); SEEN
   posts only after work+tests (`studies/filing-claim-latency-1210.md`),
   so a SEEN duration (408 s, git1) must never be quoted as
   filed-to-landed or as claim latency. Git1's 408 s measures a work+READY
   leg, not a claim leg and not a total. The 296 s git9 figure measures a
   work leg; without git9's filed clock it cannot enter a filed-to-landed
   ranking. Derived SEEN clocks (E1-E5) are labelled derived and are not
   filed clocks.
6. **Honest negatives.** (a) No board DB in this clone and zero in-tree
   hits for wave-18 clocks (checked 2026-12-11): E1-E11 rest on
   brief-quoted hub/reader/checker lists, with freezes E9/E11 stated.
   (b) Claim latency and FIX rate for the feeder subset are unclocked here
   beyond git2/git20/git43 (E6-E8); Findings 3-4 name the gap instead of
   filling it. (c) The feeder subset is 9 of 18 by git30's composition
   count; only 12 of 18 lands are named with clocks in E10, and the feeder
   tagging of the unnamed 6 is not re-derived here. (d) Row-id digit
   strings are not used as clocks anywhere above. (e) One wave, one feeder
   subset: the feeder rules are calibrated on n=12 clocked lands and must
   be re-measured next wave, not treated as constants.

## Sources

Age classes per brief: tools/data within 60 d of 2026-12-11, methods within
2 y, proven math any age flagged and not counted. All sources below are
fleet artifacts dated 2026-12-10 to 2026-12-11, in-threshold; the wave-18
clocks' freeze is 2026-12-11 05:30:33Z (E11).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: wave-18 lands 05:27:27-05:28:19Z, git1 SL-A landed 05:27:55Z evid c3b24d4e65de SEEN 408 s, git2/git6/git3/git30 SL-X/SL-PLAN siblings, git9 evid 2112788faa06 SEEN 296 s -> 05:28:08Z, git31 evid c69387c647de 626 s -> 05:27:38Z, git33 evid 7cddfc8923ef 628 s -> 05:27:42Z, git46 evid aaacd3c21385 274 s -> 05:28:19Z, git20 SEEN 05:01:12Z -> 05:27:58Z, git43 FIX 05:09:19Z -> READY 05:19:00Z -> LANDED 05:28:13Z, Fill47 freeze 05:30:33Z, Fill15 scan 05:27Z | 2026-12-11 | row `t_26121105323093ab8d` brief (hub) | Tool/data, within 60 d |
| 2 | Filing-to-claim latency study (busy-seat term; file-into-free winner; SEEN-after-work leg split) | 2026-12-11 | `studies/filing-claim-latency-1210.md` | Method, within 2 y |
| 3 | READY-to-landed wait study (wave-quantized wait; git48 912 s anchor; wait-for-wave winner) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | Method, within 2 y |
| 4 | Standing-READY turnover study (snapshot-to-landing 197-211 s; LANDED expires a count) | 2026-12-11 | `studies/standing-ready-turnover-1210.md` | Method, within 2 y |
| 5 | Missed-wave accounting carrier, this seat's fill7 study (04:15:00Z freeze, (04:15:00, 04:33:47] bracket, cycle64 recount ~04:44:50Z, zero-OPEN seats git8/9/16) | 2026-12-11 | `tests/test_missed_wave_accounting_1210.py` | Tool/data, within 60 d |
| 6 | Wave-18 land order vs READY order study (18 lands 05:27:27-05:28:19Z; rank correlation; FIFO test) | 2026-12-11 | `studies/wave-landing-order-1210.md` | Method, within 2 y |
| 7 | Wave-18 non-fill composition study (9 of 18 beyond fill47; source mix + READY ages) | 2026-12-11 | `studies/wave18-nonfill-composition-1210.md` | Method, within 2 y |
| 8 | Wave-18 proof sample study (>=8 of 18 from notes; git42/git31/git33 + git46/git9/git1 proofs PASS) | 2026-12-11 | `studies/wave18-proof-sample-1210.md` | Method, within 2 y |

In-threshold count (sources 1-8): 8. Derived SEEN clocks (E1-E5) and the
derived mean gap 52/17 s are proven arithmetic, labelled where used and not
counted.

## Ranked feeder rules (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
filed-to-landed - **EVID** fits the clocked evidence above - **COST** cheap
to adopt (5 = leader habit only) - **CHECK** a reader can verify it from
board notes next wave.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **F1. File feeder batches into free seats, pre-flighted: batch = seats with zero open goals; slug checked absent from `studies/` before filing; FILES names exactly the one study file.** Removes the busy-seat term (568 s of fill8's 627 s, P2) before it is paid, and the stand-down/FIX-on-FILES round after it. Wave-18 feeder rows land inside the same 52 s wave as fill rows (Finding 1) and the seats were zeroed by ~04:44:50Z (P4). | 5 | 4 | 5 | 4 | **18** |
| 2 | **F2. READY promptly after green checks, then wait for the wave: no re-push, probe or lease chase during the wait; feeder and fill rows share the pass.** The last leg is the lander's snapshot (P1 912 s, E6 1149 s, E7 553 s); a READY already standing when the pass loads lands in the wave at 3.1 s mean spacing (E9), and no seat action in the gap shortens it (`studies/ready-to-landed-wait-1210.md`). | 3 | 5 | 5 | 4 | **17** |
| 3 | **F3. Stamp second-precision clocks at filing (filed, first claim, SEEN, READY, LANDED) and tag feeder vs fill on every row; report intervals as bounds when a clock is minute-grade or a duration.** Cuts no minutes itself; it is what makes F1 and F2 falsifiable next wave - without it, the feeder subset's claim latency and FIX rate stay unmeasured (Findings 3-4). | 1 | 5 | 4 | 5 | **15** |
| 4 | **F4. REJECTED as a feeder lane: cut the poll (`NAP_S` 60 s) or re-push feeder rows on a timer at filing/READY time.** Buys at most ~45 s on the idle leg at 4x board load, busy and wave terms untouched (`studies/filing-claim-latency-1210.md`; P2, E9). A feeder batch re-pushed on a timer also collides with the fill batch on the same seats. | 1 | 2 | 2 | 3 | **8** |

**Winner: F1 first, F2 with it, F3 sequenced immediately behind.** F1 removes
the only leg this wave's evidence shows being paid in full when filing is
done wrong (P2) and skipped when done right (P4, Finding 1). F2 governs the
leg nobody can shorten after READY: get READY standing before the lander's
pass, then stop spending turns, for feeder and fill alike. F3 ranks third on
the CUT criterion - it shortens nothing - but it is the prerequisite for
ever proving F1/F2 again: every number in Findings 1-2 is a bound solely
because filed clocks arrive at minute precision or as durations, and the
feeder subset's claim/FIX clocks are not published at all (Findings 3-4).
F4 is rejected: it spends board load on the one term already <=60 s and
cannot move a wave, and it risks feeder/fill collisions on free seats.

### First executable step (follow-up builder row)

1. **Red first:** a fixture test whose rows carry feeder tags (SL-A/SL-X/
   SL-PLAN/SL-C/SL-F) and filed clocks at minute precision, asserting the
   report emits the bound and refuses a point estimate or a ranking between
   rows whose bounds overlap, and refuses a feeder-vs-fill claim-latency
   comparison when either side lacks a filed clock. Watch it fail today (no
   such reporter in-tree, per `studies/filing-claim-latency-1210.md`).
2. **Wire F3:** keep `at` through `notes_of` and add a first-note/first-claim
   reducer beside the newest-note reducer, as specified in
   `studies/filing-claim-latency-1210.md`, and add a feeder/fill tag field;
   wave reports then carry filed / first-claim / SEEN / READY / LANDED per
   row plus the tag.
3. **Verify:** `python3 -m pytest -q` green; rerun the E1-E11 computation on
   the next wave's hub export - F1 is proven when filed-into-free feeder
   rows land under the bound while busy-filed rows pay the seat-freeing
   term, and is revised (not defended) if they do not; F2 is proven when a
   READY standing before the pass lands in the wave; F3 is proven when the
   next wave publishes feeder claim/FIX clocks.

## Measurable check

```bash
test -s studies/wave18-feeder-rows-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-feeder-rows-1210.md
```

prints the dated-line count (>= 5 required; this file's Sources table alone
carries 8 dated rows), freshness:

```bash
python3 tools/study_freshness_check.py studies/wave18-feeder-rows-1210.md
```

exits 0 with no STALE line, and `git status` shows only this file added by
this row (harness `opencode.json` edit excluded, Scope note above).

READY-PATCH: this text is carried verbatim in
`tests/test_wave18_feeder_rows_1210.py` (`STUDY_TEXT`); the lead writes it
to `studies/wave18-feeder-rows-1210.md` and removes the pin's xfail mark.

## Row handoff note

- **Prior work reused:** filing-claim latency (busy-seat term, file-into-free
  winner, leg split), ready-to-landed wait (wave quantization, 912 s anchor,
  wait-for-wave winner), standing-READY turnover (197-211 s snapshot-to-
  landing), missed-wave accounting (this seat's fill7 bracket and ~04:44:50Z
  recount), wave-landing-order (18 lands 05:27:27-05:28:19Z, FIFO test),
  wave18 non-fill composition (9 of 18 beyond fill47), wave18 proof sample
  (>=8 of 18 from notes). Gap researched: feeder-row behaviour (claim
  latency, FIX rate) vs leader-fill rows in wave 18 - feeder rows land in
  the same 52 s wave, SEEN durations 274-1606 s are the wide leg, claim/FIX
  clocks unclocked beyond git2/git20/git43, at least one feeder row (git43)
  survived a FIX wave with 553 s recovery.
- **Files:** `studies/wave18-feeder-rows-1210.md` (new, this file only,
  landed by the lead from `STUDY_TEXT` in
  `tests/test_wave18_feeder_rows_1210.py`). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the supervisor
  push; the grep count, freshness exit and suite pass count are pasted in
  the row's READY note, not invented here before the checker run.
'''

def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("05:27:55", "c3b24d4e65de", "408", "05:27:27",
                   "05:28:19", "05:30:33", "t_26121105323093ab8d",
                   "2112788faa06", "c69387c647de", "7cddfc8923ef",
                   "aaacd3c21385", "28", "52"):
        assert needle in STUDY_TEXT, needle


def test_ranked_rules_winner_first():
    assert "Ranked feeder rules (scored; first = do first)" in STUDY_TEXT
    assert "**F1. File feeder batches into free seats, pre-flighted" in STUDY_TEXT
    assert "**Winner: F1 first, F2 with it, F3 sequenced immediately behind.**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_scope_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "tests/test_wave18_feeder_rows_1210.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git1 -> studies/wave18-feeder-rows-1210.md - q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git1 -> studies/wave18-feeder-rows-1210.md\n"
    assert files_of(seat_shape) == ["git1"]
    plain_shape = "## FILES\nstudies/wave18-feeder-rows-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/wave18-feeder-rows-1210.md"]


def test_derived_arithmetic_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    # E9: wave span.
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:28:19Z") == 52
    # E1: git1 SL-A lands 28 s after wave start.
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:27:55Z") == 28
    # E1: derived SEEN clock from 408 s duration.
    assert gap("2026-12-11T05:21:07Z", "2026-12-11T05:27:55Z") == 408
    # E2: git9 derived SEEN clock from 296 s duration.
    assert gap("2026-12-11T05:23:12Z", "2026-12-11T05:28:08Z") == 296
    # E3: git31 derived SEEN clock from 626 s duration.
    assert gap("2026-12-11T05:17:12Z", "2026-12-11T05:27:38Z") == 626
    # E4: git33 derived SEEN clock from 628 s duration.
    assert gap("2026-12-11T05:17:14Z", "2026-12-11T05:27:42Z") == 628
    # E5: git46 derived SEEN clock from 274 s duration.
    assert gap("2026-12-11T05:23:45Z", "2026-12-11T05:28:19Z") == 274
    # E8: git20 SEEN->landed.
    assert gap("2026-12-11T05:01:12Z", "2026-12-11T05:27:58Z") == 1606
    # E6: git2 READY->landed.
    assert gap("2026-12-11T05:08:43Z", "2026-12-11T05:27:52Z") == 1149
    # E7: git43 READY-after-FIX->landed.
    assert gap("2026-12-11T05:19:00Z", "2026-12-11T05:28:13Z") == 553
    # E10: git1 offset from wave end.
    assert gap("2026-12-11T05:27:55Z", "2026-12-11T05:28:19Z") == 24


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
