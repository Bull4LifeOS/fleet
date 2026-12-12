# Git37 wave175 landing, 11:42Z wave: squash-verified mid-chain link, 11/23 in both clocks, lag 194 s at the exact wave median, two filing cohorts inside one window

Study date: 2026-12-12
Seat: git37 · Subject row: t_26121210342926f3bf (SL-GOAL study, fill38 cycle168 replacements) ·
This row: t_261212114926a6dbc1 (SL-GOAL fill23, cycle175 replacements) · Slug: `git37-wave175-landing-1212`
Subject of the audit: the study that row landed, `studies/git37-pool-health-subagent-fanout-1212.md`,
as commit `bb9b4d0e9a63e94bf579c9eb597797554f1cb72d`, hub LANDED note 2026-12-12T11:43:35Z
(fill23 brief, git37 allocation).

Freeze times (stated, never smoothed over): this wave's 23 allocated committer stamps run
2026-12-12T11:39:53Z-11:40:53Z (60 s, measured this session); the 23 allocated hub LANDED notes
run 2026-12-12T11:42:44Z-11:44:47Z (123 s; the brief states 25 rows landed in the
2026-12-12T11:42:44Z-11:44:47Z window, 23 of them allocated to fill23 study seats); the leader
probe 2026-12-12T11:46:38Z found OPEN=0 at each fill23 seat (all tier B, fill23 brief). Freeze
HEAD at build start is the tip of `burst/t_261212114926a6dbc1` on 2026-12-12,
`a963a122f71fda5170671d0d5bd1a6746c87bc08` (committer 2026-12-12T13:41:37Z, tier M); no stamp
after that HEAD is used. Two clocks are kept apart throughout: committer UTC (`git show %cI`)
vs hub-note UTC (the brief's LANDED allocations). Every ranking below is keyed by timestamp and
row id, never by the wave label in a filename (F4).

Scope and stand-down (Done-when 0): `studies/git37-wave175-landing-1212.md` was absent at build
start on 2026-12-12 (direct path check), and `git log --all --oneline -- studies/git37-
wave175-landing-1212.md` was empty, so no sibling landed it first and nothing is stood down. This
row changes only its one allocated file; the worktree's `opencode.json` modification was already
present before the first edit (harness seat configuration), is not this row's work, and is not
committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`), and no local
board-writing tool exists here, so per in-tree precedent
(`studies/git37-wave39-landing-1212.md:10`) the note ships inside the deliverable:

- ASKS: audit seat git37's own wave175 landing itself — subject row
  t_26121210342926f3bf's chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds — then >=5 dated sources + a ranked fleet
  lesson, winner first. The LANDED sha is the lander's own note text relayed by the brief;
  verify it from git yourself, do not assume it. Deliverable is one new file,
  `studies/git37-wave175-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, sole row-grep commit, diff to
  HEAD, parent/child in the linear chain), then rank this land in three orders — row-id decode
  (tier D), committer (M), hub note (B) — against the other 22 allocated fills from the fill23
  brief's allocation table, and read the lag as a slope set by commit-cadence vs hub-cadence,
  extending the two-clock method the wave39 study refused to use for want of a landed commit
  (`studies/git37-wave39-landing-1212.md:27-35,79-81`) and the same-wave sibling
  (`studies/git50-wave175-landing-1212.md:114-166`) runs with one. Legs with no carrier stamps
  (claim/SEEN, READY for this row) are reported absent, never interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below). Subject
  commit `bb9b4d0e9a63` at 2026-12-12T11:40:21Z (measured, tier M), hub LANDED
  2026-12-12T11:43:35Z (tier B, derived lag 194 s). Wave: 23 allocated commits
  2026-12-12T11:39:53Z-11:40:53Z (measured this session), allocated hub notes
  2026-12-12T11:42:44Z-11:44:47Z (tier B); git37 ranks 11/23 allocated in the commit clock and
  11/23 in the hub clock. Allocated lags run 171-234 s, median 194 s, mean 201.61 s (computed
  2026-12-12, stdlib datetime subtraction over measured committer stamps and brief hub notes).
  First-try is inferred only from the brief's FIX cohort (git15 FIX round-1 in flight; git37 not
  named) and the single-commit grep — labelled inference, not a stamp.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the 2026-12-12
  11:40 landing layer from the 10:34 derived filing inside the row id; (2) verify squash
  equivalence (stat/path-history/row-grep/diff/parent-child/ancestor); (3) compute
  commit->LANDED per allocated seat, wave spans, ranks in the three orders, the lag slope by
  cadence regime, and the filing-cohort split inside one landing window; (4) report
  READY->LANDED honestly (no READY second exists in any carrier); (5) rank fleet lessons scored
  on latency cut, cost/risk, measurability and board load, weights stated first; (6) checker
  sub-agent runs the brief CHECK, the freshness tool and the full pytest, and its output is
  pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times stated; >=5
  dated sources inside thresholds (freshness tool exits 0); ranked conclusion, winner first;
  `git status` shows only this one studies file added by this row; full
  `python3 -m pytest -q` green with its last line on the RESULT line. Stand-down checked above.

