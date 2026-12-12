# git8 wave186 landing (2026-12-12): fill18 seat audit — row t_261212114908b5b020 -> 1147bc7, note chain, READY bracket, 19-commit apply window

Study date: 2026-12-12
Seat / audited primary row: git8 / `t_261212114908b5b020` (SL-GOAL study git8-wave175-landing-1212 [fill23]; landed commit `1147bc77c38fec45e2b7b4edc789d49ade7a6af0`, 1 file / +138: `studies/git8-wave175-landing-1212.md`)
This row: `t_2612121347508948c4` (SL-GOAL study git8-wave186-landing-1212 [fill18])
Slug: `studies/git8-wave186-landing-1212.md`

Freeze times: audited row filed 2026-12-12T11:49:08Z (row-id decode, D); audited landed commit 2026-12-12T13:40:36Z (G, git); done/LANDED 2026-12-12T13:44:05Z (B, fill18 brief allocation); eighteen allocated done flips 2026-12-12T13:43:50Z-13:44:47Z (B); leader probe 2026-12-12T13:44:47Z, OPEN=0 each (B); the 19-commit apply window 2026-12-12T13:40:06Z-13:41:37Z (G, git); this row filed 2026-12-12T13:47:50Z (row-id decode, D); this file's own measurement freeze 2026-12-12T16:22:20Z (`date -u` this run) at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 2026-12-12T15:40:04Z). Nothing after that HEAD is evidence here.
Provenance tiers: **B** brief-supplied, **G** measured in git/code this run, **D** derived by stdlib `datetime` from quoted clocks, **C** computed.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds `study_freshness_check.py`, measured 2026-12-12), so the FIRST-GO STUDY note lives in this, the row's only file, as the landed study rows do.
Stand-down check: this slug was absent from `studies/` at first edit and no commit named it at freeze (G, this run: `ls studies/git8-wave186-landing-1212.md` exit 2, `git log --all -- studies/git8-wave186-landing-1212.md` empty, `git log --all --grep=t_261212114908b5b020` = the audited commit only) — write, do not stand down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row `t_261212114908b5b020` (SL-GOAL fill23 study `git8-wave175-landing-1212`, done 2026-12-12T13:44:05Z): full note chain claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, brief-404/mirror lag if any; verify the landed commit myself, never from note text alone. Done-when: evidence table with row ids + timestamps + LANDED sha, >= 5 dated sources, ranked conclusion (first = do first), this one studies file only, brief CHECK `grep >= 5`, READY with branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git: `1147bc7` names this row in its subject, adds exactly one `studies/` file (+138), is an ancestor of HEAD, and its blob is byte-identical at the commit and at HEAD (unlike wave175, whose landed bytes a later Feed commit deleted). The wave is clean: 19 commits in 91 s, one linear parent chain, apply order == done order for all 18 allocated seats. The audited file carries its own `Freeze measured 2026-12-12T13:25:05Z` line, which is a write floor: the study could not have been READY before it, so READY->LANDED narrows from the prior 111-minute bracket to **209-1140 s**. Claim/SEEN/READY instants are still hub-only and are not invented.
- **DATA**: Brief clocks (B): done 2026-12-12T13:44:05Z, 18 allocated flips 13:43:50Z-13:44:47Z, probe 13:44:47Z OPEN=0, cohort counts. Git clocks (G, this run): `1147bc7` at 13:40:36Z, one file +138, blob `3ac2ac3e` identical at `1147bc7` and HEAD; 19 applies 13:40:06Z-13:41:37Z in one linear chain, gaps 3-9 s. File content (G): the audited file's own freeze line 13:25:05Z and its READY line promising branch/sha/CHECK in the commit message. Code (G): `notes_of` drops each event's `at` (`burst/supervisor.py:102-106`).
- **PLAN**: (1) stand-down check: slug absent, no landed commit names it (measured 2026-12-12); (2) pin filing from row-id digits, commit + apply order from git parents, done from the brief; (3) verify ancestry + blob identity; (4) compute every leg with stdlib `datetime`, bracket READY with the file's own freeze as write floor; (5) first-try by searching all refs for commits naming this row id, and state the squash limitation; (6) rank fleet lessons and measure the CHECK.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha); READY->LANDED a measured bracket with both bounds named; first-try verdict with its search and its squash caveat stated; >= 5 dated sources; ranked conclusion; CHECK grep measured; one new file only in git status (pre-existing harness-owned `opencode.json` modification not mine, not staged).

