# Git50 mirrorchain landing, 02:12 wave: squash-verified, rank 20/24 allocated in both clocks, lag band steps at the 17 s commit gap

Study date: 2026-12-12
Seat: git50 · Subject row: t_261212015041802af6 (SL-GOAL study, fill21) ·
This row: t_2612120224533e7ef4 (SL-GOAL fill24, cycle124 replacements) · Slug: `git50-wave25-landing-1212`
Subject of the audit: the study that row landed, `studies/git50-mirrorchain-landing-1212.md`,
as squash commit `309d0ba673cb`, hub LANDED note 02:13:35Z on 2026-12-12 (fill24 brief, git50 allocation).

Freeze times (stated, never smoothed over): this wave's committer stamps run
2026-12-12T02:09:18Z-02:10:27Z (69 s, 25 commits incl. git2's plan row); hub LANDED notes run
2026-12-12T02:12:49Z-02:13:47Z (58 s, 25 rows brief-stated, 24 allocated seconds read); leader
probe 2026-12-12T02:24:04Z found OPEN=0 at the fill24 seats (fill24 brief). HEAD at build start
is `a6c08562fa2b` at 2026-12-12T02:53:28Z (`2026-12-11T21:53:28-05:00`). No stamp after that
HEAD is used. Two clocks are kept apart throughout: committer UTC (`git show %cI`, shown with
its -05:00 offset in-tree, converted here) vs hub-note UTC (the brief's LANDED allocations).
Warning on the slug: "wave25" already names a different wave in-tree — the hub flips at
2026-12-12T01:26:49Z-01:27:42Z audited by `studies/git37-wave25-landing-1212.md`. This study's
wave is the later 02:12:49Z-02:13:47Z wave; every ranking below is keyed by timestamp, not label.

Scope and stand-down (Done-when 0): `studies/git50-wave25-landing-1212.md` was absent at build
start on 2026-12-12 (direct path check, grep exit 2), and
`git log --all --oneline -- studies/git50-wave25-landing-1212.md` was empty, so no sibling landed
it first and nothing is stood down. This row changes only its one allocated file; the worktree's
`opencode.json` modification was already present before the first edit (harness seat
configuration, `git diff --stat` = 1 line on 2026-12-12), is not this row's work, and is not
committed (precedent `studies/git50-mirrorchain-landing-1212.md:20-23`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`), and no local
board-writing tool exists here, so per in-tree precedent
(`studies/git50-mirrorchain-landing-1212.md:27-30`) the note ships inside the deliverable:

- ASKS: audit seat git50's fill24 wave landing itself — subject row
  t_261212015041802af6's chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds — then >=5 dated sources + a ranked fleet
  lesson, winner first. The brief warns the LANDED sha is the lander's own note text: verify
  squash equivalence yourself, do not assume it. Deliverable is one new file,
  `studies/git50-wave25-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, diff to HEAD, parent/child in
  the linear chain), then rank this land in both clocks against the other 23 allocated fills
  from the brief's allocation table, with lag bands segmented at large commit gaps — extending
  the two-clock method the landed subject study itself used for the 2026-12-12T01:39 wave
  (`studies/git50-mirrorchain-landing-1212.md:88-96`, lags 177-182 s there). Legs no carrier
  stamps (SEEN, READY for this row) are reported absent, never interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below). Subject
  commit `309d0ba673cb` at 2026-12-12T02:10:18Z, hub LANDED 2026-12-12T02:13:35Z (derived lag
  197 s). Wave: 25 commits 02:09:18-02:10:27Z, hub notes 02:12:49-02:13:47Z; git50 ranks 20/24
  allocated in both clocks (21/25 in the commit cluster incl. git2's unallocated plan row).
  Allocated lags are bimodal: 209-212 s for the first 11, 197-200 s for the last 13, split at
  the sole 17 s commit gap (git44 -> git18). First-try is inferred only from the brief's FIX
  cohort (round-2 FIX recoveries git14/git41 allocated separately; git50 not named) and the
  single-commit grep — labelled inference, not a stamp. All deltas computed 2026-12-12 by
  stdlib datetime subtraction over `git show %cI` stamps.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the 2026-12-12
  02:09 landing layer from the 01:39 subject chain inside the landed file; (2) verify squash
  equivalence (stat/path-history/diff/parent-child/ancestor); (3) compute commit->LANDED per
  allocated seat, wave spans, ranks in both clocks, and segment the lag band at the commit
  gap; (4) report READY->LANDED honestly (no READY second exists); (5) rank fleet lessons
  scored on latency cut, cost/risk, measurability and board load, weights stated first;
  (6) checker sub-agent runs the brief CHECK, the freshness tool and the full pytest, and its
  output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times stated;
  >=5 dated sources inside thresholds (freshness tool exits 0); ranked conclusion, winner first;
  `git status` shows only this one studies file added by this row; full `python3 -m pytest -q`
  green with its last line on the RESULT line. Stand-down checked above.

## Question

Did git50's mirrorchain study land cleanly in the 02:12 burst — same file, same tree, first
try — and what does its position in the wave (commit clock vs hub clock, and the step in the
lag band) say that a LANDED note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git50-mirrorchain-landing-1212.md` (257 lines):
   STUDY note `:25-58`, two-clock method `:88-96`, evidence table `:98-150`, squash checks
   `:119-125`, winner rule `:197` (4.40). This study audits that file's own landing (commit
   `309d0ba673cb`, below); it does not re-measure the 01:39 subject chain inside it except as
   labelled context (F6).
2. The earlier "wave25", `studies/git37-wave25-landing-1212.md` (git37, hub flips
   2026-12-12T01:26:49Z-01:27:42Z): three-tier grading M/B/NIC `:76-93`, position stated as
   "7 of 17 enumerated, never 7 of 25" `:95-101`, lander proof set from
   `superleader/land_gate.py` `:131-137`. Source of the naming-collision finding (F4) and of
   the enumerated-subset rank discipline reused here.
3. `studies/own-mirror-chain-wave18-1210.md` (git50, 2026-12-12): the chain *inside* the
   subject file — flipped 2026-12-11T02:53:24Z -> SEEN absent -> READY absent -> commit
   `b45d214a8b96` 2026-12-11T05:16:09Z -> LANDED 2026-12-11T05:19:31Z. Context only.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:101-105`); the ageing reducer still keeps only the newest note time
   (`superleader/fleet_aging.py:215-238`, `_note_time` at `:215`); `land_gate.decide` still
   requires newest READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`). The subject study's F2/F6 defect is unchanged at
   this HEAD — third landing in a row with the same absent legs (F2).
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days, method after
   2 years; the thresholds applied in Sources below.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git50-mirrorchain-landing-1212.md:90-92` states), `commit_at` (committer UTC from
`git show`), `landed_at` (hub LANDED note, relayed by the fill24 brief's allocations).
SEEN/BURST/READY seconds and the READY sha for the subject row appear in no carrier read
(grep 2026-12-12: the row id occurs in-tree in the subject file and its commit subject only),
so every leg touching them is reported absent/unmeasured. Deltas are stdlib datetime
subtractions computed 2026-12-12. Freeze: HEAD `a6c08562fa2b` at 2026-12-12T02:53:28Z.
Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated 2026-12-12, not
re-measurable in clone; NIC = not in clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T02:53:28Z)

