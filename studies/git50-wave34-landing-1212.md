# Git50 wave34 landing, 05:14 wave: squash-verified, rank 9/16 in both clocks, lag compresses 259-168 s (-91 s = 57-148)

Study date: 2026-12-12
Seat: git50 · Subject row: t_26121204312070bcf0 (SL-GOAL study, fill22, cycle138 replacements) ·
This row: t_261212052130502363 (SL-GOAL fill16b, cycle143 replacements) · Slug: `git50-wave34-landing-1212`
Subject of the audit: the study that row landed, `studies/git50-wave32-landing-1212.md`,
as commit `6c04e9eb249d1761ec11925a5881f5550b074bc9`, hub LANDED note 05:14:28Z on 2026-12-12 (fill16b brief, git50 allocation).

Freeze times (stated, never smoothed over): this wave's allocated committer stamps run
2026-12-12T05:09:36Z-05:12:04Z (148 s, 16 allocated commits; 25 commits sit in the same
05:09:36Z-05:12:04Z squash cluster on the HEAD chain, the 9 interleaved ones named below); hub LANDED notes
run 2026-12-12T05:13:55Z-05:14:52Z allocated (57 s; the brief states 25 landed in that
window, whose extremes are the allocated first/last below); leader probe 2026-12-12T05:20:55Z found OPEN=0 at each zeroed seat (fill16b
brief). HEAD at build start is `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` at 2026-12-12T05:52:54Z
(`2026-12-12T00:52:54-05:00`). No stamp after that HEAD is used as evidence. Two clocks are kept
apart throughout: committer UTC (`git show %cI`, shown with its -05:00 offset in-tree,
converted here) vs hub-note UTC (the brief's LANDED allocations). The landed subject
file's own slug says "wave32" but its landing wave is this 05:14 wave, which the fill16b
brief labels wave34 in the allocated slug of this study; every ranking below is keyed by
timestamp and row id, not by the wave label in a filename (F4).

Scope and stand-down (Done-when 0): `studies/git50-wave34-landing-1212.md` was absent at
build start on 2026-12-12 (direct path check: No such file), and
`git log --all --oneline -- studies/git50-wave34-landing-1212.md` was empty, so no sibling
landed it first and nothing is stood down. This row changes only its one allocated file;
the worktree's `opencode.json` modification was already present before the first edit
(harness seat configuration, `git diff --stat` = 1 file, 1 insertion / 1 deletion on
2026-12-12), is not this row's work, and is not committed (precedent
`studies/git50-wave32-landing-1212.md:22-29`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist
in this checkout (read 2026-12-12: no such file under `tools/`), and no local
board-writing tool exists here, so per in-tree precedent
(`studies/git50-wave32-landing-1212.md:31-36`) the note ships inside the deliverable:

- ASKS: audit seat git50's own 05:14 landing itself — subject row
  t_26121204312070bcf0's chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if any —
  then >=5 dated sources + a ranked fleet lesson, winner first. The LANDED sha is the
  lander's own note text relayed by the brief: verify it from git yourself, do not
  assume it. Deliverable is one new file, `studies/git50-wave34-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, diff to HEAD,
  parent/child in the linear chain), then rank this land in both clocks against the
  other 15 allocated fills from the fill16b brief's allocation table, and read the lag
  as a cadence slope set by commit-cadence vs hub-cadence — extending the two-clock
  method the landed subject study itself used for the 2026-12-12T04:27 wave
  (`studies/git50-wave32-landing-1212.md:243-255`, lags there expanding 149 s -> 161 s).
  Legs no carrier stamps (SEEN, READY for this row) are reported absent, never
  interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below).
  Subject commit `6c04e9eb249d` at 2026-12-12T05:11:01Z, hub LANDED 2026-12-12T05:14:28Z
  (derived lag 207 s). Wave: 16 allocated commits 05:09:36-05:12:04Z (148 s, 25 commits in
  the same cluster including 9 interleaved ones), allocated hub notes
  05:13:55-05:14:52Z (57 s); git50 ranks 9/16 allocated in both clocks (14/25 in the
  commit cluster). Allocated lags run 168-259 s, median 207.0 s, mean 199.88 s; the
  band compresses because the hub span (57 s) is 91 s narrower than the commit span
  (148 s) — the opposite sign to the 04:27 wave's expansion. First-try is inferred only from
  the brief's FIX cohort (git15 FIX closed at `3adb381`, re-offered evidence only,
  allocated separately; git50 not named) and the single-commit grep — labelled inference, not a stamp. All deltas
  computed 2026-12-12 by stdlib datetime subtraction over `git show %cI` stamps.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the
  2026-12-12 05:14 landing layer from the 04:24 subject chain inside the landed file;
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

Did git50's wave32 study land cleanly in the 05:14 burst — same file, same tree, first
try — and what does its position in the wave (commit clock vs hub clock, and the lag
slope falling from 259 s to 168 s) say that a LANDED note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git50-wave32-landing-1212.md` (393 lines):
   STUDY note `:31-75`, two-clock method `:110-121`, evidence table `:123-220`,
   findings `:224-285`, ranked winner rule 1 at 4.40 `:295`, CHECK `:363-390`. This
   study audits that file's own landing (commit `6c04e9eb249d`, below); it does not
   re-measure the 04:24 subject chain inside it except as labelled context (F6). Its
   own recorded checks at landing (`:365-372`: brief CHECK 52, freshness exit 0 dated=17
   oldest 2026-12-09, pytest 5069 passed) are first-try corroboration, quoted not re-run.
2. `studies/git50-wave29-landing-1212.md` — the study inside the subject
   file: its landing (commit `4890b430ebe5`, 2026-12-12T04:24:35Z -> LANDED 04:27:09Z,
   rank 10/22, lag 154 s, subject file `:164-199,275-285`) is the middle layer F6 guards
   against conflating with this landing.
3. `studies/git50-wave25-landing-1212.md` and `studies/git50-mirrorchain-landing-1212.md`
   — the deeper git50 studies (commits `3f1d0c0777b8`, 2026-12-12T03:26:11Z -> LANDED
   03:29:44Z, rank 21/24, lag 213 s; and `309d0ba673cb`, 2026-12-12T02:10:18Z -> LANDED
   02:13:35Z, rank 20/24), cited via subject file F6 `:275-285`; two more layers below.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-106`); the ageing reducer still keeps only the newest
   note time (`superleader/fleet_aging.py:215` `_note_time`); `land_gate.decide`
   still requires newest READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`). The supervisor FIX that landed before this
   HEAD at 2026-12-12T03:33:12Z (commit `405c3d3`, subject file `:99-106`) touched
   other behaviour and left `notes_of` unchanged — the subject study's F2 defect
   persists at HEAD `7b37e40f2c6d` (F2).