## Question

Did git37's sub-agent fan-out study land cleanly in the 11:42 burst — same file, same tree, first
try — and what does its position in the wave (11/23 in both clocks, lag 194 s sitting exactly at
the wave median, mid-chain between git36 and git1, filed 10:34:29Z inside a window that also
carries a 09:54Z filing cohort) say that a LANDED note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git37-pool-health-subagent-fanout-1212.md` (116
   lines): metadata `:3` (row t_26121210342926f3bf, fill38 cycle168 replacements, topic
   sub-agent fan-out), STUDY note `:9-13`, freeze list `:21-26`, tier legend `:31`, evidence
   table `:33-44`, CHECK `:98-110`, row handoff `:112-116`. This study audits that file's own
   landing (commit `bb9b4d0e9a63`, below); it does not re-measure the cycle168 subject chain
   inside it except as labelled context (F6).
2. `studies/git37-wave39-landing-1212.md` (git37, 07:14 wave): the tiered evidence-table form,
   the enumerated-denominator discipline and the latency refusal reused here (`:10, :23, :27-35,
   :47, :79-93`). There, no landed commit existed in the clone for any of the 17 subject rows, so
   squash identity was NIC; this wave's git37 commit does exist and every one of those legs
   becomes measurable (F1) — the contrast is the point of this study.
3. `studies/git50-wave175-landing-1212.md` (same 11:42 wave, sibling audit): the two-clock
   method, the allocated-n-of-cluster-N rank discipline and the wave-table form reused here
   (`:114-166, :189-198, :257-288`), including its recorded instrument defect.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-105`); the ageing reducer still keeps only the newest note time
   (`superleader/fleet_aging.py:215`); `land_gate.decide` still requires newest READY + sha
   prefix-match + SEEN in window + no later FIX (`superleader/land_gate.py:110-159`). The
   instrument defect is unchanged at this HEAD.
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days, method after 2
   years; the thresholds applied in Sources below.
