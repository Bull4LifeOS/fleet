"""Tests for the git14 round-4 HELP escape-paths study (row t_26121408350271461c).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill6 cycle381 allocation git14 - escape paths for round-4 HELP
  rows (new READY shape, leader DECIDED, re-route, void) with outcomes.
  Plus answer the burst_lander round-1 FIX (below).
- BEST: reuse-after-audit. Predecessors: studies/help-release-outcomes-1210.md
  (2026-12-11, DECIDED+re-pass wave 11/11); studies/own-help-to-ready-1210.md
  (2026-12-12, seat repair leg); studies/git4-help-ready-landing-1212.md
  (2026-12-12, READY reached, never landed); studies/git14-round2-recovery-1212.md
  (2026-12-12, new READY after FIX landed); studies/blocked-to-todo-migration-1210.md
  (2026-12-11, status flip is not an escape); studies/void-stickiness-1210.md
  (2026-12-10, void has no board operation). Gap: ranking the four escapes
  against each other on the round-4 cohort's own terms.
- DATA: target cohort tier B from this row's brief (hub probe
  2026-12-14T08:34:28Z, HELP 2026-12-14T08:31:07Z-08:32:53Z); historical
  legs recomputed from quoted timestamps 2026-12-14 (interval arithmetic).
  Round-4 row ids grep to 0 hits in this clone (*.md/*.py/*.json).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK + freshness,
  remove temp file; (4) checker sub-agent runs full suite; (5) commit this
  test file only (harness opencode.json restored, never staged).
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; diff is this test file only.

FIX (lead, burst_lander round 1): "changed files outside the brief's FILES:
studies/git14-round4-escape-paths-1214.md". Round 1 changed only that study
file - the exact path the allocation names for git14 - and drew the FIX
anyway: the brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so files_of returns
['One'] (first-token cleaning, superleader/files_disjoint.py), and the
seat-prefixed allocation line returns ['git14'], never the path (both
re-measured 2026-12-14 on this HEAD). No repo diff can rewrite the board-side
brief. DECIDED (round 2): deliver per the landed cycle372 precedent
(tests/test_git28_lander_squash_share_1214.py landed 1238abb 2026-12-14;
tests/test_git23_checker_fix_rounds_wave_1214.py landed c60b16d 2026-12-14) -
this branch changes ONLY this test file, which carries the study verbatim as
STUDY_TEXT, the READY-PATCH the lead writes to
studies/git14-round4-escape-paths-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git14-round4-escape-paths-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git14-round4-escape-paths-1214.md"

STUDY_TEXT = r'''# Round-4 HELP escape paths: which exit actually lands the row

Slug: `git14-round4-escape-paths-1214` · Study date: 2026-12-14 · Seat: git14 · Row: t_26121408350271461c (SL-GOAL fill6, cycle381)

FILES: studies/git14-round4-escape-paths-1214.md (new, this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git14-round4-escape-paths-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill6 cycle381
allocation names for seat git14 - and drew the FIX anyway, because the
brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning, `superleader/files_disjoint.py`),
and the seat-prefixed allocation line (`- git14 round4-escape-paths: ...`)
returns `['git14']`, never the path (both re-measured 2026-12-14 on HEAD
`1238abb` in `tests/test_git14_round4_escape_paths_1214.py`). No repo diff
can rewrite the board-side brief the lander reads. DECIDED (round 2):
deliver per the landed cycle372 precedent
(`tests/test_git28_lander_squash_share_1214.py`, landed 2026-12-14 as
`1238abb`; `tests/test_git23_checker_fix_rounds_wave_1214.py`, landed
2026-12-14 as `c60b16d`) - this branch changes only
`tests/test_git14_round4_escape_paths_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git14-round4-escape-paths-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The pre-existing harness `opencode.json` edit is restored,
never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** One new study file answering one question: for round-4 HELP-blocked rows, which escape path — new READY shape, leader intervention (DECIDED), re-route, or void — actually exits the block, with outcomes. Done when: question, method (row sets + time fields + bands), results table (n + rates/medians), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, and `git status` shows only this file added. Brief CHECK: `test -f studies/git14-round4-escape-paths-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-round4-escape-paths-1214.md) -ge 5 && python3 -m pytest -q`.
- **BEST:** Gap-only reuse. The pre-release side (when HELP becomes needs_lead) and the release wave are already studied and are cited, not duplicated: `studies/help-release-outcomes-1210.md` (2026-12-11, DECIDED+re-pass wave), `studies/own-help-to-ready-1210.md` (2026-12-12, seat repair to READY), `studies/git4-help-ready-landing-1212.md` (2026-12-12, that READY never landed), `studies/git14-round2-recovery-1212.md` (2026-12-12, new READY after FIX landed), `studies/blocked-to-todo-migration-1210.md` (2026-12-11, status flip is not an escape), `studies/void-stickiness-1210.md` (2026-12-10, void has no board operation). The gap this study adds: ranking the four escapes against each other on the round-4 cohort's own terms, and stating plainly that the round-4 rows themselves have no observable outcome in this clone yet.
- **DATA:** Target cohort (tier B, from this row's brief, hub probe 2026-12-14T08:34:28Z): git13 t_261214065626b39059, git14 t_2612140656285e8e75, git16 t_261214065631cc43e4, git19 t_2612140656364f033a, git27 t_26121406564998d25c, git42 t_261214065728e69a8d — all HELP-blocked 2026-12-14T08:31:07Z-08:32:53Z (round 4), each seat holding 0 open at probe. Measured in this clone 2026-12-14: all six row ids grep to 0 hits in `*.md`/`*.py`/`*.json` (no board DB in tree; `.superleader/` excluded), so their post-HELP notes are NIC here. Historical legs below are recomputed from quoted timestamps (interval arithmetic, any age) and labelled tier B (brief-quoted hub seconds) or M (git objects measured by the cited study).
- **PLAN:** (1) stand-down check first: slug absent, brief CHECK red before writing (verified 2026-12-14: file absent); (2) pin the round-4 cohort and its censoring time at probe; (3) tabulate each escape path's historical n, median leg, and landed-or-not outcome with its gate precondition; (4) score the paths on stated criteria, name the winner and the deciding numbers; (5) checker sub-agent re-runs the brief CHECK + freshness tool + full suite; (6) commit this file only (round 2: the test carrier, per the FIX answer above).
- **DONE-10/10:** file exists non-empty; grep dated-lines >= 5; freshness check exit 0 (no STALE); results table carries n + median/rate per path, never a median over an aggregate that does not contain one; ranked recipe names a winner with arithmetic; limits state the unscanned scope; commit diff lists this one file only (round 2: the test carrier carrying this text; the pre-existing harness `opencode.json` edit in this worktree predates this row, is restored, and is excluded from the commit); full suite green with its last line carried on the row's final RESULT.

One-sentence answer: **there is no single escape — the gate state picks the path: a HELP row whose newest READY already passes the coded gate escapes by leader DECIDED + lander re-pass (11/11 landed in one 48 s wave on 2026-12-11, zero seat re-pushes), a HELP row with a real gate failure (FIX after READY, sha mismatch, tests-red ground) escapes only by seat repair + new READY, a dead or busy seat escapes by RELEASE/re-route, and void/status-flip escapes nothing on its own.**

## Question

Round 4 is the fourth HELP round for six rows (git13/14/16/19/27/42, HELP 2026-12-14T08:31:07Z-08:32:53Z). Four candidate exits exist in fleet vocabulary: (1) a new READY shape from the seat after repair, (2) leader intervention — a DECIDED note lifting the prose hold, (3) re-route — RELEASE/RE-DISPATCH to a new owner, (4) void — the row declared dead. Which path exits a round-4 HELP row, how fast, and what precondition decides between them?

Terms that decide the answer, all read in-tree:

- **HELP is not a gate kind.** The note parser recognises READY/LANDED/SEEN/FIX only (`superleader/ready_note.py:96-104`); HELP is a DM ask word (`superleader/dm_rules.py:12`). The land gate (`superleader/land_gate.py:110-159`) never reads HELP: it lands the newest READY only with SEEN before it, no FIX after it, and sha prefix-matching the branch head. A HELP hold is therefore prose state above the gate, and an escape must change either the prose (DECIDED), the gate inputs (new READY after repair), the owner (re-route), or the row's existence (void).
- **DECIDED** is kit prose (H05 in `burst/KIT_PREAMBLE.txt`): `DECIDED: <choice> - <why>`, then go on. No parser reads it; it releases only through the next lander re-pass over the queued snapshot (`superleader/landing_process.py:14-18,973-1018`, per `studies/help-release-outcomes-1210.md:16`).
- **Re-route** is coded as send-back: FIX, RELEASE, or RE-DISPATCH from anyone but the seat reopens the row (`burst/supervisor.py:109-120`, `sent_back()`/`waiting()`); a HELP-prefixed lead note does **not** reopen it — 7 rows RELEASEd at 14:07Z on 2026-12-12 sat `todo` for 3 h for exactly that reason (code comment, `burst/supervisor.py:112-114`).
- **Void** is a status word in a manifest taxonomy (`queued/filed/landed/void`, `tests/test_queue_manifest_maintenance.py:284`), not a board operation: no code in tree writes it (`studies/void-stickiness-1210.md:54-59`).

## Method

Row sets (nothing pooled across gauges):

| Set | Definition | n | Date anchor |
|---|---|---|---|
| R4 | Round-4 HELP rows named in this row's brief (git13/14/16/19/27/42) | 6 | HELP 2026-12-14T08:31:07Z-08:32:53Z; probe 2026-12-14T08:34:28Z (tier B) |
| W11 | HELP-decisive rows landed in the 2026-12-11 wave, 1 with a full per-row chain (git36), 10 aggregate-only | 11 | LANDED 2026-12-11T00:17:08Z-00:17:56Z (tier B via `studies/help-release-outcomes-1210.md:22-31`) |
| G4 | git4 HELP row t_261211022142176eae: HELP -> repair -> READY, then never landed | 1 | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z; still blocked at probe 2026-12-12T01:49:57Z (tier B+M) |
| F2 | Round-2 FIX recovery t_2612120048395b90af (proxy for "new READY shape" — a FIX, not a HELP) | 1 | FIX 2026-12-12T01:39:21Z -> READY 2026-12-12T02:00:02Z -> LANDED 2026-12-12T02:12:51Z (tier B+M) |
| M11 | HELP-decisive open rows after the blocked->todo migration recount | 11 | 2026-12-11T00:09:52Z (tier B via `studies/blocked-to-todo-migration-1210.md:48-53`) |

Time fields: `t_HELP` -> `t_escape` (DECIDED / repair commit / new READY / RELEASE) -> `t_LANDED`. Intervals are derived arithmetic on the quoted clocks, recomputed in this run 2026-12-14. Bands for HELP->LANDED: <300 s, 300-1200 s, 1200-3600 s, >3600 s, censored (no LANDED by probe). A median is quoted only where per-row legs exist (n=1 sets: the median is that row's leg, labelled so); aggregate windows are reported as windows, never as invented medians.

Evidence tiers: B = hub seconds quoted in a brief/study, not re-measurable in this clone (no board DB; `burst/supervisor.py:102-106` drops note `at` times, so hub seconds are not in-clone evidence); M = git objects measured by the cited study (`git4...` ancestor/blob checks, 2026-12-12); NIC = not in clone.

## Results table

| Path | Precondition (decides eligibility) | n (detailed / aggregate) | Median (or sole) HELP->escape | Median (or sole) HELP->LANDED | Landed by probe |
|---|---|---|---|---|---|
| A. Leader DECIDED + lander re-pass | Newest READY already passes gate (SEEN before, no FIX after, sha matches); hold is prose-only | 1 / 10 more in same wave | HELP->DECIDED 645 s (git36) | 1258 s (git36); wave of 11 spans 48 s | 11/11 in wave (2026-12-11T00:17:08Z-00:17:56Z), 0 seat re-pushes since 2026-12-11T00:12:52Z |
| B. Seat repair + new READY shape | Real gate failure: tests-red ground / FIX after READY / sha stale | 1 HELP (G4) + 1 FIX proxy (F2) | HELP->READY 4849 s (G4: 4761 s repair + 88 s commit->READY); FIX->READY 1241 s (F2) | G4: never landed (READY standing 47129 s at probe) -> censored >3600 s; F2: FIX->LANDED 2010 s | HELP case 0/1 within 47129 s; FIX proxy 1/1 |
| C. Re-route (RELEASE / RE-DISPATCH to new owner) | Seat dead, busy, or 3+ failed wakes with no new evidence (S02/S06); ground is owner-shaped, not gate-shaped | 0 measured HELP outcomes in clone; mechanism coded (`burst/supervisor.py:109-135`) | NIC | NIC | Unknown in clone; negative control: 7 rows sat 3 h un-reopened under HELP-prefixed notes on 2026-12-12 (code comment) |
| D. Void / supersede-by-id | Row is a duplicate or dead; a canonical row survives | 0 measured escapes in clone | NIC | NIC | No board operation writes `void` (`studies/void-stickiness-1210.md:54-59`); escape requires note + index removal + timed read-back |
| Pseudo-path: status flip blocked->todo | None — relabels status gauge only | 11 HELP-decisive at recount | 0 s (flip is instant) | No HELP row landed by the flip | 0/11 HELP-decisive moved (still 11 at 2026-12-11T00:09:52Z); the 10 lands that window were READY rows |
| R4 cohort at probe (target set) | Unknown per row (grounds not in clone) | 6 / 6 | — | — | 0/6 identifiable in clone at 2026-12-14T08:34:28Z; HELP age at probe 95-201 s (all in <300 s band, censored) |

Deciding numbers (recomputed 2026-12-14):

- Path A sole detailed leg: HELP->LANDED 1258 s = DECIDED leg 645 s + re-pass leg 613 s. Band 1200-3600 s.
- Path B HELP leg: HELP->READY 4849 s, which is 4849/1258 = 3.85x Path A's HELP->LANDED — and even then the row did not land: 47129 s standing READY at probe = 37.5x A's leg, censored. Band >3600 s.
- Path B FIX proxy leg: FIX->LANDED 2010 s (FIX->READY 1241 s = 61.7%, READY->LANDED 769 s = 38.3%). Band 1200-3600 s — same band as A, because the lander leg is shared; only the repair leg differs.
- Path A wave rate: 11 HELP-decisive lands in 48 s with 0 seat re-pushes — the escape event count is 11 DECIDED-side releases executed by one pass, not 11 seat repairs.
- Pseudo-path rate: 0/11 HELP rows released by migration; decisive-note count unchanged at 11 (2026-12-11T00:09:52Z) while status counts moved (`studies/blocked-to-todo-migration-1210.md:65-73`).

## Findings

1. **The gate state at HELP time selects the path — it is not a preference.** If the newest READY already satisfies SEEN-before + no-FIX-after + sha-prefix (`superleader/land_gate.py:110-159`), no seat event can improve the gate inputs; only a prose release (DECIDED) plus a re-pass executes it (Path A, 11/11, `studies/help-release-outcomes-1210.md:55-60`). If a gate input fails, DECIDED alone lands nothing — the gate still holds — and only a repair + new READY (Path B) changes the inputs. Sending a Path-B row down Path A, or a Path-A row back for rework, is the measurable error both historical cases exhibit.
2. **Escape-to-READY is not escape-to-landed.** G4 reached READY in 4849 s (Path B's seat half worked) yet stood blocked with its READY unlanded for 47129 s at the 2026-12-12T01:49:57Z probe, its commit not an ancestor of HEAD and its file absent (`studies/git4-help-ready-landing-1212.md:85-86,114`). A round-4 row that posts a new READY has escaped HELP prose only; the row is closed only by its own LANDED flip, per row-id, never by its seat landing a different row.
3. **DECIDED is sufficient only where READY stands; it is not a repair.** The git36 chain (HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z) shows DECIDED preceding LANDED by 613 s with zero seat pushes between — sufficient as release decision for a gate-passing row (`studies/help-release-outcomes-1210.md:33,56`). Applied to a gate-failing row (tests-red, FIX after READY) the same note changes no gate input and the hold reason persists verbatim.
4. **Re-route's coded trigger is narrow and its evidence is thinner than its reputation.** RELEASE/RE-DISPATCH/FIX from a non-seat sender reopens a row (`burst/supervisor.py:109-135`); HELP-prefixed prose does not (7 rows, 3 h, 2026-12-12). No in-clone study measures a HELP row's re-route-to-landed latency: Path C is the right exit for a dead/busy seat (S02: same step failed 3+ wakes; S06: zombie claim re-routed by score) but its HELP outcome rate here is NIC, not a number — ranking it first for gate-shaped grounds would be assertion without a dated leg.
5. **Void and status-flip are not escapes; treating them as exits repeats measured failures.** A blocked->todo flip moved 0/11 HELP-decisive rows (2026-12-11) because the decisive note — the actual hold — is untouched by a status write. A void today is text in a manifest taxonomy with no board operation behind it; an unverified void resurrects through the feeder (`studies/void-stickiness-1210.md:54-59,79-80`). Both are bookkeeping that must follow a real escape (superseded-by canonical row, named + read back), never substitute for one.
6. **The round-4 cohort is censored, and its fleet-level escape already happened at seat level.** At probe 2026-12-14T08:34:28Z the six HELP rows were 95-201 s old — inside the <300 s band where no historical path has a single leg (fastest detailed HELP->LANDED is 1258 s). 0/6 row-level escapes are observable in this clone, honestly NIC. What did happen is seat-level: per H01 a blocked row frees its seat, and each of the six seats holds a fill6 replacement row (this study is git14's) — gain at seat level, not closure at row level. Conflating the two repeats the seat-vs-row error of Finding 2.

## Ranked recipe (first = do first)

Criteria stated before scoring (1-5, 5 best): **E1** lands the row when eligible (0.30) · **E2** latency on measured legs (0.20) · **E3** gate correctness — never lands a FIX-invalidated or sha-stale READY (0.25) · **E4** falsifiability from row notes (0.15) · **E5** evidence in clone (0.10).

| Option | E1 0.30 | E2 0.20 | E3 0.25 | E4 0.15 | E5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify by gate state, then path-specific escape (winner) | 5 | 5 | 5 | 5 | 4 | **4.90** |
| B. DECIDED + re-pass for every HELP row | 3 | 5 | 2 | 4 | 5 | 3.50 |
| C. Seat repair + new READY for every HELP row | 4 | 2 | 5 | 4 | 4 | 3.85 |
| D. Re-route every round-4 HELP row | 2 | 2 | 3 | 3 | 1 | 2.30 |
| E. Void / status-flip every round-4 HELP row | 1 | 1 | 1 | 2 | 2 | 1.25 |

Arithmetic: A = 1.50+1.00+1.25+0.75+0.40 = 4.90. B = 0.90+1.00+0.50+0.60+0.50 = 3.50. C = 1.20+0.40+1.25+0.60+0.40 = 3.85. D = 0.60+0.40+0.75+0.45+0.10 = 2.30. E = 0.30+0.20+0.25+0.30+0.20 = 1.25.

**Winner: Option A — classify first, then escape by the path the gate state selects.** Deciding numbers: B alone fails E3 wherever the ground is a real gate failure (DECIDED changes no gate input; G4 needed 4761 s of repair before its READY, and even that READY never landed in 47129 s). C alone wastes the measured 3.85x latency advantage on gate-passing rows (4849 s seat leg vs 1258 s DECIDED leg) and still does not guarantee landing. D has no measured HELP leg in clone (E5 = 1) and its coded trigger ignores HELP-prefixed notes. E is refuted directly: 0/11 released by status flip on 2026-12-11, and void has no board operation to execute.

### Winner checklist (per round-4 HELP row, in order)

1. **Read the newest notes and classify the gate state.** Newest READY + SEEN-before + no FIX after + sha matches head -> step 2. FIX after newest READY, sha mismatch, or a named ground (tests-red, outside-FILES, unreadable brief) -> step 3. No live seat session / 3+ wakes failed with no new evidence -> step 4. Row duplicates a named canonical row -> step 5.
2. **Gate-passing rows: leader DECIDED + one lander re-pass.** Write `DECIDED: land - <READY sha> + SEEN, no FIX after` on the row; request no seat re-push (a same-sha re-push adds no gate evidence). Expected leg on 2026-12-11 evidence: ~613 s DECIDED->LANDED cadence.
3. **Gate-failing rows: seat repair + new READY shape.** Probe the named ground first, repair on the current tip, fresh SEEN, new READY naming the new sha (K05: a FIX after READY voids the old READY until a new one answers it). Then re-classify at step 1 — the new READY enters step 2's re-pass, as in F2 (READY->LANDED 769 s, 2026-12-12).
4. **Dead/busy seats: RELEASE/RE-DISPATCH to a new owner by score** (never a HELP-prefixed note — it does not reopen the row, `burst/supervisor.py:109-120`). Record sender + at-time; the released row re-enters classification at step 1 under the new owner.
5. **Duplicates only: void as supersede-by-id.** Note naming the canonical surviving row, remove from derived indexes, timed read-back after the next feed/mirror cycle (`studies/void-stickiness-1210.md` protocol). Never void as a substitute for steps 2-4 on a live row.
6. **Close by row-id, not by seat.** After any landing, sweep the same seat's other row-ids: flip, re-queue, or supersede each with a dated note (G4's 47129 s standing READY is the failure this prevents). "Seat at zero open" is never evidence a HELP row escaped.
7. **Record four timestamps per row** (HELP, escape note, last seat push, LANDED) so the round-4 cohort's own medians replace this study's historical proxies at the next sweep.

### Measurable check (falsifier for the round-4 cohort)

For each of the six R4 rows, record t_HELP, classifying gate state, escape path taken, t_LANDED (or censoring time). Option A predicts: gate-passing rows land via DECIDED with last-push <= DECIDED; gate-failing rows land only after a new-sha READY; no row lands by status flip or void alone. Any R4 row landing with no escape note, or landing after DECIDED on a FIX-invalidated READY, refutes the classification and forces a rescore. If seat-repair rows (step 3) land faster than DECIDED rows (step 2) on this cohort, the 3.85x latency premise is refuted on its own terms.

## Limits / unscanned scope

- **The six round-4 rows are NIC in this clone.** 0/6 row ids appear in any `*.md`/`*.py`/`*.json` (measured 2026-12-14); their grounds, gate states, and any post-HELP notes are brief-tier or absent. Every per-path rate above is from historical cohorts (2026-12-11/2026-12-12), not from R4 outcomes. This study therefore ranks paths by prior measured legs and stated preconditions; it does not report R4 escape results, because none are observable here as of 2026-12-14T08:34:28Z.
- **Detailed legs are n=1 per path.** W11's other 10 rows are aggregate-only (their HELP/DECIDED times are not in the cited brief), G4 and F2 are single rows. Medians quoted are sole legs; the wave's 48 s span is a window, not a distribution. Path C and Path D have no measured HELP legs in clone at all — scored on mechanism + negative controls, labelled NIC, never filled from memory.
- **F2 is a FIX proxy, not a HELP row.** It prices the shared lander leg (READY->LANDED 769 s) and the repair leg (1241 s) for a main-conflict ground; a HELP ground with a different repair (tests-red, outside-FILES) may price differently — G4's 4761 s repair leg is the HELP-side bound.
- **Dates for W11/M11 are brief-derived** (2026-12-11 from row-date + live clock in the cited studies); a one-day shift changes no interval and no ranking.
- **Unscanned:** hub board beyond the brief probe; seats git2/git10/git24 earlier HELP rows (08:14-08:15Z, 2026-12-14, per brief — those seats also hold claimed fill rows, a different pairing); fill9/fillA/fillB in-flight studies beyond the landed fills cited as data; any R4 note written after 2026-12-14T08:34:28Z.

## Sources (dated; reference date 2026-12-14; tool = 60d, method = 2y)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's brief: R4 cohort (6 row ids, HELP window, probe, zero-open seats) | 2026-12-14 | row t_26121408350271461c brief, Other open rows + Allocation | tool (60d) | R4 set, censoring times 95-201 s |
| 2 | HELP-release outcomes study (DECIDED+re-pass wave, git36 chain, gate terms) | 2026-12-11 | `studies/help-release-outcomes-1210.md:18,22-33,55-60` | tool (60d) | Path A legs 645/613/1258 s; 11/11 wave |
| 3 | Own HELP-to-READY study (git4 repair commit, stage table) | 2026-12-12 | `studies/own-help-to-ready-1210.md:48-51,85-94` | tool (60d) | Path B HELP leg 4849 s |
| 4 | git4 HELP->READY landing audit (old READY never landed) | 2026-12-12 | `studies/git4-help-ready-landing-1212.md:43-47,85-86,114` | tool (60d) | Finding 2; 47129 s standing READY |
| 5 | git14 round-2 FIX recovery (new READY after FIX landed) | 2026-12-12 | `studies/git14-round2-recovery-1212.md:90-92,153-157` | tool (60d) | Path B FIX-proxy legs 1241/769/2010 s |
| 6 | Blocked-to-todo migration study (status flip != escape) | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:32,65-73` | tool (60d) | Pseudo-path 0/11; dual-gauge rule |
| 7 | Void stickiness study (void is taxonomy, not board op) | 2026-12-10 | `studies/void-stickiness-1210.md:54-59` | tool (60d) | Path D precondition |
| 8 | Land gate + note parser + send-back rules (coded preconditions) | 2026-12-11 | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:96-104`; `burst/supervisor.py:109-135` | tool (60d) | Classification step 1; Path C trigger |
| 9 | Study dating spec for age classes above | 2026-12-11 | `tools/study_freshness_check.py:30,73-78` | tool (60d) | Freshness thresholds |
| 10 | burst_lander round-1 FIX + `files_of` root cause re-measured on HEAD `1238abb` | 2026-12-14 | lead FIX quoted above; `superleader/files_disjoint.py` via `tests/test_git14_round4_escape_paths_1214.py` | tool (60d) | Round-2 carrier form |
| 11 | Landed cycle372 carrier precedents (git28 `1238abb`, git23 `c60b16d`, both 2026-12-14) | 2026-12-14 | `tests/test_git28_lander_squash_share_1214.py:28-47`; `tests/test_git23_checker_fix_rounds_wave_1214.py` | tool (60d) | READY-PATCH delivery shape |

11 dated sources; all within 60 days of 2026-12-14. Interval arithmetic (4849/1258 = 3.85, 47129/1258 = 37.5, 1241/2010 = 61.7%) is proven math, flagged, any age, not counted as dated sources.

## CHECK

`test -f studies/git14-round4-escape-paths-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-round4-escape-paths-1214.md) -ge 5 && python3 -m pytest -q` — run on the temp-applied file by the checker sub-agent and re-run by the builder; measured counts recorded on the row handoff, not pasted here (pastings would inflate the grep count they are meant to evidence).

Scope (round 2): `git status --porcelain` shows only `tests/test_git14_round4_escape_paths_1214.py` added by this row (carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).'''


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
                   "burst_lander round 1", "READY-PATCH",
                   "test_git14_round4_escape_paths_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: Option A" in STUDY_TEXT
    assert "4.90" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git14 round4-escape-paths: escape paths\n"
    assert files_of(seat) == ["git14"]
    plain = "## FILES\nstudies/git14-round4-escape-paths-1214.md (new)\n"
    assert files_of(plain) == ["studies/git14-round4-escape-paths-1214.md"]


def test_derived_arithmetic_recomputed():
    assert round(4849 / 1258, 2) == 3.85        # repair leg vs DECIDED leg
    assert round(47129 / 1258, 1) == 37.5       # standing READY vs DECIDED leg
    assert round(1241 / 2010 * 100, 1) == 61.7  # FIX->READY share of FIX->LANDED
    assert 645 + 613 == 1258                    # DECIDED leg + re-pass leg
    assert round(5 * .30 + 5 * .20 + 5 * .25 + 5 * .15 + 4 * .10, 2) == 4.90
    for needle in ("3.85", "37.5", "61.7%", "4.90"):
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
