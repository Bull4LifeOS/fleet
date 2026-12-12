# SL-GOAL study (fill21): git23 r3wave18 landing audit — row t_2612120045246746fb, LANDED 3c742d48 at 2026-12-12T01:42:51Z

Slug: `git23-r3wave18-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row: t_2612120150252cdbb9 (this study); landed row: t_2612120045246746fb

Files: studies/git23-r3wave18-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone — `studies/git23-r3wave18-landing-1212.md`
does not exist before this write and no `studies/*1212*` file exists; the landed
row's own study is the differently-slugged `studies/own-r3-to-wave18-1210.md`
(commit `3c742d487693`). No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta and a
temporary `GATES.md` gate ledger are present in this worktree. DECIDED:
neither is row work — the harness delta is reverted and the gate ledger
removed before commit, so the committed diff and final `git status` list
only this study file (precedent `studies/own-r3-to-wave18-1210.md:12-17`).

Cohort context (this row's fill21 brief, stated once, not re-litigated):
the burst_lander flushed a 26-READY cohort between 01:39Z and 01:43:19Z on
2026-12-12 — 23 rows LANDED, 3 FIX->todo (git5/git14/git41, main-conflict
rebases); leader probe at 01:49:57Z read OPEN=0 for the twenty-one seats
below, this seat included. Freeze for this audit: 2026-12-12, after that
01:49:57Z probe; nothing below uses a post-freeze count.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's landed row `t_2612120045246746fb` (LANDED
  `3c742d487693` at 01:42:51Z per brief): full note chain from
  SEEN/BURST/mirror to READY to LANDED, READY->LANDED latency, first-try
  or not, verified squash equivalence (not assumed from the lander note),
  >=5 dated sources, ranked fleet lesson (first = do first).
- **BEST:** Re-measure the landed commit, its parent chain, and the whole
  23-commit cohort in this clone; recompute every interval with stdlib
  datetime; label every timestamp git / doc / brief. Cite the row's own
  landed predecessor study (`own-r3-to-wave18-1210`) for the r3 legs it
  already proved — do not duplicate them.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `3c742d487693172e10b01cafbe1b320d97d4939f` authored
  2026-12-11T20:39:52-05:00 = 2026-12-12T01:39:52Z, 1 file +241, parent
  `e3486638b0cb22577e9c99cb8da2e2cd57b0d90c` (git1 row). Blob at that commit
  is 241 lines and `git diff 3c742d487693 HEAD -- <file>` is empty.
  Hub note times (SEEN/BURST/READY/LANDED) are brief-sourced — board notes
  are not in this repo (`studies/own-r3-to-wave18-1210.md:42-44,220-226`).
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 23-cohort (author span, flip span, order);
  (3) findings incl. first-try bound and READY-latency limit; (4) ranked
  recipe, first = do first; (5) brief CHECK + freshness + full suite via
  the checker sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the row id, LANDED sha and 01:42:51Z with provenance; READY->
  LANDED stated only as far as records allow; >=5 dated in-threshold
  sources; every duration computed; ranked recipe first item = do first;
  brief CHECK `grep -cE` measured >=5; full suite green, last line on the
  READY note (final report line).

## Question

Did git23's r3wave18 study land first-try as a clean squash, how long was
each leg, and what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill21 brief (hub-sourced, not in this repo). The brief's
LANDED shas are the lander's own note text — verified below, not assumed.

### This row — t_2612120045246746fb, slug `own-r3-to-wave18-1210`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #5) | 2026-12-12T00:45:24Z | git (id `t_2612120045246746fb`) + doc pattern `tests/test_fill7_cohort_completion_1210.py:161` via Source #2 |
| 2 | SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | READY posted | — (before #4, exact instant absent) | absent from clone; bound only, see durations |
| 4 | Landed commit `3c742d487693172e10b01cafbe1b320d97d4939f`: 1 file `studies/own-r3-to-wave18-1210.md` +241/−0, subject names row t_2612120045246746fb | 2026-12-12T01:39:52Z (2026-12-11T20:39:52-05:00) | git: `git show --stat 3c742d487693`, re-measured 2026-12-12 |
| 5 | Parent = git1 landed commit `e3486638b0cb` (row t_2612120048236faaa1) | 2026-12-12T01:39:50Z | git: `git show -s --format=%P 3c742d487693` |
| 6 | LANDED note at `3c742d487693` (brief allocation, git23) | 2026-12-12T01:42:51Z | brief (this row) |
| 7 | Squash equivalence check: blob at #4 = 241 lines = file in HEAD; `git diff 3c742d487693 HEAD -- studies/own-r3-to-wave18-1210.md` = 0 lines | 2026-12-12 | git, executed 2026-12-12 |
| 8 | FIX on this row | none named | brief cohort context names only git5/git14/git41 FIX->todo; `git log --all --grep=t_2612120045246746fb` = 1 commit (#4) |

### Cohort placement — the 23-flip wave (all git-measured, brief-order checked)

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Cohort landed commits in author window | 23 commits, 2026-12-12T01:39:23Z–01:40:17Z (54 s span) | git: `git log --since=2026-12-12T01:39:00Z --until=2026-12-12T01:41:00Z` |
| C2 | Parent chain | each commit's parent is the previous cohort commit, base `6987594614b6` — one contiguous mainline chain, no branching | git: `%P` of all 23, executed 2026-12-12 |
| C3 | Brief LANDED flips | 23 flips, 01:42:24Z (git9 `6e1880cfd509`, first) – 01:43:19Z (git2 `b2ce2e3a36b6`, last of wave), 55 s span | brief (this row, allocation list) |
| C4 | Author order == brief LANDED order | identical sequence of all 23 shas (executed comparison) | git + brief, 2026-12-12 |
| C5 | git23 position | 12th of 23 in both author order and LANDED order — the cohort median on both clocks | computed 2026-12-12 |
| C6 | Last author -> first flip | 127 s (01:40:17Z -> 01:42:24Z) | computed 2026-12-12 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> landed commit authored (#4) | 3268 s (54m28s) | git/doc pattern |
| Landed commit authored (#4) -> LANDED note (#6) | 179 s (2m59s) | brief LANDED instant |
| Filed -> LANDED total | 3447 s (57m27s) | — |
| Builder-side share (filed->author) | 3268/3447 = 94.8% | conditional on #1, #6 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #4 on the predecessor pattern (Source #5: READY 455 s before landed commit on journey A), so READY->LANDED > 179 s, exact value unrecorded | bound only |
| Cohort median check (#4, #6) | 12th of 23 on both clocks (C5) | — |

Comparison legs from the row's own predecessor study (Source #2, cited not
duplicated): commit->LANDED was 135 s (journey A) and 157 s (journey B);
this row's 179 s is +44 s / +22 s against those, on n=2 — same order, the
lander leg is minutes while the builder leg is ~55 min. Author times in
this cohort are the lander's squash sequence (23 commits, 2–3 s apart,
C1/C2), not 23 builder commits — do not read #4 as builder finish time.

## Findings

1. **Squash equivalence verified, not assumed.** The brief sha resolves to
   a real mainline commit (#4) whose parent is the previous cohort commit
   (#5, C2), whose single-file diff is exactly `own-r3-to-wave18-1210.md`
   +241, and whose blob is byte-identical to HEAD's copy (0-line diff, #7).
   The lander note text and the git object agree on all three checks.
2. **First-try, as far as records bound it.** No FIX is named for git23 in
   the brief's cohort context (only git5/git14/git41, #8) and the row has
   exactly one commit in history. Contrast the seat's earlier journeys
   (Source #2): journey A needed three rounds, journey B a reset+redo —
   the vehicle (test-carried study, one file) is the one that finally
   landed first-try here. Board READY/SEEN notes are absent from the
   clone, so "first-try" is brief+git-bounded, not board-proven.
3. **The lander leg is noise; the builder leg is the wait.** 179 s
   author->LANDED vs 3268 s filed->author (94.8%). Cohort-wide the squash
   sequence took 54 s for 23 commits and flips 55 s (C1, C3): throughput
   is set before the lander runs. Optimising lander order saves seconds.
4. **Median position, both clocks (C5).** git23 is 12th of 23 by author
   time and by LANDED flip, and C4 shows the orders are identical — the
   lander preserved queue order exactly. Any "seat jumped the queue"
   claim for this wave is refuted by C4.
5. **READY->LANDED latency is unrecorded — a record gap, not a zero.**
   With SEEN/BURST/READY instants absent from every clone-side carrier,
   the honest statement is the >179 s bound above. Future landing notes
   should carry READY-at so this leg is computable (ranked recipe R2).

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the brief sha, check parent is the previous cohort commit, single-file diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: stamp READY-at, LANDED-at and freeze instant in every landing note so READY->LANDED is computable (here only the >179 s bound survives) | 5 | 3 | 5 | 5 | 5 | 23 |
| 3 | R3: read cohort author order vs LANDED order (identical here, C4) before claiming queue-jumping or seat priority | 4 | 5 | 5 | 4 | 5 | 23* |
| 4 | R4: save time in the lander leg / reorder seats — refuted here: lander leg 179 s of 3447 s (5.2%), queue order preserved exactly | 1 | 2 | 2 | 3 | 2 | 10 |

\* R3 ties R2 on score; below it because R2 removes a recurring record gap
while R3 only refutes one claim shape. **Do R1 first**: three git commands
settle whether the brief's sha is the landed object, before any latency
or lesson is built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 7, plus 1 method row. All dates below are
git author dates or stated brief dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill21 brief (cycle121 replacements; git23 allocation LANDED `3c742d487693` 01:42:51Z, cohort + FIX context, 01:49:57Z probe) | 2026-12-12 | row t_2612120150252cdbb9 | LANDED instant/sha, cohort context, freeze |
| 2 | tool: landed predecessor study (row's own r3->wave18 continuation, legs 135/157 s, provenance key) | 2026-12-12 | `studies/own-r3-to-wave18-1210.md:1-241`, commit `3c742d487693` | predecessor legs cited not duplicated; board-absent limit `:42-44,220-226` |
| 3 | tool: landed commit object (1 file +241, parent git1 `e3486638b0cb`) | 2026-12-12 | commit `3c742d487693172e10b01cafbe1b320d97d4939f`, `git show` 2026-12-12 | squash object, parent chain link |
| 4 | tool: cohort log (23 commits 01:39:23Z–01:40:17Z, contiguous parents) | 2026-12-12 | `git log --since/--until` + `%P` sweep, 2026-12-12 | C1–C2, author span 54 s |
| 5 | tool: landed r3-recovery carrier (READY precedes landed commit by 455 s, journey A) | 2026-12-11 | `tests/test_own_r3_recovery_journey_1210.py`, commit `8d7b61694744` | READY->LANDED bound pattern; filed-instant encoding precedent |
| 6 | tool: sibling continuation study, same cohort (git26 r3 update) | 2026-12-12 | `studies/own-r3-full-journey-update-1210.md`, commit `21ebbb8d138f` | cohort-internal cross-check, median neighbours |
| 7 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30`, commit `1a4a4c6` | 60 d / 2 y classes for this table |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited sha, check parent/diff/blob, then compute legs; anchored in
the evidence table above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's law
(mean queue wait is order-independent on one work-conserving worker —
consistent with C4: order preservation changed no total).

## Limits

- SEEN/BURST/mirror/READY hub instants for this row are absent from this
  clone; READY->LANDED is a >179 s bound, and "first-try" rests on the
  brief's FIX list plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using the predecessor's
  documented encoding (Source #5 via Source #2); if the encoding differed
  for this row, filed-based durations shift, author->LANDED (179 s) does not.
- Cohort LANDED flips (C3) are brief-sourced; author times and parents
  (C1, C2, C4) are git-measured. Order equality is conditional on the brief.
- n=1 row, n=23 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-r3wave18-landing-1212.md` — 32 (>= 5), measured 2026-12-12 by checker sub-agent.
- Freshness: `python3 tools/study_freshness_check.py studies/git23-r3wave18-landing-1212.md` — exit 0: `dated=12 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5069 passed, 4 skipped, 309 xfailed in 122.18s` (checker sub-agent run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-r3wave18-landing-1212.md` (harness delta reverted, `GATES.md` removed before commit, per Scope note).

## FILES

studies/git23-r3wave18-landing-1212.md (new)
