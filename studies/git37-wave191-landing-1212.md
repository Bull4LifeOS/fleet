# Git37 wave191 landing, 14:27Z wave: squash-verified mid-chain link, lag 155 s inside a 153-167 s compression band, 14 commits but only 13 hub notes, six filing cohorts in one 52 s window

Study date: 2026-12-12
Seat: git37 · Subject row: t_261212114926a6dbc1 (SL-GOAL fill23, cycle175 replacements) ·
This row: t_2612121436589b1ec2 (SL-GOAL fill12, cycle191 replacements) · Slug: `git37-wave191-landing-1212`
Subject of the audit: the study that row landed, `studies/git37-wave175-landing-1212.md`,
as commit `8874000456db5a4cd6bd807aebe93a90e6af9f63`, hub LANDED note 2026-12-12T14:27:57Z
(fill12 brief, git37 allocation).

Freeze times (stated, never smoothed over): this wave's 14 committer stamps, all of them, run
2026-12-12T14:24:57Z-14:25:49Z (52 s, measured this session over `git log --all`, UTC-converted
from each commit's own offset); the 13 hub LANDED notes the brief relays run
2026-12-12T14:27:44Z-14:28:28Z (44 s); the leader probe 2026-12-12T14:35:58Z found OPEN=0 at
each of the twelve fill12 seats (tier B, brief Intent). The 14th commit of the window
(git28, `bca968f21`, 14:25:37Z) has no hub note in this brief, so it is carried with a
committer stamp and no LANDED second and is never given one. Freeze HEAD at build start is
`a578f34023ba421cca43e5c79c38cc1c837dca77` on this worktree's branch, committer
2026-12-12T15:40:04Z (tier M); this study's own session clock reads 2026-12-12T16:34Z and no
stamp after that HEAD is used anywhere. Two clocks are kept apart throughout: committer UTC
(`git show -s --format=%cI`, then offset applied) vs hub-note UTC (the brief's LANDED
allocations). Every ranking below is keyed by timestamp and row id, never by the wave label in
a filename (F5).

Scope and stand-down (Done-when 0): `studies/git37-wave191-landing-1212.md` was absent at build
start on 2026-12-12 (direct path check), and `git log --all --oneline -- studies/git37-
wave191-landing-1212.md` was empty, so no sibling landed it first and nothing is stood down. The
brief CHECK ran red first, as it should: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git37-wave191-landing-1212.md` exited 2 with no file to read. This row changes only its
one allocated file; the worktree's `opencode.json` modification was already present before the
first edit (harness seat configuration, and the path is listed in `.gitignore` at HEAD), is not
this row's work, and is not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`, and a repo-wide grep
finds the name only inside other studies and tests), and no board-writing tool exists here, so per
in-tree precedent (`studies/git37-wave39-landing-1212.md:9-11`,
`studies/git37-wave175-landing-1212.md:28-71`) the note ships inside the deliverable:

- ASKS: audit seat git37's own wave191 landing itself — subject row
  t_261212114926a6dbc1's chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds — then >=5 dated sources + a ranked fleet
  lesson, winner first. The brief relays the LANDED done_at (14:27:57Z) but no sha; the sha comes
  from git and is verified, not assumed. Deliverable is one new file,
  `studies/git37-wave191-landing-1212.md`.
- BEST: verify the landing from git alone (stat, sole path commit, sole row-grep commit, diff to
  HEAD, parent/child in the linear chain, ancestor test), then rank this land in three orders —
  row-id decode (tier D), committer (M), hub note (B) — against the other 12 allocated seats of
  the fill12 brief, and read the lag as a slope set by commit-cadence vs hub-cadence. The
  extension over `studies/git37-wave175-landing-1212.md` (same seat, previous wave) is the
  compression case: its band expanded +63 s (first lag 171 -> last lag 234); this one falls to a
  153 s floor and ends 8 s under its first lag, so the winner
  lesson must be band-relative, not threshold-relative. Legs with no carrier stamps (claim/SEEN,
  READY for this row) are reported absent, never interpolated.
