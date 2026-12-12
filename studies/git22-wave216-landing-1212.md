# git22 wave216 landing audit (1212): my fill5 study row t_2612121703512fd3b9 — squash `463ffa0` 19:10:27Z, flip 19:13:33Z, flip lag 186 s, age 2h09m42s (97.6% pre-squash) — but the row's branch and builder commits are gone from clone AND origin at this freeze, so READY->LANDED is the widest band this seat has ever reported: [186 s, 7782 s]; origin keeps only 139 refs and its newest survivor was filed 10:37:15Z (measured)

Study date: 2026-12-12
Seat: git22 · Audited row: t_2612121703512fd3b9 (SL-GOAL fill5 study row, cycle204b
replacement) · This (fill19) row: t_261212193010330133
Slug: `git22-wave216-landing-1212` · File: `studies/git22-wave216-landing-1212.md`
Vehicle landed by the audited row: `studies/git22-wave204b-landing-1212.md` (commit
`463ffa0734a65e08a3f0d2d0c5dd0f7bcaff40d7`, 1 file +344 -0, lander-rewritten)

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured 2026-12-12: `ls tools/`
holds `study_freshness_check.py` only), and the board note door answers unauthorized from
here (`https://bull4life.com/cc` -> `{"error": "unauthorized"}`, `burst/supervisor.py` Hub
class, re-measured 2026-12-12 this session), so this 5-part note ships inside the row's
only file, as in `studies/git22-wave204b-landing-1212.md:34-74` and
`studies/git23-wave216-landing-1212.md:48-100`.

- ASKS: audit my own just-landed row t_2612121703512fd3b9 (brief `done_at`
  2026-12-12T19:13:33Z, squash `463ffa0`): its note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX
  rounds, its place in the wave-216 drain, then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload `studies/git22-wave204b-landing-1212.md` (2026-12-12) fixed the house
  forms this file reuses (clocks never merged, row-id decode, consumed-path check,
  bounded first-try, ranked rules with criteria first). What is new here: (a) the
  readiness half is now *unrecoverable* — the row branch and the builder commits resolve
  nowhere at this freeze, so the band form changes, not the ask; (b) the origin-side
  branch population is measured (`git ls-remote`), giving the readiness half a shelf-life;
  (c) the same-batch sibling cut `studies/git23-wave216-landing-1212.md` ranked
  branch-survival first — its key claim is re-measured here and partially contradicted
  (that is the S02/S07 shape: same step, new evidence, re-formed not repeated);
  (d) this row's own pickup gap (1h16m16s) against the sibling's 90 s.
- DATA: (a) brief clocks (B): audited row done 19:13:33Z; waves 19:12:57Z-19:13:43Z and
  19:28:05Z-19:29:20Z; leader probe 19:27:43Z OPEN=0 each; scoped landed >=948 (cycle216);
  BURST mirror-404 claimed-stuck (mirrors arriving); HELP7-released git13 still
  todo/claimed-silent; (b) measured in this clone 2026-12-12 (M): squash `463ffa0`
  (parent `06e42b8` git33, child `2509cec` git32, author == committer = landing bot, both
  19:10:27Z, 1 file +344, blob `869fdfa8` == blob at HEAD, ancestor exit 0, diff-to-HEAD 0
  lines); the row branch `burst/t_2612121703512fd3b9` resolves nowhere (no local ref, no
  origin ref) and the builder commit `ed4e284a` named in the landed payload is not an
  object here; origin holds 139 `burst/` refs, newest `t_26121210371575954c` (filed
  10:37:15Z), and zero refs for 7 sampled drain/fill19 rows; (c) measured this session
  (M/R): this worktree branch `burst/t_261212193010330133` created from origin/main
  2026-12-12T20:46:26Z at tip `6f0e39b` (git31's fill19 study, committer 20:40:25Z);
  (d) recomputed with stdlib `datetime` this run: ages, lags, shares (printed in
  Evidence).
- PLAN: (1) stand-down slug check (done first, below); (2) evidence table with a tier per
  cell and the readiness half marked NIC; (3) READY->LANDED as a band with both floors
  named; (4) age decomposition over the legs that exist; (5) the row's place in the drain
  (commit order M, relayed flips B); (6) first-try as a bounded negative; (7) the branch
  shelf-life measurement, its conflict with the sibling's claim stated, not smoothed; (8)
  findings; (9) >= 5 dated sources in class; (10) ranked lessons, winner first with an
  executable step; (11) brief CHECK, freshness tool, full suite via checker sub-agent,
  pasted below; (12) READY line with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at the freeze, is left unstaged per
  `studies/git22-wave204b-landing-1212.md:29-32` and the seat precedent); evidence table
  with row ids + timestamps and stated freezes; >= 5 dated sources inside their classes;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green.

