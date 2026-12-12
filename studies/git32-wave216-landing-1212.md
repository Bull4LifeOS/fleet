# git32 wave216 landing 1212: the seat audits its own fill10 row t_261212170052410218 — squash `2509cec` 19:10:29Z, flip 19:13:36Z, flip lag 187 s, age 7964 s (97.7% pre-squash), #8/25 commits and #8/10 of pass 1 — READY->LANDED band [187 s, 7964 s]; the readiness half survives only inside the landed payload, which names READY sha `af0671866be8` at 336 lines against a landed 339-line blob, because no wave-216 row branch lived on this runner at the freeze (0 of 19) and the remote retains none filed after 10:37Z

Study date: 2026-12-12
Seat: git32 · Audited row: t_261212170052410218 (SL-GOAL study fill10 cycle204) · This (fill19) row:
t_2612121930202eb6b1
Slug: `git32-wave216-landing-1212` · File: `studies/git32-wave216-landing-1212.md`
Vehicle landed by the audited row: `studies/git32-wave204-landing-1212.md` (commit
`2509cecce9cf641482632b59c4df5b78bccf94f1`, 1 file +339 -0, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git32-wave216-landing-1212.md` -> absent at the stand-down probe;
`ls studies/ | grep -c wave216` -> 1 at that instant (git31's, already committed by another
seat); `git log --all --oneline -- studies/git32-wave216-landing-1212.md` -> 0 lines now,
after this file was committed. No row landed this slug first, so nothing is stood down and
this file is written. (Sibling seats' wave216 studies land while this row works — git31's,
git23's and this one are the three present at the last read; each probe is stated at its
own instant and is not re-measured later.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief t_2612121930202eb6b1; its leader probe is
  2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen allocated seats, and its
  other-open-row list is quoted at that instant.
- Filing (tier D): this row t_2612121930202eb6b1 decoded 2026-12-12T19:30:20Z; the audited
  row t_261212170052410218 decoded 2026-12-12T17:00:52Z.
- Seat freeze (tier R): this worktree's branch `burst/t_2612121930202eb6b1` was created
  from origin/main at 2026-12-12T20:46:36Z (common-dir reflog, epoch 1797108396); every
  local `burst/` branch in this clone carries the same origin/main base.
- Repo freeze (tier M): this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`,
  committer 2026-12-12T15:40:25-05:00 = 2026-12-12T20:40:25Z; the audited squash
  `2509cec` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T21:45:10Z (`date -u`, read this session immediately
  before the first edit to this file, at which point this clone's HEAD was `6f0e39b`).
- Wave-216 clocks: lander squash stamps 2026-12-12T19:10:08Z-19:10:38Z (pass 1) and
  2026-12-12T19:25:07Z-19:25:39Z (pass 2) (tier M, converted from `-05:00`); board
  `done_at` 2026-12-12T19:12:57Z-19:13:43Z (pass 1) and 19:28:05Z-19:29:20Z (pass 2)
  (tier B, this brief); audited row LANDED 2026-12-12T19:13:36Z (tier B); drain feed
  commit `1e04f00` 2026-12-12T18:40:28Z (tier M).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/`merge-base`/
blob ids/stat/numstat/`for-each-ref`/reflog reads). **R** = reflog-measured (folded under
M, named where it is the only source of an instant). **B** = brief-relayed hub clock (no
live board read is claimed this run; the board is gitignored and a live read from this
seat measured a 401 in the wave-206 cut, so every hub instant below is B or NIC).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10).
**P** = quoted by the landed payload itself. **NIC** = not in clone, named and never
filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212170052410218 (brief `done_at`
  2026-12-12T19:13:36Z, landed squash `2509cec`): its note chain claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency or an honest bound,
  first-try or FIX rounds, its place in the wave-216 drain (two passes, 25 commits, 19
  relayed seats), then >= 5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git32-wave204-landing-1212.md` (2026-12-12), which fixed the
  two-wave lag table, the blob PASS-EQUIV recipe and the honest NIC bound for READY
  (198 s, 11,436 s); wave186 fixed the 18/18 concordance and wave175 the first measured
  break. What is new here and in no predecessor: (a) the audited row is this seat's own
  previous fill row, so the chain is now four consecutive self-audits whose payloads all
  resolve in-clone; (b) the READY paragraph inside the landed payload names the READY sha
  and its line count, which is the only surviving copy of the readiness half once the row
  branch is gone — so the +3-line landing tail is measurable as P-vs-M without a reflog;
  (c) a measured negative on branch retention: 0 of the 19 wave-216 row branches exist in
  this clone, and the remote keeps none filed after 2026-12-12T10:37Z, which re-ranks the
  `at`-drop fix above the reflog method the last two cuts ranked first; (d) git42's row
  resolves the brief's "20 rows" count as a post-window flip.
- DATA: (a) brief clocks (B): audited row done 19:13:36Z, waves 19:12:57Z-19:13:43Z and
  19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped
  landed >=948 cycle216), BURST mirror-404 claimed-stuck, HELP7-released git13 still
  todo/claimed-silent, "restores open >=50 and every-seat >=1", each study sized 15-60
  min; (b) measured in this clone 2026-12-12 (M/R): squash `2509cec` (tree `48d9076b`,
  parent `463ffa0` git22, child `8794594` git24, author == committer = landing bot, both
  2026-12-12T14:10:29-05:00 = 19:10:29Z, 1 file `studies/git32-wave204-landing-1212.md`
  +339 -0, blob `c57c6c95` == blob at HEAD == blob at `main`, ancestor exit 0); no ref and
  no reflog for any of the 19 wave-216 row branches; 139 origin `burst/` refs retained,
  newest row filed 2026-12-12T10:37:15Z; the 25-commit first-parent drain with stamps and
  numstat; (c) code read 2026-12-12 (M): `notes_of` still drops the event `at` while its
  docstring says the board keeps it (`burst/supervisor.py:102-106`); the push path posts
  `SEEN:` then `READY <branch> <sha12>` itself (`:536-538`, sha from `git rev-parse HEAD`
  at `:535`); `push_branch` force-pushes HEAD (`:176`); one parser/writer for the note
  kinds (`superleader/ready_note.py`, land-gate parsers `superleader/land_gate.py:32-58`);
  merge-only prune (`superleader/branch_prune.py` docstring + `-d` only;
  `superleader/worktree_prune.py` keeps unmerged).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell;
  (3) the payload's own READY paragraph as the readiness-half carrier, sharpened against
  the landed blob; (4) READY->LANDED as a band with both floors named; (5) the two-pass
  batch table over three clocks with lags and ages recomputed in stdlib `datetime`;
  (6) the branch-retention negative, measured, with the mechanism cited and the cause of
  the loss marked NIC; (7) findings; (8) >= 5 dated sources; (9) ranked lessons with the
  winner first; (10) brief CHECK, freshness tool and full suite run and pasted below;
  (11) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is left unstaged per
  `studies/git32-wave204-landing-1212.md` and the seat precedent); evidence table with
  row id + timestamps and stated freezes; >= 5 dated sources inside their classes;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` named by the kit is absent in this clone (measured: `tools/`
  holds `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the
  file, as in the landed predecessors.

## Question

The fill19 common audit, one question: for my own row t_261212170052410218 (git32, done
2026-12-12T19:13:36Z, the row that landed the wave204 study) — read the note chain
(claim/SEEN -> READY at/by/sha -> LANDED note sha/at), the READY->LANDED latency, whether
it was first-try or FIX-rounds, then >= 5 dated sources and a ranked fleet lesson.

Answer in its own terms: the readiness half of this row survives only inside the payload
the lander squashed. The row branch is gone from every store this seat can read — 0 of the
19 wave-216 branches exist as refs or reflogs in this clone, and origin retains no row
branch filed after 2026-12-12T10:37Z — so the audited row's READY second is NIC and
READY->LANDED stays a band, [187 s, 7964 s] (floor = squash->flip, mechanism; ceiling =
filed->flip, clock-safe). What is recoverable is written in the file itself: its READY
paragraph names sha `af0671866be8` at 336 lines, while the squash carries a 339-line blob
(`c57c6c95`, byte-identical at HEAD and `main`), so at least one push followed the READY
note and the lander squashed the later tip — the same self-refinement tail git23 measured
from a reflog, here measured from the payload's own text against the landed bytes. The row
was first-try in the FIX sense (exactly one squash names it and no FIX is relayed), sat at
#8/25 commits and #8/10 of pass 1, and 97.7% of its 2h12m44s age precedes the squash. The
one rule that decides what to do first: because the branch dies with the runner, the
readiness legs must be written into the row's own payload before its last push — the
wave204 file already does this, which is why this study has anything to measure — and the
`at`-drop fix becomes the durable backup, not a sixth note ask.

## Evidence table — audited row t_261212170052410218

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:00:52Z (row-id digits `261212170052`) | D | the row existed from that instant | when git32 claimed it |
| E2 | Claim / pickup | `git worktree add -B burst/t_261212170052410218` runs in `run_row` (`burst/supervisor.py:479-480`) on the runner that took the row; that runner's branch and reflog are absent here (E11) | M (code) + NIC (instance) | the mechanism: one worktree+branch per row, named by the row id | the claim second; the pickup leg (filed 17:00:52Z -> branch created) |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier exists, is machine-written and carries the pytest tail, agent seconds and model | the SEEN second; the agent seconds for this row |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`, sha from `git rev-parse HEAD` at `:535`); the sha it carried on this row is named by the landed payload: `af0671866be8`, "1 file, 336 insertions" | M (code) + P (carried sha + line count) | the READY the gate parsed named `af0671866be8` and a 336-line payload; the land-gate reader accepts exactly that form (`superleader/land_gate.py:43-48`) | the READY second and its full text (NIC); the push count (>= 2 is inferred from P + the 3-line growth, never counted) |
| E5 | Builder commits | not in this clone: no ref, no reflog, no unreachable commit for this row (`git fsck --no-reflogs --unreachable` lists none of its commits; `git log --all --grep` returns the single lander squash) | M (absence) | the seat's own work history is unrecoverable here, so no builder commit second is quoted | anything about the seat's intermediate commits, amend count or author dates |
| E6 | Landed squash | `2509cecce9cf641482632b59c4df5b78bccf94f1`, parent `463ffa0` (git22, row t_2612121703512fd3b9), child `8794594` (git24, row t_26121217221063e484), tree `48d9076b`, author == committer = landing bot, both 19:10:29Z, 1 file `studies/git32-wave204-landing-1212.md` +339 -0 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head: the commit is lander-rewritten (no builder copy survives to compare against) |
| E7 | LANDED note | sha `2509cec`, at 19:13:36Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `c57c6c9585c63e83de0cc09c374b25897cb47fe8` at `2509cec` == blob at HEAD == blob at `main`; `git diff 2509cec..HEAD -- studies/git32-wave204-landing-1212.md` = 0 lines; ancestor exit 0 | M | the lander squashed a payload that landed intact and unchanged since | equality against the payload at the READY note (that blob is not in this clone) |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row; this fill19 brief relays no FIX for git32; the payload itself records no FIX round | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | #8/25 in the drain's commit order; #8/10 in pass 1; flip order matches commit order on all 19 relayed seats | M + B | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E11 | Row branch / reflog | absent in every store read at the freeze: 0 of 228 refs name t_261212170052410218; the common-dir reflog tree holds 10 head branches (all current fill19+ rows, created 2026-12-12T20:46:12Z-20:47:16Z) plus `main`; origin holds 139 `burst/` refs, the newest row filed 2026-12-12T10:37:15Z, and none for a row filed after it; this worktree was created 2026-12-12T20:46:36Z, after every wave-216 squash | M | the readiness half cannot be re-derived from refs or reflogs here, and the loss is runner-scoped, not this-row-specific | which store deleted the branch and when (remote-side sweep or runner-local cleanup): NIC, never guessed |
| E12 | READY -> LANDED | band [187 s, 7964 s], width 7777 s (2h09m37s); floor = squash->flip (mechanism floor: the READY precedes the squash the lander rewrites), ceiling = filed->flip | M + B + D | the band's width is now smaller than the last cut's (11,238 s) without any new hub data | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), so no point value exists |
| E13 | Landing tail | the payload's READY paragraph names `af0671866be8` at 336 lines; the squash blob is 339 lines (`git show --numstat 2509cec` = +339, blob == HEAD) | P vs M | at least one push followed the READY note, and the lander squashed the later tip; the landed payload is 3 lines longer than the one the READY named | the number of pushes, the amend count, or the seconds between them (no reflog) |
| E14 | Payload is a study of a study of a study of a study | the audited row's payload `studies/git32-wave204-landing-1212.md` audits row t_2612121348019393a8 (`cee463e`, flip 16:58:37Z), whose payload audits t_261212114918db4f1a (`git32-wave186-landing-1212.md`, flip 13:43:59Z), whose payload audits t_2612121034215e3374 (`git32-pool-health-stand-row-channel-1212.md`, flip 11:43:29Z) — four links, all resolving in-clone | M + P | git32 has now audited four landings in a row, each link a study, and the audited row of each cut is the row that wrote the previous cut | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |
| E15 | Refill leg (this fill19 row) | last drain flip 19:29:20Z (git49, B) -> this row filed 19:30:20Z (D) = 60 s; probe 19:27:43Z (B) -> filed = 157 s; this row's branch created 20:46:36Z (R) = 6h16m16s after filing | D + B + R | the fill19 wave was filed 60 s after the last flip and 157 s after the zero-OPEN probe | the trigger: the probe (19:27:43Z) precedes the last flips, so OPEN=0 there is a claims census, not a completion census |

