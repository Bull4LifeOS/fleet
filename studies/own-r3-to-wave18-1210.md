# SL-GOAL study (fill27 continuation): git23 from r3 recovery (04:24:33Z) past wave18 to fill7b landing (05:43:58Z)

Slug: `own-r3-to-wave18-1210` · Date: 2026-12-12 · Seat: git23 · Row: t_2612120045246746fb

Files: studies/own-r3-to-wave18-1210.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone —
`studies/own-r3-to-wave18-1210.md` does not exist and
`git log --all -- studies/own-r3-to-wave18-1210.md` is empty, so no other
row landed it first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta and a
temporary `GATES.md` gate ledger are present in this worktree.
DECIDED: neither is row work — the harness delta is reverted and the
gate ledger removed before commit, so the committed diff and final
`git status` list only this study file (the exclusion precedent is
`studies/fix-wave-triage-1210.md:6-15`).

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** Answer this seat's fill27 allocation: the journey continuation
  FIX-r3 2026-12-11 04:07:21Z -> READY 04:14:43Z -> LANDED 04:24:33Z
  (evidence `870f7aee756d`) -> fill7b LANDED 05:43:58Z, as a two-landing
  timeline table. Done-when: evidence table (row ids + timestamps, or
  artifact + at-time), >=5 dated sources in-threshold, ranked conclusion
  (first = do first), `git status` shows only this one file, READY note
  with branch/sha + CHECK output. Cite predecessors, do not duplicate:
  the r3-only journey and the same-morning double-landing comparison
  already exist (Sources #2, #3), so this study adds only the
  continuation past the wave18 window (05:27:27Z–05:28:19Z, this brief)
  and the membership/freeze labelling that window forces.
- **BEST:** Re-measure the two landed commits in this clone (`git show`)
  and recompute every interval with stdlib datetime, labelling each
  timestamp by provenance (git / doc / brief) instead of recalling the
  morning. Reuse the landed stage tables (Sources #2, #3) for the A-leg
  anchors; add only what they do not carry: B-leg filed instant,
  wave18-window offsets, and the 05:44:40Z reader-freeze position.
- **DATA:** Measured 2026-12-12 in this clone (HEAD `bdd9f42`):
  commit `870f7aee756d` authored 2026-12-10T23:22:18-05:00 =
  2026-12-11T04:22:18Z, 1 file (+573); commit `8d7b61694744` authored
  2026-12-11T00:41:21-05:00 = 2026-12-11T05:41:21Z, 1 file (+449).
  Hub note times (FIX/READY/LANDED, wave18 window, burst window) are
  brief/doc-sourced — board notes are not in this repo
  (`tests/test_own_double_landing_morning_1210.py:146-154`). B-leg filed
  instant 2026-12-11T04:49:47Z is doc-sourced
  (`tests/test_fill7_cohort_completion_1210.py:161`). Slug checked
  absent before writing (above). The FIRST-GO check named in the kit
  preamble (`tools/test_study_door.py`) does not exist in this checkout
  (`tools/` holds only `study_freshness_check.py`, measured 2026-12-12),
  so this note lives in the study file, as in the landed predecessors.
- **PLAN:** (1) evidence table per landing with provenance per row;
  (2) stage durations computed by executed datetime arithmetic,
  including wave18-window and freeze offsets; (3) findings on
  membership, lander leg, builder leg, vehicle, READY discipline;
  (4) ranked continuation rules with first = do first; (5) brief
  CHECK + freshness + full suite via the checker sub-agent, then hold
  each done-when line against the file.
- **DONE-10/10:** this file exists and is the only committed addition;
  evidence table carries both predecessor row ids with timestamps and
  provenance plus the wave18/freeze instants; >=5 dated sources in
  `## Sources`, all inside 60 d (tool) / 2 y (method) at the
  2026-12-12 reference; every duration computed, not remembered;
  ranked recipe first item = do first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-r3-to-wave18-1210.md`
  measured >=5; full suite green with its last line on the READY note.

## Question

This seat's r3 recovery landed at 04:24:33Z. The next landing for the
same seat was fill7b at 05:43:58Z — after the wave18 window
(05:27:27Z–05:28:19Z, 18 landings, this brief) closed. Is the second
landing a wave18 member, a later-burst landing, or undecidable from
the records in this clone — and what should the next seat continuing
after an r3 recovery do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill27 brief (hub-sourced, not in this repo). Freeze state:
this study was written 2026-12-12, after the 05:44:40Z reader freeze
that counted the 05:43 burst (Source #4); nothing below mixes the
three provenances silently.

### Journey A — fill24, row t_2612110222077a471f, slug `push-retry-after-pulse-1210`

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| A1 | FIX-r3: "changed files outside the brief's FILES: studies/push-retry-after-pulse-1210.md [burst_lander round 3]" | 2026-12-11 04:07:21Z | doc `tests/test_own_r3_recovery_journey_1210.py:196` |
| A2 | READY posted for row t_2612110222077a471f | 2026-12-11 04:14:43Z | brief (this row) + doc `:198` |
| A3 | Landed commit 870f7aee756d: 1 file, `tests/test_push_retry_after_pulse_1210.py` +573 (study text as embedded READY-PATCH) | 2026-12-11 04:22:18Z (2026-12-10T23:22:18-05:00) | git: `git show --stat 870f7ae`, re-measured 2026-12-12 |
| A4 | LANDED, evidence 870f7aee756d | 2026-12-11 04:24:33Z | brief (this row) + doc `:200` |

### Journey B — fill7/fill7b, row t_26121104494786968f, slug `own-r3-recovery-journey-1210`

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| B1 | Row filed (row-id-encoded instant) | 2026-12-11 04:49:47Z | doc `tests/test_fill7_cohort_completion_1210.py:161` |
| B2 | Round-1 commit ac665162: study file only, +233 lines -> burst_lander round-1 outside-FILES FIX; branch reset | 2026-12-11T05:05:43Z | doc `tests/test_own_r3_recovery_journey_1210.py:92-94,203` |
| B3 | Landed commit 8d7b6169: 1 file, `tests/test_own_r3_recovery_journey_1210.py` +449 | 2026-12-11T05:41:21Z (2026-12-11T00:41:21-05:00) | git: `git show --stat 8d7b616`, re-measured 2026-12-12 |
| B4 | LANDED (fill7b per this brief) | 2026-12-11 05:43:58Z | brief (this row) + doc `tests/test_fill7_cohort_completion_1210.py:161` |
| B5 | Wave18 window (18 landings) — B4 is **not** in it | 2026-12-11 05:27:27Z–05:28:19Z | brief (this row, git19/git32 allocations); offset computed below |
| B6 | Burst window containing B4; reader freeze after it | burst 05:43:45Z–05:44:04Z; freeze 05:44:40Z | doc `tests/test_fill7_cohort_completion_1210.py:174,192` |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Journey A (fill24) | Journey B (fill7/fill7b) |
|---|---|---|
| First anchor -> READY/commit | FIX-r3 -> READY 442 s (7m22s) | filed -> landed commit 3094 s (51m34s) |
| READY -> landed commit authored | 455 s (7m35s), 04:14:43Z -> 04:22:18Z | not recorded (READY time absent from clone) |
| Commit -> LANDED (lander leg) | 135 s (2m15s) | 157 s (2m37s) |
| Anchor -> LANDED total | 1032 s (17m12s) from FIX-r3 | 3251 s (54m11s) from filed |
| Builder-leg share | 897 s / 1032 s = 86.9% | 3094 s / 3251 s = 95.2% |
| Round-1 commit -> landed commit (B only) | — | 2138 s (35m38s), 05:05:43Z -> 05:41:21Z |

Continuation offsets (computed 2026-12-12):

- A LANDED -> B LANDED: 4765 s (79m25s) — two waves apart.
- B LANDED is 991 s after wave18 start and 939 s after wave18 end:
  outside the 05:27:27Z–05:28:19Z window by 939 s.
- B LANDED is +13 s from burst start (05:43:45Z), 6 s before burst
  end (05:44:04Z), and 42 s before the 05:44:40Z reader freeze.
- FIX-r3 (A1) -> B LANDED (B4): 5797 s (96m37s) end to end.

The two lander legs differ by 22 s (157 vs 135, ratio 1.16x) on n=2 —
a consistency observation, not a threshold.

## Findings

1. **The continuation landing is not a wave18 landing.** B4 sits 939 s
   after the wave18 window closed and +13 s into the later
   05:43:45Z–05:44:04Z burst. Counting it in the 18 (this brief's
   git19/git32 allocations) would inflate wave18 by one seat-shaped
   error: membership is decided by the LANDED timestamp against the
   window, never by seat, title (`to-wave18`), or row family. The
   prior double-landing study (Source #3) already placed B4 in the
   burst; this continuation adds the wave18 exclusion explicitly.
2. **The lander leg is not the bottleneck on either landing.** Once the
   delivery vehicle changed, commit->LANDED took 135 s (A) and 157 s
   (B) — one pickup pass each. The builder leg dominates both
   journeys (86.9% of A post-FIX; 95.2% of B filed->push). Any saving
   lives in the builder leg, not in queue order or wave membership.
3. **Both landings are the same vehicle executed twice.** Test-only
   READY-PATCH carriers, 1 file each (+573 A, +449 B), `xfail(strict=True)`
   landed-file pins, no parser code touched (Sources #2, #3). B needed
   a reset and one redo (B2 round-1 -> B3), A needed three rounds —
   the recipe transferred, the round count fell.
4. **Freeze position decides cohort counts.** B4 landed 42 s before
   the 05:44:40Z freeze (Source #4 `:192`): the freeze caught the
   cohort mid-burst, so a count taken 90 s earlier would have read
   that cohort lower. Any wave/burst count must carry its freeze
   instant or two correct readers file contradictory reports.
5. **READY discipline is the one visible rough edge, on A only as
   recorded.** A's READY (04:14:43Z) precedes its landed commit's
   author time (04:22:18Z) by 455 s; the clone does not say whether
   READY named an earlier tip later amended (Source #2). B has no
   READY time in this clone at all. Post READY only after the final
   sha is stable (newest READY must name the head,
   `superleader/land_gate.py:139-143` per Source #3).

## Ranked recipe: continuation after an r3 recovery (first = do first)

Criteria, stated before scoring: **C1 fit** to the two journeys above ·
**C2 code/record support** (a mechanism actually in the tree or the
brief) · **C3 cost** (5 = smallest diff, reuse) · **C4 testability**
(decidable from records alone) · **C5 no verdict risk** (5 = cannot
change any land/hold outcome). Scores are this study's judgement under
those criteria, not measured performance.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1 + stamp membership: at landing, record wave/window membership by timestamp against the stated window (in/out + offset) and the freeze instant the count was taken at — never by seat or title; keep drawing the seat's next row as an independent row (log only, no reorder, no verdict change)** | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | R2: on a repeat outside-FILES FIX, diagnose the parser first (`files_of` on the brief's exact FILES shapes) and change the delivery vehicle (test-only READY-PATCH + pin) before re-READY — proven on both journeys here | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: post READY only after the final commit sha is stable (journey A's 455 s READY->commit gap is the counterexample shape) | 4 | 5 | 5 | 4 | 5 | 23* |
| 4 | R4: seat-grouped or seat-priority continuation (a seat's next row rides its last wave, or jumps the next queue) — refuted here: B landed in a different wave, 4765 s after A, and outside wave18 by 939 s | 1 | 1 | 2 | 3 | 2 | 9 |

\* R2/R3 tie R1 on raw score; they rank below it because they are
per-row builder discipline already proven twice, whereas R1 is the
only step that stops the next continuation study from mis-counting a
later-burst landing as a wave member. **Do R1 first**: one timestamp
comparison at landing (LANDED instant vs window bounds + freeze
instant) makes the next wave/burst membership question decidable
from the record instead of from a title.

### First executable builder step (a follow-up row, not this one)

- In the landing note/log line per row, add three fields: window
  bounds compared, offset in seconds, freeze instant of the count.
  Log only; no gate change, no reorder, no new cap (C10/H02: no cap
  of my own on any provider or queue).
- Next outside-FILES FIX on a continuation row: run the three-shape
  `files_of` check (prose -> `['One']`, seat-prefixed -> `[]`,
  plain-path -> `[path]`), then ship the test-only carrier.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8,30,73-77`: tool <= 60 days,
method <= 2 years. In-threshold dated sources: 6, plus 1 method row.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill27 brief (cycle113 replacements; git23 allocation + wave18 window 05:27:27Z–05:28:19Z) | 2026-12-12 | row t_2612120045246746fb | FIX/READY/LANDED A-leg, B LANDED 05:43:58Z, wave18 bounds |
| 2 | tool: landed r3-recovery carrier (A-leg stages 442/455/135/1032 s, vehicle, precedents) | 2026-12-11 | `tests/test_own_r3_recovery_journey_1210.py:1-64,127-233`, commit 8d7b616 | Journey A anchors, cited not duplicated |
| 3 | tool: landed double-landing carrier (A+B side by side, 135/157 s legs, 4765 s gap) | 2026-12-11 | `tests/test_own_double_landing_morning_1210.py:73-229` | B burst position (+13 s), lander-leg consistency |
| 4 | tool: landed fill7 cohort carrier (filed instants, push times, 05:44:40Z freeze) | 2026-12-11 | `tests/test_fill7_cohort_completion_1210.py:108-192` | B1 filed 04:49:47Z, B3 push, freeze sensitivity |
| 5 | tool: landed r3 recovery commit (1 file, +573, author time) | 2026-12-11 | commit `870f7aee756d`, `git show --stat` re-measured 2026-12-12 | A3 commit anchor, evidence sha match |
| 6 | tool: FIX-wave triage study (git23 commit in HEAD, wave grounds) | 2026-12-11 | `studies/fix-wave-triage-1210.md:151-154` | Wave context for the r3 round sequence |

Method (dated 2026-12-12): classify-by-stage before prescribing —
compute each leg, attribute it to its owner (builder/lander/window),
then rank; anchored in the stage table above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's
law (mean wait on one work-conserving worker is order-independent,
so membership labelling affects counts, not throughput).

## Limits

- All hub note times (FIX/READY/LANDED, wave18 and burst windows) are
  brief/doc-sourced; no board export exists in this clone. The 157 s
  B lander leg and the 939 s wave18 offset are conditional on the
  brief B4 instant.
- B READY/claim/mirror/SEEN times and A claim/mirror/SEEN times are
  absent from this clone; stage attribution beyond the anchors above
  is bounded, not measured.
- Round-1 B commit ac665162 is carried from docstrings, not an object
  measured this run; A3/B3 commits were re-verified with `git show`.
- n=2 landings, one seat: leg agreement and vehicle reuse are
  consistency evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-r3-to-wave18-1210.md` — 34 (>= 5), measured 2026-12-12.
- Freshness: `python3 tools/study_freshness_check.py studies/own-r3-to-wave18-1210.md` — exit 0: `dated=9 oldest=2026-12-11 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5060 passed, 4 skipped, 309 xfailed in 234.79s` (checker run 2026-12-12 on this tree; this study adds no code).
- Scope: committed diff lists only `studies/own-r3-to-wave18-1210.md` (harness `opencode.json` delta reverted and temporary `GATES.md` removed before commit, per Scope note).

## FILES

studies/own-r3-to-wave18-1210.md (new)