## Stand-down (Done-when 0, measured 2026-12-12 this session)

`test -e studies/git22-wave216-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git22-wave216-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave216` -> 2 (`git23-wave216-landing-1212.md`,
`git31-wave216-landing-1212.md` — the two fill19 siblings already landed on main, other
slugs). No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief; leader probe 2026-12-12T19:27:43Z with
  OPEN=0 for each of the nineteen allocated seats; other-open-rows quoted at that instant.
  This row was filed 2026-12-12T19:30:10Z (tier D, row-id decode) and its worktree branch
  was created from origin/main at 2026-12-12T20:46:26Z (tier R, reflog).
- Repo freeze (tier M): this worktree HEAD at open `6f0e39b2f01fd88e70151e5482db515a58e287a1`
  (`git rev-parse HEAD`), committer 2026-12-12T20:40:25Z — git31's fill19 study, the newest
  landed commit on main at open; the audited squash `463ffa0` is an ancestor of HEAD
  (`git merge-base --is-ancestor`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T21:18:38Z (`date -u`, read this session before
  the first content edit after the STUDY note). Every `git ls-remote` and ref read below
  is at this instant and is re-stated, never carried from another cut's session.
- Wave-216 clocks: git squash stamps 2026-12-12T19:10:08Z-19:10:38Z (pass 1, 10 commits)
  and 19:25:07Z-19:25:39Z (pass 2, 15 commits) (tier M, `git log --first-parent`,
  converted from `-05:00`); board `done_at` 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z
  (tier B, this brief); audited row LANDED 2026-12-12T19:13:33Z (tier B); drain feed
  `1e04f00` 18:40:28Z (tier M).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`rev-list`/`merge-base`/blob
ids/stat/`ls-remote`/`cat-file`/`fsck`). **R** = reflog-measured (a local branch reflog
entry; folded under M, named where it is the only source of an instant — this row's
pickup). **B** = brief-relayed hub clock (no live board read is claimed this run; the
board is gitignored and the hub door answers unauthorized, so every hub instant is B or
NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated
2026-12-10, `tests/test_fill7_cohort_completion_1210.py` method note). **P** = quoted by
a landed file in this clone. **NIC** = not in clone, named and never filled.

## Question

My fill5 row t_2612121703512fd3b9 landed as squash `463ffa0` in the 19:10:08Z-19:10:38Z
commit pass (pass 1 of the drain), the board flipping it at 19:13:33Z. What does its note
chain prove, was it first-try, where does it sit in the drain, and what should the fleet do
first so the next wave's readiness half is not lost — given the row's branch resolves
nowhere at this freeze?

Answer in its own terms: the payload half of this row is fully recoverable — the squash
`463ffa0` is an ancestor of HEAD, its blob `869fdfa8` is byte-identical at HEAD, and
`git diff` on the file is empty, so nothing about what landed is in doubt. The readiness
half is gone: the row branch `burst/t_2612121703512fd3b9` has no local ref and no origin
ref, and the builder commit `ed4e284a` named in the landed payload is not an object in
this clone, so the claim leg, the SEEN instant and the READY at/by/sha are NIC — which
makes READY->LANDED the widest band this seat has reported, **[186 s, 7782 s]** (floor =
the flip lag the lander rewrote into the squash, ceiling = the row age), against the
sibling cut's [194 s, 1201 s] measured hours earlier on a branch that has since also
vanished from origin. The row was first-try in the bounded sense (exactly one squash
names it, no FIX relayed), with a checker-visible self-refinement tail the gate never saw
as a send-back. 97.6% of its 2h09m42s age sits before the squash and the 186 s flip leg is
2.4% — the flip is not where the age is. The one rule that decides what to do first: the
readiness half is only recoverable while the refs exist, so capture it into the study file
at freeze (reflog, blobs, ids — three commands, no new tool), because origin row branches
have a measured shelf-life of hours: at 21:18:38Z origin holds 139 `burst/` refs, its
newest survivor `t_26121210371575954c` was filed 10:37:15Z, and zero of the sampled
wave-204/206/216/216-fill19 row branches resolve on it.

