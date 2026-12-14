# git21 wave293 landing 1213: audited row t_261213112346f3bb53 done 12:29:02Z — fill19n replacement study for a seat zeroed by the 12:28Z landing sweep

Study date: 2026-12-13

Slug: `git21-wave293-landing-1213` · Seat: git21 · Allocation row: `t_2612131239143a3108` (SL-GOAL fill19n, cycle293 replacement; filed 2026-12-13T12:39:14Z by row-id decode) · Subject row: `t_261213112346f3bb53` (SL-GOAL fill19i, cycle290 replacement; filed 2026-12-13T11:23:46Z by row-id decode; its deliverable was `studies/git21-wave290-landing-1213.md`, itself an audit of subject `t_2612131007377ea1ea`; hub done 2026-12-13T12:29:02Z per this row's allocation) · Landed squash: `9bf334baf8ed62aad72a3a43b058ef556ac7300a` (git-measured this run; author/committer B4L Fleet, 2026-12-13T07:26:13-05:00 = 2026-12-13T12:26:13Z; parent `044df38`-adjacent pass; 1 file +194/-0; blob `92dabeb8a5d01de8f933d61e820b98f62aaddb96` == HEAD == `origin/main`; ancestor of both).

FILES: studies/git21-wave293-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave293-landing-1213.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave293-landing-1213.md` -> 0 lines;
`git log --all --oneline -- 'studies/*wave293*'` -> 0 lines for this seat (the sibling wave293 slugs for git2/git6/git25/git26/git28/git29 are different files; none exists here).
No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-14): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave290-landing-1213.md:18` and `studies/git21-wave282-landing-1213.md:18`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave293-landing-1213.md` auditing seat git21's just-landed row `t_261213112346f3bb53` (done 12:29:02Z, one of seven seats zeroed by the 12:28-12:29Z landing sweep; brief dones 12:28:43Z-12:29:13Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof, bounded-interval form and scored ranked lessons come from the same-seat predecessors `studies/git21-wave290-landing-1213.md` (the landed payload, 2026-12-13) and `studies/git21-wave282-landing-1213.md` (2026-12-13). What is new measured this cycle against those predecessors' open legs: (1) the subject row is now git21's *own* fill19i replacement row, so the chain closes its fourth audit hop (wave269 -> wave279b -> wave282 -> wave290 -> this row) while the subject itself stays the seat's own work; (2) the READY-sha leg is again unmeasurable in its **eighth** consecutive cycle on this seat: the payload's READY line names the branch only and defers the sha to the hub RESULT line, and the builder-side commit is unrecoverable here (no burst ref, pruned worktree, 1-commit grep) — so READY->LANDED is again a bound, this cycle (169, 1070] s; (3) the sweep is the smallest measured on this seat: 7 squashes in a 31 s commit window against a 30 s flip window, with per-seat squash->flip lag nearly constant at 167-172 s (mean 170.0 s) — the mirror image of the previous wave's strictly-declining 326 -> 181 s at a 204 s commit span; (4) the SEEN leg stays tier M for the third consecutive cycle (recovered from the landed payload's own CHECK freeze at 12:11:12Z, suite 5094 passed), and the filed->SEEN half is 2846 s (filed 11:23:46Z -> checks 12:11:12Z); (5) zero->refill filing half is 612 s (done 12:29:02Z -> this row filed 12:39:14Z), with no in-window leader feed commit for this sweep (NIC), unlike the prior cycle's measurable main-line ack.

- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main` this freeze; `date -u` 2026-12-14T04:31:52Z wall at first measurement). Git: landed squash `9bf334b` (author == committer B4L Fleet, 2026-12-13T07:26:13-05:00 = 2026-12-13T12:26:13Z; 1 file +194/-0; blob `92dabeb8` == HEAD == `origin/main`; `git merge-base --is-ancestor` vs HEAD and `origin/main` exit 0; `git log --all --grep=t_261213112346f3bb53` = exactly that 1 commit; `git log --all --oneline -- studies/git21-wave290-landing-1213.md` = the squash only; no `refs/*burst*t_261213112346f3bb53*` ref in this clone and no worktree gitdir on disk). Named READY leg: the payload's READY line (:194) names branch `burst/t_261213112346f3bb53` only, no sha. Wave commits (git-measured, same main line, this sweep): `044df38` (git2, subject `t_2612131146541e28c4`) 12:25:51Z; `c22ee3e` (git25, `t_261213112351f68851`) 12:25:54Z; `b261191` (git28, `t_261213112355ac6042`) 12:26:03Z; `c9a9870` (git6, `t_2612131131359014d6`) 12:26:08Z; subject `9bf334b` 12:26:13Z; `925602e` (git29, `t_261213104807b515c4`) 12:26:18Z; `ef888a7` (git26, `t_261213104805834b8d`) 12:26:22Z. Brief relays (tier B): hub dones for the seven subjects 12:28:43Z-12:29:13Z; steady state 20 BURST-404 mirror-pending (10 claimed BURST + 10 todo mirror) / 7 landings since 12:18Z (cycle292 BASE) / 0 blocked git at the 12:29Z scan. No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted (NIC; the `notes_of` at-drop is the standing reason, S7). Wave-sizing comparison quoted from `studies/git21-wave290-landing-1213.md` (tier B) for the prior wave: 18-squash pass commit span 204 s / flip span 49 s / per-seat squash->hub 326 -> 181 s (mean 239.0 s); 4-squash pass 133-134 s; 5-squash 143-158 s; 30-squash 215-252 s.

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob equality squash/HEAD/origin, single-commit negative for FIX, origin-ref and worktree negatives, branch-only READY line); (3) price the whole 7-squash pass: two windows (commit/flip), per-seat lags, order match, quiet gap; (4) decode the row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_261213112346f3bb53` — the SL-GOAL fill19i replacement row whose deliverable was the wave290 landing study `studies/git21-wave290-landing-1213.md` — was flipped done on the hub at 2026-12-13T12:29:02Z, one of seven seats zeroed by the 12:28-12:29Z landing sweep (brief dones 12:28:43Z-12:29:13Z). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `9bf334b`, ancestor of HEAD and of `origin/main`, blob-equal to both). READY->LANDED is **not a point value for this row**: the payload's READY line names the branch only and defers the sha to the hub RESULT line, and the builder-side commit is not recoverable in this clone (no burst ref, pruned worktree, single-commit grep) — so it is the eighth consecutive cycle on this seat with no in-clone READY sha. Bounded honestly, real READY lies in [12:11:12Z, 12:26:13Z) and READY->LANDED in **(169, 1070]** s. First-try is the same bounded negative at row level (one commit names the row id, no FIX in the chain) and the payload itself landed a green first-try suite (5094 passed, freeze 12:11:12Z). The lander landed 7 squashes in one pass: commits spread over 31 s (12:25:51Z-12:26:22Z), flips recorded over 30 s (12:28:43Z-12:29:13Z) in the same push order, per-seat squash->flip lag nearly constant at 167-172 s (mean 170.0 s) — the lag is push-order flat because the commit window (31 s) and flip window (30 s) are the same size, the opposite of the prior wave's 145 s spread across a 194 s commit span.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:23:46Z (D, row-id decode `t_261213112346f3bb53`; self-confirmed by the payload's own `studies/git21-wave290-landing-1213.md` chain, which records this row's filing as its allocation)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row (NIC); ordering only — the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7). Brief-relayed steady state at the 12:29Z scan: 20 BURST-404 mirror-pending (10 claimed BURST + 10 todo mirror), 7 landings since 12:18Z (cycle292 BASE), 0 blocked git (B)
- SEEN pytest line: 2026-12-13T12:11:12Z (M, recovered from the landed payload's own CHECK output freeze, payload :156; suite `5094 passed, 4 skipped, 312 xfailed`, payload :185) — the lower bound for the real READY, third consecutive tier-M cycle on this seat
- READY sha named in the landed payload (its READY line :194): branch `burst/t_261213112346f3bb53` only, **no sha** ("the commit of this file (reported in the row's RESULT line; a file's own commit sha cannot appear inside itself)") — instant bounded [12:11:12Z, 12:26:13Z); no `refs/*burst*t_261213112346f3bb53*` survives in this clone (M negative); the builder-side commit is not in this clone and not on disk (worktree pruned, M negative)
- Landed squash commit `9bf334b`: 2026-12-13T12:26:13Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T12:29:02Z (B)
- Wave (this cycle's landing pass, git-measured on main): `044df38` (git2, subject `t_2612131146541e28c4`) 12:25:51Z → `c22ee3e` (git25, `t_261213112351f68851`) 12:25:54Z → `b261191` (git28, `t_261213112355ac6042`) 12:26:03Z → `c9a9870` (git6, `t_2612131131359014d6`) 12:26:08Z → subject `9bf334b` (`t_261213112346f3bb53`) 12:26:13Z → `925602e` (git29, `t_261213104807b515c4`) 12:26:18Z → `ef888a7` (git26, `t_261213104805834b8d`) 12:26:22Z; hub flips for the seven subjects 12:28:43Z-12:29:13Z in the same relative order (B); commit window 31 s, flip window 30 s
- Quiet gap before the pass: `18f02dc` (git27 wave290 fill19i squash, landed 08:41:09Z? no — the prior main commit before this pass) — the last commit before `044df38` on main is `2181359` (SL-E E-c6, git1) at 07:11:59-05:00 = 12:11:59Z; so the quiet gap before this pass is 12:11:59Z → 12:25:51Z = 832 s
- Leader work after the sweep: no in-window feed commit in the 12:26-13:41Z range (the next feed commit on main is `8504377` at 23:09:01-05:00 = 2026-12-14T04:09:01Z, ~15 h later, NIC as an ack for this sweep); the only visible post-sweep commits before that are the parallel seats' wave293 studies (git22 12:41:46Z, git24 12:42:33Z, git30 12:56:07Z, git23 12:56:12Z, git27 13:41:09Z, git8 18:27:11Z)
- This study row filed: 2026-12-13T12:39:14Z (D, row-id decode `t_2612131239143a3108`)
- This worktree freeze HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main` this freeze); wall freeze by `date -u` 2026-12-14T04:31:52Z

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:23:46Z | D | The row existed by this instant (self-consistent with its own allocation line and the wave290 study's chain) | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row; burst-run steady state 20 BURST-404 mirror-pending (B) | B/NIC | Ordering only (chain form named in the common audit spec); the fleet-wide BURST-404 pressure at this burst run | Claim instant; whether this row was itself one of the 20 |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; `notes_of` (`burst/supervisor.py:102-106`) drops `at`, the standing reason (S7) |
| E4 | SEEN pytest line | 2026-12-13T12:11:12Z, suite `5094 passed, 4 skipped, 312 xfailed`, recovered from the landed payload's own CHECK output freeze (payload :156, :185) | M | The checks passed by this instant on this row's deliverable — one full leg at tier M for the third consecutive cycle on this seat | The hub SEEN note's own text; the claim/mirror/pulse legs |
| E5 | READY at/by/sha | payload names branch `burst/t_261213112346f3bb53` only, **no sha** (payload :194, "reported in the row's RESULT line"); no burst ref for the row in this clone; worktree pruned; `git log --all --grep=t_261213112346f3bb53` = 1 commit (the squash); real READY bounded [12:11:12Z, 12:26:13Z) | M + B | The chain form: the sha lived only on the hub side, so no in-repo instant exists — the eighth consecutive unmeasurable cycle of this leg on this seat | The READY instant and sha; builder-tip equivalence (the subject's own builder commit is not in this clone and not on disk) |
| E6 | Landed squash commit `9bf334b` | 2026-12-13T12:26:13Z; 1 file +194/-0; blob `92dabeb8` == HEAD == `origin/main`; ancestor of both | M | The content `origin/main` carries for `studies/git21-wave290-landing-1213.md`; `git log --all -- <path>` = the squash only | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T12:29:02Z | B | Flip instant; squash->flip 169 s (derived M+B); READY->LANDED is (169, 1070] s under the honest bound (real READY in [12:11:12Z, 12:26:13Z)) | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213112346f3bb53` = exactly 1 commit; no FIX in the brief chain; the payload itself landed a green first-try suite (E4) | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:113-116, 132-135` holding on a post-READY FIX) | Builder-level first-try: the branch-only READY line (E5) means builder-tip equivalence is NIC, so a builder-side FIX round before the squash cannot be excluded; the hole has persisted 8 cycles |
| E9 | Sweep position (this pass) | 7 squashes in 31 s (12:25:51Z-12:26:22Z) + hub flips for the 7 subjects 30 s apart-window (12:28:43Z-12:29:13Z) in the same relative order; per-seat squash->flip 172 / 172 / 167 / 169 / 169 / 170 / 171 s (min 167, max 172, mean 170.0); commit window 31 s, flip window 30 s; quiet gap 832 s (12:11:59Z-12:25:51Z) | M + B | One lander pass recorded 7 rows: push order == flip order; per-seat lag is flat (167-172 s) because the commit window (31 s) and flip window (30 s) are the same size — lag = 172 s + (flip-offset - commit-offset), with offsets nearly equal; this is the law from the prior wave (326 -> 181 s) at a matched window size | The SL-PLAN flip instants (NIC from this brief); any per-row speed ranking (within-pass offsets are push order, not builder or lander speed); why the lander's flip stamp started at 12:28:43Z |
| E10 | Zero->refill | seven seats zeroed by the sweep (B); flip 12:29:02Z -> this row filed 12:39:14Z (612 s, D); no in-window leader feed commit (NIC); brief target open >= 50 / every seat >= 1 (B) | B + M + D | Seat zeroed; filing half 612 s (vs 415 s prior cycle); the steady-state refill is the replacement rows themselves being swept by the next wave | Leader intent; which open-row total the seven replacements actually reach (brief target: open >= 50, every seat >= 1, B); leader-ack half is NIC for this sweep (no feed commit in 12:26-13:41Z) |
| E11 | Brief-vs-git counting | brief intent: "seven seats zeroed by the 12:28Z landing sweep"; git measures 7 squashes in the pass window 12:25:51Z-12:26:22Z with hub flips 12:28:43Z-12:29:13Z; brief also relays "20 BURST-404 mirror-pending (10 claimed BURST + 10 todo mirror) at 12:29Z scan, 7 landings since 12:18Z (cycle292 BASE), 0 blocked git" | M + B | The relayed summary and the measured pass agree on 7 rows this cycle (unlike the prior wave's 15-vs-16-vs-18); the steady-state numbers (20 mirror-pending vs 22 prior) come from the brief and should be re-read live, not inherited | Whether the 20 mirror-pending rows include this seat's subject; the cycle292 BASE definition |
| E12 | Payload self-reference | The landed file is the wave290 study: it audits subject `t_2612131007377ea1ea`, records its own CHECK freeze 12:11:12Z, its branch-only READY line (:194), and its own E5 defect record; unchanged since landing (blob `92dabeb8` on squash, HEAD and `origin/main`) | M | The audit chain closes its fourth hop (wave269 -> wave279b -> wave282 -> wave290 -> this row); the READY leg's eighth unmeasurable cycle is measured on the seat's own replacement row | Whether the wave290 lessons were acted on (scored in lessons: lesson 1 still open — the leg was not closed) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN freeze (checks) | 11:23:46Z -> 12:11:12Z | **2846** |
| filed -> landed squash | 11:23:46Z -> 12:26:13Z | **3747** |
| SEEN freeze -> landed squash | 12:11:12Z -> 12:26:13Z | **901** |
| landed squash -> LANDED | 12:26:13Z -> 12:29:02Z | **169** |
| SEEN freeze -> LANDED | 12:11:12Z -> 12:29:02Z | **1070** |
| filed -> LANDED (total) | 11:23:46Z -> 12:29:02Z | **3916** |
| READY->LANDED (honest bound) | real READY in [12:11:12Z, 12:26:13Z) -> 12:29:02Z | **(169, 1070]** |
| LANDED -> this row filed | 12:29:02Z -> 12:39:14Z | **612** |
| pass commit span (7 squashes) | 12:25:51Z -> 12:26:22Z | **31** |
| pass flip span (7 subjects) | 12:28:43Z -> 12:29:13Z | **30** |
| quiet gap: prev commit -> this pass first squash | 12:11:59Z -> 12:25:51Z | **832** |
| per-seat squash->flip (7 subjects, push order) | — | **172 / 172 / 167 / 169 / 169 / 170 / 171** (min 167, max 172, mean 170.0) |

filed->checks is 2846 / 3916 = 72.7% of filed->LANDED and checks->LANDED 1070 / 3916 = 27.3%. The fixed squash->flip leg is 169 / 1070 = 15.8% of the READY->LANDED upper bound and 169 / 169 = 100% of its lower bound — the queue leg (real READY->squash) is at most 901 s, so 84.2% is its maximum share. The per-seat lag is flat (167-172 s, 5 s spread) because the commit window (31 s) and flip window (30 s) are the same size: lag = 172 s + (flip-offset - commit-offset), with offsets nearly equal. The prior wave's strictly-declining lag (326 -> 181 s, 145 s spread) came from its 194 s commit span against a 49 s flip span — the same law at a different window ratio, not a lander speed-up or slow-down.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob == `origin/main` blob for `studies/git21-wave290-landing-1213.md`** (`92dabeb8a5d01de8f933d61e820b98f62aaddb96` all three sides) and `9bf334b` is an ancestor of HEAD and of `origin/main`. No later commit touches that file (`git log --all -- <path>` = the squash only). The builder side stays NIC: no builder commit in this clone, no origin READY ref, and the payload's READY line names no sha at all (E5, E6, E8).

2. **The landed change is the wave290 study itself, one new file +194/-0.** Diff touches only `studies/git21-wave290-landing-1213.md`; no code, no rule text. Its content audits subject `t_2612131007377ea1ea` — this cycle audits the replacement row, so the audit target is a study of a study of a landing (E12). The payload is unchanged since landing (blob-equal on all three sides).

3. **The READY-sha leg is still unmeasurable — eighth consecutive cycle on this seat, now self-measured on its own author's row.** wave251/256/259: sha named, object absent, no origin ref. wave262/266b/269/fill19d: sha named, object present but stale vs the checks, file absent. wave282 (fill19f): sha named, object retained, stale by 584 s, with a fetch-time-true/freeze-time-false equality note. wave290 (fill19i, this subject): **no sha named at all** — the READY line (:194) defers it to the hub RESULT line, the worktree is pruned, no burst ref survives, and the single-commit grep confirms the builder commit never entered this clone. The defect's form changed; the measurement hole did not. Bounded honestly, READY->LANDED is (169, 1070] s (E5, E7, E8).

4. **The SEEN leg is tier M for the third consecutive cycle.** The payload's own CHECK output freeze (12:11:12Z, suite 5094 passed, 4 skipped, 312 xfailed) is recoverable at tier M — a leg that was NIC for fill19d's subject — while claim/BURST-404, mirror and pulse still have no seconds in this clone. One parenthetical per row closes legs at zero build cost; the interior legs need the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, E4).

5. **The lander landed 7 squashes in one pass whose commit window and flip window are the same size, so the per-seat lag is flat.** Commits spread 31 s (12:25:51Z-12:26:22Z), flips 30 s (12:28:43Z-12:29:13Z) in identical relative order; per-seat squash->flip 167-172 s (mean 170.0 s). The lag arithmetic is exact: lag = 172 s + (flip-offset - commit-offset), with offsets nearly equal (commit offsets 0-31 s, flip offsets 0-30 s). So the previous wave's strictly-declining lag (326 -> 181 s, 145 s spread) came from its 194 s commit span against a 49 s flip span — one law at two window ratios. Do not read within-pass lag as lander or builder speed (E9).

6. **The relayed summary and the measured pass agree on 7 rows this cycle**, unlike the prior wave's 15-vs-16-vs-18. The brief's steady-state numbers (20 BURST-404 mirror-pending vs 22 prior; 7 landings since 12:18Z cycle292 BASE; 0 blocked git) come from the brief's 12:29Z scan and should be re-read live rather than inherited, but they are internally consistent this cycle (E11).

7. **Zero->refill filing half is 612 s this cycle (415 s prior cycle) — slower — and the leader-ack half is not measurable this sweep.** Flip 12:29:02Z -> this row filed 12:39:14Z = 612 s (vs 415 s prior); no feed commit falls in the 12:26-13:41Z window, so the leader-ack half is NIC this cycle, unlike the prior cycle's measurable main-line ack (`da0c705` at +469 s after filing). The replacement rows are the steady state being swept by the next wave; plan for it, not around it (E10).

8. **The audit chain now closes its fourth hop on this seat** (wave269 -> wave279b -> wave282 -> wave290 -> this row), and the subject of each hop is the seat's own previous replacement row. The READY leg has been unmeasurable in all eight of those hops; lesson 1 (capture the READY sha at the source) is still open (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Capture the READY sha at the source, on either side: the builder's pre-squash commit must survive in the shared clone, or the lander must write the pre-squash sha into the LANDED note.** Eighth consecutive unmeasurable cycle on this seat, and this cycle's form proves that naming the branch is not enough — the READY line (:194) defers the sha to the hub RESULT line while the worktree is pruned and no burst ref survives, so neither the sha nor the builder-tip equivalence is recoverable in-repo. Either side costs nothing: `git commit` before READY already creates the object — it only needs to be named in the READY note (not deferred) — or the lander records `head_sha` before squashing (the land gate already parses it, `superleader/land_gate.py:113-116`). Until one side captures it, READY->LANDED stays a bound forever (E5, E7, F3). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Report READY->LANDED as a bound whenever the READY sha is missing, and never invent a point value.** This cycle's honest form is (169, 1070] s with real READY in [12:11:12Z, 12:26:13Z); the previous cycle's named (stale) sha would have given a false 1580 s. A bound plus the defect note is the honest deliverable; a point value quoted from a missing or stale sha is a false measurement (E5, E7, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Price a landing pass with two windows — the commit window and the flip window — and never rank seats on within-pass lag.** This pass: 31 s of commits against 30 s of flips, per-seat lag flat at 167-172 s (mean 170.0 s); the prior pass's strictly-declining 326 -> 181 s at a 194 s commit span against a 49 s flip span is the same law at a different window ratio. Report each row's push offset alongside READY->LANDED and keep the size trend (7-squash flat 167-172 s, 18-squash declining 326 -> 181 s) as a hypothesis to re-measure (E9). | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Count the wave from the measured commit list, and re-read steady-state numbers live.** This cycle the relayed summary and the measured pass agree on 7 rows (unlike the prior wave's 15-vs-16-vs-18), but the steady-state numbers (20 mirror-pending, 7 landings since cycle292 BASE) come from the brief's 12:29Z scan. Wave-level numbers (open totals, seats zeroed, rows landed) should come from `git log` on the landing line with the hub flips quoted separately, or the next sizing decision inherits the relay (E9, E11; S01, C13). | 4 | 5 | 5 | 3 | 4 | **21** |
| 5 | **Keep the SEEN leg at tier M in the payload and push the interior legs to tier M too.** The CHECK freeze + suite line closes SEEN for free (third consecutive cycle here); claim/BURST-404, mirror and pulse are still NIC because `notes_of` drops `at` (`burst/supervisor.py:102-106`). Either the note writers start quoting `at` in the note text, or `notes_of` keeps it — one parenthetical per leg ends the NIC streak (E2, E3, E4). | 3 | 4 | 5 | 4 | 3 | **19** |
| 6 | **Track zero->refill in two halves, separately, per wave.** Filing half: 612 s this cycle vs 415 s prior — slower. Leader-ack half: NIC this cycle (no feed commit in 12:26-13:41Z) vs a measurable main-line ack at +469 s after filing prior cycle. Pooling hides which half moved; the replacement rows being swept by the next wave is the steady state to plan for, not an exception (E9, E10). | 3 | 5 | 4 | 4 | 3 | **19** |

**Winner: lesson 1 first — capture the READY sha at the source (builder names the pre-squash sha, or the lander records it in the LANDED note).** It leads on G/M/D/C and closes the only leg that has gone unmeasurable eight consecutive cycles on this seat; it outranks lesson 2's reporting form and lesson 3's confound control (both 22, both behind on G) because without a captured sha no reporting form or window pricing can produce a real READY instant.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19n brief allocation: git21 subject `t_261213112346f3bb53` done 12:29:02Z; the seven subject dones 12:28:43Z-12:29:13Z; steady state 20 BURST-404 mirror-pending (10 claimed BURST + 10 todo mirror) / 7 landings since 12:18Z (cycle292 BASE) / 0 blocked git at the 12:29Z scan; allocation filed 2026-12-13T12:39:14Z | 2026-12-13 | data (0d) | E2, E7, E9, E10, E11 |
| S2 | Landed squash `9bf334baf8ed62aad72a3a43b058ef556ac7300a` (author/committer stamps, diff, blob id, `merge-base --is-ancestor` vs HEAD and `origin/main`, single-commit grep, burst-ref and worktree negatives, this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave290-landing-1213.md` (READY line :194 naming branch only, CHECK freeze :156, suite line :185, its own E5 defect record, blob `92dabeb8`) | 2026-12-13 | tool (0d) | E4, E5, E12, F2, F3 |
| S4 | This pass's sweep on main: `044df38` 12:25:51Z, `c22ee3e` 12:25:54Z, `b261191` 12:26:03Z, `c9a9870` 12:26:08Z, subject `9bf334b` 12:26:13Z, `925602e` 12:26:18Z, `ef888a7` 12:26:22Z; quiet-gap anchor `2181359` 12:11:59Z; parallel post-sweep commits `1314751` 12:41:46Z, `c7a1501` 12:42:33Z, `ae9a5ea` 12:56:07Z, `5d405af` 12:56:12Z, `18f02dc` 13:41:09Z, `15adc2c` 18:27:11Z, `8504377` 2026-12-14T04:09:01Z | 2026-12-13 | tool/git + data (0d) | E9, E10, E11, F5 |
| S5 | Leader feed commits near this window: none in 12:26-13:41Z; prior leader ack `da0c705` 2026-12-13T11:31:35Z (for the 11:16Z sweep) as the comparison anchor; `623e0cf` git8 SL-PLAN round 43 (areas A B) 08:56:01Z as the anchor for the brief's 08:58:52Z relay | 2026-12-13 | tool/git (0d) | E10, E11 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S8 | `superleader/land_gate.py:113-116, 132-135` (last commit 2026-12-09) — newest READY decides, head-sha match, a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8, lesson 1 |
| S9 | `studies/git21-wave290-landing-1213.md` — same-seat predecessor (the landed payload; its own recorded wave-sizing trend 18-squash 326 -> 181 s / 4-squash 133-134 s / 5-squash 143-158 s / 30-squash 215-252 s, quoted at tier B for the comparison only) | 2026-12-13 | tool (0d) | Method template, E9, F5 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave293-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave293-landing-1213.md` → floor >= 5 (Done-when 1 carries >=5 dated sources)
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave293-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213112346f3bb53 --oneline` (1 line: the squash); `git rev-parse 9bf334b:studies/git21-wave290-landing-1213.md` == `git rev-parse HEAD:studies/git21-wave290-landing-1213.md` == `git rev-parse origin/main:studies/git21-wave290-landing-1213.md` (`92dabeb8` all three); `git merge-base --is-ancestor 9bf334b HEAD` and `... origin/main` (exit 0); `git for-each-ref` grep `261213112346f3bb53` -> empty (no burst ref survives, E5); `git log --all --oneline -- studies/git21-wave290-landing-1213.md` = 1 commit (the squash)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:31:52Z for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave293-landing-1213.md
32
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git21-wave293-landing-1213.md
studies/git21-wave293-landing-1213.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE lines

$ git log --all --grep=t_261213112346f3bb53 --oneline
9bf334b SL-GOAL study git21-wave290-landing-1213 [fill19i] (burst agent git21, row t_261213112346f3bb53)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 9bf334b:studies/git21-wave290-landing-1213.md ; git rev-parse HEAD:studies/git21-wave290-landing-1213.md ; git rev-parse origin/main:studies/git21-wave290-landing-1213.md
92dabeb8a5d01de8f933d61e820b98f62aaddb96
92dabeb8a5d01de8f933d61e820b98f62aaddb96
92dabeb8a5d01de8f933d61e820b98f62aaddb96
# PASS-EQUIV: landed blob == HEAD blob == origin/main blob (F1); merge-base --is-ancestor HEAD and origin/main both exit 0

$ git for-each-ref | grep 261213112346f3bb53
# (empty) -> no burst ref survives for the subject row (E5, the branch-only READY line has no in-repo anchor)

$ git log --all --oneline -- studies/git21-wave290-landing-1213.md
9bf334b SL-GOAL study git21-wave290-landing-1213 [fill19i] (burst agent git21, row t_261213112346f3bb53)
# 1 commit (the squash only) -> the payload is unchanged since landing (E12)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 185.63s (0:03:05)
# suite passes on the final committed state; this row adds one studies file and no code.
```

## READY

READY: branch `burst/t_2612131239143a3108` @ the commit of this file (reported in the row's RESULT line; a file's own commit sha cannot appear inside itself). Freeze base `85043774f992d791be604dd5b67044fc5c8bef9a` == `origin/main` at measurement; `git status` shows only the pre-existing harness-written `opencode.json` modification (present before this row's first edit, outside this row's brief), left unstaged and uncommitted — this row commits its one `studies/` path by explicit path only. Subject landed squash `9bf334baf8ed62aad72a3a43b058ef556ac7300a` (git-measured, ancestor of the freeze base and of `origin/main`, blob-equal to HEAD).