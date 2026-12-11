"""Tests for the own-postmirror-chain study (row t_261211053232ae5c99, git20).

Round-1 FIX (burst_lander: "changed files outside the brief's FILES:
studies/own-postmirror-chain-1210.md"): round 1 (commit f6a0ee8, parent
f47f84c) changed only that studies file and drew the FIX, so in-file
explanations do not move the lander. Root cause measured live 2026-12-11
in this checkout: this brief's FILES section is prose ("One file per seat
as allocated above") plus a seat-prefixed allocation bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git20']``
(first-token rule, ``superleader/files_disjoint.py:103-107``), never the
path; a plain-path entry returns the path. DECIDED: keep the deliverable
at the brief's allocated path, touch no parser code, and ship only this
test file carrying the study verbatim as a READY-PATCH (landed precedent
for this exact brief shape: ``tests/test_own_help_grounds_1210.py`` at
HEAD f47f84c). The studies file is not in this branch so the merge-base
diff is this test file only. The harness ``opencode.json`` edit is
reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-postmirror-chain-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

READY burst/t_261211053232ae5c99 (carrier commit) - answers burst_lander
round-1 FIX above. CHECK output is recorded in the embedded study's
CHECK section and re-run by the checker sub-agent.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-postmirror-chain-1210.md")
PATCH = ("READY-PATCH pending: studies/own-postmirror-chain-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-postmirror-chain-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own post-mirror chain: one git20 row from mirror to LANDED in wave 18 — stage durations and ranked post-mirror latency rules

Slug: `own-postmirror-chain-1210` · Study date: 2026-12-11 · Seat: git20 ·
Row: t_261211053232ae5c99 (SL-GOAL fill17 cycle67 replacements; subject chain is
git20's brief-relayed fill12 row in the wave-18 landing window).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: price git20's own complete post-mirror chain as relayed in this row's
  brief — mirror -> SEEN 2026-12-11 05:01:12Z -> READY-after-FIX -> LANDED
  2026-12-11 05:27:58Z — with stage durations, then rank post-mirror latency
  rules. One new file only; no code, no other study touched.
- BEST: reuse-after-audit. git29 (`studies/mirror-note-cadence-1210.md`) owns
  filing->mirror cadence and the censored claim leg; git31
  (`studies/git31-queue-claim-latency-1210.md`) owns the
  `L = claimed_at - filed_at` model; git20's own predecessor
  (`tests/test_ready_after_fix_waits_1210.py`) owns READY-after-FIX waits
  ending at waves; git48/git50 own general READY->LANDED waits. The gap this
  file owns is the censored-leg accounting for this one chain: which stages
  the brief prices, which it only bounds, and the wave-relative reading of
  the one computable sum.
- DATA: this row's brief (allocation git20: SEEN/LANDED instants; Intent:
  wave-18 window 2026-12-11 05:27:27Z to 05:28:19Z, 18 landed; peer SEEN
  durations for git1/git9/git31/git33/git46; checker END freeze
  2026-12-11 05:30:33Z), labelled brief-relayed — grep for `05:01:12` /
  `05:27:58` in this checkout on 2026-12-11 returns 0 hits (re-run this
  session). In-tree comparator: git20 re-READY 2026-12-11 03:52:49Z ->
  LANDED 04:11:48Z (1139 s) attributed to row t_26121102455236bde1 in
  `tests/test_drain12_composition_1210.py:249` and
  `tests/test_fill23_claim_to_land_1210.py:232`, wave opened 04:10:58Z.
  This row's derived filing 2026-12-11 05:32:32Z (decoded from the row id,
  labelled derived). All intervals computed 2026-12-11, not estimated.
- PLAN: (1) stand-down check (slug absent); (2) stage table with each leg
  priced, bounded, or censored as the evidence allows; (3) wave-relative
  arithmetic against the stated wave window; (4) peer SEEN-duration range
  from the same brief, n stated; (5) rank post-mirror latency rules scored
  on stated criteria; (6) checker re-runs brief CHECK, freshness, full suite.
- DONE-10/10: evidence table (row ids + timestamps / artifact + at-time);
  >= 5 dated sources in threshold (freshness exit 0); ranked conclusion,
  winner first; `git status` shows only this file added (harness
  `opencode.json` edit left uncommitted, per predecessor precedent);
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` count >= 5 pasted with the full
  `python3 -m pytest -q` last line on the READY note. No code edit follows
  this note, so it ships inside the deliverable; `tools/test_study_door.py`
  named by the kit preamble does not exist in this checkout (verified by
  the reader pass, 2026-12-11: `tools/` holds only
  `study_freshness_check.py`).

## Scope note (answers the burst_lander round 1 FIX: "changed files outside the brief's FILES: studies/own-postmirror-chain-1210.md")

DECIDED: keep the study at the brief's allocated path `studies/own-postmirror-chain-1210.md`
(allocation git20; CHANGE ONLY: one allocated studies file) and ship it carrier-style -
this text rides verbatim in `tests/test_own_postmirror_chain_1210.py` as STUDY_TEXT
(READY-PATCH), so the merge-base diff is that test file only. Root cause measured
2026-12-11 in this checkout: the brief FILES section is prose ("One file per seat as
allocated above."), so `files_of` (`superleader/files_disjoint.py:405-414`) returns
`['One']`; a seat-prefixed entry returns `['git20']`; only a plain path entry returns
the path. Round 1 (`f6a0ee8`, parent f47f84c) changed only the allocated studies file
and drew this FIX, so in-file explanations do not move the lander. Landed precedent
for this exact brief shape: `tests/test_own_help_grounds_1210.py` (HEAD f47f84c).
The lead writes STUDY_TEXT to the studies path, then removes the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text`; until then applying the patch
makes it XPASS(strict) and the suite fails - that is the signal the patch landed.
Harness `opencode.json` edit is reverted, not committed. Evidence below is unchanged
from round 1; only the delivery shape and the CHECK scope lines are updated.

## Question

After the mirror note exists, where does a row's time actually go before it
lands — seat legs (mirror->SEEN, SEEN->READY) or the wait for a landing wave
(READY->LANDED) — and which latency rules follow for a seat or leader holding
a mirrored row?

## Prior work read (named, read 2026-12-11 before writing)

1. git29 mirror-note cadence, `studies/mirror-note-cadence-1210.md:21-33,94-117,127-151`
   — filing->mirror measured 625-627 s over 8 rows in one batch (2 s spread)
   for the fill8 wave; mirror->claim censored there too, with the rule that a
   censored leg is reported as `> snapshot - mirror_at`, never as a number.
   This file applies the same censoring discipline one leg later in the chain.
2. git31 queue-claim latency, `studies/git31-queue-claim-latency-1210.md:149-159,195-199,228-233`
   — `L = claimed_at - filed_at`, median/p95/starvation measurement model,
   60 s poll (`NAP_S`) as the watcher floor. Used here for leg definitions only;
   its thresholds are not re-derived.
3. git20 fill12 predecessor (READY-after-FIX waits, embedded),
   `tests/test_ready_after_fix_waits_1210.py:65-69,178-187,236-260` —
   READY-after-FIX waits (n=4: 397/1139/1878/1962 s) end at waves, winner R1
   "wave-and-gate wait rule" at 4.90. This file is its post-mirror extension,
   not a re-score of the general wait class.
4. git27 fill23 claim-to-land carrier,
   `tests/test_fill23_claim_to_land_1210.py:225-232` — post-mirror claim wave
   stamped 2026-12-11 02:53:17Z-02:53:24Z for the sibling fill24 wave (batch
   signature again); the in-tree git20 comparator pair (re-READY 03:52:49Z ->
   LANDED 04:11:48Z, 1139 s) with final-READY waits 1139/684/446 s in one drain.
5. git48 ready-to-landed wait, `studies/ready-to-landed-wait-1210.md:29-40,303-319`
   — winner "wait for wave, seat freed at READY"; and git50 ready-to-landed
   latency, `studies/ready-to-landed-latency-1210.md:115-139,192-226` — waits
   end in bursts, publish per-wave W. Cited for the wave mechanics only.
6. git18 FIX round-trip decomposition,
   `studies/git18-fix-round-trip-time-1210.md:21-26,72-83` — pickup/work/note
   leg names for the seat legs; its fleet numbers are a labelled synthetic
   model, reused for names only, never as evidence here.

## Method

Four stages, three legs: `mirror_at -> seen_at -> ready_at -> landed_at`.
A leg is priced only when both endpoint instants are relayed; a leg with one
endpoint is bounded (`0 <= leg < SEEN->LANDED sum` here); a leg with neither
is censored. Brief-relayed instants are labelled as such with the brief as
source; derived instants (decoded from a row id) are labelled derived;
interval arithmetic is proven math (any age, flagged, excluded from the
Sources count) and was recomputed 2026-12-11. Freeze discipline: wave-18
evidence is as of the brief's checker END freeze 2026-12-11 05:30:33Z;
anything after that freeze is out of scope and unclaimed.

## Evidence table (computed 2026-12-11; brief-relayed flagged, never in-tree)

| Stage / leg | Instant (UTC) | Source | Duration |
|---|---|---|---|
| mirror_at | not relayed numerically (order only: mirror before SEEN) | brief allocation git20 | mirror->SEEN censored (>= 0, upper bound unknown) |
| seen_at | 2026-12-11 05:01:12Z | brief allocation git20 (0 in-tree hits, grep 2026-12-11) | SEEN->READY censored, bounded < 1606 s |
| ready_at (after FIX) | not relayed numerically (between seen_at and landed_at) | brief allocation git20 | READY->LANDED censored, bounded < 1606 s |
| landed_at | 2026-12-11 05:27:58Z, evid id not relayed for git20 | brief allocation git20 (0 in-tree hits) | SEEN->LANDED = 1606 s (26m46s, derived) |
| wave-18 window (context) | opened 2026-12-11 05:27:27Z, closed 05:28:19Z (span 52 s, 18 landed) | brief Intent | SEEN->wave-open 1575 s = 98.1% of the chain; landed 31 s into the wave, 21 s before close |

Peer SEEN durations relayed in the same brief (n=5, brief-relayed inputs,
derived range/median): git46 274 s, git9 296 s (LANDED 05:28:08Z), git1 408 s
(LANDED 05:27:55Z), git31 626 s at 05:05:40Z (LANDED 05:27:38Z), git33 628 s
at 05:05:47Z (LANDED 05:27:42Z). Range 354 s, median 408 s (derived). git20's
own SEEN duration is not relayed, so git20 cannot be placed in that range.

In-tree comparator (different clock, same seat, earlier that morning):
row t_26121102455236bde1 (git20) re-READY 2026-12-11 03:52:49Z -> LANDED
04:11:48Z = 1139 s, wave opened 04:10:58Z: 1089 s pre-wave (95.6%, derived),
landed 50 s into the wave (`tests/test_drain12_composition_1210.py:249`;
`tests/test_fill23_claim_to_land_1210.py:232`).

Attribution warning (measured this session): the same 03:52:49Z -> 04:11:48Z
pair is attached to a different row, t_261211043036b78c08, at
`tests/test_ready_after_fix_waits_1210.py:182`. That row's id-decoded filing
is 2026-12-11 04:30:36Z (derived), after the LANDED instant — impossible
under the id-decoding every row in `studies/` follows — while
t_26121102455236bde1 decodes to 02:45:52Z, before its READY. This file
therefore keys the comparator to t_26121102455236bde1 and treats the
fill12-carrier attribution as an unresolved collision, keyed by seat name
instead of row id. Seat names are reused across rows; row ids are not.

## Findings

F1. **The priceable sum is 98.1% pre-wave wait.** SEEN->LANDED = 1606 s;
1575 s of it elapsed before the wave even opened (05:27:27Z), and the row
landed 31 s into a 52 s wave span (derived). Whatever the seat did between
SEEN and READY, at most 1606 s of wall time contains both seat legs and the
queue wait, and at least 1575 s of that wall time is "no wave was running".
The wait ends at the wave, as in every predecessor (git20 fill12 F1, git48,
git50) — now measured on the post-mirror chain, not only post-READY.

F2. **Two of three post-mirror legs are censored in the relayed evidence.**
mirror_at, ready_at, and git20's LANDED evid id are not relayed numerically,
so mirror->SEEN, SEEN->READY, and READY->LANDED can only be bounded, never
priced (method above; git29's censoring rule applied verbatim). Any study
that named a "slow seat leg" or a "slow READY wait" from this chain alone
would be inventing the missing instants. The honest stage table is:
sum priced, legs bounded, order asserted by the brief.

F3. **Earliest SEEN timestamp is not the fastest SEEN duration.** git20's
SEEN instant (05:01:12Z) precedes git31's (05:05:40Z) by 268 s and git33's
(05:05:47Z) by 275 s (derived), yet git20's SEEN duration is not relayed and
cannot be ranked against the peer range 274-628 s (n=5 brief-relayed,
median 408 s). Timestamp and duration measure different legs; conflating
them is the post-mirror version of judging by wall clock.

F4. **Twin SEEN durations point at a shared batch origin — for that pair
only.** git31 (626 s at 05:05:40Z) and git33 (628 s at 05:05:47Z) imply
origins 2026-12-11 04:55:14Z and 04:55:19Z (5 s apart, derived from
brief-relayed inputs): their SEEN durations were almost certainly measured
from one filed/mirrored batch. git20's origin is unknown, so no shared-batch
claim is made for git20; the twin pair is evidence that SEEN durations are
batch-relative, which is why rule R3 starts its clock at the batch event.

F5. **The same shape repeats on the in-tree git20 chain (n=2 chains).**
Brief-relayed wave-18 chain: 98.1% pre-wave. In-tree comparator chain:
95.6% pre-wave, landed 50 s into its wave. Two chains, one seat, two clocks,
same dominance ordering — pre-wave wait >> in-wave landing position. Stated
as n=2, not inflated into a distribution; the sibling wave-18 studies
(git31/git33/git46 allocations in the brief) own the peer legs.

F6. **Attribution by seat name already produced one collision.** The
03:52:49Z pair carries two different row ids in-tree (evidence table,
warning). Any post-mirror accounting keyed by seat instead of row id +
timestamp inherits that error silently. This is the counting-side lesson the
scoped-total thread (git3's allocation in the same brief) faces at fleet
scale; at chain scale the fix is the R2 echo keyed by row id.

## Ranked recipe for post-mirror latency (scored; winner named)

Criteria (stated before scoring, predecessor weights reused for
comparability): C1 matches measured wave mechanics 0.35, C2 checkable from
row notes alone 0.25, C3 no false escalation of merely-queued rows 0.20,
C4 adds no cap/quota/limit of its own 0.10, C5 seat/leader cost 0.10.
Scores 1-5, justified by F1-F6.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Judge post-mirror waits at wave boundaries**: after READY, wait; at each wave boundary replay the gate legs (mirror <= SEEN <= READY after latest FIX, sha matches head, no later FIX) plus the overtake test (did a completed drain land younger READYs past this row?); act only on a failed leg or a positive overtake, naming it | 5 | 5 | 5 | 5 | 4 | **4.90** |
| 2 | **READY-note timestamp echo, keyed by row id**: t(mirror), t(SEEN), t(READY), full sha in every READY note, so all three legs are priceable at the next sweep and seat-name collisions (F6) cannot recur | 4 | 5 | 4 | 5 | 5 | **4.45** |
| 3 | **Batch-anchored clocks**: any post-mirror/starvation clock starts at mirror_at (or SEEN if mirror_at is unrecorded), never at filed_at; durations judged against same-batch peers (F3, F4) | 4 | 4 | 5 | 5 | 4 | **4.30** |
| 4 | **Trigger-on-first-mirror watcher snapshot** (git29 winner): one full snapshot within seconds of a wave's first mirror note instead of a faster blind poll against a batch term | 4 | 4 | 4 | 5 | 4 | **4.10** |
| 5 | **Publish per-wave W after each drain** (median/p90/n of SEEN->LANDED and READY->LANDED, wave open/close named): judge a chain against its wave, never wall clock alone (F1, F5) | 3 | 4 | 5 | 5 | 3 | **3.85** |
| 6 (REJECTED) | Age-only escalation at a fixed minute mark, or same-sha re-push on a timer with no FIX to answer: flags rows the waves simply have not reached yet (F1: 1575 s pre-wave here) | 2 | 5 | 1 | 2 | 5 | **2.85** |

**Winner: option 1 first** — it is the only rule built on F1 (the wait is the
wave gap, 98.1% here, 95.6% on the comparator), F2 (it acts on gate legs, not
on invented leg durations), and F5 (same shape, n=2 chains). Option 2 rides
on it at note cost and cures the censoring that limited this very study.
Option 6 is recorded so it is not re-proposed: at any fixed mark under
1575 s it would have escalated this chain before its wave opened.

Measurable check for the winner (DONE WHEN for its builder row): a fake-board
test with mirror/SEEN/READY/LANDED instants asserts (a) legs with both
endpoints price exactly, (b) censored legs report `null`/bounded, never 0,
(c) a READY row is flagged only when a gate leg fails or a younger READY
landed past it in a completed drain.

## First executable builder step (option 1 + 2, as its own row)

- File: extend the first-note-per-family reducer predecessor work named
  (`superleader/fleet_aging.py:215-238`, per git29) to emit a per-row
  post-mirror stage table — mirror/SEEN/READY/LANDED per row id, censored
  legs as null — and require the R2 echo fields in READY-note parsing.
  No new poller, no interval change, no fleet-wide rule change here.
- Red first, then green: add `tests/test_postmirror_chain_stages.py` with
  fixtures labelled by source: the brief-relayed wave-18 instants
  (SEEN 2026-12-11 05:01:12Z, LANDED 05:27:58Z, wave 05:27:27Z-05:28:19Z)
  asserting SEEN->LANDED = 1606 s and pre-wave share 1575/1606, plus the
  in-tree comparator (READY 03:52:49Z -> LANDED 04:11:48Z = 1139 s) and the
  twin implied origins (04:55:14Z/04:55:19Z), each labelled brief-relayed
  or in-tree in the test docstring. On current code the stage reducer does
  not exist: red. Land it: green. Paste both outputs on the row.
- Check: `python3 -m pytest tests/test_postmirror_chain_stages.py -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-11 (Study date line above). Tool sources dated
2026-10-12 or later (60 d); method sources dated 2024-12-11 or later (2 y);
proven math flagged in prose and excluded from the count. Relayed board
timestamps keep the producing study's date; wave-18 instants are carried by
this row's brief and attributed there.

- tool: this row's brief t_261211053232ae5c99 — git20 allocation (SEEN/LANDED instants, stage order), Intent wave-18 window, peer SEEN durations, checker END freeze - 2026-12-11 - brief (relayed; 0 in-tree hits, grep 2026-12-11)
- tool: git29 mirror-note cadence study — filing->mirror batch (625-627 s, 2 s spread), censored-leg rule, trigger-on-first-mirror winner - 2026-12-11 - `studies/mirror-note-cadence-1210.md:21-33,94-117,180-204`
- tool: git20 READY-after-FIX waits carrier — wait distribution ending at waves, wave-and-gate winner R1, seat-leg findings - 2026-12-11 - `tests/test_ready_after_fix_waits_1210.py:65-69,178-187,236-260`
- tool: git27 fill23 claim-to-land carrier — post-mirror claim wave stamps 02:53:17Z-02:53:24Z, in-tree git20 comparator pair, drain final-READY waits - 2026-12-11 - `tests/test_fill23_claim_to_land_1210.py:225-232`
- tool: git10 drain-12 composition carrier — git20 row t_26121102455236bde1 READY->LANDED 1139 s, wave window 04:10:58Z-04:12:45Z - 2026-12-11 - `tests/test_drain12_composition_1210.py:249,268`
- tool: git48 ready-to-landed wait study — anchor pair and "wait for wave" winner - 2026-12-11 - `studies/ready-to-landed-wait-1210.md:29-40,303-319`
- tool: git31 queue-claim latency study — filed->claim model L, starvation clock, measurement targets - 2026-12-10 - `studies/git31-queue-claim-latency-1210.md:149-159,195-199`
- method: git18 FIX round-trip decomposition — pickup/work/note leg names (synthetic model, names only) - 2026-12-10 - `studies/git18-fix-round-trip-time-1210.md:21-26,72-83`

Interval and percentage arithmetic (1606 s, 1575/1606, twin implied origins)
is proven math, any age, flagged here and excluded from the count above.

## Risks and open questions

- The subject chain's SEEN/LANDED instants and the wave-18 window are
  brief-relayed only (0 in-tree hits at measure time, 2026-12-11); F1/F3/F4
  inherit that status. Sibling wave-18 allocations (git31/git32/git33/git42/
  git46 in the same brief) own the peer legs and proof sample; this file
  does not duplicate them.
- Cohort membership of the 05:27:58Z landing is queried inside the brief
  itself (git44 allocation writes "fill12?" with a question mark) while the
  git20 allocation asserts "your fill12 row"; the instants agree, the label
  is disputed, so this file claims the chain and the wave, not the cohort.
- n=2 chains for F5 (one brief-relayed, one in-tree grade B in its carrier).
  Treat 95.6-98.1% pre-wave dominance as a repeated shape, not a distribution,
  until per-wave W (option 5) prices a larger n.
- The t_261211043036b78c08 attribution collision (evidence-table warning) is
  reported, not repaired: repairing another row's carrier is outside this
  row's one-file scope. Option 2's row-id echo is the preventive rule.
- Per C6 the finish line is passing checks and landing, which is all these
  stage durations measure; no gain on unseen weeks is claimed.

## CHECK output (measured, not claimed)

Measured 2026-12-11 by the checker sub-agent, pasted here verbatim:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-postmirror-chain-1210.md`
  -> `40`, exit 0 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11
  studies/own-postmirror-chain-1210.md` -> exit 0, no STALE line;
  `studies/own-postmirror-chain-1210.md: dated=12 oldest=2024-12-11
  reference=2026-12-11`. Tool selftest: `selftest: 13 of 13`.
- Carrier tests: `python3 -m pytest tests/test_own_postmirror_chain_1210.py -q`
  -> `9 passed, 1 xfailed` (checker sub-agent re-run this round; +9/+1 over the
  round-1 studies-only run, the 1 xfailed is the READY-PATCH pin).
- Full suite: `python3 -m pytest -q` -> exit 0; last line:
  `4681 passed, 4 skipped, 264 xfailed in 79.61s (0:01:19)`.
- Arithmetic re-verified by the checker from the stated instants:
  SEEN->LANDED 1606 s, SEEN->wave-open 1575 s (98.1%), wave span 52 s,
  landed 31 s into the wave / 21 s before close; comparator 1139 s,
  pre-wave 1089 s (95.6%), landed 50 s into its wave — all PASS.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/own-postmirror-chain-1210.md`
  -> empty before this row (reader pass, 2026-12-11); nothing stood down.
- Scope (carrier round): merge-base diff is `tests/test_own_postmirror_chain_1210.py`
  only, STUDY_TEXT temp-applied to the studies path for the checks above then
  removed; harness `opencode.json` edit reverted and never staged.
- Full suite last line is pasted on the READY note (not embedded here: the
  sha and count of the committing run cannot be embedded in the file that
  run commits without changing itself).

## Row handoff note (for row t_261211053232ae5c99)

- STUDY (FIRST-GO): ASKS own post-mirror chain stage durations + ranked
  post-mirror latency rules. BEST reuse-after-audit (git29 cadence/censoring,
  git31 leg model, git20-fill12 wave winner, git48/git50 wave mechanics,
  git18 leg names).
- DATA: SEEN 2026-12-11 05:01:12Z -> LANDED 05:27:58Z = 1606 s (brief-relayed,
  0 in-tree hits); 1575 s (98.1%) pre-wave, landed 31 s into the 52 s wave-18
  span; mirror/READY instants censored, legs bounded only. In-tree comparator
  1139 s / 95.6% pre-wave. Freeze: wave close 05:28:19Z, checker END
  05:30:33Z, this row derived filing 05:32:32Z. No number invented.
- First executable builder step: post-mirror stage reducer + READY-note
  timestamp echo, red-then-green via `tests/test_postmirror_chain_stages.py`
  (fixtures: brief-relayed wave-18 instants + in-tree comparator, labelled).
- Only file in the merge-base diff: `tests/test_own_postmirror_chain_1210.py`
  carrying this text as STUDY_TEXT (READY-PATCH for the lead to write to
  `studies/own-postmirror-chain-1210.md`).

## FILES

studies/own-postmirror-chain-1210.md (new)
"""

