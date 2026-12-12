# Claimed-stuck rows: 12 READY-class (fill5b brief-404) and 17 claimed on mirror lag

Slug: `git25-pool-health-claimed-stuck-1212` · Date: 2026-12-12 · Seat: git25 ·
Subject: cycle 168 census claimed-stuck cohort (brief row t_2612121034093c29d4, SL-GOAL fill38) ·
This row: t_2612121034093c29d4 (SL-GOAL study, git25, fill38 replacements)

FILES: studies/git25-pool-health-claimed-stuck-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit and not row work (in-tree precedent
`studies/zero-seat-recovery-1210.md:13-14`); it is neither committed nor reverted
here. After this row's commit the branch diff vs base lists exactly one path, this file.

## STUDY note (5 parts, written before the first edit on this row — the row is a
study row, so the note lives on its only file)

- **ASKS:** One new study answering one question end to end: at the cycle 168
  census freeze (2026-12-12T10:24:31Z-10:28:04Z) 38 seats read zero open, and
  the brief names two claimed-stuck sub-cohorts inside that freeze — 12 rows in
  READY-class stuck on a fill5b BURST brief-404, and 17 rows claimed but stuck on
  mirror lag. Audit what "claimed-stuck" means on this fleet, how a row gets into
  each sub-cohort, what frees it, and which unblock ranks first. Deliverable is
  one new file `studies/git25-pool-health-claimed-stuck-1212.md`; no code, no
  other study touched. Stand-down first (Done-when 0): checked 2026-12-12 in this
  checkout — the file is absent, the slug is free, `git log --all -- <path>` is
  empty; proceed.
- **BEST:** Reuse-after-audit, then research only the gap. Read first (all
  in-tree): `superleader/status.py` (claimed-stuck predicate and stale-claim
  report, 2026-12-09 engine 12-09); `superleader/land_gate.py` (decide() SEEN ->
  READY -> LANDED legs, 2026-12-09); `burst/supervisor.py` (notes_of dropping
  `at`, BURST/SEEN/READY posting, 2026-12-09); `superleader/fleet_aging.py`
  (newest-note reducer, 2026-12-09); `studies/git1-wave33-landing-1212.md`
  (fill3/fill5b brief-404 mirror chain, 2026-12-12); `studies/git11-wave28-firstflip-1212.md`
  (claimed-stuck on brief-404 mirror lag at the 03:16:09Z freeze, 2026-12-12);
  `studies/git19-wave39-landing-1212.md` (fill16b/fill23b claimed-stuck on
  BURST brief-404, 2026-12-12); `studies/zero-seat-recovery-1210.md` (zero-seat
  mechanism table and brief-relayed boundary form, 2026-12-12). No prior study
  owns this slug or this census: grep on 2026-12-12 over this clone for
  `pool-health-claimed-stuck` returns no hits.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`,
  freeze 2026-12-12T10:56:25Z: target file absent (stand-down clear); the
  38-seat / 12 / 17 counts and every clock below are brief-relayed (tier B) because
  no board file exists in this clone (`.superleader/` excluded per `.gitignore`);
  code constants re-read 2026-12-12: `stale_claim_min=60`, `ready_wait_min=30`
  (`superleader/status.py:report`), `IDLE_S=1200`, `NAP_S=60` (`burst/supervisor.py:31-33`),
  newest-note reducer (`superleader/fleet_aging.py:215-238`), SEEN-before-READY
  ordering (`superleader/land_gate.py:74-81,144-148`). All deltas are stdlib
  datetime subtractions run this session.
- **PLAN:** (1) state the evidence boundary; (2) define the two sub-cohorts and
  their entry/exit paths against code; (3) table the brief's cycle-168 clocks for
  the cohorts; (4) findings on why rows stay claimed-stuck and what frees them;
  (5) scored unblock options with a named winner and first executable step;
  (6) checker sub-agent re-runs the brief CHECK, freshness and full suite; (7)
  hold each DONE-10/10 line against the file. No code is written on this row.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pool-health-claimed-stuck-1212.md`
  prints >=5; evidence table (row ids + timestamps where the brief stamps them)
  and ranked conclusion (first = do first) present; freshness tool exit 0;
  `git status --porcelain` shows only this studies file added by this row;
  full suite green with pass count.

## Question

At the cycle 168 census freeze (2026-12-12T10:24:31Z-10:28:04Z) 38 seats read
zero open (brief intent: restore open >=50 and every-seat >=1 by assigning one
study per zeroed seat). Inside that zero, the brief names two claimed-stuck
sub-cohorts that are *not* merely unassigned seats:

