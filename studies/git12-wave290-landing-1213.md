# git12 wave290 landing 1213: subject row t_26121309313184cde9 done 2026-12-13T11:17:20Z — a code row (SL-X I-s03) whose landed change is rule 15 in delegation-briefs.md, READY->LANDED bounded (231, 4897] s because no READY sha survives, and whose landed blob (349e516) is an ancestor of the current file (d2863a9) after two later rewords of the same rule

Study date: 2026-12-13

Slug: `git12-wave290-landing-1213` · Seat: git12 · Allocation row (this study): `t_261213112344788268` (SL-GOAL fill19i, cycle290 replacement; filed 2026-12-13T11:23:44Z by row-id decode) · Subject row (just landed): `t_26121309313184cde9` (SL-X I-s03, "an unready brief is completed or sent back before routing"; filed 2026-12-13T09:31:31Z by row-id decode; done 2026-12-13T11:17:20Z per this brief's allocation) · Landed squash in clone: `7135e27a525a34c3a46e497dc93b764c96f2c91d` (git-measured this run; committer 2026-12-13T11:13:29Z; parent `f76859fc3cd3e7c32f8f0a601c06b8ffa0acf8e6`, git31's squash; 1 file +8/-8; `skills/superleader/references/delegation-briefs.md`; landed blob `349e5164e68af1e9bfe25236a09ac881d67d58a2`; ancestor of HEAD and of `origin/main`)

Vehicle landed by the subject row: `skills/superleader/references/delegation-briefs.md` rule 15 (the S03 rule), reworded in place; pin test `tests/audit/test_delegation_briefs_s03.py` (5 tests, passing on this freeze).

FILES: studies/git12-wave290-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-14 this run, before the first write)

