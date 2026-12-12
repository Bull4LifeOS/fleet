# git35 wave216 landing 1212: row t_261212172216075499 filed 17:22:16Z -> squash 0cb2b2e 19:10:08Z (first of pass 1, 1 of the 25-commit drain) -> LANDED 19:12:57Z (first flip of wave 1), flip lag 169 s, READY->LANDED bounded [169 s, 3699 s] because every row branch is pruned by now; the 19:27:43Z zero-probe fired while 9 pass-2 rows were mid-flight

Study date: 2026-12-12
Seat: git35 · Audited row: t_261212172216075499 · This (fill19) row: t_26121219302644f852
Slug: `git35-wave216-landing-1212` · File: `studies/git35-wave216-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave206-landing-1212.md` (commit
`0cb2b2e7e30a459e929be7a72fc5979c4b09cca9`, 1 file +459 -0, lander-written squash)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git35-wave216-landing-1212.md` -> absent;
`ls studies/ | grep -c wave216` -> 2, and both files belong to sibling seats
(`git23-wave216-landing-1212.md` from `f3f9d4b` 20:25:28Z, `git31-wave216-landing-1212.md`
from `6f0e39b` 20:40:25Z = HEAD, both read this run); `git log --all --oneline --
studies/git35-wave216-landing-1212.md` -> 0 lines. No row landed this slug first, so
nothing is stood down and this file is written. Probe instant: 2026-12-12T21:13:36Z, not
re-measured later.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief t_26121219302644f852; its leader probe is
  2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen allocated seats; other-open-row
  list quoted at that instant (BURST mirror-404 claimed-stuck, mirrors arriving; HELP7-released
  git13 still todo/claimed-silent, others landed; scoped landed >=948 cycle216; "restores open
  >=50 and every-seat >=1"; each study sized 15-60 min).
- This row filed 2026-12-12T19:30:26Z (tier D, row-id decode `261212193026`); worktree branch
  `burst/t_26121219302644f852` reset from origin/main at 2026-12-12T20:46:51Z (tier R, reflog),
  base HEAD `6f0e39b` (git31's fill19 study, 20:40:25Z, M).
- Audited row t_261212172216075499 filed 2026-12-12T17:22:16Z (tier D, row-id decode).
- Repo freeze (tier M): this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`
  (committer 2026-12-12T15:40:25-05:00 = 20:40:25Z); every wave-216 commit below is an ancestor
  of HEAD (`git rev-list --first-parent 1e04f00..HEAD` = 36; `git merge-base --is-ancestor
  0cb2b2e HEAD`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T21:13:36Z (`date -u`, read this session, before the
  first edit to this file).
- Wave-216 clocks: squash stamps 2026-12-12T19:10:08Z-19:10:38Z (pass 1, 10 commits) and
  19:25:07Z-19:25:39Z (pass 2, 15 commits) (M, converted from `-05:00` via `%ct`); board
  `done_at` 2026-12-12T19:12:57Z-19:13:43Z (pass 1, 10 flips) and 19:28:05Z-19:29:20Z (pass 2,
  9 flips) (B, this brief); audited row LANDED 2026-12-12T19:12:57Z (B); drain feed commit
  `1e04f00` 2026-12-12T18:40:28Z (M).

## Provenance key

**M** = measured in this clone this session (`git show`/`rev-parse`/`log`/`rev-list`/
`merge-base`/blob ids/numstat, code reads, `date -u`). **R** = reflog-measured (a local
reflog entry; here only this row's own pickup). **B** = brief-relayed hub clock (no live board
read is claimed this run; the board is gitignored and the hub 401s from this environment, so
every hub instant is B or NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC;
convention `tests/test_fill23_claim_to_land_1210.py:147-148`) or stdlib arithmetic on labelled
inputs. **P** = quoted by a landed payload itself. **NIC** = not in clone, named and never
filled.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit my own just-landed row t_261212172216075499 (brief `done_at`
  2026-12-12T19:12:57Z, landed squash `0cb2b2e`): its note chain claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX rounds,
  its place in the wave-216 drain, then >= 5 dated sources and a ranked conclusion
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- **BEST:** Extend this seat's own audit chain, not rebuild it. The audited row's payload
  `studies/git35-wave206-landing-1212.md` (2026-12-12) fixed the commit-order/dual-clock
  method, the verify-by-object recipe, the decode labels and the seat-zero/probe series; the
  sibling `studies/git23-wave216-landing-1212.md` (2026-12-12) fixed the two-pass drain
  shape, the kept-branch measurement and the `notes_of` `at`-drop ask. This file adds only what
  is new: (a) the probe-versus-in-flight measurement — the 19:27:43Z probe counted all nineteen
  seats OPEN=0 while nine pass-2 squashes already existed and flipped 22-97 s later; (b) the
  branch-prune census: all 25 wave-216 row branches are gone at 21:13:36Z (git23's was kept at
  19:58:34Z), so READY->LANDED is now a bounded band, not a measured one; (c) the 25/19/6 drain
  split against the brief's "20 git rows"; (d) the inter-pass gaps and both lag bands
  (no longer decaying) recomputed from the batch; (e) this fill19 row's own refill legs.
- **DATA:** (a) brief clocks (B): audited row done 19:12:57Z (first flip of wave 1), waves
  19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z, probe 19:27:43Z OPEN=0, scoped landed >=948,
  BURST mirror-404 claimed-stuck, HELP7 git13 still claimed-silent; (b) measured this run (M):
  squash `0cb2b2e` (author == committer = landing bot, both 19:10:08Z, 1 file +459 -0, blob
  `4a14772f6c439c4799ceb8d60f0aac52c7c8f843` == blob at HEAD, parent `1e04f00` 18:40:28Z,
  ancestor exit 0, exactly 1 commit in `--all` names the row and exactly 1 touches its file,
  `git diff 0cb2b2e HEAD -- <path>` = 0 lines); the 25-commit first-parent drain with stamps and
  parent links; the 6 non-relayed pass-2 commits named; all 25 row branches absent from
  `refs/heads/burst/*` and `refs/remotes/origin/burst/*`; 11 post-wave individual flips
  19:40:17Z-20:40:25Z; (c) payload-quoted (P): the audited row's READY note content — branch
  `burst/t_261212172216075499`, base HEAD `030eacf`, CHECK measured on its own run, suite green
  on two runs with equal counts — and its seat-zero/probe series; (d) code read this run (M):
  `notes_of` drops the event `at` while its docstring says the board keeps it
  (`burst/supervisor.py:102-106`); the push path posts `SEEN:` then `READY <branch> <sha12>`
  (`burst/supervisor.py:536-538`, sha from `git rev-parse HEAD` at `:532`).
- **PLAN:** (1) stand-down check (absent -> write); (2) evidence table for the audited row's
  chain with a tier per cell and honest bounds; (3) the full drain under both clocks with lags
  recomputed in stdlib `datetime`; (4) the probe-versus-in-flight table; (5) the branch-prune
  census; (6) first-try as a bounded negative; (7) findings; (8) >= 5 dated sources; (9) ranked
  conclusion, first = do first; (10) brief CHECK + freshness tool + full suite run and pasted;
  (11) commit only this file.
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated lines (measured value
  recorded in Check); >= 5 dated sources inside thresholds (`python3
  tools/study_freshness_check.py` exit 0); evidence table carries the audited row id + at-times
  with clocks separate and every brief-relayed number labelled B; squash equivalence verified
  in-clone, not from the lander's note text; ranked conclusion with a named first step;
  `git status --porcelain` shows only this file (the pre-existing harness `opencode.json` edit
  is restored before the check and never committed — landed precedent); full suite green with
  its last line quoted on this row's run. `tools/test_study_door.py` named by the kit does not
  exist in this clone (`tools/` holds `study_freshness_check.py` only, measured this run), so
  the 5-part note lives here, on the study row's only file, as in the landed predecessors.

## Question

Seat git35's fill17 row t_261212172216075499 landed as squash `0cb2b2e` — the first commit of
pass 1 of the 2026-12-12 two-wave drain — and the board flipped it at 19:12:57Z, the first flip
of wave 1. What does its note chain prove, was it first-try, where does it sit in the drain,
what can the READY->LANDED latency honestly be now that every row branch is pruned, and what
should the fleet do first?

Answer in its own terms, with the one rule that decides it: the row is proved first-flip and
first-try-bounded under both clocks (commit order and done order agree, 0 inversions of 81
pairs), and its readiness half is permanently unmeasurable from git because the prune took
every `burst/<rid>` branch before this audit — so the only surviving carriers of the READY leg
are the payload's own quoted lines. The rule that decides what to do first: **a zero-probe that
cannot see in-flight claimed rows refills on a lag, not on idleness — publish the in-flight
count beside OPEN (or wait out the measured flip-lag band) before a refill fires**, because
this wave the 19:27:43Z probe counted all nineteen seats OPEN=0 while nine pass-2 squashes
already existed and flipped 22-97 s later.

## Evidence boundary (read before the tables)

- **In this clone (M/R):** the audited row's squash `0cb2b2e` and its blob/ancestor/diff
  verification; the full 25-commit first-parent drain from feed commit `1e04f00` (18:40:28Z) to
  HEAD with per-commit stamps and parent links; the absence of all 25 `burst/<rid>` refs
  (local and origin) at 21:13:36Z; this row's own branch reset at 20:46:51Z (reflog). No board
  database and no hub notes (`SUPERLEADER_BOARD_URL` unset and `.superleader/` absent, measured
  this run).
- **Brief-supplied (B):** the audited row's LANDED `done_at` 2026-12-12T19:12:57Z, both wave
  windows, the 19:27:43Z probe (OPEN=0 each), the freeze-time fleet state, the "20 git rows"
  count. No hub note second beyond the relayed `done_at` is claimed.
- **Payload-quoted (P):** the audited row's READY note content (branch `burst/t_261212172216075499`,
  base HEAD `030eacf`, CHECK measured, suite green twice with equal counts) and its seat series
  (LANDED->probe 14-1087 s; probe->refill 25-196 s; wave206 lag band 184-244 s, decaying).