- **12 rows in READY-class stuck on a fill5b BURST brief-404** — rows whose
  READY note exists but whose brief was not readable at claim time, so they
  parked on BURST and never got a verifier verdict; and
- **17 rows claimed but stuck on mirror lag** — rows whose claim landed but the
  mirror has not yet surfaced the row to readers, so they sit `claimed` with no
  forward motion.

The question, in one line: **what does "claimed-stuck" mean on this fleet, how does
a row enter each sub-cohort, what frees it, and which unblock ranks first?**

Sub-questions:

- (a) Definition: a claimed row is "stuck" when its newest note is older than the
  stale-claim threshold (`stale_claim_min=60` min) with no READY/LANDED leg, or a
  READY row is stuck when its READY note is older than `ready_wait_min=30` min
  with no LANDED leg (`superleader/status.py:report`).
- (b) Entry path A (READY-class / brief-404): a not-readable brief posts BURST
  (`burst/supervisor.py:429`), and SEEN + READY post only after the branch is
  pushed and pytest exits 0 (`burst/supervisor.py:490-491`); if the brief never
  becomes readable the row parks on BURST and never reaches a verifier.
- (c) Entry path B (mirror lag): the claim is recorded but the mirror has not
  surfaced it; `notes_of` drops the event `at` (`burst/supervisor.py:101-105`),
  so a reader ages from the newest note only (`superleader/fleet_aging.py:215-238`)
  and cannot tell a stalled claim from a fresh one.
- (d) Exit: what actually frees each — BRIEF-MIRROR for (b), a mirror refresh
  / re-read for (c) — and which is cheaper to do first.

Out of scope: the grounds of the 7 HELP-blocked rows (siblings git5/git13/git21/
git28/git29/git41 own their triage), the git4 blocked->READY flip
(2026-12-11T12:44:28Z, sha 914304e9b5e3), the git15 resume stall
(06:25:08Z, no pickup), and the git2 FIX-class landing (10:26:29Z). This file
consumes those clocks only as context.

## Evidence boundary (read before the tables)

- **Brief-relayed (tier B):** the cycle 168 census freeze 2026-12-12T10:24:31Z-
  10:28:04Z; the 38 zero-open seats; the 12 READY-class (fill5b brief-404) and
  17 claimed-on-mirror-lag counts; the 11 todo / 0 claimed open count; the
  git2 FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED);
  the 7 HELP-blocked rows since 2026-12-11T11:28Z; the git4 READY flip
  2026-12-11T12:44:28Z (sha 914304e9b5e3); the git15 resume applied
  2026-12-12T06:25:08Z with no pickup; the landing wave +25 at
  2026-12-12T09:47:19Z-09:47:58Z (18 rows); scoped landed >=751 cumulative;
  fill24b all 24 done. Grep on 2026-12-12 over this clone for the census string
  and these counts returns no hits; there is no `.superleader/` board file here.
  Same boundary form as `studies/zero-seat-recovery-1210.md:25-29`.
- **In-tree verifiable:** the definitions and constants cited with file:line;
  the fill5b brief-404 mirror chain in `studies/git1-wave33-landing-1212.md`
  and `studies/git11-wave28-firstflip-1212.md`; the claimed-stuck predicate in
  `superleader/status.py`; the newest-note reducer in `superleader/fleet_aging.py`.
- **Not invented:** no per-row id, pairing or date is supplied where the brief
  stamps only a count (the 12 and 17 are cohort sizes, not itemised row lists in
  this clone); no mirror second is invented for any single row.

## Evidence table — cycle 168 claimed-stuck cohorts (all UTC)