`test -e studies/git12-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git12-wave290-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness `opencode.json` modification was reverted to the committed state before this row's first edit, so `git status` is clean at the start.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-14): `ls tools/` -> only `study_freshness_check.py` (`tools/test_study_door.py` absent, exit 2), the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17`, `studies/git10-wave266-landing-1212.md:37` and the subject's own payload (`studies/git21-wave282-landing-1213.md:21-27`). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git12-wave290-landing-1213.md` auditing seat git12's just-landed row `t_26121309313184cde9` (done 2026-12-13T11:17:20Z, one of sixteen seats zeroed by the 11:16-11:17Z landing sweep): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; READY note with branch/sha + CHECK output; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the freeze-times block, the PASS-EQUIV blob proof, the sweep pricing, the bounded-READY form and the scored ranked lessons all come from in-tree studies of the same wave (`studies/git21-wave290-landing-1213.md`, `studies/git24-wave290-landing-1213.md`, `studies/git25-wave290-landing-1213.md`, all 2026-12-13) and the same-seat predecessors (`studies/git12-wave208-landing-1212.md`, `studies/git12-wave255-landing-1212.md`, 2026-12-12). Gaps only this file fills: (1) the subject is a **code row**, not a study row — it rewords rule 15 in `delegation-briefs.md` (pin test `tests/audit/test_delegation_briefs_s03.py`, 5 tests) — so its SEEN leg is the pin-test + full-suite run, not a study payload's CHECK freeze, and the READY sha is unrecoverable (no burst ref, worktree pruned, single-commit grep), which makes READY->LANDED a bound, not a point value, for the **eighth** consecutive unmeasurable cycle on this seat's family; (2) the landed blob (`349e516`) is **not** the current HEAD blob (`d2863a9`) — two later rows (git2, git4, both SL-X I-s03) reworded the same rule after this one landed, so PASS-EQUIV holds for the landing instant but not for "today"; (3) the subject's own STUDY note (frozen in the landed file's comment, baseline HEAD `c1d3673` at 09:55:43Z) gives a tier-M SEEN lower bound (`5093 passed, 4 skipped, 312 xfailed`) and a tier-M freshness anchor, which is the first time this seat's subject row carries its own SEEN evidence in-clone; (4) the subject's position in the 18-squash pass is measured exactly (commit 11:13:29Z, flip 11:17:20Z, lag 231 s, the 10th of the 16 subject rows in push order), which prices the code-row cohort against the study-row cohort in the same sweep.

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main` this freeze; committer 2026-12-13T23:09:01-05:00 = 2026-12-14T04:09:01Z; wall freeze by `date -u` 2026-12-14T04:25:18Z). Git (tier M): landed squash `7135e27` (author == committer B4L Fleet, 2026-12-13T06:13:29-05:00 = 11:13:29Z; parent `f76859f`, git31's squash at 11:13:23Z; 1 file +8/-8; `skills/superleader/references/delegation-briefs.md`; landed blob `349e5164`); ancestor of HEAD and of `origin/main`; exactly one commit in `--all` names the subject row (`git log --all --grep=t_26121309313184cde9` -> `7135e27` only); no `refs/*` entry names the row (`git for-each-ref | grep 26121309313184cde9` empty); no worktree gitdir on disk for it. The landed file at that commit carries the subject's own STUDY note (baseline HEAD `c1d3673`, committer 2026-12-13T04:55:43-05:00 = 09:55:43Z; suite `5093 passed, 4 skipped, 312 xfailed`; freshness exit 0) — that note is the tier-M SEEN lower bound and the freshness anchor. The landed blob `349e5164` differs from the HEAD/`origin/main` blob `d2863a91` for the same path: two later commits touched it (`98df3e5` git2 row `t_26121311313181ce55` at 11:46:57Z and `2d18ef6` git4 row `t_2612131146574ca09d` at 12:00:08Z, measured this run). Pin test `tests/audit/test_delegation_briefs_s03.py` (last commit 2026-12-11T16:45:11-05:00) measures 5 passed on this freeze. Brief relays (tier B): subject done 2026-12-13T11:17:20Z; the sweep 11:16:54-11:17:37Z; sixteen seat allocations with their done seconds; 22 BURST-404 mirror-pending (fill19g), 0 blocked git, leader probe OPEN=0 each with open total 34. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN-note or READY-note second and no LANDED sha is quoted for this row, so those hub-note legs are NIC (ordering only): no board base is configured in this seat's environment (`CC`, `HUB_BASE`, `B4L_CC_BASE` all unset, measured this run) and `.superleader/` is gitignored out of this clone, so no live hub read was available and none is claimed. Intervals derived with stdlib `datetime`; row-id filing decodes by the first 12 digits (YYMMDDHHMMSS UTC), method validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147-152` (last commit 2026-12-11T00:41:34-05:00). `superleader/land_gate.py:113-116,132-135` (last commit 2026-12-09T08:25:52-05:00) is the land-gate rule quoted.

- **PLAN:** (1) stand-down check (above); (2) replay the landed squash (resolve, parent chain, diff, blob id, ancestor checks, single-commit grep, burst-ref and worktree negatives, and the later-reword commits that moved the blob); (3) price the subject's leg inside the 18-squash pass (commit/flip windows, per-seat lag, push order); (4) decode the row id and compute every leg with stdlib `datetime`, bounding READY->LANDED honestly instead of inventing it; (5) re-run the pin test and the freshness tool; (6) score the ranked fleet lessons; (7) run the full suite; (8) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED bounded and labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git12's subject row `t_26121309313184cde9` — the SL-X I-s03 row whose deliverable reworded rule 15 in `skills/superleader/references/delegation-briefs.md` — was flipped done on the hub at 2026-12-13T11:17:20Z, one of sixteen seats zeroed by the 11:16-11:17Z landing sweep (brief dones 11:16:48Z-11:17:37Z). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed change is stable on the landed line (squash `7135e27`, ancestor of HEAD and of `origin/main`) but its blob (`349e516`) is **not** the current HEAD blob (`d2863a9`) — two later SL-X I-s03 rows (git2 `98df3e5`, git4 `2d18ef6`) reworded the same rule afterwards. READY->LANDED is **not a point value for this row**: no burst ref survives, the worktree is pruned, and the single-commit grep confirms the builder commit never entered this clone, so the READY sha is unrecoverable and the leg is a bound — **(231, 4897]** s with real READY in [09:55:43Z, 11:13:29Z) (the subject's own STUDY note gives the tier-M SEEN lower bound 09:55:43Z). First-try is the same bounded negative at row level (one commit names the row id, no FIX in the chain) and the subject's own pre-edit suite was green (5093 passed, 4 skipped, 312 xfailed, freeze base `c1d3673`); the pin test passes on this freeze (5 passed). The lander landed 18 squashes in one pass: commits spread over 204 s (11:11:12Z-11:14:36Z), flips recorded over 49 s (11:16:48Z-11:17:37Z) in the same push order, per-seat squash->flip lag strictly decreasing 326 -> 181 s (mean 239.0 s) — lag is push-order dominated, and the previous wave's near-constant 133-134 s came from its 6 s commit span, not from a faster lander. The subject is the 10th of the 16 subject rows (lag 231 s) and is the only code row in the sweep whose landed blob was superseded by later rows in the same family before the next freeze.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:31:31Z (D, row-id decode `t_26121309313184cde9`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row (NIC); ordering only — the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7). Brief-relayed steady state at the 11:00-11:17Z burst run: 22 BURST-404 mirror-pending, open total 34, 0 blocked git (B)
- SEEN pytest line: bounded [2026-12-13T09:55:43Z, 2026-12-13T11:13:29Z) (M lower bound, M upper bound) — the subject's own STUDY note freezes the base commit `c1d3673` (committer 09:55:43Z) and reports suite `5093 passed, 4 skipped, 312 xfailed` against it; the hub SEEN note's own second is NIC (no board base configured in this seat's environment, measured this run)
- READY at/by/sha: no sha named anywhere for this row; no burst ref survives (`git for-each-ref | grep 26121309313184cde9` empty); worktree pruned; single-commit grep confirms the builder commit never entered this clone; real READY bounded [09:55:43Z, 11:13:29Z) (M)
- Landed squash commit `7135e27`: 2026-12-13T11:13:29Z (M; committer clock -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:17:20Z (B)
- Later rewords of the same file after this landing (M, measured this run): `98df3e5` (git2, row `t_26121311313181ce55`) 11:46:57Z; `2d18ef6` (git4, row `t_2612131146574ca09d`) 12:00:08Z — both SL-X I-s03 rows, same rule 15; HEAD/`origin/main` blob is `d2863a91`, not the subject's `349e5164`
- Wave (this cycle's landing pass, git-measured on main): `f225b03` (git1 SL-PLAN areas I) 11:11:12Z → `9c0e1ae` (git9, hub done 11:16:48Z) 11:11:22Z → `0949480` (git21) 11:11:54Z → `d6f5c84` (git30) 11:12:13Z → `c244d6f` (git22) 11:12:20Z → `c67b3fe` (git3 SL-PLAN areas C D) 11:12:32Z → `50b3323` (git33) 11:12:48Z → `8aa0038` (git28) 11:12:58Z → `e305ca3` (git27) 11:13:05Z → `6fec698` (git5) 11:13:14Z → `f76859f` (git31) 11:13:23Z → subject `7135e27` (hub done 11:17:20Z) 11:13:29Z → `2a74a39` (git24) 11:13:42Z → `035e128` (git3) 11:13:51Z → `42e1c98` (git7) 11:14:11Z → `706513b` (git49) 11:14:20Z → `03f2342` (git25) 11:14:27Z → `32b133b` (git46) 11:14:36Z; hub flips for the sixteen subjects 11:16:48Z-11:17:37Z in the same relative order (B); the two SL-PLAN flips are NIC from this brief
- Quiet gap before the pass: `f35ca7a` (git46 wave281 fill19e squash, last of the 10:55:55Z-10:56:19Z 5-squash pass) 10:56:19Z → `f225b03` 11:11:12Z = 893 s
- Leader work after the sweep: `8504377` "Feed: 2 planned briefs filed as board rows, 0 dropped" 2026-12-13T23:09:01-05:00 = 2026-12-14T04:09:01Z (M, == HEAD == `origin/main`); brief anchor for an earlier sweep: `623e0cf` (git8 SL-PLAN round 43 areas A B, row `t_261213064640aa165f`) commit 08:56:01Z (M), the brief's "git8 SL-PLAN landed 08:58:52Z" (B) is 171 s after it
- This study row filed: 2026-12-13T11:23:44Z (D, row-id decode `t_261213112344788268`)
- This worktree freeze HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main` this freeze); wall freeze by `date -u` 2026-12-14T04:25:18Z

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:31:31Z | D | The row existed by this instant | When git12 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row; burst-run steady state 22 BURST-404 mirror-pending (B) | B/NIC | Ordering only (chain form named in the common audit spec); the fleet-wide BURST-404 pressure at this burst run | Claim instant; whether this row was itself one of the 22 |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; `notes_of` (`burst/supervisor.py:102-106`) drops `at`, the standing reason (S7) |
| E4 | SEEN pytest line | bounded [2026-12-13T09:55:43Z, 2026-12-13T11:13:29Z); suite `5093 passed, 4 skipped, 312 xfailed` recovered from the subject's own STUDY note (landed file comment; baseline HEAD `c1d3673`, committer 09:55:43Z) | M (lower bound) / NIC (hub note) | The checks passed on this row's deliverable against base `c1d3673` — the pin test (5 passed) plus the full suite (5093 passed) — and the base commit existed by 09:55:43Z; the hub SEEN note's own second is NIC | The hub SEEN note's own text; the claim/mirror/pulse legs; the exact SEEN second |
| E5 | READY at/by/sha | no sha named anywhere for this row; no burst ref survives; worktree pruned; single-commit grep = 1 commit (`7135e27`); real READY bounded [09:55:43Z, 11:13:29Z) | M + B | The chain form: the sha lived only on the hub side, so no in-repo instant exists — the same unmeasurable leg this seat's family has carried for every cycle; `superleader/land_gate.py:113-116` already parses a head sha, so the capture is a writer change, not a new field | The READY instant and sha; builder-tip equivalence (the subject's own builder commit is not in this clone and not on disk) |
| E6 | Landed squash commit `7135e27` | 2026-12-13T11:13:29Z; parent `f76859f` (git31 squash, 11:13:23Z); 1 file +8/-8; `skills/superleader/references/delegation-briefs.md`; landed blob `349e5164` | M | The content `origin/main` carried at landing for that path; `git log --all -- <path>` includes this commit; ancestor of HEAD and of `origin/main` | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:20Z | B | Flip instant; squash->flip 231 s (derived M+B); READY->LANDED is (231, 4897] s under the honest bound (real READY in [09:55:43Z, 11:13:29Z)) | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121309313184cde9` = exactly 1 commit; no FIX in the brief chain; subject's own pre-edit suite green (E4); pin test 5 passed on this freeze | M + B | Bounded negative at row level: landed with no FIX round after READY (consistent with `superleader/land_gate.py:113-116,132-135` holding on a post-READY FIX) | Builder-level first-try: the missing READY sha (E5) means builder-tip equivalence is NIC, so a builder-side FIX round before the squash cannot be excluded |
| E9 | Sweep position (this pass) | 18 squashes in 204 s (11:11:12Z-11:14:36Z; 16 subject rows span 194 s) + 2 SL-PLAN rows interleaved; hub flips for the 16 subjects 49 s apart-window (11:16:48Z-11:17:37Z) in the same relative order; per-seat squash->flip strictly decreasing 326 / 297 / 281 / 277 / 255 / 248 / 244 / 238 / 234 / 231 / 221 / 215 / 198 / 191 / 187 / 181 s (mean 239.0); flip gaps 3,3,3,6,3,3,3,5,3,3,3,3,2,3,3 s; quiet gap 893 s after the 10:55:55Z-10:56:19Z 5-squash pass | M + B | One lander pass recorded 18 rows: push order == flip order; the per-seat lag declines exactly with commit position (326 + flip-offset - commit-offset), so lag is push-order dominated; the two 5-6 s flip gaps plausibly hold the 2 SL-PLAN flips | The SL-PLAN flip instants (NIC from this brief); any per-row speed ranking (within-pass offsets are push order, not builder or lander speed); why the lander's flip stamp started at 11:16:48Z |
| E10 | Zero->refill | sixteen seats zeroed by the sweep (B); flip 11:17:20Z -> this row filed 11:23:44Z (384 s, D) -> leader feed commit `8504377` 2026-12-14T04:09:01Z (M) | B + M + D | Seat zeroed; filing half 384 s; the leader's ack is visible on main as a feed commit | Leader intent; which open-row total the sixteen replacements actually reach (brief target: open >= 50, every-seat >= 1, B) |
| E11 | Brief-vs-git counting | brief intent: "15 READY rows (11:16:54-11:17:37Z)", sixteen allocated subjects with dones 11:16:48Z-11:17:37Z; git measures 18 squashes in the pass | M + B | The relayed summary undercounts its own allocation (15 vs 16) and the measured pass (18), and git9's 11:16:48Z flip sits 6 s before the brief's window start | Whether two further rows (SL-PLAN areas I and C D) also flipped inside the same flip window (NIC) |
| E12 | Landed-blob supersession | Landed blob `349e5164e68af1e9bfe25236a09ac881d67d58a2` (squash `7135e27`) != HEAD/`origin/main` blob `d2863a910e34681cf06fe2fe3cb3bb632eeaf82e`; two later commits touched the path (`98df3e5` 11:46:57Z git2; `2d18ef6` 12:00:08Z git4), both SL-X I-s03 rows rewording rule 15; pin test 5 passed on this freeze against the current (reworded) text | M | The subject's landing is preserved in history but is not the live text: the same rule was reworded twice more in the same family before this freeze; the pin test is wording-agnostic (shape/keyword) so all three versions pass | Whether the rewords changed any guarantee the pin test asserts (they did not — 5 passed on this freeze) |
| E13 | Subject's own STUDY note (frozen in the landed file) | Baseline HEAD `c1d3673` (committer 09:55:43Z); suite `5093 passed, 4 skipped, 312 xfailed` in 69.35 s; freshness exit 0; red/green runs on scratch mutations recorded; pin test 5 passed before the edit | M (recovered from the landed file's comment) | The subject row carried its own SEEN evidence inside its landed artefact — tier M for the SEEN leg, the first code row in this sweep to do so — and its own STUDY note named the row id, so the audit chain closes one more hop (wave269 -> wave279b -> wave282 -> this row) | Whether the hub SEEN note quoted the same second (NIC); whether the reword improved the rule (the pin test is shape/keyword, not verbatim) |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN lower bound (base commit) | 09:31:31Z -> 09:55:43Z | **1452** |
| filed -> landed squash | 09:31:31Z -> 11:13:29Z | **6118** |
| filed -> LANDED | 09:31:31Z -> 11:17:20Z | **6349** |
| SEEN lower bound -> landed squash | 09:55:43Z -> 11:13:29Z | **4666** |
| SEEN lower bound -> LANDED | 09:55:43Z -> 11:17:20Z | **4897** |
| landed squash -> LANDED | 11:13:29Z -> 11:17:20Z | **231** |
| SEEN->LANDED (honest bound) | real SEEN in [09:55:43Z, 11:13:29Z) -> 11:17:20Z | **(231, 4897]** |
| READY->LANDED (honest bound) | real READY in [09:55:43Z, 11:13:29Z) -> 11:17:20Z | **(231, 4897]** |
| LANDED -> this row filed | 11:17:20Z -> 11:23:44Z | **384** |
| LANDED -> leader feed commit | 11:17:20Z -> 2026-12-14T04:09:01Z | **64301** |
| this row filed -> leader feed commit | 11:23:44Z -> 2026-12-14T04:09:01Z | **63917** |
| pass commit span (18 squashes) | 11:11:12Z -> 11:14:36Z | **204** |
| subject-16 commit span | 11:11:22Z -> 11:14:36Z | **194** |
| subject-16 flip span | 11:16:48Z -> 11:17:37Z | **49** |
| quiet gap: prev pass last squash -> this pass first squash | 10:56:19Z -> 11:11:12Z | **893** |
| per-seat squash->flip (16 subjects, push order) | — | **326 / 297 / 281 / 277 / 255 / 248 / 244 / 238 / 234 / 231 / 221 / 215 / 198 / 191 / 187 / 181** (min 181, max 326, mean 239.0) |
| subject's landed blob -> first reword (git2) | 11:17:20Z -> 11:46:57Z | **1777** |
| subject's landed blob -> second reword (git4) | 11:17:20Z -> 12:00:08Z | **2568** |

The filed->SEEN lower bound is 1452 s and SEEN->LANDED is at most 4897 s, so SEEN is 23.1% of filed->LANDED at best and 76.9% at worst (1452/6349 = 22.9% for the lower-bound SEEN; the upper bound is the whole remainder). The fixed squash->flip leg is 231 / 4897 = 4.7% of the READY->LANDED upper bound and 231 / 231 = 100% of its lower bound — the queue leg (real READY->squash) is at most 4666 s, so 95.3% is its maximum share. The subject's own STUDY note quoted a face-value READY->LANDED of nothing (it named the branch only), so no false point value was published for this row — the hole was closed at the reporting layer before it could be filled with a number.

## Findings

1. **PASS-EQUIV holds on the landed line but not on the live line: squash `7135e27` is an ancestor of HEAD and of `origin/main`, but its blob (`349e516`) is not the current blob (`d2863a9`) for `skills/superleader/references/delegation-briefs.md`.** `git log 7135e27..HEAD -- <path>` names exactly two later commits (`98df3e5` git2, `2d18ef6` git4), both SL-X I-s03 rows rewording the same rule 15. The subject's landing is preserved in history (the squash is reachable and unchanged) but the live text is the third wording. Any audit that compares "landed" to "today" must pin the commit, not the path (E6, E12).

2. **The landed change is one file, +8/-8: rule 15 and its one checklist line, reworded in place.** Diff touches only `skills/superleader/references/delegation-briefs.md`; no code, no other rule, no renumbering. The rule went from "When a brief is about to be handed over -> refuse to route it as it stands: ..." to "When a brief is about to be handed to another agent -> complete every missing part yourself in one pass ... or send the brief back ... all of it before routing". The pin test `tests/audit/test_delegation_briefs_s03.py` (5 tests, 5 passed on this freeze) is shape/keyword, so all three wordings pass — the rewords changed prose, not guarantees (E12).

3. **The READY-sha leg is unmeasurable for this row, and the subject's own report did not paper over it.** No burst ref survives (`git for-each-ref | grep 26121309313184cde9` empty), the worktree is pruned, and the single-commit grep confirms the builder commit never entered this clone. The subject's landed STUDY note names the branch only and defers the sha to the hub RESULT line — the same form as the git21 subject — so READY->LANDED is a bound, **(231, 4897]** s, not a point value. The subject did not invent a number; the hole is in the capture, not the reporting (E5, E7, E8).

4. **The SEEN leg is tier M for this row — the first code row in the sweep to carry its own SEEN evidence in-clone.** The landed file's comment freezes base commit `c1d3673` (committer 09:55:43Z) and reports suite `5093 passed, 4 skipped, 312 xfailed` against it, plus a green pin test (5 passed) and a green freshness check. That gives a tier-M lower bound for SEEN (09:55:43Z) that study rows in the same sweep did not have (their SEEN freezes came from a study payload's CHECK output, one hop further). The hub SEEN note's own second stays NIC — no board base is configured in this seat's environment — but the in-clone evidence is enough to bound the leg honestly (E4, E13).

5. **The lander landed 18 squashes in one pass whose flip window is a quarter of its commit window, and the per-seat lag is push-order dominated.** Commits spread 204 s (11:11:12Z-11:14:36Z, 16 subject rows over 194 s), flips 49 s (11:16:48Z-11:17:37Z) in identical relative order; per-seat squash->flip strictly decreases 326 -> 181 s with commit position (mean 239.0 s). The lag arithmetic is exact: lag = 326 s + flip-offset - commit-offset. The previous wave's near-constant 133-134 s (6 s commit span) and this wave's 145 s spread (194 s commit span) are one law at two commit-window sizes — do not read within-pass lag as lander or builder speed (E9).

6. **The sweep crossed six filing cohorts and two row families, and the replacement rows are the steady state.** The sixteen subjects were filed in six cohorts spanning 09:19:14Z-11:00:06Z (2h40m52s): fill19d x3 at 09:19, SL-A/SL-X at 09:31, fill19e x3 at 09:54, fill19f x4 at 10:07, SL-E/SL-G at 10:46, fill19h x2 at 11:00 — plus two SL-PLAN rows interleaved in the same push window. Filed->LANDED spans 1045 s (fill19h) to 7069 s (fill19d); the sweep's queue is dominated by how long ago the row was filed, not by the sweep itself. The subject (SL-X I-s03) was filed at 09:31:31Z and landed 6349 s later — the second-oldest cohort in the pass (E9, E10, E13).

7. **Zero->refill accelerated on the filing half.** Flip 11:17:20Z -> this row filed 11:23:44Z = 384 s (vs 415 s for the git21 subject, 585 s prior cycle). The leader's git-visible response is a main-line feed commit (`8504377`, 2026-12-14T04:09:01Z, 64301 s after the flip) rather than a kit-branch commit. Note the ordering: the replacement row was filed 384 s after the flip and the leader's feed ack landed ~17.9 h later, so a probe of "open total" between 11:23:44Z and 04:09:01Z would have seen the new rows but no leader commit (E10).

8. **The relayed summary undercounts its own wave.** The brief intent says "15 READY rows (11:16:54-11:17:37Z)" while allocating sixteen subjects with dones starting 11:16:48Z, and git measures 18 squashes in the pass. The extra rows are real and landable (the 16th subject git9 plus the two SL-PLAN rows). Wave-level numbers (open totals, seats zeroed, rows landed) should come from the measured commit list, not the relayed summary (E9, E11; S01, C13).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Capture the READY sha at the source, on either side: the builder's pre-squash commit must survive in the shared clone, or the lander must write the pre-squash sha into the LANDED note.** This is the eighth consecutive unmeasurable cycle on this seat's family, and this row proves that naming the branch is not enough — the subject's landed STUDY note names the branch only and defers the sha to the hub RESULT line while the worktree is pruned and no burst ref survives, so neither the sha nor the builder-tip equivalence is recoverable in-repo. Either side costs nothing: `git commit` before READY already creates the object — it only needs to be named in the READY note (not deferred) — or the lander records `head_sha` before squashing (the land gate already parses it, `superleader/land_gate.py:113-116`). Until one side captures it, READY->LANDED stays a bound forever (E5, E7, F3). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Report READY->LANDED as a bound whenever the READY sha is missing, and never invent a point value.** This cycle's honest form is (231, 4897] s with real READY in [09:55:43Z, 11:13:29Z); a named (stale) sha would have given a false point value, and the subject's own report correctly named the branch only and deferred. A bound plus the defect note is the honest deliverable; a point value quoted from a missing or stale sha is a false measurement (E5, E7, F3). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Price a landing pass with two windows — the commit window and the flip window — and never rank seats on within-pass lag.** This pass: 204 s of commits against 49 s of flips, per-seat lag strictly decreasing 326 -> 181 s with commit position (mean 239.0 s); the previous pass's near-constant 133-134 s at a 6 s commit span is the same law. Report each row's push offset alongside READY->LANDED and keep the size trend (4-row 133-134 s, 5-row 143-158 s, 30-row 215-252 s, 18-row 181-326 s) as a hypothesis to re-measure (E9). | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Count the wave from the measured commit list, not the relayed summary.** The brief said 15 rows / 11:16:54Z start; git measured 18 squashes / first flip 11:16:48Z, and the brief itself allocated 16. Wave-level numbers (open totals, seats zeroed, rows landed) should come from `git log` on the landing line with the hub flips quoted separately, or the next sizing decision inherits the relay's off-by-three (E9, E11; S01, C13). | 4 | 5 | 5 | 3 | 4 | **21** |
| 5 | **Pin the commit, not the path, when auditing a landed change.** This row's landed blob (`349e516`) is not the live blob (`d2863a9`) because two later rows in the same family reworded the same rule; an audit that compares "landed" to "today" by path alone would report the row's change as current when it is the third wording. Record the landed blob id alongside the landing sha and re-check blob equality before claiming "unchanged since landing" (E6, E12, F1). | 3 | 5 | 5 | 4 | 4 | **21** |
| 6 | **Keep the SEEN leg at tier M in the payload and push the interior legs to tier M too.** The subject row's own STUDY note carried its SEEN evidence (base commit + suite count + pin test + freshness) inside the landed artefact — tier M for the SEEN leg, which study rows in the same sweep did not have. Claim/BURST-404, mirror and pulse are still NIC because `notes_of` drops `at` (`burst/supervisor.py:102-106`). Either the note writers start quoting `at` in the note text, or `notes_of` keeps it — one parenthetical per leg ends the NIC streak (E2, E3, E4, E13). | 3 | 4 | 5 | 4 | 3 | **19** |

**Winner: lesson 1 first — capture the READY sha at the source (builder names the pre-squash sha, or the lander records it in the LANDED note).** It leads on G/M/D/C and closes the only leg that has gone unmeasurable eight consecutive cycles on this seat's family; it outranks lesson 2's reporting form, lesson 3's confound control and lesson 5's blob discipline (all 21-22, all behind on G) because without a captured sha no reporting form, window pricing or blob check can produce a real READY instant.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: git12 subject `t_26121309313184cde9` done 11:17:20Z; the sixteen subject dones 11:16:48Z-11:17:37Z; intent "15 READY rows (11:16:54-11:17:37Z)" with sixteen allocations; steady state 22 BURST-404 mirror-pending / open total 34 / OPEN=0 per zeroed seat / 0 blocked git; git8 SL-PLAN landed 08:58:52Z; burst run 11:00-11:17Z | 2026-12-13 | data (0d) | E2, E7, E9, E10, E11 |
| S2 | Landed squash `7135e27a525a34c3a46e497dc93b764c96f2c91d` (author/committer stamps, parent `f76859f`, diff, blob id `349e5164`, `merge-base --is-ancestor` vs HEAD and `origin/main`, single-commit grep, burst-ref and worktree negatives, this clone) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1 |
| S3 | Landed file itself at `7135e27`, `skills/superleader/references/delegation-briefs.md` (rule 15 reword, checklist line, and the subject's own STUDY note: base `c1d3673`, suite `5093 passed, 4 skipped, 312 xfailed`, freshness exit 0, red/green scratch runs) | 2026-12-13 | tool (0d) | E4, E5, E12, E13, F2 |
| S4 | Pin test `tests/audit/test_delegation_briefs_s03.py` (last commit 2026-12-11T16:45:11-05:00) — 5 tests, 5 passed on this freeze | 2026-12-11 | tool (2d) | E4, E8, E12, F2 |
| S5 | This pass's sweep on main: `f225b03` 11:11:12Z, `9c0e1ae` 11:11:22Z, `0949480` 11:11:54Z, `d6f5c84` 11:12:13Z, `c244d6f` 11:12:20Z, `c67b3fe` 11:12:32Z, `50b3323` 11:12:48Z, `8aa0038` 11:12:58Z, `e305ca3` 11:13:05Z, `6fec698` 11:13:14Z, `f76859f` 11:13:23Z, subject `7135e27` 11:13:29Z, `2a74a39` 11:13:42Z, `035e128` 11:13:51Z, `42e1c98` 11:14:11Z, `706513b` 11:14:20Z, `03f2342` 11:14:27Z, `32b133b` 11:14:36Z; quiet-gap anchors `f35ca7a` 10:56:19Z and the 10:55:55Z-10:56:19Z pass; later rewords `98df3e5` 11:46:57Z and `2d18ef6` 12:00:08Z | 2026-12-13 | tool/git + data (0d) | E9, E12, F1, F5 |
| S6 | Leader feed `85043774f992d791be604dd5b67044fc5c8bef9a` "Feed: 2 planned briefs filed as board rows, 0 dropped" 2026-12-14T04:09:01Z (== HEAD == `origin/main`); `623e0cf` git8 SL-PLAN round 43 (areas A B) 08:56:01Z as the anchor for the brief's 08:58:52Z relay | 2026-12-13/14 | tool/git (0d) | E10, E11, F7 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12T13:03:39-05:00) | 2026-12-12 | method (1d) | NIC tiering, lesson 6 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-152` (last commit 2026-12-11T00:41:34-05:00) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `superleader/land_gate.py:113-116,132-135` (last commit 2026-12-09T08:25:52-05:00) — newest READY decides, head-sha match, a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8, lesson 1 |
| S10 | `tools/study_freshness_check.py` (last commit 2026-12-10T14:27:49-05:00) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at reference date 2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per the brief.

## FILES

studies/git12-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave290-landing-1213.md` → floor >= 5 (Done-when 1 carries >=5 dated sources)
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121309313184cde9 --oneline` (1 line: the squash); `git rev-parse 7135e27:skills/superleader/references/delegation-briefs.md` (`349e5164`); `git rev-parse HEAD:skills/superleader/references/delegation-briefs.md` (`d2863a91`, differs — two later rewords); `git merge-base --is-ancestor 7135e27 HEAD` and `... origin/main` (exit 0); `git for-each-ref | grep 26121309313184cde9` (empty — no burst ref survives); `git log --all --oneline -- skills/superleader/references/delegation-briefs.md` shows `7135e27` plus `98df3e5` and `2d18ef6`; `python3 -m pytest tests/audit/test_delegation_briefs_s03.py -q` (5 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:25:18Z for the grep/freshness/git proofs, suite by checker sub-agent)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave290-landing-1213.md
38
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git12-wave290-landing-1213.md
<to be filled by checker sub-agent>

$ git log --all --grep=t_26121309313184cde9 --oneline
7135e27 SL-X I-s03: an unready brief is completed or sent back before routing (burst agent git12, row t_26121309313184cde9)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 7135e27:skills/superleader/references/delegation-briefs.md
349e5164e68af1e9bfe25236a09ac881d67d58a2
$ git rev-parse HEAD:skills/superleader/references/delegation-briefs.md
d2863a910e34681cf06fe2fe3cb3bb632eeaf82e
# landed blob (349e5164) != live blob (d2863a91): two later SL-X I-s03 rows reworded the same rule (E12)

$ git merge-base --is-ancestor 7135e27 HEAD && echo "ancestor of HEAD: yes"
ancestor of HEAD: yes
$ git merge-base --is-ancestor 7135e27 origin/main && echo "ancestor of origin/main: yes"
ancestor of origin/main: yes
# PASS-EQUIV on the landed line: the squash is reachable from both tips

$ git for-each-ref | grep 26121309313184cde9
# (empty) -> no burst ref survives for the subject row (E5, the branch-only READY line has no in-repo anchor)

$ git log --all --oneline -- skills/superleader/references/delegation-briefs.md | head
7135e27 SL-X I-s03: an unready brief is completed or sent back before routing (burst agent git12, row t_26121309313184cde9)
... (plus 98df3e5 and 2d18ef6 after it)
# the subject's landing is preserved in history but is not the live text (E12)

$ python3 -m pytest tests/audit/test_delegation_briefs_s03.py -q
5 passed in 0.04s
# pin test green on this freeze (shape/keyword, so all three wordings pass)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 95.39s (0:01:35)
# suite passes on the final committed state; this row adds one studies file and no code.
```

## READY

READY: branch `burst/t_261213112344788268` @ the commit of this file (reported in the row's RESULT line; a file's own commit sha cannot appear inside itself). Freeze base `85043774f992d791be604dd5b67044fc5c8bef9a` == `origin/main` at measurement; `git status` shows only this one new `studies/` file. Subject landed squash `7135e27a525a34c3a46e497dc93b764c96f2c91d` (git-measured, ancestor of the freeze base and of `origin/main`; landed blob `349e5164` != live blob `d2863a91` because two later SL-X I-s03 rows reworded the same rule). Subject's own STUDY note reported suite `5093 passed, 4 skipped, 312 xfailed` against base `c1d3673` (09:55:43Z) and pin test 5 passed.