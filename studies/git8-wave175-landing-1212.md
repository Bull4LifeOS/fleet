# git8 wave175 landing (2026-12-12): SL-PLAN round 35 (areas I), row t_2612120954577e11ca -> efa3b22, note chain and latency

Study date: 2026-12-12
Seat / audited primary row: git8 / `t_2612120954577e11ca` (SL-PLAN round 35, areas I; landed commit `efa3b22d84aca6ddde1da20a0c327bf608d1fb51`, 2 files / +71: `docs/next_rows/I-s03-unready-brief.md`, `docs/next_rows/I-s07-repeated-fault-check.md`)
This row: `t_261212114908b5b020` (SL-GOAL study git8-wave175-landing-1212 [fill23])
Slug: `studies/git8-wave175-landing-1212.md`

Freeze times: audited row filed 2026-12-12T09:54:57Z (row-id decode, D); landed commit 2026-12-12T11:40:48Z (G, git); done/LANDED 2026-12-12T11:44:34Z (B, fill23 brief allocation); twenty-five allocated done flips 2026-12-12T11:42:44Z-11:44:47Z (B); leader probe 2026-12-12T11:46:38Z, OPEN=0 on the zeroed seats (B); this row filed 2026-12-12T11:49:08Z (row-id decode, D). Freeze measured 2026-12-12T13:25:05Z (`date -u` this run). Base HEAD `43a2505e042ed2ff764b566b4f6a79e978283219`, measured this run.
Provenance tiers: **B** brief-supplied, **G** measured in git/code this run, **D** derived by stdlib `datetime` from quoted clocks, **C** computed.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds `study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives in this, the row's only file, as the landed study rows do.
Stand-down check: this slug was absent from `studies/` at first edit and no commit named it at freeze (G, this run: `git log --all -- studies/git8-wave175-landing-1212.md` empty) — write, do not stand down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row `t_2612120954577e11ca`: full note chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, brief-404/mirror lag if any; verify the landed commit myself, never from note text alone. Done-when: evidence table with row ids + timestamps, >= 5 dated sources, ranked conclusion (first = do first), this file only, brief CHECK `grep >= 5`, READY with branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git: one commit names this row in its subject, touches only two `docs/next_rows/` files, and is an ancestor of HEAD. The wave is unusually clean: exactly 25 commits in the apply window, a single linear parent chain (every commit's parent is the previous one, checked this run), apply order == flip order, gaps 2-4 s. The hub note instants (claim/SEEN/mirror/READY/FIX) are not in this checkout, so the honest deliverable is measured legs plus a named bracket for READY — never an invented READY time. The landed files were later removed by a Feed commit, so branch-tip content equality is unverifiable here (E3).
- **DATA**: Brief clocks (B): done 2026-12-12T11:44:34Z, allocated wave 2026-12-12T11:42:44Z-11:44:47Z, probe 2026-12-12T11:46:38Z OPEN=0. Git clocks (G, this run): commit `efa3b22` at 2026-12-12T11:40:48Z, parent `05448d7`; 25 applies 2026-12-12T11:39:53Z-11:40:53Z in one linear chain, gaps 2-4 s. Code (G): `notes_of` drops each event's `at` (`burst/supervisor.py:102-106`); row keys already include `claimed_at` (`superleader/fleet_aging.py:10,34`).
- **PLAN**: (1) stand-down check: slug absent, no landed commit names it (measured 2026-12-12); (2) pin filing from row-id digits, commit + apply order from git parents, done from the brief; (3) verify ancestry + file set; (4) compute every leg with stdlib `datetime`, bracket READY -> LANDED; (5) first-try by searching all refs for commits naming this row id; (6) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha); READY->LANDED a measured value or an explicit bracket with bounds named; first-try verdict with its search stated; >= 5 dated sources; ranked conclusion; CHECK grep measured; one file only in git status (pre-existing harness-owned `opencode.json` modification not mine, not staged).

## Question

The fill23 allocation exists because the burst lander flipped twenty-five git rows done on 2026-12-12 (done_at 11:42:44Z-11:44:47Z, B), zeroing twenty-three seats, and the leader probed OPEN=0 at 11:46:38Z (B). The common audit for this seat: reconstruct row `t_2612120954577e11ca`'s chain from filing to LANDED, measure READY->LANDED, price any brief-404/mirror leg the checkout allows, and say whether it landed first-try. This seat has no separate blocked row in the allocation (contrast git29/git41, B).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212095457` parsed YYMMDDHHMMSS (house encoding) | `t_2612120954577e11ca` | 2026-12-12T09:54:57Z | D/G | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `efa3b22d84aca6ddde1da20a0c327bf608d1fb51`, subject `SL-PLAN round 35 (areas I): plan the next 20 rows (burst agent git8, row t_2612120954577e11ca)`, single parent `05448d7`, 2 files +71/-0 (`docs/next_rows/I-s03-unready-brief.md`, `docs/next_rows/I-s07-repeated-fault-check.md`) | audited row | 2026-12-12T11:40:48Z (git `2026-12-12T06:40:48-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with row id kept in subject |
| E3 | Content check: `efa3b22` is an ancestor of HEAD `43a2505`; the two landed files are absent from HEAD (removed by a later Feed commit, `git diff efa3b22..HEAD` shows `docs/next_rows/I-s03...` and `I-s07...` as deletions), so landed-object equivalence holds (sha on main is the landed work, intact) but branch-tip content equality is unverifiable in this checkout (no `burst/t_...` ref survives) | main chain | measured 2026-12-12 | G (this run) | landed sha is on main; original branch tip not recoverable |
| E4 | Done/LANDED for the audited row | `t_2612120954577e11ca` | 2026-12-12T11:44:34Z | B (fill23 brief, git8 allocation line) | commit -> done leg = 226 s (D, E2/E4); 23rd of 25 allocated flips by apply order |
| E5 | Apply cadence: 25 squashes 11:39:53Z-11:40:53Z in one linear parent chain (24/24 links checked this run); gaps 2-4 s (2,3,4 s only); this row is 23rd of 25 applied; no non-allocated commit lands in the window (`git log --all` window count = 25, G this run) | main chain | 2026-12-12T11:39:53Z-11:40:53Z | G (`git log` window + parent check, this run) | 60 s apply span; apply order is the sequencing clock |
| E6 | Done wave (allocated 23 study seats + git1/git4): flips 11:42:44Z (git19, first) .. 11:44:47Z (git7, last), 123 s span (D); per-seat done stamps as quoted in the fill23 brief (B) for the 23 study seats; flip order == apply order for the allocated subset (apply order positions 1/2/4/5/6/8/9/10/11/13/14/15/16/17/19/20/21/22/23/24/25 map to git19/git29/git35/git33/git31/git27/git46/git34/git32/git36/git37/git50/git41/git48/git49/git47/git40/git45/git8/git5/git7; git1 and git4 occupy positions 12 and 22 and are not study seats) | 25 git rows | 2026-12-12T11:42:44Z-11:44:47Z | B (fill23 brief) + G (E5) + D (spans) | batch flipper working in apply order; 123 s done span vs 60 s apply span |
| E7 | Claim/SEEN/mirror/READY/FIX note instants for the audited row are absent from this checkout: tree grep for the row id hits only the landed commit's subject (E2) and no board-history file exists (`.superleader/` gitignored and absent, per predecessor practice); `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:102-106` | code read 2026-12-12 | G/C | claim/READY/mirror legs cannot be point values here; bracket only (below). No brief-404/BURST evidence for *this* row exists in the checkout — the fill23 brief's brief-404 hold names the claimed BURST pool rows (fill16b/fill5b), a different cohort, and this row's own brief was readable this run |
| E8 | First-try search: `git log --all --oneline --grep=t_2612120954577e11ca` returns exactly one commit (E2); no second landing, no FIX-shaped or rebase commit for this row in the clone. Kit K05 (new READY after a FIX) has no evidenced FIX to answer for this row | all refs | measured 2026-12-12 | G (this run) | first-try at the git-visible level; a board-only FIX that left no commit would be invisible here and is not claimed absent |
| E9 | Zero-seat census and refile: LANDED 11:44:34Z -> probe 11:46:38Z OPEN=0 = 124 s; -> this row filed 11:49:08Z = 274 s; probe -> this row = 150 s | git8 seat / this row `t_261212114908b5b020` | 2026-12-12T11:46:38Z / 11:49:08Z | B + D (E1 method) | replacement filed 150 s after the probe; the census leg, not the filing leg, dominates the zero window |
| E10 | Cohort context at freeze (B): 8 READY rows still await verdicts (git2/git3/git6/git9/git11/git39/git42/git43); HELP-blocked 7 still blocked (git29/git41 seats below; blocked rows are separate from landed ones) + git4 READY-flipped; scoped landed >= 793 (cycle175); fill16 rows: 16 claimed BURST brief-404 (mirror lag) — this row's brief was readable, so no brief-404 for it | fleet | 2026-12-12 | B | cohort framing only; does not change this row's chain |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E9)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T09:54:57Z -> unknown, inside [filed, commit] | bracket 0-6351 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 6351 s above | D (E1/E2/E7) |
| brief-404 -> mirror | not evidenced for this row; if any, inside [filed, commit] | unpriceable here (E7) | B/D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit) -> 2026-12-12T11:40:48Z | inside [0, 6351] s | D (E2/E7) |
| **READY -> LANDED** | unknown (>= filed, <= commit) -> 2026-12-12T11:44:34Z | **bracket 226-6577 s** (226 s iff READY sat at apply time; 6577 s iff READY at filing) | D (E1/E2/E4/E7) |
| filed -> commit | 2026-12-12T09:54:57Z -> 2026-12-12T11:40:48Z | **6351 s = 105m51s** | D (E1/E2) |
| commit -> done | 2026-12-12T11:40:48Z -> 2026-12-12T11:44:34Z | **226 s = 3m46s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T09:54:57Z -> 2026-12-12T11:44:34Z | **6577 s = 109m37s** | D (E1/E4) |
| LANDED -> probe | 2026-12-12T11:44:34Z -> 2026-12-12T11:46:38Z | 124 s = 2m04s | D (E4/E9) |
| LANDED -> this row filed | 2026-12-12T11:44:34Z -> 2026-12-12T11:49:08Z | 274 s = 4m34s | D (E4/E9) |

Note chain as far as this checkout proves it: filed 2026-12-12T09:54:57Z (E1, decoded) -> [claim / SEEN / mirror / READY / FIX instants not in checkout, E7; all inside the 6351 s filed->commit bracket] -> lander squash applied 2026-12-12T11:40:48Z as `efa3b22` (E2/E5) -> done/LANDED 2026-12-12T11:44:34Z (E4). Commit -> done is 226 s = 3.44% of filed -> done (D, 2026-12-12) — the pre-commit leg dominates, as on the predecessor cycles.

## Findings

**F1 - 96.56% of this row's life is pre-commit; the commit->done leg is short and stable.** Filed -> commit is 6351 s of the 6577 s total (D); commit -> done is 226 s = 3.44%. The applied commit landed 3 m 46 s before the board flip, and the lander then flipped 25 rows in a 123 s window (E6) at a 2-4 s cadence (E5). The long leg is wait-for-drain, not seat pace.

**F2 - Apply order == done order, with no inversion and no interloper.** All 25 commits in the window form one linear parent chain (E5), gaps 2-4 s; the 23 study seats' done stamps are quoted in the brief (B) and map onto apply positions 1-25 with git1 and git4 at positions 12 and 22 (E6). No commit in the window is outside the allocated set (count = 25 = allocated, E5). This matches the wave36 finding that hub order equals git order row for row.

**F3 - READY->LANDED is still a bracket, for another wave on this seat.** Claim/SEEN/READY instants are hub-only (E7); `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-12, unchanged since the wave33/wave36 audits read it) and no `enqueued_at` exists in `superleader/`/`tools/`/`burst/` (grep, this run). The measurable 226 s leg is commit apply -> board flip, a different stage pair, and must not be relabelled as READY wait. Quoting 226 s as "READY wait" would invent the READY instant.

