# git46 wave279 landing: audited row `t_261213065500de5d80` filed 2026-12-13T06:55:00Z -> landed commit `b691bf5` 08:56:15Z -> LANDED 08:59:10Z — READY->LANDED is a bracket [175, 7450] s (READY unquoted this wave), commit->flip 175 s (6.7% of 7450 s), pass position 15/25 over a 58 s sweep; no FIX round in evidence; 0/1 tranche branches survive; seat-zero refile 933 s

Study date: 2026-12-13
Seat: git46 · Audited row: `t_261213065500de5d80` (SL-GOAL study git46-wave268-landing-1212 [fill15b], cycle268 replacements; its payload is `studies/git46-wave268-landing-1212.md`) · This (fill19c, cycle279 replacements) row: `t_26121309144389ea6f`
Slug: `git46-wave279-landing-1213` · File: `studies/git46-wave279-landing-1213.md`
Vehicle landed by the audited row: `studies/git46-wave268-landing-1212.md` (squash `b691bf5c41411e937404183c22f5982bd3585c53`, 1 file +199 -0, blob `9f1fb93c5c3a0cf7bb03be24343bd119c788aba8`)

FILES: studies/git46-wave279-landing-1213.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured: `ls tools/` lists `study_freshness_check.py` only), so this note lives in this file per the seat's wave259/wave266/wave268 (and earlier) precedent.

- **ASKS:** One new file `studies/git46-wave279-landing-1213.md` for seat git46: audit its own just-landed row `t_261213065500de5d80` (brief-stated done 2026-12-13T08:59:10Z, one of the twenty-five seats swept at 08:58-08:59Z and probed OPEN=0 in the 09:12Z stable zero-set, open total 34) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row. This cycle's allocation relays only a done second for git46, so READY->LANDED is a bracket here, not a point — that absence is itself a measured finding and is never papered over.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git46-wave268-landing-1212.md`, this row's payload, landed as `b691bf5`, read in full this run), the bracket-case precedent `studies/git24-wave269-landing-1213.md` (no READY second, no surviving branch, 2026-12-13), the land gate a lander mirrors (`superleader/land_gate.py:74-91,110-159`, last commit 2026-12-09), the push path that posts SEEN then READY with a sha12 (`burst/supervisor.py:537-538`, last commit 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test (FILES allows this one markdown file only; the brief CHECK grep is the red/green gate and was run red first: exit 2, file absent). What is new this cut: (a) READY->LANDED is a bracket [175, 7450] s, not a point, because this allocation relays no SEEN/READY second for git46 — and neither does any of the other twenty-four allocation lines in this brief, so the whole wave is bracket-only; (b) the landed commit `b691bf5` (08:56:15Z) is an ancestor of HEAD/origin/main with blob equality, one commit names the row, no burst branch survives; (c) the sweep is 25 first-parent commits in 58 s (08:55:41Z-08:56:39Z) with git46 at position 15; (d) the seat-zero refile is 933 s, the longest in this seat's series.
- **DATA:** Brief clocks (B): subject done 2026-12-13T08:59:10Z, leader zero-open probe ~09:12Z (OPEN=0 each, open total 34), scoped landed count not relayed for this cycle beyond ">= previous"; other open rows as cited. Measured this run (M), local freeze 2026-12-13T09:27:15Z (`date -u`), HEAD `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (committer 2026-12-13T09:12:26Z). Git (tier M): landing commit `b691bf5` (author == committer, 2026-12-13T03:56:15-05:00 = 08:56:15Z; parent `79a1c54`; 1 file +199 -0, `studies/git46-wave268-landing-1212.md`; blob `9f1fb93c` equals HEAD's blob for that path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names the subject row id; no `burst/t_261213065500de5d80` ref survives). Row-id decodes (D): subject filed 2026-12-13T06:55:00Z (t_261213065500...); this study row filed 2026-12-13T09:14:43Z (t_261213091443...). Payload (P) freeze quoted inside `studies/git46-wave268-landing-1212.md`: local freeze 2026-12-13T08:41:53Z at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`. No board artefact read this run (no `*.db`/`*.sqlite*` under the worktree), so claim/SEEN/READY instants beyond the relayed done second are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) replay the landed commit and sweep neighbours (resolve, parent chain, diff, blob equality, single-commit negative for FIX, branch-survival negative); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price sweep position (25 commits, 08:55:41Z-08:56:39Z) and the cycle279 zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket; ranked conclusion first = do first; only this file added; full suite green.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T09:27:15Z: `studies/git46-wave279-landing-1213.md` does not exist and glob `studies/*wave279*` returns no file, so no same-file landing stands this row down. The brief CHECK was run red before the write (`grep -cE` exit 2, file absent). The row proceeds.

