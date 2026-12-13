# git21 wave266b landing 1212: audited row t_261213052630304f92 done 06:15:53Z — fill17 replacement study for seat zeroed by the 06:14:37Z–06:16:07Z tranche-2 landings

Study date: 2026-12-13

Slug: `git21-wave266b-landing-1212` · Seat: git21 · Allocation row: `t_26121306222836a406` (SL-GOAL fill17, cycle266 replacement; filed 2026-12-13T06:22:28Z by row-id decode) · Subject row: `t_261213052630304f92` (SL-GOAL fill1l, cycle262 replacement; filed 2026-12-13T05:26:30Z by row-id decode; its deliverable was `studies/git21-wave262-landing-1212.md`; hub done 2026-12-13T06:15:53Z per this row's allocation, SEEN+READY 2026-12-13T05:57:42Z with READY sha `ed529710291c` quoted in that allocation) · Landed squash: `b7ca6f4c91933289eb893d43af86099b01b57c24` (git-measured this run; ancestor of HEAD, of `origin/main` and of local `main`, all `7b204c92b2fc3cfe3efba6d22895582a66932f81` at this freeze)

FILES: studies/git21-wave266b-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave266b-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave266b-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (No `*wave266b*` study exists in this worktree before this write; the five `*wave266*` siblings of the other cycle are different slugs.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave262-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave266b-landing-1212.md` auditing seat git21's just-landed row `t_261213052630304f92` (done 06:15:53Z, zeroing the seat with sixteen others; leader probes 06:16:59Z + 06:19:38Z OPEN=0 each): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat predecessor `studies/git21-wave262-landing-1212.md` (2026-12-13) — the very payload this cycle audits. What is new measured this cycle, against that predecessor's open legs: (1) this allocation quotes the interior legs the wave262 allocation left NIC — BURST404 05:27:32Z and mirror 05:31:29Z — so filed->BURST404 (62 s) and filed->mirror (299 s) are computable for the first time on this seat, while AGENT-PULSE seconds stay NIC; (2) READY->LANDED is 1091 s splitting 843 s / 248 s = 77/23 at the squash — near the old ~82/18 of three cycles, not wave262's subject 53/47, so neither proportion is a law: READY->first-of-17-squash is 812 s and this squash is +31 s into the sweep (12th of 17 in both commit and hub order, identical sequences), and squash->hub is a 203–252 s ordered flip sweep across the 17; (3) the READY-sha defect persists in its third form: the allocation again quotes a READY sha (`ed529710291c`), again absent as a git object in this clone, and the payload READY line again names the freeze HEAD `068963b1` (which does not contain the study file).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T01:31:29-05:00 = 2026-12-13T06:31:29Z; `origin/main` and local `main` are the same sha this freeze). Git: landed squash `b7ca6f4c91933289eb893d43af86099b01b57c24` (author == committer B4L Fleet, 2026-12-13T01:11:45-05:00 = 2026-12-13T06:11:45Z; parent `44e0a6c1a40348898990f14dac679e7778d87a6b`, the git17 wave263 squash at 06:11:41Z; 1 file +184/-0; blob `6d77725d9b3b22a1b09fcd08d7438b6680142d9f` equal on squash and HEAD; ancestor of HEAD and of both mains; `git log --all --grep=t_261213052630304f92` = exactly that 1 commit; no `origin/burst/t_261213052630304f92` ref in this clone; the allocation-quoted READY sha `ed529710291c` is not a git object in this clone). Brief relays (tier B): BURST404 05:27:32Z; mirror 05:31:29Z; SEEN+READY 05:57:42Z sha `ed529710291c`; hub done 06:15:53Z; leader zero-open probes 06:16:59Z + 06:19:38Z, OPEN=0 each; scoped landed >=1306 (cycle266); the other sixteen fill17 dones 06:14:37Z–06:16:07Z. No AGENT-PULSE second is quoted for this row, so that leg is NIC.

- **PLAN:** (1) stand-down check (above); (2) replay the squash (resolve, parent, diff, blob equality squash/HEAD, ancestry vs HEAD and both mains, builder-commit, origin-ref and READY-sha-object negatives, payload freeze-HEAD fatal); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the position in the 17-squash sweep (12th in commit order and in hub order, +31 s / +253 s from the first, span 41 s on git clocks) and the squash->hub sweep (203–252 s across the 17); (5) score the ranked fleet lessons, retiring any fixed READY->LANDED split; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED 1091 s split at the git-anchored squash; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_261213052630304f92` — the SL-GOAL fill1l row whose deliverable was the wave262 landing study `studies/git21-wave262-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:15:53Z, one of seventeen seats zeroed by the tranche-2 landings (done_at 06:14:37Z–06:16:07Z; leader probes 06:16:59Z and 06:19:38Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `b7ca6f4c91933289eb893d43af86099b01b57c24`, ancestor of HEAD and of both mains, blob-equal to HEAD). READY->LANDED is **1091 s** (SEEN+READY 05:57:42Z tier B -> hub LANDED 06:15:53Z tier B), split at the git-anchored squash: 843 s READY->squash (77.3%) and 248 s squash->hub (22.7%) — back near the old ~82/18, against wave262's subject 53/47, so the split tracks pass position, not a stable proportion. The interior legs are quoted this cycle for the first time on this seat (BURST404 +62 s after filing, mirror +237 s after that), but mirror->READY is 1573 s, 84% of filed->READY. First-try is again a bounded negative at squash level only: the allocation names a READY sha (`ed529710291c`, tier B), but neither that object nor any builder commit or origin READY ref survives in this clone, so builder->squash equivalence is NIC; the brief chain names no FIX note. The squash is 12th of the 17 fill17 squashes, and commit order over the 17 is identical to hub done order. The payload READY line again names the freeze HEAD `068963b1` (which does not contain the study file) — the recurring defect wave262 recorded, even though the hub allocation this cycle does quote a READY sha.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:26:30Z (D, row-id decode `t_261213052630304f92`)
- Claim / BURST-404: 2026-12-13T05:27:32Z (B)
- BRIEF-MIRROR: 2026-12-13T05:31:29Z (B); AGENT-PULSE: no second quoted (NIC)
- SEEN pytest line + READY (single quoted instant; READY sha `ed529710291c` quoted in allocation): 2026-12-13T05:57:42Z (B)
- READY sha named in the landed payload: branch `@ HEAD at this row's freeze` = `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (M; freeze HEAD of the wave262 payload, `studies/git21-wave262-landing-1212.md:5,180`; does not contain the study file, E5)
- Landed squash commit `b7ca6f4`: 2026-12-13T06:11:45Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:15:53Z (B)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:22:28Z (D, row-id decode `t_26121306222836a406`)
- This worktree HEAD: `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer 2026-12-13T06:31:29Z, == `origin/main` == local `main` this freeze); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:26:30Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | 2026-12-13T05:27:32Z (+62 s after filing) | B | BURST-404 leg instant and its offset from filing | Any claim instant before the 404 (none quoted) |
| E3 | BRIEF-MIRROR / AGENT-PULSE | mirror 2026-12-13T05:31:29Z (+237 s after BURST-404); AGENT-PULSE no second quoted | B + NIC | Mirror instant; filed->mirror 299 s | Pulse instant; mirror->pulse leg |
| E4 | SEEN pytest line | quoted jointly with READY at 2026-12-13T05:57:42Z | B | The SEEN+READY instant the allocation names for this row; mirror->READY 1573 s | The SEEN line's text; any builder-commit->READY leg (builder commit NIC, E5) |
| E5 | READY at/by/sha | at/by: 2026-12-13T05:57:42Z (B); allocation-quoted READY sha `ed529710291c` (B) — `git cat-file -t ed529710291c` fatal in this clone, no `refs/remotes/origin/burst/t_261213052630304f92` ref (M negatives); sha in payload READY line: branch `@ HEAD at freeze` = `068963b1` (M, `studies/git21-wave262-landing-1212.md:180`), a base commit that does not contain the study file (fatal, measured) | B + M | READY->LANDED computable (E7); the allocation's quoted-sha form again; squash==HEAD blob (`6d77725d`) | Builder-tip equivalence — the named object is not in this clone, so the tip cannot be replayed here; that the payload READY line named the tip — it names the freeze HEAD, the same defect recorded since wave251 |
| E6 | Landed squash commit `b7ca6f4` | 2026-12-13T06:11:45Z; parent `44e0a6c1` (git17 squash, 06:11:41Z); 1 file +184/-0; blob `6d77725d` == HEAD; ancestor of HEAD, of `origin/main` and of local `main` (all `7b204c9` this freeze); `git log --all -- <path>` = squash only | M | The content the landed line carries; unchanged since landing | The hub READY/LANDED notes' text; the builder commit that produced it |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:15:53Z | B | Flip instant; READY->LANDED 1091 s (B->B), split 843 s to the git squash + 248 s squash->hub (derived B+M) | READY->LANDED to the second on git clocks alone (both endpoints are hub clocks) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213052630304f92` = exactly 1 commit (the squash); no FIX in brief chain; builder commit count NIC (not in clone) | M + B | Bounded negative at squash level: one landed commit, brief names no FIX note after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-level first-try: with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here |
| E9 | Position in the 17-squash sweep | Commit order = hub order over the 17 (python sort of brief dones vs git squash times, identical): git42 `ab27b9c` 06:11:14Z first … git21 `b7ca6f4` 06:11:45Z 12th (+31 s) … git22 `18ed46c` 06:11:55Z last; git17 `44e0a6c` 06:11:41Z immediately before (−4 s), git20 `752f521` 06:11:47Z immediately after (+2 s). Hub dones: git17 06:15:50Z (−3 s), git21 06:15:53Z, git20 06:15:55Z (+2 s). Squash->hub per seat 203–252 s (git42 203 s … git22 252 s). Sweep span on git clocks 41 s (06:11:14Z–06:11:55Z) | M + B | Seventeen squashes landed back-to-back with the subject 12th in both orders; READY->first-of-17 is 812 s, so most of READY->squash is queue wait for the pass, not per-row work | Any per-row speed ranking — within-sweep offsets are pass order, not builder speed |
| E10 | Zero-open probes + refill | probes 06:16:59Z + 06:19:38Z OPEN=0; this row filed 06:22:28Z | B + D | Seventeen seats zeroed; probes at +66 s / +225 s after the flip; refill filed +395 s after the flip, 170 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E11 | Payload self-reference | The landed file is the wave262 study: it audits subject `t_261213044727869065`, records its own CHECK freeze 2026-12-13T05:51:08Z and READY line `:180` naming freeze HEAD `068963b1` (`studies/git21-wave262-landing-1212.md:145,180`); that freeze HEAD is the READY sha its own line names and does not contain the file | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing | Whether the wave262 lessons were acted on (scored in lessons: lesson 1 still open — sha named, object still not retained in-clone) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> BURST-404 | 05:26:30Z -> 05:27:32Z | **62** |
| BURST-404 -> mirror | 05:27:32Z -> 05:31:29Z | **237** |
| filed -> mirror | 05:26:30Z -> 05:31:29Z | **299** |
| mirror -> SEEN+READY | 05:31:29Z -> 05:57:42Z | **1573** |
| filed -> SEEN+READY | 05:26:30Z -> 05:57:42Z | **1872** |
| SEEN+READY -> landed squash | 05:57:42Z -> 06:11:45Z | **843** |
| SEEN+READY -> LANDED (READY->LANDED) | 05:57:42Z -> 06:15:53Z | **1091** |
| landed squash -> hub LANDED | 06:11:45Z -> 06:15:53Z | **248** |
| filed -> landed squash | 05:26:30Z -> 06:11:45Z | **2715** |
| filed -> LANDED (total) | 05:26:30Z -> 06:15:53Z | **2963** |
| READY -> first of the 17 squashes | 05:57:42Z -> 06:11:14Z | **812** |
| first squash -> this commit | 06:11:14Z -> 06:11:45Z | **31** |
| previous squash (git17) -> this commit | 06:11:41Z -> 06:11:45Z | **4** |
| this commit -> next squash (git20) | 06:11:45Z -> 06:11:47Z | **2** |
| LANDED -> probe 1 / probe 2 | 06:15:53Z -> 06:16:59Z / 06:19:38Z | **66 / 225** |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:28Z | **170** |
| LANDED -> this row filed | 06:15:53Z -> 06:22:28Z | **395** |

READY->squash is 843 / 1091 = 77.3% of READY->LANDED; squash->hub is 248 / 1091 = 22.7%. The predecessor cycles on this seat read: wave251 subject 856 / 1045 = 82% and 189 / 1045 = 18%, wave256 subject 1751 / 2147 = 82% and 396 / 2147 = 18%, wave259 subject 956 / 1169 = 81.8% and 213 / 1169 = 18.2%, wave262 subject 173 / 329 = 52.6% and 156 / 329 = 47.4% (`studies/git21-wave262-landing-1212.md:83`). This cycle (1091 s, 77/23) sits back near the ~82/18 family, but the position data explain the family better than any proportion: 812 s of the 843 s queue leg is wait for the sweep to start, the subject lands +31 s into a 41 s sweep, and the flip leg is an ordered 203–252 s sweep, not a per-row delay. Filed->READY is 1872 / 2963 = 63.2% of filed->LANDED, and inside it mirror->READY (1573 s) is 84.0% of filed->READY — the build/check leg after the mirror, unpriced interior, is this row's largest single leg.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob for `studies/git21-wave262-landing-1212.md`** (`6d77725d9b3b22a1b09fcd08d7438b6680142d9f` both sides) and the squash is an ancestor of HEAD, `origin/main` and local `main` (all `7b204c9` this freeze). No later commit touches that file. The builder side stays NIC: no builder commit, no origin READY ref, and the allocation-quoted READY sha `ed529710291c` is not an object in this clone (E5, E6, E8).

2. **The landed change is the wave262 study itself, one new file +184/-0.** Diff touches only `studies/git21-wave262-landing-1212.md`; no code, no rule text. Its content audits subject `t_261213044727869065` — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11).

3. **READY->LANDED is a measured 1091 s, and no fixed split survives.** SEEN+READY 05:57:42Z (B) -> landed squash 06:11:45Z (M) is 843 s; squash -> hub flip 06:15:53Z (B) is 248 s (77/23). Against wave251 (1045 s, 82/18), wave256 (2147 s, 82/18), wave259 (1169 s, 82/18) and wave262 (329 s, 53/47), totals swing 7x and the split swings with pass position: this READY waited 812 s for a 17-squash sweep that then ran in 41 s of git time, and the hub flips swept in the same order at +203 to +252 s per seat. Report pass-start wait and sweep position per row; a proportion quoted without them is not evidence (E7, E9).

4. **The READY-sha defect persists in its third form.** The wave262 payload READY line (`:180`) names the branch `@ HEAD at freeze` = `068963b1`, which does not contain the study file (measured fatal this run). New in wave262 and again here: the allocation quotes a READY sha (`19b83afcdacc` then, `ed529710291c` now) alongside SEEN+READY. But the named object is absent from this clone both cycles and no origin READY ref survives, so the audit still cannot replay the tip: naming shipped two cycles ago, retaining has not (E5, F1).

5. **The lander sweep around the subject is seventeen squashes in 41 s, subject 12th, hub order identical.** First-parent git times run git42 06:11:14Z … git21 06:11:45Z … git22 06:11:55Z; the brief's hub dones 06:14:37Z … git21 06:15:53Z … 06:16:07Z sort to the same seat order (python sort this run). Immediate neighbours agree in both clocks (git17 −4 s git / −3 s hub; git20 +2 s / +2 s). Squash->hub is 203–252 s across the 17 — a recording sweep behind the commits, not seventeen independent delays (E9).

6. **First-try is the same weaker bounded negative; the interior legs are quoted this cycle, one leg still NIC.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX); but with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here. Unlike wave262's subject, the BURST-404 (05:27:32Z) and mirror (05:31:29Z) seconds are quoted in this allocation, so filed->mirror (299 s) is computable; AGENT-PULSE seconds remain NIC in-clone: `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, the same mechanism recorded in wave251, wave256 and wave259 (E2, E3, E8).