- **Derived (D):** filing times by row-id decode (audited row 17:22:16Z, this row 19:30:26Z)
  and all intervals recomputed in stdlib `datetime` from labelled endpoints.
- **Consequence:** the audited row's SEEN/claim note, the READY note's own at/by second, the
  LANDED note's text and any hub-side FIX round are NIC in this clone. READY->LANDED is
  reported as a bounded band with both floors named, never as a wait. First-try is bounded, not
  proved: one commit names the row, one file changed, the blob is byte-identical at HEAD, and
  the brief relays no FIX; a FIX that left no note and no commit would still be invisible.

## Evidence table — audited row t_261212172216075499 (seat git35, fill17)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| T1 | Filing | 17:22:16Z (row-id digits `261212172216`) | D | the row existed from that instant | when git35 claimed it |
| T2 | Claim / pickup | no branch or reflog survives; bounded by the quoted base HEAD `030eacf` (stamp 18:11:18Z) and its next main commit `1e04f00` (18:40:28Z): pickup inside (18:11:18Z, 18:40:28Z), a 1750 s window; filed->pickup in [2942 s, 4692 s] | P + M + D | the burst opened the seat inside that window | the claim note's own second (NIC); why the pickup waited 49-78 min after filing |
| T3 | SEEN note | carrier exists and is machine-written: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier carries the pytest tail, agent seconds and model already | the SEEN second for this row |
| T4 | READY at / by / sha | content only: `READY <branch> <sha12>` (`burst/supervisor.py:538`); the landed payload quotes branch `burst/t_261212172216075499` and base HEAD `030eacf`, CHECK measured, suite green twice with equal counts | P (content) + M (code) + NIC (at/by) | the gate READY named this row's branch and a 12-hex sha of its pushed tip | the READY second and full note text (hub-side; `notes_of` drops `at`, `:102-106`); the push count |
| T5 | Landed squash | `0cb2b2e7e30a459e929be7a72fc5979c4b09cca9`, parent `1e04f00` (feed, 18:40:28Z), first commit of pass 1, 1 file `studies/git35-wave206-landing-1212.md` +459 -0, author == committer = landing bot, both 19:10:08Z | M | the payload, identity and single file; exactly one landing squash names this row | the builder head (the squash is lander-written; the branch that carried it is pruned) |
| T6 | LANDED note | sha `0cb2b2e`, at 2026-12-12T19:12:57Z (first flip of wave 1) | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| T7 | Squash equivalence | blob `4a14772f6c439c4799ceb8d60f0aac52c7c8f843` at `0cb2b2e` == blob at HEAD; `git diff 0cb2b2e HEAD -- <path>` = 0 lines; `git merge-base --is-ancestor 0cb2b2e HEAD` exit 0; exactly 1 commit in `--all` names the row and exactly 1 touches its file | M | the lander landed exactly what the push carried, and nothing was lost or edited after landing | equality against the builder's pre-push bytes (the branch is pruned, so intermediate commits are unreachable) |
| T8 | First-try / FIX | 1 squash, 1 file, no FIX relayed in this brief; the payload's own Check section reports the suite green on two runs with equal counts | M + B + P | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit |
| T9 | Batch position | #1 of 10 in pass-1 commit order; #1 of 25 in the drain; #1 of 10 pass-1 flips (flip order == commit order) | M + D + B | both clocks agree on the first rank | pool speed: flip lag is queue cadence, not seat effort |
| T10 | Seat zero and refill | LANDED 19:12:57Z -> probe 19:27:43Z = 886 s (in the payload's 14-1087 s series); probe -> this fill19 row filed 19:30:26Z = +163 s (in the 25-196 s series); this row's pickup 20:46:51Z (reflog) = +4585 s after its filing | D + B + R | the refill legs stay in the seat's measured series | whether the ~15 min LANDED->probe cadence is fleet-wide (one seat) |

## The drain under both clocks (M stamps, B done_at, D lags)

Pass 1 — 10 squash commits 19:10:08Z-19:10:38Z (30 s), 10 flips 19:12:57Z-19:13:43Z (46 s).
Flip order equals commit order on all 10 rows: 0 strict inversions of 45 pairs (D).

| Pos (M) | Seat | Squash (M) | Done_at (B) | Lag (D) | Row id |
|---|---|---|---|---|---|
| 1 | git35 | 19:10:08Z `0cb2b2e` | 2026-12-12T19:12:57Z | 169 s | t_261212172216075499 |
| 2 | git25 | 19:10:12Z `22f5a1d` | 2026-12-12T19:13:06Z | 174 s | t_2612121700482cb4f1 |
| 3 | git50 | 19:10:14Z `474470d` | 2026-12-12T19:13:10Z | 176 s | t_261212173419380b6a |
| 4 | git47 | 19:10:16Z `cca7aaf` | 2026-12-12T19:13:24Z | 188 s | t_26121218155952a8a5 |
| 5 | git46 | 19:10:18Z `29fded9` | 2026-12-12T19:13:28Z | 190 s | t_261212170100a9f786 |
| 6 | git33 | 19:10:25Z `06e42b8` | 2026-12-12T19:13:30Z | 185 s | t_2612121722153b1941 |
| 7 | git22 | 19:10:27Z `463ffa0` | 2026-12-12T19:13:33Z | 186 s | t_2612121703512fd3b9 |
| 8 | git32 | 19:10:29Z `2509cec` | 2026-12-12T19:13:36Z | 187 s | t_261212170052410218 |
| 9 | git41 | 19:10:32Z `e5aae85` | 2026-12-12T19:13:39Z | 187 s | t_26121102222091a7de |
| 10 | git34 | 19:10:38Z `029d793` | 2026-12-12T19:13:43Z | 185 s | t_261212181557a0dbc6 |

Pass-1 lag band [169 s, 190 s]: rising across the pass, then a plateau, against wave206's
decaying 184-244 s band (P). Squash gaps 4,2,2,2,7,2,2,3,6 s (M/D). Two pass-1 rows are code
rows, not studies (git47 SL-X I-s07, git34 SL-C C-restart-midturn) — named by their commit
subjects (M).

Pass 2 — 15 squash commits 19:25:07Z-19:25:39Z (32 s); 9 flips 19:28:05Z-19:29:20Z (75 s).
Flip order equals commit order on all 9 relayed rows: 0 inversions of 36 pairs (D). Six
commits in the same pass carry no briefed done stamp and their seats were not zeroed by the
probe — named here so neither denominator is quoted alone.

| Pos (M) | Seat | Squash (M) | Done_at (B) | Lag (D) | Row id |
|---|---|---|---|---|---|
| 11 | git24 | 19:25:07Z `8794594` | 2026-12-12T19:28:05Z | 178 s | t_26121217221063e484 |
| 12 | git39 | 19:25:09Z `830315a` | 2026-12-12T19:28:12Z | 183 s | t_261212172222e3c08c |
| 13 | git38 | 19:25:11Z `46256f9` | 2026-12-12T19:28:18Z | 187 s | t_2612121722200ca197 |
| 14 | git31 | 19:25:15Z `93a599c` | 2026-12-12T19:28:23Z | 188 s | t_261212172213833f54 |
| 15 | git48 | 19:25:17Z `3542865` | 2026-12-12T19:28:28Z | 191 s | t_261212170102a324c0 |
| 16 | git23 | 19:25:20Z `b4aa260` | 2026-12-12T19:28:34Z | 194 s | t_261212172208349d3c |
| 17 | git45 | 19:25:22Z `b440e44` | 2026-12-12T19:28:38Z | 196 s | t_261212170059dd54fe |
| 18 | git16 | 19:25:24Z `d90e916` | n/p (not briefed) | n/p | t_26121217034661d562 |
| 19 | git15 | 19:25:26Z `e3e8f9f` | n/p (not briefed) | n/p | t_261212170344b2bd53 |
| 20 | git20 | 19:25:28Z `01e6b5f` | n/p (not briefed) | n/p | t_26121217034934ff8b |
| 21 | git17 | 19:25:30Z `5abdd49` | n/p (not briefed) | n/p | t_261212172205fd7e2b |
| 22 | git18 | 19:25:33Z `b36cf91` | n/p (not briefed) | n/p | t_2612121722071f9350 |
| 23 | git19 | 19:25:35Z `889e9b1` | n/p (not briefed) | n/p | t_2612121703477c67a5 |
| 24 | git44 | 19:25:37Z `5a2354c` | 2026-12-12T19:29:13Z | 216 s | t_26121217222561189b |
| 25 | git49 | 19:25:39Z `3a45066` | 2026-12-12T19:29:20Z | 221 s | t_261212170104441baa |

Pass-2 relayed lag band [178 s, 221 s], rising to the wave's largest lags at the tail
(git44 216 s, git49 221 s) — the two rows whose flips followed the six non-relayed commits and
the 15 s squash gap. Inter-pass gaps (D): squash-to-squash 19:10:38Z -> 19:25:07Z = 869 s;
done-to-done 19:13:43Z -> 19:28:05Z = 862 s; whole-wave done span 983 s. Post-wave individual
flips read at this freeze (M): git42 `5ac3093` 19:40:17Z, git37 `1aba9aa` 19:40:27Z, git40
`a55b956` 19:40:41Z, git36 `d1f2902` 19:40:50Z, git14 `132342f` 19:55:03Z, git11 `ffdeb99`
19:55:05Z, git13 `68470f1` 20:10:13Z, kit row `e440654` 20:18:01Z, git43 `0d7f0c1` 20:25:20Z,
git23 fill19 `f3f9d4b` 20:25:28Z, git31 fill19 `6f0e39b` 20:40:25Z = HEAD.

## The probe versus in-flight work (the wave's decisive measurement)

| # | Instant (2026-12-12) | Fact | Tier |
|---|---|---|---|
| P1 | 19:25:07Z-19:25:39Z | All 15 pass-2 squashes exist before the probe; the 9 briefed ones will flip 22-97 s after it | M + D |
| P2 | 19:27:43Z | Leader probe: OPEN=0 for each of the nineteen allocated seats | B |
| P3 | 19:27:43Z | Nine briefed pass-2 rows are claimed-but-unflipped at the probe instant: earliest flip +22 s (git24 19:28:05Z), latest +97 s (git49 19:29:20Z) | M + B + D |
| P4 | 19:30:26Z | This fill19 row filed to refill the seats, +163 s after the probe | D |
| P5 | 20:10:13Z | git13's HELP7-released row — "still todo/claimed-silent" at the brief freeze — lands alive, +42m30s after the probe | M (cross-check of B) |

## The branch prune census (new this cut, measured 2026-12-12T21:13:36Z)

`git rev-parse --verify refs/heads/burst/<rid>` and `refs/remotes/origin/burst/<rid>` for all
25 drain row ids: 25 absent. The sibling cut (`studies/git23-wave216-landing-1212.md`) measured
`burst/t_261212172208349d3c` kept locally and on origin at tip `c28d825` at its 19:58:34Z
freeze (P). So the prune of the wave-216 row branches ran inside (19:58:34Z, 21:13:36Z], and
the readiness half of this wave now survives in-clone only where a payload quotes it. The
audited row's payload does quote it (branch, base HEAD, CHECK, suite), which is why T2-T4 above
are bounded instead of empty.

## Intervals (recomputed this run, stdlib datetime, 2026-12-12)

| Leg | From -> To | Seconds | Reading |
|---|---|---|---|
| Filed -> squash | 17:22:16Z -> 19:10:08Z | 6472 | D on a derived endpoint; claim/READY legs NIC |
| Filed -> LANDED | 17:22:16Z -> 19:12:57Z | 6641 (1h50m41s) | D; labelled total only, matches the sibling's quoted age for this row |
| Squash -> LANDED (flip lag) | 19:10:08Z -> 19:12:57Z | 169 | M->B labelled lag: flip processing, not a per-row wait |
| READY -> LANDED (band) | push in (18:11:18Z, 19:10:08] -> 19:12:57Z | [169, 3699], width 3530 | D on P+M bounds; floor = push at/before squash, ceiling = push at the pickup window's start |
| Pass 1 lag band | 10 relayed flips | 169-190 | M->B->D |
| Pass 2 relayed lag band | 9 relayed flips | 178-221 | M->B->D |
| Inter-pass gap (squash / done) | 19:10:38Z -> 19:25:07Z / 19:13:43Z -> 19:28:05Z | 869 / 862 | M / B |
| Whole-wave done span | 19:12:57Z -> 19:29:20Z | 983 | B->D |
| LANDED -> probe zero | 19:12:57Z -> 19:27:43Z | 886 | B->D; inside the payload's 14-1087 s seat series |
| Probe -> this row filed | 19:27:43Z -> 19:30:26Z | 163 | D; inside the 25-196 s series |
| This row filed -> pickup | 19:30:26Z -> 20:46:51Z | 4585 (1h16m25s) | D on R (reflog reset); the refill's own claim leg |
| Landing -> this study's freeze | 19:12:57Z -> 21:13:36Z | 7239 | M; every branch-prune fact above is read at this instant |

## Findings

1. **First flip under both clocks, and the wave is strictly FIFO again.** `0cb2b2e` is the
   oldest squash of pass 1 (19:10:08Z, M) and its `done_at` 19:12:57Z is the earliest stamp of
   wave 1 (B). Flip order equals commit order on all 19 briefed rows — 0 inversions of 81 pairs
   (45 in pass 1, 36 in pass 2, D) — after wave206's 0 of 136 and wave186's 0 of 153 (P). Two
   clean-plus waves are a per-wave fact, not a fleet rule: the seat's own record still carries
   wave175's 4 inversions (P), so "the last waves FIFO" is the only honest wording.
2. **The flip-lag band stopped decaying and is no longer the wave's story.** Pass 1 runs
   169-190 s rising-then-plateau and pass 2 runs 178-221 s rising to the tail, against
   wave206's 244->184 s decay (P). The two largest lags (git44 216 s, git49 221 s) sit right
   after the six non-briefed commits and the 15 s squash gap. The lag is queue cadence, never
   seat effort; report it as a per-pass band, and never as a READY wait.
3. **READY->LANDED is now a bound, not a band, for the whole wave.** All 25 row branches are
   gone at 21:13:36Z (M) though git23's survived at 19:58:34Z (P), and `notes_of` drops the
   event `at` while its docstring says the board keeps it (M, `burst/supervisor.py:102-106`).
   The audited row's READY leg survives only as payload-quoted content (branch
   `burst/t_261212172216075499`, base HEAD `030eacf`, CHECK measured, suite green twice, P).
   The honest band is [169 s, 3699 s] (3530 s wide, D) against the sibling's measured
   [194 s, 1201 s] (1007 s wide, P) read inside the prune window.
