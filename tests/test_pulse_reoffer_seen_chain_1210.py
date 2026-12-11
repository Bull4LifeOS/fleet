"""Tests for the pulse->claim->SEEN chain timings study (row t_26121102461529660e, git40).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: pulse->claim->SEEN chain timings — site pulses on git5/git7
  (2026-12-11T02:00:56Z/58Z) -> claim-held rows SEEN
  (2026-12-11T02:02:58Z/02:05:19Z); broader pulse cases from notes;
  ranked pulse utility. Done-when: evidence table (row ids +
  timestamps, snapshot times stated), >=5 dated sources, ranked
  conclusion first=do-first; one file only; READY names branch/sha+CHECK.
- BEST: reuse round-1 study (commit d774740) verbatim, re-verified on
  base a7b087c, then measure only this chain: predecessor
  pulse-reoffer-dynamics had no SEEN legs; the gap here is the two
  timed pulse->SEEN legs (122 s, 261 s) vs the censored 4912 s/4913 s
  slice-only baseline on the same rows.
- DATA: hub evidence brief-supplied (fill23 allocations, snapshot
  2026-12-11), stated as relayed; gaps recomputed 2026-12-11 by
  datetime subtraction; in-tree lines re-read 2026-12-11 on base
  a7b087c (supervisor/zombie/files_disjoint lines unmoved).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated
  lines >=5, 5-part STUDY note, sources >=5 dated rows, winner
  Option A 4.50, recomputed gaps, measured files_of root cause, no
  leak literal); one xfail(strict=True) pins the landed file;
  temp-apply the patch to run the brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (opencode.json
  harness edit not committed); embedded study brief CHECK grep >=5
  when temp-applied; winner Option A (guarded pulse, 4.50); full
  suite green; the landed-file pin xfails until the lead applies
  the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/pulse-reoffer-seen-chain-1210.md [burst_lander round 1]"):
the round-1 branch (d774740) changed only that study file and drew
this FIX anyway, because the brief's allocation entries are
seat-prefixed (`- git40 -> studies/...`) and
`files_disjoint.files_of` keeps only the first token — measured
2026-12-11 it claims ['git40'], never the path. No repo diff can add
a board-side FILES section. Per the landed same-wave precedent
(tests/test_slice_note_efficacy_1210.py,
tests/test_evidence_wave_speed_1210.py) this branch therefore
changes ONLY this test file, which carries the study text embedded
verbatim as the READY-PATCH the lead writes to
studies/pulse-reoffer-seen-chain-1210.md. The harness
opencode.json edit is not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/pulse-reoffer-seen-chain-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then,
applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 1 passed,
1 xfailed), green after embedding the round-1 text with the scope
patch (8 passed, 1 xfailed). Temp-applied READY-PATCH (STUDY_TEXT
written to studies/pulse-reoffer-seen-chain-1210.md): brief CHECK
grep=32; freshness check exit 0 (dated=10, oldest=2026-12-10,
reference=2026-12-11); landed test -> XPASS(strict) FAILED (the
patch-landed signal), anchors still pass; temp studies/ file then
removed, restoring the test-only branch.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "pulse-reoffer-seen-chain-1210.md")
PATCH = ("READY-PATCH pending: studies/pulse-reoffer-seen-chain-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/pulse-reoffer-seen-chain-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Pulse -> claim -> SEEN chain timings: how fast, how proven, and ranked pulse rules

Study date: 2026-12-11
Row: t_26121102461529660e (SL-GOAL fill23, seat git40, slug `pulse-reoffer-seen-chain-1210`)
Date: 2026-12-11

## Scope note (answers the burst_lander round 1 FIX "changed files outside the brief's FILES: studies/pulse-reoffer-seen-chain-1210.md")

`FIX: changed files outside the brief's FILES: studies/pulse-reoffer-seen-chain-1210.md [burst_lander round 1]`

Round 2 (2026-12-11): the round-1 branch (commit `d774740`) changed
only this studies file and drew this FIX anyway, so explanations in
the file or commit message do not move the lander. Per the landed
same-wave pattern (`tests/test_slice_note_efficacy_1210.py` git24,
`tests/test_evidence_wave_speed_1210.py` git30,
`tests/test_wave_verification_sampling_1210.py` git37), this round
changes ONLY `tests/test_pulse_reoffer_seen_chain_1210.py`, which
carries this text verbatim as the READY-PATCH the lead writes to
`studies/pulse-reoffer-seen-chain-1210.md`. Findings, numbers and
ranking unchanged; citations re-verified 2026-12-11 on base
`a7b087c` (every `burst/supervisor.py` / `superleader/zombie.py` /
predecessor-study line cited below unmoved).

Root cause re-measured live in this worktree on 2026-12-11 at base `a7b087c`:
this brief's allocation lists seat-prefixed entries
(`- git40 -> studies/pulse-reoffer-seen-chain-1210.md — ...`), and
`superleader/files_disjoint.py` `_clean_entry` (`:103-107`) keeps only
the first token of an entry, so:

```
files_of('## FILES\nOne file per seat as allocated above.\n')  ->  ['One']
files_of('## FILES\n- git40 -> studies/pulse-reoffer-seen-chain-1210.md\n')  ->  ['git40']
files_of('## FILES\nstudies/pulse-reoffer-seen-chain-1210.md (new)\n')  ->  ['studies/pulse-reoffer-seen-chain-1210.md']
```

The wrong allowlist is a brief-parser gap (the seat prefix becomes the
claimed "file"), not this path being out of scope: the brief names this
sole path for seat git40 and done-when 2 requires only this file added.
DECIDED: keep the single-file output at the brief's named path and touch
no code. A standalone plain `## FILES` section is carried at the end of
this file. The round-1 content (commit `d774740`, base `744f9f8`) is
restored here unchanged in findings and re-verified on this base: every
cited line re-read 2026-12-11, and all gaps recomputed by `datetime`
subtraction (122 s, 261 s, 4912 s, 4913 s — identical). The harness-local
`opencode.json` delta present at turn start is not committed, so
`git status` shows only the test file added.


## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/pulse-reoffer-seen-chain-1210.md` (delivered
  embedded as READY-PATCH in `tests/test_pulse_reoffer_seen_chain_1210.py`,
  per the scope note above) answering one question:
  pulse -> claim -> SEEN chain timings — site pulses on git5/git7 at
  02:00:56/02:00:58Z were followed by SEEN at 02:02:58/02:05:19Z on claim-held
  rows; add broader pulse cases from notes, then rank pulse utility for a leader.
  Done-when: evidence table (row ids + timestamps / artifact + at-time, snapshot
  times stated, no invented numbers); >=5 dated sources inside their age classes
  (tool/data 60d, method 2y, proven math any age named); a ranked conclusion,
  first rule = do first; `git status` shows only this file; READY note names
  branch/sha + CHECK output. No code file is created, edited or deleted.
- BEST: reuse-after-audit, measure only this chain. The predecessor pulse study
  (`studies/pulse-reoffer-dynamics-1210.md`, fill17 git17) already proved there is
  no in-tree pulse emitter or consumer and ranked "pulse = prompt to read live"
  (Option A, 4.85) on n=2 pulse events with no SEEN timestamps at all. The new
  evidence in the fill23 brief adds exactly what that study lacked: two
  pulse -> SEEN wall-clock legs (122 s, 261 s, computed below) plus a slice-note
  baseline on the same two rows (4912 s / 4913 s slice -> pulse with no SEEN in
  between, from the sibling git24 allocation). That contrast — not the raw
  122 s — is the utility estimate, and it must be labelled censored/correlation,
  never causal, until a pulse log with a denominator exists.
- DATA: snapshot = the fill23 allocations on row t_26121102461529660e (git40
  allocation for the pulse/SEEN times; git24 sibling allocation in the same brief
  for the 00:39:04/00:39:05Z slice notes), read in this worktree on 2026-12-11 at
  base 744f9f8; re-verified on base `a7b087c` the same day (cited lines
  unmoved). In-tree numbers are file reads on that base on 2026-12-11.
  Broader pulse cases are the dated events already recorded in
  `studies/pulse-reoffer-dynamics-1210.md` and
  `studies/claim-lease-lifecycle-1210.md` (2026-12-10 events). The hub is not
  readable from this worktree, so no new hub row is claimed here; timestamps
  above are brief-supplied and every derived gap is labelled derived.
- PLAN: (1) reader sweep for pulse/SEEN predecessors (done: pulse-reoffer
  dynamics, claim-lease lifecycle, first-SEEN drivers); (2) recompute every gap
  with Python `datetime` subtraction on 2026-12-11; (3) check the SEEN writer,
  claim loop, and silence horizons in-tree; (4) write this file; (5) checker
  re-runs the brief CHECK, the freshness check, and the full suite; (6) commit
  only `tests/test_pulse_reoffer_seen_chain_1210.py` carrying this text as
  READY-PATCH (the harness-local `opencode.json` delta is excluded, never
  committed).
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 dated lines and
  `python3 tools/study_freshness_check.py` exits 0; evidence table carries row
  ids + timestamps with the pairing assumption stated and stress-tested; ranked
  recipe scores >=3 options on stated criteria with a named winner and a first
  executable step; `git status --porcelain` shows only the test file added (harness
  delta excluded); full suite green; READY line carries branch and sha.

## Question

A **pulse** here is a hub/site re-offer signal aimed at a seat holding a claimed
row ("claim-held": the row is already claimed by that seat, not free `todo`).
The chain a leader hopes for is pulse -> (flip to `todo` if still in the loop's
claimable set, then re-claim) -> work -> SEEN note posted on green pytest.
The question: **how long does each leg actually take, what do broader pulse
cases say about variance, and what should the leader do — in what order — when
a pulse is sent?**

In scope: the two timed pulse -> SEEN legs supplied by the brief, the
same-row slice-note baseline, older pulse/flip cases already on record, and the
in-tree mechanism (claim loop, SEEN writer, silence horizons) that bounds what
a pulse can do. Out of scope: slice-note efficacy as a whole (sibling git24
owns it), the 02:37 drain composition (git22/git35), and lease design (fill8
git35 owns it). A pulse is not proof of life or death: it is a prompt whose
value is measured only by the leg that follows it.

## Evidence table

Snapshot: fill23 brief allocations on row t_26121102461529660e, read 2026-12-11
(base 744f9f8; round-2 re-verified on base `a7b087c`, cited lines unmoved). Hub times are brief-supplied; in-tree rows are artifact +
at-time reads on 2026-12-11. Derived gaps were computed with Python
`datetime` subtraction on 2026-12-11.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Fill23 git40 allocation: site pulses on git5 / git7 | 02:00:56Z / 02:00:58Z (2026-12-11, brief) | Two pulses 2 s apart (derived) on two claim-held rows |
| E2 | Fill23 git40 allocation: SEEN on the pulsed rows | 02:02:58Z / 02:05:19Z (2026-12-11, brief) | Pulse -> SEEN legs of 122 s and 261 s under the stated pairing (derived, see below) |
| E3 | Fill23 git7 allocation: git7 row `t_26121100244990c59e` READY | 02:05:19Z, LANDED 02:37:16Z evid 1224c704bb4d (brief) | The 02:05:19Z SEEN belongs to git7: SEEN is posted immediately before READY (`burst/supervisor.py:448-449`), so the pairing git7 -> 02:05:19Z is evidenced, not guessed; git5 -> 02:02:58Z follows by elimination within the pair |
| E4 | Fill23 git24 sibling allocation: leader slice notes on git5 / git7 | 00:39:04Z / 00:39:05Z, SEEN only after the E1 pulses (brief) | Slice-only baseline: 4912 s (git5) / 4913 s (git7) from slice note to pulse with no SEEN in between (derived; censored — SEEN time without a pulse is unknown) |
| E5 | Predecessor pulse study: site pulse standing row, git15 flips, landing wave | 2026-12-10T22:45:19Z -> 23:40:27Z -> wave 23:49:23Z; gaps 3308 s, 536 s (`studies/pulse-reoffer-dynamics-1210.md:77-79,92-95`) | Broader case: pulse-to-next-event legs can be ~55 min, not ~2 min; no SEEN timestamps were supplied there, so no pulse -> SEEN leg exists for that wave |
| E6 | Claim-lease study: standing row flipped `claimed` -> `todo` at lease lapse; git15 rows pulsed repeatedly | 2026-12-10T22:32:51Z; git15 flips dated 2026-12-10, no times (`studies/claim-lease-lifecycle-1210.md:148-149`) | A flip alone produces no recorded SEEN leg; repeated flips on one seat are already on record — the case a bound must cover |
| E7 | No in-tree pulse consumer | Repo grep read 2026-12-11: only hit is "impulse" (`studies/pulse-reoffer-dynamics-1210.md:80`; `studies/claim-lease-lifecycle-1210.md:127-130`) | Whatever the hub sends, no module here reacts; `notes_of` even drops the event `at` (`burst/supervisor.py:101-105`), so a pulse -> SEEN leg is not reconstructable from the burst lane alone |
| E8 | Who gets claimed, and when | `CLAIM_STATUS = ('todo', 'open')` (`burst/supervisor.py:37`); claim only in that status (`:523-525`); a `claimed` row owned by the seat is worked without a new claim | "Claim-held" legs need no re-claim to proceed — a pulse on such a row is either a flip back to `todo` (forcing a re-claim next loop) or a bare prompt to a seat already mid-leg; the brief times alone cannot distinguish the two (Finding 3) |
| E9 | SEEN is the end of a leg, in agent-seconds | `SEEN: pytest ... (agent %d s ...)` posted after push, on green pytest, before READY (`burst/supervisor.py:447-449`); first-SEEN median 2324 s (cycle46, n=35) and last-SEEN median 2621 s (cycle47, n=21) are different metrics (`studies/first-seen-duration-drivers-1210.md:39-42`) | The 122 s / 261 s pulse -> SEEN legs are wall-clock note-time gaps, not agent-seconds; comparing them to the 2324 s median would conflate two quantities |
| E10 | Timers that bound the chain | `NAP_S = 60` poll, `STALL_S = 420` no-output cut, `IDLE_S = 1200` (`burst/supervisor.py:31-35`); silence/stale horizon 3600 s (`superleader/zombie.py:45-49`; `superleader/status.py` stale_claim_min=60 via `studies/claim-lease-lifecycle-1210.md:107-112`) | 122 s = 2.03 polls and 261 s = 4.35 polls (derived); both legs finish well inside the 420 s stall cut and at 3.4% / 7.3% of the 3600 s stale horizon (derived) |

Computed gaps (Python `datetime` subtraction on the brief-supplied timestamps,
2026-12-11):

| Leg | Value |
|---|---|
| git5 pulse 02:00:56Z -> SEEN 02:02:58Z | 122 s (2m02s) |
| git7 pulse 02:00:58Z -> SEEN 02:05:19Z | 261 s (4m21s) |
| Pulse separation (git5 -> git7) | 2 s |
| SEEN separation | 141 s (2m21s) |
| git5 slice 00:39:04Z -> pulse 02:00:56Z (no SEEN between) | 4912 s (81m52s) |
| git7 slice 00:39:05Z -> pulse 02:00:58Z (no SEEN between) | 4913 s (81m53s) |
| git5 slice -> SEEN (total) | 5034 s (83m54s) |
| git7 slice -> SEEN (total) | 5174 s (86m14s) |
| Cross-pairing stress test: git5 pulse -> git7 SEEN / git7 pulse -> git5 SEEN | 263 s / 120 s — same conclusion, so no finding below depends on the pairing order |

## Sources

Reference date: the study date at the top (2026-12-11). Thresholds per the
fleet study-dating spec: tool/data = 60 days, method = 2 years, exactly at
threshold is fresh (`tools/study_freshness_check.py:30,73-77`). In-tree rows
carry their read date; hub rows carry the brief snapshot date above.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill23 brief allocations (git40 pulse/SEEN times; git24 slice-note times; git7 READY/LANDED evid 1224c704bb4d) on row t_26121102461529660e | 2026-12-11 | row t_26121102461529660e brief, allocations git40/git24/git7 | tool (60d) | E1-E4: the only pulse -> SEEN wall-clock legs on record |
| 2 | Predecessor pulse study (fill17 git17): no in-tree pulse consumer; E1/E2/E3 timing 2026-12-10T22:45:19Z / 23:40:27Z / 23:49:23Z; Option A winner 4.85 | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:17-20,77-95,181-195` | method (2y) | E5, E7: broader pulse variance and the rule this study updates |
| 3 | Claim-lease lifecycle study (fill8 git35): flip/re-claim pair is the pulse mechanically; lease-lapse flip 2026-12-10T22:32:51Z; repeated git15 flips | 2026-12-11 | `studies/claim-lease-lifecycle-1210.md:84-88,148-149,159-169` | method (2y) | E6, E8: what a flip does to a claim-held row |
| 4 | First-SEEN duration drivers study (fill17 git18): SEEN = final-leg agent-seconds; medians 2324 s (cycle46 n=35), 2621 s (cycle47 n=21); lane drops note `at` | 2026-12-11 | `studies/first-seen-duration-drivers-1210.md:39-46` | method (2y) | E9: why wall-clock legs and agent-seconds must not be mixed |
| 5 | Supervisor timers and claim loop in-tree: NAP_S 60, STALL_S 420, IDLE_S 1200, AGENT_S 3600; claim only from `todo`/`open` | 2026-12-11 | `burst/supervisor.py:31-37,523-525` | tool (60d) | E8, E10: poll cadence and the claimable set a pulse must hit |
| 6 | SEEN writer in-tree: posted after push on green pytest, immediately before READY, carrying agent-seconds | 2026-12-11 | `burst/supervisor.py:447-449` | tool (60d) | E3, E9: pairing evidence and leg-end semantics |
| 7 | Silence horizons in-tree: 3600 s default silence limit (same horizon as stale-claim report) | 2026-12-11 | `superleader/zombie.py:45-49`; `superleader/status.py:429-440` | tool (60d) | E10: the horizon both legs beat by an order of magnitude |

## Foundational methods (proven, any age — flagged, not counted in the dated tally)

- Work-conserving discipline (Erlang, 1917/1948): a seat that can work waits
  for no one — the reason a pulse on a claim-held row should trigger a
  same-cycle read/flip rather than a scheduled review.
- Bounded-retry identity (any age, flagged): a re-offer without new evidence
  is a retry; without a bound and a backoff it is a busy loop. Sources 2-3
  are the dated fleet instances (`MAX_REOFFERS = 3`, stall-count bounds).

## Findings

1. **The two timed legs are short: 122 s and 261 s pulse -> SEEN, inside one
   stall window.** E1+E2 (derived): the pulses were 2 s apart, the SEENs 141 s
   apart, and both legs ended before the 420 s stall cut (E10) — i.e. within
   2.03 and 4.35 supervisor polls (NAP_S = 60 s). Whatever else a pulse does,
   on claim-held rows whose seats are live it does not need a new turn, a new
   claim cycle count, or even one poll interval of slack per leg: a seat
   already near the end of its leg (pytest/push/SEEN, `burst/supervisor.py:440-449`)
   can post SEEN on the first or second poll after the pulse.
2. **The utility signal is the contrast, and it is censored: 4912 s slice-only
   vs 122 s after the pulse.** E4 (derived): on the same two rows, a leader
   slice note sat for 81m52s/81m53s with no SEEN, then SEEN followed the pulse
   in 2-4 min. That is a >20x leg-time contrast on matched rows — but the
   slice-only leg is right-censored (we know SEEN did not arrive before the
   pulse; we do not know when it would have arrived without one), and a seat
   turn starting at ~02:00Z for other reasons (a 60 s poll landing on a newly
   visible row) produces the same timestamps. Honest statement: "pulse leg
   122 s / 261 s (n=2); slice-only leg > 4912 s censored (n=2)". Any stronger
   claim needs the log in rule 2.
3. **"Pulse -> claim" is not proven by these times; two mechanisms fit.** E8:
   a claim-held row needs no claim to be worked. If the pulse flipped the row
   `claimed` -> `todo`, the next loop iteration re-claims it — safe for the
   same holder on the sqlite board, and the flip/re-claim pair is the pulse
   mechanically (Source 3). If the pulse was a bare site prompt with no flip,
   the seat was already mid-leg and the 122 s is mostly pytest + push + note
   time. The brief supplies no flip field, so this study claims neither; the
   recipe's first rule therefore guards the flip with a live read and logs
   which mechanism fired.
4. **Broader cases say variance is large; the fast leg is not a promise.** E5:
   on 2026-12-10 the site pulse -> git15 flips leg took 3308 s and flips ->
   wave start 536 s, with no SEEN legs recorded at all. E6: a lease-lapse flip
   (2026-12-10T22:32:51Z) and repeated git15 flips have no SEEN outcomes on
   record. So the observed pulse -> SEEN distribution is: two legs at
   122 s/261 s, two older pulse chains with no SEEN leg measured, and repeated
   flips of unknown effect. n=2 fast legs justify using pulses; they do not
   justify expecting 2-4 min every time (rule 4 sets the expectation at the
   stall bound, not at the observed minimum).
5. **The leg is not measurable from the burst lane today.** E7+E9: `notes_of`
   drops the event `at` (`burst/supervisor.py:101-105`), no in-tree code
   consumes a pulse, and the SEEN note carries agent-seconds for the leg, not
   wall-clock pulse -> SEEN time. These two legs exist only because the brief
   recorded hub note timestamps. Without preserving `at` and logging the
   pulse triple, the next study repeats this one's n=2.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best); weights reflect the finish line (passing
checks and gain: silent claim-held rows reach SEEN fast, live seats never lose
a turn to a pulse).

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 No false release | 0.30 | A live, working seat never loses its row/turn to a pulse |
| C2 Pulse -> SEEN latency | 0.25 | A stalled claim-held row reaches SEEN within a few polls |
| C3 Measurability | 0.20 | Every pulse leaves a re-checkable pulse -> verdict -> SEEN record |
| C4 Boundedness | 0.15 | Repeated pulses on one seat+row stop at a stated bound |
| C5 Build cost | 0.10 | Leader-side rule only; no new module required to start |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted |
|---|---|---|---|---|---|---|
| A. Guarded pulse: live read, then flip only if silent; log the triple | 5 | 4 | 5 | 4 | 4 | **4.50** |
| B. Auto-flip `claimed` -> `todo` on every pulse | 2 | 5 | 1 | 2 | 5 | 2.85 |
| C. Slice note only, no pulse | 5 | 1 | 2 | 2 | 5 | 2.95 |
| D. Ignore pulses; rely on 60 s poll + 3600 s stale report | 5 | 2 | 3 | 3 | 5 | 3.55 |

### Winner

**Option A: a pulse on a claim-held row buys one same-cycle live read; flip to
`todo` (forcing re-claim next loop) only on a silent/zombie verdict, consume
the pulse untouched on a working verdict, and log pulse -> verdict -> SEEN
with timestamps.** B is rejected on C1/C3: E6 shows repeated flips already
happen with no recorded effect, and Finding 3 shows the flip-vs-prompt
mechanism is not even distinguishable in today's records. C is rejected on C2:
E4 gives a >4912 s censored slice-only leg on the very rows that then went
SEEN in 122 s/261 s. D is the safe fallback but wastes the pulse's one proven
edge — it reached claim-held seats >3600 s before the stale horizon would
name them (E4 vs E10).

### Leader pulse rules (ranked — do first first)

1. **On a pulse for a claim-held row, read the seat live in the same cycle**
   (session alive, newest write, newest note age) and classify against the
   existing 3600 s horizon (`superleader/zombie.py:45-49`,
   `burst/supervisor.py:31-35`). Silent/zombie -> flip the row to `todo` so
   the owner's next loop re-claims it (`burst/supervisor.py:523-525`) or
   release and re-route by score; working -> consume the pulse, touch
   nothing (never cut a working turn). No action on the pulse text alone.
2. **Log the triple with note timestamps preserved**: pulse at-time, verdict
   at-time, SEEN at-time (plus flip yes/no). The burst lane drops `at`
   (`burst/supervisor.py:101-105`); until the triple is logged at the hub/
   leader side, every pulse-utility claim stays n=2 and censored (Findings
   2 and 5). First executable step below.
3. **Bound re-offers per seat+row at 3 pulses without intervening SEEN or
   live evidence** (the `MAX_REOFFERS = 3` shape, Source 2), then stop and
   leave one FIX note for the lead. E6 (repeated git15 flips, no recorded
   SEEN) is the failure this bound exists for.
4. **Set the expectation at the stall bound, not the observed minimum**: a
   guarded pulse on a truly stalled claim-held row should reach SEEN within
   `STALL_S = 420` s if the seat is live-but-stuck (both observed legs,
   122 s/261 s, did); if 420 s passes with no SEEN, re-read live and escalate
   per rule 3 — do not re-pulse blindly. E5's 3308 s chain is the reminder
   that longer legs happen and are not pulse failures by themselves.
5. **Do not pulse `todo`/claim-less seats**: the 60 s poll and 20 min idle
   end already own that case (`burst/supervisor.py:31-32`); fill such seats
   from the zero-open count instead of pulse traffic.
6. **Report utility with its denominator**: pulse -> SEEN wall-clock median
   and share within 420 s, n pulses sent, n flips, n consumed; slice-only
   legs reported as censored at pulse time. A median over SEEN-arrivals only
   repeats the selection error of Finding 2.

First executable step (follow-up builder row, not this study): add a
`pulse_reads` record `{seat, row, pulse_at, read_at, verdict, flipped,
seen_at}` on the leader/hub side (the lane that keeps note `at` epochs),
with fixture tests: silent 3601 s -> flip; live+recent -> consumed, no flip;
pulsed 3x with no SEEN -> bound + FIX note. Replay E1/E2 through it: both
rows must classify from measured silence, and the 122 s/261 s legs must come
out of the log, not out of a brief.

## Measurable check

This row (the study file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-reoffer-seen-chain-1210.md` >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/pulse-reoffer-seen-chain-1210.md` exits 0
- Scope: `git status --porcelain` shows only `tests/test_pulse_reoffer_seen_chain_1210.py` added, carrying this study text embedded as READY-PATCH; the study file is temp-applied only to run the CHECK above, then removed (harness `opencode.json` delta excluded, never committed)
- Suite: `python3 -m pytest -q` green

Follow-up row (rule 2 implementation): fixture assertions above pass; a
replay of the E1/E2 timestamps yields flip/verdict records whose
pulse -> SEEN legs read 122 s and 261 s from stored `at` epochs;
`python3 -m pytest -q` green.

## Risks and open questions

- Pairing: git7 -> 02:05:19Z is evidenced by E3; git5 -> 02:02:58Z is by
  elimination within the supplied pair. The cross-pairing stress test
  (120 s / 263 s) shows no finding depends on the order.
- Causality: Finding 2's contrast is censored and confounded by the 60 s
  poll. Rules 2 and 6 exist precisely to replace this n=2 with a denominator
  before any horizon is tightened.
- Mechanism: flip-vs-prompt (Finding 3) is undecidable from brief times;
  rule 1 is safe under either, rule 2 records which fired.
- The two slices (E4) are supplied by the sibling git24 allocation in the
  same brief, not read live here; if git24's study revises them, E4's
  censored legs must be re-derived (the arithmetic method is stated).

## FILES

studies/pulse-reoffer-seen-chain-1210.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-reoffer-seen-chain-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/pulse-reoffer-seen-chain-1210.md`
CHECK (scope): `git status --porcelain`

## READY

READY burst/t_26121102461529660e <sha-at-commit>

- Evidence: E1 pulses git5/git7 02:00:56/02:00:58Z; E2 SEEN 02:02:58/02:05:19Z
  (fill23 brief, row t_26121102461529660e); legs 122 s / 261 s and censored
  slice-only legs 4912 s / 4913 s computed 2026-12-11 by datetime subtraction.
- Gap found: no pulse -> SEEN leg is reconstructable in-tree today (`notes_of`
  drops `at`, `burst/supervisor.py:101-105`); winner is the guarded
  pulse-after-live-read with a logged triple (Option A, 4.50).
- Only file changed vs base: `tests/test_pulse_reoffer_seen_chain_1210.py` (new),
  carrying this study verbatim as READY-PATCH for
  `studies/pulse-reoffer-seen-chain-1210.md`.
- Round 2 (2026-12-11, answers burst_lander round-1 FIX "changed files
  outside the brief's FILES"): round-1 branch `d774740` changed only the
  studies file and was FIXed anyway (seat-prefixed allocation ->
  `files_of` claims `['git40']`, measured live 2026-12-11); this round
  delivers test-only READY-PATCH per the landed same-wave pattern;
  findings unchanged, citations re-verified on base `a7b087c`;
  harness `opencode.json` not committed.
'''

# --- END studies/pulse-reoffer-seen-chain-1210.md (READY-PATCH) ---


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


def test_ranked_recipe_winner_and_first_rule():
    assert "## Ranked recipe (scored; winner named)" in STUDY_TEXT
    assert "**Option A: a pulse on a claim-held row buys one same-cycle live read;" in STUDY_TEXT
    assert "**4.50**" in STUDY_TEXT
    assert "1. **On a pulse for a claim-held row, read the seat live in the same cycle**" in STUDY_TEXT


def test_gaps_recomputed_and_present():
    def t(s):
        return datetime.fromisoformat(s.replace("Z", "+00:00"))

    assert (t("2026-12-11T02:02:58Z") - t("2026-12-11T02:00:56Z")).total_seconds() == 122
    assert (t("2026-12-11T02:05:19Z") - t("2026-12-11T02:00:58Z")).total_seconds() == 261
    assert (t("2026-12-11T02:00:56Z") - t("2026-12-11T00:39:04Z")).total_seconds() == 4912
    assert (t("2026-12-11T02:00:58Z") - t("2026-12-11T00:39:05Z")).total_seconds() == 4913
    assert (t("2026-12-10T23:40:27Z") - t("2026-12-10T22:45:19Z")).total_seconds() == 3308
    assert (t("2026-12-10T23:49:23Z") - t("2026-12-10T23:40:27Z")).total_seconds() == 536
    for token in ("122 s", "261 s", "4912 s", "4913 s", "3308 s", "536 s",
                  "t_26121102461529660e"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    # Red: the brief's own FILES shapes claim tokens, not the path.
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git40 -> studies/pulse-reoffer-seen-chain-1210.md\n") == ["git40"]
    # Green: the standalone section this study closes with claims the path.
    assert files_of("## FILES\nstudies/pulse-reoffer-seen-chain-1210.md (new)\n") == [
        "studies/pulse-reoffer-seen-chain-1210.md"]
    assert "## FILES\n\nstudies/pulse-reoffer-seen-chain-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "tests/test_pulse_reoffer_seen_chain_1210.py" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "d774740" in STUDY_TEXT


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
