# Git50 wave32 landing, 04:27 wave: squash-verified, rank 10/22 in both clocks, lag expands 149-161 s with no reordering

Study date: 2026-12-12
Seat: git50 · Subject row: t_2612120341191072d9 (SL-GOAL study, fill24b) ·
This row: t_26121204312070bcf0 (SL-GOAL fill22, cycle138 replacements) · Slug: `git50-wave32-landing-1212`
Subject of the audit: the study that row landed, `studies/git50-wave29-landing-1212.md`,
as commit `4890b430ebe5752b5b22851cc4dc0cc9cc91f59c`, hub LANDED note 04:27:09Z on 2026-12-12 (fill22 brief, git50 allocation).

Freeze times (stated, never smoothed over): this wave's allocated committer stamps run
2026-12-12T04:24:18Z-04:25:00Z (42 s, 22 allocated commits; 25 commits sit in the same
04:24:18Z-04:25:00Z squash cluster, the 3 interleaved ones named below); hub LANDED notes
run 2026-12-12T04:26:47Z-04:27:41Z allocated (54 s; the brief states 25 landed in that
window); leader probe 2026-12-12T04:30:34Z found OPEN=0 at each zeroed seat (fill22
brief). HEAD at build start is `f4ea304727ec` at 2026-12-12T04:53:05Z
(`2026-12-11T23:53:05-05:00`). No stamp after that HEAD is used. Two clocks are kept
apart throughout: committer UTC (`git show %cI`, shown with its -05:00 offset in-tree,
converted here) vs hub-note UTC (the brief's LANDED allocations). The landed subject
file's own slug says "wave29" but its landing wave is this 04:27 wave, which the fill22
brief labels wave32 in the allocated slug of this study; every ranking below is keyed by
timestamp and row id, not by the wave label in a filename (F4).

Scope and stand-down (Done-when 0): `studies/git50-wave32-landing-1212.md` was absent at
build start on 2026-12-12 (direct path check: No such file), and
`git log --all --oneline -- studies/git50-wave32-landing-1212.md` was empty, so no sibling
landed it first and nothing is stood down. This row changes only its one allocated file;
the worktree's `opencode.json` modification was already present before the first edit
(harness seat configuration, `git diff --stat` = 1 file, 1 insertion / 1 deletion on
2026-12-12), is not this row's work, and is not committed (precedent
`studies/git50-wave29-landing-1212.md:20-27`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist
in this checkout (read 2026-12-12: no such file under `tools/`), and no local
board-writing tool exists here, so per in-tree precedent
(`studies/git50-wave29-landing-1212.md:29-34`) the note ships inside the deliverable:

- ASKS: audit seat git50's own 04:27 landing itself — subject row
  t_2612120341191072d9's chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if any —
  then >=5 dated sources + a ranked fleet lesson, winner first. The LANDED sha is the
  lander's own note text relayed by the brief: verify it from git yourself, do not
  assume it. Deliverable is one new file, `studies/git50-wave32-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, diff to HEAD,
  parent/child in the linear chain), then rank this land in both clocks against the
  other 21 allocated fills from the fill22 brief's allocation table, and read the lag
  as a cadence slope set by commit-cadence vs hub-cadence — extending the two-clock
  method the landed subject study itself used for the 2026-12-12T03:29 wave
  (`studies/git50-wave29-landing-1212.md:152-165`, lags there compressing 233 s -> 200 s).
  Legs no carrier stamps (SEEN, READY for this row) are reported absent, never
  interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below).
  Subject commit `4890b430ebe5` at 2026-12-12T04:24:35Z, hub LANDED 2026-12-12T04:27:09Z
  (derived lag 154 s). Wave: 22 allocated commits 04:24:18-04:25:00Z (42 s, 25 commits in
  the same cluster including 3 interleaved unallocated ones), allocated hub notes
  04:26:47-04:27:41Z (54 s); git50 ranks 10/22 allocated in both clocks (10/25 in the
  commit cluster). Allocated lags run 149-161 s, median 156.5 s, mean 155.32 s; the
  band expands because the hub span (54 s) is 12 s wider than the commit span (42 s) —
  the opposite sign to the 03:29 wave's compression. First-try is inferred only from
  the brief's FIX cohort (git15 FIX closed at `3adb381`, allocated separately; git50
  not named) and the single-commit grep — labelled inference, not a stamp. All deltas
  computed 2026-12-12 by stdlib datetime subtraction over `git show %cI` stamps.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the
  2026-12-12 04:27 landing layer from the 03:26 subject chain inside the landed file;
  (2) verify squash equivalence (stat/path-history/diff/parent-child/ancestor);
  (3) compute commit->LANDED per allocated seat, wave spans, ranks in both clocks, and
  the lag slope by cadence regime; (4) report READY->LANDED honestly (no READY second
  exists); (5) rank fleet lessons scored on latency cut, cost/risk, measurability and
  board load, weights stated first; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times
  stated; >=5 dated sources inside thresholds (freshness tool exits 0); ranked
  conclusion, winner first; `git status` shows only this one studies file added by
  this row; full `python3 -m pytest -q` green with its last line on the RESULT line.
  Stand-down checked above.

## Question

Did git50's wave29 study land cleanly in the 04:27 burst — same file, same tree, first
try — and what does its position in the wave (commit clock vs hub clock, and the lag
slope rising from 149 s to 161 s) say that a LANDED note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git50-wave29-landing-1212.md` (382 lines):
   STUDY note `:29-72`, two-clock method `:107-118`, evidence table `:120-206`,
   findings `:214-274`, ranked winner rule 1 at 4.40 `:284`, CHECK `:351-379`. This
   study audits that file's own landing (commit `4890b430ebe5`, below); it does not
   re-measure the 03:26 subject chain inside it except as labelled context (F6). Its
   own recorded checks at landing (`:353-359`: brief CHECK 58, freshness exit 0,
   pytest 5069 passed) are first-try corroboration, quoted not re-run.
2. `studies/git50-wave25-landing-1212.md` (332 lines) — the study inside the subject
   file: its landing (commit `3f1d0c0777b8`, 2026-12-12T03:26:11Z -> LANDED 03:29:44Z,
   rank 21/24, lag 213 s, subject file `:152-195`) is the middle layer F6 guards
   against conflating with this landing.
3. `studies/git50-mirrorchain-landing-1212.md` — the innermost git50 study (commit
   `309d0ba673cb`, 2026-12-12T02:10:18Z -> LANDED 02:13:35Z, rank 20/24), cited via
   subject file F6 `:267-274`; one more layer below the wave25 landing.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-106`); the ageing reducer still keeps only the newest
   note time (`superleader/fleet_aging.py:215` `_note_time`); `land_gate.decide`
   still requires newest READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`). The supervisor FIX that landed before this
   HEAD at 2026-12-12T03:33:12Z (commit `405c3d3`, subject file `:101-103`) touched
   other behaviour and left `notes_of` unchanged — the subject study's F2 defect
   persists at HEAD `f4ea304727ec` (F2).
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days,
   method after 2 years; the thresholds applied in Sources below.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git50-wave29-landing-1212.md:109-112` states), `commit_at` (committer UTC from
`git show`), `landed_at` (hub LANDED note, relayed by the fill22 brief's allocations).
SEEN/BURST/READY seconds and the READY sha for the subject row appear in no carrier read
(grep 2026-12-12: the row id occurs in-tree only in the subject file and in commit
`4890b430ebe5`'s subject), so every leg touching them is reported absent/unmeasured.
Deltas are stdlib datetime subtractions computed 2026-12-12. Freeze: HEAD
`f4ea304727ec` at 2026-12-12T04:53:05Z. Tiers: M = measured in git/code this round
(2026-12-12); B = brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in
clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T04:53:05Z)

Subject row t_2612120341191072d9 — its own landing layer (fill24b row, landed in the
04:27 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 03:41:19Z | derived | id `t_2612120341191072d9` (`261212034119` digits); convention per Prior work, subject file `:109-112` |
| 2 | Claim / SEEN / BURST / mirror notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file + commit `4890b430ebe5` subject |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); subject file `:378-379` predicts branch `burst/t_2612120341191072d9` with sha = "the tip commit adding this file" — self-referential, not a READY stamp; no such branch in `git branch -a` at replay 2026-12-12 (checked, empty) | hub note | subject file `:378-379`; gate form `superleader/land_gate.py:110-159` |
| 4 | Commit `4890b430ebe5752b5b22851cc4dc0cc9cc91f59c`, msg `SL-GOAL study git50-wave29-landing-1212 [fill24b] (burst agent git50, row t_2612120341191072d9)` | 04:24:35Z | committer (M) | `git show 4890b430ebe5` 2026-12-12 (`2026-12-11T23:24:35-05:00`) |
| 5 | LANDED note, done_at 04:27:09Z (burst_lander text relayed by brief) | 04:27:09Z | hub note (B) | fill22 brief, git50 allocation |
| 6 | Leader probe: OPEN=0 at seat git50 | 04:30:34Z | hub probe (B) | fill22 brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 4890b430ebe5` | 1 file, 382 insertions: `studies/git50-wave29-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `4890b43` (2026-12-12T04:24:35Z) |
| `git log --all --grep=t_2612120341191072d9` | exactly one commit: `4890b43` |
| `git diff 4890b430ebe5 HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD `f4ea304727ec` | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `ff3039e403dc` (git49, commit 04:24:33Z); child `f3920975ff9d` (git8 SL-PLAN round 30 areas I, commit 04:24:37Z) — a link in one linear chain |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (03:41:19Z) -> commit (04:24:35Z) | 2596 s (43m16s) | derived->commit | measured, labelled derived (row 1) |
| commit -> LANDED (04:27:09Z) | **154 s (2m34s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED | 2750 s (45m50s) | derived->note | measured, labelled derived |

Wave position (25 landed brief-stated; 22 allocated hub seconds read, and the other 3
commits in the same squash cluster are interleaved after git50 — git8 SL-PLAN
`f3920975ff9d` at 04:24:37Z, git2-wave30 `cf2d564018d6` at 04:24:40Z, git9 SL-PLAN
`ab61862c2769` at 04:24:41Z — with no allocated hub seconds in the brief, so their hub
ranks are not claimed):

| Fact | Value |
|---|---|
| First lander (allocated) | git32 `eef03fdcb580`: commit 04:24:18Z -> LANDED 04:26:47Z (lag 149 s) |
| Git50 | commit rank **10/22 allocated** (**10/25** incl. the 3 interleaved cluster commits, all after it) at 04:24:35Z; hub rank **10/22 allocated** at 04:27:09Z; 17 s after first allocated commit, 22 s after first hub note, 32 s before last allocated hub note |
| Last lander (allocated) | git23 `8cf267b4dfc5`: commit 04:25:00Z -> LANDED 04:27:41Z (lag 161 s) |
| Commit span / hub span | 42 s (04:24:18Z-04:25:00Z, 22 allocated and 25 in cluster) / 54 s (04:26:47Z-04:27:41Z, allocated; brief window 54 s to 04:27:41Z) |
| Hub order vs commit order (allocated 22) | identical sequence (git32, git28, git45, git38, git31, git39, git13, git43, git49, **git50**, git44, git26, git11, git40, git30, git27, git46, git25, git35, git29, git12, git23) |
| Allocated lags (n=22) | 149-161 s, median 156.5 s, mean 155.32 s (3417/22); git50's 154 s sits in the early segment (neighbours git49 154 s, git44 156 s), not an outlier |
| Lag slope (cadence regimes) | lags are non-decreasing 149 s -> 161 s across the whole wave (steps 0,0,0,1,1,0,1,2,0,2,1,0,2,0,0,0,1,0,1,0,0); no tight band here — each hub gap was >= its commit gap, so the lag never falls |
| The expansion | last lag - first lag = 161 - 149 = +12 s = hub span (54 s) - commit span (42 s), exactly; git50's own step from git49 is 0 s = hub gap 2 s - commit gap 2 s |

Allocated wave table (commit UTC tier M from `git show`, hub tier B from the brief;
lag derived M+B, computed 2026-12-12; git50 bold):

| # alloc | Seat | Commit (UTC) | Hub LANDED (B) | Lag (s) |
|---|---|---|---|---|
| 1 | git32 `eef03fdcb580` | 04:24:18Z | 04:26:47Z | 149 |
| 2 | git28 `8e9677b4184f` | 04:24:20Z | 04:26:49Z | 149 |
| 3 | git45 `54610a3ac622` | 04:24:23Z | 04:26:52Z | 149 |
| 4 | git38 `43a710ae7098` | 04:24:25Z | 04:26:54Z | 149 |
| 5 | git31 `10432f788464` | 04:24:27Z | 04:26:57Z | 150 |
| 6 | git39 `95fc788ee170` | 04:24:28Z | 04:26:59Z | 151 |
| 7 | git13 `dbef623261f5` | 04:24:30Z | 04:27:01Z | 151 |
| 8 | git43 `cf96fd002011` | 04:24:31Z | 04:27:03Z | 152 |
| 9 | git49 `ff3039e403dc` | 04:24:33Z | 04:27:07Z | 154 |
| 10 | **git50 `4890b430ebe5`** | **04:24:35Z** | **04:27:09Z** | **154** |
| 11 | git44 `fad9ff4e5aef` | 04:24:38Z | 04:27:14Z | 156 |
| 12 | git26 `cad1420e865e` | 04:24:43Z | 04:27:20Z | 157 |
| 13 | git11 `9b8a6fe7bcc3` | 04:24:45Z | 04:27:22Z | 157 |
| 14 | git40 `90e104939f7c` | 04:24:46Z | 04:27:25Z | 159 |
| 15 | git30 `b08d92ba955b` | 04:24:48Z | 04:27:27Z | 159 |
| 16 | git27 `b9cc0787b66a` | 04:24:50Z | 04:27:29Z | 159 |
| 17 | git46 `e762be171e6b` | 04:24:52Z | 04:27:31Z | 159 |
| 18 | git25 `f1afd6ccb7ca` | 04:24:53Z | 04:27:33Z | 160 |
| 19 | git35 `3a34c2609f4d` | 04:24:55Z | 04:27:35Z | 160 |
| 20 | git29 `3035305c6ebf` | 04:24:56Z | 04:27:37Z | 161 |
| 21 | git12 `e3556857f259` | 04:24:58Z | 04:27:39Z | 161 |
| 22 | git23 `8cf267b4dfc5` | 04:25:00Z | 04:27:41Z | 161 |

First-try verdict: **first-try as relayed, labelled inference.** The fill22 brief
allocates the git15 FIX separately (closed, fleet main `3adb381` at 2026-12-12T04:14:26Z,
orchestrator resume pending engine — evidence only) and the separate HELP-blocked rows
separately; git50 is not named as a FIX seat for this landed row, and the single-commit
grep above shows no second attempt commit for row `t_2612120341191072d9`. The subject
file's own CHECK section (`:351-359`) records its brief CHECK at 58, freshness exit 0,
and pytest 5069 passed at its landing. No FIX note and no brief-404/mirror-lag note for
this row is relayed in the brief or in the tree — the fill16 brief-404 cohort (16
claimed-stuck BURST rows, wait for BRIEF-MIRROR) is a separate allocation, and this
fill22 brief itself was readable. That is absence-of-FIX evidence, weaker than a
stamped READY — which is precisely the measurement gap F2 records. (Seats git13/git28/
git29 landed rows here are distinct from their separate blocked rows, per the brief —
tier B context.)

Other open rows at this freeze (brief tier B, cited as state, not measured): 11 READY
rows still await verdicts at freeze (fill22 brief, Other open rows); fill16 rows:
16 claimed-stuck BURST brief-404 (mirror lag) — if a brief shows the same, wait for
BRIEF-MIRROR; git15 row: WORKFLOW-PATCH proof landed, FIX closed (fleet main `3adb381`),
orchestrator resume pending engine; HELP-blocked 7 still blocked, separate from the
landed rows above.

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 382 insertions, one
commit ever to touch the path, empty diff landed->HEAD, message naming this row,
ancestor of HEAD, parent the git49 land 2 s earlier and child the git8 plan land 2 s
later (evidence table). The brief's LANDED done_at 04:27:09Z pairs with full commit
`4890b430ebe5752b5b22851cc4dc0cc9cc91f59c` by row id in the commit subject — the
lander note text and the tree agree at every checkable point.

F2. **READY->LANDED latency is still unmeasurable for git50 — fifth landing, same
gap.** The earlier git50 chains audited in the subject file (its F2) and now the
subject file's own 04:24 landing all lack SEEN/READY seconds in every carrier read.
The instrument defect is unchanged at this HEAD, including after the 03:33:12Z
supervisor FIX (Prior work 4: `notes_of` drops `at` at `burst/supervisor.py:102-106`,
`_note_time` keeps newest only at `superleader/fleet_aging.py:215`). The subject
file's own READY line (`:378-379`, "sha = the tip commit adding this file") is
fulfilled literally by the commit on main but proves nothing about what the READY
named before squash — the burst branch is gone from the clone (checked 2026-12-12,
empty). What is measurable is the bound commit->LANDED = 154 s and, labelled derived,
filing->LANDED = 2750 s. Any READY->LANDED figure for this row would be invented.

F3. **The lag band expands this wave; last wave it compressed — sign is cadence, not
seat.** In the 03:29 wave audited by the subject file, lags fell 233 s -> 200 s
because the commit span (98 s) exceeded the hub span (66 s) by 32 s. Here lags rise
monotonically 149 s -> 161 s because the hub span (54 s) exceeds the commit span
(42 s) by 12 s: last-minus-first lag = +12 s = 54 - 42, exactly. Interpretation,
labelled as such: committer stamps are the lander's squash times in queue order and
hub flips follow at a steadier, here slightly slower, cadence (allocated hub gaps
2-6 s vs commit gaps 1-5 s), so every hub gap wider than its commit gap adds to the
lag of everything after it. Git50's 154 s (step 0 s from git49: hub gap 2 s minus
commit gap 2 s) is ordinary early-segment drift, not a git50 property; a wave-wide
median (156.5 s) would misstate git50 by only 2.5 s here, but would misstate the
first seat by 7.5 s and the last by 4.5 s — segment the slope, never assume its sign
carries over from the previous wave.

