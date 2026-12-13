# git48 wave256 landing 1212: subject row t_261213025253b310fa done 2026-12-13T03:49:35Z — READY->done 2130 s as a point (1938 s READY->commit + 192 s commit->flip), position 13 of 22 in both orders, lag band 189-422 s = 233 s on a -229 s span difference, 24-commit segment with 2 interleaved, and a hygiene split that changes form: quoted shas now resolve here but name stale first-commit blobs

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave256-landing-1212` · Seat: git48 · This row: `t_261213035730f63463` (fill22b, cycle256 replacement, filed 2026-12-13T03:57:30Z by row-id decode) · Subject row: `t_261213025253b310fa` (fill15, cycle252 replacement — the row that wrote `studies/git48-wave252-landing-1212.md`; hub done 2026-12-13T03:49:35Z per this row's fill22b brief) · Landed commit in clone: `3c6f9f4b96935d7197929b6280763842c3def67f` (git-measured, ancestor of HEAD at this freeze) · In-artefact READY sha: `98dba5fa1647dba40df6d1b9d3fc9982a768b422` (resolves in this clone, carries the payload path, names the subject row — but its payload blob `9255981…` differs from the landed blob `0cadd0a…`, E5)

FILES: studies/git48-wave256-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave256-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file or directory; the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on it exits 2 — the red state of this row's check). No wave256 file for any seat exists in this clone (highest landed wave is wave255). The fill22b brief allocates this slug to seat git48 alone; the twenty-one sibling studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/` holds `study_freshness_check.py` only). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave252-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git48-wave256-landing-1212.md` answering one question: seat git48's just-landed row `t_261213025253b310fa` flipped done at 2026-12-13T03:49:35Z inside the burst_lander sweep (allocated commit window 03:41:50Z-03:46:56Z for the twenty-two allocated seats, flip window 03:48:52Z-03:50:09Z) that zeroed twenty-two seats (leader probes 03:51:09Z + 03:54:02Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition and the READY-sha hygiene scan come from this seat's `studies/git48-wave252-landing-1212.md` (2026-12-13) — the subject payload itself. Gaps only this file fills: (a) this cut audits the wave252 auditor's own landing; the quoted in-artefact sha (`98dba5f…`) resolves in this clone for the first time in five waves, but names a stale first-commit blob — path-carry is not blob-equality; (b) the cohort is twenty-two seats in a 24-commit segment with 2 interleaved commits at known positions; (c) the brief relays a plain SEEN+READY second for only 19 of 22 seats (git7 todo-form, git37 SEEN-only, git4 none) and a sha for only git39 — and that one relayed sha is blob-equal to its landed payload.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z), wall freeze `date -u` 2026-12-13T04:04:28Z at first measurement. Subject landed commit `3c6f9f4` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `7728e49` (git24), 1 file +217, diff exactly `studies/git48-wave252-landing-1212.md`, blob equal to HEAD's and to follow-up commit `0f3b99c`'s blob (`0cadd0a…`), differing from first-commit `98dba5f`'s blob (`9255981…`). Exactly one commit on HEAD names the subject row — and exactly one names each of the other twenty-one cohort rows. The twenty-two allocated commits sit in one 24-commit parent-chain segment (`6d0fb38`..`c4dedcc`, 03:41:50Z-03:46:56Z) with 2 interleaved non-allocated commits (git3-wave249 `8d0f0f3` after allocated position 6; git8 SL-X `40c812b` after position 20). The brief-relayed sha for git39 (`0e8d22e7f1be`) resolves, carries its payload, names its row, and is blob-equal to the landed payload blob — the only blob-equal quoted sha measured this wave.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the twenty-one cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) grade the READY instant/sha and the landed commit; (5) scan the cohort payloads' READY forms, testing resolve + path-carry + row-name + blob-equality; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; first-try stated as a bounded negative; cohort table complete 22/22 with the interleaved segment named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_261213025253b310fa` — the fill15 row that wrote `studies/git48-wave252-landing-1212.md` — was flipped done on the hub at 2026-12-13T03:49:35Z, 13th of the twenty-two seats zeroed in this sweep. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the sha state say about fleet hygiene?

