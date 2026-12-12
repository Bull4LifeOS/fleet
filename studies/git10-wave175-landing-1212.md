# git10 wave175 landing: plan landed 2026-12-12T11:40:29Z (G) -> consumed 2026-12-12T11:45:33Z (G) -> its row implemented 2026-12-12T12:10:04Z (G)

Study date: 2026-12-12
Row: t_261212114909d31bc6 (git10, SL-GOAL fill23 / cycle175 replacements)
Slug: studies/git10-wave175-landing-1212.md
Subject row: t_261212095457903338 (git10, SL-PLAN round 35, areas C D;
squash 8dc8eba2e66cd06cee5abbab4265b33235dbb135; board done
2026-12-12T11:43:43Z, brief-relayed)
Freeze times: brief wave window quoted 2026-12-12T11:42:44Z-11:44:47Z
(23 allocated flips, 123 s); the 23 allocated done times span the same
2026-12-12T11:42:44Z-11:44:47Z (derived from the brief allocation);
leader probe 2026-12-12T11:46:38Z (OPEN=0 each, 8 READY rows and 7
HELP-blocked rows still open, scoped landed >=793 at that freeze);
this study's freeze 2026-12-12T14:07:06Z (`date -u`, this run) with
repo HEAD a963a122f71fda5170671d0d5bd1a6746c87bc08 (committer
2026-12-12T13:41:37Z, G). Every number below is stamped with the clock
it came from; nothing is mixed across clocks.