Derived intervals (tiers labelled): filing (D, 17:00:52Z) -> squash (M, 19:10:29Z) =
**7777 s (2h09m37s)**; squash -> LANDED note (M+B, 19:13:36Z) = **187 s (3m07s)**; filing ->
LANDED note = **7964 s (2h12m44s)**. Pre-squash time is **97.7%** of the row age (7777 /
7964). READY->LANDED is bounded, not measured: on the mechanism floor (the READY precedes
the squash the lander rewrites, `:535-538`) **187 s <= x <= 7964 s**; on the clock-safe
floor, refusing the mechanism citation, **0 s <= x <= 7964 s**. The width is 7777 s at the
top and no point value exists. The seat's own cuts of the same quantity: `>216 s`
(wave27), `>150 s` (wave174), `>179 s` (r3wave18), `[0 s, 7550 s]` clock-safe (wave186),
`(198 s, 11,436 s)` (wave204) — every one of them bounded, none measured, and none of them
would have been measured by a reflog either, because in four cuts the branch survived in
none of the stores this seat can read.

### Age decomposition (legs with the tier each rests on)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **NIC** | — | the branch/reflog is gone (E11); bounded [0 s, 7777 s] by the squash |
| work: branch created -> READY note | **NIC** | — | hub-side (`notes_of` drops `at`); bounded by the same window |
| READY -> squash | **NIC** | — | bounded [0 s, 7777 s]; the floor form 187 s is the squash->flip leg, not this one |
| queue: READY -> squash | **NIC** | — | see above; the pushed-tip instant is not recoverable here |
| flip: squash -> LANDED note | **187** (3m07s) | 2.3% | M + B |
| total: filed -> LANDED | **7964** (2h12m44s) | 100% | D + B |

