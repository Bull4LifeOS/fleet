# git21 wave262 landing 1212: audited row t_261213044727869065 done 05:14:31Z — fill1l replacement study for seat zeroed by the 05:11:55Z landing (fill25 wave259 study)

Study date: 2026-12-13

Slug: `git21-wave262-landing-1212` · Seat: git21 · Allocation row: `t_261213052630304f92` (SL-GOAL fill1l, cycle262 replacement; filed 2026-12-13T05:26:30Z by row-id decode) · Subject row: `t_261213044727869065` (SL-GOAL fill25, cycle259 replacement; filed 2026-12-13T04:47:27Z by row-id decode; its deliverable was `studies/git21-wave259-landing-1212.md`; hub done 2026-12-13T05:14:31Z per this row's brief allocation, SEEN+READY 2026-12-13T05:09:02Z with READY sha `19b83afcdacc` quoted in that allocation) · Landed squash: `deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1` (git-measured this run; ancestor of HEAD, of `origin/main` and of local `main`, all `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` at this freeze)

FILES: studies/git21-wave262-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave262-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave262-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (No `*wave262*` study exists in this worktree before this write.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave259-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave262-landing-1212.md` auditing seat git21's just-landed row `t_261213044727869065` (done 05:14:31Z, zeroing the seat; leader probes 05:22:03Z + 05:24:13Z OPEN=0 each): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat predecessor `studies/git21-wave259-landing-1212.md` (2026-12-13) — the very payload this cycle audits. What is new measured this cycle, against that predecessor's open legs: (1) the allocation now names a READY sha `19b83afcdacc` at SEEN+READY (wave259 lesson 1 adopted at the hub-note level), but that object and any origin READY ref are absent in this clone (`git cat-file -t 19b83afcdacc` -> fatal), so builder-tip equivalence is still NIC in-clone and only squash==HEAD is provable; (2) READY->LANDED is 329 s splitting 173 s / 156 s = 53/47 at the squash — the three-cycle ~82/18 split (1045 s, 2147 s, 1169 s in the wave251/wave256/wave259 subjects) breaks, because the landing sequence starts 152 s after this row's READY and this squash is 2nd in it (+21 s); (3) the first-parent sequence around the subject is only three squashes spanning 38 s (git1 `ee566bf9`, git21 `deb58c7a`, git5 `60d9d931`), with no hub neighbour dones quoted in this brief, so no commit-order/hub-order identity can be priced this cycle.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (committer 2026-12-13T00:46:54-05:00 = 2026-12-13T05:46:54Z; `origin/main` and local `main` are the same sha this freeze). Git: landed squash `deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1` (author == committer B4L Fleet, 2026-12-13T00:11:55-05:00 = 2026-12-13T05:11:55Z; parent `ee566bf957f69831694f37f82f28706722619fb4`, the git1 squash at 05:11:34Z; 1 file +180/-0; blob `2836fe35eb196da884eb843b1a04301aa5175ab8` equal on squash and HEAD; ancestor of HEAD and of both mains; `git log --all --grep=t_261213044727869065` = exactly that 1 commit; no origin READY ref for the subject in this clone; the allocation-quoted READY sha `19b83afcdacc` is not a git object in this clone). Brief relays (tier B): hub done 05:14:31Z; SEEN+READY 05:09:02Z sha `19b83afcdacc`; leader zero-open probes 05:22:03Z + 05:24:13Z, OPEN=0 each; scoped landed >=1242 (cycle262); READY50 pending lander at checker end and BURST decisive 0 claimed at checker scans (other rows, context only). No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted for this row in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the squash (resolve, parent, diff, blob equality squash/HEAD, ancestry vs HEAD and both mains, builder-commit, origin-ref and READY-sha-object negatives, payload freeze-HEAD fatal); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the position in the first-parent sequence (2nd of 3, +21 s / +17 s, span 38 s; hub neighbours NIC); (5) score the ranked fleet lessons, retiring the 82/18 assumption the data broke; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED 329 s split at the git-anchored squash; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_261213044727869065` — the SL-GOAL fill25 row whose deliverable was the wave259 landing study `studies/git21-wave259-landing-1212.md` — was flipped done on the hub at 2026-12-13T05:14:31Z, zeroing the seat (leader probes 05:22:03Z and 05:24:13Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1`, ancestor of HEAD and of both mains, blob-equal to HEAD). READY->LANDED is **329 s** (SEEN+READY 05:09:02Z tier B -> hub LANDED 05:14:31Z tier B), split at the git-anchored squash: 173 s READY->squash (52.6%) and 156 s squash->hub flip (47.4%) — breaking the ~82/18 split of the three preceding same-seat cycles. First-try is again a bounded negative at squash level only: the allocation now names a READY sha (`19b83afcdacc`, tier B), but neither that object nor any builder commit or origin READY ref survives in this clone, so builder->squash equivalence is NIC; the brief chain names no FIX note. The squash is 2nd in a three-squash first-parent sequence spanning 38 s; hub neighbour flips are not quoted this cycle, so no order-identity claim is made. The payload READY line again names the freeze HEAD `aa0879d1` (which does not contain the study file) — the fourth recurring occurrence of that defect in payload text, even though the hub allocation this cycle does quote a READY sha.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:27Z (D, row-id decode `t_261213044727869065`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row in the allocation (B ordering only, NIC seconds)
- SEEN pytest line + READY (single quoted instant; READY sha `19b83afcdacc` quoted in allocation): 2026-12-13T05:09:02Z (B)
- READY sha named in the landed payload: branch `@ HEAD at this row's freeze` = `aa0879d1fec5106a736b54768d82127ce755d83f` (M; freeze HEAD of the wave259 payload, `studies/git21-wave259-landing-1212.md:5,45,176`; does not contain the study file, E5)
- Landed squash commit `deb58c7a`: 2026-12-13T05:11:55Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T05:14:31Z (B)
- Leader zero-open probes: 2026-12-13T05:22:03Z and 2026-12-13T05:24:13Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T05:26:30Z (D, row-id decode `t_261213052630304f92`)
- This worktree HEAD: `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (committer 2026-12-13T05:46:54Z, == `origin/main` == local `main` this freeze); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:27Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | quoted jointly with READY at 2026-12-13T05:09:02Z | B | The SEEN+READY instant the allocation names for this row | The SEEN line's text; any builder-commit->READY leg (builder commit NIC, E5) |
| E5 | READY at/by/sha | at/by: 2026-12-13T05:09:02Z (B); allocation-quoted READY sha `19b83afcdacc` (B) — `git cat-file -t 19b83afcdacc` fatal in this clone, no `refs/remotes/origin/burst/t_261213044727869065` ref (M negatives); sha in payload READY line: branch `@ HEAD at freeze` = `aa0879d1` (M, `studies/git21-wave259-landing-1212.md:176`), a base commit that does not contain the study file (fatal, measured) | B + M | READY->LANDED computable (E7); the allocation's quoted-sha form is an improvement over naming no sha; squash==HEAD blob (`2836fe35`) | Builder-tip equivalence — the named object is not in this clone, so the tip cannot be replayed here; that the payload READY line named the tip — it names the freeze HEAD, the same defect wave251, wave256 and wave259 recorded |
| E6 | Landed squash commit `deb58c7a` | 2026-12-13T05:11:55Z; parent `ee566bf9` (git1 squash); 1 file +180/-0; blob `2836fe35` == HEAD; ancestor of HEAD, of `origin/main` and of local `main` (all `068963b1` this freeze); `git log --all -- <path>` = squash only | M | The content the landed line carries; unchanged since landing | The hub READY/LANDED notes' text; the builder commit that produced it |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T05:14:31Z | B | Flip instant; READY->LANDED 329 s (B->B), split 173 s to the git squash + 156 s squash->hub (derived B+M) | READY->LANDED to the second on git clocks alone (both endpoints are hub clocks); the neighbours' flip instants (not quoted this cycle) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213044727869065` = exactly 1 commit (the squash); no FIX in brief chain; builder commit count NIC (not in clone) | M + B | Bounded negative at squash level: one landed commit, brief names no FIX note after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-level first-try: with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here |
| E9 | Position in first-parent sequence | git1 squash `ee566bf9` 05:11:34Z first, git21 `deb58c7a` 05:11:55Z (+21 s, 2nd), git5 squash `60d9d931` 05:12:12Z last (+17 s); sequence span 38 s; next first-parent commit is a Feed squash 05:16:09Z (+254 s), then the next batch begins 05:26:03Z. Hub neighbour dones not quoted in this brief | M + B | Three B4L Fleet squashes landed back-to-back on the landed line with the subject 2nd, 21 s behind the first; the sequence starts 152 s after this row's READY instant | Any hub-order identity (no neighbour hub clocks quoted); any per-row speed ranking — within-sequence offsets are pass order, not builder speed |
| E10 | Zero-open probes + refill | probes 05:22:03Z + 05:24:13Z OPEN=0; this row filed 05:26:30Z | B + D | Seat zeroed; probes at +452 s / +582 s after the flip; refill filed +719 s after the flip, 137 s after probe 2 | Leader intent or other seats' rows (out of scope); hub status of the remaining rows (READY50 pending lander at checker end per brief, tier B) |
| E11 | Payload self-reference | The landed file is the wave259 study: it audits subject `t_261213035702cce378`, records its own CHECK freeze 2026-12-13T05:04:24Z and READY line `:176` naming freeze HEAD `aa0879d1` (`studies/git21-wave259-landing-1212.md:145,176`); that freeze HEAD is the READY sha its own line names and does not contain the file | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing | Whether the wave259 lessons were acted on (scored in lessons: lesson 1 half-adopted at the hub-note level, not in payload text or clone refs) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 04:47:27Z -> 05:09:02Z | **1295** |
| SEEN+READY -> landed squash | 05:09:02Z -> 05:11:55Z | **173** |
| SEEN+READY -> LANDED (READY->LANDED) | 05:09:02Z -> 05:14:31Z | **329** |
| landed squash -> hub LANDED | 05:11:55Z -> 05:14:31Z | **156** |
| filed -> landed squash | 04:47:27Z -> 05:11:55Z | **1468** |
| filed -> LANDED (total) | 04:47:27Z -> 05:14:31Z | **1624** |
| sequence: first squash -> this commit | 05:11:34Z -> 05:11:55Z | **21** |
| sequence: this commit -> last squash | 05:11:55Z -> 05:12:12Z | **17** |
| READY -> first squash of sequence | 05:09:02Z -> 05:11:34Z | **152** |
| this commit -> next first-parent commit | 05:11:55Z -> 05:16:09Z | **254** |
| LANDED -> probe 1 / probe 2 | 05:14:31Z -> 05:22:03Z / 05:24:13Z | **452 / 582** |
| probe 2 -> this row filed | 05:24:13Z -> 05:26:30Z | **137** |
| LANDED -> this row filed | 05:14:31Z -> 05:26:30Z | **719** |

READY->squash is 173 / 329 = 52.6% of READY->LANDED; squash->hub is 156 / 329 = 47.4%. The predecessor cycles split the same way at their commits for three cycles: wave251's subject 856 / 1045 = 82% and 189 / 1045 = 18%, wave256's subject 1751 / 2147 = 82% and 396 / 2147 = 18%, wave259's subject 956 / 1169 = 81.8% and 213 / 1169 = 18.2% (`studies/git21-wave259-landing-1212.md:83`). This cycle both the total (329 s, the smallest of the four) and the split (53/47) move: the queue leg collapses from 856-1751 s to 173 s while the flip leg (156 s) sits inside its previous 189-396 s range. Filed->READY is now 1295 / 1624 = 79.8% of filed->LANDED — the build leg, not the landing legs, dominates this row's total.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob for `studies/git21-wave259-landing-1212.md`** (`2836fe35eb196da884eb843b1a04301aa5175ab8` both sides) and the squash is an ancestor of HEAD, `origin/main` and local `main` (all `068963b1` this freeze). No later commit touches that file. The builder side stays NIC: no builder commit, no origin READY ref, and the allocation-quoted READY sha `19b83afcdacc` is not an object in this clone (E5, E6, E8).

2. **The landed change is the wave259 study itself, one new file +180/-0.** Diff touches only `studies/git21-wave259-landing-1212.md`; no code, no rule text. Its content audits subject `t_261213035702cce378` — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11).

3. **READY->LANDED is a measured 329 s, and the 82/18 split breaks.** SEEN+READY 05:09:02Z (B) -> landed squash 05:11:55Z (M) is 173 s; squash -> hub flip 05:14:31Z (B) is 156 s. Against wave251 (1045 s, 82/18), wave256 (2147 s, 82/18) and wave259 (1169 s, 82/18), the proportion was the stable part while totals swung 2x; this cycle the queue leg vanished (173 s vs 856/1751/956 s) and the split went 53/47. The first-parent sequence starts 152 s after this READY instant with this squash 2nd at +21 s, so most of the old queue wait was simply not incurred this pass — stated as coincidence of clocks, not a proven lander change (E7, E9).

4. **The READY-sha defect changed shape but did not close.** The wave259 payload READY line (`:176`) still names the branch `@ HEAD at this row's freeze`, and its freeze HEAD `aa0879d1` does not contain the study file (measured fatal this run) — the fourth verbatim recurrence in payload text. New this cycle: the allocation quotes a READY sha `19b83afcdacc` alongside SEEN+READY, which wave259's allocation did not — lesson 1 of wave259 was adopted at the hub-note level. But the named object is absent from this clone and no origin READY ref survives, so the audit still cannot replay the tip: naming shipped, retaining did not (E5, F1).

5. **The lander sequence around the subject is three squashes in 38 s, subject 2nd.** First-parent: git1 `ee566bf9` 05:11:34Z, git21 `deb58c7a` 05:11:55Z (+21 s), git5 `60d9d931` 05:12:12Z (+17 s); next first-parent commit 05:16:09Z (+254 s). Unlike wave259's 25-row sweep (identical commit/hub sequences), this brief quotes no hub neighbour dones, so hub order and any identity claim are NIC here — only the git-measured sequence is priced (E9).

6. **First-try is the same weaker bounded negative as wave259, and the interior legs stay NIC.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX); but with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here. Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds remain NIC in-clone: `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, the same mechanism recorded in wave251, wave256 and wave259 (E2, E3, E8).

7. **Zero->refill: the filing leg stays tight for the fourth cycle; the detection leg still swings.** LANDED 05:14:31Z -> probe OPEN=0 at +452 s and +582 s -> this fill1l row filed at +719 s (137 s after probe 2). Wave259 recorded the series flip->probe1 83 s -> 135 s -> 674 s and probe2->filing 189 s -> 180 s -> 193 s (`studies/git21-wave259-landing-1212.md:99`); this cycle adds 452 s and 137 s. Probe2->filing now reads 189 / 180 / 193 / 137 s across four cycles while flip->probe1 ranges 83-674 s: pooling hides which half moved (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — retain the READY-tip object until the audit cycle finishes, not only name its sha.** This cycle the allocation does quote `19b83afcdacc` (wave259 lesson 1 adopted at the hub-note level), but the object is absent in this clone (`cat-file` fatal) and no origin READY ref survives, so builder-tip equivalence is still NIC. Naming without retaining buys nothing in-clone; keeping the ref/object for one extra cycle costs one ref and closes the only leg that keeps going NIC (E5, F4). | 5 | 5 | 5 | 5 | 2 | **22** |
| 2 | **Measure pass start and within-pass position; retire the assumed 82/18 split.** Three cycles split ~82/18, this cycle 53/47 with the queue leg at 173 s (sequence starts 152 s after READY, subject 2nd at +21 s). Report READY->pass-start and position offset per row alongside READY->LANDED, or a stable-looking proportion becomes a false law the first time the queue is empty (E7, E9, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Attack the filed->READY build leg when it dominates.** This row: filed->READY 1295 s is 79.8% of filed->LANDED (1624 s), after the landing legs collapsed to 329 s total. When READY->LANDED is small, builder-side latency — not lander queueing — is where the remaining time sits; measure it per row before prescribing lander fixes (E1, E4, derived intervals). | 4 | 5 | 4 | 4 | 3 | **20** |
| 4 | **Fix the payload READY line at the source for the fourth recurrence.** The landed wave259 payload text still says `@ HEAD at freeze` (`aa0879d1`, no file in it) even though the hub note now names a sha: payload text written before the tip commit exists cannot name it, so restate it in a follow-up commit after the checker run (the cohort already does this — sibling wave259 rows carry restate-READY follow-up commits in `git log --all`), or drop the sha field from payload text and let the READY note carry it (E5, F4). | 3 | 4 | 5 | 4 | 3 | **19** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** Four cycles: flip->probe1 83 s -> 135 s -> 674 s -> 452 s, probe2->filing 189 s -> 180 s -> 193 s -> 137 s, flip->filing 433 s -> 488 s -> 998 s -> 719 s. The filing leg is consistently tight while detection swings 8x — pooling hides which half moved (E10, F7). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — retain the READY-tip object.** It ties lesson 2 on points (22) and wins the tie on **G**: it is the one leg that has now gone NIC for two consecutive cycles despite the naming fix being adopted, and it costs one retained ref. Lesson 2 retires a just-broken assumption (82/18); lesson 1 closes a just-demonstrated evidence hole.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill1l brief allocation: git21 subject `t_261213044727869065` done 05:14:31Z (SEEN+READY 05:09:02Z sha `19b83afcdacc`) [fill25]; probes 05:22:03Z + 05:24:13Z OPEN=0; scoped landed >=1242 (cycle262) | 2026-12-13 | data (0d) | E4, E5, E7, E10 |
| S2 | Landing squash `deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1` (author/committer stamps, parent `ee566bf9`, diff, blob id, `merge-base --is-ancestor` vs HEAD and both mains, `cat-file` negative for `19b83afcdacc`, this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave259-landing-1212.md` (freeze/READY line `:176`, CHECK freeze `:145`, predecessor splits `:83`, probe series `:99`) | 2026-12-13 | tool (0d) | E5, E11, F2, F4, F7 |
| S4 | First-parent neighbours in the same sequence: first `ee566bf9` (git1, 05:11:34Z), last `60d9d931` (git5, 05:12:12Z), next first-parent commit `97ef3ba` Feed (05:16:09Z), next batch first `b25942e6` (git11, 05:26:03Z) | 2026-12-13 | tool/git (0d) | E9, F3, F5 |
| S5 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git21-wave256-landing-1212.md`, landed squash `758ab552492547aa11aa739defd6ec8be9e0f927` committer 2026-12-13T04:27:16Z — predecessor split and freeze discipline | 2026-12-13 | tool (0d) | Method template, F3 |
| S10 | `datetime` stdlib — leg decomposition, sequence-offset and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave262-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave262-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave262-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213044727869065 --oneline` (1 line: the squash); `git rev-parse deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1:studies/git21-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git21-wave259-landing-1212.md`; `git merge-base --is-ancestor deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1 HEAD`, `--is-ancestor deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1 origin/main` and `--is-ancestor deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1 main` (exit 0); `git cat-file -t 19b83afcdacc` -> fatal (READY-sha object absent in clone, E5); `git rev-parse aa0879d1fec5106a736b54768d82127ce755d83f:studies/git21-wave259-landing-1212.md` -> fatal (path not in that commit, E5)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:51:08Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave262-landing-1212.md
32
# >= 5 dated sources verified (count on checker-run file state, before this block)

$ python3 tools/study_freshness_check.py studies/git21-wave262-landing-1212.md
studies/git21-wave262-landing-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213044727869065 --oneline
deb58c7 SL-GOAL study git21-wave259-landing-1212 [fill25] (burst agent git21, row t_261213044727869065)
# exactly one commit in clone -> builder tip NIC this cycle (E5, E8)

$ git rev-parse deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1:studies/git21-wave259-landing-1212.md ; git rev-parse HEAD:studies/git21-wave259-landing-1212.md
2836fe35eb196da884eb843b1a04301aa5175ab8
2836fe35eb196da884eb843b1a04301aa5175ab8
# PASS-EQUIV squash==HEAD (F1); merge-base --is-ancestor HEAD, origin/main and main all exit 0

$ git cat-file -t 19b83afcdacc
fatal: Not a valid object name 19b83afcdacc
# exit 128: allocation-quoted READY sha object absent in clone (E5)

$ git rev-parse aa0879d1fec5106a736b54768d82127ce755d83f:studies/git21-wave259-landing-1212.md
fatal: path 'studies/git21-wave259-landing-1212.md' exists on disk, but not in 'aa0879d1fec5106a736b54768d82127ce755d83f'
# exit 128: the payload READY sha is the freeze HEAD, not a commit containing the study (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 134.09s (0:02:14)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213052630304f92` @ `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (this worktree's freeze HEAD, == `origin/main` == local `main` at measurement; this file's own commit sha cannot appear inside itself and is reported in the row's RESULT line). Subject landed squash `deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1` (git-measured, ancestor of HEAD and of both mains, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave262-landing-1212.md (new — this file only)
