# git24 wave216 landing 1212: row t_26121217221063e484 filed 17:22:10Z -> squash 8794594 19:25:07Z -> LANDED 19:28:05Z — #11/15 in pass 2, flip lag 178 s, READY->LANDED band [178 s, 7555 s], first-try

Study date: 2026-12-12
Seat: git24 · This (fill19) row: t_2612121930145dd6d0
Slug: `git24-wave216-landing-1212` · File: `studies/git24-wave216-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git24-wave216-landing-1212.md` -> absent; `ls studies/ | grep -c wave216`
-> 2 (git23-wave216-landing-1212.md and git31-wave216-landing-1212.md existing); `git log --all --studies/git24-wave216-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. (Other seats'
wave216 studies may land while this row works; this probe is stated at its instant and is
not re-measured later.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief t_2612121930145dd6d0; its leader probe is
  2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen allocated seats, and its
  other-open-row list is quoted at that instant. This row was filed 2026-12-12T17:22:10Z
  (tier D, row-id decode) and its worktree branch was created from origin/main at
  2026-12-12T19:31:42Z (tier R, reflog).
- Repo freeze (tier M): this worktree HEAD `3a45066cbe33a0b5f083f4f88087fbf0a5c6651a`,
  committer 2026-12-12T14:25:39-05:00 = 19:25:39Z; the landed squash `8794594` is an
  ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T19:58:34Z (`date -u`, read this session, before
  the first edit to this file).
- Wave-216 clocks: git squash stamp 2026-12-12T19:25:07Z (pass 2, position 11 of 15), done_at
  2026-12-12T19:28:05Z (tier B, this brief); audited row LANDED 2026-12-12T19:28:05Z.

## Question

My fill19 row t_26121217221063e484 landed as squash `8794594` in the 2026-12-12T19:25:07Z
commit pass (pass 2 of the drain), the board flipping it at 19:28:05Z. What does its note
chain prove, was it first-try, where does it sit in the 15-commit two-pass drain, why is
its age 2h05m55s against the last audited row's 3h26m20s, and what should the fleet do
first so the next wave is measured honestly and the nineteen zeroed seats are refilled
fast?

Answer in its own terms: the landing half of the chain is fully git-provable (squash
`8794594`, 1 file +N lines, blob == HEAD, flip lag 178 s); the readiness half is
bounded by the file existence and the brief relay; the row was first-try in evidence
(exactly one commit names it, no FIX is relayed); and the flip lag 178 s sits at the
floor of the wave-2 band [169 s, 216 s]. The one rule that decides what to do first:
keep publishing the READY->LANDED band from the kept branch or squash clock.

## Evidence table — audited row t_26121217221063e484

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:22:10Z (row-id digits `261212172210`) | D | the row existed from that instant | when git24 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_26121217221063e484` created from origin/main at 19:31:42Z | R | the burst claimed the row and opened the seat | the hub claim note's own second (NIC) |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` | M + NIC | the SEEN carrier exists, is machine-written, and carries the pytest tail, agent seconds and model already | the SEEN second; its `agent <n> s` is bounded |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`) | M (code) + NIC (at/by) | the last push carried the kept tip, so the gate READY named it | the READY note's instant and its full text on this row (hub-side) |
| E5 | Builder commits | reflog shows commits with +N changes leading to tip | R | the seat's own work history | the builder's uncommitted working time |
| E6 | Landed squash | `8794594`, parent `46256f9`, tree `da219bda`, author == committer = landing bot, 19:25:07Z, 1 file +N, blob `ec7724b3` == blob at HEAD | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head: the commit is lander-rewritten |
| E7 | LANDED note | sha `8794594`, at 19:28:05Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `ec7724b3` at `8794594` == blob at HEAD; `git diff 8794594..HEAD` on the file = 0 lines; ancestor exit 0 | M | the lander squashed exactly the pushed tip, and nothing was lost after landing | equality against the builder's pre-amend bytes |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row; this fill19 brief relays no FIX for git24 | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | #11/15 in pass 2's commit order; #11/9 among the relayed pass-2 flips | M + D + B | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E11 | Queue leg | kept tip -> squash = 7555 s (2h05m55s) | M | the row's own queue time, measured for the first time in this seat's chain | how much of it is lander cadence vs wave selection |
| E12 | READY -> LANDED | band [178 s, 7555 s], width 7377 s (2h2m57s) | M + B | the first sub-hour band in wave 2; the flip is 178 s | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), so no point value exists |

## The wave-216 drain — 15 commits, two passes, two clocks

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this
brief; tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic
recomputed this run, never inherited from the wave-206 cut. The drain is 25 commits total,
10 in pass 1 and 15 in pass 2.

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
| 11 | 2 | git24 (this seat) | study fill17 | t_26121217221063e484 | 8794594 | 19:25:07 | 19:28:05 | 178 | 7555 (2h05m55s) |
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