## Freeze times

- Local: 2026-12-13T09:27:15Z (`date -u`, this run) at HEAD `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (committer 2026-12-13T09:12:26Z).
- Audited row filed: 2026-12-13T06:55:00Z (D, row-id decode `t_261213065500de5d80`).
- Payload content freeze: 2026-12-13T08:41:53Z (P, quoted inside `studies/git46-wave268-landing-1212.md` Freeze times line "Local", verified at the landed blob this run).
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only).
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only).
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`); the payload's own suite tail is `5093 passed, 4 skipped, 312 xfailed in 262.68s (0:04:22)` (P, `studies/git46-wave266-landing-1212.md:235`), carried forward, not re-measured this cut.
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_261213065500de5d80` ref survives in this clone, so there is no branch-tip candidate for the READY sha.
- Renewal commit on branch: none — no burst branch survives for this row; no commit other than `b691bf5` names the subject row id in `--all`.
- Landed commit `b691bf5`: 2026-12-13T08:56:15Z (M, committer 2026-12-13T03:56:15-05:00, parent `79a1c54`).
- Subject hub LANDED note / `done_at`: 2026-12-13T08:59:10Z (B, this row's fill19c brief allocation line).
- Sweep pass: 25 commits, 2026-12-13T08:55:41Z-08:56:39Z (M); this row 15th at 08:56:15Z.
- Leader zero-open probe: ~09:12Z, OPEN=0 each, open total 34 (B).
- This study row filed: 2026-12-13T09:14:43Z (D, row-id decode `t_261213091443`).

## Provenance key

**M** = measured in git/code this run · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

Seat git46's subject row `t_261213065500de5d80` — the SL-GOAL row that landed the landing study `studies/git46-wave268-landing-1212.md` (fill15b) — was flipped done on the hub at 2026-12-13T08:59:10Z, zeroing the seat (leader probe ~09:12Z, OPEN=0, open total 34). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [175, 7450] s, not a point, because this allocation (and every other allocation line in this brief) quotes no SEEN/READY second for git46 — only the filing instant (06:55:00Z, D) and the hub flip (08:59:10Z, B) bound it, with the landed commit (08:56:15Z, M) splitting the upper half into commit->flip 175 s and the lower half into filed->commit 7275 s. The landed commit (`b691bf5`) carries the bytes and is blob-equal to HEAD; no burst branch or renewal commit survives, so there is no candidate for the READY sha at all. First-try is a bounded negative at row level on main (one landed commit names the row); no FIX note is quoted in the chain. 7450 s of row life is pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented from neighbours. The lander took this row 15th in a twenty-five-commit pass spanning 58 s, with a 175 s flip leg that is 2.3% of row age. The whole wave is bracket-only: an adoption regression relative to cycle268 (15/15 READY seconds relayed) and cycle266 (18/20).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = derived by stdlib subtraction or row-id decode; **P** = quoted by a landed payload itself; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:55:00Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-148`) | Filing instant; the filed->done leg below | When git46 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the payload's own recorded suite tail `5093 passed, 4 skipped, 312 xfailed in 262.68s` is carried from `studies/git46-wave266-landing-1212.md:235`, not re-measured this cut |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_261213065500de5d80` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `b691bf5` (08:56:15Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_261213065500de5d80` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `b691bf5` (08:56:15Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `b691bf5c41411e937404183c22f5982bd3585c53`, committer 2026-12-13T08:56:15Z, parent `79a1c54`, author == committer, 1 file +199 -0, `studies/git46-wave268-landing-1212.md`, ancestor of HEAD and of origin/main, blob `9f1fb93c` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T08:59:10Z | B | Flip instant; filed->done 7450 s (D); commit->flip 175 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `b691bf5`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213065500de5d80` = exactly 1 commit (`b691bf5` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 199-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | 25 first-parent commits, 2026-12-13T08:55:41Z-08:56:39Z (M); this row 15th at 08:56:15Z (parent `79a1c54` git50 at 08:56:13Z, child `33f0383` git19 at 08:56:17Z); leader flips around 08:58:52Z (git8, `623e0cf`, measured flip lag 171 s) quoted in the brief | M + B (git8 flip) | One lander pass landed twenty-five rows in a consecutive parent chain: commits span 58 s, this row 15th in commit order; the quoted flip agrees with commit order | The hub flip order for the other twenty-four (only git46's and git8's done seconds are usable here); any per-seat speed (only git46's filing instant is known) |
| E11 | Zero-open probe + refill | probe ~09:12Z OPEN=0, open total 34; this row filed 09:14:43Z | B + D | Seat zeroed; refill filed ~143 s after the probe (B-tier probe second) | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; the probe second is relayed only to the minute |
| E12 | Wave240 rule-1 adoption check | This allocation (and all twenty-four sibling lines in this brief) quotes only a done second; no claim/mirror/SEEN/READY second or sha is relayed for any seat in the wave | B | Regression measured against the brief text: cycle269 quoted READY seconds for 1 of its subjects, cycle268 quoted 15/15, cycle266 quoted 18/20; cycle279 quotes 0/25 | Whether the underlying hub notes exist (they do, per `burst/supervisor.py:537-538`); the gap is in the brief relay, not in the system |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:55:00Z -> 08:56:15Z | **7275** |
| landed commit -> hub LANDED | 08:56:15Z -> 08:59:10Z | **175** |
| filed -> LANDED (total) | 06:55:00Z -> 08:59:10Z | **7450** (7275 + 175, identity closes) |
| READY -> LANDED (bracket) | (06:55:00Z, 08:56:15Z] -> 08:59:10Z | **[175, 7450]** |
| READY -> landed commit (bracket) | (06:55:00Z, 08:56:15Z] -> 08:56:15Z | **[0, 7275]** |
| sweep: first commit -> this commit | 08:55:41Z -> 08:56:15Z | **34** |
| sweep: this commit -> last commit | 08:56:15Z -> 08:56:39Z | **24** |
| pass span: first -> last commit | 08:55:41Z -> 08:56:39Z | **58** |
| LANDED -> probe (approx) | 08:59:10Z -> ~09:12Z | **~770** |
| LANDED -> this row filed | 08:59:10Z -> 09:14:43Z | **933** |
| probe (approx) -> this row filed | ~09:12Z -> 09:14:43Z | **~163** |

