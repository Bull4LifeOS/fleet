# git44 wave267 landing 1212: subject row t_261213061421cb2303 done 06:28:55Z — fill20c replacement study: relay passes both cross-checks (598 s / 266 s), 276 s READY->LANDED (fill20c cluster, slowest of 3), third consecutive builder-ref-absent cycle, payload stanza still cites freeze HEAD as @ sha

Study date: 2026-12-13

Slug: `git44-wave267-landing-1212` · Seat: git44 · This row (fill11b): `t_26121306385203f543` (filed 2026-12-13T06:38:52Z by row-id decode) · Subject row: `t_261213061421cb2303` (SL-GOAL fill20c, cycle266 replacement — the row that wrote `studies/git44-wave266-landing-1212.md`; hub `done_at` 2026-12-13T06:28:55Z per this row's brief) · Landed sha: `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a` (git-measured squash; ancestor of HEAD at this freeze) · Vehicle landed by the subject row: `studies/git44-wave266-landing-1212.md` (+182 lines, blob `51b1aa5f` == HEAD blob)

FILES: studies/git44-wave267-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git44-wave267-landing-1212.md` -> absent before this write (exit 2); no `*wave267-landing-1212.md` file in this worktree matches the allocated slug; `git log --all --oneline -- studies/git44-wave267-landing-1212.md` -> no lines (measured pre-write). The fill11b brief allocates this slug to seat git44 alone. No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this run (2026-12-13): `ls tools/test_study_door.py` -> absent, as recorded at `studies/git44-wave266-landing-1212.md:14`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git44-wave266-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (grep exit 2, `No such file or directory`).

- **ASKS:** One new file `studies/git44-wave267-landing-1212.md` answering one question: seat git44's just-landed row `t_261213061421cb2303` — the fill20c row that wrote `studies/git44-wave266-landing-1212.md` — flipped done at 2026-12-13T06:28:55Z, one of 11 seats zeroed by the sweep (done window 06:28:35Z-06:29:03Z; leader probes 06:33:33Z + 06:36:02Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency priced by leg, first-try vs FIX-rounds, its place in the 11-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/P/B/D/NIC), freeze-times block, blob-equality proof, tail+dwell+flush decomposition and scored ranked lessons come from this seat's own `studies/git44-wave266-landing-1212.md` (2026-12-13) — the very artefact the subject row wrote — and from `studies/git24-wave267-landing-1212.md` (2026-12-13) for the 11-seat sweep decomposition. The gaps only this file fills: (1) this cycle the brief relay passes both cross-checks for this row (SEEN+READY 06:24:19Z is +598 s after the filing decode and +266 s after the payload wall freeze 06:19:53Z), so READY->LANDED is a quotable 276 s point, not a band — and it sits in the fill20c cluster (227-276 s), the slowest of the three valid seats in that cluster; (2) the builder ref is absent for the third consecutive cycle on this seat (wave259, wave266, this row), so filed->READY 598 s still cannot be split into claim/build/verify and the only bound is the payload freeze at 332 s + 266 s; (3) the payload's READY stanza (`studies/git44-wave266-landing-1212.md:178`) is again the half-fixed form — right branch `burst/t_261213061421cb2303` but freeze HEAD `0a7a21ba` in the `@` slot — so `ready_note.parse` still reads branch='branch', and the seven-cycle progression (waves 212 -> 232-259b -> 263 -> 266 -> 267) has not reached the parser-safe form.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993` (wall freeze by `date -u` in §CHECK output). Git: landed squash `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a` (committer 2026-12-13T01:25:56-05:00 = 2026-12-13T06:25:56Z; parent `3fe9a720912c14e5495383e5724dd9f01dd3a20a` = the `SL-F` rider commit `git3` 06:25:48Z; 1 file `studies/git44-wave266-landing-1212.md` +182; blob `51b1aa5fed76967ad9b704d0d6196103b9558c36` equals HEAD's blob; ancestor of HEAD, exit 0). Builder commit: none resolved — `git log --all --grep=t_261213061421cb2303` returns only the squash (1 line), and `origin/burst/t_261213061421cb2303` does not exist in this clone (exit 128), so builder blob equality and builder->READY are NIC. Payload-quoted (tier P): subject wall freeze 2026-12-13T06:19:53Z in `studies/git44-wave266-landing-1212.md` CHECK output; suite tail `5093 passed, 4 skipped, 312 xfailed in 73.48s` at `studies/git44-wave266-landing-1212.md` CHECK output; READY stanza at `studies/git44-wave266-landing-1212.md:178` naming freeze HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`. Brief relays (tier B): SEEN+READY 06:24:19Z (no sha quoted), hub done 06:28:55Z; sweep window done_at 06:28:35Z-06:29:03Z zeroing 11 seats; leader zero-open probes 06:33:33Z + 06:36:02Z identical zero-set, OPEN=0 each; scoped landed >=1318 (cycle267); READY remainder pending lander at last scan (claimed READY incl. git4 flip 06:28:59Z). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds and no READY sha in the allocation, so those legs are ordering-only (NIC seconds). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside the brief and is never staged.

- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, diff stat, blob equality, builder-absence check for FIX); (3) decode both row ids, cross-check the brief relay second against filing and payload freeze, and compute every leg with stdlib `datetime`, keeping READY->squash (lander wait) and squash->flip legs separate; (4) mark READY-sha text, claim-leg seconds and builder legs NIC where the clone cannot prove them; (5) grade the payload's READY stanza against squash and against `ready_note.parse`; (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced by leg with the relay cross-check named; sweep table complete 11/11 with relay census 8 valid + 2 pre-filed + 1 unquoted; first-try stated as a bounded negative; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit never staged); full suite green with its last line carried into the result.

## Question

Seat git44's subject row `t_261213061421cb2303` — the fill20c row that wrote `studies/git44-wave266-landing-1212.md` — flipped done at 2026-12-13T06:28:55Z, 8th of 11 seats zeroed by the wave267 sweep (done window 06:28:35Z-06:29:03Z; leader probes 06:33:33Z + 06:36:02Z, OPEN=0 each). Its allocation quotes SEEN+READY at 06:24:19Z but no claim, mirror or pulse seconds and no READY sha. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a FIX round, what is its place in the cohort, and what should the fleet do first?

Answer: The landed content is stable on main (commit `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a`, ancestor of HEAD, blob-equal to HEAD). The relay passes both cross-checks this cycle: 06:24:19Z is +598 s after the filing decode (06:14:21Z) and +266 s after the payload wall freeze (06:19:53Z), so READY->LANDED is a quotable 276 s (READY->squash 97 s + squash->flip 179 s): 35.1% lander wait, 64.9% flip lag — the inverse of the fill22c cluster (84.5% / 15.5%) because the whole fill20c cluster lands inside one shared 135 s dwell with a small tail. The builder ref is absent for the third consecutive cycle on this seat, so filed->READY (598 s) cannot be split and first-try stays a bounded negative. The payload stanza (`studies/git44-wave266-landing-1212.md:178`) is the half-fixed form again — right branch, freeze HEAD `0a7a21ba` in the `@` slot — so `ready_note.parse` reads branch='branch'. Git44 is position 8 of 11 in commit and done order, the slowest of the three valid fill20c seats (227 s git34, 249 s git41, 276 s git44) and sits inside the fill20c cluster, never pooled with the fill22c cluster (1765-1803 s).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:14:21Z (D, row-id decode `t_261213061421cb2303`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC); writers at `burst/supervisor.py:473-476,537-538`
- Subject payload wall freeze: 2026-12-13T06:19:53Z (P, `studies/git44-wave266-landing-1212.md` CHECK output, this run)
- Subject payload suite tail: `5093 passed, 4 skipped, 312 xfailed in 73.48s` (P, same file)
- SEEN+READY (no sha quoted in allocation): 2026-12-13T06:24:19Z (B; cross-checks pass: +598 s after filing, +266 s after payload freeze)
- Builder commit for subject row: none resolved in this clone — `origin/burst/t_261213061421cb2303` absent (M, exit 128); third consecutive cycle
- Landed squash commit `cab48c5`: 2026-12-13T06:25:56Z (M; git stores 2026-12-13T01:25:56-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:28:55Z (B)
- Sweep window: 2026-12-13T06:28:35Z-06:29:03Z, 11 seats zeroed (B)
- Leader zero-open probes: 2026-12-13T06:33:33Z and 2026-12-13T06:36:02Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:38:52Z (D, row-id decode `t_26121306385203f543`)
- This worktree HEAD: `9a5f64274a4fed10faae40a355afdd5c2bf8d993`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), parent `3fe9a72` identification as the `SL-F` rider (git3, 06:25:48Z), `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers; the READY note names branch + sha12), `:473-476` (BURST brief-not-readable writer), `superleader/land_gate.py:110,113,134-137` (newest READY decides; a FIX after READY holds the landing), `superleader/ready_note.py:96-97,107-130` (parser trap measured).
- **P (payload-quoted):** the subject row's own wall freeze 06:19:53Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 73.48s` as captured in its landed file's CHECK output, plus the READY stanza text at `studies/git44-wave266-landing-1212.md:178` naming freeze HEAD `0a7a21ba`. These survive because the payload froze them.
- **B (brief-relayed hub tier):** SEEN+READY 06:24:19Z, hub done 06:28:55Z, sweep window 06:28:35Z-06:29:03Z, probes 06:33:33Z + 06:36:02Z, scoped landed >=1318 (cycle267), READY remainder pending lander (claimed READY incl. git4 flip 06:28:59Z). A fused second is never split; this cycle's fused relay passes both cross-checks, so it is graded B (usable), not refuted.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha as named on the hub note, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:14:21Z (`t_261213061421cb2303`) | D | The row existed by this instant; start of the filed->done clock; relay cross-check anchor | When git44 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T06:19:53Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 73.48s` | P | By this instant the payload's CHECK had run; filed->freeze = 332 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY, no sha quoted | 2026-12-13T06:24:19Z; +598 s after E1, +266 s after E3 — both cross-checks pass | B + P | A checked READY existed at a quotable instant; READY->LANDED 276 s (B) is computable | The READY sha the hub note named — none quoted in this allocation (the note form names branch+sha12 at `burst/supervisor.py:538`, but the note text is NIC) |
| E5 | Landed squash commit `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a` | 2026-12-13T06:25:56Z; parent `3fe9a72` (SL-F rider, git3, 06:25:48Z); 1 file +182; blob `51b1aa5f` equal to HEAD; ancestor of HEAD; READY->squash 97 s (derived B+M) | M | The content main carries; the only commit naming the row; position 8 of 11 in commit order | The hub READY note's text or the builder original |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T06:28:55Z; +20 s into the 28 s window 06:28:35Z-06:29:03Z; squash->flip 179 s (derived M+B) | B | Flip instant inside the sweep; READY->LANDED 276 s (B) | Per-seat landing order inside the window, LANDED note text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `cab48c5`); no FIX in brief chain (gate at `superleader/land_gate.py:134-137` holds on a post-READY FIX) | M + B | Bounded negative: no FIX round landed as changed content after READY | A clean first-run verdict — builder history is NIC (ref absent, exit 128, third consecutive cycle), so a pre-squash revision cannot be excluded from this clone |
| E8 | Builder commit resolvability | No builder commit resolves; `origin/burst/t_261213061421cb2303` absent (exit 128); subject READY stanza names freeze HEAD `0a7a21ba` (`studies/git44-wave266-landing-1212.md:178`) | M + NIC | filed->READY (598 s) cannot be split into build vs verify this cycle — third consecutive cycle on this seat (wave259, wave266, this row) | Whether a builder commit existed or was pruned |
| E9 | Zero-open probes + refill | 06:33:33Z + 06:36:02Z OPEN=0 identical; this row filed 06:38:52Z | B + D | Seat zeroed at +278 s (probe1) / +427 s (probe2); refill row filed 597 s after the flip, 170 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 06:28:55Z in 06:28:35Z-06:29:03Z window (28 s wide, 11 seats); 11 first-parent commits 2026-12-13T06:25:33Z-06:26:20Z in git (47 s chain, this run); scoped landed >=1318 cycle267; READY remainder pending lander (claimed READY incl. git4 flip 06:28:59Z) | B + M | This flip was one of eleven seat-zeroing landings in the same sweep; the git chain precedes the hub flips; commit order == done order 11/11 | Per-seat landing order inside the window, or that all git commits flipped in chain order |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T06:14:21Z -> 2026-12-13T06:19:53Z | **332** | 38.0% of filed->done |
| payload wall freeze -> SEEN+READY relay | 06:19:53Z -> 06:24:19Z | **266** | 30.4% of filed->done |
| SEEN+READY -> landed squash commit | 06:24:19Z -> 06:25:56Z | **97** | 11.1% of filed->done |
| landed squash commit -> hub LANDED | 06:25:56Z -> 06:28:55Z | **179** | 20.5% of filed->done |
| filed -> SEEN+READY | 06:14:21Z -> 06:24:19Z | **598** | — |
| READY->LANDED (brief clock) | 06:24:19Z -> 06:28:55Z | **276** | READY->squash 35.1% / squash->flip 64.9% |
| filed -> landed squash | 06:14:21Z -> 06:25:56Z | **695** | — |
| filed -> LANDED (total) | 06:14:21Z -> 06:28:55Z | **874** | 100% |
| LANDED -> probe 1 / probe 2 | 06:28:55Z -> 06:33:33Z / 06:36:02Z | **278 / 427** | — |
| probe 1 -> probe 2 | 06:33:33Z -> 06:36:02Z | **179** | — |
| probe 2 -> this row filed | 06:36:02Z -> 06:38:52Z | **170** | — |
| LANDED -> this row filed | 06:28:55Z -> 06:38:52Z | **597** | — |

READY->LANDED split: READY->squash 97 / 276 = 35.1% (lander wait), squash->flip 179 / 276 = 64.9% (hub flip lag). This is the inverse of the fill22c cluster (84.5% / 15.5%) because the whole fill20c cluster lands inside one shared 135 s dwell with only a small tail (git44 pays 24 s tail + 135 s dwell + 20 s flush = 179 s commit->done). The claim legs inside the 598 s filed->READY span are not decomposable from this allocation (E2), and no builder commit in this clone splits that span into build vs verify (E8) — but the payload freeze (E3) bounds it: 332 s filed->freeze + 266 s freeze->READY-relay. Versus the subject's own previous cycle (`studies/git44-wave266-landing-1212.md`, 2026-12-13, which audited row `t_261213044746d4a66b`): filed->READY 1651 s -> 598 s (-1053 s, 0.36x), READY->squash 2567 s -> 97 s (-2470 s), squash->flip 471 s -> 179 s (-292 s), READY->LANDED 3038 s -> 276 s (-2762 s, 0.09x), filed->done 4689 s -> 874 s (-3815 s). The fill20c refill wave is an order of magnitude faster on every landing leg than the fill22c wave this seat audited last cycle; the cluster, not the seat, explains the difference (E10, sweep table).

## Sweep table — 11 allocated seats replayed from `main`, joined to the 11 quoted flips

Committer times (M) replayed this run at HEAD `9a5f6427`; `done_at` (B) and READY stamps (B/X) from this row's fill11b brief; filing (D) decoded from each row id. Landed commit per seat = the first-parent ancestor of HEAD in the sweep window whose subject names the row id. Pairs matched by row id in the subject, never by time proximity. tail = last commit − this commit; dwell = last commit -> first flip (135 s, shared); flush = this flip − first flip. Stamp-valid denominator is 8 of 11: a stamp counts only where `filed <= stamp < done` (✓); git37/git47 predate filing (✗, n/p) and git12 relays no stamp (n/r). Brief relays a READY sha for 2 of 11 seats (git11 `2206d64b744b`, git37 `2bdcc9adc5e1`).

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | READY stamp (B/X) | READY->done s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_2612130544245147e9` | `2b153fc` | 06:25:33 | 06:28:35 | **182** | 05:58:32 ✓ | 1803 | 47 + 135 + 0 |
| 2 | git11 | `t_2612130544023c1fcc` | `0078ab7` | 06:25:35 | 06:28:38 | **183** | 05:58:40 ✓ sha `2206d64b744b` | 1798 | 45 + 135 + 3 |
| 3 | git24 | `t_261213054421a933a5` | `20ba090` | 06:25:38 | 06:28:40 | **182** | 05:58:41 ✓ | 1799 | 42 + 135 + 5 |
| 4 | git28 | `t_261213054427fb6f98` | `5ed311c` | 06:25:40 | 06:28:43 | **183** | 05:58:59 ✓ | 1784 | 40 + 135 + 8 |
| 5 | git29 | `t_261213054429dc0e51` | `b807b49` | 06:25:42 | 06:28:45 | **183** | 05:59:20 ✓ | 1765 | 38 + 135 + 10 |
| 6 | git12 | `t_261213061633949c18` | `a8d3089` | 06:25:44 | 06:28:47 | **183** | n/r | n/p | 36 + 135 + 12 |
| 7 | git37 | `t_2612130614123636a5` | `f98937d` | 06:25:46 | 06:28:50 | **184** | 05:16:43 ✗ sha `2bdcc9adc5e1` | n/p | 34 + 135 + 15 |
| 8 | **git44 (subject)** | **`t_261213061421cb2303`** | **`cab48c5`** | **06:25:56** | **06:28:55** | **179** | **06:24:19 ✓** | **276** | **24 + 135 + 20** |
| 9 | git41 | `t_261213061418e9b8ba` | `4bc3d9f` | 06:26:07 | 06:28:58 | **171** | 06:24:49 ✓ | 249 | 13 + 135 + 23 |
| 10 | git47 | `t_26121306142698df5d` | `34cc1fc` | 06:26:16 | 06:29:00 | **164** | 05:16:19 ✗ | n/p | 4 + 135 + 25 |
| 11 | git34 | `t_261213061408ef4e01` | `53716bf` | 06:26:20 | 06:29:03 | **163** | 06:25:16 ✓ | 227 | 0 + 135 + 28 |

Derived sweep numbers (all stdlib, recomputed this run): commit span **47 s** (06:25:33Z-06:26:20Z), flip span **28 s** (06:28:35Z-06:29:03Z), dwell **135 s**; lags n = 11, min 163 s, max 184 s, mean 177.9 s, median 182 s; commit order == done order **11/11**, seat for seat. Validated (n = 8): two clusters by refill wave — fill22c (git26, git11, git24, git28, git29): READY->done 1765-1803 s, median 1798 s, mean 1789.8 s, READY span 48 s -> done span 10 s (-38 s); fill20c valid (git44, git41, git34): READY->done 227-276 s, median 249 s, mean 250.7 s, READY span 57 s -> done span 8 s (-49 s). Pooled across all 8 valid, the mean is 1212.6 s and the median 1774.5 s — numbers that describe the fill22c cluster's centre and no fill20c seat. READY order == done order within the valid set with **0 inversions in 28 pairs**. Every lag decomposes exactly as tail+dwell+flush (recomputed this run for all 11). Rider: one non-allocated commit sits in the same first-parent window (`3fe9a72` git3 `SL-F` 06:25:48Z, between git37 and git44, M this run) — positions here count allocated seats only; git12's `SL-PLAN` round 42 squash is allocated (pos 6), not a rider.

Refuted-stamp provenance (measured this run): git37's relayed stamp 05:16:43Z and sha `2bdcc9adc5e1` are second-for-second its predecessor fill10b row `t_261213045506e43f37`'s (`studies/git37-wave266-landing-1212.md:1,33,116-117`); git47's relayed stamp 05:16:19Z is its predecessor fill25 row `t_261213044751b2887c`'s (`studies/git47-wave266-landing-1212.md:1,23`). Both predate their filings (06:14:12Z / 06:14:26Z, D) by 3449 s / 3487 s, so their naive READY->done (4327 s / 4361 s) is n/p. Both relayed shas fail `cat-file` here (exit 128, M): git11's possibly-fresh builder sha is graded NIC (pruned, not proven predecessor); git37's is proven predecessor.

## READY hygiene — the subject payload's stanza, against its predecessors

Machine-checkable means the exact stanza form `READY <branch> <sha12>` (`superleader/ready_note.py:65`: `"READY %s %s" % (branch_text, sha[:12])`) resolvable against this clone, with the branch naming the row whose payload it rides and the sha prefix-matching that row's branch head (`superleader/land_gate.py:142-143`). The subject payload is `studies/git44-wave266-landing-1212.md` itself.

| Payload | Stanza found | Branch row | Quoted sha | Verdict |
|---|---|---|---|---|
| **git44 wave266 (subject payload)** | `READY: branch burst/t_261213061421cb2303 @ 0a7a21ba...` (`studies/git44-wave266-landing-1212.md:178`) | **own row — correct** | **`0a7a21ba` = freeze HEAD of the wave266 study, not this row's builder head** (builder ref absent, E8) | **half-fixed, third cycle running: right branch, freeze HEAD in the `@` slot** — and `parse()` (`superleader/ready_note.py:122-128`) reads branch='branch', sha='burst/t_261213061421cb2303' (measured this run) |
| git44 wave259 (subject's subject) | `READY: branch burst/t_261213044746d4a66b ... naming freeze HEAD aa0879d1` (`studies/git44-wave259-landing-1212.md:168`, quoted in `studies/git44-wave266-landing-1212.md:68`) | own row — correct | `aa0879d1` = freeze HEAD of the wave259 study | half-fixed, second cycle |
| git44 waves 256/252/249 (contrast, per `studies/git44-wave266-landing-1212.md` chain) | freeze HEAD quoted as `@` sha | own row — correct | this seat's freeze HEADs | half-fixed, running since wave256 |
| git26 wave212 (contrast, from `studies/git26-wave263-landing-1212.md:118`) | `READY burst/t_261212184917400572 4a7c2e1` | git21's row — wrong | dead (exit 128) | red, worst kind |

The progression has not moved this cycle: six cycles quoted whatever HEAD happened to be at freeze time as the row's `@` sha (a false proof under `studies/evidence-sha-discipline-1210.md`, 2026-12-11: citing the wrong commit); the subject payload puts the freeze HEAD in that slot and labels it "HEAD at this row's freeze". That is the honest artefact form — a payload cannot contain its own commit sha — but it does not satisfy the parser grammar: `READY:` is recognised as kind READY (`superleader/ready_note.py:96-97`) and then tokens are taken positionally, so a scanner that treated artefact stanzas as hub notes would extract branch='branch'. The hub note posted at push is unaffected — `burst/supervisor.py:537-538` posts the exact `SEEN:` / `READY <branch> <sha12>` form from the branch head (`:532`). The remaining defect is therefore narrower than wave263's lesson 2: the artefact template's `READY:` prefix invites a parse it cannot survive. Either drop the prefix in artefacts or generate the stanza post-commit with the builder sha; never leave fix-by-convention. This file's own §READY keeps the branch-only form for the same self-reference reason and labels its freeze HEAD as base, not head.

## Findings

**F1 — PASS-EQUIV holds for the landed squash.** Commit `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a` is the only landed squash carrying `studies/git44-wave266-landing-1212.md` (1 file, +182 insertions), is an ancestor of HEAD, and its blob `51b1aa5fed76967ad9b704d0d6196103b9558c36` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. But no builder commit names the row in `--all`, so builder-bytes identity is unreplayable here; and the payload's READY stanza (`studies/git44-wave266-landing-1212.md:178`) names the right branch with freeze HEAD `0a7a21ba` in the `@` slot (E8, hygiene).

**F2 — The relay healed for this row and its tranche, not for the cohort.** Git44's quoted 06:24:19Z is +598 s after filing and +266 s after the payload freeze (both cross-checks pass). Fill20c tranche: 3/5 quoted instants valid (git34, git41, git44; READY->done 227-276 s) but git37 and git47 carry exactly their wave266 stamps (05:16:43Z at `studies/git37-wave266-landing-1212.md:33`; 05:16:19Z at `studies/git47-wave266-landing-1212.md:23`), pre-filed by 3449/3487 s with naive waits ~5x their row ages. Git12's instant is unquoted. Census: 8 valid, 2 rejected with provenance, 1 missing (E4, sweep table).

**F3 — READY->LANDED for git44 is a point this cycle: 276 s (97 s to squash + 179 s squash->done).** It is brief-tier at both ends (fused relay second, NIC hub `at`), bounded in-clone by the measured squash, and the ordering filed <= READY <= commit <= done holds exactly (598 + 97 = 695; 97 + 179 = 276). Reporting the wave263 band method here would discard a relay that passes the only test available; reporting the point as measured would overclaim its tier. Both errors are named so neither is made (E4, E5, E6). It is the slowest of the three valid fill20c seats (227 s git34, 249 s git41, 276 s git44) and sits inside the fill20c cluster, never pooled with the fill22c cluster (1765-1803 s).

**F4 — Order is exact, and the lag is composition, now compressed.** Commit order == done order 11/11; for the valid-8 subset READY order == done order 8/8. Git44's 179 s decomposes exactly as tail 24 + dwell 135 + flush 20; position 11 (git34) pays 0 + 135 + 28 = 163 s. Dwell 135 s (146 s wave263; 124 s wave259b, same band); commit span collapsed to 47 s (376 s wave263), so the whole wave's lags sit in a 21 s band (163-184 s). No per-row lander-speed claim is made or needed (E10, sweep table). The fill20c READY->done cluster (227-276 s) is an order of magnitude below the fill22c cluster (1765-1803 s); the cluster, not the seat, explains the difference.

**F5 — First-try is a bounded negative at squash granularity.** Exactly one landed squash names each of the 11 cohort rows in `--all`; the brief chain names no FIX note. No builder commit for the subject row survives in-clone and no subject branch ref remains, so restate rounds inside the branch and builder==squash identity are both invisible here. Consistency with a first READY, never a per-row verdict (E7, E8). This is the third consecutive cycle on this seat with the builder ref absent (wave259, wave266, this row).

**F6 — The stanza defect is half-fixed by form, and the parser trap is the residue.** Seven-cycle progression: wave212 wrong branch + dead sha; waves 232-259b right branch + another commit's sha; wave263 subject (this payload's predecessor) right branch + no sha slot (first honest form); wave266 subject (this payload) right branch + freeze HEAD in the `@` slot. `ready_note.parse` reads branch='branch' from all `READY:`-prefixed stanzas (measured, `superleader/ready_note.py:122-128`). Artefact stanzas are builder-side text, never hub notes (`studies/evidence-sha-discipline-1210.md`, 2026-12-11); the hub form itself is exact (`burst/supervisor.py:537-538`). The template fix that remains is mechanical: no `READY:` prefix in artefacts, or a post-commit-generated stanza (hygiene).

**F7 — Zero->refill repeats at the same tempo.** Last flip 06:29:03Z -> probes 06:33:33Z (+270 s after the last flip) + 06:36:02Z (OPEN=0 each) -> this study row filed 06:38:52Z, 170 s after probe 2 (wave263: +200 s after probe 2; wave266 crop: +195 s). A one-row-per-fill pipeline's steady state is OPEN=0 between flip and replacement; refill latency, not landing rate, is what the probes see (E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — assert `ready_at >= decode(row_id)` in the brief/allocation builder for every tranche, and quote the stamp of the row named, never the seat's previous row.** New evidence this wave: the assertion would now pass fill22c 5/5 (git26 flipped from -2350 s pre-filed in wave263 to +848 s valid here) yet still catch git37 (-3449 s) and git47 (-3487 s), whose quoted 05:16:43Z/05:16:19Z are verbatim their wave266 stamps (`studies/git37-wave266-landing-1212.md:33`, `studies/git47-wave266-landing-1212.md:23`) — the seat-keyed join defect survives in the fill20c tranche. First testable step: builder-side assert red on those 2 of 10 quotes, green when each relayed second belongs to its row; also relay git12-class missing instants as missing, never silently. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Fix the artefact stanza template so honesty survives the parser: drop the `READY:` prefix from payload stanzas (or generate them post-commit with the builder sha), and add a red test scanning landed payloads (branch row-id == landed subject row; `@` sha absent or == that row's builder head, never another commit).** Seven cycles: six quoted wrong shas, the seventh (wave266 payload, `studies/git44-wave266-landing-1212.md:178`) quotes freeze HEAD — the first honest form — yet `parse()` reads branch='branch' from it (measured, `superleader/ready_note.py:122-128`). A test that parses artefact stanzas as notes would have caught both shapes; the hub form (`burst/supervisor.py:537-538`) needs no change. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Report READY legs by cluster, never pooled, beside the span arithmetic (commit span 47 s -> flip span 28 s, dwell 135 s, exact order 11/11 and 8/8).** Valid READY->done here is 227-276 s (fill20c, n=3) or 1765-1803 s (fill22c, n=5); any pooled mean invents a wait no row had, and any pooled statistic including the 2 rejected quotes is worse. Price commit->done (163-184 s, tail+dwell+flush) separately from every READY leg (F2, F4). | 3 | 5 | 5 | 5 | 5 | **23** |
| 4 | **Relay the hub `at` and READY sha12 with every fill brief (stop dropping `at` in `notes_of`, `burst/supervisor.py:102-107`); retain builder refs in-clone.** Git44's point is valid but still B-tier at both ends, git12's instant is unquoted, and with no builder commit in `--all` the hub READY sha12 is the only surviving copy of the builder head. First testable step: a test asserting the landed note payload carries `at` for SEEN/READY/LANDED, red today. This row is the third consecutive cycle on this seat with the builder ref absent (wave259, wave266, this row) — the wave266 lesson was not acted on in the allocation form. | 5 | 5 | 4 | 3 | 4 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at 06:33:33Z + 06:36:02Z (OPEN=0), refill row filed 06:38:52Z = +170 s after probe 2 (wave263: +200 s; wave266 crop: +195 s). A growing probe->filing leg is a queue alarm even when landings look fast (F7). | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first — per-row relay validation in the builder (24).** It is the only lesson this cut adds tranche-level evidence for: the defect wave263 found at 16/22 is healed in fill22c (5/5 valid, this row included) and alive in fill20c (2 exact previous-cycle stamps), so the fix is a builder assertion by row id, decidable today with row-id decode alone, and every sibling study this wave inherits the defect if it copies git37's or git47's quote. Lesson 2 (23) closes the seven-cycle stanza saga at its parser residue; lesson 3 (23) stops pooled READY statistics from inventing waits; lesson 4 (21) upgrades future points from B-tier to measured; lesson 5 (21) keeps refill latency visible. Lessons 2 and 3 tie on total; lesson 2 ranks first on the G tie-break as scored (a false-proof sha form corrupts evidence itself, a reporting choice only misreads it).

## Risks

- The SEEN+READY second is a fused brief relay (B-tier); the separate SEEN text, its own second, and the hub READY sha12 are NIC (`burst/supervisor.py:102-107` drops the event `at`). The 276 s point inherits that tier at both ends; its in-clone bounds (filed <= READY <= commit <= done) are M/D, its value is B.
- The 2 rejected quotes (git37, git47) are proven previous-cycle stamps by exact-match provenance, but whether the join error is in the brief builder or upstream hub relay is NIC here; the artefact finding stands either way: what this brief quotes for those rows cannot be used as their READY.
- Claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds are NIC for this seat (E2); the filed->READY leg (598 s) bundles claim, mirror, pulse and work with no internal split. No cause is guessed.
- The payload stanza (hygiene) is builder-side template text; whether the hub READY note at push carried the correct builder head is NIC, and no builder commit survives in-clone to check (E8). The exact hub form (`burst/supervisor.py:537-538`) is code-proven, its posting on this row is not in-clone provable beyond the landed squash's existence.
- First-try is a bounded negative at squash granularity only; builder-side restates and hub-side FIX rounds without a new squash commit would be invisible in-clone. The builder ref has been absent for three consecutive cycles on this seat (wave259, wave266, this row).
- Open counts are B-tier (board DB gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The 11-seat cohort is this brief's allocation; READY-leg statistics are n=8 valid (in two clusters, never pooled), never n=11. Other rows landed in cycle267 (scoped landed >=1318, B) carry no quoted flips here and are not folded into the wave statistics.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the other 10 payloads) is measured only where stated; the 10 sibling payloads were not re-scanned stanza-by-stanza this run.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill11b brief (row `t_26121306385203f543`): 11-seat cycle267 allocation; subject done 06:28:55Z, SEEN+READY 06:24:19Z, no sha; 2 relayed READY shas; probes 06:33:33Z + 06:36:02Z OPEN=0; scoped landed >=1318 (cycle267); READY remainder pending lander incl. git4 flip 06:28:59Z | 2026-12-13 | tool (0d) | E1-E4, E6, E9, E10, sweep table, F2, F3, F7 |
| S2 | Landed squash `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a` — `git show`/`git rev-parse`/`git merge-base` in this worktree: committer 06:25:56Z, parent `3fe9a72`, 1 file +182, blob `51b1aa5f` == HEAD blob, ancestor of HEAD | 2026-12-13 | tool (0d) | E5, F1 |
| S3 | Builder-absence proof: `git log --all --grep=t_261213061421cb2303` (1 line, squash only) and `git rev-parse --verify origin/burst/t_261213061421cb2303` (exit 128), this clone | 2026-12-13 | tool (0d) | E7, E8, F5 |
| S4 | Subject payload (landed blob) `studies/git44-wave266-landing-1212.md`: wall freeze 06:19:53Z and suite tail `5093 passed, 4 skipped, 312 xfailed in 73.48s` (CHECK output); READY stanza at `:178` naming freeze HEAD `0a7a21ba` | 2026-12-13 | tool (0d) | E3, E4, E8, hygiene, F1, F6 |
| S5 | Predecessor stamp tables: `studies/git37-wave266-landing-1212.md:1,33,116-117` (git37 fill10b stamp 05:16:43Z, sha `2bdcc9adc5e1`) and `studies/git47-wave266-landing-1212.md:1,23` (git47 fill25 stamp 05:16:19Z) | 2026-12-13 | tool (0d) | E4, F2, sweep table note, ranked rule 1 |
| S6 | Same-seat predecessor chain `studies/git44-wave266-landing-1212.md` (2026-12-13) and `studies/git44-wave259-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, stanza-deferral and clone-relative resolution forms | 2026-12-13 | tool (0d) | Method, F1-F6, F8 (third consecutive builder-ref-absent) |
| S7 | `studies/git24-wave267-landing-1212.md` (2026-12-13): 11-seat sweep decomposition, commit/done order, dwell 135 s, rider `3fe9a72`, refuted-stamp provenance, bimodal clusters | 2026-12-13 | tool (0d) | Sweep table, F2, F4, F5, F7 |
| S8 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Sweep window, F4, F8 |
| S9 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E11, F3, ranked rule 1 |
| S10 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E7, F5 |
| S11 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated; artefact text is not a hub note | 2026-12-11 | method (2y) | E5, hygiene, F1, F6 |
| S12 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E6, E10 |
| S13 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration; plus code re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-12 | method (2y) / tool (60d) | E3, E4, E9, tiers, CHECK |
| S14 | Row-id decode method: `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 | 2026-12-11 | method (2y) | E1, E4 cross-check, E9, lesson 1 |
| S15 | `studies/git26-wave267-landing-1212.md` (2026-12-13): per-row relay validation lesson, bimodal cluster proof, parser trap measurement, scored lessons | 2026-12-13 | tool (0d) | Ranked lessons, hygiene, F6 |
| S16 | `datetime` stdlib — leg decomposition, percentage arithmetic, span/median/mean | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F3, F4, sweep table |

Dated tally: S1-S15 = 15 dated sources inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10); S16 is proven math, named and excluded per the brief.

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse, E2) is NIC: filed->READY (598 s) cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E7).
- Commit->done (179 s) and READY->squash (97 s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (06:25:33Z-06:26:20Z) and flip clock (06:28:35Z-06:29:03Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (hygiene): the subject's quoted `@` sha `0a7a21ba` resolves in this clone but is a Feed commit (`0a7a21b` "Feed: 3 planned briefs filed..."), not this row's builder head, and neither relayed READY sha resolves (exit 128); absence of the builder ref proves only this clone's ref state at this freeze.
- Per-wave clusters (F4) rest on n=5 and n=3 valid stamps; the fill20c cluster excludes git37/git47 (refuted) and would shift if their true READY seconds were ever relayed. Never quote the pooled 1212.6 s mean.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Stamp validation assumes the row-id filing decode (house method, D): if a row id were minted before its hub filing, a stamp could validate spuriously — but the 2 refutations are corroborated independently by exact predecessor-stamp matches in landed tables (S5), which the decode does not explain away.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the other 10 payloads) is measured only where stated; the 10 sibling payloads were not re-scanned stanza-by-stanza this run.
- The builder ref has been absent for three consecutive cycles on this seat (wave259, wave266, this row); filed->READY 598 s is bounded only by the payload freeze (332 s + 266 s), never split.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave267-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave267-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213061421cb2303 --oneline` (subject line: squash only); `git rev-parse cab48c5:studies/git44-wave266-landing-1212.md` == HEAD blob; `git merge-base --is-ancestor cab48c5 HEAD` (exit 0); `git rev-parse --verify origin/burst/t_261213061421cb2303` (exit 128, builder NIC); `git cat-file -e 0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (exit 128, builder sha unresolved); row-id decode of `t_261213061421cb2303` (06:14:21Z) before the quoted 06:24:19Z (E4 validation); `ready_note.parse` of the payload stanza line (hygiene, branch='branch')

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T08:43:52Z at HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993`), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave267-landing-1212.md
47
$ python3 tools/study_freshness_check.py studies/git44-wave267-landing-1212.md
studies/git44-wave267-landing-1212.md: dated=33 oldest=2026-12-10 reference=2026-12-13
(exit 0)
$ git log --all --grep=t_261213061421cb2303 --oneline
cab48c5 SL-GOAL study git44-wave266-landing-1212 [fill20c] (burst agent git44, row t_261213061421cb2303)
(1 line: the squash only, E7)
$ git rev-parse cab48c57e9924f6bdbd8533d2a2c354b4a1b116a:studies/git44-wave266-landing-1212.md HEAD:studies/git44-wave266-landing-1212.md
51b1aa5fed76967ad9b704d0d6196103b9558c36
51b1aa5fed76967ad9b704d0d6196103b9558c36
$ git merge-base --is-ancestor cab48c57e9924f6bdbd8533d2a2c354b4a1b116a HEAD; echo exit=$?
exit=0
$ git rev-parse --verify origin/burst/t_261213061421cb2303; echo exit=$?
exit=128
$ git cat-file -e 0a7a21bac05e6c4d5ef35a02127788eea2645d9f; echo exit=$?
exit=0 (resolves, but it is a Feed commit 0a7a21b "Feed: 3 planned briefs filed...", not this row's builder head)
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_261213061421cb2303 @ 0a7a21ba'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_261213061421cb2303', 'text': 'READY: branch burst/t_261213061421cb2303 @ 0a7a21ba'}
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 78.04s (0:01:18)
```

Independent recompute by the checker (stdlib `datetime`): filed->freeze 332 s, freeze->READY 266 s, filed->READY 598 s, READY->squash 97 s, squash->flip 179 s, READY->done 276 s, filed->squash 695 s, filed->done 874 s, done->probe1 278 s, done->probe2 427 s, probe2->filed 170 s, done->filed 597 s — all as stated in the Derived intervals and the sweep table. Predecessor-stamp spot greps confirmed (`studies/git37-wave266-landing-1212.md:33` git37 stamp 05:16:43Z, `studies/git47-wave266-landing-1212.md:1` git47 stamp 05:16:19Z). Wave266 payload freeze spot-checked (`studies/git44-wave266-landing-1212.md` CHECK output: wall freeze 06:19:53Z, suite `5093 passed, 4 skipped, 312 xfailed in 73.48s`).

## READY

READY: branch `burst/t_26121306385203f543` (no `@` sha in this stanza — a payload cannot contain its own commit sha; the hub READY note carries the builder head's sha12, and this worktree's freeze HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993` is the base this file was written on, not this row's head; only staged file is `studies/git44-wave267-landing-1212.md`). Subject landed sha `cab48c57e9924f6bdbd8533d2a2c354b4a1b116a` (git-measured, ancestor of HEAD, blob-equal to HEAD; builder commit NIC — ref absent in this clone for the third consecutive cycle). The pre-existing harness-written `opencode.json` modification is environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git44-wave267-landing-1212.md (new — this file only)