Answer: READY->done is a measured point, 2130 s (35m30s) = 1938 s READY->landed-commit + 192 s commit->flip, because this brief relays the SEEN+READY second (2026-12-13T03:14:05Z) with no sha for git48. The landed commit (`3c6f9f4`) carries the final bytes; the in-artefact quoted sha (`98dba5f…`) resolves and names the row but carries a superseded first-commit blob (`9255981…` vs landed `0cadd0a…`). Position is 13 of 22 in both commit and flip order; the 422 s -> 189 s lag fall is the -229 s span difference plus position, not seat speed. First-try is a bounded negative. Filed->READY, 1272 s (37.4% of the 3402 s row life), is the leg no headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:52:53Z (D, row-id decode `t_261213025253b310fa`)
- Hub SEEN+READY (brief relay): 2026-12-13T03:14:05Z (B, this row's fill22b brief; no sha relayed for git48)
- Landed commit `3c6f9f4`: 2026-12-13T03:46:23Z (M, committer 2026-12-12T22:46:23-05:00)
- Sweep allocated commit window: 2026-12-13T03:41:50Z-03:46:56Z (M, twenty-two allocated commits in a 24-commit segment, 2 interleaved)
- Sweep flip window: 2026-12-13T03:48:52Z-03:50:09Z (B, twenty-two quoted `done_at` seconds)
- Subject hub done: 2026-12-13T03:49:35Z (B, this row's fill22b brief)
- Leader zero-open probes: 2026-12-13T03:51:09Z and 03:54:02Z, OPEN=0 each, identical zero-set (B, this row's fill22b brief)
- This study row filed: 2026-12-13T03:57:30Z (D, row-id decode `t_261213035730f63463`)
- This worktree HEAD: `1d13db1` (committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z), freeze by `date -u` 2026-12-13T04:04:28Z at first measurement (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:52:53Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git48 |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T03:14:05Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-13T03:14:05Z, sha not relayed for git48; stanza: branch `burst/t_261213025253b310fa` @ `98dba5fa1647dba40df6d1b9d3fc9982a768b422` (`studies/git48-wave252-landing-1212.md:213`), CHECK freeze date-only 2026-12-13 (`:186`) | B (hub at) + A (stanza text M in blob) | The stanza names its own branch/row correctly; `98dba5f…` resolves here, its tree carries the payload path, and its subject names the row; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:48-65`); the hub second makes READY->done a point | That the quoted sha names the landed bytes: `98dba5f…` carries blob `9255981…`, the landed/HEAD blob is `0cadd0a…` (M this run) — the quote is the superseded first commit, landed via follow-up `0f3b99c` (03:12:28Z, before the READY second) rebased to `3c6f9f4`; the gate's prefix-match (`superleader/land_gate.py:84,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `3c6f9f4b96935d7197929b6280763842c3def67f`, committer 2026-12-13T03:46:23Z, parent `7728e49` (git24), author == committer = B4L Fleet, 1 file +217, ancestor of HEAD, blob == HEAD blob == follow-up `0f3b99c` blob (`0cadd0a284768684c06326e51d48822cdf31dcc2`) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes == final builder bytes); position input for E9 | The push second itself; any builder-side commit split beyond the two builder objects retained in this clone (`98dba5f` 03:09:45Z, `0f3b99c` 03:12:28Z, both pre-READY) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T03:49:35Z | B (brief) | Flip instant; commit->flip = 192 s; position 13/22 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file on HEAD is `3c6f9f4`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit on HEAD names the row; 3 commits in `--all` (first `98dba5f`, follow-up `0f3b99c`, landed `3c6f9f4`); brief relays no FIX for git48 | M (bounded negative) | First-try CONSISTENCY on HEAD; no send-back commit landed. Cohort-wide: exactly 1 HEAD commit names each of the 22 rows (measured this run) | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here. Builder follow-ups in `--all` all precede the relayed READY second for the subject (03:09:45Z/03:12:28Z < 03:14:05Z) |
| E9 | Cohort position | 13 of 22 in this sweep (commit order and flip order agree, 22/22) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty-two rows; rows outside this brief's allocation |
| E10 | Zero->recover context | probes 03:51:09Z + 03:54:02Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 03:57:30Z (D) | B + D | Replacement-driven refill: the study row was filed 208 s after the second probe, 475 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY | 02:52:53Z -> 03:14:05Z | **1272 s = 21m12s** (37.4% of row life) | D (E1 + E5-B) |
| READY -> landed commit | 03:14:05Z -> 03:46:23Z | **1938 s = 32m18s** (91.0% of READY->done) | D (E5-B + E6) |
| landed commit -> hub done | 03:46:23Z -> 03:49:35Z | **192 s = 3m12s** | D (E6 + E7) |
| READY -> LANDED (done) | **2130 s = 35m30s, a point** | 1938 + 192, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 02:52:53Z -> 03:49:35Z | **3402 s = 56m42s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (1938 s of push/rebase-by-lander/queue before the commit exists on main — the cohort commits begin 1731 s after the first relayed READY, so this leg is mostly batch-start wait; 192 s of flip drain after it) and are reported separately, never pooled.

## Cohort table — this sweep's twenty-two allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `1d13db1`; tier B READY seconds and flip seconds are this row's fill22b brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty-two commits sit in a 24-commit parent-chain segment (`6d0fb38`..`c4dedcc`, 03:41:50Z-03:46:56Z) with 2 interleaved non-allocated commits: git3-wave249 (`8d0f0f3`, row `t_261213021024f1ec2f`) between allocated positions 6 and 7, and git8 SL-X I-s07 (`40c812b`, row `t_261213031615d4d066`) between positions 20 and 21. These twenty-two are the allocated zeroed seats, not a claimed complete drain census. Tier warnings, stated here and never pooled: git7's READY instant is relayed in todo form ("SEEN+READY in todo 03:20:59Z"); git37 relays a SEEN second only (03:13:18Z, "READY per notes", no READY second) so its READY->done 2142 s is a SEEN->done bracket, not a point; git4 relays no READY second at all. All three are excluded from every READY statistic below; their commit->flip lags (commit-measured) stay in the lag statistics. The regular set is n=19.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|
| 1 | git26 | `t_26121302363561f1b6` | `6d0fb38` | 03:41:50 | 03:12:59 | 03:48:52 | 422 | 306 + 116 + 0 | 2153 / 1731 |
| 2 | git21 | `t_26121302362995f3c4` | `e0b56c2` | 03:42:18 | 03:13:07 | 03:48:54 | 396 | 278 + 116 + 2 | 2147 / 1751 |
| 3 | git23 | `t_2612130236322baf43` | `104e79c` | 03:42:40 | 03:13:11 | 03:48:57 | 377 | 256 + 116 + 5 | 2146 / 1769 |
| 4 | git37 | `t_26121302523735ff0f` | `fc75803` | 03:43:03 | 03:13:18 SEEN only | 03:49:00 | 357 | 233 + 116 + 8 | 2142 (bracket) / 1785 (bracket) |
| 5 | git18 | `t_261213023624d07444` | `ffa2d2e` | 03:44:11 | 03:13:21 | 03:49:02 | 291 | 165 + 116 + 10 | 2141 / 1850 |
| 6 | git36 | `t_261213025235a2ebb0` | `d5f850c` | 03:44:35 | 03:13:29 | 03:49:04 | 269 | 141 + 116 + 12 | 2135 / 1866 |
| 7 | git49 | `t_26121302364470b6be` | `42f1044` | 03:45:20 | 03:13:29 | 03:49:09 | 229 | 96 + 116 + 17 | 2140 / 1911 |
| 8 | git30 | `t_261213023640935da3` | `3a6e73d` | 03:45:39 | 03:13:31 | 03:49:11 | 212 | 77 + 116 + 19 | 2140 / 1928 |
| 9 | git31 | `t_26121302523165c897` | `86cff6c` | 03:45:53 | 03:13:44 | 03:49:13 | 200 | 63 + 116 + 21 | 2129 / 1929 |
| 10 | git39 | `t_2612130252406aa782` | `ab08292` | 03:46:02 | 03:13:47 (sha `0e8d22e7f1be`) | 03:49:18 | 196 | 54 + 116 + 26 | 2131 / 1935 |
| 11 | git41 | `t_26121302524357d880` | `47a08d8` | 03:46:10 | 03:13:49 | 03:49:23 | 193 | 46 + 116 + 31 | 2134 / 1941 |
| 12 | git24 | `t_261213023634efe8a3` | `7728e49` | 03:46:18 | 03:14:04 | 03:49:30 | 192 | 38 + 116 + 38 | 2126 / 1934 |
| 13 | **git48 (this seat)** | **`t_261213025253b310fa`** | **`3c6f9f4`** | **03:46:23** | **03:14:05** | **03:49:35** | **192** | **33 + 116 + 43** | **2130 / 1938** |
| 14 | git43 | `t_261213025245938eb0` | `aaabd3f` | 03:46:27 | 03:14:57 | 03:49:38 | 191 | 29 + 116 + 46 | 2081 / 1890 |
| 15 | git25 | `t_261213022409251381` | `72991bd` | 03:46:32 | 03:15:06 | 03:49:41 | 189 | 24 + 116 + 49 | 2075 / 1886 |
| 16 | git28 | `t_26121302363768d33d` | `21480f4` | 03:46:35 | 03:15:25 | 03:49:46 | 191 | 21 + 116 + 54 | 2061 / 1870 |
| 17 | git34 | `t_261213025234bef7b2` | `6cdef9b` | 03:46:37 | 03:16:49 | 03:49:49 | 192 | 19 + 116 + 57 | 1980 / 1788 |
| 18 | git44 | `t_261213025247e1fada` | `f1fac98` | 03:46:40 | 03:19:02 | 03:49:51 | 191 | 16 + 116 + 59 | 1849 / 1658 |
| 19 | git22 | `t_2612130236304f10c9` | `d0a3d95` | 03:46:42 | 03:19:35 | 03:49:54 | 192 | 14 + 116 + 62 | 1819 / 1627 |
| 20 | git7 | `t_2612130210274fc7e0` | `8a83fa5` | 03:46:47 | 03:20:59 in todo | 03:49:58 | 191 | 9 + 116 + 66 | 1739 (todo-tier, excluded) / 1548 (todo-tier) |
| 21 | git11 | `t_2612130236131adfce` | `4697ed7` | 03:46:52 | 03:22:49 | 03:50:06 | 194 | 4 + 116 + 74 | 1637 / 1443 |
| 22 | git4 | `t_2612130316211fa328` | `c4dedcc` | 03:46:56 | none relayed | 03:50:09 | 193 | 0 + 116 + 77 | — / — |

Derived cohort numbers (all stdlib, this run): allocated commit span **306 s**, flip span **77 s**, span difference **-229 s**, dwell (last allocated commit -> first allocated flip) **116 s**; lags n=22, min 189 s, max 422 s, band 233 s, mean 238.6 s, median 193.5 s; order preservation 22/22; the lag fall is steep for the first nine positions (422 s -> 200 s, tail-dominated) then flat at 189-196 s from position 10 on — the band is construction (span difference) plus the early tail, not a per-seat speed order. Relayed READY->done for the regular nineteen (git7 todo-tier, git37 SEEN-bracket, git4 none excluded): 1637-2153 s, mean 2060.7 s, median 2130 s; git48's 2130 s sits exactly at the median because its READY second is mid-window, not because its queue leg is seat-specific. READY->commit for the nineteen regular seats spans 1443-1941 s (498 s) while their READY seconds span 590 s (03:12:59Z-03:22:49Z): the first allocated commit (03:41:50Z) starts 1731 s after the first relayed READY, so the pre-commit leg is dominated by batch-start wait shared by the whole sweep. All twenty-two landed commits: author == committer = B4L Fleet, ancestors of HEAD, each the sole HEAD commit naming its row (measured this run).

Cross-wave comparison (same decomposition): wave256 — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s on span difference -229 s, segment 24 commits with 2 interleaved; wave252 (`studies/git48-wave252-landing-1212.md:93`) — commit span 63 s, flip span 41 s, dwell 132 s, lags 172-195 s on -22 s, segment 15 consecutive commits; wave249 — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on -81 s, segment 24 commits with 4 interleaved; wave240 — dwell 121 s. Dwell now reads 116-147 s across five waves (116 s here, the low end): the lander's post-commit wait stays the stable pacing number, while the lag band widens with the commit span. Subject READY->commit rose from 615 s (wave252) to 1938 s (wave256) because this sweep's batch started ~29 minutes after the first READY, not because git48 slowed — READY->commit for the whole regular cohort (1443-1941 s) rose with it.

## READY hygiene across the cohort (measured 2026-12-13, extends the wave252 0-of-15 scan)

Machine-checkable means a stanza quoting a sha that (a) resolves in this clone, (b) whose tree carries that seat's payload file, and (c) whose subject names that seat's row — plus, new this wave, (d) whose payload blob equals the landed commit's payload blob. (a)-(c) are wave252's test; (d) is forced by this wave's measurement (below). Payload READY sections read at HEAD blobs this run; every quoted own sha and the one brief-relayed sha were tested with `git cat-file -t`, `git cat-file -e <sha>:<path>` and `git rev-parse <sha>:<path>` vs the landed commit.

| Seat(s) | Payload / relay | Quoted own sha | (a) Resolves? (b) Carries path? (c) Names row? (d) Blob == landed? | Verdict |
|---|---|---|---|---|
| **git48** | `studies/git48-wave252-landing-1212.md:213` | `98dba5fa1647dba40df6d1b9d3fc9982a768b422` | YES / YES / YES / **NO** (`9255981…` vs `0cadd0a…`) | red on (d): resolves-but-stale first-commit blob |
| git7 | `studies/git7-wave249-landing-1212.md:192` | `b33b2904ab650c4c5a4c665ffd3025123f42b278` | YES / YES / YES / **NO** (`a74a1fd…` vs `c140fd6…`) | red on (d) |
| git18 | `studies/git18-wave251-landing-1212.md:198` | `c8d8173aee96809a8d11c50524192554b7ce8d52` | YES / YES / YES / **NO** (`7a0f219…` vs `68cfb57…`) | red on (d) |
| git23 | `studies/git23-wave251-landing-1212.md:246` | `7486a00b41fe6f4971a80c756972d0d53ba9750e` | YES / YES / YES / **NO** (`eb82fe3…` vs `a410480…`) | red on (d) |
| git28 | `studies/git28-wave251-landing-1212.md:273` | `9f1b4638fed8274bcd7ea21665cf370dad469aa3` | YES / YES / YES / **NO** (`02c993b…` vs `1d5e6f2…`) | red on (d) |
| git31 | `studies/git31-wave252-landing-1212.md:372` | `1a7fdb6a5029c809ee5d942cfbe4085e73e29efd` | YES / YES / YES / **NO** (`44d4773…` vs `b3c7bcf…`) | red on (d) |
| git36 | `studies/git36-wave252-landing-1212.md:439` (code-block READY form) | `1591c5977376…` | YES / YES / YES / **NO** (`ebd4f8a…` vs `a59915e…`) | red on (d) |
| git39 | `studies/git39-wave252-landing-1212.md:396` + brief relay `0e8d22e7f1be` | `0d2ffd01a828…` / `0e8d22e7f1be…` | in-artefact: YES/YES/YES/**NO** (`d1b54a8…` vs `b489cbd…`); relay: YES / YES / YES / **YES** (`b489cbd…` == landed) | in-artefact red on (d); **brief relay green on all four** (final builder tip, rebased unchanged) |
| git41 | `studies/git41-wave252-landing-1212.md:292-293` | `fa839093f85757158b1042897d0bb169492eac5a` | YES / YES / YES / **NO** (`ce9bf67…` vs `d68be09…`) | red on (d) |
| git43 | `studies/git43-wave252-landing-1212.md:389` | `d47788fa46dc…` | YES / YES / YES / **NO** (`de3b558…` vs `505e186…`) | red on (d) |
| git25 | `studies/git25-wave250-landing-1212.md:288` | `fead2d08ae95…` (@ HEAD at freeze) | YES / **NO** / **NO** / n/a | red: resolves-but-wrong-row (git34-wave249 landed commit) |
| git26 | `studies/git26-wave251-landing-1212.md:217` | `fead2d08ae95…` (@ HEAD at freeze) | YES / **NO** / **NO** / n/a | red: resolves-but-wrong-row |
| git44 | `studies/git44-wave252-landing-1212.md:165` | `fead2d08…` (@ HEAD at freeze) | YES / **NO** / **NO** / n/a | red: resolves-but-wrong-row |
| git11, git21, git22, git24, git30, git34, git37, git49 | payload READY sections defer the sha to the row note / no sha in artefact (`:334`, `:179`, `:179`, `:198`, `:477`, `:295`, `:481`; git49 ends at its CHECK section, `:377-386`, with no READY stanza) | — | n/a | red: no own sha in artefact |
| git4 | landed payload is `docs/next_rows/E-c6-finish-line-endpoint.md` + `F-c13-one-goal-one-source.md` (15 lines each, no READY text) | — | n/a | n/a: non-study row, no READY stanza form |

0 of 10 in-artefact quoted own shas are blob-equal to their landed payload; 3 quoted shas resolve to the wrong row's commit (freeze-HEAD quotes); 8 payloads carry no own sha; 1 is a non-study row. The single brief-relayed sha (git39 `0e8d22e7f1be`) passes all four legs — it is the final builder tip, whose rebased content is the landed blob. Builder objects resolve in this clone this wave (retained via `--all` refs; wave252 measured them absent), which changes legs (a)-(c) from red to green for ten seats but exposes leg (d) as the real discriminator: a sha embedded in a file can never name the commit that lands the file, and first-commit quotes name superseded v1 bytes wherever a restating follow-up exists — which is every passing case here. No test in `tests/` scans landed payload READY stanzas for resolve+tree+row+blob match (grep `cat-file` over `tests/` finds only study prose embedded in survey test files, measured this run). Fifth consecutive measured wave: wave232 wrong-row, wave240 wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15 (all-absent plus wrong-row), wave256 0 of 10 blob-equal (all-resolving but stale) with deferral/wrong-row legs unchanged.

## Findings

**F1 — The sha split persists and changes form: quotes now resolve, but name stale bytes.** The subject row's chain carries `98dba5f…` (in-artefact, resolves, names the row, blob `9255981…` ≠ landed `0cadd0a…`), no brief-relayed sha, and `3c6f9f4` (landed commit, the only HEAD commit carrying the final file). Cohort-wide: ten in-artefact first-commit quotes all resolve and carry the path yet all ten are blob-stale; three freeze-HEAD quotes resolve to another row's commit; eight defer; the one brief-relayed sha (git39) is blob-equal because it names the final builder tip, not the first commit. Wave252's (a)-(c) test would pass ten seats this wave; leg (d) fails all ten. Any single-sha citation from this chain is still wrong unless the reader picks the landed commit — or the final builder tip with blob equality proven.

**F2 — READY->LANDED is a point (2130 s) whose dominant leg is batch-start wait, and it ballooned.** 1938 s (91.0%) elapsed between the hub READY second and the landed commit existing on main; only 192 s (9.0%) is commit->flip. Wave252's subject read 615 s + 173 s = 788 s. The cohort agrees: regular READY->commit spans 1443-1941 s (median 1870 s) while lags sit at 189-196 s from position 10 on. The first allocated commit starts 1731 s after the first relayed READY (03:12:59Z), so the pre-commit leg is mostly the lander's batch-start wait shared by all twenty-two seats — pooling it as a per-seat "READY->LANDED wait" hides the batch schedule the fleet can actually move.

**F3 — The falling lag band is arithmetic on a known-interleave segment.** Span difference -229 s = flip span 77 s - commit span 306 s; the lag band is 233 s, steep through position 9 (tail-dominated: 306 s of commit span) and flat 189-196 s thereafter (one 194 s and 196 s bump over the 189 s floor). The segment is 24 commits with exactly 2 interleaved non-allocated commits at measured positions — say which, every time; unlabelled, the interleave looks like a 48 s commit gap (positions 4->5). Git48's 192 s is the lag median (193.5 s) and its position (13th, tail 33 s), not its speed. Dwell is again the stable number: 116 s here, 132 s in wave252, 133 s in wave249, inside a 116-147 s five-wave band.

**F4 — Filed->READY is 37.4% of this row's life and remains the least instrumented leg.** 1272 s from filing (2026-12-13T02:52:53Z) to the hub READY second, against 2130 s READY->done. Inside that 1272 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second. The share fell versus wave252 (60.7%) only because READY->commit ballooned, not because the leg got instrumented.

**F5 — First-try is a bounded negative, cohort-wide, with builder follow-ups visible.** Exactly one HEAD commit names the subject row, and exactly one names each of the other twenty-one cohort rows; the brief relays no FIX for any of the twenty-two. In `--all` the subject row has three objects (`98dba5f` first, `0f3b99c` restating follow-up naming the first sha, landed `3c6f9f4`); both builder commits precede the relayed READY second (03:09:45Z/03:12:28Z < 03:14:05Z), so they are pre-READY restatements, not post-READY FIX rounds. This is consistency with a first READY for the whole sweep, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** The last flip (git4) landed at 03:50:09Z; probe 03:51:09Z read 60 s after it and probe 03:54:02Z 173 s after the first, both OPEN=0 with the identical zero-set; this study row was filed 208 s after the second probe. Same shape as wave252 (probes 02:47:23Z + 02:49:52Z, row filed 181 s later) and wave249 (~206 s). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~180-210 s from second probe) is stable across waves — it is not the bottleneck the probes make it look like.

**F7 — The READY-second relay is complete in form but tier-mixed (19 plain + 1 todo + 1 SEEN-only + 1 none of 22); sha relay is 1 of 22 and that one passes.** This brief relays a plain SEEN+READY second for nineteen seats, git7 in todo form (03:20:59Z), git37 SEEN-only, and git4 none. Pooling git7's 1739 s or git37's 2142 s bracket with the regular nineteen (1637-2153 s) would move the mean without adding information; the exclusions are stated in the cohort table. The sole relayed sha (git39 `0e8d22e7f1be`) resolves, carries, names, and is blob-equal — proof that relaying the final builder tip (not the first commit) is the quotable form. Zero code, available on the next brief.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test waves249/252 ranked first and wave256 re-specifies: scan every landed payload's READY stanza (and every brief-relayed READY sha) and fail when the quoted sha does not resolve here, does not carry that payload's path in its tree, names another row's commit, OR its payload blob differs from the landed commit's payload blob.** Wave256 measures 0 of 10 in-artefact quotes blob-equal (all resolve and name their row — wave252's three legs pass, leg (d) fails all ten), 3 wrong-row freeze-HEAD quotes, 8 deferrals, and the sole brief relay (git39) green on all four because it names the final builder tip. Fifth consecutive measured wave with no scanner in `tests/` (grep `cat-file` finds only embedded study prose) — a fault corrected five times in prose gets a test (S07). First testable step: for each `studies/*-landing-1212.md` READY quote, assert resolve + tree-carries-path + subject-names-row + blob-equality against the HEAD commit naming that row; red on `98dba5f…` (blob `9255981…` ≠ `0cadd0a…`) and on `fead2d08…`, green on git39's relay `0e8d22e7f1be` and on landed squashes. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the final builder tip sha (not the first commit), labelled by tier — seconds for every seat, sha for every seat.** This brief: 19 plain seconds + git7 todo-form + git37 SEEN-only + git4 none; sha 1 of 22 (git39, blob-equal = the quotable form, F7). The second is what makes READY->done a point (2130 s here, F2) instead of a bracket; the tip sha is what makes the chain falsifiable (lesson 1's green case). Zero code, available on the next brief. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference and the segment interleave before any lag comparison.** Wave256: -229 s (77 - 306), so the 422 s -> 189 s fall is construction and git48's 192 s is position 13 (the median), not speed (F3); the segment is 24 commits with 2 interleaved at named positions — say which, every time. One subtraction plus one interleave count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners, and name batch-start wait inside the first.** 1938 s vs 192 s here (F2, 91.0% pre-commit); the batch started 1731 s after the first READY, so the pre-commit leg is a shared schedule, not a per-seat queue. The wave252->wave256 subject rise (615 s -> 1938 s) is batch timing; pooling hides the schedule the fleet can actually move. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->claim leg is NIC this cut (E2) while 37.4% of row life sits in filed->READY (F4); without it, that leg cannot be split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — the READY-stanza red test, still unbuilt after five measured waves, now re-specified with the blob-equality leg.** Wave232 ranked it first on a wrong-row instance; wave240 supplied the second instance from the diagnosing seat itself; wave249 supplied the third measurement (0 of 20, all-absent); wave252 the fourth (0 of 15, all-absent plus wrong-row) and confirmed no scanner exists in `tests/`; wave256 supplies the fifth (0 of 10 blob-equal despite resolving) and the green exemplar (git39's relayed final tip) that defines the passing form. Lesson 2 (23) is the zero-code half and should ship with the next brief regardless; lesson 1 wins the rank because it is the only option that makes the sha chain falsifiable in CI rather than in studies.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the 03:14:05Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 2130 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The 1938 s READY->commit leg bundles push, rebase-by-lander, queue and batch-start wait; the split among those is not observable in-clone and is not guessed. The batch-start reading rests on the first allocated commit time (03:41:50Z, M) minus the first relayed READY second (03:12:59Z, B).
- Git37's relay is SEEN-only and git7's is todo-form, relayed by the same brief line shape as the nineteen plain seconds; every READY statistic in this study excludes both (and git4, which relays none), and if their tiers are in fact the same SEEN+READY second, then git37's 2142 s bracket and git7's 1739 s point belong in the cohort mean — the exclusions are stated, reversible, and the raw pairs are in the cohort table either way.
- Builder objects resolve in this clone via retained `--all` refs; a fresh clone that prunes them would fail legs (a)-(c) for the ten passing seats instead. Leg (d) (blob-equality) is clone-independent for the subject and the nine measured peers, and is the leg the ranked test must assert.
- The in-artefact stanza carries no instant (date-only freeze, `studies/git48-wave252-landing-1212.md:186`), so no stanza->hub gap is computed this cut; neither its sha nor a date is used for the hub leg.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from two probes 173 s apart, identical zero-set); no absolute board count is claimed.
- The twenty-two-seat cohort is this brief's allocation; it happens to form a known 24-commit segment in-clone, but rows outside the allocation with flips in the same window are not folded into the wave statistics. Scoped landed >=1192 (cycle256) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief: twenty-two-seat allocation with `done_at` seconds (git26 2026-12-13T03:48:52Z … git4 03:50:09Z; git48 03:49:35Z); SEEN+READY relays for 19 plain seats (git48 03:14:05Z), git7 in-todo 03:20:59Z, git37 SEEN-only 03:13:18Z, git39 sha `0e8d22e7f1be`; probes 03:51:09Z + 03:54:02Z OPEN=0 each; scoped landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, cohort table, F6, F7 |
| S2 | Landed commits replayed this run at HEAD `1d13db1`: `3c6f9f4` (git48, parent `7728e49`, commit 2026-12-13T03:46:23Z, +217) and the twenty-one cohort commits `6d0fb38`…`c4dedcc` in a 24-commit segment (03:41:50Z-03:46:56Z) with interleaved `8d0f0f3` (git3) and `40c812b` (git8 SL-X), author == committer = B4L Fleet, all ancestors of HEAD; subject blob == HEAD blob == `0f3b99c` blob (`0cadd0a…`) ≠ `98dba5f` blob (`9255981…`) | 2026-12-13 | tool (60d) | E6, E8, E9, cohort table, F2-F5 |
| S3 | In-artefact READY stanza + CHECK freeze in the subject payload: `studies/git48-wave252-landing-1212.md:186` (freeze date 2026-12-13 at HEAD `fead2d0`) and `:213` (READY branch @ `98dba5fa…`); resolves, carries path, names row, blob differs from landed (measured this run) | 2026-12-13 | tool (60d) | E5, F1, hygiene scan |
| S4 | Cohort payload READY sections read at HEAD blobs this run: git7 `:192`, git11 `:334`, git18 `:198`, git21 `:179`, git22 `:179`, git23 `:246`, git24 `:198`, git25 `:288`, git26 `:217`, git28 `:273`, git30 `:477`, git31 `:372`, git34 `:295`, git36 `:439`, git37 `:481`, git39 `:396`, git41 `:292-293`, git43 `:389`, git44 `:165`, git48 `:213`, git49 `:377-386` (no READY stanza), git4 docs (no READY text); ten quoted shas resolve+carry+name but are blob-stale, three resolve to the wrong row, git39's relayed `0e8d22e7f1be` is blob-equal | 2026-12-13 | tool (60d) | Hygiene scan, F1, F7, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha from `git rev-parse HEAD`) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:84,110-145` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84, used :142) | 2026-12-13 | tool (60d) | E5, E8, F5 |
| S7 | tool `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, hygiene scan form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T02:52:53Z; this row -> 2026-12-13T03:57:30Z | 2026-12-10 | method (2y) | E1, E10 |
| S9 | `studies/git48-wave252-landing-1212.md` (git48, 2026-12-13) — predecessor cut and subject payload: 0-of-15 hygiene scan, clean 15-commit segment, tail+dwell+flush method, first READY-stanza-test ranking, dwell 132 s | 2026-12-13 | method (2y) | F1-F7, lessons, cross-wave |
| S10 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — earlier cut: 0-of-20 hygiene scan, 24-commit segment with interleave, dwell 133 s | 2026-12-13 | method (2y) | F3, cross-wave |
| S11 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F1, lesson 1 |
| S12 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave256-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave256-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log HEAD --grep=t_261213025253b310fa --oneline` (1 line); `git rev-parse 3c6f9f4:studies/git48-wave252-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave252-landing-1212.md`; `git rev-parse 98dba5f:studies/git48-wave252-landing-1212.md` differs (stale blob); `git log --reverse 6d0fb38^..c4dedcc --oneline` (24 lines, 2 interleaved)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `1d13db1`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave256-landing-1212.md
46
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference); count is final-state (the READY paragraph below itself carries dated lines)
$ python3 tools/study_freshness_check.py studies/git48-wave256-landing-1212.md
studies/git48-wave256-landing-1212.md: dated=24 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 24 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log HEAD --grep=t_261213025253b310fa --oneline
3c6f9f4 SL-GOAL study git48-wave252-landing-1212 [fill15] (burst agent git48, row t_261213025253b310fa)
# exactly one HEAD commit names the subject row -> first-try bounded negative (E8, F5)
$ git rev-parse 3c6f9f4:studies/git48-wave252-landing-1212.md ; git rev-parse HEAD:studies/git48-wave252-landing-1212.md ; git rev-parse 98dba5fa1647dba40df6d1b9d3fc9982a768b422:studies/git48-wave252-landing-1212.md
0cadd0a284768684c06326e51d48822cdf31dcc2
0cadd0a284768684c06326e51d48822cdf31dcc2
9255981079e19f7fd94aed02b1cc9e45a2a3d813
# PASS-EQUIV landed==HEAD blob; quoted first-commit blob differs (E5, E6, F1)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 98.62s (0:01:38)
# suite green on the checker sub-agent's run (exit 0); this row adds one studies file and no code. The follow-up commit below changes only the READY sha12 token in this file.
```

## READY

READY: branch `burst/t_261213035730f63463` @ `337bfc40fe72` — the first commit that carried this file alone (1 file, 225 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F1's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **46** >= 5; freshness exit 0 `dated=24 oldest=2026-12-10 reference=2026-12-13`; full suite at first state `5093 passed, 4 skipped, 312 xfailed in 98.62s` (checker sub-agent run, exit 0), re-run on this final text before the RESULT line. Subject landed commit `3c6f9f4b96935d7197929b6280763842c3def67f` (git-measured, ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave256-landing-1212.md (new — this file only)
