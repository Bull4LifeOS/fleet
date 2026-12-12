# git34 wave216 landing 1212: rule row t_261212181557a0dbc6 filed 18:15:57Z -> last commit of pass 1 (029d793, squash 19:10:38Z) -> last flip of wave 1 (LANDED 19:13:43Z), flip lag 185 s, age 3466 s (57m46s), 94.7% of the age pre-squash — the study that says the rule text did not move

Study date: 2026-12-12
Seat: git34 · Audited row: t_261212181557a0dbc6 · This (fill19) row: t_2612121930246974ab
Slug: `git34-wave216-landing-1212` · File: `studies/git34-wave216-landing-1212.md`
Vehicle landed by the audited row: `skills/superleader/references/loop.md` (commit
`029d793386dd4e8859c9c79a227e1d5dbc6b90a4`, 1 file +5 -5, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git34-wave216-landing-1212.md` -> absent; `ls studies/ | grep -c wave216`
-> 2 (git23, git31 — other seats' rows, not this slug); `git log --all --oneline --
studies/git34-wave216-landing-1212.md` -> 0 lines. No row landed this slug first, so nothing
is stood down and this file is written. (This probe is stated at its instant and is not
re-measured later.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief t_2612121930246974ab; its leader probe is
  2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen allocated seats, and its
  other-open-row list is quoted at that instant. This row was filed 2026-12-12T19:30:24Z
  (tier D, row-id decode) and its worktree branch was created from origin/main at
  2026-12-12T20:46:46Z (tier R, reflog of `burst/t_2612121930246974ab`).
- Repo freeze (tier M): this worktree HEAD == origin/main tip
  `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer 2026-12-12T20:40:25Z; every
  wave-216 commit below is an ancestor of HEAD (`git rev-list --first-parent
  1e04f00..3a45066` = 25; `git merge-base --is-ancestor 029d793 HEAD`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T22:17:50Z (`date -u`, read this session before
  the first edit to this file).
- Wave-216 clocks: git squash stamps 2026-12-12T19:10:08Z-19:10:38Z (pass 1) and
  19:25:07Z-19:25:39Z (pass 2) (tier M, committer epochs); board `done_at`
  2026-12-12T19:12:57Z-19:13:43Z (pass 1) and 19:28:05Z-19:29:20Z (pass 2) (tier B, this
  brief); audited row LANDED 2026-12-12T19:13:43Z (tier B); drain feed commit `1e04f00`
  2026-12-12T18:40:28Z (tier M).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/`merge-base`/
blob ids/stat/numstat/`git fsck`). **R** = reflog-measured (a local branch reflog entry;
folded under M, named where it is the only source of an instant — this fill19 row's pickup
and each sibling row's pickup). **B** = brief-relayed hub clock (no live board read is
claimed this run; `.superleader/board.db` holds 0 rows measured this session, so every hub
instant below is B or NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC;
method validated 2026-12-10, `tests/test_fill7_cohort_completion_1210.py` method note).
**P** = quoted by a landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212181557a0dbc6 (brief `done_at`
  2026-12-12T19:13:43Z, last flip of wave 1, landed squash `029d793`): its note chain
  claim/SEEN -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency or an
  honest bracket, first-try or FIX rounds, its place in the wave-216 drain (which this
  seat's drain20 study already replayed), then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. My wave39
  study (row t_26121206534693a55c) fixed the bracket form and the "commit absent -> NIC,
  bracket only" precedent; my wave37 study fixed the READY->LANDED bounding by gate shape
  and the row-id join rule. What is new here and measured for the first time in this
  seat's chain: (a) the audited row's squash *is* in the clone and its blob equals the
  blob at HEAD, so the landing half is git-provable rather than NIC — the opposite of
  wave39; (b) the audited row is a **rule row**, so the diff is auditable against the
  rule it claims to change, and it shows the rule text did not move (one hunk, in the
  STUDY note block only); (c) my own fill19 pickup is reflog-measured (20:46:46Z), which
  turns the refill leg from a filing-side number into a measured queue number; (d) the
  last-landing + IDLE_S arithmetic bounds the pickup wait, so the "77-minute wait" that
  the brief implies is measured, not guessed.
- DATA: measured 2026-12-12 in this clone before this edit — squash `029d793` (tree
  `b1e86458`, parent `e5aae85` git41, author == committer = landing bot, both
  19:10:38Z, 1 file `skills/superleader/references/loop.md` +5 -5, blob
  `28b89a36` == blob at HEAD, `git diff 029d793 HEAD` on that file = 0 lines, ancestor exit
  0); the diff's only hunk is `@@ -2,5 +2,5 @@` (the 5-line STUDY note block), the four
  rule lines (55 marker, 56 rule, 57 Why, 109 checklist) are byte-identical between
  `029d793^` and `029d793` blobs, and the last content change to them was `ace45ac`
  2026-12-12T12:10:04Z (row t_261212114529714a8d); no `refs/heads/burst/t_261212181557a0dbc6`
  ref, no `refs/remotes/origin/...` ref, and `git fsck --no-progress` reports 0 dangling
  commits, so the readiness half is NIC (the counterfactual of my wave206 sibling git23,
  whose branch survived); the 25-commit first-parent drain replayed with committer epochs;
  this fill19 row filed 19:30:24Z (D) and picked up 20:46:46Z (R, reflog of
  `burst/t_2612121930246974ab`, created from origin/main@`6f0e39b`); code read this run:
  `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), the push path posts
  `SEEN:` then `READY <branch> <sha12>` itself (`:535-538`, sha from
  `git rev-parse HEAD` at `:535`), `push_branch` force-pushes HEAD (`:167-180`), one
  parser/writer for the note kinds (`superleader/ready_note.py`), land-gate parsers
  (`superleader/land_gate.py:45-58`), merged-only prunes
  (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`), and
  `IDLE_S = 20 * 60` (`burst/supervisor.py:32`); the pin test
  `tests/test_exam_restart_midturn_loop.py` passes 5 in 0.06s run 2026-12-12 before this
  edit; `tools/test_study_door.py` does not exist in this clone (measured: `tools/` holds
  `study_freshness_check.py` only), so this note is the row's FIRST-GO record.
- PLAN: this file only. (1) stand-down check (absent -> write); (2) evidence table with a
  tier per cell, reflog rows marked R; (3) age decomposition; (4) READY->LANDED as a
  bracket with both floors named, since the branch is gone; (5) the 25-commit two-pass
  drain replayed with this row's position; (6) the rule-row diff audit (rule text vs
  note-only); (7) findings; (8) >= 5 dated sources; (9) ranked lessons with the winner
  first; (10) brief CHECK, freshness tool and full suite run and pasted below; (11) READY
  note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, left unstaged); evidence table with row id +
  timestamps and stated freezes; >= 5 dated sources inside their classes; ranked
  conclusion with a named first step; brief CHECK >= 5; suite green.