Subject row t_261212015041802af6 — its own landing layer (fill21 row, landed in the 02:12 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 01:50:41Z | derived | id `t_261212015041802af6` (`261212015041` digits); convention per Prior work, subject file `:104` |
| 2 | Claim / SEEN / BURST notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file + commit `309d0ba673cb` subject |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); subject file `:253-254` predicts branch `burst/t_261212015041802af6` with sha = "the tip commit adding this file" — self-referential, not a READY stamp; no such branch in `git branch -a` / `ls-remote` at replay 2026-12-12 | hub note | subject file `:253-254`; gate form `superleader/land_gate.py:110-159` |
| 4 | Squash commit `309d0ba673cba48373cc05fe73080d11e0a6bf45`, msg `SL-GOAL study git50-mirrorchain-landing-1212 [fill21] (burst agent git50, row t_261212015041802af6)` | 02:10:18Z | committer (M) | `git show 309d0ba673cb` 2026-12-12 (`2026-12-11T21:10:18-05:00`) |
| 5 | LANDED note, done_at 02:13:35Z (burst_lander text relayed by brief) | 02:13:35Z | hub note (B) | fill24 brief, git50 allocation |
| 6 | Leader probe: OPEN=0 at seat git50 | 02:24:04Z | hub probe (B) | fill24 brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 309d0ba673cb` | 1 file, 257 insertions: `studies/git50-mirrorchain-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `309d0ba` (2026-12-12T02:10:18Z) |
| `git log --all --grep=t_261212015041802af6` | exactly one commit: `309d0ba` |
| `git diff 309d0ba673cb HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD `a6c08562fa2b` | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `9bea0b464db5` (git20, commit 02:10:15Z); child `fbebe4d7db88` (git7, commit 02:10:20Z) — a link in one linear chain |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (01:50:41Z) -> commit (02:10:18Z) | 1177 s (19m37s) | derived->commit | measured, labelled derived (row 1) |
| commit -> LANDED (02:13:35Z) | **197 s (3m17s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED | 1374 s (22m54s) | derived->note | measured, labelled derived |

Wave position (25 commits / 25 hub rows brief-stated; 24 allocated hub seconds read, git2's
plan row `fcef317fe36b` at commit 02:09:23Z is the 25th commit with no allocated hub second):

| Fact | Value |
|---|---|
| First lander (allocated) | git42 `fc96b6a1cf25`: commit 02:09:18Z -> LANDED 02:12:49Z (lag 211 s) |
| Git50 | commit rank **20/24 allocated** (**21/25** incl. git2) at 02:10:18Z; hub rank **20/24 allocated** at 02:13:35Z; 60 s after first allocated commit, 46 s after first hub note, 12 s before last allocated hub note |
| Last lander (allocated) | git32 `02e686ebcb7e`: commit 02:10:27Z -> LANDED 02:13:47Z (lag 200 s) |
| Commit span / hub span | 69 s (02:09:18-02:10:27Z, 25 commits incl. git2) / 58 s (02:12:49-02:13:47Z, brief) |
| Hub order vs commit order (allocated 24) | identical sequence (git42, git14, git47, git37, git35, git41, git11, git48, git16, git33, git44, git18, git45, git17, git43, git36, git46, git49, git20, **git50**, git7, git34, git38, git32) |
| Allocated lags (n=24) | 197-212 s, median 199 s, mean 203.9 s; git50's 197 s is tied-lowest (with git36), -1 s vs its segment median, -2 s vs overall median |
| Lag segments (split at sole commit gap >5 s) | first 11 allocated (git42..git44): 209-212 s, median 211 s, mean 210.9 s; last 13 (git18..git32): 197-200 s, median 198 s, mean 198.0 s; git50 in second segment |
| The step | commit gap git44 (02:09:42Z) -> git18 (02:09:59Z) = 17 s (sole gap >5 s; next largest 5 s), hub gap there = 3 s (normal 2-5 s); lag drops 212 s -> 198 s across the step (14 s = 17 - 3) |

Allocated wave table (commit UTC tier M from `git show`, hub tier B from the brief; lag derived
M+B, computed 2026-12-12; git50 bold). Git2's row sits between git14 and git47 in commit order:

| # alloc | Seat | Commit (UTC) | Hub LANDED (B) | Lag (s) |
|---|---|---|---|---|
| 1 | git42 `fc96b6a1cf25` | 02:09:18Z | 02:12:49Z | 211 |
| 2 | git14 `22575e3c6fb1` | 02:09:21Z | 02:12:51Z | 210 |
| — | git2 `fcef317fe36b` (plan, unallocated) | 02:09:23Z | not allocated | — |
| 3 | git47 `8aa3610236b6` | 02:09:26Z | 02:12:55Z | 209 |
| 4 | git37 `2c669cccb9c8` | 02:09:28Z | 02:12:58Z | 210 |
| 5 | git35 `f3dae454da97` | 02:09:30Z | 02:13:00Z | 210 |
| 6 | git41 `e6120e826a01` | 02:09:31Z | 02:13:02Z | 211 |
| 7 | git11 `b7d848f963f5` | 02:09:33Z | 02:13:04Z | 211 |
| 8 | git48 `d9d1d007d869` | 02:09:35Z | 02:13:07Z | 212 |
| 9 | git16 `2b656b1f557e` | 02:09:38Z | 02:13:10Z | 212 |
| 10 | git33 `756923c60c3e` | 02:09:40Z | 02:13:12Z | 212 |
| 11 | git44 `c4e817eaac48` | 02:09:42Z | 02:13:14Z | 212 |
| 12 | git18 `b067e24b512f` | 02:09:59Z | 02:13:17Z | 198 |
| 13 | git45 `9be0535ec56a` | 02:10:02Z | 02:13:20Z | 198 |
| 14 | git17 `a8935644e53a` | 02:10:04Z | 02:13:22Z | 198 |
| 15 | git43 `23f986fb4e50` | 02:10:06Z | 02:13:24Z | 198 |
| 16 | git36 `eaa42a5802a5` | 02:10:09Z | 02:13:26Z | 197 |
| 17 | git46 `8722803c43eb` | 02:10:11Z | 02:13:29Z | 198 |
| 18 | git49 `9b686e2a19b7` | 02:10:13Z | 02:13:31Z | 198 |
| 19 | git20 `9bea0b464db5` | 02:10:15Z | 02:13:33Z | 198 |
| 20 | **git50 `309d0ba673cb`** | **02:10:18Z** | **02:13:35Z** | **197** |
| 21 | git7 `fbebe4d7db88` | 02:10:20Z | 02:13:38Z | 198 |
| 22 | git34 `44d01fa0a3cb` | 02:10:22Z | 02:13:40Z | 198 |
| 23 | git38 `7fcf00f04ae2` | 02:10:24Z | 02:13:42Z | 198 |
| 24 | git32 `02e686ebcb7e` | 02:10:27Z | 02:13:47Z | 200 |

First-try verdict: **first-try as relayed, labelled inference.** The fill24 brief allocates
round-2 FIX recoveries separately (git14 FIX 01:39:21Z, git41 FIX 01:39:44Z — their allocated
rows here are the recovery rows `t_2612120048395b90af` / `t_26121200484947d669`); git50 is not
named as a FIX seat, and the single-commit grep above shows no second attempt commit for this
row. No FIX note for this row is relayed in the brief. That is absence-of-FIX evidence, weaker
than a stamped READY — which is precisely the measurement gap F2 records.

Other open rows at this freeze (brief tier B, cited as state, not measured): 30 READY rows
awaiting verdicts (READYs 02:04-02:14Z); git5 round-2 READY 02:14:30Z naming `e61e76fe4fd2` —
clone check 2026-12-12 confirms that sha exists (commit 2026-12-12T02:11:31Z on
`origin/burst/t_261212004828d58736`, touching `studies/own-help-blocked-update-1210.md`,
**not** an ancestor of HEAD `a6c08562fa2b`), corroborating existence/sha only, not the hub
READY second; git15 PAUSED/FIX rows and the 7 HELP-blocked rows are brief-stated context,
untouched by this row.

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 257 insertions, one commit ever to
touch the path, empty diff landed->HEAD, message naming this row, ancestor of HEAD, parent the
git20 land 3 s earlier and child the git7 land 2 s later (evidence table). The brief's LANDED
done_at 02:13:35Z pairs with full commit `309d0ba673cba48373cc05fe73080d11e0a6bf45` by row id
in the commit subject — the lander note text and the tree agree at every checkable point.

F2. **READY->LANDED latency is still unmeasurable for git50 — third landing, same gap.** The
2026-12-11 subject chain (Prior work 3), the 01:39 landing audited inside the subject file,
and now the subject file's own 02:10 landing all lack SEEN/READY seconds in every carrier
read. The instrument defect is unchanged at this HEAD (Prior work 4: `notes_of` drops `at` at
`burst/supervisor.py:103`, `_note_time` keeps newest only at
`superleader/fleet_aging.py:215`). The subject file's own READY line (`:253-254`, "sha = the
tip commit adding this file") is fulfilled literally by the squash sha on main but proves
nothing about what the READY named before squash — the burst branch is gone from the clone.
What is measurable is the bound commit->LANDED = 197 s and, labelled derived,
filing->LANDED = 1374 s. Any READY->LANDED figure for this row would be invented.

F3. **The lag band steps; it is not one constant.** Allocating the wave by the sole large
commit gap (17 s, git44 -> git18, vs hub gap 3 s there) splits the 24 allocated lags into
209-212 s (first 11, median 211 s) and 197-200 s (last 13, median 198 s) — a 14 s step exactly
equal to 17 - 3. The 01:39 wave inside the subject file showed a single 177-182 s band
(subject file `:143`); this wave shows the band is per-segment. Interpretation, labelled as
such: committer stamps are the lander's squash times in queue order and hub flips follow at
2-5 s cadence, so a 17 s pause in squash commits while flips continue compresses the lag for
everything after the pause. Git50 (197 s, tied-lowest with git36) sits unremarkably inside
its segment (-1 s vs segment median) — the step is a wave property, not a git50 property.

F4. **"Wave25" now names two different waves on the same morning.** The git37 study's wave25
is the hub flips 2026-12-12T01:26:49Z-01:27:42Z (subject commit 01:24:43Z); this fill24 wave25
is hub flips 02:12:49Z-02:13:47Z (commits 02:09:18Z-02:10:27Z). The allocated slug
`git50-wave25-landing-1212` therefore collides semantically with
`git37-wave25-landing-1212` while referring to a disjoint set of rows. Pairing/counting by the
label "wave25" would merge 25 + 25 lands from two waves 46 minutes apart. Pair by row id +
timestamp window (F1's method); "7 of 17 enumerated, never 7 of 25" (Prior work 2) applies
here as "20/24 allocated, 21/25 commit-cluster" with the unallocated git2 hub second unstated.

F5. **Order is preserved across the step; both clocks agree on git50.** Hub order equals
commit order for all 24 allocated seats (evidence table), and git50 is 20/24 allocated in both
clocks (21/25 in the full commit cluster incl. git2 at 02:09:23Z). The 14 s lag step moved no
seat across a neighbour: a step in translation is not a reordering. A seat whose hub rank
diverged from its commit rank would be the per-row signal; none does here.

F6. **Second-order audit trap: the subject file's subject is not this subject.** Inside the
landed mirrorchain file, the audited landing is row `t_26121200460258dbd4` (commit
`36fcd0ae3e73`, 01:39:56Z -> LANDED 01:42:57Z, rank 14/23 in *that* wave, subject file
`:107-108,139-143`). This study's subject is the mirrorchain file's own landing (row
`t_261212015041802af6`, commit `309d0ba673cb`, 02:10:18Z -> 02:13:35Z, rank 20/24 here).
Carrying "14/23" or sha `36fcd0ae3e73` over from the inner layer to this landing would misdate
it by ~30 minutes and a full wave — the same layer-conflation the subject file warns against
at its `:111-115`, one level up.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, Prior work 1 `:191-193`, so scores stay
comparable; they sum to 0.95 as inherited): latency cut 0.35, cost/risk 0.25, measurability
0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha before counting it, and segment its lag band**: stat (one file), sole path commit, diff landed->HEAD empty, parent/child chain, message names the row; then rank in both clocks and split lags at large committer gaps (here the 17 s gap, lags 209-212 s -> 197-200 s) instead of reporting one wave median. Costs minutes, and is the only step that turns lander note text into tree evidence (F1, F3, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:103`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — the standing fix from the subject study (4.35 there), still unshipped at this HEAD; it is what makes READY->LANDED measurable instead of absent for the third landing running (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Key waves by timestamp window, never by count label**: allocations and slugs should carry the hub window (e.g. `wave25-0212`) because "wave25" already denotes the 01:26 wave in-tree; pairing is by row id + window, ranks stated as allocated-n of cluster-N (F4) | 3 | 5 | 5 | 5 | **4.05** |
| 4 | **Segment-aware lag alarm**: flag a land only against its own segment's band (here 197-200 s for git50's segment, not the wave-wide 197-212 s), and flag the segment step itself (commit gap 17 s vs hub gap 3 s) for a lander-queue look before counting the wave clean (F3, F5) | 3 | 4 | 4 | 5 | **3.60** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable from the
tree alone today: six git checks (evidence table) converted the lander's relayed done_at into
a verified land, placed it 20/24 in both clocks, and showed its 197 s lag is ordinary inside
its 197-200 s segment while the wave-wide band hides a 14 s step. Rule 2 remains the standing
fix for F2. Rule 3 is ranked above rule 4 because the wave25 collision (F4) misleads counting
even when every sha verifies.