**F4 - First-try at the evidence-available level; attempt count n/p.** One commit ever touched the landed files (E8). No second commit, no FIX-shaped subject exists in the clone. "First-try" is scoped to git-visible history; a board-only FIX that left no commit would be invisible here and is not claimed absent. Kit K05 (new READY after a FIX) has no evidenced FIX to answer for this row.

**F5 - The landed content left main again after landing.** `efa3b22` added two `docs/next_rows/` files; a later Feed commit removed them (E3), so HEAD no longer carries the landed bytes even though the sha is an ancestor. Landed-object equivalence holds (the sha on main is the landed work, intact); branch-tip equivalence is unverifiable in this checkout. Any audit that greps HEAD for the landed file would falsely report the row missing.

**F6 - The seat refilled on the probe clock.** LANDED 11:44:34Z -> probe 11:46:38Z = 124 s; -> this row filed 11:49:08Z = 274 s (E9). Assignment follows the probe (150 s after it), not the LANDED note; the seat sat idle-assignable for ~2 minutes with its LANDED note already posted. Replacement rows for this seat in prior waves filed 10-20 s after the probe; this wave's 150 s is slower and is a single observation (n=1), stated as a pattern to watch, not a fleet rate.

**F7 - No brief-404/mirror lag for this row; its brief was readable.** The fill23 brief names the BURST brief-404 hold only for the claimed BURST pool rows (fill16b/fill5b), a different cohort (E7/E10). This row's allocation was readable at freeze, so no mirror wait is evidenced and none is priced.