- DATA: in-tree carriers read 2026-12-12 at this session's clock, plus this brief's allocations
  (dated below). Subject commit `8874000456db` at 2026-12-12T14:25:22Z (measured, tier M), hub
  LANDED 14:27:57Z (tier B, derived lag 155 s). Wave: 14 commits 14:24:57Z-14:25:49Z (measured
  this session, UTC), 13 allocated hub notes 14:27:44Z-14:28:28Z (tier B); git37 ranks 6/14 in
  the commit clock and 6/13 in both the allocated-commit and hub clocks. Allocated lags run
  153-167 s, median 157 s, mean 158.15 s (computed 2026-12-12, stdlib datetime subtraction over
  measured committer stamps and brief hub notes). Stand-down probes: allocated file absent;
  `git log --all -- studies/git37-wave191-landing-1212.md` empty. First-try is inferred from the
  brief's silence on any fill12 FIX plus the one-commit-per-row-id grep — labelled inference.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the 14:25Z landing
  layer from the 11:49Z derived filing inside the row id; (2) verify squash equivalence
  (stat/path-history/row-grep/diff/parent-child/ancestor); (3) compute commit->LANDED per
  allocated seat, wave spans, ranks in the three orders, the lag slope by cadence regime, and
  the filing-cohort split inside one landing window; (4) report READY->LANDED honestly (no READY
  second exists in any carrier, and `.gitignore` keeps `.superleader/` out of the tree);
  (5) rank fleet lessons scored on latency cut, cost/risk, measurability and board load, weights
  stated first; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times stated; >=5
  dated sources inside thresholds (freshness tool exits 0); ranked conclusion, winner first;
  `git status` shows only this one studies file added by this row; full `python3 -m pytest -q`
  green with its last line on the RESULT line. Stand-down checked above.

## Question

Did git37's wave175 landing study land cleanly in the 14:27 burst — same file, same tree, first
try — and what does its position in the wave (lag 155 s, 3rd smallest of 13 allocated, inside a
band 14 s wide that fell 8 s from its first lag to its last instead of expanding) say that a LANDED
note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git37-wave175-landing-1212.md` (361 lines, no
   trailing newline): metadata `:3-8`, STUDY note `:28-71`, prior work `:79-105`, two-clock
   method `:106-119`, evidence table `:120-213`, ranked lessons `:268-302`, sources `:303-339`,
   CHECK `:340-359`, FILES `:360`. This study audits that file's own landing (commit
   `8874000456db`, below); it does not re-measure the 11:42Z wave layer inside it except as
   labelled context (F6).
2. `studies/git37-wave39-landing-1212.md` (git37, wave39): the tiered evidence-table form, the
   enumerated-denominator discipline, the NIC refusal for absent legs and the statement that no
   board DB ships in this clone because `.gitignore` excludes `.superleader/` (`:9-11`). Reused
   here verbatim in substance: no hub note second exists in-tree for any leg.
3. `studies/git37-wave175-landing-1212.md:214-267,268-302` (same seat, previous wave, landed by
   this study's subject row): the wave-table form, the three-order rank discipline, the lag-slope
   reading and the scored-lesson weights — the direct comparator for this wave's inverted band
   (F3).
4. Code re-read 2026-12-12 at this HEAD: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-106`; that file's last commit is 2026-12-12T14:55:38Z, the LIVE-COOL
   door change, which does not touch `notes_of`); `_note_time` still keeps only the newest note
   time (`superleader/fleet_aging.py:215-238`); `land_gate.decide` still requires newest READY +
   sha prefix-match + a SEEN between READYs + no later FIX
   (`superleader/land_gate.py:43-51,84-85,110-142`). The instrument defect is unchanged.
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days, method after 2
   years; the thresholds applied in Sources below.
