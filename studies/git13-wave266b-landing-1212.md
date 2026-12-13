# git13 wave266b landing 1212: audited row t_261213054405ecf41d done 06:15:58Z — fill17 replacement study for seat zeroed by the 06:14-06:16Z tranche-2 sweep

Study date: 2026-12-13

Slug: `git13-wave266b-landing-1212` · Seat: git13 · Allocation row (this study): `t_261213062217d0f064` (SL-GOAL fill17, cycle266 replacements; row-id decode filed 2026-12-13T06:22:17Z) · Subject row: `t_261213054405ecf41d` (SL-GOAL fill22c, cycle263 replacement; the row that wrote `studies/git13-wave263-landing-1212.md`; hub done 2026-12-13T06:15:58Z per this row's brief) · Landed squash: `d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b` (git-measured squash; committer 2026-12-13T06:11:49Z; ancestor of HEAD at this freeze)

FILES: studies/git13-wave266b-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git13-wave263-landing-1212.md:7`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test ! -e studies/git13-wave266b-landing-1212.md` -> absent before this write (brief CHECK grep exit 2, RED);
`git log --all --oneline -- studies/git13-wave266b-landing-1212.md` -> 0 lines;
`ls studies/*wave266b*` -> no git13 wave266b file in this worktree at this freeze.
No row landed this slug first, so nothing is stood down and this file is written. No slug is reused: `studies/git13-wave263-landing-1212.md` (2026-12-13) is the subject artefact, not this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git13-wave263-landing-1212.md:17` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes. DECIDED (unlazy gates): no separate GATES.md is kept — Done-when 2 allows only this one studies file in git status, so the gates live in this note and in §CHECK output, as in `studies/git13-wave263-landing-1212.md`. This is a dated-evidence study, not new code, so no new test function is written; the brief CHECK (`grep -cE` on ISO dates) is the red/green gate and was run red on the absent file before this write (`ls` exit 2, no such file).

- **ASKS:** One new file `studies/git13-wave266b-landing-1212.md` answering one question: seat git13's just-landed row `t_261213054405ecf41d` — the fill22c row that wrote `studies/git13-wave263-landing-1212.md` — flipped done at 2026-12-13T06:15:58Z, one of the seventeen seats zeroed by the tranche-2 landings (done_at 06:14:37Z–06:16:07Z; leader probes 06:16:59Z + 06:19:38Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend this seat's own audit chain (`git13-wave251` -> `git13-wave255` -> `git13-wave259` -> `git13-wave263` -> this file) instead of rebuilding the method. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from the subject file `studies/git13-wave263-landing-1212.md` (2026-12-13), refreshed by the passing-relay form at `studies/git22-wave266b-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) this allocation quotes no SEEN+READY second and no READY sha for git13 at all (contrast the git21 line in the same brief, which relays SEEN+READY 05:57:42Z sha `ed529710291c`) — last cycle the relay existed but was refuted (predated filing by 2775 s, `studies/git13-wave263-landing-1212.md:35,54`); this cycle there is nothing to cross-check, so READY->LANDED is a bound, never a point; (2) the landed squash is git-anchored this cycle (`d9b4414`, 2026-12-13T06:11:49Z), so the bound splits cleanly at the squash: freeze->squash 1290 s + squash->flip 249 s; (3) filed->freeze collapsed against the subject's prior cycle? No — this is a new subject (the fill22c row itself), so the honest legs are filed->squash 1664 s and squash->flip 249 s, with the pre-squash interior (claim/mirror/SEEN/READY/build) bracketed as NIC.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T08:11:14Z); wall freeze 2026-12-13T08:39:51Z by `date -u` this run. Git: landed squash `d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b` (author == committer B4L Fleet, 2026-12-13T01:11:49-05:00 = 2026-12-13T06:11:49Z; parent `752f521a9af66f0dd20ea5181f66cc80405794de`; 1 file `studies/git13-wave263-landing-1212.md` +202; blob `59c5dd6c86d09eada2b4e03cf56c8a617667c5c8` equals HEAD's blob for that path; ancestor of HEAD, of `origin/main` and of local `main`). Exactly one commit in `--all` names the subject row (`git log --grep=t_261213054405ecf41d`); builder ref `origin/burst/t_261213054405ecf41d` absent (exit 128); the payload freeze HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` resolves as a Feed commit (committer 2026-12-13T00:46:54-05:00 = 05:46:54Z) that does not contain the subject file, so it is not the builder commit — builder legs stay NIC. Payload-quoted (tier P): subject wall freeze 2026-12-13T05:50:19Z at `studies/git13-wave263-landing-1212.md:160`, suite tail `5093 passed, 4 skipped, 312 xfailed in 137.73s` at `:196`, READY line at `:202` naming branch `burst/t_261213054405ecf41d`. Brief relays (tier B): hub done 06:15:58Z; sweep window 06:14:37Z–06:16:07Z, seventeen flips; probes 06:16:59Z + 06:19:38Z OPEN=0 identical; scoped landed >=1306 (cycle266); this row filed 06:22:17Z (D). No SEEN+READY second or READY sha is quoted for git13 in the allocation. Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD, builder-ref absence, freeze-HEAD containment); (3) decode both row ids and compute every leg with stdlib `datetime`, pricing READY->LANDED as a bound because no READY second is relayed; (4) score the ranked fleet lessons; (5) re-run the audited payload's own CHECK claims on the landed blob; (6) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (7) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED priced as a bound with the missing relay named, payload CHECK re-run (38 = 38, dated=30), only this file added, full suite green with its last line carried into the result.

## Question

Seat git13's subject row `t_261213054405ecf41d` — the fill22c row that wrote `studies/git13-wave263-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:15:58Z, one of the seventeen seats zeroed by the tranche-2 sweep window 06:14:37Z–06:16:07Z (leader probes 06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set). Its allocation quotes a done second only: no SEEN+READY second, no READY sha, no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer in its own terms: the landed content is stable on main (squash `d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b`, ancestor of HEAD and of both mains, blob-equal to HEAD, and the only commit naming the row). With no READY second relayed, READY->LANDED is honestly a bound: `0 s < READY->LANDED <= 1539 s` if READY sits no earlier than the payload wall freeze 05:50:19Z (tier P), and `<= 1913 s` from the row-id filing decode alone, decomposing at the git-anchored squash into freeze->squash 1290 s + squash->flip 249 s (or filed->squash 1664 s + 249 s). First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. Against the subject's own prior cycle, the fill22c row's legs moved with the sweep: filed->squash 1664 s (0.67x of the 2498 s filed->commit of the wave263 row, which was a different subject) and squash->flip 249 s (0.54x of 462 s) — the stable leg this cycle is the lander wait, not the flip, and the 17-squash sweep ran in 41 s of git time with the subject 14th.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:05Z (D, row-id decode `t_261213054405ecf41d`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:50:19Z (P, `studies/git13-wave263-landing-1212.md:160`); payload freeze HEAD `068963b` committer stamp 2026-12-13T05:46:54Z (P, `:160`)
- SEEN+READY relay: none quoted for git13 in this allocation (contrast git21 in the same brief: 05:57:42Z sha `ed529710291c`, B); content P at `studies/git13-wave263-landing-1212.md:196,202`, 2026-12-13
- Landed squash commit `d9b4414`: 2026-12-13T06:11:49Z (M; converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:15:58Z (B); 14th flip in the 17-row window
- Wave266b sweep window: 2026-12-13T06:14:37Z–06:16:07Z, seventeen flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:22:17Z (D, row-id decode `t_261213062217d0f064`)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T08:11:14Z); wall freeze 2026-12-13T08:39:51Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash (and of `origin/main` and local `main`), the one-commit `--all --grep` set for the subject row id, builder ref absence (exit 128), payload freeze HEAD `068963b` exists as a Feed commit not containing the subject file, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and wall freeze as captured in its landed file (`studies/git13-wave263-landing-1212.md:160,196,202`, 2026-12-13). These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:15:58Z, sweep window, probes, scoped landed >=1306 (cycle266). A fused second is never split; this cycle no fused second is quoted for git13 at all, so nothing is cross-checked and nothing is refuted — the missing relay is named, never invented.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own SEEN and READY seconds, READY byline, the READY sha as named on the hub note, the builder commit, hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs (the id appears in-repo only inside the subject payload and the commit naming it).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **P** = payload-quoted; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:05Z | D | The row existed by this instant | When git13 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | class only (brief common-audit chain); no claim, mirror or pulse second relayed for this seat; no BURST-404 relayed for git13 | B (class) / NIC (seconds) | the pickup path class before SEEN | any interior second; the mirror leg's length |
| E3 | SEEN pytest line | the SEEN writer is `burst/supervisor.py:537` (pytest tail, agent seconds, model); no SEEN line or second for this seat in clone | M (code) / NIC (instance) | what a SEEN note contains when written | this row's SEEN instant or pytest line, which are hub-side |
| E4 | SEEN+READY (governing) | no second relayed for git13 in this allocation (contrast git21 in the same brief: 05:57:42Z sha `ed529710291c`, B); own READY second NIC; payload READY record names branch `burst/t_261213054405ecf41d` and defers the builder sha to the row note (`studies/git13-wave263-landing-1212.md:202`); payload wall freeze 05:50:19Z (P) bounds READY from below | B + P + NIC | READY->LANDED is a bound, never a point: `0 s < READY->LANDED <= 1539 s` if READY >= 05:50:19Z, and `<= 1913 s` from filing alone; squash->flip 249 s (M) is the only post-READY point leg measurable | the own READY instant; the builder sha's bytes (deferred, NIC) |
| E5 | Landed squash commit `d9b4414` | 2026-12-13T06:11:49Z; parent `752f521` (git20 squash, 06:11:47Z); 1 file +202 (`studies/git13-wave263-landing-1212.md`); blob `59c5dd6c` == HEAD blob; ancestor of HEAD, of `origin/main` and of local `main` | M | the row's payload, identity and single file; exactly one commit names this row id | the builder head pre-landing (commit form here preserves author/committer instant) |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:15:58Z | B | Flip instant; filed->done 1913 s, squash->flip 249 s (derived B+M) | any hub note second beyond the relayed `done_at` |
| E7 | Commit equivalence | blob `59c5dd6c86d09eada2b4e03cf56c8a617667c5c8` at `d9b4414` == blob at HEAD for the wave263 file; ancestor exit 0 (HEAD, origin/main, main) | M | exactly what the commit carried is what HEAD holds; nothing lost after landing | equality against the builder's pre-push bytes (NIC) |
| E8 | READY-sha resolvability | no subject READY sha to resolve (NIC); the durable sha is the landed commit `d9b4414` (M); builder ref `origin/burst/t_261213054405ecf41d` absent (exit 128); payload freeze HEAD `068963b` is a Feed commit not containing the subject file | M + P + NIC | audits must cite `d9b4414`, not a deferred hub sha | whether the deferred builder sha exists on a pruned hub branch |
| E9 | Payload CHECK re-run | on the landed blob this run: `grep -cE` date lines = 38 (payload claimed 38 at its line 200); freshness exit 0, `dated=30 oldest=2026-12-09 reference=2026-12-13` (payload claimed dated=30 at its line 184) | M + P | the audited payload's CHECK numbers reproduce on the landed bytes | its quoted suite figure (5093 passed, payload line 196), which no harness re-ran on that blob at audit time |
| E10 | First-try / FIX + latencies | exactly 1 commit names the row; no FIX relayed for git13 in this brief; filed->squash 1664 s; squash->flip 249 s; filed->done 1913 s; READY->done bound `<= 1539 s` (P floor) / `<= 1913 s` (D floor) | M + B + D + P | every leg is a point value except the pre-squash interior (claim/mirror/SEEN/build/READY, bracketed); pre-squash share 86.9%, post-squash 13.1% | the split of the 1664 s bracket; whether any FIX note exists hub-side with no git trace |
| E11 | Position in the 17-squash sweep | Commit order over the 17 (python sort of brief dones vs git squash times, identical): git42 `ab27b9c` 06:11:14Z first … git13 `d9b4414` 06:11:49Z 14th (+35 s) … git22 `18ed46c` 06:11:55Z last; git20 `752f521` 06:11:47Z immediately before (-2 s), git27 `f97f4b4` 06:11:51Z immediately after (+2 s). Hub dones: git20 06:15:55Z (-3 s), git13 06:15:58Z, git27 06:16:01Z (+3 s). Squash->hub per seat 203–252 s across the 17. Sweep span on git clocks 41 s (06:11:14Z–06:11:55Z) | M + B | Seventeen squashes landed back-to-back with the subject 14th in both orders; filed->first-of-17 is 1629 s, so most of filed->squash is wait for the pass, not per-row work | Any per-row speed ranking — within-sweep offsets are pass order, not builder speed |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed squash | 05:44:05Z -> 06:11:49Z | **1664** |
| landed squash -> hub LANDED | 06:11:49Z -> 06:15:58Z | **249** |
| filed -> LANDED (total) | 05:44:05Z -> 06:15:58Z | **1913** |
| payload freeze -> landed squash | 05:50:19Z -> 06:11:49Z | **1290** |
| payload freeze HEAD -> landed squash | 05:46:54Z -> 06:11:49Z | **1495** |
| payload freeze -> hub LANDED | 05:50:19Z -> 06:15:58Z | **1539** |
| LANDED -> probe 1 / probe 2 | 06:15:58Z -> 06:16:59Z / 06:19:38Z | **61 / 220** |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:17Z | **159** |
| LANDED -> this row filed | 06:15:58Z -> 06:22:17Z | **379** |
| READY->squash (bound, READY >= freeze) | 05:50:19Z -> 06:11:49Z | **1290** |
| READY->LANDED (bound, READY >= freeze) | 05:50:19Z -> 06:15:58Z | **1539** |
| first squash -> this commit | 06:11:14Z -> 06:11:49Z | **35** |
| previous squash (git20) -> this commit | 06:11:47Z -> 06:11:49Z | **2** |
| this commit -> next squash (git27) | 06:11:49Z -> 06:11:51Z | **2** |
| first squash -> last squash | 06:11:14Z -> 06:11:55Z | **41** |

READY->squash is 1290 / 1539 = 83.8% of the P-floored bound; squash->flip is 249 / 1539 = 16.2%. Filed->squash is 1664 / 1913 = 87.0% of filed->done; squash->flip is 249 / 1913 = 13.0%. The predecessor on this seat (wave263 subject, a different row) read filed->commit 2498 s / 2960 s = 84.4% and commit->done 462 s / 2960 s = 15.6% (`studies/git13-wave263-landing-1212.md:66-70`); this cycle (1913 s, 87/13) sits in the same family, with the flip leg (249 s vs 462 s) tighter because the subject landed 14th in a 41 s sweep rather than alone. The position data explain the family better than any proportion: 1290 s of the 1290 s queue leg is wait for the sweep to start, the subject lands +35 s into a 41 s sweep, and the flip leg is an ordered 203–252 s sweep, not a per-row delay.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob for `studies/git13-wave263-landing-1212.md`** (`59c5dd6c86d09eada2b4e03cf56c8a617667c5c8` both sides) and the squash is an ancestor of HEAD, `origin/main` and local `main` (all `a987ceb` this freeze). No later commit touches that file. The builder side stays NIC: no builder commit, no origin READY ref, and no READY sha quoted (E5, E7, E8).

2. **The landed change is the wave263 study itself, one new file +202/-0.** Diff touches only `studies/git13-wave263-landing-1212.md`; no code, no rule text. Its content audits the wave263 cohort (22 seats, 16 pre-filing stamps) — this cycle's audit target is a study of a landing, and its chain legs are the ones graded here (E11).

3. **READY->LANDED is a bound, not a point, and no fixed split survives.** With no READY second relayed, the honest statement is `0 s < READY->LANDED <= 1539 s` (READY no earlier than the payload wall freeze 05:50:19Z, tier P) or `<= 1913 s` (from filing alone, tier D). The git-anchored squash splits the bound into freeze->squash 1290 s + squash->flip 249 s (84/16). Against the subject's own prior cycle (2498 s / 462 s, 84/16) and the git21 seat (1091 s, 77/23) and git22 seat (bound `<= 1909 s`, 1315/252), totals swing 3x and the split tracks pass position: this READY waited 1290 s for a 17-squash sweep that then ran in 41 s of git time, and the hub flips swept in the same order at +203 to +252 s per seat. Report pass-start wait and sweep position per row; a proportion quoted without them is not evidence (E4, E6, E11).

4. **The READY-sha defect persists in its fourth form on this seat.** The wave263 payload READY line (`:202`) names branch `burst/t_261213054405ecf41d` and defers the builder sha to the row note; the allocation quotes no READY sha at all this cycle (contrast git21 in the same brief, which quotes `ed529710291c`). The freeze HEAD `068963b` (05:46:54Z) is a Feed commit not containing the study file. Naming without retaining buys nothing in-clone; retaining the ref/object for one extra cycle costs one ref and closes the only leg that has now gone NIC four cycles on this seat (E4, E8).

5. **The lander sweep around the subject is seventeen squashes in 41 s, subject 14th, hub order identical.** First-parent git times run git42 06:11:14Z … git13 06:11:49Z … git22 06:11:55Z; the brief's hub dones 06:14:37Z … git13 06:15:58Z … 06:16:07Z sort to the same seat order. Immediate neighbours agree in both clocks (git20 -2 s git / -3 s hub; git27 +2 s / +3 s). Squash->hub is 203–252 s across the 17 — a recording sweep behind the commits, not seventeen independent delays (E11).

6. **First-try is the same weaker bounded negative; the interior legs are quoted for no seat this cycle.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:110-119` holding on a post-READY FIX); but with no builder commit in clone, a builder-side FIX round before the squash cannot be excluded here. Unlike the [fill1l] line (git21), this allocation quotes no BURST-404 or mirror seconds for any of the seventeen seats, so filed->READY interior (claim/mirror/SEEN/build) is NIC for all of them: `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, the same mechanism recorded in wave251, wave256, wave259 and wave263 (E2, E3, E8).

7. **Zero->refill: both probe legs are tight this cycle.** LANDED 06:15:58Z -> probe OPEN=0 at +61 s and +220 s -> this fill17 row filed at +379 s (159 s after probe 2). The prior cycles on this seat recorded flip->probe1 104 s -> 268 s -> 61 s and probe2->filing 181 s -> 170 s -> 159 s across waves (`studies/git13-wave263-landing-1212.md:68`); this cycle adds 61 s and 159 s. Probe2->filing now reads 181 / 170 / 159 s across three cycles while flip->probe1 ranges 61–268 s: pooling hides which half moved (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — retain the READY-tip object until the audit cycle finishes, not only name its sha (and quote it on every allocation line).** Four cycles running, this seat's builder equivalence has stayed NIC: wave259 deferred the sha to the row note, wave263's brief relayed a stamp that was refuted by decode (2775 s pre-filing), and this cycle the allocation quotes no READY second and no READY sha at all. Naming without retaining buys nothing in-clone; keeping the ref/object for one extra cycle costs one ref and closes the only leg that has now gone NIC four cycles on this seat (E4, E8). | 5 | 5 | 5 | 5 | 2 | **22** |
| 2 | **Measure pass-start wait and within-pass position per row; retire any fixed READY->LANDED split.** Bounds on this seat now read 82/18, 84/16, 87/13 and 77/23 while totals swing 1091–2498 s. This cycle 1290 s of the 1290 s queue leg is wait for the sweep to start, the subject is +35 s into a 41 s sweep, and squash->hub is a 203–252 s ordered recording sweep (E4, E11, F3). | 4 | 5 | 5 | 4 | 3 | **21** |
| 3 | **Quote every interior leg in every allocation, not only on one seat.** This cycle git21's allocation names BURST404 and mirror seconds (the only [fill1l] line); the other sixteen fill17 lines name none, so filed->READY interior is NIC for all of them. One parenthetical per row closes two legs at zero build cost; the pulse leg needs the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, F6). | 3 | 4 | 5 | 5 | 2 | **19** |
| 4 | **Attack the mirror->READY leg when it dominates, and price its interior before prescribing.** On the validating-stamp seats (wave263: 6 of 22), mirror->READY is the largest single leg; on this seat filed->squash 1664 s contains claim/mirror/SEEN/build/READY unsplittable in this clone. Whether that span is builder work, checker queue or both is NIC in-clone; measure builder-vs-checker sub-legs per row, then fix the one that dominates (E2, E3, derived intervals). | 4 | 5 | 4 | 3 | 4 | **20** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs, separately.** Three cycles on this seat: flip->probe1 104 s -> 268 s -> 61 s, probe2->filing 181 s -> 170 s -> 159 s, flip->filing 433 s -> 488 s -> 379 s. The filing leg is consistently tight (~3 min) while detection swings 4x — pooling hides which half moved (E10, F7). | 3 | 5 | 4 | 4 | 2 | **18** |

**Winner: lesson 1 first — retain the READY-tip object.** It leads outright (22/25) and is the one leg that has now gone NIC for a fourth consecutive cycle on this seat despite the naming fix being adopted three cycles ago, at the cost of one retained ref. Lesson 2 retires a just-broken assumption (any fixed split); lesson 1 closes a just-demonstrated, still-open evidence hole.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git13 subject `t_261213054405ecf41d` done 06:15:58Z [fill22c]; sweep 06:14:37Z–06:16:07Z, seventeen flips; probes 06:16:59Z + 06:19:38Z OPEN=0; scoped landed >=1306 (cycle266) | 2026-12-13 | data (0d) | E2, E4, E6, E10, E11 |
| S2 | Landing squash `d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b` (author/committer stamps, parent `752f521`, diff, blob id, `merge-base --is-ancestor` vs HEAD and both mains, `cat-file`/`rev-parse` negatives for the freeze HEAD and builder ref, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, E8, F1 |
| S3 | Landed payload itself, `studies/git13-wave263-landing-1212.md` (freeze/READY line `:202`, CHECK freeze `:160,196`, predecessor legs `:66-70`) | 2026-12-13 | tool (0d) | E4, E9, E10, F2, F4, F7 |
| S4 | First-parent neighbours in the same sweep: previous `752f521` (git20, 06:11:47Z), next `f97f4b4` (git27, 06:11:51Z), sweep first `ab27b9c` (git42, 06:11:14Z), sweep last `18ed46c` (git22, 06:11:55Z); the other fifteen fill17 squash times read from the same first-parent run | 2026-12-13 | tool/git (0d) | E11, F3, F5 |
| S5 | `superleader/land_gate.py:110-119` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E10; F5 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git13-wave263-landing-1212.md` predecessor legs and probe series (2026-12-13) | 2026-12-13 | tool (0d) | Method template; F7 |
| S10 | `datetime` stdlib — leg decomposition, sweep-position and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per the brief.

## FILES

studies/git13-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave266b-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213054405ecf41d --oneline` (1 line: the squash); `git rev-parse d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b:studies/git13-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git13-wave263-landing-1212.md`; `git merge-base --is-ancestor d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b HEAD`, `--is-ancestor d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b origin/main` and `--is-ancestor d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b main` (exit 0); `git cat-file -t 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` resolves as a commit but `git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git13-wave263-landing-1212.md` is fatal (path not in that commit, E8); `git rev-parse origin/burst/t_261213054405ecf41d` is fatal (builder ref absent, E8)

## CHECK output (measured this session; final numbers restated in READY)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave266b-landing-1212.md
37

$ python3 tools/study_freshness_check.py studies/git13-wave266b-landing-1212.md
studies/git13-wave266b-landing-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --oneline --grep=t_261213054405ecf41d
d9b4414 SL-GOAL study git13-wave263-landing-1212 [fill22c] (burst agent git13, row t_261213054405ecf41d)
# exactly one commit names the subject row -> no FIX round in evidence (E10)

$ git rev-parse d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b:studies/git13-wave263-landing-1212.md ; git rev-parse HEAD:studies/git13-wave263-landing-1212.md
59c5dd6c86d09eada2b4e03cf56c8a617667c5c8
59c5dd6c86d09eada2b4e03cf56c8a617667c5c8
# landed blob == HEAD blob (E7); merge-base --is-ancestor exit 0

$ git merge-base --is-ancestor d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b HEAD; echo "HEAD exit=$?"
HEAD exit=0
$ git merge-base --is-ancestor d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b origin/main; echo "origin/main exit=$?"
origin/main exit=0
$ git merge-base --is-ancestor d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b main; echo "main exit=$?"
main exit=0

$ git cat-file -t 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a
commit
# resolves as a Feed commit (committer 2026-12-13T05:46:54Z) not containing the subject file (E8)

$ git rev-parse 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a:studies/git13-wave263-landing-1212.md
fatal: path 'studies/git13-wave263-landing-1212.md' exists on disk, but not in '068963b12fe7532eb4bdc3562a96d94d7c5e1f6a'
# exit 128: the payload READY sha is the freeze HEAD, not a commit containing the study (E8)

$ git rev-parse origin/burst/t_261213054405ecf41d
fatal: ambiguous argument 'origin/burst/t_261213054405ecf41d': unknown revision or path not in the working tree.
# exit 128: builder ref absent in clone (E8)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 98.30s (0:01:38)
# exit 0 (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213062217d0f064`; first commit adding this file alone is recorded on the row note after the commit that adds this file (one file added; pre-existing `opencode.json` harness edit left uncommitted and unstaged). Subject landed sha `d9b4414f8c7586529ddaa0353fa6cdfee9d77f8b` (git-measured, ancestor of HEAD and of both mains, blob-equal). CHECK output on this file: brief CHECK 37 >= 5 required; freshness exit 0, dated=17, no STALE line; full suite 5093 passed, 4 skipped, 312 xfailed in 98.30s (0:01:38) (exit 0, checker sub-agent run). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
