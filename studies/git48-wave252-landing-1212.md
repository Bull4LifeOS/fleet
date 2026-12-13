# git48 wave252 landing 1212: subject row t_261213021053b6f2c2 done 2026-12-13T02:44:16Z — READY->done 788 s as a point (615 s READY->commit + 173 s commit->flip), position 13 of 15 in both orders, lag band 172-195 s = 23 s on a -22 s span difference, and a clean 15-commit segment with no interleave

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave252-landing-1212` · Seat: git48 · This row: `t_261213025253b310fa` (fill15, cycle252 replacement, filed 2026-12-13T02:52:53Z by row-id decode) · Subject row: `t_261213021053b6f2c2` (fill20b, cycle249 replacement — the row that wrote `studies/git48-wave249-landing-1212.md`; hub done 2026-12-13T02:44:16Z per this row's fill15 brief) · Landed commit in clone: `f6a58f522a2877480883a87038b10809b55c4c3c` (git-measured, ancestor of HEAD at this freeze) · In-artefact READY sha: `e3460e6839fdb84f7deeb73b741b356c4db356fa` (absent from this clone, E5)

FILES: studies/git48-wave252-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave252-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file), absent from every commit (`git log --all --oneline -- studies/git48-wave252-landing-1212.md` -> 0 lines, via the reader sub-agent's replay and this run's `ls studies/*wave252*` -> no such file). The fill15 brief allocates this slug to seat git48 alone; the fourteen sibling studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/` holds `study_freshness_check.py` only). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave249-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git48-wave252-landing-1212.md` answering one question: seat git48's just-landed row `t_261213021053b6f2c2` flipped done at 2026-12-13T02:44:16Z inside the burst_lander sweep (commit window 02:40:26Z-02:41:29Z for the fifteen allocated seats, flip window 02:43:41Z-02:44:22Z) that zeroed fifteen seats (leader probes 02:47:23Z + 02:49:52Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition and the READY-sha hygiene scan come from this seat's `studies/git48-wave249-landing-1212.md` (2026-12-13) — the subject payload itself. Gaps only this file fills: (a) this cut audits the wave249 auditor's own landing, whose in-artefact READY sha (`e3460e6…`) is again absent in clone; (b) the cohort is fifteen seats in fifteen consecutive commits — no interleave, unlike wave249's 24-commit segment; (c) the brief now relays a SEEN+READY second for 15 of 15 seats, but git43's is a differently-worded "in todo" instant that must not be pooled, and a sha for only 4 of 15.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z, itself the last allocated cohort commit), wall freeze `date -u` 2026-12-13T03:04:46Z. Subject landed commit `f6a58f5` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `c4e091a` (git36), 1 file +220, diff exactly `studies/git48-wave249-landing-1212.md`, blob equal to HEAD's blob for that path (`82cc11c…`). Exactly one commit in `--all` names the subject row — and exactly one names each of the other fourteen cohort rows. The fifteen allocated commits are consecutive on main (`358144a`..`fead2d0`, 02:40:26Z-02:41:29Z, no interleaved commit). The four brief-relayed READY shas (`8051b83c575f`, `d3836a0ec7c1`, `c259aaab0c7e`, `ad308ecca962`) and the subject's in-artefact sha (`e3460e6…`) are all absent objects here.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the fourteen cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) grade the READY instant/sha and the landed commit; (5) scan the cohort payloads' READY forms; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; first-try stated as a bounded negative; cohort table complete 15/15 with the clean segment named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_261213021053b6f2c2` — the fill20b row that wrote `studies/git48-wave249-landing-1212.md` — was flipped done on the hub at 2026-12-13T02:44:16Z, 13th of the fifteen seats zeroed in this sweep. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the sha state say about fleet hygiene?

Answer: READY->done is a measured point, 788 s (13m08s) = 615 s READY->landed-commit + 173 s commit->flip, because this brief relays the SEEN+READY second (2026-12-13T02:31:08Z). The landed commit (`f6a58f5`) carries the bytes; no READY sha relayed or embedded for this row resolves in this clone (`e3460e6…` in the artefact, absent). Position is 13 of 15 in both commit and flip order; the 195 s -> 173 s lag fall is the -22 s span difference plus one +1 s bump, not seat speed. First-try is a bounded negative. Filed->READY, 1215 s (60.7% of the 2003 s row life), is the leg no headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:10:53Z (D, row-id decode `t_261213021053b6f2c2`)
- Hub SEEN+READY (brief relay): 2026-12-13T02:31:08Z (B, this row's fill15 brief; no sha relayed for git48)
- Landed commit `f6a58f5`: 2026-12-13T02:41:23Z (M, committer 2026-12-12T21:41:23-05:00)
- Sweep allocated commit window: 2026-12-13T02:40:26Z-02:41:29Z (M, fifteen allocated commits, consecutive)
- Sweep flip window: 2026-12-13T02:43:41Z-02:44:22Z (B, fifteen quoted `done_at` seconds)
- Subject hub done: 2026-12-13T02:44:16Z (B, this row's fill15 brief)
- Leader zero-open probes: 2026-12-13T02:47:23Z and 02:49:52Z, OPEN=0 each, identical zero-set (B, this row's fill15 brief)
- This study row filed: 2026-12-13T02:52:53Z (D, row-id decode `t_261213025253b310fa`)
- This worktree HEAD: `fead2d0` (committer 2026-12-13T02:41:29Z), freeze by `date -u` 2026-12-13T03:04:46Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:10:53Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git48; no local ref for branch `burst/t_261213021053b6f2c2` in this clone (reader replay, 2026-12-13) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T02:31:08Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-13T02:31:08Z, sha not relayed for git48; stanza: branch `burst/t_261213021053b6f2c2` @ `e3460e6839fdb84f7deeb73b741b356c4db356fa` (`studies/git48-wave249-landing-1212.md:216`), CHECK freeze date-only 2026-12-13 (`:189`) | B (hub at) + A (stanza text M in blob) | The stanza names its own branch correctly; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:49-65`); the hub second makes READY->done a point | That the quoted sha is this row's landed head: `e3460e6…` is not a valid object in this clone (`git cat-file -t` -> rc128, measured); the gate's prefix-match (`superleader/land_gate.py:84,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `f6a58f522a2877480883a87038b10809b55c4c3c`, committer 2026-12-13T02:41:23Z, parent `c4e091a` (git36), author == committer = B4L Fleet, 1 file +220, ancestor of HEAD, blob == HEAD blob (`82cc11c…`) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes `82cc11c34a96f7f49f55790a7a584963e80fee4d`); position input for E9 | The push second itself; the builder's pre-rebase bytes or commits (the branch tip is absent, E5); any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T02:44:16Z | B (brief) | Flip instant; commit->flip = 173 s; position 13/15 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file is `f6a58f5`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row; brief relays no FIX for git48 | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed. Cohort-wide: exactly 1 commit names each of the 15 rows (measured this run) | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Cohort position | 13 of 15 in this sweep (commit order and flip order agree, 15/15) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held fifteen rows; rows outside this brief's allocation |
| E10 | Zero->recover context | probes 02:47:23Z + 02:49:52Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 02:52:53Z (D) | B + D | Replacement-driven refill: the study row was filed 181 s after the second probe, 517 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY | 02:10:53Z -> 02:31:08Z | **1215 s = 20m15s** (60.7% of row life) | D (E1 + E5-B) |
| READY -> landed commit | 02:31:08Z -> 02:41:23Z | **615 s = 10m15s** (78.0% of READY->done) | D (E5-B + E6) |
| landed commit -> hub done | 02:41:23Z -> 02:44:16Z | **173 s = 2m53s** | D (E6 + E7) |
| READY -> LANDED (done) | **788 s = 13m08s, a point** | 615 + 173, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 02:10:53Z -> 02:44:16Z | **2003 s = 33m23s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (615 s of push/rebase-by-lander/queue before the commit exists on main; 173 s of flip drain after it) and are reported separately, never pooled.

## Cohort table — this sweep's fifteen allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `fead2d0`; tier B READY seconds (15 of 15) and flip seconds (15 of 15) are this row's fill15 brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The fifteen commits **are** a consecutive parent chain on main (`358144a`..`fead2d0`, 02:40:26Z-02:41:29Z) with no interleaved non-allocated commit — unlike wave249's 24-commit segment (`studies/git48-wave249-landing-1212.md:71`). These fifteen are the allocated zeroed seats, not a claimed complete drain census. One tier warning: git43's READY instant is relayed in a different form — "SEEN+READY in todo 01:30:19Z" (sha `ad308ecca962`) — roughly 57 minutes earlier than every other seat; its READY->done (4416 s) is therefore excluded from every READY statistic below and never pooled, while its commit->flip lag (commit-measured) stays in the lag statistics.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|---|
| 1 | git32 | `t_261213021032a8729c` | `358144a` | 02:40:26 | 02:27:17 (sha `8051b83c575f`) | 02:43:41 | 195 | 63 + 132 + 0 | 984 / 789 |
| 2 | git40 | `t_2612130210428a4d94` | `b628616` | 02:40:32 | 02:27:39 (sha `c259aaab0c7e`) | 02:43:45 | 193 | 57 + 132 + 4 | 966 / 773 |
| 3 | git39 | `t_2612130210407b261d` | `cab2a42` | 02:40:37 | 02:28:06 (sha `d3836a0ec7c1`) | 02:43:50 | 193 | 52 + 132 + 9 | 944 / 751 |
| 4 | git37 | `t_261213021037e23718` | `f18e120` | 02:40:46 | 02:29:14 | 02:43:53 | 187 | 43 + 132 + 12 | 879 / 692 |
| 5 | git43 | `t_261213021045df6eb3` | `01da13f` | 02:41:00 | 01:30:19 in todo (sha `ad308ecca962`) | 02:43:55 | 175 | 29 + 132 + 14 | 4416 / 4241 (todo-tier, excluded) |
| 6 | git31 | `t_261213021030d92907` | `fc3c9c8` | 02:41:06 | 02:29:48 | 02:43:58 | 172 | 23 + 132 + 17 | 850 / 678 |
| 7 | git41 | `t_261213021043033308` | `00e2b15` | 02:41:09 | 02:30:02 | 02:44:01 | 172 | 20 + 132 + 20 | 839 / 667 |
| 8 | git47 | `t_261213021052c3d835` | `c1b8516` | 02:41:11 | 02:30:03 | 02:44:04 | 173 | 18 + 132 + 23 | 841 / 668 |
| 9 | git38 | `t_2612130210382f4e3e` | `9bb3b6e` | 02:41:13 | 02:30:09 | 02:44:06 | 173 | 16 + 132 + 25 | 837 / 664 |
| 10 | git44 | `t_2612130210479b2e88` | `1982a01` | 02:41:17 | 02:30:30 | 02:44:09 | 172 | 12 + 132 + 28 | 819 / 647 |
| 11 | git45 | `t_261213021049d0d323` | `a7c4587` | 02:41:19 | 02:30:37 | 02:44:11 | 172 | 10 + 132 + 30 | 814 / 642 |
| 12 | git36 | `t_26121302103585493f` | `c4e091a` | 02:41:21 | 02:30:55 | 02:44:14 | 173 | 8 + 132 + 33 | 799 / 626 |
| 13 | **git48 (this seat)** | **`t_261213021053b6f2c2`** | **`f6a58f5`** | **02:41:23** | **02:31:08** | **02:44:16** | **173** | **6 + 132 + 35** | **788 / 615** |
| 14 | git46 | `t_2612130210505b5571` | `fe98e10` | 02:41:27 | 02:31:29 | 02:44:20 | 173 | 2 + 132 + 39 | 771 / 598 |
| 15 | git34 | `t_2612130210345db822` | `fead2d0` (= HEAD) | 02:41:29 | 02:32:09 | 02:44:22 | 173 | 0 + 132 + 41 | 733 / 560 |

Derived cohort numbers (all stdlib, this run): allocated commit span **63 s**, flip span **41 s**, span difference **-22 s**, dwell (last allocated commit -> first allocated flip) **132 s**; lags n=15, min 172 s, max 195 s, band 23 s (= the 22 s span difference plus one +1 s bump: git41 172 s -> git47 173 s), mean 177.9 s, median 173 s; order preservation 15/15; lags fall in commit order except that single +1 s bump and the flat 172/173 plateau from position 6 on — the band is construction, not a per-seat speed order. Relayed READY->done excluding the todo-tier git43 (n=14): 733-984 s, mean 847.4 s, median 838 s; git48's 788 s sits below the median because its READY second is late in the window, not because its queue leg is short in any seat-specific sense. READY->commit for the fourteen regular seats spans 560-789 s (229 s) while their READY seconds span 292 s (02:27:17Z-02:32:09Z): the lander's queue compresses ready-time spread into commit-time spread. All fifteen landed commits: author == committer = B4L Fleet, ancestors of (or equal to) HEAD, each 1 file, each the sole commit in `--all` naming its row (measured this run); payload blobs at HEAD were spot-replayed for the subject (E6), and the HEAD of this worktree is the last cohort commit itself, so no payload has been superseded in-clone.

Cross-wave comparison (same decomposition): wave252 — commit span 63 s, flip span 41 s, dwell 132 s, lags 172-195 s on span difference -22 s, segment 15 consecutive commits; wave249 (`studies/git48-wave249-landing-1212.md:96-98`) — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on -81 s, segment 24 commits with 4 interleaved; wave240 — commit span 112 s, flip span 43 s, dwell 121 s, lags 164-233 s on -69 s; wave238 — dwell 147 s. Dwell stays in a 121-147 s band across four waves (132 s here, 133 s in wave249): the lander's post-commit wait is the stable pacing number, while the lag band narrows and widens with the commit span, not with any seat's speed. What changed this wave is scale: 15 seats landed in 63 s of commit time (about 4.2 s per commit) against wave249's 20 seats in 143 s (about 7.2 s per commit) — the queue, not the seats, got faster.

## READY hygiene across the cohort (measured 2026-12-13, extends the wave249 0-of-20 scan)

Machine-checkable means a stanza naming a sha that resolves in this clone AND whose tree carries that seat's payload file AND whose subject names that seat's row. Payload READY sections read at HEAD blobs this run; every sha extracted from a payload READY section and every brief-relayed READY sha was tested with `git cat-file -t`.

| Seat | Payload / relay | Quoted own sha | Resolves here? | Verdict |
|---|---|---|---|---|
| **git48** | `studies/git48-wave249-landing-1212.md:216` | `e3460e6839fdb84f7deeb73b741b356c4db356fa` | **NO** (rc128) | red: unresolved (honest about the follow-up-commit mechanism) |
| git36 | `studies/git36-wave249-landing-1212.md:430` (code-block `READY <branch> <sha12>` form) | `77d8d9bd87d5` | NO (rc128) | red: unresolved |
| git31 | `studies/git31-wave249-landing-1212.md:410` | `1da938a5555f` | NO (rc128) | red: unresolved |
| git38 | `studies/git38-wave249-landing-1212.md:265` | `47c8673107b6` | NO (rc128) | red: unresolved |
| git39 | `studies/git39-wave249-landing-1212.md:394` + brief relay `d3836a0ec7c1` | `12db54e06702` / `d3836a0ec7c1` | NO / NO (rc128) | red: unresolved both ways |
| git40 | `studies/git40-wave249-landing-1212.md:354` + brief relay `c259aaab0c7e` | `301504cd3ce8` / `c259aaab0c7e` | NO / NO (rc128) | red: unresolved both ways |
| git41 | `studies/git41-wave249-landing-1212.md:289` | `4e73c4541301` | NO (rc128) | red: unresolved |
| git43 | `studies/git43-wave249-landing-1212.md:363` + brief relay | `5800042604e5` / `ad308ecca962` | NO / NO (rc128) | red: unresolved both ways |
| git46 | `studies/git46-wave249-landing-1212.md:238` | `0ac22dd8f44b` | NO (rc128) | red: unresolved |
| git47 | `studies/git47-wave249-landing-1212.md:309` | `7c591e77e74e` | NO (rc128) | red: unresolved |
| git44 | `studies/git44-wave249-landing-1212.md:164` | `5134f49` (@ HEAD at its freeze) | **YES, but wrong object** (Feed commit `5134f492…`, subject names no git44 row, does not carry this payload) | red: resolves-but-wrong-row — wave232's failure mode, back again |
| git32, git34, git37, git45 | payload READY sections defer the sha to the row note / live read | — | n/a | red: no own sha in artefact (several say so explicitly) |

0 of 15 payloads carry a stanza that resolves AND names a commit of its own row carrying its own file. Ten quoted own shas are absent objects; one (git44) resolves to another row's commit; four defer. The four brief-relayed READY shas (`8051b83c575f` git32, `d3836a0ec7c1` git39, `c259aaab0c7e` git40, `ad308ecca962` git43) are likewise absent objects here — they are pre-rebase builder tips, pruned when the lander's rebased commits landed. This is the structural trap wave249 named: a sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone. No test in `tests/` scans landed payload READY stanzas for resolve+tree+row match (grep `cat-file` over `tests/` finds only embedded-study prose, measured this run). Fourth consecutive measured wave: wave232 wrong-row, wave240 wrong-row from the diagnosing seat, wave249 all-absent (0 of 20), wave252 0 of 15 with the wrong-row mode returning at git44.

## Findings

**F1 — The sha split persists, and the wrong-row mode returns.** The subject row's chain carries `e3460e6…` (in-artefact stanza, absent here), no brief-relayed sha (the fill15 allocation line for git48 relays a second only), and `f6a58f5` (landed commit, the only one carrying the file). Cohort-wide the failure splits three ways this wave: ten absent own shas, four deferrals with no sha, and git44's `5134f49`, which resolves — to a Feed commit that is not its row and does not carry its payload. Wave249's cohort was uniformly absent; wave252 shows a resolving-but-wrong sha is still in circulation. Any single-sha citation from this chain is still wrong unless the reader picks the landed commit.

**F2 — READY->LANDED is a point (788 s) whose dominant leg is pre-commit, but the queue leg halved.** 615 s (78.0%) elapsed between the hub READY second and the landed commit existing on main; only 173 s (22.0%) is commit->flip. Wave249's subject read 1500 s + 207 s = 1707 s; the pre-commit leg is 885 s shorter this wave while the flip leg shrank by only 34 s. The cohort agrees: every regular READY->commit (560-789 s) dwarfs its commit->flip lag (172-195 s). Pooling the legs into one "READY->LANDED wait" hides where the time actually sits — before the commit, in push/rebase/queue — and hides that the queue itself is what improved.

**F3 — The falling lag band is arithmetic on a clean segment.** Span difference -22 s = flip span 41 s - commit span 63 s; the lag band is 23 s (one +1 s bump at git41->git47 over the 22 s span difference). Unlike wave249 there is no interleave: fifteen consecutive commits, one bump, and a flat 172/173 s plateau from position 6 onward. Git48's 173 s is the median lag and its position (13th, tail 6 s), not its speed. Dwell is again the stable number: 132 s here, 133 s in wave249, inside the 121-147 s four-wave band.

**F4 — Filed->READY is 60.7% of this row's life and remains the least instrumented leg.** 1215 s from filing (2026-12-13T02:10:53Z) to the hub READY second, against 788 s READY->done. Inside that 1215 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second. The leg shrank as a share (wave249: 70.9%) only because the row was filed closer to its READY, not because it got instrumented.

**F5 — First-try is a bounded negative, cohort-wide.** Exactly one commit in `--all` names the subject row, and exactly one names each of the other fourteen cohort rows; the brief relays no FIX for any of the fifteen. This is consistency with a first READY for the whole sweep, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** The last flip (git34) landed at 02:44:22Z; probe 02:47:23Z read 181 s after it and probe 02:49:52Z 149 s after the first, both OPEN=0 with the identical zero-set; this study row was filed 181 s after the second probe. Same shape as wave249 (probes 02:04:48Z + 02:07:27Z, row filed 206 s later) and wave240 (~150 s). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~150-206 s from second probe) is stable across waves — it is not the bottleneck the probes make it look like.

**F7 — The READY-second relay habit is complete (15 of 15); sha relay is not (4 of 15), and one second is a different tier.** This brief relays a SEEN+READY second for every allocated seat — wave249's ranked rule 2, adopted in full. But git43's instant arrives in todo form ("SEEN+READY in todo 01:30:19Z", sha `ad308ecca962`), 57 minutes before the window, and pooling its 4416 s READY->done with the regular fourteen (733-984 s) would corrupt every mean. The brief also relays a sha for only git32, git39, git40, git43 — and all four quoted shas are absent in clone (hygiene table). The second leg of wave249's rule 2 is done; the sha leg cannot be fixed by relaying alone, because builder tips are pruned on landing (F1).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test wave249 ranked first and wave252 measures still unbuilt: scan every landed payload's READY stanza (and every brief-relayed READY sha) and fail when the quoted sha does not resolve here, does not carry that payload's path in its tree, or names another row's commit.** Wave252 measures 0 of 15 honest (hygiene table): ten extracted payload shas and all four relayed shas fail `git cat-file -t`, and git44's resolves to the wrong row's commit. This is the fourth consecutive wave with a measured instance (wave232 wrong-row, wave240 wrong-row, wave249 all-absent, wave252 all-absent plus wrong-row) and `grep cat-file tests/` finds no such scanner — a fault corrected four times in prose gets a test (S07). First testable step: for each `studies/*-landing-1212.md` READY line, assert the sha resolves, its tree contains the payload path, and its subject names the payload's row; red on `e3460e6…` and on git44's `5134f49`, green on `f6a58f5`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the SEEN+READY second+sha for every allocated seat, and label the tier — the second half is done (15 of 15), the sha half is 4 of 15, and git43's todo-form second must be named as such.** The second is what makes READY->done a point (788 s here, F2) instead of a bracket; git43's "in todo" instant (4416 s) pooled with the regular fourteen would corrupt the cohort mean (F7). Zero code, available on the next brief. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference before any lag comparison, and name segment interleave.** Wave252: -22 s (41 - 63), so the 195 s -> 173 s fall is construction and git48's 173 s is position 13 (the median), not speed (F3); the segment this wave is clean (15 consecutive, one +1 s bump), unlike wave249's 24-commit segment — say which, every time. One subtraction plus one interleave count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners.** 615 s vs 173 s here (F2, 78.0% pre-commit); the fourteen regular cohort seats agree (560-789 s pre-commit). The wave249->wave252 improvement (1500 s -> 615 s on this seat) lives entirely in the pre-commit leg; pooling hides the queue the fleet can actually shorten. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->claim leg is NIC this cut (E2) while 60.7% of row life sits in filed->READY (F4); without it, that leg cannot be split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — the READY-stanza red test, still unbuilt after four measured waves.** Wave232 ranked it first on a wrong-row instance; wave240 supplied the second instance from the diagnosing seat itself; wave249 supplied the third measurement (0 of 20, all-absent); wave252 supplies the fourth (0 of 15, all-absent plus git44's resolves-but-wrong `5134f49`) and confirms no scanner exists in `tests/`. A fault that recurs after being diagnosed three times in measured prose is past the S07 trigger. Lesson 2 (23) is the zero-code half and should ship with the next brief regardless; lesson 1 wins the rank because it is the only option that makes the sha chain falsifiable in CI rather than in studies.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the 02:31:08Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 788 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The 615 s READY->commit leg bundles push, rebase-by-lander, and queue; the split among those is not observable in-clone and is not guessed.
- Git43's READY instant is a different form ("in todo", 01:30:19Z) relayed by the same brief line shape as the other fourteen; every READY statistic in this study excludes it, and if its tier is in fact the same SEEN+READY second, then its 4416 s is a genuine long-queue outlier the cohort mean should carry — the exclusion is stated, reversible, and the raw pair is in the cohort table either way.
- The in-artefact stanza carries no instant (date-only freeze, `studies/git48-wave249-landing-1212.md:189`), so no stanza->hub gap is computed this cut; neither its sha nor a date is used for the hub leg.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from two probes 149 s apart, identical zero-set); no absolute board count is claimed.
- The fifteen-seat cohort is this brief's allocation; it happens to form a clean consecutive segment in-clone, but rows outside the allocation with flips in the same window are not folded into the wave statistics. Scoped landed >=1140 (cycle252) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15 brief: fifteen-seat allocation with `done_at` seconds (git32 2026-12-13T02:43:41Z … git34 02:44:22Z; git48 02:44:16Z); SEEN+READY relays for 15 seats (git48 02:31:08Z; git43 in-todo 01:30:19Z; shas for git32 `8051b83c575f`, git39 `d3836a0ec7c1`, git40 `c259aaab0c7e`, git43 `ad308ecca962`); probes 02:47:23Z + 02:49:52Z OPEN=0 each; scoped landed >=1140 (cycle252) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, cohort table, F6, F7 |
| S2 | Landed commits replayed this run at HEAD `fead2d0`: `f6a58f5` (git48, parent `c4e091a`, commit 2026-12-13T02:41:23Z, +220) and the fourteen cohort commits `358144a`…`fead2d0` consecutive on main (02:40:26Z-02:41:29Z), author == committer = B4L Fleet, all ancestors of or equal to HEAD; subject blob == HEAD blob (`82cc11c…`) | 2026-12-13 | tool (60d) | E6, E8, E9, cohort table, F2-F5 |
| S3 | In-artefact READY stanza + CHECK freeze in the subject payload: `studies/git48-wave249-landing-1212.md:189` (freeze date 2026-12-13 at HEAD `5134f49`) and `:216` (READY branch @ `e3460e6839…`); `git cat-file -t e3460e6839…` -> rc128 this run | 2026-12-13 | tool (60d) | E5, F1, hygiene scan |
| S4 | Cohort payload READY sections read at HEAD blobs this run: git31 `:410`, git36 `:430`, git38 `:265`, git39 `:394`, git40 `:354`, git41 `:289`, git43 `:363`, git44 `:164`, git46 `:238`, git47 `:309`, git48 `:216` and the deferral-form sections of git32/git34/git37/git45; every extracted sha and the four brief-relayed shas fail `git cat-file -t` (rc128), git44's `5134f49` resolves to a Feed commit naming no git44 row | 2026-12-13 | tool (60d) | Hygiene scan, F1, F7, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha from `git rev-parse HEAD`) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:84,110-145` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84, used :142) | 2026-12-13 | tool (60d) | E5, E8, F5 |
| S7 | tool `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, hygiene scan form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T02:10:53Z; this row -> 2026-12-13T02:52:53Z | 2026-12-10 | method (2y) | E1, E10 |
| S9 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor cut and subject payload: 0-of-20 hygiene scan, 24-commit segment with interleave, tail+dwell+flush method, first READY-stanza-test ranking, dwell 133 s | 2026-12-13 | method (2y) | F1-F7, lessons, cross-wave |
| S10 | `studies/git48-wave240-landing-1212.md` (git48, 2026-12-13) — earlier cut: wrong-row stanza diagnosis, dwell 121 s, span-difference method | 2026-12-13 | method (2y) | F3, cross-wave |
| S11 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F1, lesson 1 |
| S12 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave252-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave252-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave252-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213021053b6f2c2 --oneline` (1 line); `git rev-parse f6a58f5:studies/git48-wave249-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave249-landing-1212.md`; `git cat-file -t e3460e6839fdb84f7deeb73b741b356c4db356fa` (fails); `git log --reverse 358144a^..fead2d0 --oneline` (15 lines)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `fead2d0`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave252-landing-1212.md
47
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference); count is final-state (the READY paragraph below itself carries dated lines)
$ python3 tools/study_freshness_check.py studies/git48-wave252-landing-1212.md
studies/git48-wave252-landing-1212.md: dated=24 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 24 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_261213021053b6f2c2 --oneline
f6a58f5 SL-GOAL study git48-wave249-landing-1212 [fill20b] (burst agent git48, row t_261213021053b6f2c2)
# exactly one commit names the subject row -> first-try bounded negative (E8, F5)
$ git rev-parse f6a58f5:studies/git48-wave249-landing-1212.md ; git rev-parse HEAD:studies/git48-wave249-landing-1212.md
82cc11c34a96f7f49f55790a7a584963e80fee4d
82cc11c34a96f7f49f55790a7a584963e80fee4d
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t e3460e6839fdb84f7deeb73b741b356c4db356fa ; echo exit=$?
fatal: git cat-file: could not get object info
exit=128
# in-artefact READY sha absent in clone (E5, F1)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 140.03s (0:02:20)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213025253b310fa` @ `98dba5fa1647dba40df6d1b9d3fc9982a768b422` — the first commit that carried this file alone (1 file, 217 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F1's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **47** >= 5; freshness exit 0 `dated=24 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed in 140.03s` (checker sub-agent run on this text, exit 0). Subject landed commit `f6a58f522a2877480883a87038b10809b55c4c3c` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave252-landing-1212.md (new — this file only)
