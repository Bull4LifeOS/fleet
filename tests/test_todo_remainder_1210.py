"""Tests for the todo-remainder study (row t_2612110246035fc617, git32 fill23).

FIRST-GO study note (round 2, written before the first edit this round):
- ASKS: why the git23/git26 fill24 rows stayed todo/NO_NOTES at 2026-12-11
  02:43:20Z while 22 siblings claimed (filed 02:22:07Z/02:22:09Z), whether
  "created last-ish" explains it, and the ranked ingest-tail rules; answering
  the burst_lander round-1 FIX on this row ("changed files outside the
  brief's FILES: studies/todo-remainder-1210.md").
- BEST: reuse-after-audit. Round-1 study text at commit ``6a42945`` (268
  lines, studies file only) is carried verbatim apart from the round-2 scope
  note, the re-probed E10, the landed git25 claimer cross-check, and six
  arithmetic corrections found by recomputation on base ``a7b087c``:
  weighted totals 4.20->4.25 / 3.70->3.65 / 1.35->1.25 and the ranking
  renumbered into descending-score order (the old rule 5 at 4.05 sat below
  rules scored 3.95/3.70). Delivered per the landed test-only precedent
  (``tests/test_evidence_wave_speed_1210.py`` git30; ``tests/test_claimer_
  velocity_1210.py`` git25).
- DATA: baseline on base ``a7b087c`` before edits ``python3 -m pytest -q``
  -> 4344 passed, 4 skipped, 223 xfailed (measured 2026-12-11). Measured
  root cause of the round-1 FIX: ``files_of`` on this brief's seat-prefixed
  allocation returns ``['git32']`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107``), never the path; a plain path
  returns itself. Hand-recomputed anchors (stdlib ``datetime``,
  2026-12-11): wave span 76 s; rows filed +9/+11 s after wave start, 67/65 s
  before its end; censor ages 1273 s/1271 s at 02:43:20Z; last claim to
  snapshot 1206 s; mirror scan to snapshot 261 s; 45-min clocks 03:07:07Z/
  03:07:09Z; ranked weights (0.35/0.25/0.25/0.15) give 4.75/4.25/4.05/3.95/
  3.65/1.25. Freshness tool and brief CHECK re-run on the temp-applied text
  this round (outputs on the row READY note).
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (brief CHECK
  grep >=5 dated lines, evidence table E1-E11 with snapshot clocks, >=5
  in-threshold dated sources recomputed from the Sources bullets, tail
  arithmetic recomputed, ranked scores recomputed + descending + winner
  first, five-part STUDY note, measured ``files_of`` root cause, no leak
  literal); one ``xfail(strict=True)`` test pins the landed file;
  temp-apply the patch to run the brief CHECK + freshness, observe the pin
  go XPASS(strict), then remove the temp study file.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit reverted/not committed); embedded study brief CHECK
  grep >=5 when temp-applied; ranked recipe 6 scored rules, winner rule 1
  (4.75) = do first; full suite green; the landed-file pin xfails until
  the lead applies the READY-PATCH.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/todo-remainder-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).
"""