7. **Zero->refill: both probe legs are tight this cycle.** LANDED 06:15:53Z -> probe OPEN=0 at +66 s and +225 s -> this fill17 row filed at +395 s (170 s after probe 2). Wave262 recorded flip->probe1 83 s -> 135 s -> 674 s -> 452 s and probe2->filing 189 s -> 180 s -> 193 s -> 137 s (`studies/git21-wave262-landing-1212.md:99,111`); this cycle adds 66 s and 170 s. Probe2->filing now reads 189 / 180 / 193 / 137 / 170 s across five cycles while flip->probe1 ranges 66–674 s: pooling hides which half moved (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — retain the READY-tip object until the audit cycle finishes, not only name its sha.** Two cycles running the allocation quotes a READY sha (`19b83afcdacc`, then `ed529710291c`); both times the object is absent in this clone (`cat-file` fatal) and no origin READY ref survives, so builder-tip equivalence is still NIC. Naming without retaining buys nothing in-clone; keeping the ref/object for one extra cycle costs one ref and closes the only leg that has now gone NIC three cycles on this seat (E5, F4). | 5 | 5 | 5 | 5 | 2 | **22** |
| 2 | **Measure pass-start wait and within-pass position per row; retire any fixed READY->LANDED split.** Splits on this seat now read 82/18, 82/18, 82/18, 53/47, 77/23 while totals swing 329–2147 s. This cycle 812 s of the 843 s queue leg is wait for the sweep to start, the subject is +31 s into a 41 s sweep, and squash->hub is a 203–252 s ordered recording sweep (E7, E9, F3). | 4 | 5 | 5 | 4 | 3 | **21** |
| 3 | **Attack the mirror->READY leg when it dominates, and price its interior before prescribing.** This row: mirror->READY 1573 s is 84.0% of filed->READY (1872 s) and 53.1% of filed->LANDED (2963 s) — the largest single leg, after a fast 299 s filed->mirror. Whether that span is builder work, checker queue or both is NIC in-clone; measure builder-vs-checker sub-legs per row, then fix the one that dominates (E3, E4, derived intervals). | 4 | 5 | 4 | 3 | 4 | **20** |
| 4 | **Quote every interior leg in every allocation, not only on one seat.** This cycle git21's allocation names BURST404 and mirror seconds (wave262's subject had neither quoted, both NIC); AGENT-PULSE seconds are still quoted for no seat in this brief. One parenthetical per row closes two legs at zero build cost; the pulse leg needs the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, F6). | 3 | 4 | 5 | 5 | 2 | **19** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** Five cycles: flip->probe1 83 s -> 135 s -> 674 s -> 452 s -> 66 s, probe2->filing 189 s -> 180 s -> 193 s -> 137 s -> 170 s, flip->filing 433 s -> 488 s -> 998 s -> 719 s -> 395 s. The filing leg is consistently tight (~3 min) while detection swings 10x — pooling hides which half moved (E10, F7). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — retain the READY-tip object.** It leads outright (22/25) and is the one leg that has now gone NIC for a third consecutive cycle on this seat despite the naming fix being adopted two cycles ago, at the cost of one retained ref. Lesson 2 retires a just-broken assumption (any fixed split); lesson 1 closes a just-demonstrated, still-open evidence hole.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git21 subject `t_261213052630304f92` done 06:15:53Z (BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`) [fill1l]; probes 06:16:59Z + 06:19:38Z OPEN=0; scoped landed >=1306 (cycle266) | 2026-12-13 | data (0d) | E2, E3, E4, E5, E7, E10 |
| S2 | Landing squash `b7ca6f4c91933289eb893d43af86099b01b57c24` (author/committer stamps, parent `44e0a6c1`, diff, blob id, `merge-base --is-ancestor` vs HEAD and both mains, `cat-file`/`rev-parse` negatives for `ed529710291c` and the freeze HEAD, this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave262-landing-1212.md` (freeze/READY line `:180`, CHECK freeze `:145`, predecessor splits `:83`, probe series `:99,111`) | 2026-12-13 | tool (0d) | E5, E11, F2, F4, F7 |
| S4 | First-parent neighbours in the same sweep: previous `44e0a6c1` (git17, 06:11:41Z), next `752f521` (git20, 06:11:47Z), sweep first `ab27b9c` (git42, 06:11:14Z), sweep last `18ed46c` (git22, 06:11:55Z); the other fifteen fill17 squash times read from the same first-parent run | 2026-12-13 | tool/git (0d) | E9, F3, F5 |
| S5 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git21-wave259-landing-1212.md`, landed squash `deb58c7abf21fad58d7ea6c6c3e79a8a5874a7c1` committer 2026-12-13T05:11:55Z — predecessor split and freeze discipline behind the wave262 series | 2026-12-13 | tool (0d) | Method template, F3 |
| S10 | `datetime` stdlib — leg decomposition, sweep-position and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave266b-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213052630304f92 --oneline` (1 line: the squash); `git rev-parse b7ca6f4c91933289eb893d43af86099b01b57c24:studies/git21-wave262-landing-1212.md` == `git rev-parse HEAD:studies/git21-wave262-landing-1212.md`; `git merge-base --is-ancestor b7ca6f4c91933289eb893d43af86099b01b57c24 HEAD`, `--is-ancestor b7ca6f4c91933289eb893d43af86099b01b57c24 origin/main` and `--is-ancestor b7ca6f4c91933289eb893d43af86099b01b57c24 main` (exit 0); `git cat-file -t ed529710291c` -> fatal (READY-sha object absent in clone, E5); `git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git21-wave262-landing-1212.md` -> fatal (path not in that commit, E5)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T06:34:50Z for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave266b-landing-1212.md
37
# >= 5 dated sources verified (count on checker-run file state, before this block was filled)

$ python3 tools/study_freshness_check.py studies/git21-wave266b-landing-1212.md
studies/git21-wave266b-landing-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213052630304f92 --oneline
b7ca6f4 SL-GOAL study git21-wave262-landing-1212 [fill1l] (burst agent git21, row t_261213052630304f92)
# exactly one commit in clone -> builder tip NIC this cycle (E5, E8)

$ git rev-parse b7ca6f4c91933289eb893d43af86099b01b57c24:studies/git21-wave262-landing-1212.md ; git rev-parse HEAD:studies/git21-wave262-landing-1212.md
6d77725d9b3b22a1b09fcd08d7438b6680142d9f
6d77725d9b3b22a1b09fcd08d7438b6680142d9f
# PASS-EQUIV squash==HEAD (F1); merge-base --is-ancestor HEAD, origin/main and main all exit 0

$ git cat-file -t ed529710291c
fatal: Not a valid object name ed529710291c
# exit 128: allocation-quoted READY sha object absent in clone (E5)

$ git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git21-wave262-landing-1212.md
fatal: path 'studies/git21-wave262-landing-1212.md' exists on disk, but not in '068963b12fe7532eb4bdc3562a96d94d7c5e1f6a'
# exit 128: the payload READY sha is the freeze HEAD, not a commit containing the study (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 122.77s (0:02:02)
# suite passes (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121306222836a406` @ `7b204c92b2fc3cfe3efba6d22895582a66932f81` (this worktree's freeze HEAD, == `origin/main` == local `main` at measurement; this file's own commit sha cannot appear inside itself and is reported in the row's RESULT line). Subject landed squash `b7ca6f4c91933289eb893d43af86099b01b57c24` (git-measured, ancestor of HEAD and of both mains, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave266b-landing-1212.md (new — this file only)