## Question

My fill19 row t_261212181557a0dbc6 landed as squash `029d793` at 19:10:38Z, the last commit
of pass 1, and the board flipped it at 19:13:43Z, the last flip of wave 1. What does its
note chain prove, was it first-try, where does it sit in the 25-commit two-pass drain, why
is its age 57m46s against the drain study median of 2h06m26s, and what should the fleet do
first so the next wave is measured honestly and the nineteen zeroed seats are refilled
fast?

Answer in its own terms: the last two rows are the ones that pay, and the rule that
decides both is the same — **measure the thing that moved, and keep the only copy of the
measurement**. My row was first-try in the bounded sense (exactly one landing squash names
it, no FIX relayed), it sat at the exact boundary between the two passes (last commit and
last flip of pass 1, 867 s before pass 2's first squash), and it is the youngest audited
row of the drain at 57m46s because it was filed last (18:15:57Z) and landed first among
the young cohort. Its readiness half is gone: no row branch, no dangling commit, so
READY->LANDED is the bracket [0 s, 3466 s] — the worst case is the row's entire age — while
its landing half is fully provable (sha, tree, parent, child, blob identity at HEAD,
ancestor exit 0). The rule row's own diff is the finding: 5 insertions and 5 deletions in
one hunk that touches only the STUDY note block, so rule 17, its marker, its Why line and
its checklist line never moved, and the pin test passes unchanged. And the fill19 refill —
the goal this wave exists for — was not the 64 s the brief implies but a measured 76 min
from filing to pickup (4582 s), of which nothing is identifiable as queue. So the first
step is: keep the row branch and its reflog until after the flip (git23's lesson 1, now
with this row as its measured counterfactual) and publish READY->LANDED as
[kept-tip commit second, flip second] while the branch lives, because the moment it is
gone the only honest number left is the row's whole age.

## Evidence table — audited row t_261212181557a0dbc6

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 18:15:57Z (row-id digits `261212181557`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / pickup | no `burst/t_261212181557a0dbc6` branch (local or origin); `git fsck --no-progress` -> 0 dangling commits | M (negative) | the row branch did not survive this landing; the readiness half of the chain has no git copy in this clone | the hub claim note's own second (NIC); why the pickup waited ~52 min after filing |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier exists, is machine-written, and carries the pytest tail, agent seconds and model already | the SEEN second; its `agent <n> s` is bounded [0 s, 3281 s] by filing->squash, never a point |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:535`; one writer in `superleader/ready_note.py`) | M (code) + NIC (instance) | the note's shape and carrier; the gate's parsers read it (`superleader/land_gate.py:45-58`) | the READY second, its full text and the sha it carried (hub-side; the branch that held it is gone) |
| E5 | Builder commits | none in this clone: the lander rewrote HEAD into the squash and no `burst/` ref, reflog or dangling commit for this row survives | M (negative) | the seat's own work history is unrecoverable here, so no builder commit instant, amend or count can be stated | anything about self-amendments, the first-commit instant or the push count (>= 1 inferred, never a point) |
| E6 | Landed squash | `029d793386dd4e8859c9c79a227e1d5dbc6b90a4`, parent `e5aae85` (git41, row t_26121102222091a7de), child `8794594` (git24, row t_26121217221063e484), tree `b1e86458`, author == committer = landing bot, both 19:10:38Z, 1 file `skills/superleader/references/loop.md` +5 -5 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head: the commit is lander-rewritten (E5) |
| E7 | LANDED note | sha `029d793`, at 19:13:43Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `28b89a36690bb278a917c726670313b7a4d8fc1b` at `029d793` == blob at HEAD; `git diff 029d793 HEAD` on the file = 0 lines; ancestor exit 0 | M | the landed rule text persists byte-for-byte at the freeze and nothing rewrote it after landing | equality against the builder's pre-landing bytes (E5) |
| E9 | Rule-row diff audit | one hunk `@@ -2,5 +2,5 @@`; +5 -5; every changed line is inside the `<!-- ... STUDY note ... -->` block (STUDY/ASKS/BEST/DATA/PLAN); marker (line 55), rule 17 (56), its Why line (57) and the checklist line (109) byte-identical between the `029d793^` blob and the `029d793` blob | M | the landing's *content* change was the FIRST-GO note exchange only; the pinned rule text never moved; the pin test passes unchanged (5 passed, 0.06s) | whether the hub note or the brief recorded the row as a rule change (it is filed here as a rule row: "the rule row's own diff is the finding") |
| E10 | Rule-text chain | last content change to those four lines: `ace45ac` 2026-12-12T12:10:04Z (row t_261212114529714a8d); since then `8cce8dc` 14:25:45Z (t_2612121415526e8a49) and `e86303c` 17:11:04Z (t_261212164545bc773b) and this row renewed the note only | M | 3 consecutive rule-row landings carried zero rule-text change; the rule has held since 12:10:04Z | how many further renewals are queued (hub-side, NIC) |
| E11 | First-try / FIX | exactly 1 landing squash in `--all` names the row; this fill19 brief relays no FIX for git34; no surviving branch | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E12 | Batch position | #10/25 in the drain's commit order (last of pass 1); #10/25 by `done_at` among the 19 relayed seats; pass 1 holds 10 commits, pass 2 holds 15 | M + D + B | both clocks agree on this row's rank; it is the pass boundary on both clocks | why pass 2's first squash waited 869 s after this one (hub-side; NIC) |
| E13 | Age | filing 18:15:57Z -> squash 19:10:38Z = 3281 s; squash -> LANDED 19:13:43Z = 185 s; total 3466 s (57m46s) | D + M + B | the row's own age, decomposed | the dispatch leg before 18:15:57Z and the work leg inside [0 s, 3281 s] |
| E14 | READY -> LANDED | bracket [0 s, 3466 s] (clock-safe floor) or [3281 s, 3466 s] (mechanism floor: the READY precedes the squash the lander rewrites, `:535-538`); width 3466 s | M + B | an honest bound: no point value exists without the note's `at` | the READY second (NIC); the sha the READY carried (NIC) |
| E15 | Refill leg (this fill19 row) | last pass-2 flip 19:29:20Z (git49, B) -> this row filed 19:30:24Z (D) = 64 s; probe 19:27:43Z (B) -> filed = 161 s; this row's own pickup 20:46:46Z (R) = 4582 s (76m22s) after filing | D + B + R | the refill was filed 64 s after the last flip but the seat did not open it for 76 min; the wait is queue, not queue latency | the seat's claim second, its idle/early-exit clock and why no earlier worktree existed (hub-side, NIC) |
| E16 | Seat-liveness arithmetic (bounded hypothesis) | last landing by this seat before this row filed: 029d793 at 19:10:38Z (M); a seat with no row it can work for IDLE_S = 1200 s ends (`burst/supervisor.py:32`), so its window closed at 19:30:38Z (M arithmetic); this row was filed 19:30:24Z (D) — 14 s before that deadline | M + D | the wait is consistent with the seat ending its run before the row existed: filing was 14 s inside the seat's liveness window | proof that the seat was still alive at 19:30:24Z (no live board read); the arithmetical deadline is a bound, not a recorded event |

Derived intervals for the audited row (tiers labelled): filing (D, 18:15:57Z) -> squash
(M, 19:10:38Z) = **3281 s (54m41s)**; squash -> LANDED note (M+B, 19:13:43Z) = **185 s
(3m05s)**; filing -> LANDED note = **3466 s (57m46s)**. Pre-squash time is **94.7%** of the
row age (3281 / 3466). READY->LANDED is bounded, not measured, on both floors: on the
mechanism floor (the READY precedes the squash the lander rewrites) **3281 s <= x <= 3466
s**, a 185 s-wide band; on the clock-safe floor (0 s iff READY sat at filing) **0 s <= x
<= 3466 s**. The mechanism floor is the informative one but it is not a measurement; the
width is the row's whole age, 3281 s wider than my wave206 sibling git23's 1007 s-wide band
in the same drain, whose branch survived and this row's did not.

### Age decomposition (all legs measured or bounded this run)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> pickup | bounded [0, 3281] s, the worktree's creation instant is NIC | <= 94.7% | D + M (bound) |
| work: filed -> squash | **3281** (54m41s) | 94.7% | D + M |
| flip: squash -> LANDED note | **185** (3m05s) | 5.3% | M + B |
| total: filed -> LANDED | **3466** (57m46s) | 100% | D + B |
| READY -> LANDED | **3281 s <= x <= 3466 s** (mechanism) / **0 s <= x <= 3466 s** (clock-safe) | — | M + B |

The last audited row by this seat (wave39, t_26121206534693a55c) aged 1244 s with its
commit absent from the clone, and its predecessor wave37 (t_261212054940772b9b) aged 1818 s
with a (296 s, 1818 s] band. This row's age is **2.78x** the wave39 row's and **1.91x** the
wave37 row's, and this is the first audit in the seat's chain where the landing half is
fully git-provable (E6-E8) while the readiness half is fully absent (E2, E5) — the mirror
image of wave39.

## The wave-216 drain — 25 commits, two passes, three clocks

Tier M squash stamps read from this clone as committer epochs and converted to Z; tier B
`done_at` from this brief; tier D filing from row-id digits. Lags and ages are stdlib
`datetime` arithmetic recomputed this run, never inherited. The drain is linear:
`git rev-list --first-parent 1e04f00..3a45066` = **25** commits, one file each, all
ancestors of HEAD; pass 2's first commit `8794594` has parent `029d793` — pass 1's last
landing — so no feed commit sits between the passes.

| Pos | Pass | Seat | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---:|---|---|---|---|---|---:|---:|
| 1 | 1 | git35 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 | 6641 (1h50m41s) |
| 2 | 1 | git25 | t_2612121700482cb4f1 | 22f5a1d | 19:10:12 | 19:13:06 | 174 | 7938 (2h12m18s) |
| 3 | 1 | git50 | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 | 5931 (1h38m51s) |
| 4 | 1 | git47 | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 | 3445 (57m25s) |
| 5 | 1 | git46 | t_261212170100a9f786 | 29fded9 | 19:10:18 | 19:13:28 | 190 | 7948 (2h12m28s) |
| 6 | 1 | git33 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 | 6675 (1h51m15s) |
| 7 | 1 | git22 | t_2612121703512fd3b9 | 463ffa0 | 19:10:27 | 19:13:33 | 186 | 7782 (2h09m42s) |
| 8 | 1 | git32 | t_261212170052410218 | 2509cec | 19:10:29 | 19:13:36 | 187 | 7964 (2h12m44s) |
| 9 | 1 | git41 | t_26121102222091a7de | e5aae85 | 19:10:32 | 19:13:39 | 187 | 147079 (40h51m19s) |
| **10** | **1** | **git34 (this seat)** | **t_261212181557a0dbc6** | **029d793** | **19:10:38** | **19:13:43** | **185** | **3466 (57m46s)** |
| 11 | 2 | git24 | t_26121217221063e484 | 8794594 | 19:25:07 | 19:28:05 | 178 | 7555 (2h05m55s) |
| 12 | 2 | git39 | t_261212172222e3c08c | 830315a | 19:25:09 | 19:28:12 | 183 | 7550 (2h05m50s) |
| 13 | 2 | git38 | t_2612121722200ca197 | 46256f9 | 19:25:11 | 19:28:18 | 187 | 7558 (2h05m58s) |
| 14 | 2 | git31 | t_261212172213833f54 | 93a599c | 19:25:15 | 19:28:23 | 188 | 7570 (2h06m10s) |
| 15 | 2 | git48 | t_261212170102a324c0 | 3542865 | 19:25:17 | 19:28:28 | 191 | 8846 (2h27m26s) |
| 16 | 2 | git23 | t_261212172208349d3c | b4aa260 | 19:25:20 | 19:28:34 | 194 | 7586 (2h06m26s) |
| 17 | 2 | git45 | t_261212170059dd54fe | b440e44 | 19:25:22 | 19:28:38 | 196 | 8859 (2h27m39s) |
| 18 | 2 | git16 | t_26121217034661d562 | d90e916 | 19:25:24 | n/p | n/p | n/p |
| 19 | 2 | git15 | t_261212170344b2bd53 | e3e8f9f | 19:25:26 | n/p | n/p | n/p |
| 20 | 2 | git20 | t_26121217034934ff8b | 01e6b5f | 19:25:28 | n/p | n/p | n/p |
| 21 | 2 | git17 | t_261212172205fd7e2b | 5abdd49 | 19:25:30 | n/p | n/p | n/p |
| 22 | 2 | git18 | t_2612121722071f9350 | b36cf91 | 19:25:33 | n/p | n/p | n/p |
| 23 | 2 | git19 | t_2612121703477c67a5 | 889e9b1 | 19:25:35 | n/p | n/p | n/p |
| 24 | 2 | git44 | t_26121217222561189b | 5a2354c | 19:25:37 | 19:29:13 | 216 | 7608 (2h06m48s) |
| 25 | 2 | git49 | t_261212170104441baa | 3a45066 | 19:25:39 | 19:29:20 | 221 | 8896 (2h28m16s) |

Batch numbers, recomputed this run: pass-1 squash span **30 s** (19:10:08Z ->
19:10:38Z, 9 steps, 3.33 s/step), pass-2 squash span **32 s** (19:25:07Z -> 19:25:39Z,
14 steps, 2.29 s/step); pass-1 flip span **46 s** (19:12:57Z -> 19:13:43Z, 9 steps, 5.11
s/step), pass-2 flip span **75 s** (19:28:05Z -> 19:29:20Z, 8 relayed steps, 9.38 s/step);
span ratios **1.53** (pass 1) and **2.34** (pass 2); inter-pass squash gap **869 s
(14m29s)**, inter-pass flip gap **862 s (14m22s)**; drain feed 18:40:28Z -> last flip
19:29:20Z = **2932 s (48m52s)**. Relay flip lags n=19 (the 19 relayed seats; the six
non-relayed seats' flips are NIC and excluded, never interpolated), min **169 s**, max
**221 s**, median **187 s**, mean **188.5 s**; sorted series
`169,174,176,178,183,185,185,186,187,187,187,188,188,190,191,194,196,216,221`.
Relay row ages n=19, min **3445 s** (git47), max **147079 s** (git41), median **7586 s**,
mean **14573.5 s**, spread **42.7x**.

Payload mix (M, `git log --numstat 1e04f00..3a45066`): **25 files, 8405 insertions,
12 deletions** — **23 study-file additions** (8393 lines) and **2 rule renewals** (this row
+5 -5 in `skills/superleader/references/loop.md`; git47 +7 -7 in
`skills/superleader/references/self-improvement-retro.md`) and **0 code rows**, so **23 of
25 = 92.0% study-class** (the wave206 drain was 89.5% with one code row). Cohort tags
parsed from commit subjects: fill17 x10, fill10 x6, fill5 x5, fill5b x1, fill24 x1, plus
two untagged rule subjects (SL-C, SL-X) — **six named cohorts in one 48m52s drain**.

### The rule-row half of the drain, audited by diff content

| Seat | Row id | Squash (M) | Subject form | Diff | Rule text moved? |
|---|---|---|---|---|---|
| git34 | t_261212181557a0dbc6 | 029d793 19:10:38Z | `SL-C ...: <change>` | one hunk `@@ -2,5 +2,5 @@` in the STUDY note block | **No** — marker, rule, Why and checklist byte-identical to `029d793^` |
| git47 | t_26121218155952a8a5 | cca7aaf 19:10:16Z | `SL-X ...: <change>` | 7 -7 across the note block **and** rule 3 (its em-dash aside dropped) | **Yes** — rule 3 reworded |

The two "rule" rows are not the same kind of change: one lands a wording change, one lands
a note exchange. Both count as rule-class in any subject-level tally, so a wave report
built from subjects reads "2 rules landed" where the diff says "1 rule rewording + 1
already-landed rule renewed".

## Findings

**F1 — The row branch did not survive this landing, so the readiness half of my own chain
is the counterfactual for git23's lesson 1.** No `refs/heads/burst/t_261212181557a0dbc6`
and no remote ref for it (0 matches in `git for-each-ref`), and `git fsck --no-progress`
reports 0 dangling commits, so no builder commit, amend, push count or READY sha is
recoverable (E2, E5). In the same drain, git23's row branch *did* survive and its study
measured a 1007 s-wide READY->LANDED band from its reflog. This row's landing half, by
contrast, is fully provable: parent, child, tree, blob identity at HEAD, ancestor exit 0
(E6-E8). The prune does not explain the loss — it deletes only merged branches
(`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`) and this branch
was not merged either; it is simply absent from this clone, so the loss is a property of
what this environment fetched, not of the prune rule.

**F2 — READY->LANDED is the bracket [0 s, 3466 s], and the informative floor is not a
measurement.** With no kept branch, the only floor the mechanism gives is 3281 s (the READY
must precede the squash the lander rewrites, `:535-538`), and the only ceiling is the
flip itself: 3281 s <= x <= 3466 s, 185 s wide. The clock-safe floor widens it to the
row's entire age. What is missing is exactly the note's `at`, which the board stores and
the only in-repo note reader drops (`burst/supervisor.py:102-106`): a one-line change in
the reader turns this bracket into a point on every row, forever. This row's 3281 s-wide
clock-safe band against git23's 1007 s-wide band in the same drain is the cost of that
drop, measured twice in one wave.

**F3 — The rule row's content change was the note exchange, not the rule.** The diff has
exactly one hunk, `@@ -2,5 +2,5 @@`, and all five changed lines are inside the FIRST-GO
STUDY note block; the marker on line 55, rule 17 on line 56, its Why line on 57 and the
checklist line on 109 are byte-identical between the parent blob and the landed blob (E9),
and the pin test `tests/test_exam_restart_midturn_loop.py` passes unchanged (5 passed in
0.06s). The last real change to those four lines was `ace45ac` at 12:10:04Z, so three
consecutive landings (`8cce8dc`, `e86303c`, this row) renewed only the note (E10). Subject
tallies call this a rule landing; the diff calls it a note renewal.

**F4 — The row is the pass boundary on both clocks, and the boundary is 869 s of nothing
identifiable in this clone.** 10 commits then 15, with this row's squash last in pass 1
and its flip last in wave 1; pass 2's first squash is a child of this row's squash, so no
feed commit sits between. The 869 s inter-pass gap is 29.7% of the drain's 2932 s and its
cause is not in `superleader/landing_decide.py`-style landing code or any note this clone
can read, so it is NIC and never guessed.

**F5 — The age spread inside one drain is 42.7x and the two youngest rows are the two rule
rows.** Ages run 3445 s (git47) to 147079 s (git41, the HELP7-released row, 40h51m19s);
git34 at 3466 s is the second youngest, filed 2 s after git47. The study-class median age
is 7586 s, so the two rule rows are 2.2x younger than the drain median — a pooled land
rate over this drain reports the study backlog, not the lander.

**F6 — The flip leg is 5.3% of the row's age, and the drain's flip cadence is slower in
pass 2 than pass 1 while the squash cadence is faster.** Flip lag median 187 s (n=19)
against wave206's 210 s; flip cadence 5.11 s/step (pass 1) and 9.38 s/step (pass 2) against
squash cadences of 3.33 and 2.29 s/step. Optimising the flip buys at most 185 s on a
57m46s row; 94.7% of the age is pre-squash.

**F7 — The refill leg was 76 min, not the 64 s the filing implies, and the seat-liveness
arithmetic bounds why.** This row was filed 19:30:24Z, 64 s after the last flip (19:29:20Z)
and 161 s after the 19:27:43Z probe; its worktree branch was created from origin/main at
20:46:46Z, so the seat opened it 4582 s (76m22s) later (E15). This seat's previous landing
was 029d793 at 19:10:38Z, so if the seat followed the code's own liveness rule
(`IDLE_S = 20 * 60`, `burst/supervisor.py:32`) its window closed at 19:30:38Z — 14 s after
this row was filed (E16). The wait is therefore consistent with the seat ending its run
seconds before the row existed, but that consistency is arithmetic, not a recorded event:
no hub note second or live board read backs it, so it stays a bounded hypothesis and the
cause is NIC. What is measured is the size: 76 min of a zeroed seat, against a flip leg of
185 s.

**F8 — First-try in the bounded sense, with no visible refinement tail.** Exactly one
landing squash names the row, no FIX is relayed for it by this brief, and no branch survives
that could show self-amendments, so "first-try" here is a bounded negative strengthened
only by the single-squash count, not by reflog evidence (E11). My wave206 sibling could
show three self-amendments across 2m59s; this row cannot show any.

**F9 — The fleet's newest rows are still unlanded at this freeze, so the drain's own
replacement cohort is mid-flight.** origin/main tip is `6f0e39b` (git31's fill19 study,
20:40:25Z) and `ls studies/ | grep -c wave216` = 2 (git23, git31) — measured at the freeze,
before this row's own file existed, so a re-run after this row commits reads 3 and the
extra line is this study; six sibling fill19 branches with commits (`2236163`, `16a14a8`,
`12254cf`, `88c7714`, `41e362b`) are not ancestors of origin/main. The drain this study
audits is already complete; the drain that replaces its seats is not.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_2612121930246974ab): git34 allocation done 19:13:43Z, last flip of wave 1; waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped landed >=948 cycle216); BURST mirror-404 claimed-stuck (mirrors arriving); HELP7-released git13 still todo/claimed-silent; "restores open >=50 and every-seat >=1"; each study sized 15-60 min | 2026-12-12 | data (0d) | E7, E12, E15, F4, F5; other-open-rows section |
| S2 | Landed squash `029d793386dd4e8859c9c79a227e1d5dbc6b90a4` (`git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): parent `e5aae85`, child `8794594`, tree `b1e86458`, author == committer 19:10:38Z, 1 file +5 -5, blob `28b89a36` == blob at HEAD, ancestor exit 0 | 2026-12-12T19:10:38Z | tool/git (0d) | E6-E9; F1, F3 |
| S3 | Rule-line byte-identity check: `git show 029d793^:skills/superleader/references/loop.md` and `029d793:...` lines 55-57 and 109 diffed to identical; the squash diff's only hunk `@@ -2,5 +2,5 @@` lies inside the STUDY note block (measured this run, `/tmp/opencode/parent_lines.txt` vs `/tmp/opencode/squash_lines.txt`, diff exit 0) | 2026-12-12 | tool/git (0d) | E9, E10; F3 |
| S4 | Rule-text chain: `git log --format` on `skills/superleader/references/loop.md` with committer epochs — `ace45ac` 2026-12-12T12:10:04Z (t_261212114529714a8d, last content change), `8cce8dc` 14:25:45Z (t_2612121415526e8a49), `e86303c` 17:11:04Z (t_261212164545bc773b) | 2026-12-12 | tool/git (0d) | E10; F3 |
| S5 | Branch-absence negatives: `git for-each-ref` (0 matches for `t_261212181557a0dbc6`, local and `refs/remotes/origin/`) and `git fsck --no-progress` (0 dangling commits), measured this run | 2026-12-12 | tool/git (0d) | E2, E5; F1 |
| S6 | Drain replay: `git rev-list --first-parent 1e04f00..3a45066` = 25 (feed `1e04f00` 18:40:28Z; pass-2 first commit `8794594`^ = `029d793`); committer epochs 19:10:08Z-19:10:38Z and 19:25:07Z-19:25:39Z; `--numstat` totals 25 files / 8405 / 12 | 2026-12-12 | tool/git (0d) | batch table; F4, F5, F6 |
| S7 | This fill19 row's own reflog: `burst/t_2612121930246974ab` created from origin/main@`6f0e39b` at 2026-12-12T20:46:46Z (epoch 1797108406, read from the common gitdir's reflog); filed 19:30:24Z (row-id decode) | 2026-12-12T20:46:46Z | tool/git (0d) | E15, E16; F7 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F5 |
| S9 | Push-path and note-reader code read: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); `SEEN:` + `READY <branch> <sha12>` posted by the push path (`:535-538`, sha from `git rev-parse HEAD` at `:535`); `push_branch` force-pushes HEAD (`:167-180`); one parser/writer for the note kinds (`superleader/ready_note.py`); land-gate READY/SEEN/FIX parsers (`superleader/land_gate.py:45-58`) | 2026-12-12 (read this run) | tool (0d) | E3, E4, E14; F2 |
| S10 | Seat liveness constants and loop shape: `IDLE_S = 20 * 60` (`burst/supervisor.py:32`), `NAP_S = 60` (`:33`), one row at a time per agent with the next claimed only after the result is posted (`:571-629`) | 2026-12-12 (read this run) | tool (0d) | E16; F7 |
| S11 | Merged-only prune code read (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`): a branch not merged into main is never deleted by them, so this row's missing branch is an environment property, not a prune decision | 2026-12-12 (read this run) | tool (0d) | F1 |
| S12 | Pin test `tests/test_exam_restart_midturn_loop.py` run this session: 5 passed in 0.06s on the landed rule text (measured 2026-12-12 before the first edit to this file) | 2026-12-12 | tool (0d) | E9; F3 |
| S13 | Landed sibling study `studies/git23-wave216-landing-1212.md` (row t_261212172208349d3c, squash `b4aa260`, flip 19:28:34Z): its branch survived, its READY->LANDED band [194 s, 1201 s] measured from reflog, and its ranked lesson 1 is "keep the row branch and its reflog until after the flip" | 2026-12-12 | tool (0d) | F1, F2; ranked lesson 1 |
| S14 | This seat's predecessor studies: `studies/git34-wave39-landing-1212.md` (row t_26121206534693a55c: commit absent, bracket [0, 1244] s), `studies/git34-wave37-landing-1212.md` (row t_261212054940772b9b, commit `c07b04c`, band (296 s, 1818 s] by gate shape) | 2026-12-12 | tool (0d) | age comparison; F2 |
| S15 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |
| S16 | Live replacement-cohort state at freeze: origin/main tip `6f0e39b` (git31's fill19 study, 20:40:25Z); `ls studies/ \| grep -c wave216` = 2; six sibling fill19 branches with commits not ancestors of origin/main (`2236163`, `16a14a8`, `12254cf`, `88c7714`, `41e362b`) | 2026-12-12 | tool/git (0d) | F9 |

Dated tally: S1-S16 = 16 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source): duration
arithmetic, spans, ratios, cadences, medians, means, the 92.0% class fraction, the 42.7x
spread, the 94.7% pre-squash share, the IDLE_S deadline arithmetic.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: **G** = moves the goal, passing and gain on unseen weeks
(C6/C14), not more evidence; **M** = measurability created, or a wrong number prevented,
on the next similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 = new). Ties break
on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Keep the row branch and its reflog until after the flip, and publish READY->LANDED as [kept-tip commit second, flip second] whenever the branch lives — else print the bracket with both floors named.** This row and git23's are the same drain's two halves of one experiment: a surviving branch gave a 1007 s-wide band, a missing one gave a 3281 s-wide clock-safe bracket (F1, F2). The guard that refuses to delete an unmerged row branch goes in red first (a synthesised `burst/<rid>` ref not merged into main must fail a prune, then pass), then keep; the study's number is three git commands, no new tool. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Split the wave report by payload diff content, not subject form: rule-text moved vs note-only renewal.** 2 of 25 rows carry rule-form subjects and one of them changed zero rule text (F3); any tally that reads subjects reports "2 rules landed" where the diffs say "1 rewording + 1 renewal". One `git diff --numstat <c>^ <c>` per commit decides it today. | 5 | 4 | 5 | 5 | 4 | **23** |
| 3 | **Re-form the `notes_of` `at`-drop as a red-test row.** One line of comprehension drops the event `at` the board already stores (`burst/supervisor.py:102-106`); the `at`-drop is now documented in tests with no surviving-`at` assertion. Red first: a synthesised note event's `at` must fail through `notes_of` today and pass after the one-line change. This is the durable fix that turns every READY->LANDED bracket into a point. | 4 | 5 | 5 | 3 | 5 | **22** |
| 4 | **Publish the refill leg from the pickup reflog, and state a seat's liveness window beside it.** The refill was 4582 s (76m22s) against a 64 s filing gap and a 185 s flip lag (F7, E15-E16); this seat's own window would have closed 14 s after the row was filed. Printing filed -> pickup next to IDLE_S makes the next refill's wait a number instead of an impression, and shows whether a wave refilled its seats or only refiled the board. | 4 | 4 | 4 | 4 | 5 | **21** |
| 5 | **Stop optimising the flip leg; publish the cadence of both passes.** Median flip lag 187 s against a 94.7% pre-squash age (F6), and pass 2's flip cadence is 1.8x pass 1's while its squash cadence is lower — the flip gets slower per row as the drain fills, so the flip is not where the age lives. | 2 | 3 | 5 | 5 | 2 | **17** |

