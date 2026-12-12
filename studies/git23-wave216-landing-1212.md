# git23 wave216 landing 1212: row t_261212172208349d3c filed 17:22:08Z -> pickup 18:07:13Z -> pushed tip c28d825 19:08:33Z -> squash b4aa260 19:25:20Z -> LANDED 19:28:34Z — #6/15 in pass 2, #16/25 drain, flip lag 194 s, READY->LANDED band [194 s, 1201 s] the first under 20 min; notes_of still drops the note `at` (5 cuts), re-formed as a red-test row

Study date: 2026-12-12
Seat: git23 · Audited row: t_261212172208349d3c · This (fill19) row: t_2612121930129abec9
Slug: `git23-wave216-landing-1212` · File: `studies/git23-wave216-landing-1212.md`
Vehicle landed by the audited row: `studies/git23-wave206-landing-1212.md` (commit
`b4aa2604a8c724c89b374420d53ea4fd26058b79`, 1 file +390 -0, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git23-wave216-landing-1212.md` -> absent; `ls studies/ | grep -c wave216`
-> 0; `git log --all --oneline -- studies/git23-wave216-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. (Other seats'
wave216 studies may land while this row works; this probe is stated at its instant and is
not re-measured later.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief t_2612121930129abec9; its leader probe is
  2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen allocated seats, and its
  other-open-row list is quoted at that instant. This row was filed 2026-12-12T19:30:12Z
  (tier D, row-id decode) and its worktree branch was created from origin/main at
  2026-12-12T19:31:42Z (tier R, reflog).
- Repo freeze (tier M): this worktree HEAD `3a45066cbe33a0b5f083f4f88087fbf0a5c6651a`,
  committer 2026-12-12T14:25:39-05:00 = 19:25:39Z; every wave-216 commit below is an
  ancestor of HEAD (`git rev-list --first-parent 1e04f00..HEAD` = 25;
  `git merge-base --is-ancestor b4aa260 HEAD`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T19:58:34Z (`date -u`, read this session, before
  the first edit to this file).
- Wave-216 clocks: git squash stamps 2026-12-12T19:10:08Z-19:10:38Z (pass 1) and
  19:25:07Z-19:25:39Z (pass 2) (tier M, converted from `-05:00`); board `done_at`
  2026-12-12T19:12:57Z-19:13:43Z (pass 1) and 19:28:05Z-19:29:20Z (pass 2) (tier B, this
  brief); audited row LANDED 2026-12-12T19:28:34Z (tier B); drain feed commit `1e04f00`
  2026-12-12T18:40:28Z (tier M).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/`merge-base`/
blob ids/stat/numstat/`git fsck`). **R** = reflog-measured (a local branch reflog entry;
folded under M, named where it is the only source of an instant — pickup and each builder
commit). **B** = brief-relayed hub clock (no live board read is claimed this run; the
seat's wave-206 cut measured a 401 from this environment and the board is gitignored, so
every hub instant below is B or NIC). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill7_cohort_completion_1210.py`
method note). **P** = quoted by the landed payload itself. **NIC** = not in clone, named
and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212172208349d3c (brief `done_at`
  2026-12-12T19:28:34Z, landed squash `b4aa260`): its note chain claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency or an honest bound,
  first-try or FIX rounds, its place in the wave-216 drain (two passes, 25 commits, 19
  relayed seats), then >= 5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git23-wave206-landing-1212.md` (2026-12-12), which fixed the
  bound form (two named floors), the verify-by-object recipe, the decode and the seat's
  four-link chain; its predecessor wave186 fixed the neighbouring-commit check. This file
  adds only what is new: (a) the row branch and its reflog survived the landing, so the
  claim leg and the READY-at floor are git-measured for the first time in this seat's
  chain (pickup 18:07:13Z, first commit 19:05:34Z, pushed tip c28d825 19:08:33Z); (b) the
  two-pass drain (10 + 15 commits, six cohorts) with the inter-pass gap and both cadences
  recomputed from the batch; (c) the `notes_of` `at`-drop ask is now five cuts old with no
  red guard — re-formed under S02/S07; (d) the fill19 row's own refill leg (52 s after the
  last flip); (e) a five-leg decomposition of the audited row's age.
- DATA: (a) brief clocks (B): audited row done 19:28:34Z, waves 19:12:57Z-19:13:43Z and
  19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped
  landed >=948 cycle216), BURST mirror-404 claimed-stuck (mirrors arriving), HELP7-released
  git13 still todo/claimed-silent, "restores open >=50 and every-seat >=1", each study
  sized 15-60 min; (b) measured in this clone 2026-12-12 (M/R): squash `b4aa260` (tree
  `da219bda`, parent `3542865` git48, child `5a2354c` git44, author == committer = landing
  bot, both 19:25:20Z, 1 file +390, blob `ec7724b3` == blob at HEAD, ancestor exit 0);
  the row branch `burst/t_261212172208349d3c` kept locally and on origin at tip `c28d825`;
  reflog: created from origin/main 18:07:13Z, commit `03b3b8c` 19:05:34Z (+383,
  unreachable at freeze, `git fsck`), amend `1b4b575` 19:06:05Z (+385), `366d580`
  19:06:30Z (+5-4), `8ba5c41` 19:08:11Z (+5-1), `c28d825` 19:08:33Z (+2-2); the
  25-commit first-parent drain with stamps and numstat; (c) code read 2026-12-12 (M):
  `notes_of` still drops the event `at` while its docstring says the board keeps it
  (`burst/supervisor.py:102-106`), the push path posts `SEEN:` then `READY <branch>
  <sha12>` itself (`:535-538`, sha from `git rev-parse HEAD` at `:535`), `push_branch`
  force-pushes HEAD (`:167-180`), one parser/writer for the note kinds
  (`superleader/ready_note.py`), land-gate parsers (`superleader/land_gate.py:45-58`),
  merge-only prune (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  reflog rows marked R; (3) the age decomposed into five measured legs; (4)
  READY->LANDED as a band [194 s, 1201 s] with both floors named; (5) the two-pass batch
  table over three clocks with lags and ages recomputed in stdlib `datetime`; (6)
  first-try as a bounded negative sharpened by the kept branch; (7) findings; (8) >= 5
  dated sources; (9) ranked lessons with the winner first; (10) brief CHECK, freshness
  tool and full suite run and pasted below; (11) READY note with branch/sha + CHECK
  output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is left unstaged per
  `studies/git23-wave206-landing-1212.md` and the seat precedent); evidence table with
  row id + timestamps and stated freezes; >= 5 dated sources inside their classes;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file,
  as in the landed predecessors.