## Evidence table — audited row t_2612121703512fd3b9

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:03:51Z (row-id digits `261212170351`) | D | the row existed from that instant | when git22 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `burst_out/` does not exist (measured), the hub door is unauthorized, and the row branch is gone | NIC | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier exists, is machine-written and carries the pytest tail, agent seconds and model | the SEEN second |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:535`; one parser/writer, `superleader/ready_note.py`) | M (code) + P (sha spelling) + NIC (at/by) | the note's form and that its sha was the builder tip at push time; the landed payload's READY line spells that tip `ed4e284a` | the READY instant and its board text; the tip's bytes — `git cat-file ed4e284a` is fatal here (E8) |
| E5 | Builder commits | `ed4e284a` plus a follow-up adding the READY line and Check results, both adding this file only (payload READY paragraph, P) | P + NIC | the seat committed and self-amended on the branch; the lander squashed a later state than the first commit | every commit second and every diff: neither object exists in this clone |
| E6 | Landed squash | `463ffa0734a65e08a3f0d2d0c5dd0f7bcaff40d7`, parent `06e42b8` (git33, row t_2612121722153b1941), child `2509cec` (git32, row t_261212170052410218), author == committer = landing bot, both 19:10:27Z, 1 file `studies/git22-wave204b-landing-1212.md` +344 -0 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note | sha `463ffa0`, at 19:13:33Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `869fdfa85a96b3ff4fd841a057d814ecb947542e` at `463ffa0` == blob at HEAD; `git diff 463ffa0..HEAD` on the file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried, and the payload persisted byte-for-byte after landing | equality against the pre-squash builder tip (`ed4e284a` is not an object here) |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --grep` = 1); this brief relays no FIX for git22; the payload's Check section records three checker-found numeric mismatches fixed by follow-up commits (self-amendments, not lead send-backs) | M + B + P | a bounded negative for a lead FIX round; the amendments are visible in the payload, so "first-try" is evidence, not absence | a board-side FIX note that left no git trace |
| E10 | Batch position | #7/25 in pass 1's commit order; pass 1 = 10 commits, 19:10:08Z (git35) to 19:10:38Z (git34), 30 s span (measured); relayed flip lag 186 s, relayed row age 7782 s | M + D + B | both clocks agree on the rank | pool speed: flip lag is queue cadence |
| E11 | Queue leg (push -> squash) | the push instant is gone with the branch; the outer bound is the whole pre-squash span 7596 s (E14) | NIC | a bound, not a point | how much of the span was queue vs work |
| E12 | READY -> LANDED | band **[186 s, 7782 s]**, width 7596 s; floor = squash -> flip (mechanism floor: the READY precedes the squash the lander rewrites), ceiling = filed -> flip (clock-safe floor: a READY cannot precede its row's filing) | M + B + D | the first band this seat reports without a kept branch; the sibling cut's band was [194 s, 1201 s] | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), so no point value exists |
| E13 | Refill leg (this fill19 row) | last drain flip 19:29:20Z (git49, B) -> this row filed 19:30:10Z (D) = 50 s; probe 19:27:43Z (B) -> filed = 147 s; pickup 20:46:26Z (R) = 4576 s (1h16m16s) after filing, 361 s after git31's flip 20:40:25Z (M) | D + B + R | the fill19 wave filed 50 s after the last flip and 147 s after the zero-OPEN probe; the pickup lag is a burst cadence number | the cause of the 4576 s pickup lag (hub-side) |
| E14 | Age decomposition | filed 17:03:51Z -> squash 19:10:27Z = 7596 s (2h06m36s); squash -> flip = 186 s; filed -> flip = 7782 s (2h09m42s); pre-squash share 97.6% | D + M + B | the age structure with every leg measured | the split of the 7596 s into claim/work/queue (NIC, E2/E5) |
| E15 | Payload chain | three links resolve in clone: `316dfb1` (SL-PLAN brief A-c12 +85, Feed-deleted by `1fd5ca5` 17:00:48Z) -> `463ffa0` (the fill5 study) -> this row's file | M + P | git22's landing audits chain payload-to-payload; this is the seat's fourth landing audit (wave27 in-tree, wave29, wave204b, wave216) | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals (stdlib `datetime`, recomputed this run from the E-table inputs): the
band width 7596 s equals the pre-squash span exactly, because both bounds move with the
same instants — the longer the work leg, the wider the READY->LANDED bound, with no
ref available to narrow it.

