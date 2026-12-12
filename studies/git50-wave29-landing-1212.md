# Git50 wave29 landing, 03:29 wave: squash-verified, rank 21/24 in both clocks, lag compresses from 232-233 s to a 200-224 s tail

Study date: 2026-12-12
Seat: git50 · Subject row: t_2612120224533e7ef4 (SL-GOAL study, fill24) ·
This row: t_2612120341191072d9 (SL-GOAL fill24b, cycle133 replacements) · Slug: `git50-wave29-landing-1212`
Subject of the audit: the study that row landed, `studies/git50-wave25-landing-1212.md`,
as commit `3f1d0c0777b8f4d6af38d19f825ddb5acf5d4f79`, hub LANDED note 03:29:44Z on 2026-12-12 (fill24b brief, git50 allocation).

Freeze times (stated, never smoothed over): this wave's allocated committer stamps run
2026-12-12T03:24:53Z-03:26:31Z (98 s, 24 allocated commits); hub LANDED notes run
2026-12-12T03:28:45Z-03:29:51Z allocated (66 s, 24 allocated seconds; the brief states 25 landed
in the 03:28:45Z-03:29:55Z window); leader probe 2026-12-12T03:40:27Z found OPEN=0 at the
fill24b seats (fill24b brief). HEAD at build start is `a6574fd07902` at 2026-12-12T03:53:11Z
(`2026-12-11T22:53:11-05:00`). No stamp after that HEAD is used. Two clocks are kept apart
throughout: committer UTC (`git show %cI`, shown with its -05:00 offset in-tree, converted
here) vs hub-note UTC (the brief's LANDED allocations). The landed subject file's own slug
says "wave25" but its landing wave is this 03:29 wave; every ranking below is keyed by
timestamp and row id, not by the wave label in a filename (F4).

Scope and stand-down (Done-when 0): `studies/git50-wave29-landing-1212.md` was absent at
build start on 2026-12-12 (direct path check: No such file), and
`git log --all --oneline -- studies/git50-wave29-landing-1212.md` was empty, so no sibling
landed it first and nothing is stood down. This row changes only its one allocated file; the
worktree's `opencode.json` modification was already present before the first edit (harness
seat configuration, `git diff --stat` = 1 file, 1 insertion / 1 deletion on 2026-12-12), is
not this row's work, and is not committed (precedent
`studies/git50-wave25-landing-1212.md:20-26`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`), and no local
board-writing tool exists here, so per in-tree precedent
(`studies/git50-wave25-landing-1212.md:28-33`) the note ships inside the deliverable:

- ASKS: audit seat git50's own wave29 landing itself — subject row
  t_2612120224533e7ef4's chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds — then >=5 dated sources + a ranked fleet
  lesson, winner first. The LANDED sha is the lander's own note text relayed by the brief:
  verify it from git yourself, do not assume it. Deliverable is one new file,
  `studies/git50-wave29-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, diff to HEAD,
  parent/child in the linear chain), then rank this land in both clocks against the other
  23 allocated fills from the fill24b brief's allocation table, and read the lag as a
  slope set by commit-cadence vs hub-cadence — extending the two-clock method the landed
  subject study itself used for the 2026-12-12T02:12 wave
  (`studies/git50-wave25-landing-1212.md:143-155`, lags 197-212 s there, split at
  one 17 s commit gap). Legs no carrier stamps (SEEN, READY for this row) are reported absent,
  never interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below).
  Subject commit `3f1d0c0777b8` at 2026-12-12T03:26:11Z, hub LANDED 2026-12-12T03:29:44Z
  (derived lag 213 s). Wave: 24 allocated commits 03:24:53-03:26:31Z, allocated hub notes
  03:28:45-03:29:51Z; git50 ranks 21/24 allocated in both clocks (21/25 in the commit
  cluster incl. the unallocated 25th commit after it). Allocated lags run 200-233 s,
  median 230.5 s, mean 226.25 s; the band compresses because the commit span (98 s)
  is 32 s wider than the hub span (66 s). First-try is inferred only from the brief's
  FIX cohort (git15 FIX/supervisor patch allocated separately; git50 not named) and
  the single-commit grep — labelled inference, not a stamp. All deltas computed
  2026-12-12 by stdlib datetime subtraction over `git show %cI` stamps.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the
  2026-12-12 03:26 landing layer from the 02:10 subject chain inside the landed file;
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