4. **The zero-probe fired with nine rows mid-flight.** At 19:27:43Z all nine briefed pass-2
   squashes existed (19:25:07Z-19:25:39Z, M) and flipped 22-97 s later (B) while the probe
   counted OPEN=0 for every allocated seat; this refill row filed +163 s after the probe (D).
   A probe that reads seat openness but not in-flight claimed rows refills one flip-lag early.
5. **The drain has three true denominators; the brief's "20 git rows" resolves to nothing
   in-clone.** 25 first-parent commits (M) = 19 briefed rel flips (B names each) + 6 non-briefed
   pass-2 commits named above (M) + 11 post-wave individual flips (M). The brief's "20 git
   rows" (B) is carried as B: no 20th briefed row exists in the clone, and none is invented.
6. **Squash equivalence holds without the branch, and first-try stays bounded.** Blob at the
   squash == blob at HEAD (`4a14772f...`), the path's diff to HEAD is 0 lines, the squash is an
   ancestor of HEAD, and exactly one commit names the row or touches its file (M): the landed
   payload is byte-for-byte what main carries. First-try is bounded (no FIX relayed, one commit,
   one file) — a hub FIX that left no note and no commit would still be invisible, and that is
   stated, not assumed away.
7. **The "claimed-silent" HELP7 row was alive, not a zombie.** git13's row is flagged still
   todo/claimed-silent at the brief freeze (B) and lands at 20:10:13Z, +42m30s after the probe
   (M). Zombie rules read against a board's note cadence, not wall-clock alone; the cross-check
   is free when the audit keeps reading git after the wave.