First executable builder step (rule 1, as its own row — not this row, which may touch only its
one studies file): add `tests/test_git50_wave25_landing_1212.py` encoding this wave's 24
allocated sha->hub-time pairs (git42 `fc96b6a1cf25` 02:12:49Z .. git32 `02e686ebcb7e`
02:13:47Z, git50 `309d0ba673cb` 02:13:35Z) and asserting, via git plumbing only: each sha
resolves with the named row in its message; each touches exactly its allocated file; git50's
commit `309d0ba673cb` is parented by `9bea0b464db5` and childed by `fbebe4d7db88`; ranks are
20/24 in both clocks; lags segment at the git44->git18 commit gap (209-212 s before, 197-200 s
after, git50 at 197 s). Red first (fixture sha perturbed must fail), then green on the real
pairs. Check: `python3 -m pytest tests/test_git50_wave25_landing_1212.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days of
the reference date; method-class within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted.

- tool: 2026-12-12 — fill24 brief, this row t_2612120224533e7ef4 (git50 allocation: subject row t_261212015041802af6 done 02:13:35Z; wave hub window 02:12:49-02:13:47Z, 25 landed; probe OPEN=0 at 02:24:04Z; git5 round-2 READY 02:14:30Z `e61e76fe4fd2` among 30 READY awaiting verdicts), brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `309d0ba673cba48373cc05fe73080d11e0a6bf45` (committer 2026-12-12T02:10:18Z, parent `9bea0b464db5`, child `fbebe4d7db88`, 1 file / 257 insertions, sole path commit, sole row-grep commit, empty diff to HEAD, ancestor of HEAD), `git show`/`git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 mirrorchain landing, 01:39 wave lags 177-182 s, winner 4.40, READY self-reference at `:253-254`) — `studies/git50-mirrorchain-landing-1212.md:1-23,25-58,88-150,189-215,253-257` (this repo)
- tool: 2026-12-12 — earlier wave25 study (git37, hub flips 01:26:49-01:27:42Z, tiers M/B/NIC, "7 of 17 enumerated") — `studies/git37-wave25-landing-1212.md:1-6,57-63,74-127,159-182` (this repo)
- tool: 2026-12-12 — own mirror chain study inside the subject file (2026-12-11 legs, SEEN/READY absent, defect F6) — `studies/own-mirror-chain-wave18-1210.md:1-20,102-152,165-215` (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha prefix-match, SEEN in window, no later FIX) — `superleader/land_gate.py:110-159` (this repo)
- tool: 2026-12-10 — note-time instrument defect (`notes_of` drops `at`; `_note_time` newest-only) — `burst/supervisor.py:101-105`, `superleader/fleet_aging.py:215-238` (this repo)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) — `tools/study_freshness_check.py:30,65-77` (this repo)
- method: 2026-08-14 — MDN HTTP caching guide (a stale/absent copy is revalidated against the origin, never silently reused; the watcher analogue of trigger-on-change), predecessor-carried via `studies/git50-mirrorchain-landing-1212.md` Sources

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave25-landing-1212.md`
  -> 51 after this section was filled in (45 at checker time, 46 after the allocated wave
  table was added; >= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git50-wave25-landing-1212.md`
  -> exit 0, no STALE line; `dated=14 oldest=2026-08-14 reference=2026-12-12`.
