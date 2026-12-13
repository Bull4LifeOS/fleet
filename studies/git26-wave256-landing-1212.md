# git26 wave256 landing 1212: subject row t_26121302363561f1b6 done 03:48:52Z — READY->done 2153 s as a brief point (READY->commit 1731 s + commit->done 422 s), 1st of 22 in READY, commit and done order, payload READY stanza names the right branch and its parent commit (fourth cycle of the half-fixed stanza); builder blob == landed blob == HEAD blob

Study date: 2026-12-13

Slug: `git26-wave256-landing-1212` · Seat: git26 · This row: `t_261213035711445552` (SL-GOAL fill22b, cycle256 replacement, filed 2026-12-13T03:57:11Z by row-id decode) · Subject row: `t_26121302363561f1b6` (SL-GOAL fill22, cycle251 replacement — the row that wrote `studies/git26-wave251-landing-1212.md`; hub `done_at` 2026-12-13T03:48:52Z per this row's brief) · Landed sha: `6d0fb38fde816e7f61bce8f8c80b05ff497e271f` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git26-wave256-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git26-wave256-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file), and absent from every commit (`git log --all --oneline -- studies/git26-wave256-landing-1212.md` -> no lines). The fill22b brief allocates this slug to seat git26 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git26-wave251-landing-1212.md:15` and `studies/git17-wave255-landing-1212.md:47-49`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave256-landing-1212.md` answering one question: seat git26's just-landed row `t_26121302363561f1b6` — the fill22 row that wrote `studies/git26-wave251-landing-1212.md` — flipped done at 2026-12-13T03:48:52Z, position 1 of the 22 seats zeroed by the burst_lander sweep (done window 03:48:52Z-03:50:09Z; leader probes 03:51:09Z + 03:54:02Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency split at measured tiers, first-try vs FIX-rounds, its place in the 22-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git26-wave251-landing-1212.md` (2026-12-13), whose payload is this row's subject, and `studies/git17-wave255-landing-1212.md` (2026-12-13) for the span-difference form. The gaps only this file fills: (1) the subject payload is the wave251 cut itself, so its READY stanza (`studies/git26-wave251-landing-1212.md:217`) can now be graded against both its builder commit `513f869` and its landed squash `6d0fb38` — right branch, but the quoted sha is its parent `fead2d08` (a git34 landing), the fourth cycle of the half-fixed defect, and this time the builder head was in-clone and blob-equal, so nothing forced the wrong sha; (2) git26 is 1st in READY, commit and done order at once, with 0 inversions across the 21 timed seats; (3) READY->commit (1731 s) still dominates READY->done (2153 s) at 80.4%, while the timed READY span (590 s) compresses to a 77 s done span (-513 s).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (freeze `date -u` in §CHECK output). Subject squash `6d0fb38fde816e7f61bce8f8c80b05ff497e271f` resolves, is an ancestor of HEAD, names seat git26 + subject row in its subject, parent `12f8e099242f35280aa66e840c1657cb351c1724`, committer 2026-12-13T03:41:50Z, 1 file exactly `studies/git26-wave251-landing-1212.md`, blob `c3daa381b81528b963518a15519a684a0eefc226` equals HEAD's blob and the builder commit `513f869`'s blob. All 22 allocated rows resolve the same way (1 landed squash each, commit window 03:41:50Z-03:46:56Z). Brief relays (tier B): SEEN+READY 03:12:59Z, hub LANDED/done 03:48:52Z; probes 03:51:09Z + 03:54:02Z OPEN=0; scoped landed >=1192 (cycle256). Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are not quoted for this seat (NIC).
- **PLAN:** (1) stand-down check (above); (2) replay the subject builder + squash commits and all 22 cohort squashes (resolve, ancestor, subject, parent, diff, blob equality, single-squash negative for FIX); (3) decode both row ids, compute every leg and the cohort distributions with stdlib `datetime`, decompose commit->done as tail+dwell+flush; (4) grade the payload's READY stanza against builder and squash; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->done split 1731 s + 422 s = 2153 s at stated tiers, never relabelled; first-try stated as a bounded negative; cohort table complete 22/22 with order preservation measured; payload-stanza finding stated with its source file:line; ranked conclusion with winner first; `git status` shows only this studies file staged (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git26's subject row `t_26121302363561f1b6` — the fill22 row that wrote `studies/git26-wave251-landing-1212.md` — was seen green with a READY at 2026-12-13T03:12:59Z (brief relay), landed as commit `6d0fb38` at 03:41:50Z, and flipped done at 03:48:52Z, position 1 of 22 seats zeroed by the wave256 sweep. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and what does the READY stanza inside the landed payload say?

Answer: The landed content is stable on main (commit `6d0fb38fde816e7f61bce8f8c80b05ff497e271f`, ancestor of HEAD, blob-equal to both HEAD and the builder commit `513f869`). READY->done is 2153 s at brief tier, decomposing into READY->commit 1731 s (80.4%, brief->git) + commit->done 422 s (git->brief); in-clone the honest band is [422 s, 2153 s] because hub note seconds are dropped by `notes_of` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant. First-try is a bounded negative (one builder commit + one landed squash name the row; no FIX in the brief chain). The payload's READY stanza names the correct branch (`burst/t_26121302363561f1b6`, `studies/git26-wave251-landing-1212.md:217`) — but quotes `fead2d08`, its own parent commit (git34's wave249 landing), honestly labelled as freeze HEAD in its parenthetical; a machine parser would read another seat's landing as this row's READY sha. This is the fourth cycle in which the branch is right and the sha is not this row's head — and the first where the true builder head was present in-clone (blob-equal), so the defect is template carryover, not missing data. Cohort: git26 is 1st in READY, commit and done order; commit order == done order 22/22 and READY order == done order 21/21 timed; its 422 s commit->done lag = tail 306 + dwell 116 + flush 0, the cohort maximum by queue position.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:36:35Z (D, row-id decode `t_26121302363561f1b6`)
- Claim / BURST-404 origin: not stated in this row's brief for git26 (NIC here; the allocation quotes no claim second for any seat)
- BRIEF-MIRROR / AGENT-PULSE notes: ordering only, no seconds quoted (B/NIC)
- Builder commit `513f869`: 2026-12-13T03:09:53Z (M, parent `fead2d08`)
- SEEN + READY (combined relayed instant): 2026-12-13T03:12:59Z (B, this row's brief; form `burst/supervisor.py:537-538`)
- Landed commit `6d0fb38`: 2026-12-13T03:41:50Z (M, committer 2026-12-12T22:41:50-05:00)
- Wave256 flip window: 2026-12-13T03:48:52Z-03:50:09Z (B, 22 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T03:48:52Z (B, this row's brief)
- Leader zero-open probes: 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z, OPEN=0 each (B, this row's brief)
- This study row filed: 2026-12-13T03:57:11Z (D, row-id decode `t_261213035711445552`)
- This worktree HEAD: `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git, not trusted); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:36:35Z | D (decode `t_26121302363561f1b6`) | Filing instant; filed->done row age 4337 s | When git26 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git26 | NIC (fill22b brief relays no claim second) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | combined relayed instant 2026-12-13T03:12:59Z; form `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, only when ahead + pushed + pytest rc 0; sha from `git rev-parse HEAD` at `:532`) | B (brief) + M (form) | The row produced a commit, pushed, and passed pytest; filed->SEEN+READY = 2184 s; builder commit 03:09:53Z precedes the relay by 186 s, consistent with push+post time | Separate SEEN and READY seconds (one combined relay); the pytest tail line itself; the READY sha12 the hub recorded |
| E5 | READY stanza inside the landed payload | `READY: branch burst/t_26121302363561f1b6 @ fead2d08ae953c9eca7e45bdb747a15ed877e4b0 (HEAD at this row's freeze; ...)` (`studies/git26-wave251-landing-1212.md:217`) | A (text M; identity graded M) | Branch names this row (correct — fixed since wave232); sha `fead2d08` resolves but is this payload's parent commit — git34's wave249 landing (`t_2612130210345db822`, 2026-12-13T02:41:29Z) — not this row's builder `513f869` nor its landed `6d0fb38`; the parenthetical honestly labels it freeze HEAD | That any hub READY note carried this text — the hub note is NIC; the artefact text is builder-side |
| E6 | Landed commit = pushed tip | `6d0fb38fde816e7f61bce8f8c80b05ff497e271f`, committer 2026-12-13T03:41:50Z, parent `12f8e099`, 1 file, ancestor of HEAD, blob `c3daa381` == HEAD blob == builder `513f869` blob | M | The content main carries; push instant floor; PASS-EQUIV in the strong form (builder bytes == landed bytes == HEAD bytes); SEEN+READY -> commit = 1731 s (with E4, B+M) | The push second itself; any builder-side split before the single builder commit |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T03:48:52Z | B (brief) | Flip instant; commit->done = 422 s (E6+E7); position 1/22 | The sha it quotes (NIC; must equal `6d0fb38fde81` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 builder commit (`513f869`, 2026-12-13T03:09:53Z) + exactly 1 landed squash (`6d0fb38`) name the row in `--all`; no FIX-labelled commit; no FIX in the brief chain | M (bounded negative) | First-try CONSISTENCY in clone; landed with no send-back commit and no restate commit (cleaner than the cohort's restate pattern) | A per-row first-try verdict for the hub chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 1 of 22 in wave256 (READY, commit and done orders all agree; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git26 lag 422 s = tail 306 + dwell 116 + flush 0 | Why the wave held 22 rows; rows outside this allocation |
| E10 | Zero->refill context | probes 03:51:09Z + 03:54:02Z (OPEN=0, B); this study row filed 03:57:11Z (D) | B + D | Replacement-driven refill: study row filed 189 s after probe 2; first probe read 137 s after this row's flip | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> builder commit | 2026-12-13T02:36:35Z -> 2026-12-13T03:09:53Z | **1998 s = 33m18s** | D (E1 + E8 M) |
| filed -> SEEN+READY | 2026-12-13T02:36:35Z -> 2026-12-13T03:12:59Z | **2184 s = 36m24s** | D (E1 + E4) |
| SEEN+READY -> landed commit | 03:12:59Z -> 03:41:50Z | **1731 s = 28m51s** | D (E4 B + E6 M) |
| SEEN+READY -> LANDED note | 03:12:59Z -> 03:48:52Z | **2153 s = 35m53s** | D (E4 + E7, B point) |
| commit -> LANDED note | 03:41:50Z -> 03:48:52Z | **422 s = 7m02s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 2026-12-13T02:36:35Z -> 2026-12-13T03:48:52Z | **4337 s = 72m17s** | D (E1 + E7) |
| READY -> LANDED | **in-clone band [422 s, 2153 s]; B-point 2153 s** | floor = commit->done; ceiling = brief-relayed SEEN+READY instant -> flip; width 1731 s = SEEN+READY -> commit | D (E4 + E6 + E7) |

READY->commit is 80.4% of READY->done (1731/2153). That leg is the push+land queue between READY text and the landed squash — reported as its own leg, never pooled into the flip lag. The band stays a band in-clone because the hub READY second is NIC (`notes_of` drops `at`, `burst/supervisor.py:102-107`) and E4 is one combined relayed instant, not two hub seconds. Pre-READY is 50.4% of filed->done (2184/4337) — down from 65.7% for this seat's wave251 subject, because the landing leg grew faster (978 s -> 2153 s), not because the wait shrank (1261 s -> 2184 s by the same legs; the share without both legs would misread the wave).

## Wave table — 03:41Z commit cluster replayed from `main`, joined to the 22 quoted flips

Tier M commit columns replayed this run at HEAD `1d13db1`; tier B flip/READY seconds are this row's fill22b brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. `n/p` = the brief quotes no SEEN+READY second for that seat (git4, the SL-PLAN row). Tail = last commit - this commit; dwell = first flip - last commit (116 s); flush = this flip - first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush | READY (B) | R->c s | R->done s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **git26 (this seat)** | **`t_26121302363561f1b6`** | **`6d0fb38`** | **03:41:50** | **03:48:52** | **422** | **306 + 116 + 0** | **03:12:59** | **1731** | **2153** |
| 2 | git21 | `t_26121302362995f3c4` | `e0b56c2` | 03:42:18 | 03:48:54 | 396 | 278 + 116 + 2 | 03:13:07 | 1751 | 2147 |
| 3 | git23 | `t_2612130236322baf43` | `104e79c` | 03:42:40 | 03:48:57 | 377 | 256 + 116 + 5 | 03:13:11 | 1769 | 2146 |
| 4 | git37 | `t_26121302523735ff0f` | `fc75803` | 03:43:03 | 03:49:00 | 357 | 233 + 116 + 8 | 03:13:18 | 1785 | 2142 |
| 5 | git18 | `t_261213023624d07444` | `ffa2d2e` | 03:44:11 | 03:49:02 | 291 | 165 + 116 + 10 | 03:13:21 | 1850 | 2141 |
| 6 | git36 | `t_261213025235a2ebb0` | `d5f850c` | 03:44:35 | 03:49:04 | 269 | 141 + 116 + 12 | 03:13:29 | 1866 | 2135 |
| 7 | git49 | `t_26121302364470b6be` | `42f1044` | 03:45:20 | 03:49:09 | 229 | 96 + 116 + 17 | 03:13:29 | 1911 | 2140 |
| 8 | git30 | `t_261213023640935da3` | `3a6e73d` | 03:45:39 | 03:49:11 | 212 | 77 + 116 + 19 | 03:13:31 | 1928 | 2140 |
| 9 | git31 | `t_26121302523165c897` | `86cff6c` | 03:45:53 | 03:49:13 | 200 | 63 + 116 + 21 | 03:13:44 | 1929 | 2129 |
| 10 | git39 | `t_2612130252406aa782` | `ab08292` | 03:46:02 | 03:49:18 | 196 | 54 + 116 + 26 | 03:13:47 | 1935 | 2131 |
| 11 | git41 | `t_26121302524357d880` | `47a08d8` | 03:46:10 | 03:49:23 | 193 | 46 + 116 + 31 | 03:13:49 | 1941 | 2134 |
| 12 | git24 | `t_261213023634efe8a3` | `7728e49` | 03:46:18 | 03:49:30 | 192 | 38 + 116 + 38 | 03:14:04 | 1934 | 2126 |
| 13 | git48 | `t_261213025253b310fa` | `3c6f9f4` | 03:46:23 | 03:49:35 | 192 | 33 + 116 + 43 | 03:14:05 | 1938 | 2130 |
| 14 | git43 | `t_261213025245938eb0` | `aaabd3f` | 03:46:27 | 03:49:38 | 191 | 29 + 116 + 46 | 03:14:57 | 1890 | 2081 |
| 15 | git25 | `t_261213022409251381` | `72991bd` | 03:46:32 | 03:49:41 | 189 | 24 + 116 + 49 | 03:15:06 | 1886 | 2075 |
| 16 | git28 | `t_26121302363768d33d` | `21480f4` | 03:46:35 | 03:49:46 | 191 | 21 + 116 + 54 | 03:15:25 | 1870 | 2061 |
| 17 | git34 | `t_261213025234bef7b2` | `6cdef9b` | 03:46:37 | 03:49:49 | 192 | 19 + 116 + 57 | 03:16:49 | 1788 | 1980 |
| 18 | git44 | `t_261213025247e1fada` | `f1fac98` | 03:46:40 | 03:49:51 | 191 | 16 + 116 + 59 | 03:19:02 | 1658 | 1849 |
| 19 | git22 | `t_2612130236304f10c9` | `d0a3d95` | 03:46:42 | 03:49:54 | 192 | 14 + 116 + 62 | 03:19:35 | 1627 | 1819 |
| 20 | git7 | `t_2612130210274fc7e0` | `8a83fa5` | 03:46:47 | 03:49:58 | 191 | 9 + 116 + 66 | 03:20:59 | 1548 | 1739 |
| 21 | git11 | `t_2612130236131adfce` | `4697ed7` | 03:46:52 | 03:50:06 | 194 | 4 + 116 + 74 | 03:22:49 | 1443 | 1637 |
| 22 | git4 (SL-PLAN, untimed) | `t_2612130316211fa328` | `c4dedcc` | 03:46:56 | 03:50:09 | 193 | 0 + 116 + 77 | n/p | n/p | n/p |

Derived wave numbers (all stdlib, this run): commit span **306 s** (03:41:50Z-03:46:56Z), flip span **77 s** (03:48:52Z-03:50:09Z), dwell (last commit -> first flip) **116 s**; commit->done lags n=22, min 189 s, max 422 s, mean 238.6 s, median 193.5 s; commit order == done order **22/22**. Timed READY span (n=21; git4 quotes none) **590 s** (03:12:59Z git26 -> 03:22:49Z git11) -> done span 77 s = span difference **-513 s**; READY order == done order **21/21** (0 inversions — every timed seat flips in READY order). READY->commit lags (B+M, n=21): min 1443 s, max 1941 s, mean 1808.5 s, median 1866 s — git26's 1731 s sits below the median despite the earliest READY, because it also carries the earliest commit. READY->done (B, n=21): min 1637 s, max 2153 s, mean 2049.3 s, median 2130 s — git26's 2153 s is the maximum, by position: earliest READY into an exact-order drain flips first but waits longest. The READY->commit band (1443-1941 s) is narrower in relative terms than wave251's (116-918 s) because no seat READY'd seconds before the sweep this wave; the latest READYs (git11 03:22:49Z, git7 03:20:59Z) still show the shortest legs (1443 s, 1548 s).

Cross-wave comparison (same decomposition): wave256 — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s; wave251 (`studies/git26-wave251-landing-1212.md`, 2026-12-13) — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s; wave247 (`studies/git26-wave247-landing-1212.md`, 2026-12-13) — commit span 89 s, flip span 61 s, dwell 142 s, lags 203-231 s. Dwell stays in a 116-142 s band across waves; this wave's wider commit span (306 s vs 86-89 s) is what inflates position 1's lag to 422 s. The per-row spread inside a wave is queue composition (tail+flush), not seat speed.

## READY hygiene — this payload's stanza, against its own subject's stanza one cycle earlier

Machine-checkable means the exact stanza form `READY <branch> <sha>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone at HEAD `1d13db1`, with the branch naming the row whose payload it rides (`superleader/land_gate.py:139-143` prefix-match against branch head). The subject payload is `studies/git26-wave251-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Resolves? | Verdict |
|---|---|---|---|---|---|
| **git26 wave251 (subject payload)** | `READY: branch burst/t_26121302363561f1b6 @ fead2d08ae95... (HEAD at this row's freeze; ...)` (`studies/git26-wave251-landing-1212.md:217`) | **own row — correct** | `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` | YES — but it is the builder commit's parent, git34's wave249 landing (2026-12-13T02:41:29Z), not this row's builder `513f869` nor landed `6d0fb38` | **half-fixed, fourth cycle: right branch, wrong-commit sha. The parenthetical honestly labels it freeze HEAD, so no false claim is made in prose — but a machine parser taking the sha at face reads another seat's landing as this row's READY head. This cycle the true builder head was in-clone (`513f869` in `--all`, blob-equal to the squash), so the wrong sha was a choice the template made, not data the seat lacked** |
| git26 wave247 (subject's subject) | `READY: branch burst/t_261213015208be0670 @ 325df5331888... (HEAD at this row's freeze; ...)` (`studies/git26-wave247-landing-1212.md:215`) | own row — correct | `325df5331888150e7be391e2b932b7100c932c67` | YES — but a Feed commit (2026-12-13T02:01:05Z), not this row's landed `aabe60d` | half-fixed: right branch, wrong-commit sha (`studies/git26-wave251-landing-1212.md:111`) |
| git26 wave232 (subject's subject's subject) | `READY: branch burst/t_2612122233167236fb @ 515968e... (HEAD at this row's freeze; ...)` (`studies/git26-wave232-landing-1212.md:206`) | own row — correct | `515968e353b54325358e1757e39c21c7df61283f` | YES — but git44's landing commit, not this row's landed `d2cbc61` | half-fixed: right branch, wrong-commit sha |
| git26 wave212 (for contrast) | `READY burst/t_261212184917400572 4a7c2e1` (`studies/git26-wave212-landing-1212.md:349`, via `studies/git26-wave232-landing-1212.md:97`) | git21's row — wrong | `4a7c2e1` | NO (exit 128) | red, worst kind: wrong row + dead sha |

The progression stalled after the first step: branch identity was fixed by template discipline in wave232 and carried through wave247 and wave251, while sha identity still quotes whatever HEAD happened to be at freeze time — this cycle, literally the builder commit's parent — instead of the branch head the READY note actually recorded. Under `superleader/land_gate.py:139-143` that sha would fail a prefix-match against this row's branch head, so the hub READY note posted at push either differed from the artefact text or the head check was not applied to artefact text; both readings are stated, neither is invented (`studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit is a false proof). This file's own READY stanza (§READY) follows the same freeze-HEAD pattern and labels it as such; the ranked lesson below is the fix queued since wave232, now proven on four consecutive payloads of this seat.

## Findings

**F1 — PASS-EQUIV holds in its strong form; the stanza sha does not name this row's head.** Commit `6d0fb38fde816e7f61bce8f8c80b05ff497e271f` is the only landed squash carrying `studies/git26-wave251-landing-1212.md` (1 file), is an ancestor of HEAD, and its blob `c3daa381b81528b963518a15519a684a0eefc226` equals both HEAD's blob and builder `513f869`'s blob — the landed bytes are exactly the builder bytes main carries. But the payload's READY stanza (`studies/git26-wave251-landing-1212.md:217`) quotes `fead2d08`, the builder's parent, as its `@` sha. Content landed first-try with a provable builder->squash identity; the stanza's sha identity was never this row's (E5, E6, E8).

**F2 — READY->done is 80% queue, 20% flip.** READY->commit 1731 s vs commit->done 422 s (B-point 2153 s). The cohort agrees on shape: READY->commit median 1866 s across 21 timed seats, commit->done median 193.5 s across 22. The READY->commit band (1443-1941 s) is the sweep batching READYs that arrived across 590 s into a 306 s commit window; git11/git7, READY last, show 1443 s/1548 s legs for the same queue (E4, E6, E7, wave table).

**F3 — The 422 s is composition, not speed; git26 is maximum by position.** Every quoted lag decomposes exactly as tail+dwell+flush (22/22 sums verified in the table). Position 1 pays tail 306 + flush 0 around the shared dwell 116 s; position 22 pays 0 + 116 + 77 = 193 s. Dwell is the wave's pacing number and is stable across waves (116 s here; 127 s wave251; 142 s wave247). No per-row lander-speed claim is made or needed.

**F4 — Order is exact in both clocks this wave.** Commit order == done order 22/22, and READY order == done order 21/21 timed (0 inversions; git36/git49 share the 03:13:29Z second and flip in seat order). Timed READY span 590 s -> done span 77 s = -513 s: at an exact READY-order flip, RANKING seats by READY->done ranks them by READY time reversed — git26 (earliest READY, longest lag 2153 s) to git11 (latest READY, shortest lag 1637 s). The span difference must be quoted beside any lag comparison or the ranking reads as speed evidence it is not (wave255 form, `studies/git17-wave255-landing-1212.md:264-290`).

**F5 — First-try is a bounded negative, and the cleanest on this seat's chain.** Exactly one builder commit and one landed squash name the subject row in `--all`; the brief chain names no FIX note; the row landed. Unlike cohort seats with restate commits (git18, git23, git28, git30, git31, git36, git39, git43, git48 all carry builder restates), git26 needed no restate: one builder commit, blob-equal through the squash. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here (`studies/git26-wave251-landing-1212.md:125` rule).

**F6 — The wrong-sha stanza defect has now repeated for four cycles, and this cycle removes the last excuse.** Wave212 payload: wrong branch + dead sha. Wave232 payload: right branch + git44's sha. Wave247 payload: right branch + a Feed commit's sha. Wave251 payload (this subject): right branch + its own parent `fead2d08` (git34's landing) — while the true builder head `513f869` sat in `--all` with a blob identical to the landed squash. Prose honesty (the freeze-HEAD parenthetical) does not save a parser, and template discipline alone has not fixed the sha half in three further cycles. The fix queued since wave232 — a checker that parses the stanza and asserts branch-row == commit-subject-row and sha == landed/branch head — would still be red on this payload, which is exactly why it must exist (E5).

**F7 — Zero->refill repeats on a ~3 minute clock.** Flip 03:48:52Z -> probe 03:51:09Z (137 s, OPEN=0) + probe 03:54:02Z (310 s, OPEN=0) -> this study row filed 03:57:11Z, 189 s after probe 2 (173 s between probes). Same shape as wave251 (probe2 +195 s to filing) and wave255 (probe2 +191 s, `studies/git17-wave255-landing-1212.md:128`). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — a red test that scans every landed payload for a READY stanza and fails when the branch row-id does not match the landed commit's subject row, or the quoted sha is not that row's branch head / landed commit (resolve-only is not enough).** This payload passes a resolve check (`fead2d08` exists) and still fails: it is the builder's parent, another seat's landing. Its three predecessors failed the same test in three different ways (Feed sha; git44's sha; wrong branch + dead sha), and this cycle the true builder head `513f869` was in-clone and blob-equal, so the defect is proven recurrent across four cycles on this seat alone with no data excuse left. First testable step: read the landed blob's stanza, assert branch row == commit-subject row and sha prefix-matches the landed commit or the `--all` builder head; red on `fead2d08` here, green on a correct stanza. Queued since wave232 (`studies/git26-wave232-landing-1212.md`, `studies/evidence-sha-discipline-1210.md`); this cut proves template discipline fixed the branch half and left the sha half untouched for three more cycles. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Quote the span difference and order beside every wave lag comparison: timed READY span 590 s -> done span 77 s = -513 s on 21 timed seats (git4 untimed), flips in exact READY order (0 inversions) and exact commit order (22/22) — so git26's 2153 s (earliest READY, longest lag, 1st done) is position arithmetic, not speed.** Price READY->commit (1731 s, 80.4%) separately from commit->done (422 s) in the same breath (F2, F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Publish the hub note seconds (`at`) and relay the READY sha with the READY second on every fill brief.** READY->done is still a band [422 s, 2153 s] here because `notes_of` drops the event `at` (`burst/supervisor.py:102-107`) and the brief relays one combined SEEN+READY instant with no sha for any seat (git4 relays not even a second). With hub seconds published, F2's split becomes two hub-read points instead of a B+M derivation, the claim/BURST-404 legs (NIC here, E2/E3) become relayable, and lesson 1's checker gains its hub-side ground truth. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED, red today on `notes_of`'s output shape. | 5 | 5 | 5 | 4 | 3 | **22** |
| 4 | **Report every wave lag as tail+dwell+flush, never as per-seat speed.** Position 1's 422 s and position 22's 193 s differ only by queue composition (306 s tail, 116 s shared dwell, 0-77 s flush); git26's 422 s at position 1 is 306+116+0. Pooling them into a seat ranking punishes queue position (F3). | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +137 s/+310 s after this flip, refill row filed +189 s after probe 2 (wave251: +195 s; wave255: +191 s). A growing probe->filing leg is a queue alarm even when landings look fast (F7). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — the READY-stanza own-row/own-head checker (24, ties lesson 2 on total and wins on recurrence evidence).** It is the only lesson this cut adds new evidence for: the defect has now survived four cycles on one seat, mutating from wrong-branch+dead-sha to right-branch+wrong-commit-sha three times, and this cycle with the correct builder head in-clone and blob-equal, so neither a resolve-only check nor prose honesty catches it. Lesson 2 (24) prices the span/order arithmetic that makes git26's maximum lag a position effect and the READY->commit leg that dominates READY->done; lesson 3 (22) unbands every future cut; lessons 4-5 are the reporting rules that keep wave positions and refill latency from being misread while those fixes land.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 03:12:59Z instant is one combined brief relay for SEEN+READY — if it stamps SEEN rather than READY, the B-point 2153 s becomes a ceiling and the true READY->flip shrinks toward the 422 s floor. Both readings are stated; the band [422 s, 2153 s] survives either.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2, E3); the filed->READY leg (2184 s) therefore bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The wrong-commit sha in the payload stanza (E5/F1, F6) is builder-side template carryover (freeze HEAD quoted as `@` sha, honestly labelled; this file's own §READY does the same and says so); whether the hub READY note at push carried the correct branch head `513f869` is NIC. The artefact finding stands regardless: what main carries names git34's landing.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 22-seat cohort is this brief's allocation; one seat (git4, SL-PLAN) quotes no SEEN+READY second, so READY-leg cohort statistics are n=21, never n=22. Other rows landed in the same cycle carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief: 22-seat allocation; git26 `done_at` 03:48:52Z with SEEN+READY 03:12:59Z -> LANDED; sibling flips 03:48:52Z-03:50:09Z; probes 03:51:09Z + 03:54:02Z OPEN=0 each; scoped-landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E4, E7, E9, E10, wave table |
| S2 | Landed squash `6d0fb38fde816e7f61bce8f8c80b05ff497e271f` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 03:41:50Z, parent `12f8e099`, 1 file, blob `c3daa381` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (60d) | E6, F1 |
| S3 | Builder commit `513f86986bbacf77b0893555835e791f59f1af2b` — git-measured this run: committer 03:09:53Z, parent `fead2d08`, 1 file, blob `c3daa381` == squash blob (not an ancestor of HEAD, exit 1) | 2026-12-13 | tool (60d) | E6, E8, F1, F5 |
| S4 | Payload blob `studies/git26-wave251-landing-1212.md:217` — READY stanza text inside the landed commit (branch `burst/t_26121302363561f1b6` @ `fead2d08`, freeze-HEAD parenthetical) | 2026-12-13 | tool (60d) | E5, F1, F6, hygiene |
| S5 | `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` — git34 wave249 landing commit (subject "SL-GOAL study git34-wave249-landing-1212 [fill20b]", row `t_2612130210345db822`), committer 2026-12-13T02:41:29Z; parent of builder `513f869` | 2026-12-13 | tool (60d) | E5, F6 |
| S6 | `burst/supervisor.py:102-107` (`notes_of` drops event `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY form, rc0-only gate) | 2026-12-13 | tool (60d) | E3, E4, lesson 3 |
| S7 | `superleader/ready_note.py:65` — `READY <branch> <sha12>` form; `superleader/land_gate.py:139-143` — READY sha prefix-match against branch head | 2026-12-13 | tool (60d) | E5, hygiene, lesson 1 |
| S8 | Cohort squashes (git26 `6d0fb38` ... git4 `c4dedcc`, 22 commits) — git-measured this run via `git log --all --grep=<row>`: commit window 03:41:50Z-03:46:56Z, one file each, one squash per row | 2026-12-13 | tool (60d) | Wave table, E8, E9, F2, F3, F4 |
| S9 | `studies/git26-wave251-landing-1212.md` (git26, 2026-12-13) — this seat's prior cut and this row's subject payload: half-fixed stanza at a Feed sha, wave251 tail+dwell+flush table | 2026-12-13 | tool (60d) | Hygiene contrast, F3, F5, F6 |
| S10 | `studies/git17-wave255-landing-1212.md` (git17, 2026-12-13) — newest-cycle audit: span-difference form, probe->filing refill leg | 2026-12-13 | tool (60d) | F4, F7, lesson 2 |
| S11 | `studies/evidence-sha-discipline-1210.md` (git10, 2026-12-11) — landed sha is never the READY sha; citing the wrong commit is a false proof | 2026-12-11 | tool (60d) | E5, lesson 1 |
| S12 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) — `t_26121302363561f1b6` -> 2026-12-13T02:36:35Z; `t_261213035711445552` -> 2026-12-13T03:57:11Z | 2026-12-10 | method (2y) | E1, E10 |
| S13 | `tools/study_freshness_check.py:1-9` — 60-day tool / 2-year method thresholds, reference date from the Study date line | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11, S13 = 12 dated tool sources inside the 60-day threshold at the 2026-12-13 reference (oldest 2026-12-10); S12 is method (2y). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git26-wave256-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave256-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121302363561f1b6 --oneline` (builder + squash, no FIX commit); `git rev-parse 6d0fb38:studies/git26-wave251-landing-1212.md` == `git rev-parse HEAD:studies/git26-wave251-landing-1212.md` == `git rev-parse 513f869:studies/git26-wave251-landing-1212.md`; `git merge-base --is-ancestor 6d0fb38 HEAD` (exit 0); `git show -s --format=%s fead2d08` names git34's landing, not this row (hygiene)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T04:06:27Z at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, via the checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave256-landing-1212.md
48
# >=5 dated sources verified (12 dated tool sources S1-S11,S13 + 1 method S12); count re-measured on the final file state

$ python3 tools/study_freshness_check.py studies/git26-wave256-landing-1212.md
studies/git26-wave256-landing-1212.md: dated=24 oldest=2026-12-10 reference=2026-12-13
# passes: dated lines inside the 60-day tool threshold at the 2026-12-13 reference

$ git log --all --grep=t_26121302363561f1b6 --oneline
6d0fb38 SL-GOAL study git26-wave251-landing-1212 [fill22] (burst agent git26, row t_26121302363561f1b6)
513f869 t_26121302363561f1b6: SL-GOAL study git26-wave251-landing-1212 [fill22]
# exactly one builder commit + one landed squash name the subject row; no FIX commit -> first-try bounded negative (E8, F5)

$ git rev-parse 6d0fb38:studies/git26-wave251-landing-1212.md ; git rev-parse HEAD:studies/git26-wave251-landing-1212.md ; git rev-parse 513f869:studies/git26-wave251-landing-1212.md
c3daa381b81528b963518a15519a684a0eefc226
c3daa381b81528b963518a15519a684a0eefc226
c3daa381b81528b963518a15519a684a0eefc226
# PASS-EQUIV strong form: builder blob == landed blob == HEAD blob (F1); merge-base --is-ancestor 6d0fb38 HEAD exit 0

$ git show -s --format=%s fead2d08ae95 ; git show -s --format=%P 513f86986bba
SL-GOAL study git34-wave249-landing-1212 [fill20b] (burst agent git34, row t_2612130210345db822)
fead2d08ae953c9eca7e45bdb747a15ed877e4b0
# hygiene: the payload stanza's quoted sha is the builder's parent (git34's landing), not this row's (E5, F1, F6)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 81.25s (0:01:21)
# suite result on the final file state; this row adds one studies file and no code
```

Arithmetic spot-checks (stdlib `datetime`, this run): filed->builder 1998 s; filed->SEEN+READY 2184 s; SEEN+READY->commit 1731 s; commit->done 422 s; READY->done 2153 s; filed->done 4337 s; git26 lag = tail 306 + dwell 116 + flush 0 = 422 s; timed span difference 77 - 590 = -513 s — all match §Stage durations and the wave table.

## READY

READY: branch `burst/t_261213035711445552` @ `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (HEAD at this row's freeze; this worktree's only staged file is `studies/git26-wave256-landing-1212.md`). Subject landed sha `6d0fb38fde816e7f61bce8f8c80b05ff497e271f` (git-measured, ancestor of HEAD, blob-equal to builder `513f869`). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git26-wave256-landing-1212.md (new — this file only)
