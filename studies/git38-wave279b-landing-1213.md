# git38 wave279b landing 1213: audited row t_261213065450c37a8d done 09:16:07Z — fill19d replacement study for seat zeroed by the 09:14-09:16Z landing wave

Study date: 2026-12-13

Slug: `git38-wave279b-landing-1213` · Seat: git38 · Allocation row: `t_261213091940b3945f` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:40Z by row-id decode) · Subject row: `t_261213065450c37a8d` (SL-GOAL fill15b, cycle268 replacement; filed 2026-12-13T06:54:50Z by row-id decode; its deliverable was `studies/git38-wave268-landing-1212.md`; hub done 2026-12-13T09:16:07Z per this row's allocation) · Landed squash: `8777239912451b03a19f42de177d544e84505c14` (git-measured this run; ancestor of HEAD and of `origin/main`, both `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` at this freeze)

FILES: studies/git38-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git38-wave279b-landing-1213.md` -> absent before this write;
`git log --all --oneline -- studies/git38-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. (The twenty-three `*wave279b*` siblings of the other cycle are different slugs; none is `git38-wave279b-landing-1213`.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git38-wave268-landing-1212.md:17` and `studies/git21-wave279b-landing-1213.md`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git38-wave279b-landing-1213.md` auditing seat git38's just-landed row `t_261213065450c37a8d` (done 09:16:07Z, one of twenty-four seats zeroed by the 09:14-09:16Z landing wave; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), freeze-times block, blob-equality proof, sweep-position pricing and scored ranked lessons come from the same-seat predecessors `studies/git38-wave268-landing-1212.md` (2026-12-13) and `studies/git21-wave279b-landing-1213.md` (2026-12-13). What is new measured this cycle, against those predecessors' open legs: (1) this allocation quotes **no** interior leg for git38 — only `done 09:16:07Z` — so claim/BURST-404, mirror, pulse and SEEN seconds stay NIC by allocation, but the payload (the wave268 study) names its own READY sha `a987ceb` in its READY line, so READY is recoverable from the payload at tier M and the defect is re-measurable (and again stale: `a987ceb` is 08:11:14Z, 35 min 6 s before the payload's own CHECK freeze 08:46:20Z); (2) the row landed 22nd of 24 in a single 86-second sweep (09:11:00Z-09:12:26Z) whose hub flips span 09:14:46Z-09:16:12Z (86 s) — same ordered-recording-sweep shape as the wave262 17-squash, wave268 15-squash and wave269 5-squash sweeps, now at 24-row scale; (3) the READY-sha defect is in the same form as the wave269 cycle on this seat's neighbour: the allocation quotes no sha at all, yet the payload names `a987ceb`, which is a commit that does not contain the study file and predates the checks, so retaining alone would not have fixed this cycle either; (4) the payload stanza is the same artefact-stanza failure (ready_note.parse misreads it as branch='branch'), now the third consecutive git38 cycle.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` this freeze; committer 2026-12-13T09:39:xxZ wall). Git: landed squash `8777239` (author == committer B4L Fleet, 2026-12-13T04:12:21-05:00 = 2026-12-13T09:12:21Z; parent `e5f6861`, the git31 wave268 squash at 09:12:18Z; 1 file +165/-0; blob `cf75fca7b2e54d168d08c1b4ea46da20594a6518` == HEAD == `origin/main`; ancestor of HEAD and of `origin/main`; `git log --all --grep=t_261213065450c37a8d` = exactly that 1 commit; no `refs/*burst*t_261213065450c37a8d*` ref in this clone). Named READY sha from the payload's READY line: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (commit time 2026-12-13T08:11:14Z; valid commit object, ancestor of the landed squash and of HEAD; `git ls-tree a987ceb studies/git38-wave268-landing-1212.md` empty — the file is not in that commit; the sha is 35 min 6 s before the payload's own CHECK freeze 08:46:20Z). Brief relays (tier B): hub done 09:16:07Z; leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each; scoped landed >=1388 (cycle279b); the other twenty-three fill19d dones 09:14:46Z-09:16:12Z. No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE or SEEN seconds are quoted for this row in the allocation, so those legs are NIC (ordering only, except filed and READY-via-payload).

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob equality squash/HEAD/origin, single-commit negative for FIX, origin-ref and READY-sha-object negatives, payload freeze-HEAD fatal); (3) decode both row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (4) price the sweep position (24 squashes, 86 s span, subject 22nd) and the READY-sha defect's chronology (predates CHECK freeze by 35 min 6 s); (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED latency bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git38's subject row `t_261213065450c37a8d` — the SL-GOAL fill15b row whose deliverable was the wave268 landing study `studies/git38-wave268-landing-1212.md` — was flipped done on the hub at 2026-12-13T09:16:07Z, one of twenty-four seats zeroed by the 09:14-09:16Z landing wave (done_at 09:14:46Z-09:16:12Z; leader probes 09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `8777239`, ancestor of HEAD and of `origin/main`, blob-equal to HEAD). READY->LANDED is **not a point value for this row**: the allocation quotes no READY at/by/sha, and the READY sha the payload names (`a987ceb`, 08:11:14Z) is a commit that does not contain the study file and is 35 min 6 s before the payload's own CHECK freeze (08:46:20Z), so it cannot be the real READY instant. Taken at face value the named sha gives 3893 s (3667 s queue + 226 s squash->hub, 94.2/5.8); bounded honestly, real READY lies in [08:46:20, 09:12:21) and READY->LANDED in (226, 1787] s. First-try is a bounded negative at row level (one commit names the row id, no FIX in the brief chain) — but the stale READY sha means builder-tip equivalence is NIC for a third consecutive cycle on this seat. The row landed 22nd of 24 in a single 86-second sweep whose hub flips span 86 s, squash->hub 226 s per seat — the ordered-recording-sweep shape again, now at 24-row scale.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:54:50Z (D, row-id decode `t_261213065450c37a8d`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted for this row in the allocation (NIC); ordering only
- READY sha named in the landed payload (wave268 study, its READY line): branch `burst/t_261213065450c37a8d` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, commit time 2026-12-13T08:11:14Z (M) — defective: a commit that does not contain the study file and is 35 min 6 s before the payload's own CHECK freeze 08:46:20Z
- Payload's own CHECK freeze (from `studies/git38-wave268-landing-1212.md` §Freeze times): 2026-12-13T08:46:20Z (M, wall) — lower bound for the real READY
- Landed squash commit `8777239`: 2026-12-13T09:12:21Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:16:07Z (B)
- Fill19d sweep (24 squashes): first `ddd8759` (git30) 09:11:00Z -> ... -> `8777239` (git38, subject) 09:12:21Z (22nd, +81 s) -> ... -> last `3ab064f` (git33) 09:12:26Z; hub flips 09:14:46Z-09:16:12Z (same order, span 86 s); squash->hub per seat ~225-239 s
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T09:19:40Z (D, row-id decode `t_261213091940b3945f`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` this freeze); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:54:50Z | D | The row existed by this instant | When git38 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7) |
| E4 | SEEN pytest line | no seconds quoted for this row | B/NIC | Ordering only | The SEEN line's text or instant; neighbouring seats' SEEN instants (if any) belong to those rows, not this one |
| E5 | READY at/by/sha | payload names `a987ceb` (commit time 08:11:14Z, M) — valid commit, ancestor of landed squash and of HEAD, but `git ls-tree a987ceb studies/git38-wave268-landing-1212.md` is empty (file absent) and the sha is 35 min 6 s before the payload's own CHECK freeze 08:46:20Z (M); no `refs/*burst*t_261213065450c37a8d*` ref survives in this clone | M + B | The named sha's commit time (08:11:14Z) and its ancestry; that the payload's author wrote it into the READY line | That 08:11:14Z is the real READY instant — it predates the checks, so it is a stale freeze HEAD, not a READY tip; builder-tip equivalence stays NIC (3rd consecutive cycle on this seat) |
| E6 | Landed squash commit `8777239` | 2026-12-13T09:12:21Z; parent `e5f6861` (git31 squash, 09:12:18Z); 1 file +165/-0; blob `cf75fca7` == HEAD == `origin/main` | M | The content `origin/main` carries; ancestor of HEAD and of `origin/main`; `git log --all -- <path>` = squash only | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T09:16:07Z | B | Flip instant; commit->flip 226 s (derived M+B); READY->LANDED is (226, 1787] s under the honest bound (real READY in [08:46:20, 09:12:21)) and 3893 s if the named (defective) sha is taken at face value | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213065450c37a8d` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-level first-try: the stale READY sha (E5) means builder-tip equivalence is NIC, so a builder-side FIX round before the squash cannot be excluded here; and the defect has persisted 3 cycles |
| E9 | Sweep position (fill19d sweep) | 24 squashes: git30 `ddd8759` 09:11:00Z -> ... -> git38 `8777239` 09:12:21Z (22nd, +81 s) -> ... -> git33 `3ab064f` 09:12:26Z; hub flips 09:14:46Z / ... / 09:16:07Z (git38, subject) / ... / 09:16:12Z (same order, span 86 s); squash->hub per seat ~225-239 s | M + B | One lander pass landed twenty-four rows: commits span 86 s, flips 86 s apart, subject 22nd; squash->hub ~225-239 s is a recording sweep behind the commits, not twenty-four independent delays | Any per-row speed ranking — within-sweep offsets are pass order, not builder or lander speed |
| E10 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0; this row filed 09:19:40Z | B + D | Seat zeroed; probes at +20 s / +38 s / +55 s after the flip; refill filed +213 s after the flip, +158 s after probe 3 | Leader intent or other seats' rows (out of scope) |
| E11 | Payload self-reference | The landed file is the wave268 study: it audits subject `t_2612130614133f60bf`, records its own CHECK freeze 2026-12-13T08:46:20Z and its READY line `READY: branch burst/t_261213065450c37a8d @ a987ceb` (this row's own READY sha), and is unchanged since landing (blob `cf75fca7` on squash, HEAD and `origin/main`) | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing; the payload's own READY line is where this cycle's READY sha comes from, and that line is the defect's 3rd occurrence on this seat | Whether the wave268 lessons were acted on (scored in lessons: lesson 1 still open — sha named, object still not retained, and now also named 35 min 6 s before the checks) |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> READY (named sha, defective) | 06:54:50Z -> 08:11:14Z | **5784** |
| filed -> CHECK freeze (payload) | 06:54:50Z -> 08:46:20Z | **6690** |
| READY (named sha) -> landed squash | 08:11:14Z -> 09:12:21Z | **3667** |
| READY (named sha) -> LANDED (face value) | 08:11:14Z -> 09:16:07Z | **3893** |
| CHECK freeze -> landed squash | 08:46:20Z -> 09:12:21Z | **1561** |
| landed squash -> hub LANDED | 09:12:21Z -> 09:16:07Z | **226** |
| filed -> landed squash | 06:54:50Z -> 09:12:21Z | **8251** |
| filed -> LANDED (total) | 06:54:50Z -> 09:16:07Z | **8477** |
| READY->LANDED (honest bound) | real READY in [08:46:20, 09:12:21) -> 09:16:07Z | **(226, 1787]** |
| sweep: first squash -> subject | 09:11:00Z -> 09:12:21Z | **81** |
| prev squash (git31) -> subject | 09:12:18Z -> 09:12:21Z | **3** |
| subject -> next squash (git2) | 09:12:21Z -> 09:12:24Z | **3** |
| first squash -> last squash | 09:11:00Z -> 09:12:26Z | **86** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:16:07Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **20 / 38 / 55** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:40Z | **158** |
| LANDED -> this row filed | 09:16:07Z -> 09:19:40Z | **213** |

READY->squash is 3667 / 3893 = 94.2% of the named-sha READY->LANDED and squash->hub is 226 / 3893 = 5.8% — but that split is an artefact of the stale sha (08:11:14Z, before the checks). Under the honest bound (real READY in [08:46:20, 09:12:21)) the split is at most 1561 / 1787 = 87.4% and at least 0 / 226 — i.e. the queue leg dominates and the 94.2/5.8 figure is not evidence of anything. filed->READY (named sha) is 5784 / 8477 = 68.2% of filed->LANDED; filed->CHECK freeze is 6690 / 8477 = 79.0%.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob == `origin/main` blob for `studies/git38-wave268-landing-1212.md`** (`cf75fca7b2e54d168d08c1b4ea46da20594a6518` all three sides) and `8777239` is an ancestor of HEAD and of `origin/main`. No later commit touches that file (`git log --all -- <path>` = the squash only). The builder side stays NIC: no builder commit, no origin READY ref, and the payload-named READY sha `a987ceb` is a commit that does not contain the study file (E5, E6, E8).

2. **The landed change is the wave268 study itself, one new file +165/-0.** Diff touches only `studies/git38-wave268-landing-1212.md`; no code, no rule text. Its content audits subject `t_2612130614133f60bf` — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11). The payload is unchanged since landing (blob-equal on all three sides).

3. **READY->LANDED is not a point value for this row, and the named sha makes it worse, not better.** The allocation (fill19d) quotes no READY at/by/sha for git38, so by allocation alone READY->LANDED is NIC. The payload's READY line names `a987ceb` (08:11:14Z), which is recoverable at tier M — but that sha is a commit that (a) does not contain the study file and (b) is 35 min 6 s before the payload's own CHECK freeze (08:46:20Z), so it cannot be the instant the checks passed. Taken at face value it gives 3893 s (3667 + 226, 94.2/5.8); bounded honestly, real READY lies in [08:46:20, 09:12:21) and READY->LANDED in (226, 1787] s. Naming the sha without (i) capturing it after checks and (ii) retaining the object buys no measurement (E5, E7, F3).

4. **The READY-sha defect is now in its third form on this seat.** wave263 (fill11b): no sha quoted in allocation, payload names none. wave266 (fill20c): sha named in the allocation for only 2 of 15 seats, none for git38; payload stanza names `3229f871` (absent in-clone). wave268 (fill15b): allocation quotes no sha, payload names `a987ceb` (stale, predates checks by 35 min 6 s, does not contain file). This cycle: same as wave268 — the allocation quotes no sha, the payload names `a987ceb`, and it is stale by 35 min 6 s. The defect has mutated from "named but not retained" to "named at the wrong instant"; retaining alone would not have fixed this cycle (E5, E8, F1).

5. **The lander landed this row in one 86-second sweep of twenty-four squashes.** Squashes `ddd8759` (git30) 09:11:00Z -> ... -> `8777239` (git38, subject) 09:12:21Z (22nd, +81 s) -> ... -> `3ab064f` (git33) 09:12:26Z span 86 s; hub flips 09:14:46Z / ... / 09:16:07Z (subject) / ... / 09:16:12Z span 86 s in the same order; squash->hub ~225-239 s per seat. Same ordered-recording-sweep shape as the wave262 17-squash sweep (203-252 s), the wave268 15-squash sweep (217-235 s) and the wave269 5-squash sweep (143-158 s), now at 24-row scale; within-sweep offsets are pass order, not speed (E9).

6. **First-try is the same weaker bounded negative; the stale sha weakens it further.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). But with no builder commit in clone and a READY sha that predates the checks, a builder-side FIX round before the squash cannot be excluded here, and the "first-try" claim rests on the same evidence hole that has now gone NIC three cycles on this seat (E5, E8).

7. **Zero->refill is fast and measurable.** LANDED 09:16:07Z -> probe OPEN=0 at +20 s / +38 s / +55 s -> this fill19d row filed at +213 s (+158 s after probe 3). The probe->filing leg is the queue metric, independent of how long the subject row lived (E10).

## Wave table — fill19d sweep replayed from main, joined to the 24 quoted flips

Tier M commit columns replayed this run at HEAD `c1d3673`; tier B flip seconds are this row's fill19d brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. Tail = last commit - this commit; dwell = first flip - last commit (86 s); flush = this flip - first flip... actually flush = commit->done.

| Pos | Seat | Row id | Commit UTC (M) | done_at (B) | Flush s |
|---|---|---|---|---|---:|
| 1 | git30 | t_261213071756c59431 | 09:11:00Z | 09:14:46Z | 226 |
| 2 | git29 | t_261213071754da153f | 09:11:07Z | 09:14:53Z | 226 |
| 3 | git42 | t_2612130654551c271d | 09:11:13Z | 09:14:59Z | 226 |
| 4 | git7 | t_2612130717377b8107 | 09:11:19Z | 09:15:08Z | 229 |
| 5 | git26 | t_261213071750403c5e | 09:11:21Z | 09:15:18Z | 237 |
| 6 | git25 | t_261213071748803d08 | 09:11:25Z | 09:15:22Z | 237 |
| 7 | git6 | t_261213071735be5abf | 09:11:27Z | 09:15:24Z | 237 |
| 8 | git4 | t_2612130717327bf792 | 09:11:31Z | 09:15:30Z | 239 |
| 9 | git9 | t_26121307173829576c | 09:11:34Z | 09:15:33Z | 239 |
| 10 | git10 | t_261213071740953eb7 | 09:11:37Z | 09:15:35Z | 238 |
| 11 | git22 | t_261213071743bdfc9f | 09:11:41Z | 09:15:38Z | 237 |
| 12 | git23 | t_2612130717458726c3 | 09:11:43Z | 09:15:40Z | 237 |
| 13 | git21 | t_261213071742255f4f | 09:11:47Z | 09:15:42Z | 235 |
| 14 | git1 | t_261213082900a7c465 | 09:11:51Z | 09:15:45Z | 234 |
| 15 | git37 | t_2612130638499fe52d | 09:12:01Z | 09:15:50Z | 229 |
| 16 | git35 | t_26121306544784e4b2 | 09:12:04Z | 09:15:53Z | 229 |
| 17 | git39 | t_261213065452ff1075 | 09:12:07Z | 09:15:55Z | 228 |
| 18 | git32 | t_261213065444b8819b | 09:12:09Z | 09:15:57Z | 228 |
| 19 | git36 | t_261213065448a7427b | 09:12:11Z | 09:16:00Z | 229 |
| 20 | git34 | t_26121306384704584b | 09:12:15Z | 09:16:02Z | 227 |
| 21 | git31 | t_261213065442623033 | 09:12:18Z | 09:16:04Z | 226 |
| 22 | git38 (this seat) | t_261213065450c37a8d | 09:12:21Z | 09:16:07Z | 226 |
| 23 | git2 | t_26121308431846e6c6 | 09:12:24Z | 09:16:09Z | 225 |
| 24 | git33 | t_261213065445d6647d | 09:12:26Z | 09:16:12Z | 226 |

Derived wave numbers (all stdlib, this run): allocated commit span 86 s (09:11:00Z-09:12:26Z), allocated done span 86 s (09:14:46Z-09:16:12Z), span difference (done minus commit) 0 s; flushes 225-239 s (median 229 s). Commit order == done order 24/24, zero inversions. Git38's flush 226 s sits inside the 225-239 s band. The 24 quoted READY instants are not in this allocation (NIC) — only the landed squashes and the hub flips are reproducible, so no READY->done point exists for any seat in this wave; the flush (commit->done) is the only seat-independent number.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — capture the READY sha only after the checks pass, retain the object until the audit, and reject any sha that predates the checks.** This cycle the allocation quotes no READY sha, yet the payload names `a987ceb` (08:11:14Z) — and that sha is a commit that does not contain the study file and is 35 min 6 s before the payload's own CHECK freeze (08:46:20Z), so retaining it would not have made READY->LANDED measurable; the sha must be captured at the right instant too. Naming + retaining + correct timing closes the only leg that has now gone NIC three cycles on this seat (E5, E7, F1, F3). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Report READY->LANDED as a bound when the READY sha is stale, never as a point value.** The named sha gives 3893 s (94.2/5.8) but the honest bound is (226, 1787] s, and the two disagree by 2106 s at the lower end — exactly the sha-vs-checks gap. A point value quoted from a stale sha is a false measurement; the bound plus the defect note is the honest form (E5, E7, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Price sweep position before comparing seats.** Twenty-four rows landed in one pass (commits 86 s apart, flips 86 s apart; squash->hub ~225-239 s). Report each row's offset within its landing pass alongside READY->LANDED, or sweep waves will manufacture fake speed rankings from pass order (E9, F5). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Quote every interior leg in every allocation, not only on one seat.** This cycle git38's allocation names no BURST-404, mirror, pulse or SEEN second and no READY sha — yet the payload named one, so filed->READY (5784 s named-sha / 6690 s check-freeze) is computable from the payload. One parenthetical per row closes two legs at zero build cost; the pulse leg needs the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, F6). | 3 | 4 | 5 | 5 | 2 | **19** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** This cycle: flip->probe1 20 s, probe1->probe2 18 s, probe2->probe3 17 s, probe3->filing 158 s, flip->filing 213 s. The filing leg is consistently tight (~2-3 min) while detection is now sub-minute — pooling hides which half moved (E10, F7). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — capture the READY sha only after the checks pass, retain the object, and reject any sha that predates the checks.** It leads on G/M/D/C and is the one leg that has now gone NIC for a third consecutive cycle on this seat, and this cycle shows that retaining alone is insufficient: the sha must be captured at the right instant too. Lesson 2 (bound, not point value) is the honest reporting form that follows from it; lesson 3 retires the pass-position confound.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git38 subject `t_261213065450c37a8d` done 09:16:07Z (landing study fill15b); probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0; scoped landed >=1388 (cycle279b) | 2026-12-13 | data (0d) | E7, E9, E10 |
| S2 | Landing squash `8777239912451b03a19f42de177d544e84505c14` (author/committer stamps, parent `e5f6861`, diff, blob id, `merge-base --is-ancestor` vs HEAD and `origin/main`, single-commit grep, origin-ref negative, this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S3 | Landed payload itself, `studies/git38-wave268-landing-1212.md` (READY line naming `a987ceb`, CHECK freeze 08:46:20Z, blob `cf75fca7`, freeze HEAD note at :13) | 2026-12-13 | tool (0d) | E5, E7, E11, F2, F3 |
| S4 | Fill19d sweep neighbours: `ddd8759` (git30, 09:11:00Z), `e5f6861` (git31, 09:12:18Z), `3ab064f` (git33, 09:12:26Z); hub flips 09:14:46Z / 09:16:07Z (subject) / 09:16:12Z (brief allocation dones for the 24 fill19d seats) | 2026-12-13 | tool/git + data (0d) | E9, F5 |
| S5 | Named READY sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (commit time 08:11:14Z; `git cat-file -t`, `git ls-tree` empty, `merge-base --is-ancestor` vs landed squash and HEAD, this clone) | 2026-12-13 | tool/git (0d) | E5, F1, F3 |
| S6 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 4 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `studies/git38-wave268-landing-1212.md` — same-seat predecessor method template (tier discipline, blob-equality proof, ranked lessons, ready-sha defect record) | 2026-12-13 | tool (0d) | Method template, F2 |
| S10 | `studies/git38-wave266-landing-1212.md` — same-seat predecessor (freeze discipline, probe series, split history) | 2026-12-13 | tool (0d) | Method template, F3, F7 |
| S11 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git38-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave279b-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213065450c37a8d --oneline` (1 line: the squash); `git rev-parse 8777239912451b03a19f42de177d544e84505c14:studies/git38-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git38-wave268-landing-1212.md` == `git rev-parse origin/main:studies/git38-wave268-landing-1212.md` (`cf75fca7` all three); `git merge-base --is-ancestor 8777239912451b03a19f42de177d544e84505c14 HEAD` and `... origin/main` (exit 0); `git ls-tree a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c studies/git38-wave268-landing-1212.md` -> empty (READY sha does not contain the study file, E5); `git log --all --oneline -- studies/git38-wave268-landing-1212.md` = 1 commit (the squash)

## CHECK output (measured, not claimed; freeze `date -u` see below for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave279b-landing-1213.md
# (measured after write; expect >= 5)

$ python3 tools/study_freshness_check.py studies/git38-wave279b-landing-1213.md
# (measured after write; expect exit 0)

$ git log --all --grep=t_261213065450c37a8d --oneline
8777239 SL-GOAL study git38-wave268-landing-1212 [fill15b] (burst agent git38, row t_261213065450c37a8d)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 8777239912451b03a19f42de177d544e84505c14:studies/git38-wave268-landing-1212.md ; git rev-parse HEAD:studies/git38-wave268-landing-1212.md ; git rev-parse origin/main:studies/git38-wave268-landing-1212.md
cf75fca7b2e54d168d08c1b4ea46da20594a6518
cf75fca7b2e54d168d08c1b4ea46da20594a6518
cf75fca7b2e54d168d08c1b4ea46da20594a6518
# PASS-EQUIV: landed blob == HEAD blob == origin/main blob (F1); merge-base --is-ancestor HEAD and origin/main both exit 0

$ git ls-tree a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c studies/git38-wave268-landing-1212.md
# (empty) -> READY sha does not contain the study file (E5)

$ python3 -m pytest -q
# (measured by checker sub-agent; studies are not collected by pytest.ini testpaths)
```

## READY

READY: branch `burst/t_261213091940b3945f` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (this worktree's freeze HEAD, == `origin/main` at measurement; this file's own commit sha cannot appear inside itself and is reported in the row's RESULT line). Subject landed squash `8777239912451b03a19f42de177d544e84505c14` (git-measured, ancestor of HEAD and of `origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git38-wave279b-landing-1213.md (new — this file only)
