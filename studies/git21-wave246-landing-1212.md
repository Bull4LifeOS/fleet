# git21 wave246 landing 1212: audited row t_26121222455832e947 done 01:27:32Z — fill3g replacement study for seat zeroed by the 01:27Z sweep landing (SL-E C6)

Study date: 2026-12-13

Slug: `git21-wave246-landing-1212` · Seat: git21 · Allocation row: `t_261213013645f3ea8f` (SL-GOAL fill3g, cycle246 replacement; filed 2026-12-13T01:36:45Z by row-id decode) · Subject row: `t_26121222455832e947` (SL-E C6: reword the finish-line rule into one command; filed 2026-12-12T22:45:58Z by row-id decode; hub done 2026-12-13T01:27:32Z per this row's brief allocation) · Landed sha: `d70e0c0498a683c8489a12fad7666fec810a76bb` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git21-wave246-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave246-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave246-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The wave240 studies landed in the same 01:25Z sweep — `studies/git1-wave240-landing-1212.md`, `studies/git4-wave240-landing-1212.md` — are separate slugs; no `*wave246*` file exists in this worktree.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git44-wave244-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave246-landing-1212.md` auditing seat git21's just-landed row `t_26121222455832e947` (done 01:27:32Z, zeroing the seat; leader probes 01:31:58Z + 01:34:26Z OPEN=0): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat `studies/git21-wave212-landing-1212.md` (2026-12-12) and the latest cut `studies/git44-wave244-landing-1212.md` (2026-12-13 in this tree). The gaps only this file fills: (1) the fill3g allocation quotes **no** SEEN/READY seconds or READY sha for the git21 row (unlike the git1 allocation beside it, 01:22:53Z sha `37e6340d9a5d`), so READY->LANDED is a labelled bound here, not a measurement — borrowing git1's READY would invent a number; (2) this subject landed as the **third commit of the same lander pass** as git1 + git4 (6 s span), a batching leg the same-seat wave212 cut did not price; (3) the subject is not a study but the Nth SL-E C6 reword of one rule line, so row-level first-try and lesson-level recurrence must be priced separately.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `325df5331888150e7be391e2b932b7100c932c67` (committer 2026-12-13T02:01:05Z). Git: landing squash `d70e0c0498a683c8489a12fad7666fec810a76bb` (author == committer == landing bot, 2026-12-13T01:25:22Z; parent `cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14`; 1 file `skills/superleader/references/verification-landing.md` +1/-1; blob `bf7c15c6eca40ecfb5c61f6b895eabde361b5a11` equals HEAD's and `main`'s blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id; `git branch -a | grep 22455832` empty — no surviving READY branch ref in this clone). Brief relays (tier B): hub done 01:27:32Z; leader zero-open probes 01:31:58Z + 01:34:26Z, OPEN=0 each; scoped landed >=1053 (cycle246). No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN or READY seconds/sha are quoted for this row in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, parent chain, diff, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (4) price the sweep position (git1/git4/git21 in one pass) and the C6 recurrence on the same file; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED latency bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_26121222455832e947` — the SL-E C6 row that reworded rule 14 of `skills/superleader/references/verification-landing.md` — was flipped done on the hub at 2026-12-13T01:27:32Z, zeroing the seat (leader probes 01:31:58Z and 01:34:26Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on `main` (commit `d70e0c0498a683c8489a12fad7666fec810a76bb`, ancestor of HEAD and of `main`, blob-equal to both). READY->LANDED is **not directly measurable for this row**: the allocation quotes no READY at/by/sha for git21, so it is bounded to [130, 9694] s (assumption-labelled, E5/E7) with the git-anchored commit->hub leg at 130 s. First-try is a bounded negative for FIX at row level (one commit names the row, no FIX in the brief chain) — but at lesson level this is at least the fourth C6 landing on the same file in two days, and the two must not be pooled. The row landed third in a single lander pass: three commits in 6 s (git1 01:25:16Z, git4 01:25:20Z, git21 01:25:22Z), hub flips 2 s apart.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T22:45:58Z (D, row-id decode `t_26121222455832e947`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line -> READY at/by/sha: no seconds or sha quoted for this row in the allocation (B ordering only, NIC seconds)
- Landed squash commit `d70e0c0`: 2026-12-13T01:25:22Z (M)
- Subject hub LANDED note / `done_at`: 2026-12-13T01:27:32Z (B)
- Leader zero-open probes: 2026-12-13T01:31:58Z and 2026-12-13T01:34:26Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T01:36:45Z (D, row-id decode `t_261213013645f3ea8f`)
- This worktree HEAD: `325df5331888150e7be391e2b932b7100c932c67` (committer 2026-12-13T02:01:05Z); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T22:45:58Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | no seconds quoted for this row | B/NIC | Ordering only | The SEEN line's text or instant (git1's SEEN+READY 01:22:53Z beside it belongs to git1's row, not this one) |
| E5 | READY at/by/sha | no at/by/sha quoted for this row; no `burst/t_26121222455832e947` ref survives in `--all` | B/NIC | READY->LANDED latency cannot be quoted as a measurement for this row; labelled bound only (E7) | READY instant, author, or sha; blob equivalence of any READY sha |
| E6 | Landed squash commit `d70e0c04` | 2026-12-13T01:25:22Z; parent `cfb1f5a9`; 1 file +1/-1; blob `bf7c15c6` == HEAD == `main` | M | The content `main` carries; ancestor of HEAD and of `main` | The hub READY note's text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T01:27:32Z | B | Flip instant; commit->flip 130 s (derived M+B); READY->LANDED in [130, 9694] s under the ordering assumption READY <= squash commit (land gate decides on the newest READY, `superleader/land_gate.py:134-137`) | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121222455832e947` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY at row level | Lesson-level novelty — see E11 recurrence |
| E9 | Sweep neighbours in the same pass | git1 `f9caf16d` 01:25:16Z, git4 `cfb1f5a9` 01:25:20Z (this row's parent), git21 `d70e0c04` 01:25:22Z; hub dones 01:27:28Z / 01:27:30Z / 01:27:32Z | M + B | One lander pass landed three rows: commits span 6 s, hub flips 2 s apart, this row last (+6 s vs first commit, +4 s vs first flip) | Any of the three rows' individual READY->LANDED latencies (only git1's READY is quoted, in its own allocation) |
| E10 | Zero-open probes + refill | probes 01:31:58Z + 01:34:26Z OPEN=0; this row filed 01:36:45Z | B + D | Seat zeroed; probes at +266 s / +414 s after the flip; refill filed +553 s after the flip, 139 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E11 | C6 recurrence on the same file | prior landings on `verification-landing.md`: `b517aa86` 2026-12-12T18:40:13Z (git2), `eb4a6fcf` 2026-12-12T14:25:42Z (git11), `ed41d45f` 2026-12-12T11:55:24Z (git3), and a run back to 2026-12-10 | M | This row is ≥ the 4th C6 commit on this file in 2 days; gaps 15271 s then 24309 s to this commit | Why the rule was re-rowed (no FAIL/FIX note for the prior wordings is in this clone) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed commit | 22:45:58Z (2026-12-12) -> 01:25:22Z (2026-12-13) | **9564** |
| landed commit -> hub LANDED | 01:25:22Z -> 01:27:32Z | **130** |
| filed -> LANDED (total) | 22:45:58Z -> 01:27:32Z | **9694** |
| READY->LANDED (bounded, E5/E7) | READY in [filed, commit] -> hub LANDED | **[130, 9694]** |
| prev C6 `eb4a6fcf` -> `b517aa86` | 14:25:42Z -> 18:40:13Z (2026-12-12) | **15271** |
| prev C6 `b517aa86` -> this commit | 18:40:13Z (2026-12-12) -> 01:25:22Z (2026-12-13) | **24309** |
| sweep: git1 commit -> this commit | 01:25:16Z -> 01:25:22Z | **6** |
| sweep: git1 hub done -> this hub done | 01:27:28Z -> 01:27:32Z | **4** |
| LANDED -> probe 1 / probe 2 | 01:27:32Z -> 01:31:58Z / 01:34:26Z | **266 / 414** |
| probe 2 -> this row filed | 01:34:26Z -> 01:36:45Z | **139** |
| LANDED -> this row filed | 01:27:32Z -> 01:36:45Z | **553** |

commit->hub is 130 / 9694 = 1.3% of filed->LANDED. The other 98.7% is row life (claim, build, READY, queue-for-pass) whose interior seconds are NIC for this row (E2–E5) — the honest statement is the bound, not a split invented from the neighbours.

## Findings

1. **PASS-EQUIV holds for the landed squash: `d70e0c04` blob == HEAD blob == `main` blob for `skills/superleader/references/verification-landing.md`** (`bf7c15c6eca40ecfb5c61f6b895eabde361b5a11` all three sides) and `d70e0c04` is an ancestor of HEAD. No later commit in `--all` touches that file, so what main carries is what this row landed (E6).

2. **The landed change is a one-line reword of exam-case C6, semantics unchanged.** Diff: "When a plan lists finish lines" -> "When a plan lists completion conditions" and "end the line at" -> "end the finish line at"; the endpoint (named checks passing + measured gain on unseen weeks, never a release/install/users) and its Why are untouched. Current text at `skills/superleader/references/verification-landing.md:77-79` (E6).

3. **READY->LANDED latency is NIC for this row — the bound is the finding.** The allocation quotes SEEN+READY at/by/sha for the neighbouring git1 row (01:22:53Z, `37e6340d9a5d`) but nothing for git21, and no READY branch ref survives in this clone. Quoting 130 s (commit->hub) as READY->LANDED, or borrowing git1's READY instant (which would give 279 s to this row's flip), would both be invented numbers. Labelled honestly: READY->LANDED in [130, 9694] s, point value NIC (E5, E7).

4. **The lander landed this row in a batch pass, last of three.** Commits `f9caf16d` (git1) -> `cfb1f5a9` (git4) -> `d70e0c04` (git21) span 6 s with `cfb1f5a9` as this row's direct parent; hub flips follow 2 s apart (01:27:28Z / 01:27:30Z / 01:27:32Z). In a sweep, per-row READY->LANDED differences of a few seconds measure pass position, not builder or lander speed (E9).

5. **First-try is a bounded negative at row level, recurrence at lesson level.** Exactly one commit in `--all` names `t_26121222455832e947` and the brief chain names no FIX note, so no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). But the same file landed C6 wordings at 2026-12-12T18:40:13Z, 14:25:42Z and 11:55:24Z before this one — "first-try" for the row must not be pooled into "the C6 rule landed first-try" (E8, E11).

6. **Zero->refill is fast and measurable.** LANDED 01:27:32Z -> probe OPEN=0 at +266 s and +414 s -> this fill3g row filed at +553 s (139 s after probe 2). The probe->filing leg is the queue metric, independent of how long the subject row lived (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote READY->LANDED only from that row's own READY at/by/sha; otherwise report the git-anchored leg + labelled bound.** This cycle the git21 allocation quoted no READY, so the honest form is commit->hub 130 s (M+B) and READY->LANDED in [130, 9694] s (B, assumption-labelled). Borrowing the neighbour's READY (git1 01:22:53Z) would fabricate 279 s; quoting 130 s as READY->LANDED understates it by construction. Allocation lines should carry at/by/sha for every seat they name (F3). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Price sweep position before comparing seats.** Three rows landed in one pass (commits 6 s apart, flips 2 s apart; parent chain git1->git4->git21). Report each row's offset within its landing pass alongside READY->LANDED, or sweep waves will manufacture fake speed rankings from pass order (F4). | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Separate row-first-try from lesson recurrence.** Count same-case landings on the same file before calling a rule "landed": C6 landed ≥4 times in 2 days on `verification-landing.md` (gaps 15271 s, 24309 s). A re-rowed rule's DONE-WHEN should name the check the prior wording failed, or the row is reword churn priced as progress (F2, F5). | 4 | 5 | 5 | 4 | 5 | **23** |
| 4 | **Carry `at` through the note export when sub-minute latency matters.** `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, which is exactly why hub-note seconds for this row are NIC in the clone. One field kept would make READY->LANDED measurable in-clone for every future wave (F3). | 3 | 5 | 5 | 4 | 4 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +266 s/+414 s and refill filed 139 s after probe 2 measure seat-recovery speed independently of lander pass speed; a growing probe->filing leg is a queue alarm even when landings look instant (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — quote READY->LANDED only from that row's own READY at/by/sha, else the anchored leg plus labelled bound.** It costs nothing (the allocation either quotes the READY or it doesn't), it is decidable today from E5/E7, and it kills the one invented number this cycle was set up to produce.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill3g brief allocation: git21 subject `t_26121222455832e947` done 01:27:32Z (SL-E C6 row); probes 01:31:58Z + 01:34:26Z OPEN=0; scoped landed >=1053 (cycle246); git1 neighbour SEEN+READY 01:22:53Z sha `37e6340d9a5d` quoted for git1 only | 2026-12-13 | data (0d) | E5, E7, E10 |
| S2 | Landing squash `d70e0c0498a683c8489a12fad7666fec810a76bb` (`git show -s --format=fuller`, diff, blob id, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1, F2 |
| S3 | Sweep neighbours `f9caf16d1dfd34a3ae254c71d18e3e70e54f2993` (git1-wave240) and parent `cfb1f5a9ea0308d26af878ab3c42b7bdb3c4cb14` (git4-wave240), same lander pass | 2026-12-13 | tool/git (0d) | E9, F4 |
| S4 | Prior C6 landings on the same file: `b517aa86` (git2), `eb4a6fcf` (git11), `ed41d45f` (git3), `git log --all -- <path>` this run | 2026-12-12 | tool/git (1d) | E11, F5 |
| S5 | Current rule text, `skills/superleader/references/verification-landing.md:77-79` (exam-case C6, rule 14) | 2026-12-13 | tool (0d) | F2 |
| S6 | `superleader/land_gate.py:134-137,150` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 4 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `studies/git44-wave244-landing-1212.md` — latest wave method in this tree (tier discipline, blob-equality proof, ranked lessons) | 2026-12-13 | tool (0d) | Method template |
| S10 | `studies/git21-wave212-landing-1212.md` — same-seat method template (last commit 2026-12-12) | 2026-12-12 | tool (1d) | Same-seat template |
| S11 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave246-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave246-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave246-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121222455832e947 --oneline` (1 line); `git rev-parse d70e0c04:skills/superleader/references/verification-landing.md` == `git rev-parse HEAD:skills/superleader/references/verification-landing.md` == `git rev-parse main:skills/superleader/references/verification-landing.md`; `git merge-base --is-ancestor d70e0c04 HEAD` and `--is-ancestor d70e0c04 main` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:06:59Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave246-landing-1212.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git21-wave246-landing-1212.md
studies/git21-wave246-landing-1212.md: dated=26 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121222455832e947 --oneline
d70e0c0 SL-E SL-E C6: reword the finish-line rule into one command (burst agent git21, row t_26121222455832e947)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse d70e0c04:skills/superleader/references/verification-landing.md ; git rev-parse HEAD:skills/superleader/references/verification-landing.md ; git rev-parse main:skills/superleader/references/verification-landing.md
bf7c15c6eca40ecfb5c61f6b895eabde361b5a11
bf7c15c6eca40ecfb5c61f6b895eabde361b5a11
bf7c15c6eca40ecfb5c61f6b895eabde361b5a11
# PASS-EQUIV: landed blob == HEAD blob == main blob (F1); merge-base --is-ancestor HEAD and main both exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 141.60s (0:02:21)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213013645f3ea8f` @ `325df5331888150e7be391e2b932b7100c932c67` (HEAD at this row's freeze; this worktree's only staged file is `studies/git21-wave246-landing-1212.md`). Subject landed sha `d70e0c0498a683c8489a12fad7666fec810a76bb` (git-measured, ancestor of HEAD and of `main`, blob-equal). The pre-existing `opencode.json` modification (1 file, 2 lines by `git diff --stat`, present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave246-landing-1212.md (new — this file only)
