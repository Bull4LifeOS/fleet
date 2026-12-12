# READY-but-todo: a READY note with status `todo` is availability, not undo

Slug: `ready-but-todo-anomaly-1210` · Date: 2026-12-11 · Seat: git29 · Row: t_261211022213ee3517

FILES: studies/ready-but-todo-anomaly-1210.md (new, this study only)

Scope note (burst_lander round 3 FIX, answered): the FIX named this file as
"changed files outside the brief's FILES". This file IS the brief's allocated
deliverable (allocation: git29 -> studies/ready-but-todo-anomaly-1210.md,
2026-12-11). The brief's own FILES section is the prose line "One file per
seat as allocated above (studies/<slug>.md per allocation list)", which the
house parser reads as `['One']` (verified live 2026-12-11:
`superleader.files_disjoint.files_of` -> `['One']`; the allocation arrow line
sits outside the FILES part and is never read). DECIDED: keep the single-file
output at the brief's named path, touch no code, and carry a standalone FILES
section at the end of this file and in the commit message body (the landed
round-3 pattern, e.g. `studies/rsi-layer-composition-1210.md:5-13`,
2026-12-11). No out-of-scope change exists to remove: the prior commit for
this row (00cf8fe, 2026-12-11) contained only this file, re-verified with
`git show --stat` before resubmitting.

Round 4 (RELEASE, engine 2026-12-12T14:07Z, gitlead HELP7 109175): the
round-3 refusal was the lander's, not this row's — this file sat on the
brief's allocation line and the lander read it as outside FILES; fixed by
SEAT-ALLOC-FILES commit 6844a1588 (a blocked row never rides a train,
`burst_lander.py:796`), and the row was released back to todo on 2026-12-12.
No code change was needed unless the branch's tests were red; the file's
substance is unchanged, and only the in-tree line refs below were re-read at
this HEAD on 2026-12-12 (the tree advanced since the 2026-12-11 draft; line
numbers moved, no mechanism changed).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** git7 row `t_26121100244990c59e` carries a READY note at
  2026-12-11T02:05:19Z (brief) yet showed status `todo` at 2026-12-11T02:19:48Z
  (brief): did a lease/pulse flip it after READY, and what should a reader
  trust — the ready field/notes or the status field? Find sibling cases in
  wave notes. Deliverable: this one file, evidence table (row ids +
  timestamps), >=5 dated sources, ranked reader rules (first = do first).
- **BEST:** Reuse the readers already landed, do not invent a fourth notion
  of ready: `superleader/ready_note.py` (note kinds), `superleader/land_gate.py`
  (landability), `superleader/fleet_waiting.py` / `superleader/status.py`
  (newest-note waiting), and `burst/supervisor.py` (`waiting()` at :123-138,
  claim path at :612-621). Predecessors to extend, not redo:
  `ready-field-staleness-1210` (F/D/S triple), `claim-lease-lifecycle-1210`
  (claimed->todo flips), `ready-to-landed-wait-1210` (lease expiry during a
  READY wait), `standing-ready-turnover-1210` (git7 todo+claimed snapshot).
- **DATA:** No live board in this clone (`.superleader/` gitignored; grep for
  `t_26121100244990c59e` at 02:05:19Z/02:19:48Z over `studies/ superleader/
  burst/ tools/ tests/` = 0 hits for the timestamps, verified 2026-12-11), so
  the target pair is brief-supplied and labelled as such. What is measured
  here (2026-12-11): the interval 02:05:19Z->02:19:48Z = 869 s by recomputed
  arithmetic; sibling rows from landed studies with row ids + timestamps;
  in-tree reader code read at file:line; dated sources by `git log -1 --format=%cs`
  read 2026-12-11.
- **PLAN:** (1) pin the target case and its 869 s window; (2) tabulate sibling
  READY/status divergences with timestamps; (3) pin each in-tree reader's
  notion and the claim path that can leave a worked row at `todo`; (4) rank
  mechanism hypotheses by sibling support — none proven for the target row;
  (5) state ranked reader rules, reconciling the strict-rule conflict.
