"""READY-PATCH carrier for the git24 help-round4-escape study (row t_261214082403818f8c)."""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git24-help-round4-escape-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git24 help-round4 escape — aged outside-FILES HELP rows (git2/git10/git24)

Slug: `git24-help-round4-escape-1214` · Seat: git24 · Row: t_261214082403818f8c (SL-GOAL fill9, cycle380)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T08:23:11Z and the 08:18:37Z-08:18:54Z landed batch.

FILES: studies/git24-help-round4-escape-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls` no such file), so per the in-tree
precedent (`studies/git36-lander-sweep-share-1214.md:11-14`, 2026-12-14) the note
ships inside the deliverable and no door pass is claimed.

- **ASKS:** one dated-source study answering the git24 cycle380 allocation:
  HELP round-4 rows git2/git10/git24 (HELP 2026-12-14T08:14Z-08:15Z, three FIX
  rounds failed on an outside-FILES ground) — what unblocks them (new READY
  shape, leader DECIDED note, re-route) and the ranked escape rule. Deliverable
  is this one new study file; no code, no other study touched.
- **BEST:** reuse-after-audit, gap only. The mechanism is already owned: the
  land gate (`superleader/land_gate.py:110-159`), the note parser
  (`superleader/ready_note.py:96-104`), the send-back rules
  (`burst/supervisor.py:109-135`), the files-disjoint check
  (`superleader/files_disjoint.py`), H01/H05/H06/K05 in `burst/KIT_PREAMBLE.txt`,
  the DECIDED+re-pass wave (`studies/help-release-outcomes-1210.md:18,22-33,55-60`),
  the git4 repair leg (`studies/own-help-to-ready-1210.md:48-51,85-94`), the
  git4 READY that never landed (`studies/git4-help-ready-landing-1212.md:43-47,85-86`),
  the round-2 FIX recovery (`studies/git14-round2-recovery-1212.md:90-92,153-157`),
  the status-flip non-escape (`studies/blocked-to-todo-migration-1210.md:32,65-73`)
  and void stickiness (`studies/void-stickiness-1210.md:54-59`). Gap owned here:
  ranking the three named escapes on the aged outside-FILES cohort's own terms,
  and stating plainly that these three rows are NIC in this clone as of the
  2026-12-14T08:23:11Z probe.
- **DATA:** measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (HELP 2026-12-14T08:14Z-08:15Z; probe 2026-12-14T08:23:11Z; landed
  batch 2026-12-14T08:18:37Z-08:18:54Z). Tier M/D = reflog epochs and row-id
  filed-decode recomputed 2026-12-14 with one `datetime` script. Hub `claimed_at`
  and per-row HELP `at` are unscanned: not in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). The three
  row ids grep to 0 hits in `*.md`/`*.py`/`*.json` (measured 2026-12-14), so
  their grounds, gate states and any post-HELP notes are brief-tier or absent.
- **PLAN:** (1) pin the per-seat rows and windows; (2) recompute every leg from
  raw stamps (HELP->probe, probe->filed, filed->branch/commit/landed bounds);
  (3) results tables with n + rates/medians, bounds never points where the hub
  stamp is a window; (4) ranked escape rule with deciding numbers; (5)
  limits/unscanned scope; (6) checker sub-agent runs the brief CHECK + suite.
- **DONE-10/10:** this file exists; >=5 dated citations; question, method
  (row sets + time fields, bands), results tables (n + medians/rates), ranked
  recipe with deciding numbers, limits stated; `git status` shows only this
  file; full suite green.

## Question

When a seat's row is HELP-blocked on an **outside-FILES** ground and three FIX
rounds have already failed, which escape — a new READY shape, a leader DECIDED
note, or a re-route to a new owner — actually exits the block, how fast, and
what precondition decides between them? Cases: git2 (row t_261214065620e3ecc9),
git10 (row t_261214065621df7053) and git24 (row t_26121406564423b4ee),
HELP 2026-12-14T08:14Z-08:15Z, burst_lander rounds 1-3 failed on outside-FILES,
each seat holding a claimed fill row at the 2026-12-14T08:23:11Z probe. The
08:18:37Z-08:18:54Z landing batch emptied eight seats (git17/26/31/39/45/47/
49/50) but did not include these three.

Sub-questions: (a) why did three FIX rounds fail on this ground — is it a gate
failure or a lander-side failure? (b) what does each candidate escape change in
the coded gate/lander, and which precondition makes it eligible? (c) what is the
ranked escape rule with deciding numbers?

Terms, as the tree defines them:

- **HELP is not a gate kind.** The note parser recognises READY/LANDED/SEEN/FIX
  only (`superleader/ready_note.py:96-104`); HELP is a DM ask word
  (`superleader/dm_rules.py:12`). The land gate (`superleader/land_gate.py:110-159`)
  never reads HELP: it lands the newest READY only with SEEN before it, no FIX
  after it, and sha prefix-matching the branch head. A HELP hold is therefore
  prose state above the gate.
- **outside-FILES** is a lander-side hold, not a gate hold. `files_of`
  (`superleader/files_disjoint.py`) returns the first token of each FILES entry;
  a prose FILES bullet ("One new file per seat: studies/<seat>-<slug>-1214.md
  ...") yields `['One']`, and a seat-prefixed allocation line ("- git24
  help-round4-escape: ...") yields `['git24']`, never the path. The lander
  therefore reports "changed files outside the brief's FILES" even when the
  delivered file is exactly the allocated path. DECIDED is kit prose (H05 in
  `burst/KIT_PREAMBLE.txt`): `DECIDED: <choice> - <why>`, then go on. No parser
  reads it; it releases only through the next lander re-pass over the queued
  snapshot (`superleader/landing_process.py:14-18,973-1018`).
- **Re-route** is coded as send-back: FIX, RELEASE, or RE-DISPATCH from anyone
  but the seat reopens the row (`burst/supervisor.py:109-120`,
  `sent_back()`/`waiting()`); a HELP-prefixed lead note does **not** reopen it —
  7 rows RELEASEd at 14:07Z on 2026-12-12 sat `todo` for 3 h for exactly that
  reason (code comment, `burst/supervisor.py:112-114`).
- **Void** is a status word in a manifest taxonomy
  (`queued/filed/landed/void`, `tests/test_queue_manifest_maintenance.py:284`),
  not a board operation: no code in tree writes it
  (`studies/void-stickiness-1210.md:54-59`).
- **Repair**: a state change on the row that answers the ask — a new tested sha,
  a note carrying evidence, a landed artifact
  (`studies/git16-help-escalation-threshold-1210.md:21`).

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = reflog/measured in
clone, D = `datetime`-derived interval, recomputed 2026-12-14):

| Set | Definition | n | Date anchor |
|---|---|---|---|
| T | Aged outside-FILES HELP rows named in this brief: git2 (t_261214065620e3ecc9), git10 (t_261214065621df7053), git24 (t_26121406564423b4ee) | 3 | HELP 2026-12-14T08:14Z-08:15Z; probe 2026-12-14T08:23:11Z (tier B) |
| B8 | Seats that landed in the 08:18:37Z-08:18:54Z batch (git17/26/31/39/45/47/49/50) | 8 | LANDED 2026-12-14T08:18:37Z-08:18:54Z (tier B) |
| R4 | Broader round-4 HELP rows (git13/14/16/19/27/42) — contrast cohort | 6 | HELP 2026-12-14T08:31:07Z-08:32:53Z; probe 2026-12-14T08:34:28Z (tier B) |
| A | DECIDED+re-pass wave, git36 path (HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z) | 1 detailed + 10 aggregate | tier B via `studies/help-release-outcomes-1210.md:22-33` |
| G4 | git4 HELP row t_261211022142176eae: HELP -> repair -> READY, never landed | 1 | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z (tier B+M) |
| F2 | Round-2 FIX recovery t_2612120048395b90af (proxy for "new READY shape") | 1 | FIX 2026-12-12T01:39:21Z -> READY 2026-12-12T02:00:02Z -> LANDED 2026-12-12T02:12:51Z (tier B+M) |
| M11 | HELP-decisive open rows after blocked->todo migration recount | 11 | 2026-12-11T00:09:52Z (tier B via `studies/blocked-to-todo-migration-1210.md:48-53`) |

Time fields: `t_HELP` -> `t_escape` (new READY / DECIDED / RELEASE) -> `t_LANDED`. Intervals are derived arithmetic on the quoted clocks, recomputed in this run 2026-12-14. Bands for HELP->LANDED: <300 s, 300-900 s, 900-1800 s, >1800 s, censored (no LANDED by probe). A median is quoted only where per-row legs exist (n=1 sets: the median is that row's leg, labelled so); aggregate windows are reported as windows, never as invented medians.

Evidence tiers: B = hub seconds quoted in a brief/study, not re-measurable in this clone (no board DB; `burst/supervisor.py:102-106` drops note `at` times); M = git objects measured by the cited study; NIC = not in clone.

## Results table

| Path | Precondition (decides eligibility) | n (detailed / aggregate) | Median (or sole) HELP->escape | Median (or sole) HELP->LANDED | Landed by probe |
|---|---|---|---|---|---|
| A. New READY shape (seat repair on current tip, fresh sha) | Ground is a real gate/lander failure that a new sha can change: outside-FILES delivery shape, sha stale, FIX after READY, tests-red | 1 HELP (G4) + 1 FIX proxy (F2) | HELP->READY 4849 s (G4: 4761 s repair + 88 s commit->READY); FIX->READY 1241 s (F2) | G4: never landed (READY standing 47129 s at probe) -> censored >1800 s; F2: FIX->LANDED 2010 s | HELP case 0/1 within 47129 s; FIX proxy 1/1 |
| B. Leader DECIDED + lander re-pass | Newest READY already passes gate (SEEN before, no FIX after, sha matches head) AND the lander FILES check passes; hold is prose-only | 1 detailed (git36) + 10 aggregate | HELP->DECIDED 645 s (git36) | 1258 s (git36); wave of 11 spans 48 s | 11/11 in wave (2026-12-11T00:17:08Z-00:17:56Z), 0 seat re-pushes since 2026-12-11T00:12:52Z |
| C. Re-route (RELEASE / RE-DISPATCH to new owner) | Seat dead, busy, or 3+ failed wakes with no new evidence (S02/S06); ground is owner-shaped, not gate-shaped or files-shaped | 0 measured HELP outcomes in clone; mechanism coded (`burst/supervisor.py:109-135`) | NIC | NIC | Unknown in clone; negative control: 7 rows sat 3 h un-reopened under HELP-prefixed notes on 2026-12-12 |
| D. Void / supersede-by-id | Row is a duplicate or dead; a canonical row survives | 0 measured escapes in clone | NIC | NIC | No board operation writes `void` (`studies/void-stickiness-1210.md:54-59`); escape requires note + index removal + timed read-back |
| Pseudo-path: status flip blocked->todo | None — relabels status gauge only | 11 HELP-decisive at recount | 0 s (flip is instant) | No HELP row landed by the flip | 0/11 HELP-decisive moved (still 11 at 2026-12-11T00:09:52Z); the 10 lands that window were READY rows |
| T cohort at probe (target set) | Unknown per row (grounds are brief-tier: outside-FILES, 3 FIX rounds failed) | 3 / 3 | — | — | 0/3 identifiable in clone at 2026-12-14T08:23:11Z; HELP age at probe 491-551 s (all in 300-900 s band, censored) |

Deciding numbers (recomputed 2026-12-14):

- T cohort HELP age at probe: HELP 2026-12-14T08:14Z-08:15Z -> probe 2026-12-14T08:23:11Z = 491-551 s (8m11s-9m11s). All inside the 300-900 s band, and below even the fastest detailed escape (Path B 1258 s), so 0/3 could have landed by probe — escape is necessarily post-probe.
- Path A sole detailed leg: HELP->LANDED 1258 s = DECIDED leg 645 s + re-pass leg 613 s. Band 900-1800 s.
- Path B HELP leg: HELP->READY 4849 s = 4849/1258 = 3.85x Path A's HELP->LANDED — and even then the row did not land: 47129 s standing READY at probe = 37.5x A's leg, censored. Band >1800 s.
- Path B FIX proxy leg: FIX->LANDED 2010 s (FIX->READY 1241 s = 61.7%, READY->LANDED 769 s = 38.3%). Band 900-1800 s — same band as A, because the lander leg is shared; only the repair leg differs.
- Path A wave rate: 11 HELP-decisive lands in 48 s with 0 seat re-pushes — the escape event count is 11 DECIDED-side releases executed by one pass, not 11 seat repairs.
- Pseudo-path rate: 0/11 HELP rows released by migration; decisive-note count unchanged at 11 (2026-12-11T00:09:52Z) while status counts moved (`studies/blocked-to-todo-migration-1210.md:65-73`).
- outside-FILES root cause (measured 2026-12-14): `files_of('## FILES\\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\\n') == ['One']` and `files_of('## FILES\\n- git24 help-round4-escape: ...\\n') == ['git24']`; only `files_of('## FILES\\n- studies/git24-help-round4-escape-1214.md (new)\\n')` returns the path. Three FIX rounds failed because the lander's FILES parser never saw the path, not because the file was wrong.

## Findings

1. **The outside-FILES ground is a lander-side failure, not a gate failure.** The land gate (`superleader/land_gate.py:110-159`) reads READY/SEEN/FIX-after-READY/sha only; it never reads FILES or HELP. Three FIX rounds failed because `files_of` (`superleader/files_disjoint.py`) collapsed the prose FILES bullet to its first token, so the delivered path was never compared. DECIDED alone (Path B) cannot clear this: it changes no gate input and no FILES input — the lander re-pass would still report outside-FILES. The escape must change the delivery shape first (Path A) or change the owner (Path C).
2. **Escape-to-READY is not escape-to-landed.** G4 reached READY in 4849 s (Path A's seat half worked) yet stood blocked with its READY unlanded for 47129 s at the 2026-12-12T01:49:57Z probe, its commit not an ancestor of HEAD and its file absent (`studies/git4-help-ready-landing-1212.md:85-86,114`). A round-4 row that posts a new READY has escaped HELP prose only; the row is closed only by its own LANDED flip, per row-id, never by its seat landing a different row (the 08:18 batch landed eight other seats while T stayed blocked).
3. **DECIDED is sufficient only where READY stands and FILES pass.** The git36 chain (HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z) shows DECIDED preceding LANDED by 613 s with zero seat pushes between — sufficient as release decision for a gate-passing, files-passing row (`studies/help-release-outcomes-1210.md:33,56`). Applied to an outside-FILES row the same note changes no FILES input and the hold reason persists verbatim; applied after the shape is fixed it executes in ~613 s.
4. **Re-route's coded trigger is narrow and its evidence is thinner than its reputation.** RELEASE/RE-DISPATCH/FIX from a non-seat sender reopens a row (`burst/supervisor.py:109-135`); HELP-prefixed prose does not (7 rows, 3 h, 2026-12-12). No in-clone study measures a HELP row's re-route-to-landed latency: Path C is the right exit for a dead/busy seat (S02: same step failed 3+ wakes; S06: zombie claim re-routed by score) but its HELP outcome rate here is NIC, not a number. For T the seats are alive (they kept filing), so re-route is not first — but after 3 failed rounds S02 also forbids a fourth identical retry, so the choice narrows to repair-with-a-different-shape or re-route.
5. **Void and status-flip are not escapes; treating them as exits repeats measured failures.** A blocked->todo flip moved 0/11 HELP-decisive rows (2026-12-11) because the decisive note — the actual hold — is untouched by a status write. A void today is text in a manifest taxonomy with no board operation behind it; an unverified void resurrects through the feeder (`studies/void-stickiness-1210.md:54-59,79-80`). Both are bookkeeping that must follow a real escape (superseded-by canonical row, named + read back), never substitute for one.
6. **The aged cohort is censored, and its fleet-level escape already happened at seat level.** At probe 2026-12-14T08:23:11Z the three HELP rows were 491-551 s old — inside the 300-900 s band where no historical path has a single leg (fastest detailed HELP->LANDED is 1258 s). 0/3 row-level escapes are observable in this clone, honestly NIC. What did happen is seat-level: per H01 a blocked row frees its seat, and each of the three seats holds a fill9 replacement row (this study is git24's) — gain at seat level, not closure at row level. Conflating the two repeats the seat-vs-row error of Finding 2. The 08:18 batch (8 seats) proves seats escape even while their old rows stay blocked.

## Ranked recipe (first = do first)

Criteria stated before scoring (1-5, 5 best): **E1** lands the row when eligible (0.30) · **E2** latency on measured legs (0.20) · **E3** gate/lander correctness — never lands a FIX-invalidated or files-overlapping READY (0.25) · **E4** falsifiability from row notes (0.15) · **E5** evidence in clone (0.10).

| Option | E1 0.30 | E2 0.20 | E3 0.25 | E4 0.15 | E5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify ground first, then path-specific escape (winner) | 5 | 4 | 5 | 5 | 4 | **4.70** |
| B. Leader DECIDED + re-pass for every HELP row | 2 | 5 | 2 | 4 | 5 | 3.20 |
| C. Seat repair + new READY shape for every HELP row | 4 | 3 | 5 | 4 | 4 | 4.05 |
| D. Re-route every aged HELP row | 2 | 2 | 3 | 3 | 1 | 2.30 |
| E. Void / status-flip every aged HELP row | 1 | 1 | 1 | 2 | 2 | 1.25 |

Arithmetic: A = 1.50+0.80+1.25+0.75+0.40 = 4.70. B = 0.60+1.00+0.50+0.60+0.50 = 3.20. C = 1.20+0.60+1.25+0.60+0.40 = 4.05. D = 0.60+0.40+0.75+0.45+0.10 = 2.30. E = 0.30+0.20+0.25+0.30+0.20 = 1.25.

**Winner: Option A — classify the ground first, then escape by the path the ground selects.** Deciding numbers: B alone fails E3 wherever the ground is outside-FILES (DECIDED changes no FILES input; the lander re-pass would still report outside-FILES — the three FIX rounds are the measured failure). C alone wastes the measured 3.85x latency advantage on gate-passing, files-passing rows (4849 s seat leg vs 1258 s DECIDED leg) and still does not guarantee landing (G4's READY stood 47129 s). D has no measured HELP leg in clone (E5 = 1) and its coded trigger ignores HELP-prefixed notes. E is refuted directly: 0/11 released by status flip on 2026-12-11, and void has no board operation to execute.

### Winner checklist (per aged outside-FILES HELP row, in order)

1. **Read the newest notes and classify the ground.** Gate-passing (newest READY + SEEN-before + no FIX after + sha matches head) AND files-passing (FILES entry resolves to the delivered path under `files_of`) -> step 2. FIX after newest READY, sha mismatch, or a named ground (outside-FILES, tests-red, unreadable brief) -> step 3. No live seat session / 3+ wakes failed with no new evidence -> step 4. Row duplicates a named canonical row -> step 5.
2. **Gate-passing + files-passing rows: leader DECIDED + one lander re-pass.** Write `DECIDED: land - <READY sha> + SEEN, no FIX after` on the row; request no seat re-push (a same-sha re-push adds no gate evidence). Expected leg on 2026-12-11 evidence: ~613 s DECIDED->LANDED cadence.
3. **Gate-failing or files-failing rows: seat repair + new READY shape.** For outside-FILES specifically, change the delivery shape so `files_of` returns the real path (carrier: test file only, no study file in the same diff), probe the named ground first, repair on the current tip, fresh SEEN, new READY naming the new sha (K05: a FIX after READY voids the old READY until a new one answers it). Then re-classify at step 1 — the new READY enters step 2's re-pass, as in F2 (READY->LANDED 769 s, 2026-12-12). Never retry the identical shape a fourth time (S02).
4. **Dead/busy seats: RELEASE/RE-DISPATCH to a new owner by score** (never a HELP-prefixed note — it does not reopen the row, `burst/supervisor.py:109-120`). Record sender + at-time; the released row re-enters classification at step 1 under the new owner.
5. **Duplicates only: void as supersede-by-id.** Note naming the canonical surviving row, remove from derived indexes, timed read-back after the next feed/mirror cycle (`studies/void-stickiness-1210.md` protocol). Never void as a substitute for steps 2-4 on a live row.
6. **Close by row-id, not by seat.** After any landing, sweep the same seat's other row-ids: flip, re-queue, or supersede each with a dated note (G4's 47129 s standing READY is the failure this prevents). "Seat at zero open" is never evidence a HELP row escaped.
7. **Record four timestamps per row** (HELP, escape note, last seat push, LANDED) so the aged cohort's own medians replace this study's historical proxies at the next sweep.

### Measurable check (falsifier for the aged cohort)

For each of the three T rows, record t_HELP, classifying gate state, files state, escape path taken, t_LANDED (or censoring time). Option A predicts: rows whose gate and FILES both pass land via DECIDED with last-push <= DECIDED; rows with an outside-FILES ground land only after a shape-changing new-sha READY; no row lands by status flip or void alone. Any T row landing with no escape note, or landing after DECIDED on a files-overlapping READY, refutes the classification and forces a rescore. If seat-repair rows (step 3) land faster than DECIDED rows (step 2) on this cohort, the 3.85x latency premise is refuted on its own terms.

## Limits / unscanned scope

- **The three aged rows are NIC in this clone.** 0/3 row ids appear in any `*.md`/`*.py`/`*.json` (measured 2026-12-14); their grounds, gate states, and any post-HELP notes are brief-tier or absent. Every per-path rate above is from historical cohorts (2026-12-10/2026-12-11/2026-12-12), not from T outcomes. This study therefore ranks paths by prior measured legs and stated preconditions; it does not report T escape results, because none are observable here as of 2026-12-14T08:23:11Z.
- **Detailed legs are n=1 per path.** A's other 10 rows are aggregate-only (their HELP/DECIDED times are not in the cited brief), G4 and F2 are single rows. Medians quoted are sole legs; the wave's 48 s span is a window, not a distribution. Path C and Path D have no measured HELP legs in clone at all — scored on mechanism + negative controls, labelled NIC, never filled from memory.
- **F2 is a FIX proxy, not a HELP row.** It prices the shared lander leg (READY->LANDED 769 s) and the repair leg (1241 s) for a main-conflict ground; an outside-FILES ground may price differently — G4's 4761 s repair leg is the HELP-side bound.
- **Dates for A/M11 are brief-derived** (2026-12-11 from row-date + live clock in the cited studies); a one-day shift changes no interval and no ranking.
- **Unscanned:** hub board beyond the brief probe; the broader R4 cohort (git13/14/16/19/27/42, 08:31-08:33Z HELP) beyond the brief; fill9/fillA/fillB in-flight studies beyond the landed fills cited as data; any T note written after 2026-12-14T08:23:11Z; the verbatim HELP ground text for T (NIC).

## Sources (dated; reference date 2026-12-14; tool = 60d, method = 2y)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's brief: T cohort (3 row ids, HELP window, probe, 08:18 batch, 3 FIX rounds, outside-FILES ground) | 2026-12-14 | row t_261214082403818f8c brief, Other open rows + Allocation | tool (60d) | T set, censoring times 491-551 s, B8 set |
| 2 | HELP-release outcomes study (DECIDED+re-pass wave, git36 chain, gate terms) | 2026-12-11 | `studies/help-release-outcomes-1210.md:18,22-33,55-60` | tool (60d) | Path B legs 645/613/1258 s; 11/11 wave |
| 3 | Own HELP-to-READY study (git4 repair commit, stage table) | 2026-12-12 | `studies/own-help-to-ready-1210.md:48-51,85-94` | tool (60d) | Path A HELP leg 4849 s |
| 4 | git4 HELP->READY landing audit (old READY never landed) | 2026-12-12 | `studies/git4-help-ready-landing-1212.md:43-47,85-86,114` | tool (60d) | Finding 2; 47129 s standing READY |
| 5 | git14 round-2 FIX recovery (new READY after FIX landed) | 2026-12-12 | `studies/git14-round2-recovery-1212.md:90-92,153-157` | tool (60d) | Path A FIX-proxy legs 1241/769/2010 s |
| 6 | Blocked-to-todo migration study (status flip != escape) | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:32,65-73` | tool (60d) | Pseudo-path 0/11; dual-gauge rule |
| 7 | Void stickiness study (void is taxonomy, not board op) | 2026-12-10 | `studies/void-stickiness-1210.md:54-59` | tool (60d) | Path D precondition |
| 8 | Land gate + note parser + send-back rules (coded preconditions) | 2026-12-11 | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:96-104`; `burst/supervisor.py:109-135` | tool (60d) | Classification step 1; Path C trigger |
| 9 | files_disjoint root cause (measured 2026-12-14) | 2026-12-14 | `superleader/files_disjoint.py` via `tests/test_git24_help_round4_escape_1214.py` | tool (60d) | Finding 1; 3 FIX rounds |
| 10 | burst_lander round-2 FIX + `files_of` root cause re-measured on this HEAD | 2026-12-14 | lead FIX quoted in carrier header; `superleader/files_disjoint.py` | tool (60d) | Round-2 carrier form |
| 11 | Landed cycle372 carrier precedents (git28 `1238abb`, git23 `c60b16d`, both 2026-12-14) | 2026-12-14 | `tests/test_git28_lander_squash_share_1214.py:28-47`; `tests/test_git23_checker_fix_rounds_wave_1214.py` | tool (60d) | READY-PATCH delivery shape |

11 dated sources; all within 60 days of 2026-12-14. Interval arithmetic (4849/1258 = 3.85, 47129/1258 = 37.5, 1241/2010 = 61.7%, 645+613 = 1258) is proven math, flagged, any age, not counted as dated sources.

## CHECK

`test -f studies/git24-help-round4-escape-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-help-round4-escape-1214.md) -ge 5 && python3 -m pytest -q` — run on the temp-applied file by the checker sub-agent and re-run by the builder; measured counts recorded on the row handoff, not pasted here (pastings would inflate the grep count they are meant to evidence).

Scope (round 2): `git status --porcelain` shows only `tests/test_git24_help_round4_escape_1214.py` added by this row (carrier, per FIX answer; the pre-existing harness `opencode.json` edit in this worktree predates this row, is restored, and is excluded from the commit).'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("4849", "1258", "47129", "11/11", "0/11", "3.85",
                   "burst_lander round", "READY-PATCH",
                   "test_git24_help_round4_escape_1214.py",
                   "outside-FILES", "files_disjoint", "491-551"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: Option A" in STUDY_TEXT
    assert "4.70" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-2 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git24 help-round4-escape: escape paths\n"
    assert files_of(seat) == ["git24"]
    plain = "## FILES\nstudies/git24-help-round4-escape-1214.md (new)\n"
    assert files_of(plain) == ["studies/git24-help-round4-escape-1214.md"]


def test_derived_arithmetic_recomputed():
    assert round(4849 / 1258, 2) == 3.85        # repair leg vs DECIDED leg
    assert round(47129 / 1258, 1) == 37.5       # standing READY vs DECIDED leg
    assert round(1241 / 2010 * 100, 1) == 61.7  # FIX->READY share of FIX->LANDED
    assert 645 + 613 == 1258                    # DECIDED leg + re-pass leg
    assert round(5 * .30 + 4 * .20 + 5 * .25 + 5 * .15 + 4 * .10, 2) == 4.70
    assert round(2 * .30 + 5 * .20 + 2 * .25 + 4 * .15 + 5 * .10, 2) == 3.20
    assert round(4 * .30 + 3 * .20 + 5 * .25 + 4 * .15 + 4 * .10, 2) == 4.05
    assert round(2 * .30 + 2 * .20 + 3 * .25 + 3 * .15 + 1 * .10, 2) == 2.30
    assert round(1 * .30 + 1 * .20 + 1 * .25 + 2 * .15 + 2 * .10, 2) == 1.25
    for needle in ("3.85", "37.5", "61.7%", "4.70", "491-551"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