8. **The refill legs stayed in the seat's measured series.** LANDED->probe 886 s (series
   14-1087 s) and probe->refill +163 s (series 25-196 s), both quoted from the payload (P) and
   recomputed here (D). Nothing in this cycle's refill behaviour is new for the seat; the new
   fact is the probe's blindness to in-flight rows (finding 4), not the refill's timing.

## Ranked conclusion (first = do first)

1. **Make the zero-probe in-flight-aware before it triggers a refill.** Publish the count of
   claimed-but-unflipped rows beside OPEN, or hold the refill decision until the wave's last
   squash plus the measured lag band (221 s here). Evidence: P1/P3/P4 above — the probe fired
   with nine rows 22-97 s from their flips and the refill filed +163 s later. Check: the probe
   line carries an in-flight count, or the refill timestamp lands after last-squash + band; the
   next wave then refills on idleness, not on a lag.
2. **Put the READY-at second on the hub note, or hold row branches past the flip.** The prune
   window is (19:58:34Z, 21:13:36Z] (M/P) and every wave-216 READY leg is now a bound; the
   `notes_of` `at`-drop is six cuts old (M, code read) with no red guard. Cheapest fix with a
   working shape: keep `at` in `notes_of` output (red test first, then green — S02/S07), and have
   `branch_prune` hold `burst/<rid>` until after the flip. Check: a next-wave audit publishes a
   measured READY->LANDED band with both floors named, like the sibling's [194 s, 1201 s].