5. `tools/study_freshness_check.py:2-8,30,65-77` — tool sources stale after 60 days,
   method after 2 years; the thresholds applied in Sources below.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git50-wave32-landing-1212.md:112-114` states), `commit_at` (committer UTC from
`git show`), `landed_at` (hub LANDED note, relayed by the fill16b brief's allocations).
SEEN/BURST/READY seconds and the READY sha for the subject row appear in no carrier read
(grep 2026-12-12: the row id occurs in-tree only in the subject file and in commit
`6c04e9eb249d`'s subject), so every leg touching them is reported absent/unmeasured.
Deltas are stdlib datetime subtractions computed 2026-12-12. Freeze: HEAD
`7b37e40f2c6d` at 2026-12-12T05:52:54Z. Tiers: M = measured in git/code this round
(2026-12-12); B = brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in
clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T05:52:54Z)

Subject row t_26121204312070bcf0 — its own landing layer (fill22 row, landed in the
05:14 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 04:31:20Z | derived | id `t_26121204312070bcf0` (`261212043120` digits); convention per Prior work, subject file `:112-114` |
| 2 | Claim / SEEN / BURST / mirror notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file + commit `6c04e9eb249d` subject |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); subject file `:389-390` predicts branch `burst/t_26121204312070bcf0` with sha = "the tip commit adding this file" — self-referential, not a READY stamp; no such branch in `git branch -a` at replay 2026-12-12 (checked, empty) | hub note | subject file `:389-390`; gate form `superleader/land_gate.py:110-159` |
| 4 | Commit `6c04e9eb249d1761ec11925a5881f5550b074bc9`, msg `SL-GOAL study git50-wave32-landing-1212 [fill22] (burst agent git50, row t_26121204312070bcf0)` | 05:11:01Z | committer (M) | `git show 6c04e9eb249d` 2026-12-12 (`2026-12-12T00:11:01-05:00`) |
| 5 | LANDED note, done_at 05:14:28Z (burst_lander text relayed by brief) | 05:14:28Z | hub note (B) | fill16b brief, git50 allocation |
| 6 | Leader probe: OPEN=0 at seat git50 | 05:20:55Z | hub probe (B) | fill16b brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 6c04e9eb249d` | 1 file, 393 insertions: `studies/git50-wave32-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `6c04e9e` (2026-12-12T05:11:01Z) |
| `git log --all --grep=t_26121204312070bcf0` | exactly one commit: `6c04e9e` |
| `git diff 6c04e9eb249d HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD `7b37e40f2c6d` | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `378c0a9e5a27` (git47 wave31, commit 05:10:58Z); child `b3991b916746` (git5 wave33, commit 05:11:10Z) — a link in one linear chain; the child is an interleaved cluster commit, not one of the 16 allocated below |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (04:31:20Z) -> commit (05:11:01Z) | 2381 s (39m41s) | derived->commit | measured, labelled derived (row 1) |
| commit -> LANDED (05:14:28Z) | **207 s (3m27s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED | 2588 s (43m08s) | derived->note | measured, labelled derived |

Wave position (25 landed brief-stated; 16 allocated hub seconds read, and the other 9
commits in the same HEAD-chain cluster are interleaved — git3-wave33 `ee878194aab1` at
05:10:23Z, git11 SL-PLAN round 31 (areas G H) `33b6915e33e5` at 05:10:28Z, git6-wave33
`09fc1e449cd9` at 05:10:32Z, git1-wave33 `6cc55768cf68` at 05:10:48Z, git2-wave33
`7943344d742e` at 05:10:55Z, git5-wave33 `b3991b916746` at 05:11:10Z, git8 SL-PLAN
round 31 (areas A B) `c40b384dff86` at 05:11:36Z, git10 SL-PLAN round 31 (areas E F)
`eb4fa29ccaf1` at 05:11:48Z, git7 SL-PLAN round 31 (areas I) `e205d1974857` at
05:11:57Z — with no allocated hub seconds in the brief, so their hub
ranks are not claimed):

| Fact | Value |
|---|---|
| First lander (allocated) | git43 `7d7ea9b3ccab`: commit 05:09:36Z -> LANDED 05:13:55Z (lag 259 s) |
| Git50 | commit rank **9/16 allocated** (**14/25** incl. the 9 interleaved cluster commits, 5 of them before it) at 05:11:01Z; hub rank **9/16 allocated** at 05:14:28Z; 85 s after first allocated commit, 33 s after first hub note, 24 s before last allocated hub note, 63 s before last allocated commit |
| Last lander (allocated) | git49 `4f6b3fa42f82`: commit 05:12:04Z -> LANDED 05:14:52Z (lag 168 s) |
| Commit span / hub span | 148 s (05:09:36Z-05:12:04Z, 16 allocated and 25 in cluster) / 57 s (05:13:55Z-05:14:52Z, allocated; brief window 57 s for all 25) |
| Hub order vs commit order (allocated 16) | identical sequence (git43, git44, git14, git48, git42, git16, git46, git47, **git50**, git37, git36, git38, git45, git33, git41, git49) |
| Allocated lags (n=16) | 168-259 s, median 207.0 s, mean 199.88 s (3198/16); git50's 207 s equals the median exactly and closes the flat 207-210 s plateau at ranks 2-9, not an outlier |
| Lag slope (cadence regimes) | lags fall 259 s -> 168 s across the wave (steps -49,-2,0,0,0,-1,0,0,-13,-1,+1,-16,-3,-1,-6); the first step alone is -49 s (commit gap 60 s vs hub gap 11 s), with -13 s at git37 (17 s vs 4 s) and -16 s at git45 (20 s vs 4 s) — every later hub gap is far narrower than its commit gap |
| The compression | last lag - first lag = 168 - 259 = -91 s = hub span (57 s) - commit span (148 s), exactly; git50's own step from git47 is 0 s = hub gap 3 s - commit gap 3 s |

Allocated wave table (commit UTC tier M from `git show`, hub tier B from the brief;
lag derived M+B, computed 2026-12-12; git50 bold):

| # alloc | Seat | Commit (UTC) | Hub LANDED (B) | Lag (s) |
|---|---|---|---|---|
| 1 | git43 `7d7ea9b3ccab` | 05:09:36Z | 05:13:55Z | 259 |
| 2 | git44 `263e872a08df` | 05:10:36Z | 05:14:06Z | 210 |
| 3 | git14 `c51e579aaf9f` | 05:10:41Z | 05:14:09Z | 208 |
| 4 | git48 `34d25e5f732e` | 05:10:43Z | 05:14:11Z | 208 |
| 5 | git42 `18b72065c127` | 05:10:45Z | 05:14:13Z | 208 |
| 6 | git16 `11a0f534c10b` | 05:10:50Z | 05:14:18Z | 208 |
| 7 | git46 `a12b573f281b` | 05:10:53Z | 05:14:20Z | 207 |
| 8 | git47 `378c0a9e5a27` | 05:10:58Z | 05:14:25Z | 207 |
| 9 | **git50 `6c04e9eb249d`** | **05:11:01Z** | **05:14:28Z** | **207** |
| 10 | git37 `61459a3c7d16` | 05:11:18Z | 05:14:32Z | 194 |
| 11 | git36 `fee45e206523` | 05:11:21Z | 05:14:34Z | 193 |
| 12 | git38 `cb972cfde3cf` | 05:11:23Z | 05:14:37Z | 194 |
| 13 | git45 `f9b5843a3620` | 05:11:43Z | 05:14:41Z | 178 |
| 14 | git33 `060ee118768b` | 05:11:51Z | 05:14:46Z | 175 |
| 15 | git41 `1c48d82adb93` | 05:11:54Z | 05:14:48Z | 174 |
| 16 | git49 `4f6b3fa42f82` | 05:12:04Z | 05:14:52Z | 168 |

First-try verdict: **first-try as relayed, labelled inference.** The fill16b brief
allocates the git15 row separately (re-offered todo at 05:13:35Z with its pause ask
standing; FIX closed on fleet main `3adb381` — evidence only) and the HELP-blocked
rows separately (7 still blocked; git41's blocked row is separate from its landed row
above); git50 is not named as a FIX seat for this landed row, and the single-commit
grep above shows no second attempt commit for row `t_26121204312070bcf0`. The subject
file's own CHECK section (`:365-372`) records its brief CHECK at 52, freshness exit 0,
and pytest 5069 passed at its landing. No FIX note and no brief-404/mirror-lag note for
this row is relayed in the brief or in the tree — and this fill16b brief itself was
readable, so no mirror wait arose here. That is absence-of-FIX evidence, weaker than a
stamped READY — which is precisely the measurement gap F2 records. (Seat git41 landed
a row here while a separate git41 row stays blocked, per the brief — tier B context.)

Other open rows at this freeze (brief tier B, cited as state, not measured): 35 READY
rows still await verdicts at freeze (fill16b brief, Other open rows); git15 row:
re-offered todo by site at 05:13:35Z (pause ask stands), FIX closed (main `3adb381`) —
evidence only; HELP-blocked 7 still blocked, separate from the landed rows above.

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 393 insertions, one
commit ever to touch the path, empty diff landed->HEAD, message naming this row,
ancestor of HEAD, parent the git47 land 3 s earlier and child the git5-wave33 land
9 s later (evidence table). The brief's LANDED done_at 05:14:28Z pairs with full commit
`6c04e9eb249d1761ec11925a5881f5550b074bc9` by row id in the commit subject — the
lander note text and the tree agree at every checkable point.

F2. **READY->LANDED latency is still unmeasurable for git50 — one more landing, same
gap.** The earlier git50 chains audited in the subject file (its F2) and now the
subject file's own 05:11 landing all lack SEEN/READY seconds in every carrier read.
The instrument defect is unchanged at this HEAD, including after the 03:33:12Z
supervisor FIX (Prior work 4: `notes_of` drops `at` at `burst/supervisor.py:102-106`,
`_note_time` keeps newest only at `superleader/fleet_aging.py:215`). The subject
file's own READY line (`:389-390`, "sha = the tip commit adding this file") is
fulfilled literally by the commit on main but proves nothing about what the READY
named before squash — the burst branch is gone from the clone (checked 2026-12-12,
empty). What is measurable is the bound commit->LANDED = 207 s and, labelled derived,
filing->LANDED = 2588 s. Any READY->LANDED figure for this row would be invented.

F3. **The lag band compresses this wave; last git50-audited wave it expanded — sign is
cadence, not seat.** In the 04:27 wave audited by the subject file, lags rose
149 s -> 161 s because the hub span (54 s) exceeded the commit span (42 s) by 12 s.
Here lags fall 259 s -> 168 s because the commit span (148 s) exceeds the hub span
(57 s) by 91 s: last-minus-first lag = -91 s = 57 - 148, exactly. Interpretation,
labelled as such: committer stamps are the lander's squash times in queue order and
hub flips follow at a steadier cadence (allocated hub gaps 2-11 s vs commit gaps
2-60 s), so every commit gap wider than its hub gap subtracts its difference from
the lag of everything after it — the -49 s first step (60 s commit gap vs 11 s hub
gap between git43 and git44) does most of the work alone. Git50's 207 s (step 0 s
from git47: hub gap 3 s minus commit gap 3 s) closes the flat 207-210 s plateau at
ranks 2-9 and happens to equal the wave median (207.0 s) exactly; that equality is a
plateau coincidence, not a typicality certificate — the same median would misstate
the first seat by 52 s and the last by 39 s. Segment the slope, never assume its sign
carries over: the three waves this seat has now audited run -32 s (03:29), +12 s
(04:27), -91 s (05:14).