## Question

My fill17 row t_261212172208349d3c landed as squash `b4aa260` in the 19:25:07Z-19:25:39Z
commit pass (pass 2 of the drain), the board flipping it at 19:28:34Z. What does its note
chain prove, was it first-try, where does it sit in the 25-commit two-pass drain, why is
its age 2h06m26s against the last audited row's 3h26m20s, and what should the fleet do
first so the next wave is measured honestly and the nineteen zeroed seats are refilled
fast?

Answer in its own terms: for the first time in this seat's chain the whole readiness
half is git-provable, because the row branch survived the landing — the pickup
(18:07:13Z), the first commit (19:05:34Z, amended to `1b4b575`) and the three
self-amendments to the pushed tip `c28d825` (19:08:33Z) all resolve on
`refs/heads/burst/t_261212172208349d3c` and its reflog, the blob at the squash is
byte-identical at HEAD, and the blob at the kept tip equals the blob at the squash, so
the lander provably squashed what the last push carried. READY->LANDED is now a band
1007 s wide ([194 s, 1201 s]) instead of the 12,165 s-wide bound of the last cut, with
only the READY second itself still hub-side (`notes_of` still drops the event `at`, five
cuts on). The row was first-try in the FIX sense — exactly one squash names it and no FIX
is relayed — with a 2m59s self-refinement tail the gate never saw as a send-back. 97.4%
of its age sits before the squash and the queue leg is now measured (1007 s), not
assumed. The one rule that decides what to do first: keep the row branch and its reflog
until after the flip and publish READY->LANDED as that band, because the branch is the
only copy of the readiness half that exists once the hub note drops the `at`.