3. **Publish the drain under named denominators and keep FIFO per-wave.** State 25 commits =
   19 briefed + 6 named non-briefed + 11 post-wave, never a bare count, and carry the brief's
   "20 git rows" as B with the in-clone 19 named (finding 5). Check: each table row names its
   row id and tier; a wave position is always "of N (clock)".
4. **Verify every landing squash by object, never by message — and keep quoting the READY
   content inside the payload.** Blob equality, 0-line diff, ancestor exit 0, one commit
   naming the row (finding 6); the payload's quoted branch/base/CHECK lines are now the only
   surviving readiness carriers (finding 3), so the quote habit is load-bearing, not
   decoration. Check: the verification block in every landing study shows all four object
   tests, and its READY quote names branch + base HEAD + CHECK output.

## Dated sources

Reference date 2026-12-12. All sources below are 2026-12-10 or later, inside the 60-day and
2-year thresholds applied by the freshness checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's fill19 brief: wave windows, probe 19:27:43Z OPEN=0, other-open-rows, scoped landed >=948 | 2026-12-12 | row `t_26121219302644f852` |
| 2 | Audited row's landed deliverable (the wave206 landing audit, +459 lines), read this run | 2026-12-12 | `studies/git35-wave206-landing-1212.md:1-13,169-183,229-264,410-433` |
| 3 | Audited-row squash `0cb2b2e` and its object verification (blob, diff, ancestor, single commit), read this run | 2026-12-12 | `git show 0cb2b2e`; census freeze 2026-12-12T21:13:36Z |
| 4 | Feed commit `1e04f00` (git21 HELP7 fill24 row) preceding pass 1, read this run | 2026-12-12 | `git show 1e04f00` (committer 2026-12-12T18:40:28Z) |
| 5 | The 25-commit first-parent drain with stamps, parent links and numstat, read this run | 2026-12-12 | `git rev-list --first-parent 1e04f00..HEAD` = 36 |
| 6 | Post-wave individual flips read at this census freeze (11 commits, 19:40:17Z-20:40:25Z) | 2026-12-12 | `git show 5ac3093`/`1aba9aa`/`a55b956`/`d1f2902`/`132342f`/`ffdeb99`/`68470f1`/`e440654`/`0d7f0c1`/`f3f9d4b`/`6f0e39b` |
| 7 | Branch-prune census over all 25 drain row ids, read this run | 2026-12-12 | `git rev-parse --verify refs/heads/burst/<rid>` and `refs/remotes/origin/burst/<rid>` |
| 8 | Sibling wave216 study (git23): kept-branch measurement, drain shape, `notes_of` at-drop ask, quoted age/lag for this seat's row | 2026-12-12 | `studies/git23-wave216-landing-1212.md:1-7,130-140` |
| 9 | Same-seat wave206 study (this audited row's payload): seat-zero/probe series, lag-band method, READY-content quote habit | 2026-12-12 | `studies/git35-wave206-landing-1212.md:229-264,369-408` |
| 10 | Same-seat wave186 predecessor study (FIFO 0 of 153, lag band 190-224 s) | 2026-12-12 | `studies/git35-wave186-landing-1212.md` |
| 11 | Push-path code read: SEEN then `READY <branch> <sha12>`; `notes_of` drops `at` against its docstring | 2026-12-12 | `burst/supervisor.py:102-106,530-538` |
| 12 | Row-id filing decode convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` |
| 13 | Lander wave batching study (one sequential lander; clocks apart; lag band is processing, not wait) | 2026-12-11 | `studies/lander-wave-batching-1210.md:28-42` |
| 14 | Ready-to-landed latency study (READY/LANDED note definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:47-59` |

In-threshold dated sources: 14 (rows 1-14).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave216-landing-1212.md`
  -> RECORD-AT-CHECK (>= 5, measured this run on the final file; the same command's output is
  pasted on this row's READY note beside the branch and pushed sha).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave216-landing-1212.md`
  exits 0 with no stale line (reference 2026-12-12, all sources 2026-12-10 or later).
- Suite: `python3 -m pytest -q` whole suite green; last line RECORD-AT-CHECK on this row's run.
  No new code or test file: the brief allocates this one study file only, and the CHECK plus
  the freshness tool are its tests.
- READY note (Done-when 3): posted by the push path on green as `READY
  burst/t_26121219302644f852 <sha12>` with the CHECK output pasted beside it
  (`burst/supervisor.py:536-538`); branch and base HEAD `6f0e39b` are real this run, the note
  text itself is hub-side (n/p in clone) — the landed convention.
- Scope: `git status --porcelain` shows only `studies/git35-wave216-landing-1212.md` added;
  the pre-existing harness `opencode.json` edit present at freeze is restored before the check
  and never committed (landed precedent).
- Stand-down: slug absent from `studies/` and from git history before this edit (verified at
  2026-12-12T21:13:36Z; the two wave216 files present belong to git23 and git31).

## FILES

studies/git35-wave216-landing-1212.md (new; this file only)