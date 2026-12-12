# Landed rate of the fill19 and fill27 cohorts at 2026-12-12T01:27:04Z — filed 46, board-flipped 8, git-landed 24

Study date: 2026-12-12
Seat: git19 · Row: t_261212012817bcac62 (SL-GOAL fill8, allocation git19) · Slug: `fill19-fill27-landed-rate-1212`

Freeze times: fill27 filings decoded 2026-12-12T00:45:17Z–00:46:02Z and fill19 filings
2026-12-12T00:48:23Z–00:48:53Z (landed-row ids; §Method); first git wave
2026-12-12T01:24:19Z–01:25:02Z; board flip window 2026-12-12T01:26:49Z–01:27:04Z (brief, B);
leader probe 2026-12-12T01:27:55Z (brief, B). Headline freeze for board counts is the flip-window
end, 2026-12-12T01:27:04Z, not the minute start (E3 shows why). Post-freeze commits to HEAD
`73d19559f212892c985e7a4aca96bf4cb9c04d9e` (committer 2026-12-12T01:52:47Z) are reconciliation
only and are never counted at the freeze.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; in-tree precedent
`studies/zero-seat-recovery-1210.md:13-17`). It is neither committed nor this row's work.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that file does not exist
in this checkout (verified 2026-12-12: `tools/` holds only `study_freshness_check.py`), so per
in-tree precedent (`studies/overnight-wave-accounting-1210.md:19-22`) the note ships inside
the deliverable:

- ASKS: one new file `studies/fill19-fill27-landed-rate-1212.md` answering the allocated
  question end to end — the landed rate of the fill19 and fill27 cohorts at 01:27Z on
  2026-12-12: filed vs landed vs still-open counts, from hub rows where the hub speaks and
  from this clone's git replay where it does not, with row ids + timestamps, >=5 dated
  sources inside their age thresholds, and a ranked conclusion whose first entry is the
  do-first rule. Done-when 0 (stand-down): checked 2026-12-12 — this slug was absent from
  `studies/` (164 entries, no `*fill19-fill27*`), so no sibling landing stands this row down.
- BEST: reuse-after-audit, then research only the gap. `studies/zero-seat-recovery-1210.md`
  (2026-12-12) already owns the fill19 roster (19 seats at the 2026-12-12T00:47Z census,
  its E2) and the two-gauge discipline; `studies/second-journey-update-1210.md:6-8`
  (2026-12-12) quotes the fill27 board title ("twenty-seven studies", cycle113); the
  two-clock method (git committer time kept apart from hub `done_at`, offset measured only
  where both clocks exist) is owned by `studies/overnight-wave-accounting-1210.md:99-104,125-139`
  (2026-12-12) and `studies/lander-wave-batching-1210.md:91-123` (2026-12-11). The gap only
  this file fills: the two cohorts' rates at the 01:27Z flip window, on both clocks at once.
