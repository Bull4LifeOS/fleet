# git21 wave256 landing 1212: audited row t_26121302362995f3c4 done 03:48:54Z — fill22b replacement study for seat zeroed by the 03:48-03:50Z sweep landing (fill22 wave251 study)

Study date: 2026-12-13

Slug: `git21-wave256-landing-1212` · Seat: git21 · Allocation row: `t_261213035702cce378` (SL-GOAL fill22b, cycle256 replacement; filed 2026-12-13T03:57:02Z by row-id decode) · Subject row: `t_26121302362995f3c4` (SL-GOAL fill22, cycle251 replacement; filed 2026-12-13T02:36:29Z by row-id decode; its deliverable was `studies/git21-wave251-landing-1212.md`; hub done 2026-12-13T03:48:54Z per this row's brief allocation) · Landed squash: `e0b56c20cd89cae43d257252a7d7413219653496` (git-measured this run; ancestor of HEAD and of `origin/main` at this freeze; local `main` ref is stale pre-sweep, see E6)

FILES: studies/git21-wave256-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave256-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave256-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (No `*wave256*` study exists in this worktree before this write.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave251-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave256-landing-1212.md` auditing seat git21's just-landed row `t_26121302362995f3c4` (done 03:48:54Z, zeroing the seat; leader probes 03:51:09Z + 03:54:02Z OPEN=0): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat predecessor `studies/git21-wave251-landing-1212.md` (2026-12-13) — the very payload this cycle audits. What is new measured this cycle, against that predecessor's open legs: (1) a builder commit survives here — `a7a26865` (2026-12-13T03:10:12Z) plus its origin ref `refs/remotes/origin/burst/t_26121302362995f3c4`, where the wave251 subject had no surviving READY ref, so READY-tip blob equivalence is provable this cycle (builder blob == squash blob == HEAD blob, E5/E6) even though the payload READY line still names the freeze HEAD (E5); (2) READY->LANDED is 2147 s, double the predecessor subject's 1045 s, with the same 82/18 split at the git commit; (3) this row is 2nd of the 22 allocated rows in both commit order (+28 s from the first allocated commit) and hub-done order (+2 s from the first allocated done), and the allocated commit order equals the hub order while commit span (306 s) far exceeds hub span (77 s).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z; `origin/main` is the same sha; local `main` stops at `d55de4eb` 2026-12-13T03:29:21Z, pre-sweep). Git: builder commit `a7a26865e1c4c7dbf93cccebb1802d1a66fb90f3` (2026-12-13T03:10:12Z; parent `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, the predecessor payload's freeze HEAD; exactly 1 commit in `fead2d08..a7a26865`; 1 file +183/-0) and landed squash `e0b56c20cd89cae43d257252a7d7413219653496` (author == committer, 2026-12-12T22:42:18-05:00 = 2026-12-13T03:42:18Z; parent `6d0fb38fde816e7f61bce8f8c80b05ff497e271f`, the git26 squash; 1 file +183/-0; blob `d03b7bdc6a6fb88c0ad8505747a5f2a8df828940` equal on builder, squash and HEAD; ancestor of HEAD and of `origin/main`; `git log --all --grep=t_26121302362995f3c4` = exactly those 2 commits; `refs/remotes/origin/burst/t_26121302362995f3c4` -> `a7a26865`). Brief relays (tier B): hub done 03:48:54Z; SEEN+READY 03:13:07Z [fill22]; sweep window dones 03:48:50Z-03:50:09Z; leader zero-open probes 03:51:09Z + 03:54:02Z, OPEN=0 each; scoped landed >=1192 (cycle256). No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted for this row in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay builder + squash (resolve, parents, diffs, blob equality across builder/squash/HEAD, recipe of the origin ref, single-builder-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the sweep position (2nd of 22 allocated in both orders; commit span vs hub span); (5) score the ranked fleet lessons, penalising the one repeat the data shows; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED 2147 s split at the git-anchored squash; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_26121302362995f3c4` — the SL-GOAL fill22 row whose deliverable was the wave251 landing study `studies/git21-wave251-landing-1212.md` — was flipped done on the hub at 2026-12-13T03:48:54Z, zeroing the seat (leader probes 03:51:09Z and 03:54:02Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `e0b56c20cd89cae43d257252a7d7413219653496`, ancestor of HEAD and of `origin/main`, blob-equal to the builder commit and to HEAD). READY->LANDED is **2147 s** (SEEN+READY 03:13:07Z tier B -> hub LANDED 03:48:54Z tier B), split at the git-anchored squash: 1751 s READY->squash (82%) and 396 s squash->hub flip (18%) — the same split the predecessor cycle measured for its own subject. First-try at row level: exactly one builder commit, no FIX commit, blob unchanged builder->squash. The row landed 2nd of the 22 allocated rows in both commit order and hub-done order; allocated commits span 306 s while hub flips span 77 s, in the same sequence.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:36:29Z (D, row-id decode `t_26121302362995f3c4`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row in the allocation (B ordering only, NIC seconds)
- Builder commit `a7a26865`: 2026-12-13T03:10:12Z (M)
- SEEN pytest line + READY (single quoted instant): 2026-12-13T03:13:07Z (B)
- READY sha named in the landed payload: branch `@ HEAD at this row's freeze` = `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (M; freeze HEAD of the wave251 payload, `studies/git21-wave251-landing-1212.md:179`; does not contain the study file, E5)
- Landed squash commit `e0b56c20`: 2026-12-13T03:42:18Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T03:48:54Z (B)
- Leader zero-open probes: 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T03:57:02Z (D, row-id decode `t_261213035702cce378`)
- This worktree HEAD: `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer 2026-12-13T03:59:20Z, == `origin/main`; local `main` `d55de4eb` at 2026-12-13T03:29:21Z is pre-sweep and excluded); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:36:29Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | quoted jointly with READY at 2026-12-13T03:13:07Z | B | The SEEN+READY instant the allocation names for this row; 175 s after the builder commit (E5) | The SEEN line's text |
| E5 | READY at/by/sha | at/by: 2026-12-13T03:13:07Z (B); sha in payload READY line: branch `@ HEAD at freeze` = `fead2d08` (M), a base commit that does not contain the study file; true builder tip `a7a26865` recovered from `refs/remotes/origin/burst/t_26121302362995f3c4` (M) | B + M | READY->LANDED computable (E7); builder-tip equivalence measured: `a7a26865` blob == squash blob == HEAD blob (`d03b7bdc`) | That the payload READY line named the tip — it names the freeze HEAD, the same defect wave251 recorded for its subject |
| E6 | Landed squash commit `e0b56c20` | 2026-12-13T03:42:18Z; parent `6d0fb38f` (git26 squash); 1 file +183/-0; blob `d03b7bdc` == builder == HEAD; ancestor of HEAD and of `origin/main` (both `1d13db1c`); local `main` (`d55de4eb`, 03:29:21Z) predates the sweep and does not contain the file — excluded, stated | M | The content the landed line carries; unchanged since landing (`git log --all -- <path>` = builder + squash only) | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T03:48:54Z | B | Flip instant; READY->LANDED 2147 s (B->B), split 1751 s to the git squash + 396 s squash->hub (derived B+M) | READY->LANDED to the second on git clocks alone (both endpoints are hub clocks) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121302362995f3c4` = exactly 2 commits (builder `a7a26865` + squash `e0b56c20`); `fead2d08..a7a26865` = 1 commit; no FIX in brief chain | M + B | Bounded negative: one builder commit, landed first-try with no FIX round after READY at row level; builder blob == landed blob | Lesson-level novelty — the payload's own subject (wave251 audit) is a separate count |
| E9 | Sweep position (22 allocated rows) | commit order: 2nd — git26 `6d0fb38f` 03:41:50Z first, git21 `e0b56c20` 03:42:18Z (+28 s), git4 SL-PLAN `c4dedcc0` 03:46:56Z last allocated; span 306 s. Hub order: git26 done 03:48:52Z first, git21 done 03:48:54Z (2nd, +2 s), git4 done 03:50:09Z last; span 77 s. Same sequence both orders | M + B | One lander pass landed the 22 allocated rows: order preserved commit->hub, flips compressed relative to commits; this row 2nd in both | Any per-row speed ranking — within-pass offsets are pass order, not builder speed. (Brief window start 03:48:50Z precedes the first allocated done by 2 s; possibly an unallocated row, NIC here) |
| E10 | Zero-open probes + refill | probes 03:51:09Z + 03:54:02Z OPEN=0; this row filed 03:57:02Z | B + D | Seat zeroed; probes at +135 s / +308 s after the flip; refill filed +488 s after the flip, 180 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E11 | Payload self-reference | The landed file is the wave251 study: it audits subject `t_261213013645f3ea8f`, records its own CHECK freeze 2026-12-13T03:07:03Z and READY line `:179` (`studies/git21-wave251-landing-1212.md:147,179`); its freeze HEAD `fead2d08` (`:45`) is exactly the builder commit's parent | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing; the builder->READY leg (175 s) is measured against the payload's own freeze | Whether the wave251 lessons were acted on (out of this row's chain; scored in lessons) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 02:36:29Z -> 03:13:07Z | **2198** |
| builder commit -> SEEN+READY | 03:10:12Z -> 03:13:07Z | **175** |
| SEEN+READY -> landed squash | 03:13:07Z -> 03:42:18Z | **1751** |
| SEEN+READY -> LANDED (READY->LANDED) | 03:13:07Z -> 03:48:54Z | **2147** |
| landed squash -> hub LANDED | 03:42:18Z -> 03:48:54Z | **396** |
| filed -> landed squash | 02:36:29Z -> 03:42:18Z | **3949** |
| filed -> LANDED (total) | 02:36:29Z -> 03:48:54Z | **4345** |
| sweep: first allocated commit -> this commit | 03:41:50Z -> 03:42:18Z | **28** |
| sweep: this commit -> last allocated commit | 03:42:18Z -> 03:46:56Z | **278** |
| sweep: first allocated done -> this done | 03:48:52Z -> 03:48:54Z | **2** |
| sweep: this done -> last allocated done | 03:48:54Z -> 03:50:09Z | **75** |
| LANDED -> probe 1 / probe 2 | 03:48:54Z -> 03:51:09Z / 03:54:02Z | **135 / 308** |
| probe 2 -> this row filed | 03:54:02Z -> 03:57:02Z | **180** |
| LANDED -> this row filed | 03:48:54Z -> 03:57:02Z | **488** |

READY->squash is 1751 / 2147 = 82% of READY->LANDED; squash->hub is 396 / 2147 = 18%. The predecessor cycle's subject split at its commit was 856 / 1045 = 82% and 189 / 1045 = 18% (`studies/git21-wave251-landing-1212.md:83`) — two cycles, same split, but READY->LANDED doubled (1045 s -> 2147 s), so the queue leg, not the flip leg, absorbed the growth.

## Findings

1. **PASS-EQUIV holds three ways this cycle: builder == squash == HEAD blob for `studies/git21-wave251-landing-1212.md`** (`d03b7bdc6a6fb88c0ad8505747a5f2a8df828940` all three sides) and the squash is an ancestor of HEAD and of `origin/main` (both `1d13db1c`). No later commit touches that file. Unlike the wave251 subject, whose builder tip was NIC (no surviving ref), this cycle the origin READY ref survives and names the tip directly (E5, E6, E8).

2. **The landed change is the wave251 study itself, one new file +183/-0.** Diff touches only `studies/git21-wave251-landing-1212.md`; no code, no rule text. Its content audits subject `t_261213013645f3ea8f` — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11).

3. **READY->LANDED is a measured 2147 s, and its split is the finding.** SEEN+READY 03:13:07Z (B) -> landed squash 03:42:18Z (M) is 1751 s of queue/land wait; squash -> hub flip 03:48:54Z (B) is 396 s. The builder's own post-commit leg (builder commit -> READY, 175 s) is one tenth of the READY->squash wait: the cycle time was spent queued after READY, not building (E4, E7).

4. **The READY sha in the payload still does not name the builder tip — the wave251 defect recurred.** The wave251 payload READY line (`:179`) names the branch `@ HEAD at this row's freeze`, and its freeze HEAD `fead2d08` (`:45`) does not contain the study file (measured fatal this run). The true tip `a7a26865` was recoverable only because the origin branch ref survived in this clone. Wave251 ranked "stop naming a freeze HEAD as the READY sha" 3rd and "add the READY sha to the allocation" 1st; neither happened this cycle (E5).

5. **The lander landed this row 2nd of the 22 allocated rows, in the same position in commit and hub order.** Commits: git26 03:41:50Z first, git21 03:42:18Z (+28 s, 2nd), git4 SL-PLAN 03:46:56Z last allocated — allocated span 306 s. Hub dones: git26 03:48:52Z first, git21 03:48:54Z (+2 s, 2nd), git4 03:50:09Z last — span 77 s, same sequence. Squash->hub lag decays across the pass (git26: 422 s; git21: 396 s; git4: 193 s) while order is preserved, so position, not lag, is the stable per-row descriptor in a sweep (E9).

6. **First-try is a bounded negative, and the interior legs stay NIC.** Exactly one builder commit (`fead2d08..a7a26865` = 1) and the brief chain names no FIX note, so no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds remain NIC in-clone: `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, the same mechanism recorded in wave251 (E2, E3, E8).

7. **Zero->refill filing leg is stable; detection leg varies.** LANDED 03:48:54Z -> probe OPEN=0 at +135 s and +308 s -> this fill22b row filed at +488 s (180 s after probe 2). Wave251 measured flip->probe1 83 s, probe2->filing 189 s, flip->filing 433 s (`studies/git21-wave251-landing-1212.md:99`): the probe->filing leg is nearly unchanged (180 s vs 189 s) while detection and total vary. Local `main` in this clone (`d55de4eb`, 03:29:21Z) predates the sweep entirely — any "ancestor of main" claim from a stale local ref would have been false this cycle; `origin/main` is the measured line (E6, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — READY must name the builder-tip sha, not "@ HEAD at freeze".** The defect recurred verbatim: the wave251 payload's READY line names freeze HEAD `fead2d08` (no file in it) while the true tip `a7a26865` existed 175 s before READY. Wave251 asked allocations to quote the READY sha; this allocation still quotes none. Fix at the source: the READY note (not the payload text written before the commit exists) carries the tip sha, and allocation lines quote it. One field; closes the only leg that needed an origin-ref rescue this cycle (E5, F4). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Keep the origin READY ref until the audit cycle finishes.** This cycle's tip equivalence was provable only because `refs/remotes/origin/burst/t_26121302362995f3c4` survived; the wave251 subject's ref did not, leaving its tip NIC. Deleting READY branch refs at landing destroys the audit trail for exactly one cycle (E5, E8). | 3 | 5 | 5 | 5 | 5 | **23** |
| 3 | **Price sweep position before comparing seats.** 22 allocated rows landed in one pass (commits span 306 s, flips 77 s, identical order; git21 2nd in both, lag decaying 422 s -> 193 s first->last). Report each row's offset within its landing pass alongside READY->LANDED, or sweep waves manufacture fake speed rankings from pass order (E9). | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Attack the READY->squash queue, not the flip.** Two cycles now split ~82/18 (READY->squash vs squash->hub) while READY->LANDED doubled (1045 s -> 2147 s) and the builder's own commit->READY leg was 175 s. The wait is post-READY queueing (lander pass cadence at 03:41:50Z-03:46:56Z), so measuring pass start/end times per sweep beats shaving builder verify time (E7, F3). | 4 | 5 | 4 | 4 | 5 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs.** This cycle: flip->probe1 135 s (was 83 s), probe2->filing 180 s (was 189 s), flip->filing 488 s (was 433 s). The filing leg is stable across cycles while detection varies — pooling hides which half moved (E10). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — READY names the builder-tip sha.** It is the one lesson the data shows recurring unchanged (wave251 asked, this cycle still missing), it costs one field in the READY note, and it removes the dependence on a surviving origin ref for tip equivalence. Lesson 2 (keep the ref) is the cheap belt-and-braces on the same leg and ties on points; lesson 1 wins the tie on **G**.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22b brief allocation: git21 subject `t_26121302362995f3c4` done 03:48:54Z (SEEN+READY 03:13:07Z) [fill22]; sweep dones 03:48:50Z-03:50:09Z; probes 03:51:09Z + 03:54:02Z OPEN=0; scoped landed >=1192 (cycle256) | 2026-12-13 | data (0d) | E4, E7, E9, E10 |
| S2 | Builder commit `a7a26865e1c4c7dbf93cccebb1802d1a66fb90f3` (`git show -s --format=fuller`, parent, diff, blob id this clone) | 2026-12-13 | tool/git (0d) | E5, E8, F1 |
| S3 | Landing squash `e0b56c20cd89cae43d257252a7d7413219653496` (author/committer stamps, parent `6d0fb38f`, diff, blob id, `merge-base --is-ancestor` vs HEAD and `origin/main` this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S4 | Origin READY ref `refs/remotes/origin/burst/t_26121302362995f3c4` -> `a7a26865` (`git for-each-ref`, `git branch -a --contains` this clone) | 2026-12-13 | tool/git (0d) | E5, E8, lesson 2 |
| S5 | Landed payload itself, `studies/git21-wave251-landing-1212.md` (freeze HEAD `:45`, CHECK freeze `:147`, READY line `:179`) | 2026-12-13 | tool (0d) | E5, E11, F2, F4 |
| S6 | Sweep neighbours in the same pass: parent `6d0fb38fde816e7f61bce8f8c80b05ff497e271f` (git26, first allocated commit 03:41:50Z), last allocated `c4dedcc02c0c04edb59cb86caf07a286a3a16fb8` (git4 SL-PLAN, 03:46:56Z) | 2026-12-13 | tool/git (0d) | E9 |
| S7 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S8 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `studies/git17-wave255-landing-1212.md` — latest wave method in this tree at HEAD `1d13db1c` (freeze-times split, provenance tiers) | 2026-12-13 | tool (0d) | Method template |
| S12 | `datetime` stdlib — leg decomposition, sweep-offset and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave256-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave256-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121302362995f3c4 --oneline` (2 lines: builder + squash); `git rev-parse a7a26865:studies/git21-wave251-landing-1212.md` == `git rev-parse e0b56c20:studies/git21-wave251-landing-1212.md` == `git rev-parse HEAD:studies/git21-wave251-landing-1212.md`; `git merge-base --is-ancestor e0b56c20 HEAD` and `--is-ancestor e0b56c20 origin/main` (exit 0); `git rev-parse fead2d08:studies/git21-wave251-landing-1212.md` -> fatal (path not in that commit); `git rev-list --count fead2d08..a7a26865` = 1

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T04:05:21Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave256-landing-1212.md
35
# >= 5 dated sources verified (count on checker-run file state, before this block)

$ python3 tools/study_freshness_check.py studies/git21-wave256-landing-1212.md
studies/git21-wave256-landing-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121302362995f3c4 --oneline
e0b56c2 SL-GOAL study git21-wave251-landing-1212 [fill22] (burst agent git21, row t_26121302362995f3c4)
a7a2686 t_26121302362995f3c4: SL-GOAL study git21-wave251-landing-1212 [fill22]
# exactly one builder commit + its squash -> no FIX round at row level (E8)

$ git rev-parse a7a26865:studies/git21-wave251-landing-1212.md ; git rev-parse e0b56c20:studies/git21-wave251-landing-1212.md ; git rev-parse HEAD:studies/git21-wave251-landing-1212.md
d03b7bdc6a6fb88c0ad8505747a5f2a8df828940
d03b7bdc6a6fb88c0ad8505747a5f2a8df828940
d03b7bdc6a6fb88c0ad8505747a5f2a8df828940
# PASS-EQUIV: builder blob == landed blob == HEAD blob (F1); merge-base --is-ancestor HEAD and origin/main both exit 0

$ git rev-parse fead2d08ae953c9eca7e45bdb747a15ed877e4b0:studies/git21-wave251-landing-1212.md
fatal: path 'studies/git21-wave251-landing-1212.md' exists on disk, but not in 'fead2d08ae953c9eca7e45bdb747a15ed877e4b0'
# exit 128: the payload READY sha is the freeze HEAD, not a commit containing the study (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 145.36s (0:02:25)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213035702cce378` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git21-wave256-landing-1212.md`). Subject landed squash `e0b56c20cd89cae43d257252a7d7413219653496` (git-measured, ancestor of HEAD and of `origin/main`, blob-equal to builder tip `a7a26865` and to HEAD). The pre-existing `opencode.json` modification (1 file by `git diff --stat`, present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave256-landing-1212.md (new — this file only)