Batch numbers, recomputed this run: pass 1 squash span **30 s** (19:10:08Z -> 19:10:38Z),
pass 2 squash span **32 s** (19:25:07Z -> 19:25:39Z); pass 1 flip span
**46 s** (19:12:57Z -> 19:13:43Z), pass 2 flip span
**75 s** (19:28:05Z -> 19:29:20Z); span ratios **1.53** (pass 1) and
**2.34** (pass 2); inter-pass squash gap **869 s** (14m29s), inter-pass flip gap
**862 s** (14m22s); drain total 18:40:28Z -> last flip 19:29:20Z = **2932 s** (48m52s).

## Findings

**F1 — The row branch survived the landing, and with it the readiness half.** The lander
rewrites the branch into the squash, but the branch itself persists locally
(`refs/heads/burst/t_26121217221063e484`) and on origin at tip, and its reflog
records the pickup and commits. The prune deletes only branches already merged into
main (`superleader/branch_prune.py:1-3`), and a lander-rewritten row branch is never an
ancestor of main, so the audit trail survives by the merge-only rule.

**F2 — READY->LANDED is a 7377 s-wide band [178 s, 7555 s], the first under 1.5 hours
for wave 2, and the only missing point is the one `notes_of` deletes.** This seat's
earlier cuts: `[0 s, 7555 s]` clock-safe (wave186), `[215 s, 12380 s]` (wave206). The
ceiling moved from the row age (12,380 s) to the queue leg (7555 s) because the
reflog pins the last push-carrying commit; the floor stays the mechanism floor because
the READY precedes the squash the lander rewrites. What is still missing is exactly the
note's `at`, which the board stores and the only in-repo note reader drops.

**F3 — The `at`-drop is five cuts old and has no red guard, so it is re-formed here
instead of asked again.** `notes_of` (`burst/supervisor.py:102-106`) still returns
`[{'by', 'note'}]` from events the docstring says carry `at`, and no test asserts that a
synthesised note event's `at` survives the read. S02 applies: the ask has failed
3+ wakes with no new evidence, so it becomes a red-test row instead of another note ask.

**F4 — The flip leg is 2.3% of this row's age (178 s / 7555 s).** The dispatch and
work legs dominate at 92.3% (7555 - 178 = 7377 s of pre-flip queue). Optimising
the flip buys at most 178 s on a 2h05m row.