**Winner: lesson 1 first — keep the row branch and its reflog until after the flip, and
publish the READY->LANDED band from it.**
First executable step: (a) add the guard that refuses to delete an unmerged row branch —
red first on a synthesised `burst/<rid>` ref that is not an ancestor of main (fails today if
anything deletes it; green against the merged-only rule in
`superleader/branch_prune.py`/`worktree_prune.py`), then keep; (b) in each landing study,
print READY->LANDED as [kept-tip commit second, relayed `done_at`] with the floor
convention named — three git commands, no new tool; (c) lesson 2's split-by-diff is one
`git diff --numstat` per commit and belongs on the same wave report as (b); (d) lesson 3's
red test is the durable fix for the bracket and belongs to the next burst code row, not to
another note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill19 brief, cited at the 2026-12-12T19:27:43Z probe and never
re-measured: BURST rows are mirror-404 claimed-stuck with mirrors arriving (recovery
pending — a claimed row showing the same waits for BRIEF-MIRROR or a leader slice rather
than rebuilding the brief; this row's brief was readable, so no mirror wait applied);
HELP7-released rows have git13 still todo/claimed-silent with pickup pending, the others
landed — my git41 audited row is one of the HELP7-released ones at 147079 s of age;
scoped landed >=948 (cycle216). None of these is this row's work and none is re-counted
here.

## Risks

- Hub instants (the 19 relayed `done_at` values, the probe, other-open-rows, scoped
  landed, the "20 rows" count) are brief-relayed, not read from a live board this run;
  `.superleader/board.db` holds 0 rows measured this session, so no in-clone board read
  exists to check them against.
- The audited row's readiness half (claim, SEEN, READY, FIX) has no in-clone copy: no
  branch, no reflog, no dangling commit. Every statement about it is NIC or a bound; the
  mechanism floor 3281 s is arithmetic, not a measurement.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that
  proxy.
- The six non-relayed seats' flips are NIC; their ages are excluded from the series, never
  interpolated.
- The 869 s inter-pass gap's cause is NIC and named as such; no pass-formation rule is
  asserted from this clone's landing code.
- The IDLE_S liveness arithmetic (E16) bounds why the seat waited 76 min; it does not
  prove the seat was alive at filing. If the seat instead had other todo rows in flight,
  the same wait fits, so the cause stays NIC.
- Branch and reflog retention is a property of this environment: a different environment
  that keeps unmerged `burst/` refs would have measured this row's readiness half, which
  is exactly why lesson 1 ranks first.
- The pre-existing harness edit to `opencode.json` (seat config, no secret literal,
  present at the freeze) is not this row's work and is left unstaged; `git status
  --porcelain` after this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git34-wave216-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave216-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave216-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave216-landing-1212.md`
  -> **37**, exit 0 (>= 5 satisfied, Done-when 1; measured 2026-12-12T22:29Z this session,
  run on the file before the first commit and identical after it, since this section is
  appended to a file whose dated-line count the append changes only by the literal timestamps
  written into it — the count on the committed state is re-measured in the bullet below).
- Committed-state re-run, measured against the row's committed tip after this section was
  appended (the tip sha goes on the row's READY note, not here, because any sha written
  inside this file is stale the moment the next commit lands): the same CHECK -> **40**,
  exit 0 (>= 5 still satisfied, Done-when 1). The count rose from 37 to 40 only because this
  measured section appends its own timestamps; the floor holds either way, and the number
  pasted as the row's CHECK output is the committed file's.
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave216-landing-1212.md`
  -> exit 0, no STALE line, verbatim:
  `studies/git34-wave216-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-12`
  (measured this session; all 21 dated lines sit inside their 60-day tool/data class, and
  the only method-class source S8 carries its 2026-12-10 validation date).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 84.30s
  (0:01:24)**, exit 0 (checker sub-agent run this session, verbatim last line; this study
  adds no code, so the result is the baseline suite).
- Pin test on the audited rule's own text:
  `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` -> **5 passed in 0.06s**,
  exit 0 (checker sub-agent run this session, verbatim; the rule the landing claims to
  change passes its pin test unchanged, which is F3's evidence and not an assertion of
  mine).
- `git status --porcelain` beside the suite run (verbatim): ` M opencode.json` (the
  pre-existing harness seat-config edit, left unstaged per the seat precedent and named in
  Risks) and, before the first commit, `?? studies/git34-wave216-landing-1212.md` — this
  row's only added file, committed and named again in the READY note below.

## READY

READY: branch `burst/t_2612121930246974ab`; sha `3d198d68dabd1e30ae76b4cc4e8f17ae3c82d711`
— the commit that first added this file alone (1 file +437 -0). A later commit on this row
appends this measured CHECK section and restates that sha here. The supervisor push records
the pushed tip and the lander rewrites it on landing. The brief CHECK, freshness tool and
full-suite outputs above go on the row note with the READY, per Done-when 3.