- Full suite (checker sub-agent, 2026-12-12): `python3 -m pytest -q` -> exit 0,
  `5069 passed, 4 skipped, 309 xfailed in 174.29s (0:02:54)`.
- Recomputation (checker, 2026-12-12): commit->LANDED 197 s exact for git50; derived
  filing->commit 1177 s, filing->LANDED 1374 s; endpoint lags git42 211 s / git32 200 s;
  commit gaps verified from git (sole gap >5 s is the 17 s git44->git18 step); ranks
  20/24 allocated and 21/25 commit-cluster verified from committer order; segment ranges
  and medians (209-212 s / 197-200 s, overall median 199 s, mean 203.9 s) recompute from
  the allocated wave table above; weighted scores 4.40/4.35/4.05/3.60/2.90 exact.
- Squash checks (checker, 2026-12-12): full sha `309d0ba673cba48373cc05fe73080d11e0a6bf45`,
  parent `9bea0b464db5`, child `fbebe4d7db88`, 1 file / 257 insertions, sole path commit,
  sole row-grep commit, `git diff 309d0ba673cb HEAD -- studies/git50-mirrorchain-landing-1212.md`
  = 0 bytes, ancestor of HEAD.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-wave25-landing-1212.md`
  empty at checker time; file absent at build start (above).
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing harness
  edit, not committed), untracked temporary `GATES.md` gates ledger (deleted before commit,
  never committed) and `?? studies/git50-wave25-landing-1212.md` (this file, only addition).
- READY: branch `burst/t_2612120224533e7ef4`, sha = the tip commit adding this file (verify
  with `git log -1 --oneline`; the sha cannot be embedded in the file it commits).

## FILES
studies/git50-wave25-landing-1212.md (new)