F4. **Filename wave labels do not name the landing wave at all here.** The 22
allocated subjects landed studies whose slugs variously say wave28 (fill15 cohort
git11/git12/git44/git45, fill2 git31), wave29 (most fill24b seats), and wave30
(git29) — yet all 22 committed and flipped in the single 04:24:18Z-04:27:41Z window
this study calls the 04:27 wave (fill22 brief's wave32). Pairing or counting by the
"waveNN" in a slug would split one landing wave into phantom waves and merge each
with earlier waves of the same label (the subject file's F4 collision, again). Pair
by row id + timestamp window (F1's method); cite ranks as allocated-n of cluster-N
(here 10/22 allocated, 10/25 commit-cluster; the 3 interleaved cluster commits have
no allocated hub seconds, so no 10/25 hub rank is claimed).

F5. **Order is preserved through the expansion; both clocks agree on git50.** Hub
order equals commit order for all 22 allocated seats (evidence table), and git50 is
10/22 allocated in both clocks (10/25 in the full commit cluster, the 3 interleaved
commits all landing after it in commit order). The 12 s of lag expansion moved no
seat across a neighbour: a slope in translation is not a reordering. A seat whose
hub rank diverged from its commit rank would be the per-row signal; none does here.

F6. **Third-order audit trap: the subject file's subject is not this subject, twice
over.** Inside the landed wave29 file, the audited landing is row
`t_2612120224533e7ef4` (commit `3f1d0c0777b8`, 03:26:11Z -> LANDED 03:29:44Z, rank
21/24 in *that* wave, subject file `:152-195`); inside that wave25 file, the audited
landing is row `t_261212015041802af6` (commit `309d0ba673cb`, 02:10:18Z -> LANDED
02:13:35Z, rank 20/24). This study's subject is the wave29 file's own landing (row
`t_2612120341191072d9`, commit `4890b430ebe5`, 04:24:35Z -> 04:27:09Z, rank 10/22
here). Carrying "21/24", lag 213 s, or sha `3f1d0c0777b8` over from the layer below —
let alone "20/24"/197 s/`309d0ba673cb` from the innermost — would misdate this
landing by ~58 minutes (or ~2h14m) and a full wave: the layer-conflation the subject
file warns against at its `:267-274`, one level up.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, Prior work 1 `:278-280`, so scores
stay comparable across waves; they sum to 0.95 as inherited): latency cut 0.35,
cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha before counting it, and read its lag as a cadence slope whose sign you measure, never inherit**: stat (one file), sole path commit, diff landed->HEAD empty, parent/child chain, message names the row; then rank in both clocks and report the lag trend with its span identity (here expanding 149 s -> 161 s, +12 s = 54 s hub span - 42 s commit span), instead of reporting one wave median (156.5 s) or assuming last wave's compression (F1, F3, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:102-106`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — still unshipped at this HEAD even after the 03:33:12Z supervisor FIX; it is what makes READY->LANDED measurable instead of absent for the fifth git50 landing running (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Key waves by timestamp window, never by slug label**: allocations and slugs should carry the hub window (e.g. `wave32-0427`) because this one landing wave contains wave28-, wave29- and wave30-labelled subjects, and "wave29" already denotes two earlier waves in-tree; pairing is by row id + window, ranks stated as allocated-n of cluster-N (F4, F6) | 3 | 5 | 5 | 5 | **4.05** |
| 4 | **Slope-aware lag alarm**: flag a land only against its local cadence segment (here git50's 154 s against the 149-154 s early segment, not the wave-wide 149-161 s), and flag the expansion itself (hub span 54 s vs commit span 42 s = +12 s) for a lander-queue look before counting the wave clean (F3, F5) | 3 | 4 | 4 | 5 | **3.60** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable
from the tree alone today: six git checks (evidence table) converted the lander's
relayed done_at into a verified land, placed it 10/22 in both clocks, and showed
its 154 s lag is ordinary early-segment drift on an expanding slope (hub span minus
commit span = +12 s across the wave, the mirror image of the 03:29 wave's -32 s)
while a single wave median would hide the trend. Rule 2 remains the standing fix
for F2. Rule 3 is ranked above rule 4 because slug labels mislead counting even
when every sha verifies — this wave mixes wave28, wave29 and wave30 subjects under
one 04:27 window.

First executable builder step (rule 1, as its own row — not this row, which may
touch only its one studies file): add `tests/test_git50_wave32_landing_1212.py`
encoding this wave's 22 allocated sha->hub-time pairs (git32 `eef03fdcb580`
04:26:47Z .. git23 `8cf267b4dfc5` 04:27:41Z, git50 `4890b430ebe5` 04:27:09Z) and
asserting, via git plumbing only: each sha resolves with the named row in its
message; each touches exactly its allocated file; git50's commit `4890b430ebe5` is
parented by `ff3039e403dc` and childed by `f3920975ff9d`; ranks are 10/22 in both
clocks (10/25 commit-cluster); lags are non-decreasing 149-161 s with git50 at
154 s and the expansion identity holds (54 s hub span - 42 s commit span = +12 s).
Red first (fixture sha perturbed must fail), then green on the real pairs. Check:
`python3 -m pytest tests/test_git50_wave32_landing_1212.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are
within 60 days of the reference date; method-class within 2 years; proven calendar
arithmetic (datetime subtraction) is named here and not counted.

- tool: 2026-12-12 — fill22 brief, this row t_26121204312070bcf0 (git50 allocation:
  subject row t_2612120341191072d9 done 04:27:09Z; wave hub window
  04:26:47-04:27:41Z, 25 landed, 22 allocated; probe OPEN=0 at 04:30:34Z; 11 READY
  awaiting verdicts; fill16 brief-404 cohort; git15 FIX `3adb381` closed; HELP-blocked
  7 separate), brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `4890b430ebe5752b5b22851cc4dc0cc9cc91f59c`
  (committer 2026-12-12T04:24:35Z, parent `ff3039e403dc`, child `f3920975ff9d`,
  1 file / 382 insertions, sole path commit, sole row-grep commit, empty diff to
  HEAD, ancestor of HEAD), `git show`/`git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 wave29 landing, 03:29 wave lags
  200-233 s compressing, winner 4.40, READY self-reference at `:378-379`, own CHECK
  at `:351-359`) — `studies/git50-wave29-landing-1212.md:1-18,120-206,214-379`
  (this repo)
- tool: 2026-12-12 — inner-layer study (git50 wave25 landing, commit
  `3f1d0c0777b8` 03:26:11Z -> LANDED 03:29:44Z rank 21/24 lag 213 s) —
  `studies/git50-wave25-landing-1212.md` (this repo), layer cited via subject file
  F6 `:267-274`
- tool: 2026-12-12 — innermost study (git50 mirrorchain landing, commit
  `309d0ba673cb` 02:10:18Z -> LANDED 02:13:35Z rank 20/24) —
  `studies/git50-mirrorchain-landing-1212.md` (this repo), layer cited via subject
  file `:267-274`
- tool: 2026-12-12 — supervisor FIX commit `405c3d3` (committer
  2026-12-12T03:33:12Z; `notes_of` re-read unchanged at `burst/supervisor.py:102-106`
  at HEAD `f4ea304727ec`), `git show` read 2026-12-12 (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha
  prefix-match, SEEN in window, no later FIX) — `superleader/land_gate.py:110-159`
  (this repo; last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`;
  `_note_time` newest-only) — `burst/supervisor.py:102-106`,
  `superleader/fleet_aging.py:215` (this repo; ageing last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave32-landing-1212.md`
  -> 52 at checker time on 2026-12-12 (59 after this section was filled;
  >= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git50-wave32-landing-1212.md`
  -> exit 0, no STALE line; `dated=17 oldest=2026-12-09 reference=2026-12-12`
  (checker sub-agent, 2026-12-12).
- Full suite (checker sub-agent, 2026-12-12): `python3 -m pytest -q` -> exit 0,
  `5069 passed, 4 skipped, 309 xfailed in 148.75s (0:02:28)`.
- Recomputation (checker, 2026-12-12): commit->LANDED 154 s exact for git50;
  derived filing->commit 2596 s, filing->LANDED 2750 s; endpoint lags git32
  149 s / git23 161 s; all 22 lags 149-161 s, median 156.5 s, mean 155.32 s
  (3417/22); commit span 42 s, hub span 54 s, expansion +12 s identity exact;
  ranks 10/22 in both clocks (10/25 commit-cluster), identical order and
  non-decreasing lag steps verified; weighted scores 4.40/4.35/4.05/3.60/2.90 exact.
- Squash checks (checker, 2026-12-12): full sha `4890b430ebe5752b5b22851cc4dc0cc9cc91f59c`,
  parent `ff3039e403dc`, child `f3920975ff9d`, 1 file / 382 insertions, sole path
  commit, sole row-grep commit, `git diff 4890b430ebe5 HEAD -- studies/git50-wave29-landing-1212.md`
  = 0 bytes, ancestor of HEAD; no burst branch for the subject row in the clone.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-wave32-landing-1212.md`
  empty at build start; file absent at build start (above).
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing
  harness edit, 1 insertion / 1 deletion, not staged), untracked temporary
  `GATES.md` gates ledger (deleted before commit, never committed) and
  `?? studies/git50-wave32-landing-1212.md` (this file, only addition).
- READY: branch `burst/t_26121204312070bcf0`, sha = the tip commit adding this file
  (verify with `git log -1 --oneline`; the sha cannot be embedded in the file it commits).

## FILES
studies/git50-wave32-landing-1212.md (new)
