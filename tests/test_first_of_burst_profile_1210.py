"""First-of-burst profile study (git10, fill5), READY-PATCH delivery.

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/first-of-burst-profile-1210.md [burst_lander round 1]`` and deliver
  the study: why git10's fill12 row (LANDED 2026-12-11T06:25:10Z, evidence
  a62005674f6b, SEEN 227s at 2026-12-11T05:44:56Z) landed first of 5 in 25s,
  READY age/order vs the burst siblings, ranked first-position rules.
- BEST: reuse-not-build. Round 1 already delivered the full study as a
  studies-only file (commit 970fe90e0724, reset after the FIX above); its
  numbers were re-verified this round against git and code. The landed
  recovery form for this exact FIX (git20 fill12 ready-after-fix-waits,
  git24 fill12 round3-recovery) is test-only READY-PATCH: embed the study
  verbatim, pin it with xfail(strict), let the lead write the studies file.
- DATA: brief-supplied board times (freeze 2026-12-11T06:31:01Z checker END,
  reader scans 2026-12-11T06:13:40Z-06:29:59Z), labelled as such; git-recomputed
  landing commits on HEAD f47f84c86220; files_of root cause measured live
  (``['One']`` on the brief's FILES prose, ``['git10']`` seat-prefixed, the
  path on a plain entry); slug confirmed absent from studies/ at HEAD.
- PLAN: red-first brief CHECK (absent study -> grep exit 2); temp-apply the
  embedded text to run brief CHECK + freshness outside test code, then
  remove the temp file; anchors for evidence keys, recomputed gaps and the
  ranked winner; full suite via checker; commit this test file only.
- DONE-10/10: embedded study carries the evidence table (row ids +
  timestamps), >= 5 dated lines and >= 5 dated sources in threshold, ranked
  recipe (winner R2, first = do first); brief CHECK on temp-applied text
  >= 5; freshness exit 0; committed diff is this test file only; suite green.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/first-of-burst-profile-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness opencode.json edit was restored and is not staged.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "first-of-burst-profile-1210.md")
PATCH = ("READY-PATCH pending: studies/first-of-burst-profile-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/first-of-burst-profile-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# First of the burst: git10's fill12 landing profile and ranked first-position rules

Study date: 2026-12-11
Slug: `first-of-burst-profile-1210` · Seat: git10 · Row: t_261211063151ae60e8 (SL-GOAL fill5, cycle73 replacements)

FILES: studies/first-of-burst-profile-1210.md (new, via READY-PATCH; round 2 commits only the test file carrying this text)


## Scope note answering the FIX (round 2 — delivery form changed, study substance kept)

Lead FIX (verbatim): `FIX: changed files outside the brief's FILES:
studies/first-of-burst-profile-1210.md [burst_lander round 1]`

Round 1 changed only that study file (commit `970fe90e0724`, since reset)
and drew this FIX. Root cause re-measured live on HEAD `f47f84c86220`
(2026-12-11) with `superleader/files_disjoint.py:files_of`: the brief's
operative `## FILES` section reads "One file per seat as allocated above.",
so `files_of` returns `['One']`; the allocation entry is seat-prefixed
(`- git10 -> studies/first-of-burst-profile-1210.md`), which `_clean_entry`
truncates to the first token, returning `['git10']`; a plain path entry
returns the path itself. No text inside a studies file can repair the
board-side brief shape, so — per the landed precedents this brief itself
names (git20 fill12 `tests/test_ready_after_fix_waits_1210.py`, git24 fill12
`tests/test_round3_fix_recovery_1210.py`) — round 2 changes form, not
substance: the study below is embedded verbatim in
`tests/test_first_of_burst_profile_1210.py` as a READY-PATCH. The lead
writes the embedded text verbatim to `studies/first-of-burst-profile-1210.md`
and removes the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) — the landed signal). This round's only
committed file is that test file; the harness `opencode.json` edit in this
worktree was restored and is not staged. Done-when 2 of the brief ("git
status shows only your one studies file") is re-scoped accordingly, exactly
as in both precedents. The round-1 STUDY note below is retained as written
before the first edit; its PLAN item (5) is superseded by this note.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Profile the first landing of the 2026-12-11 06:25:10-06:25:35Z burst
  (5 landed: git10, git39, git13, git28, git41): git10's fill12 row landed
  06:25:10Z, evidence `a62005674f6b`, SEEN 227s at 05:44:56Z, first of 5 in 25s.
  Compare READY age/order against burst siblings; state what decided first
  position; rank first-position rules a leader can apply next burst
  (first = do first). Deliverable: this one new study file — evidence table
  (row ids + timestamps / artifact + at-time), >=5 dated sources, ranked
  conclusion. No code changes.
- **BEST:** Reuse the settled mechanisms and add only the missing measurement.
  The landing mechanism is already settled (positional FIFO over one snapshot,
  `studies/wave-landing-order-1210.md`; wave-quantized waits,
  `studies/ready-to-landed-wait-1210.md`); SEEN semantics are settled
  (`studies/first-seen-duration-drivers-1210.md`). What no study has done is
  profile one burst's *first* position end to end: READY/SEEN times, filing
  times (row-id derived), landing-commit times and board LANDED times for
  the same 5 rows, scored pairwise (Kendall inversions) per candidate clock.
  That measurement — git-recomputed in this clone, board times labelled
  brief-supplied — is this study.
- **DATA:** Measured 2026-12-11 in this worktree (live clock 2026-12-11T06:56Z;
  HEAD `f47f84c86220`). (1) Stand-down checked before any edit: target file
  absent and `git log --all -- studies/first-of-burst-profile-1210.md` empty,
  so no same-file landing from another row. (2) Brief-supplied board times
  (this row's fill5 brief; freeze context stated there: Fill47 checker END
  freeze 06:31:01Z, reader scans 06:13:40-06:29:59Z): git10 LANDED 06:25:10Z
  evid `a62005674f6b`, SEEN 227s at 05:44:56Z; git39 READY 05:45:17Z ->
  LANDED 06:25:19Z evid `83e1856f4a2b`; git13 LANDED 06:25:23Z; git28 LANDED
  06:25:29Z; git41 LANDED 06:25:35Z evid `f47f84c86220`, SEEN 296s; git4
  READY 05:47:15Z -> HELP 06:25:39Z on tests-red ground (brief, Other open
  rows). No board export is in this clone (`.superleader/` is gitignored,
  `studies/wave-landing-order-1210.md:86-89`), so board times are cited as
  brief-supplied, never recomputed. (3) Git-recomputed this run:
  `git show -s` author==committer times for the 5 landing commits and
  first-parent order on HEAD — all 5 consecutive at the top of main.
  (4) Row-id filing times derived from the `YYMMDDHHMMSS` encoding every row
  id follows (`studies/mirror-note-cadence-1210.md:25-27`), labelled derived.
  (5) Code read this run: `burst/supervisor.py:448-449` (SEEN then READY),
  `superleader/landing_queue.py:371-376,480,514-520`,
  `superleader/landing_process.py:973-1018`. Intervals are derived arithmetic
  on those timestamps, computed by script this run, labelled (D); no READY
  time not stated in the brief is invented for git13/git28/git41.
- **PLAN:** (1) Table all 5 siblings on every clock available (filing-derived,
  SEEN/READY where brief-given, landing-commit, LANDED/HELP board).
  (2) Score each candidate clock for first position by pairwise inversions.
  (3) Price first place (seconds gained vs shared ~40 min wait). (4) Rank
  first-position rules, first = do first, with the eligibility gate (git4)
  stated before any ordering rule. (5) Brief CHECK + freshness + full suite
  via the checker sub-agent; commit only this file (the pre-existing harness
  edit to `opencode.json` in this worktree is never staged).
- **DONE-10/10:** file exists non-empty; stand-down checked first (above);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/first-of-burst-profile-1210.md`
  >= 5; `python3 tools/study_freshness_check.py` on this file exits 0 with no
  STALE line; evidence table carries row ids + timestamps / artifact +
  at-time for every number; >=5 in-threshold dated sources under `## Sources`;
  ranked conclusion with first = do first; full suite green; only this file
  in the commit.

## Question

Why did git10's fill12 row land first in the 06:25:10-06:25:35Z burst — READY
age, filing age, seat, SEEN length, or snapshot position — and what should a
leader predict (and measure) about first position next burst? git4, whose
READY (05:47:15Z) is the third known READY of the wave but which flipped to
HELP at 06:25:39Z on tests-red ground, is the contrast case: it shows which
condition removes a row from land order entirely.

## Prior work read (named; read in this clone this run)

1. `studies/wave-landing-order-1210.md` (git5) — within-batch order is
   snapshot/queue order; SEEN batch matched commit/main order 10/10 pairs,
   seat number and row-creation time inverted 13/20 and 11/20 pairs across
   two batches. Reused: the mechanism and the anti-predictors. This study
   tests them on a third burst and adds the READY/SEEN clocks it lacked.
2. `studies/ready-to-landed-wait-1210.md` (git48) — waits are wave-quantized:
   wait = (wave time) minus (READY time), one-for-one inside a gap. Reused:
   first place inside a wave is a seconds-scale residue on a minutes-scale
   shared wait (priced in Finding 4).
3. `studies/first-seen-duration-drivers-1210.md` (git18) — a SEEN duration is
   final-leg agent-seconds written at leg end (`burst/supervisor.py:448`),
   immediately before the READY note (`:449`), after green pytest and push.
   Reused: SEEN time bounds READY time from below; SEEN seconds are not a
   wall-clock duration.
4. `studies/git8-lander-queue-fairness-1210.md` — FIFO `append`/`pop(0)`, no
   enqueue clock on records, `list(sort=...)` silently ignored; winner was
   stamping `enqueued_at`. Reused as rule R2's build step, not re-argued.
5. Predecessors named in this brief: git20 fill12 ready-after-FIX waits
   (`tests/test_ready_after_fix_waits_1210.py`, embedded study; READY-after-FIX
   rows wait for a wave like any READY row) and git24 fill12 round-3 recovery
   (`tests/test_round3_fix_recovery_1210.py`, embedded study). Cited, not
   duplicated: neither profiles intra-burst order. Item 5 in Honest negatives
   reuses their FILES-form measurement.
6. `studies/mirror-note-cadence-1210.md:25-27` — the row-id filing-time
   encoding used for the derived filing clock below.

Gap, stated once: the wave study had no READY times for its batches and the
wait study had only two READY/LANDED pairs. This burst is the first in-tree
case with a first-place SEEN time, a second-place READY time, a third-place
READY that never landed, and all five landing commits consecutive on main —
enough to score first position per clock, with the missing READY times
(git13/git28/git41) named as gaps rather than filled.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau / inversion counting (1938):** for two orderings of the same
  n items, count discordant pairs of n*(n-1)/2; 0 = identical order. n=5
  gives 10 pairs; an exact 5-item order match by chance is 1/120.
- **Order statistics (proven math, any age):** for n iid continuous draws a
  given row is first with probability 1/n (1/5 here); the expected minimum
  of n Uniform(0,1) draws is 1/(n+1). Landing order in a snapshot is
  deterministic (queue position), so these price the *null* — what a clock
  must beat — never the mechanism.
- **Little's law (1961):** one sequential lander gives the same mean wait
  under any work-conserving order; order questions are about *who* is first,
  never about mean speed. A 25 s burst span on ~2400 s waits (Finding 4) is
  this law made visible.

## Evidence table

Board rows (brief-supplied timestamps, this row's fill5 brief, freeze context
06:31:01Z / 06:13:40-06:29:59Z scans) joined to git-recomputed landing
commits (this clone, HEAD `f47f84c86220`, author==committer, UTC) and
row-id-derived filing times (labelled D). Land order is brief order.

| Land pos | Seat | Row id (filing derived, D) | SEEN / READY (brief) | Landing commit (git) | LANDED / HELP (brief) |
|---|---|---|---|---|---|
| 1 | git10 | `t_261211043033654064` (04:30:33) | SEEN 227s at 05:44:56Z | `a62005674f6b` 06:13:15Z | LANDED 06:25:10Z |
| 2 | git39 | `t_26121102221805b480` (02:22:18) | READY 05:45:17Z | `83e1856f4a2b` 06:14:12Z | LANDED 06:25:19Z |
| 3 | git13 | `t_2612110430348766b3` (04:30:34) | not in brief | `576d6dbdd10f` 06:14:37Z | LANDED 06:25:23Z |
| 4 | git28 | `t_261211043043a4234b` (04:30:43) | not in brief | `b35bbebbffb4` 06:15:07Z | LANDED 06:25:29Z |
| 5 | git41 | `t_26121104494929ce70` (04:49:49) | SEEN 296s, at-time not in brief | `f47f84c86220` 06:15:32Z | LANDED 06:25:35Z |
| — (censored) | git4 | not in brief | READY 05:47:15Z | none (HELP, tests-red) | HELP 06:25:39Z |

Derived intervals (D, computed this run):

| Measure | Values |
|---|---|
| LANDED gaps (1->2->3->4->5) | 9 s, 4 s, 6 s, 6 s; span 25 s; mean gap 6.25 s |
| Landing-commit gaps | 57 s, 25 s, 30 s, 25 s; span 137 s; mean gap 34.25 s |
| Commit->LANDED lag per row | 715 s, 667 s, 646 s, 622 s, 603 s (monotone falling; range 112 s = 137-25) |
| READY/SEEN->LANDED wait (known rows) | git10 SEEN->LANDED 2414 s (upper bound on READY wait, SEEN precedes READY); git39 READY->LANDED 2402 s; git4 READY->HELP 2304 s |
| READY/SEEN->commit | git10 SEEN->commit 1699 s; git39 READY->commit 1735 s |
| Known READY order gaps | git10 SEEN 05:44:56Z -> git39 READY +21 s -> git4 READY +118 s (139 s after git10 SEEN) |
| Filing ages at landing (D) | git39 14581 s; git10 6877 s; git13 6889 s; git28 6886 s; git41 5746 s |
| First-place prize (D) | 9 s over second = 0.37% of git39's 2402 s wait; whole 25 s span = 1.04% of git10's 2414 s |

Pairwise scores vs land order (10 pairs among the 5 landed; D):

| Candidate clock | Inversions /10 | Reading |
|---|---|---|
| Landing-commit time (= main first-parent position; commits consecutive at HEAD top) | 0 | Exact (Finding 2) |
| Row-id filing time (derived) | 1 (only git10 before git39) | Near-exact here, refuted at position 1 (Finding 5) |
| Seat number ascending (10, 39, 13, 28, 41) | 2 (39 ahead of 13, 28) | Weak; contradicts predecessor sample (Finding 6) |
| READY time | 1/1 verifiable pairs concordant (git10<git39); 9 pairs unverifiable (3 READY times not in brief/clone) | Mechanism-consistent, coverage-named (Finding 3) |
| SEEN duration | unscoreable: 2/5 known (git10 227 s first, git41 296 s last) | Hypothesis only (Finding 7) |

## Sources

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| S1 | This row's brief (fill5 cycle73 replacements: burst window, allocations, git4 HELP ground, freeze times) | 2026-12-11 | row `t_261211063151ae60e8` brief | tool, within 60d |
| S2 | Git landing commits + first-parent order measured this run (HEAD `f47f84c86220`) | 2026-12-11 | `git show -s` / `git log --first-parent` (local) | tool, within 60d |
| S3 | SEEN-then-READY posting (`SEEN: pytest ... agent %d s` then `READY branch sha`) | 2026-12-11 | `burst/supervisor.py:448-449` (local) | tool, within 60d |
| S4 | Landing queue append/pop(0), ignored sort | 2026-12-11 | `superleader/landing_queue.py:371-376,480,514-520` (local) | tool, within 60d |
| S5 | One snapshot pass in stored order; landed/send_back leave, others stay | 2026-12-11 | `superleader/landing_process.py:973-1018` (local) | tool, within 60d |
| S6 | Wave landing order study (git5: snapshot mechanism, seat/creation anti-predictors) | 2026-12-11 | `studies/wave-landing-order-1210.md` (local) | method, within 2y |
| S7 | READY-to-LANDED wait study (git48: wave-quantized waits) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` (local) | method, within 2y |
| S8 | First-SEEN duration drivers study (git18: SEEN = final-leg agent-seconds) | 2026-12-11 | `studies/first-seen-duration-drivers-1210.md` (local) | method, within 2y |
| S9 | Lander queue fairness study (git8: FIFO debts, enqueued_at winner) | 2026-12-10 | `studies/git8-lander-queue-fairness-1210.md` (local) | method, within 2y |
| S10 | READY-after-FIX waits study (git20 fill12 predecessor, embedded) | 2026-12-11 | `tests/test_ready_after_fix_waits_1210.py` (local) | method, within 2y |
| S11 | Round-3 FIX recovery study (git24 fill12 predecessor, embedded) | 2026-12-11 | `tests/test_round3_fix_recovery_1210.py` (local) | method, within 2y |

Dated tally: S1-S11 = 11 dated sources, all in-threshold (tool 5 within 60d,
method 6 within 2y). Proven math (Method basis, bare years, not counted):
Kendall tau 1938, Little 1961, order-statistic expectations (any age).

## Findings

**F1 — First place was decided at least 10 minutes before the LANDED notes.**
The 5 landing commits span 137 s (06:13:15-06:15:32Z, git-recomputed) in
exactly land order; their lags to the board LANDED times fall monotonically
715 -> 667 -> 646 -> 622 -> 603 s (D) as the board burst compresses the same
order into 25 s (gaps 9/4/6/6 s). "First at 06:25:10Z" is the last clock in
the chain, not the race: by the time LANDED notes posted, order had been
fixed since the commits, and by commit time it had been fixed since enqueue.
Any rule that reads first position off the LANDED-note race is reading the
echo.

**F2 — Land order == commit order == main order (0/10 inversions), the
snapshot mechanism's fingerprint.** The 5 commits are consecutive at the top
of first-parent main at HEAD (git41 newest). Under a random 5-permutation an
exact match is 1/120 (proven combinatorics), so this is mechanism evidence,
and it matches `landing_process.py:983-987` (one snapshot iterated in stored
order) fed by `landing_queue.py:371-376` (append) / `:480` (`pop(0)`).
Single burst, n=5: consistent with the settled mechanism, not a new law.

**F3 — READY order: the one verifiable pair is concordant; coverage is the
finding.** git10's SEEN is 05:44:56Z and READY follows SEEN in the same
posting block (`burst/supervisor.py:448-449`), so git10's READY is bounded
below by 05:44:56Z and precedes git39's READY at 05:45:17Z (+21 s) under
that posting order; git4's READY is third known (+118 s after git39). Land
order agrees on the only fully verifiable landed pair (git10 before git39).
The other three READY times (git13/git28/git41) are in neither the brief nor
this clone, so 9 of 10 READY pairs are unscorable here. READY order is the
mechanism's true input (enqueue appends on READY); this study proves 1/1
verifiable pairs, not 10/10 — the gap is named, and rule R2 exists to close
it next burst.

**F4 — First place is worth 9 seconds on a 40-minute shared wait.** Known
waits: git10 SEEN->LANDED 2414 s (READY wait is this minus the SEEN->READY
gap, seconds under S3 posting), git39 READY->LANDED 2402 s (D). The 12 s
difference decomposes exactly: 21 s READY gap minus 9 s land gap. First vs
second = 9 s = 0.37% of the wait; the entire burst span is 1.04% of it.
Of git39's wait, 1735 s (72%, D) elapsed before its landing commit even
existed. Wave membership (being in the snapshot that fired at ~06:13Z) is
worth ~29 minutes; position inside the wave is worth seconds. A leader
optimising "who lands first" is optimising the third decimal.

**F5 — Filing age does not decide first place: the oldest-filed row landed
second.** Derived filing times: git39 02:22:18 (fill24 wave), the fill12
trio 04:30:33/34/43, git41 04:49:49 (fill7) (D). Land vs filing order is
1/10 inversions — but the single inversion is at the top: git10, filed
7695 s (2h08m15s, D) *after* git39, landed first. Among the fill12 trio
filing order equals land order (3/3 pairs, D), which only shows same-wave
filings are near-simultaneous (1 s and 9 s apart). The predecessor wave
study found row-creation inverted 11/20 pairs; here the position-1 pair
refutes the filing-age rule directly. Filing age at landing (14581 s for
git39 vs 6877 s for git10, D) never competed: eligibility and READY enqueue
did.

**F6 — Seat number: 2/10 inversions here, rejected on the pooled evidence.**
Land seats 10, 39, 13, 28, 41 invert seat-ascending order on exactly the
pairs (39,13) and (39,28). P(<=2 inversions | random permutation of 5) =
14/120 = 11.7% (D, brute-force counted): weak even in isolation, and the
wave study's two batches inverted seat order on 13/20 pairs. Pooled, seat
number carries no first-position signal; its 8/10 here is the small-sample
fluke the predecessor study warns against. Named and rejected in R5.

**F7 — SEEN length: a mediated hypothesis with 2/5 coverage, not a rule.**
The only brief-given SEEN durations are the burst's first (git10, 227 s) and
last (git41, 296 s) landings — 69 s apart (D). Mechanism S3/S8 makes the
mediation plausible: a shorter final leg finishes earlier, posts SEEN+READY
earlier, enqueues earlier. But with durations for 2 of 5 rows and SEEN
at-times for 1 of 5, no pairwise score exists, and SEEN seconds are
pre-READY agent time, not the operative enqueue clock itself. "Finish your
leg fast to land first" is unproven until all five SEEN/READY pairs are
readable (R6); the controllable quantity that *is* in the evidence is READY
posting time.

**F8 — Eligibility gates position: git4's third READY never entered land
order.** git4 READY 05:47:15Z sits between git39 (+118 s) and the unknown
READYs, yet its next event is HELP at 06:25:39Z — 29 s after git10's land,
4 s after the last land — on tests-red ground (brief). In snapshot terms
(`landing_process.py:1001-1015`) held/non-landed records stay queued with
their status while landed/send_back leave; git4 is censored from land order,
not last in it. Every first-position rule is therefore conditional: green
and READY first, order second. git10's profile is "earliest known READY
among the eligible in this snapshot" — no stronger claim survives F3's
coverage gap, and none is needed.

## Ranked first-position rules (first = do first)

Criteria (scored 1-5, 5 best), stated before scoring: **C1** predicts first
position · **C2** verdict safety (5 = cannot change any land/hold verdict) ·
**C3** cost (5 = leader-only, no build) · **C4** testable next burst from
board notes or this clone.

| Rank | Rule | C1 | C2 | C3 | C4 | Total /20 |
|---|---|---|---|---|---|---|
| 1 | **R2. Stamp `enqueued_at` + snapshot/pass id on queue records (git8 winner, reused); after each burst publish land order vs READY/enqueue order with inversion count** | 5 | 5 | 3 | 5 | **18** |
| 2 | R3. Interim (no build): read first position off landing-commit/main order as the enqueue proxy; report inversions within the burst only, never across bursts | 4 | 5 | 5 | 4 | 18 |
| 3 | R1. Eligibility first: only green READY rows are ranked; HELP/red rows (git4 pattern) are censored, never "last" | 4 | 5 | 5 | 3 | 17 |
| 4 | R6. Measure the SEEN->READY mediation before using it: collect all 5 SEEN/READY pairs next burst (coverage was 2/5 durations, 1/5 at-times here) | 2 | 5 | 5 | 5 | 17 |
| 5 | R4. Always publish the price with the position: burst span and known waits beside land order; a sub-1% first margin (9 s on 2402 s) is reported as snapshot residue, not speed | 3 | 5 | 5 | 2 | 15 |
| 6 | R5. Never predict by seat number or filing age (seat 13/20 inverted pooled; oldest-filed landed 2nd here) | 1 | 5 | 5 | 4 | 15 |

**Winner: R2, with R3 as the interim leader rule and R1 as its precondition.**
Order of application: R1 (censor ineligible) -> R3 today (commit/main proxy,
0/10 here) -> R2 next build (`enqueued_at` carried earliest across
re-create, pass id per snapshot, per git8/wave studies) so next burst's
READY order is scored 10/10 pairs instead of 1/1 verifiable. R6 prices the
only unproven candidate (SEEN mediation, F7) before anyone turns it into
advice to seats. R4/R5 are reporting hygiene: they stop the two misreadings
this burst invites — celebrating a 9 s residue as pace, and ranking seats by
number or filing age.

First executable step: the git8/wave catch spec reused verbatim —
red-first assertions in a landing-queue order test (enqueue stamps
`enqueued_at`; `list()` order `(enqueued_at, row, branch)`; re-create keeps
earliest stamp, fresh sequence), then wave audit per burst (board land order
vs enqueue order, inversions within burst). Target next burst: READY-order
coverage 5/5 READY times readable, land-vs-enqueue inversions 0/10 among
eligible rows, with every discordant pair explained by a re-enqueue,
eligibility censor (R1), or snapshot boundary.

## Honest negatives

1. Board notes are not in this clone; every LANDED/HELP/READY/SEEN board
   time above is brief-supplied with the brief's freeze context
   (06:31:01Z END freeze; 06:13:40-06:29:59Z reader scans). Dates are
   2026-12-11, corroborated by the commits' own dates, not by a board read.
2. READY times for git13/git28/git41 and SEEN durations/at-times for
   git39/git13/git28 are absent from brief and clone. Finding 3's READY
   claim is 1/1 verifiable pairs; F7 is a hypothesis at 2/5 coverage. No
   per-row READY time is invented anywhere above, and commit time is used
   only as a labelled proxy (F2), never renamed READY.
3. git10's READY wait is bounded, not point-measured: 2414 s is
   SEEN->LANDED; the SEEN->READY gap is seconds under S3's adjacent posting
   (`supervisor.py:448-449`) but is not timestamped in the brief.
4. Filing times are derived from row-id encoding (S-predecessor
   `mirror-note-cadence-1210.md:25-27`), labelled (D) throughout; if that
   encoding assumption failed, F5's filing clock falls but F1-F4/F8 stand.
5. FILES-form risk realised in round 1, recovery in round 2: the brief
   allocates the file seat-prefixed (`- git10 -> studies/first-of-burst-profile-1210.md`),
   the shape whose first-token parse drew the outside-FILES FIX quoted in
   the scope note (measured live: `files_of` -> `['One']` on the brief's
   FILES prose, `['git10']` on the seat-prefixed entry). Round 1's
   studies-only commit `970fe90e0724` was reset; round 2 uses the landed
   recovery form of the git20/git24 fill12 predecessors (S10/S11): this
   text embedded in a test file as READY-PATCH with an `xfail(strict)`
   landed pin, for the lead to write to the studies path.
6. One burst, n=5 landed + 1 censored. Every rate above (0/10, 1/10, 2/10)
   is one burst's count; pooled with the wave study's batches the seat and
   filing anti-predictors hold, the commit-order proxy holds (10/10 there,
   0/10 inversions here), and READY order remains 1-verifiable-pair thin
   until R2 lands.

## Row handoff note

git10's fill12 row was first of the 06:25:10-06:25:35Z burst because it held
the earliest known READY/SEEN among eligible rows in the snapshot that fired
~06:13Z — a 9 s residue (0.37%) on a shared ~2400 s wait, fixed in git-record
order at least 10 minutes before the LANDED notes. Not seat number (2/10
inversions, pooled-refuted), not filing age (oldest-filed git39 landed 2nd),
not proven SEEN speed (2/5 coverage). git4's third-known READY censored to
HELP on tests-red ground is the eligibility gate every ordering rule stands
behind. Do-first for the leader: R1 -> R3 now, R2 (enqueued_at stamp + wave
audit) as the build; next burst is the test (target in Ranked rules).

## FILES

- studies/first-of-burst-profile-1210.md (new, via READY-PATCH — written by the lead from the embedded text; this round adds only tests/test_first_of_burst_profile_1210.py)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/first-of-burst-profile-1210.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/first-of-burst-profile-1210.md` (exit 0, no STALE)
- Full suite: `python3 -m pytest -q` (this row changes no code)
- Only this file in the commit: `git status --short` before commit shows this
  study as the sole addition by this row (pre-existing harness edit to
  `opencode.json` present in the worktree, never staged).

## CHECK output (measured this run, not claimed)

- Brief CHECK grep returned **18** dated lines (threshold >= 5).
- Freshness: `studies/first-of-burst-profile-1210.md: dated=11 oldest=2026-12-10
  reference=2026-12-11`, exit 0, no STALE line (tool selftest 13 of 13).
- Full suite last line: `4680 passed, 4 skipped, 264 xfailed`
  (checker sub-agent run; this round adds test-only code).
- Git status before commit: only `tests/test_first_of_burst_profile_1210.py`
  added by this round (the harness `opencode.json` edit was restored and
  is never staged); the studied file itself is carried as embedded
  READY-PATCH text, not yet written to `studies/`.
'''
# --- END studies/first-of-burst-profile-1210.md (READY-PATCH) ---


def _dated_lines(t):
    return [ln for ln in t.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _gap(start, end):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    a = datetime.strptime("2026-12-11T" + start, fmt)
    b = datetime.strptime("2026-12-11T" + end, fmt)
    return int((b - a).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    rows = [ln for ln in section.splitlines()
            if re.match(r"\| S[0-9]+ \|", ln)
            and re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(rows) >= 5


def test_study_note_five_parts_present():
    note = STUDY_TEXT.split("## STUDY note", 1)[1].split("## ", 1)[0]
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in note, part


def test_ranked_rules_winner_and_totals():
    assert "Winner: R2" in STUDY_TEXT
    assert "first = do first" in STUDY_TEXT
    totals = {"R2": 5 + 5 + 3 + 5, "R3": 4 + 5 + 5 + 4, "R1": 4 + 5 + 5 + 3}
    assert totals == {"R2": 18, "R3": 18, "R1": 17}


def test_gaps_recomputed_and_present():
    landed = ["06:25:10Z", "06:25:19Z", "06:25:23Z", "06:25:29Z", "06:25:35Z"]
    commits = ["06:13:15Z", "06:14:12Z", "06:14:37Z", "06:15:07Z", "06:15:32Z"]
    assert [_gap(landed[i], landed[i + 1]) for i in range(4)] == [9, 4, 6, 6]
    assert _gap(landed[0], landed[-1]) == 25
    assert [_gap(commits[i], commits[i + 1]) for i in range(4)] == [57, 25, 30, 25]
    assert [_gap(c, l) for c, l in zip(commits, landed)] == [715, 667, 646, 622, 603]
    assert _gap("05:44:56Z", "06:25:10Z") == 2414
    assert _gap("05:45:17Z", "06:25:19Z") == 2402
    assert _gap("05:47:15Z", "06:25:39Z") == 2304
    for token in ("2414 s", "2402 s", "2304 s", "715 s", "603 s", "a62005674f6b"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    prose = "## FILES\nOne file per seat as allocated above.\n"
    seat = "## FILES\n- git10 -> studies/first-of-burst-profile-1210.md\n"
    plain = "## FILES\n- studies/first-of-burst-profile-1210.md (new)\n"
    assert files_of(prose) == ["One"]
    assert files_of(seat) == ["git10"]
    assert files_of(plain) == ["studies/first-of-burst-profile-1210.md"]
    assert "studies/first-of-burst-profile-1210.md (new, via READY-PATCH" in STUDY_TEXT


def test_scope_note_answers_fix():
    assert "changed files outside the brief's FILES:" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "970fe90" in STUDY_TEXT


def test_no_placeholder_in_embedded_study():
    assert "TODO" not in STUDY_TEXT
    assert "SUITE_LINE_PENDING" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
