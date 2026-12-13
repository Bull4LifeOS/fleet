# git21 wave269 landing 1213: audited row t_26121306222836a406 done 06:58:36Z — fill19b replacement study for seat zeroed by the 07:13Z sweep wave

Study date: 2026-12-13

Slug: `git21-wave269-landing-1213` · Seat: git21 · Allocation row: `t_261213071742255f4f` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:42Z by row-id decode) · Subject row: `t_26121306222836a406` (SL-GOAL fill17, cycle266 replacement; filed 2026-12-13T06:22:28Z by row-id decode; its deliverable was `studies/git21-wave266b-landing-1212.md`; hub done 2026-12-13T06:58:36Z per this row's allocation) · Landed squash: `eb74e165ea022c6baa09be826c70ac198fed6498` (git-measured this run; ancestor of HEAD, of `origin/main` and of local `main`, all `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` at this freeze)

FILES: studies/git21-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave269-landing-1213.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. (The nineteen `*wave269*` siblings of the other cycle are different slugs; none is `git21-wave269-landing-1213`.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave266b-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave269-landing-1213.md` auditing seat git21's just-landed row `t_26121306222836a406` (done 06:58:36Z, zeroing the seat with eighteen others; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat predecessors `studies/git21-wave266b-landing-1212.md` (2026-12-13) and `studies/git21-wave262-landing-1212.md` (2026-12-13). What is new measured this cycle, against those predecessors' open legs: (1) this allocation quotes **no** interior leg and **no** READY sha for git21 — only `done 06:58:36Z` — so every leg except filed/READY/landed/hub is NIC by allocation, but the payload (the wave266b study) names its own READY sha `7b204c9` in its READY line, so READY is recoverable from the payload at tier M and the defect is re-measurable; (2) that named READY sha is a `Feed: 1 planned briefs filed` commit at 06:31:29Z that does not contain the study file and **predates the payload's own CHECK freeze (06:34:50Z)** — the defect is no longer just "named but not retained", it is "named at the wrong instant", so READY->LANDED is a bound, not a point value; (3) the row landed 3rd of 5 in a second fill17 sweep whose 5 squashes span 24 s of git time and whose hub flips span 11 s, with squash->hub 143–158 s per seat — the same ordered-recording-sweep shape as the wave262 17-squash sweep but 5x shorter.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (== `origin/main` == local `main` this freeze; committer 2026-12-13T08:48:07Z wall). Git: landed squash `eb74e16` (author == committer B4L Fleet, 2026-12-13T01:56:10-05:00 = 2026-12-13T06:56:10Z; parent `6b60bb6`, the git23 wave266b squash at 06:56:05Z; 1 file +189/-0; blob `b864082b0b76984eca384013b7720ce2235e9cd5` == HEAD == `main`; ancestor of HEAD and of both mains; `git log --all --grep=t_26121306222836a406` = exactly that 1 commit; no `refs/*burst*t_26121306222836a406*` ref in this clone). Named READY sha from the payload's READY line: `7b204c9` (commit time 2026-12-13T06:31:29Z; valid commit object, ancestor of the landed squash and of HEAD; `git ls-tree 7b204c9 studies/git21-wave266b-landing-1212.md` empty — the file is not in that commit; the sha predates the payload's own CHECK freeze 06:34:50Z). Brief relays (tier B): hub done 06:58:36Z; leader zero-open probes 07:14:20Z + 07:15:17Z + 07:16:27Z, OPEN=0 each; scoped landed >=1364 (cycle269); the other eighteen fill19b dones 06:58:31Z–07:13:36Z. No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE or SEEN seconds are quoted for this row in the allocation, so those legs are NIC (ordering only, except filed and READY-via-payload).

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob equality squash/HEAD/main, single-commit negative for FIX, origin-ref and READY-sha-object negatives, payload freeze-HEAD fatal); (3) decode both row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (4) price the sweep position (5 squashes, 24 s span, subject 3rd) and the READY-sha defect's chronology (predates CHECK freeze); (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED latency bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_26121306222836a406` — the SL-GOAL fill17 row whose deliverable was the wave266b landing study `studies/git21-wave266b-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:58:36Z, one of nineteen seats zeroed by the 07:13Z sweep wave (done_at 06:58:31Z–07:13:36Z; leader probes 07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `eb74e16`, ancestor of HEAD and of both mains, blob-equal to HEAD). READY->LANDED is **not a point value for this row**: the allocation quotes no READY at/by/sha, and the READY sha the payload names (`7b204c9`, 06:31:29Z) is a `Feed:` commit that does not contain the study file and predates the payload's own CHECK freeze (06:34:50Z), so it cannot be the real READY instant. Taken at face value the named sha gives READY->LANDED 1627 s (1481 s queue + 146 s squash->hub, 91/9); bounded honestly, real READY lies in [06:34:50, 06:56:10) and READY->LANDED in (146, 1426] s. First-try is a bounded negative at row level (one commit names the row id, no FIX in the brief chain) — but the stale READY sha means builder-tip equivalence is NIC for a fourth consecutive cycle on this seat. The row landed 3rd of 5 in a second fill17 sweep whose 5 squashes span 24 s of git time and whose hub flips span 11 s, squash->hub 143–158 s per seat — the ordered-recording-sweep shape again, at 5x shorter scale.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:22:28Z (D, row-id decode `t_26121306222836a406`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted for this row in the allocation (NIC); ordering only
- READY sha named in the landed payload (wave266b study, its READY line): branch `burst/t_26121306222836a406` @ `7b204c92b2fc3cfe3efba6d22895582a66932f81`, commit time 2026-12-13T06:31:29Z (M) — defective: a `Feed:` commit that does not contain the study file and predates the payload's own CHECK freeze 2026-12-13T06:34:50Z
- Payload's own CHECK freeze (from `studies/git21-wave266b-landing-1212.md` §CHECK output): 2026-12-13T06:34:50Z (M, wall) — lower bound for the real READY
- Landed squash commit `eb74e16`: 2026-12-13T06:56:10Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:58:36Z (B)
- Second fill17 sweep (5 squashes): first `04b6b1f` (git25) 06:55:53Z -> ... -> last `5335e88` (git30) 06:56:17Z; subject `eb74e16` (git21) 06:56:10Z is 3rd (+17 s from first)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T07:17:42Z (D, row-id decode `t_261213071742255f4f`)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (== `origin/main` == local `main` this freeze); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:22:28Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S6) |
| E4 | SEEN pytest line | no seconds quoted for this row | B/NIC | Ordering only | The SEEN line's text or instant; the neighbouring git25/git23/git27/git30 rows' SEEN instants (if any) belong to those rows, not this one |
| E5 | READY at/by/sha | payload names `7b204c9` (commit time 06:31:29Z, M) — valid commit, ancestor of landed squash and of HEAD, but `git ls-tree 7b204c9 studies/git21-wave266b-landing-1212.md` is empty (file absent) and the sha is 3 min 21 s before the payload's own CHECK freeze 06:34:50Z (M); no `refs/*burst*t_26121306222836a406*` ref survives in this clone | M + B | The named sha's commit time (06:31:29Z) and its ancestry; that the payload's author wrote it into the READY line | That 06:31:29Z is the real READY instant — it predates the checks, so it is a stale freeze HEAD, not a READY tip; builder-tip equivalence stays NIC (4th consecutive cycle on this seat) |
| E6 | Landed squash commit `eb74e16` | 2026-12-13T06:56:10Z; parent `6b60bb6` (git23 squash, 06:56:05Z); 1 file +189/-0; blob `b864082b` == HEAD == `main` | M | The content `main` carries; ancestor of HEAD and of both mains; `git log --all -- <path>` = squash only | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:58:36Z | B | Flip instant; commit->flip 146 s (derived M+B); READY->LANDED is (146, 1426] s under the honest bound (real READY in [06:34:50, 06:56:10)) and 1627 s if the named (defective) sha is taken at face value | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121306222836a406` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-level first-try: the stale READY sha (E5) means builder-tip equivalence is NIC, so a builder-side FIX round before the squash cannot be excluded here; and the defect has persisted 4 cycles |
| E9 | Sweep position (second fill17 sweep) | 5 squashes: git25 `04b6b1f` 06:55:53Z -> git23 `6b60bb6` 06:56:05Z -> git21 `eb74e16` 06:56:10Z (3rd, +17 s) -> git27 `a631b04` 06:56:15Z -> git30 `5335e88` 06:56:17Z; hub flips 06:58:31Z / 06:58:34Z / 06:58:36Z / 06:58:38Z / 06:58:42Z (same order, span 11 s); squash->hub per seat 158 / 149 / 146 / 143 / 145 s | M + B | One lander pass landed five rows: commits span 24 s, flips 11 s apart, subject 3rd; squash->hub 143–158 s is a recording sweep behind the commits, not five independent delays | Any per-row speed ranking — within-sweep offsets are pass order, not builder or lander speed |
| E10 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0; this row filed 07:17:42Z | B + D | Seat zeroed; probes at +944 s / +1001 s / +1071 s after the flip; refill filed +1146 s after the flip, +75 s after probe 3 | Leader intent or other seats' rows (out of scope) |
| E11 | Payload self-reference | The landed file is the wave266b study: it audits subject `t_261213052630304f92`, records its own CHECK freeze 2026-12-13T06:34:50Z and its READY line `READY: branch burst/t_26121306222836a406 @ 7b204c9` (this row's own READY sha), and is unchanged since landing (blob `b864082b` on squash, HEAD and `main`) | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing; the payload's own READY line is where this cycle's READY sha comes from, and that line is the defect's 4th occurrence | Whether the wave266b lessons were acted on (scored in lessons: lesson 1 still open — sha named, object still not retained, and now also named at the wrong instant) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> READY (named sha, defective) | 06:22:28Z -> 06:31:29Z | **541** |
| filed -> CHECK freeze (payload) | 06:22:28Z -> 06:34:50Z | **742** |
| READY (named sha) -> landed squash | 06:31:29Z -> 06:56:10Z | **1481** |
| READY (named sha) -> LANDED (face value) | 06:31:29Z -> 06:58:36Z | **1627** |
| CHECK freeze -> landed squash | 06:34:50Z -> 06:56:10Z | **1280** |
| landed squash -> hub LANDED | 06:56:10Z -> 06:58:36Z | **146** |
| filed -> landed squash | 06:22:28Z -> 06:56:10Z | **2022** |
| filed -> LANDED (total) | 06:22:28Z -> 06:58:36Z | **2168** |
| READY->LANDED (honest bound) | real READY in [06:34:50, 06:56:10) -> 06:58:36Z | **(146, 1426]** |
| sweep: first squash -> subject | 06:55:53Z -> 06:56:10Z | **17** |
| prev squash (git23) -> subject | 06:56:05Z -> 06:56:10Z | **5** |
| subject -> next squash (git27) | 06:56:10Z -> 06:56:15Z | **5** |
| first squash -> last squash | 06:55:53Z -> 06:56:17Z | **24** |
| LANDED -> probe 1 / probe 2 / probe 3 | 06:58:36Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **944 / 1001 / 1071** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:42Z | **75** |
| LANDED -> this row filed | 06:58:36Z -> 07:17:42Z | **1146** |

READY->squash is 1481 / 1627 = 91.0% of the named-sha READY->LANDED and squash->hub is 146 / 1627 = 9.0% — but that split is an artefact of the stale sha (06:31:29Z, before the checks). Under the honest bound (real READY in [06:34:50, 06:56:10)) the split is at most 1280 / 1426 = 89.8% and at least 0 / 146 — i.e. the queue leg dominates and the 91/9 figure is not evidence of anything. filed->READY (named sha) is 541 / 2168 = 24.9% of filed->LANDED; filed->CHECK freeze is 742 / 2168 = 34.2%.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob == `main` blob for `studies/git21-wave266b-landing-1212.md`** (`b864082b0b76984eca384013b7720ce2235e9cd5` all three sides) and `eb74e16` is an ancestor of HEAD, of `origin/main` and of local `main` (all `a987ceb` this freeze). No later commit touches that file (`git log --all -- <path>` = the squash only). The builder side stays NIC: no builder commit, no origin READY ref, and the payload-named READY sha `7b204c9` is a commit that does not contain the study file (E5, E6, E8).

2. **The landed change is the wave266b study itself, one new file +189/-0.** Diff touches only `studies/git21-wave266b-landing-1212.md`; no code, no rule text. Its content audits subject `t_261213052630304f92` — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11). The payload is unchanged since landing (blob-equal on all three sides).

3. **READY->LANDED is not a point value for this row, and the named sha makes it worse, not better.** The allocation (fill19b) quotes no READY at/by/sha for git21, so by allocation alone READY->LANDED is NIC. The payload's READY line names `7b204c9` (06:31:29Z), which is recoverable at tier M — but that sha is a `Feed:` commit that (a) does not contain the study file and (b) is 3 min 21 s before the payload's own CHECK freeze (06:34:50Z), so it cannot be the instant the checks passed. Taken at face value it gives 1627 s (1481 + 146, 91/9); bounded honestly, real READY lies in [06:34:50, 06:56:10) and READY->LANDED in (146, 1426] s. Naming the sha without (i) capturing it after checks and (ii) retaining the object buys no measurement (E5, E7, F3).

4. **The READY-sha defect is now in its fourth form on this seat.** wave251/wave256/wave259: sha named, object absent, no origin ref. wave262/wave266b: sha named in the allocation, object absent, payload READY line names the freeze HEAD (`068963b1`/`7b204c9`-class) which does not contain the file. This cycle: the allocation quotes **no** sha at all, yet the payload's own READY line names `7b204c9` — and that sha is stale relative to the checks, not just absent. The defect has mutated from "named but not retained" to "named at the wrong instant"; retaining alone would not have fixed this cycle (E5, E8, F1).

5. **The lander landed this row in a short ordered sweep, 3rd of 5.** Squashes `04b6b1f` (git25) 06:55:53Z -> `6b60bb6` (git23) 06:56:05Z -> `eb74e16` (git21, subject) 06:56:10Z -> `a631b04` (git27) 06:56:15Z -> `5335e88` (git30) 06:56:17Z span 24 s; hub flips 06:58:31Z / 06:58:34Z / 06:58:36Z / 06:58:38Z / 06:58:42Z span 11 s in the same order; squash->hub 158 / 149 / 146 / 143 / 145 s. Same ordered-recording-sweep shape as the wave262 17-squash sweep (203–252 s) but 5x shorter; within-sweep offsets are pass order, not speed (E9).

6. **First-try is the same weaker bounded negative; the stale sha weakens it further.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). But with no builder commit in clone and a READY sha that predates the checks, a builder-side FIX round before the squash cannot be excluded here, and the "first-try" claim rests on the same evidence hole that has now gone NIC four cycles on this seat (E5, E8).

7. **Zero->refill is fast and measurable.** LANDED 06:58:36Z -> probe OPEN=0 at +944 s / +1001 s / +1071 s -> this fill19b row filed at +1146 s (+75 s after probe 3). The probe->filing leg is the queue metric, independent of how long the subject row lived (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — capture the READY sha only after the checks pass, and retain the object until the audit.** This cycle the allocation quotes no READY sha, yet the payload names `7b204c9` (06:31:29Z) — and that sha is a `Feed:` commit that does not contain the study file and is 3 min 21 s before the payload's own CHECK freeze (06:34:50Z), so retaining it would not have made READY->LANDED measurable; the sha must be captured at the right instant too. Naming + retaining + correct timing closes the only leg that has now gone NIC four cycles on this seat (E5, E7, F1, F3). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Report READY->LANDED as a bound when the READY sha is stale, never as a point value.** The named sha gives 1627 s (91/9) but the honest bound is (146, 1426] s, and the two disagree by 201 s at the lower end — exactly the sha-vs-checks gap. A point value quoted from a stale sha is a false measurement; the bound plus the defect note is the honest form (E5, E7, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Price sweep position before comparing seats.** Five rows landed in one pass (commits 24 s apart, flips 11 s apart; squash->hub 143–158 s). Report each row's offset within its landing pass alongside READY->LANDED, or sweep waves will manufacture fake speed rankings from pass order (E9, F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Quote every interior leg in every allocation, not only on one seat.** This cycle git21's allocation names no BURST404, mirror, pulse or SEEN second and no READY sha — yet the payload named one, so filed->READY (541 s named-sha / 742 s check-freeze) is computable from the payload. One parenthetical per row closes two legs at zero build cost; the pulse leg needs the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, F6). | 3 | 4 | 5 | 5 | 2 | **19** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** This cycle: flip->probe1 944 s, probe1->probe2 57 s, probe2->probe3 70 s, probe3->filing 75 s, flip->filing 1146 s. The filing leg is consistently tight (~1-2 min) while detection swings 10x — pooling hides which half moved (E10, F7). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — capture the READY sha only after the checks pass, and retain the object.** It leads on G/M/D/C and is the one leg that has now gone NIC for a fourth consecutive cycle on this seat, and this cycle shows that retaining alone is insufficient: the sha must be captured at the right instant too. Lesson 2 (bound, not point value) is the honest reporting form that follows from it; lesson 3 retires the pass-position confound.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git21 subject `t_26121306222836a406` done 06:58:36Z (landing study fill17); probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0; scoped landed >=1364 (cycle269) | 2026-12-13 | data (0d) | E7, E10 |
| S2 | Landing squash `eb74e165ea022c6baa09be826c70ac198fed6498` (author/committer stamps, parent `6b60bb6`, diff, blob id, `merge-base --is-ancestor` vs HEAD and both mains, single-commit grep, origin-ref negative, this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave266b-landing-1212.md` (READY line naming `7b204c9`, CHECK freeze 06:34:50Z, blob `b864082b`, freeze HEAD note at :46) | 2026-12-13 | tool (0d) | E5, E7, E11, F2, F3 |
| S4 | Second fill17 sweep neighbours: `04b6b1f` (git25, 06:55:53Z), parent `6b60bb6` (git23, 06:56:05Z), `a631b04` (git27, 06:56:15Z), `5335e88` (git30, 06:56:17Z); hub flips 06:58:31Z / 06:58:34Z / 06:58:36Z / 06:58:38Z / 06:58:42Z (brief allocation dones for git25/git23/git21/git27/git30) | 2026-12-13 | tool/git + data (0d) | E9, F4, F5 |
| S5 | Named READY sha `7b204c92b2fc3cfe3efba6d22895582a66932f81` (commit time 06:31:29Z; `git cat-file -t`, `git ls-tree` empty, `merge-base --is-ancestor` vs landed squash and HEAD, this clone) | 2026-12-13 | tool/git (0d) | E5, F1, F3 |
| S6 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 4 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `studies/git21-wave266b-landing-1212.md` — same-seat predecessor method template (tier discipline, blob-equality proof, ranked lessons, ready-sha defect record) | 2026-12-13 | tool (0d) | Method template, F2 |
| S10 | `studies/git21-wave262-landing-1212.md` — same-seat predecessor (freeze discipline, probe series, split history) | 2026-12-13 | tool (0d) | Method template, F3, F7 |
| S11 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave269-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121306222836a406 --oneline` (1 line: the squash); `git rev-parse eb74e165ea022c6baa09be826c70ac198fed6498:studies/git21-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git21-wave266b-landing-1212.md` == `git rev-parse main:studies/git21-wave266b-landing-1212.md` (`b864082b...` all three); `git merge-base --is-ancestor eb74e165ea022c6baa09be826c70ac198fed6498 HEAD`, `... origin/main` and `... main` (exit 0); `git cat-file -t 7b204c92b2fc3cfe3efba6d22895582a66932f81` -> valid (commit) but `git ls-tree 7b204c92b2fc3cfe3efba6d22895582a66932f81 studies/git21-wave266b-landing-1212.md` empty (READY sha does not contain the study file, E5); `git log --all --oneline -- studies/git21-wave266b-landing-1212.md` = 1 commit (the squash)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:48:07Z for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave269-landing-1213.md
33
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git21-wave269-landing-1213.md
studies/git21-wave269-landing-1213.md: dated=18 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121306222836a406 --oneline
eb74e16 SL-GOAL study git21-wave266b-landing-1212 [fill17] (burst agent git21, row t_26121306222836a406)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse eb74e165ea022c6baa09be826c70ac198fed6498:studies/git21-wave266b-landing-1212.md ; git rev-parse HEAD:studies/git21-wave266b-landing-1212.md ; git rev-parse main:studies/git21-wave266b-landing-1212.md
b864082b0b76984eca384013b7720ce2235e9cd5
b864082b0b76984eca384013b7720ce2235e9cd5
b864082b0b76984eca384013b7720ce2235e9cd5
# PASS-EQUIV: landed blob == HEAD blob == main blob (F1); merge-base --is-ancestor HEAD and main both exit 0

$ git ls-tree 7b204c92b2fc3cfe3efba6d22895582a66932f81 studies/git21-wave266b-landing-1212.md
# (empty) -> READY sha does not contain the study file (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 90.86s (0:01:30)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213071742255f4f` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (this worktree's freeze HEAD, == `origin/main` == local `main` at measurement; this file's own commit sha cannot appear inside itself and is reported in the row's RESULT line). Subject landed squash `eb74e165ea022c6baa09be826c70ac198fed6498` (git-measured, ancestor of HEAD and of both mains, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave269-landing-1213.md (new — this file only)