6. fill23 brief (this row t_261212114926a6dbc1): allocations, done_at stamps, probe OPEN=0 at
   11:46:38Z, 8 READY rows awaiting verdicts, 7 HELP-blocked, scoped landed >=793, read
   2026-12-12.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git37-wave39-landing-1212.md:29` states), `commit_at` (committer UTC from `git show`),
`landed_at` (hub LANDED note, relayed by the fill23 brief's allocations). Claim/SEEN/READY
seconds and the READY sha for the subject row appear in no carrier read (grep 2026-12-12: the
row id occurs in-tree only in the landed subject file, in commit `bb9b4d0e9a63`'s message, and
in the sibling `studies/git29-wave175-landing-1212.md` audit table — none carries a READY second
or sha; the subject file defers them to the row at `:116`), so every leg touching them is
reported absent/unmeasured. Deltas are stdlib datetime subtractions computed 2026-12-12. Freeze:
HEAD `a963a122f71f` of `burst/t_261212114926a6dbc1`. Tiers: M = measured in git/code this round;
B = brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id decode (filing floor
only); NIC = not in clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12)

Subject row t_26121210342926f3bf — its own landing layer (fill38 row, landed in the 11:42 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 10:34:29Z | derived (D) | id `t_26121210342926f3bf` (`261212103429` digits); convention per Prior work 2 |
| 2 | Claim / SEEN notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file, commit `bb9b4d0e9a63` message, sibling `studies/git29-wave175-landing-1212.md` table |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); subject file `:116` defers branch/sha + CHECK output to the row's READY note | hub note | subject file `:112-116`; gate form `superleader/land_gate.py:43-47,110-159` |
| 4 | Commit `bb9b4d0e9a63e94bf579c9eb597797554f1cb72d`, msg `SL-GOAL study git37-pool-health-1212 [fill38] (burst agent git37, row t_26121210342926f3bf)` | 11:40:21Z | committer (M) | `git show bb9b4d0e9a63` 2026-12-12 (`2026-12-12T06:40:21-05:00`) |
| 5 | LANDED note, done_at 11:43:35Z (burst_lander text relayed by brief) | 11:43:35Z | hub note (B) | fill23 brief, git37 allocation |
| 6 | Leader probe: OPEN=0 at seat git37 | 11:46:38Z | hub probe (B) | fill23 brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat bb9b4d0e9a63` | 1 file, 116 insertions: `studies/git37-pool-health-subagent-fanout-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `bb9b4d0` (2026-12-12T11:40:21Z) |
| `git log --all --grep=t_26121210342926f3bf` | exactly one commit: `bb9b4d0` |
| `git diff bb9b4d0e9a63 HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `8e8175f253779c87000a2db107bf7e4ee221e320` (git36, commit 11:40:18Z); child `85233ca6e80b0ed77aa77b66a43968544b2762b6` (git1 SL-A row, commit 11:40:23Z) — a mid-chain link in one linear chain; the next allocated seat after git37 in both clocks is git44 `7ee7c8c19d1e` (commit 11:40:26Z) |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (10:34:29Z) -> commit (11:40:21Z) | 3872 s (1h04m32s) | derived->commit | measured, filing leg labelled derived (row 1) |
| commit -> LANDED (11:43:35Z) | **194 s (3m14s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED (11:43:35Z) | 4146 s (1h09m06s) | derived->note | measured, labelled derived |
| LANDED -> probe OPEN=0 (11:46:38Z) | 183 s (3m03s) | note->probe (B+B) | measured, tiers labelled |
| commit -> probe OPEN=0 (11:46:38Z) | 377 s (6m17s) | commit->probe (M+B) | measured, tiers labelled |

Wave position (25 landed brief-stated; 23 allocated hub seconds read here; the brief's remaining
2 of 25 are not among the seats allocated to this fill23 wave's study rows):

| Fact | Value |
|---|---|
| First lander (allocated) | git19 `fb4eee3139a1`: commit 11:39:53Z -> LANDED 11:42:44Z (lag 171 s) |
| Git37 | decode order **11/20** in the 10:34 filing cohort (10:34:29Z, 1 s after git36's 10:34:28Z); commit rank **11/23 allocated** at 11:40:21Z; hub rank **11/23 allocated** at 11:43:35Z; 28 s after first allocated commit, 51 s after first hub note, 72 s before last allocated hub note, 72 s before brief window end |
| Last lander (allocated) | git7 `b4ff8933ad0b`: commit 11:40:53Z -> LANDED 11:44:47Z (lag 234 s) |
| Commit span / hub span | 60 s (11:39:53-11:40:53Z, 23 allocated) / 123 s (11:42:44-11:44:47Z, allocated) |
| Hub order vs commit order (allocated 23) | identical sequence (git19, git29, git35, git33, git31, git27, git46, git34, git32, git36, **git37**, git44, git10, git50, git41, git48, git49, git47, git40, git45, git8, git5, git7) |
| Allocated lags (n=23) | 171-234 s, median 194 s, mean 201.61 s; git37's 194 s **equals the median exactly** and is the 9th smallest of 23 sorted lags — not an outlier, not tail |
| Lag slope (cadence regimes) | first 7 (git19..git46): lags 171-191 s, commit span 17 s vs hub span 37 s; middle 9 (git34..git40): lags 193-221 s; tail 7 (git45..git7): lags 223-234 s as commit gaps hold at 2 s while hub gaps widen to 4-7 s |
| The compression | last lag - first lag = 234 - 171 = 63 s = hub span (123 s) - commit span (60 s), exactly; git37's own steps are **0 s** on both sides (commit gap 3 s = hub gap 3 s from git36; commit gap 5 s = hub gap 5 s to git44) |
| Filing cohorts inside this one landing window | 20 of 23 allocated row ids decode to 2026-12-12T10:33:49Z-10:34:51Z (63 s, the fill38 cycle168 cohort); git7 (09:54:46Z), git8 (09:54:57Z) and git10 (09:54:57Z) decode 39-40 min earlier, and their landed commits are not pool-health studies at all (git7 `SL-X I-s07`, git8/git10 `SL-PLAN round 35`) — tier D |

Allocated wave table (commit UTC tier M measured this session from `git show`; hub tier B from
the brief; lag derived M+B, computed 2026-12-12; git37 bold):

| # alloc | Seat | Commit (UTC) | Hub LANDED (B) | Lag (s) |
|---|---|---|---|---|
| 1 | git19 `fb4eee3139a1` | 11:39:53Z | 11:42:44Z | 171 |
| 2 | git29 `563d3447dc77` | 11:39:57Z | 11:42:56Z | 179 |
| 3 | git35 `bbb03bbd9a87` | 11:40:00Z | 11:43:08Z | 188 |
| 4 | git33 `e3671d005690` | 11:40:02Z | 11:43:13Z | 191 |
| 5 | git31 `b11351c5f343` | 11:40:05Z | 11:43:16Z | 191 |
| 6 | git27 `c7b63a872445` | 11:40:08Z | 11:43:19Z | 191 |
| 7 | git46 `d19855632221` | 11:40:10Z | 11:43:21Z | 191 |
| 8 | git34 `361a670c56fd` | 11:40:13Z | 11:43:27Z | 194 |
| 9 | git32 `5997e6f1dc8c` | 11:40:16Z | 11:43:29Z | 193 |
| 10 | git36 `8e8175f25377` | 11:40:18Z | 11:43:32Z | 194 |
| 11 | **git37 `bb9b4d0e9a63`** | **11:40:21Z** | **11:43:35Z** | **194** |
| 12 | git44 `7ee7c8c19d1e` | 11:40:26Z | 11:43:40Z | 194 |
| 13 | git10 `8dc8eba2e66c` | 11:40:29Z | 11:43:43Z | 194 |
| 14 | git50 `689f1cb67246` | 11:40:31Z | 11:43:46Z | 195 |
| 15 | git41 `5b4843cfd5df` | 11:40:33Z | 11:43:56Z | 203 |
| 16 | git48 `c288282b85d8` | 11:40:35Z | 11:44:02Z | 207 |
| 17 | git49 `b5d627e9c580` | 11:40:38Z | 11:44:13Z | 215 |
| 18 | git47 `1c1b3e5f5136` | 11:40:40Z | 11:44:17Z | 217 |
| 19 | git40 `7886534505b8` | 11:40:42Z | 11:44:23Z | 221 |
| 20 | git45 `94a6ff230d8c` | 11:40:44Z | 11:44:27Z | 223 |
| 21 | git8 `efa3b22d84ac` | 11:40:48Z | 11:44:34Z | 226 |
| 22 | git5 `5e5ec3311ba4` | 11:40:51Z | 11:44:42Z | 231 |
| 23 | git7 `b4ff8933ad0b` | 11:40:53Z | 11:44:47Z | 234 |

First-try verdict: **first-try as relayed, labelled inference.** The fill23 brief allocates the
git15 FIX/supervisor patch separately (FIX round-1 in flight, 11:39:51Z, files outside FILES)
and the separate HELP-blocked rows separately; git37 is not named as a FIX seat for this landed
row, and the single-commit grep above shows no second attempt commit for row
`t_26121210342926f3bf`. The landed subject file's own CHECK section (`:98-110`) records the
brief CHECK and freshness commands (its outputs pasted on the row, `:116`). No FIX note for this
row is relayed in the brief. That is absence-of-FIX evidence, weaker than a stamped READY —
which is precisely the measurement gap F2 records. (Seats git29/git41 have separate blocked
rows per the brief — tier B context; git37 has none.)

Other open rows at this freeze (brief tier B, cited as state, not measured): 8 READY rows still
await verdicts (git2/git3/git6/git9/git11/git39/git42/git43) at probe 11:46:38Z; fill16 rows
claimed-stuck on a brief-404 mirror lag (wait for BRIEF-MIRROR, not rebuilt here); git15
FIX round-1 in flight (11:39:51Z, files outside FILES) — evidence only; 7 HELP-blocked rows
still blocked, separate from the landed rows above; scoped landed >=793.

## Findings

F1. **Squash equivalence: verified, not assumed — the leg that was NIC last wave.** One file,
116 insertions, one commit ever to touch the path, one row-grep commit, empty diff landed->HEAD,
message naming this row, ancestor of HEAD, parent the git36 land 3 s earlier and child the git1
SL-A land 2 s later (evidence table). The brief's LANDED done_at 11:43:35Z pairs with full
`bb9b4d0e9a63e94bf579c9eb597797554f1cb72d` by row id in the commit subject — the lander note
text and the tree agree at every checkable point. Where `studies/git37-wave39-landing-1212.md:27`
recorded "no landed commit exists in this clone" for all 17 subject rows, this wave's clone
carries the commit, so parent linkage, blob equality and committer stamp are all measurable
here.

F2. **READY->LANDED latency is still unmeasurable for git37 — the instrument defect is
unchanged.** No carrier read carries a READY second or sha for row `t_26121210342926f3bf`: the
brief relays LANDED only; grep finds the row id only in the subject file, the landing commit
message and the git29 sibling table; the subject file defers branch/sha + CHECK output to the
row's READY note (`:116`). The defect is unchanged at this HEAD (`notes_of` drops `at` at
`burst/supervisor.py:103`, `_note_time` keeps newest only at `superleader/fleet_aging.py:215`).
What is measurable is the bound commit->LANDED = 194 s and, labelled derived, filing->LANDED =
4146 s. Any READY->LANDED figure for this row would be invented — the same refusal the wave39
study made at `:35,:47,:81`.

F3. **git37's lag sits exactly at the wave median, on the flat segment of the slope.** The wave's
lags rise 171->234 s; git37's 194 s equals the median (n=23) and is the 9th smallest. Its steps
are 0 s on both sides: commit gap 3 s and hub gap 3 s from git36; commit gap 5 s and hub gap 5 s
to git44. So here the lander's hub cadence exactly reproduced the committer cadence, and none of
the 63 s of wave-wide expansion (123 s hub span - 60 s commit span) fell on git37; that
expansion lands entirely on the tail (git45..git7, 223-234 s) between fixed 2 s commit gaps and
widening 4-7 s hub gaps. Reporting one wave mean (201.61 s) would overstate git37 by 8 s and
understate the tail by up to 32 s.

F4. **One landing window carried two filing cohorts and three work types.** 20 of the 23
allocated rows decode to the 2026-12-12T10:33:49Z-10:34:51Z fill38 cohort (63 s); git7, git8 and
git10 decode to 09:54:46Z-09:54:57Z, ~39-40 min earlier, and their landed commits are `SL-X I-s07`
(git7) and `SL-PLAN round 35` (git8, git10), not pool-health studies. Counting this wave by the
slug's "fill38 pool-health" label would drop git7/git8/git10 from the count entirely and
misdate their landing layer by ~46 min (filing 09:54Z vs hub done 11:43-11:44Z). Pair by row id
plus the timestamp window; cite ranks as allocated-n of cluster-N (git37: 11/23 allocated, 11/20
in the 10:34 cohort).

F5. **Three orders agree on git37; the slope is a translation, not a reordering.** Decode order
11/20 (10:34 cohort, 1 s after git36), commit order 11/23 allocated, hub order 11/23 allocated —
and hub order equals commit order for all 23 allocated seats (wave table). The 63 s of lag
expansion moved no seat across a neighbour. A seat whose three ranks diverged would be the
per-row signal worth an alarm; none does here.

F6. **Second-order audit trap: the subject file's subject is not this subject.** Inside the
landed fan-out file the audited subject is the cycle168 standing-row chain — freeze window
2026-12-12T10:24:31Z-10:28:04Z, open=11, scoped landed >=751, a git2 FIX-class row landed
2026-12-12T10:26:29Z (`studies/git37-pool-health-subagent-fanout-1212.md:21-26,:43,:22`).
Carrying those into this landing layer would misdate them by ~75 min and a full wave — the same
layer-conflation the wave39 study warns against one level up
(`studies/git37-wave39-landing-1212.md:75`). This study's layer is 2026-12-12T11:39-11:46Z only.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the same-wave sibling `studies/git50-wave175-landing-1212.md:259-261`,
so scores stay comparable across waves): latency cut 0.35, cost/risk 0.25, measurability 0.20,
board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha from git before counting it, and rank the seat in all three orders (row-id decode, committer, hub note)**: stat (one file), sole path commit, sole row-grep commit, diff landed->HEAD empty, parent/child chain, message names the row; then the three ranks — git37's 11/20-11/23-11/23 agreement is what makes the land auditable at all, and it costs minutes (F1, F4, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Key the wave by row id + timestamp window, never by slug or wave label**: this one 11:40 window holds two filing cohorts (09:54Z git7/git8/git10 and the 10:34Z fill38 cohort) and three work types (study, plan, A/X); a label count would drop 3 seats and misdate them ~46 min (F4) | 4 | 5 | 4 | 5 | **4.30** |
| 3 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:103`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — still unshipped at this HEAD; it is what makes READY->LANDED measurable instead of absent for the Nth git37 landing running (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 4 | **Slope-aware lag alarm**: flag a land only against its local cadence segment — git37's 194 s with 0 s steps is ordinary middle band, while the wave-wide mean 201.61 s overstates it by 8 s — and flag the expansion itself (commit span 60 s vs hub span 123 s = 63 s) for a lander-queue look before counting the wave clean (F3, F5) | 3 | 4 | 4 | 5 | **3.60** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable from the
tree alone today: six git checks (evidence table) converted the lander's relayed done_at into a
verified land and placed git37 11/23 in both clocks with the decode agreeing 11/20, showing its
194 s lag is exact-median flat slope while the tail carries the whole 63 s expansion. Rule 2 is
ranked above rule 3 for git37 (unlike the sibling wave50 audit) because this wave demonstrably
mixed two filing cohorts inside one landing window: a mis-keyed count loses seats and misdates
layers even when every sha verifies, and measurability 4 (not 5) reflects that the decode tier D
is a fleet convention, not a hub stamp. Rule 3 remains the standing fix for F2.

First executable builder step (rule 1, as its own row — not this row, which may touch only its
one studies file): add `tests/test_git37_wave175_landing_1212.py` encoding this wave's 23
allocated sha->hub-time pairs (git19 `fb4eee3139a1` 11:42:44Z .. git7 `b4ff8933ad0b` 11:44:47Z,
git37 `bb9b4d0e9a63` 11:43:35Z) and asserting, via git plumbing only: each sha resolves with the
named row in its message; git37's commit is parented by `8e8175f25377` and childed by
`85233ca6e80b`; ranks are 11/23 in both clocks and 11/20 in the decode cohort; git37's lag is
194 s and equals the wave median; the lags segment by cadence (head 7 at 171-191 s, middle 9 at
193-221 s, tail 7 at 223-234 s) and the expansion identity holds (123 s hub span - 60 s commit
span = 63 s); git7/git8/git10 decode to the 09:54 cohort, not 10:34. Red first (a perturbed
fixture sha or hub time must fail), then green on the real pairs. Check:
`python3 -m pytest tests/test_git37_wave175_landing_1212.py -q`, then `python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days
of the reference date; method-class within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted.

- tool: 2026-12-12 — fill23 brief, this row t_261212114926a6dbc1 (git37 allocation: subject row
  t_26121210342926f3bf done 11:43:35Z; wave hub window 11:42:44-11:44:47Z, 25 landed, 23
  allocated; probe OPEN=0 at 11:46:38Z; 8 READY awaiting verdicts; git15 FIX round-1 in flight
  11:39:51Z; HELP-blocked 7 separate; scoped landed >=793), brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `bb9b4d0e9a63e94bf579c9eb597797554f1cb72d` (committer
  2026-12-12T11:40:21Z, parent `8e8175f25377`, child `85233ca6e80b`, 1 file / 116 insertions,
  sole path commit, sole row-grep commit, empty diff to HEAD, ancestor of HEAD), `git show`/`git
  log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — the wave's 23 allocated committer stamps measured this session
  (`fb4eee3139a1` 11:39:53Z .. `b4ff8933ad0b` 11:40:53Z; hub order equals commit order), `git
  show -s --format=%cI` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git37 sub-agent fan-out, 116 lines, metadata `:3`,
  STUDY note `:9-13`, evidence `:21-44`, CHECK `:98-110`, handoff `:112-116`) —
  `studies/git37-pool-health-subagent-fanout-1212.md` (this repo)
- tool: 2026-12-12 — wave39 study (git37, 17-seat wave, no landed commit in clone, latency
  refusal, tiered form and decode convention) —
  `studies/git37-wave39-landing-1212.md:10,23,27-35,47,75,79-93` (this repo)
- tool: 2026-12-12 — same-wave sibling audit (two-clock method, wave table, recorded instrument
  defect) — `studies/git50-wave175-landing-1212.md:114-166,189-198,257-288` (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha prefix-match, SEEN in
  window, no later FIX; READY/FIX note forms) — `superleader/land_gate.py:43-47,54-60,110-159`
  (this repo; last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`; `_note_time`
  newest-only) — `burst/supervisor.py:102-105`, `superleader/fleet_aging.py:215-238` (this repo;
  ageing last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo)