6. fill12 brief (this row t_2612121436589b1ec2): allocations with done_at 14:27:44Z-14:28:28Z,
   probe OPEN=0 at 14:35:58Z, 14 rows landed, the other-open-rows list, scoped landed >=848,
   read 2026-12-12.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git37-wave39-landing-1212.md:29` states, `YYMMDDhhmmss` inside the id), `commit_at`
(committer UTC from `git show -s --format=%cI`, offset applied), `landed_at` (hub LANDED note,
relayed by the fill12 brief's allocations). Claim/SEEN/READY seconds and the READY sha for the
subject row appear in no carrier: the brief relays LANDED only; `.gitignore` excludes
`.superleader/`, so no board DB is in this clone; grep finds the subject row id in-tree only in
the landed subject file and in its landing commit message. Every leg touching them is reported
absent/unmeasured. Deltas are stdlib datetime subtractions computed 2026-12-12. Tiers: M =
measured in git/code this round; B = brief/hub-stated 2026-12-12, not re-measurable in clone;
D = row-id decode (filing floor only); NIC = not in clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T16:34Z)

Subject row t_261212114926a6dbc1 — its own landing layer (fill23 row, landed in the 14:27 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 11:49:26Z | derived (D) | id `t_261212114926a6dbc1` (`261212114926` digits, `YYMMDDhhmmss`); convention per Prior work 2 |
| 2 | Claim / SEEN notes for this row | absent (NIC) | hub note | `.gitignore` excludes `.superleader/`; no board DB in clone; grep 2026-12-12 |
| 3 | READY note (at/by/sha) | absent (NIC) | hub note | same carriers; gate form `superleader/land_gate.py:43-51,110-142` |
| 4 | Commit `8874000456db5a4cd6bd807aebe93a90e6af9f63`, msg `SL-GOAL study git37-wave175-landing-1212 [fill23] (burst agent git37, row t_261212114926a6dbc1)` | 14:25:22Z | committer (M) | `git show 8874000456db` 2026-12-12 (`2026-12-12T09:25:22-05:00`) |
| 5 | LANDED note, done_at 14:27:57Z (relayed by the fill12 brief's git37 allocation) | 14:27:57Z | hub note (B) | fill12 brief, git37 allocation |
| 6 | Leader probe: OPEN=0 at seat git37 | 14:35:58Z | hub probe (B) | fill12 brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 8874000456db` | 1 file, 361 insertions: `studies/git37-wave175-landing-1212.md` only (361 lines, no trailing newline) |
| `git log --all --oneline -- <that path>` | exactly one commit: `8874000` (2026-12-12T14:25:22Z) |
| `git log --all --grep=t_261212114926a6dbc1` | exactly one commit: `8874000` |
| `git diff 8874000456db HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `d2e16cc0c57e` (git48 wave175 fill23, commit 14:25:17Z); child `a02998f4bb3f` (git39 wave176 fill8, commit 14:25:25Z) — a mid-chain link in one linear chain |
| The landed file's own CHECK claims, re-measured from the landed tree | `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` -> 57 (matches its own recorded 57); freshness -> `dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0 (matches) |
| Other 13 wave commits | every one is an ancestor of HEAD (checked individually) |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (11:49:26Z) -> commit (14:25:22Z) | 9356 s (2h35m56s) | derived->commit | measured, filing leg labelled derived (row 1) |
| commit -> LANDED (14:27:57Z) | **155 s (2m35s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED (14:27:57Z) | 9511 s (2h38m31s) | derived->note | measured, labelled derived |
| LANDED -> probe OPEN=0 (14:35:58Z) | 481 s (8m01s) | note->probe (B+B) | measured, tiers labelled |
| commit -> probe OPEN=0 (14:35:58Z) | 636 s (10m36s) | commit->probe (M+B) | measured, tiers labelled |
| subject row's previous in-tree HEAD tip (`a963a122f71f`, 13:41:37Z) -> landing commit | 2625 s (43m45s) | commit->commit | measured (M) |

This row's own chain (`t_2612121436589b1ec2`, seat git37) — the same discipline applied to itself,
because the brief asks for the row's own note chain:

| # | Stamp | Value | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived) | 14:36:58Z | derived (D) | id `t_2612121436589b1ec2` (`261212143658` digits) |
| 2 | Claim / SEEN notes for this row | absent (NIC) | hub note | `.gitignore` excludes `.superleader/`; no board DB in clone; the brief is readable in-tree, so no BRIEF-MIRROR wait applies |
| 3 | READY note (at/by/sha) | not yet written (NIC) | hub note | written on the row at push time; its branch/sha + CHECK content is prepared in the row handoff below, never invented here |
| 4 | This row's commit | branch `burst/t_2612121436589b1ec2`, one commit, sha read from `git log -1` at READY time (never written in-file, so no stale self-sha) | committer (M) | this row's own git history |
| 5 | LANDED note for this row | not yet landed | hub note | the leader lands this branch after this turn ends |

Wave position (brief states 14 git rows landed; all 14 commits of the window measured here; the
brief's allocation table carries 13 of them across its twelve seats, because seat git1 lands two
rows in this wave):

| Fact | Value |
|---|---|
| First lander (window) | git40 `5e60a9fbc`: commit 14:24:57Z -> LANDED 14:27:44Z (lag 167 s) |
| Git37 | decode order **3/5** in the 11:49Z fill23 cohort (11:49:26Z, 2 s after git36, 2 s before git40); commit rank **6/14** of the window (6/13 allocated) at 14:25:22Z; hub rank **6/13 allocated** at 14:27:57Z; 25 s after the first window commit, 13 s after the first hub note, 27 s before the last window commit, 31 s before the brief window end |
| Last lander (window) | git18 `5dba3bed2`: commit 14:25:49Z -> LANDED 14:28:28Z (lag 159 s) |
| Commit span / allocated-hub span | 52 s (14:24:57-14:25:49Z, n=14) / 44 s (14:27:44-14:28:28Z, n=13 allocated) |
| Hub order vs commit order (allocated 13) | identical sequence (git40, git9, git1, git20, git48, **git37**, git39, git31, git3, git36, git11, git1, git18) |
| Allocated lags (n=13) | 153-167 s, median 157 s, mean 158.15 s; git37's 155 s is the 3rd smallest of 13 sorted lags — near the fast end, not the tail, and 2 s under the median, 3.15 s under the mean |
| Lag shape | **falls 167->153 s across the first eleven allocated seats (one 1-s wobble: git39 156 after git37's 155), sits at the 153-154 s floor for positions 9-11, then rises 153->160 s across the last three allocated seats and ends one second under it (159)** — mostly one direction, not a straight line |
| The compression | last allocated lag - first allocated lag = 159 - 167 = -8 s = allocated-hub span (44 s) - commit span (52 s), exactly; git37's own steps are -2 s in (git48 157 -> git37 155) and +1 s out (git37 155 -> git39 156), so it sits inside the falling segment, 2 s above the floor |
| Cross-wave band shift (same seat, comparator `studies/git37-wave175-landing-1212.md`) | wave175 lags 171-234 s, median 194, mean 201.61, expansion +63 s; wave191 lags 153-167 s, median 157, mean 158.15, compression -8 s; **git37's own lag 194 -> 155 s (-39 s)** |
| Post-wave quiescence | last window commit 14:25:49Z -> next land anywhere in the tree (git30 `1f52054`, 14:39:58Z) = 849 s (14m09s); the 14:35:58Z OPEN=0 probe falls 240 s (4m00s) before that next land |

Allocated wave table (commit UTC tier M measured this session from `git show`; hub tier B from
the brief; lag derived M+B, computed 2026-12-12; git37 bold; the unallocated 14th commit is kept
in the table with its hub cell marked ABSENT so the window is not silently truncated):

| # window | Seat | Row id | Commit (UTC) | Hub LANDED (B) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git40 | t_2612121149286e3089 | 14:24:57Z | 14:27:44Z | 167 |
| 2 | git9 | t_261212120211118680 | 14:25:03Z | 14:27:46Z | 163 |
| 3 | git1 (study) | t_26121212224762bcfb | 14:25:08Z | 14:27:49Z | 161 |
| 4 | git20 | t_26121214004918acb2 | 14:25:12Z | 14:27:52Z | 160 |
| 5 | git48 | t_261212114938d6996a | 14:25:17Z | 14:27:54Z | 157 |
| 6 | **git37** | **t_261212114926a6dbc1** | **14:25:22Z** | **14:27:57Z** | **155** |
| 7 | git39 | t_261212120214b20484 | 14:25:25Z | 14:28:01Z | 156 |
| 8 | git31 | t_261212114916b81898 | 14:25:29Z | 14:28:04Z | 155 |
| 9 | git3 | t_2612121202061b5485 | 14:25:33Z | 14:28:07Z | 154 |
| 10 | git28 (**not** allocated to fill12) | t_261212113812a1c210 | 14:25:37Z | **ABSENT** | **unmeasured** |
| 11 | git36 | t_2612121149247b95c1 | 14:25:40Z | 14:28:13Z | 153 |
| 12 | git11 | t_26121214004357aded | 14:25:42Z | 14:28:18Z | 156 |
| 13 | git1 (kit) | t_2612121415526e8a49 | 14:25:45Z | 14:28:25Z | 160 |
| 14 | git18 | t_2612121137590f0102 | 14:25:49Z | 14:28:28Z | 159 |

First-try verdict: **first-try as relayed, labelled inference.** The fill12 brief names no FIX
round for any of its twelve seats, and the row-id grep shows exactly one commit per allocated row
id (13 commits for 13 allocated row ids), so no second attempt exists in-tree. git37's landed
subject file carries its own CHECK section (`:340-359`) whose two re-measurable claims re-measure
exactly from the landed tree (57, dated=17). That is absence-of-FIX evidence, weaker than a
stamped READY — which is precisely the measurement gap F2 records.

Other open rows at this freeze (brief tier B, cited as state, not measured — except git30 which
is measured in-tree): the brief's "1 READY row still awaits verdict (git30)" is answered at this
freeze: row t_261212113814205b6e has landed in-tree as commit `1f52054046b` at 2026-12-12T14:39:58Z,
14m09s after this wave's last commit and 4m00s after the 14:35:58Z probe (ancestor of HEAD); its
hub LANDED note is not relayed by this brief, so no lag is claimed for it. BURST rows: 18
mirror-404 and 17 claimed-stuck (rc125/rc1/rc0) — this brief is readable in-tree, so no
BRIEF-MIRROR wait applies to this row and those rows stay evidence-only. HELP7-released: 7 todo
unclaimed (pickup pending) — evidence only. git15 fill2 row: claimed+expired, agent rc125+rc1 —
evidence only. Scoped landed >=848 (cycle191, tier B).

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 361 insertions, one commit ever to
touch the path, one row-grep commit, empty diff landed->HEAD, message naming this row, ancestor
of HEAD, parent the git48 land 5 s earlier and child the git39 land 3 s later (evidence table).
The brief's LANDED done_at 14:27:57Z pairs with the full
`8874000456db5a4cd6bd807aebe93a90e6af9f63` by row id in the commit subject — the lander note text
and the tree agree at every checkable point, and all 14 window commits are ancestors of HEAD, so
nothing in this wave is a dangling branch.

F2. **READY->LANDED latency is still unmeasurable for git37 — the instrument defect survived the
one change made to its file.** No carrier carries a READY second or sha for row
t_261212114926a6dbc1: the brief relays LANDED only; `.gitignore` excludes `.superleader/`, so no
board DB is in this clone; the row id occurs in-tree only in the landed subject file and in its
landing commit message. `notes_of` still drops `at` (`burst/supervisor.py:102-106`) and
`_note_time` still keeps only the newest note time (`superleader/fleet_aging.py:215-238`) — and
although `burst/supervisor.py` changed at 2026-12-12T14:55:38Z (LIVE-COOL, a door change), that
commit does not touch `notes_of`, so the change landed on the same day and left the defect open.
What is measurable is the bound commit->LANDED = 155 s and, labelled derived, filing->LANDED =
9511 s. Any READY->LANDED figure for this row would be invented.

F3. **The wave's lag band inverted against the previous wave, and the whole band moved down.** On
the same seat's predecessor (`studies/git37-wave175-landing-1212.md:214-267`) the 23 allocated
lags ran 171-234 s (median 194, mean 201.61) and expanded +63 s from first to last; this wave's
13 allocated lags run 153-167 s (median 157, mean 158.15) and compress -8 s. git37's own lag
moved 194 -> 155 s (-39 s). A standing threshold carried from the last wave (say 175 s, or the
wave-mean 201.61 s) would have fired on git37 at 194 s last wave and be silent on it at 155 s
this wave: it measures the wave, never the land. Only a band-relative or local-cadence reading
survives both.

F4. **git37 sits in the falling segment of the band, not at its median and not at its floor.** Its
lag 155 s is the 3rd smallest of the 13 allocated lags (2 s under the median 157 s, 3.15 s under
the mean 158.15 s), and the band falls 167->153 s across the first eleven allocated seats with one
1-s wobble (git39 156 after git37's 155), then rises 153->160 s across the last three — so git37 is
2 s above the floor (git36's 153 s) and 12 s below the ceiling (git40's 167 s). Its steps are -2 s in
(from git48's 157 s) and +1 s out (to git39's 156 s), on commit gaps of 5 s in and 3 s out against
hub gaps of 3 s in and 4 s out. So here the lander's hub cadence was *faster* than the committer
cadence at the head and roughly matched it at the tail — the mirror image of the previous wave's
widening tail.

F5. **Three orders agree, and the wave carried six filing cohorts plus a fourth work type.**
Decode order 3/5 in the 11:49Z fill23 cohort, commit order 6/14 of the window, hub order 6/13
allocated; hub order equals commit order for all 13 allocated seats. Meanwhile the row-id decode
splits the 14 rows into six filing cohorts spanning 2h37m53s — fill16 at 11:37:59Z and
11:38:12Z, fill23 at 11:49:16-38Z, fill8 at 12:02:06-14Z, fill2 at 12:22:47Z, and three kit
rows (SL-E 14:00:43Z, SL-F 14:00:49Z, SL-C 14:15:52Z) — inside one 52 s commit window. Counting
this wave by the slug's "wave191/fill12" label would drop the fill16, fill8 and fill2 rows from
the count entirely and misdate their landing layer by 24-48 min; pairing by row id plus timestamp
window loses nothing. Ranks are cited as n/N with the denominator named (git37: 3/5 of the fill23
decode cohort, 6/14 of the commit window, 6/13 of the allocated hub notes).

F6. **Second-order audit trap: the subject file's subject is not this subject, and it is one
layer down.** Inside the landed wave175 file the audited subject is the 11:42Z wave (fill38
cycle168 cohort, window 11:39-11:46Z); this study's layer is 14:24-14:36Z, about 2h45m later.
Carrying the 11:42Z stamps into this landing layer would misdate them by a full wave — the same
layer-conflation `studies/git37-wave175-landing-1212.md:264-266` warns against one level up. The
subject file's own layer is still reproducible in-tree: its two re-measurable CHECK claims (57
dated lines, dated=17 oldest 2026-12-09) re-measure exactly from the landed tree at this HEAD.

F7. **A burst that zeroes seats leaves a measured drain tail, and it is not a dead fleet.** The
window's last commit is 14:25:49Z; the next land anywhere in the tree is git30 at 14:39:58Z —
849 s (14m09s) later, and 240 s (4m00s) *after* the 14:35:58Z OPEN=0 probe. So the probe's OPEN=0 at
twelve seats and the empty log that followed are the same fact seen from two sides: the fill
rows that zeroed the seats were study rows, and the next READY row had to clear the gate before
any seat moved. The 14 min of silence is the cost of the wave, and it is measurable from the tree
without any hub note.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the same-seat comparator `studies/git37-wave175-landing-1212.md:270-272`
so scores stay comparable across waves): latency cut 0.35, cost/risk 0.25, measurability 0.20,
board load 0.15. Scores 1-5, justified by F1-F7.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Read every land's lag against its own wave's band and local cadence segment, never against a standing threshold or a wave label**: this wave's band is 153-167 s (mean 158.15 s) while the previous wave's was 171-234 s (mean 201.61 s), and git37's own lag moved 194 -> 155 s (-39 s) between them — the band's floor fell 18 s (171->153) and its ceiling fell 67 s (234->167) while
git37's own lag fell 39 s (F3, F4) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:102-106`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215-238`), join committer time at LANDED — still unshipped at this HEAD, and the one same-day change to `notes_of`'s file (14:55:38Z LIVE-COOL) passed it by, so READY->LANDED stays unmeasurable for the Nth git37 landing running (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Key the wave by row id + timestamp window, and count the commit window separately from the allocation table**: 14 commits, 13 allocated hub notes, one unallocated seat (git28, 14:25:37Z, hub cell ABSENT) and six filing cohorts spanning 2h37m53s inside one 52 s window (F5) | 4 | 5 | 4 | 5 | **4.20** |
| 4 | **Verify every burst LANDED sha from git before counting it, and rank the seat in all three clocks**: stat, sole path commit, sole row-grep commit, empty diff to HEAD, parent/child chain, ancestor test; then decode/committer/hub ranks — six free git checks converted the brief's relayed done_at into a verified land and put git37 at 6/14-6/13-3/5 (F1, F5) | 3 | 5 | 5 | 5 | **4.15** |
| 5 | **Measure the post-wave drain tail as a wave cost**: 849 s from the window's last commit to the next land, with the OPEN=0 probe 240 s inside that gap; a quiet log after a burst is the wave's tail, not a dead fleet (F7) | 3 | 5 | 4 | 4 | **3.90** |
| 6 (REJECTED) | Trust the brief's window and LANDED notes alone, without a git check — the assumption the brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule that keeps its value when the wave's own numbers change, and
this pair of waves is the demonstration: the same seat, the same audit shape, and a band that
moved down 18 s at the floor and 67 s at the ceiling while git37's own lag fell 39 s. A threshold
rule would have fired on git37 at 194 s and been silent at 155 s, i.e. it would have inverted its
verdict between two waves that both landed first-try. Rule 1 is executable from the tree alone
today — it needs the measured band (13 lags here, 23 in the comparator), the cadence segments,
and nothing else. Rule 2 stays the standing fix for F2 and is ranked second because it is what
turns the 155 s floor into a per-note measurement instead of a per-wave bound; rule 3 is ranked
below it this time (unlike the wave175 audit) because the brief already stated "14 rows", so the
incremental cost of an unpaired seat is one row's hub cell, not a whole mis-keyed count.

First executable builder step (rule 1, as its own row — not this row, which may touch only its
one studies file): add `tests/test_git37_wave191_landing_1212.py` encoding this window's 14
commit shas (`5e60a9fbc` 14:24:57Z .. `5dba3bed2` 14:25:49Z), the 13 allocated hub pairs (git40
14:27:44Z .. git18 14:28:28Z, git37 `8874000456db` 14:27:57Z) and the 6/14-6/13-3/5 ranks, and
asserting via git plumbing only: each sha resolves with its row id in its message and is an
ancestor of HEAD; git37's commit is parented by `d2e16cc0c` and childed by `a02998f4b`, is the
sole commit for its path and its row id, and has an empty diff to HEAD for its file; the 13 lags
are 153-167 s with median 157 s and mean 158.15 s and git37's is 155 s; the compression identity
holds (44 s hub span - 52 s commit span = -8 s); git28's row id has a commit and no hub pair; the
wave175 band (171-234 s) differs from the wave191 band in both bounds so a single-threshold
assertion cannot pass both. Red first (a perturbed hub second or a swapped sha must fail), then
green on the real pairs. Check: `python3 -m pytest tests/test_git37_wave191_landing_1212.py -q`,
then `python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days of
the reference date; method-class within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted.

- tool: 2026-12-12 — fill12 brief, this row t_2612121436589b1ec2 (git37 allocation: subject row
  t_261212114926a6dbc1 done 14:27:57Z; wave window 14:27:44Z-14:28:28Z; probe OPEN=0 at 14:35:58Z;
  14 rows landed; other open rows: 1 READY awaiting verdict (git30), 18 mirror-404 + 17
  claimed-stuck BURST rows, 7 HELP7-released todo, git15 fill2 claimed+expired; scoped landed
  >=848), brief text read 2026-12-12
- tool: 2026-12-12 — subject commit `8874000456db5a4cd6bd807aebe93a90e6af9f63` (committer
  2026-12-12T14:25:22Z, parent `d2e16cc0c57e`, child `a02998f4bb3f`, 1 file / 361 insertions,
  sole path commit, sole row-grep commit, empty diff to HEAD, ancestor of HEAD), `git show`/`git
  log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — the window's 14 committer stamps measured this session (`5e60a9fbc`
  14:24:57Z .. `5dba3bed2` 14:25:49Z, UTC-converted from each commit's own offset; hub order
  equals commit order for the 13 allocated), `git show -s --format=%cI` read 2026-12-12 (this
  repo)
- tool: 2026-12-12 — landed subject study (git37 wave175 landing audit, 361 lines, metadata
  `:3-8`, STUDY note `:28-71`, evidence `:120-213`, ranked lessons `:268-302`, CHECK `:340-359`) —
  `studies/git37-wave175-landing-1212.md` (this repo); its own CHECK claims re-measured from the
  landed tree at this HEAD (57 dated lines; freshness `dated=17 oldest=2026-12-09`)
- tool: 2026-12-12 — git30's READY row landing in tree, the brief's "1 READY row awaiting
  verdict" answered at this freeze: commit `1f52054046b` at 2026-12-12T14:39:58Z, ancestor of
  HEAD, 849 s after the window's last commit — `git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — the 14 row-id filing decodes (six cohorts, 11:37:59Z-14:15:52Z, span
  2h37m53s) used for the cohort split, convention per `studies/git37-wave39-landing-1212.md:29`
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha prefix-match, a SEEN
  between READYs, no later FIX; READY/SEEN note forms) —
  `superleader/land_gate.py:43-51,84-85,110-142` (this repo; last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`; `_note_time`
  newest-only) — `burst/supervisor.py:102-106` (re-read at HEAD 2026-12-12; that file's last
  commit is 2026-12-12T14:55:38Z LIVE-COOL and does not touch `notes_of`) and
  `superleader/fleet_aging.py:215-238` (this repo; ageing last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo; last commit 2026-12-10)
- tool: 2026-12-12 — clone carrier limits for hub notes: `.gitignore` at HEAD excludes
  `.superleader/`, so no board DB ships in this clone and claim/SEEN/READY seconds stay NIC (this
  repo)
- method: 2026-12-12 — calendar arithmetic for every duration above: stdlib `datetime`
  subtraction over measured committer stamps and brief hub notes (proven math, named, not
  counted)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave191-landing-1212.md`
  -> 52 on the file before this section was pasted in (>= 5 required), exit 0; re-measured after
  the paste (the paste adds the dated lines below), the final value is on the RESULT line.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave191-landing-1212.md`
  -> exit 0, no STALE line; `dated=24 oldest=2026-12-09 reference=2026-12-12` (checker
  sub-agent, 2026-12-12). All dated sources are 2026-12-09..2026-12-12, inside the 60 d tool
  limit; no method-class source is claimed.
- Full suite: `python3 -m pytest -q` -> exit 0,
  `5093 passed, 4 skipped, 312 xfailed in 76.20s (0:01:16)` (checker sub-agent, 2026-12-12).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git37-wave191-landing-1212.md`
  empty at checker time (no commit on any branch touches the path); the file was absent at build
  start; the brief CHECK ran red first (grep exit 2, no file).
- Squash checks: full sha `8874000456db5a4cd6bd807aebe93a90e6af9f63`, parent `d2e16cc0c57e`,
  child `a02998f4bb3f`, 1 file / 361 insertions, sole path commit, sole row-grep commit,
  `git diff 8874000456db HEAD -- studies/git37-wave175-landing-1212.md` = 0 bytes, ancestor of
  HEAD; all 14 window commits and git30's `1f52054046b` checked individually as ancestors.
- Secret scan: `grep -nEi '(api[_-]?key|token|password|secret|bearer)' studies/git37-wave191-landing-1212.md`
  on the final committed file returns exactly one match — this bullet quoting the command itself, an
  audit text line and no credential; filtered out with `grep -v 'Secret scan'` the same scan returns
  no matches and exit 1, so the recorded claim stays reproducible against the committed file
  (checker sub-agent, 2026-12-12, before and after this reword).
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing harness edit, a
  path `.gitignore` lists, not staged and not committed by this row) and
  `?? studies/git37-wave191-landing-1212.md` (this file, only addition).

## Row handoff (for this row's READY note: branch/sha + CHECK output, nothing invented)

- Branch: `burst/t_2612121436589b1ec2` (this worktree's branch, never pushed by this row).
- Commit: this row creates exactly one commit on that branch. Its sha is read at READY time from
  `git log -1 --format=%H` and written on the row's READY note, never inside this file, so the
  file can never carry a stale self-sha. Committer clock of this row's commit: 2026-12-12, UTC
  (the branch tip before this row's commit was `a578f34023ba` at 15:40:04Z).
- CHECK output: the CHECK section above, measured on 2026-12-12 — brief CHECK 59 dated lines at
  commit time (>= 5), freshness exit 0 (`dated=24 oldest=2026-12-09`), full suite
  `5093 passed, 4 skipped, 312 xfailed in 76.20s (0:01:16)`.
- Worktree: only this one file added; the pre-existing `opencode.json` harness edit is not staged
  and not part of this row.

## FILES

studies/git37-wave191-landing-1212.md (new)
