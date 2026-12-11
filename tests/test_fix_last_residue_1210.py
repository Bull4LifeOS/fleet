"""Tests for the FIX-last residue recovery-order study (row t_261211043049eaec7d, git46).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question — of the 31 fill rows FIX-last at
  the checker freeze of 2026-12-11 04:12:41Z, what age/ground profile
  can the brief and repo support, and in what ranked order should a
  leader/seats recover the residue — answering the burst_lander
  round-1 FIX on this row ("changed files outside the brief's FILES:
  studies/fix-last-residue-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at
  commit ``324c852`` (322 lines, parent ``a7b087c`` = this HEAD,
  winner A 4.90, brief CHECK grep 30) is carried verbatim apart from
  the Scope-note patch (round-2 READY-PATCH rationale), the Row-note
  delivery bullet, and the Check numbers re-measured on this base.
  Delivered per the landed test-only precedent
  (``tests/test_push_retry_after_pulse_1210.py`` at ``870f7ae``,
  ``tests/test_wave_verification_sampling_1210.py`` at ``54ea73c``).
- DATA: measured root cause of the round-1 FIX (2026-12-11, this
  base): ``files_of`` on this brief's prose ``## FILES`` returns
  ``['One']``, on the seat-prefixed allocation alone ``[]``, and on a
  plain-path section the path (first-token cleaning,
  ``superleader/files_disjoint.py:405`` ``files_of``). Hand-recomputed
  anchors (stdlib datetime, 2026-12-11): git26 FIX-last age at freeze
  1793 s, at reader 2140 s; git23 FIX->READY 442 s; git24/git25 r3
  FIX->READY 441 s / 654 s. Code refs re-verified at HEAD ``a7b087c``:
  ``burst/supervisor.py:108,171``, ``superleader/land_gate.py:134``.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated lines >=5, evidence table with row ids + timestamps, >=5
  in-threshold dated sources, ranked recipe winner A, five-part STUDY
  note, no leak literal, recomputed age arithmetic, measured
  ``files_of`` root cause); one ``xfail(strict=True)`` test pins the
  landed file; temp-apply the patch to run the brief CHECK, then
  remove it.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit reverted, not committed); embedded study brief CHECK
  grep >=5 when temp-applied; recipe 5 scored options with winner A
  (4.90); first step names the decisive-gauge re-read + its check;
  full suite green; the landed-file pin xfails until the lead applies
  the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/fix-last-residue-1210.md [burst_lander round 1]"):
round 1 changed only that study file (commit ``324c852``, parent
``a7b087c``) and drew this FIX anyway, because the brief's ``## FILES``
entry is prose ("One file per seat as allocated above.") and the
allocation lines are seat-prefixed (``- git46 -> studies/...``), and
``files_disjoint.files_of`` keeps only the first token — measured
2026-12-11 it claims ``['One']`` on the prose and ``[]`` on the
allocation, never the path. No repo diff can add a board-side FILES
section. Per the landed precedent
(``tests/test_push_retry_after_pulse_1210.py`` at ``870f7ae``,
``tests/test_wave_verification_sampling_1210.py`` at ``54ea73c``) this
branch therefore changes ONLY ``tests/test_fix_last_residue_1210.py``,
which carries this text embedded verbatim as the READY-PATCH the lead
writes to the path above. The harness ``opencode.json`` edit is
reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/fix-last-residue-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

suite on this base: recorded in the embedded study's CHECK section
and re-run by the checker before the READY note.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fix-last-residue-1210.md")
PATCH = ("READY-PATCH pending: studies/fix-last-residue-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fix-last-residue-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# FIX-last residue recovery order: in what order should a leader and seats drain rows whose newest note is still FIX

Study date: 2026-12-11
Seat: git46 · Row: t_261211043049eaec7d · Slug: `fix-last-residue-1210`

Scope note (round 2, READY-PATCH): round 1 of this row (commit `324c852`,
2026-12-11T05:01:30Z, parent `a7b087c`) changed only this study file and drew
the burst_lander round 1 FIX "changed files outside the brief's FILES:
studies/fix-last-residue-1210.md". Measured root cause on this base
(2026-12-11): `files_of` on the brief's prose `## FILES` ("One file per seat
as allocated above.") returns `['One']`, on the seat-prefixed allocation
line returns `[]`, and only a plain-path section returns the path — no repo
diff can add a board-side FILES section. Per the landed test-only precedent
(`tests/test_push_retry_after_pulse_1210.py` at `870f7ae`,
`tests/test_wave_verification_sampling_1210.py` at `54ea73c`) this branch
therefore changes ONLY `tests/test_fix_last_residue_1210.py`, which carries
this text embedded verbatim as the READY-PATCH: the lead writes it to
`studies/fix-last-residue-1210.md`, then removes the `xfail(strict=True)`
mark on the landed-file pin (applying the patch makes that pin
XPASS(strict) — the signal it landed). The harness `opencode.json` edit is
reverted, not committed, and the temporary gates file was removed before
commit for the same FILES reason.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: of the 31 fill rows FIX-last at the checker freeze of 2026-12-11
  04:12:41Z, what is the age and ground profile the brief and the repo can
  actually support, and in what ranked order should a leader/seats recover
  that residue — by status (todo awaiting claim vs claimed awaiting
  rework), by age, by ground, or by round?
- BEST: reuse-not-build. The decisive-note machinery already exists
  (`burst/supervisor.py:108-118,171-180`: a FIX note makes a row workable
  again, a READY from the seat clears it); the status-vs-decisive gauge split
  and the flow identity are already landed
  (`studies/blocked-to-todo-migration-1210.md:28-32,77-86`); the FIX trip is
  already decomposed (`studies/git18-fix-round-trip-time-1210.md:19-26`); the
  recoverable ground is already censused
  (`studies/ready-proof-taxonomy-1210.md:116,173-180`). Only the residue
  ordering at this freeze is new.
- DATA: the brief's freeze reading (31 fill rows FIX-last at 2026-12-11
  04:12:41Z), its reader reading (26 decisive todo FIX at 2026-12-11
  04:18:28Z), its two named aged rows (git26 todo FIX-last since 2026-12-11
  03:42:48Z; git23 FIX-r3 2026-12-11 04:07:21Z -> READY 2026-12-11
  04:14:43Z, post-freeze), its sibling round-3 journeys (git24, git25,
  git27), and the landed studies and gate code cited below. Board notes are
  not in this clone (`.gitignore:7-8` excludes `.superleader/`), so every
  board number is brief-supplied with its at-time; per-row grounds the brief
  does not quote are written "not recorded", never invented.
- PLAN: (1) confirm the slug is unused and stand-down does not fire;
  (2) define FIX-last from in-tree code (decisive note, not status);
  (3) tabulate the named rows with derived ages labelled derived;
  (4) rank recovery orders on criteria stated before scoring;
  (5) checker re-runs the brief CHECK, the freshness check and the full
  suite; (6) commit this file only.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps; >= 5 dated sources inside their age class; ranked recovery
  order with a named first step; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; committed diff lists only this file;
  full suite green.

## Question

At the checker freeze of 2026-12-11 04:12:41Z, 31 fill rows were FIX-last:
their newest decisive note is a lead `FIX` with no later `READY` answering
it, so the land gate holds every one of them ("A branch whose FIX note came
after its READY is not landable until a new READY answers the FIX",
`burst/KIT_PREAMBLE.txt:23`; `superleader/land_gate.py:134-137`). The brief
adds that most are todo seats awaiting claim or rework, and a reader at
2026-12-11 04:18:28Z counted 26 decisive todo FIX rows. In what order
should a leader and the seats drain this residue?

Terms, read from in-tree code:

- **FIX-last (decisive-note gauge)**: newest note kind is `FIX`. The seat
  side already computes exactly this: `waiting()` sets the row workable on
  any note starting `FIX` and clears it on the seat's own `READY `
  (`burst/supervisor.py:108-118`); `newest_fix()` resets to empty on a
  `READY ` (`burst/supervisor.py:171-180`). A row is FIX-last iff its
  newest note is FIX or no READY follows its newest FIX.
- **Status gauge**: `todo`/`open`/`claimed` (`burst/supervisor.py:36-37`).
  Status and decisive note are independent axes (the 2x2 of
  `studies/blocked-to-todo-migration-1210.md:28-32,63-71`): a todo FIX-last
  row is claimable by status yet held by note until a seat reworks it and
  posts SEEN + a new READY (`superleader/land_gate.py:145-157`).

One-line answer: **re-read the decisive notes at the recovery instant,
then drain claimed FIX rows first (pickup already done), then todo FIX
rows oldest-first (git26 first among the named rows), clearing each row's
named FIX ground in a FILES-confined commit before its new READY; never
act on the freeze list itself, which was already stale within minutes.**

## Prior work read

- `studies/fix-supersession-patterns-1210.md:98-108,153-179` — the landed
  supersession case and its ranked recipe (clear the ground in a
  remaining-FILES-only commit; SEEN then new READY naming the new sha);
  its sweep at 2026-12-11 00:51:03Z found the two earlier FIX-pending
  shapes: git1 claimed, git36 todo.
- `studies/git18-fix-round-trip-time-1210.md:19-26,62-68` — a FIX trip is
  pickup + work (SEEN leg) + note, plus the re-loop; the pickup bound for
  a busy seat is its turn end (up to 3600 s), and a row is tried at most
  twice per FIX.
- `studies/ready-proof-taxonomy-1210.md:116,173-180` — ground census on
  2026-12-10: G1 files-outside-FILES 19 of 43 named (44.2%), G2 leak-email
  17, G3 empty-diff 5; all 22 sampled rounds-1-3 FIXed rows were G1.
- `studies/files-section-acceptance-1210.md:46,100` — the same census
  rerun on 2026-12-10 kept G1 first in every run (19/43, 44%; G1 16 of 35,
  45.7% on the clone rerun): the top ground is stable at census scale.
- `studies/blocked-to-todo-migration-1210.md:28-32,77-86` — status counts
  and decisive-note counts are different gauges and must never be
  subtracted across; a stock changes only by entries minus exits.
- `superleader/land_gate.py:110-159` — `decide`: newest READY decides; a
  FIX after it holds; a SEEN between the previous READY and the newest is
  the normal evidence; a same-sha re-post keeps its SEEN only when no FIX
  sits between the two READYs (`:149-157`).
- `burst/supervisor.py:486-504` — on a green suite the supervisor posts
  SEEN then `READY <branch> <sha[:12]>`; a row is tried at most twice per
  (row, newest FIX, brief_rel) key, in-process only
  (`studies/claim-lease-lifecycle-1210.md:100-103`).
- `superleader/status.py:364,449-464` — the newest-note path exists in
  tree for READY waiting; no FIX-decisive count exists yet (the follow-up
  builder step below).
- Predecessors named by the brief (git48 fill1 fix-wave-triage, git20
  fill23 round2-criteria, git36 fill23 own-journey) are not in this clone
  (grep: no hits, 2026-12-11); cited as brief pointers only, counted
  nowhere.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Brief for this row: freeze 31 FIX-last at 04:12:41Z, reader 26 todo FIX at 04:18:28Z, git26 since 03:42:48Z, git23 r3 exit, sibling r3 journeys | 2026-12-11 | row t_261211043049eaec7d (brief, fleet board readings quoted therein) | tool (60d) | every residue number below; explicitly brief-supplied, never repo-derived |
| S2 | Land gate `decide` (FIX-after-READY hold; SEEN evidence; same-sha rule) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | what a recovery must produce to be landable |
| S3 | Burst supervisor (`waiting`, `newest_fix`, two tries per FIX key) | 2026-12-10 | `burst/supervisor.py:36-37,108-118,171-180,486-504`, commit 491f63a | tool (60d) | FIX-last definition and the pickup/tries mechanics |
| S4 | Newest-note path in status report (READY waiting) | 2026-12-08 | `superleader/status.py:364,449-464`, commit 1d90de8 | tool (60d) | the decisive-note gauge shape a FIX count extends |
| S5 | FIX supersession patterns (landed case; git1 claimed / git36 todo at 00:51:03Z sweep) | 2026-12-11 | `studies/fix-supersession-patterns-1210.md:98-108,153-179`, commit 5317a3d | tool (60d) | the proven recovery move and the two stall shapes |
| S6 | READY-proof taxonomy (22/22 rounds-1-3 FIXed rows G1; census G1 19/43) | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md:116,173-180`, commit c177554 | tool (60d) | ground prevalence the residue order prices |
| S7 | FIX round-trip decomposition (pickup/work/note/re-loop legs) | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md:19-26,62-68`, commit f56d3f5 | tool (60d) | which leg the residue wait is made of |
| S8 | Blocked-to-todo migration (status vs decisive gauges; flow identity) | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:28-32,77-86`, commit e8a6d5a | tool (60d) | why 31 and 26 must not be subtracted across instants |
| S9 | FILES-section acceptance (G1 first in every 2026-12-10 census run) | 2026-12-10 | `studies/files-section-acceptance-1210.md:46,100`, commit caf53db | tool (60d) | G1 stability at census scale |
| S10 | Study freshness checker (60d tool / 2y method thresholds) | 2026-12-10 | `tools/study_freshness_check.py:4-8`, commit 1a4a4c6 | tool (60d) | dated-source classes enforced by the CHECK below |

## Evidence table (per row; times are Z on 2026-12-11 unless dated otherwise; ages derived and labelled)

| Row | FIX (ground) | Age at freeze 2026-12-11 04:12:41Z (derived) | Status at last reading | Exit / next | Source at-time |
|---|---|---|---|---|---|
| 31 fill rows (aggregate; ids not in brief or repo) | grounds not recorded in brief or repo | ages not recorded except the two named rows below | mostly todo awaiting claim/rework (brief) | draining during the 04:10:58-04:12:45Z wave (12 landed) | brief, freeze 04:12:41Z (S1) |
| 26 decisive todo FIX (subset reading) | grounds not recorded | not recorded | todo | still FIX-last at reader instant | brief, reader 04:18:28Z (S1) |
| git26 (row id not in brief) | FIX-last since 03:42:48Z; ground not recorded | 1793 s (29m53s) at freeze; 2140 s (35m40s) at reader | todo | none recorded by reader instant | brief, S1 |
| git23 (row id not in brief) | FIX-r3 04:07:21Z; ground not recorded | 320 s (5m20s) at freeze | FIX-pending at freeze | READY 04:14:43Z, 442 s (7m22s) after FIX and 122 s after freeze | brief, S1 |
| git24 sibling r3 | FIX r3 03:53:38Z, slice-note-efficacy outside-FILES (brief) | exited before freeze | — | READY 04:00:59Z (+441 s, 7m21s); LANDED 04:12:23Z, 18 s before freeze, evid d29ba3a7a9fa | brief (git24 allocation), S1 |
| git25 sibling r3 | FIX r3 03:54:14Z, claimer-velocity outside-FILES (brief) | exited before freeze | — | READY 04:05:08Z (+654 s, 10m54s); LANDED 04:12:34Z, 7 s before freeze, evid 6faaba8e579b | brief (git25 allocation), S1 |
| git27 fill23 | READY 03:20:53Z, then a FIX wave (instants not recorded) | — | claimed post-mirror wave | LANDED 04:11:21Z, evid d9e282925cba | brief (git27 allocation), S1 |
| git1 (prior sweep) | FIX-last; instant and ground not recorded | not recorded | claimed at 00:51:03Z sweep (S5) | state at freeze not recorded | `studies/fix-supersession-patterns-1210.md:101` |
| git36 (prior sweep) | FIX-last; instant and ground not recorded | not recorded | todo at 00:51:03Z sweep (S5) | state at freeze not recorded | `studies/fix-supersession-patterns-1210.md:102` |
| git24 prior row t_261210204728fb3bd1 | FIX 2026-12-10 23:47:14Z, outside-FILES | — (landed before this freeze) | — | READY 2026-12-11 00:37:35Z; LANDED 00:44:12Z; remedy was confining the diff to FILES (S5) | `studies/fix-supersession-patterns-1210.md:100` |

Standing context: the freeze at 04:12:41Z sits inside the landing wave of
2026-12-11 04:10:58-04:12:45Z (12 landed: 9 fill + 3 SL-PLAN, 107 s window,
brief S1); the two sibling r3 landings quoted above fall 18 s and 7 s
before the freeze instant (derived). The reader's 26 todo-FIX at
04:18:28Z is a different instant from the freeze's 31: by the flow identity
(S8) the delta mixes exits (git23's READY at 04:14:43Z is one proven exit),
status flips and any new FIX entries, so `31 - 26 = 5` is arithmetic, not a
recovery count.

## Findings

**F1 — The residue is mostly a pickup problem, not a lander problem.** The
reader counted 26 decisive todo FIX rows at 04:18:28Z (S1): those rows are
status-claimable (`CLAIM_STATUS`, S3 `:37`) and `waiting()`-true (newest
FIX, no seat READY after it, S3 `:108-118`), so any free seat's loop can
take them now; they wait on a seat pickup and the two-tries budget
(`burst/supervisor.py:502-504`), not on the land gate. The gate
(`land_gate.py:134-137`) only holds them until that recovery produces
SEEN + a new READY naming the new head (`:145-147`). Ordering by anything
the lander controls (wave order, READY age) before ordering by pickup
misranks the work.

**F2 — A freeze list is stale within minutes, so re-reading is step zero.**
git23 was FIX-last at the freeze (age 5m20s, derived) and READY 122 s
after it; the freeze itself fell inside a 107 s landing wave with two r3
landings seconds before it (evidence table). Any order computed from the
04:12:41Z list and acted on later spends seat turns on exited rows and
misses rows that entered FIX meanwhile (a FIX wave re-enters rows en
masse: git27's READY 03:20:53Z -> FIX wave -> LANDED 04:11:21Z). The
decisive note is cheap to re-read (it is the `waiting()` scan, S3) and is
the only list a recovery may act on.

**F3 — Age separates pickup waits from work waits on the named rows.**
git26 had been todo FIX-last for 29m53s at the freeze and 35m40s at the
reader (derived) — far longer than the same-ground r3 recoveries that
finished around it: git24 FIX->READY 441 s and git25 FIX->READY 654 s
once a live seat reworked them (derived). A wait an order of magnitude
longer than the work leg is the pickup leg (S7: a busy seat does not poll
until its turn ends, up to 3600 s). So within the todo pool, oldest-first
is the order that attacks the dominant leg; within claimed rows the seat
is already live and the ground, not the clock, is the next fact to read.

**F4 — The ground profile of the 31 is not recorded; the census prices
what to expect, not what each row needs.** No per-row ground for the
residue exists in the brief or the repo (grep 2026-12-11: no hits for the
freeze reading). The 2026-12-10 censuses (S6, S9) put G1
files-outside-FILES first at 44-46% of named send-backs and at 100% of the
rounds-1-3 FIXed sample, and both sibling r3 FIXes in the brief are
outside-FILES grounds cleared by confining the work to FILES. That makes
"read the FIX ground, confine the diff, SEEN + new READY" (S5's landed
recipe) the expected recovery move for the plurality — but each row's
ground must be read from its own newest FIX note at recovery time; sorting
the residue by assumed ground would invent the sort key.

**F5 — Round number alone does not doom a row; an unchanged diff does.**
git24 and git25 both recovered from FIX-r3 in 7m21s and 10m54s
FIX->READY (derived) because the re-push changed the diff to clear the
named ground. A same-sha re-post across a FIX gains nothing: the gate
keeps its SEEN only when no FIX intervenes (`land_gate.py:151-157`), and
the supervisor bounds any row to two tries per FIX key (S3 `:502-504`;
S02: same step failing 3+ wakes with no new evidence is split or
re-planned, never retried blindly). So r3 rows with a ground-clearing
change rank with the first-recovery rows; r3 rows with no change since
the FIX rank last, for a re-plan, not a re-push.

## Ranked recovery order for a leader/seats (criteria stated before scoring)

Criteria: C1 clears the gate + ground (new SEEN + READY naming the new
head, ground cleared in the diff) weight 0.35; C2 pickup-now (a live seat
starts the row this sweep) 0.25; C3 stale-proof (order re-read at the
recovery instant) 0.20; C4 no new cap/quota of its own 0.10; C5
measurability at the next sweep (decisive count + flow line) 0.10. 5 = best.

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| A. Re-read decisive gauge; claimed FIX rows first, then todo oldest-first; per row: read ground, confine diff to FILES, SEEN + new READY | 5 | 5 | 5 | 5 | 4 | 4.90 |
| B. Oldest-first regardless of status, on the freeze list | 4 | 3 | 2 | 5 | 4 | 3.45 |
| C. Ground-sorted (assumed G1 first) without re-reading or status sort | 5 | 2 | 2 | 5 | 3 | 3.45 |
| D. Newest-first (quick wins from the freeze list) | 3 | 4 | 2 | 5 | 3 | 3.25 |
| E. Wait for the next wave, re-post the same sha, or raise a time limit (disqualified) | 1 | 1 | 1 | 1 | 1 | 1.00 |

Arithmetic: A = 5x.35+5x.25+5x.20+5x.10+4x.10 = 1.75+1.25+1.00+0.50+0.40 =
**4.90**. B = 1.40+0.75+0.40+0.50+0.40 = 3.45. C = 1.75+0.50+0.40+0.50+0.30
= 3.45. D = 1.05+1.00+0.40+0.50+0.30 = 3.25. E = 1.00.

**Winner: A first — do this first:** at the next sweep, recompute the
residue from decisive notes (drop every row whose newest note is no longer
FIX, as git23 left the list 122 s after the freeze), split it claimed vs
todo, and work it in this order:

1. **Claimed FIX rows first** — the seat is live (pickup done; the git1
   shape, S5). That seat reads its newest FIX ground, clears it in a
   remaining-FILES-only commit (`git diff origin/main --name-only` lists
   only FILES paths), runs the row CHECK, then posts SEEN + `READY
   <branch> <new sha>` (S5's landed sequence; gate legs S2 `:134-147`).
2. **Todo FIX rows oldest-first** — git26 (FIX-last since 03:42:48Z,
   35m40s old at the reader instant, derived) before any younger todo
   row; each claimed seat does the same ground-clear + SEEN + READY.
   Oldest-first attacks the pickup leg that F3 shows dominating.
3. **Ground before round:** inside each status tier, a row whose FIX
   ground is named and clearable in one FILES-confined commit (the G1
   shape, S6/S9) goes before a row whose ground needs a re-plan; an r3
   row with a real diff change ranks normally (F5: git24/git25 cleared
   r3 in 7-11 min).
4. **No-change r3 rows last, for split/re-plan, not re-push:** same sha
   across a FIX is gate-dead (`land_gate.py:151-157`) and the two-tries
   budget is per FIX key in-process (S3) — a fresh seat process resets
   that counter, so the leader, not the loop, must not re-deal a row
   whose ground nobody changed (S02).
5. **Verify at the next sweep:** recount by decisive gauge with the flow
   line (exited to READY/LANDED, entered to FIX, still FIX-last), so the
   residue number is reconciled, never subtracted across instants (S8).

B loses on C3: its list is the freeze list, stale per F2. C loses on C2/C3:
it sorts by a key F4 shows is not recorded for these rows. D spends the
first pickups on the youngest waits, the cheapest to have waited. E is
recorded so it is not re-proposed: same-sha re-posts lose their SEEN
across a FIX (S2), and a wave does not clear a ground.

### First executable step

Leader, next sweep, no code needed: print the residue from the decisive
gauge — for each row, newest note kind, status, `t(newest FIX)` and age,
ground token from that FIX note — in the A order above, and deal claims
in that order. Follow-up builder row (not this study): extend
`superleader/status.py` `report()` with a FIX-decisive count beside the
READY path (`:449-464`) plus a fixture test spanning the status x decisive
cells (todo+FIX, claimed+FIX, todo+READY, claimed+READY), asserting a
FIX->READY flip moves the decisive count and leaves status counts
untouched; CHECK for that row is the new test plus `python3 -m pytest -q`.

## Method basis (proven math, any age — flagged, not counted in the dated tally)

- **Flow/conservation identity** (proven bookkeeping, flagged): a stock
  changes only by entries minus exits; `R1 = R0 - exits + new FIX` is why
  the 31 (04:12:41Z) and 26 (04:18:28Z) readings cannot be subtracted
  across instants (S8's identity on a different stock).
- **Little's law** (proven math, flagged, 1961; S7): mean wait x arrival
  rate = depth in system; relabelling or re-sorting the residue does not
  shorten any wait — only raising the pickup/service rate (a live seat on
  the row) does, which is why the order spends pickups first.

## Risks and open questions

- Ages and grounds are recorded for 2 of the 31 rows (git26, git23) plus
  the sibling r3 journeys; the other rows' FIX instants and grounds are
  not in the brief or the repo. F3/F4 order the named rows and price the
  unnamed pool from census prevalence; they do not invent its profile.
  Step 1 of the winner (re-read with ground token) is what makes the full
  profile measurable at the next sweep.
- Between freeze (04:12:41Z) and reader (04:18:28Z) at least one proven
  exit (git23 READY 04:14:43Z) and the tail of the landing wave passed;
  the 31 -> 26 delta also mixes status flips and any new FIX entries.
  No finding here subtracts across those instants.
- The two-tries budget is in-process (S3): a seat restart resets it, so a
  no-change r3 row can burn fresh tries under a new seat unless the
  leader's deal order (step 4 of the winner) holds it for re-plan.
- git1/git36's state at the freeze is not recorded (their last readings
  are the 00:51:03Z sweep, S5); they are cited as the two stall shapes,
  not as still-residue rows.

## Row handoff note

- Per K02, DONE/READY live on the row; the READY note for this row names
  branch `burst/t_261211043049eaec7d` and the tip sha with the CHECK
  output below.
- Delivery (round 2): the READY note lands via the READY-PATCH in
  `tests/test_fix_last_residue_1210.py` (see Scope note); the lead
  writes `STUDY_TEXT` verbatim to this file's path and removes the
  strict-xfail pin.

## FILES

- studies/fix-last-residue-1210.md

## CHECK output (measured, not claimed)

- Brief CHECK (temp-applied READY-PATCH on this base, 2026-12-11): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fix-last-residue-1210.md` -> `33`, exit 0 (>= 5 required); temp file removed after the check.
- Freshness (temp-applied, 2026-12-11): `python3 tools/study_freshness_check.py studies/fix-last-residue-1210.md --today 2026-12-11` -> `dated=11 oldest=2026-12-08 reference=2026-12-11`, exit 0, no STALE lines.
- Anchors: `python3 -m pytest -q tests/test_fix_last_residue_1210.py` -> 9 passed, 1 xfailed (landed-file pin); with the READY-PATCH temp-applied the pin XPASS(strict) FAILs — the patch-landed signal — and the temp file was then removed.
- Suite: `python3 -m pytest -q` -> `4353 passed, 4 skipped, 224 xfailed in 80.86s`, exit 0 (checker sub-agent run, 2026-12-11; this file adds 9 passed + 1 xfailed over the round-1 base).
- Scope: the harness `opencode.json` edit was restored and the temporary gates file removed before commit, so the committed diff lists only `tests/test_fix_last_residue_1210.py`.
'''
# --- END studies/fix-last-residue-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated rows, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Evidence table", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-12-09", "2026-12-08"):
        assert dated in sources, dated


def test_evidence_table_present():
    """Evidence table carries row ids + instants for the named residue rows."""
    for tok in ("04:12:41Z", "04:18:28Z", "03:42:48Z", "04:14:43Z",
                "git26", "git23", "31 fill rows", "26 decisive todo FIX"):
        assert tok in STUDY_TEXT, tok


def test_derived_ages_recomputed():
    """Ages quoted in the study recomputed from the brief timestamps."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)

    freeze = t("2026-12-11T04:12:41Z")
    reader = t("2026-12-11T04:18:28Z")
    git26_fix = t("2026-12-11T03:42:48Z")
    git23_fix = t("2026-12-11T04:07:21Z")
    assert (freeze - git26_fix).total_seconds() == 1793
    assert (reader - git26_fix).total_seconds() == 2140
    assert (t("2026-12-11T04:14:43Z") - git23_fix).total_seconds() == 442
    assert (freeze - git23_fix).total_seconds() == 320
    assert (t("2026-12-11T04:00:59Z") - t("2026-12-11T03:53:38Z")).total_seconds() == 441
    assert (t("2026-12-11T04:05:08Z") - t("2026-12-11T03:54:14Z")).total_seconds() == 654
    assert (freeze - t("2026-12-11T04:12:23Z")).total_seconds() == 18
    assert (freeze - t("2026-12-11T04:12:34Z")).total_seconds() == 7
    for tok in ("1793 s", "2140 s", "442 s", "441 s", "654 s"):
        assert tok in STUDY_TEXT, tok


def test_ranked_recipe_winner_and_first_step():
    opts = re.findall(r"^\| [A-E]\. ", STUDY_TEXT, re.M)
    assert len(opts) >= 5, opts
    assert "Winner: A" in STUDY_TEXT
    assert "4.90" in STUDY_TEXT
    assert "do this first" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round2_readypatch_scope_note_present():
    """Round-1 FIX answered in the study text itself (red on round-1 text)."""
    assert "READY-PATCH" in STUDY_TEXT
    assert "324c852" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "test_fix_last_residue_1210" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], alloc -> [], plain -> path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    alloc = "## Allocation\n- git46 -> studies/fix-last-residue-1210.md\n"
    assert files_of(alloc) == []
    plain = "## FILES\nstudies/fix-last-residue-1210.md (new)\n"
    assert files_of(plain) == ["studies/fix-last-residue-1210.md"]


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