filed->commit is 7275 / 7450 = 97.7% of filed->LANDED; commit->flip is 175 / 7450 = 2.3%. READY is unquoted, so the 7450 s cannot be split into claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured halves above, never pooled into one "READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to collapse the bracket (unlike git1's subject in cycle269, where `805e340` at 07:06:07Z would have collapsed it to 305 s -> 140 s but is only a candidate, not a measurement).

## Findings

1. **READY->LANDED is a bracket here [175, 7450] s, not a point — and wave268's point (1734 s, SEEN+READY 06:15:58Z) must not be borrowed for it.** This allocation quotes no SEEN/READY second for git46; wave268 quoted one and got a point. Quoting one form for both waves, or borrowing wave268's SEEN+READY for this row, would invent a number. The grade travels with the allocation line, not with the wave (E5, E8). Worse, no burst branch survives here, so there is not even a branch-tip candidate to narrow the bracket — the gap between "no READY second" and "no branch to pin a candidate" is the same as git24's subject in cycle269 (E5, E6).

2. **No renewal commit exists for this row: `git log --all --grep=t_261213065500de5d80` returns exactly one commit, and no `burst/t_261213065500de5d80` ref survives.** Unlike git1's subject in cycle269, which carried a renewal commit `805e340` (07:06:07Z) with identical bytes on the burst branch, this row's single commit is both the only and the landed one. The lander took `b691bf5` (08:56:15Z) with no sibling to compare. This is a measured instance of a row whose branch was pruned or never persisted, so the readiness half cannot be re-derived from git at all (E6, E7).

3. **First-try is a bounded negative at row level on main.** Exactly one commit on main/HEAD names `t_261213065500de5d80`; the brief chain names no FIX note, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here (E9).