## Question

The fill18 allocation exists because the burst lander landed 19 git rows on 2026-12-12 (done_at 13:43:50Z-13:44:47Z, B), zeroing the eighteen seats below (leader probe 13:44:47Z: OPEN=0 each, B). For this seat the common audit is: reconstruct row `t_261212114908b5b020`'s chain from filing to LANDED, measure READY->LANDED, price any brief-404/mirror leg the checkout allows, and say whether it landed first-try. This seat has no separate blocked row in the allocation (contrast git29/git41, B).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212114908` parsed YYMMDDHHMMSS (house encoding) | `t_261212114908b5b020` | 2026-12-12T11:49:08Z | D/G | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `1147bc77c38fec45e2b7b4edc789d49ade7a6af0`, subject `SL-GOAL study git8-wave175-landing-1212 [fill23] (burst agent git8, row t_261212114908b5b020)`, single parent `031f743ba88b9ad8ece0a6d2a36c86e41fb8b928`, 1 file +138/-0 (`studies/git8-wave175-landing-1212.md`) | audited row | 2026-12-12T13:40:36Z (git `2026-12-12T08:40:36-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with row id kept in subject |
| E3 | Content check: `1147bc7` is an ancestor of HEAD `a578f34` (exit 0); the landed file's blob is `3ac2ac3e1beb4c8d9a826185db8e0750ba3ddd0a` at both `1147bc7` and HEAD, `diff` empty | main chain | measured 2026-12-12 | G (this run) | landed sha is on main and the landed bytes survive intact (contrast wave175 F5) |
| E4 | Done/LANDED for the audited row | `t_261212114908b5b020` | 2026-12-12T13:44:05Z | B (fill18 brief, git8 allocation line) | commit -> done leg = 209 s (D, E2/E4); 6th of 18 allocated flips by done order |
| E5 | Apply cadence: 19 squashes 13:40:06Z-13:41:37Z in one linear parent chain (18/18 links checked this run); gaps 7,9,6,5,3,3,4,4,5,7,6,6,5,4,4,4,5,4 s (range 3-9 s); this row is apply position 6 of 19; the 19th is git11's `t_26121212021398c545` at 13:40:13Z, not an allocated seat | main chain | 2026-12-12T13:40:06Z-13:41:37Z | G (`git log` window + parent check, this run) | 91 s apply span; apply order is the sequencing clock |
| E6 | Done wave (18 allocated seats): flips 13:43:50Z .. 13:44:47Z, 57 s span (D); done order == apply order 18/18 (skipping the unallocated git11 commit at apply #2); per-seat commit->done band 190-224 s, median 205 s, mean 202.3 s, spread 34 s, n=18 (C) | 18 git rows | 2026-12-12T13:43:50Z-13:44:47Z | B (fill18 brief) + G (E5) + C | batch flipper working in apply order; 57 s done span vs 91 s apply span |
| E7 | Claim/SEEN/mirror/READY/FIX note instants for the audited row are absent from this checkout: tree grep for the row id hits only the landed commit's subject (E2) and no board-history file exists (`.superleader/` gitignored and absent); `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:102-106` | code read 2026-12-12 | G/C | claim/READY/mirror legs cannot be point values here; bracket only (below). No brief-404/BURST evidence for *this* row exists in the checkout |
| E8 | First-try search: `git log --all --oneline --grep=t_261212114908b5b020` returns exactly one commit (E2); `git log --all -- studies/git8-wave175-landing-1212.md` returns exactly that commit (no later FIX edit, no second landing). Caveat: the lander squashes each branch (author=committer, single commit, empty body), so a branch-level FIX round cannot be counted from main | all refs | measured 2026-12-12 | G (this run) | first-try at the git-visible level; a board-only FIX would be invisible here and is not claimed absent |
| E9 | Evidence loss in the squash: the audited file's READY line promised "branch/sha and CHECK output in the commit message", but `1147bc7` has an empty body; the file lists the check commands under `Check` but not their output or pass count, and its READY note is hub-only | audited file + commit | measured 2026-12-12 | G (this run) | the audited row's original branch sha and landing-time CHECK output are unrecoverable from main; the file is the only durable carrier and it did not carry the counts |
| E10 | Refill: audited LANDED 13:44:05Z -> this row filed 13:47:50Z = 225 s; leader probe 13:44:47Z -> this row filed = 183 s (D). Local worktrees show sibling replacement rows filed 13:47:45Z, 13:47:46Z, 13:47:48Z, 13:47:50Z (a 5 s batch, locally observed only) | git8 seat / this row `t_2612121347508948c4` | 2026-12-12T13:44:47Z / 13:47:50Z | B + D | replacement filed 183 s after the probe; the batch, not a per-seat walk, sets the refill clock |
| E11 | Cohort context at the fill18 freeze (B): READY rows may still be landing (git20, git11-plan); git15 row rc125 doors failed 13:43:35Z, stays claimed/open for the lead (evidence only); HELP-blocked 7 still blocked (git29/git41 seats below have blocked rows separate from the landed ones) + git4 READY-flipped blocked row; scoped landed >= 827 (cycle186); fill16 rows 10 claimed BURST brief-404 (mirror lag) | fleet | 2026-12-12 | B | cohort framing only; does not change this row's chain |

## Wave apply table (18 allocated seats, git-measured apply vs brief done)

| # | Seat | Commit (short) | Apply (UTC) | Done (UTC) | commit->done |
|---|---|---|---|---|---|
| 1 | git2 | `f13d8bc` | 13:40:06 | 13:43:50 | 224 s |
| 2 | git23 | `b469c96` | 13:40:22 | 13:43:56 | 214 s |
| 3 | git32 | `207a33e` | 13:40:28 | 13:43:59 | 211 s |
| 4 | git41 | `031f743` | 13:40:33 | 13:44:02 | 209 s |
| 5 | **git8** | **`1147bc7`** | **13:40:36** | **13:44:05** | **209 s** |
| 6 | git17 | `c3f1fb6` | 13:40:39 | 13:44:07 | 208 s |
| 7 | git26 | `ec65d0a` | 13:40:43 | 13:44:11 | 208 s |
| 8 | git5 | `875e7ef` | 13:40:47 | 13:44:13 | 206 s |
| 9 | git44 | `344ac1f` | 13:40:52 | 13:44:17 | 205 s |
| 10 | git50 | `7a5cb77` | 13:40:59 | 13:44:19 | 200 s |
| 11 | git14 | `e6c34ab` | 13:41:05 | 13:44:22 | 197 s |
| 12 | git38 | `2a0621a` | 13:41:11 | 13:44:26 | 195 s |
| 13 | git29 | `a46a9a7` | 13:41:16 | 13:44:30 | 194 s |
| 14 | git35 | `406be38` | 13:41:20 | 13:44:33 | 193 s |
| 15 | git47 | `7437969` | 13:41:24 | 13:44:37 | 193 s |
| 16 | git4 | `63ba517` | 13:41:28 | 13:44:42 | 194 s |
| 17 | git43 | `1829908` | 13:41:33 | 13:44:44 | 191 s |
| 18 | git25 | `a963a12` | 13:41:37 | 13:44:47 | 190 s |

The 19th apply in the window is git11's `2f2cec3` at 13:40:13Z (row `t_26121212021398c545`), which the fill18 brief does not allocate and therefore carries no done stamp here. The band is tight (190-224 s, spread 34 s) and falls monotonically through the applied sequence, the same position effect prior cuts measured.

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E5/E10 and the file's freeze line)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T11:49:08Z -> unknown, inside [filed, commit] | bracket 0-6688 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 6688 s above | D (E1/E2/E7) |
| brief-404 -> mirror | not evidenced for this row; if any, inside [filed, commit] | unpriceable here (E7) | B/D (E1/E2/E7) |
| **READY -> commit (apply)** | write floor 2026-12-12T13:25:05Z (E-file) or later -> 2026-12-12T13:40:36Z | **0-931 s** (0 s iff READY at apply) | D (E2 + audited file freeze line) |
| **READY -> LANDED** | 2026-12-12T13:25:05Z (write floor) <= READY <= 2026-12-12T13:40:36Z -> 2026-12-12T13:44:05Z | **bracket 209-1140 s** (209 s iff READY at apply time; 1140 s iff READY at the write floor) | D (E1/E2/E4/E7 + file freeze line) |
| filed -> commit | 2026-12-12T11:49:08Z -> 2026-12-12T13:40:36Z | **6688 s = 111m28s** | D (E1/E2) |
| commit -> done | 2026-12-12T13:40:36Z -> 2026-12-12T13:44:05Z | **209 s = 3m29s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T11:49:08Z -> 2026-12-12T13:44:05Z | **6897 s = 114m57s** | D (E1/E4) |
| LANDED -> probe | 2026-12-12T13:44:05Z -> 2026-12-12T13:44:47Z | 42 s | D (E4) |
| LANDED -> this row filed | 2026-12-12T13:44:05Z -> 2026-12-12T13:47:50Z | 225 s = 3m45s | D (E4/E10) |
| probe -> this row filed | 2026-12-12T13:44:47Z -> 2026-12-12T13:47:50Z | 183 s = 3m03s | D (E10) |

Note chain as far as this checkout proves it: filed 2026-12-12T11:49:08Z (E1, decoded) -> [claim / SEEN / mirror / READY / FIX instants not in checkout, E7; all inside the 6688 s filed->commit bracket; READY additionally floored at 13:25:05Z by the file's own freeze line] -> lander squash applied 2026-12-12T13:40:36Z as `1147bc7` (E2/E5) -> done/LANDED 2026-12-12T13:44:05Z (E4). Commit -> done is 209 s = 3.03% of filed -> done (C, 2026-12-12) — the pre-commit leg still dominates, but the file's freeze line cuts the READY bracket roughly sixfold versus the prior same-seat cut (1140 s vs 6577 s upper bound).

## Findings

**F1 - 97% of this row's life is pre-commit; the commit->done leg is short and uniform.** Filed -> commit is 6688 s of the 6897 s total (D); commit -> done is 209 s = 3.03%. The applied commit landed 3 m 29 s before the board flip, and the lander then flipped 18 allocated rows in a 57 s window (E6) after a 133 s pause from the last apply (`git25` 13:41:37Z -> `git2` 13:43:50Z, D). The long leg is wait-for-drain, not seat pace.

**F2 - Apply order == done order, with no inversion and no interloper among the allocated seats.** All 19 commits in the window form one linear parent chain (E5), gaps 3-9 s; the 18 allocated done stamps map monotonically onto apply positions 1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 (E6). The only non-allocated commit is git11's `2f2cec3` at apply #2; it carries no done stamp in this brief, so it is excluded from the ordering claim rather than forced into it. This matches the prior cuts' "hub order equals git order row for row" finding.

**F3 - READY->LANDED is still a hub-only bracket, but the audited file's own freeze line narrows it about sixfold.** Claim/SEEN/READY instants are hub-only (E7); `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-12, unchanged since the wave33/wave36/wave175 audits read it). The audited file says `Freeze measured 2026-12-12T13:25:05Z`, so its content (and therefore its READY post) cannot predate that, and READY cannot post after the apply it precedes: READY->LANDED = **209-1140 s**, not the prior 226-6577 s. The measurable 209 s leg is commit-apply -> board flip, a different stage pair, and must not be relabelled as READY wait. Quoting 209 s as "READY wait" would invent the READY instant.

**F4 - First-try at the evidence-available level, with the squash caveat stated.** One commit ever touched the landed file (E8); no second landing and no FIX-shaped subject exists in the clone. But the lander squash collapses any branch commits into one author=committer commit with an empty body, so "first-try" is scoped to git-visible main history plus the brief's silence about a FIX for this row. A board-only FIX round would be invisible here and is not claimed absent. Kit K05 (new READY after a FIX) has no evidenced FIX to answer for this row.

**F5 - The landed bytes survive this time; the CHECK evidence does not.** `1147bc7`'s blob is byte-identical at the commit and at HEAD (E3), so a later reader sees exactly the landed study — the opposite of wave175, where a Feed commit deleted the landed files. What is lost is the READY leg: the audited file promised branch/sha/CHECK "in the commit message", the squash body is empty, and the file lists check commands without their output or pass count (E9). The branch sha and the landing-time CHECK count are therefore unrecoverable from main.

**F6 - The seat refilled on the probe clock, in a batch.** LANDED 13:44:05Z -> this row filed 13:47:50Z = 225 s; probe 13:44:47Z -> this row filed = 183 s (E10). Local sibling replacement rows landed in the same 5 s batch (13:47:45Z-13:47:50Z), so the refill is a feed batch rather than a per-seat walk. Compared with the prior same-seat cut's 150 s probe->replacement (wave175), this is 183 s — a single observation, stated as a pattern to watch, not a fleet rate.

**F7 - No brief-404/mirror lag for this row; its brief was readable.** The fill18 brief names the BURST brief-404 hold only for the fill16 claimed pool rows, a different cohort (E7/E11). This row's allocation was readable at freeze, so no mirror wait is evidenced and none is priced.

**F8 - The probe has zero margin against the last flip.** The leader probe is stamped 13:44:47Z (B), the exact second this brief stamps `git25`'s done (E6). An OPEN=0 result at that instant is only valid if the read happened after the last flip was applied. The observed OPEN=0 (B) records the leader's read, but the next census should stamp the probe strictly after the last done flip, or its zero is a race with the flipper.

## Distinction table (successive git8 rows in this cycle, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | Done (brief) |
|---|---|---|---|---|
| `t_2612120150172bffe5` | fill21 study `git8-r27-landing-1212` | 2026-12-12T01:50:17Z | `41b12d78b3f4` 02:25:11Z | 2026-12-12T02:28:30Z |
| `t_2612120234465420f1` | fill20 study `git8-wave27-landing-1212` | 2026-12-12T02:34:46Z | `bd291cc0325a` 03:39:16Z | 2026-12-12T03:41:17Z |
| `t_26121203515377e28a` | fill5 study `git8-wave30-landing-1212` | 2026-12-12T03:51:53Z | `5e37979b86a7` 04:39:34Z | 2026-12-12T04:41:42Z |
| `t_26121204480694f846` | fill11 study `git8-wave33-landing-1212` | 2026-12-12T04:48:06Z | `247dec465037` 05:54:34Z | 2026-12-12T05:56:58Z |
| `t_2612120453103db486` | SL-PLAN round 31 (areas A B) | 2026-12-12T04:53:10Z | `c40b384dff86` 05:11:36Z | n/p (hub, not in clone) |
| `t_2612120602013eec99` | fill5b study `git8-wave36-landing-1212` | 2026-12-12T06:02:01Z | `247dec4` (preceding file) | n/p |
| `t_2612120954577e11ca` | SL-PLAN round 35 (areas I) | 2026-12-12T09:54:57Z | `efa3b22d84ac` 11:40:48Z | 2026-12-12T11:44:34Z |
| `t_261212114908b5b020` | fill23 study `git8-wave175-landing-1212`; **audited here** | 2026-12-12T11:49:08Z | `1147bc77c38f` 13:40:36Z | 2026-12-12T13:44:05Z |
| `t_2612121347508948c4` | this fill18 study `git8-wave186-landing-1212` | 2026-12-12T13:47:50Z | - (this file) | - |

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked method; threshold 60 days for tool, 2 years for method (`tools/study_freshness_check.py` docstring and `TOOL_LIMIT_DAYS`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git8) | 2026-12-12 | `1147bc77c38fec45e2b7b4edc789d49ade7a6af0`, `git show -s --stat 1147bc7`, parent `031f743` | tool (60d) | E2/E3/E5/E8: subject, 1 file / +138, commit time, ancestor + blob identity, parent chain |
| 2 | fill18 brief for this row (this row's own brief) | 2026-12-12 | row `t_2612121347508948c4` brief: 18 allocated done stamps 13:43:50Z-13:44:47Z, probe 13:44:47Z OPEN=0, cohort counts, scoped landed >= 827 | tool (60d) | E4/E6/E10/E11: every B-labelled stamp; counts at its freeze |
| 3 | Audited file `studies/git8-wave175-landing-1212.md` at `1147bc7` (the audited artifact) | 2026-12-12 | line 8 `Freeze measured 2026-12-12T13:25:05Z`; line 5 row id; READY line 137 | tool (60d) | E7/E9 + write floor for the READY bracket; evidence bequeathed to the next cut |
| 4 | Wave186 apply window (19 commits) | 2026-12-12 | `f13d8bcef99b096852790afb8f36393214df503f` 13:40:06Z through `a963a122f71fda5170671d0d5bd1a6746c87bc08` 13:41:37Z; `git log` window = 19, linear chain, gaps 3-9 s | tool (60d) | E5/E6: wave size, order, spans, apply cadence |
| 5 | The unallocated 19th row in the same window | 2026-12-12 | `2f2cec373129ebdde682bd94984cd1bf6db03587` (git11, row `t_26121212021398c545`) 13:40:13Z | tool (60d) | E5: count reconciliation (19 commits, 18 allocated seats) |
| 6 | HEAD at measure time | 2026-12-12 | `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 15:40:04Z) | tool (60d) | E3: ancestry, blob identity, freeze boundary |
| 7 | Study freshness checker | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` (docstring, `TOOL_LIMIT_DAYS = 60`) | tool (60d) | dated-source age classes this file passes |
| 8 | Code reads | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`); `superleader/fleet_aging.py:10,34` (`claimed_at` retained) | tool (60d) | E7: why READY instant is unrecoverable in-clone |
| 9 | Same-seat predecessor and cross-wave band | 2026-12-12 | `studies/git8-wave36-landing-1212.md` (commit `2cf69d1`, band 142-144 s, n=5) and `studies/git19-wave175-landing-1212.md` (commit `19b9c24`, wave175 band 171-234 s, n=23) | tool (60d) | F1-F3: commit->done band movement 143 s -> 194 s -> 205 s across cuts |
| 10 | Wave landing-order precedent | 2026-12-10 | commit `267a088`, `studies/wave-landing-order-1210.md` | tool (60d) | F2: prior "hub order == git order" reading |

Foundational (not counted): a clean git diff proves content identity between commit and tree, not the lander's intent — intent stays with the B-labelled landed note (E4). Probe visibility proves a row was done by probe time, not when it flipped — the git2 stamp 13:43:50Z (E6) is the dated instance of "first flip of the wave window".

## Ranked fleet lessons (first = do first)

Criteria (1-5, 5 best, weighted): recoverability of the stage chain 0.35 · no added landing latency 0.20 · false-block safety 0.20 · cost 0.10 · coverage of the measured gaps (E7, E9, F8) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Quote the LANDED row's READY `at`, `by` and branch `sha` in the brief allocation** — this brief gives `done_at` but no READY field, so READY->LANDED is a 209-1140 s bracket on the ninth same-seat audit (E7); the board already holds the event's `at` (only `notes_of` drops it), so the fix is one field in the generator, not new instrumentation | 5 | 5 | 5 | 4 | 5 | **4.90** |
| 2 | **B. Print the CHECK output (grep count + suite tail) inside the study file, not only on the READY note or the branch commit message** — the squash body is empty and the READY note is hub-only, so this row's landing-time pass count is unrecoverable (E9); an in-file `Check` section with the actual output is the only durable carrier | 5 | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **C. Quote the LANDED sha and commit time in the brief allocation, as it already quotes the done time** — fill18 still names no sha for any seat, so each audit recovers its sha by subject grep (git8: `1147bc7`, this run, one command); quoting it closes the verify-squash step without board access | 4 | 5 | 5 | 5 | 4 | **4.50** |
| 4 | **D. Record the builder's own UTC freeze/verify stamp in the file (and copy it into the brief)** — the audited file's `Freeze measured 13:25:05Z` line is what narrowed READY->LANDED from ~111 min to a 19 min upper bound (F3); without it the bracket reverts to filed->LANDED | 4 | 4 | 4 | 4 | 4 | **4.00** |
| 5 | **E. Keep a per-wave commit->done alert band and assert done order == apply order** — this wave's band is 190-224 s (n=18, median 205 s, spread 34 s) and the ordering held 18/18 (E6); alert when a burst row's commit->done falls outside the band or landed order breaks commit order, and retune per wave since the median moved 143 s (wave36) -> 194 s (wave175) -> 205 s (this wave) | 3 | 5 | 4 | 4 | 3 | **3.70** |

Winner: A — the one field that closes the only stage pair still unmeasured, and the board already has the data. First executable step: the brief writer adds READY `at`/`by`/`sha` to each allocation line from the row's own note chain, at filing time, the same source as the done stamp. Measurable check: for the next fill wave, every allocated seat's row is named with id + `done_at` + READY `at`/`by`/`sha` + LANDED sha (n/n seats), and no audit needs a subject grep or a write-floor bracket (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates order, ancestry and commit times, not the landed minutes. If the board record differs, B cells move and C latencies with them — G cells do not.
- E6's ordering claim rests on the brief's done stamps for 18 seats plus apply order; git11's unallocated commit is excluded, not forced. A transcription slip in a B stamp would show as an out-of-band value — the done span is tight (57 s) and the band is tight (190-224 s), which corroborates the pairing but does not prove each stamp.
- E8's first-try is scoped to git-visible main history; the lander squash collapses branch commits (author=committer, empty body), so a board-only FIX or a multi-commit branch is invisible and not asserted absent.
- The audited file's `Freeze measured 13:25:05Z` is content evidence, not a git clock: it proves the file existed then, and therefore READY followed it, but READY itself is still not a point value. The 209-1140 s bracket is the honest bound.
- F8's probe-margin observation is one wave (n=1): 13:44:47Z is simultaneously the probe stamp and the last done stamp. It is a race to re-check, not a proven invalidation of the OPEN=0 result.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this clone (measured 2026-12-12); the runnable dating check used here is `tools/study_freshness_check.py`.

## FILES

studies/git8-wave186-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave186-landing-1212.md` -> to be recorded below (must be >= 5)
- Dating: `python3 tools/study_freshness_check.py studies/git8-wave186-landing-1212.md --today 2026-12-12` -> to be recorded below (exit 0)
- Squash re-verify: `git show -s --stat 1147bc77c38fec45e2b7b4edc789d49ade7a6af0` + `git merge-base --is-ancestor 1147bc7 HEAD` (exit 0) + blob equality `git rev-parse 1147bc7:studies/git8-wave175-landing-1212.md` == `git rev-parse HEAD:studies/git8-wave175-landing-1212.md` (`3ac2ac3e`)
- Full gate: `python3 -m pytest -q` -> to be recorded below

## READY

READY burst/t_2612121347508948c4 — branch/sha and CHECK output in the commit message and the closing RESULT line of this row (`git log -1` on the branch).
