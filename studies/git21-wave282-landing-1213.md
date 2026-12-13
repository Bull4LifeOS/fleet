# git21 wave282 landing 1213: audited row t_26121309191773bf97 done 09:57:52Z — fill19f replacement study for seat zeroed by the 09:55-09:57Z landing wave

Study date: 2026-12-13

Slug: `git21-wave282-landing-1213` · Seat: git21 · Allocation row: `t_2612131007377ea1ea` (SL-GOAL fill19f, cycle282 replacement; filed 2026-12-13T10:07:37Z by row-id decode) · Subject row: `t_26121309191773bf97` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:17Z by row-id decode; its deliverable was `studies/git21-wave279b-landing-1213.md`, itself an audit of subject `t_261213071742255f4f`; hub done 2026-12-13T09:57:52Z per this row's allocation) · Landed squash: `4cf2b4fc372d3d1156b2389f54bf623e815467fc` (git-measured this run; parent `b06ae75`, the git24 fill19c squash; 1 file +186/-0; blob `c6d24434d0d7665c594574a82f475f49b9b3c54f` == HEAD == `origin/main`; ancestor of both).

FILES: studies/git21-wave282-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave282-landing-1213.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave282-landing-1213.md` -> 0 lines;
`git log --all --oneline -- 'studies/*wave282*'` -> 0 lines (no seat has landed any wave282 slug in this clone yet).
No row landed this slug first, so this file is written. (The three sibling wave282 slugs for git22/git24/git27 are different files; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave279b-landing-1213.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave282-landing-1213.md` auditing seat git21's just-landed row `t_26121309191773bf97` (done 09:57:52Z, the second of four seats zeroed by the 09:55-09:57Z landing wave; hub dones 09:57:50Z/09:57:52Z/09:57:55Z/09:57:57Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat predecessors `studies/git21-wave279b-landing-1213.md` (the landed payload, 2026-12-13) and `studies/git21-wave269-landing-1213.md` (2026-12-13). What is new measured this cycle against those predecessors' open legs: (1) the subject row is now git21's *own* fill19d replacement row, so the chain closes one more leg at tier M — the SEEN pytest line is recoverable from the payload's own CHECK output (`5093 passed, 4 skipped, 312 xfailed`, freeze 09:41:16Z), which was NIC for fill19d's subject; (2) the READY-sha defect is measured directly on its author's own row and is now in its **sixth** consecutive form on this seat: the sha named in the payload's READY line (`54a9644`, 09:31:32Z) is a retained object (ancestor of the squash, of HEAD and of `origin/main`), yet it does not contain the file, is 584 s before the row's own checks, and was already 14 commits behind `origin/main` at the checks freeze — so the payload's own "`== origin/main` at measurement" note was fetch-time true and freeze-time false; (3) the wave is the smallest ordered sweep yet measured on this seat: exactly 4 squashes 2-3 s apart (09:55:37Z-09:55:43Z) after a 858 s quiet gap behind the 16-squash fill19c/d wave, hub flips 2-3 s apart in the same order (09:57:50Z-09:57:57Z), squash->hub near-constant 133-134 s — versus 215-252 s at 30-row scale and 143-158 s at 5-row scale.

