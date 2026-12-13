# git21 wave290 landing 1213: audited row t_2612131007377ea1ea done 11:16:51Z — fill19i replacement study for a seat zeroed by the 11:16-11:17Z landing sweep

Study date: 2026-12-13

Slug: `git21-wave290-landing-1213` · Seat: git21 · Allocation row: `t_261213112346f3bb53` (SL-GOAL fill19i, cycle290 replacement; filed 2026-12-13T11:23:46Z by row-id decode) · Subject row: `t_2612131007377ea1ea` (SL-GOAL fill19f, cycle282 replacement; filed 2026-12-13T10:07:37Z by row-id decode; its deliverable was `studies/git21-wave282-landing-1213.md`, itself an audit of subject `t_26121309191773bf97`; hub done 2026-12-13T11:16:51Z per this row's allocation) · Landed squash: `0949480d48461b3cf3fcc59e98b975a7a2bdc8a1` (git-measured this run; parent `9c0e1ae`, the git9 fill19d squash; 1 file +192/-0; blob `0291a53ea98c0682e6ea7d13e8958d5096d0f878` == HEAD == `origin/main`; ancestor of both).

FILES: studies/git21-wave290-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave290-landing-1213.md` -> absent before this write;
`git log --all --oneline -- studies/git21-wave290-landing-1213.md` -> 0 lines;
`git log --all --oneline -- 'studies/*wave290*'` -> 0 lines (no seat has landed any wave290 slug in this clone yet).
No row landed this slug first, so this file is written. (The fifteen sibling wave290 slugs for git3/git5/git7/git9/git12/git22/git24/git25/git27/git28/git30/git31/git33/git46/git49 are different files; none exists here.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave282-landing-1213.md:18` and `studies/git21-wave279b-landing-1213.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave290-landing-1213.md` auditing seat git21's just-landed row `t_2612131007377ea1ea` (done 11:16:51Z, one of sixteen seats zeroed by the 11:16-11:17Z landing sweep; brief dones 11:16:48Z-11:17:37Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof, bounded-interval form and scored ranked lessons come from the same-seat predecessors `studies/git21-wave282-landing-1213.md` (the landed payload, 2026-12-13) and `studies/git21-wave279b-landing-1213.md` (2026-12-13). What is new measured this cycle against those predecessors' open legs: (1) the subject row is now git21's *own* fill19f replacement row, so the chain closes its third audit hop (wave269 -> wave279b -> wave282 -> this row) while the subject itself stays the seat's own work; (2) the READY-sha leg changed form and is now in its **seventh** consecutive unmeasurable cycle on this seat: the payload's READY line names the branch only and explicitly defers the sha to the hub RESULT line, and the builder-side commit is unrecoverable here (no burst ref, pruned worktree, 1-commit grep) — so READY->LANDED is again a bound, this cycle (297, 1327] s; (3) the sweep is the largest yet measured on this seat: 18 squashes in a 204 s commit window (16 subject rows + 2 SL-PLAN rows) against a 49 s flip window, with per-seat squash->flip lag strictly decreasing 326 -> 181 s across commit order (mean 239.0 s) — the mirror image of the previous wave's near-constant 133-134 s at a 6 s commit span; (4) the zero->refill filing half accelerated to 415 s (585 s prior cycle) and the leader's ack is now measurable on main (feed `da0c705` at +884 s after the flip, +469 s after filing) rather than only on the kit branch.

- **DATA:** Measured 2026-12-13 in this worktree at freeze HEAD `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main` this freeze; `date -u` 2026-12-13T11:55:02Z wall at first measurement). Git: landed squash `0949480` (author == committer B4L Fleet, 2026-12-13T06:11:54-05:00 = 2026-12-13T11:11:54Z; parent `9c0e1ae`, the git9 fill19d squash at 11:11:22Z; 1 file +192/-0; blob `0291a53e` == HEAD == `origin/main`; `git merge-base --is-ancestor` vs HEAD and `origin/main` exit 0; `git log --all --grep=t_2612131007377ea1ea` = exactly that 1 commit; `git log --all --oneline -- studies/git21-wave282-landing-1213.md` = the squash only; no `refs/*burst*t_2612131007377ea1ea*` ref in this clone and no worktree gitdir on disk). Named READY leg: the payload's READY line (:188) names branch `burst/t_2612131007377ea1ea` only, no sha. Wave commits (git-measured, same main line): `f225b03` (git1 SL-PLAN round 45 areas I, row `t_261213093137264e7f`) 11:11:12Z; `9c0e1ae` (git9, subject `t_261213091914a9e71b`) 11:11:22Z; subject `0949480` 11:11:54Z; `d6f5c84` (git30, `t_261213095428f040c5`) 11:12:13Z; `c244d6f` (git22, `t_261213100738100e5e`) 11:12:20Z; `c67b3fe` (git3 SL-PLAN round 45 areas C D, `t_261213093137d78773`) 11:12:32Z; `50b3323` (git33, `t_261213091932eb08a8`) 11:12:48Z; `8aa0038` (git28, `t_2612130954259bc363`) 11:12:58Z; `e305ca3` (git27, `t_261213100742afc201`) 11:13:05Z; `6fec698` (git5, `t_261213104638117db4`) 11:13:14Z; `f76859f` (git31, `t_261213091928db352b`) 11:13:23Z; `7135e27` (git12, `t_26121309313184cde9`) 11:13:29Z; `2a74a39` (git24, `t_261213100740ded474`) 11:13:42Z; `035e128` (git3, `t_2612130931256c539b`) 11:13:51Z; `42e1c98` (git7, `t_261213104640b65536`) 11:14:11Z; `706513b` (git49, `t_261213110006173a2b`) 11:14:20Z; `03f2342` (git25, `t_2612130954228b470c`) 11:14:27Z; `32b133b` (git46, `t_261213110004a2e0af`) 11:14:36Z; HEAD `da0c705` (leader feed, 3 planned briefs filed, 0 dropped) 11:31:35Z. Brief relays (tier B): hub dones for the sixteen subjects 11:16:48Z-11:17:37Z; intent "15 READY rows (11:16:54-11:17:37Z)" while allocating sixteen; steady state 22 BURST-404 mirror-pending / open total 34 / OPEN=0 on each zeroed seat / 0 blocked git; git8 SL-PLAN landed 08:58:52Z (git-anchored to commit `623e0cf` at 08:56:01Z, 171 s). No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted (NIC; the `notes_of` at-drop is the standing reason, S7). Wave-sizing comparison quoted from `studies/git21-wave282-landing-1213.md` (tier B): 4-squash pass commit span 6 s / flip span 7 s / squash->hub 133-134 s; 5-squash 143-158 s; 30-squash 215-252 s.

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob equality squash/HEAD/origin, single-commit negative for FIX, origin-ref and worktree negatives, branch-only READY line); (3) price the whole 18-squash pass: two windows (commit/flip), per-seat lags, order match, quiet gap; (4) decode the row ids and compute every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_2612131007377ea1ea` — the SL-GOAL fill19f replacement row whose deliverable was the wave282 landing study `studies/git21-wave282-landing-1213.md` — was flipped done on the hub at 2026-12-13T11:16:51Z, one of sixteen seats zeroed by the 11:16-11:17Z landing sweep (brief dones 11:16:48Z-11:17:37Z). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on the landed line (squash `0949480`, ancestor of HEAD and of `origin/main`, blob-equal to both). READY->LANDED is **not a point value for this row**: the payload's READY line names the branch only and defers the sha to the hub RESULT line, and the builder-side commit is not recoverable in this clone (no burst ref, pruned worktree, single-commit grep) — so it is the seventh consecutive cycle on this seat with no in-clone READY sha. Bounded honestly, real READY lies in [10:54:44Z, 11:11:54Z) and READY->LANDED in **(297, 1327]** s. First-try is the same bounded negative at row level (one commit names the row id, no FIX in the chain) and the payload itself landed a green first-try suite (5093 passed, freeze 10:54:44Z). The lander landed 18 squashes in one pass: commits spread over 204 s (11:11:12Z-11:14:36Z), flips recorded over 49 s (11:16:48Z-11:17:37Z) in the same push order, per-seat squash->flip lag strictly decreasing 326 -> 181 s (mean 239.0 s) — the lag is push-order dominated, and the previous wave's near-constant 133-134 s came from its 6 s commit span, not from a faster lander.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T10:07:37Z (D, row-id decode `t_2612131007377ea1ea`; self-confirmed by the payload's own `studies/git21-wave282-landing-1213.md:46` line)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row (NIC); ordering only — the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7). Brief-relayed steady state at the 11:00-11:17Z burst run: 22 BURST-404 mirror-pending, open total 34, 0 blocked git (B)
- SEEN pytest line: 2026-12-13T10:54:44Z (M, recovered from the landed payload's own CHECK output freeze, payload :153; suite `5093 passed, 4 skipped, 312 xfailed`, payload :182) — the lower bound for the real READY, second consecutive tier-M cycle on this seat
- READY sha named in the landed payload (its READY line :188): branch `burst/t_2612131007377ea1ea` only, **no sha** ("the commit of this file (reported in the row's RESULT line; a file's own commit sha cannot appear inside itself)") — instant bounded [10:54:44Z, 11:11:54Z); no `refs/*burst*t_2612131007377ea1ea*` survives in this clone (M negative); the builder-side commit is not in this clone and not on disk (worktree pruned, M negative)
- Landed squash commit `0949480`: 2026-12-13T11:11:54Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:16:51Z (B)
- Wave (this cycle's landing pass, git-measured on main): `f225b03` (git1 SL-PLAN areas I) 11:11:12Z → `9c0e1ae` (git9, hub done 11:16:48Z) 11:11:22Z → subject `0949480` (hub done 11:16:51Z) 11:11:54Z → `d6f5c84` (git30) 11:12:13Z → `c244d6f` (git22) 11:12:20Z → `c67b3fe` (git3 SL-PLAN areas C D) 11:12:32Z → `50b3323` (git33) 11:12:48Z → `8aa0038` (git28) 11:12:58Z → `e305ca3` (git27) 11:13:05Z → `6fec698` (git5) 11:13:14Z → `f76859f` (git31) 11:13:23Z → `7135e27` (git12) 11:13:29Z → `2a74a39` (git24) 11:13:42Z → `035e128` (git3 SL-A) 11:13:51Z → `42e1c98` (git7) 11:14:11Z → `706513b` (git49) 11:14:20Z → `03f2342` (git25) 11:14:27Z → `32b133b` (git46) 11:14:36Z; hub flips for the sixteen subjects 11:16:48Z-11:17:37Z in the same relative order (B); the two SL-PLAN flips are NIC from this brief
- Quiet gap before the pass: `f35ca7a` (git46 wave281 fill19e squash, last of the 10:55:55Z-10:56:19Z 5-squash pass) 10:56:19Z → `f225b03` 11:11:12Z = 893 s
- Leader work after the sweep: `da0c705` "Feed: 3 planned briefs filed as board rows, 0 dropped" 2026-12-13T11:31:35Z (M, == HEAD == `origin/main`); brief anchor for an earlier sweep: `623e0cf` (git8 SL-PLAN round 43 areas A B, row `t_261213064640aa165f`) commit 08:56:01Z (M), the brief's "git8 SL-PLAN landed 08:58:52Z" (B) is 171 s after it
- This study row filed: 2026-12-13T11:23:46Z (D, row-id decode `t_261213112346f3bb53`)
- This worktree freeze HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main` this freeze); wall freeze by `date -u` 2026-12-13T11:55:02Z

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T10:07:37Z | D | The row existed by this instant (self-confirmed by payload :46) | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row; burst-run steady state 22 BURST-404 mirror-pending (B) | B/NIC | Ordering only (chain form named in the common audit spec); the fleet-wide BURST-404 pressure at this burst run | Claim instant; whether this row was itself one of the 22 |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; `notes_of` (`burst/supervisor.py:102-106`) drops `at`, the standing reason (S7) |
| E4 | SEEN pytest line | 2026-12-13T10:54:44Z, suite `5093 passed, 4 skipped, 312 xfailed`, recovered from the landed payload's own CHECK output freeze (payload :153, :182) | M | The checks passed by this instant on this row's deliverable — one full leg at tier M for the second consecutive cycle on this seat | The hub SEEN note's own text; the claim/mirror/pulse legs |
| E5 | READY at/by/sha | payload names branch `burst/t_2612131007377ea1ea` only, **no sha** (payload :188, "reported in the row's RESULT line"); no burst ref for the row in this clone; worktree pruned; `git log --all --grep=t_2612131007377ea1ea` = 1 commit (the squash); real READY bounded [10:54:44Z, 11:11:54Z) | M + B | The chain form: the sha lived only on the hub side, so no in-repo instant exists — the seventh consecutive unmeasurable cycle of this leg on this seat | The READY instant and sha; builder-tip equivalence (the subject's own builder commit is not in this clone and not on disk) |
| E6 | Landed squash commit `0949480` | 2026-12-13T11:11:54Z; parent `9c0e1ae` (git9 fill19d squash, 11:11:22Z); 1 file +192/-0; blob `0291a53e` == HEAD == `origin/main`; ancestor of both | M | The content `origin/main` carries for `studies/git21-wave282-landing-1213.md`; `git log --all -- <path>` = the squash only | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T11:16:51Z | B | Flip instant; squash->flip 297 s (derived M+B); READY->LANDED is (297, 1327] s under the honest bound (real READY in [10:54:44Z, 11:11:54Z)) | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_2612131007377ea1ea` = exactly 1 commit; no FIX in the brief chain; the payload itself landed a green first-try suite (E4) | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:113-116, 132-135` holding on a post-READY FIX) | Builder-level first-try: the branch-only READY line (E5) means builder-tip equivalence is NIC, so a builder-side FIX round before the squash cannot be excluded; the hole has persisted 7 cycles |
| E9 | Sweep position (this pass) | 18 squashes in 204 s (11:11:12Z-11:14:36Z; 16 subject rows span 194 s) + 2 SL-PLAN rows interleaved; hub flips for the 16 subjects 49 s apart-window (11:16:48Z-11:17:37Z) in the same relative order; per-seat squash->flip strictly decreasing 326 / 297 / 281 / 277 / 255 / 248 / 244 / 238 / 234 / 231 / 221 / 215 / 198 / 191 / 187 / 181 s (mean 239.0); flip gaps 3,3,3,6,3,3,3,5,3,3,3,3,2,3,3 s; quiet gap 893 s after the 10:55:55Z-10:56:19Z 5-squash pass | M + B | One lander pass recorded 18 rows: push order == flip order; the per-seat lag declines exactly with commit position (326 + flip-offset - commit-offset), so lag is push-order dominated; the two 5-6 s flip gaps plausibly hold the 2 SL-PLAN flips | The SL-PLAN flip instants (NIC from this brief); any per-row speed ranking (within-pass offsets are push order, not builder or lander speed); why the lander's flip stamp started at 11:16:48Z |
| E10 | Zero->refill | sixteen seats zeroed by the sweep (B); flip 11:16:51Z -> this row filed 11:23:46Z (415 s, D) -> leader feed commit `da0c705` 11:31:35Z (884 s after the flip, 469 s after filing, M) | B + M + D | Seat zeroed; filing half 415 s (585 s prior cycle); the leader's ack is now visible on main, not only the kit branch (prior cycle: kit-branch commit +251 s) | Leader intent; which open-row total the sixteen replacements actually reach (brief target: open >= 50, every seat >= 1, B) |
| E11 | Brief-vs-git counting | brief intent: "15 READY rows (11:16:54-11:17:37Z)", sixteen allocated subjects with dones 11:16:48Z-11:17:37Z; git measures 18 squashes in the pass window | M + B | The relayed summary undercounts its own allocation (15 vs 16) and the measured pass (18), and git9's 11:16:48Z flip sits 6 s before the brief's window start | Whether two further rows (SL-PLAN areas I and C D) also flipped inside the same flip window (NIC) |
| E12 | Payload self-reference | The landed file is the wave282 study: it audits subject `t_26121309191773bf97`, records its own CHECK freeze 10:54:44Z, its branch-only READY line (:188), and its own E5 defect record; unchanged since landing (blob `0291a53e` on squash, HEAD and `origin/main`) | M | The audit chain closes its third hop (wave269 -> wave279b -> wave282 -> this row); the READY leg's seventh unmeasurable cycle is measured on the seat's own replacement row | Whether the wave282 lessons were acted on (scored in lessons: lesson 1 still open — the leg was not closed) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN freeze (checks) | 10:07:37Z -> 10:54:44Z | **2827** |
| filed -> landed squash | 10:07:37Z -> 11:11:54Z | **3857** |
| SEEN freeze -> landed squash | 10:54:44Z -> 11:11:54Z | **1030** |
| landed squash -> LANDED | 11:11:54Z -> 11:16:51Z | **297** |
| SEEN freeze -> LANDED | 10:54:44Z -> 11:16:51Z | **1327** |
| filed -> LANDED (total) | 10:07:37Z -> 11:16:51Z | **4154** |
| READY->LANDED (honest bound) | real READY in [10:54:44Z, 11:11:54Z) -> 11:16:51Z | **(297, 1327]** |
| LANDED -> this row filed | 11:16:51Z -> 11:23:46Z | **415** |
| LANDED -> leader feed commit | 11:16:51Z -> 11:31:35Z | **884** |
| this row filed -> leader feed commit | 11:23:46Z -> 11:31:35Z | **469** |
| pass commit span (18 squashes) | 11:11:12Z -> 11:14:36Z | **204** |
| subject-16 commit span | 11:11:22Z -> 11:14:36Z | **194** |
| subject-16 flip span | 11:16:48Z -> 11:17:37Z | **49** |
| quiet gap: prev pass last squash -> this pass first squash | 10:56:19Z -> 11:11:12Z | **893** |
| per-seat squash->flip (16 subjects, push order) | — | **326 / 297 / 281 / 277 / 255 / 248 / 244 / 238 / 234 / 231 / 221 / 215 / 198 / 191 / 187 / 181** (min 181, max 326, mean 239.0) |
| subject filed -> LANDED, by cohort | 09:19 cohort / 09:54 / 10:07 / 11:00 / 09:31 / 10:46 | **7054-7069 / 4946-4992 / 4154-4183 / 1045-1053 / 6349-6361 / 1834-1849** |

filed->checks is 2827 / 4154 = 68.1% of filed->LANDED and checks->LANDED 1327 / 4154 = 31.9%. The fixed squash->flip leg is 297 / 1327 = 22.4% of the READY->LANDED upper bound and 297 / 297 = 100% of its lower bound — the queue leg (real READY->squash) is at most 1030 s, so 77.6% is its maximum share. The prior cycle's face-value 91.6/8.4 split was an artefact of its stale named sha; this cycle has no named sha at all, so no split is quoted. The per-seat lag declines by (commit-offset - flip-offset): 145 s of decline over a 194 s commit span against a 49 s flip span — the previous wave's near-constant lag (133-134 s over a 6 s commit span, quoted from the wave282 payload) is the same law at a tight commit window, not a lander speed-up.

## Findings

1. **PASS-EQUIV holds on the landed line: squash == HEAD blob == `origin/main` blob for `studies/git21-wave282-landing-1213.md`** (`0291a53ea98c0682e6ea7d13e8958d5096d0f878` all three sides) and `0949480` is an ancestor of HEAD and of `origin/main`. No later commit touches that file (`git log --all -- <path>` = the squash only). The builder side stays NIC: no builder commit in this clone, no origin READY ref, and the payload's READY line names no sha at all (E5, E6, E8).

2. **The landed change is the wave282 study itself, one new file +192/-0.** Diff touches only `studies/git21-wave282-landing-1213.md`; no code, no rule text. Its content audits subject `t_26121309191773bf97` — this cycle audits the replacement row, so the audit target is a study of a study of a landing (E12). The payload is unchanged since landing (blob-equal on all three sides).

3. **The READY-sha leg changed form and is still unmeasurable — seventh consecutive cycle on this seat, now self-measured on its own author's row.** wave251/256/259: sha named, object absent, no origin ref. wave262/266b/269/fill19d: sha named, object present but stale vs the checks, file absent. wave282 (this subject): sha named, object retained, stale by 584 s, with a fetch-time-true/freeze-time-false equality note. This cycle: **no sha named at all** — the READY line (:188) defers it to the hub RESULT line, the worktree is pruned, no burst ref survives, and the single-commit grep confirms the builder commit never entered this clone. The defect's form changed; the measurement hole did not. Bounded honestly, READY->LANDED is (297, 1327] s (E5, E7, E8).

4. **The SEEN leg is tier M for the second consecutive cycle.** The payload's own CHECK output freeze (10:54:44Z, suite 5093 passed, 4 skipped, 312 xfailed) is recoverable at tier M — a leg that was NIC for fill19d's subject — while claim/BURST-404, mirror and pulse still have no seconds in this clone. One parenthetical per row closes legs at zero build cost; the interior legs need the same treatment or a `notes_of` fix that stops dropping `at` (E2, E3, E4).

5. **The lander landed 18 squashes in one pass whose flip window is a quarter of its commit window, and the per-seat lag is push-order dominated.** Commits spread 204 s (11:11:12Z-11:14:36Z, 16 subject rows over 194 s), flips 49 s (11:16:48Z-11:17:37Z) in identical relative order; per-seat squash->flip strictly decreases 326 -> 181 s with commit position (mean 239.0 s). The lag arithmetic is exact: lag = 326 s + flip-offset - commit-offset. So the previous wave's near-constant 133-134 s (6 s commit span) and this wave's 145 s spread (194 s commit span) are one law at two commit-window sizes — do not read within-pass lag as lander or builder speed (E9).

6. **The pass crossed six filing cohorts and two row families, and the replacement rows are the steady state.** The sixteen subjects were filed in six cohorts spanning 09:19:14Z-11:00:06Z (2h40m52s): fill19d x3 at 09:19, SL-A/SL-X at 09:31, fill19e x3 at 09:54, fill19f x4 at 10:07, SL-E/SL-G at 10:46, fill19h x2 at 11:00 — plus two SL-PLAN rows interleaved in the same push window. Filed->LANDED spans 1045 s (fill19h) to 7069 s (fill19d), i.e. the sweep's queue is dominated by how long ago the row was filed, not by the sweep itself. My subject was itself a fill (fill19f) replacement swept 69m14s after its own filing; my row is the next replacement in the same chain (E9, E10, E12).

7. **Zero->refill accelerated on the filing half, and the leader's ack moved onto main.** Flip 11:16:51Z -> row filed 11:23:46Z = 415 s (585 s prior cycle), and the leader's git-visible response is now a main-line feed commit (`da0c705`, 884 s after the flip, 469 s after filing) rather than a kit-branch commit (+251 s prior cycle). Note the ordering: the replacement row was filed before the leader's feed ack landed — filing leads the ack by 469 s, so a probe of "open total" between 11:23:46Z and 11:31:35Z would have seen the new rows but no leader commit (E10).

8. **The relayed summary undercounts its own wave.** The brief intent says "15 READY rows (11:16:54-11:17:37Z)" while allocating sixteen subjects with dones starting 11:16:48Z, and git measures 18 squashes in the pass. The extra rows are real and landable (the 16th subject git9 plus the two SL-PLAN rows). Destination numbers (open >= 50, every-seat >= 1) and wave pricing should be computed from the measured commit list, not the relayed summary (E11; S01, C13).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Capture the READY sha at the source, on either side: the builder's pre-squash commit must survive in the shared clone, or the lander must write the pre-squash sha into the LANDED note.** Seventh consecutive unmeasurable cycle on this seat, and this cycle's form proves that naming the branch is not enough — the READY line (:188) defers the sha to the hub RESULT line while the worktree is pruned and no burst ref survives, so neither the sha nor the builder-tip equivalence is recoverable in-repo. Either side costs nothing: `git commit` before READY already creates the object — it only needs to be named in the READY note (not deferred) — or the lander records `head_sha` before squashing (the land gate already parses it, `superleader/land_gate.py:113-116`). Until one side captures it, READY->LANDED stays a bound forever (E5, E7, F3). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Report READY->LANDED as a bound whenever the READY sha is missing, and never invent a point value.** This cycle's honest form is (297, 1327] s with real READY in [10:54:44Z, 11:11:54Z); the previous cycle's named (stale) sha would have given a false 1580 s. A bound plus the defect note is the honest deliverable; a point value quoted from a missing or stale sha is a false measurement (E5, E7, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Price a landing pass with two windows — the commit window and the flip window — and never rank seats on within-pass lag.** This pass: 204 s of commits against 49 s of flips, per-seat lag strictly decreasing 326 -> 181 s with commit position (mean 239.0 s); the previous pass's near-constant 133-134 s at a 6 s commit span is the same law. Report each row's push offset alongside READY->LANDED and keep the size trend (4-row 133-134 s, 5-row 143-158 s, 30-row 215-252 s, 18-row 181-326 s) as a hypothesis to re-measure (E9). | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Count the wave from the measured commit list, not the relayed summary.** The brief said 15 rows / 11:16:54Z start; git measured 18 squashes / first flip 11:16:48Z, and the brief itself allocated 16. Wave-level numbers (open totals, seats zeroed, rows landed) should come from `git log` on the landing line with the hub flips quoted separately, or the next sizing decision inherits the relay's off-by-three (E9, E11; S01, C13). | 4 | 5 | 5 | 3 | 4 | **21** |
| 5 | **Keep the SEEN leg at tier M in the payload and push the interior legs to tier M too.** The CHECK freeze + suite line closes SEEN for free (second consecutive cycle here); claim/BURST-404, mirror and pulse are still NIC because `notes_of` drops `at` (`burst/supervisor.py:102-106`). Either the note writers start quoting `at` in the note text, or `notes_of` keeps it — one parenthetical per leg ends the NIC streak (E2, E3, E4). | 3 | 4 | 5 | 4 | 3 | **19** |
| 6 | **Track zero->refill in two halves, separately, per wave.** Filing half: 415 s this cycle vs 585 s prior. Leader-ack half: now visible on main at +469 s after filing (prior cycle the only visible leader work was a kit-branch commit at +251 s). Pooling hides which half moved; the replacement rows being swept by the next wave is the steady state to plan for, not an exception (E9, E10). | 3 | 5 | 4 | 4 | 3 | **19** |

**Winner: lesson 1 first — capture the READY sha at the source (builder names the pre-squash sha, or the lander records it in the LANDED note).** It leads on G/M/D/C and closes the only leg that has gone unmeasurable seven consecutive cycles on this seat; it outranks lesson 2's reporting form and lesson 3's confound control (both 22, both behind on G) because without a captured sha no reporting form or window pricing can produce a real READY instant.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: git21 subject `t_2612131007377ea1ea` done 11:16:51Z; the sixteen subject dones 11:16:48Z-11:17:37Z; intent "15 READY rows (11:16:54-11:17:37Z)" with sixteen allocations; steady state 22 BURST-404 mirror-pending / open total 34 / OPEN=0 per zeroed seat / 0 blocked git; git8 SL-PLAN landed 08:58:52Z; burst run 11:00-11:17Z | 2026-12-13 | data (0d) | E2, E7, E9, E10, E11 |
| S2 | Landed squash `0949480d48461b3cf3fcc59e98b975a7a2bdc8a1` (author/committer stamps, parent `9c0e1ae`, diff, blob id, `merge-base --is-ancestor` vs HEAD and `origin/main`, single-commit grep, burst-ref and worktree negatives, this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1 |
| S3 | Landed payload itself, `studies/git21-wave282-landing-1213.md` (READY line :188 naming branch only, CHECK freeze :153, suite line :182, its own E5 defect record, blob `0291a53e`) | 2026-12-13 | tool (0d) | E4, E5, E12, F2, F3 |
| S4 | This pass's sweep on main: `f225b03` 11:11:12Z, `9c0e1ae` 11:11:22Z, `0949480` 11:11:54Z, `d6f5c84` 11:12:13Z, `c244d6f` 11:12:20Z, `c67b3fe` 11:12:32Z, `50b3323` 11:12:48Z, `8aa0038` 11:12:58Z, `e305ca3` 11:13:05Z, `6fec698` 11:13:14Z, `f76859f` 11:13:23Z, `7135e27` 11:13:29Z, `2a74a39` 11:13:42Z, `035e128` 11:13:51Z, `42e1c98` 11:14:11Z, `706513b` 11:14:20Z, `03f2342` 11:14:27Z, `32b133b` 11:14:36Z; quiet-gap anchors `f35ca7a` 10:56:19Z and the 10:55:55Z-10:56:19Z pass | 2026-12-13 | tool/git + data (0d) | E9, F4, F5 |
| S5 | Leader feed `da0c7057e8baef218dbe4e8aec230041b5c2785d` "Feed: 3 planned briefs filed as board rows, 0 dropped" 11:31:35Z (== HEAD == `origin/main`); `623e0cf` git8 SL-PLAN round 43 (areas A B) 08:56:01Z as the anchor for the brief's 08:58:52Z relay | 2026-12-13 | tool/git (0d) | E10, E11, F7 |
| S6 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 5 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S8 | `superleader/land_gate.py:113-116, 132-135` (last commit 2026-12-09) — newest READY decides, head-sha match, a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8, lesson 1 |
| S9 | `studies/git21-wave282-landing-1213.md` — same-seat predecessor (the landed payload; its own recorded wave-sizing trend 4-squash 133-134 s / 5-squash 143-158 s / 30-squash 215-252 s, quoted at tier B for the comparison only) | 2026-12-13 | tool (0d) | Method template, E9, F5 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave290-landing-1213.md` → floor >= 5 (Done-when 1 carries >=5 dated sources)
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612131007377ea1ea --oneline` (1 line: the squash); `git rev-parse 0949480:studies/git21-wave282-landing-1213.md` == `git rev-parse HEAD:studies/git21-wave282-landing-1213.md` == `git rev-parse origin/main:studies/git21-wave282-landing-1213.md` (`0291a53e` all three); `git merge-base --is-ancestor 0949480 HEAD` and `... origin/main` (exit 0); `git for-each-ref` grep `2612131007377ea1ea` -> empty (no burst ref survives, E5); `git log --all --oneline -- studies/git21-wave282-landing-1213.md` = 1 commit (the squash)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T12:11:12Z for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave290-landing-1213.md
33
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git21-wave290-landing-1213.md
studies/git21-wave290-landing-1213.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE lines

$ git log --all --grep=t_2612131007377ea1ea --oneline
0949480 SL-GOAL study git21-wave282-landing-1213 [fill19f] (burst agent git21, row t_2612131007377ea1ea)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 0949480:studies/git21-wave282-landing-1213.md ; git rev-parse HEAD:studies/git21-wave282-landing-1213.md ; git rev-parse origin/main:studies/git21-wave282-landing-1213.md
0291a53ea98c0682e6ea7d13e8958d5096d0f878
0291a53ea98c0682e6ea7d13e8958d5096d0f878
0291a53ea98c0682e6ea7d13e8958d5096d0f878
# PASS-EQUIV: landed blob == HEAD blob == origin/main blob (F1); merge-base --is-ancestor HEAD and origin/main both exit 0

$ git for-each-ref | grep 2612131007377ea1ea
# (empty) -> no burst ref survives for the subject row (E5, the branch-only READY line has no in-repo anchor)

$ git log --all --oneline -- studies/git21-wave282-landing-1213.md
0949480 SL-GOAL study git21-wave282-landing-1213 [fill19f] (burst agent git21, row t_2612131007377ea1ea)
# 1 commit (the squash only) -> the payload is unchanged since landing (E12)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 105.24s (0:01:45)
$ python3 -m pytest -q   (second run, identical counts)
5094 passed, 4 skipped, 312 xfailed in 90.30s (0:01:30)
# suite passes on the final committed state; identical counts on the second run; this row adds one studies file and no code.
# The payload's freeze-time suite line was 5093 passed (payload :182) on its freeze base c1d3673; this run is on da0c705, 58 commits later (M) — the +1 collected test is consistent with code rows landed between the two freezes (which row added it: NIC).
```

## READY

READY: branch `burst/t_261213112346f3bb53` @ the commit of this file (reported in the row's RESULT line; a file's own commit sha cannot appear inside itself). Freeze base `da0c7057e8baef218dbe4e8aec230041b5c2785d` == `origin/main` at measurement; `git status` shows only the pre-existing harness-written `opencode.json` modification (present before this row's first edit, outside this row's brief), left unstaged and uncommitted — this row commits its one `studies/` path by explicit path only. Subject landed squash `0949480d48461b3cf3fcc59e98b975a7a2bdc8a1` (git-measured, ancestor of the freeze base and of `origin/main`, blob-equal to HEAD).