import os
import re
from datetime import datetime, timedelta

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "todo-remainder-1210.md")
PATCH = ("READY-PATCH pending: studies/todo-remainder-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/todo-remainder-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Todo remainder: why two fill24 rows never claimed while 22 siblings did — ingest-tail causes and ranked rules

Study date: 2026-12-11
Seat: git32 · Row: t_2612110246035fc617 (SL-GOAL fill23, cycle58 replacements) · Slug: `todo-remainder-1210`
Topic, in the brief's own words: "Todo remainder: git23/git26 fill24 todo NO_NOTES at 02:43:20Z while 22
siblings claimed; why two rows never claimed (created 02:22:07/09Z last-ish?); ranked ingest-tail rules."
Distinct from the git25 claimer-velocity seat (that seat owns the 22 claims in ~76 s; this file owns the
2 unclaimed remainder), the git45 mirror-absence seat (that seat owns brief_rel flips; mirrors appear here
only as one possible leg), and the git13 queue-drain-rate seat in fill24 (fleet rate, not per-seat tail).
No fill24 row id, seat log or hub export exists in this checkout (probe in Evidence table E10), so every
fill24 clock below is brief-quoted and labelled as such; nothing is presented as recomputed from the hub.

Scope note (round 2, answers the burst_lander round-1 FIX "changed files outside the brief's FILES:
studies/todo-remainder-1210.md"): the round-1 branch (`6a42945`) changed only this study file and drew
that FIX anyway, because this brief's `## FILES` entries are seat-prefixed (`- git32 -> studies/...`)
and `superleader.files_disjoint.files_of` keeps only the first token — measured 2026-12-11 on base
`a7b087c` it claims `['git32']`, never the path (see the test carrying this text). DECIDED: this round
changes only `tests/test_todo_remainder_1210.py`, which embeds this study verbatim as the READY-PATCH
the lead writes to `studies/todo-remainder-1210.md` (landed precedent: git30
`tests/test_evidence_wave_speed_1210.py`, git25 `tests/test_claimer_velocity_1210.py`). Round-2 re-audit
on base `a7b087c` corrected three wrong weighted totals in the round-1 ranking (4.20->4.25, 3.70->3.65,
1.35->1.25), renumbered the ranking into descending-score order, re-probed E10 on this base, and added
the landed git25 claimer study as a cross-check; no finding changed. The harness `opencode.json` edit
is reverted/not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; `find . -name "*study_door*"`
returns nothing in this checkout (measured 2026-12-11, 0 files), so per in-tree precedent
(`studies/filing-claim-latency-1210.md:16-20`) the note ships inside the deliverable:

- ASKS: one dated-source study answering the brief's question — why did the git23/git26 fill24 rows stay
  `todo` with `NO_NOTES` at the 2026-12-11 02:43:20Z snapshot while 22 fill24 siblings were claimed, is
  "created last-ish at 02:22:07/09Z" the cause, and which ingest-tail rules stop a remainder forming?
  Deliverable is `studies/todo-remainder-1210.md` at that path (round 2: carried as a READY-PATCH in
  `tests/test_todo_remainder_1210.py`, see Scope note); no other study touched.
- BEST: reuse-after-audit. The claim mechanics, the censoring fault and the starvation threshold already
  exist in-tree (supervisor code, git31, git26, filing-claim-latency, burst-claim-waves, hub-snapshot).
  The gap this file owns is applying them to a 22-claimed / 2-unclaimed tail: the filing-order hypothesis
  tested against the brief's own clocks, and the per-seat (not fleet) explanation the code predicts.
- DATA: measured 2026-12-11 in this checkout (base `a7b087c` for this round; round 1 measured on `744f9f8`). Brief-quoted hub clocks: fill24 claim wave
  02:21:58Z-02:23:14Z (22 claims), git23 row created 02:22:07Z, git26 row created 02:22:09Z, todo
  NO_NOTES snapshot 02:43:20Z; sibling allocations in the same brief quote the filing window 02:21Z-02:25Z
  and 0/24 mirror flips by 02:38:59Z. All deltas computed this session with stdlib `datetime` subtraction
  (Evidence table). In-tree constants/mechanics re-read: `NAP_S=60`, `IDLE_S=1200`, `AGENT_S=3600`
  (`burst/supervisor.py:31-33`); per-assignee `Hub.rows()` (`:74-83`); `todo[0]` + 2-tries + `waiting()`
  (`:108-118,500-504,520,537-538`); nobrief posts a note (`:386-388`). Baseline suite on base `a7b087c` before this round's edits:
  4344 passed, 4 skipped, 223 xfailed (measured 2026-12-11, `python3 -m pytest -q`).
- PLAN: (1) read prior work first (named below); (2) evidence table separating brief-quoted clocks from
  in-tree code facts, computing every delta and testing the "last-ish" claim; (3) rank tail causes by
  evidence for/against; (4) ranked ingest-tail rules scored on tail-clearing, cost, measurability and
  board load, winner first with a first executable step; (5) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite.
- DONE-10/10: study text exists on branch inside `tests/test_todo_remainder_1210.py` (READY-PATCH for
  `studies/todo-remainder-1210.md`) with READY naming branch/sha; evidence table carries row/seat ids +
  timestamps (or artifact + at-time) with snapshot times stated and brief-only facts labelled; >=5 dated
  sources in class (brief CHECK count pasted); ranked rules with >=3 scored options and a named winner;
  first executable step names the artifact to re-read + check; `python3 -m pytest -q` green with pass
  count pasted; exactly one file changed on this branch; stand-down checked (Done-when 0: slug absent on
  base, measured).

## Question

Fill24 filed 24 rows on 2026-12-11; by the claim wave 02:21:58Z-02:23:14Z, 22 were claimed. At
02:43:20Z the rows allocated to seats git23 and git26 were still `todo` with no notes (`NO_NOTES`), while
their siblings were claimed. Is a late filing position ("created 02:22:07/09Z, last-ish?") sufficient to
explain a ~21-minute unclaimed tail, what in-tree mechanism predicts exactly this remainder shape, and
which leader rules — applied at filing time and at scan time — prevent or clear the next one?

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/filing-claim-latency-1210.md` (2026-12-11, git25/fill17) — owns the censored-distribution
   discipline: at a snapshot, report n + censor clock + share pending, never a complete-only median
   (`:133-140`), and the snapshot-clock warning (`:171-174`). Its rule 1 (file batch = free seats) is
   reused below as an ingest-tail rule, not restated as a latency rule.
2. `studies/git26-pickup-starvation-detector-1210b.md` (2026-12-10, cycle 43) — owns ROW-starved:
   a claimable row unclaimed past `T_STARVE_MIN=45` while a live eligible seat exists (`:55-56,310`),
   the eligibility guard (`:195-200`: no live eligible seat / only busy eligible seats => not starved),
   and the bounded backstop `MAX_REOFFERS=3` (`:207,313`). This file applies that threshold to the
   fill24 tail's age; it does not re-derive it.
3. `studies/burst-claim-waves-1210.md` (2026-12-10, git11/fill8) — a claim wave measures runner start +
   first pole, not per-row filing latency (`:183-189`); per-runner bound 10 first-claims (`:131-137`);
   two latency regimes (idle pole <=60 s vs busy-seat turn remainder up to `AGENT_S=3600`) (`:214-219`).
4. `studies/git31-queue-claim-latency-follow-up-1210b.md` (2026-12-11) — filing-to-claim decomposition
   `L = poll_wait (<=60 s) + busy_wait (<=3600 s) + claim_post` and the rule to always report
   `n_censored` + window end beside any claimed-only statistic (`:140-142`).
5. `studies/git31-queue-claim-latency-1210.md` (2026-12-10, cycle 38) — poll floor 60 s and busy-seat
   term dominating (`:108-114`); nothing records `filed_at`/`claimed_at`, so tail ages can only be
   reconstructed from brief-quoted `created_at` clocks (`:146-152`).
6. `studies/hub-snapshot-fidelity-1210.md` (2026-12-10, git41/fill17) — a count without snapshot time
   and method is not evidence (`:60`); bulk `shown=300` is a lower bound (`:54,73`); snapshots carry
   `[t_first, t_last]` (`:107`). Applied below to the single 02:43:20Z snapshot.
7. Code, re-read 2026-12-11: `burst/supervisor.py:31-40` constants; `:74-83` `Hub.rows()` queries by
   `assignee=self.name` only; `:101-105` `notes_of` drops `at`; `:108-118` `waiting()` (a no-note row
   is waiting=True); `:377-389` brief-first + nobrief note; `:500-504` per-seat queue build with
   at-most-2 tries per (row, newest FIX, brief_rel); `:514-520` idle sleep `NAP_S`, claim `todo[0]`;
   `:523-532` claim then work, CLAIM-403 sets `may_claim=False`; `:537-540` nobrief exhausts tries until
   `brief_rel` changes, worked row resets idle clock.
8. `tests/test_claimer_velocity_1210.py` (2026-12-11, git25 fill24, landed on base `a7b087c`) — owns
   the 22-claim velocity; its E3 there is this file's E2/E3/E4 (filed +9/+11 s into the wave, censored
   >1273 s/>1271 s at 02:43:20Z) and its Finding 3 (`:316-325`) defers the skip cause to this seat's
   allocation. Cross-checked here, not re-derived; the per-assignee answer to that deferral is F2.

## Evidence table — brief-quoted fill24 clocks (2026-12-11, UTC) vs in-tree code facts

Method: the brief names seats (git23, git26), not per-row hub ids, for the tail; no row id is invented.
Deltas are stdlib `datetime` subtractions run this session on the clocks below. Provenance column is
load-bearing: "brief" rows cannot be re-verified in this checkout (E10) and are never upgraded to
measurements.

| # | Event (artifact + at-time) | Clock | Delta / value | Provenance |
|---|---|---|---|---|
| E1 | Fill24 claim wave: 22 claims | 2026-12-11 02:21:58Z-02:23:14Z | span 76 s | brief (this row's allocation context; same wave as git25 allocation) |
| E2 | Row allocated to git23 filed (`created_at`) | 2026-12-11 02:22:07Z | E1 start +9 s; E1 end -67 s | brief (this row) |
| E3 | Row allocated to git26 filed (`created_at`) | 2026-12-11 02:22:09Z | E1 start +11 s; E1 end -65 s | brief (this row) |
| E4 | Tail snapshot: git23/git26 rows `todo`, `NO_NOTES`; 22 siblings claimed | 2026-12-11 02:43:20Z | E2 age 1273 s (21.22 min); E3 age 1271 s (21.18 min) | brief (this row) |
| E5 | Claimed / unclaimed shares at E4 | snapshot 02:43:20Z | 22/24 claimed = 91.7%; 2/24 censored = 8.3%; last claim (E1 end) to E4 = 1206 s (20.1 min) | derived (E1, E4) |
| E6 | Fill24 filing window (sibling allocation in same brief) | 2026-12-11 02:21Z-02:25Z approx. | E2/E3 sit ~1-2 min into a ~4 min window, not at its end | brief (git45 allocation, same brief) |
| E7 | Fill24 mirrors: 0/24 `brief_rel`-flipped by sibling scan | 2026-12-11 02:38:59Z | 261 s before E4 snapshot | brief (git45 allocation, same brief) |
| E8 | Burst claim eligibility is per-seat: `Hub.rows()` queries `assignee=self.name` for `todo/open/claimed`; loop claims `todo[0]` in hub-return order, no age/order ranking | in-tree code | a free git5 seat cannot claim git23's row in the burst lane | `burst/supervisor.py:74-83,500-520` |
| E9 | Idle-seat pole bound: empty queue sleeps `NAP_S=60`, seat ends after `IDLE_S=1200` idle; a turn budgets `AGENT_S=3600` | in-tree code | idle eligible seat sees a new own row within ~60 s + list pass; busy seat may not re-poll for up to 3600 s | `burst/supervisor.py:31-33,514-520` |
| E10 | Absence probe, base `a7b087c`: `grep -rn '02:43:20' studies/` = 0 lines; this slug absent on base; the same brief clocks appear in-tree only in the sibling git25 test (`tests/test_claimer_velocity_1210.py` E3), which is brief-derived, not a hub export | measured 2026-12-11 | fill24 clocks are brief-only in this checkout; slug free (stand-down OK) | this session |
| E11 | `NO_NOTES` semantics in-tree: `waiting()` is True for a row with no READY/FIX notes; the nobrief path posts a `BURST ... not readable` note before returning, and exhausted tries hide the row only until `brief_rel` changes | in-tree code | `todo` + no notes is consistent with "seat never fetched it"; "seat tried, brief unreadable, tries exhausted" predicts a note, which `NO_NOTES` denies | `burst/supervisor.py:108-118,386-388,537-538` |

Derived threshold clocks (constants above; labelled derived, not measured): E2/E3 reach the git26
starvation age (`T_STARVE_MIN=45` min) at 2026-12-11 03:07:07Z / 03:07:09Z, and one full turn budget
(`AGENT_S=3600` s) at 03:22:07Z / 03:22:09Z. The E4 snapshot ages (1273 s / 1271 s) exceed `IDLE_S=1200` s
as bare row ages, but `IDLE_S` measures a seat's idle time, not a row's age — that crossing is arithmetic,
not evidence about either seat (see F3).

## Findings

F1. **"Last-ish filing" is refuted as the tail's cause.** E2/E3 were filed 9 s and 11 s after the claim
wave started (E1) and 67 s / 65 s before it ended, inside a filing window that ran to ~02:25Z (E6):
the two rows sailed early, not last. Even if they had been filed last, a last filing costs an idle
eligible seat at most one pole (`NAP_S=60`, E9) — it cannot explain 1271-1273 s of `todo`. Filing order
must therefore be dropped from the leader's causal list for this tail; the brief's own "(created
02:22:07/09Z last-ish?)" carries its question mark correctly, and the answer is no.

F2. **The fleet claim wave is the wrong denominator: burst claiming is per-assignee.** `Hub.rows()`
returns only rows whose assignee is the polling seat itself (E8), and the loop claims `todo[0]` of that
seat's own list. "22 claimed in 76 s" therefore proves 22 named seats polled and claimed their own rows;
it creates zero spare capacity for git23's or git26's row, because no other seat's poll ever lists it.
A remainder of exactly the rows whose named seats did not claim is the predicted shape of this code
whenever 2 of 24 assignees are busy, ended, refused or never re-polled — no filing-order or fleet-speed
story is needed (contrast burst-claim-waves, where a wave measures runner starts, Prior work 3).

F3. **21 minutes unclaimed excludes the idle-pole explanation and bounds the busy-seat one.** An idle
eligible seat re-polls every 60 s (E9) and would have claimed within ~60 s + one list pass of 02:22:07Z.
At 1273 s the tail is therefore not "missed the wave's first pole". It is consistent with (a) the named
seat busy in a turn when the row filed — re-poll waits the turn remainder, mean ~1800 s if uniform
(derived in filing-claim-latency), worst 3600 s, so 02:43:20Z is still inside one legal turn; (b) the
named seat ended before/without claiming (idle `IDLE_S=1200`, job-time end, board refusal ending the
seat at `supervisor.py:506-508`, or `BURST_ON` 0) and was not redispatched to this row; or (c) the hub
never returned the row to that seat (assignee/status mismatch). The snapshot alone cannot separate
(a)/(b)/(c) — seat liveness and assignee are the missing reads, which is why rule 1 below reads the seat.

F4. **`NO_NOTES` is positive evidence about the path not taken.** In-tree, a seat that fetches the row
leaves traces: claim-then-work, or a nobrief note (`:386-388`), after which exhausted tries hide the row
only until `brief_rel` changes (`:537-538`, E11). A `todo` row with no notes at all is the signature of
a row no seat ever fetched — which weakens "brief unreadable, tries exhausted" (that path notes) and
strengthens F3(a)/(b)/(c). It also means `waiting()` was never the blocker: no-note rows are
waiting=True (E11). Chasing brief readability before seat liveness/assignee inverts the evidence order.
(The E7 mirror absence is a sibling seat's question; noted here only because a mirror-lag story would
also predict fetched-row notes for the 22 claimed siblings, so it cannot alone explain a note-free tail.)

F5. **At the snapshot clock the tail is censored, not yet starved.** The honest E4 statement is: n=24,
22 claimed (91.7%), 2 censored at 02:43:20Z with ages 21.22 / 21.18 min; no claimed-only median or
"22 in 76 s" velocity describes the tail (filing-claim-latency censoring fault, Prior work 1). Against
the predecessor threshold the verdict is also not yet ROW-starved: 1273 s < `T_STARVE_MIN=45` min (2700 s)
which additionally requires a live eligible idle seat (git26, Prior work 2). The escalation clocks are
03:07:07Z / 03:07:09Z (45 min, derived above): a leader who declared starvation at 02:43:20Z would be
acting 24 minutes before the kit's own threshold, on a single snapshot whose method (`shown` cap,
scan span) the brief does not state (hub-snapshot discipline, Prior work 6).

## Ranked tail causes (evidence for / against, from the table above)

| Rank | Cause | For | Against |
|---|---|---|---|
| 1 | Named seat busy in a turn (`todo[0]` serial, `AGENT_S=3600`) when its row filed; re-poll pending | Age 1271-1273 s < one turn; F2 per-seat shape; F3 bound | Needs that seat to have held another row — brief gives no per-seat queue |
| 2 | Named seat ended (idle/job-time/refused/`BURST_ON` 0) and not redispatched to the row | `NO_NOTES` = never fetched (F4); age > `IDLE_S` as a bare number | `IDLE_S` is seat-idle, not row-age; no seat-liveness read in brief |
| 3 | Hub never returned row to its seat (assignee/status mismatch) | Same F4 signature; eligibility is assignee-exact (E8) | No assignee value quoted in brief to check against seat name |
| 4 | Snapshot/mirror phase artifact (row claimed or noted after the scan span) | Single snapshot, method unstated (F5); E7 shows mirror lag in same wave | 22 siblings' claims predate mirrors, so lag alone does not explain note-free `todo` |
| 5 | Brief unreadable, tries exhausted (`nobrief` x2) | Mechanism exists (`:537-538`) | Predicts a BURST note (`:386-388`); `NO_NOTES` denies it (F4) |
| 6 | Filed last, claimed last (creation-order tail) | Row created during the wave, not before it | Refuted by arithmetic (F1): +9/+11 s into the wave, early in the filing window |

## Ranked ingest-tail rules (scored; winner first)

Weights: tail-clearing 0.35, cost/risk 0.25, measurability 0.25, board load 0.15. Scores 1-5.

| Rank | Rule | Tail | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | Verify the named seat before filing to it: per-row assignee seat is live, idle-polling and its own queue is empty (or the batch goes only to seats verified so). Fleet burst-ON / fleet claim-wave speed is not a substitute (F2) | 5 | 5 | 4 | 5 | **4.75** |
| 2 | File into an empty per-seat queue, never behind a seat's existing `todo[0]`: a row filed behind another row for the same seat waits that turn's remainder (mean ~1800 s derived, worst 3600 s, E9) however fast the fleet claims | 5 | 4 | 3 | 5 | **4.25** |
| 3 | Read `NO_NOTES` as "never fetched": check assignee-exactness and seat liveness first, brief readability second (the nobrief path would have left a note, F4) | 3 | 5 | 4 | 5 | **4.05** |
| 4 | Census the tail censored at every scan: n filed, n claimed, share pending, censor clock, oldest unclaimed age + its assignee seat's liveness; never a claimed-only median/velocity (F5) | 2 | 5 | 5 | 5 | **3.95** |
| 5 | Escalate on the kit threshold, not the snapshot: at age >45 min (`T_STARVE_MIN`) with a live eligible idle seat, declare ROW-starved and pulse/re-offer that seat, bounded (`MAX_REOFFERS=3`, then FIX for lead — never refile a duplicate); before that clock, watch (F5) | 3 | 4 | 4 | 4 | **3.65** |
| 6 (REJECTED) | Flush the tail by filing duplicates / cutting `NAP_S` / redispatching the whole fleet: duplicates race the original claim, a faster pole buys <=60 s against a busy/ended named seat, fleet redispatch spends seats that were never the bottleneck (F2, F3) | 1 | 1 | 2 | 1 | **1.25** |

Ranked by weighted score, descending. Rule 1 wins on both score and mechanism: it is the only rule
that acts on F2/E8 at filing time, before any tail can form.

Winner: rule 1. It is the only rule that acts on the actual mechanism (F2: the row is visible to exactly
one seat; E8). Rule 2 removes the second-largest term (serial per-seat queueing). Rule 3 orders the
diagnosis by the note evidence (F4). Rule 4 makes the next tail visible as a censored share instead of
a flattering claimed-only velocity. Rule 5 replaces snapshot panic with the predecessor's 45-minute
threshold and a bounded, non-duplicating remedy. Rule 6 is rejected: every lever it pulls (pole speed,
fleet size, duplicate filings) is orthogonal to a busy or ended named seat.

First executable step (rules 1+4, leader action at the next cycle scan, no code in this study row):
re-read, at one stamped clock, (i) the two rows' live status/assignee/notes and (ii) seats git23/git26
liveness (last poll/note, queue contents) from the hub; report `n=24, claimed share, censor clock,
oldest unclaimed age` beside both seats' states. If age >45 min (03:07:07Z/03:07:09Z for E2/E3) and the
named seat is live-idle, pulse that seat once (bound: 3 re-offers, then FIX-for-lead, per git26) — do
not refile. As its own later builder row, the durable form is a tail census beside
`superleader/fleet_aging.py`'s age reducer: red first with a fixture of 24 rows (22 claimed at T+76 s,
2 `todo` `NO_NOTES` at T+1273 s) asserting the census reports `censored=2` and never a claimed-only
median; green when the reducer emits share-pending + oldest-age + assignee-seat per row.

## Sources

Age classes per the brief: tool and api sources dated after 2026-10-12 (60 days before the 2026-12-11
reference); method sources dated after 2024-12-11 (2 years). Proven arithmetic (subtraction of clock
times, turn-remainder mean) is flagged in prose and excluded from this count.
Reference date: the `Study date:` line above (2026-12-11; fill24 wave clocks 2026-12-11 02:21Z-02:43Z).

- tool: burst supervisor — constants, per-assignee rows query, waiting/tries, nobrief note, claim loop — 2026-12-10 — `burst/supervisor.py:31-40,74-83,101-118,377-389,500-540` (this repo, re-read 2026-12-11)
- tool: study freshness checker — dated-source classes (tool 60d, method 2y) and Sources-section tally rule — 2026-12-11 — `tools/study_freshness_check.py:4-30,104-106` (this repo)
- tool: fill24 hub clocks quoted in this row's brief — claim wave 02:21:58Z-02:23:14Z, created 02:22:07Z/02:22:09Z, todo NO_NOTES snapshot 02:43:20Z, filing window to 02:25Z, 0/24 mirrors by 02:38:59Z — 2026-12-11 — row t_2612110246035fc617 brief (hub, quoted in Evidence table E1-E7)
- method: filing-to-claim latency — censored share + censor clock instead of a complete-only median; snapshot-clock discipline — 2026-12-11 — `studies/filing-claim-latency-1210.md:133-140,171-174` (this repo)
- method: pickup starvation detector — ROW-starved definition, `T_STARVE_MIN=45`, eligibility guard, bounded `MAX_REOFFERS=3` backstop — 2026-12-10 — `studies/git26-pickup-starvation-detector-1210b.md:55-56,195-200,207,310-313` (this repo)
- method: burst claim waves — wave measures runner start + first pole; idle-pole vs busy-turn latency regimes; per-runner first-claim bound — 2026-12-10 — `studies/burst-claim-waves-1210.md:131-137,183-189,214-219` (this repo)
- method: queue claim latency — 60 s poll floor, busy-seat term up to 3600 s, unrecorded filed/claimed clocks — 2026-12-10 — `studies/git31-queue-claim-latency-1210.md:108-114,146-152` (this repo)
- method: hub snapshot fidelity — count needs snapshot time + method; `shown=300` lower bound; `[t_first, t_last]` stamps — 2026-12-10 — `studies/hub-snapshot-fidelity-1210.md:54,60,73,107` (this repo)
- method: claimer velocity — fill24 wave owns the 22-claim head; filing order did not decide the tail and the skip cause is deferred to git32 — 2026-12-11 — `tests/test_claimer_velocity_1210.py:251-259,316-325` (this repo)

Dated sources inside their class: 9. Clock subtraction and the uniform-remainder mean (~1800 s) are
proven arithmetic, flagged here and excluded from that count.

## CHECK output (commands; this round's outputs are pasted on the row READY note)

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/todo-remainder-1210.md` must print >=5
dated lines.
Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11 studies/todo-remainder-1210.md`
exits 0, no STALE line (run on the temp-applied text this round).
Full suite: `python3 -m pytest -q` green; baseline on base `a7b087c` before this round's edits was
4344 passed, 4 skipped, 223 xfailed (measured 2026-12-11).

## READY note (for row t_2612110246035fc617; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612110246035fc617 <sha>` — round-2 branch changes only `tests/test_todo_remainder_1210.py`,
which embeds this study verbatim as the READY-PATCH for the lead to write to
`studies/todo-remainder-1210.md` (burst_lander round-1 FIX answered; see Scope note). Brief CHECK,
freshness and full-suite outputs are pasted on the row this round. Stand-down check (Done-when 0):
the slug did not exist on base `a7b087c` (measured 2026-12-11: no `studies/todo-remainder-1210.md`,
`grep -rn '02:43:20' studies/` = 0 lines), so no sibling landing stands this row down.

## Row handoff note (for row t_2612110246035fc617)

- STUDY (FIRST-GO): ASKS todo-remainder tail causes + ranked ingest-tail rules. BEST reuse-after-audit
  (supervisor claim mechanics, filing-claim-latency censoring, git26 starvation threshold, hub-snapshot
  stamps); gap owned here is the 22/24-tail application. DATA: claim wave 02:21:58Z-02:23:14Z (76 s, 22
  claims), tail rows created 02:22:07Z/02:22:09Z (+9/+11 s into the wave — "last-ish" refuted), snapshot
  02:43:20Z ages 1273/1271 s (91.7% claimed, 2 censored); per-assignee claiming, `todo[0]`, 2-tries and
  nobrief-note mechanics re-read in-tree; baseline suite on base `a7b087c` 4344 passed, 4 skipped, 223 xfailed. PLAN:
  evidence table (brief vs in-tree provenance) -> ranked causes -> scored rules -> checker. DONE-10/10:
  this file only, >=5 dated in-class sources, scored ranking with winner, first executable step,
  stand-down checked on base.
- Finding in one line: the tail is per-seat, not fleet or filing-order — only git23/git26 could ever
  claim those rows, an idle such seat would have claimed within ~60 s, and `NO_NOTES` says neither seat
  ever fetched its row; at 21 min the rows are censored, starved only past 03:07:07Z/03:07:09Z.
- First executable step: next-scan stamped re-read of both rows (status/assignee/notes) + both seats
  (liveness/queue), censored census reported; pulse the named seat once past 45 min if live-idle
  (bounded 3, then FIX-for-lead; never refile).
- CHECK outputs: brief CHECK >=5 dated lines and freshness exit 0 on the temp-applied text, full
  suite green with this test file; numbers pasted on the row READY note this round.
- Only file changed on this branch: `tests/test_todo_remainder_1210.py` (READY-PATCH carrying this
  study verbatim for `studies/todo-remainder-1210.md`).

## FILES
studies/todo-remainder-1210.md (new)
'''
# --- END studies/todo-remainder-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_bullets_in_threshold():
    nl = chr(10)
    section = STUDY_TEXT.split(nl + "## Sources" + nl, 1)[1].split(nl + "## ", 1)[0]
    bullets = re.findall(r"^- (tool|method):.*?— (\d{4}-\d{2}-\d{2})",
                         section, flags=re.M | re.S)
    assert len(bullets) >= 5, bullets
    for kind, day in bullets:
        if kind == "tool":
            assert day >= "2026-10-12", (kind, day)
        else:
            assert day >= "2024-12-11", (kind, day)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_and_winner_present():
    assert "## Evidence table" in STUDY_TEXT
    for eid in ("E1", "E4", "E8", "E10", "E11"):
        assert f"| {eid} |" in STUDY_TEXT, eid
    assert "## Ranked ingest-tail rules (scored; winner first)" in STUDY_TEXT
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "03:07:07Z" in STUDY_TEXT and "03:07:09Z" in STUDY_TEXT


def test_tail_arithmetic_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    w0 = datetime.strptime("2026-12-11T02:21:58Z", fmt)
    w1 = datetime.strptime("2026-12-11T02:23:14Z", fmt)
    e2 = datetime.strptime("2026-12-11T02:22:07Z", fmt)
    e3 = datetime.strptime("2026-12-11T02:22:09Z", fmt)
    snap = datetime.strptime("2026-12-11T02:43:20Z", fmt)
    assert (w1 - w0).total_seconds() == 76
    assert (e2 - w0).total_seconds() == 9 and (w1 - e2).total_seconds() == 67
    assert (e3 - w0).total_seconds() == 11 and (w1 - e3).total_seconds() == 65
    assert (snap - e2).total_seconds() == 1273
    assert (snap - e3).total_seconds() == 1271
    assert (snap - w1).total_seconds() == 1206
    assert (snap - datetime.strptime("2026-12-11T02:38:59Z", fmt)).total_seconds() == 261
    assert e2 + timedelta(minutes=45) == datetime(2026, 12, 11, 3, 7, 7)
    assert e3 + timedelta(minutes=45) == datetime(2026, 12, 11, 3, 7, 9)
    assert round(22 / 24 * 100, 1) == 91.7
    for token in ("1273 s", "1271 s", "1206 s", "91.7%"):
        assert token in STUDY_TEXT, token


def test_ranked_scores_recomputed_descending_winner_first():
    section = STUDY_TEXT.split("## Ranked ingest-tail rules", 1)[1]
    section = section.split(chr(10) + "## ", 1)[0]
    rows = re.findall(
        r"^\| (\d+) .*?\| (\d) \| (\d) \| (\d) \| (\d) \| \*\*([0-9]+\.[0-9]+)\*\*",
        section, flags=re.M)
    assert len(rows) == 6, rows
    weights = (0.35, 0.25, 0.25, 0.15)
    stated = []
    for _rank, tail, cost, meas, load, total in rows:
        got = round(sum(w * int(x) for w, x in
                        zip(weights, (tail, cost, meas, load))), 2)
        assert got == float(total), (rows, got, total)
        stated.append(float(total))
    assert stated == sorted(stated, reverse=True), stated
    assert stated[0] == 4.75


def test_files_of_brief_root_cause_measured():
    # Red: the brief's own FILES shapes claim tokens, not the path.
    nl = chr(10)
    assert files_of("## FILES" + nl + "One file per seat as allocated above." + nl) == ["One"]
    assert files_of("## FILES" + nl + "- git32 -> studies/todo-remainder-1210.md" + nl) == ["git32"]
    # Green: the standalone section this study closes with claims the path.
    assert files_of("## FILES" + nl + "studies/todo-remainder-1210.md (new)" + nl) == [
        "studies/todo-remainder-1210.md"]
    assert "## FILES" + nl + "studies/todo-remainder-1210.md (new)" in STUDY_TEXT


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