- **DATA:** Measured 2026-12-13 in this worktree at freeze HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` this freeze; `date -u` 2026-12-13T10:52:16Z wall). Git: landed squash `4cf2b4f` (author == committer B4L Fleet, 2026-12-13T04:55:39-05:00 = 2026-12-13T09:55:39Z; parent `b06ae75`, the git24 fill19c squash at 09:55:37Z; 1 file +186/-0; blob `c6d24434` == HEAD == `origin/main`; `git merge-base --is-ancestor` vs HEAD and `origin/main` exit 0; `git log --all --grep=t_26121309191773bf97` = exactly that 1 commit; no `refs/*burst*t_26121309191773bf97*` ref in this clone). Named READY sha from the payload's READY line (payload :182): `54a964446865cf0a7ba4823a8cdfa460013de2ac` (commit time 2026-12-13T09:31:32Z; valid commit object; ancestor of the squash, of HEAD and of `origin/main`; `git ls-tree 54a9644 studies/git21-wave279b-landing-1213.md` empty — the file is absent from that commit; `git rev-list --count 54a9644..fd5af9b` = 14 at 09:41:15Z, 16 by `fdf552f` at 09:41:19Z). Wave commits (git-measured, same main line): parent of the wave `fdf552f` (git30 fill19d squash, last of the 16-squash fill19c/d wave 09:40:36Z-09:41:19Z); `b06ae75` (git24, subject `t_2612130914321f948f`) 09:55:37Z; subject `4cf2b4f` 09:55:39Z; `7793766` (git22, subject `t_26121309191901ac7c`) 09:55:41Z; `c1d3673` (git27, subject `t_26121309143391a00c`) 09:55:43Z; no commit on `origin/main` after `c1d3673` at this freeze. Inter-wave leader work visible on a different branch: `774a02e` "kit for 0 slug(s)" on `refs/remotes/origin/kit` at 10:02:03Z (not on main). Brief relays (tier B): hub dones 09:57:50Z/09:57:52Z/09:57:55Z/09:57:57Z for git24/git21/git22/git27; intent line "The lander swept READY rows (09:57:50-09:57:57Z), zeroing four seats"; steady state 20 claimed BURST-404 (all mirror-pending, 0 conversions this cycle), 31 todo, 0 blocked git, 0 zero before this filing, 4 landings since 09:57 (git21/22/24/27). No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted for this row, so those legs stay NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob equality squash/HEAD/origin, single-commit negative for FIX, origin-ref and READY-sha-object checks, rev-list staleness of the READY sha vs main); (3) price the whole 4-squash wave against its parent wave and the quiet gap; (4) decode both row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED latency bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_26121309191773bf97` — the SL-GOAL fill19d replacement row whose deliverable was the wave279b landing study `studies/git21-wave279b-landing-1213.md` — was flipped done on the hub at 2026-12-13T09:57:52Z, the second of four seats zeroed by the 09:55-09:57Z landing wave (dones 09:57:50Z-09:57:57Z). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `4cf2b4f`, ancestor of HEAD and of `origin/main`, blob-equal to both). READY->LANDED is **not a point value for this row**: the payload's READY line names `54a9644` (09:31:32Z) — a commit that does not contain the study file, is 584 s before the row's own CHECK freeze (09:41:16Z), and was already 14 commits behind `origin/main` at that freeze — so it cannot be the real READY instant. Taken at face value the named sha gives 1580 s (1447 s queue + 133 s squash->hub, 91.6/8.4); bounded honestly, real READY lies in [09:41:16, 09:55:39) and READY->LANDED in **(133, 996]** s. First-try is a bounded negative at row level (one commit names the row id, no FIX in the chain) and the payload itself landed a green first-try suite (5093 passed). The lander landed exactly four squashes in one 6-second pass (09:55:37Z-09:55:43Z, 2-3 s apart) after a 858 s quiet gap behind the 16-squash fill19c/d wave, with hub flips 2-3 s apart in the same order and a near-constant 133-134 s squash->hub lag — the ordered recording-sweep shape again, at 4-row scale.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:19:17Z (D, row-id decode `t_26121309191773bf97`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row (NIC); ordering only — the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7)
- SEEN pytest line: 2026-12-13T09:41:16Z (M, recovered from the landed payload's own CHECK output freeze; suite `5093 passed, 4 skipped, 312 xfailed`) — the lower bound for the real READY
- READY sha named in the landed payload (its READY line :182): branch `burst/t_26121309191773bf97` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac`, commit time 2026-12-13T09:31:32Z (M) — defective: file absent from that commit (`git ls-tree` empty), 584 s before the SEEN freeze, and 14 commits behind `origin/main` at the freeze (`54a9644..fd5af9b` = 14 at 09:41:15Z; 16 by `fdf552f` at 09:41:19Z)
- Landed squash commit `4cf2b4f`: 2026-12-13T09:55:39Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:57:52Z (B)
- Wave (this cycle's landing pass): parent of the wave `fdf552f` (git30 fill19d squash) 09:41:19Z → 858 s quiet gap → `b06ae75` (git24, hub done 09:57:50Z) 09:55:37Z → subject `4cf2b4f` (hub done 09:57:52Z) 09:55:39Z → `7793766` (git22, hub done 09:57:55Z) 09:55:41Z → `c1d3673` (git27, hub done 09:57:57Z) 09:55:43Z; no commit on `origin/main` after `c1d3673` at this freeze
- Inter-wave leader work (different branch, not on main): `774a02e` "kit for 0 slug(s)" on `refs/remotes/origin/kit`, 2026-12-13T10:02:03Z (M)
- This study row filed: 2026-12-13T10:07:37Z (D, row-id decode `t_2612131007377ea1ea`)
- This worktree freeze HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` this freeze); wall freeze by `date -u` 2026-12-13T10:52:16Z

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:19:17Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; `notes_of` (`burst/supervisor.py:102-106`) drops `at`, the standing reason (S7) |
| E4 | SEEN pytest line | 2026-12-13T09:41:16Z, suite `5093 passed, 4 skipped, 312 xfailed`, recovered from the landed payload's own CHECK output freeze (payload :151, :176) | M | The checks passed by this instant on this row's deliverable — one full leg at tier M that fill19d could only tier NIC | The hub SEEN note's own text; the claim/mirror/pulse legs |
| E5 | READY at/by/sha | payload names `54a964446865cf0a7ba4823a8cdfa460013de2ac` (commit time 09:31:32Z, M) — valid commit, ancestor of the squash, of HEAD and of `origin/main`, but `git ls-tree 54a9644 studies/git21-wave279b-landing-1213.md` is empty (file absent), the sha is 584 s before the SEEN freeze 09:41:16Z, and `origin/main` was already 14 commits past it at the freeze (rev-list `54a9644..fd5af9b` = 14 at 09:41:15Z; 16 by `fdf552f` 09:41:19Z); no `refs/*burst*t_26121309191773bf97*` ref survives in this clone | M + B | The named sha's commit time (09:31:32Z), its retention in history, and that the payload's author wrote it into the READY line | That 09:31:32Z is the real READY instant — it predates the checks by 584 s and its own "`== origin/main` at measurement" note was fetch-time true, freeze-time false; builder-tip equivalence stays NIC (6th consecutive cycle on this seat) |
| E6 | Landed squash commit `4cf2b4f` | 2026-12-13T09:55:39Z; parent `b06ae75` (git24 squash, 09:55:37Z); 1 file +186/-0; blob `c6d24434` == HEAD == `origin/main` | M | The content `origin/main` carries; ancestor of HEAD and of `origin/main`; `git log --all -- <path>` = the squash only | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T09:57:52Z | B | Flip instant; commit->flip 133 s (derived M+B); READY->LANDED is (133, 996] s under the honest bound (real READY in [09:41:16, 09:55:39)) and 1580 s if the named (defective) sha is taken at face value | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121309191773bf97` = exactly 1 commit; no FIX in the brief chain; the payload itself landed a green first-try suite (E4) | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX) | Builder-level first-try: the stale READY sha (E5) means builder-tip equivalence is NIC, so a builder-side FIX round before the squash cannot be excluded here; the defect has persisted 6 cycles |
| E9 | Sweep position (this wave) | parent `fdf552f` 09:41:19Z (last of the 16-squash fill19c/d wave 09:40:36Z-09:41:19Z) → 858 s quiet → `b06ae75` (git24) 09:55:37Z → subject `4cf2b4f` 09:55:39Z (2nd of 4, +2 s) → `7793766` (git22) 09:55:41Z → `c1d3673` (git27) 09:55:43Z; hub flips 09:57:50Z / 09:57:52Z (subject) / 09:57:55Z / 09:57:57Z (same order, span 7 s); squash->hub per seat 133 / 133 / 134 / 134 s; wave order (git24, git21, git22, git27) is not filing order (09:14:32, 09:19:17, 09:19:01, 09:14:33) | M + B | One lander pass landed exactly four rows: commits 6 s apart, flips 7 s apart in the same order, squash->hub near-constant — a recording sweep behind the commits, not four independent delays | Any per-row speed ranking (within-wave offsets are pass order, not builder or lander speed); why the wave's internal order is what it is (likely push order — NIC, no READY instants) |
| E10 | Zero->refill | dones 09:57:50Z-09:57:57Z zeroing four seats (B); leader kit-branch commit `774a02e` "kit for 0 slug(s)" 10:02:03Z (M, on `origin/kit`, not on main); this row filed 10:07:37Z (D) | B + M + D | Seat zeroed; the inter-wave leader work landed at +251 s after the subject flip; the refill row filed +585 s after the flip | Leader intent; the other three seats' refill rows (out of scope) |
| E11 | Payload self-reference | The landed file is the wave279b study: it audits subject `t_261213071742255f4f`, records its own CHECK freeze 09:41:16Z, its READY line naming `54a9644` (:182), and its own E5 defect record (a sha 36 min 53 s stale vs those checks); unchanged since landing (blob `c6d24434` on squash, HEAD and `origin/main`) | M | This cycle audits the replacement row itself, two audit hops from the original landing study (wave269 → wave279b → this row); the payload's READY line is where this cycle's READY sha comes from, and that line is the defect's 6th occurrence on this seat | Whether the wave279b lessons were acted on (scored in lessons: lesson 1 still open — the sha was named again, the object was retained, and it was still the wrong instant) |

## Derived intervals (stdlib `datetime` from E1-E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> READY (named sha, defective) | 09:19:17Z -> 09:31:32Z | **735** |
| filed -> SEEN freeze (checks) | 09:19:17Z -> 09:41:16Z | **1319** |
| READY (named sha) -> SEEN freeze (stale gap) | 09:31:32Z -> 09:41:16Z | **584** |
| READY (named sha) -> landed squash | 09:31:32Z -> 09:55:39Z | **1447** |
| READY (named sha) -> LANDED (face value) | 09:31:32Z -> 09:57:52Z | **1580** |
| SEEN freeze -> landed squash | 09:41:16Z -> 09:55:39Z | **863** |
| SEEN freeze -> LANDED | 09:41:16Z -> 09:57:52Z | **996** |
| landed squash -> hub LANDED | 09:55:39Z -> 09:57:52Z | **133** |
| filed -> landed squash | 09:19:17Z -> 09:55:39Z | **2182** |
| filed -> LANDED (total) | 09:19:17Z -> 09:57:52Z | **2315** |
| READY->LANDED (honest bound) | real READY in [09:41:16, 09:55:39) -> 09:57:52Z | **(133, 996]** |
| quiet gap: prev wave last squash -> this wave first squash | 09:41:19Z -> 09:55:37Z | **858** |
| wave squash offsets (git24 -> git21 / git21 -> git22 / git22 -> git27) | 09:55:37Z / 09:55:39Z / 09:55:41Z bases | **2 / 2 / 2** |
| wave hub-flip offsets (git24 -> git21 / git21 -> git22 / git22 -> git27) | 09:57:50Z / 09:57:52Z / 09:57:55Z bases | **2 / 3 / 2** |
| wave squash span / flip span (first -> last) | 09:55:37Z -> 09:55:43Z / 09:57:50Z -> 09:57:57Z | **6 / 7** |
| squash->hub per seat (git24 / git21 / git22 / git27) | 09:55:37Z, 09:55:39Z, 09:55:41Z, 09:55:43Z bases | **133 / 133 / 134 / 134** |
| LANDED -> leader kit commit / LANDED -> this row filed | 09:57:52Z -> 10:02:03Z / 10:07:37Z | **251 / 585** |

READY->squash is 1447 / 1580 = 91.6% of the named-sha READY->LANDED and squash->hub is 133 / 1580 = 8.4% — but that split is an artefact of the stale sha (09:31:32Z, before the checks). Under the honest bound (real READY in [09:41:16, 09:55:39)) the split is at most 863 / 996 = 86.6% and at least 0 / 133 — i.e. the queue leg still dominates but the 91.6/8.4 figure is not evidence of anything. filed->READY (named sha) is 735 / 2315 = 31.7% of filed->LANDED; filed->SEEN freeze is 1319 / 2315 = 57.0%. The face value (1580 s) exceeds the honest upper bound (996 s) by exactly the stale gap, 584 s.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob == `origin/main` blob for `studies/git21-wave279b-landing-1213.md`** (`c6d24434d0d7665c594574a82f475f49b9b3c54f` all three sides) and `4cf2b4f` is an ancestor of HEAD and of `origin/main`. No later commit touches that file (`git log --all -- <path>` = the squash only). The builder side stays NIC: no builder commit, no origin READY ref, and the payload-named READY sha `54a9644` is a commit that does not contain the study file (E5, E6, E8).

2. **The landed change is the wave279b study itself, one new file +186/-0.** Diff touches only `studies/git21-wave279b-landing-1213.md`; no code, no rule text. Its content audits subject `t_261213071742255f4f` — this cycle audits the replacement row, so the audit target is a study of a study of a landing (E11). The payload is unchanged since landing (blob-equal on all three sides).

3. **READY->LANDED is not a point value for this row, and the named sha makes it worse, not better.** The payload's READY line names `54a9644` (09:31:32Z), recoverable at tier M — but that sha is a commit that (a) does not contain the study file, (b) is 584 s before the row's own CHECK freeze (09:41:16Z), and (c) was 14 commits behind `origin/main` at that freeze. Taken at face value it gives 1580 s (1447 + 133, 91.6/8.4); bounded honestly, real READY lies in [09:41:16, 09:55:39) and READY->LANDED in (133, 996] s. Naming the sha without capturing it after the checks and checking it against `origin/main` buys no measurement (E5, E7, F3).

4. **The READY-sha defect is now in its sixth form on this seat — and this cycle it is self-measured on its own author's row.** wave251/256/259: sha named, object absent, no origin ref. wave262/266b/269/fill19d: sha named, object present but stale vs the checks (36 min 53 s on wave269; 584 s here), file absent. New this cycle: the object is retained in history (ancestor of the squash, of HEAD and of `origin/main`) and the payload's own note claims "`== origin/main` at measurement" — yet at the freeze instant `origin/main` was already 14 commits past it (the 09:40-09:41Z fill19c/d wave of 16 squashes had rolled over it), so the note was fetch-time true and freeze-time false. Retention and a stale equality note together still leave the leg unmeasurable (E5, E8, F1, F2).

5. **The lander landed this row in one 6-second pass of exactly four squashes.** `fdf552f` (git30, last of the 16-squash fill19c/d wave) 09:41:19Z → 858 s quiet → `b06ae75` (git24) 09:55:37Z → subject `4cf2b4f` 09:55:39Z (2nd, +2 s) → `7793766` (git22) 09:55:41Z → `c1d3673` (git27) 09:55:43Z; hub flips 09:57:50Z / 09:57:52Z / 09:57:55Z / 09:57:57Z in the same order (span 7 s); squash->hub 133 / 133 / 134 / 134 s. Same ordered-recording-sweep shape as the wave262 17-squash, the 16-squash fill19c/d wave and the fill19d 30-squash sweeps, now at 4-row scale — and the per-seat squash->hub lag is the smallest yet measured on this seat (133-134 s vs 143-158 s at 5 rows and 215-252 s at 30 rows), a size-ordered trend across three measured waves, not a law. Within-sweep offsets are pass order, not speed (E9).

6. **First-try is the same weaker bounded negative, now with one more green leg.** Exactly one commit carries the row id in this clone (the squash) and the brief chain names no FIX note, so no FIX round after READY at hub level (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). The payload landed a green first-try suite itself (E4), so the row's own checks never failed in the landed artifact; with no builder commit in clone and a READY sha that predates the checks, a builder-side FIX round before the squash still cannot be excluded, and the "first-try" claim rests on the same evidence hole that has now gone NIC six cycles on this seat (E5, E8).

7. **Zero->refill is slower this cycle, and the replacement row itself was swept.** LANDED 09:57:52Z → leader kit-branch commit at +251 s (10:02:03Z, on `origin/kit`, not on main) → this fill19f row filed at +585 s (10:07:37Z) — versus +215 s for the fill19d refill after the 09:11 sweep. The wave zeroed exactly four seats (git21/git22 fill19d, git24/git27 fill19c), and the four subject rows span two filing cohorts (09:14:32Z/09:14:33Z and 09:19:01Z/09:19:17Z), so the lander's pass was not restricted to one fill (E9, E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **The READY line must name a commit that contains the deliverable and postdates the checks, and must be diffed against `origin/main` at the freeze; retention alone is proven insufficient.** This cycle the object WAS retained (`54a9644` is an ancestor of the squash, of HEAD and of `origin/main`) and the READY line still fails: the file is absent from it, it is 584 s before the row's own checks, and `origin/main` had rolled 14 commits past the payload's "`== origin/main`" note by the freeze — the sixth consecutive NIC cycle of this leg on this seat. The capture rule needs all three (contains-file check `git ls-tree`, postdates-checks check, `git rev-list --count <sha>..origin/main` = 0) or READY->LANDED stays unmeasurable (E5, E7, F1, F2). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Report READY->LANDED as a bound when the READY sha is defective, never as a point value.** The named sha gives 1580 s (91.6/8.4) but the honest bound is (133, 996] s, and the two disagree by exactly the stale gap, 584 s — the face value cannot be smaller than the true value minus 584 s. A point value quoted from a stale sha is a false measurement; the bound plus the defect note is the honest form (E5, E7, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Price sweep position before comparing seats, and quote the commit window separately from the hub flip window.** This cycle's brief names "09:57:50-09:57:57Z" (the flip window); the commits span 09:55:37Z-09:55:43Z and squash->hub is a near-constant 133-134 s. Report each row's offset within its landing pass alongside READY->LANDED, and keep the squash->hub lag trend (4-row 133-134 s vs 5-row 143-158 s vs 30-row 215-252 s) as a hypothesis to re-measure, or sweep waves will manufacture fake speed rankings from pass order (E9, F4, F5). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Carry the SEEN leg in the payload's own CHECK output and keep every unquoted interior leg NIC-labelled.** This cycle the SEEN line is tier M (payload CHECK freeze 09:41:16Z, suite 5093 passed) — a leg that was NIC for fill19d's subject — while claim/BURST-404, mirror and pulse still have no seconds in this clone (`notes_of` drops `at`). One parenthetical per row closes legs at zero build cost; the pulse leg needs the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, E4, F6). | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Track the zero->refill leg across waves, both halves, separately.** This cycle: flip → leader kit-branch commit 251 s → refill filed 585 s; the previous cycle's refill was 215 s. Detection-to-filing more than doubled while the wave was the smallest yet (4 rows) — pooling hides which half moved, and the replacement row itself being swept by the next wave is the steady state to plan for, not an exception (E9, E10, F7). | 3 | 5 | 4 | 4 | 3 | **19** |

**Winner: lesson 1 first — the READY line must name a commit that contains the deliverable and postdates the checks, diffed against `origin/main` at the freeze.** It leads on G/M/D/C and closes the only leg that has now gone NIC six consecutive cycles on this seat; this cycle also proves the retention-only fix insufficient, which is why it outranks lesson 2's reporting form (rank 2) and lesson 3's confound control (rank 3, tied on total, behind on G).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19f brief allocation: git21 subject `t_26121309191773bf97` done 09:57:52Z (landing study fill19d); sibling dones 09:57:50Z/09:57:55Z/09:57:57Z; intent "zeroing four seats"; steady state 20 BURST-404 mirror-pending / 31 todo / 0 blocked / 4 landings since 09:57 | 2026-12-13 | data (0d) | E7, E9, E10 |
| S2 | Landing squash `4cf2b4fc372d3d1156b2389f54bf623e815467fc` (author/committer stamps, parent `b06ae75`, diff, blob id, `merge-base --is-ancestor` vs HEAD and `origin/main`, single-commit grep, origin-ref negative, this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave279b-landing-1213.md` (READY line :182 naming `54a9644`, CHECK freeze :151, suite line :176, its own E5 defect record, blob `c6d24434`) | 2026-12-13 | tool (0d) | E4, E5, E11, F2, F3 |
| S4 | Named READY sha `54a964446865cf0a7ba4823a8cdfa460013de2ac` (commit time 09:31:32Z; `git cat-file -t`, `git ls-tree` empty, `merge-base --is-ancestor` vs squash/HEAD/`origin/main`, `rev-list --count` = 14 to `fd5af9b`, this clone) | 2026-12-13 | tool/git (0d) | E5, F1, F2, F3 |
| S5 | This wave's sweep: `fdf552f` (git30, 09:41:19Z, last of the 16-squash fill19c/d wave 09:40:36Z-09:41:19Z), `b06ae75` 09:55:37Z, `7793766` 09:55:41Z, `c1d3673` 09:55:43Z; no commit on `origin/main` after `c1d3673` at this freeze | 2026-12-13 | tool/git + data (0d) | E9, F4, F5 |
| S6 | `774a02e` "kit for 0 slug(s)" on `refs/remotes/origin/kit`, 10:02:03Z — inter-wave leader work, not on main at this freeze | 2026-12-13 | tool/git (0d) | E10, F7 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 4 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:145-149` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S10 | `studies/git21-wave269-landing-1213.md` — same-seat predecessor (5-squash sweep 143-158 s; the ready-sha defect record this row continues) | 2026-12-13 | tool (0d) | Method template, F1, F5 |
| S11 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave282-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave282-landing-1213.md` → floor >= 5 (Done-when 1 carries >=5 dated sources)
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave282-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121309191773bf97 --oneline` (1 line: the squash); `git rev-parse 4cf2b4f:studies/git21-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git21-wave279b-landing-1213.md` == `git rev-parse origin/main:studies/git21-wave279b-landing-1213.md` (`c6d24434` all three); `git merge-base --is-ancestor 4cf2b4f HEAD` and `... origin/main` (exit 0); `git ls-tree 54a9644 studies/git21-wave279b-landing-1213.md` -> empty (READY sha does not contain the study file, E5); `git rev-list --count 54a9644..fd5af9b` = 14 (E5); `git log --all --oneline -- studies/git21-wave279b-landing-1213.md` = 1 commit (the squash)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T10:54:44Z for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave282-landing-1213.md
35
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git21-wave282-landing-1213.md
studies/git21-wave282-landing-1213.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE lines

$ git log --all --grep=t_26121309191773bf97 --oneline
4cf2b4f SL-GOAL study git21-wave279b-landing-1213 [fill19d] (burst agent git21, row t_26121309191773bf97)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 4cf2b4f:studies/git21-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git21-wave279b-landing-1213.md ; git rev-parse origin/main:studies/git21-wave279b-landing-1213.md
c6d24434d0d7665c594574a82f475f49b9b3c54f
c6d24434d0d7665c594574a82f475f49b9b3c54f
c6d24434d0d7665c594574a82f475f49b9b3c54f
# PASS-EQUIV: landed blob == HEAD blob == origin/main blob (F1); merge-base --is-ancestor HEAD and origin/main both exit 0

$ git ls-tree 54a964446865cf0a7ba4823a8cdfa460013de2ac studies/git21-wave279b-landing-1213.md
# (empty) -> READY sha does not contain the study file (E5)

$ git rev-list --count 54a964446865cf0a7ba4823a8cdfa460013de2ac..fd5af9b
14
# origin/main was already 14 commits past the named READY sha at the checks freeze (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 68.39s (0:01:08)
# suite passes on the final committed state; identical counts on the pre-commit state (72.19s); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612131007377ea1ea` @ the commit of this file (reported in the row's RESULT line; a file's own commit sha cannot appear inside itself). Freeze base `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` == `origin/main` at measurement; `git status` shows only the pre-existing harness-written `opencode.json` modification (present before this row's first edit, outside this row's brief), left unstaged and uncommitted — this row commits its one `studies/` path by explicit path only. Subject landed squash `4cf2b4fc372d3d1156b2389f54bf623e815467fc` (git-measured, ancestor of the freeze base and of `origin/main`, blob-equal to HEAD).

## FILES

studies/git21-wave282-landing-1213.md (new — this file only)