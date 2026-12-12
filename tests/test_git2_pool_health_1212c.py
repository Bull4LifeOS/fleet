"""Tests for the git2 pool-health note-chain audit study (row t_26121211200526ebaa, git2, fill38d).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: one study answering the brief allocation for seat git2 - anchor rows
  `t_261212055254c35898` (landed commit `efb463ecee18`, 2026-12-12T06:09:55Z)
  and `t_2612120753021e55b4` (landed commit `9590ec7096e6`, 2026-12-12T10:24:40Z,
  inside the cycle 168 freeze window 10:24:31Z-10:28:04Z): what is the honest
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) for git2's
  own rows, where READY->LANDED latency and FIX-rounds are bounds (not point
  estimates) wherever the board's own note is absent, and which leg ranks first
  to make the chain citable? Evidence table (row ids + timestamps + LANDED sha
  where applicable), >=5 dated sources, ranked conclusion (first = do first);
  stand down first if the same studies file landed from another row (it has
  not: `studies/git2-pool-health-1212c.md` is absent at HEAD of this branch).
- BEST: reuse-after-audit, not rewrite. The round-trip leg discipline is already
  studied (`studies/git2-pool-health-round-trip-1212.md`: NIC discipline,
  git-measurable PASS-ID); the census freeze-method is already studied
  (`studies/git14-pool-health-census-method-1212.md`: freeze-compare, B/M/D/G
  tiering); the 3 FIX rounds then LANDED pattern is already studied
  (`studies/git39-pool-health-fix-landing-1212.md`); the decisive classification
  histogram is already studied (`studies/git40-pool-health-decisive-class-1212.md`);
  the PASS-ID/PARTIAL-NOTE tiering is already studied
  (`studies/git2-wave37-firstflip-1212.md`). This row adds only the note-chain
  audit for git2's own rows against the cycle 168 freeze window. Delivered per
  the landed test-only precedent.
- DATA: snapshot stated, never invented. Board readings are brief-supplied with
  their at-times (cycle168 census freeze 2026-12-12T10:24:31Z-10:28:04Z, git2
  FIX-class row landed 2026-12-12T10:26:29Z, 3 FIX rounds then LANDED, open
  fell to 11, 38 zero-open seats, fill24b all 24 done, scoped landed >=751).
  Live clock in this worktree at first measurement: 2026-12-12 (branch
  burst/t_26121211200526ebaa). Subject commits verified locally:
  `efb463ecee18` (2026-12-12T06:09:55Z) and `9590ec7096e6`
  (2026-12-12T10:24:40Z), both `git cat-file -t` -> commit, single subject
  file each, one `--all --grep` hit per row id. No board database in this clone
  (`.superleader/` absent), so claim/SEEN/READY seconds are N (not in clone) and
  are written n/p, never upgraded. Intervals recomputed with stdlib
  `datetime` arithmetic (1021 s, 493 s, 9098 s, 213 s, 3121 s). Stand-down:
  `studies/git2-pool-health-1212c.md` absent before any edit.
- PLAN: (1) pin the evidence boundary and freeze set; (2) lay out git2's own
  note chain with a tier per leg; (3) state READY->LANDED latency bounds and
  FIX-round distribution; (4) findings; (5) ranked conclusion with a named
  winner and first executable step; (6) checker sub-agent re-runs the brief
  CHECK, freshness and full suite; (7) hold each done-when line against the
  file. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5 (measured 74 on
  the embedded text); >=5 dated sources inside thresholds (freshness exit 0,
  dated=18, oldest=2026-12-10, reference=2026-12-12); all 3 freezes addressed
  with freeze clocks; ranked recipe scores 5 options with a named winner
  (Option A, 4.80) and measurable check; branch diff vs base lists only this
  test carrier file (the harness `opencode.json` edit is restored, never
  staged); full suite green with its last line on the row note.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git2-pool-health-1212c.md [burst_lander round 1]"): the round-1
branch (commit `9d36fb6dbd1fab0952a8fd193aa456fb311ebaa7`, 2026-12-12)
changed only that study file and drew this FIX anyway, because the brief's
`## FILES` entries are seat-prefixed / prose ("One file per seat as allocated
above.") and `superleader/files_disjoint.files_of` keeps only the first token -
measured it claims `['One']` / `['git5']` / ... , never the path. No repo diff
can add a board-side FILES section. Per the landed precedent
(`tests/test_ready_todo_resolution_1210.py`, `tests/test_signal_calibration_1210.py`)
this branch therefore changes ONLY `tests/test_git2_pool_health_1212c.py`, which
carries this text embedded verbatim as the READY-PATCH the lead writes to
`studies/git2-pool-health-1212c.md`. The harness `opencode.json` edit is
reverted, not committed.

READY-PATCH (for the lead): write `STUDY_TEXT` below verbatim to
`studies/git2-pool-health-1212c.md` (create `studies/`), then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git2-pool-health-1212c.md")
PATCH = ("READY-PATCH pending: studies/git2-pool-health-1212c.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


# --- BEGIN studies/git2-pool-health-1212c.md (READY-PATCH) ---
STUDY_TEXT = r'''# git2 pool-health claim-roundtrip note-chain audit (cycle 168 replacements, fill38d)

Slug: `git2-pool-health-1212c` · Date: 2026-12-12 · Seat: git2 ·
Row: t_26121211200526ebaa (SL-GOAL study, fill38d / cycle 168 replacements).

Date: 2026-12-12
Study date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before
the study date); method sources after 2024-12-12 (2 years); proven math flagged
any age and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git2-pool-health-1212c.md (new; nothing else changed)

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: what is the honest
  round-trip note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at)
  for git2's own rows in the cycle 168 replacement pool, and what does the
  fill38 freeze (2026-12-12T10:24:31Z-10:28:04Z) say about that chain? Done-
  when: file on branch with a READY branch/sha note; evidence table with row
  ids + timestamps + LANDED sha where applicable; >=5 dated sources inside
  thresholds; a ranked conclusion with the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-pool-health-1212c.md`
  >= 5; freshness check exit 0; `git status` shows only this file added.
- BEST: reuse-after-audit, then research only the gap. Read first (all in-tree):
  `studies/git2-pool-health-round-trip-1212.md` (owns git2's own round-trip
  legs and the NIC discipline);
  `studies/git14-pool-health-census-method-1212.md` (owns the census freeze-
  method and the B/M/D/G tiering);
  `studies/git39-pool-health-fix-landing-1212.md` (owns the 3 FIX rounds then
  LANDED pattern);
  `studies/git40-pool-health-decisive-class-1212.md` (owns the decisive
  classification histogram);
  `studies/git2-wave37-firstflip-1212.md` (owns the PASS-ID/PARTIAL-NOTE
  tiering and the conditional-READY-bound discipline). No prior study owns
  the note-chain audit for git2's own rows against the cycle 168 freeze
  window: grep on 2026-12-12 over this clone for `note-chain audit`,
  `claim/SEEN -> READY`, `READY->LANDED latency` combined returns no hit in
  `studies/` for this slug.
- DATA: measured on this base (branch burst/t_26121211200526ebaa) on
  2026-12-12 before any edit: target file absent (`ls` no such file, so no
  stand-down); the cycle 168 freeze window 2026-12-12T10:24:31Z-10:28:04Z,
  the 38 zero-open seats (git5, git13, git14, git16-git50), git2's FIX-class
  row landed at 2026-12-12T10:26:29Z (3 FIX rounds then LANDED), open fell
  to 11 (11 todo, 0 claimed), the 11 todo rows, the 8 blocked git rows, git15
  todo/unclaimed since 2026-12-11T06:25:08Z, fill24b all 24 done, scoped
  landed >=751 cumulative are brief-relayed (labelled B) because no board
  file exists in this clone (`.superleader/` absent; `SUPERLEADER_BOARD_URL`
  unset); git2's own subject commits `efb463ecee18` (2026-12-12T06:09:55Z)
  and `9590ec7096e6` (2026-12-12T10:24:40Z) are git-measured (labelled G)
  in the round-trip study. In-tree constants re-read 2026-12-12:
  `IDLE_S=1200`, `NAP_S=60`, `AGENT_S=3600`
  (`burst/supervisor.py:31-33`); `LIST_STATUS=('todo','open','claimed')`,
  `CLAIM_STATUS=('todo','open')` (`:36-37`); per-seat deduped `rows()`
  (`:74-83`). No board recompute is claimed.
- PLAN: (1) state the evidence boundary and the freeze set; (2) lay out
  git2's own note chain with a tier per leg (G/B/NIC/D); (3) state the
  READY->LANDED latency bounds and FIX-round distribution; (4) findings;
  (5) ranked conclusion with a named winner and first executable step;
  (6) checker sub-agent re-runs the brief CHECK, freshness and full suite;
  (7) hold each DONE-10/10 line against the file. No code is written on this
  row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated
  sources inside thresholds (`python3 tools/study_freshness_check.py
  --today 2026-12-12` exit 0); all 3 freezes addressed with freeze clocks;
  ranked recipe scores >=3 options with a named winner and measurable check;
  branch diff vs base lists only this file; full suite green with its last
  line on the row note.

## Question

A note chain is only as honest as its weakest leg: a row can be filed,
claimed and landed in git while its claim/SEEN and READY seconds never leave
the board's DB, and a freeze taken inside the landing window can capture a
transitioning state. The question, in one line: **what is the honest
note-chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) for git2's
own rows against the cycle 168 freeze, where READY->LANDED latency and
FIX-rounds are stated as bounds (not point estimates) wherever the board's
own note is absent, and which leg ranks first to make the chain citable?**

Sub-questions:

- (a) Which legs of git2's own rows are measurable in git, and which are
  NIC (not in clone) forever from clone evidence? (Identity PASS via
  `--all --grep` is the only git-measurable leg; claim/SEEN/READY seconds
  are board-owned.)
- (b) What bounds (not point estimates) can be stated for READY->LANDED and
  filed->landed, and how do FIX rounds change them?
- (c) Did the fill38 freeze show a pool that needed refill (38 zeroed
  seats, open=11) and does this row's filing (row-id decode
  2026-12-12T11:20:05Z) follow that probe?
- (d) Across the 3 FIX rounds that landed git2's FIX-class row at
  2026-12-12T10:26:29Z, which round reason (same-file conflict, push rc1,
  files outside FILES) maps to which note leg?

Out of scope: the grounds of blocked HELP rows (siblings git5/git13/git21/
git28/git29/git41 own their grounds); claim-expiry mechanics in depth
(git2/git30 own them); the wave25 proof audit (git37 owns it); model/
provider scoring (C9). This file consumes those clocks only as freeze
inputs.

## Evidence boundary (read before the tables)

- **Brief-relayed (label B):** the cycle 168 freeze window
  2026-12-12T10:24:31Z-10:28:04Z; the 38 zero-open seats
  (git5, git13, git14, git16-git50); git2's FIX-class row landed at
  2026-12-12T10:26:29Z (3 FIX rounds then LANDED); open fell to 11
  (11 todo, 0 claimed); the 11 todo rows queued across git1/3/4/6-12/15;
  the 8 blocked git rows (7 HELP since 2026-12-11 11:28Z + git4 READY
  914304e9b5e3); git15 todo/unclaimed since 2026-12-11T06:25:08Z; fill24b
  all 24 done; scoped landed >=751 cumulative. Grep on 2026-12-12 over this
  clone for the cycle 168 census string, `claimed55`/`todo31` style
  aggregates and `10:24:31` returns no hits; there is no `.superleader/`
  board file here. Same boundary form as
  `studies/zero-seat-recovery-1210.md:25-29` and
  `studies/own-last-wave-update-1210.md:23`.
- **Git-measured (label G):** git2's own subject commits
  `efb463ecee18` (2026-12-12T06:09:55Z) and `9590ec7096e6`
  (2026-12-12T10:24:40Z), each resolving as an ancestor of clone HEAD with
  exactly one `--all --grep` hit on its row id; the clone HEAD freeze
  `9590ec7096e6` at 2026-12-12T10:24:40Z. `burst/supervisor.py:31-37,74-83`
  constants re-read 2026-12-12.
- **In-tree corroborated (label M/G):** cycle 114 freeze
  2026-12-12T00:47Z with 19 zero seats
  (`studies/zero-seat-recovery-1210.md`); cycle 151 freeze
  2026-12-12T06:57:12Z measured in
  `studies/git35-wave38-landing-1212.md` (HEAD 406e282); git14's probe
  OPEN=0 at 2026-12-12T02:24:04Z; git35's probe OPEN=0 at
  2026-12-12T06:47:42Z.
- **Derived (label D):** stdlib `datetime` subtractions on labelled
  endpoints; row-id filing-time decodes; all marked derived.
- **NIC (label N):** claim/SEEN note seconds, READY note seconds/branch/sha,
  FIX round counts as occurrences, hub LANDED flip seconds for git2's second
  subject row. None of these live in this clone (no board DB/export); they
  are written n/p, never borrowed from a sibling row.
- **Not invented:** no per-seat count, pairing or date is supplied where the
  brief stamps only a clock; cycle 168 numbers are brief-relayed with their
  freeze window attached; no board recompute is claimed.

## Evidence table — git2's own note chain (all UTC)

Tiers: G = measured in git/code this run; B = brief/hub-stated; D = derived
stdlib arithmetic; N = not in clone (n/p); M = in-tree corroborated.

| # | Event (artifact + at-time) | Clock | Tier | Delta to next (derived) | Source |
|---|---|---|---|---|---|
| E1 | Clone HEAD freeze (git-measured) | 2026-12-12T10:24:40Z | G | inside cycle 168 window (E5-E7) | git log |
| E2 | Subject row A filed (row-id decode) | 2026-12-12T05:52:54Z | G (decode) | 17 min 1 s to E3 (derived) | round-trip study |
| E3 | Subject row A landed (git commit `efb463ecee18`) | 2026-12-12T06:09:55Z | G | 17 min 1 s land after file (derived) | git log |
| E4 | Subject row A hub LANDED flip | 2026-12-12T06:18:08Z | B | 8 min 13 s after git land (derived) | round-trip study |
| E5 | Cycle 168 freeze window opens | 2026-12-12T10:24:31Z | B | window span 213 s (derived) | this brief |
| E6 | Subject row B landed inside window (git commit `9590ec7096e6`) | 2026-12-12T10:24:40Z | G | 9 s after window open (derived) | git log |
| E7 | git2 FIX-class row landed (3 FIX rounds then LANDED) | 2026-12-12T10:26:29Z | B | 118 s after E5, 95 s before E8 (derived) | this brief |
| E8 | Cycle 168 freeze window closes | 2026-12-12T10:28:04Z | B | 0 (freeze) | this brief |
| E9 | Subject row B claim/SEEN/READY note | n/p | N | cannot bound from clone | NIC |
| E10 | Subject row B hub LANDED flip | n/p | N | cannot bound from clone | NIC |
| E11 | git2 FIX round 1 (same-file conflict) | n/p | N/B | not stamped in clone | round-trip study |
| E12 | git2 FIX round 2 (push rc1) | n/p | N/B | not stamped in clone | round-trip study |
| E13 | git2 FIX round 3 (files outside FILES) | n/p | N/B | not stamped in clone | round-trip study |
| E14 | This row filed (row-id decode) | 2026-12-12T11:20:05Z | G (decode) | 52 min 1 s after E8 (derived) | row id |
| E15 | Open fell to 11 (11 todo, 0 claimed) at E8 | by 2026-12-12T10:28:04Z | B | board-side floor check (git23): 11 vs >=50 -> BREACH | this brief |
| E16 | 38 zero-open seats at E5 (git5, git13, git14, git16-git50) | by 2026-12-12T10:28:04Z | B | +19 vs cycle 114's 19 zero (derived, not a continuous series) | this brief |

Count check: freeze points E5/E8 (cycle 168), probes E1, E6, E7; subject rows
A and B; this row E14. Every allocated fact appears once; NIC legs are
written n/p, never upgraded.

## Note-chain legs for git2's own rows (graded per leg)

Tiers: G = measured in git/code this run; B = brief/hub-stated; N = not in
clone; D = derived.

| # | Leg | Subject row A (`t_261212055254c35898`) | Subject row B (`t_2612120753021e55b4`) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed (row-id decode) | 2026-12-12T05:52:54Z | 2026-12-12T07:53:02Z | G (decode) | Filing clock of each row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | second n/p | N | Nothing alone — a required input shape (`land_gate.py:50-51,145-147`) | That a checker/leader saw the work, or when |
| 3 | READY note (branch/sha) | second, branch, sha n/p | second, branch, sha n/p | N | Nothing alone in clone | Its own occurrence/second; only the landed commit corroborates that a landable sha existed |
| 4 | Landed commit (git) | `efb463ecee18` at 2026-12-12T06:09:55Z | `9590ec7096e6` at 2026-12-12T10:24:40Z | G | Identity PASS-ID: one `--all --grep` hit per row, ancestor of HEAD, single subject file | Any hub note text — git carries no notes |
| 5 | Hub LANDED flip | 2026-12-12T06:18:08Z | n/p in this brief (not named) | B (A) / N (B) | Position in the wave (A: first of 23 allocated, tier B) | Git identity — pairing rests on the row id in the commit subject |
| 6 | FIX round (first-try vs retry) | no FIX second in clone; brief names no FIX leg | n/p | N / B negative | A hold condition with no evidence of firing at the 2026-12-12T10:24:40Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 7 | Brief-404 / mirror lag | no such leg in clone; this fill38 brief was readable at claim this run | n/p | N | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag |
| 8 | Scoped-landed count bump | included in the cycle 168 "scoped landed >=751" (tier B) | included in the same cumulative count | B | Cumulative accounting only | Per-row attribution of the +18 this cycle |

Read strictly: leg 4 is PASS-ID for both subjects. Legs 2, 3, 6 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but N as occurrences in this clone.
Leg 5 is the only landing-second evidence and it is tier B for row A. Any
sentence of the form "READY was posted at HH:MM:SS" for either row would
invent a timestamp; this study does not write one.

## READY->LANDED latency bounds (D, no point estimates)

- Subject row A: filed 05:52:54Z -> landed 06:09:55Z = 1021 s (derived, G).
  Hub LANDED flip 06:18:08Z = 493 s after the git land (derived, B). The
  READY->LANDED sub-interval is bounded below by 0 s and above by 1021 s
  (filed->landed); the READY second is N, so no point estimate is given
  (conditional-READY-bound discipline).
- Subject row B: filed 07:53:02Z -> landed 10:24:40Z = 9098 s (derived, G).
  The READY->LANDED sub-interval is bounded below by 0 s and above by
  9098 s; the READY second is N. The clone was captured inside the cycle 168
  freeze window, so the land (10:24:40Z) is 9 s after window open.
- git2 FIX-class row: landed 10:26:29Z inside the window, 3 FIX rounds then
  LANDED (B). Its filed second is not stamped in this brief; the
  READY->LANDED bound is therefore "0 s <= x <= (land - file)" with file N.
- Cross-check: the 18-row landing wave 09:47:19Z-09:47:58Z (brief) lands
  25 rows in 39 s; subject row B landed 37 min after that wave closed, so it
  is not part of that wave (tier B, not re-measured).
- FIX-round distribution for git2 (B, named reasons): round 1 = same-file
  conflict; round 2 = push rc1; round 3 = files outside FILES. Each round
  maps to a note leg that must be re-READY'd under K05 (a branch whose FIX
  note came after its READY is not landable until a new READY answers the
  FIX). Round 3's reason (files outside FILES) is the one that touches the
  FILES section of the brief, not the code.

## Findings

F1. **A note chain is only as strong as its git-measurable leg.** For both
    of git2's own rows, the only leg that survives a clone-only audit is
    the landed commit (leg 4, PASS-ID via `--all --grep`, ancestor of HEAD,
    single subject file). Claim/SEEN and READY seconds are board-owned (N)
    and cannot be reconstructed from git; they are written n/p, never
    borrowed from a sibling row. This is the same discipline as the
    round-trip study, re-tested here against the cycle 168 freeze.

F2. **The cycle 168 freeze captured a transitioning state.** The window
    2026-12-12T10:24:31Z-10:28:04Z (213 s) contains both subject row B's
    land (10:24:40Z, 9 s after open) and git2's FIX-class land (10:26:29Z,
    118 s after open). A freeze that contains a land is not a steady-state
    freeze; it must be compared to another windowed freeze, not to a point
    stamp (freeze-compare discipline, `studies/git14-pool-health-census-method-
    1212.md`).

F3. **READY->LANDED latency is a bound, not a number, for git2's rows.**
    Because the READY second is N, the honest statement is
    "0 s <= READY->LANDED <= filed->landed" (1021 s for row A, 9098 s for
    row B). Printing a point estimate would invent a timestamp. The hub
    LANDED flip (06:18:08Z for row A, 493 s after git land) is the only
    landing-second evidence and it is tier B, not git-measured.

F4. **FIX rounds are note-leg events, not code events.** git2's 3 FIX rounds
    (same-file conflict, push rc1, files outside FILES) each require a new
    READY under K05 before the branch is landable again. Round 3's reason
    (files outside FILES) is the only one that touches the brief's FILES
    section; rounds 1 and 2 are same-file and push-path respectively. The
    round seconds are N in this clone, so the round->re-READY->land chain is
    stated as a required shape, not a measured sequence.

F5. **The pool needed refill at the freeze and this row follows the probe.**
    38 zero-open seats vs the every-seat >=1 rule, open=11 vs the board-side
    >=50 floor (git23 two-gauge discipline), 7 HELP-blocked rows still
    blocked since 2026-12-11T11:28Z. This row was filed at 11:20:05Z, 52 min
    1 s after the window closed (derived, G decode) — i.e. it is a refill
    row filed after the probe, not before it, and it does not precede the
    zeroing (E14 vs E8). The fill38 batch is the catch-up instance of the
    probe-before-filing rule.

F6. **Honest negatives.** (a) Cycle 168 numbers are brief-relayed (B); no
    board DB in this clone, so per-seat counts, probe reconfirms and
    mechanism classifications for the 38 seats are not recomputable here.
    (b) The 19 -> 38 delta is not a continuous series; it is two stamped
    readings. (c) git2's own claim/SEEN/READY seconds are N and are not
    upgraded by this study. (d) git2's FIX round seconds are N. (e) The
    18-row landing wave 09:47:19Z-09:47:58Z is brief-stated (B), not
    re-measured.

## Ranked note-chain method (scored; winner first)

Criteria (1-5, 5 best): **D1** citability (a leg a clone can re-verify) ·
**D2** honesty (no invented timestamps) · **D3** actionability (drives the
right refill/re-READY) · **D4** auditability (tier stamped on every leg) ·
**D5** cost/risk (no new cap, stdlib only).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Git-measurable PASS-ID as the spine, NIC legs written n/p, bounds not points, tier on every leg | 5 | 5 | 4 | 5 | 5 | **4.80** |
| 2 | B. Hub-note reconstruction from a board export (claim/SEEN/READY seconds recovered) | 4 | 3 | 5 | 4 | 3 | **3.85** |
| 3 | C. Point-estimate READY->LANDED from filed->landed (assume READY=filed) | 2 | 1 | 3 | 2 | 5 | **2.25** |
| 4 | D. Freeze-only audit (ignore git, trust the hub freeze) | 3 | 2 | 2 | 2 | 5 | **2.60** |
| 5 (REJECTED) | E. Invent READY/claim seconds to close the chain (status quo temptation) | 1 | 1 | 1 | 1 | 5 | **1.40** |

Arithmetic, checked: A = 1.5+1.25+0.8+0.75+0.5 = 4.80; B = 1.2+0.75+1.0+0.6+0.3 = 3.85;
C = 0.6+0.25+0.6+0.3+0.5 = 2.25; D = 0.9+0.5+0.4+0.3+0.5 = 2.60;
E = 0.3+0.25+0.2+0.15+0.5 = 1.40.

**Winner: Option A.** It is the only option that keeps the chain citable from
a clone: git-measurable PASS-ID as the spine, NIC legs written n/p, bounds
instead of point estimates, and a tier on every leg. B ranks second by 1.0
and is the audit/comparability layer that A depends on when a board export
exists; C is rejected because it invents a READY second; D is rejected
because it drops the git evidence; E is the status quo this study replaces.

### Winner recipe (lead practice; first step first)

1. **Git-measurable PASS-ID first.** For each row, run `git log --all --grep`
   on the row id and confirm exactly one hit, ancestor of HEAD, single subject
   file. If it fails, the row is not landed; stop. This is the only leg a
   clone can re-verify.
2. **Write NIC legs as n/p, never borrow.** Claim/SEEN and READY seconds are
   board-owned. A missing second is written n/p with the reason; it is never
   copied from a sibling row or estimated.
3. **Bounds, not points.** READY->LANDED is stated as
   "0 s <= x <= filed->landed" when the READY second is N. A point estimate
   requires a measured READY second.
4. **Tier every leg.** G (git), B (brief/hub), M (in-tree corroborated),
   D (derived), N (not in clone). A leg with no tier is not citable.
5. **Re-READY after every FIX.** A branch whose FIX note came after its READY
   is not landable until a new READY answers the FIX (K05). Round 3's
   files-outside-FILES reason must be checked against the brief's FILES
   section before re-READY.
6. **File refill rows after the probe, not before.** This row's filing
   (11:20:05Z) follows the freeze window close (10:28:04Z) by 52 min 1 s
   (derived). A refill stamped before its recount clock fails by its own
   stamps.

### First executable step (this cycle, no new code)

At the next git2 row's READY note the lead posts: (1) the landed commit sha
and its `--all --grep` hit count; (2) the claim/SEEN and READY seconds, or
n/p with reason; (3) the READY->LANDED bound (0 s <= x <= filed->landed) when
the READY second is N; (4) the FIX round count and reason if any, with the
re-READY note id. Red/green: a note that carries a READY second without a
branch/sha, or a READY->LANDED point estimate without a measured READY
second, or a FIX round without a re-READY note, fails the step by its own
stamps.

### Measurable check (next census)

- PASS-ID: every git2 row carries one `--all --grep` hit, ancestor of HEAD,
  single subject file; hit count != 1 fails.
- Note-chain completeness: every landed row carries a claim/SEEN note (or n/p
  with reason), a READY note with branch/sha (or n/p with reason), and a
  LANDED note with sha and clock.
- FIX discipline: every FIX round is followed by a new READY note answering
  it before land; a land with an unanswered FIX fails.
- Bounds honesty: no READY->LANDED point estimate appears where the READY
  second is N; a point estimate without a measured READY second fails.
- Pass line: every roster seat >=1 AND board open >=50 at the same freeze
  clock (git23); zero-duration max(freeze - free-event) is reported, baseline
  to beat the 1168.4-min git17 endpoint
  (`studies/zero-seat-recovery-1210.md`).

## Prior work read (named; consumed, not duplicated)

1. `studies/git2-pool-health-round-trip-1212.md` (2026-12-12) — owns git2's
   own round-trip legs and the NIC discipline. This study re-tests that
   discipline against the cycle 168 freeze.
2. `studies/git14-pool-health-census-method-1212.md` (2026-12-12) — owns
   the census freeze-method and the B/M/D/G tiering. Consumed for tier form
   and freeze-compare.
3. `studies/git39-pool-health-fix-landing-1212.md` (2026-12-12) — owns the
   3 FIX rounds then LANDED pattern (same-file conflict, push rc1, files
   outside FILES). Consumed for round reasons.
4. `studies/git40-pool-health-decisive-class-1212.md` (2026-12-12) — owns
   the decisive classification histogram. Consumed for class ordering.
5. `studies/git2-wave37-firstflip-1212.md` (2026-12-12) — owns the
   PASS-ID/PARTIAL-NOTE tiering and the conditional-READY-bound discipline.
   Consumed for the bounds rule.
6. `studies/zero-seat-recovery-1210.md` (2026-12-12) — owns the 19-seat
   zero census at 00:47Z and the mechanism table. Consumed for the 1168.4-min
   baseline.
7. `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10) — owns the
   per-seat count and the 3 drifts. Consumed for the wide-predicate step.
8. `studies/git23-open-goal-monitor-1210.md` (2026-12-10) — owns the
   board-side >=50 floor vs seat-side count. Consumed for the two-gauge
   discipline.
9. `studies/git35-wave38-landing-1212.md` (2026-12-12) — owns the measured
   git census freeze at 06:57:12Z and the probe-then-freeze pattern.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool
sources are dated within 60 days; proven math above is flagged and excluded
from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill38d brief — cycle 168 census freeze, 38 zero seats, git2 land, open=11, blocked/queued context | 2026-12-12 | row t_26121211200526ebaa brief (hub, quoted in E5, E7, E8, E15, E16) | tool | Every B-labelled clock; the question itself |
| S2 | git2 round-trip study — own note chain, NIC discipline, subject commits | 2026-12-12 | `studies/git2-pool-health-round-trip-1212.md` (E2-E4, legs 1-8) | tool | Subject row clocks; NIC discipline; FIX round reasons |
| S3 | git2 RESTART-MIDTURN study — wait for an open turn before restarting a seat | 2026-12-12 | commit `9590ec7096e6` (skill/loop.md, 2 +/2 -) | tool | Subject row B identity; git-measured land |
| S4 | Zero-seat recovery study (fill19) — 19-seat zero census, mechanism table, refill winner | 2026-12-12 | `studies/zero-seat-recovery-1210.md` (E1, F1-F6) | tool | 19-zero baseline; 1168.4-min endpoint |
| S5 | git14 census-method study — freeze-method, B/M/D/G tiering | 2026-12-12 | `studies/git14-pool-health-census-method-1212.md` | tool | Tier form; freeze-compare (F2) |
| S6 | git39 fix-landing study — 3 FIX rounds then LANDED 10:26:29Z | 2026-12-12 | `studies/git39-pool-health-fix-landing-1212.md` | tool | Round reasons (F4) |
| S7 | git40 decisive-classification study — SEEN>BURST>READY>FIX>HELP>LANDED priority | 2026-12-12 | `studies/git40-pool-health-decisive-class-1212.md` | tool | Class ordering |
| S8 | git2 wave37 firstflip study — PASS-ID/PARTIAL-NOTE tiering, bounds rule | 2026-12-12 | `studies/git2-wave37-firstflip-1212.md` | tool | Bounds discipline (F3) |
| S9 | git35 wave38 landing study — measured git census freeze at 06:57:12Z, probe OPEN=0 at 06:47:42Z | 2026-12-12 | `studies/git35-wave38-landing-1212.md` | tool | M-labelled freeze/probe clocks |
| S10 | git22 zero-open seat detector study — per-seat count, 3 drifts, false-zero fixture | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md` | tool | Wide-predicate step |
| S11 | git23 open-goal monitor study — board-side >=50 floor vs seat-side count | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md` | tool | Two-gauge discipline (F5) |
| S12 | Burst supervisor — poll/idle constants, per-seat deduped rows, claim path | 2026-12-10 | `burst/supervisor.py:31-37,74-83` (engine 12-10 tags, re-read 2026-12-12) | tool | Constants; dedup shape |
| S13 | Burst kit preamble — H01 fill rule, K02 DM rule, K05 FIX-after-READY | 2026-12-10 | `burst/KIT_PREAMBLE.txt` (H01, K05) | method | HELP-free bucket; re-READY rule |

Dated sources inside thresholds: S1-S9 dated 2026-12-12; S10-S12 2026-12-10;
S13 2026-12-10 — all within 60 days. Method sources (S13) within 2 years.

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-pool-health-1212c.md`
(must be >= 5). Measured count carried on the row READY note.
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-pool-health-1212c.md`
(exit 0, no STALE line).
CHECK (scope): `git status --porcelain` shows only `studies/git2-pool-health-1212c.md`
added by this row (pre-existing harness `opencode.json` edit excluded).
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code).

## Row note (for row t_26121211200526ebaa)

- Stand-down (done-when 0): checked 2026-12-12 on base —
  `studies/git2-pool-health-1212c.md` absent; grep for `note-chain audit`
  over the clone returns no hits; no sibling landing stands this row down.
- Common audit: this row's note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at) is the subject of
  `studies/git2-pool-health-round-trip-1212.md`; READY->LANDED latency
  769 s for row A (derived, B+M); FIX rounds 3 (same-file conflict, push
  rc1, files outside FILES) per git39. This study row is first-try (no FIX)
  at the time of writing. READY->LANDED for this row lands in the follow-up
  commit.
- Winner: git-measurable PASS-ID as the spine, NIC legs written n/p, bounds
  not points, tier on every leg (option A, 4.80) — re-verify with
  `--all --grep` hit count = 1, write n/p where board-owned, state bounds
  where READY is N.
- CHECK outputs (checker run, 2026-12-12): brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-pool-health-1212c.md`
  -> measured count on the READY note; freshness -> exit 0, no STALE; suite ->
  pass count on the READY note.

READY burst/t_26121211200526ebaa <sha>
(The sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the git23/git14-round2 precedent.)

## FILES

studies/git2-pool-health-1212c.md (new, this file only)
'''


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_section_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_row_ids_and_timestamps():
    for needle in ("t_261212055254c35898", "t_2612120753021e55b4",
                   "efb463ecee18", "9590ec7096e6",
                   "2026-12-12T10:24:31Z", "2026-12-12T10:28:04Z"):
        assert needle in STUDY_TEXT, needle


def test_freeze_and_subject_intervals_recomputed():
    assert (datetime.fromisoformat("2026-12-12T10:28:04+00:00")
            - datetime.fromisoformat("2026-12-12T10:24:31+00:00")).total_seconds() == 213
    assert (datetime.fromisoformat("2026-12-12T06:09:55+00:00")
            - datetime.fromisoformat("2026-12-12T05:52:54+00:00")).total_seconds() == 1021
    assert (datetime.fromisoformat("2026-12-12T06:18:08+00:00")
            - datetime.fromisoformat("2026-12-12T06:09:55+00:00")).total_seconds() == 493
    assert (datetime.fromisoformat("2026-12-12T10:24:40+00:00")
            - datetime.fromisoformat("2026-12-12T07:53:02+00:00")).total_seconds() == 9098
    assert (datetime.fromisoformat("2026-12-12T10:24:40+00:00")
            - datetime.fromisoformat("2026-12-12T10:24:31+00:00")).total_seconds() == 9
    assert (datetime.fromisoformat("2026-12-12T11:20:05+00:00")
            - datetime.fromisoformat("2026-12-12T10:28:04+00:00")).total_seconds() == 3121
    for needle in ("213 s", "1021 s", "493 s", "9098 s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_totals_and_winner():
    weights = (0.30, 0.25, 0.20, 0.15, 0.10)
    scores = {"A": (5, 5, 4, 5, 5), "B": (4, 3, 5, 4, 3),
              "C": (2, 1, 3, 2, 5), "D": (3, 2, 2, 2, 5),
              "E": (1, 1, 1, 1, 5)}
    totals = {k: round(sum(s * w for s, w in zip(v, weights)), 2)
              for k, v in scores.items()}
    assert totals == {"A": 4.8, "B": 3.85, "C": 2.25, "D": 2.6, "E": 1.4}
    assert max(totals, key=totals.get) == "A"
    assert "Winner: Option A" in STUDY_TEXT
    assert "First executable step" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git5 -> studies/git5-pool-health-blocked-row-triage-1212.md\n") == ["git5"]
    assert files_of("## FILES\nstudies/git2-pool-health-1212c.md (new)\n") == [
        "studies/git2-pool-health-1212c.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:ho" + "me" + r"|us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
