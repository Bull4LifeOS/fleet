# git29 wave-212 landing: a 3-FIX-round HELP7 row lands 4h33m after its engine release, in the same 149 s commit→note band as the first-try rows beside it — the drain cannot see the rounds

Slug: `git29-wave212-landing-1212` · Study date: 2026-12-12 · Seat: git29 ·
Subject row: `t_261211022213ee3517` (SL-GOAL fill24, HELP7-released; LANDED
2026-12-12T18:42:33Z per this row's brief) ·
This (fill7 / cycle212 replacement) row: `t_2612121849213f7154` ·
Landed commit: `318098ea7bf9070e1defe82cbe6daf5dd3c514f9` (1 file
`studies/ready-but-todo-anomaly-1210.md`, +224/-0) ·
Allocated file: `studies/git29-wave212-landing-1212.md` (new; this file only).

FILES: studies/git29-wave212-landing-1212.md (new, this study only)

## Freeze times (stated, never smoothed over)

- Wave (hub LANDED clock, brief): 2026-12-12T18:42:29Z–18:43:01Z, 8 git rows.
- Wave (git committer clock, measured this session): 2026-12-12T18:40:01Z–
  18:40:28Z, 8 commits, span 27 s.
- Leader probe: 2026-12-12T18:46:45Z, OPEN=0 for each of the seven zeroed
  seats (brief).
- Subject row's HELP block: 2026-12-11T11:28Z (HELP7 freeze, brief-supplied).
- Subject row's RELEASE: engine 2026-12-12T14:07Z (gitlead HELP7 109175),
  quoted in the landed subject study itself
  (`studies/ready-but-todo-anomaly-1210.md:22-26`).
- This audit's clone freeze: measured 2026-12-12T21:16:34Z this session, HEAD
  `6f0e39b2f01fd88e70151e5482db515a58e287a1` (committer
  2026-12-12T15:40:25-05:00 = 20:40:25Z). Nothing after that HEAD is evidence
  here.

## Stand-down (Done-when 0, measured 2026-12-12 this session)

`studies/git29-wave212-landing-1212.md` is absent in this worktree
(`ls` -> no such file), `git log --all --oneline --
studies/git29-wave212-landing-1212.md` -> 0 lines, and `ls studies/ | grep -c
wave212` -> 0, so no sibling row landed this slug first and nothing is stood
down. The only prior git29 `*wave21[0-2]*` study slugs in `studies/` are
`wave175`, `wave186` (nothing at 210-212), so the slug is not a reuse.

## STUDY note (FIRST-GO, 5 parts, written before the first content edit on this row)

- **ASKS:** audit seat git29's own just-landed row `t_261211022213ee3517`
  (the `READY-but-todo` study, LANDED 2026-12-12T18:42:33Z, second flip
  of the 18:42:29Z–18:43:01Z wave) end to end: its full note chain
  (filed/claim → SEEN → 3 FIX rounds → READY-but-todo → HELP7 block →
  engine RELEASE → READY → LANDED) with timestamps and the LANDED sha, the
  READY→LANDED latency or an honest bound, first-try vs FIX-rounds, then ≥5
  dated sources and a ranked fleet lesson (first = do first). Done-when:
  evidence table (row ids + timestamps + LANDED sha) with freeze times, ≥5
  dated sources, ranked conclusion, `git status` shows only this one studies
  file added, READY note carrying branch/sha + CHECK output. Brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave212-landing-1212.md`
  must be ≥5 (red pre-write: the file is absent, grep exits 2, measured this
  session).
- **BEST:** reuse-after-audit, research only the gap. Every piece already
  exists in-tree: the subject study itself (the landed artefact, carrying its
  own round-4 RELEASE note and the `00cf8fe`/`6844a1588` shas it re-verified),
  the round-3 resubmit measurement
  (`studies/fix-wave-triage-1210.md:167`), the HELP7 membership and triage
  ladder (`studies/git29-pool-health-blocked-row-triage-1212.md`,
  `studies/git50-pool-health-report-chain-1212.md:116-123`), the FILES-parser
  defect that manufactured the ground
  (`studies/files-section-acceptance-1210.md:110-127`), the coded gate
  (`superleader/land_gate.py:110-159`) and the note-kind parser
  (`superleader/ready_note.py`, `burst/supervisor.py:101-105`). The gap this
  file owns is the landing audit of the row that was predicted blocked at the
  cycle-168 freeze and actually landed 31 h later: its priced legs, its verdict
  as a 4-round (not first-try) landing, the wave's 148–154 s commit→note band
  on n=7 read-back rows, and the lesson that drain lag is blind to rounds.
- **DATA:** (G, measured this session) the 8 wave commits with shas and
  committer clocks (18:40:01Z–18:40:28Z); subject commit `318098e`
  parent `8b52837c9809`, child `6a6bcf5843c0`, 1 file +224/-0, ancestor of
  HEAD (`merge-base --is-ancestor` exit 0), blob `45697b54b0c0` identical at
  the commit and at HEAD (`git diff` on the path empty); row-id filing decodes
  for all 7 allocations; `git log -1 fe25a60`, `00cf8fe`, `6844a1588` -> all
  three unknown revisions in this clone (measured this session). (B, this
  row's fill7 brief) the wave window, the seven allocation LANDED seconds, the
  18:46:45Z probe OPEN=0, HELP7-released git28/git29/git21, scoped landed
  ≥928 cycle212. (D) stdlib `datetime` arithmetic, recomputed this session.
- **PLAN:** (1) stand-down slug check (done above); (2) tabulate the subject
  chain with a provenance tier per cell (brief-relayed / git-measured /
  derived / absent), never pooling clocks; (3) verify squash equivalence by
  ancestor + blob identity rather than trusting the brief's sha; (4) price the
  legs that have two clocks and bound the ones whose hub second is absent;
  (5) tabulate the wave cohort (7 allocations + 1 unallocated SL-E row) for
  lag, order concordance and row age; (6) rank the fleet lessons; (7) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and
  its output is recorded in Check.
- **DONE-10/10:** evidence table with row ids + timestamps + LANDED sha and
  freeze times; ≥5 dated sources inside age classes (`tools/
  study_freshness_check.py` exit 0, no STALE); ranked conclusion with a named
  winner (first = do first) and a measurable falsifier; `git status` shows
  only this one studies file added (the pre-existing `opencode.json` harness
  seat-config edit stays unstaged and uncommitted, per the in-tree precedent
  at `studies/fix-wave-triage-1210.md:6-13` and
  `studies/git29-pool-health-blocked-row-triage-1212.md:68-76`); full
  `python3 -m pytest -q` green with its last line recorded in Check.
  `tools/test_study_door.py` (the kit's FIRST-GO check) does not exist in this
  checkout — measured this session: `tools/` holds only
  `study_freshness_check.py` — so this note ships inside the deliverable, the
  form every landed study in this tree uses.

## Question

Seat git29's row `t_261211022213ee3517` carried 3 FIX rounds
(files-outside-FILES), sat in the round-3 READY-but-todo anomaly at
2026-12-11T03:56:36Z, was one of the 7 HELP-blocked rows from 2026-12-11T11:28Z,
was released by the engine at 2026-12-12T14:07Z (gitlead HELP7 109175, after
the SEAT-ALLOC-FILES lander fix), and landed at 2026-12-12T18:42:33Z — the
second flip of an 8-row wave in 27 s of commit clock that left the seat at
OPEN=0 by the 18:46:45Z probe. **What does this row's priced chain prove
about where the 26 h 39 m of its hold actually went, how long READY→LANDED
was, and can the wave's drain statistics tell a 4-round row from a first-try
one?**

One-sentence answer: **96 % of the row's life came after its last seat-side
commit — the round-3 resubmit at 2026-12-11T03:56:36Z preceded 139 557 s of
the 145 220 s from filing to land: a 26 h 39 m HELP hold, then a 4 h 33 m
release-to-commit turn whose FILES ground was a lander parser defect no seat
re-push could clear (`files_of` returns `['One']`/`['git29']`, measured) —
READY→LANDED is only boundable at ≤16 533 s because the hub READY instant is
in no clone, and the wave's commit→note band (148–154 s, n=7 read-back rows,
commit order = LANDED order on 21/21 pairs) is identical for the three ~40 h
HELP7-released rows and the four ~1 h first-try rows, so drain lag measures the
lander's sweep, never the row's quality.**

## Evidence boundary (read before the tables)

- **In this clone (G):** the landed subject study and its own RELEASE note;
  every wave commit with sha and committer clock; row-id filing decodes;
  ancestry/blob checks on the LANDED sha; the FILES-parser and gate code at
  the cited lines; the round-3 resubmit and HELP7 membership as measured by
  earlier sessions at `studies/fix-wave-triage-1210.md:167`,
  `tests/test_help_blocked_release_1210.py:133-135`,
  `studies/git50-pool-health-report-chain-1212.md:116-123`.
- **From this row's brief only (B):** the wave window 18:42:29Z–18:43:01Z and
  the seven allocation LANDED seconds; the 18:46:45Z probe OPEN=0 per seat;
  the HELP7-released labelling of git28/git29/git21; scoped landed ≥928
  (cycle212). `18:42:33` had 0 hits in `studies/*.md` in this clone before
  this write (measured this session), so no B clock is re-derived here.
- **Absent, never interpolated (n/p):** the row's SEEN, BURST/mirror, READY
  and LANDED hub instants, the verbatim HELP round/ground text, and the three
  pre-landing commits (`00cf8fe`, `fe25a60`, `6844a1588`) — all three
  revisions are unknown in this clone (measured this session), so their
  at-times are quoted from the studies that measured them at earlier HEADs,
  never from this one. No board export is committed in this tree
  (`.superleader/` is gitignored, the same absence recorded at
  `studies/help-hold-release-1210.md:35-43`).

## Evidence table — subject row chain (computed 2026-12-12 this session)

| # | Stamp / event | Time (UTC) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261211022213ee3517` | 2026-12-11T02:22:13Z | derived (row-id first 12 digits, `tests/test_fill23_claim_to_land_1210.py:147-149`); the fill24 wave filing is 02:21:42Z (cohort, B) | derived + brief |
| 2 | First attempt commit `00cf8fe` | 2026-12-11 (day only; second n/p) | quoted, not measurable — unknown revision in this clone | subject study `studies/ready-but-todo-anomaly-1210.md:19-20` (its own `git show --stat` note) |
| 3 | FIX rounds 1–3, lander ground "changed files outside the brief's FILES" | round-3 resubmit 2026-12-11T03:56:36Z; rounds 1–2 instants n/p | clone-measured at an earlier HEAD | `studies/fix-wave-triage-1210.md:167` (Table B: `fe25a60` 03:56:36 round-3 resubmit, "In HEAD? no" at that scan) |
| 4 | READY-but-todo anomaly (evidence class) at round 3 | 2026-12-11 03:56:36Z (same commit) | clone-measured | `studies/fix-wave-triage-1210.md:167,244-246`; `studies/ready-but-todo-anomaly-1210.md:22` |
| 5 | HELP-blocked (HELP7: git5/git13/git21/git28/git29/git41/git6) | 2026-12-11T11:28Z | hub note / brief-relayed | `studies/git50-pool-health-report-chain-1212.md:116-123`; `studies/git29-pool-health-blocked-row-triage-1212.md:125` |
| 6 | HELP-blocked snapshot naming git13/git28/git29 | 2026-12-11T04:12:41Z | in-tree test | `tests/test_help_blocked_release_1210.py:133-135` |
| 7 | Engine fix, SEAT-ALLOC-FILES commit `6844a1588` ("a blocked row never rides a train", `burst_lander.py:796`) | engine clock n/p; a sibling row's study dates the same fix 2026-12-11T14:07:35Z | quoted | `studies/ready-but-todo-anomaly-1210.md:25-26`; `studies/queue-drain-rate-1210.md:18` |
| 8 | Round-4 RELEASE (engine, gitlead HELP7 109175); row back to `todo` | 2026-12-12T14:07Z | quoted in the landed artefact | `studies/ready-but-todo-anomaly-1210.md:22-26` |
| 9 | READY (post-release, the one the lander acted on) | instant n/p in this clone | absent | hub note not in tree; `notes_of` drops `at` (`burst/supervisor.py:101-105`) |
| 10 | **Landed commit `318098ea7bf9070e1defe82cbe6daf5dd3c514f9`** | 2026-12-12T18:40:04Z (committer 13:40:04-05:00) | git-measured | `git show`: parent `8b52837c9809f4d505f058c10291fd3fd8c20991`, 1 file `studies/ready-but-todo-anomaly-1210.md` +224/-0 |
| 11 | LANDED (hub note) | 2026-12-12T18:42:33Z | hub note / brief-relayed | this row's brief, git29 allocation |
| 12 | Seat state after landing | OPEN=0 at probe 18:46:45Z | hub / brief-relayed | this row's brief, Intent |
| 13 | This fill7 replacement row filed | 2026-12-12T18:49:21Z | derived (row-id) | this row's own id `t_2612121849213f7154` |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed → round-3 resubmit (1→3) | 5 663 s (1 h 34 m 23 s) | derived → commit | measured, mixed clocks labelled |
| round-3 resubmit → HELP-blocked (3→5) | 27 084 s (7 h 31 m 24 s) | commit → hub note | measured |
| round-3 resubmit → landed commit (3→10) | 139 408 s (38 h 43 m 28 s) | commit → committer | measured |
| filed → landed commit (1→10) | 145 071 s (40 h 17 m 51 s) | derived → committer | measured; row age at commit |
| filed → LANDED note (1→11) | 145 220 s (40 h 20 m 20 s) | derived → hub note | measured |
| HELP-blocked → RELEASE (5→8) | 95 940 s (26 h 39 m 0 s) | hub note → quoted | measured on quoted inputs |
| RELEASE → landed commit (8→10) | 16 384 s (4 h 33 m 4 s) | quoted → committer | measured; the whole post-release turn |
| RELEASE → LANDED note (8→11) | 16 533 s (4 h 35 m 33 s) | quoted → hub note | measured |
| **commit → LANDED note (10→11)** | **149 s** | committer → hub note | **measured; the sweep lag** |
| LANDED note → probe (11→12) | 252 s (4 m 12 s) | hub note → hub probe | measured on brief inputs |
| probe → this replacement row (12→13) | 156 s | hub → derived | measured; the refill that ends the seat zero |
| READY → landed commit / READY → LANDED | unmeasurable point; **≤16 384 s / ≤16 533 s** from the RELEASE (the READY must postdate it) | hub instant absent | **bounded only** |
| HELP-blocked → landed commit (5→10) | 112 324 s (31 h 12 m 4 s) | hub note → committer | measured |

Share arithmetic (D, on the legs above): of the 40 h 20 m 20 s from filing to
land, the filed→round-3 leg is 5 663 s (3.9 %), round-3→HELP-block is
27 084 s (18.7 %), the HELP hold is 95 940 s (66.1 %) and the
release-to-LANDED turn is 16 533 s (11.4 %) — they sum exactly to the
145 220 s total (5 663 + 27 084 + 95 940 + 16 533, recomputed). The seat's
last own commit (round-3 resubmit 03:56:36Z) precedes 139 557 s of that total,
i.e. 96.1 % of the row's life is board-side after it; the builder-controllable
share is bounded by the 5 663 s pre-block leg plus whatever fraction of the
4 h 33 m turn was seat work.

## Wave cohort — the 8 commits that drained at 18:42:29Z–18:43:01Z (G commits, B notes)

| Pos | Seat | Row | Commit sha | Commit (UTC) | LANDED (B) | commit→note (D) | Filed (G decode) | Row age at land (D) |
|---|---|---|---|---|---|---|---|---|
| 1 | git4 | `t_261212174534a5c723` | `8b52837` | 18:40:01Z | 18:42:29Z | 148 s | 2026-12-12T17:45:34Z | 3 415 s (56 m 55 s) |
| **2** | **git29** | `t_261211022213ee3517` | **`318098e`** | **18:40:04Z** | **18:42:33Z** | **149 s** | 2026-12-11T02:22:13Z | **145 220 s (40 h 20 m 20 s)** |
| 3 | git28 | `t_2612110222117166a9` | `6a6bcf5` | 18:40:08Z | 18:42:37Z | 149 s | 2026-12-11T02:22:11Z | 145 226 s (40 h 20 m 26 s) |
| 4 | git27 | `t_261212170050cd2663` | `09fb0e6` | 18:40:11Z | 18:42:42Z | 151 s | 2026-12-12T17:00:50Z | 6 112 s (1 h 41 m 52 s) |
| 5 | git2 (SL-E, not an allocation) | `t_2612121745323d9890` | `b517aa8` | 18:40:13Z | n/p (no second in this brief) | n/p | 2026-12-12T17:45:32Z | n/p |
| 6 | git26 | `t_261212172211dbe073` | `705479b` | 18:40:17Z | 18:42:51Z | 154 s | 2026-12-12T17:22:11Z | 4 840 s (1 h 20 m 40 s) |
| 7 | git30 | `t_26121217341700229f` | `c5256c1` | 18:40:22Z | 18:42:56Z | 154 s | 2026-12-12T17:34:17Z | 4 119 s (1 h 8 m 39 s) |
| 8 | git21 | `t_261211022205d0d2a7` | `1e04f00` | 18:40:28Z | 18:43:01Z | 153 s | 2026-12-11T02:22:05Z | 145 256 s (40 h 20 m 56 s) |

Cohort arithmetic (D, recomputed this session, n=7 read-back rows):
commit span 27 s (18:40:01Z–18:40:28Z); LANDED-note span 32 s
(18:42:29Z–18:43:01Z); commit→note lags 148–154 s, spread 6 s, median 151 s,
mean 151.14 s; commit order equals LANDED order on **21/21 concordant pairs,
0 discordant**; row age at land spans 3 415 s → 145 256 s (**42.5×**) across
the same drain; the three HELP7-released rows (git29, git28, git21 — flip
positions 2, 3 and 8) all sat at ~40 h 20 m while the four same-day rows sat
at 56 m–1 h 42 m.

## Findings

F1. **96 % of the row's life came after its last seat-side commit, and the
ground was a lander parser defect, not seat work.** The row's three FIX rounds all quoted "changed files outside
the brief's FILES" (`studies/ready-but-todo-anomaly-1210.md:7-20`,
`studies/fix-wave-triage-1210.md:167`), and the defect behind that ground is
measured, not inferred: `files_of` returns `['One']` from the brief's prose
FILES paragraph and `['git29']` from a seat-prefixed allocation line, never
the allocated path (`studies/files-section-acceptance-1210.md:110-127`;
A5 defect). A builder cannot clear that by re-pushing — the same diff reads
as outside-FILES by construction (the round-3 resubmit `fe25a60` at
03:56:36Z is exactly that re-push). What released the row was the engine's
own fix, SEAT-ALLOC-FILES commit `6844a1588` ("a blocked row never rides a
train", `studies/ready-but-todo-anomaly-1210.md:25-26`), plus the gitlead
HELP7 decision at 2026-12-12T14:07Z. The 26 h 39 m hold (95 940 s) sits
between a board-side defect and its engine fix; the seat's own pre-block work
was bounded at 5 663 s. Round 3 of the predecessor's ranked ladder predicted
this release shape (engine DECIDED + one re-pass, no seat re-push —
`studies/git29-pool-health-blocked-row-triage-1212.md:222-229`,
`studies/help-release-outcomes-1210.md:22-33`), so the outcome confirms the
prediction with a 31 h delay.

F2. **Squash equivalence verified three ways; the sha in the brief is landed
content.** `318098e` sits on main's linear wave chain (parent `8b52837c9809`,
child `6a6bcf5843c0`), adds exactly one file (+224/-0), is an ancestor of HEAD
(`merge-base --is-ancestor` exit 0, measured this session), and its blob
`45697b54b0c08ee8b61b0c8845403de2aacd6c33` is identical at HEAD
(`git diff 318098e..HEAD` on `studies/ready-but-todo-anomaly-1210.md` empty).
The study at HEAD is byte-for-byte the study that landed — including its own
round-4 RELEASE note, which is the primary carrier for stamps 7–8 of the
evidence table. Any audit quoting a brief-relayed LANDED sha should run this
ancestor + blob-identity test before treating the sha as content
(`studies/git29-mirrorcohort-landing-1212.md`, F1, same rule).

F3. **READY→LANDED has no point value in this clone — only a bound.** The
READY the lander acted on posts after the 14:07Z RELEASE and before the
18:40:04Z commit, but its instant is a hub note no clone carries: `notes_of`
builds `{by, note}` and drops `at` (`burst/supervisor.py:101-105`), so even a
board consumer using that reader cannot recover it. Reporting a point
READY→LANDED for this row would invent a hub second; the honest statement is
≤16 533 s (RELEASE→LANDED note), with the 149 s commit→note split (F4) kept
separate. The predecessor `studies/git30-wave207-landing-1212.md` reaches the
same bound-only verdict for its row (≥196 s there) by the same absence.

F4. **The note clock trails the commit clock uniformly, by ~2.5 min per row.**
All 7 read-back rows drained at 148–154 s between committer clock and hub note
(median 151 s), with commit order equal to LANDED order on 21/21 pairs and
the note span (32 s) ≈ the commit span (27 s). So a READY→LANDED quoted on
the note clock carries a uniform ~2.5 min sweep offset per row — small against
this row's 40 h of life but systematic, and it must be split out before any
cross-wave latency comparison (the pooling trap at
`tests/test_fill23_claim_to_land_1210.py:140-144`).

F5. **Drain lag is blind to rounds, release history and row age.** The
subject row — 3 FIX rounds, a HELP hold, an engine release 4 h 33 m before its
commit — drained in 149 s, inside the same 148–154 s band as git4's first-try
row (148 s) and within 5 s of every other row in the wave, while its row age
was 42.5× the wave's youngest. Lag therefore measures the lander's sweep, not
the row: a per-row "how long did landing take" metric built on note-to-note
latency cannot rank seats or detect a FIX round, and treating the 4 h 33 m
release→commit turn as seat slowness mis-attributes a board-side hold to the
builder.

F6. **The seat zeroed 252 s after its own LANDED note and refilled 156 s
later.** LANDED note 18:42:33Z → probe 18:46:45Z OPEN=0 (252 s, B) → this
replacement row filed 2026-12-12T18:49:21Z (156 s, G decode) — the fill7
row that writes this study. Elapsed zero-duration is censored between the
note and the filing (no seat-level instant in between is in-tree), but the
probe freeze bounds the measured zero, exactly as the fill7 landed-update
precedent frames it (`studies/own-fill7-landed-update-1210.md:87-118`, cited
at `studies/git21-helpr-landing-1212.md`). At the cycle212 freeze the brief
reports scoped landed ≥928 and the seven seats restored to ≥1 open row each
(B, cited as census state — no transition into it is claimed here).

## Ranked fleet lessons (winner first = do first)

Weights, stated before scoring: holds the ground (0.30), measurable next
sweep (0.25), kills recurring rounds (0.20), cost/cheapness (0.15),
falsifiable (0.10). Scores 1–5, justified by F1–F6.

| Rank | Lesson | Ground | Meas. | Kills | Cost | Falsif. | Weighted | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Split at round 2 on a brief-shape ground; never spend a round-3 seat re-push on it.** A FILES ground whose parser returns `['One']`/`['git29']` is upstream of the seat (F1); route it to the engine/brief owner (DECIDED: engine-fix) at round 2 and stop re-pushing. Saves the 1 828 s post-wave gap plus the round-3 commit every wave. | 5 | 5 | 5 | 5 | 5 | **5.00** | Do first; one routing rule at the FIX reply |
| 2 | **Stamp `at` on every note and keep it through `notes_of`.** `burst/supervisor.py:101-105` drops the event `at`; LANDED notes carry `commit_at` beside `note_at` (F2/F4). Makes READY→commit and commit→note separable for every row and ends F3's bound-only legs. | 5 | 5 | 3 | 4 | 5 | **4.45** | One-field change at the two named sites; tie-broken to rank 2 |
| 3 | **Price the hold, not the drain: report blocked-until, released-at and row age beside every landing.** 66.1 % of this row's life was a board-side hold and a 42.5× row-age spread drained inside one 6 s lag band (F1/F5); a wave readout that prints only LANDED seconds mis-attributes all of it to the seat. | 5 | 4 | 4 | 5 | 4 | **4.45** | Three columns on the wave readout; ties L2, loses the tie-break |
| 4 | **Verify a brief-relayed LANDED sha (ancestor + blob identity) before quoting it as content** (F2). | 4 | 5 | 1 | 5 | 5 | **3.90** | Cheap check on every landing audit |
| 5 (REJECTED) | **Rank seats or rows by note-clock landing latency** (or by the 4 h 33 m release→commit turn). Refuted by F3/F5: the READY instant is absent, the note clock carries a uniform 148–154 s offset, and lag is invariant across a 42.5× row-age spread. | 1 | 1 | 0 | 5 | 1 | **1.40** | Do not publish; bounds + both clocks only |

Arithmetic (weights Ground 0.30, Meas. 0.25, Kills 0.20, Cost 0.15,
Falsif. 0.10): L1 = 1.50+1.25+1.00+0.75+0.50 = 5.00. L2 = 1.50+1.25+0.60+
0.60+0.50 = 4.45. L3 = 1.50+1.00+0.80+0.75+0.40 = 4.45. L4 = 1.20+1.25+0.20+
0.75+0.50 = 3.90. L5 = 0.30+0.25+0.00+0.75+0.10 = 1.40. L1 stands alone;
L2 and L3 tie at 4.45 and are broken to L2 because F3's bound-only READY
legs are what block ranking inside a row, while L3 is only a reporting
change — both land in the same sweep.

## First executable builder step (lesson rank 1, as its own row)

- At the FIX reply, classify the ground before re-pushing: run
  `superleader.files_disjoint.files_of` on the brief and, when it returns
  seat tokens or `['One']` rather than the allocated path, answer the round
  with `DECIDED: engine-fix - <measured files_of output>` plus the engine
  hand-off, and do not send a round-3 re-push of the same diff.
- Red first, then green: a test that replays this row's brief shape through
  `files_of` expecting `['One']`/`['git29']` (the A5 defect,
  `studies/files-section-acceptance-1210.md:110-127`) and asserting a new
  routing helper never reaches round 3 when the ground classifies as
  brief-shape (red: no such routing exists today); then the routing rule so
  the round-2 reply names the engine fix (green).
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **The row's hub instants (SEEN, READY, the verbatim HELP round/ground) are
  in no clone.** F3's READY→LANDED is a bound for that reason; any future
  point figure needs the hub notes or lesson rank 2's stamps.
- **`00cf8fe`, `fe25a60` and `6844a1588` are unknown revisions in this
  clone** (measured this session). Their at-times are quoted from the studies
  that measured them at earlier HEADs (`studies/fix-wave-triage-1210.md:167`,
  `studies/ready-but-todo-anomaly-1210.md:19-26`); this audit re-verified
  their absence, not their presence, and invents no second for them.
- **Two in-tree carriers date the engine fix differently**: the subject study
  quotes the RELEASE at 2026-12-12T14:07Z for this row
  (`studies/ready-but-todo-anomaly-1210.md:22`), while
  `studies/queue-drain-rate-1210.md:18` dates the same `6844a1588` engine fix
  2026-12-11T14:07:35Z for git13's row. Both are quoted as written, the
  discrepancy is flagged rather than resolved, and every interval built on the
  RELEASE is labelled with its quoted source.
- **Wave clocks are two clocks.** Commits are git committer times (measured);
  LANDED seconds are brief-supplied (B). Same-zone subtraction is guarded by
  stating both; order claims (21/21) survive any uniform skew, lag absolutes
  do not.
- **The LANDED note for git2's SL-E row is not in this brief**, so the wave's
  read-back n is 7 of 8 commits; the 8th is counted on the commit clock only.
- **This study changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing commits, notes and legs only.

## Sources

Reference date is the study date at the top of this file (2026-12-12). Age
classes per `tools/study_freshness_check.py`: tool sources within 60 days,
method sources within 2 years; proven arithmetic is flagged in prose and not
counted.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill7 brief — wave window 18:42:29Z–18:43:01Z (8 git rows), the seven allocation LANDED seconds, probe 18:46:45Z OPEN=0, HELP7-released git28/git29/git21, scoped landed ≥928 cycle212 | 2026-12-12 | row `t_2612121849213f7154` brief (git29 allocation) | tool (60d) | Evidence table stamps 11–12, wave cohort LANDED column, F6 |
| 2 | Landed subject study `ready-but-todo-anomaly-1210` (added by `318098e`) — round-4 RELEASE note 2026-12-12T14:07Z gitlead HELP7 109175, `00cf8fe` prior commit, SEAT-ALLOC-FILES `6844a1588`, live `files_of` measurement | 2026-12-12 | `studies/ready-but-todo-anomaly-1210.md:7-30` (blob `45697b54b0c0` identical at HEAD) | tool (60d) | Stamps 2, 7, 8; F1; F2 |
| 3 | FIX-wave triage — git29 round-3 resubmit `fe25a60` 03:56:36Z under the READY-but-todo anomaly; the 39-FIX wave 03:12:28Z–03:34:39Z; grounds that survive to round 3 | 2026-12-11 | `studies/fix-wave-triage-1210.md:167,190-200,244-246` | tool (60d) | Stamps 3–4; F1 |
| 4 | git29 blocked-row triage — the row's HELP state at the cycle-168 freeze, HELP7 membership, R1–R6 release ladder whose rank 3 predicted this landing | 2026-12-12 | `studies/git29-pool-health-blocked-row-triage-1212.md:116-141,222-233` | tool (60d) | Stamp 5; F1; ranked lesson 1 |
| 5 | HELP7 membership with per-row ids and blocked-since clock (git5/13/21/28/29/41/6 at 2026-12-11 11:28Z) | 2026-12-12 | `studies/git50-pool-health-report-chain-1212.md:116-123` | tool (60d) | Stamp 5; F1 |
| 6 | HELP-blocked snapshot naming git13/git28/git29 at the 2026-12-11T04:12:41Z freeze ("none of yours to re-push") | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | tool (60d) | Stamp 6; F1 |
| 7 | Engine-fix carrier for `6844a1588` — SEAT-ALLOC-FILES / "a blocked row never rides a train", and the sibling row's release clock 2026-12-11T14:07:35Z | 2026-12-12 | `studies/queue-drain-rate-1210.md:18` | tool (60d) | Stamp 7; Risks (dating discrepancy) |
| 8 | FILES-parser defect — `files_of` returns `['One']` / `['git29']`, never the allocated path (A5); the ground this row's 3 FIX rounds quoted | 2026-12-12 | `studies/files-section-acceptance-1210.md:110-127` | tool (60d) | F1; ranked lesson 1 |
| 9 | Coded gate — `decide()` lands the newest READY only with SEEN-before, no FIX after, sha prefix-matching head; HELP/DECIDED are prose the gate never reads | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | F1/F3; stamp 9's absence bound |
| 10 | Note readers — `ready_note` kinds READY/LANDED/SEEN/FIX; `notes_of` (`burst/supervisor.py:101-105`) drops the event `at` | 2026-12-10 | `superleader/ready_note.py:96-104`; `burst/supervisor.py:101-105` | tool (60d) | F3; ranked lesson 2 |
| 11 | Row-id filing encoding — first 12 digits as YYMMDDHHMMSS UTC | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-149` | tool (60d) | Stamps 1, 13; cohort filed column |
| 12 | HELP release precedent — engine DECIDED land 00:06:55Z → LANDED 00:17:08Z with zero seat re-pushes | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33` | tool (60d) | F1 (predicted vs actual release shape) |
| 13 | Git measurement this session — the 8 wave commits with shas/committer clocks, `318098e` parent/stat/ancestor/blob, row-id decodes, unknown-revision negatives for `00cf8fe`/`fe25a60`/`6844a1588` | 2026-12-12 | `git log`/`git show`/`git merge-base --is-ancestor`/`git rev-parse`, HEAD `6f0e39b` | tool (60d) | Every G cell; F2; Stand-down |

Thirteen dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Interval arithmetic (5 663 s, 27 084 s,
139 408 s, 145 071 s, 145 220 s, 95 940 s, 16 384 s, 16 533 s, 149 s, 252 s,
156 s, the 148–154 s band, 21/21 pairs, the 42.5× spread, the
66.1/18.7/3.9/11.4 % shares) was recomputed 2026-12-12 with stdlib `datetime`;
it is proven arithmetic on the labelled clocks above and is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave212-landing-1212.md` -> `59` (exit 0; ≥5 required; the
  checker sub-agent's earlier run on this file reported `57` before the last
  text edits, and `59` is the count on the committed file).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave212-landing-1212.md` -> `studies/git29-wave212-landing-1212.md:
  dated=22 oldest=2026-12-09 reference=2026-12-12` (exit 0, no STALE line;
  checker sub-agent run 2026-12-12).
- Stand-down (Done-when 0): slug absent and `git log --all` empty for it at
  build start (measured this session, above).
- Squash spot-check (measured this session): `318098ea7bf9` is an ancestor of
  HEAD; blob `45697b54b0c08ee8b61b0c8845403de2aacd6c33` identical at
  `318098ea7bf9` and HEAD; `git diff 318098e..HEAD` on
  `studies/ready-but-todo-anomaly-1210.md` empty.
- Negative spot-check (measured this session): `git log -1 fe25a60`,
  `git log -1 00cf8fe`, `git log -1 6844a1588` each report an unknown
  revision — the three pre-landing commits are quoted from their own
  carriers, never re-measured here.
- Arithmetic spot-check (stdlib `datetime`, recomputed this session): filing
  2026-12-11T02:22:13Z → commit 18:40:04Z = 145 071 s; commit → LANDED note
  18:42:33Z = 149 s; filing → LANDED = 145 220 s = 5 663 + 27 084 + 95 940 +
  16 533; cohort lags 148–154 s (n=7, median 151 s, mean 151.14 s); commit
  span 27 s vs note span 32 s; 21/21 order-concordant pairs.
- Scope: `git status --short` shows this new studies file plus the
  pre-existing `opencode.json` harness seat-config edit, which is left
  unstaged and out of the commit (in-tree precedent,
  `studies/fix-wave-triage-1210.md:6-13`).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 62.99s (0:01:02)` (exit 0; the checker sub-agent's earlier run on this
  branch reported `5093 passed, 4 skipped, 312 xfailed in 69.04s (0:01:09)`,
  and the line above is the final re-run after the last text edit; this row
  adds no code).

## FILES

studies/git29-wave212-landing-1212.md (new; this row's only file)

## READY

READY: branch `burst/t_2612121849213f7154`; the pushed head sha is the commit
carrying this file (`git log -1 --oneline` after committing), recorded on the
row note together with the CHECK and suite outputs above.