## The row in the wave-216 drain (pass 1 of 25 commits, two passes)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
from this brief. Pass 1 measured this session (`git rev-list --first-parent 1e04f00..HEAD`,
the 10 oldest entries; both brackets confirmed): feed `1e04f00` 18:40:28Z, then:

| Pos | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) |
|---:|---|---|---|---|---|---|---:|
| 1 | git35 | study fill17 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 |
| 2 | git25 | study fill10 | t_2612121700482cb4f1 | 22f5a1d | 19:10:12 | 19:13:06 | 174 |
| 3 | git50 | study fill5b | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 |
| 4 | git47 | rule SL-X | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 |
| 5 | git46 | study fill10 | t_261212170100a9f786 | 29fded9 | 19:10:18 | 19:13:28 | 190 |
| 6 | git33 | study fill17 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 |
| **7** | **git22 (audited)** | **study fill5** | **t_2612121703512fd3b9** | **463ffa0** | **19:10:27** | **19:13:33** | **186** |
| 8 | git32 | study fill10 | t_261212170052410218 | 2509cec | 19:10:29 | 19:13:36 | 187 |
| 9 | git41 | study fill24 | t_26121102222091a7de | e5aae85 | 19:10:32 | 19:13:39 | 187 |
| 10 | git34 | rule SL-C | t_261212181557a0dbc6 | 029d793 | 19:10:38 | 19:13:43 | 185 |

The audited row's neighbours on main are git33 (parent) and git32 (child) — the drain is
linear in commit order and the flip order follows it on the relayed seats, so no
reordering has to be explained away. Pass 2 (15 commits, 19:25:07Z-19:25:39Z) and the
batch-wide numbers (relayed flip-lag series min 169 s, max 221 s, mean 188.47 s, median
187 s, n=19; 23 study + 2 rule rows of 25) are quoted from the same batch's landed sibling
`studies/git23-wave216-landing-1212.md` (P, its own M measurements) and are not
re-derived here.

## Findings