Did git50's wave25 study land cleanly in the 03:29 burst — same file, same tree, first
try — and what does its position in the wave (commit clock vs hub clock, and the lag
slope from the first 232-233 s down to the 200-224 s tail) say that a LANDED note
alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git50-wave25-landing-1212.md` (332 lines):
   STUDY note `:28-67`, two-clock method `:99-109`, evidence table `:111-186`, findings
   `:203-254`, winner rule `:264` (4.40), CHECK `:304-329`. This study audits that
   file's own landing (commit `3f1d0c0777b8`, below); it does not re-measure the 02:10
   subject chain inside it except as labelled context (F6). Its own recorded checks at
   landing (`:306-318`: brief CHECK 51, freshness exit 0, pytest 5069 passed) are
   first-try corroboration, quoted not re-run.
2. `studies/git50-mirrorchain-landing-1212.md` — the study inside the subject file:
   its landing (commit `309d0ba673cb`, 2026-12-12T02:10:18Z -> LANDED 02:13:35Z, rank
   20/24) is the inner layer F6 guards against conflating with this landing.
3. `studies/git37-wave25-landing-1212.md` (git37, hub flips 2026-12-12T01:26:49Z-
   01:27:42Z): three-tier grading and "7 of 17 enumerated, never 7 of 25" rank
   discipline (`:76-101` per subject file Prior work 2) — reused here as
   "21/24 allocated, 21/25 commit-cluster".
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-105`); the ageing reducer still keeps only the newest
   note time (`superleader/fleet_aging.py:215-238`); `land_gate.decide` still requires
   newest READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`). The supervisor FIX that landed in this HEAD
   at 2026-12-12T03:33:12Z (commit `405c3d3`) touched other behaviour and left
   `notes_of` unchanged — the subject study's F2 defect persists at this HEAD (F2).
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days,
   method after 2 years; the thresholds applied in Sources below.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the
convention `studies/git50-wave25-landing-1212.md:101-103` states), `commit_at`
(committer UTC from `git show`), `landed_at` (hub LANDED note, relayed by the fill24b
brief's allocations). SEEN/BURST/READY seconds and the READY sha for the subject row
appear in no carrier read (grep 2026-12-12: the row id occurs in-tree in the subject
file, its own READY prediction line, and commit `3f1d0c0777b8` subject only), so every
leg touching them is reported absent/unmeasured. Deltas are stdlib datetime
subtractions computed 2026-12-12. Freeze: HEAD `a6574fd07902` at 2026-12-12T03:53:11Z.
Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T03:53:11Z)

Subject row t_2612120224533e7ef4 — its own landing layer (fill24 row, landed in the 03:29 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 02:24:53Z | derived | id `t_2612120224533e7ef4` (`261212022453` digits); convention per Prior work, subject file `:117` |
| 2 | Claim / SEEN / BURST notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file + commit `3f1d0c0777b8` subject |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); subject file `:328-329` predicts branch `burst/t_2612120224533e7ef4` with sha = "the tip commit adding this file" — self-referential, not a READY stamp; no such branch in `git branch -a` at replay 2026-12-12 (checked, empty) | hub note | subject file `:328-329`; gate form `superleader/land_gate.py:110-159` |
| 4 | Commit `3f1d0c0777b8f4d6af38d19f825ddb5acf5d4f79`, msg `SL-GOAL study git50-wave25-landing-1212 [fill24] (burst agent git50, row t_2612120224533e7ef4)` | 03:26:11Z | committer (M) | `git show 3f1d0c0777b8` 2026-12-12 (`2026-12-11T22:26:11-05:00`) |
| 5 | LANDED note, done_at 03:29:44Z (burst_lander text relayed by brief) | 03:29:44Z | hub note (B) | fill24b brief, git50 allocation |
| 6 | Leader probe: OPEN=0 at seat git50 | 03:40:27Z | hub probe (B) | fill24b brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 3f1d0c0777b8` | 1 file, 332 insertions: `studies/git50-wave25-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `3f1d0c0` (2026-12-12T03:26:11Z) |
| `git log --all --grep=t_2612120224533e7ef4` | exactly one commit: `3f1d0c0` |
| `git diff 3f1d0c0777b8 HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD `a6574fd07902` | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `59c38b0edfe7` (git40, commit 03:26:00Z); child `5cb792f6e077` (git25, commit 03:26:15Z) — a link in one linear chain |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (02:24:53Z) -> commit (03:26:11Z) | 3678 s (61m18s) | derived->commit | measured, labelled derived (row 1) |
| commit -> LANDED (03:29:44Z) | **213 s (3m33s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED | 3891 s (64m51s) | derived->note | measured, labelled derived |

Wave position (25 landed brief-stated; 24 allocated hub seconds read, and the 25th
commit in the same squash cluster is git6 `8818f13` at 03:26:33Z, 2 s after the last
allocated commit, with no allocated hub second in the brief):

| Fact | Value |
|---|---|
| First lander (allocated) | git36 `6fcf5e0cd363`: commit 03:24:53Z -> LANDED 03:28:45Z (lag 232 s) |
| Git50 | commit rank **21/24 allocated** (**21/25** incl. git6 cluster commit) at 03:26:11Z; hub rank **21/24 allocated** at 03:29:44Z; 78 s after first allocated commit, 59 s after first hub note, 7 s before last allocated hub note, 11 s before brief window end 03:29:55Z |
| Last lander (allocated) | git24 `1a1c07f407ac`: commit 03:26:31Z -> LANDED 03:29:51Z (lag 200 s) |
| Commit span / hub span | 98 s (03:24:53-03:26:31Z, 24 allocated) / 66 s (03:28:45-03:29:51Z, allocated; brief window 70 s to 03:29:55Z) |
| Hub order vs commit order (allocated 24) | identical sequence (git36, git13, git26, git49, git39, git23, git1, git37, git35, git38, git34, git46, git33, git32, git43, git27, git28, git21, git30, git40, **git50**, git25, git22, git24) |
| Allocated lags (n=24) | 200-233 s, median 230.5 s, mean 226.25 s; git50's 213 s sits on the tail slope (neighbours git40 221 s, git25 211 s), not an outlier |
| Lag slope (cadence regimes) | first 12 (git36..git46): lags 232-233 s, commit span 32 s = hub span 32 s; middle 6 (git33..git21): lags 227-229 s; tail 6 (git30..git24): lags 200-224 s as commit gaps widen to 6 s, 11 s, 12 s while hub gaps hold at 2-3 s |
| The compression | last lag - first lag = 200 - 232 = -32 s = hub span (66 s) - commit span (98 s), exactly; git50's own step from git40 is -8 s = hub gap 3 s - commit gap 11 s |

Allocated wave table (commit UTC tier M from `git show`, hub tier B from the brief;
lag derived M+B, computed 2026-12-12; git50 bold):

| # alloc | Seat | Commit (UTC) | Hub LANDED (B) | Lag (s) |
|---|---|---|---|---|
| 1 | git36 `6fcf5e0cd363` | 03:24:53Z | 03:28:45Z | 232 |
| 2 | git13 `5ce4a3824090` | 03:24:56Z | 03:28:48Z | 232 |
| 3 | git26 `08cce03e60e8` | 03:24:58Z | 03:28:51Z | 233 |
| 4 | git49 `dbba457a8ec4` | 03:25:01Z | 03:28:54Z | 233 |
| 5 | git39 `a7e3029178fb` | 03:25:04Z | 03:28:57Z | 233 |
| 6 | git23 `4f03f7afc487` | 03:25:07Z | 03:28:59Z | 232 |
| 7 | git1 `07ef445c81d1` | 03:25:09Z | 03:29:02Z | 233 |
| 8 | git37 `278dd3beee3b` | 03:25:12Z | 03:29:05Z | 233 |
| 9 | git35 `c262a9678553` | 03:25:15Z | 03:29:08Z | 233 |
| 10 | git38 `246c51c1e438` | 03:25:18Z | 03:29:11Z | 233 |
| 11 | git34 `38ed789cd8de` | 03:25:21Z | 03:29:14Z | 233 |
| 12 | git46 `d05d9b962aa2` | 03:25:25Z | 03:29:17Z | 232 |
| 13 | git33 `6bbca5e290f1` | 03:25:31Z | 03:29:20Z | 229 |
| 14 | git32 `6533d20d71a4` | 03:25:35Z | 03:29:23Z | 228 |
| 15 | git43 `a60d7a449f85` | 03:25:38Z | 03:29:26Z | 228 |
| 16 | git27 `e746074c75f1` | 03:25:41Z | 03:29:29Z | 228 |
| 17 | git28 `8658839faede` | 03:25:45Z | 03:29:32Z | 227 |
| 18 | git21 `eb0cfe72c4d3` | 03:25:48Z | 03:29:35Z | 227 |
| 19 | git30 `59dfaf829be3` | 03:25:54Z | 03:29:38Z | 224 |
| 20 | git40 `59c38b0edfe7` | 03:26:00Z | 03:29:41Z | 221 |
| 21 | **git50 `3f1d0c0777b8`** | **03:26:11Z** | **03:29:44Z** | **213** |
| 22 | git25 `5cb792f6e077` | 03:26:15Z | 03:29:46Z | 211 |
| 23 | git22 `55e7985bc014` | 03:26:27Z | 03:29:49Z | 202 |
| 24 | git24 `1a1c07f407ac` | 03:26:31Z | 03:29:51Z | 200 |

First-try verdict: **first-try as relayed, labelled inference.** The fill24b brief
allocates the git15 FIX/supervisor patch (`405c3d3`, landed on fleet main
2026-12-12T03:33:12Z, proof pending) and the separate HELP-blocked rows separately;
git50 is not named as a FIX seat for this landed row, and the single-commit grep
above shows no second attempt commit for row `t_2612120224533e7ef4`. The subject
file's own CHECK section (`:304-318`) records its brief CHECK at 51, freshness
exit 0, and pytest 5069 passed at its landing. No FIX note for this row is relayed
in the brief. That is absence-of-FIX evidence, weaker than a stamped READY — which
is precisely the measurement gap F2 records. (Seats git13/git21/git28 landed rows
here are distinct from their separate blocked rows, per the brief — tier B context.)

Other open rows at this freeze (brief tier B, cited as state, not measured): 7 READY
rows still await verdicts (git2/git3/git4/git5/git7/git8/git29) at probe 03:40:27Z;
fill15/fill3/fill2 rows claimed-stuck on a brief-404 mirror lag (wait for
BRIEF-MIRROR, not rebuilt here); git15 pause/FIX proof pending the next burst run;
7 HELP-blocked rows still blocked, separate from the landed rows above.

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 332 insertions, one
commit ever to touch the path, empty diff landed->HEAD, message naming this row,
ancestor of HEAD, parent the git40 land 11 s earlier and child the git25 land 4 s
later (evidence table). The brief's LANDED done_at 03:29:44Z pairs with full commit
`3f1d0c0777b8f4d6af38d19f825ddb5acf5d4f79` by row id in the commit subject — the
lander note text and the tree agree at every checkable point.

F2. **READY->LANDED latency is still unmeasurable for git50 — fourth landing, same
gap.** The 2026-12-11 subject chain, the 01:39 landing audited inside the mirrorchain
file, the 02:10 landing audited inside the subject file, and now the subject file's
own 03:26 landing all lack SEEN/READY seconds in every carrier read. The instrument
defect is unchanged at this HEAD, including after the 03:33:12Z supervisor FIX
(Prior work 4: `notes_of` drops `at` at `burst/supervisor.py:103`, `_note_time` keeps
newest only at `superleader/fleet_aging.py:215`). The subject file's own READY line
(`:328-329`, "sha = the tip commit adding this file") is fulfilled literally by the
commit on main but proves nothing about what the READY named before squash — the
burst branch is gone from the clone (checked 2026-12-12, empty). What is measurable
is the bound commit->LANDED = 213 s and, labelled derived, filing->LANDED = 3891 s.
Any READY->LANDED figure for this row would be invented.

F3. **The lag band slopes; it does not step once this wave.** Where the 02:12 wave
inside the subject file split into two bands at one 17 s commit gap (subject file
`:222-230`), this wave's lag declines continuously: 232-233 s for the first 12
allocated (commit span 32 s exactly equals hub span 32 s there), 227-229 s for the
middle 6, then 224, 221, 213, 211, 202, 200 s for the tail 6 as commit gaps include
6 s, 6 s, 11 s and 12 s steps (with 4 s gaps between) while hub gaps hold at 2-3 s. The arithmetic closes exactly:
last-minus-first lag = -32 s = hub span 66 s - commit span 98 s. Interpretation,
labelled as such: committer stamps are the lander's squash times in queue order and
hub flips follow at a steadier 2-3 s cadence, so every extra second between squash
commits that the hub cadence does not reproduce compresses the lag of everything
after it. Git50's 213 s (step -8 s from git40 = 3 s hub gap - 11 s commit gap) is
ordinary tail slope, not a git50 property; a wave-wide median (230.5 s) would
misstate git50 by 17.5 s and the tail by up to 30.5 s.

F4. **Filename wave labels do not name the landing wave at all here.** The 24
allocated subjects landed studies whose slugs variously say wave25 (fill24 cohort,
e.g. git32/git37/git50) and wave27 (fill20 cohort, e.g. git13/git21/git24) — yet all
24 committed and flipped in the single 03:24:53Z-03:29:51Z window this study calls
wave29. Pairing or counting by the "waveNN" in a slug would split one landing wave
into two phantom waves and merge each with earlier waves of the same label (the
subject file's F4 collision, now stronger). Pair by row id + timestamp window
(F1's method); cite ranks as allocated-n of cluster-N (here 21/24 allocated, 21/25
commit-cluster, the brief's 25th landed hub second unallocated).

F5. **Order is preserved through the slope; both clocks agree on git50.** Hub order
equals commit order for all 24 allocated seats (evidence table), and git50 is 21/24
allocated in both clocks (21/25 in the full commit cluster incl. git6 at 03:26:33Z).
The 32 s of lag compression moved no seat across a neighbour: a slope in translation
is not a reordering. A seat whose hub rank diverged from its commit rank would be
the per-row signal; none does here.

F6. **Second-order audit trap: the subject file's subject is not this subject.**
Inside the landed wave25 file, the audited landing is row `t_261212015041802af6`
(commit `309d0ba673cb`, 02:10:18Z -> LANDED 02:13:35Z, rank 20/24 in *that* wave,
subject file `:113-155`). This study's subject is the wave25 file's own landing
(row `t_2612120224533e7ef4`, commit `3f1d0c0777b8`, 03:26:11Z -> 03:29:44Z, rank
21/24 here). Carrying "20/24", lag 197 s, or sha `309d0ba673cb` over from the inner
layer to this landing would misdate it by ~76 minutes and a full wave — the same
layer-conflation the subject file warns against at its `:247-254`, one level up.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, Prior work 1 `:258-260`, so scores
stay comparable across waves; they sum to 0.95 as inherited): latency cut 0.35,
cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha before counting it, and read its lag as a cadence slope**: stat (one file), sole path commit, diff landed->HEAD empty, parent/child chain, message names the row; then rank in both clocks and segment lags by commit-gap regime (here tight 232-233 s, middle 227-229 s, tail 200-224 s) instead of reporting one wave median (230.5 s) or assuming one step. Costs minutes, and is the only step that turns lander note text into tree evidence (F1, F3, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:103`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — still unshipped at this HEAD even after the 03:33:12Z supervisor FIX; it is what makes READY->LANDED measurable instead of absent for the fourth git50 landing running (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Key waves by timestamp window, never by slug label**: allocations and slugs should carry the hub window (e.g. `wave29-0329`) because this one landing wave contains wave25- and wave27-labelled subjects, and "wave25" already denotes two earlier waves in-tree; pairing is by row id + window, ranks stated as allocated-n of cluster-N (F4, F6) | 3 | 5 | 5 | 5 | **4.05** |
| 4 | **Slope-aware lag alarm**: flag a land only against its local cadence segment (here git50's 213 s against the 200-224 s tail, not the wave-wide 200-233 s), and flag the compression itself (commit span 98 s vs hub span 66 s = 32 s) for a lander-queue look before counting the wave clean (F3, F5) | 3 | 4 | 4 | 5 | **3.60** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable
from the tree alone today: six git checks (evidence table) converted the lander's
relayed done_at into a verified land, placed it 21/24 in both clocks, and showed
its 213 s lag is ordinary tail slope (commit span minus hub span = 32 s of
compression across the wave) while a single wave median would hide it. Rule 2
remains the standing fix for F2. Rule 3 is ranked above rule 4 because slug labels
mislead counting even when every sha verifies — this wave mixes wave25 and wave27
subjects under one 03:29 window.

First executable builder step (rule 1, as its own row — not this row, which may
touch only its one studies file): add `tests/test_git50_wave29_landing_1212.py`
encoding this wave's 24 allocated sha->hub-time pairs (git36 `6fcf5e0cd363`
03:28:45Z .. git24 `1a1c07f407ac` 03:29:51Z, git50 `3f1d0c0777b8` 03:29:44Z) and
asserting, via git plumbing only: each sha resolves with the named row in its
message; each touches exactly its allocated file; git50's commit `3f1d0c0777b8` is
parented by `59c38b0edfe7` and childed by `5cb792f6e077`; ranks are 21/24 in both
clocks; lags segment by cadence (first 12 at 232-233 s, middle 6 at 227-229 s,
tail 6 at 200-224 s with git50 at 213 s) and the compression identity holds
(66 s hub span - 98 s commit span = -32 s). Red first (fixture sha perturbed must
fail), then green on the real pairs. Check:
`python3 -m pytest tests/test_git50_wave29_landing_1212.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are
within 60 days of the reference date; method-class within 2 years; proven calendar
arithmetic (datetime subtraction) is named here and not counted.

- tool: 2026-12-12 — fill24b brief, this row t_2612120341191072d9 (git50 allocation:
  subject row t_2612120224533e7ef4 done 03:29:44Z; wave hub window
  03:28:45-03:29:55Z, 25 landed, 24 allocated; probe OPEN=0 at 03:40:27Z; 7 READY
  awaiting verdicts; git15 FIX `405c3d3` proof pending; HELP-blocked 7 separate),
  brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `3f1d0c0777b8f4d6af38d19f825ddb5acf5d4f79`
  (committer 2026-12-12T03:26:11Z, parent `59c38b0edfe7`, child `5cb792f6e077`,
  1 file / 332 insertions, sole path commit, sole row-grep commit, empty diff to
  HEAD, ancestor of HEAD), `git show`/`git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 wave25 landing, 02:12 wave lags
  197-212 s, winner 4.40, READY self-reference at `:328-329`, own CHECK at
  `:304-318`) — `studies/git50-wave25-landing-1212.md:1-18,28-67,99-186,203-329`
  (this repo)
- tool: 2026-12-12 — inner-layer study (git50 mirrorchain landing, commit
  `309d0ba673cb` 02:10:18Z -> LANDED 02:13:35Z rank 20/24) —
  `studies/git50-mirrorchain-landing-1212.md:1-23` (this repo), layer cited via
  subject file `:247-254`
- tool: 2026-12-12 — earlier wave25 study (git37, hub flips 01:26:49-01:27:42Z,
  tiers M/B/NIC, "7 of 17 enumerated") — `studies/git37-wave25-landing-1212.md`
  (this repo), via subject file Prior work 2 `:82-86`
- tool: 2026-12-12 — supervisor FIX commit `405c3d3` (committer
  2026-12-12T03:33:12Z; `notes_of` re-read unchanged at `burst/supervisor.py:102-105`
  at HEAD `a6574fd07902`), `git show` read 2026-12-12 (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha
  prefix-match, SEEN in window, no later FIX) — `superleader/land_gate.py:110-159`
  (this repo; last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`;
  `_note_time` newest-only) — `burst/supervisor.py:102-105`,
  `superleader/fleet_aging.py:215-238` (this repo; ageing last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave29-landing-1212.md`
  -> 58 at checker time on 2026-12-12 (60 after this section was filled; >= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git50-wave29-landing-1212.md`
  -> exit 0, no STALE line; `dated=17 oldest=2026-12-09 reference=2026-12-12`
  (checker sub-agent, 2026-12-12).
- Full suite (checker sub-agent, 2026-12-12): `python3 -m pytest -q` -> exit 0,
  `5069 passed, 4 skipped, 309 xfailed in 210.95s (0:03:30)`.
- Recomputation (checker, 2026-12-12): commit->LANDED 213 s exact for git50;
  derived filing->commit 3678 s, filing->LANDED 3891 s; endpoint lags git36
  232 s / git24 200 s; all 24 lags 200-233 s, median 230.5 s, mean 226.25 s
  (5430/24); commit span 98 s, hub span 66 s, compression -32 s identity exact;
  ranks 21/24 in both clocks (21/25 incl. git6 cluster commit) and identical
  order verified; segments first 12 at 232-233 s, middle 6 at 227-229 s, tail 6
  at 200-224 s; weighted scores 4.40/4.35/4.05/3.60/2.90 exact. One wording
  imprecision in F3's gap list was flagged and fixed before commit.
- Squash checks (checker, 2026-12-12): full sha `3f1d0c0777b8f4d6af38d19f825ddb5acf5d4f79`,
  parent `59c38b0e`, child `5cb792f6`, 1 file / 332 insertions, sole path commit,
  sole row-grep commit, `git diff 3f1d0c0777b8 HEAD -- studies/git50-wave25-landing-1212.md`
  = 0 bytes, ancestor of HEAD; no burst branch for the subject row in the clone.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-wave29-landing-1212.md`
  empty at build start; file absent at build start (above).
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing
  harness edit, 1 insertion / 1 deletion, not staged), untracked temporary
  `GATES.md` gates ledger (deleted before commit, never committed) and
  `?? studies/git50-wave29-landing-1212.md` (this file, only addition).
- READY: branch `burst/t_2612120341191072d9`, sha = the tip commit adding this file
  (verify with `git log -1 --oneline`; the sha cannot be embedded in the file it commits).

## FILES
studies/git50-wave29-landing-1212.md (new)