- method: 2026-12-12 — calendar arithmetic for every duration above: stdlib `datetime`
  subtraction over measured committer stamps and brief hub notes (proven math, named, not
  counted)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave175-landing-1212.md`
  -> 57 on the final file at commit time on 2026-12-12 (>= 5 required), exit 0; the checker
  sub-agent's run before the CHECK section was pasted in measured 56, and the paste itself
  added the one dated line (same value re-measured in-session after the paste).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave175-landing-1212.md`
  -> exit 0, no STALE line; `dated=17 oldest=2026-12-09 reference=2026-12-12` (checker
  sub-agent, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> exit 0,
  `5093 passed, 4 skipped, 312 xfailed in 81.03s (0:01:21)` (checker sub-agent, 2026-12-12).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git37-wave175-landing-1212.md`
  empty at build start; file absent at build start.
- Squash checks: full sha `bb9b4d0e9a63e94bf579c9eb597797554f1cb72d`, parent `8e8175f25377`,
  child `85233ca6e80b`, 1 file / 116 insertions, sole path commit, sole row-grep commit,
  `git diff bb9b4d0e9a63 HEAD -- studies/git37-pool-health-subagent-fanout-1212.md` = 0 bytes,
  ancestor of HEAD.
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing harness edit,
  not staged) and `?? studies/git37-wave175-landing-1212.md` (this file, only addition).

## FILES
studies/git37-wave175-landing-1212.md (new)