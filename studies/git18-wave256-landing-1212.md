# git18 wave256 landing 1212: fill22 row t_261213023624d07444 done 2026-12-13T03:49:02Z — READY->LANDED 2141 s on brief clocks (1850 s to landed commit + 291 s commit->done), landed squash `ffa2d2e`, 5th of 22 in commit, done and relayed-READY order; lag 291 s = 165 + 116 + 10 construction, not seat pace

Study date: 2026-12-13
Slug: `git18-wave256-landing-1212` · Seat: git18 · This row: `t_261213035701651619` (fill22b, cycle256 replacement, filed 2026-12-13T03:57:01Z by row-id decode) · Subject row: `t_261213023624d07444` (fill22 study row; its payload is `studies/git18-wave251-landing-1212.md`; hub done 2026-12-13T03:49:02Z per this row's fill22b brief) · Landed commit in clone: `ffa2d2e094b6e7731e31ddbfdaa94e41f722079e` (git-measured, ancestor of HEAD at this freeze)
FILES: studies/git18-wave256-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git18-wave256-landing-1212.md` is absent from this worktree before this row's first write and absent from every commit (`git log --all --oneline -- studies/git18-wave256-landing-1212.md | wc -l` -> 0 measured 2026-12-13T04:04:32Z; `studies/*wave256*` glob -> no files). The brief CHECK run before the first edit failed red on the absent file (`grep: ... No such file or directory`, exit 2) — the red state of Done-when 1. No sibling wave256 slug exists in this clone at this freeze. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status --porcelain` -> ` M opencode.json`); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` holds `study_freshness_check.py` only (the named door test is absent, as recorded at `studies/git18-wave251-landing-1212.md:13`). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed.

- **ASKS:** One new file `studies/git18-wave256-landing-1212.md` answering one question: seat git18's just-landed fill22 row `t_261213023624d07444` flipped done at 2026-12-13T03:49:02Z inside the burst_lander drain (allocated commits 2026-12-13T03:41:50Z-03:46:56Z, flips 03:48:52Z-03:50:09Z) that zeroed twenty-two seats (leader probes 03:51:09Z + 03:54:02Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. This seat's wave251 cut (`studies/git18-wave251-landing-1212.md`, 2026-12-13) carries the tail+dwell+flush decomposition and the bracket discipline; wave255 (`studies/git16-wave255-landing-1212.md`, 2026-12-13) carries the `notes_of` winner still unfixed. New here, measurable nowhere earlier: (a) the subject is itself a wave251 study landing, so its payload carries an in-file CHECK-output section and a READY stanza that honestly names its *first* commit, not its tip — the audit grades that stanza against the two builder commits still on the remote branch; (b) the allocated segment is 24 commits with 2 interleaves (git3, git8), not wave251's consecutive 22, and the relay split moved: 20 of 21 study seats relay a READY second, git37 relays SEEN only, and the sole non-study seat git4 (SL-PLAN) relays none — the wave251 SL-relay gap persists at denominator 1.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z), wall freeze `date -u` 2026-12-13T04:04:32Z. Subject landed commit `ffa2d2e` resolves, is an ancestor of HEAD, author == committer, parent `fc75803` (git37), 1 file 198 insertions (`studies/git18-wave251-landing-1212.md`), blob `68cfb57b` equal to HEAD's blob for that path. Body/subject grep `--all` for the subject row returns 3 commits: the landed squash `ffa2d2e` plus two builder commits on `origin/burst/t_261213023624d07444` (`c8d8173` first commit 2026-12-13T03:05:42Z, `2ef1116` restate 03:09:09Z), neither an ancestor of HEAD. The twenty-two allocated commits sit inside one consecutive 24-commit first-parent segment `12f8e09..c4dedcc` (2026-12-13T03:41:50Z-03:46:56Z): 22 allocated + 2 interleaved (git3 `8d0f0f3`, git8 `40c812b`). Brief tier: subject SEEN+READY relay 03:13:21Z, done 03:49:02Z; probes 03:51:09Z + 03:54:02Z OPEN=0 each; scoped landed >=1192 (cycle256).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash and the 24-commit parent segment (resolve, ancestor, subject, parent, diff, blob equality, allocated-vs-builder commit split) pairing by parent segment + `(burst agent <seat>, row <id>)` subject form, never by raw `--all` count, which the still-live builder branch inflates to 3 this run; (3) decode filing and compute legs, spans, tail/dwell/flush with stdlib `datetime`, publishing both the brief-clock READY->LANDED point and the in-clone band; (4) grade the payload's in-file CHECK/READY stanza as A-tier text against its blob and its two builder commits; (5) score the fleet lesson with weights stated first, re-checking wave251/wave255 winners; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED published as brief point 2141 s inside its in-clone band [291, 2393] s, never pooled; first-try stated as a bounded negative distinguishing landed squash from builder commits; cohort table complete 22/22 with the 24-commit segment and its 2 interleaves named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git18's subject row `t_261213023624d07444` — the fill22 study row that landed `studies/git18-wave251-landing-1212.md` — flipped done on the hub at 2026-12-13T03:49:02Z, 5th of the twenty-two seats zeroed in this drain. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what should the fleet do first?

Answer: READY->LANDED is **2141 s on brief clocks** (relayed SEEN+READY 2026-12-13T03:13:21Z -> done 03:49:02Z), split 1850 s READY->landed-commit (M+B) + 291 s commit->done (M+B); in-clone, with builder tip 03:09:09Z and landed commit 03:44:11Z as the only M bounds, it is the band **[291, 2393] s** containing that point. The landed squash (`ffa2d2e`) carries the bytes, blob-equal to HEAD. Position is 5 of 22 in commit, done and relayed-READY order; the 291 s lag is 165 s tail + 116 s dwell + 10 s flush — position arithmetic on a 306 s commit span compressed into a 77 s flip span, not seat pace.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:36:24Z (D, row-id decode `t_261213023624d07444`)
- Builder first commit `c8d8173`: 2026-12-13T03:05:42Z (M, on `origin/burst/t_261213023624d07444`, not an ancestor of HEAD)
- Builder restate commit `2ef1116`: 2026-12-13T03:09:09Z (M, same branch)
- Hub SEEN+READY relay: 2026-12-13T03:13:21Z, one relayed second for the pair (B, this row's fill22b brief)
- Landed commit `ffa2d2e`: 2026-12-13T03:44:11Z (M, committer 2026-12-12T22:44:11-05:00)
- Allocated commit window: 2026-12-13T03:41:50Z-03:46:56Z (M, 22 allocated inside the consecutive 24-commit segment `12f8e09..c4dedcc`)
- Allocated flip window: 2026-12-13T03:48:52Z-03:50:09Z (B, twenty-two quoted `done_at` seconds)
- Subject hub done: 2026-12-13T03:49:02Z (B, this row's fill22b brief)
- Leader zero-open probes: 2026-12-13T03:51:09Z and 03:54:02Z, OPEN=0 each, identical zero-set (B, this row's fill22b brief)
- This study row filed: 2026-12-13T03:57:01Z (D, row-id decode `t_261213035701651619`)
- This worktree HEAD: `1d13db1` (committer 2026-12-13T03:59:20Z), freeze by `date -u` 2026-12-13T04:04:32Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the claim it carries is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:36:24Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; filed->READY = 2217 s and filed->done = 4358 s legs | When git18 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC (instant) + M (branch) | The builder branch still exists in-clone: `origin/burst/t_261213023624d07444` (measured), carrying both builder commits (E9) | The claim second; hub note seconds are dropped in-tree (`burst/supervisor.py:102-106`, E4) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent read its brief |
| E4 | SEEN note (pytest line) | relayed as one pair-second 2026-12-13T03:13:21Z (B); pytest tail/agent/model n/p | B (second) + M (code form) | The SEEN carrier exists and precedes READY on the push path: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>`, sha from `git rev-parse HEAD` (`burst/supervisor.py:532`, `:537-538`); the payload's in-file CHECK text claims grep 38 / freshness dated=22 / suite 5093 passed at its own freeze (`studies/git18-wave251-landing-1212.md:169-194`, A-tier) | The SEEN pytest tail, agent seconds or model for this row; that the pair-second is the SEEN second rather than the READY second (one second relayed for the pair) |
| E5 | READY note (at/by/sha) | at: 2026-12-13T03:13:21Z (B pair-second); by: git18 (B allocation); sha12: n/p hub-side; in-artefact stanza names first commit `c8d8173` and labels it first (`studies/git18-wave251-landing-1212.md:198`, A-tier) | B + A/NIC | READY existence is implied by the landing under `decide()` (`superleader/land_gate.py:110-159`: newest READY decides, SEEN before it, no FIX after it, READY sha prefix-matched walker-side); the in-file stanza honestly labels its sha as the first commit, not the tip `2ef1116` | The hub READY sha12 value; READY->LANDED in-clone stays a band (§stages) because the hub second is B-tier and `notes_of` drops `at` |
| E6 | Landed commit = pushed tip | `ffa2d2e094b6e7731e31ddbfdaa94e41f722079e`, committer 2026-12-13T03:44:11Z, parent `fc75803` (git37), author == committer, 1 file 198 insertions, ancestor of HEAD, blob `68cfb57b842804cd6dbc4260fd415421af24cf07` == HEAD blob | M | The content main carries (PASS-EQUIV: landed bytes == HEAD bytes); position input for E10 | The push second itself; the builder-side split between the two builder commits as landed (the squash is one commit) |
| E7 | Payload content + its own CHECK text | In-file CHECK output at `studies/git18-wave251-landing-1212.md:169-194` (grep 38, freshness `dated=22 oldest=2026-12-09`, suite `5093 passed, 4 skipped, 312 xfailed` at its freeze) | A (note text M in blob) | The payload's claimed evidence is present verbatim in the landed bytes (blob-equal, E6) | That those counts reproduce at this freeze (this audit re-measures only blob identity; the payload's suite count was row-side at its freeze, NIC here) |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T03:49:02Z | B (brief) | Flip instant; commit->flip = 291 s; position 5/22 | The sha the LANDED note quotes (brief quotes none; the only in-segment candidate carrying the file is `ffa2d2e`, E6) |
| E9 | First-try / FIX rounds | `--all` grep for the subject row -> 3 commits: landed squash `ffa2d2e` (ancestor of HEAD) + builder `c8d8173` (first, 03:05:42Z) and `2ef1116` (restate CHECK outputs, 03:09:09Z) on `origin/burst/t_261213023624d07444` (both non-ancestors); brief relays no FIX for git18 | M (bounded negative) | One landed squash; two pre-READY builder commits, the second labelled a self-restate of CHECK outputs, not a FIX response; no FIX-labelled commit in evidence | A hub-side first-try verdict: a FIX with no new commit, or a retry inside the branch before `c8d8173`, is invisible here |
| E10 | Cohort position | 5 of 22 in commit order, 5 of 22 in flip order, 5 of 20 in relayed-READY order (git37 SEEN-only and git4 SL-PLAN excluded from the READY order) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty-two rows; the two interleaved rows' flips (git3/git8, §cohort) |
| E11 | Zero->recover context | probes 03:51:09Z + 03:54:02Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 03:57:01Z (D), 179 s after probe 2, 479 s after the subject flip | B + D | Replacement-driven refill: one study per seat filed after the confirming probe | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1/E5/E6/E8; point on brief clocks, band in-clone)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY (pair-second) | 02:36:24Z -> 03:13:21Z | **2217 s = 36m57s** (50.9% of filed->done) | D (E1 + E5, B second) |
| READY -> landed commit | 03:13:21Z -> 03:44:11Z | **1850 s = 30m50s** (86.4% of READY->done) | D (E5 + E6) |
| landed commit -> hub done | 03:44:11Z -> 03:49:02Z | **291 s = 4m51s** | D (E6 + E8) |
| READY -> LANDED (done) | **2141 s brief-clock point**, inside in-clone band **[291, 2393] s** | band bounds: READY >= builder tip commit 03:09:09Z and READY <= landed commit 03:44:11Z on the push-then-land path (`burst/supervisor.py:532-538`); done 03:49:02Z minus each bound | D (E5 + E6 + E8 + E9) |
| filed -> landed commit | 02:36:24Z -> 03:44:11Z | **4067 s = 67m47s** | D (E1 + E6) |
| filed -> LANDED (row age) | 02:36:24Z -> 03:49:02Z | **4358 s = 72m38s** | D (E1 + E8) |

The band is honest arithmetic, not a missing-measurement trick: the brief point (2141 s) is B-tier and the in-clone M bounds are the builder tip and the landed commit, so any reader who distrusts the relay still gets [291, 2393] s. READY->commit (1850 s) is the dominant leg of the brief point; the commit->flip leg (291 s) is the small, segment-priced leg (§cohort: 165 + 116 + 10 for this seat).

## Cohort table — this drain's twenty-two allocated seats inside the 24-commit segment

Tier M commit columns replayed this run at HEAD `1d13db1`; tier B READY seconds (20 of 22; git37 SEEN-only, git4 none) and flip seconds (22 of 22) are this row's fill22b brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the consecutive 24-commit first-parent segment `12f8e099..c4dedcc` (24 commits, each parent the previous, `git rev-list --reverse 12f8e099..c4dedcc | wc -l` -> 24) joined to the brief row in each subject's `(burst agent <seat>, row <id>)` form. The segment carries 2 interleaved non-allocated commits (git3-wave249 `8d0f0f3` between git36 and git49; git8 SL-X `40c812b` between git7 and git11); their flips are not in this brief and are not folded into the allocated statistics. These twenty-two are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---:|---|---|---|---|---|---|---:|---|---|
| 1 | git26 | `t_26121302363561f1b6` | `6d0fb38` | 03:41:50 | 03:12:59 | 03:48:52 | 422 | 306 + 116 + 0 | 2153 / 1731 |
| 2 | git21 | `t_26121302362995f3c4` | `e0b56c2` | 03:42:18 | 03:13:07 | 03:48:54 | 396 | 278 + 116 + 2 | 2147 / 1751 |
| 3 | git23 | `t_2612130236322baf43` | `104e79c` | 03:42:40 | 03:13:11 | 03:48:57 | 377 | 256 + 116 + 5 | 2146 / 1769 |
| 4 | git37 | `t_26121302523735ff0f` | `fc75803` | 03:43:03 | SEEN-only 03:13:18 | 03:49:00 | 357 | 233 + 116 + 8 | n/p |
| 5 | **git18 (this seat)** | **`t_261213023624d07444`** | **`ffa2d2e`** | **03:44:11** | **03:13:21** | **03:49:02** | **291** | **165 + 116 + 10** | **2141 / 1850** |
| 6 | git36 | `t_261213025235a2ebb0` | `d5f850c` | 03:44:35 | 03:13:29 | 03:49:04 | 269 | 141 + 116 + 12 | 2135 / 1866 |
| 7 | git49 | `t_26121302364470b6be` | `42f1044` | 03:45:20 | 03:13:29 | 03:49:09 | 229 | 77 + 116 + 17 | 2140 / 1911 |
| 8 | git30 | `t_261213023640935da3` | `3a6e73d` | 03:45:39 | 03:13:31 | 03:49:11 | 212 | 77 + 116 + 19 | 2140 / 1928 |
| 9 | git31 | `t_26121302523165c897` | `86cff6c` | 03:45:53 | 03:13:44 | 03:49:13 | 200 | 63 + 116 + 21 | 2129 / 1929 |
| 10 | git39 | `t_2612130252406aa782` | `ab08292` | 03:46:02 | 03:13:47 (sha `0e8d22e7f1be`, B) | 03:49:18 | 196 | 54 + 116 + 26 | 2131 / 1935 |
| 11 | git41 | `t_26121302524357d880` | `47a08d8` | 03:46:10 | 03:13:49 | 03:49:23 | 193 | 46 + 116 + 31 | 2134 / 1941 |
| 12 | git24 | `t_261213023634efe8a3` | `7728e49` | 03:46:18 | 03:14:04 | 03:49:30 | 192 | 38 + 116 + 38 | 2126 / 1934 |
| 13 | git48 | `t_261213025253b310fa` | `3c6f9f4` | 03:46:23 | 03:14:05 | 03:49:35 | 192 | 33 + 116 + 43 | 2130 / 1938 |
| 14 | git43 | `t_261213025245938eb0` | `aaabd3f` | 03:46:27 | 03:14:57 | 03:49:38 | 191 | 29 + 116 + 46 | 2081 / 1890 |
| 15 | git25 | `t_261213022409251381` | `72991bd` | 03:46:32 | 03:15:06 | 03:49:41 | 189 | 24 + 116 + 49 | 2075 / 1886 |
| 16 | git28 | `t_26121302363768d33d` | `21480f4` | 03:46:35 | 03:15:25 | 03:49:46 | 191 | 21 + 116 + 54 | 2061 / 1870 |
| 17 | git34 | `t_261213025234bef7b2` | `6cdef9b` | 03:46:37 | 03:16:49 | 03:49:49 | 192 | 19 + 116 + 57 | 1980 / 1788 |
| 18 | git44 | `t_261213025247e1fada` | `f1fac98` | 03:46:40 | 03:19:02 | 03:49:51 | 191 | 16 + 116 + 59 | 1849 / 1658 |
| 19 | git22 | `t_2612130236304f10c9` | `d0a3d95` | 03:46:42 | 03:19:35 | 03:49:54 | 192 | 14 + 116 + 62 | 1819 / 1627 |
| 20 | git7 | `t_2612130210274fc7e0` | `8a83fa5` | 03:46:47 | 03:20:59 | 03:49:58 | 191 | 9 + 116 + 66 | 1739 / 1548 |
| 21 | git11 | `t_2612130236131adfce` | `4697ed7` | 03:46:52 | 03:22:49 | 03:50:06 | 194 | 4 + 116 + 74 | 1637 / 1443 |
| 22 | git4 | `t_2612130316211fa328` | `c4dedcc` | 03:46:56 | n/p (SL-PLAN) | 03:50:09 | 193 | 0 + 116 + 77 | n/p |

Derived cohort numbers (all stdlib, this run): allocated commit span **306 s**, flip span **77 s**, span difference **-229 s**, dwell (last allocated commit -> first allocated flip) **116 s**; lags (commit->done) n=22, min 189 s (git25), max 422 s (git26), band 233 s, mean 238.6 s, median 193.5 s; positions 13-22 plateau at 189-194 s. Order preservation: commit order == flip order 22/22; relayed-READY relative order == commit order 20/20 (git36/git49 tie at 03:13:29Z). Relayed READY->done (n=20): 1637-2153 s, mean 2044.7 s, median 2129.5 s; READY->commit (n=20): 1443-1941 s, mean 1809.7 s, median 1868 s; relayed READY span 590 s (03:12:59Z-03:22:49Z) against a 77 s flip span. Tail+dwell+flush sums verified 22/22. All twenty-two landed commits: author == committer, ancestors of HEAD (measured this run); twenty-one payloads are `studies/*-landing-1212.md` additions, git4's is the SL-PLAN round-40 E/F plan file. Brackets for the two unrelayed seats: git37 READY->done in [357, 3383] s (filed 02:52:37Z decode, done 03:49:00Z); git4 in [193, 2028] s (filed 03:16:21Z decode, done 03:50:09Z).

Cross-wave comparison (same decomposition): this drain — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s on span difference -229 s, segment 24 commits with 2 interleaves; wave251 (`studies/git18-wave251-landing-1212.md:97`) — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s on -41 s, segment consecutive 22/22. The lag band widened because the commit span widened (306 vs 86 s), not because any seat slowed: dwell stays in a 116-127 s band across the two waves, and the late-segment plateau (189-194 s here, 172-178 s at wave251 positions 7-22) is the same construction. Never read a per-seat speed order off these lags.

## Findings

**F1 — The relay split persists, now at denominator 1 SL seat plus 1 SEEN-only study.** Wave251 measured 19/19 study seats relayed and 0/3 SL code seats, and ranked "relay the second for SL seats" first. This wave: 20 of 21 study seats relay a READY second (git37 relays SEEN 03:13:18Z only, "READY per notes" with no second), and the sole non-study seat git4 (SL-PLAN round 40) relays none. Git18's own READY->LANDED is therefore a brief point (2141 s) while git37's is the bracket [357, 3383] s and git4's is [193, 2028] s — same drain, different relay completeness, exactly the wave251 F1 shape at a smaller denominator.

**F2 — The 291 s lag is position arithmetic.** Span difference -229 s = flip span 77 s - commit span 306 s; git18 at position 5 pays tail 165 s + dwell 116 s + flush 10 s = 291 s. Positions 13-22 plateau at 189-194 s because tail shrinks as flush grows. The 2 interleaves do not break the decomposition (tails are priced on allocated endpoints), but they widen the segment the tails are priced over — quoting a lag without its span difference and segment shape repeats the wave251 F2 error.

**F3 — READY->commit is the queue, commit->done is the tail.** Git18: 1850 s of its 2141 s READY->done (86.4%) elapsed before the landed commit existed; cohort median READY->commit is 1868 s against a 193.5 s median lag. The landed-commit stamps preserve ready order (20/20) and flip order (22/22), the shape of one drain working a queue — but no pass start or cadence is recorded in-clone (grep this run over `burst/`+`superleader/`+`tools/`: no pass-start/interval/cadence line), so the 1850 s cannot be priced as phase wait vs skipped passes (F4 of wave255, still NIC).

**F4 — First-try grading must split landed squash from builder commits while the branch lives.** Raw `--all` grep returns 3 commits for this row (E9), not the 1 of pruned waves: the squash `ffa2d2e` (ancestor) plus builder `c8d8173`/`2ef1116` on the still-present `origin/burst/t_261213023624d07444`. The builder's second commit is a self-restate of CHECK outputs at 03:09:09Z, 252 s before the relayed READY second — a restate before READY, not a FIX round after one (K05 shape absent in evidence). First-try here means: 1 landed squash, 2 pre-READY builder commits, 0 FIX-labelled commits. Any counter that reads raw `--all` counts will mis-grade every row whose branch has not been pruned yet.

**F5 — The payload's READY stanza names its first commit and says so.** `studies/git18-wave251-landing-1212.md:198` names `c8d8173` as "the first commit that carried this file alone" and states the restating commit lands after it — the honest form of wave255's F5 (a READY sha that is not the tip). Here the label prevents the misread: `c8d8173` is the first builder commit (03:05:42Z), the tip is `2ef1116`, and neither is the squash `ffa2d2e`. An auditor extracting "the READY sha" from the stanza without reading the label would pair the row with the wrong commit.

**F6 — Filed->READY is half the row age.** 2217 s (50.9% of filed->done) elapsed before the relayed READY second; inside sit claim (NIC, E2), mirror recovery (NIC, E3), build (first builder commit at filed+1758 s), pytest, push and queue. The split among those is not observable in-clone (`notes_of` drops `at`, E4) and is not guessed.

**F7 — Zero->recover still waits for probe 2.** Probe 1 (03:51:09Z) read 127 s after the subject flip and 60 s after the last allocated flip (03:50:09Z); probe 2 (03:54:02Z) confirmed OPEN=0 with the identical zero-set 173 s later; this study row was filed 179 s after probe 2. Wave235's winner (file from probe 1) remains unadopted at the third measurement; the probe->filing leg (~179 s) is now the same order as probe gaps fleet-wide and still small next to the 2217 s filed->READY leg.

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept weights from wave251/wave255, so wave studies stay comparable). Prior winners re-checked at this freeze (M): wave255 rank 1 (keep `at` in `notes_of`, `burst/supervisor.py:102-106`) — **still unfixed**: re-read this run at HEAD `1d13db1`, the comprehension still returns only `by`/`note`; wave251 rank 1 (relay the SEEN+READY second for SL seats) — **still unadopted**: git4 (SL-PLAN) relays none this wave (F1); wave249 rank 1 (READY-stanza red-test scanner) — **still unbuilt**: grep `cat-file` over `tests/*.py` this run hits embedded study prose only, no scanner over landed stanzas; wave235 rank 1 (file refill from probe 1) — **unadopted**: filed 179 s after probe 2 (F7).

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point in-clone for every seat including git4/git37, and the brief relay (rank 2) stops being load-bearing. Ranked first by wave239/247/251/255 too; re-read this run shows it still unfixed, so it compounds every wave. One comprehension line plus a red test. |
| 2 | **Relay the READY second (and state SEEN-only / SL exceptions as brackets) on every allocation line** | 4 | 5 | 5 | **4.60** | F1: 20/22 relayed this wave; git37 (SEEN-only) and git4 (SL-PLAN) become silent brackets [357, 3383] s / [193, 2028] s. One template line, decidable today. Ranked below rank 1 on truth because a brief relay stays B-tier in-clone; ranked above rank 3 on the tie-break because it changes the input data, not only the reading. |
| 3 | **Quote the span difference and price tail+dwell+flush before any lag or seat comparison** | 4 | 5 | 5 | **4.60** | F2: -229 s (77 - 306), dwell 116 s, git18 = 165 + 116 + 10 = 291 s at position 5 of 22; positions 13-22 plateau 189-194 s. One subtraction kills the per-seat speed reading before it starts. |
| 4 | **Stamp the squash sha + committer clock into the LANDED note and log the drain pass start** | 4 | 4 | 4 | **4.00** | F3: READY->commit (median 1868 s) cannot be priced as phase wait vs skip without a pass start (grep: none in-clone this run); the squash stamp turns the flip column M+M and makes order checks pure-git. It repairs a column, not the trail — hence rank 4. |
| 5 | **Grade first-try by ancestor squash, and label in-file shas first-vs-tip** | 3 | 4 | 5 | **3.90** | F4/F5: raw `--all` count is 3 while the branch lives (1 squash + 2 builder); the payload stanza names its first commit honestly (`:198`). Counting and labelling rules cost nothing and stop the two concrete mispairings measured here. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` (`burst/supervisor.py:104-105`). Red test first on a synthetic row: events with `{'by','at','data'}`, assert `notes_of` returns the `at` unchanged (red today — dropped, re-read this run); then keep it (green). It ranks above the relay template because the relay only moves the B-tier point into the brief, while `at` makes the point exist in-clone for rows whose brief relay is missing by class (git4, git37).

### First executable step (follow-up builder row)

1. **Red first:** a test with a fake-board fixture (events with `by`, `at`, `data.note`) asserting `notes_of` returns each note's `at` unchanged. Watch it fail today (E4).
2. **Wire rule 1:** keep `at` in the comprehension at `burst/supervisor.py:104-105`; land it green.
3. **Verify:** the new test, then `python3 -m pytest -q` full; proven at the next wave freeze when a sibling study can quote READY->LANDED as an in-clone point for an SL seat, not a band.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22b brief — twenty-two-seat allocation with `done_at` seconds (git18 2026-12-13T03:49:02Z, SEEN+READY 03:13:21Z), probes 03:51:09Z + 03:54:02Z OPEN=0 each, scoped landed >=1192 (cycle256), READY remainder pending lander | 2026-12-13 | row `t_261213035701651619` brief | tool (60 d) | E4, E5, E8, E10, E11, cohort table, F1, F7 |
| S2 | Landed segment replayed this run at HEAD `1d13db1`: subject `ffa2d2e` (git18, parent `fc75803`, commit 2026-12-13T03:44:11Z, 198 insertions) inside the consecutive 24-commit segment `12f8e099..c4dedcc` (03:41:50Z-03:46:56Z) with interleaves `8d0f0f3`/`40c812b`, author == committer, all ancestors of HEAD; subject blob == HEAD blob | 2026-12-13 | `ffa2d2e094b6e7731e31ddbfdaa94e41f722079e` | tool (60 d) | E6, E9, E10, cohort table, F2, F4 |
| S3 | Subject payload as landed: `studies/git18-wave251-landing-1212.md` (in-file CHECK `:169-194`, READY stanza naming first commit `c8d8173` at `:198`) | 2026-12-13 | blob `68cfb57b842804cd6dbc4260fd415421af24cf07` == HEAD | tool (60 d) | E5, E7, F5 |
| S4 | Push-path + note-reader code, re-read this run (posts SEEN/READY from `git rev-parse HEAD`; `notes_of` drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 532, 537-538` (HEAD `1d13db1`, 2026-12-13) | method (2 y) | E2-E5 tiering, F6, rank 1 |
| S5 | Lander rule `decide()` — newest READY decides, SEEN before it, no FIX after it, READY sha prefix-match | 2026-12-13 | `superleader/land_gate.py:84-159` (re-read this run) | method (2 y) | E5, E9, F4 |
| S6 | Predecessor cut, same seat: tail+dwell+flush decomposition, relay split 19/0 by row class, bracket discipline | 2026-12-13 | `studies/git18-wave251-landing-1212.md:97-127` | method (2 y) | F1, F2, cross-wave, lesson re-checks |
| S7 | Predecessor cut, next wave: `notes_of` winner still unfixed, READY-sha-names-base finding, pass-cadence gap | 2026-12-13 | `studies/git16-wave255-landing-1212.md:241-284` | method (2 y) | F3, F5, ranks 1/4 |
| S8 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1, E11, this-row filing |
| S9 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py:4-8, 30` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | §CHECK, source classing |

Dated tally: S1-S9 = 9 dated sources, all inside their classes at the 2026-12-13 reference (oldest 2026-12-10).
Proven math (flagged, any age, not counted): every duration, span, lag, tail/dwell/flush sum, mean, median, share, bracket bound and position (stdlib `datetime` subtraction, computed this run).

## Risks

- Hub instants (pair-second 03:13:21Z, done 03:49:02Z, probes) are B-tier; a hub read could move the 2141 s point. The M bounds [291, 2393] s, blob identity, parent segment, ancestor counts and code reads do not move with it.
- Git37's READY second and git4's are NIC in the brief (SEEN-only / SL-PLAN); their brackets rest on filed decode + done seconds + push-then-land ordering. If a re-READY after FIX existed hub-side with no landed trace, first-try for those seats would not hold (E9 states the bounded form for git18).
- The 1850 s READY->commit leg bundles lander queue, possible skipped passes, rebase-by-lander and squash; the split is NIC in-clone (no pass log, F3) and is not guessed.
- The payload's in-file CHECK numbers (grep 38, suite 5093 passed) are A-tier agent text at its freeze; this audit re-proves only blob identity (E7), not those counts at this freeze.
- First-try is a bounded negative over commits naming the row; hub-side FIX rounds with no commit are invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from two probes 173 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1192 (cycle256) is brief-tier, cited not measured.
- The `opencode.json` modification is pre-existing harness state, present before this row's first edit; it stays unstaged and is never part of the commit.

## FILES

studies/git18-wave256-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave256-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_261213023624d07444` (3 lines: 1 landed squash + 2 builder, E9); `git rev-parse ffa2d2e:studies/git18-wave251-landing-1212.md` == `git rev-parse HEAD:studies/git18-wave251-landing-1212.md`; `git merge-base --is-ancestor ffa2d2e HEAD` (exit 0); `git rev-list --reverse 12f8e099..c4dedcc | wc -l` (24)

## CHECK output (measured, not claimed; checker sub-agent run at first commit `eea4b25`, restated here)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave256-landing-1212.md
39
# >=5 dated sources verified (9 sources S1-S9 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git18-wave256-landing-1212.md
studies/git18-wave256-landing-1212.md: dated=15 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 15 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --oneline --grep=t_261213023624d07444
ffa2d2e SL-GOAL study git18-wave251-landing-1212 [fill22] (burst agent git18, row t_261213023624d07444)
2ef1116 t_261213023624d07444: SL-GOAL study git18-wave251-landing-1212 [fill22] restate CHECK outputs (burst agent git18, row t_261213023624d07444)
c8d8173 t_261213023624d07444: SL-GOAL study git18-wave251-landing-1212 [fill22] first commit (burst agent git18, row t_261213023624d07444)
# 3 lines: 1 landed squash ancestor of HEAD + 2 builder commits on the live branch (E9, F4)
$ git rev-parse ffa2d2e:studies/git18-wave251-landing-1212.md ; git rev-parse HEAD:studies/git18-wave251-landing-1212.md
68cfb57b842804cd6dbc4260fd415421af24cf07
68cfb57b842804cd6dbc4260fd415421af24cf07
# PASS-EQUIV: landed blob == HEAD blob (E6); merge-base --is-ancestor exit 0
$ git rev-list --reverse 12f8e099..c4dedcc | wc -l
24
# consecutive 24-commit segment: 22 allocated + 2 interleaves (cohort method, F2)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 87.85s (0:01:27)
# exit 0 on the first-commit state (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213035701651619` @ first commit `eea4b2500cb1eae3115cc6ddd5cce22b24cf4f44` — the first commit that carried this file alone (1 file, 187 insertions); this restating commit lands after it, so the line and the sha it names are never the same object (stated rather than hidden). CHECK output for the row note: brief CHECK grep count **39** >= 5 (this restating edit adds date-bearing lines, so the final count is >= 39); freshness exit 0 `dated=15 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed in 87.85s (0:01:27)` (checker sub-agent run, exit 0). Subject landed commit `ffa2d2e094b6e7731e31ddbfdaa94e41f722079e` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