## Evidence table — audited row t_261212172208349d3c

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:22:08Z (row-id digits `261212172208`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_261212172208349d3c` created from origin/main@`3f18a1a` (18:06:03Z) at 18:07:13Z; reflog `branch: Created from origin/main` | R | the burst claimed the row and opened the seat by 18:07:13Z; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:6,467`) | the hub claim note's own second (NIC); why the pickup waited 45m05s after filing |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier exists, is machine-written, and carries the pytest tail, agent seconds and model already | the SEEN second; its `agent <n> s` is bounded [3501 s, 3680 s] by the reflog legs (branch→first commit, branch→tip), never a point |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:535`; one writer in `superleader/ready_note.py`) | M (code) + R (carried sha) + NIC (at/by) | the last push carried the kept tip `c28d825`, so the gate READY named `c28d8257fc8a`; the first push (post-`1b4b575`, ~19:06:05Z) named `1b4b575` (P — the landed file states it) | the READY note's instant and its full text on this row (hub-side); the push count is >= 2 inferred from P + the origin ref |
| E5 | Builder commits | `03b3b8c` 19:05:34Z (+383, unreachable at freeze, `git fsck`) amended to `1b4b575` 19:06:05Z (+385); `366d580` 19:06:30Z (+5-4); `8ba5c41` 19:08:11Z (+5-1); `c28d825` 19:08:33Z (+2-2) = tip, blob == squash blob | R + M | the seat's own work history: first commit, three self-amendments, the pushed tip; the amendments' subjects (READY-note-in-file, CHECK output, live-sha correction) name what changed | the builder's uncommitted working time before 19:05:34Z; `03b3b8c` itself survives only until a `gc` |
| E6 | Landed squash | `b4aa2604a8c724c89b374420d53ea4fd26058b79`, parent `3542865` (git48, row t_261212170102a324c0), child `5a2354c` (git44, row t_26121217222561189b), tree `da219bda`, author == committer = landing bot, both 19:25:20Z, 1 file `studies/git23-wave206-landing-1212.md` +390 -0 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head: the commit is lander-rewritten (the kept branch is the builder head's copy) |
| E7 | LANDED note | sha `b4aa260`, at 19:28:34Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `ec7724b34fd25ccf4bbf75da57099115f17f4185` at `b4aa260` == blob at kept tip `c28d825` == blob at HEAD; `git diff b4aa260..HEAD` on the file = 0 lines; ancestor exit 0 | M | the lander squashed exactly the pushed tip, and nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-amend bytes (`03b3b8c` is unreachable and its blob is not compared here) |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row; this fill19 brief relays no FIX for git23; the kept branch shows three self-amendments and no send-back | M + B | a bounded negative for a lead FIX round; the amendments are visible, so "first-try" is now evidence, not absence | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | #6/15 in pass 2's commit order; #16/25 in the drain; #6/9 among the relayed pass-2 flips (flip order matches commit order on relayed seats) | M + D + B | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E11 | Queue leg | kept tip `c28d825` 19:08:33Z -> squash 19:25:20Z = 1007 s (16m47s) | M | the row's own queue time, measured for the first time in this seat's chain | how much of it is lander cadence vs wave selection (hub-side) |
| E12 | READY -> LANDED | band [194 s, 1201 s], width 1007 s (16m47s); floor = squash->flip (mechanism floor: the READY precedes the squash the lander rewrites), ceiling = kept-tip->flip | M + B | the first sub-20-minute band in five cuts; the last cut's band was 12,165 s wide | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), so no point value exists |
| E13 | Refill leg (this fill19 row) | last drain flip 19:29:20Z (git49, B) -> this row filed 19:30:12Z (D) = 52 s; probe 19:27:43Z (B) -> filed = 149 s; this row's own pickup 19:31:42Z (R) = 90 s after filing | D + B + R | the fill19 wave was filed 52 s after the last flip, 149 s after the zero-OPEN probe | the trigger: the probe (19:27:43Z) precedes the last flips, so OPEN=0 there is a claims census, not a completion census |
| E14 | Payload is a study of a study of a study of a study of a study | the audited row's payload `studies/git23-wave206-landing-1212.md` audits row t_261212134754430ac3 (`5003bf2`, flip 17:14:14Z), whose payload audits t_2612121138067e11d0 (`b469c961`, flip 13:43:56Z), whose payload audits t_261212103406e45bc2 (`67c1a62`, flip 11:27:52Z) — a five-link chain, all resolving in-clone | M + P | git23 has now audited five landings in a row, each link a study, ages 53m46s / 2h05m50s / 3h26m20s / 2h06m26s per link | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 17:22:08Z) -> squash
(M, 19:25:20Z) = **7392 s (2h03m12s)**; squash -> LANDED note (M+B, 19:28:34Z) = **194 s
(3m14s)**; filing -> LANDED note = **7586 s (2h06m26s)**. Pre-squash time is **97.4%** of
the row age (7392 / 7586). READY->LANDED is bounded, not measured: on the mechanism floor
(the READY precedes the squash the lander rewrites, `:535-538`) **194 s <= x <= 1201 s**;
on the clock-safe floor the seat used in its wave-186 cut and refusing the mechanism
citation, **0 s <= x <= 1201 s**. The width is 1007 s at the top and no point value
exists.

### Age decomposition (all five legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **2705** (45m05s) | 35.7% | D + R |
| work: branch created -> first commit (`03b3b8c`, author 19:05:34Z) | **3501** (58m21s) | 46.2% | R |
| refine: first commit -> pushed tip `c28d825` (3 self-amendments) | **179** (2m59s) | 2.4% | R + M |
| queue: pushed tip -> squash | **1007** (16m47s) | 13.3% | M |
| flip: squash -> LANDED note | **194** (3m14s) | 2.6% | M + B |
| total: filed -> LANDED | **7586** (2h06m26s) | 100% | D + B |

The last audited row (wave206, t_261212134754430ac3) aged 12,380 s with 98.3% pre-squash
and no measured legs. This row's age is **61.3%** of that; its work leg (3501 s) sits at
the top of the brief's 15-60 min sizing band, and its queue leg replaces an unbounded
assumption with 1007 s.

## The wave-216 drain — 25 commits, two passes, three clocks

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this
brief; tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic
recomputed this run, never inherited. The drain is linear:
`git rev-list --first-parent 1e04f00..HEAD` = **25** commits, each exactly one file, all
ancestors of HEAD; pass 1's first commit's parent is the feed `1e04f00` (18:40:28Z) and
pass 2's first commit `8794594` has parent `029d793` — pass 1's last landing — so no feed
commit sits between the passes.

| Pos | Pass | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---:|---|---|---|---|---|---|---:|---:|
| 1 | 1 | git35 | study fill17 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 | 6641 (1h50m41s) |
| 2 | 1 | git25 | study fill10 | t_2612121700482cb4f1 | 22f5a1d | 19:10:12 | 19:13:06 | 174 | 7938 (2h12m18s) |
| 3 | 1 | git50 | study fill5b | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 | 5931 (1h38m51s) |
| 4 | 1 | git47 | rule SL-X | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 | 3445 (57m25s) |
| 5 | 1 | git46 | study fill10 | t_261212170100a9f786 | 29fded9 | 19:10:18 | 19:13:28 | 190 | 7948 (2h12m28s) |
| 6 | 1 | git33 | study fill17 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 | 6675 (1h51m15s) |
| 7 | 1 | git22 | study fill5 | t_2612121703512fd3b9 | 463ffa0 | 19:10:27 | 19:13:33 | 186 | 7782 (2h09m42s) |
| 8 | 1 | git32 | study fill10 | t_261212170052410218 | 2509cec | 19:10:29 | 19:13:36 | 187 | 7964 (2h12m44s) |
| 9 | 1 | git41 | study fill24 | t_26121102222091a7de | e5aae85 | 19:10:32 | 19:13:39 | 187 | 147079 (40h51m19s) |
| 10 | 1 | git34 | rule SL-C | t_261212181557a0dbc6 | 029d793 | 19:10:38 | 19:13:43 | 185 | 3466 (57m46s) |
| 11 | 2 | git24 | study fill17 | t_26121217221063e484 | 8794594 | 19:25:07 | 19:28:05 | 178 | 7555 (2h05m55s) |
| 12 | 2 | git39 | study fill17 | t_261212172222e3c08c | 830315a | 19:25:09 | 19:28:12 | 183 | 7550 (2h05m50s) |
| 13 | 2 | git38 | study fill17 | t_2612121722200ca197 | 46256f9 | 19:25:11 | 19:28:18 | 187 | 7558 (2h05m58s) |
| 14 | 2 | git31 | study fill17 | t_261212172213833f54 | 93a599c | 19:25:15 | 19:28:23 | 188 | 7570 (2h06m10s) |
| 15 | 2 | git48 | study fill10 | t_261212170102a324c0 | 3542865 | 19:25:17 | 19:28:28 | 191 | 8846 (2h27m26s) |
| **16** | **2** | **git23 (this seat)** | **study fill17** | **t_261212172208349d3c** | **b4aa260** | **19:25:20** | **19:28:34** | **194** | **7586 (2h06m26s)** |
| 17 | 2 | git45 | study fill10 | t_261212170059dd54fe | b440e44 | 19:25:22 | 19:28:38 | 196 | 8859 (2h27m39s) |
| 18 | 2 | git16 | study fill5 | t_26121217034661d562 | d90e916 | 19:25:24 | n/p | n/p | n/p |
| 19 | 2 | git15 | study fill5 | t_261212170344b2bd53 | e3e8f9f | 19:25:26 | n/p | n/p | n/p |
| 20 | 2 | git20 | study fill5 | t_26121217034934ff8b | 01e6b5f | 19:25:28 | n/p | n/p | n/p |
| 21 | 2 | git17 | study fill17 | t_261212172205fd7e2b | 5abdd49 | 19:25:30 | n/p | n/p | n/p |
| 22 | 2 | git18 | study fill17 | t_2612121722071f9350 | b36cf91 | 19:25:33 | n/p | n/p | n/p |
| 23 | 2 | git19 | study fill5 | t_2612121703477c67a5 | 889e9b1 | 19:25:35 | n/p | n/p | n/p |
| 24 | 2 | git44 | study fill17 | t_26121217222561189b | 5a2354c | 19:25:37 | 19:29:13 | 216 | 7608 (2h06m48s) |
| 25 | 2 | git49 | study fill10 | t_261212170104441baa | 3a45066 | 19:25:39 | 19:29:20 | 221 | 8896 (2h28m16s) |

Batch numbers, recomputed this run: pass-1 squash span **30 s** (19:10:08Z ->
19:10:38Z), pass-2 squash span **32 s** (19:25:07Z -> 19:25:39Z); pass-1 flip span
**46 s** (19:12:57Z -> 19:13:43Z), pass-2 flip span **75 s** (19:28:05Z -> 19:29:20Z);
span ratios **1.53** (pass 1) and **2.34** (pass 2); inter-pass squash gap **869 s
(14m29s)**, inter-pass flip gap **862 s (14m22s)**; drain feed 18:40:28Z -> last flip
19:29:20Z = **2932 s (48m52s)**. Squash cadence 3.33 s/step (pass 1, 30/9) and 2.29
s/step (pass 2, 32/14); flip cadence 5.11 s/step (pass 1, 46/9) and 9.38 s/step on the
nine relayed pass-2 flips (75/8) or 5.36 s/step if all fifteen commits flipped inside the
window (75/14, hypothesis, NIC). Relayed flip lags n=19, min **169 s**, max **221 s**,
mean **188.47 s**, median **187 s**; sorted series
`169,174,176,178,183,185,185,186,187,187,187,188,188,190,191,194,196,216,221`.
Relayed row ages n=19, min **3445 s** (git47), max **147079 s** (git41), median
**7586 s**, mean **14573.5 s**, spread **42.7x**. The six rows whose `done_at` this brief
does not relay (git16, git15, git20, git19, git17, git18 — other fill cohorts) are
excluded from the lag/age series, never interpolated; their ages to the relayed pass-2
window end 19:29:20Z are bounds of 7635 s-8736 s (tier B bound, not points).

Payload mix (M): **23 study-file additions** totalling **8393 lines** (largest git31 +646,
smallest git48 +120), **2 rule renewals** (`skills/superleader/references/self-improvement-retro.md`
+7-7, git47; `skills/superleader/references/loop.md` +5-5, git34) and **0 code rows** —
**23 of 25 = 92.0% study-class** (the wave-206 drain was 17 of 19 = 89.5% with one code
row). Filing cohorts parsed from the commit subjects: fill17 x10, fill10 x6, fill5 x5,
fill5b x1, fill24 x1, untagged SL-X x1 and SL-C x1 — **six named cohorts in one 48m52s
drain**.

Against the wave-206 drain (its own landed study): the flip-lag band fell from 184-244 s
(mean 207.18 s, median 210 s, n=17) to 169-221 s (mean 188.47 s, median 187 s, n=19); the
drain grew from one 19-commit pass (110 s commit span, 50 s flip span) to two passes of
10 and 15 (30 s and 32 s commit spans, 46 s and 75 s flip spans) with a 14m29s inter-pass
gap.

## Findings

**F1 — The row branch survived the landing, and with it the readiness half; this cut is
the first in the seat's five-link chain with the claim leg measured.** The lander rewrites
the branch into the squash, but the branch itself persists locally
(`refs/heads/burst/t_261212172208349d3c`) and on origin, both at tip `c28d825`, and its
reflog records the pickup (18:07:13Z, created from origin/main), the first commit
(19:05:34Z), the amend into `1b4b575` (19:06:05Z) and the three self-amendments to the
tip (19:06:30Z, 19:08:11Z, 19:08:33Z). The mechanism is citable: the prune deletes only
branches already merged into main (`superleader/branch_prune.py:1-3`,
`superleader/worktree_prune.py:1-3`), and a lander-rewritten row branch is never an
ancestor of main (`git merge-base --is-ancestor c28d825 HEAD` exits 1;
`git branch --merged main` does not list it), so the audit trail survives by the
merge-only rule, not by anyone keeping it on purpose. The blob at the kept tip equals the
blob at the squash (E8), so the trail and the landing describe the same bytes.

**F2 — READY->LANDED is a 1007 s-wide band [194 s, 1201 s], the first under 20 minutes,
and the only missing point is the one `notes_of` deletes.** This seat's earlier cuts of
the same shape: `>216 s` (wave27), `>150 s` (wave174), `>179 s` (r3wave18),
`[0 s, 7550 s]` clock-safe (wave186), `[215 s, 12380 s]` / `[0 s, 12380 s]` (wave206). The
ceiling moved from the row age (12,380 s) to the kept tip commit (1201 s) because the
reflog pins the last push-carrying commit; the floor stays the mechanism floor because
the READY precedes the squash the lander rewrites. What is still missing is exactly the
note's `at`, which the board stores and the only in-repo note reader drops.

**F3 — The `at`-drop is five cuts old and has no red guard, so it is re-formed here
instead of asked again.** `notes_of` (`burst/supervisor.py:102-106`) still returns
`[{'by', 'note'}]` from events the docstring says carry `at`, and no test asserts that a
synthesised note event's `at` survives the read — tests document the loss
(`tests/test_burst_on_ingest_set_1210.py:229`,
`tests/test_claimer_velocity_1210.py:258`) and none enforce the fix. S02 applies: the ask
has failed 3+ wakes with no new evidence, so it becomes a red-test row (ranked lesson 2),
not a sixth note ask.

**F4 — The drain is two passes, and the split is not explained by anything in this
clone.** Ten commits, then fifteen, 869 s apart, six cohorts pooled; pass 2's first commit
is a child of pass 1's last landing (no feed commit between them). The pass-formation
rule is not in the landing decision code read this run
(`superleader/landing_decide.py` is the land/send-back decision), so it is NIC and never
guessed. What is bounded: the audited row's final push came after its tip commit
(19:08:33Z), which is before pass 1's squash pass (19:10:08Z), so the row sat in pass 2
either because its READY landed after pass 1's selection or because the pass rule batches
by something else — both fit the measurement, so neither is asserted.

**F5 — The age spread is 42.7x inside one drain, and its cause is cohort age, not seat
effort.** Ages run 3445 s (git47, filed 18:15:59Z) to 147079 s (git41, filed
2026-12-11T02:22:20Z, the HELP7-released row, 40h51m19s). The fill17 cohort (10 rows)
sits at 7550-7608 s, fill10 at 7555-8896 s, and the two rule rows at 3445/3466 s. The
study-class median age is 7608 s against the rule rows' mean of 3455.5 s — a 2.2x split
inside one 75 s flip window. A pooled land rate would report the cohort queue, not the
lander.

**F6 — The flip leg is 2.6% of the audited row's age and fell again; the long legs are
dispatch and work, now measured for the first time.** Flip->squash lags on this seat's
resolvable commits: 150 s (pool-health, `67c1a62`), 214 s (wave174, `b469c961`), 215 s
(wave186, `5003bf2`) and 194 s here; the drain-wide relayed median fell to 187 s from
wave-206's 210 s. The audited row's age is 35.7% dispatch and 46.2% work with 13.3%
queue; optimising the flip buys at most 194 s on a 2h06m row.

**F7 — The brief's "20 rows" and the measured 25 differ, and the difference is stated,
not resolved.** The two commit passes hold 25 lander commits (M); 19 are this fill's
allocation (B); six are other cohorts (fill5 x4 — git16, git15, git20, git19; fill17 x2 —
git17, git18) whose `done_at` this brief does not relay (NIC). The 20th row's identity is
not resolvable from the clone: git42's row t_2612121722237a94a0 committed 19:26:52Z
between the passes and had not landed at the freeze (its subject is builder-form, not the
lander's `[fillNN] (burst agent ..., row ...)` form) — named as a candidate, never
asserted.

**F8 — First-try with a self-refinement tail the gate never saw as a send-back.** Exactly
one landing squash names the row and no FIX is relayed, so the bounded negative holds;
the kept branch sharpens it: the seat amended its own commit three times across 2m59s
after the first push (the READY-note-in-file, the CHECK output, the live-sha correction),
moving the READY sha from `1b4b575` (P — the landed file's READY paragraph names it and
says a later commit restates it) to `c28d825` (R — the origin ref, whose blob the squash
carries). The lander squashed the tip, so the amendments landed; the gate saw at least
two READY notes, not one, and neither was a FIX.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_2612121930129abec9): git23 allocation done 19:28:34Z; waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped landed >=948 cycle216); BURST mirror-404 claimed-stuck (mirrors arriving); HELP7-released git13 still todo/claimed-silent; "restores open >=50 and every-seat >=1"; each study sized 15-60 min | 2026-12-12 | data (0d) | E7, E10, E13, F4, F5, F7; other-open-rows section |
| S2 | Landed squash `b4aa2604a8c724c89b374420d53ea4fd26058b79` (`git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): parent `3542865`, child `5a2354c`, tree `da219bda`, author == committer 19:25:20Z, 1 file +390, blob `ec7724b3` == blob at HEAD | 2026-12-12T19:25:20Z | tool/git (0d) | E6-E8; F1 |
| S3 | Row branch + reflog for t_261212172208349d3c (`git reflog show`, `for-each-ref`, `rev-parse`): created from origin/main 18:07:13Z; `03b3b8c` 19:05:34Z (+383, unreachable, `git fsck`); `1b4b575` 19:06:05Z (+385); `366d580` 19:06:30Z; `8ba5c41` 19:08:11Z; `c28d825` 19:08:33Z tip (+390 total); local and origin refs both at `c28d825` | 2026-12-12T18:07:13Z-19:08:33Z | tool/git (0d) | E2-E5; F1, F2, F8 |
| S4 | Drain replay: `git rev-list --first-parent 1e04f00..HEAD` = 25 (feed `1e04f00` 18:40:28Z; pass-2 first commit `8794594`^ = `029d793`, pass 1's last); committer stamps 19:10:08Z-19:10:38Z and 19:25:07Z-19:25:39Z; one file each; numstat mix 23 studies (+8393) + 2 rule renewals; cohort tags parsed from subjects | 2026-12-12 | tool/git (0d) | batch table; F4, F5, F7 |
| S5 | Push-path code read: `notes_of` drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py:102-106`); `SEEN:` + `READY <branch> <sha12>` posted by the push path (`:535-538`, sha from `git rev-parse HEAD` at `:535`); `push_branch` force-pushes HEAD (`:167-180`); one parser/writer for the note kinds (`superleader/ready_note.py`); land-gate READY/SEEN/FIX parsers (`superleader/land_gate.py:45-58`) | 2026-12-12 (read this run) | tool (0d) | E3-E4; F2, F3 |
| S6 | Prune code read: merged-only deletion (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`); the kept tip is not an ancestor of main (`git merge-base --is-ancestor c28d825 HEAD` exit 1; `git branch --merged main` excludes it) | 2026-12-12 (read this run) | tool (0d) | F1; ranked lesson 1 |
| S7 | Landed payload `studies/git23-wave206-landing-1212.md` (this row's own predecessor study): its READY paragraph naming sha `1b4b575` with the "later commit restates it" caveat (P); its bound-only READY->LANDED under two floors; its CHECK record (grep 38, freshness dated=14 oldest=2026-12-10, suite 5093 passed) | 2026-12-12 | tool (0d) | E4, E12; F2, F8 |
| S8 | Same-seat predecessor chain: `studies/git23-wave186-landing-1212.md` (row t_261212134754430ac3, commit `5003bf2`, 17:10:39Z, flip 17:14:14Z, [0, 7550] s), `studies/git23-wave174-landing-1212.md` (row t_2612121138067e11d0, commit `b469c961`, flip 13:43:56Z), `studies/git23-pool-health-zero-open-probe-1212.md` (row t_261212103406e45bc2, commit `67c1a62`, flip 11:27:52Z) | 2026-12-12 | tool (0d) | E14; F2, F6 |
| S9 | `at`-drop documentation count with no surviving-`at` assertion (`grep -rn 'notes_of' tests/`, this clone, measured 2026-12-12): `tests/test_burst_on_ingest_set_1210.py:229`, `tests/test_claimer_velocity_1210.py:258` and siblings name the loss; none enforce it | 2026-12-12 | tool (0d) | F3; ranked lesson 2 |
| S10 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F5 |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |
| S12 | Between-passes sibling commit: git42's `9f4e7a1` (row t_2612121722237a94a0, author/committer git42 19:26:52Z, on `origin/burst/t_2612121722237a94a0`, not an ancestor of HEAD at freeze) | 2026-12-12T19:26:52Z | tool/git (0d) | F7 |

Dated tally: S1-S12 = 12 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source):
duration arithmetic, spans, ratios, cadences, medians, means, the 92.0% class fraction,
the 42.7x spread.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's wave-206 cut): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** =
measurability created, or a wrong number prevented, on the next similar wave; **D** =
decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat of a prior cut's ask (S02 re-forms a 3+-wake failure; 5 = re-formed).
Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Keep the row branch and its reflog until after the flip, and publish READY->LANDED as the band [tip-commit, flip].** The branch is the only surviving copy of the readiness half (F1, F2): this cut's 1007 s-wide band exists only because `burst/t_261212172208349d3c` survived, and it survives only because the prune deletes merged branches while a lander-rewritten row branch is never merged (S6). Make that explicit before any "cleanup" deletes unmerged `burst/` refs — a guard or test, red then green (S07) — and print the band with its floor convention named in every landing study. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Re-form the `at`-drop as a red-test row, not a sixth note ask.** One line of comprehension drops the event `at` the board already stores (`burst/supervisor.py:102-106`); no test asserts it survives (F3, S9). Red first: a synthesised note event's `at` must fail through `notes_of` today and pass after the one-line change; then green. This is the durable fix for the point value that lesson 1's band only bounds. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Split the landing report by class and cohort, parsed from the subject prefix.** 23 of 25 rows are studies (92.0%) with a 42.7x cohort-age spread inside one drain (F5); the wave-206 drain was 89.5% study-class. No pooled land rate can hide a study backlog twice. | 3 | 4 | 5 | 5 | 3 | **20** |
| 4 | **Refill on the last flip, not the census probe; read a zero-OPEN probe inside a drain as a claims census.** This row was filed 52 s after the last drain flip (19:29:20Z -> 19:30:12Z) and 149 s after the 19:27:43Z probe, which already showed OPEN=0 while pass 2 had not flipped yet (E13). The supervisor already sees the flip, so the next filing can be computed from it. | 4 | 3 | 4 | 4 | 4 | **19** |
| 5 | **Publish the drain as passes with both spans and both cadences; name the pass rule or mark it NIC.** 10 then 15 commits, 30 s and 32 s squash spans, 46 s and 75 s flip spans, 869 s inter-pass gap (F4). The pass rule is not in this clone's landing code, so a future audit should not re-derive or re-guess it. | 2 | 4 | 4 | 4 | 5 | **19** |
| 6 | **Stop treating the flip leg as the place to optimise; publish its band with both spans.** Median lag 187 s (n=19) against wave-206's 210 s, while the flip is 2.6% of the audited row's age and its dispatch+work legs are 81.9% (F6). | 2 | 3 | 5 | 5 | 2 | **17** |

**Winner: lesson 1 first — keep the row branch and its reflog until after the flip and
publish the READY->LANDED band.**
First executable step: (a) add the guard that refuses to delete an unmerged row branch —
red first on a synthesised `burst/<rid>` ref that is not merged into main (fails today if
anything deletes it; green against `superleader/branch_prune.py`/`worktree_prune.py`'s
merged-only rule), then keep; (b) in each landing study, print READY->LANDED as
[kept-tip commit second, flip second] from `git reflog` plus the relayed `done_at`, with
the floor convention named — three git commands, no new tool; (c) lesson 2's red test is
the durable fix for the point value and belongs to the next burst code row, not to
another note. Lessons 3-5 keep the wave report honest about classes, cohorts and passes;
lesson 6 stops effort going to the 194 s leg.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill19 brief, cited at the 2026-12-12T19:27:43Z probe and never
re-measured: BURST rows are mirror-404 claimed-stuck with mirrors arriving (recovery
pending — a claimed row showing the same waits for BRIEF-MIRROR or a leader slice rather
than rebuilding the brief; this row's brief was readable, so no mirror wait applied);
HELP7-released rows have git13 still todo/claimed-silent with pickup pending, the others
landed; scoped landed >=948 (cycle216). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the 19 relayed `done_at` values, the probe, other-open-rows, scoped
  landed, the "20 rows" count) are brief-relayed, not read from a live board this run.
- Filing instants rest on the row-id decode (S10); every age and cohort leg inherits that
  proxy.
- The six non-relayed rows' flips are NIC; their ages to the window end are bounds,
  labelled as such, never points.
- The READY second is NIC; the band [194 s, 1201 s] names both floors (mechanism,
  clock-safe) rather than mixing them. The reflog pins commit instants, not the push
  instant: no remote-ref reflog exists for this branch (measured: no entries under
  `logs/refs/remotes/origin/` for it), so the last push is bounded [19:08:33Z, 19:25:20Z].
- The push count (>= 2: post-`1b4b575` and post-`c28d825`) is inferred from the file's
  READY paragraph (P) and the origin ref (M); a single late push would also fit the refs,
  so the first READY's sha is P-quoted, not M-measured.
- `03b3b8c` (the pre-amend first commit, +383) is unreachable at the freeze; a `gc` would
  drop it, after which the first-commit instant rests on `1b4b575`'s author date
  (19:05:34Z — identical here, since the amend kept the author date).
- Branch and reflog retention is a property of this clone's worktree layout and the
  merged-only prune; another environment that deletes unmerged branches would break the
  chain, which is exactly why lesson 1 ranks first.
- git42's row (t_2612121722237a94a0) is a candidate for the brief's 20th row, never
  asserted; the 20-vs-25 gap is stated, not resolved.
- The pre-existing harness edit to `opencode.json` (seat config, no secret literal,
  present at the freeze) is not this row's work and is left unstaged;
  `git status --porcelain` after this row's commit shows it unstaged plus nothing of
  mine.

## FILES

studies/git23-wave216-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave216-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave216-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave216-landing-1212.md`
  -> **37**, exit 0 (>= 5 satisfied, Done-when 1; measured on the committed file
  2026-12-12T20:19Z this session — the count was 33 before the committed-state re-run
  bullet below was added, and the value pasted here is the final file's).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave216-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git23-wave216-landing-1212.md: dated=16
  oldest=2026-12-10 reference=2026-12-12` (measured 2026-12-12T20:12:47Z, this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 71.15s
  (0:01:11)**, exit 0 (checker sub-agent run 2026-12-12T19:58:50Z-20:00:10Z, verbatim last
  line; this study adds no code, so the result is the baseline suite).
- Full suite re-run on the committed state (HEAD `958922e`): `python3 -m pytest -q` ->
  **5093 passed, 4 skipped, 312 xfailed in 63.15s (0:01:03)**, exit 0 (checker sub-agent
  run 2026-12-12T20:14:08Z-20:17:58Z, verbatim; a second instrumented run in the same
  window observed `__PYTEST_EXIT__=0` and its plain twin's last line was
  `5093 passed, 4 skipped, 312 xfailed in 63.50s (0:01:03)`). After the run
  `git rev-parse HEAD` = `958922eff00f8292158b27edf78c1a4049227517` and
  `git status --porcelain` is the one pre-existing ` M opencode.json` line.
- `git status --porcelain` read beside the suite run (verbatim, one line):
  ` M opencode.json` — the pre-existing harness seat-config edit, left unstaged per the
  seat precedent and named in Risks; before this row's commit the same read also carried
  `?? studies/git23-wave216-landing-1212.md` (this row's only added file, committed and
  named again in the READY note below).

## READY

READY: branch `burst/t_2612121930129abec9`; sha `c0d3fc4` — the commit that first added
this file alone (1 file +446; a later commit on this row states that sha here, so this
one is not its tip). The supervisor push records the pushed tip and the lander rewrites
it on landing. The brief CHECK, freshness tool and full-suite outputs above go on the row
note with the READY, per Done-when 3.

## FILES

studies/git23-wave216-landing-1212.md (new — this file only)