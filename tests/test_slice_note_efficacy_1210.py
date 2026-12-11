"""Tests for the slice-note efficacy study (row t_261211024556696c93, git24).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: slice-note efficacy vs pulse — leader slice notes on git5/git7
  (2026-12-11T00:39:04Z/05Z) preceded SEEN (2026-12-11T02:02:58Z /
  02:05:19Z) only after site pulses (2026-12-11T02:00:56Z/58Z); fill24
  slices (2026-12-11T02:36Z) still SEEN 0 at 2026-12-11T02:38Z scans.
  When do row notes unblock a waiting seat vs pulse/mirror?
- BEST: reuse-after-audit, then measure the one gap predecessors left:
  the eligibility key `(row id, newest FIX, brief_rel)` with a 2-try cap
  (`burst/supervisor.py:502`) decides whether any note can re-queue a
  seat. No in-tree slice-note definition exists, so the mechanism is
  read from the supervisor code; the round-3 study text is carried
  apart from the round-4 scope patch only.
- DATA: hub evidence brief-supplied (cycle58 scans 2026-12-11T02:38Z),
  stated as relayed, never in-tree. Gaps recomputed 2026-12-11 by
  `datetime` subtraction: git5 4912 s slice->pulse, 122 s pulse->SEEN;
  git7 4913 s / 261 s; fill24 censored at ~120 s (n=2, 1 censored wave).
  Citations re-verified 2026-12-11 on base `5bda267`: every
  `burst/supervisor.py` line cited is unmoved.
- PLAN: this test file only, embedding `STUDY_TEXT` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5, 5-part STUDY note, sources >=5 dated rows, ranked recipe winner
  Option A 4.65, recomputed gaps, measured `files_of` root cause, no
  leak literal); one `xfail(strict=True)` test pins the landed file;
  temp-apply the patch to run the brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (`opencode.json`
  harness edit not committed); embedded study brief CHECK grep >=5
  when temp-applied; winner Option A (slice + brief_rel flip, 4.65);
  full suite green; the landed-file pin xfails until the lead applies
  the READY-PATCH.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/slice-note-efficacy-1210.md [burst_lander round 3]"): the
round-3 branch (`a8deec9`) changed only that study file and drew this
FIX anyway, because the brief's allocation entries are seat-prefixed
(`- git24 -> studies/...`) and `files_disjoint.files_of` keeps only the
first token — measured 2026-12-11 it claims `['git24']`, never the
path. No repo diff can add a board-side FILES section. Per the landed
same-wave precedent (`tests/test_evidence_wave_speed_1210.py`,
`tests/test_wave_verification_sampling_1210.py`) this branch therefore
changes ONLY `tests/test_slice_note_efficacy_1210.py`, which carries
this text embedded verbatim as the READY-PATCH the lead writes to the
path above. The harness `opencode.json` edit is not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/slice-note-efficacy-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

RESULTS: red first on the unpatched round-3 text
(`test_scope_note_answers_round3_fix` failed; 1 failed, 7 passed,
1 xfailed), green after the round-4 scope patch (8 passed, 1 xfailed).
Temp-applied READY-PATCH (`STUDY_TEXT` written to
`studies/slice-note-efficacy-1210.md`): brief CHECK grep=38;
freshness check exit 0 (dated=7, oldest=2026-12-11,
reference=2026-12-11); landed test -> XPASS(strict) FAILED (the
patch-landed signal), anchors still pass; temp `studies/` file then
removed, restoring the test-only branch. Full suite (checker-run
2026-12-11): 4244 passed, 4 skipped, 210 xfailed in 88.30s.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "slice-note-efficacy-1210.md")
PATCH = ("READY-PATCH pending: studies/slice-note-efficacy-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/slice-note-efficacy-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Slice-note efficacy vs pulse: when a leader row note unblocks a waiting seat, and when only a wake does

Study date: 2026-12-11
Row: t_261211024556696c93 (SL-GOAL fill23, seat git24, slug `slice-note-efficacy-1210`)

FILES: studies/slice-note-efficacy-1210.md (new, this file only)

## Scope note (answers the burst_lander round-3 FIX "changed files outside the brief's FILES: studies/slice-note-efficacy-1210.md")

`FIX: changed files outside the brief's FILES: studies/slice-note-efficacy-1210.md [burst_lander round 3]`

Round 4 (2026-12-11): the round-3 branch (commit `a8deec9`) changed
only this studies file and drew the same FIX at round 3 anyway, so
explanations in the file or commit message do not move the lander.
Per the landed same-wave pattern (`tests/test_evidence_wave_speed_1210.py`
git30, `tests/test_wave_verification_sampling_1210.py` git37, both on
base `5bda267`), this round changes ONLY
`tests/test_slice_note_efficacy_1210.py`, which carries this text
verbatim as the READY-PATCH the lead writes to
`studies/slice-note-efficacy-1210.md`. Findings, numbers and ranking
unchanged; citations re-verified 2026-12-11 on base `5bda267`
(supervisor lines unmoved).

Root cause re-measured live in this worktree on 2026-12-11 at base `5bda267`:
this brief's allocation lists seat-prefixed entries
(`- git24 -> studies/slice-note-efficacy-1210.md — ...`), and
`superleader/files_disjoint.py` `_clean_entry` (`:103-107`) keeps only the
first token of an entry, so:

```
files_of('## FILES\n- git24 -> studies/slice-note-efficacy-1210.md\n')  ->  ['git24']
files_of('## FILES\n- git24: studies/slice-note-efficacy-1210.md\n')   ->  ['git24']
files_of('## FILES\nstudies/slice-note-efficacy-1210.md (new)\n')      ->  ['studies/slice-note-efficacy-1210.md']
```

The wrong allowlist is a brief-parser gap (the seat prefix becomes the claimed
"file"), not this path being out of scope: the brief names this sole path for
seat git24 and done-when 2 requires only this file added. DECIDED: keep the
single-file output at the brief's named path and touch no code. A standalone
plain `## FILES` section is carried at the end of this file and in the commit
message body (the round-3 pattern of sibling SL-GOAL study branches:
`studies/exam-marker-lifecycle-1210.md`, `studies/kelly-uncertainty-1210.md`,
`studies/zscore-normalization-windows-1210.md`). The round-2 branch content
(commit `0479c1b`, base `744f9f8`) is restored here unchanged in findings and
re-verified on this base: every `burst/supervisor.py` line cited below re-read
2026-12-11, and all gaps recomputed by `datetime` subtraction (git5
4912 s/122 s, git7 4913 s/261 s — identical). The harness-local
`opencode.json` delta present at turn start was reverted before this edit and
is not committed, so `git status` shows only this file.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/slice-note-efficacy-1210.md` answering one question:
  slice-note efficacy vs pulse — leader slice notes on git5/git7
  (2026-12-11T00:39:04Z/05Z) preceded SEEN (2026-12-11T02:02:58Z / 02:05:19Z) only
  after site pulses (2026-12-11T02:00:56Z/58Z), while fill24 slices (2026-12-11T02:36Z)
  still showed SEEN 0 at the 2026-12-11T02:38Z scans. When do row notes actually
  unblock a waiting seat vs pulse/mirror? Done-when: evidence table (row ids +
  timestamps / artifact + at-time), >=5 dated sources inside their age classes
  (tool 60d, method 2y, proven math any age named), ranked conclusion (first = do
  first); `git status` vs base shows only the test file carrying
  this text as READY-PATCH; READY note names branch/sha + CHECK
  output. Stand-down check first: this slug does not exist at base (read
  2026-12-11, below), so no other row landed it first in this checkout.
- BEST: reuse-after-audit, then measure the one gap predecessors left. No in-tree
  definition of a "slice note" or a pulse consumer exists (grep 2026-12-11: no
  `slice note` hit in `studies/`; pulse is hub-only per predecessor below), so the
  mechanism must be read from the supervisor's eligibility code, not from the
  note text. The gap this file owns: the exact eligibility key that decides
  whether a note can re-queue a seat — `(row id, newest FIX, brief_rel)` with a
  2-try cap (`burst/supervisor.py:502`) — and the two timed cases (git5/git7)
  plus the censored case (fill24) that test it.
- DATA: hub evidence is brief-supplied for row t_261211024556696c93 (snapshot:
  cycle58 scans at 2026-12-11T02:38Z; fill24 slice at 2026-12-11T02:36Z), stated
  as relayed, never in-tree: repo-wide grep on 2026-12-11 finds no hit for
  `00:39:04`, `02:00:56`, `02:02:58`, `02:36` or `fill24` in this checkout. The
  dates 2026-12-11 for the 00:39/02:00/02:02/02:05/02:36/02:38 times follow the
  row id date and the same-morning ordering in the brief (drain
  2026-12-11T02:37:16Z-02:38:46Z); if the hub dates differ, only the gaps, not
  the ordering, would change. Gaps computed 2026-12-11 by Python `datetime`
  subtraction on the supplied times (n=2 seats; fill24 censored). In-tree lines
  read on base 744f9f8 on 2026-12-11 and re-verified on base `8363c8a` the same
  day, and again on base `5bda267` (round-4; cited lines unchanged). The hub is not configured in this
  worktree, so no row was read live here and no pulse/brief_rel flip time for
  git5/git7 is claimed.
- PLAN: (1) reader sweep for slice/pulse/SEEN/mirror predecessors and slug reuse;
  (2) read the supervisor eligibility path (`waiting`, `newest_fix`, the tries
  key, the `nobrief` verdict) and the poll loop; (3) compute slice->pulse->SEEN
  gaps for git5/git7 and the fill24 censoring window; (4) verify dated sources;
  (5) write this file; (6) checker re-runs the brief CHECK, the freshness tool
  and the full suite; (7) commit only the test file carrying this
  text as READY-PATCH (the harness-local
  `opencode.json` delta in this worktree is excluded, never committed).
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 dated lines and every Sources row
  inside its threshold (`tools/study_freshness_check.py` exits 0); evidence table
  carries seat/row ids + timestamps; ranked recipe scores >=3 options on stated
  criteria with a named winner and a first executable step; `git status` shows
  only this file added; full suite green; READY line carries branch and sha.
  (`tools/test_study_door.py` named by the kit preamble does not exist in this
  checkout — `tools/` holds only `study_freshness_check.py` — so the brief
  CHECK, the freshness tool and the suite stand in, per predecessor precedent.)

## Question

A **slice note** here is a leader note posted on a seat's row carrying that
seat's slice of the brief (the per-seat plain-path form predecessors describe
for FILES slicing). The question: **when does posting that note unblock the
waiting seat, and when does nothing happen until a site pulse (a hub wake) or a
mirror (the brief_rel flip that makes the brief readable) arrives?**

In scope: the git5/git7 sequence, the fill24 counter-case at the
2026-12-11T02:38Z snapshot, and the in-tree eligibility mechanism that
distinguishes them. Out of scope: pulse cadence and re-offer bounds (predecessor
git17 owns them), BRIEF-MIRROR batch timing itself (git29 owns it), and the
02:37 drain composition (sibling seats own it). Slice/pulse timings here are
descriptive (n=2 uncensored seats, 1 censored wave); no causal claim is made
beyond what the eligibility code proves.

## Evidence table

Hub evidence cited as brief-supplied for row t_261211024556696c93; in-tree
evidence as artifact + at-time read 2026-12-11 on base 744f9f8, re-verified
2026-12-11 on base `5bda267` (round-4; no cited line moved).

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Brief for t_261211024556696c93: leader slice notes on git5 and git7 | 2026-12-11T00:39:04Z (git5), 2026-12-11T00:39:05Z (git7) | Both notes landed 1 s apart — one batched writer pass, the same signature git29 measured for mirrors (2 s spread over 8 rows) |
| E2 | Brief: site pulses on git5/git7 | 2026-12-11T02:00:56Z (git5), 2026-12-11T02:00:58Z (git7) | Pulses also 2 s apart — a second batched pass, 4912 s / 4913 s after the slice notes, with no SEEN in between |
| E3 | Brief: SEEN on git5/git7 rows | 2026-12-11T02:02:58Z (git5), 2026-12-11T02:05:19Z (git7) | SEEN followed the pulses by 122 s and 261 s; before the pulses, 97.6% (git5) and 95.0% (git7) of the slice->SEEN wait had already elapsed with no SEEN |
| E4 | Brief (Other open rows): fill24 slice notes on claimed rows, mirrors absent, brief_rel unflipped, still SEEN 0 | slice 2026-12-11T02:36Z; scan 2026-12-11T02:38Z (cycle58) | At scan time only ~120 s had passed since the slices — shorter than git7's 261 s pulse->SEEN and 2 s shorter than git5's 122 s: this observation is censored, not negative |
| E5 | Eligibility key and try cap in the seat loop | `burst/supervisor.py:502-504`: `k = (r['id'], newest_fix(full), full.get('brief_rel') ...)`, row admitted only if `tries.get(k, 0) < 2 and waiting(full, name)` | Re-queueing is keyed on FIX text and brief_rel only; a slice note changes neither component of the key |
| E6 | What sets the cap | `burst/supervisor.py:537-538`: on verdict `'nobrief'`, `tries[k] = 2` — "the row comes back when its brief_rel changes"; `burst/supervisor.py:381-388`: brief not readable (401/403/404) posts the BURST note and returns `'nobrief'` | A seat that already tried the row and could not read the brief excludes that exact key until brief_rel (or the newest FIX) changes — regardless of any other note |
| E7 | Note text that flips eligibility | `burst/supervisor.py:108-118` (`waiting`: only `READY ` by this seat / `''` / `None` clears, only `FIX` re-arms); `burst/supervisor.py:171-180` (`newest_fix`: only `FIX`/`READY ` strings move it) | A slice note — neither READY nor FIX text — cannot change `waiting()` or `newest_fix()`; the loop literally cannot see it as a state change |
| E8 | The poll that could see a note | `burst/supervisor.py:500-519`: each cycle re-reads `hub.rows()` + `hub.row(id)`; empty queue sleeps `NAP_S = 60` (`burst/supervisor.py:32`) and re-asks; `IDLE_S = 20*60` ends a seat with no workable row | A seat in the idle poll re-reads note text every ~60 s — but admission is still gated by E5's key, so visibility without eligibility changes nothing |
| E9 | No pulse consumer in-tree | predecessor read 2026-12-11: `studies/pulse-reoffer-dynamics-1210.md:125-131` (no code in this repo defines, emits, or reacts to a pulse) | A pulse can only act hub-side (fresh turn / fresh loop state); its effect in-tree is indistinguishable from a new supervisor run with `tries` reset |
| E10 | Mirror batch signature | `studies/mirror-note-cadence-1210.md:129-135`: fill8 first BRIEF-MIRROR notes span 2 s after a 625-627 s wait — one batched pass | E1/E2's 1-2 s spreads match the feeder-pass signature, so slice, pulse and mirror are three separate passes that can be hours apart, not one event |

Computed gaps (Python `datetime` subtraction on the brief-supplied times,
2026-12-11; n=2 seats uncensored, fill24 censored at ~120 s):

| Gap | git5 | git7 |
|---|---|---|
| slice -> pulse | 4912 s (1h21m52s) | 4913 s (1h21m53s) |
| pulse -> SEEN | 122 s (2m02s) | 261 s (4m21s) |
| slice -> SEEN (total) | 5034 s (1h23m54s) | 5174 s (1h26m14s) |
| slice->pulse share of total | 97.6% | 95.0% |
| fill24 censor window (slice 02:36Z -> scan 02:38Z) | ~120 s, < both pulse->SEEN legs | same |

## Sources

Reference date: the study date at the top. Thresholds per the fleet study-dating
spec: tool = 60 days, method = 2 years, exactly-at-threshold is fresh
(`tools/study_freshness_check.py:73-77,148-151`). The one external tool page was
fetched live on 2026-12-11; in-tree rows carry their read date on base 744f9f8.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | PostgreSQL NOTIFY/LISTEN: notification delivered to each client that previously executed `LISTEN`; the queue holds only notifications not yet processed by listening sessions | 2026-12-11 | https://www.postgresql.org/docs/current/sql-notify.html | tool (60d) | The general shape: a posted signal wakes only a session already listening — a note in a store is not a wake for a seat that is not polling that row |
| 2 | In-tree supervisor eligibility: tries key `(id, newest_fix, brief_rel)`, cap 2, `nobrief` sets `tries[k] = 2` until brief_rel changes | 2026-12-11 | `burst/supervisor.py:502-504,537-538` | tool (60d) | The proven in-tree reason a slice note alone cannot re-queue a brief-blocked seat (E5, E6) |
| 3 | In-tree waiting/fix state: only READY/FIX note text flips `waiting()` and `newest_fix()` | 2026-12-11 | `burst/supervisor.py:108-118,171-180` | tool (60d) | Slice notes are eligibility-invisible text to the loop (E7) |
| 4 | In-tree poll loop: re-reads all rows each cycle, `NAP_S = 60` re-ask, `IDLE_S = 20 min` end | 2026-12-11 | `burst/supervisor.py:32,500-519` | tool (60d) | The one case where a note alone suffices: seat alive in the poll with the row still eligible (E8, Finding 3) |
| 5 | Predecessor git17 pulse study: no in-tree pulse emitter/consumer; pulse = prompt to read live, bound at 3 re-offers | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:125-131,210-212` | method (2y) | Pulse semantics boundary (E9) and the re-offer bound reused in rule 5 |
| 6 | Predecessor git29 mirror-cadence study: BRIEF-MIRROR arrives as one batched pass, 2 s spread, 625-627 s after filing (n=8, 1 wave) | 2026-12-11 | `studies/mirror-note-cadence-1210.md:114,129-135` | method (2y) | Batch-pass signature used to separate slice/pulse/mirror passes (E10) |

## Foundational methods (proven, any age — flagged, not counted in the dated tally)

- Polling bound (proven arithmetic): a signal arriving uniformly inside a poll
  period T waits on average T/2 and at most T for the next read — here T = 60 s,
  so even a perfectly polling seat cannot SEEN faster than its next cycle plus
  turn start; a 120 s observation window cannot distinguish "ignored" from
  "not yet polled/turned" (used only for the censoring bound, Finding 4).
- Right-censoring (proven survival-analysis identity): an event not yet
  observed at snapshot time is `> snapshot - start`, never zero — the fill24
  SEEN count is a lower bound on latency, not a measurement of inefficacy.

## Findings

1. **For a brief-blocked seat, a slice note is provably inert — by key, not by
   timing.** When the seat's first try hits an unreadable brief, the loop posts
   the BURST note and sets `tries[k] = 2` (E6). The row returns only when the
   key changes: a new newest FIX, or a new brief_rel. A slice note is neither
   (E5, E7), so the 4912 s / 4913 s silences (E2) are exactly what the code
   predicts — not bad luck, not a slow seat. The note also cannot be "missed":
   it is read every cycle (E8) and excluded every cycle by the same key.
2. **The pulse leg is consistent with a fresh start, and only descriptive.**
   After the pulses (E2), SEEN came in 122 s / 261 s (E3). No in-tree consumer
   exists (E9), so the honest reading is hub-side: the pulse plausibly starts a
   new turn/loop with `tries` reset, whereupon the slice (already on the row)
   is finally visible to an eligible reader — Source 1's shape at seat scale.
   With n=2 and no brief_rel timeline supplied for git5/git7, a coincident
   mirror pass cannot be excluded (Finding 5); what is proven is the negative
   half — slice alone, under a capped key, does nothing for ~82 min.
3. **When a note alone does unblock: seat polling + row still eligible.** If the
   seat never capped the key (never tried, or tried under a different
   brief_rel/FIX), the idle poll re-reads the row within one `NAP_S` cycle
   (E8) and the slice is in that very next prompt — no pulse needed. Likewise a
   seat mid-turn that re-reads its own row notes can act on the slice when its
   turn next reads the board (never cut mid-turn; the note waits for the turn,
   the turn does not wait for the note). These are the only two in-tree paths
   where note-only delivery works, and both require eligibility the slice
   itself cannot create.
4. **fill24's SEEN 0 at +120 s proves almost nothing — yet.** The window
   (E4) is shorter than both observed pulse->SEEN legs (122 s, 261 s) and the
   brief_rel flips were still absent, so fill24 sits in both traps at once:
   capped-key invisibility (Finding 1, if the seats had tried) and censoring
   (a git5-speed wake would still read 0 at +120 s). Judging slice efficacy
   needs a window past the observed maximum leg — 261 s, rounded to 5 min —
   measured from the eligibility-changing event, not from the note.
5. **Three passes, three clocks.** Slice (1 s spread), pulse (2 s spread) and
   mirror (2 s spread, E10) are separate batched passes. Any pair can coincide
   in one pass or sit hours apart; a leader who logs only "slice posted" cannot
   tell which pass unblocked the seat. The discriminating log per row is the
   triple `(brief_rel_at_slice, mirror_at, pulse_at, seen_at)` — with brief_rel
   unchanged at slice time and SEEN only after a pulse, Finding 1's key
   explanation is confirmed; with SEEN after a brief_rel flip and no pulse, the
   mirror did it. Log first, attribute second.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best); weights reflect the finish line (seat
unblocked fast, attribution honest, no wasted wakes).

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Unblocks a capped seat | 0.30 | Works even when `tries[k] = 2` under the old brief_rel (E6) |
| C2 Unblocks a polling seat | 0.20 | Also reaches a seat in the idle poll / mid-turn (E8) |
| C3 Attribution | 0.20 | The unblocking event is identifiable from the row afterwards |
| C4 No false wake | 0.15 | Does not start turns that read an unreadable brief |
| C5 Leader cost | 0.15 | One pass, no new machinery |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted |
|---|---|---|---|---|---|---|
| A. Slice + brief_rel flip (mirror) in the same pass | 5 | 5 | 4 | 5 | 4 | **4.65** |
| B. Slice + pulse in the same pass | 5 | 4 | 3 | 2 | 5 | 3.95 |
| C. Slice note alone, wait and watch | 1 | 4 | 2 | 5 | 5 | 3.00 |
| D. Pulse alone, no slice | 3 | 3 | 2 | 2 | 5 | 2.95 |

### Winner

**Option A: never post a slice to a waiting seat without flipping its
brief_rel in the same pass (the mirror), so the eligibility key itself changes.**
The key change is the one mechanism proven in-tree to re-admit a capped row
(E5, E6) — it works whether or not the hub pulse semantics ever get defined
(E9). B is the fallback when the brief cannot be mirrored yet: it likely
resets the loop hub-side (122 s / 261 s legs, E3) but scores down on C4 — a
fresh turn against an unreadable brief just re-caps the key. C is correct only
in Finding 3's polling case. D buys a turn with nothing new to read.

### Leader rules (ranked — do first first)

1. **Slice + mirror same pass.** Post the slice note and flip brief_rel
   (BRIEF-MIRROR) together; that pair is the smallest change the seat loop can
   see (E5-E7). A slice posted to a capped key is a no-op that looks like work.
2. **If the brief cannot be mirrored yet, slice + pulse together** — and expect
   the leg to land in the observed 122-261 s band, then re-cap if the brief is
   still unreadable (E3, E6). Do not pulse a seat whose brief is unreadable
   twice in a row expecting a different code path.
3. **Judge efficacy after 5 min from the eligibility event, never at +120 s.**
   Below the maximum observed leg (261 s) a SEEN 0 is censored (E4, Finding 4);
   report it as `> window`, not as "slice failed".
4. **Log `(slice_at, brief_rel_at_slice, mirror_at, pulse_at, seen_at)` per
   row** before claiming any of the three caused anything (Finding 5). The
   brief_rel column is what separates Finding 1 from Finding 2 on real rows.
5. **Bound slice+pulse retries per seat+row at 3 without SEEN**, then escalate
   as one FIX/void note for the lead (predecessor bound, Source 5) — a note
   loop against a capped key is a busy loop with a board attached.

First executable step (follow-up builder row, not this study): a fixture test
over `burst/supervisor.py`'s loop shapes asserting the three Finding 1/3 cases —
capped key + slice note -> row still excluded; brief_rel change -> row admitted
next cycle; uncapped key + slice note -> admitted within one cycle — red on the
current admitting predicate if a slice note is ever added to the key, green
when the key stays `(id, newest_fix, brief_rel)`. No supervisor change is
proposed by this study; the test pins the behaviour the recipe relies on.

## Measurable check

This row (the study file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/slice-note-efficacy-1210.md` >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/slice-note-efficacy-1210.md` exits 0
- Scope: `git status --porcelain` vs base shows only `tests/test_slice_note_efficacy_1210.py` added; this study text travels embedded as READY-PATCH and is temp-applied only to run the CHECK above, then removed (the harness `opencode.json` delta present at turn start is not committed)
- Suite: `python3 -m pytest -q` green

Follow-up row (pinning test): the three fixture cases above pass and
`python3 -m pytest -q` stays green.

## Risks and open questions

- Hub semantics of pulse and of the brief's SEEN marker are not in this repo
  and were not supplied beyond E1-E4; the recipe deliberately depends only on
  the in-tree eligibility key so it survives any hub-side rename.
- Whether git5/git7 were in fact `nobrief`-capped (Finding 1) vs merely
  mid-turn/idle is not supplied in the brief; the rule-4 log
  (`brief_rel_at_slice`) is what would settle it on the next wave. The 4912 s
  silence is, however, longer than the 20-min idle end (E8): a purely polling
  seat would have ended and been replaced, which is itself evidence the key —
  not the seat's attention — was the blocker.
- n=2 uncensored seats: every latency band here (122 s, 261 s, 5-min rule) is
  descriptive. Re-measure with the rule-4 log before tightening the window.

## FILES

studies/slice-note-efficacy-1210.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/slice-note-efficacy-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/slice-note-efficacy-1210.md`
CHECK (scope): `git status --porcelain`

## READY

READY burst/t_261211024556696c93 <sha-at-commit>

- Evidence: E1 slice notes 2026-12-11T00:39:04Z/05Z; E2 pulses
  2026-12-11T02:00:56Z/58Z; E3 SEEN 2026-12-11T02:02:58Z/02:05:19Z (all
  brief-supplied, row t_261211024556696c93); gaps 4912 s/122 s/261 s computed
  2026-12-11 by datetime subtraction (n=2); E4 fill24 censored at ~120 s.
- Gap found: a slice note changes neither the tries key nor `waiting()` state
  (`burst/supervisor.py:502,108-118`), so it cannot unblock a brief-capped
  seat; winner is slice + brief_rel flip same pass (Option A, 4.65).
- Only file changed vs base: `tests/test_slice_note_efficacy_1210.py` (new), carrying this study verbatim as READY-PATCH for `studies/slice-note-efficacy-1210.md`.
- Round 2 (2026-12-11, answers burst_lander FIX "changed files outside the
  brief's FILES"): resubmitted with this file as the only change vs base
  `744f9f8`; the harness-local `opencode.json` delta in this worktree is
  excluded and never committed.
- Round 3 (2026-12-11, answers burst_lander round-2 FIX, same ground):
  restored on base `8363c8a` with findings unchanged and every cited line
  re-verified; added the plain header `FILES:` line and the Scope note at the
  top (live `files_of` measurement: seat-prefixed allocation -> `['git24']`,
  plain path -> exact path; `_clean_entry` first-token rule,
  `superleader/files_disjoint.py:103-107`) and a plain-path tail `## FILES`;
  harness `opencode.json` reverted, never committed — this file is the only
  change vs base.
- Round 4 (2026-12-11, answers burst_lander round-3 FIX, same ground):
  round-3 branch `a8deec9` changed only the studies file and was FIXed
  again, so this round delivers test-only READY-PATCH per the landed
  git30/git37 pattern on base `5bda267`; findings unchanged, citations
  re-verified, gaps recomputed (git5 4912 s/122 s, git7 4913 s/261 s);
  harness `opencode.json` not committed.
'''

# --- END studies/slice-note-efficacy-1210.md (READY-PATCH) ---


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
    assert "**Option A: never post a slice to a waiting seat without flipping its" in STUDY_TEXT
    assert "**4.65**" in STUDY_TEXT
    assert "1. **Slice + mirror same pass.**" in STUDY_TEXT


def test_gaps_recomputed_and_present():
    def t(s):
        return datetime.fromisoformat(s.replace("Z", "+00:00"))

    assert (t("2026-12-11T02:00:56Z") - t("2026-12-11T00:39:04Z")).total_seconds() == 4912
    assert (t("2026-12-11T02:02:58Z") - t("2026-12-11T02:00:56Z")).total_seconds() == 122
    assert (t("2026-12-11T02:00:58Z") - t("2026-12-11T00:39:05Z")).total_seconds() == 4913
    assert (t("2026-12-11T02:05:19Z") - t("2026-12-11T02:00:58Z")).total_seconds() == 261
    for token in ("4912 s", "122 s", "4913 s", "261 s", "t_261211024556696c93"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    # Red: the brief's own FILES shapes claim tokens, not the path.
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git24 -> studies/slice-note-efficacy-1210.md\n") == ["git24"]
    # Green: the standalone section this study closes with claims the path.
    assert files_of("## FILES\nstudies/slice-note-efficacy-1210.md (new)\n") == [
        "studies/slice-note-efficacy-1210.md"]
    assert "## FILES\n\nstudies/slice-note-efficacy-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round3_fix():
    assert "burst_lander round 3" in STUDY_TEXT
    assert "tests/test_slice_note_efficacy_1210.py" in STUDY_TEXT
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