- **DONE-10/10:** this file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-but-todo-anomaly-1210.md`
  returns >=5; evidence table carries row ids + timestamps, brief-supplied
  items labelled; >=5 dated sources (60d tools); ranked conclusion with
  do-this-first item; full suite green; `git status` shows only this file
  added (the `opencode.json` harness edit reverted before commit).

## Question

A board status field answers "who may take this row next" (`todo`/`open` are
claimable, `burst/supervisor.py:38`). A READY note answers "the work is done
and pushed, awaiting land". These are different questions, so a row can be
READY-standing and `todo` at once without contradiction — if something
returned it to the claimable pool, or it was never claimed. Which gauge wins
when a reader must decide "is this row awaiting land, or is it free work?",
and what named mechanism best explains the git7 case?

## Evidence table

### Target case (brief-supplied; not re-measurable in this clone)

| # | Evidence | At-time | Row | Source |
|---|---|---|---|---|
| T1 | READY note posted by git7 | 2026-12-11T02:05:19Z | `t_26121100244990c59e` | fill24 brief allocation for git29 (2026-12-11) |
| T2 | Status read back as `todo` | 2026-12-11T02:19:48Z | `t_26121100244990c59e` | fill24 brief allocation for git29 (2026-12-11) |
| T3 | Window T1->T2 = 869 s (14m29s), recomputed 2026-12-11 | 2026-12-11T02:19:48Z | same | this study, arithmetic on T1/T2 |

The clone cannot confirm or refute a flip between T1 and T2: grep for
`t_26121100244990c59e` finds only this row's earlier life as the fill3 git7
replacement study (`studies/help-release-outcomes-1210.md:4,39,123-125`,
2026-12-11), and 0 hits for either timestamp. T1/T2 are therefore reported
as supplied, with at-times, never as re-measured.

### Sibling cases (landed studies, row ids + timestamps)

| # | Evidence | At-time | Row / seat | Source |
|---|---|---|---|---|
| S1 | git48 READY, lease expired meanwhile, still LANDED 912 s later | READY 2026-12-11T00:28:47Z, LANDED 2026-12-11T00:43:59Z | git48 `t_261211005244bafdd1` | `studies/ready-to-landed-wait-1210.md:12-14` (2026-12-11); interval recomputed 2026-12-11 |
| S2 | Standing READY snapshot names git7 as (todo+claimed) beside git47 (claimed): a `todo` row in a READY-standing cohort | 2026-12-11 00:09:52Z | git7, git47 | `studies/standing-ready-turnover-1210.md:100,334-335` (2026-12-11); caveat there: if git7's todo row was not yet READY at 00:09:52Z the bound shifts — not merged with T1/T2 here |
| S3 | Standing row flipped `claimed` -> `todo` at lease lapse; newest note unchanged | 2026-12-10 22:32:51Z | unnamed standing row | `studies/claim-lease-lifecycle-1210.md:148,198-201` (study 2026-12-11) |
| S4 | git15 rows pulsed `claimed` -> `todo` (repeated flips) | 2026-12-10 (no times in brief) | seat git15 | `studies/claim-lease-lifecycle-1210.md:149` |
| S5 | Site pulse standing row; git15 pulse flips 55m08s later (3308 s, recomputed there) | 2026-12-10T22:45:19Z; 2026-12-10T23:40:27Z | row `t_261210235716677163` | `studies/pulse-reoffer-dynamics-1210.md:77-79,92` (2026-12-11) |
| S6 | Stale-ready precedent: ready `573cf5a50198` posted, last decisive note not READY; strict 22 vs field-only 23 | posted 2026-12-10T15:45:29Z; count at 2026-12-10T23:38Z | git1 `t_261210101115301aae` | `studies/ready-field-staleness-1210.md:89-90` (2026-12-11, brief-supplied there too) |
| S7 | FIX after READY supersedes it (kit K05); row recorded excluded at scan | 2026-12-10 23:51:45Z | git24 | `studies/ready-proof-strict-rule-1210.md:97-99` (2026-12-10) |
| S8 | Blocked->todo status migration moves status counts only; decisive-note gauge unchanged | migration 2026-12-11 00:00-00:06Z; recount 00:09:52Z | fleet-wide (open 51->57) | `studies/blocked-to-todo-migration-1210.md:48-53,59-73` (2026-12-11) |

S1 is the load-bearing sibling: a lease expiring during a READY wait did
not cancel the landing — the lander reads notes, not lease state. S3/S4
supply the flip mechanism (expiry/pulse returns availability; notes stand).
S2 shows the READY-standing-plus-`todo` shape already existed in the
2026-12-11 00:09:52Z snapshot, ~2 h before T1/T2.

### In-clone mechanism (read 2026-12-11)

| # | Code | What it proves |
|---|---|---|
| M1 | `burst/supervisor.py:123-138` `waiting(row, name)`: own READY sets state False, a later FIX sets it True; READY is recognised only when `who in (name, '', None)` | The posting seat will not rework its READY row whatever its status; a *different* seat's `waiting()` ignores git7's READY and may treat the `todo` row as work. Occupancy is per-seat, not board-wide. |
| M2 | `burst/supervisor.py:612-621` claim path + CLAIM-403 note (:617-621, run 2026-12-10): hub refused git seats' claims; 222 rows finished were all worked unclaimed | A burst-worked row can legitimately sit at `todo`/`open` while worked and after READY. `todo` after READY needs no flip at all on this path. |
| M3 | `burst/supervisor.py:38` `CLAIM_STATUS = ('todo', 'open')`; claim payload `{'agent', 'by'}` with no TTL/renew field (:92-93) | Status is the claim door, not a progress gauge; no renewal signal exists in-tree to distinguish "flipped back" from "never claimed". |
| M4 | `superleader/status.py:449-468` `ready_waiting`: newest note overall is `READY ` and age > threshold; status counts built separately at :443-447 | Readers already split the gauges: status counts vs note-derived waiting. A `todo` row with READY newest is waiting, and counted so, by this reader. |
| M5 | `superleader/ready_note.py:133-171` `latest_ready` returns newest READY ignoring later notes; `superleader/land_gate.py:110-159` decides land (SEEN before newest READY, no FIX after, sha matches) | Any-READY (F) and strict-landable notions exist independent of status; neither reads `status` (measured in `ready-field-staleness-1210.md:116-124`, 2026-12-11). |

## Mechanism hypotheses, ranked by sibling support

None is proven for `t_26121100244990c59e` — the clone holds no flip log
(S3's source brief names no row either, `claim-lease-lifecycle-1210.md:148`).
Ranked by directness of support only:

1. **Never claimed / claim refused (M2).** Burst seats work rows unclaimed
   since CLAIM-403 (2026-12-10, 222 rows). Status `todo` at T2 is then the
   row's untouched claim state, not a post-READY event. Needs no unobserved
   actor between T1 and T2.
2. **Lease lapse returned it to `todo` (S3, S1).** A standing row flipped
   `claimed` -> `todo` at lease lapse on 2026-12-10 22:32:51Z, and git48's
   lease expired during its READY wait yet it landed (S1). If git7's seat
   held a hub claim, expiry inside the 869 s window (T3) produces exactly
   T1+T2. Hub lease TTL is not in this repo, so the 869 s fit is unproven.
3. **Pulse flip (S4, S5).** git15 rows pulsed `claimed` -> `todo`
   2026-12-10, and a site pulse stood from 2026-12-10T22:45:19Z. Pulse
   precedent flips a live holder's rows; but the pulse source records no
   flip actor/field for READY rows, so this ranks below lease lapse.
4. **Status recomputed from the note post (no in-tree evidence).** Posting
   READY in `burst/supervisor.py:538` writes no status in-tree; a hub-side
   recompute cannot be confirmed or denied from this clone. Recorded as
   unknown, not as a cause.

## Dated sources

Age classes per brief: tools within 60 days of the 2026-12-11 study date;
methods within 2 years; proven facts any age with date named. Dates are
`git log -1 --format=%cs` read 2026-12-11, except study-internal dates
noted as such.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Ready-note parser/writer (`latest_ready`, kinds) | 2026-12-08 | `superleader/ready_note.py` commit `8d95d45` | Tool, within 60d | M5: any-READY notion ignores later notes |
| 2 | Fleet waiting + status readers (newest-note notion) | 2026-12-08 | `superleader/fleet_waiting.py` `541e053`; `superleader/status.py` `1d90de8` | Tool, within 60d | M4: status counts and note waiting are separate gauges |
| 3 | Land gate (strict landability) | 2026-12-09 | `superleader/land_gate.py` commit `2bc5454` | Tool, within 60d | M5: landability from notes, not status |
| 4 | Burst supervisor (waiting, claim-403 unclaimed path, READY post) | 2026-12-10 | `burst/supervisor.py` commit `491f63a` | Tool, within 60d | M1-M3: per-seat suppression, worked-unclaimed rows |
| 5 | Claim-lease lifecycle study | 2026-12-10 | `studies/claim-lease-lifecycle-1210.md` commit `7943a8e`, study date 2026-12-11 | Study, within 60d | S3, S4: lease/pulse `claimed`->`todo` flips at 2026-12-10 22:32:51Z |
| 6 | Pulse re-offer dynamics study | 2026-12-10 | `studies/pulse-reoffer-dynamics-1210.md` commit `3f7a393`, study date 2026-12-11 | Study, within 60d | S5: site pulse 2026-12-10T22:45:19Z, git15 flips 2026-12-10T23:40:27Z |
| 7 | Ready-field staleness study (F/D/S triple, 8-pattern measurement) | 2026-12-10 | `studies/ready-field-staleness-1210.md` commit `d444aa7`, study date 2026-12-11 | Study, within 60d | S6: strict 22 vs field 23 at 2026-12-10T23:38Z |
| 8 | Standing-READY turnover study | 2026-12-10 | `studies/standing-ready-turnover-1210.md` commit `0c54f60`, study date 2026-12-11 | Study, within 60d | S2: git7 (todo+claimed) at 2026-12-11 00:09:52Z |
| 9 | READY-to-LANDED wait study | 2026-12-10 | `studies/ready-to-landed-wait-1210.md` commit `3d60ae1`, study date 2026-12-11 | Study, within 60d | S1: git48 lease expired meanwhile, LANDED 2026-12-11T00:43:59Z |
| 10 | Blocked-to-todo migration study | 2026-12-10 | `studies/blocked-to-todo-migration-1210.md` commit `e8a6d5a`, study date 2026-12-11 | Study, within 60d | S8: status flips move status counts, not note truth |

Counted dated sources: 10 tool/study sources, 2026-12-08..2026-12-11, all
within 60 days. Proven-math item (any age, named): a `claimed`->`todo` flip
is availability restored, never evidence the holder finished
(`studies/claim-lease-lifecycle-1210.md:198-201`, carried from its sources).

## Ranked reader rules: ready-field vs status (ranked conclusion)

1. **Do this first — never quote status for readiness; publish the triple
   and name divergences.** Every ready count is recomputed from notes at
   read time: F = any-READY, D = last-decisive READY (READY/FIX/LANDED),
   S = strict awaiting (D ∧ land-gate land). Print status counts beside
   them, stamp the scan time, and whenever F, D, S or status disagree for a
   row, name the row with its last decisive note + timestamp. Under this
   rule `t_26121100244990c59e` at 2026-12-11T02:19:48Z reads: status=`todo`
   (claim door open), D=READY (T1, 2026-12-11T02:05:19Z), S pending gate
   check — a divergence to name, not an anomaly to resolve by picking one
   gauge. (Extends `ready-field-staleness-1210.md:204-220` rank 1, 2026-12-11.)
2. **Last decisive note beats status for a named row.** If D=READY and the
   land gate lands it, the row is awaiting-land however `todo` it looks;
   do not reassign or rework it. S1 (git48, lease expired, landed
   2026-12-11T00:43:59Z) is the proof shape. A later FIX (S7, git24
   2026-12-10 23:51:45Z) or LANDED note does override — notes outrank
   status in both directions.
3. **A claimer must read notes before claiming any `todo` row.** M1 makes
   suppression per-seat only: another seat's `waiting()` treats git7's
   READY row as claimable work because `todo` is in `CLAIM_STATUS` (M3).
   Before claiming, check last-decisive by *any* seat; a D=READY row is
   lander-owned even when `todo`.
4. **Before re-filing or re-pulsing a `todo` READY row, check the next
   landing wave.** Waves land in batches (S2 snapshot 2026-12-11 00:09:52Z
   sits minutes before a landing window); a row untouched at scan time may
   simply be queued. Re-check after the wave before acting on the snapshot.
5. **Status-only and field-only counts: rejected.** Field-only overcounts
   by the stale rows (S6: 23 vs 22 at 2026-12-10T23:38Z); status-only
   undercounts every worked-unclaimed row (M2). Neither is ever quoted as
   "ready".

Conflict reconciled: `ready-proof-strict-rule-1210.md:161-165` (2026-12-10)
lets a stored field veto a notes-READY row, while
`ready-field-staleness-1210.md:222-229` (2026-12-11) treats the field as
history and publishes the delta. Rule 1 above follows the later study:
status/field never veto notes; they are printed as separate gauges so the
divergence (like T1/T2) stays visible and measurable. Both predecessors
agree field-only must never be quoted alone, and on that this study relies.

## Limits (what this study does not claim)

- No flip actor, lease TTL, or hub status-recompute rule for
  `t_26121100244990c59e` is in this clone (grep 0 hits, 2026-12-11);
  hypotheses 1-4 above are ranked by sibling support, not proven for T1/T2.
- S2's git7 todo row at 2026-12-11 00:09:52Z is not identified with the
  T1/T2 row; the source study flags the same ambiguity (`:334-335`).
- Counts quoted (22 vs 23, 222 unclaimed, snapshots) are brief/study
  carriers dated as shown, not re-measured from a live board here.

## FILES (standalone, for the lander parser)

studies/ready-but-todo-anomaly-1210.md