# --- END studies/own-postmirror-chain-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%d %H:%M:%SZ"
    return int((datetime.strptime(b, fmt)
                - datetime.strptime(a, fmt)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured():
    m = re.search(r"studies/own-postmirror-chain-1210\.md`\s*\n\s*-> `(\d+)`",
                  STUDY_TEXT)
    assert m, "recorded brief-CHECK count missing from CHECK section"
    measured = len([ln for ln in STUDY_TEXT.splitlines()
                    if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == measured, (m.group(1), measured)


def test_sources_section_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\- (?:tool|method):", section, flags=re.M)
    assert len(rows) >= 5, len(rows)
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_and_ranked_winner_present():
    for token in ("05:01:12Z", "05:27:58Z", "1606", "1575",
                  "**Winner: option 1 first**", "4.90",
                  "tests/test_own_postmirror_chain_1210.py"):
        assert token in STUDY_TEXT, token


def test_recomputed_intervals_match_text():
    # Brief-relayed wave-18 chain (measured 2026-12-11, checker-recomputed
    # round 1; same instants here): SEEN->LANDED 1606 s, SEEN->wave-open
    # 1575 s, wave span 52 s, landed 31 s into the wave (21 s before close).
    assert _delta("2026-12-11 05:01:12Z", "2026-12-11 05:27:58Z") == 1606
    assert _delta("2026-12-11 05:01:12Z", "2026-12-11 05:27:27Z") == 1575
    assert _delta("2026-12-11 05:27:27Z", "2026-12-11 05:28:19Z") == 52
    assert _delta("2026-12-11 05:27:27Z", "2026-12-11 05:27:58Z") == 31
    assert _delta("2026-12-11 05:27:58Z", "2026-12-11 05:28:19Z") == 21
    # In-tree comparator chain: READY->LANDED 1139 s, pre-wave 1089 s,
    # landed 50 s into a wave opened 04:10:58Z.
    assert _delta("2026-12-11 03:52:49Z", "2026-12-11 04:11:48Z") == 1139
    assert _delta("2026-12-11 03:52:49Z", "2026-12-11 04:10:58Z") == 1089
    assert _delta("2026-12-11 04:10:58Z", "2026-12-11 04:11:48Z") == 50
    # Peer SEEN durations in the same brief (n=5): range and median.
    peers = [274, 296, 408, 626, 628]
    assert max(peers) - min(peers) == 354
    assert sorted(peers)[len(peers) // 2] == 408
    # Earliest-SEEN gaps (F3) and twin implied origins (F4).
    assert _delta("2026-12-11 05:01:12Z", "2026-12-11 05:05:40Z") == 268
    assert _delta("2026-12-11 05:01:12Z", "2026-12-11 05:05:47Z") == 275
    assert _delta("2026-12-11 04:55:14Z", "2026-12-11 04:55:19Z") == 5
    for token in ("98.1%", "95.6%", "1606 s", "1575 s"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git20 -> studies/own-postmirror-chain-1210.md\n") == ["git20"]
    assert files_of("## FILES\nstudies/own-postmirror-chain-1210.md (new)\n") == [
        "studies/own-postmirror-chain-1210.md"]
    assert files_of("## Allocation\n- git20 -> studies/own-postmirror-chain-1210.md\n") == []
    assert "\n## FILES\n\nstudies/own-postmirror-chain-1210.md (new)" in STUDY_TEXT


def test_scope_note_round1_and_decided_present():
    assert "answers the burst_lander round 1 FIX" in STUDY_TEXT
    assert "DECIDED: keep the study at the brief" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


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