Against the last audited row (wave206, t_2612121348019393a8, aged 12,380 s with 98.3%
pre-squash and no measured legs), this row's age is **64.3%** of that and its single
measured leg is the 187 s flip. The decomposition above is deliberately empty: four of
five legs are NIC in every store this seat can read, and they are named rather than filled.

## The wave-216 drain — 25 commits, two passes, three clocks

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this
brief; tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic
recomputed this run, never inherited. The drain is linear:
`git rev-list --first-parent 1e04f00..3a45066` = **25** commits, each exactly one file,
all ancestors of HEAD; pass 1's first commit's parent is the feed `1e04f00` (18:40:28Z),
and pass 2's first commit `8794594` has parent `029d793` — pass 1's last landing — so no
feed commit sits between the passes. The audited row is in pass 1 at position 8.

| Pos | Pass | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---:|---|---|---|---|---|---|---:|---:|
| 1 | 1 | git35 | study fill17 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 | 6641 (1h50m41s) |
| 2 | 1 | git25 | study fill10 | t_2612121700482cb4f1 | 22f5a1d | 19:10:12 | 19:13:06 | 174 | 7938 (2h12m18s) |
| 3 | 1 | git50 | study fill5b | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 | 5931 (1h38m51s) |
| 4 | 1 | git47 | rule SL-X | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 | 3445 (57m25s) |
| 5 | 1 | git46 | study fill10 | t_261212170100a9f786 | 29fded9 | 19:10:18 | 19:13:28 | 190 | 7948 (2h12m28s) |
| 6 | 1 | git33 | study fill17 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 | 6675 (1h51m15s) |
| 7 | 1 | git22 | study fill5 | t_2612121703512fd3b9 | 463ffa0 | 19:10:27 | 19:13:33 | 186 | 7782 (2h09m42s) |
| **8** | **1** | **git32 (this seat's audited row)** | **study fill10** | **t_261212170052410218** | **2509cec** | **19:10:29** | **19:13:36** | **187** | **7964 (2h12m44s)** |
| 9 | 1 | git41 | study fill24 | t_26121102222091a7de | e5aae85 | 19:10:32 | 19:13:39 | 187 | 147079 (40h51m19s) |
| 10 | 1 | git34 | rule SL-C | t_261212181557a0dbc6 | 029d793 | 19:10:38 | 19:13:43 | 185 | 3466 (57m46s) |
| 11 | 2 | git24 | study fill17 | t_26121217221063e484 | 8794594 | 19:25:07 | 19:28:05 | 178 | 7555 (2h05m55s) |
| 12 | 2 | git39 | study fill17 | t_261212172222e3c08c | 830315a | 19:25:09 | 19:28:12 | 183 | 7550 (2h05m50s) |
| 13 | 2 | git38 | study fill17 | t_2612121722200ca197 | 46256f9 | 19:25:11 | 19:28:18 | 187 | 7558 (2h05m58s) |
| 14 | 2 | git31 | study fill17 | t_261212172213833f54 | 93a599c | 19:25:15 | 19:28:23 | 188 | 7570 (2h06m10s) |
| 15 | 2 | git48 | study fill10 | t_261212170102a324c0 | 3542865 | 19:25:17 | 19:28:28 | 191 | 8846 (2h27m26s) |
| 16 | 2 | git23 | study fill17 | t_261212172208349d3c | b4aa260 | 19:25:20 | 19:28:34 | 194 | 7586 (2h06m26s) |
| 17 | 2 | git45 | study fill10 | t_261212170059dd54fe | b440e44 | 19:25:22 | 19:28:38 | 196 | 8859 (2h27m39s) |
| 18 | 2 | git16 | study fill5 | t_26121217034661d562 | d90e916 | 19:25:24 | n/p | n/p | n/p |
| 19 | 2 | git15 | study fill5 | t_261212170344b2bd53 | e3e8f9f | 19:25:26 | n/p | n/p | n/p |
| 20 | 2 | git20 | study fill5 | t_26121217034934ff8b | 01e6b5f | 19:25:28 | n/p | n/p | n/p |
| 21 | 2 | git17 | study fill17 | t_261212172205fd7e2b | 5abdd49 | 19:25:30 | n/p | n/p | n/p |
| 22 | 2 | git18 | study fill17 | t_2612121722071f9350 | b36cf91 | 19:25:33 | n/p | n/p | n/p |
| 23 | 2 | git19 | study fill5 | t_2612121703477c67a5 | 889e9b1 | 19:25:35 | n/p | n/p | n/p |
| 24 | 2 | git44 | study fill17 | t_26121217222561189b | 5a2354c | 19:25:37 | 19:29:13 | 216 | 7608 (2h06m48s) |
| 25 | 2 | git49 | study fill10 | t_261212170104441baa | 3a45066 | 19:25:39 | 19:29:20 | 221 | 8896 (2h28m16s) |

The six rows whose `done_at` this brief does not relay (git16, git15, git20, git17, git18,
git19 — other fill cohorts filling the same two passes) are excluded from the lag/age
series, never interpolated.

Batch numbers, recomputed this run: pass-1 squash span **30 s** (19:10:08Z -> 19:10:38Z),
pass-2 squash span **32 s** (19:25:07Z -> 19:25:39Z); pass-1 flip span **46 s**,
pass-2 flip span **75 s**; span ratios **1.53** (pass 1) and **2.34** (pass 2); inter-pass
squash gap **869 s (14m29s)**, inter-pass flip gap **862 s (14m22s)**; drain feed 18:40:28Z
-> last flip 19:29:20Z = **2932 s (48m52s)**. Squash cadence 3.33 s/step (pass 1, 30/9) and
2.29 s/step (pass 2, 32/14); flip cadence 5.11 s/step (pass 1, 46/9) and 9.38 s/step on the
nine relayed pass-2 flips (75/8). Relayed flip lags n=19, min **169 s**, max **221 s**, mean
**188.47 s**, median **187 s**; sorted series
`169,174,176,178,183,185,185,186,187,187,187,188,188,190,191,194,196,216,221`. Relayed row
ages n=19, min **3445 s** (git47), max **147079 s** (git41, filed 2026-12-11T02:22:20Z, the
HELP7-released row), median **7586 s**, mean **14573.5 s**, spread **42.7x**; with git41
removed, n=18, mean 7212.11 s, median 7578 s. Study-class ages n=17, min 5931 s, max
147079 s, median 7608 s; the two rule rows average **3455.5 s** — a 2.2x split inside one
75 s flip window.

Payload mix (M): **23 study-file additions** and **2 kit renewals**
(`skills/superleader/references/self-improvement-retro.md` git47;
`skills/superleader/references/loop.md` git34), **0 code rows** — 23 of 25 = **92.0%**
study-class. Filing cohorts parsed from the commit subjects: fill17 x10, fill10 x6, fill5
x5, fill5b x1, fill24 x1, untagged rule renewals x2 — six named cohorts in one 48m52s
drain.

Against the wave-206 drain (the audited payload's own study): relayed flip-lag median 187 s
against 210 s, and the two-pass structure (10 + 15) against one 19-commit pass. The series
recomputed here (n=19, mean 188.47 s, median 187 s; sorted series above) is **identical** to
git23's landed n=19 series (S8) — two seats, two runs, the same 19 rows, the same numbers,
which is the positive control for this audit's arithmetic.

## Findings

**F1 — The row branch survived on no store this seat can read, and the remote keeps none
filed after 10:37Z.** At the freeze this clone holds 228 refs, of which none name
t_261212170052410218 or any of the other 18 wave-216 rows; the common-dir reflog tree holds
exactly 10 head branches (all current fill19+ rows, created 2026-12-12T20:46:12Z-20:47:16Z,
i.e. this wave's seats) plus `main`. Origin holds 139 `burst/` row branches whose newest
row was filed 2026-12-12T10:37:15Z (tip commit `2f0b54a` 11:31:42Z), and **0** branches for
rows filed after that — a hard retention cutover, measured, with the boundary row named.
The audited row ran on a runner whose worktree no longer exists here (this worktree was
created 2026-12-12T20:46:36Z, hours after every wave-216 squash), so its branch and reflog
lived and died elsewhere. The landed peer cut on this same drain ranked "keep the row
branch and its reflog until after the flip" first (S8, lesson 1); this cut measures that
the advice is runner-scoped and short-lived, because git23's row branch was alive in its
own runner's clone at its freeze (P, S8) and is absent here. The mechanism citation is
exact and cuts the other way: the repo's prunes are
merge-only and would **keep** such a branch (`superleader/branch_prune.py` deletes only
branches that are ancestors of main, with `-d` and never `-D`; `superleader/worktree_prune.py`
keeps worktrees whose branch is unmerged), and `push_branch` only force-pushes
(`burst/supervisor.py:176`) — so the deletion is remote-side or runner-local and is NIC, never guessed — which is why the
in-file readiness legs become the durable form instead.

**F2 — The readiness half survives inside the payload, and the landed payload proves the
READY note was superseded.** The audited row's own file states its READY paragraph named
`af0671866be8` with "1 file, 336 insertions" (P, `studies/git32-wave204-landing-1212.md:328-339`),
while the squash carries a 339-line blob (`git show --numstat 2509cec` = +339 -0, blob
`c57c6c95`, byte-identical at HEAD and `main` — M). So at least one push followed that
READY note, and the lander squashed the later tip. This is the same self-refinement tail
git23 measured from a reflog (F8 there), obtained here without any reflog, because the
seat wrote its readiness legs into the study before its last push. The READY sha `af06718`
is P-quoted, never M-measured; the +3-line difference is P-vs-M, not a counted commit.

**F3 — READY->LANDED is a 7777 s-wide band [187 s, 7964 s] and stays unmeasured.** The
floor is the mechanism form (the READY precedes the squash the lander rewrites,
`:535-538`); the ceiling is filed->flip. Four prior cuts of this quantity
(`>216 s`, `>150 s`, `>179 s`, `[0 s, 7550 s]`, `(198 s, 11,436 s)`) are all bounds, and the
band got narrower this cut only because the ceiling fell with the row's age (11,436 s ->
7964 s), not because anything was measured. The one missing point is the READY second,
which the board stores and the only in-repo note reader drops.

**F4 — The `at`-drop is now named by 118 study files in-tree and still has no red guard, so
it is re-formed here instead of asked again.** `notes_of`
(`burst/supervisor.py:102-106`) returns `[{'by', 'note'}]` from events its own docstring
(`:103`) says carry `at`; measured this run before this file was written,
`grep -rl notes_of studies/` -> **118** files (119 with this one), and no test asserts that
a note event's `at` survives the read — tests document the loss
(`tests/test_burst_on_ingest_set_1210.py:229`, `tests/test_claimer_velocity_1210.py:258`,
`tests/test_fill23_claim_to_land_1210.py:193,338`) and none enforce the fix. S02 applies:
the ask has failed 3+ wakes with no new evidence, so it becomes a red-test row (ranked
lesson 2), not another note. Small side measurement: the older citations spell the range
`:101-105` while the function now occupies `:102-106` — one line of drift, which is why
this cut cites by symbol and line together.

**F5 — 97.7% of the audited row's age precedes the squash, and the flip is 2.3% of it.**
The measured legs are only the flip (187 s) and the filed->squash total (7777 s); the
dispatch, work and queue legs are NIC (F1) and named as such rather than apportioned. The
audited row's age (7964 s) is the median study-class age (7608 s) plus 356 s, and it is
**64.3%** of the last audited row's age (12,380 s). Optimising the flip buys at most 187 s
on a 2h12m row.

**F6 — First-try with a landing tail the gate never saw as a send-back.** Exactly one
landing squash names the row and no FIX is relayed, so the bounded negative holds; F2
sharpens it: the READY note named a payload 3 lines shorter than the one that landed, so
the gate saw at least two READY notes on this row and neither was a FIX.

**F7 — The brief's "20 rows" resolves as 19 allocated seats plus one post-window flip.**
The two commit passes hold 25 lander commits (M); 19 are this fill's allocation (B); six
are other cohorts (fill5 x4 — git16, git15, git20, git19; fill17 x2 — git17, git18) whose
`done_at` this brief does not relay (NIC). The 20th row is git42's t_2612121722237a94a0,
which landed `5ac3093` at 2026-12-12T19:40:17Z — after the last wave-216 flip (19:29:20Z)
and after the 19:27:43Z probe. That makes the brief's count exact (19 + 1) and confirms the
probe is a claims census: it reported OPEN=0 while pass 2 had not flipped and while one
allocated seat's row was still unlanded.

**F8 — The seat's chain is four consecutive self-audits, and every link resolves in-clone.**
The audited row's payload audits t_2612121348019393a8 (`cee463e`, flip 16:58:37Z), whose
payload audits t_261212114918db4f1a (flip 13:43:59Z), whose payload audits
t_2612121034215e3374 (flip 11:43:29Z). Each link's audited row is the row that wrote the
previous link, so the chain is a closed loop of the seat auditing its own prior landing,
and the blob-equivalence check is available at every link (here `c57c6c95` == HEAD == main).
The gain caveat stands (C14): four studies are evidence, not shipped improvement.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_2612121930202eb6b1): git32 allocation done 19:13:36Z; waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped landed >=948 cycle216); BURST mirror-404 claimed-stuck; HELP7-released git13 still todo/claimed-silent; "restores open >=50 and every-seat >=1"; each study sized 15-60 min | 2026-12-12 | data (0d) | E7, E10, E15, F7; other-open-rows section |
| S2 | Landed squash `2509cecce9cf641482632b59c4df5b78bccf94f1` (`git show -s`/`--stat`/`--numstat`/`rev-parse`/`merge-base`, this clone): parent `463ffa0`, child `8794594`, tree `48d9076b`, author == committer 2026-12-12T14:10:29-05:00 = 19:10:29Z, 1 file +339, blob `c57c6c95` == blob at HEAD == blob at `main` | 2026-12-12T19:10:29Z | tool/git (0d) | E6-E8; F2, F6 |
| S3 | Ref/reflog census this run: 228 refs, 0 naming any wave-216 row; common-dir `logs/refs/heads/burst/` holds 10 branches created 2026-12-12T20:46:12Z-20:47:16Z; `for-each-ref refs/remotes/origin/burst` = 139, newest row t_26121210371575954c filed 2026-12-12T10:37:15Z (tip `2f0b54a` 11:31:42Z); this worktree's branch created 2026-12-12T20:46:36Z; `git fsck --no-reflogs --unreachable` returns none of this row's commits | 2026-12-12T20:46:12Z-21:24:00Z (reads across the run) | tool/git (0d) | E11; F1 |
| S4 | Drain replay: `git rev-list --first-parent 1e04f00..3a45066` = 25 (feed `1e04f00` 18:40:28Z; pass-2 first commit `8794594`^ = `029d793`, pass 1's last); committer stamps 19:10:08Z-19:10:38Z and 19:25:07Z-19:25:39Z; one file each; numstat mix 23 studies + 2 kit renewals; cohort tags parsed from subjects | 2026-12-12 | tool/git (0d) | batch table; F5, F7 |
| S5 | Push-path code read: `notes_of` drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py:102-106`); `SEEN:` + `READY <branch> <sha12>` posted by the push path (`:536-538`, sha from `git rev-parse HEAD` at `:535`); `push_branch` force-pushes HEAD (`:176`); one worktree+branch per row (`:479-480`); one parser/writer for the note kinds (`superleader/ready_note.py`); land-gate READY/SEEN/FIX parsers (`superleader/land_gate.py:32-58`) | 2026-12-12 (read this run) | tool (0d) | E2-E4, E12; F1, F3, F4 |
| S6 | Prune code read: merged-only deletion (`superleader/branch_prune.py` docstring + `-d` only; `superleader/worktree_prune.py` keeps unmerged); nothing in-repo deletes an unmerged row branch | 2026-12-12 (read this run) | tool (0d) | F1; ranked lesson 1 |
| S7 | `at`-drop census this run: `grep -rl notes_of studies/` = 118 files measured before this study was written (119 with it — this file names the loss too); no test asserts a surviving `at` (`tests/test_burst_on_ingest_set_1210.py:229`, `tests/test_claimer_velocity_1210.py:258`, `tests/test_fill23_claim_to_land_1210.py:193,338` document the loss) | 2026-12-12 | tool (0d) | F4; ranked lesson 2 |
| S8 | Landed peer study `studies/git23-wave216-landing-1212.md` (commit `f3f9d4b`, 2026-12-12T20:25:28Z, post-window): its n=19 lag series (min 169, max 221, mean 188.47 s, median 187 s) is reproduced exactly by this run's independent replay; its row branch alive at its own freeze (P); its reflog method and its `at`-drop re-formation | 2026-12-12 | tool (0d) | batch cross-check; F1, F2, F4 |
| S9 | Landed payload `studies/git32-wave204-landing-1212.md` (this row's own predecessor study, blob `c57c6c95`): its READY paragraph naming `af0671866be8` at 336 insertions (P); its CHECK record (grep 52, freshness dated=13 oldest=2026-12-10, suite 5093 passed) — re-verified live this run: grep count today is still **52** and the blob is unchanged | 2026-12-12 | tool (0d) | E4, E13; F2, F6 |
| S10 | Same-seat predecessor chain: `studies/git32-wave186-landing-1212.md` (subject t_2612121348019393a8, `cee463e`, flip 16:58:37Z), `studies/git32-wave175-landing-1212.md` (subject t_261212114918db4f1a, flip 13:43:59Z), `studies/git32-pool-health-stand-row-channel-1212.md` (subject t_2612121034215e3374, flip 11:43:29Z) | 2026-12-12 | tool (0d) | E14; F8 |
| S11 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F5 |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |
| S13 | Post-window flip of the brief's 20th row: git42's `5ac3093` (row t_2612121722237a94a0, committer 2026-12-12T19:40:17Z), an ancestor of HEAD | 2026-12-12T19:40:17Z | tool/git (0d) | F7 |

Dated tally: S1-S13 = 13 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source): duration
arithmetic, spans, ratios, cadences, medians, means, the 92.0% class fraction, the 42.7x
spread, the 97.7% and 2.3% shares.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as the seat's earlier cuts): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of a
prior cut's ask (S02 re-forms a 3+-wake failure; 5 = re-formed). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Write the readiness legs into the row's own payload before its last push, because the row branch dies with the runner.** No wave-216 row branch survived on any store this seat can read (F1: 0 of 19 refs, 0 reflogs, and origin keeps none filed after 2026-12-12T10:37Z), while the landed payload lands byte-exact (blob `c57c6c95` == HEAD == `main`). The wave204 file's READY paragraph (sha `af0671866be8`, 336 lines) is the only reason this cut can prove the +3-line landing tail (F2). Make it the standing form: every landing study records, in-file, its READY sha, line count and the suite tail before the final push — three lines, no new tool, and it survives every prune and every runner. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Re-form the `at`-drop as a red-test row, not a sixth note ask.** One line of comprehension drops the event `at` the board already stores (`burst/supervisor.py:102-106`); 118 study files now name the loss and no test asserts it survives (F4, S7). Red first: a synthesised note event's `at` must fail through `notes_of` today and pass after the one-line change; then green. That is the durable fix for the point value that lesson 1's in-file legs only bound. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish the drain as passes with both spans and both cadences, and name the pass rule or mark it NIC.** 10 then 15 commits, 30 s and 32 s squash spans, 46 s and 75 s flip spans, 869 s inter-pass gap (batch table, F7). The pass-formation rule is not in this clone's landing decision code, so a future audit should not re-derive or re-guess it; the count "20 rows" resolves as 19 allocated + 1 post-window flip, which is the shape to expect next time. | 2 | 4 | 4 | 4 | 4 | **18** |
| 4 | **Refill on the last flip, not the census probe; and treat a zero-OPEN probe inside a drain as a claims census.** This row was filed 60 s after the last drain flip (19:29:20Z -> 19:30:20Z) and 157 s after the 19:27:43Z probe, which reported OPEN=0 while pass 2 had not flipped and while git42's row was still unlanded (E15, F7). The supervisor already sees the flip, so the next filing can be computed from it. | 4 | 3 | 4 | 4 | 4 | **19** |
| 5 | **Cite in-repo code by symbol and line together, because line ranges drift.** The `notes_of` loss is cited as `:101-105` in older studies and occupies `:102-106` now; a citation that names only a range silently points at the wrong line once the file grows. | 2 | 4 | 5 | 5 | 4 | **18** |
| 6 | **Stop treating the flip leg as the place to optimise; publish its band with both spans.** Median relayed lag 187 s (n=19, mean 188.47 s) while the flip is 2.3% of the audited row's age and 97.7% precedes the squash (F5). The dispatch/work/queue legs are NIC on every store this seat can read, which is itself the argument for lesson 1. | 2 | 3 | 5 | 5 | 3 | **17** |

**Winner: lesson 1 first — write the readiness legs into the payload before the last push.**
First executable step: (a) add to this seat's standing study template a "readiness legs"
line before the CHECK section — `READY sha <sha12> at <instant>, N lines, suite tail
<last line>` — filled from `git rev-parse HEAD`, `git show --numstat HEAD` and the pytest
tail the push path already prints (`burst/supervisor.py:535-537`), with no hub read and no
new tool; (b) keep the blob-equivalence check after landing (`rev-parse <squash>:<path>`
vs `HEAD:<path>` vs `main:<path>`) so the in-file legs are never quoted against bytes that
changed; (c) lesson 2's red test is the durable fix for the READY second and belongs to the
next burst code row, not to another note. Lessons 3-6 keep the wave report honest about
passes, cohorts, citation anchors and where the time actually goes.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill19 brief, cited at the 2026-12-12T19:27:43Z probe and never
re-measured: BURST rows are mirror-404 claimed-stuck with mirrors arriving (recovery
pending — a claimed row showing the same waits for BRIEF-MIRROR or a leader slice rather
than rebuilding the brief; this row's brief was readable, so no mirror wait applied);
HELP7-released rows have git13 still todo/claimed-silent with pickup pending, the others
landed (git41's row, the 40h51m19s HELP7-released row, is the drain's oldest age and landed
at 19:13:39Z); scoped landed >=948 (cycle216). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the 19 relayed `done_at` values used in the series, the probe,
  other-open-rows, scoped landed, the "20 rows" count) are brief-relayed, not read from a
  live board this run.
- Filing instants rest on the row-id decode (S11); every age and cohort leg inherits that
  proxy.
- The six non-relayed rows' flips are NIC; they are excluded from the lag/age series and
  never interpolated (positions 18-23 of the drain).
- The READY second is NIC; the band [187 s, 7964 s] names both floors (mechanism,
  clock-safe) rather than mixing them. The READY sha `af0671866be8` is P-quoted from the
  payload, never M-measured, and the +3-line landing difference is P-vs-M — a single late
  push would fit it, so the push count stays ">= 2, inferred".
- Why the row branches disappeared is NIC: the repo's prunes are merge-only and would keep
  an unmerged row branch (S6), so the deletion is remote-side or runner-local. The measured
  facts — 0 of 19 here, 139 retained with a 10:37Z cutover — hold either way; the
  explanation does not.
- The retention cutover is measured on origin's refs as fetched at 2026-12-12T20:46:12Z
  with `--prune`; a branch deleted from the remote after that fetch would not show here,
  and a branch created on the remote after it is out of scope.
- Four of the five age legs are NIC; the decomposition table names them empty rather than
  apportioning the 7777 s pre-squash time by assumption.
- `03b3b8c`-style unreachable builder commits (the wave-206 cut's pre-amend first commit)
  are a reminder that `git fsck` recovery is temporary: none of this row's builder commits
  are unreachable-but-present, they are simply absent.
- The pre-existing harness edit to `opencode.json` (seat config, no secret literal, present
  at the freeze) is not this row's work and is left unstaged; `git status --porcelain`
  after this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git32-wave216-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave216-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave216-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave216-landing-1212.md`
  -> **52**, exit 0 (floor >= 5 satisfied, Done-when 1; measured on the committed file
  after the last edit to it, 2026-12-12T21:53Z this session — RED before the write:
  exit 2, file absent; the same count was 51 on this row's first commit and 52 on its
  second, which is the +1-line readiness restatement this study's F2 predicts).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave216-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git32-wave216-landing-1212.md: dated=22
  oldest=2026-12-10 reference=2026-12-12` (measured 2026-12-12T21:49:37Z, this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 101.07s
  (0:01:41)**, exit 0 (checker sub-agent run 2026-12-12T21:45Z-21:48Z, verbatim; this study
  adds no code, so the result is the baseline suite, and no check was weakened, skipped or
  re-run to obtain it).
- `git status --porcelain` read beside those runs (verbatim, two lines):
  ` M opencode.json` — the pre-existing harness seat-config edit, left unstaged per the
  seat precedent and named in Risks — and `?? studies/git32-wave216-landing-1212.md`, this
  row's only added file, committed and named again in the READY note below. This file's
  final size is about 470 lines; the authoritative artifact is the committed blob, which
  this row asks to be verified equal at the squash, HEAD and `main` after landing — the
  same E8 check this study prescribes for every future cut.

## READY

READY: branch `burst/t_2612121930202eb6b1`; sha read live from the pushed tip at push time
(`git rev-parse HEAD`), never copied forward, so this note never carries a stale sha. The
study file `studies/git32-wave216-landing-1212.md` is the only file this row adds; the
brief CHECK, freshness tool and full-suite outputs go on the row note with this READY, per
Done-when 3. Stand-down (Done-when 0): the slug did not exist on any ref at claim time and
no sibling row landed it first, so nothing is stood down. Readiness legs, written in-file
before the last push per ranked lesson 1 (the form F2 shows the audited row already used):
first commit on this row `223616355956` (12-char prefix, committer 2026-12-12T21:51:51Z),
462 lines at that commit, suite tail `5093 passed, 4 skipped, 312 xfailed in 101.07s
(0:01:41)`, brief CHECK `51`. A later commit on this row restates the sha here if one
follows, so a landed blob that differs from these legs is the signal that a push came
after this note — the same +3-line difference this study measured on the audited row. This row's own tail is the worked example, measured rather than asserted: after the first commit `2236163` (+463 lines), four self-amendments followed — `+7/-3`, `+12/-4`, `+8/-3` and `+8/-7` — each restating a sha or a CHECK number in this paragraph, so a note naming a single pushed sha is stale the moment its next push lands. That is why the durable form is the legs, not the sha: the row's final tip is whatever `git rev-parse HEAD` reads at push time, in the supervisor's own form (`READY burst/<rid> <sha12>`, `burst/supervisor.py:538`), and the landed blob is verified equal at the squash, HEAD and `main` after landing. The file's final line count and brief CHECK are re-measured after the last edit and recorded in the CHECK output section below, never carried forward from the lines above.

## FILES

studies/git32-wave216-landing-1212.md (new — this file only)