Scope note: `opencode.json` carries a pre-existing unstaged harness
edit in this worktree, present before this row's first edit and not
part of this row's work. The commit for this row stages exactly one
path, this file, so the committed diff lists one file (in-tree
precedent `studies/git5-wave33-landing-1212.md:19-23`).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit git10's own wave175 row t_261212095457903338 end to end on
  labelled clocks - filing (D) -> claim/SEEN/READY instants -> lander
  squash (G) -> board LANDED done (B) - measure READY->LANDED or bound
  it honestly, decide first-try vs FIX-rounds and whether any
  brief-404/mirror leg is named for this row, then follow the landed
  artifact's own fate (this row's product is a plan doc, not a study),
  and rank the fleet lesson. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave175-landing-1212.md`
  >= 5; freshness exit 0; only this file in the committed diff.
- BEST: reuse the landed sibling shape (`studies/git8-wave175-landing-1212.md`,
  the other 09:54 SL-PLAN row: labelled B/G/D clocks, brackets never
  point values, first-try scoped to git-visible commits) and the
  two-clock discipline of `studies/git5-wave175-landing-1212.md`, then
  measure only this row's new legs. Stand-down check first: the target
  slug was absent before any edit (`ls studies/*wave175*` = no
  git10-wave175 hit, measured this run), so done-when 0 is not
  triggered.
- DATA: git-measured in this worktree on 2026-12-12 (`git show`,
  `git log --first-parent`, `git log --all --grep`, `git branch -a`,
  `git rev-parse`, `git ls-tree`, `date -u`) plus hub times quoted from
  this row's fill23 brief and labelled B. Row-id filings decode from
  the visible `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate
  to note clocks. No board DB or `.superleader/` export exists in this
  clone, so no hub clock is recomputed. `tools/test_study_door.py` does
  not exist on this base (`tools/` holds `study_freshness_check.py`
  only), so this embedded note is the FIRST-GO record and the door is
  not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D
  clocks with every interval recomputed by stdlib `datetime`; (3)
  squash verification (subject, stat, blob identity, parent chain,
  absent branch object named); (4) the landed plan doc's own lifecycle
  (write, Feed consumption, implementing row, loop repetition count);
  (5) cohort batch table for the 23 allocated flips; (6) separate
  blocked-row and READY-seat state at freeze; (7) >=5 dated sources;
  (8) ranked fleet lessons, first first; (9) checker sub-agent re-runs
  the brief CHECK, freshness and the full suite.
- DONE-10/10: evidence table with timestamps and the LANDED sha
  verified from git; READY->LANDED stated as a bracket with the
  missing READY instant named; first-try/FIX and mirror-lag verdicts
  answered as far as evidence reaches; the plan doc's measured fate
  (lifetime, consuming Feed commit, implementing row and its landing
  time); cohort table with my row's position and lag; freeze states
  cited; >=5 dated sources; ranked conclusion; brief CHECK count,
  freshness exit 0 and full-suite last line recorded; committed diff
  shows only this file.

## Question

Subject row t_261212095457903338 is git10's own wave175 row and one of
the two SL-PLAN (planning) rows in the 23-seat cohort (git8's
`SL-PLAN round 35 (areas I)` is the other). Its landed product is not a
study but one planner brief,
`docs/next_rows/C-restart-midturn-wait-for-open-turn.md` (39 lines),
committed at 2026-12-12T11:40:29Z (G) and marked board-done at
2026-12-12T11:43:43Z (B). What is repo-provable about that chain, what
is READY->LANDED (exact or only bounded), was it first-try, did any
brief-404/mirror leg touch it - and what happened to the artifact it
landed, which by this study's freeze no longer exists on main?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash 8dc8eba2e66cd06cee5abbab4265b33235dbb135
  (subject names seat git10 + row t_261212095457903338; committer
  2026-12-12T06:40:29-05:00 = 2026-12-12T11:40:29Z; 1 file,
  39 insertions, parent 7ee7c8c19d1e2de1ee0d175353cb885c89c5c2a5 =
  git44's wave175 squash, so the 23 squashes are one contiguous
  first-parent chain); the consuming Feed commit
  ff764c8528bf21e9f89d4f30d3a26c072d59aa18 is not quoted from a study
  but re-measured here (subject "Feed: 3 planned briefs filed as board
  rows, 0 dropped", committer 2026-12-12T11:45:33Z, deleting exactly
  this doc plus two others); the implementing landing
  ace45ac7d12f2e7127c1192678df2afcfac78fa9 (committer
  2026-12-12T12:10:04Z, `skills/superleader/references/loop.md`
  +8/-8). Measured 2026-12-12: `git branch -a` (193 refs) has no
  `burst/t_261212095457903338` and no
  `burst/t_261212114529714a8d`; `git log --all --grep=t_261212095457903338`
  returns exactly one commit.
- **Brief-relayed (label B):** board done_at 2026-12-12T11:43:43Z for
  the subject row, the quoted wave window
  2026-12-12T11:42:44Z-11:44:47Z, leader probe 2026-12-12T11:46:38Z
  (OPEN=0 each; 8 READY rows git2/git3/git6/git9/git11/git39/git42/git43
  and 7 HELP-blocked rows still open; scoped landed >=793), the
  fill16 BURST-404 hold (fill16b/fill5b cohorts), the git15 FIX
  round-1 in flight at 11:39:51Z, and the statement that git29/git41
  (not git10) carry separate blocked rows. No board file in this clone
  carries them, so they are quoted, never recomputed.
- **Gate-coded (label G-code):** a landable state needs a SEEN note
  before the newest READY, no FIX after it, and the READY naming the
  branch head (`superleader/land_gate.py:126-147`). So a READY (and a
  prior SEEN) must have existed hub-side before the squash; their
  instants and the READY sha are not in this clone.
- **Decoded from row id (label D):** t_261212095457903338 reads
  2026-12-12T09:54:57Z; the implementing row t_261212114529714a8d
  reads 2026-12-12T11:45:29Z; this row t_261212114909d31bc6 reads
  2026-12-12T11:49:09Z. Minting is hub-side; D clocks are labelled
  inferences and no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN/READY instants, the READY
  sha and by, any FIX note text, any mirror wait, and the subject
  branch object. The allocation for git10 names no FIX round and no
  brief-404 leg (contrast the fill3/fill15 mirror chains the same
  brief labels for git3/git4/git6/git9 in prior waves). Absence bounds
  claims; it is never read as a measured zero.

## Evidence table - subject-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row t_261212095457903338 filed (id-stamped) | 2026-12-12T09:54:57Z | 0 (origin) | D: row id |
| E2 | Landed artifact `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` (one planner brief, 39 lines, blob 5df7fed6762c) | dated 2026-12-12 (no time) | inside [E1, E5]; exact instant n/p | G: squash 8dc8eba stat |
| E3 | Claim / SEEN / mirror / READY legs (at/by/sha) | n/p | — | Absent in clone (boundary); existence of SEEN+READY before the squash is G-code (`land_gate.py:126-147`), instants unknown |
| E4 | Squash 8dc8eba on main: `SL-PLAN round 35 (areas C D): plan the next 20 rows (burst agent git10, row t_261212095457903338)`, 1 file / +39, parent 7ee7c8c (git44) | 2026-12-12T11:40:29Z | 6332 s after E1 | G: `git show`/`git ls-tree` this session |
| E5 | Board LANDED flip for the subject row | 2026-12-12T11:43:43Z | 194 s after E4; 6526 s after E1 | B: fill23 brief allocation (git10) |
| E6 | Wave position: 14th of 25 commits in first-parent order, 13th of the 23 allocated seats in both commit order and board-done order (derived) | 2026-12-12T11:43:43Z | 59 s after the first allocated done (11:42:44Z) | B+G-derived: allocation times + `git log --first-parent` |
| E7 | Landed plan doc consumed: Feed commit ff764c8 `Feed: 3 planned briefs filed as board rows, 0 dropped` deletes this doc + `I-s03-unready-brief.md` + `I-s07-repeated-fault-check.md` | 2026-12-12T11:45:33Z | 304 s after E4 (doc lifetime on main); 110 s after E5 | G: `git log --name-status` this session |
| E8 | Implementing row t_261212114529714a8d filed out of that Feed pass (git1); inferred from the row id's stamp 4 s before the Feed commit's committer time plus the landed subject being this doc's title verbatim (the board's own filing record is not in this clone) | 2026-12-12T11:45:29Z | 300 s after E4; 106 s after E5 | D: row id; filing pass = E7 (G) |
| E9 | Implementing landing ace45ac `SL-C C-restart-midturn: wait for an open turn to close before restarting a seat (burst agent git1, row t_261212114529714a8d)`, `skills/superleader/references/loop.md` +8/-8 (rule 17 reworded in place, no renumbering) | 2026-12-12T12:10:04Z | 1475 s after E8; 1581 s after E5; 1471 s after E7 | G: `git show` this session |
| E10 | Leader probe freeze: OPEN=0 for git10 | 2026-12-12T11:46:38Z | 175 s after E5; 369 s after E4 | B: fill23 brief intent |
| E11 | This row t_261212114909d31bc6 filed (the refill, id-stamped) | 2026-12-12T11:49:09Z | 151 s after E10; 326 s after E5 | D: this row id; deltas vs B clocks |
| E12 | Study freeze: repo HEAD a963a122f71fda5170671d0d5bd1a6746c87bc08 (`SL-GOAL study git25-wave174-landing-1212 [fill16]`), `date -u` | 2026-12-12T14:07:06Z | 8603 s after E5 | G: `git show -s HEAD` + `date -u` this session |

n/p = not present in this clone. Derived legs (recomputed this
round, stdlib `datetime`, 2026-12-12):

- Filed->squash 6332 s = 105.53 min; squash->board 194 s = 3.23 min;
  filed->board 6526 s = 108.77 min. The pre-squash leg is 97.03% of
  filed->board; the squash->board leg is 2.97%.
- Board->probe 175 s; probe->this-row filing 151 s (D vs B);
  this-row filing->board done 326 s; first allocated done -> this row's
  done 59 s; squash->probe 369 s.
- READY->LANDED: the READY instant is absent (E3), so no exact value
  exists in this clone. Bounded, conditional on READY falling after
  filing and before the squash (G-code): 194 s < READY->board LANDED
  <= 6526 s. The lower bound is the squash->board leg itself; the upper
  bound is filed->board. Quoting 194 s as "READY wait" would invent the
  READY instant and understate the wait by the whole invisible
  READY->squash leg.
- Plan->implement cycle (this row's product, all G): squash E4 ->
  consuming Feed E7 304 s; squash E4 -> implementing row filed E8
  300 s; E8 -> implementing landing E9 1475 s = 24.58 min; board done
  E5 -> E9 1581 s = 26.35 min.
- First-try verdict: **first-try at the git-visible level, not
  first-try-proven.** `git log --all --grep=t_261212095457903338`
  returns exactly one commit (E4) and no FIX-shaped or rebase commit
  for this row exists in this clone; named FIX rounds = 0. A hub-side
  FIX that left no commit would be invisible here, so "no FIX" is an
  evidence statement, not a hub fact.
- Brief-404/mirror verdict: **none named for this row; lag therefore
  unmeasurable, not zero.** The same brief labels the fill16 BURST-404
  hold (fill16b/fill5b cohorts) and labels fill3/fill15 mirror chains
  for git3/git4/git6/git9 in prior waves; git10's allocation carries no
  such label, the brief was readable this run, and no in-clone artifact
  names a mirror wait for t_261212095457903338.

## Squash verification (done here, not taken from the brief)

- Subject names seat + row id; stat is exactly one file
  (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`,
  39 insertions, 0 deletions, parent 7ee7c8c19d1e2de1ee0d175353cb885c89c5c2a5
  = git44's wave175 squash, so git10 landed between git44 and git50 in
  one contiguous first-parent chain (25-commit chain positions 13, 14
  and 15; allocated positions 12, 13 and 14).
- Blob identity: the squash tree carries the doc as blob
  5df7fed6762c05999b00d56cbb53a4336838374c; that blob survives on main
  only until E7 (304 s), after which the path is absent from HEAD
  (`git rev-parse HEAD:docs/next_rows/...` = no such path, measured
  this run). Equivalence rests on squash-to-main byte identity; the
  READY branch object is absent (193 refs, no hit), so no
  READY-tree -> squash-tree diff is possible here and none is claimed.
- Content: the doc is a planner brief for exam case RESTART-MIDTURN
  whose title is `# C-restart-midturn: wait for an open turn to close
  before restarting a seat`, whose FILES names only
  `skills/superleader/references/loop.md`, and whose DONE WHEN demands
  a reword-in-place of the existing rule with the marker above it and
  one matching checklist line. The implementing landing E9 does exactly
  that (+8/-8, rule 17 keeps its number), so the doc's DONE WHEN is met
  by its own filed row.

## The landed artifact's fate (this row's product, measured)

The artifact this row landed is a plan, and a plan's value lands in
another seat's row. Measured on main, 2026-12-12:

| # | Event | At-time (G) | Delta |
|---|---|---|---|
| A1 | Doc written by the subject squash (39 lines) | 2026-12-12T11:40:29Z | 0 |
| A2 | Doc consumed by Feed ff764c8 (3 briefs filed, 0 dropped) and deleted from main | 2026-12-12T11:45:33Z | 304 s after A1 |
| A3 | Implementing row filed (t_261212114529714a8d, git1) | 2026-12-12T11:45:29Z (D, inference basis at E8) | 300 s after A1 |
| A4 | Implementing landing ace45ac, rule 17 reworded in place | 2026-12-12T12:10:04Z | 1475 s after A3; 1581 s after board done |
| A5 | No further write of this slug on main at the study freeze | 2026-12-12T14:07:06Z | 7022 s after A4 |

The same slug `C-restart-midturn-wait-for-open-turn.md` has been
written and consumed **11 times** across planner rounds 24-35 on main
(11 adds, 11 deletes, `git log --name-status -- <path>`), spanning
2026-12-11T18:15:01Z to 2026-12-12T11:40:29Z = 62728 s = 17 h 25 min:
round 24 a98206c 2026-12-11T18:15:01Z (git9), 26 c1b8c44 21:30:28Z (git9),
27 6e1880c 2026-12-12T01:39:23Z (git9), 28 608e5b4 02:24:21Z (git4),
29 8fa66e7 03:10:17Z (git6), 30 9b195f1 04:09:27Z (git10),
31 5cdc6a2 05:40:02Z (git9), 32 3b9cfcc 06:11:06Z (git5),
33 2a1e942 07:09:45Z (git10), 34 da58f38 09:43:03Z (git10),
35 8dc8eba 11:40:29Z (git10, this row). Doc lifetime add->delete is
772-2618 s for the other ten writes and **304 s for this one, the
shortest**. The 11 blobs are not one repeated document: line counts
run 24, 17, 34, 34, 34, 34, 34, 34, 34, 34, 39, and writes 4 and 5
(rounds 28 and 29) share one blob (c84ff39406) - a byte-identical
re-plan measured, not inferred. This row's write is the only 39-line
one and the only one whose filed row has landed; after E9 no further
write of the slug appears on main at the study freeze (association,
not causation).

On the exam case itself, `skills/superleader/references/loop.md` shows
17 commits whose subject names a restart rule between
2026-12-10T08:32:00Z (cd1fff7) and 2026-12-12T12:10:04Z (ace45ac, E9),
out of 22 commits total touching that file (the five others are
2 `SL-C CHECK` rows and 3 skill-v3 build commits). That is 185884 s =
51 h 38 min for one exam case, a mean gap of 3.23 h per landing over
the 16 intervals, and the round-35 plan was the last write of its
slug.

One more duplicate, in the same Feed pass that consumed this row's doc:
Feed ff764c8 (E7) also filed an `I-s07` brief 280 s after that rule had
already landed on main (git7 b4ff8933, 2026-12-12T11:40:53Z, row
t_2612120954462ca3e0 - git7's own wave175 row). The `I-s03` brief from
the same pass was not yet implemented and landed 9 min 45 s later
(git6 73d0822, 2026-12-12T11:55:18Z).

## Cohort batch table - the 23 allocated wave175 flips

Commit times are G (`git log --first-parent fb4eee3139a1..b4ff8933ad0b`,
committer converted to UTC, plus the range's first commit fb4eee3
2026-12-12T11:39:53Z); done times are B (fill23 allocation). Squash
span 2026-12-12T11:39:53Z-11:40:53Z = 60 s for all 25 commits;
allocated done span 2026-12-12T11:42:44Z-11:44:47Z = 123 s. Order is
identical in both clocks for all 23 allocated rows (derived). Two
commits in the chain are not allocated rows and carry no brief done
stamp: git1 `SL-A A-c12-free-model-price` (11:40:23Z) and git4
`SL-F C13` (11:40:46Z) - excluded from the band, so no n=25 latency
band is claimed.

| Alloc pos | Seat | Commit (G, UTC) | Board done (B) | commit->done | Row id |
|---|---|---|---|---|---|
| 1 | git19 | 2026-12-12T11:39:53Z | 2026-12-12T11:42:44Z | 171 s | t_261212103359c01fdf |
| 2 | git29 | 2026-12-12T11:39:57Z | 2026-12-12T11:42:56Z | 179 s | t_26121210341626cd01 |
| 3 | git35 | 2026-12-12T11:40:00Z | 2026-12-12T11:43:08Z | 188 s | t_2612121034266ea35e |
| 4 | git33 | 2026-12-12T11:40:02Z | 2026-12-12T11:43:13Z | 191 s | t_261212103423e2056e |
| 5 | git31 | 2026-12-12T11:40:05Z | 2026-12-12T11:43:16Z | 191 s | t_261212103419fa05e9 |
| 6 | git27 | 2026-12-12T11:40:08Z | 2026-12-12T11:43:19Z | 191 s | t_261212103413e61a53 |
| 7 | git46 | 2026-12-12T11:40:10Z | 2026-12-12T11:43:21Z | 191 s | t_261212103444077f9c |
| 8 | git34 | 2026-12-12T11:40:13Z | 2026-12-12T11:43:27Z | 194 s | t_261212103424e948d1 |
| 9 | git32 | 2026-12-12T11:40:16Z | 2026-12-12T11:43:29Z | 193 s | t_2612121034215e3374 |
| 10 | git36 | 2026-12-12T11:40:18Z | 2026-12-12T11:43:32Z | 194 s | t_261212103428cb512b |
| 11 | git37 | 2026-12-12T11:40:21Z | 2026-12-12T11:43:35Z | 194 s | t_26121210342926f3bf |
| 12 | git44 | 2026-12-12T11:40:26Z | 2026-12-12T11:43:40Z | 194 s | t_2612121034413eb0bf |
| 13 | **git10** | **2026-12-12T11:40:29Z** | **2026-12-12T11:43:43Z** | **194 s** | **t_261212095457903338** |
| 14 | git50 | 2026-12-12T11:40:31Z | 2026-12-12T11:43:46Z | 195 s | t_2612121034518617b8 |
| 15 | git41 | 2026-12-12T11:40:33Z | 2026-12-12T11:43:56Z | 203 s | t_261212103436a3a7ed |
| 16 | git48 | 2026-12-12T11:40:35Z | 2026-12-12T11:44:02Z | 207 s | t_2612121034476dd1b5 |
| 17 | git49 | 2026-12-12T11:40:38Z | 2026-12-12T11:44:13Z | 215 s | t_2612121034496c1985 |
| 18 | git47 | 2026-12-12T11:40:40Z | 2026-12-12T11:44:17Z | 217 s | t_2612121034467dea3c |
| 19 | git40 | 2026-12-12T11:40:42Z | 2026-12-12T11:44:23Z | 221 s | t_261212103435013f15 |
| 20 | git45 | 2026-12-12T11:40:44Z | 2026-12-12T11:44:27Z | 223 s | t_261212103443d06ec0 |
| 21 | git8 | 2026-12-12T11:40:48Z | 2026-12-12T11:44:34Z | 226 s | t_2612120954577e11ca |
| 22 | git5 | 2026-12-12T11:40:51Z | 2026-12-12T11:44:42Z | 231 s | t_26121210334933ef4a |
| 23 | git7 | 2026-12-12T11:40:53Z | 2026-12-12T11:44:47Z | 234 s | t_2612120954462ca3e0 |

Band (n=23, computed this round): min 171 s, max 234 s, median 194 s,
mean 201.61 s. My row's 194 s **is the wave median**; five seats sit at
exactly 194 s (git34, git36, git37, git44, git10). Read: the band is a
batch cadence (~3 min after a 60 s squash run), not per-row lander
work, and commit->done rises with commit position (171 s at position 1
to 234 s at position 25, one 1 s inversion at position 9: 194 s at
position 8 then 193 s), i.e. with the queue depth in front of each row,
not with any seat's own recovery speed.

Cohort composition (G, commit subjects): 20 `SL-GOAL study
<seat>-pool-health-1212 [fill38]` rows + git8 `SL-PLAN round 35
(areas I)` + git10 `SL-PLAN round 35 (areas C D)` (this row) + git7
`SL-X I-s07` = 23. git10 and git8 are the cohort's only planning rows,
and both were filed in the 09:54 wave. Filed->squash legs, computed
this round from the row-id decodes (D) and the commit times (G):
the 09:54 filing wave is 6332-6379 s for its five chain rows
(git1 09:54:09Z, git7 09:54:46Z, git4 09:54:27Z, git8 09:54:57Z,
git10 09:54:57Z) and the 10:33/10:34 filing wave is 3926-4022 s for
its twenty rows - filing-time spread into one batch, not seat speed.
Only three allocated seats (git7, git8, git10) filed in the 09:54
wave; git1 and git4 in that wave are the two non-allocated rows.

## Freeze state at 2026-12-12T14:07:06Z (this study's freeze)

- **8 READY rows (B at 11:46:38Z):** the seats git2/git3/git6/git9/
  git11/git39/git42/git43. The brief's READY row ids are not in the
  clone. Measured here (G, `git log --all --grep="burst agent <seat>"`),
  each of those eight seats has at least one commit on main after the
  probe, in the brief's seat order: git2 13:40:06Z, git3 11:55:24Z,
  git6 11:55:18Z, git9 14:06:34Z, git11 13:55:01Z, git39 11:55:12Z,
  git42 11:55:32Z, git43 13:41:33Z. That is seat activity after the
  freeze, not a verdict on the eight READY rows themselves; the two are
  not conflated.
- **7 HELP-blocked rows (B at 11:46:38Z):** still blocked at that
  freeze; the brief names git29 and git41 among the zeroed seats with
  separate blocked rows, and git10 is not named, so no blocked row is
  conflated with this subject row on this seat.
- **git15 FIX round-1 in flight (B, 11:39:51Z, files outside FILES):**
  evidence only, not this row.
- **Scoped landed >=793 (B, cycle175, at the 11:46:38Z freeze).**
- **Repo HEAD at the study freeze:** a963a122f71fda5170671d0d5bd1a6746c87bc08,
  committer 2026-12-12T13:41:37Z (G).

## Findings

**F1 - For an SL-PLAN row the done stamp marks a plan, not its value.**
Board done for the subject row is 2026-12-12T11:43:43Z (E5), but the
plan it landed was consumed at 11:45:33Z (E7) and its value landed in
another seat's row at 2026-12-12T12:10:04Z (E9) - 1581 s = 26.35 min
after the done stamp. Any wave metric that reads "23 seats zeroed ->
OPEN=0" as "23 units of value delivered" mislabels 2 of the 23 seats
in this wave (git8 and git10, both SL-PLAN).

**F2 - Board done times in a batch wave are cadence, not lander work.**
commit->done runs 171-234 s across all 23 allocated rows while the
squashes span 60 s, and the lag rises with commit position (one 1 s
inversion). My row's 194 s is the wave median. Ranking seats, or
claiming lander speed, from these done times ranks the batch clock.

**F3 - READY->LANDED is bounded, not measured, for this row.**
G-code proves a SEEN+READY existed before the squash
(`land_gate.py:126-147`); neither the instant nor the READY sha is in
the clone, so READY->LANDED(board) is only 194 s < x <= 6526 s
(E1/E4/E5). The instrument defect is named, not worked around:
`burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and
drops the board's own `at`, and `superleader/fleet_aging.py:215`
`_note_time` keeps the newest note time only - so no clone-side reader
can produce a per-note instant for this row.

**F4 - First-try-visible; mirror lag absent-not-zero.** Exactly one
commit across all refs names the subject row id and none is
FIX-shaped; the brief allocation names no FIX round and no brief-404
leg for git10. The honest verdicts are "first-try at the git-visible
level" and "lag unmeasurable", never "first-try proven" and never
"lag 0".

**F5 - The re-planning loop is the measured waste, and it is large.**
One exam case produced 11 writes of one slug in 17 h 25 min
(2026-12-11T18:15:01Z to 2026-12-12T11:40:29Z) and 17 rule-file
commits over 51 h 38 min, including one byte-identical re-plan (rounds
28 and 29 share blob c84ff39406) and a Feed pass that filed a brief
for a rule that had landed 280 s earlier. git10 itself wrote the slug
four times (rounds 30, 33, 34, 35). No artifact on main records "this
exam case's rule is landed", so every planner round re-derives the
same gap and every landed rule is a candidate for a duplicate row.

**F6 - Honest negatives.** (a) Claim/SEEN/READY instants, READY sha/by,
FIX texts and any mirror wait are absent from this clone (E3); every
leg touching them is bounded or named absent. (b) The subject branch
object and the implementing row's branch object are absent (193 refs,
measured), so no READY->squash tree diff is possible. (c) The doc blob
does not survive to HEAD, which is the plan lifecycle (A2), not a lost
landing - the squash-to-main byte identity at E4 is the landing proof.
(d) The two non-allocated commits in the chain are excluded from the
latency band rather than padded into n=25. (e) No test pins this study
file (measured), so no pin test was weakened or skipped for this row.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's fill23 brief (t_261212114909d31bc6, git10 allocation done 11:43:43Z + wave/probe/READY/HELP freeze snapshot + fill16/git15 notes) | 2026-12-12 | method (2y) | E5/E6/E10; freeze state; F1/F4 |
| S2 | tool: squash 8dc8eba + Feed ff764c8 + landing ace45ac, measured with `git show` / `git log --first-parent` / `git log --name-status` / `git rev-parse` / `git branch -a` in this worktree | 2026-12-12 | tool (60d) | E4/E7/E9; A1-A4; cohort table; squash verification |
| S3 | tool: the landed artifact itself, `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` as committed at E4 (title, FILES, DONE WHEN) and its 11 prior writes' blobs and line counts | 2026-12-12 | tool (60d) | E2; artifact-fate section; F5 |
| S4 | tool: `skills/superleader/references/loop.md` history (17 restart-named commits of 22 total; rule 17 reworded in place at E9) | 2026-12-12 | tool (60d) | E9; artifact-fate section; F5 |
| S5 | tool: `superleader/land_gate.py` decide gate (SEEN before READY, no FIX after, READY names head) | 2026-12-12 | tool (60d) | E3 existence bound; F3 |
| S6 | tool: `burst/supervisor.py` `notes_of` (drops `at`) and `superleader/fleet_aging.py` `_note_time` (newest only) | 2026-12-12 | tool (60d) | F3 instrument defect |
| S7 | tool: `tests/test_exam_restart_midturn_loop.py` (marker + rule-fragment pin, read 2026-12-12) | 2026-12-12 | tool (60d) | E9 content check; DONE WHEN met |
| S8 | tool: sibling wave175 studies cross-check - `studies/git8-wave175-landing-1212.md` (the other 09:54 SL-PLAN row), `studies/git47-wave175-landing-1212.md` (09:54 trio legs 6332-6367 s), `studies/git50-wave175-landing-1212.md` and `studies/git44-wave175-landing-1212.md` (25-commit chain, band, order), `studies/git29-wave175-landing-1212.md`, `studies/git32-wave175-landing-1212.md`, `studies/git35-wave175-landing-1212.md` (cohort rows) | 2026-12-12 | tool (60d) | Cohort table cross-check; READY->LANDED bracket form; F2 |
| S9 | tool: `tools/study_freshness_check.py` (60d tool / 2y method thresholds, reference-date rule) | 2026-12-12 (in tree) | tool (60d) | Source classification; CHECK section |

In-threshold dated sources: S1-S9 = 9 (>=5 required), all dated
2026-12-12 and inside the 60-day tool threshold at the 2026-12-12
reference.

## Proven math (any age, not counted above)

- Arithmetic: filed->squash 6332 s = 11:40:29 - 09:54:57 = 105 min
  32 s; squash->board 194 s; filed->board 6526 s = 108 min 46 s;
  board->probe 175 s; probe->refill 151 s; doc lifetime 304 s =
  5 min 4 s; plan->implement 300 s + 1475 s; done->implement 1581 s =
  26 min 21 s; 11-write span 62728 s = 17 h 25 min 28 s; rule-file
  span 185884 s = 51 h 38 min 4 s over 16 intervals = 3.23 h mean gap.
- Little's law: one lander pass serving 23 READY rows makes each row's
  commit->done time grow with the queue ahead of it; the measured
  171->234 s rise across commit positions (one 1 s inversion) is that
  queue, and the median 194 s is a property of the pass, not of git10.
- Rule of three: with one wave175 batch (n=23, one pass) no rate is
  stated; the band is an observation on this batch, not a distribution.
- Median vs mean on 23 sorted lags: median 194 s, mean 201.61 s
  (mean pulled up by the 203-234 s tail) - a seat's rank by mean would
  differ from its rank by median, which is why the median is quoted.

## Ranked conclusion (first = do first)

1. **R1 - Grade an SL-PLAN row by its plan's landing, not by its own
   done stamp.** This row's board done was 2026-12-12T11:43:43Z; the
   value it delivered landed at 2026-12-12T12:10:04Z in git1's row
   (E9, 1581 s later). Either the wave metric counts plan rows
   separately from build rows, or the SL-PLAN row's DONE WHEN names
   the implementing row's landing (measurable in git: squash -> Feed
   commit -> implementing landing, 304 s + 1475 s here).
2. **R2 - Record "this exam case's rule is landed" where the planner
   reads, and stop the re-plan loop.** One slug was written 11 times in
   17 h 25 min (4 of them by git10), one re-plan byte-identical, and
   17 rule-file commits landed for the same case over 51 h 38 min (F5).
   The cheapest form is a landed-case check at plan time against the
   target file (`loop.md` already carries the marker + rule) plus a
   landed-case ledger the planner reads before writing a brief.
3. **R3 - Make the Feed check "already landed" before it files a planned
   brief.** The pass that consumed this row's doc filed an `I-s07`
   brief 280 s after that rule landed on main (git7 b4ff8933 at
   2026-12-12T11:40:53Z, Feed at 11:45:33Z). A duplicate brief costs a
   whole seat-turn and re-touches a pinned file.
4. **R4 - Carry READY at/by/sha (and SEEN) in a clone-visible artifact
   so READY->LANDED is measured, not bounded.** For this row it is only
   194 s < x <= 6526 s (F3) because `notes_of` drops `at`
   (`burst/supervisor.py:102-106`). Keep `at` in the note reader and
   add a first-note-per-family reducer beside `_note_time`
   (`superleader/fleet_aging.py:215`).
5. **R5 - Treat a plan doc's short life on main as normal and prove a
   landing by squash-to-main byte identity, not by the file's presence
   at HEAD.** This row's blob lived 304 s and is absent from HEAD; the
   landing proof is E4's subject + stat + blob + parent chain.
6. **R6 - Keep B and G clocks in separate labelled columns and read a
   batch wave's done times as cadence (band 171-234 s, median 194 s,
   60 s squash span, order preserved across clocks).** Never rank seats
   or lander speed on them; the 09:54 filing legs (6332-6367 s) are
   queue age, not seat slowness (F2, F4).

## FILES

- studies/git10-wave175-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-12, in this worktree:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave175-landing-1212.md`
  -> `92` (>= 5 required by done-when 1).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git10-wave175-landing-1212.md`
  -> `studies/git10-wave175-landing-1212.md: dated=12 oldest=2026-12-12 reference=2026-12-12`, exit 0.
  Same exit 0 without `--today`.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 67.46s (0:01:07)`,
  exit 0 (final run, 2026-12-12). Earlier runs with this file already
  present gave the same counts in 66.31s and 66.46s, and the baseline
  before this row's file was written was `5093 passed, 4 skipped, 312 xfailed in 75.21s`,
  exit 0 - the same counts, as expected for a studies-only change no
  test reads.
- Working tree at commit time: `git status --short` = ` M opencode.json`
  (pre-existing unstaged harness edit, not this row's work) plus the one
  new untracked `studies/git10-wave175-landing-1212.md`; this commit
  stages that one path only, so the committed diff lists exactly one
  file (done-when 2).

READY burst/t_261212114909d31bc6 studies/git10-wave175-landing-1212.md;
sha and CHECK output in the row note for this commit; branch pushed
by the supervisor.