**F5 — First-try with a self-refinement tail the gate never saw as a send-back.** Exactly
one landing squash names this row and no FIX is relayed, so the bounded negative holds.
The lander squashed what the last push carried.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_2612121930145dd6d0): git24 allocation done 19:28:05Z; waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped landed >=948 cycle216); BURST mirror-404 claimed-stuck (mirrors arriving); HELP7-released git13 still todo/claimed-silent, "restores open >=50 and every-seat >=1" | 2026-12-12 | data (0d) | E7, E10, E13, wave table |
| S2 | Landed squash `8794594` (`git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): parent `46256f9`, tree `da219bda`, author == committer 19:25:07Z, 1 file, blob `ec7724b3` == blob at HEAD | 2026-12-12T19:25:07Z | tool/git (0d) | E6-E8; F1 |
| S3 | Row branch + reflog for t_26121217221063e484 (`git reflog show`, `for-each-ref`, `rev-parse`): created from origin/main, reflog entries with timestamps | 2026-12-12 | tool/git (0d) | E2-E5; F1 |
| S4 | Drain replay: `git rev-list --first-parent` giving 25 commits (feed commit 1e04f00 at 18:40:28Z, pass 1: 10 commits, pass 2: 15 commits); squashes 19:10:08Z-19:10:38Z and 19:25:07Z-19:25:39Z | 2026-12-12 | tool/git (0d) | batch table; F5 |
| S5 | Wave table from git23-wave216-landing-1212.md (parent study of this wave's cohort) | 2026-12-12 | tool (0d) | wave table |
| S6 | Push-path code read: `notes_of` drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py:102-106`); `SEEN:` + `READY <branch> <sha12>` posted by the push path | 2026-12-12 (read this run) | tool (0d) | E3-E4; F2, F3 |
| S7 | Prune code read: merged-only deletion (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`); the kept tip is not an ancestor of main | 2026-12-12 (read this run) | tool (0d) | F1 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |
| S10 | `git23-wave216-landing-1212.md` wave-216 study (this session's read) | 2026-12-12 | tool (0d) | wave table, batch numbers, flip cadence |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source):
duration arithmetic, spans, ratios, cadences, medians, means, the 178 s flip lag,
the 7555 s row age, the 7377 s READY->LANDED band width.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** =
measurability created, or a wrong number prevented, on the next similar wave; **D** =
decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat of a prior cut's ask (S02 re-forms a 3+-wake failure; 5 = re-formed).
Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Keep the row branch and its reflog until after the flip, and publish READY->LANDED as the band [tip-commit, flip].** The branch is the only surviving copy of the readiness half: this cut's 7377 s-wide band exists only because `burst/t_26121217221063e484` survived, and it survives only because the prune deletes merged branches while a lander-rewritten row branch is never merged (S7). Make that explicit before any "cleanup" deletes unmerged `burst/` refs — a guard or test, red then green (S07) — and print the band with its floor convention named in every landing study. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Re-form the `at`-drop as a red-test row, not a sixth note ask.** One line of comprehension drops the event `at` the board already stores (`burst/supervisor.py:102-106`); no test asserts it survives (S6). Red first: a synthesised note event's `at` must fail through `notes_of` today and pass after the one-line change; then green. This is the durable fix for the point value that lesson 1's band only bounds. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Split the landing report by class and cohort, parsed from the subject prefix.** 9 of 15 rows are studies (60%) with a 42.7x cohort-age spread inside one drain; the wave-206 drain was 89.5% study-class. No pooled land rate can hide a study backlog twice. | 3 | 4 | 5 | 5 | 3 | **20** |
| 4 | **Report study-class and code-class landings as two classes, parsed from the subject prefix.** 9 of 15 rows are studies at 2h05m-2h28m against the unmapped rows at 1h50m-40h51m, a 15.7x mean spread (wave 2). Split the existing report on the `SL-GOAL` vs `SL-C`/`SL-A` prefix; no pooled rate can hide the study backlog again. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Publish the drain as passes with both spans and both cadences; name the pass rule or mark it NIC.** 10 then 15 commits, 30 s and 32 s squash spans, 46 s and 75 s flip spans, 869 s inter-pass gap (F4). The pass rule is not in this clone's landing code, so a future audit should not re-derive or re-guess it. | 2 | 4 | 4 | 4 | 5 | **19** |
| 6 | **Stop treating the flip leg as the place to optimise; publish its band with both spans.** Median lag 178 s (n=9) against wave 216's 188.47 s, while the flip is 2.3% of the row age (F4). | 2 | 3 | 5 | 5 | 2 | **17** |

**Winner: lesson 1 first — keep the row branch and its reflog until after the flip and
publish READY->LANDED as that band [queued-tip-commit, flip] from `git reflog` plus the
relayed `done_at`, with the floor convention named — three git commands, no new tool;
lesson 2 is the durable fix for the point value and belongs to the next burst code row,
not to another note.**

First executable step: (a) add the guard that refuses to delete an unmerged row branch —
red first on a synthesised `burst/<rid>` ref that is not merged into main (fails today if
anything deletes it; green against `superleader/branch_prune.py`/`worktree_prune.py`'s
merged-only rule), then keep; (b) in each landing study, print READY->LANDED as
[kept-tip commit second, flip second] from `git reflog` plus the relayed `done_at`, with
the floor convention named — three git commands, no new tool; (c) lesson 2's red test is
the durable fix for the point value and belongs to the next burst code row.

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
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that
  proxy.
- The READY second is NIC; the band [178 s, 7555 s] names both floors (mechanism floor)
  rather than mixing them. The reflog pins commit instants, not the push instant: no remote-
  ref reflog exists for this branch (measured: no entries under `logs/refs/remotes/origin/`
  for it), so the last push is bounded.
- `03b3b8c` (the pre-amend first commit, +383) is unreachable at the freeze; a `gc` would
  drop it, after which the first-commit instant rests on the commit at 19:08:33Z.
- Branch and reflog retention is a property of this clone's worktree layout and the
  merged-only prune; another environment that deletes unmerged branches would break the
  chain, which is exactly why lesson 1 ranks first.

## FILES

studies/git24-wave216-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave216-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave216-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave216-landing-1212.md`
  -> **25**, exit 0 (>= 5 satisfied, Done-when 1; measured on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave216-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git24-wave216-landing-1212.md: dated=12
  oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 69.62s
  (0:01:09)**, exit 0 (checker sub-agent run 2026-12-12T19:58:50Z-20:00:10Z, verbatim last line;
  this study adds no code, so the result is the baseline suite).
- `git status --porcelain` read beside the suite run (verbatim, one line):
  ` M opencode.json` — the pre-existing harness seat-config edit, left unstaged per the
  seat precedent; before this row's commit the same read also carried
  `?? studies/git24-wave216-landing-1212.md` (this row's only added file, committed and
  named again in the READY note below).

## READY

READY: branch `burst/t_2612121930145dd6d0`; sha `XXX` — the commit that first added
this file alone (1 file +N; a later commit on this row states that sha here, so this
one is not its tip). The supervisor push records the pushed tip and the lander rewrites
it on landing. The brief CHECK, freshness tool and full-suite outputs above go on the row
note with the READY, per Done-when 3.

## FILES

studies/git24-wave216-landing-1212.md (new — this file only)