- DATA: measured this run, 2026-12-12, in this clone at HEAD `73d1955…`: every `[fill19]` /
  `[fill27]` commit subject replayed (`git log --format='%H|%cI|%s'`), committer times
  converted from `-05:00` to UTC, filing instants decoded from row ids (first 12 digits
  YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147-149`). Brief-supplied (B):
  the 8-flip window 2026-12-12T01:26:49Z–01:27:04Z, the 01:27:55Z probe (OPEN=0 for the 8
  seats), four exact `done_at` values from sibling fill8 allocations (git33 01:26:53Z,
  git40 01:27:00Z, git45 01:27:02Z, git36 01:27:04Z), and the "~43 READY rows await verdicts"
  / HELP-blocked context. No board file exists in this clone (`.superleader/` absent, env
  `SUPERLEADER_BOARD_URL`/`SUPERLEADER_TOKEN` absent — checked 2026-12-12), so no per-row
  board status is recomputed here. All intervals are stdlib `datetime` arithmetic run this
  session. Thresholds: tool/model/api 60 days, method 2 years, at-threshold fresh
  (`tools/study_freshness_check.py:4-8`, 2026-12-10).
- PLAN: (1) stand-down check (done above); (2) fix both rosters from named sources (E1);
  (3) replay both cohorts' commits and count git-landed at the freeze (E2, E4); (4) tabulate
  the 8 board flips against their commits and measure the offset (E3); (5) reconcile with
  the post-freeze wave to HEAD without counting it at the freeze (E5); (6) ranked counting
  rules, winner first; (7) checker sub-agent re-runs the brief CHECK, freshness and the
  full suite. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill19-fill27-landed-rate-1212.md` >= 5;
  freshness check exit 0 at reference 2026-12-12; evidence tables carry row ids +
  timestamps (or artifact + at-time) with the clock named per row; filed/landed/still-open
  stated per cohort on both clocks; ranked recipe scores >=3 options with a named winner
  and first executable step; branch diff vs base lists only this file (harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with its
  last line on the READY note (branch/sha + CHECK output).

## Question

At 01:27Z on 2026-12-12, of the rows filed as fill19 (cycle114 replacements) and fill27
(cycle113 replacements), how many had landed and how many were still open — per cohort?
And which clock does "landed" mean: the supervisor's git commit, or the hub row's flip to
`done` by the burst_lander?

Out of scope: the grounds of the 7 HELP-blocked rows (git13/21/28/29/41/5/6, brief, B) and
git4's blocked READY row — evidence of board state only, not touched here; the other seven
fill8 studies own the flip-order, latency and per-seat timelines.

## Evidence boundary (read before the tables)

- **G (git, in this clone):** every cohort commit subject, row id, seat, sha and committer
  time in E2/E4/E5. Replay: `git log --format='%H|%cI|%s'`, committer `-05:00` converted to
  UTC (UTC = local + 5 h). Author time equals committer time on every row replayed (checked
  2026-12-12), so committer time is the land time here, not a rebase artefact.
- **B (brief-relayed hub):** the flip window, the probe, the four exact `done_at` values,
  the ~43-READY and HELP-blocked context. These exist only as this row's brief text; no
  board artefact in the clone carries them (`.gitignore` excludes `.superleader/`).
- **D (derived):** filing instants decoded from row-id digits (encoding validated
  2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-149`); rates and offsets are
  arithmetic on the labelled clocks above, run this session.
- **Never pooled:** a B `done_at` is never subtracted from a G commit time except in E3,
  where both clocks exist for the same row and the offset is the measurement.

## Method

Cohort membership = the `[fill19]` / `[fill27]` tag in the commit subject (the supervisor's
own tag, read from the subject the way `studies/lander-wave-batching-1210.md:108-112`
reads composition). Filed count is fixed independently of lands (E1), so a row that never
lands still counts in its denominator. "Landed at the freeze" is then counted twice, once
per clock: **git-landed** = a cohort commit with committer time <= 2026-12-12T01:27:04Z;
**board-flipped** = a cohort row the brief names as flipped to `done` inside
2026-12-12T01:26:49Z–01:27:04Z. Still-open on a clock = filed − landed on that clock.

## Evidence

### E1 — Filed rosters (the denominators)

| Cohort | Filed | Source | Seats |
|---|---|---|---|
| fill19 (cycle114 replacements) | **19** | Census freeze 2026-12-12T00:47Z, 19 seats at zero open, roster counted from the brief allocation list (`studies/zero-seat-recovery-1210.md:116-117`, B) | git1, git2, git4, git5, git7, git8, git10, git11, git12, git13, git14, git16, git17, git18, git35, git37, git41, git43, git46 |
| fill27 (cycle113 replacements) | **27** | Board goal title quoted from a fill27 brief: "twenty-seven studies for wave-landed seats" (`studies/second-journey-update-1210.md:6-8`, B) | git19–git34, git36, git38, git39, git40, git42, git44, git45, git47, git48, git49, git50 (E4/E5 row ids; G) |

The two rosters are disjoint and together cover 46 of the 50 seats; the other four
(git3, git6, git9, git15) carried SL-letter/CHECK and planner rows in the same waves
(git6 SL-X CHECK commit 2026-12-12T01:24:34Z, git3 SL-E CHECK 2026-12-12T01:40:12Z,
git9 SL-PLAN r27 C D 2026-12-12T01:39:23Z — G; git15 no commit in the window, G).
Honest limit: three fill19 seats (git5, git14, git41) have no row id and no commit anywhere
in this clone even at HEAD (E5); git14's fill19 allocation is corroborated in-tree
(`studies/own-last-wave-update-1210.md:107`, B) and git5/git41 appear as HELP-blocked
siblings in the fill19 brief (`studies/own-help-blocked-update-1210.md:186`, B), but their
fill19 row ids are **not recorded** here, not invented.

### E2 — Headline counts at the freeze, on both clocks (2026-12-12T01:27:04Z)

| Cohort | Filed | Board-flipped (B window) | Board still-open | Git-landed (G, <= freeze) | Git still-unlanded | Git rate | Board rate |
|---|---|---|---|---|---|---|---|
| fill19 | 19 | **3** (15.8%) | 16 | **9** (47.4%) | 10 | 9/19 | 3/19 |
| fill27 | 27 | **5** (18.5%) | 22 | **15** (55.6%) | 12 | 15/27 | 5/27 |
| **Total** | **46** | **8** (17.4%) | 38 | **24** (52.2%) | 22 | 24/46 | 8/46 |

Arithmetic, checked this run: 3/19 = 0.15789…, 5/27 = 0.18518…, 8/46 = 0.17391…;
9/19 = 0.47368…, 15/27 = 0.55555…, 24/46 = 0.52173…. The 16-row gap between the clocks
(24 git-landed − 8 board-flipped) is the flip lag still in flight at the freeze (E3):
the first wave's commits are 01:24:19Z–01:25:02Z, the named flips 01:26:49Z–01:27:04Z.

### E3 — The 8 board flips: exactly the first 8 cohort commits, lag 151–154 s where exact

| # | Seat | Cohort | Row | Git commit (G, UTC) | Board `done_at` (B, UTC) | Offset (D) |
|---|---|---|---|---|---|---|
| 1 | git17 | fill19 | `t_2612120048438fb181` | 2026-12-12T01:24:19Z | in 01:26:49–01:27:04Z window | — (window only) |
| 2 | git18 | fill19 | `t_261212004844302b49` | 2026-12-12T01:24:20Z | in window | — |
| 3 | git33 | fill27 | `t_261212004542fdf6f1` | 2026-12-12T01:24:22Z | 2026-12-12T01:26:53Z | 151 s |
| 4 | git19 | fill27 | `t_261212004517a5e9ee` | 2026-12-12T01:24:23Z | in window | — |
| 5 | git11 | fill19 | `t_26121200483517abc1` | 2026-12-12T01:24:25Z | in window | — |
| 6 | git40 | fill27 | `t_26121200455130177c` | 2026-12-12T01:24:27Z | 2026-12-12T01:27:00Z | 153 s |
| 7 | git45 | fill27 | `t_261212004555016386` | 2026-12-12T01:24:28Z | 2026-12-12T01:27:02Z | 154 s |
| 8 | git36 | fill27 | `t_261212004546ab6b18` | 2026-12-12T01:24:30Z | 2026-12-12T01:27:04Z | 154 s |

Offsets run this session (stdlib `datetime`): 151, 153, 154, 154 s (n=4, all in E3's
exact rows) — the same band as the earlier measured window (107–141 s, n=4,
`studies/overnight-wave-accounting-1210.md:127-134`), shifted up by ~13–47 s. The 8
flipped rows are, in commit order, the first 8 cohort commits of the wave — the next
cohort commit is git35 (fill19) at 01:24:32Z (G) — so the lander worked this queue in
commit order and had reached row 8 of 24 by the window end. Leader probe 01:27:55Z:
OPEN=0 for each of the 8 seats (B), consistent with their cohort row flipped and no other
open row on those seats at that minute.

Minute-precision warning: at the exact second 2026-12-12T01:27:00Z the board count is
only bounded 2–6 (git33 01:26:53Z and git40 01:27:00Z are certainly in; git45/git36 are
certainly out; git17/git18/git19/git11 are window-only). "At 01:27Z" therefore names the
window end (01:27:04Z, count 8) in this file, and any minute-stamped rate inside a
seconds-wide flip window inherits this bound.

### E4 — Git first wave at the freeze: 24 cohort commits (9 fill19 + 15 fill27)

Filed = row-id decoded (D); commit = G (UTC). Durations filed→commit: fill19 2136–2165 s
(mean 2153.4 s over the 9), fill27 2313–2382 s (mean 2337.9 s over the 15) — computed
this run.

fill19 (9):

| Seat | Row | Filed (D) | Commit (G, UTC) | Sha |
|---|---|---|---|---|
| git17 | `t_2612120048438fb181` | 2026-12-12T00:48:43Z | 2026-12-12T01:24:19Z | `16ffac01603f` |
| git18 | `t_261212004844302b49` | 2026-12-12T00:48:44Z | 2026-12-12T01:24:20Z | `eab287b00404` |
| git11 | `t_26121200483517abc1` | 2026-12-12T00:48:35Z | 2026-12-12T01:24:25Z | `fee5bf2763ba` |
| git35 | `t_261212004846a5a99e` | 2026-12-12T00:48:46Z | 2026-12-12T01:24:32Z | `41db765e3c91` |
| git13 | `t_2612120048385ea68d` | 2026-12-12T00:48:38Z | 2026-12-12T01:24:41Z | `8bb554918769` |
| git37 | `t_261212004848a8f008` | 2026-12-12T00:48:48Z | 2026-12-12T01:24:43Z | `293b3fce8e29` |
| git16 | `t_261212004841fa3315` | 2026-12-12T00:48:41Z | 2026-12-12T01:24:46Z | `2551481b1607` |
| git43 | `t_261212004851832a99` | 2026-12-12T00:48:51Z | 2026-12-12T01:24:56Z | `54897199bf1f` |
| git46 | `t_2612120048533b5001` | 2026-12-12T00:48:53Z | 2026-12-12T01:24:58Z | `80781df55c04` |

fill27 (15):

| Seat | Row | Filed (D) | Commit (G, UTC) | Sha |
|---|---|---|---|---|
| git33 | `t_261212004542fdf6f1` | 2026-12-12T00:45:42Z | 2026-12-12T01:24:22Z | `299c8c6af39f` |
| git19 | `t_261212004517a5e9ee` | 2026-12-12T00:45:17Z | 2026-12-12T01:24:23Z | `13c56eb89405` |
| git40 | `t_26121200455130177c` | 2026-12-12T00:45:51Z | 2026-12-12T01:24:27Z | `4595c56ec63c` |
| git45 | `t_261212004555016386` | 2026-12-12T00:45:55Z | 2026-12-12T01:24:28Z | `44b56b0eac08` |
| git36 | `t_261212004546ab6b18` | 2026-12-12T00:45:46Z | 2026-12-12T01:24:30Z | `4eaeb16a6e01` |
| git39 | `t_261212004549cf078a` | 2026-12-12T00:45:49Z | 2026-12-12T01:24:36Z | `fc25496fb384` |
| git31 | `t_261212004539ea6ef2` | 2026-12-12T00:45:39Z | 2026-12-12T01:24:37Z | `6f9253ff114b` |
| git32 | `t_261212004541282886` | 2026-12-12T00:45:41Z | 2026-12-12T01:24:39Z | `6ba8b74e1a29` |
| git34 | `t_2612120045443406d3` | 2026-12-12T00:45:44Z | 2026-12-12T01:24:44Z | `176e4e37860c` |
| git47 | `t_26121200455749ec04` | 2026-12-12T00:45:57Z | 2026-12-12T01:24:49Z | `9f25d892bed1` |
| git48 | `t_261212004558c9c3ac` | 2026-12-12T00:45:58Z | 2026-12-12T01:24:50Z | `771202bbb101` |
| git42 | `t_26121200455208fc78` | 2026-12-12T00:45:52Z | 2026-12-12T01:24:52Z | `e00a22b69fec` |
| git20 | `t_261212004519d7cb35` | 2026-12-12T00:45:19Z | 2026-12-12T01:24:54Z | `1cd0c6c91f87` |
| git44 | `t_261212004554938d9e` | 2026-12-12T00:45:54Z | 2026-12-12T01:25:00Z | `8e318fc6ba29` |
| git21 | `t_26121200452052bd22` | 2026-12-12T00:45:20Z | 2026-12-12T01:25:02Z | `6987594614b6` |

One non-cohort commit rides inside the same seconds (git6 SL-X CHECK
`t_26121121524521ea6a`, 2026-12-12T01:24:34Z, G): counting commits instead of cohort
subjects would inflate the wave by 1 (25 vs 24).

### E5 — Post-freeze reconciliation (not counted at the freeze; clone to HEAD 01:52:47Z)

The next supervisor batch, 2026-12-12T01:39:25Z–01:40:14Z, lands 19 more cohort rows
(G): fill19 — git2 `t_261212004825b55676` 01:39:33Z, git12 `t_26121200483698e2e4`
01:39:48Z, git1 `t_2612120048236faaa1` 01:39:50Z, git7 `t_26121200483046f401` 01:39:54Z,
git10 `t_261212004833238e5f` 01:40:09Z, git4 `t_2612120048278985d0` 01:40:11Z,
git8 `t_2612120048317a3112` 01:40:14Z; fill27 — git49 `t_26121200460082ac25` 01:39:25Z,
git38 `t_2612120045479e722b` 01:39:27Z, git22 `t_261212004522a56b25` 01:39:30Z,
git28 `t_261212004534edfc3a` 01:39:36Z, git27 `t_261212004532878223` 01:39:39Z,
git25 `t_2612120045285e5d92` 01:39:41Z, git26 `t_261212004530ec9689` 01:39:45Z,
git23 `t_2612120045246746fb` 01:39:52Z, git50 `t_26121200460258dbd4` 01:39:56Z,
git24 `t_26121200452639ad78` 01:39:58Z, git30 `t_2612120045381a6e6a` 01:40:00Z,
git29 `t_261212004536987739` 01:40:07Z.

Cumulative git-landed by HEAD: fill19 16/19 (84.2%), fill27 27/27 (100%), total 43/46
(93.5%). The 3 never-landed fill19 seats at HEAD are git5, git14, git41 (E1): no commit
for those seats after 2026-12-12T00:40Z in this clone (G, checked this run). Their board
state at the freeze (READY awaiting a verdict vs HELP-blocked vs untagged) is not in
this clone and is not guessed; the brief's "~43 READY rows still await lander verdicts
(01:03–01:11Z READYs)" (B) is a board-wide count, not a cohort count, and is not
reconciled against 38 cohort board-still-open here.

### E6 — Context clocks (B, brief only)

| Event | Clock (UTC) | Source |
|---|---|---|
| fill27 filings (decoded, D) | 2026-12-12T00:45:17Z–00:46:02Z | E4/E5 row ids |
| fill19 filings (decoded, D) | 2026-12-12T00:48:23Z–00:48:53Z (16 landed row ids) | E4/E5 row ids |
| READY wave for the cohort (brief) | 2026-12-12T01:03Z–01:11Z | B: this row's brief, Other open rows |
| First git wave | 2026-12-12T01:24:19Z–01:25:02Z | G: E4 |
| Board flip window (8 rows) | 2026-12-12T01:26:49Z–01:27:04Z | B: this row's brief, Intent + allocations |
| Leader probe OPEN=0 (8 seats) | 2026-12-12T01:27:55Z | B: this row's brief, Intent |
| Second git wave (19 cohort rows) | 2026-12-12T01:39:25Z–01:40:14Z | G: E5 (post-freeze) |

## Findings

- F1. **The headline rate depends on the clock by 16 rows (34.8 points).** At the freeze
  the cohorts are 52.2% landed on the git clock (24/46) and 17.4% flipped on the board
  clock (8/46) (E2). A single-number "landed rate at 01:27Z" without its clock named is
  wrong by one of those two amounts, whichever number it picks.
- F2. **The lander had worked 8 of the 24 git-landed rows by the window end.** The 8 flips
  are the first 8 cohort commits in order (E3); the remaining 16 first-wave rows were
  git-landed but board-open at 01:27:04Z. Flip lag where measurable is 151–154 s (n=4),
  against inter-commit gaps of 1–9 s (E4) — the board reading trails the git wave by
  roughly the whole wave's width plus ~2.5 min.
- F3. **fill27 landed faster than fill19 on both clocks.** Board: 5/27 (18.5%) vs 3/19
  (15.8%); git: 15/27 (55.6%) vs 9/19 (47.4%) (E2). The filing gap explains part of it —
  fill27 filed 00:45:17–00:46:02Z, fill19 00:48:23–00:48:53Z (D), ≈3 min earlier for a
  same-shaped wave — but the flip queue consumed commits in global time order (E3 mixes
  both cohorts in its first 8), so the earlier-filed cohort is over-represented in the
  flipped prefix by construction, not necessarily by lander preference.
- F4. **"Still-open at 01:27Z" is 38 on the board and 22 on git — and 3 at HEAD.**
  Board still-open = 46 − 8; git still-unlanded = 46 − 24; by HEAD (01:52:47Z) the
  second wave leaves only git5/git14/git41 unlanded in git (43/46 = 93.5%, E5). Any
  refill decision taken at 01:27:55Z from the git count alone would have treated 16
  board-open rows as done; taken from the board count alone it would have refilled
  seats whose commits were already in.
- F5. **Minute freezes inside a flip window are bounds, not counts.** At exactly
  01:27:00Z the board tally is 2–6, at 01:27:04Z it is 8 (E3). Cohort rates quoted to a
  minute inside a seconds-wide wave need the window-end second stated, or a range.
- F6. **Honest negatives.** (a) git5/git14/git41 fill19 row ids and board states are not
  in this clone (E1/E5) — filed=19 rests on the brief roster (B), refuted by nothing in
  clone but also not row-id-verified for those three seats. (b) Board flip instants for
  the first-wave rows beyond the named 8 are not in the brief or clone; their flips
  between 01:27:04Z and the second wave are unmeasured here, never interpolated from the
  151–154 s band. (c) No board read was possible this run (no board URL/token env, no
  `.superleader/`), so every board count above is brief-relayed, labelled B throughout.

## Ranked counting rules (scored; winner first)

Criteria (1–5, 5 best): **C1** accuracy (both clocks' counts correct at the freeze) ·
**C2** clock discipline (no pooled clocks, no minute-boundary invention) · **C3** auditability
(row ids + freeze second on every count) · **C4** cost/risk (works from a clone + brief today;
no new board dependency).

| Rank | Rule | C1 (.35) | C2 (.25) | C3 (.20) | C4 (.20) | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Three named counts, two clocks: filed (roster source named) / git-landed (commit replay) / board-flipped (hub window), each with its freeze second; still-open stated per clock | 5 | 5 | 5 | 4 | **4.80** |
| 2 | B. Board-only count at the window-end second (hub `done_at` <= freeze) | 4 | 4 | 5 | 2 | 3.80 |
| 3 | C. Git-only count, labelled "git-landed", never "done" | 3 | 3 | 4 | 5 | 3.60 |
| 4 (REJECTED) | D. One rate from whichever clock is handy, freeze at the minute | 2 | 1 | 2 | 5 | 2.35 |

Arithmetic, checked: A = 1.75+1.25+1.0+0.8 = 4.80; B = 1.4+1.0+1.0+0.4 = 3.80;
C = 1.05+0.75+0.8+1.0 = 3.60; D = 0.7+0.25+0.4+1.0 = 2.35.

**Winner: rule A.** It is the only rule that survives F1/F2: at this freeze the two
landed counts differ by 16 rows, and only naming both stops a refill or a rate claim
from silently picking the wrong one (F4). B is the correct hub-side number but cannot be
produced from this clone (F6c) and needs the window-end second or it degrades to F5's
range. C is honest if labelled, but as a board statement it overstates done by 16 at
this freeze. D is rejected: it is exactly the pooling error F1 measures.

### Winner recipe (first step first)

1. **State filed with its roster source.** fill27: board title count (27); fill19: census
   roster (19) — and name any roster seat with no row id in evidence (git5/git14/git41).
2. **Replay git for the git count.** Cohort subjects only (`[fill19]`/`[fill27]`), committer
   times to UTC, freeze second stated; non-cohort commits in the wave (git6, E4) excluded
   by subject, not by time.
3. **Take the board count from the hub window, at its end second.** Count flips with
   `done_at` <= window-end; if only a minute is stamped, report the bound (F5), not a point.
4. **Report still-open per clock** (filed − landed, each clock), so a refill decision sees
   both "committed but board-open" (16 here) and "not yet committed" (22 here) seats.

### First executable step (this cycle, no new code)

At the next cohort freeze the lead posts one census note with the four numbers per cohort —
filed (roster source), git-landed (replay range), board-flipped (window + end second),
still-open per clock — and the red/green check is mechanical: any rate whose two landed
counts differ while only one clock is named fails the note by its own stamps. The live
replay that replaces this file's brief-relayed board count is `Board.rows()`
(`superleader/board.py:335-358`) read at the freeze second, exported via
`superleader/board_transfer.py:139-167` when board access exists.

## Sources

Reference date: the `Study date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; method sources within 2 years; proven math flagged any age is
not used and not counted.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill8 brief — flip window 01:26:49–01:27:04Z, probe 01:27:55Z, allocation `done_at` for git33/git36/git40/git45, READY/HELP context | 2026-12-12 | row `t_261212012817bcac62` brief (hub, quoted in E3/E6) | tool (60d) | Every B-labelled board clock |
| S2 | tool: zero-seat recovery study — fill19 roster of 19 seats at the 2026-12-12T00:47Z census | 2026-12-12 | `studies/zero-seat-recovery-1210.md:1-7,116-117` | tool (60d) | E1 fill19 denominator |
| S3 | tool: second-journey update study — fill27 board title "twenty-seven studies" (cycle113) | 2026-12-12 | `studies/second-journey-update-1210.md:6-8` | tool (60d) | E1 fill27 denominator |
| S4 | tool: overnight wave accounting study — two-clock offset method, measured 107–141 s band | 2026-12-12 | `studies/overnight-wave-accounting-1210.md:99-104,123-139` | tool (60d) | Method; E3 offset band |
| S5 | method: lander wave batching study — committer-cluster replay, subject-prefix composition, hub clock kept apart | 2026-12-11 | `studies/lander-wave-batching-1210.md:91-123` | method (2y) | Method; E4 replay shape |
| S6 | tool: fill23 claim-to-land carrier — row-id filing encoding (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-149` | tool (60d) | Every D filing instant |
| S7 | tool: this clone's git history at HEAD `73d1955…` — all `[fill19]`/`[fill27]` commits, subjects, shas, committer times | 2026-12-12 | `git log --format='%H|%cI|%s'` replayed 2026-12-12 | tool (60d) | E2/E4/E5 git counts |
| S8 | tool: freshness spec — dated-source rule, 60-day tool / 2-year method thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8` | tool (60d) | Source classes; CHECK |

Dated sources inside their class: S1–S8 = 8 sources (≥5 required; S1–S4 and S7 dated
2026-12-12, S5 2026-12-11, S6 and S8 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill19-fill27-landed-rate-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/fill19-fill27-landed-rate-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/fill19-fill27-landed-rate-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## FILES

studies/fill19-fill27-landed-rate-1212.md (new, this file only)
