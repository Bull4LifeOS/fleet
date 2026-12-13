# git18 wave259 landing 1212: fill22b row t_261213035701651619 done 2026-12-13T04:30:40Z — READY->LANDED 1226 s on brief clocks (1012 s to landed commit + 214 s commit->done), landed squash `050ff9d`, 19th of 25 in commit, done and relayed-READY order; lag 214 s = 17 + 139 + 58 construction, not seat pace; builder branch pruned in-clone, so the band widened back to filed bounds

Study date: 2026-12-13
Slug: `git18-wave259-landing-1212` · Seat: git18 · This row: `t_261213044722e96795` (fill25, cycle259 replacement, filed 2026-12-13T04:47:22Z by row-id decode) · Subject row: `t_261213035701651619` (fill22b study row; its payload is `studies/git18-wave256-landing-1212.md`; hub done 2026-12-13T04:30:40Z per this row's fill25 brief) · Landed commit in clone: `050ff9d4fe0ea092c0b442093ecb78d30ed6ea9c` (git-measured, ancestor of HEAD at this freeze)
FILES: studies/git18-wave259-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git18-wave259-landing-1212.md` is absent from this worktree before this row's first write and absent from every commit (`ls studies/*wave259*` -> no files; `git log --all --oneline -- studies/git18-wave259-landing-1212.md` returns nothing this run). The brief CHECK run before the first edit failed red on the absent file (`grep: ... No such file or directory`, exit 2) — the red state of Done-when 1. No sibling wave259 slug exists in this clone at this freeze. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status --porcelain` -> ` M opencode.json`); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` holds `study_freshness_check.py` only (the named door test is absent, as recorded at `studies/git18-wave256-landing-1212.md:13`). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed.

- **ASKS:** One new file `studies/git18-wave259-landing-1212.md` answering one question: seat git18's just-landed fill22b row `t_261213035701651619` flipped done at 2026-12-13T04:30:40Z inside the burst_lander drain (allocated commits 2026-12-13T04:25:33Z-04:27:23Z, flips 04:29:42Z-04:30:55Z) that zeroed twenty-five seats (leader probes 04:42:03Z + 04:44:14Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Wave256 (`studies/git18-wave256-landing-1212.md`, 2026-12-13) carries the tail+dwell+flush decomposition, the relay-split grading and the in-clone band discipline; this subject *is* that wave256 file, so the audit now grades a predecessor whose own subject was `ffa2d2e`. New here, measurable nowhere earlier: (a) the cohort is exactly 25 consecutive commits (15 fill23 wave255 + 10 fill22b wave256) with zero interleaves, a 110 s commit span against a 976 s READY span — two queued sub-waves landing as one segment; (b) every one of the 25 allocation lines relays a READY second (wave256 relayed 20/22) — the relay lesson is adopted for study seats at this allocation form; (c) the subject builder branch is pruned in-clone (`--all` grep returns 1, `git cat-file` on the in-file first-commit sha fails), so the honest in-clone band lost its builder-tip bound and widened to filed bounds — the mirror image of wave256's live-branch problem.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-13T04:44:37Z), wall freeze `date -u` 2026-12-13T05:05:43Z. Subject landed commit `050ff9d` resolves, is an ancestor of HEAD, author == committer, parent `bf40ec7` (git36-wave256), 1 file 207 insertions (`studies/git18-wave256-landing-1212.md`), blob `6b1ef996` equal to HEAD's blob for that path. Body/subject grep `--all` for the subject row returns 1 commit: the landed squash only (builder branch `burst/t_261213035701651619` absent in-clone this run). The twenty-five allocated commits sit inside one consecutive 25-commit segment `c4d3a916..d1136446` (2026-12-13T04:25:33Z-04:27:23Z, `git rev-list --count c4d3a916~1..d1136446` -> 25): 15 fill23 + 10 fill22b, zero interleaves. Brief tier: subject SEEN+READY relay 04:10:14Z, done 04:30:40Z; probes 04:42:03Z + 04:44:14Z OPEN=0 each; scoped landed >=1229 (cycle259).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash and the 25-commit parent segment (resolve, ancestor, subject, parent, diff, blob equality, allocated-vs-builder commit split) pairing by parent segment + `(burst agent <seat>, row <id>)` subject form, never by raw `--all` count, which the pruned branch now flatters to 1; (3) decode filing and compute legs, spans, tail/dwell/flush with stdlib `datetime`, publishing both the brief-clock READY->LANDED point and the in-clone band; (4) grade the payload's in-file CHECK/READY stanza as A-tier text against its blob and its absent builder objects; (5) score the fleet lesson with weights stated first, re-checking wave251/wave255/wave256 winners; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED published as brief point 1226 s inside its in-clone band [214, 2019] s, never pooled; first-try stated as a bounded negative distinguishing landed squash from (now-pruned) builder commits; cohort table complete 25/25 with the 25-commit segment and its two sub-waves named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git18's subject row `t_261213035701651619` — the fill22b study row that landed `studies/git18-wave256-landing-1212.md` — flipped done on the hub at 2026-12-13T04:30:40Z, 19th of the twenty-five seats zeroed in this drain. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what should the fleet do first?

Answer: READY->LANDED is **1226 s on brief clocks** (relayed SEEN+READY 2026-12-13T04:10:14Z -> done 04:30:40Z), split 1012 s READY->landed-commit (M+B) + 214 s commit->done (M+B); in-clone, with no builder object surviving, the only M/D bounds are the landed commit 04:27:06Z and the filed decode 03:57:01Z, so it is the band **[214, 2019] s** containing that point. The landed squash (`050ff9d`) carries the bytes, blob-equal to HEAD. Position is 19 of 25 in commit, done and relayed-READY order; the 214 s lag is 17 s tail + 139 s dwell + 58 s flush — position arithmetic on a 110 s commit span compressed into a 73 s flip span, not seat pace.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:57:01Z (D, row-id decode `t_261213035701651619`)
- Builder first commit `eea4b25`: named in the landed payload (`studies/git18-wave256-landing-1212.md:207`, A-tier text); object absent in-clone this run (`git cat-file` fails) — no in-clone second is claimed for it
- Hub SEEN+READY relay: 2026-12-13T04:10:14Z, one relayed second for the pair (B, this row's fill25 brief)
- Landed commit `050ff9d`: 2026-12-13T04:27:06Z (M, committer 2026-12-12T23:27:06-05:00)
- Allocated commit window: 2026-12-13T04:25:33Z-04:27:23Z (M, 25 allocated in the consecutive segment `c4d3a916..d1136446`)
- Allocated flip window: 2026-12-13T04:29:42Z-04:30:55Z (B, twenty-five quoted `done_at` seconds)
- Subject hub done: 2026-12-13T04:30:40Z (B, this row's fill25 brief)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 04:44:14Z, OPEN=0 each, identical zero-set (B, this row's fill25 brief)
- This study row filed: 2026-12-13T04:47:22Z (D, row-id decode `t_261213044722e96795`)
- This worktree HEAD: `aa0879d` (committer 2026-12-13T04:44:37Z), freeze by `date -u` 2026-12-13T05:05:43Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the claim it carries is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:57:01Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; filed->READY = 793 s and filed->done = 2019 s legs | When git18 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC (instant and branch) | Nothing in-clone: no `burst/t_261213035701651619` branch this run and hub note seconds are dropped in-tree (`burst/supervisor.py:102-106`, E4) | The claim second; whether a BROKER-404 recovery happened at all |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent read its brief |
| E4 | SEEN note (pytest line) | relayed as one pair-second 2026-12-13T04:10:14Z (B); pytest tail/agent/model n/p | B (second) + M (code form) | The SEEN carrier exists and precedes READY on the push path: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>`, sha from `git rev-parse HEAD` (`burst/supervisor.py:532`, `:537-538`); the payload's in-file CHECK text claims grep 39 / freshness dated=15 / suite 5093 passed at its own freeze (`studies/git18-wave256-landing-1212.md:179-203`, A-tier) | The SEEN pytest tail, agent seconds or model for this row; that the pair-second is the SEEN second rather than the READY second (one second relayed for the pair) |
| E5 | READY note (at/by/sha) | at: 2026-12-13T04:10:14Z (B pair-second); by: git18 (B allocation); sha12: n/p in this brief for git18; in-artefact stanza names first commit `eea4b2500cb1…` and labels it first (`studies/git18-wave256-landing-1212.md:207`, A-tier); companion lines quote sha12s for git12/git20/git47 that do not resolve in-clone this run (`git cat-file` fails on `1fc2c0d5987f`, `bebf41659158`, `44840c12a075`) | B + A, sha NIC | READY existence is implied by the landing under `decide()` (`superleader/land_gate.py:110`: newest READY decides, SEEN before it, no FIX after it, READY sha prefix-matched walker-side); the in-file stanza honestly labels its sha as the first commit, not a tip | The hub READY sha12 value for this row (pruned with the branch); READY->LANDED in-clone stays a band (§stages) because the hub second is B-tier and `notes_of` drops `at` |
| E6 | Landed commit = pushed tip | `050ff9d4fe0ea092c0b442093ecb78d30ed6ea9c`, committer 2026-12-13T04:27:06Z, parent `bf40ec7` (git36), author == committer, 1 file 207 insertions, ancestor of HEAD, blob `6b1ef99697db10024254b3bcc93cb6d6724dd0f5` == HEAD blob | M | The content main carries (PASS-EQUIV: landed bytes == HEAD bytes); position input for E10 | The push second itself; the builder-side split (first commit vs restate) as landed (the squash is one commit) |
| E7 | Payload content + its own CHECK text | In-file CHECK output at `studies/git18-wave256-landing-1212.md:179-203` (grep 39, freshness `dated=15 oldest=2026-12-10`, suite `5093 passed, 4 skipped, 312 xfailed` at its freeze) and READY stanza at `:207` | A (note text M in blob) | The payload's claimed evidence is present verbatim in the landed bytes (blob-equal, E6) | That those counts reproduce at this freeze (this audit re-measures only blob identity; the payload's suite count was row-side at its freeze, NIC here) |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T04:30:40Z | B (brief) | Flip instant; commit->flip = 214 s; position 19/25 | The sha the LANDED note quotes (brief quotes none for git18; the only in-segment candidate carrying the file is `050ff9d`, E6) |
| E9 | First-try / FIX rounds | `--all` grep for the subject row -> 1 commit: landed squash `050ff9d` (ancestor of HEAD); no builder branch in-clone and the payload-named first commit `eea4b2500cb1…` fails `git cat-file` this run; brief relays no FIX for git18 | M (bounded negative) + A (restate existence: `studies/git18-wave256-landing-1212.md:179,207` implies a post-first-commit restate) | One landed squash; builder objects pruned before this freeze; no FIX-labelled commit in evidence | A hub-side first-try verdict: builder commit count/times and any FIX with no surviving commit are invisible here (contrast wave256, where the live branch fingered 2 builder commits) |
| E10 | Cohort position | 19 of 25 in commit order, 19 of 25 in flip order, 19 of 25 in relayed-READY order (all 25 relayed this wave) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty-five rows; the READY-remainder seats' flips (git23 etc., brief header, not in this allocation) |
| E11 | Zero->recover context | probes 04:42:03Z + 04:44:14Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 04:47:22Z (D), 188 s after probe 2, 1002 s after the subject flip | B + D | Replacement-driven refill: one study per seat filed after the confirming probe | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1/E5/E6/E8; point on brief clocks, band in-clone)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY (pair-second) | 03:57:01Z -> 04:10:14Z | **793 s = 13m13s** (39.3% of filed->done) | D (E1 + E5, B second) |
| READY -> landed commit | 04:10:14Z -> 04:27:06Z | **1012 s = 16m52s** (82.6% of READY->done) | D (E5 + E6) |
| landed commit -> hub done | 04:27:06Z -> 04:30:40Z | **214 s = 3m34s** | D (E6 + E8) |
| READY -> LANDED (done) | **1226 s brief-clock point**, inside in-clone band **[214, 2019] s** | band bounds: READY <= landed commit on the push-then-land path (`burst/supervisor.py:532-538`) and READY >= filed decode; done 04:30:40Z minus each bound; the wave256 builder-tip bound is gone with the pruned branch (E9) | D (E1 + E5 + E6 + E8) |
| filed -> landed commit | 03:57:01Z -> 04:27:06Z | **1805 s = 30m05s** | D (E1 + E6) |
| filed -> LANDED (row age) | 03:57:01Z -> 04:30:40Z | **2019 s = 33m39s** | D (E1 + E8) |

The band is honest arithmetic, not a missing-measurement trick: the brief point (1226 s) is B-tier and the in-clone bounds are the filed decode and the landed commit, so any reader who distrusts the relay still gets [214, 2019] s. READY->commit (1012 s) is the dominant leg of the brief point; the commit->flip leg (214 s) is the small, segment-priced leg (§cohort: 17 + 139 + 58 for this seat).

## Cohort table — this drain's twenty-five allocated seats in the consecutive 25-commit segment

Tier M commit columns replayed this run at HEAD `aa0879d`; tier B READY seconds (25 of 25) and flip seconds (25 of 25) are this row's fill25 brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the consecutive 25-commit first-parent segment `c4d3a916..d1136446` (25 commits, each parent the previous, `git rev-list --count c4d3a916~1..d1136446` -> 25) joined to the brief row in each subject's `(burst agent <seat>, row <id>)` form. The segment carries **zero** interleaved non-allocated commits (wave256's segment carried 2). Fifteen allocated commits are fill23 wave255 studies (READY 03:55:16Z-04:01:54Z) and ten are fill22b wave256 studies (READY 04:08:54Z-04:11:32Z) — two queued sub-waves drained as one segment. These twenty-five are the allocated zeroed seats, not a claimed complete drain census (the brief header names a READY remainder pending lander at last scan: git23,24,25,26,28,30,34,43,48 + git37 — those wave256 squashes land at 04:40:41Z-04:44:37Z, after this segment, and are not folded in).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---:|---|---|---|---|---|---|---:|---|---|
| 1 | git27 | `t_261213034226c65250` | `c4d3a91` | 04:25:33 | 03:55:16 | 04:29:42 | 249 | 110 + 139 + 0 | 2066 / 1817 |
| 2 | git19 | `t_26121303422396d9fa` | `bae3327` | 04:25:36 | 03:55:34 | 04:29:45 | 249 | 107 + 139 + 3 | 2051 / 1802 |
| 3 | git47 | `t_26121303424232a7ee` | `25ec8af` | 04:25:39 | 03:55:39 | 04:29:48 | 249 | 104 + 139 + 6 | 2049 / 1800 (READY sha `44840c12a075`, B, NIC in-clone) |
| 4 | git32 | `t_26121303422955e897` | `38e1ddd` | 04:25:45 | 03:55:51 | 04:29:52 | 247 | 98 + 139 + 10 | 2041 / 1794 |
| 5 | git12 | `t_261213034212d6f402` | `9ba8085` | 04:25:53 | 03:56:04 | 04:30:00 | 247 | 90 + 139 + 18 | 2036 / 1789 (READY sha `1fc2c0d5987f`, B, NIC in-clone) |
| 6 | git20 | `t_261213034224f58c3b` | `9bf31d6` | 04:26:01 | 03:56:19 | 04:30:07 | 246 | 82 + 139 + 25 | 2028 / 1782 (READY sha `bebf41659158`, B, NIC in-clone) |
| 7 | git46 | `t_2612130342410a8577` | `1988898` | 04:26:05 | 03:56:28 | 04:30:11 | 246 | 78 + 139 + 29 | 2023 / 1777 |
| 8 | git33 | `t_2612130342317024d2` | `ad849b2` | 04:26:14 | 03:56:32 | 04:30:14 | 240 | 69 + 139 + 32 | 2022 / 1782 |
| 9 | git38 | `t_2612130342344027c1` | `4bbdce5` | 04:26:20 | 03:56:37 | 04:30:16 | 236 | 63 + 139 + 34 | 2019 / 1783 |
| 10 | git35 | `t_261213034232478df8` | `1b0c9e2` | 04:26:22 | 03:57:05 | 04:30:19 | 237 | 61 + 139 + 37 | 1994 / 1757 |
| 11 | git40 | `t_2612130342360618f8` | `9cc5394` | 04:26:24 | 03:57:49 | 04:30:21 | 237 | 59 + 139 + 39 | 1952 / 1715 |
| 12 | git15 | `t_2612130342182daab9` | `d2c9db8` | 04:26:27 | 03:59:46 | 04:30:23 | 236 | 56 + 139 + 41 | 1837 / 1601 |
| 13 | git13 | `t_261213034215d90125` | `544e2e4` | 04:26:31 | 04:01:01 | 04:30:25 | 234 | 52 + 139 + 43 | 1764 / 1530 |
| 14 | git45 | `t_261213034239e2e9e1` | `834b6c4` | 04:26:35 | 04:01:50 | 04:30:28 | 233 | 48 + 139 + 46 | 1718 / 1485 |
| 15 | git14 | `t_261213034216627b2f` | `6268c63` | 04:26:43 | 04:01:54 | 04:30:31 | 228 | 40 + 139 + 49 | 1717 / 1489 |
| 16 | git44 | `t_261213035728cc0bf1` | `fa3c44a` | 04:26:52 | 04:08:54 | 04:30:33 | 221 | 31 + 139 + 51 | 1299 / 1078 |
| 17 | git11 | `t_26121303565971f03b` | `66df483` | 04:26:56 | 04:09:33 | 04:30:35 | 219 | 27 + 139 + 53 | 1262 / 1043 |
| 18 | git36 | `t_2612130357194f5aeb` | `bf40ec7` | 04:27:02 | 04:09:38 | 04:30:38 | 216 | 21 + 139 + 56 | 1260 / 1044 |
| 19 | **git18 (this seat)** | **`t_261213035701651619`** | **`050ff9d`** | **04:27:06** | **04:10:14** | **04:30:40** | **214** | **17 + 139 + 58** | **1226 / 1012** |
| 20 | git22 | `t_261213035704648598` | `2b8bdf0` | 04:27:09 | 04:10:49 | 04:30:42 | 213 | 14 + 139 + 60 | 1193 / 980 |
| 21 | git49 | `t_261213035731573867` | `5b6183c` | 04:27:11 | 04:10:52 | 04:30:45 | 214 | 12 + 139 + 63 | 1193 / 979 |
| 22 | git41 | `t_261213035725c49fa1` | `e410888` | 04:27:13 | 04:10:52 | 04:30:47 | 214 | 10 + 139 + 65 | 1195 / 981 |
| 23 | git21 | `t_261213035702cce378` | `758ab55` | 04:27:16 | 04:11:20 | 04:30:49 | 213 | 7 + 139 + 67 | 1169 / 956 |
| 24 | git31 | `t_261213035716bda0c1` | `eb18fdc` | 04:27:18 | 04:11:24 | 04:30:51 | 213 | 5 + 139 + 69 | 1167 / 954 |
| 25 | git39 | `t_26121303572356c79e` | `d113644` | 04:27:23 | 04:11:32 | 04:30:55 | 212 | 0 + 139 + 73 | 1163 / 951 |

Derived cohort numbers (all stdlib, this run): allocated commit span **110 s**, flip span **73 s**, span difference **-37 s**, dwell (last allocated commit -> first allocated flip) **139 s**; lags (commit->done) n=25, min 212 s (git39), max 249 s (git27/git19/git47), band 37 s, mean 230.5 s, median 234 s. Order preservation: commit order == flip order 25/25; relayed-READY relative order == commit order 25/25 (git49/git41 tie at 04:10:52Z, resolved by commit order). Relayed READY->done (n=25): 1163-2066 s, mean 1657.8 s, median 1764 s; READY->commit (n=25): 951-1817 s, mean 1427.2 s, median 1530 s; relayed READY span 976 s (03:55:16Z-04:11:32Z) against a 110 s commit span. Tail+dwell+flush sums verified 25/25. All twenty-five landed commits: author == committer, ancestors of HEAD (measured this run); every payload is a `studies/*-landing-1212.md` addition. Sub-wave split (M+B): fill23 positions 1-15 READY->commit 1485-1817 s; fill22b positions 16-25 READY->commit 951-1078 s — the queue drained in ready order across both sub-waves, so the later sub-wave's shorter leg is queue position, not pace.

Cross-wave comparison (same decomposition): this drain — commit span 110 s, flip span 73 s, dwell 139 s, lags 212-249 s on span difference -37 s, segment consecutive 25/25 with zero interleaves; wave256 (`studies/git18-wave256-landing-1212.md:101-103`) — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s on -229 s, segment 24 commits with 2 interleaves. The lag band narrowed (37 s here vs 233 s there) because the commit span narrowed (110 vs 306 s), not because any seat sped up: dwell stays in a 116-139 s band across the two waves. Never read a per-seat speed order off these lags.

## Findings

**F1 — The relay split closed for study seats this wave: 25/25 relay a READY second.** Wave256 measured 20/22 relayed (git37 SEEN-only, git4 SL-PLAN none) and ranked the relay second. This fill25 allocation relays a second for all twenty-five study seats, including git18's pair-second 04:10:14Z. The exception class (non-study SL seats) is simply absent from this allocation, so the adoption claim is scoped: study-seat allocations now carry the second; the in-clone point still needs `notes_of` to keep `at` (rank 1).

**F2 — The 214 s lag is position arithmetic.** Span difference -37 s = flip span 73 s - commit span 110 s; git18 at position 19 pays tail 17 s + dwell 139 s + flush 58 s = 214 s. Lag band is only 212-249 s precisely because the commit span is short: tails range 0-110 s and flushes 0-73 s, nearly cancelling. Quoting a lag without its span difference and segment shape repeats the wave256 F2 error.

**F3 — READY->commit is the queue, commit->done is the tail.** Git18: 1012 s of its 1226 s READY->done (82.6%) elapsed before the landed commit existed; cohort median READY->commit is 1530 s against a 234 s median lag. The landed-commit stamps preserve ready order (25/25) and flip order (25/25), the shape of one drain working a queue — but no pass start or cadence is recorded in-clone (grep this run over `burst/`+`superleader/`+`tools/` for pass-start/cadence wording hits only unrelated `interval` uses), so the 1012 s cannot be priced as phase wait vs skipped passes (F4 of wave255, still NIC).

**F4 — First-try grading flips sign when the builder branch is pruned.** Wave256's raw `--all` count was 3 (1 squash + 2 live builder commits), corrected by ancestor-splitting. Here raw `--all` returns 1: the builder branch is gone and the payload-named first commit `eea4b2500cb1…` fails `git cat-file` this run. The squash `050ff9d` is still provable (ancestor, blob-equal, E6), but the builder-side split — first commit vs the restate the payload implies at `studies/git18-wave256-landing-1212.md:179,207` — is now A-tier text only, and the in-clone READY->LANDED band widened from a builder-tip bound to filed bounds ([291, 2393] s shape becomes [214, 2019] s here). A counter reading raw `--all` would now call this row "1 commit, first-try" for the wrong reason.

**F5 — The payload's READY stanza names its first commit and says so; the brief's sha12s name pruned builder tips.** `studies/git18-wave256-landing-1212.md:207` names `eea4b25…` as "the first commit that carried this file alone" and states the restating commit lands after it. Symmetrically, this brief quotes READY sha12s for git12 (`1fc2c0d5987f`), git20 (`bebf41659158`) and git47 (`44840c12a075`) that resolve to nothing in-clone this run — they are builder tips at push time, pruned with their branches, while the landed squashes are `9ba8085`, `9bf31d6`, `25ec8af` (M). An auditor pairing rows to commits by READY sha12 alone fails on exactly these three lines.

**F6 — Filed->READY is 39% of row age; the queue is the rest.** 793 s (39.3% of filed->done) elapsed before the relayed READY second; inside sit claim (NIC, E2), mirror recovery (NIC, E3), build (first builder commit, NIC time now, E9), pytest, push and queue. Then READY->commit 1012 s of lander queue follows. The split among claim/build/push is not observable in-clone (`notes_of` drops `at`, E4) and is not guessed.

**F7 — Zero->recover still waits for probe 2.** Probe 1 (04:42:03Z) and probe 2 (04:44:14Z) read OPEN=0 with the identical zero-set 131 s apart; this study row was filed 188 s after probe 2 (1002 s after the subject flip). Wave235's winner (file from probe 1) remains unadopted at the fourth measurement; the probe->filing leg (~188 s) is now the same order again and still small next to the 793 s filed->READY leg.

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept weights from wave251/wave255/wave256, so wave studies stay comparable). Prior winners re-checked at this freeze (M): wave256 rank 1 (keep `at` in `notes_of`, `burst/supervisor.py:102-106`) — **still unfixed**: re-read this run at HEAD `aa0879d`, the comprehension still returns only `by`/`note`; wave256 rank 2 (relay the READY second) — **adopted for study seats this wave**: 25/25 allocation lines relay one (F1), exception class absent rather than fixed; wave256 rank 3 (quote span difference, price tail+dwell+flush) — applied here (-37 s, §cohort); wave249 rank 1 (READY-stanza red-test scanner) — **still unbuilt** in the evidence reviewed this run (wave256 re-check stands; no scanner over landed stanzas was found by the reader pass); wave235 rank 1 (file refill from probe 1) — **unadopted**: filed 188 s after probe 2 (F7).

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point in-clone for every seat, and the brief relay (rank 3) stops being load-bearing. Ranked first by wave239/247/251/255/256 too; re-read this run shows it still unfixed at HEAD `aa0879d`, so it compounds every wave. One comprehension line plus a red test. |
| 2 | **Quote the span difference and price tail+dwell+flush before any lag or seat comparison** | 4 | 5 | 5 | **4.60** | F2: -37 s (73 - 110), dwell 139 s, git18 = 17 + 139 + 58 = 214 s at position 19 of 25; lag band 212-249 s is the short commit span, not pace. One subtraction kills the per-seat speed reading before it starts. Ranked above the relay on the tie-break because the relay is now adopted for study seats (F1) while this reading rule is still needed on every wave. |
| 3 | **Relay the READY second (and state SEEN-only / SL exceptions as brackets) on every allocation line** | 4 | 5 | 5 | **4.60** | F1: 25/25 study seats relayed this wave — adopted at this allocation form. Kept on the list for the exception class wave256 measured (git37 SEEN-only, git4 SL-PLAN brackets) and because a brief relay stays B-tier in-clone until rank 1 lands. |
| 4 | **Stamp the builder tip into the payload before prune, and grade first-try by ancestor squash** | 4 | 4 | 5 | **4.30** | F4/F5: raw `--all` is now 1 (pruned) vs 3 at wave256 (live) — both mislead without ancestor-splitting; three brief sha12s resolve to nothing in-clone. Recording first-vs-tip shas with times in-file (the wave256 stanza already half-does this) costs nothing and survives the prune. |
| 5 | **Stamp the squash sha + committer clock into the LANDED note and log the drain pass start** | 4 | 4 | 4 | **4.00** | F3: READY->commit (median 1530 s) cannot be priced as phase wait vs skip without a pass start (grep: none in-clone this run); the squash stamp turns the flip column M+M and makes order checks pure-git. It repairs a column, not the trail — hence rank 5. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` (`burst/supervisor.py:104-105`). Red test first on a synthetic row: events with `{'by','at','data'}`, assert `notes_of` returns the `at` unchanged (red today — dropped, re-read this run); then keep it (green). It ranks above the relay template because the relay only moves the B-tier point into the brief, while `at` makes the point exist in-clone for rows whose brief relay is missing by class.

### First executable step (follow-up builder row)

1. **Red first:** a test with a fake-board fixture (events with `by`, `at`, `data.note`) asserting `notes_of` returns each note's `at` unchanged. Watch it fail today (E4).
2. **Wire rule 1:** keep `at` in the comprehension at `burst/supervisor.py:104-105`; land it green.
3. **Verify:** the new test, then `python3 -m pytest -q` full; proven at the next wave freeze when a sibling study can quote READY->LANDED as an in-clone point for an SL seat, not a band.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief — twenty-five-seat allocation with `done_at` seconds (git18 2026-12-13T04:30:40Z, SEEN+READY 04:10:14Z), probes 04:42:03Z + 04:44:14Z OPEN=0 each, scoped landed >=1229 (cycle259), READY remainder pending lander | 2026-12-13 | row `t_261213044722e96795` brief | tool (60 d) | E4, E5, E8, E10, E11, cohort table, F1, F7 |
| S2 | Landed segment replayed this run at HEAD `aa0879d`: subject `050ff9d` (git18, parent `bf40ec7`, commit 2026-12-13T04:27:06Z, 207 insertions) inside the consecutive 25-commit segment `c4d3a916..d1136446` (04:25:33Z-04:27:23Z) with zero interleaves, author == committer for all 25, all ancestors of HEAD; subject blob == HEAD blob | 2026-12-13 | `050ff9d4fe0ea092c0b442093ecb78d30ed6ea9c` | tool (60 d) | E6, E9, E10, cohort table, F2, F4 |
| S3 | Subject payload as landed: `studies/git18-wave256-landing-1212.md` (in-file CHECK `:179-203`, READY stanza naming first commit `eea4b25…` at `:207`) | 2026-12-13 | blob `6b1ef99697db10024254b3bcc93cb6d6724dd0f5` == HEAD | tool (60 d) | E5, E7, F4, F5 |
| S4 | Push-path + note-reader code, re-read this run (posts SEEN/READY from `git rev-parse HEAD`; `notes_of` drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 532, 537-538` (HEAD `aa0879d`, 2026-12-13) | method (2 y) | E2-E5 tiering, F6, rank 1 |
| S5 | Lander rule `decide()` — newest READY decides, SEEN before it, no FIX after it, READY sha prefix-match | 2026-12-13 | `superleader/land_gate.py:110` (re-read this run) | method (2 y) | E5, E9, F4 |
| S6 | Predecessor cut, same seat, previous wave: tail+dwell+flush decomposition, relay split 20/22 by row class, live-branch first-try grading, bracket discipline | 2026-12-13 | `studies/git18-wave256-landing-1212.md:101-139` | method (2 y) | F1, F2, F4, cross-wave, lesson re-checks |
| S7 | Predecessor cut two waves back: `notes_of` winner still unfixed, READY-sha-names-base finding, pass-cadence gap | 2026-12-13 | `studies/git16-wave255-landing-1212.md` (read via wave256 citations `:241-284`) | method (2 y) | F3, F5, ranks 1/5 |
| S8 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1, E11, this-row filing |
| S9 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py:4-8, 30` | tool (60 d) | §CHECK, source classing |

Dated tally: S1-S9 = 9 dated sources, all inside their classes at the 2026-12-13 reference (oldest 2026-12-10).
Proven math (flagged, any age, not counted): every duration, span, lag, tail/dwell/flush sum, mean, median, share, bracket bound and position (stdlib `datetime` subtraction, computed this run).

## Risks

- Hub instants (pair-second 04:10:14Z, done 04:30:40Z, probes) are B-tier; a hub read could move the 1226 s point. The M bounds [214, 2019] s, blob identity, parent segment, ancestor counts and code reads do not move with it.
- The builder-tip bound that narrowed wave256's band is gone with the pruned branch (E9/F4); if the branch resurfaces elsewhere, the band could narrow — it cannot widen past filed bounds.
- The 1012 s READY->commit leg bundles lander queue, possible skipped passes, rebase-by-lander and squash; the split is NIC in-clone (no pass log, F3) and is not guessed.
- The payload's in-file CHECK numbers (grep 39, suite 5093 passed) are A-tier agent text at its freeze; this audit re-proves only blob identity (E7), not those counts at this freeze.
- First-try is a bounded negative over commits naming the row; hub-side FIX rounds with no surviving commit are invisible in-clone, and after a prune even builder-side rounds with commits are invisible (F4).
- Open counts are B-tier (per-seat OPEN=0 from two probes 131 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1229 (cycle259) is brief-tier, cited not measured.
- The `opencode.json` modification is pre-existing harness state, present before this row's first edit; it stays unstaged and is never part of the commit.

## FILES

studies/git18-wave259-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave259-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_261213035701651619` (1 line: landed squash only, E9); `git rev-parse 050ff9d:studies/git18-wave256-landing-1212.md` == `git rev-parse HEAD:studies/git18-wave256-landing-1212.md`; `git merge-base --is-ancestor 050ff9d HEAD` (exit 0); `git rev-list --count c4d3a916~1..d1136446` (25); `git cat-file -t eea4b2500cb1eae3115cc6ddd5cce22b24cf4f44` (fails: pruned, E9)

## CHECK output (measured, not claimed; checker sub-agent run at first commit `a1b1e9b`, restated here)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave259-landing-1212.md
39
# >=5 dated sources verified (9 sources S1-S9 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git18-wave259-landing-1212.md
studies/git18-wave259-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 16 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --oneline --grep=t_261213035701651619
050ff9d SL-GOAL study git18-wave256-landing-1212 [fill22b] (burst agent git18, row t_261213035701651619)
# 1 line: landed squash only; builder branch pruned in-clone this run (E9, F4)
$ git rev-parse 050ff9d:studies/git18-wave256-landing-1212.md ; git rev-parse HEAD:studies/git18-wave256-landing-1212.md
6b1ef99697db10024254b3bcc93cb6d6724dd0f5
6b1ef99697db10024254b3bcc93cb6d6724dd0f5
# PASS-EQUIV: landed blob == HEAD blob (E6); merge-base --is-ancestor exit 0
$ git rev-list --count c4d3a916~1..d1136446
25
# consecutive 25-commit segment: 15 fill23 + 10 fill22b, zero interleaves (cohort method, F2)
$ git cat-file -t eea4b2500cb1eae3115cc6ddd5cce22b24cf4f44
fatal: git cat-file: could not get object info eea4b2500cb1eae3115cc6ddd5cce22b24cf4f44
# pruned builder object named in the payload stanza (E9)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 140.25s (0:02:20)
# exit 0 on the first-commit state (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213044722e96795` @ first commit `a1b1e9bc122049ffd36d6d0e22f426944531c6cf` — the first commit that carried this file alone (1 file, 205 insertions); this restating commit lands after it, so the line and the sha it names are never the same object (stated rather than hidden). CHECK output for the row note: brief CHECK grep count **39** >= 5 (this restating edit adds date-bearing lines, so the final count is >= 39); freshness exit 0 `dated=16 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed in 140.25s (0:02:20)` (checker sub-agent run, exit 0). Subject landed commit `050ff9d4fe0ea092c0b442093ecb78d30ed6ea9c` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