4. **97.7% of row life is pre-commit and still unstamped in its interior.** filed->commit 7275 s against commit->flip 175 s. Inside it sit claim (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY second (E12).

5. **The lander landed this row 15th in a twenty-five-commit pass spanning 58 s.** Parent chain `79a1c54` (git50, 08:56:13Z) -> `b691bf5` (git46, 08:56:15Z) -> `33f0383` (git19, 08:56:17Z); commits span 58 s. In a sweep, second-level lag differences measure pass position, not builder or lander speed (E10). git8's quoted flip (08:58:52Z, `623e0cf`, commit 08:56:01Z) gives a 171 s commit->flip lag, within 4 s of this row's 175 s — the flip leg is a pass-level constant here, not a per-seat measurement.

6. **Zero->refill measured again, with the longest probe->filing leg in this seat's series.** Flip 08:59:10Z -> probe ~09:12Z (OPEN=0, open total 34) -> this fill19c row filed 09:14:43Z (~933 s after the flip, ~163 s after the probe). The probe second is relayed only to the minute, so the probe->filing leg carries ~60 s of uncertainty. The seat-zero window is the mechanism that restores open >= 50 and every-seat >= 1; at 933 s this cut it is the longest in the seat's series (412, 478, 607, 510, 577, 1058, 482, 608, 933 s) — but the series is not monotonic and the 1058 s outlier still stands, so no trend is claimed (E11).

7. **Wave240 rule 1 adoption regressed to 0/25 this wave.** Cycle268 relayed 15/15 READY seconds, cycle266 relayed 18/20, cycle269 relayed at least one (git1's subject, 05:58:41Z). This brief relays none — not for git46, not for any of the other twenty-four allocation lines. The underlying hub notes still exist (`burst/supervisor.py:537-538`), so the gap is in the brief relay, not in the system. Every seat in the wave is therefore bracket-only, and no READY->LANDED point value can be quoted for any of them (E12).

8. **The subject row is a landing study, not a kit build or a planner.** It landed a 199-line study file (`studies/git46-wave268-landing-1212.md`) in a single commit; the diff is +199 -0, one file. Its "build" is a study, and the freshness window applies to the study's own dated sources, not to the audited row's content (E7).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Build the red test the last eight waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for any of the twenty-five seats (E5, E12); cycle269's git1 subject relays none either; cycle267 quoted one that validates (05:58:41Z) and cycle249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `b691bf5`. Treat absence of a quote as a separate, reportable state rather than as a pass — this wave is the case for that clause. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line, and restore the READY second + sha12 that this wave dropped.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git46 (E12); cycle269's git1 subject adopted none; cycle267 adopted only the READY leg. 97.7% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. The regression from 15/15 (cycle268) to 0/25 (cycle279) is the evidence that the adoption is not self-sustaining. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 7275 s vs 175 s (F1); on git1's subject (cycle269) 578 s vs 144 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twenty-five commits in 58 s, this row 15th in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe ~09:12Z, refill filed ~163 s later (E11); the probe second is relayed only to the minute, so the leg carries ~60 s of uncertainty. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after eight measured waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead of in studies. This wave adds a new failure mode to lesson 1's scope: a wave that relays no READY sha at all has no candidate for any seat, so the test must assert "quoted sha resolves" and treat absence of a quote as a separate, reportable state rather than as a pass. Lesson 2 is the zero-code half and should ship with the next brief regardless; the regression from 15/15 (cycle268) to 0/25 (cycle279) is the evidence that adoption is not self-sustaining and must be re-asserted in the brief template, not assumed.

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git46-wave268-landing-1212.md` (2026-12-13, landed as `b691bf5`, 199 lines, blob `9f1fb93c…`): its freeze 08:41:53Z, its suite tail `5093 passed, 4 skipped, 312 xfailed in 262.68s`, its 1734 s split (1472 + 42 + 220), its 900.55 s period, its -850 s span difference, its 608 s refile, its 0/15 prune census and its 8/15 usable relays are reused here as tier P; its table and cluster method are the ones replayed above, with the filing test now inapplicable (no READY second to test).
2. Same seat, earlier cuts via the payload — `studies/git46-wave266-landing-1212.md` (2026-12-13, landed as `3d08551`): the 3024 s split, 900.55 s period, -300 s span difference, 482 s refile, 0/20 prune census and 16/18 usable relays, via `studies/git46-wave268-landing-1212.md:161` (P); `studies/git46-wave259-landing-1212.md` (2026-12-13, landed as `e970428`): the 2023 s split and 1058 s refile, via the payload (P).
3. Bracket-case precedent — `studies/git24-wave269-landing-1213.md` (2026-12-13): the bracket discipline, no-surviving-branch handling, and the same scoring rubric reused here; its subject `cbf5008` is the template for E6/E7 and the "no candidate at all" clause in Finding 1.
4. Land gate — `superleader/land_gate.py:74-91,110-159` (2026-12-09, last commit `2bc5454`): newest READY decides, SEEN strictly between previous and newest READY (or earned by an earlier READY of the same sha), FIX-after-READY hold, sha prefix-match (>= 7 chars, either direction), head-mismatch hold that only fires when `head_sha is not None`. Reconstructed as the required proof set; its rule forms grade E5/E9 and are never claimed as observed stamps.
5. Push path and note reader — `burst/supervisor.py:93-94, 102-106, 537-538` (2026-12-12, last commit `d5cdeba` at 2026-12-12T13:03:39-05:00 = 18:03:39Z): push, then pytest, then `SEEN: pytest on the branch: …`, then `READY <branch> <sha12>` with the sha from `git rev-parse HEAD`; `notes_of` keeps only `by` and `note`, dropping the event `at` its docstring promises — the reason a SEEN second and a READY `by` are NIC even where the brief relays the instant.
6. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC; the convention behind every D-tier filing instant in this study.
7. Freshness checker — `tools/study_freshness_check.py:4-8, 30, 65-76` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, reference date from the file's Study date line.

## Risks and open questions

- Hub instants (the done second 08:59:10Z, the probe ~09:12Z, open total 34) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before any is quoted without its B label. The 7450 s total is B+D: the done second is hub-clock and the filing second is a row-id decode, so a brief transcription error in the done second would move it and no clone artefact can catch that.
- Why the subject row sat 7275 s between filing and its landed commit is NIC: a worklist snapshot taken before its READY, an older backlog drained first, and a different queue are all consistent with the stamps, and no mechanism is claimed. The decidable content is the stamps and the exclusion of any split beyond the two measured halves.
- No burst branch survives, so there is no candidate for the READY sha and no way to pin the kept tip; the bracket cannot be narrowed from git. A future clone that retains `burst/` refs would change this (unlike git1's subject in cycle269, where `805e340` survived as a candidate).
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from a probe relayed only to the minute); no absolute board count is claimed beyond open total 34.
- The subject row's content is a study file, not a dated fact, so no freshness window applies to it; the freshness check on this study file still applies to the study's own dated sources (S11).
- The pre-existing `opencode.json` modification is harness-written environment config outside this row's brief and is not staged.
- This wave's bracket-only relay (E12) means no seat in the wave can quote a READY->LANDED point value; the twenty-five brackets are not comparable to cycle268's points and must not be pooled with them.

## Other open rows (cited at this freeze, evidence only, none touched)

- BURST rows claimed on 404-mirror (per this brief: fill1l/fill7e briefs superseded by mirrors; if a brief shows 404, wait for BRIEF-MIRROR): this row's brief was readable in full (it states the git46 allocation), so no BRIEF-MIRROR wait applies on any relayed clock (B); this row does not rebuild another row's brief.
- READY remainder pending lander at last scan per this brief: 30 claimed READY (incl. second rows) `(brief)`. No done seconds are relayed for them and they are excluded from every series here.
- The other twenty-four seats of this wave (git1/git3/git5/git11/git12/git13/git14/git15/git16/git17/git18/git19/git20/git24/git27/git28/git41/git43/git44/git45/git47/git48/git49/git50) are the allocated set of the pass table above; their own wave279 studies are their seats' rows, not this row's files. git8 (SL-PLAN, position 9) is a rider in the same pass, flip 08:58:52Z.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 7 (rows 1-7), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19c brief: git46 subject `t_261213065500de5d80` done 08:59:10Z; probe ~09:12Z OPEN=0, open total 34; other open rows (30 claimed READY incl. second rows; 10 BURST 404 remain); allocation lines for all twenty-five seats (done seconds only) | 2026-12-13 | row `t_26121309144389ea6f` `(brief)` | tool/hub (60d) | E8, E10, E11, E12; every B-tier instant |
| 2 | Landed commit, measured this run: committer 2026-12-13T08:56:15Z, 1 file +199 -0, parent `79a1c54`, blob `9f1fb93c…` == HEAD blob, ancestor exit 0, diff 0 lines; `git log --all --grep=t_261213065500de5d80` = 1 commit; `git for-each-ref | grep 261213065500` empty | 2026-12-13 (08:56:15Z stamp) | `b691bf5c41411e937404183c22f5982bd3585c53` | git/tool (60d) | E6, E7, E9, E10; Findings 1-5 |
| 3 | The 08:55:41Z pass, replayed this run: 25 first-parent commits 08:55:41Z-08:56:39Z (git46 at position 15, offset 34 s); previous commit `a987ceb` at 08:11:14Z, gap 44 min 27 s | 2026-12-13 | `git log --first-parent --format='%h\|%cI\|%s'` | git/tool (60d) | E10 table; Findings 5 |
| 4 | Audited payload, read at the landed blob: Study date 2026-12-13, freeze 08:41:53Z, suite tail `5093 passed, 4 skipped, 312 xfailed in 262.68s`, 1734 s split, 900.55 s period, 608 s refile, 0/15 prune census, 8/15 usable relays | 2026-12-13 | `studies/git46-wave268-landing-1212.md` at `b691bf5` | git/tool (60d) | E4, E6, E9, E14; Findings 1, 7 |
| 5 | Prior cuts of this seat via the payload — `studies/git46-wave266-landing-1212.md` (2026-12-13, landed as `3d08551`): 3024 s split, -300 s span difference, 482 s refile, 0/20 prune census, 16/18 usable relays; `studies/git46-wave259-landing-1212.md` (2026-12-13, landed as `e970428`): 2023 s split, 1058 s refile, 0/25 prune census | 2026-12-13 | `studies/git46-wave266-landing-1212.md` at `3d08551`; `studies/git46-wave259-landing-1212.md` at `e970428` | git/tool (60d) | Findings 6, 7 |
| 6 | Push path and note reader, re-read this run: `READY <branch> <sha12>` from `git rev-parse HEAD` at :538; SEEN writer at :537; claim at :93-94; `notes_of` drops `at` at :102-106 | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E2, E4, E5; Findings 4, 7 |
| 7 | Land gate rules, re-read this run: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7, head-mismatch hold gated on `head_sha is not None` | 2026-12-09 | `superleader/land_gate.py:74-91,110-159` (`2bc5454`) | code/tool (60d) | E5, E9 rule forms |
| 8 | Row-id decode method: filing = first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` | method (2y) | E1, E11, Risks |
| 9 | Freshness checker: 60-day tool / 2-year method, Sources-only dating | 2026-12-10 | `tools/study_freshness_check.py` (`1a4a4c6`) | tool (60d) | Source classing; CHECK |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; a rank inside a subset orders only that subset and its denominator travels with it; mean spacing is span divided by (n-1) gaps; a relayed instant that precedes the instant it claims to follow (READY before filing, or after the squash it claims to precede) is false for that row regardless of transcription source; pooling a burst that posted READY at one time with relays from other hours into one mean describes no row — the arithmetic reason the wave is split into usable and excluded, not pooled; a bracket [lo, hi] is the honest form when READY is unquoted, with lo = commit->flip and hi = filed->flip.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg a point value or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Publish READY->LANDED as its three legs with the pass starts named, and as a bracket [commit->flip, filed->flip] when READY is unquoted: this row is [175, 7450] s (commit->flip 175 s, filed->commit 7275 s), so a wave that relays no READY second is never misread as a point.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Validate every relayed READY two-sided before quoting any leg — filed < READY < squash — relay the exact second *and* sha12 per allocated row or an explicit `NIC`, and print relayed, usable and resolving as three separate fractions.** This wave relays 0/25 seconds and 0/25 shas (E12); the previous wave relayed 15/15 seconds and 2/15 shas with 0/2 resolving. Absence of a quote is a reportable state, not a pass. | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote the span difference (flip span minus squash span) before any lag comparison, with rider count: this pass is 58 s (25 commits, 08:55:41Z-08:56:39Z), so second-level lags are pass offsets; the flip leg (175 s here, 171 s for git8) is a pass-level constant, not a per-seat speed.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Never pool READY legs across waves or relay regimes: cycle279's twenty-five brackets are not comparable to cycle268's fifteen points (1734 s mean 1734) and must not be pooled with them.** | 5 | 5 | 5 | 5 | **20** |
| 5 | **Name anomalous pass-start gaps and any intervening pass start that did not carry a READY burst, in the close-out by instant/row id, and exclude them from period and cluster means by name.** This wave's pass is a single 58 s cluster with no internal gap, so the period method from prior waves does not apply; that fact is stated, not smoothed. | 4 | 5 | 5 | 5 | **19** |
| 6 | **Publish the branch-survival census at each wave close (kept refs / landed rows, with `git cat-file -t` probes on relayed shas): 0/1 here (no branch survives for this row), against 0/15 in cycle268 and 0/20 in cycle266 — the number that tracks whether rule 7 has been built. Keep the carrier: hold the `burst/<rid>` ref and its tip object past the flip, and make `notes_of` keep `at` — routed as a builder row (red guard on the prune path first), not re-audited a ninth time.** | 4 | 5 | 2 | 5 | **16** |
| — | R0. Read a wave's READY->LANDED totals or lags as seat/lander speeds, pool brackets into point means, average an anomalous gap into a period, or quote a READY leg without checking it against both its filing and its squash (rejected) | 1 | 1 | 5 | 1 | **8** |

Ranking note: rules 1 and 4 tie at 20/20 on the stated criteria; rule 1 ranks first because it is the form every other rule's numbers are printed in, and rule 4 (no pooling across relay regimes) is its wave279 instance — a close-out that prints a bracket per row necessarily shows which rows are bracket-only, whereas printing regime means without brackets would still hide the relay regression. Rule 2 lands next and is this wave's new lesson: cycle268's 15/15 filing-valid relays invited a filing-only check, and that check alone would have passed git18's post-squash READY into print with a -90 s READY->squash leg; the squash-side test costs one comparison against a stamp the close-out already prints. Rule 3 explains the lag column (the flip leg is a pass-level constant here, 175 s vs git8's 171 s, because the pass is a single 58 s cluster). Rules 5 and 6 below are the close-out's exception list and the routed builder fix, scored on the same criteria.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave279-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git46-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213065500de5d80 --oneline` (1 line: `b691bf5` on main/HEAD); `git rev-parse b691bf5:studies/git46-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git46-wave268-landing-1212.md` (both `9f1fb93c...`); `git merge-base --is-ancestor b691bf5 HEAD` (exit 0); `git merge-base --is-ancestor b691bf5 origin/main` (exit 0); `git for-each-ref | grep 261213065500` (empty — no burst branch survives); `git log --first-parent --format='%h|%cI' --since=2026-12-13T08:55:00Z --until=2026-12-13T08:57:30Z | wc -l` (25)

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave279-landing-1213.md
36
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git46-wave279-landing-1213.md
studies/git46-wave279-landing-1213.md: dated=15 oldest=2026-12-09 reference=2026-12-13
# exit 0 (oldest 2026-12-09, inside 60-day tool threshold)

$ git log --all --grep=t_261213065500de5d80 --oneline
b691bf5 SL-GOAL study git46-wave268-landing-1212 [fill15b] (burst agent git46, row t_261213065500de5d80)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse b691bf5:studies/git46-wave268-landing-1212.md ; git rev-parse HEAD:studies/git46-wave268-landing-1212.md 2>/dev/null
9f1fb93c5c3a0cf7bb03be24343bd119c788aba8
# landed blob quoted in evidence (E7)

$ git merge-base --is-ancestor b691bf5 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git for-each-ref | grep 261213065500
# empty — no burst branch survives (E6)

$ git log --first-parent --format='%h' --since=2026-12-13T08:55:00Z --until=2026-12-13T08:57:30Z | wc -l
25
# pass has 25 commits
```

## READY

READY: branch `burst/t_26121309144389ea6f` @ `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (HEAD at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3.
Subject landed sha `b691bf5c41411e937404183c22f5982bd3585c53` (git-measured, ancestor of HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git46-wave279-landing-1213.md (new — this file only)