F4. **Filename wave labels do not name the landing wave at all here.** The 16
allocated subjects landed studies whose slugs variously say wave31 (git14, git16,
git33, git36, git37, git41, git42, git47, git48) and wave32 (git38, git43, git44,
git45, git46, git49, git50) — yet all 16 committed and flipped in the single
05:09:36Z-05:14:52Z window this study calls the 05:14 wave (fill16b brief's wave34),
and the 9 interleaved cluster commits are wave33 studies and SL-PLAN round-31 rows.
Pairing or counting by the "waveNN" in a slug would split one landing wave into
phantom waves and merge each with earlier waves of the same label (the subject
file's F4 collision, again). Pair by row id + timestamp window (F1's method); cite ranks as allocated-n of cluster-N
(here 9/16 allocated, 14/25 commit-cluster; the 9 interleaved cluster commits have
no allocated hub seconds, so no 9/25 hub rank is claimed).

F5. **Order is preserved through the compression; both clocks agree on git50.** Hub
order equals commit order for all 16 allocated seats (evidence table), and git50 is
9/16 allocated in both clocks (14/25 in the full commit cluster, 5 interleaved
commits before it and 4 after it in commit order). The 91 s of lag compression moved
no seat across a neighbour: a slope in translation is not a reordering. A seat whose
hub rank diverged from its commit rank would be the per-row signal; none does here.

F6. **Third-order audit trap: the subject file's subject is not this subject, twice
over.** Inside the landed wave32 file, the audited landing is row
`t_2612120341191072d9` (commit `4890b430ebe5`, 04:24:35Z -> LANDED 04:27:09Z, rank
10/22 in *that* wave, subject file `:164-199,275-285`); inside that wave29 file, the
audited landing is row `t_2612120224533e7ef4` (commit `3f1d0c0777b8`, 03:26:11Z ->
LANDED 03:29:44Z, rank 21/24). This study's subject is the wave32 file's own landing
(row `t_26121204312070bcf0`, commit `6c04e9eb249d`, 05:11:01Z -> 05:14:28Z, rank 9/16
here). Carrying "10/22", lag 154 s, or sha `4890b430ebe5` over from the layer below
would misdate this landing by 47m19s (04:27:09Z -> 05:14:28Z) and a full wave: the
layer-conflation the subject file warns against at its `:275-285`, one level up.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, Prior work 1 `:289-291`, so scores
stay comparable across waves; they sum to 0.95 as inherited): latency cut 0.35,
cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha before counting it, and read its lag as a cadence slope whose sign you measure, never inherit**: stat (one file), sole path commit, diff landed->HEAD empty, parent/child chain, message names the row; then rank in both clocks and report the lag trend with its span identity (here compressing 259 s -> 168 s, -91 s = 57 s hub span - 148 s commit span), instead of reporting one wave median (207.0 s, which here coincides with git50's plateau lag only by accident) or assuming last wave's +12 s expansion (F1, F3, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:102-106`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — still unshipped at this HEAD even after the 03:33:12Z supervisor FIX; it is what makes READY->LANDED measurable instead of absent for every git50 landing audited so far (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Key waves by timestamp window, never by slug label**: allocations and slugs should carry the hub window (e.g. `wave34-0514`) because this one landing wave contains wave31-, wave32- and wave33-labelled subjects plus SL-PLAN rows, and "wave31"/"wave32" already denote earlier waves in-tree; pairing is by row id + window, ranks stated as allocated-n of cluster-N (F4, F6) | 3 | 5 | 5 | 5 | **4.05** |
| 4 | **Slope-aware lag alarm**: flag a land only against its local cadence segment (here git50's 207 s against the 207-210 s plateau at ranks 2-9, not the wave-wide 168-259 s), and flag the compression itself (commit span 148 s vs hub span 57 s = -91 s, driven by one 60 s commit gap) for a lander-queue look before counting the wave clean (F3, F5) | 3 | 4 | 4 | 5 | **3.60** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable
from the tree alone today: six git checks (evidence table) converted the lander's
relayed done_at into a verified land, placed it 9/16 in both clocks, and showed
its 207 s lag is ordinary plateau drift on a compressing slope (hub span minus
commit span = -91 s across the wave, the mirror image of the 04:27 wave's +12 s),
while a single wave median would hide both the -49 s first step and the segment
breaks at git37/git45. Rule 2 remains the standing fix for F2. Rule 3 is ranked above
rule 4 because slug labels mislead counting even when every sha verifies — this wave
mixes wave31, wave32 and wave33 subjects under one 05:14 window.

First executable builder step (rule 1, as its own row — not this row, which may
touch only its one studies file): add `tests/test_git50_wave34_landing_1212.py`
encoding this wave's 16 allocated sha->hub-time pairs (git43 `7d7ea9b3ccab`
05:13:55Z .. git49 `4f6b3fa42f82` 05:14:52Z, git50 `6c04e9eb249d` 05:14:28Z) and
asserting, via git plumbing only: each sha resolves with the named row in its
message; each touches exactly its allocated file; git50's commit `6c04e9eb249d` is
parented by `378c0a9e5a27` and childed by `b3991b916746`; ranks are 9/16 in both
clocks (14/25 commit-cluster); lags run 259 s -> 168 s with git50 at 207 s and the
compression identity holds (57 s hub span - 148 s commit span = -91 s).
Red first (fixture sha perturbed must fail), then green on the real pairs. Check:
`python3 -m pytest tests/test_git50_wave34_landing_1212.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are
within 60 days of the reference date; method-class within 2 years; proven calendar
arithmetic (datetime subtraction) is named here and not counted.

- tool: 2026-12-12 — fill16b brief, this row t_261212052130502363 (git50 allocation:
  subject row t_26121204312070bcf0 done 05:14:28Z; wave hub window
  05:13:55-05:14:52Z, 25 landed, 16 allocated with git43 first `t_26121204311184d765`
  05:13:55Z and git49 last `t_26121204311917fb7d` 05:14:52Z; probe OPEN=0 at 05:20:55Z;
  35 READY awaiting verdicts; git15 re-offered 05:13:35Z, FIX `3adb381` closed,
  evidence only; HELP-blocked 7 separate), brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `6c04e9eb249d1761ec11925a5881f5550b074bc9`
  (committer 2026-12-12T05:11:01Z, parent `378c0a9e5a27`, child `b3991b916746`,
  1 file / 393 insertions, sole path commit, sole row-grep commit, empty diff to
  HEAD, ancestor of HEAD), `git show`/`git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 wave32 landing, 04:27 wave lags
  149-161 s expanding, winner 4.40, READY self-reference at `:389-390`, own CHECK
  at `:365-372`) — `studies/git50-wave32-landing-1212.md:1-18,123-220,224-390`
  (this repo)
- tool: 2026-12-12 — inner-layer study (git50 wave29 landing, commit
  `4890b430ebe5` 04:24:35Z -> LANDED 04:27:09Z rank 10/22 lag 154 s) —
  `studies/git50-wave29-landing-1212.md` (this repo), layer cited via subject file
  F6 `:275-285`
- tool: 2026-12-12 — deeper-layer studies (git50 wave25 landing, commit
  `3f1d0c0777b8` 03:26:11Z -> LANDED 03:29:44Z rank 21/24 lag 213 s; git50
  mirrorchain landing, commit `309d0ba673cb` 02:10:18Z -> LANDED 02:13:35Z rank
  20/24) — `studies/git50-wave25-landing-1212.md`,
  `studies/git50-mirrorchain-landing-1212.md` (this repo), layers cited via subject
  file `:275-285`
- tool: 2026-12-12 — supervisor FIX commit `405c3d3` (committer
  2026-12-12T03:33:12Z; `notes_of` re-read unchanged at `burst/supervisor.py:102-106`
  at HEAD `7b37e40f2c6d`), `git show` read 2026-12-12 (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha
  prefix-match, SEEN in window, no later FIX) — `superleader/land_gate.py:110-159`
  (this repo; last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`;
  `_note_time` newest-only) — `burst/supervisor.py:102-106`,
  `superleader/fleet_aging.py:215` (this repo; ageing last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo; last commit 2026-12-10)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave34-landing-1212.md`
  -> 54 at checker time on 2026-12-12 (more after this section was filled;
  >= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git50-wave34-landing-1212.md`
  -> exit 0, no STALE line; `dated=18 oldest=2026-12-09 reference=2026-12-12`
  (checker sub-agent, 2026-12-12).
- Full suite (checker sub-agent, 2026-12-12): `python3 -m pytest -q` -> exit 0,
  `5069 passed, 4 skipped, 309 xfailed in 235.00s (0:03:55)`.
- Recomputation (checker, 2026-12-12): commit->LANDED 207 s exact for git50;
  derived filing->commit 2381 s, filing->LANDED 2588 s; endpoint lags git43
  259 s / git49 168 s; all 16 lags 168-259 s, median 207.0 s, mean 199.88 s
  (3198/16); commit span 148 s, hub span 57 s, compression -91 s identity exact;
  ranks 9/16 in both clocks (14/25 commit-cluster), identical order and
  lag steps verified; weighted scores 4.40/4.35/4.05/3.60/2.90 exact.
- Squash checks (checker, 2026-12-12): full sha `6c04e9eb249d1761ec11925a5881f5550b074bc9`,
  parent `378c0a9e5a27`, child `b3991b916746`, 1 file / 393 insertions, sole path
  commit, sole row-grep commit, `git diff 6c04e9eb249d HEAD -- studies/git50-wave32-landing-1212.md`
  = 0 bytes, ancestor of HEAD; no burst branch for the subject row in the clone.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-wave34-landing-1212.md`
  empty at build start; file absent at build start (above).
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing
  harness edit, 1 insertion / 1 deletion, not staged), untracked temporary
  `GATES.md` gates ledger (deleted before commit, never committed) and
  `?? studies/git50-wave34-landing-1212.md` (this file, only addition).
- READY: branch `burst/t_261212052130502363`, sha = the tip commit adding this file
  (verify with `git log -1 --oneline`; the sha cannot be embedded in the file it commits).

## FILES
studies/git50-wave34-landing-1212.md (new)