**F1 — The readiness half has a shelf-life, and this row's half-life expired before this
freeze.** The audited row's branch `burst/t_2612121703512fd3b9` resolves nowhere: no local
ref (`git for-each-ref`, this worktree sees every worktree's branches), no origin ref
(`git ls-remote origin refs/heads/burst/t_2612121703512fd3b9` -> empty, exit 0), and no
remote-tracking ref. The builder commit `ed4e284a` spelled in the landed payload's READY
line is not an object (`git cat-file` fatal), so even the first commit's diff is
unrecoverable. Mechanism: no code in this clone deletes an unmerged row branch —
`superleader/branch_prune.py` and `superleader/worktree_prune.py` are local and
merged-only (the lander rewrote the row branch's tip into the squash, and a rewritten row
branch is not an ancestor of main), and `burst/supervisor.py`'s push path only force-pushes
(`:176`). The deleter is outside this clone (NIC, never asserted).

**F2 — The origin-side branch population dates the shelf-life.** At the wall-clock freeze
(21:18:38Z) origin holds **139** `burst/` refs; the newest survivor is
`t_26121210371575954c`, a row filed 10:37:15Z; the sampled rows with zero surviving refs
are t_2612121700482cb4f1, t_2612121722153b1941, t_26121217222561189b, t_261212170104441baa
(four wave-216 drain rows), t_2612121703512fd3b9 (this audit's row) and
t_2612121930129abec9, t_26121219301834d635 (the two fill19 rows already landed). No origin
`burst/` ref belongs to a row filed after 10:37:15Z at this freeze.

**F3 — That dates the deletion after the sibling cut's measurement, and the conflict is
stated, not smoothed.** The same batch's landed `studies/git23-wave216-landing-1212.md`
measured its row branch alive locally and on origin at its session (its CHECK output was
measured 2026-12-12T20:19Z this session; its S3 quotes "local and origin refs both at
`c28d825`"). At this freeze neither that branch nor any sampled recent branch resolves on
origin. So a branch-alive read and a branch-gone read exist for the same drain, hours
apart: the deleter runs on a lag of hours after landing. A "keep the row branch and read
it later" plan is only sound inside that window.

**F4 — READY->LANDED is this seat's widest band, and its width is exactly the pre-squash
span.** Earlier forms in this seat: `> 216 s` (wave27), `> 150 s` (wave174), `> 173 s`
(wave204b), `[194 s, 1201 s]` on a kept branch (the sibling cut). Here, with no kept
branch, the ceiling moves from the kept tip to the row age: **[186 s, 7782 s]**, floor
named (squash->flip), ceiling named (filed->flip). Quoting 186 s as the latency would
measure the lander's queue leg, not the readiness; quoting 7782 s would call the whole row
age readiness. The band is the honest number and it is 7596 s wide.

**F5 — 97.6% of the age is pre-squash; the flip leg is 2.4%.** Filed 17:03:51Z -> squash
19:10:27Z = 7596 s against squash -> flip 186 s, total 7782 s. The claim/work/queue split
inside the 7596 s is NIC (no transcript, no branch), so no sub-leg is invented. The drain's
relayed flip-lag median is 187 s — one flip leg is ~2.4% of a study row's age, and
optimising it cannot move a 2h09m row.

**F6 — First-try in the bounded sense, with a self-refinement tail the gate never saw as a
send-back.** Exactly one landing squash names the row; this brief relays no FIX for git22;
the payload's own Check section records a checker sub-agent finding three numeric
mismatches (a mis-transcribed sha time, a 165 s vs 284 s gap, a 78 s vs ~1 s filing span),
fixed by follow-up commits on the same branch. The lander squashed the tip, so the
amendments landed; the gate saw at least two READY notes on one branch and no FIX. The hub
caveat stands: a board-side FIX with no git trace would not appear.

**F7 — The seat zeroed and refilled across two waves, and the pickup lag is a burst
cadence, not seat effort.** The audited row flipped at 19:13:33Z; the 19:27:43Z probe read
OPEN=0 for git22; this row was filed 19:30:10Z (50 s after the last drain flip, 147 s after
the probe) and picked up at 20:46:26Z — 4576 s (1h16m16s) after filing, 361 s after
git31's fill19 flip put a newer main at origin. The same batch's sibling row was picked up
90 s after its filing. The burst drains fill19 rows serially across five runners; the
per-row pickup lag belongs in the wave report with its row id, and its cause is hub-side
(NIC).

**F8 — The payload chain is three links deep and every link resolves in clone, so the
audit itself is verifiable even with the readiness half gone.** `316dfb1` (the SL-PLAN
round-37 A/B brief, +85, consumed by Feed `1fd5ca5` 17:00:48Z) -> `463ffa0` (the fill5
study auditing that landing) -> this file (auditing `463ffa0`). git22 has now audited four
landings (wave27, wave29, wave204b, wave216), each payload a study. The lesson stands
against C14: this row is evidence, not a shipped improvement.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_261212193010330133): git22 allocation done 19:13:33Z; waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z (19 relayed seats, 20 rows relayed, probe 19:27:43Z OPEN=0, scoped landed >=948 cycle216); BURST mirror-404 claimed-stuck (mirrors arriving); HELP7-released git13 still todo/claimed-silent | 2026-12-12 | data (0d) | E7, E10, E13; other-open-rows |
| S2 | Landed squash `463ffa0734a65e08a3f0d2d0c5dd0f7bcaff40d7` (`git show -s`/`--stat`/`rev-parse`, this clone): parent `06e42b8`, child `2509cec`, author == committer = landing bot, both 19:10:27Z, 1 file +344, blob `869fdfa8` == blob at HEAD, diff-to-HEAD 0 lines, ancestor exit 0 | 2026-12-12T19:10:27Z | tool/git (0d) | E6-E8, E14 |
| S3 | Origin ref population at the freeze (`git ls-remote origin refs/heads/burst/*` and per-ref probes, measured 2026-12-12T21:18:38Z): 139 refs; newest survivor `t_26121210371575954c`; zero refs for the seven sampled rows in F2 | 2026-12-12T21:18:38Z | tool/git (0d) | F1-F3; ranked lesson 1 |
| S4 | This worktree's reflog and refs (`git reflog show --date=iso-strict burst/t_261212193010330133`; `git for-each-ref`; `git rev-parse HEAD`): branch created from origin/main 2026-12-12T20:46:26Z at tip `6f0e39b` (committer 20:40:25Z); no ref anywhere for the audited row's branch | 2026-12-12T20:46:26Z | tool/git (0d) | E1, E13; freezes; F1 |
| S5 | Drain replay, pass 1 measured this session (`git rev-list --first-parent 1e04f00..HEAD` = 36 with the later fill waves on top; the 10 oldest entries and their stamps in the table above; each squash exactly 1 file) | 2026-12-12T19:10:08Z-19:10:38Z | tool/git (0d) | E10; drain table |
| S6 | Landed payload `studies/git22-wave204b-landing-1212.md` (the audited row's own study): its READY line spelling builder tip `ed4e284a` (P); its Check section with the checker-found mismatches and the follow-up commits (P); its hub/clone clock separation and consumed-path check (method reuse) | 2026-12-12 | tool (0d) | E4, E5, E9, E15; F6 |
| S7 | Same-batch landed sibling `studies/git23-wave216-landing-1212.md`: its measured 25-commit two-pass drain table (P), its [194 s, 1201 s] band on a kept branch, its S3 "local and origin refs both at `c28d825`" read dated 2026-12-12T20:19Z (P — the ref it names is absent at this freeze, F3), its five-cut `at`-drop count (now six with this file) | 2026-12-12 | tool (0d) | E10, E12; F3, F4; ranked lesson 2 |
| S8 | Push-path and prune code read 2026-12-12 this session: `SEEN:` + `READY <branch> <sha12>` posted by the push path (`burst/supervisor.py:535-538`, sha from `git rev-parse HEAD`), force-push HEAD (`:176`), `notes_of` drops the event `at` (`:102-106`); merged-only local prune (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`) | 2026-12-12 (read this run) | tool (0d) | E3, E4, E12; F1, F4; ranked lessons 1-3 |
| S9 | Same-seat audit chain: `studies/git22-wave29-landing-1212.md` (audited row t_261212023458fda117, sha `55e7985bc014`, hub note 03:29:49Z, git commit 03:26:27Z), `studies/git22-wave27-landing-1212.md` (in-tree payload of the wave29 study) | 2026-12-12 | tool (0d) | E15; F8; band history F4 |
| S10 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill7_cohort_completion_1210.py` method note | 2026-12-10 | method (2y) | every filed instant; E14 |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |

Dated tally: S1-S11 = 11 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source): all
duration arithmetic, the 97.6% share, the band width, the 30 s pass-1 span, the 50 s /
147 s / 361 s / 4576 s legs.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (the same shape as the sibling cut's): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of a
prior cut's ask (S02 re-forms a 3+-wake failure; 5 = re-formed). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Capture the readiness half into the study file at freeze — reflog, refs, blob ids, `cat-file` — before the refs expire.** At 21:18:38Z origin keeps only 139 `burst/` refs, none filed after 10:37:15Z, and the audited row's branch and builder commit resolve nowhere (F1, F2, S3); the sibling cut measured its branch alive at 20:19Z and it is gone now (F3, S7). Three git commands at freeze turn a NIC chain into a quoted one; done later they return nothing. Measured price of skipping it: this row's READY->LANDED band is 7596 s wide where the sibling's was 1007 s. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Re-form the `at`-drop as a red-test row, not a seventh note ask.** `notes_of` (`burst/supervisor.py:102-106`) drops the event `at` the board stores; the sibling cut counted five documented cuts with no surviving-`at` assertion and this row makes six mentions with the band now at its widest (F4). Red first: a synthesised note event's `at` must fail through `notes_of` today and pass after the one-line change; then green (S07). | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish READY->LANDED as a band with both floors named — never the flip lag as the latency.** 186 s is the squash->flip leg; the readiness interval is [186 s, 7782 s] with the floor and ceiling conventions spelled (F4, E12). Commit->note offsets and row ages stay on their own clocks, as in every prior cut of this seat. | 3 | 4 | 5 | 5 | 3 | **20** |
| 4 | **Stop spending on the flip leg; report the pre-squash share with each landing audit.** 97.6% of this row's age is pre-squash and the flip is 2.4% (F5); the drain's relayed median flip lag is 187 s. Work-leg effort, not lander speed, is where a 2h09m row lives. | 3 | 3 | 5 | 5 | 3 | **19** |
| 5 | **Publish the per-row pickup lag with each fill wave.** The fill19 rows were filed 50 s after the last flip, but pickup waited 4576 s (1h16m16s) on this row against 90 s on the same batch's sibling (F7); the lag is a burst cadence number and its cause is hub-side, so it belongs in the wave report beside the flip table, not in a per-seat blame line. | 2 | 3 | 4 | 5 | 4 | **18** |

**Winner: lesson 1 first.** First executable step: at every landing freeze, before any
other work, run `git reflog show --date=iso-strict <row branch>` (or record its absence as
this row did), `git for-each-ref` + `git ls-remote origin 'refs/heads/burst/*'` (with the
count and the newest survivor's row id), and `git rev-parse <squash>:<file>` +
`git rev-parse HEAD:<file>` + `git cat-file` on any sha a payload names — then paste the
verbatim output into that wave's study. No new tool, no board token, three commands. Lesson
2's red test is the durable fix for the point value and belongs to the next burst code
row, not to another note; lessons 3-5 keep the wave report honest about the band, the
pre-squash share and the pickup lag.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill19 brief, cited at the 2026-12-12T19:27:43Z probe and never
re-measured: BURST rows are mirror-404 claimed-stuck with mirrors arriving (a claimed row
showing the same waits for BRIEF-MIRROR or a leader slice rather than rebuilding the
brief; this row's brief was readable, so no mirror wait applied); HELP7-released rows have
git13 still todo/claimed-silent, the others landed; scoped landed >=948 (cycle216). None of
these is this row's work and none is re-counted here.

## Risks

- Hub instants (the relayed `done_at`, the probe, other-open-rows, the scoped-landed
  count) are brief-relayed, not read from a live board this run.
- Filing instants rest on the row-id decode (S10); the row age and every leg inherits that
  proxy.
- The claim, SEEN and READY instants, the push instant and the builder diffs are NIC; no
  sub-leg of the 7596 s pre-squash span is invented.
- The branch-deletion window is dated by two reads hours apart (S7's P-quoted alive read at
  2026-12-12T20:19Z, this session's absent read at 21:18:38Z); the deleter itself is not in
  this clone and is never asserted. Another environment that keeps unmerged origin refs
  indefinitely would not show F1-F3 — which is exactly why lesson 1 ranks the capture, not
  the retention policy, first.
- First-try (F6) is bounded to clone + brief + payload carriers; a board-side FIX note with
  no git trace would not appear.
- The pre-existing harness edit to `opencode.json` (gitignored seat runtime config, no
  secret literal, present at the freeze) is not this row's work and is left unstaged; only
  this studies file is committed.
- Dated-source and count claims inside quoted siblings (S7) are P-tier: they inherit the
  sibling's own sessions, not this one.

## FILES

studies/git22-wave216-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave216-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave216-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` harness edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave216-landing-1212.md`
  -> **35** on the final committed state (>= 5 satisfied, Done-when 1; the pre-READY-sha
  working-tree count was 35 and the value pasted here is the final file's).
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave216-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git22-wave216-landing-1212.md: dated=17
  oldest=2026-12-10 reference=2026-12-12` (measured 2026-12-12 this session, inside the
  21:31Z-21:32Z window beside the checks below).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 70.68s
  (0:01:10)**, exit 0 (checker sub-agent run 2026-12-12 this session, inside the same
  21:31Z-21:32Z window, verbatim last line; this study adds no code, so the result is the
  baseline suite).
- `git status --porcelain` read beside the checks (verbatim, two lines):
  ` M opencode.json` — the pre-existing harness seat-config edit, left unstaged per the
  seat precedent and named in Risks; `?? studies/git22-wave216-landing-1212.md` — this
  row's only added file, committed below and named again in the READY line.

## READY

READY: branch `burst/t_261212193010330133`; sha `b176cd6` — the commit that first added
this file alone (1 file +361); a second commit on this row restates that sha here and is
the pushed tip the supervisor names in the row's READY note (`READY <branch> <sha12>`,
`burst/supervisor.py:538`). The brief CHECK, freshness tool and full-suite outputs above
go on the row note with the READY, per Done-when 3.