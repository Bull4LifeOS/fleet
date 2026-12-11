"""Tests for the claim-wave duration study (row t_261211024613246f33, git38).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: FIX round for the fill23 allocation git38 -> the claim-wave duration
  study. Round 1 committed ``studies/claim-wave-duration-1210.md`` alone
  (``6e6c5bb``, 2026-12-11) and drew the lander FIX below. Done-when unchanged:
  evidence table (row ids + timestamps), >=5 dated sources, ranked conclusion
  (first = do first); stand down if the same studies file landed first (it has
  not: absent at HEAD ``a7b087c``, measured 2026-12-11).
- BEST: reuse the round-1 study verbatim (it already meets Done-when 1:
  23 dated lines, 7 dated sources) and change only its delivery form to the
  sibling fill23 carrier that landed on main: a ``tests/`` file carrying the
  study verbatim as a READY-PATCH (git7 ``2ebe939``, git25 ``6faaba8``).
- DATA: board anchors are brief-supplied (claimed4+todo49 at 01:33Z;
  claimed51+todo2 at 02:09:10Z; last flips ~02:13:31Z), labelled as such;
  all spans re-derived by datetime arithmetic 2026-12-11 (2170 s / 261 s /
  2431 s; 46.2 s/flip; 42.6x and 13.4x comparators). Root cause re-measured:
  ``files_of`` keeps only the first token of each FILES entry, so prose FILES
  -> ``['One']`` and a seat-prefixed bullet -> ``['git38']``, never the path.
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study verbatim apart from the FIX answer, delivery wording,
  handoff, Check lines and READY segment, watch green; (3) temp-apply the
  READY-PATCH, run the brief CHECK + freshness tool on the real path, remove
  it; (4) checker sub-agent runs the full suite; (5) restore ``opencode.json``,
  commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5; freshness exit 0 when temp-applied; evidence table with row
  ids + timestamps and >= 5 dated sources; ranked recipe with do-first named;
  full suite green with its pass count on the READY line; one
  ``xfail(strict=True)`` pin fails (XPASS) once the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/claim-wave-duration-1210.md [burst_lander round 1]": round 1 changed
only that file - the exact path the brief allocates to git38 - and drew the
FIX anyway, because the brief's FILES section is prose ("One file per seat as
allocated above.") and its allocation line is seat-prefixed
(``- git38 -> studies/claim-wave-duration-1210.md``), so the lander's parser
can never return the real path (measured above), and no repo diff can rewrite
the board-side brief. DECIDED (round 2): deliver this study the same way the
landed fill23 siblings did - this branch changes ONLY this test file, which
carries the study verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
``studies/claim-wave-duration-1210.md``. The harness ``opencode.json`` edit is
restored, never committed. No finding, number or ranking changes.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/claim-wave-duration-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (6 failed, 2 passed, 1 xfailed),
green after embedding (8 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=25; freshness exit 0 (dated=8, oldest=2026-07-24,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed. Full suite
(checker sub-agent): 4352 passed, 4 skipped, 224 xfailed in 175.13s.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "claim-wave-duration-1210.md")
PATCH = ("READY-PATCH pending: studies/claim-wave-duration-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/claim-wave-duration-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Claim-wave duration: how long the 01:33Z→02:13:31Z flip actually took, and what `updated_at` can and cannot prove

Study date: 2026-12-11
Row: t_261211024613246f33 (SL-GOAL study, git38 fill23/cycle58). Slug:
`claim-wave-duration-1210`, seat git38.
Thresholds applied: tools/APIs dated after 2026-10-12 (60 days), methods dated after
2024-12-11 (2 years), proven math any age with its date named.

## FIX answer (round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/claim-wave-duration-1210.md [burst_lander round 1]`

Round 1 (`6e6c5bb`, 2026-12-11) changed this one study file only - the exact
path the fill23 allocation names for seat git38 - and drew the FIX anyway,
because the brief's `FILES` section is prose ("One file per seat as allocated
above.") and its allocation is seat-prefixed
(`- git38 -> studies/claim-wave-duration-1210.md`), so the lander's parser
(`superleader/files_disjoint.py`, `files_of` keeps only the first token of an
entry) can never return the real path:

```
files_of('## FILES\nOne file per seat as allocated above.\n')                  ->  ['One']
files_of('## FILES\n- git38 -> studies/claim-wave-duration-1210.md\n')          ->  ['git38']
files_of('## FILES\nstudies/claim-wave-duration-1210.md (new)\n')              ->  ['studies/claim-wave-duration-1210.md']
```

No repo diff can rewrite the board-side brief the lander reads. What did land
for this same fill23 brief shape: the sibling test-only carriers - git7 commit
`2ebe939` (`tests/test_ready_todo_resolution_1210.py`) and git25 commit
`6faaba8` (`tests/test_claimer_velocity_1210.py`), both on `main` by
2026-12-11. DECIDED (round 2): deliver this study the same way - this branch
changes only `tests/test_claim_wave_duration_1210.py`, which carries this
study verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/claim-wave-duration-1210.md`; the harness `opencode.json` edit is
restored and never staged. No finding, number or ranking changes from round 1.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/claim-wave-duration-1210.md` answering one question:
  the burst claim wave briefed as claimed4+todo49 at 01:33Z flipping to
  claimed51+todo2 at 02:09:10Z, last flips ~02:13:31Z — what is its duration
  curve, derived from the brief's snapshot anchors, and how (not) to read a
  curve off per-row `updated_at` fields? Done-when (brief): evidence table with
  row ids + timestamps, >=5 dated sources, ranked conclusion (first = do
  first), only this studies file changes, `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5.
- BEST: reuse-after-audit. Nearest predecessor `studies/burst-claim-waves-1210.md`
  (git11/fill8, 2026-12-10) owns wave *decomposition* (restart / same-tick pole /
  door-stall cascade) and the 48-flip/52 s wave of 2026-12-10 21:37:54Z. This
  row owns only the *duration curve of the new wave* between its three briefed
  anchors and the `updated_at` reading rule; it does not re-decide lease,
  fairness, or latency questions owned by git35/git2/git31 studies cited below.
- DATA: the new wave's anchors exist in this clone only as brief-supplied
  aggregates on row t_261211024613246f33 (repo-wide literal grep 2026-12-11:
  `02:09:10`, `02:13:31`, `claimed51`, `todo49`, `fill34` — zero hits). They are
  labelled "brief-supplied, not re-verifiable in-tree" throughout; every rate
  below is labelled (D) derived. In-tree clock constants are read live
  (`burst/supervisor.py:31-40,587`; `superleader/fleet_aging.py:9-11,34-35`).
  Snapshot dates: the brief gives clock times (Z) without a date; 2026-12-11 is
  inferred from the row id/cycle context (the same brief's 02:37Z drain) and is
  flagged as inferred wherever it matters.
- PLAN: (1) reader sweep for slug collision + prior wave studies; (2) arithmetic
  on the three anchors only (span, flips, mean interval, tail share), contrasted
  with the two briefed/in-tree comparators (52 s wave, fill24 76 s wave), each
  labelled; (3) write this file; (4) checker sub-agent re-runs the brief CHECK,
  the freshness tool and the full suite; (5) commit only this file (the
  pre-existing harness edit to `opencode.json` in this worktree is not this
  row's change and stays uncommitted, per the git11 precedent).
- DONE-10/10: file exists; brief CHECK count >= 5; evidence table carries row
  ids + timestamps with provenance; >=5 dated sources in their age classes
  (freshness tool exit 0); ranked recipe with a named do-first; full suite
  green; `git status` shows only this studies file added by this row.

## Question

Between 01:33Z (claimed4+todo49) and 02:13:31Z (last flips), how long did the
claim wave take, what shape does the brief's anchor evidence actually support,
and what would a per-row `updated_at` curve get wrong? Concretely: (a) bound the
duration and the tail from the three anchors; (b) place the wave against the
clocks that can produce a flip (`NAP_S=60` pole, `AGENT_S=3600` turn end, 5 s
seat stagger); (c) give the leader a ranked rule for measuring the *next* wave.

## Prior work read first (fleet first)

1. `studies/burst-claim-waves-1210.md:9-53,113-137` (git11, 2026-12-10) — owns
   wave decomposition by mechanism clocks, the 48-row flip
   2026-12-10 21:37:54Z-21:38:46Z (span 52 s), the per-runner bound (10 seats ×
   5 s stagger = 45 s), and the unbuilt claim-wave log (its recipe item 5).
   This study reuses its comparators and clocks; it measures a new wave's
   duration, which that study did not.
2. `studies/git31-queue-claim-latency-1210.md` + `-follow-up-1210b.md:78,218` —
   row-side pickup latency; key order "newest note time, else
   `updated_at`/`created_at`/`claimed_at` — never `updated_at` as claimed_at".
   The `updated_at` caveat below rests on this.
3. `studies/git4-burst-restart-detection-1210.md:106` — restart-wave detector
   (k>=3 first claims within `5s*k` after quiet >15 min); the fast-clock yardstick.
4. `studies/git2-burst-claim-fairness-refresh-1210b.md:60-65` — same-tick 60 s
   pole race; why an idle fleet flips in one tick, not over 36 minutes.
5. `studies/seat-reaccumulation-1210.md:10,43` — row time keys
   `updated_at`/`created_at`/`claimed_at` (`superleader/fleet_aging.py:34-35`),
   and "`claimed_at` is read in three places and written by none".
6. `burst/supervisor.py:31-40,518,587` — governing constants read live
   2026-12-11: `NAP_S=60` (:32), `PER_RUNNER=10` (:40), seat start stagger
   `time.sleep(5)` (:587), pole sleep `time.sleep(NAP_S)` (:518).

**Gap, stated once:** git11 decomposed waves by mechanism but had only the 52 s
wave's endpoints. Nothing measures a *slow* wave's duration curve, names its
tail, or states what `updated_at` does to such a curve. That is this row.

## Measured evidence

Derived arithmetic is labelled (D); brief aggregates are brief-supplied and not
re-verifiable in-tree (no hub notes/`claimed_at` log in this clone, same gap as
`studies/burst-claim-waves-1210.md:227-232`).

| # | Source (row id / artifact) | Timestamp(s) | Measure | Provenance |
|---|---|---|---|---|
| E1 | Brief of row t_261211024613246f33 (git38 allocation) | 01:33Z (date inferred 2026-12-11, see STUDY note) | claimed4+todo49; total 53 rows (D) | brief-supplied aggregate |
| E2 | Same brief | 02:09:10Z | claimed51+todo2; total 53 (D); net flips A0→A1 = 47 (D) | brief-supplied |
| E3 | Same brief | ~02:13:31Z | "last flips"; parenthetical `(fill34 claimed32+todo2)` — scope/denominator not stated | brief-supplied, ambiguous (Finding 4) |
| E4 | Derived from E1→E2 | span 2170 s = 36 min 10 s (D) | 47 flips; mean interval 46.2 s/flip (D, *not* an observed inter-arrival); 1.30 flips/min (D); claimed share 7.5%→96.2% (D) | derived |
| E5 | Derived from E2→E3 | span 261 s = 4 min 21 s (D) | tail after 96.2% already claimed; A1 is at 89.3% of the A0→A2 span (D) | derived |
| E6 | Derived A0→A2 | span 2431 s = 40 min 31 s (D) | whole-wave mean interval 49.6 s/flip if the final 2 todo flipped (2431/49, D; flip count to A2 not stated in brief) | derived, flip count assumed |
| E7 | `studies/burst-claim-waves-1210.md:121` (git11) | 2026-12-10 21:37:54Z-21:38:46Z | comparator fast wave: 48 flips in 52 s; mean interval 1.08 s (D there) | brief-supplied there, carried |
| E8 | Brief of row t_261211024613246f33, git25 allocation (fill24) | 02:21:58Z-02:23:14Z | comparator recent wave: 22 claims in ~76 s; mean interval 3.45 s/flip (D) | brief-supplied (sibling allocation) |
| E9 | `burst/supervisor.py:32,40,518,587`; `studies/git31-queue-claim-latency-1210.md:108-114` | constants, read 2026-12-11 | idle pole every `NAP_S=60` s; busy seat polls only at turn end, up to `AGENT_S=3600` s; seats start 5 s apart, 10/runner | in-tree code |
| E10 | `superleader/fleet_aging.py:9-11,34-35` | read 2026-12-11 | row age key order: newest note time, else `updated_at`, `created_at`, `claimed_at` — `updated_at` is a *last-touch* key, tried before `claimed_at` | in-tree code |
| E11 | Derived contrasts | — | new-wave mean interval is 42.6× the E7 wave's and 13.4× the E8 wave's (D, from unrounded intervals 2170/47, 52/48, 76/22 s) | derived |

## Sources

Reference date: the study date at the top. Tool/API rows are carried with the
provenance git30 recorded (verified live there 2026-12-10) and git11 reused;
method rows carry publication dates. This row adds no network fetches.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Redis Streams consumer groups: `XPENDING`/`XCLAIM` min-idle-time, `XAUTOCLAIM` (via git30/git11) | 2026-12-10 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | A real claim log records idle-time at claim; the fleet's hub timestamps are the only idle evidence today |
| S2 | BullMQ stalled jobs: worker heartbeat, `maxStalledCount` default 1 (via git30/git11) | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Stall-bounded retry shape behind slow tails (rc125 cascades stamp ~420 s later, git11 Finding 3) |
| S3 | Amazon SQS visibility timeout: expiry re-exposes, extension while working (via git30/git11) | 2026-12-10 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | Clock-based re-exposure needs heartbeat extension — why "wait longer" is not a claim policy |
| S4 | etcd leases: grant TTL, keepalive, revoke (via git30/git11) | 2026-12-10 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | TTL-on-authority semantics a claim timestamp would need to be trustworthy |
| S5 | LeaseGuard: incumbent-preserving admission for privileged LLM agents (arXiv:2609.24077; via git30/git11) | 2026-09-21 | https://arxiv.org/abs/2609.24077 | method (2y) | Expiry-only reclamation can expose a healthy incumbent — duration tails must not be "fixed" by tearing claims |
| S6 | Claim Plane: leases plus monotonic fencing tokens for parallel coding agents (arXiv:2607.21909; via git30/git11) | 2026-07-24 | https://arxiv.org/abs/2607.21909 | method (2y) | Atomic admit + fencing is the shape a future claim log must take; wave counting today has neither |
| S7 | This repo: `burst/supervisor.py` clocks, `superleader/fleet_aging.py` key order | 2026-12-11 | burst/supervisor.py:31-40,518,587; superleader/fleet_aging.py:9-11,34-35 (local) | method (2y) | Every governing length in E9/E10, read live on the study date |

Recent sources inside thresholds: S1-S7 = 7 sources.

## Foundational methods (not counted in the dated tally above)

- Little's law `L = lambda * W` (J. D. C. Little, 1961): proven math, any age,
  flagged not counted. With only E1/E2 anchors, `lambda` (flips/s) and `W`
  (mean wait to flip) are not separately identifiable — the product is bounded
  by the snapshot totals, which is exactly why the curve below is reported as
  bounds and phase shares, not a fitted shape.
- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published
  2019-12-05): proven practice, any age with date named. Synchronized poles
  (`NAP_S=60`) make an idle-fleet wave a one-tick event; a 36-minute wave is
  therefore evidence the fleet was *not* in the idle-pole regime (Finding 2).

## Findings

1. **The wave's duration is bounded, not fitted: 2170 s to 96% claimed, 2431 s
   to last flips (D, E4-E6).** Between anchors nothing is observed: the flip
   curve inside 01:33Z-02:09:10Z could be linear, front-loaded, or back-loaded
   and all three fit E1+E2. Any per-minute curve drawn from these anchors alone
   is invented. What *is* measured: at 89.3% of elapsed span (D) the wave was
   already 96.2% claimed (51/53, D), and the residual 2 todo rows account for
   the final 261 s (D) — a long thin tail, the classic shape when the last
   rows wait on the last busy seats.
2. **By the in-tree clocks, this was a turn-end trickle, not a pole wave or a
   restart wave (ranked hypothesis, E9/E11).** An idle fleet poles every 60 s
   and flips inside one tick (E8: 22 claims/76 s; E7: 48/52 s); a restart wave
   stamps ~5 s spacing per runner. A mean interval of 46.2 s/flip sustained
   over 36 min (D) matches neither: it matches seats finishing turns
   (`AGENT_S=3600` s budget, poll only at turn end) at staggered times.
   Ranked alternatively: (a) friendly — most seats busy at 01:33Z, flips at
   turn ends; (b) filing/redispatch was itself staggered after 01:33Z —
   weakened by E1 (49 rows already stood todo at 01:33Z, total unchanged at
   E2); (c) door stalls/`BURST_ON` cache delayed poles — possible, but the
   brief carries no per-seat rc evidence, so (c) stays unranked evidence-free.
   Leader rule: a wave crossing ~10 min is a busy-fleet wave; expect the
   `AGENT_S` remainder, not the next pole.
3. **`updated_at` cannot carry this curve (E10).** `updated_at` is the first
   row key the aging code tries (`fleet_aging.py:34-35`), ahead of
   `claimed_at`, and it moves on *any* touch — note, pulse, status edit — not
   only on the claim flip. A per-row curve bucketed by `updated_at` would date
   many flips late (post-claim notes) and some early (pre-claim touches),
   manufacturing both a slower rise and a longer tail than the flip events
   had. The snapshot-count method (E1/E2/E3) is immune to this; the per-row
   method is not. Correct per-row keys, in order: claim-event timestamp if the
   board writes one, else newest-note time, else `claimed_at` — never bare
   `updated_at` relabelled as claim time (git31 follow-up:218).
4. **The E3 parenthetical must not be joined to the E1/E2 curve.** `(fill34
   claimed32+todo2)` at ~02:13:31Z cannot be the same board/denominator as E2
   (claimed51 at 02:09:10Z): claimed count does not fall 51→32 while todo
   stays 2. It is either a seat-subset snapshot, a different slice, or a
   mislabelled anchor — the brief does not say. Joining it would fabricate a
   negative flip phase. Treat E3's *time* (last flips ~02:13:31Z) as the
   usable datum and its parenthetical count as scoped-elsewhere, flagged.
5. **Duration claims need the denominator every time.** E1→E2 nets 47 flips
   only because the total is 53 at both anchors (D). If rows are filed or
   voided mid-wave (the sibling scope-exit study git3/fill23 is counting
   exactly such exits in the same window), claimed-delta ≠ flips. A duration
   curve reported as "claimed went 4→51" without "of 53, at these two times"
   is not replayable.
6. **The tail is the planning number, not the mean.** Mean interval 46.2 s
   (D) hides the decision-relevant fact: after 96.2% flipped (D), the last
   rows still took >=261 s (D) and the wave's total span is 40 min 31 s (D).
   A leader who budgets "one pole" (60 s) for a busy-fleet filing is wrong by
   up to `AGENT_S=3600` s; the honest budget is the turn remainder, and the
   tail rows are the lowest queue-rank ones by construction.

## Ranked recipe (measuring and expecting the next claim wave)

Criteria, stated before ranking: C1 replayability (a second reader derives the
same duration from the note), C2 regime honesty (idle vs busy fleet not
confused), C3 cost (leader rule today beats new machinery), C4 no invented
data (bounds where anchors are sparse).

1. **DO THIS FIRST — measure duration from snapshot anchors, with totals.**
   At each count read, note `{time, claimed, todo, total=claimed+todo+other
   open}`. Duration = last-flip time minus first-snapshot time; flips =
   claimed-delta only when total is unchanged, else report both deltas.
   Label every derived rate (D). This is today's executable rule and would
   have made E3's scope mismatch visible immediately (Finding 4).
2. **Read the regime off the mean interval before quoting expectations.**
   Mean interval ~1-5 s/flip → restart/pole wave, expect completion in ~1 min
   (E7/E8). ~10-60 s sustained over >10 min → busy-fleet turn-end trickle:
   budget up to `AGENT_S=3600` s for the tail (Finding 2). Never quote the
   52 s wave as the expectation for a filing into busy seats.
3. **Build the curve from claim events, never bare `updated_at`.** Per-row
   curve only from claim-event timestamps (or newest-note/`claimed_at` per
   git31 key order); bucket by minute; report median and p90 inter-flip
   interval plus the tail span (last 5% of flips), not a mean alone
   (Findings 3, 6). If the board writes no claim timestamp, say "curve
   unbounded between anchors" instead of substituting `updated_at`.
4. **Name the tail on the row.** When a wave passes ~95% claimed with todo
   remaining, note the expected tail window (turn remainder, up to 3600 s)
   so the residue is not misread as stuck rows or re-filed as duplicates.
5. **Build the claim-wave log next (follow-up builder row; git11 recipe item
   5, unchanged).** One JSONL record per claim `{row_id, filed_at,
   claimed_at, seat, rc}` at the claim site makes the next wave's curve
   replayable from the repo instead of brief-only. First test:
   `tests/test_claim_wave_log.py` red, then the append; full suite green.
6. **Do not** fit curves through two anchors, join snapshots with differing
   denominators, or add a bare claim TTL to shorten tails (S3-S5: expiry
   without heartbeat/fencing tears live holders whose turns legitimately run
   to 3600 s).

## Risks and open questions

- E1-E3 are brief-supplied; if hub snapshot times differ, spans shift but the
  anchor method (recipe 1) and the `updated_at` ruling (Finding 3) do not.
- The busy-fleet reading (Finding 2a) is ranked hypothesis, not measurement:
  the brief carries no idle/busy seat snapshot at 01:33Z. A hub `status` read
  at wave start would settle it; recipe 1's note should include it.
- E3's parenthetical may be a legitimate subset count (e.g. one runner's
  seats). If a future reader can scope it, the tail flip count at A2 becomes
  exact (E6 currently assumes 49); until then E6 stays labelled assumed.
- Clock skew between hub and runners is unverified in this clone (git11 risk,
  carried): sub-minute wave shapes (E7/E8) are less trustworthy than this
  wave's minute-scale spans.

## Row handoff note

- Prior work reused: git11 wave decomposition + 52 s comparator, git31 latency
  and timestamp key order, git4 restart detector, git2 same-tick race, seat
  reaccumulation `claimed_at` warning, in-tree clocks/keys E9-E10.
- Gap researched: duration *bounds*, tail share, and the `updated_at` ruling
  for the 01:33Z→02:13:31Z wave; sibling studies git25 (claimer velocity,
  E8 comparator) and git3 (scope exits, Finding 5 denominator risk) cited as
  brief-supplied neighbours, not re-studied.
- First executable builder step (follow-up row): `tests/test_claim_wave_log.py`
  red, then the claim/wave log append (recipe 5).
- Only file changed on this branch: `tests/test_claim_wave_duration_1210.py`
  (new), carrying this study verbatim as `STUDY_TEXT` (READY-PATCH target
  `studies/claim-wave-duration-1210.md`). The harness `opencode.json` edit
  is restored and never staged.

## FILES

- studies/claim-wave-duration-1210.md (new)

## Check lines

Recorded after the checks run on this branch; outputs quoted in the READY note.

- Brief CHECK (temp-applied READY-PATCH, then removed): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claim-wave-duration-1210.md` -> `25` (exit 0; >= 5 required; 7 dated source rows S1-S7 in the Sources table).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/claim-wave-duration-1210.md` -> `dated=8 oldest=2026-07-24 reference=2026-12-11` (exit 0 expected).
- Full suite: `python3 -m pytest -q` -> `4352 passed, 4 skipped, 224 xfailed in 175.13s` (this row adds no production code).

## FILES

- studies/claim-wave-duration-1210.md (new)

## READY

READY (round 2, answers the burst_lander round-1 FIX quoted in the FIX answer
section above). This branch changes only `tests/test_claim_wave_duration_1210.py`,
which carries this study verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/claim-wave-duration-1210.md` (deliverable path per the brief allocation
for seat git38; the studies path itself drew the FILES-parser false positive in
round 1, measured there). CHECK: grep dated-lines = 25 (>=5);
freshness dated=8 oldest=2026-07-24 reference=2026-12-11 exit 0; python3 -m pytest -q -> 4352 passed, 4 skipped, 224 xfailed in 175.13s. Sha in the
row note for this commit; branch pushed by the supervisor.'''
# --- END studies/claim-wave-duration-1210.md (READY-PATCH) ---


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## Foundational", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_row_and_timestamps():
    for needle in ("t_261211024613246f33", "01:33Z", "02:09:10Z",
                   "02:13:31Z", "claimed51+todo2"):
        assert needle in STUDY_TEXT, needle


def test_anchor_intervals_recomputed():
    a0 = _ts("2026-12-11T01:33:00Z")
    a1 = _ts("2026-12-11T02:09:10Z")
    a2 = _ts("2026-12-11T02:13:31Z")
    assert (a1 - a0).total_seconds() == 2170
    assert (a2 - a1).total_seconds() == 261
    assert (a2 - a0).total_seconds() == 2431
    assert round(2170 / 47, 1) == 46.2
    assert round((2170 / 47) / (52 / 48), 1) == 42.6
    assert round((2170 / 47) / (76 / 22), 1) == 13.4
    assert round(51 / 53 * 100, 1) == 96.2
    for needle in ("2170 s", "261 s", "2431 s", "46.2 s/flip", "96.2%"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_do_first_named():
    assert "DO THIS FIRST" in STUDY_TEXT
    assert "measure duration from snapshot anchors, with totals" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git38 -> studies/claim-wave-duration-1210.md\n") == ["git38"]
    assert files_of("## FILES\nstudies/claim-wave-duration-1210.md (new)\n") == [
        "studies/claim-wave-duration-1210.md"]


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