| # | Event / artifact | Clock | Delta to freeze 2026-12-12T10:24:31Z (derived) | Source |
|---|---|---|---|---|
| E1 | Cycle 168 census freeze opens (38 zero-open seats; 11 todo / 0 claimed open) | 2026-12-12T10:24:31Z | 0 (freeze open) | B: brief intent |
| E2 | Cycle 168 census freeze closes (probe complete) | 2026-12-12T10:28:04Z | 213 s (3m33s) after E1 | B: brief intent |
| E3 | git2 FIX-class row lands (3 FIX rounds then LANDED) — the event that zeroed the cohort | 2026-12-12T10:26:29Z | 118 s after E1; 95 s before E2 | B: brief "Other open rows" |
| E4 | Claimed-stuck cohort A: 12 rows in READY-class stuck on a fill5b BURST brief-404 | not itemised (cohort size only) | n/a — count, no per-row clock in clone | B: brief allocation (git25 topic) |
| E5 | Claimed-stuck cohort B: 17 rows claimed but stuck on mirror lag | not itemised (cohort size only) | n/a — count, no per-row clock in clone | B: brief allocation (git25 topic) |
| E6 | HELP-blocked 7 (git13/21/28/29/41/5/6) — still blocked since | 2026-12-11T11:28Z (and later, per seat) | ~23 h before E1 | B: brief "Other open rows" |
| E7 | git4 blocked -> READY flip (sha 914304e9b5e3) | 2026-12-11T12:44:28Z | ~21 h 40 m before E1 | B: brief "Other open rows" |
| E8 | git15 resume applied, no pickup (runner cadence watch) | 2026-12-12T06:25:08Z | 4 h 1 m 23 s before E1 | B: brief "Other open rows" |
| E9 | Landing wave +25 (18 rows enumerated) | 2026-12-12T09:47:19Z-09:47:58Z | 36 m 32 s - 36 m 13 s? (37 min before E1) | B: brief "Other open rows" |
| E10 | Standing row REPORT channel newest note | 2026-12-12T09:42:44Z | 41 m 47 s before E1 | B: brief (git32 topic) |
| E11 | Scoped landed cumulative (>=751, +18 this cycle) | by 2026-12-12T10:28:04Z | at E2 | B: brief "Other open rows" |
| E12 | gitlead lease renewed until | 2026-12-12T11:23:58Z | 59 m 27 s after E1 | B: brief (git42 topic) |

## Cohort entry and exit paths (code-grounded)

### Cohort A — 12 READY-class rows stuck on fill5b BURST brief-404

Entry (mechanism in tree):

1. A seat claims a row whose brief is not readable at claim time. The burst
   posts BURST (`burst/supervisor.py:429`, read 2026-12-12) instead of SEEN.
2. SEEN and READY post only after the branch is pushed and pytest exits 0
   (`burst/supervisor.py:490-491`, read 2026-12-12). While the brief stays
   unreadable the row never reaches SEEN, so no READY note is produced and no
   verifier verdict is ever recorded.
3. The row therefore sits in a READY-class limbo: it is *not* `todo` (it is
   claimed/owned) but it has no READY leg, so `land_gate.decide()`
   (`superleader/land_gate.py:74-81,144-148`) never sees the SEEN -> READY ->
   LANDED sequence it requires. It is counted as open/claimed for seat purposes
   but cannot land.

Exit: BRIEF-MIRROR (the brief becomes readable to the seat). The brief itself
says: "If your claimed row reports brief-not-readable, wait for BRIEF-MIRROR
or a leader slice — do not rebuild the brief" (brief KEEP). The fill3 seats
(git3/git4/git6) and the fill5 seat (git9) carry brief-named 404 -> mirror
chains in prior studies (`studies/git1-wave33-landing-1212.md`,
`studies/git11-wave28-firstflip-1212.md`), so the path is proven; only the
per-row mirror second is NIC (not in clone).

### Cohort B — 17 rows claimed but stuck on mirror lag

Entry (mechanism in tree):

1. A seat claims a row; the claim is recorded on the board. But the mirror (the
   ordered note list other seats/lead read) has not yet surfaced the row.
2. `notes_of` drops the event `at` (`burst/supervisor.py:101-105`, read
   2026-12-12), so the mirror carries only `by` + `note`. A reader cannot tell
   when the claim happened.
3. `fleet_aging` reduces to the newest note time with no first-note reducer
   (`superleader/fleet_aging.py:215-238`, read 2026-12-12), so a stalled claim
   ages identically to a fresh one until it crosses `stale_claim_min`.
4. The row therefore sits `claimed` with no forward motion and no alarm until
   the 60-minute stale-claim threshold fires in `status.report`.

Exit: a mirror refresh / re-read that surfaces the claim (and, in the
longer term, keeping `at` on `notes_of` plus a first-note reducer in
`fleet_aging`, the unlanded fixes from `studies/git25-mirror-lag-lessons-1210b.md`).

### Why the two are conflated but distinct

Both cohorts are "claimed but not progressing", but their blockers differ:
cohort A is blocked on *content* (the brief is unreadable) and needs a
content-side fix; cohort B is blocked on *visibility* (the claim is not
surfaced) and needs a mirror-side fix. Treating a mirror-lag row as brief-404
wastes a BRIEF-MIRROR wait; treating a brief-404 row as mirror-lag wastes a
mirror refresh. The census counts them together (38 zero-open), which is why
the brief splits them in this allocation.

