# git2 wave279b landing 1213: audited row t_26121308431846e6c6 done 09:16:09Z — fill19d replacement study for seat zeroed by the 09:14-09:16Z landing wave

Study date: 2026-12-13

Slug: `git2-wave279b-landing-1213` · Seat: git2 · Allocation row: `t_261213091908a18411` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:08Z by row-id decode) · Subject row: `t_26121308431846e6c6` (SL-GOAL rebrief git2-cycle277-landing [rebrief2], cycle277 reset-2; filed 2026-12-13T08:43:18Z by row-id decode; its deliverable was `studies/git2-rebrief-cycle277.md`; hub done 2026-12-13T09:16:09Z per this row's allocation) · Landed squash: `93f1a63fe5d4f3052fa6edac6377b3d34b639573` (git-measured this run; ancestor of HEAD and of `origin/main`; 1 file +386; blob `50d21263d9bbef7c916503ad87d08965fab7d479` == HEAD == `origin/main` at this freeze)

FILES: studies/git2-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git2-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git2-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. (The other seats' `*wave279*` siblings are different slugs; none is `git2-wave279b-landing-1213.md`, and `git log --all -- <path>` -> 0 lines at this write.) The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status --porcelain` -> ` M opencode.json`); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (the only file in `tools/` is `study_freshness_check.py`), the same absence recorded in-tree at `studies/git21-wave279b-landing-1213.md:17`, `studies/git2-rebrief-cycle277.md:20` and `studies/git2-wave269-landing-1213.md:14`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git2-wave279b-landing-1213.md` auditing seat git2's just-landed row `t_26121308431846e6c6` (the [rebrief2] row, done 09:16:09Z, one of twenty-four seats zeroed by the 09:14-09:16Z landing wave; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open total 26-27): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof, bracket-not-point reporting and scored ranked lessons come from the same-seat predecessors `studies/git2-wave269-landing-1213.md` (2026-12-13) and `studies/git2-rebrief-cycle277.md` (2026-12-13, the audited payload itself) and the same-wave sibling `studies/git21-wave279b-landing-1213.md` (2026-12-13). New measured this cycle against those precedents' open legs: (1) the subject row's READY side has moved from "no sha relayed" (wave269, cycle274) to "a sha is named and it is impossible": the payload's own READY line names `097b4e7` (commit time 2026-12-13T07:26:05Z), which resolves in this clone but does not carry the payload path (`git ls-tree` empty), names a different row in its subject (`t_261213071653cd48fc`, an SL-F C13 row), and predates the subject row's own filing (08:43:18Z) by 4633 s (77.2 min) — so no arithmetic makes it this row's READY tip; (2) the named sha is the worktree freeze HEAD, and origin/main's true tip at the same instant was `a987ceb` (08:11:14Z, the git1 rebrief1 squash), so the worktree ran 47.8 min behind the remote tip — measured, not felt; (3) the sweep that zeroed the seat landed 25 squashes in 86 s with hub-flip order identical to commit order and squash->hub 225-239 s across all 24 relayed flips — the ordered-recording-sweep shape at 25-row scale; (4) the subject row is a rebrief whose stalled target landed 31 s before it in the same pass — the seat's second double-landing.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (ancestor of `origin/main` `815c9aed1fe2e1d7b6a4684b5f010a133c84915a`, 26 commits ahead of HEAD this freeze; wall freeze `date -u` see §CHECK output). Git (tier M): landed squash `93f1a63` (author == committer B4L Fleet, 2026-12-13T04:12:24-05:00 = 2026-12-13T09:12:24Z; parent `8777239`, the git38 fill15b squash at 09:12:21Z; 1 file +386; blob `50d21263`; ancestor of HEAD and of `origin/main`; `git log --all -- <path>` = the squash only; `git log --all --grep=t_26121308431846e6c6` = exactly that 1 commit; no `refs/*t_26121308431846e6c6*` ref in this clone). Named READY sha from the payload's READY line: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (commit time 2026-12-13T07:26:05Z; valid commit object, ancestor of squash and HEAD; `git ls-tree 097b4e7 studies/git2-rebrief-cycle277.md` empty — the file is not in it; its subject is a different row, `t_261213071653cd48fc`; it predates the subject row's filing by 4633 s). Real remote tip at the payload's freeze: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (commit time 08:11:14Z, the git1 rebrief1 squash; `097b4e7` is its ancestor). Brief relays (tier B): hub done 09:16:09Z; leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open total 26-27; scoped open rows restored to >=50 intent; 10 BURST 404 remain (claimed) at brief time; the other twenty-three fill19d hub dones 09:14:46Z-09:16:12Z. No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE or SEEN second is quoted for this row in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent, diff, blob equality squash/HEAD/origin, single-commit negative for FIX, origin-ref negative, payload freeze vs HEAD); (3) decode both row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (4) run the wave249 three-part machine check plus a chronology test on the named READY sha; (5) price the sweep position (25 squashes, 86 s span, flip-order equality, 225-239 s squash->hub, subject 24th) and the superseded row's negative-landing reversal; (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket split into its two legs; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git2's subject row `t_26121308431846e6c6` — the [rebrief2] row that replaced the stalled fill1b row `t_261213080433f960fc` — was flipped done on the hub at 2026-12-13T09:16:09Z, one of twenty-four seats zeroed by the 09:14-09:16Z landing wave (hub dones 09:14:46Z-09:16:12Z; leader probes 09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `93f1a63`, ancestor of HEAD and of `origin/main`, blob-equal to HEAD). READY->LANDED is **a bracket, not a point**: the allocation quotes no READY second and the only sha the payload names (`097b4e7`, commit time 07:26:05Z) predates the row's own filing by 4633 s (77.2 min), so it cannot be the READY instant; the honest lower bound on READY is the payload's own checks-passed freeze (08:59:01Z) and the upper bound is the squash (09:12:24Z), giving READY->LANDED **(225, 1028] s** — where the face-value read of the named sha (its 07:26:05Z commit time to the 09:16:09Z flip) would have fabricated 6604 s. First-try is a bounded positive at row level (exactly one commit names the row, no FIX in the chain) but the seat's READY-side hygiene is unmeasured in every audited wave — and this cycle the gap changed form: the named sha exists and is impossible. The lander landed 25 squashes in one 86-second pass (09:11:00Z-09:12:26Z) with hub-flip order identical to commit order and squash->hub 225-239 s across all 24 relayed flips; the subject landed 24th of 25, and the stalled row it replaced landed 31 s before it in the same pass.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T08:43:18Z (D, row-id decode `t_26121308431846e6c6`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted for this row in the allocation (NIC); ordering only
- READY sha named in the landed payload (its READY line): branch `burst/t_26121308431846e6c6` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b`, commit time 2026-12-13T07:26:05Z (M) — defective: a commit that does not contain the study file, whose subject names a different row (`t_261213071653cd48fc`), and which predates the row's own filing by 4633 s
- Real remote tip at the payload's freeze: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, commit time 2026-12-13T08:11:14Z (M; the git1 rebrief1 squash; `097b4e7` is its ancestor) — the worktree HEAD quoted in the READY line was 47.8 min behind this
- Payload's own CHECK freeze (from `studies/git2-rebrief-cycle277.md` §CHECK output): 2026-12-13T08:59:01Z (M, wall; the suite ran after this, by checker sub-agent) — lower bound for the real READY
- Landed squash commit `93f1a63`: 2026-12-13T09:12:24Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:16:09Z (B)
- Fill19d landing sweep (25 squashes): first `ddd8759` (git30) 09:11:00Z -> ... -> `8777239` (git38) 09:12:21Z -> `93f1a63` (subject, 24th) 09:12:24Z -> ... -> last `3ab064f` (git33) 09:12:26Z; hub flips 09:14:46Z-09:16:12Z in identical order, span 86 s; squash->hub 225-239 s per seat across the 24 relayed flips
- Superseded (stalled) row's squash `be12e18`: 2026-12-13T09:11:53Z (M; 31 s before the subject's squash); its builder tip `68edc05` (08:54:30Z, quoted by the payload) is absent from this clone (`git cat-file -t` -> fatal)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T09:19:08Z (D, row-id decode `t_261213091908a18411`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (ancestor of `origin/main` `815c9aed1fe2e1d7b6a4684b5f010a133c84915a`, 26 commits ahead this freeze); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T08:43:18Z | D | The row existed by this instant — and, against E5, that any sha committing before it cannot be its READY | When git2 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason |
| E4 | SEEN pytest line | no seconds quoted for this row | B/NIC | Ordering only; the code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green | The SEEN line's text or instant |
| E5 | READY at/by/sha | payload names `097b4e7` (commit time 07:26:05Z, M) — resolves (valid commit, ancestor of squash and HEAD), but `git ls-tree 097b4e7 studies/git2-rebrief-cycle277.md` is empty (file absent), its subject is a different row `t_261213071653cd48fc` (an SL-F C13 row), and it is 4633 s before the row's own filing 08:43:18Z; the real remote tip at the payload's freeze was `a987ceb` (08:11:14Z, M), i.e. the named sha was 47.8 min behind it; no `refs/*t_26121308431846e6c6*` ref survives in this clone | M + B | The named sha's commit time and ancestry; that the payload's author wrote it into the READY line; that the named object is the worktree freeze HEAD, not a builder tip | That 07:26:05Z (or any instant) is this row's READY — the named object fails the wave249 three-part machine check 1 of 3 (resolves only; tree NO; subject NO) and fails chronology outright, so builder-tip equivalence stays NIC and the hub READY second is unrelayed |
| E6 | Landed squash commit `93f1a63` | 2026-12-13T09:12:24Z; parent `8777239` (git38 squash, 09:12:21Z); 1 file +386; blob `50d21263` == HEAD == `origin/main`; ancestor of HEAD and of `origin/main`; `git log --all -- <path>` = the squash only | M | The content `origin/main` carries for `studies/git2-rebrief-cycle277.md`; that nothing later touches that file | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T09:16:09Z | B | Flip instant; squash->flip 225 s (derived M+B); READY->LANDED (225, 1028] s under the honest bracket (real READY in [08:59:01, 09:12:24)) | READY->LANDED as a point value; the sha the LANDED note quotes |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121308431846e6c6` = exactly 1 commit; no FIX in the brief chain | M + B | Bounded positive at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-side turns before the squash (no builder commit in clone, READY tip NIC) |
| E9 | Sweep position (landing sweep) | 25 squashes: `ddd8759` (git30) 09:11:00Z -> ... -> `8777239` (git38) 09:12:21Z -> `93f1a63` (subject, 24th) 09:12:24Z -> ... -> `3ab064f` (git33) 09:12:26Z; span 86 s; hub flips 09:14:46Z / ... / 09:16:09Z (subject) / ... / 09:16:12Z in identical order, span 86 s; squash->hub 225-239 s across the 24 relayed flips (subject 225 s) | M + B | One lander pass landed twenty-five rows: commits span 86 s, flips span 86 s, flip order == commit order; the recording sweep sits 225-239 s behind the commits, not twenty-five independent delays | Any per-row speed ranking — within-sweep offsets are pass order, not builder or lander speed |
| E10 | Superseded row's fate (rebrief context) | superseded row `t_261213080433f960fc` filed 08:04:33Z (D), mirrored 08:16:24Z (B), stalled 2 cycles at BURST-404 with 0 conversions (B, from payload); its builder tip `68edc05` (08:54:30Z, quoted by the payload) is absent from this clone (`git cat-file -t 68edc05` -> fatal; no origin ref); its content landed as squash `be12e18` at 09:11:53Z, blob `56717590` == HEAD, ancestor of HEAD | M + B | The stalled row's payload is on main, landed 31 s before the subject's squash in the same pass — the seat delivered twice in one sweep | The superseded row's own hub LANDED second (not relayed in this allocation); that the rebrief caused the landing (the original landed anyway) |
| E11 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0; this row filed 09:19:08Z | B + D | Seat zeroed; probes at +18 s / +36 s / +53 s after the flip; refill filed +179 s after the flip, +126 s after probe 3 | Leader intent or other seats' rows (out of scope) |
| E12 | Systemic recovery (this cycle) | 49 claimed BURST-404, 0 conversions/landings at the payload's freeze 08:59:01Z (B, from payload); 25 squashes landed in the 09:11-09:12Z pass (M, E9); 10 BURST 404 remain claimed at this brief's time (B) | B + M | The stall was a claim->READY leg break, and the landing pass that followed converted most of the queue in 86 s | Claim-by-claim attribution (which specific claimed rows are the 10 remaining) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed squash | 08:43:18Z -> 09:12:24Z | **1746** |
| landed squash -> hub LANDED | 09:12:24Z -> 09:16:09Z | **225** |
| filed -> LANDED (total) | 08:43:18Z -> 09:16:09Z | **1971** |
| CHECK freeze -> landed squash | 08:59:01Z -> 09:12:24Z | **803** |
| CHECK freeze -> LANDED | 08:59:01Z -> 09:16:09Z | **1028** |
| READY->LANDED (honest bracket) | real READY in [08:59:01, 09:12:24) -> 09:16:09Z | **(225, 1028]** |
| READY->squash (honest bracket) | real READY in [08:59:01, 09:12:24) -> 09:12:24Z | **(0, 803]** |
| named READY sha commit -> row filed | 07:26:05Z -> 08:43:18Z | **4633** (impossible: the named object predates the row) |
| named sha face value (README "point") | 07:26:05Z -> 09:16:09Z | **6604** (impossible; exceeds the row's own 1971 s life by 4633 s — exactly the predate gap) |
| real remote tip -> CHECK freeze | 08:11:14Z -> 08:59:01Z | **2867** (how long the named sha had been behind the tip) |
| sweep: first squash -> subject | 09:11:00Z -> 09:12:24Z | **84** |
| prev squash (git38) -> subject | 09:12:21Z -> 09:12:24Z | **3** |
| subject -> next squash (git33) | 09:12:24Z -> 09:12:26Z | **2** |
| first squash -> last squash | 09:11:00Z -> 09:12:26Z | **86** |
| superseded squash -> subject squash | 09:11:53Z -> 09:12:24Z | **31** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:16:09Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **18 / 36 / 53** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:08Z | **126** |
| LANDED -> this row filed | 09:16:09Z -> 09:19:08Z | **179** |

squash->hub is 225 / 1971 = 11.4% of filed->LANDED, and the wider bracket upper bound (1028 s from the checks-passed freeze to the flip) is still only 52.2% of filed->LANDED — the queue leg dominates every honest form of this row's latency. The named-sha face value (6604 s shipped as a "point") would have exceeded the row's own 1971 s life by 4633 s, which is how an impossible object announces itself.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob == `origin/main` blob for `studies/git2-rebrief-cycle277.md`** (`50d21263d9bbef7c916503ad87d08965fab7d479` all three sides) and `93f1a63` is an ancestor of HEAD and of `origin/main`. No later commit touches that file (`git log --all -- <path>` = the squash only). The builder side stays NIC: no builder commit in clone and no origin READY ref.

2. **The landed change is the [rebrief2] study itself, one new file +386/-0.** Diff touches only `studies/git2-rebrief-cycle277.md`; no code, no rule text. Its content audits the superseded stalled row `t_261213080433f960fc` — this cycle audits a study of a study, and the payload's own chain legs (E11 there: first-try bounded positive, READY sha NIC) are the ones graded here at one remove.

3. **The READY sha exists this cycle and is impossible — the gap changed form, it did not close.** The payload's READY line names `097b4e7` (07:26:05Z). Measured: it resolves (valid commit, ancestor of squash and HEAD); `git ls-tree 097b4e7 studies/git2-rebrief-cycle277.md` is empty; its subject names a different row (`t_261213071653cd48fc`); and it predates the subject row's own filing (08:43:18Z) by 4633 s. It is the worktree freeze HEAD, and the real remote tip at the payload's 08:59:01Z freeze was `a987ceb` (08:11:14Z) — the named sha was 47.8 min behind the remote it claimed to equal. Three failures of the wave249 three-part machine check plus a chronology failure: the strongest red-test opportunity this seat has recorded (E5).

4. **The READY-side gap on this seat is unmeasured in every audited wave, in three different forms.** Absent relay (wave269, cycle274: nothing to test); resolvability failure (wave257's `c29195a`, "hygiene regressed on resolvability" there); present-but-wrong-object (this cycle: resolves, wrong tree, wrong subject, wrong instant). The payload itself counted the gap waves as wave246, wave249, wave269, rebrief1, rebrief2 (its F3); retaining objects alone would not have closed any of the three forms — the capture instant and the object class are the defect (E5, E8).

5. **First-try is the same bounded positive, and the seat nonetheless delivered twice.** Exactly one commit carries the subject row id and the chain names no FIX note, so no FIX round after READY at row level (consistent with `superleader/land_gate.py:134-137`). But the superseded row's payload landed 31 s before the subject's in the same pass (`be12e18` 09:11:53Z, blob-equal to HEAD) — the seat's second double-landing after `studies/git2-double-landing-1212.md` (2026-12-12, rows `t_261212004825b55676` / `t_26121200530046ab32`) — so "first-try" for the rebrief content coexists with a duplicated seat landing (E8, E10).

6. **The stalled row did not need the rebrief to land, and its builder tip did not survive to prove it.** At the payload's freeze (08:59:01Z) the stalled row's branch tip `68edc05` (08:54:30Z) was recorded as a non-landing; git now shows the content on main from 09:11:53Z — 17 min 23 s (1043 s) after that branch tip, 12 min 52 s (772 s) after the payload's freeze, and in the same pass that landed the rebrief — and the tip object itself is absent from this clone (`git cat-file -t 68edc05` -> fatal). The rebrief's marginal landings this cycle are zero; the stall was systemic, not seat-specific (E10, E12).

7. **The lander is not the bottleneck; the claim->READY leg is.** 49 claimed BURST-404 with 0 conversions at 08:59:01Z; one 86-second pass then landed 25 squashes; 10 BURST 404 remain claimed at brief time. The break was before READY, and it cleared in bulk without any per-row intervention — the rebrief is the only part of that story that produced no unique landing (E9, E12).

8. **Zero->refill is fast and two-legged.** LANDED 09:16:09Z -> probe OPEN=0 at +18 s / +36 s / +53 s -> this fill19d row filed at +179 s (+126 s after probe 3). Detection is sub-minute; the filing leg is ~2 min; the probe->filing leg is the queue metric, independent of how long the subject row lived (E11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — machine-check every quoted READY sha four ways (resolves in clone / tree carries the payload path / subject names the payload's row / commit time after the row's filing) and red-fail the row until it passes.** This cycle the subject's READY line named `097b4e7`, which fails three of four and is chronologically impossible by 4633 s (77.2 min). A gate would have failed the row at write time; the gap has now persisted across every audited wave on this seat in three forms (absent / unresolvable / impossible), and this is the first form a red test catches before landing (E5, F3, F4). | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Report READY->LANDED as a bracket, never as a point read from the named sha.** The honest bracket is (225, 1028] s (checks-passed 08:59:01Z -> hub flip 09:16:09Z, split by the squash at 09:12:24Z into (0, 803] + 225); the face-value named-sha read would have fabricated 6604 s, exceeding the row's own 1971 s life by 4633 s. A point value quoted from an impossible object is a false measurement; the bracket plus the defect note is the honest form (E5, E7). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Price sweep position before comparing seats — and state that flip order equalled commit order this pass.** Twenty-five squashes in 86 s, 24 relayed hub flips in identical order, squash->hub 225-239 s per seat, subject 24th of 25 (+84 s). Within-sweep offsets are pass order, not speed; the 225-239 s recording lag is the lander's, constant per seat (E9, F7). | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Rebrief a stalled row only after measuring that the stall is seat-specific; a systemic stall clears in bulk.** 49 claimed / 0 conversions at 08:59:01Z -> 25 squashes in one 86-s pass -> 10 remain. The stalled row landed 31 s before its own rebrief in that pass, so the rebrief bought zero unique landings and gave the seat its second double-landing; the systemic fix belongs on the claim->READY leg, not in a replacement row (E10, E12, F6). | 4 | 4 | 5 | 4 | 3 | **20** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** This cycle: flip->probe1 18 s, probe1->probe2 18 s, probe2->probe3 17 s, probe3->filing 126 s, flip->filing 179 s. Detection is sub-minute and the filing leg is consistently ~2 min; pooling hides which half moved (E11, F8). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — machine-check every quoted READY sha four ways, red-failing the row until it passes.** It leads on G/M/D/C and is the first form of this seat's persistent READY-side gap that a red test can catch before landing. Lesson 2 (bracket, not point) is the reporting form that follows; lesson 3 retires the pass-position confound.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: subject `t_26121308431846e6c6` done 09:16:09Z (rebrief study); probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; 10 BURST 404 remain (claimed); other twenty-three dones 09:14:46Z-09:16:12Z | 2026-12-13 | data (0d) | E7, E9, E11, E12 |
| S2 | Landing squash `93f1a63fe5d4f3052fa6edac6377b3d34b639573` (author/committer stamps, parent `8777239`, diff, blob id, `merge-base --is-ancestor` vs HEAD and `origin/main`, single-commit grep, origin-ref negative, this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S3 | Landed payload itself, `studies/git2-rebrief-cycle277.md` (READY line naming `097b4e7`, CHECK freeze 08:59:01Z, its F3 gap-wave count, superseded-row history) | 2026-12-13 | tool (0d) | E5, E7, E10, E12, F2, F3 |
| S4 | Named READY sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (commit time 07:26:05Z; `git cat-file -t`, `git ls-tree` empty, subject `t_261213071653cd48fc`, `merge-base --is-ancestor` vs squash and HEAD, this clone) | 2026-12-13 | tool/git (0d) | E5, F3 |
| S5 | Real remote tip at the payload's freeze, `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (commit time 08:11:14Z, the git1 rebrief1 squash; `097b4e7` is its ancestor) | 2026-12-13 | tool/git (0d) | E5, F3 |
| S6 | Superseded row's squash `be12e18` (09:11:53Z) and blob `56717590ad482550cb9470feacff36bf4d1af3ed` == HEAD for `studies/git2-cycle274-landing.md`; builder tip `68edc05` absence (`git cat-file -t` -> fatal) | 2026-12-13 | tool/git (0d) | E10, F5, F6 |
| S7 | Landing sweep neighbours: `ddd8759` (git30, 09:11:00Z), `8777239` (git38, 09:12:21Z), `3ab064f` (git33, 09:12:26Z); hub flips 09:14:46Z-09:16:12Z relayed by the brief allocation for the 24 dones | 2026-12-13 | tool/git + data (0d) | E9, F7 |
| S8 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; `:537-538` posts SEEN immediately before READY on green | 2026-12-12 | tool (1d) | NIC tiering, E4 |
| S9 | `superleader/land_gate.py:134-137` — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10, E11 |
| S11 | `studies/git2-wave269-landing-1213.md` and `studies/git2-cycle274-landing.md` — same-seat predecessors (READY-side gap forms, double-landing precedent in `studies/git2-double-landing-1212.md`) | 2026-12-13 | tool (0d) | Method template, F3, F5 |
| S12 | `studies/git21-wave279b-landing-1213.md` — same-wave sibling method (tier discipline, sweep pricing, bracket form) | 2026-12-13 | tool (0d) | Method template, E9 |
| S13 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S14 | `datetime` stdlib — leg decomposition, bracket and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S13 = 13 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S14 is proven math, named and excluded per the brief.

## FILES

studies/git2-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave279b-landing-1213.md` -> floor >= 5 (Done-when 1 carries >=5 dated sources)
- Freshness: `python3 tools/study_freshness_check.py studies/git2-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121308431846e6c6 --oneline` (1 line: the squash); `git rev-parse 93f1a63:studies/git2-rebrief-cycle277.md` == `git rev-parse HEAD:studies/git2-rebrief-cycle277.md` == `git rev-parse origin/main:studies/git2-rebrief-cycle277.md` (`50d21263...` all three); `git merge-base --is-ancestor 93f1a63 HEAD` and `... origin/main` (exit 0); `git ls-tree 097b4e7 studies/git2-rebrief-cycle277.md` -> empty (named READY sha does not carry the payload, E5); `git cat-file -t 68edc05...` -> fatal (superseded row's tip absent, E10); `git for-each-ref | grep t_26121308431846e6c6` -> no ref (builder tip pruned)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T11:07:46Z for the grep/freshness/git proofs; the suite ran by checker sub-agent on the final file state after that freeze — an earlier green run over the first draft gave identical counts)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave279b-landing-1213.md
38
# >= 5 dated sources verified (count on final file state; table above carries 13)

$ python3 tools/study_freshness_check.py studies/git2-wave279b-landing-1213.md
studies/git2-wave279b-landing-1213.md: dated=18 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121308431846e6c6 --oneline
93f1a63 SL-GOAL rebrief git2-cycle277-landing [rebrief2] (burst agent git2, row t_26121308431846e6c6)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 93f1a63fe5d4f3052fa6edac6377b3d34b639573:studies/git2-rebrief-cycle277.md ; git rev-parse HEAD:studies/git2-rebrief-cycle277.md ; git rev-parse origin/main:studies/git2-rebrief-cycle277.md
50d21263d9bbef7c916503ad87d08965fab7d479
50d21263d9bbef7c916503ad87d08965fab7d479
50d21263d9bbef7c916503ad87d08965fab7d479
# PASS-EQUIV: landed blob == HEAD blob == origin/main blob (F1); merge-base --is-ancestor HEAD and origin/main both exit 0

$ git ls-tree 097b4e7afc7ab51c49657ad9ad08011c1405d52b studies/git2-rebrief-cycle277.md
# (empty) -> the payload-named READY sha does not carry the payload file (E5)

$ git cat-file -t 68edc0572ffb5997f69be8a95a7ffcdda6dca7f6
fatal: git cat-file: could not get object info
# rc 128 -> the superseded row's builder tip is absent from this clone (E10)

$ git for-each-ref --format='%(refname)' | grep -E '08431846e6c6|080433f960fc'
# (no output) -> no burst ref survives for either row; READY tip identity stays NIC (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 88.24s (0:01:28)
# exit 0 on the final file state; a second run gave the same counts (5093/4/312, 86.50s). This row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091908a18411` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (this worktree's freeze HEAD; ancestor of `origin/main` `815c9aed1fe2e1d7b6a4684b5f010a133c84915a`, 26 commits ahead of HEAD this freeze as other rows land). This READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated, not hidden, per `studies/git2-rebrief-cycle277.md` §READY. Subject landed squash `93f1a63fe5d4f3052fa6edac6377b3d34b639573` (git-measured, ancestor of HEAD and of `origin/main`, blob-equal `50d21263`). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only. CHECK output for the row note is recorded in §CHECK output above.

## FILES

studies/git2-wave279b-landing-1213.md (new — this file only)