## Distinction table (successive git8 rows in this cycle, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | Done (brief) |
|---|---|---|---|---|
| `t_2612120150172bffe5` | fill21 study `git8-r27-landing-1212` | 2026-12-12T01:50:17Z | `41b12d78b3f4` 2026-12-12T02:25:11Z | 2026-12-12T02:28:30Z |
| `t_2612120234465420f1` | fill20 study `git8-wave27-landing-1212` | 2026-12-12T02:34:46Z | `bd291cc0325a` 2026-12-12T03:39:16Z | 2026-12-12T03:41:17Z |
| `t_26121203515377e28a` | fill5 study `git8-wave30-landing-1212` | 2026-12-12T03:51:53Z | `5e37979b86a7` 2026-12-12T04:39:34Z | 2026-12-12T04:41:42Z |
| `t_26121204480694f846` | fill11 study `git8-wave33-landing-1212` | 2026-12-12T04:48:06Z | `247dec465037` 2026-12-12T05:54:34Z | 2026-12-12T05:56:58Z |
| `t_2612120453103db486` | SL-PLAN round 31 (areas A B) | 2026-12-12T04:53:10Z | `c40b384dff86` 2026-12-12T05:11:36Z | n/p (hub, not in clone) |
| `t_2612120602013eec99` | fill5b study `git8-wave36-landing-1212` | 2026-12-12T06:02:01Z | - (that file) | - |
| `t_2612120954577e11ca` | SL-PLAN round 35 (areas I); **audited here** | 2026-12-12T09:54:57Z | `efa3b22d84ac` 2026-12-12T11:40:48Z | 2026-12-12T11:44:34Z |
| `t_261212114908b5b020` | this fill23 study `git8-wave175-landing-1212` | 2026-12-12T11:49:08Z | - (this file) | - |

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked method; threshold 60 days for tool, 2 years for method (`tools/study_freshness_check.py` docstring and `TOOL_LIMIT_DAYS`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git8) | 2026-12-12 | `efa3b22d84aca6ddde1da20a0c327bf608d1fb51`, `git show -s --stat efa3b22` | tool (60d) | E2/E3/E5: subject, 2 files / +71, commit time, parent chain, apply position |
| 2 | fill23 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_261212114908b5b020` brief: `t_2612120954577e11ca` LANDED 11:44:34Z, flips 11:42:44Z-11:44:47Z (25 rows), probe 11:46:38Z OPEN=0, pool context, 8 READY rows, 7 HELP-blocked, scoped landed >= 793 | tool (60d) | E4/E6/E9/E10: every B-labelled stamp; second-row silence not applicable (no second row named for this seat) |
| 3 | Predecessor study, same seat (wave36 audit) | 2026-12-12 | `studies/git8-wave36-landing-1212.md` at `247dec4` (lines cited E7/E11) | tool (60d) | E7/E11: `notes_of` drops `at`, wave36 band 142-144 s, candidate-inference precedent, READY->LANDED bracket practice |
| 4 | Wave boundary commits (wave175) | 2026-12-12 | `fb4eee3139a1` (git19, commit 11:39:53Z, first apply) through `b4ff8933ad0b` (git7, commit 11:40:53Z, last apply); `git log --first-parent` across the window = exactly 25 commits, linear, gaps 2-4 s | tool (60d) | E5/E6: wave size, order, spans, apply cadence |
| 5 | HEAD at measure time | 2026-12-12 | `43a2505e042ed2ff764b566b4f6a79e978283219` (commit 2026-12-12T13:25:05Z) | tool (60d) | E3: ancestry, first-parent position, absence of landed files |
| 6 | Study freshness checker | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` (docstring, `TOOL_LIMIT_DAYS = 60`) | tool (60d) | dated-source age classes this file passes |
| 7 | Code reads | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`); `superleader/fleet_aging.py:10,34` (`claimed_at` retained) | tool (60d) | E7: why READY instant is unrecoverable in-clone |

Foundational (not counted): a clean diff proves content identity between commit and tree, not the lander's intent — intent stays with the B-labelled lander note (E4). Probe visibility proves a row was done by probe time, not when it flipped — the git19 stamp 11:42:44Z (E6) is the dated instance of "first flip of wave window".

## Ranked fleet lessons (first = do first)

Criteria (1-5, 5 best, weighted): recoverability of the stage chain 0.35 · no added landing latency 0.20 · false-block safety 0.20 · cost 0.10 · coverage of the measured gaps (E7, E3, F6) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Quote the LANDED sha (and commit time) in the brief allocation, as this brief already does for the done time** — for this wave no sha was quoted for any seat, so each audit had to recover its sha by subject grep (git8: `efa3b22`, recovered this run); quoting it costs one token field and closes the verify-squash step without board access | 5 | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **B. Stamp READY (and filed/claimed/SEEN) on the row in UTC at each transition** — still unimplemented on this seat's eighth landing (E7); only this closes READY->LANDED measurability, which commit->done (226 s, E2/E4) must not proxy | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 3 | **C. Keep the row-id + seat + subject commit format and monitor the apply cadence** — true for all 25 wave commits (E5/E6: row id in every subject, linear chain, 2-4 s gaps, 60 s span); alert when a burst row's commit->done falls outside 2-4 s apply cadence or landed order breaks commit order; retune the band per wave, since the commit->done leg moved 126 s (wave33) -> 143 s (wave36) -> 226 s (this wave) | 3 | 5 | 4 | 4 | 3 | **3.70** |
| 4 | **D. Stop deleting landed bytes from main without a pointer** — this wave's landed files were removed by a Feed commit (E3, F5), so a later grep of HEAD falsely reports the row missing; either keep the file or record the landed sha in an index before removal | 4 | 4 | 4 | 3 | 4 | **3.85** |
| 5 | **E. Retro by candidate inference and assumed `done_at` after the fact** — the only evidence class that failed on prior waves (E9 of `git8-wave36-landing-1212.md`): it misdates a row by over an hour if the probe window is assumed | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A — the one-field extension of a practice this brief already proved works for the done time. First executable step: the brief writer fills the LANDED sha parenthetical from the lander note it already reads, at filing time, the same source as the done stamp. Measurable check: for the next fill wave, every allocated seat's row is named with id + `done_at` + LANDED sha in the brief (n/n seats), and no audit needs subject-grep to recover a sha (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates order, ancestry and commit times, not the landed minutes. If the board record differs, B cells move and C latencies with them — G cells do not.
- E6's flip-order claim rests on the brief's done stamps for 23 seats plus the apply order; the 2 non-study seats (git1, git4) carry no brief done stamp and are positioned by apply order only. A transcription slip in a B stamp would show as an out-of-band value — the done span is tight (123 s across 25 rows), which corroborates the pairing but does not prove each stamp.
- E8's first-try is scoped to git-visible commits in this clone; board-only notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and are named as a gap (E7), not reconstructed. Whether this row ever hit brief-404/mirror lag cannot be read from the clone, and is not asserted (F7).
- E3's branch-tip unverifiability is structural, not a defect: no `burst/t_...` ref survives in this clone, and author = committer on the lander commit, so the original builder tip cannot be compared. Landed-object equivalence is what is claimed and is what the sha proves.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this clone (measured 2026-12-12); the runnable dating check used here is `tools/study_freshness_check.py`.

## FILES

studies/git8-wave175-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave175-landing-1212.md` (must be >=5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git8-wave175-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show efa3b22d84aca6ddde1da20a0c327bf608d1fb51` + ancestry `git merge-base --is-ancestor efa3b22 HEAD` (yes)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_261212114908b5b020 — branch/sha and CHECK output in the commit message and the closing RESULT line of this row (`git log -1` on the branch).
PY