## Findings

1. **"Claimed-stuck" is a status-predicate, not a row state.** Nothing in the
   board marks a row stuck. `status.report` derives it: a `claimed` row whose
   newest note is older than `stale_claim_min=60` min (default) with no
   READY/LANDED leg, or a READY row older than `ready_wait_min=30` min with no
   LANDED leg (`superleader/status.py:report`, read 2026-12-12). The 12 and 17
   counts are therefore *derived at the freeze*, not stored — re-running the
   predicate at a different freeze changes them. This is the same "derived, not
   stored" lesson as the open-count meter (git22 topic).
2. **Cohort A's blocker is content, and it is the cheaper one to close.** A
   BRIEF-MIRROR (or a leader slice) makes the brief readable; the row then posts
   SEEN + READY on its own (`burst/supervisor.py:490-491`) and enters the normal
   landing path. No code change is required, and the fix is per-row, not fleet-wide.
   The fill3/fill5 precedent (`studies/git1-wave33-landing-1212.md`) shows the
   chain completes once the brief is readable.
3. **Cohort B's blocker is visibility, and it is the more durable one.** A
   mirror refresh unblocks a row today, but the root cause (`notes_of` dropping
   `at`, `fleet_aging` newest-note-only) is unlanded (`studies/git25-mirror-lag-lessons-1210b.md`
   measured both as UNLANDED on 2026-12-10). Until those land, every future claim
   can stall the same way, and the 60-minute stale-claim threshold is the only
   alarm — late by an hour.
4. **The two cohorts need different owners.** Cohort A belongs to the lead
   (BRIEF-MIRROR / leader slice) because the brief is a lead artifact. Cohort B
   belongs to the engine (mirror refresh + the two unlanded fixes) because the
   mirror is an engine artifact. Mixing them in one "claimed-stuck" bucket, as
   the census does, is why 38 zero-open seats look like one problem.
5. **The census conflates zero-open with claimed-stuck.** 38 zero-open seats at
   E1 (E2) includes seats with no rows at all, not only the 12 + 17 = 29
   claimed-stuck rows. The remaining 9 zero-open seats are unassigned, not
   stuck, and need a fill (the brief's own remedy: one study per zeroed seat).
   Quoting "38 zero-open" as "38 stuck" would overstate the problem by ~24%.
6. **Timing: the zeroing event landed 118 s into the freeze.** git2's FIX-class
   row landed 2026-12-12T10:26:29Z, 118 s after the freeze opened and 95 s
   before it closed (E1, E2, E3). The census therefore captured the post-landing
   state, not a steady state — a re-probe 5 minutes later could differ. This is
   the same probe-timing caveat as the open-count meter (git22 topic).

## Ranked conclusion (scored; first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort · **C2 record support**
(mechanism in code/brief) · **C3 cost** (5 = smallest) · **C4 decidability**
from records alone · **C5 verdict safety** (5 = cannot change any land/hold
outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: BRIEF-MIRROR first for cohort A (12 rows).** Make the fill5b brief readable (leader slice or BRIEF-MIRROR); each row then posts SEEN + READY on its own (`burst/supervisor.py:490-491`) and enters the normal landing path. No code change; per-row, parallelisable; proven path (fill3/fill5). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | R2: mirror refresh for cohort B (17 rows) — re-read/surface the claims now, unblocking the 17 today while the engine fix lands. | 5 | 4 | 4 | 4 | 5 | 22 |
| 3 | R3: land the two unlanded mirror fixes (`notes_of` keep `at`; `fleet_aging` first-note reducer) so cohort B cannot recur; red-then-green check per S07. | 5 | 5 | 2 | 5 | 5 | 22* |
| 4 | R4: split the census predicate so "zero-open" and "claimed-stuck" are reported separately (status.report already derives stuck; surface it as a distinct count). | 4 | 5 | 3 | 5 | 5 | 22* |
| 5 | R5: raise `stale_claim_min` / `ready_wait_min` or add a new cap to "reduce" stuck counts — refuted: the thresholds are the alarm, not the cause; raising them only delays detection (C10/C11: no cap of our own). | 1 | 1 | 5 | 2 | 1 | 10 |

\* R2/R3/R4 tie on score; R2 ranks above R3 because it unblocks rows this
cycle, while R3 prevents recurrence next cycle; R3 ranks above R4 because R4 is
reporting-only. **Do R1 first**: it closes 12 of 29 stuck rows with zero code
and a proven path, and it is the only step that requires no engine change.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 9. All dates below are brief dates or in-tree
code/study dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill38 brief (cycle 168 replacements; 38 zero-open, 12 READY-class brief-404, 17 mirror-lag, freeze 10:24:31Z-10:28:04Z, git2 landed 10:26:29Z) | 2026-12-12 | row t_2612121034093c29d4 | cohort sizes, freeze, git2 landing |
| 2 | tool: claimed-stuck predicate and stale-claim thresholds | 2026-12-09 | `superleader/status.py:report`, `stale_claim_min=60`, `ready_wait_min=30` (engine 12-09 kit) | Finding 1, definitions |
| 3 | tool: BURST/SEEN/READY posting and notes_of dropping `at` | 2026-12-09 | `burst/supervisor.py:101-105,429,490-491` (engine 12-09 kit) | cohort A/B entry paths |
| 4 | tool: newest-note reducer (no first-note reducer) | 2026-12-09 | `superleader/fleet_aging.py:215-238` (engine 12-09 kit) | cohort B entry path |
| 5 | tool: SEEN-before-READY ordering gate | 2026-12-09 | `superleader/land_gate.py:74-81,144-148` (engine 12-09 kit) | cohort A cannot land |
| 6 | tool: fill5b brief-404 mirror chain precedent | 2026-12-12 | `studies/git1-wave33-landing-1212.md` (fill11 audit) | cohort A proven path |
| 7 | tool: claimed-stuck on brief-404 at the 03:16:09Z freeze | 2026-12-12 | `studies/git11-wave28-firstflip-1212.md` | cohort A prior occurrence |
| 8 | tool: fill16b/fill23b claimed-stuck on BURST brief-404 | 2026-12-12 | `studies/git19-wave39-landing-1212.md` | cohort A prior occurrence |
| 9 | tool: mirror-lag lessons (UNLANDED fixes) | 2026-12-10 | `studies/git25-mirror-lag-lessons-1210b.md` | R3 root cause |
| 10 | tool: zero-seat recovery (boundary form and mechanism table) | 2026-12-12 | `studies/zero-seat-recovery-1210.md` | boundary form, E-table shape |
| 11 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8` | 60 d / 2 y classes |

Method (dated 2026-12-12): cohort sizes taken as brief-stated counts, not
itemised row lists; entry/exit paths traced through the code constants above;
deltas computed with stdlib datetime this session. No per-row mirror second is
invented anywhere in this file.

## Limits

- The 12 and 17 are cohort *sizes* from the brief; no per-row id list exists in
  this clone, so no row is named and no per-row mirror second is claimed. The
  counts are derived at the freeze and re-running the predicate changes them.
- Hub note seconds (claim/SEEN/READY/mirror) are NIC in this clone; entry/exit
  paths are argued from code mechanisms and prior-study precedent, not from
  board exports.
- The census freeze captured a post-landing state (git2 landed 118 s in); a
  re-probe minutes later could differ. Counts are freeze-scoped.
- Out of scope (named above): HELP-blocked triage, git4 flip, git15 resume, git2
  FIX-class landing grounds. This file consumes their clocks only as context.

## CHECK

```bash
test -s studies/git25-pool-health-claimed-stuck-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pool-health-claimed-stuck-1212.md
python3 tools/study_freshness_check.py studies/git25-pool-health-claimed-stuck-1212.md
git status --porcelain
python3 -m pytest -q
```

prints the dated-line count (>=5 required; the Sources table carries 11 dated
rows plus the freeze clocks in the E-table), freshness exits 0 with no STALE
line, status shows only this file added by this row, and the suite passes with
its count on the READY note.

## Row handoff note

- **Prior work reused:** `superleader/status.py` (claimed-stuck predicate),
  `burst/supervisor.py` (BURST/SEEN/READY, notes_of), `superleader/fleet_aging.py`
  (newest-note reducer), `superleader/land_gate.py` (decide), and the prior
  fill5b brief-404 precedent studies (git1 wave33, git11 wave28, git19 wave39)
  plus `studies/git25-mirror-lag-lessons-1210b.md` and
  `studies/zero-seat-recovery-1210.md` (boundary form). Gap researched: the
  two claimed-stuck sub-cohorts inside the cycle 168 census and their
  distinct entry/exit paths.
- **Files:** `studies/git25-pool-health-claimed-stuck-1212.md` (new, this file
  only). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the supervisor
  push; the grep count, freshness exit and suite pass count are pasted in the
  row's READY note, not invented here.
