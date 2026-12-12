# Git50 wave186 landing, 13:43Z wave: the seat was zeroed by a 1h0m1s branch-silence drain, not by fresh work — 19 commits in 91 s, hub flips in 57 s (lag compresses -34 s), git50 10/18 in both clocks at 200 s

Study date: 2026-12-12
Seat: git50 · This row: t_2612121348136867f0 (SL-GOAL fill18, cycle186 replacements) ·
Slug: `git50-wave186-landing-1212` · Subject row: t_261212114941a28f36 (SL-GOAL study,
fill23, cycle175 replacements) · Subject of the audit: the study that row landed,
`studies/git50-wave175-landing-1212.md`, as commit
`7a5cb772c3731737768da0a873d4a98e6e1f06a1`, hub LANDED note 2026-12-12T13:44:19Z
(fill18 brief, git50 allocation).

Freeze times (stated, never smoothed over): the audited row's id encodes its filing
(derived, not a hub stamp) at 2026-12-12T11:49:41Z; its landed commit's committer stamp
is 2026-12-12T13:40:59Z (measured); the burst_lander's done_at is 2026-12-12T13:44:19Z
(brief-relayed); the leader probe that read OPEN=0 at all eighteen seats was
2026-12-12T13:44:47Z (brief-relayed). This wave's measured committer stamps run
2026-12-12T13:40:06Z-13:41:37Z (91 s, 19 commits on main: the 18 allocated rows plus one
unallocated row), and the brief-relayed hub flips run 2026-12-12T13:43:50Z-13:44:47Z
(57 s, 18 allocated). main's last commit before the wave is 2026-12-12T12:40:05Z
(`43a2505e`), so the branch was silent for 3601 s (1h0m1s) before the first wave commit —
the number that re-frames the whole wave (F2). HEAD at build start is `a578f34023ba42`,
committer 2026-12-12T15:40:04Z (measured); no stamp after that HEAD is used except the
post-probe commits named in F7, read 2026-12-12 at ~16:33Z. Two clocks are kept apart
throughout: committer UTC (`git show %cI`) vs hub-note UTC (the brief's done_at
allocations). The landed subject file's own slug says "wave175" but its landing wave is
this 13:43 wave; every ranking below is keyed by timestamp and row id, never by the wave
label or fill tag in a filename (F6).

Scope and stand-down (Done-when 0): `studies/git50-wave186-landing-1212.md` was absent at
build start on 2026-12-12 (direct path check) and
`git log --all --oneline -- studies/git50-wave186-landing-1212.md` was empty, so no
sibling landed it first and nothing is stood down. This row changes only its one
allocated file; the worktree's `opencode.json` modification was already present before
the first edit (harness seat configuration), is not this row's work, and is not staged
and not committed by this row.

## STUDY note (FIRST-GO, written before the first content edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist
in this checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`), and
no local board-writing tool exists here, so per in-tree precedent
(`studies/git14-wave174-landing-1212.md:28-34`) the note ships inside the deliverable:

- ASKS: audit seat git50's own just-landed row t_261212114941a28f36's chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + a ranked fleet lesson, winner first.
  The LANDED sha is the lander's own note text relayed by the brief: verify it from git
  myself, do not assume it. Deliverable is one new file,
  `studies/git50-wave186-landing-1212.md`.
- BEST: extend, do not rebuild. Reuse the landed subject study's two-clock method and its
  fractional weights (latency 0.35 / cost 0.25 / measurability 0.20 / board load 0.15,
  `studies/git50-wave175-landing-1212.md:259-261`) so scores stay comparable across
  waves, and add the one measurement that method did not yet carry: main's branch-level
  commit cadence and the gap before the burst (F2, F3). That is the only evidence here
  that explains the wave's shape; everything else is a re-test. No new tool; no hub
  second is upgraded to measured. Legs with no carrier stamps (SEEN, READY for this row)
  are reported absent, never interpolated.
- DATA: measured 2026-12-12 in this clone at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`
  (committer 2026-12-12T15:40:04Z). Subject commit `7a5cb772c3731737768da0a873d4a98e6e1f06a1`,
  committer 2026-12-12T13:40:59Z, 1 file / +343 insertions, sole path commit, sole
  row-grep commit, empty diff to HEAD, ancestor of HEAD, parent `344ac1f72453b98c7`
  (git44, 13:40:52Z), child `e6c34ab44bf72bdd7` (git14, 13:41:05Z). Hub LANDED done_at
  2026-12-12T13:44:19Z (brief, tier B). Row id derived filing 2026-12-12T11:49:41Z. Wave:
  19 commits 13:40:06Z-13:41:37Z (91 s), 18 allocated hub flips 13:43:50Z-13:44:47Z
  (57 s); pre-wave main gap 2026-12-12T12:40:05Z->13:40:06Z = 3601 s. Allocated lags
  190-224 s, median 202.5 s, mean 202.28 s; git50's lag 200 s, rank 10/18 allocated in
  both clocks (11/19 on the whole-window commit clock). All deltas computed 2026-12-12 by
  stdlib datetime subtraction over `git show %cI` stamps.
- PLAN: (1) stand-down check first (path absent, no path commits — measured, so no
  stand-down); (2) tabulate the subject row's legs with clock and tier, absent legs named
  NIC; (3) build the 19-row wave table from git + the brief's done_at table, ranks in
  both clocks, lag segmented by cadence regime, both identities checked; (4) verify
  squash equivalence per row (stat / sole path / sole row-grep / diff to HEAD /
  ancestor / parent-child); (5) measure main's commit cadence and the pre-burst gap;
  (6) score lessons under the stated weights; (7) the checker sub-agent runs the brief
  CHECK, the freshness tool, the full suite and `git status`, and its output is pasted
  into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times
  stated; >=5 dated sources inside thresholds (freshness tool exits 0); ranked
  conclusion, winner first; `git status` shows only this one studies file added by this
  row; full `python3 -m pytest -q` green with its last line on the RESULT line.
  Stand-down checked above.

## Question

Did git50's wave175 study land cleanly in the 13:43 burst — same file, same tree, first
try — and what does its position in the wave (commit clock vs hub clock, and the lag that
compresses -34 s here where the 11:42 wave's expanded +63 s) say that a LANDED note
alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git50-wave175-landing-1212.md` (343 lines):
   STUDY note `:28-69`, evidence `:114-204`, findings `:206-255`, ranked lessons
  `:257-288`, CHECK `:324-340`. This study audits that file's own landing (commit
  `7a5cb772c37`, below); it does not re-measure the 11:42-layer subject chain inside it
  (commit `689f1cb6724681a15...`, LANDED 11:43:46Z, rank 14/23) except as labelled
  layer context (F6). Its weights `:259-261` are reused here unchanged.
2. `studies/git2-wave181-landing-1212.md` (152 lines): the fill2b sibling from this same
  13:44 hub window — its 2-row audited wave (commits 12:39:58-12:40:05Z, hub flips
  12:41:59-12:42:02Z, tier B) is the immediately preceding drain batch; its Check/CHECK
   structure (`:133-152`) is the house form for Done-when 3.
3. `studies/git14-wave174-landing-1212.md` (401 lines): the fill16 sibling from this same
   window — its E1-E7 leg-graded evidence table (`:126-152`) and its NIC wording for a
  vanished burst branch ref (`:138`, `:144`) are extended here.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-106`); the ageing reducer still keeps only the newest note
   time (`superleader/fleet_aging.py:215-238`); `land_gate.decide` still requires newest
   READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`). The instrument defect is unchanged at this HEAD.
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days, method
   sources after 2 years; only lines under a Sources heading are judged (the tool's
   `:136` gate). Thresholds applied in Sources below.
6. fill18 brief (this row t_2612121348136867f0): allocations, done_at stamps, probe
   OPEN=0 at 13:44:47Z, 19 landed of which 18 allocated here, git15 rc125 doors failed
   13:43:35Z (stays claimed/open, evidence only), fill16 rows claimed BURST brief-404
   mirror lag, READY rows git20/git11-plan, HELP-blocked 7 + one READY-flipped blocked
   row, scoped landed >=827 — read 2026-12-12.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git50-wave175-landing-1212.md:104-106` states), `commit_at` (committer UTC from
`git show`), `landed_at` (hub LANDED note, relayed by the fill18 brief's allocations).
SEEN and READY seconds and the READY sha for the subject row appear in no carrier read
(grep 2026-12-12: the row id occurs in-tree only at lines 5, 15, 98, 111 and 296 of the
landed subject file itself, and in commit `7a5cb772c37`'s subject; the row's burst branch
ref `burst/t_261212114941a28f36` is absent from all refs), so every leg touching them is
reported absent (NIC), bounded where the bound is real. Deltas are stdlib datetime
subtractions computed 2026-12-12. Freeze: HEAD `a578f34023ba42` at 2026-12-12T15:40:04Z.
Tiers: M = measured in git this round; B = brief/hub-stated 2026-12-12, not
re-measurable in the clone; NIC = not in clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T15:40:04Z)

Subject row t_261212114941a28f36 — its own note chain, graded per leg:

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| E1 | Row id encodes filing (derived, not a hub stamp) | 11:49:41Z | derived | id `t_261212114941a28f36` (`261212114941` digits); convention per Prior work 1 |
| E2 | Claim note for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file + commit `7a5cb772c37` subject |
| E3 | SEEN note for this row | no second in any carrier (absent, NIC) | hub note | same grep; no board DB in clone (`burst/supervisor.py:102-106` posts notes, keeps none) |
| E4 | READY note (at/by/sha) | no second, author or sha in any carrier (absent, NIC); branch ref `burst/t_261212114941a28f36` gone from all refs | hub note | `git for-each-ref` 2026-12-12: 0 refs for the row id; gate form `superleader/land_gate.py:110-159` |
| E5 | FIX note / FIX round for this row | none found: no FIX/RETRY/AMEND commit 13:35:00-14:20:00Z, exactly one commit for the row id across all refs, brief names no FIX seat among the 18 | measured absence (M) | `git log --all --grep=t_261212114941a28f36`; window grep 2026-12-12 |
| E6 | Landed commit `7a5cb772c3731737768da0a873d4a98e6e1f06a1`, msg `SL-GOAL study git50-wave175-landing-1212 [fill23] (burst agent git50, row t_261212114941a28f36)` | 13:40:59Z | committer (M) | `git show 7a5cb772c37` 2026-12-12 (`2026-12-12T08:40:59-05:00`) |
| E7 | LANDED note, done_at 13:44:19Z, sha `7a5cb772c37` (brief-relayed; sha verified from git, E6) | 13:44:19Z | hub note (B) | fill18 brief, git50 allocation |
| E8 | Leader probe: OPEN=0 at all eighteen seats | 13:44:47Z | hub probe (B) | fill18 brief, Intent |

Wave-level stamps (all 2026-12-12):

| Stamp | Span | Clock/tier | Source |
|---|---|---|---|
| Pre-wave silence on main (last commit `43a2505e` -> first wave commit) | 12:40:05Z -> 13:40:06Z = 3601 s (1h0m1s), 0 commits | committer (M) | `git log main` 2026-12-12 |
| Wave commits, 19 rows (18 allocated + 1 unallocated) | 13:40:06Z-13:41:37Z = 91 s | committer (M) | `git log main` 2026-12-12 |
| Hub LANDED flips, 18 allocated | 13:43:50Z-13:44:47Z = 57 s | hub note (B) | fill18 brief allocations |
| Leader probe OPEN=0 | 13:44:47Z | hub probe (B) | fill18 brief |

Squash-equivalence verification for the subject row (2026-12-12, this session — the
brief's "verify yourself", and the same six checks re-run across all 19 wave commits):

| Check | Subject row | All 19 wave commits |
|---|---|---|
| `git show --stat <sha>` | 1 file, +343: `studies/git50-wave175-landing-1212.md` | each 1 file, insertions only (101-431 lines) |
| `git log --all --oneline -- <path>` | exactly one commit: `7a5cb772c37` | exactly one per landed path (sole-path = 1 for all 19) |
| `git log --all --grep=<row id>` | exactly one commit: `7a5cb772c37` | exactly one per row id (18 allocated; the 19th `2f2cec3` likewise) |
| `git diff <sha> HEAD -- <path>` | 0 bytes — landed tree == HEAD tree | 0 bytes for all 19 |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) | yes for all 19 (same linear chain) |
| Parent / child | parent `344ac1f72453b98c7` (git44, 13:40:52Z); child `e6c34ab44bf72bdd7` (git14, 13:41:05Z) | one linear 19-commit chain; adjacent committer gaps 3-9 s, except git2->git23 = 16 s across the interior 19th row |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (11:49:41Z) -> commit (13:40:59Z) | 6678 s (1h51m18s) | derived->commit | measured, labelled derived (E1, E6) |
| commit -> LANDED (13:44:19Z) | **200 s (3m20s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second or sha) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second or sha) | note->commit | **unmeasured** |
| pre-wave gap (12:40:05Z) -> commit (13:40:59Z) | 3654 s (1h0m54s) | commit->commit | measured (wave table) |
| derived filing -> LANDED | 6878 s (1h54m38s) | derived->note | measured, labelled derived |
| claimed-stuck interval inside the gap | 3601 s total silence; the fill16 rows were held on BURST brief-404 mirror lag (brief tier B) — the split between mirror lag and queueing is not measurable from the clone | commit->commit (B cause) | **bounded, not split** |

Wave position and cadence (18 allocated brief-stated flips; 19 commits measured, the
19th unallocated):

| Fact | Value |
|---|---|
| First lander (allocated) | git2 `f13d8bcef99`: commit 13:40:06Z -> LANDED 13:43:50Z (lag 224 s) |
| Last lander (allocated) | git25 `a963a122f71f`: commit 13:41:37Z -> LANDED 13:44:47Z (lag 190 s) |
| Git50 | commit rank **10/18 allocated** at 13:40:59Z; hub rank **10/18 allocated** at 13:44:19Z; 11/19 on the whole-window commit clock with the unallocated 19th; lag 200 s = 2.5 s under the allocated median (202.5 s) and 2.28 s under the mean (202.28 s) |
| Commit span / hub span | 91 s (13:40:06-13:41:37Z) / 57 s (13:43:50-13:44:47Z) |
| Hub order vs commit order (allocated 18) | identical sequence (git2, git23, git32, git41, git8, git17, git26, git5, git44, **git50**, git14, git38, git29, git35, git47, git4, git43, git25) |
| Allocated lags (n=18) | 190-224 s, median 202.5 s, mean 202.28 s; git50's 200 s sits inside the band, not an outlier |
| Mean commit gap / mean hub gap | 5.35 s (91/17) / 3.35 s (57/17) — the hub flips faster than the squashes |
| Lag compression identity | last lag - first lag = 190 - 224 = **-34 s** = hub span (57 s) - commit span (91 s), exactly |
| Cadence regimes | head 6 (git2..git17): 224->208, step -10 then -3/-2/0/-1 as the first commit gap (16 s) dwarfs the first hub gap (6 s); middle 6 (git26..git38): 208->195, steps 0/-2/-1/-5/-3/-2; tail 6 (git29..git25): 194->190, steps -1/-1/0/+1/-3/-1 — one uptick at git4, a cadence wiggle, not a reorder |
| Git50's own step | -5 s from git44: commit gap 7 s (13:40:52->13:40:59) vs hub gap 2 s (13:44:17->13:44:19) |

Allocated wave table (commit UTC tier M from `git show`, hub tier B from the brief; lag
derived M+B, computed 2026-12-12; git50 bold; `19th` row measured-only, done_at NIC):

| # alloc | Seat | Row id (filed, derived) | Commit (UTC) | Hub LANDED (B) | Lag (s) | Fill tag of the landed file |
|---|---|---|---|---|---|---|
| 1 | git2 `f13d8bcef99` | t_261212125247110ab5 (12:52:47Z) | 13:40:06Z | 13:43:50Z | 224 | [fill2b] |
| 2 | git23 `b469c96159` | t_2612121138067e11d0 (11:38:06Z) | 13:40:22Z | 13:43:56Z | 214 | [fill16] |
| 3 | git32 `207a33eb65` | t_261212114918db4f1a (11:49:18Z) | 13:40:28Z | 13:43:59Z | 211 | [fill23] |
| 4 | git41 `031f743ba8` | t_261212114929bf8c72 (11:49:29Z) | 13:40:33Z | 13:44:02Z | 209 | [fill23] |
| 5 | git8 `1147bc77c3` | t_261212114908b5b020 (11:49:08Z) | 13:40:36Z | 13:44:05Z | 209 | [fill23] |
| 6 | git17 `c3f1fb6b4c` | t_261212113758523fe6 (11:37:58Z) | 13:40:39Z | 13:44:07Z | 208 | [fill16] |
| 7 | git26 `ec65d0a4a6` | t_261212113811076a63 (11:38:11Z) | 13:40:43Z | 13:44:11Z | 208 | [fill16] |
| 8 | git5 `875e7ef98a` | t_261212114904b04e94 (11:49:04Z) | 13:40:47Z | 13:44:13Z | 206 | [fill23] |
| 9 | git44 `344ac1f724` | t_2612121149310a3e9b (11:49:31Z) | 13:40:52Z | 13:44:17Z | 205 | [fill23] |
| 10 | **git50 `7a5cb772c3`** | **t_261212114941a28f36 (11:49:41Z)** | **13:40:59Z** | **13:44:19Z** | **200** | **[fill23]** |
| 11 | git14 `e6c34ab44b` | t_2612121137557bb7b2 (11:37:55Z) | 13:41:05Z | 13:44:22Z | 197 | [fill16] |
| 12 | git38 `2a0621a7e5` | t_261212113816b96d15 (11:38:16Z) | 13:41:11Z | 13:44:26Z | 195 | [fill16] |
| 13 | git29 `a46a9a7447` | t_2612121149142c9e3d (11:49:14Z) | 13:41:16Z | 13:44:30Z | 194 | [fill23] |
| 14 | git35 `406be388d2` | t_261212114923ae23d0 (11:49:23Z) | 13:41:20Z | 13:44:33Z | 193 | [fill23] |
| 15 | git47 `74379697fa` | t_261212114936a804f7 (11:49:36Z) | 13:41:24Z | 13:44:37Z | 193 | [fill23] |
| 16 | git4 `63ba517d9c` | t_2612121252487a69e8 (12:52:48Z) | 13:41:28Z | 13:44:42Z | 194 | [fill2b] |
| 17 | git43 `1829908379` | t_261212120218c71036 (12:02:18Z) | 13:41:33Z | 13:44:44Z | 191 | [fill8] |
| 18 | git25 `a963a122f7` | t_2612121138098e087e (11:38:09Z) | 13:41:37Z | 13:44:47Z | 190 | [fill16] |
| 19th | git11 `2f2cec3731` (unallocated; the only other commit in the window) | t_26121212021398c545 (12:02:13Z) | 13:40:13Z | not carried by this brief (NIC) | not computable | [fill8] |

First-try verdict: **first-try as relayed, labelled inference.** Each of the 18 allocated
row ids resolves to exactly one commit across all refs, no FIX/RETRY/AMEND commit exists
in the 13:35:00Z-14:20:00Z window, and the fill18 brief names no FIX seat among the 18
(the git15 FIX row is separate and evidence-only). That is absence-of-FIX evidence,
weaker than a stamped READY — precisely the measurement gap F4 records.

Other open rows at this freeze (brief tier B, cited as state at the freeze only, plus
my own measured follow-ups): READY rows git20/git11-plan were still unlanded at the
13:44:47Z probe — measured follow-up at ~16:33Z: git11's plan-row commit
`787251a` (t_261212120249a2c9d6) at 13:55:01Z and git20's fill16-row commit `eca83e9`
(t_261212113801a266a3) at 14:54:57Z, hub seconds NIC. Matching these two commits to the
brief's un-named "git20, git11-plan" READY rows is this study's inference from the seat
and row shape (neither seat was among the 18 zeroed; these are those seats' open rows),
not a brief statement. fill16 rows claimed BURST brief-404
mirror lag: the brief names 10 such rows without naming them; this wave's 18 include 6
fill16-tagged rows, which are candidates among them, not a matched set. git15 row: rc125
doors failed 13:43:35Z, stays claimed/open for the lead. 7 HELP-blocked rows still
blocked, separate from the landed rows (git29/git41 seats carry both a landed row here
and a separate blocked row); git4 carries a READY-flipped blocked row. Scoped landed
>=827 (cycle186).

## Findings

F1. **Squash equivalence: verified for the whole wave, not just git50.** Nineteen
commits, each one file and insertions only, each the sole commit ever to touch its path,
each the sole commit naming its row id, each 0 bytes diff to HEAD, each an ancestor of
HEAD, in one linear chain (evidence table). The brief's done_at table pairs with the
tree at every checkable point: the LANDED note's sha for git50 is the commit that exists,
touches exactly the allocated file, and still equals HEAD.

F2. **The 13:43 wave is a drain of a backlog, not a burst of fresh work.** main's last
pre-wave commit is 2026-12-12T12:40:05Z (`43a2505e`); the branch is then silent 3601 s
and takes 19 commits in 91 s starting 13:40:06Z. The 18 allocated rows were filed
11:37:55Z-12:52:48Z (derived from their ids: the fill16 rows 11:37-11:38Z, the fill23
rows 11:49Z, fill8 12:02Z, fill2b 12:52Z), so every row's work sits 47m19s (git2) to
2h03m28s (git25) ahead of its own landing commit, and the brief records the fill16 cohort
as "claimed BURST brief-404 (mirror lag)". So the seats read OPEN=0 at the 13:44:47Z
probe because the *hub* caught up with work written long before: the done_at stamps
measure the drain, not the work. Measured: the 3601 s gap, the 91 s commit burst, the
derived filing spans. Brief-stated (tier B): the mirror-lag cause. The split between
mirror lag and queueing inside the gap is not measurable from this clone and is bounded,
not guessed.

F3. **The lag band compresses here; it expanded +63 s in the 11:42 wave.** Same slope
arithmetic, opposite sign: this wave's hub cadence (3.35 s per flip) is faster than its
committer cadence (5.35 s per commit), so every extra second between commits that the hub
does not reproduce *shrinks* the lag of everything after it — 190 - 224 = -34 s = 57 s
hub span - 91 s commit span, exactly. The wave175 study measured the inverse for the
11:42 wave (234 - 171 = +63 s = 123 s hub span - 60 s commit span). Git50's 200 s
(step -5 s from git44 = 2 s hub gap - 7 s commit gap) is ordinary slope, not a git50
property; the allocated median 202.5 s and mean 202.28 s both happen to sit within a few
seconds of git50 and would misdate the head by 21.5 s and the tail by 12.5 s. A wave-wide
statistic or a fixed lag threshold misreads both waves, in opposite directions.

F4. **READY->LANDED latency is still unmeasurable for git50 — sixth landing, same gap.**
The cycle168 chain, the 01:39, 02:10, 03:26, 11:42 landings and now this 13:44 landing
all lack SEEN/READY seconds in every carrier read. The instrument defect is unchanged at
this HEAD (`notes_of` drops `at` at `burst/supervisor.py:102-106`; `_note_time` keeps
newest only at `superleader/fleet_aging.py:215-238`), the row's burst branch ref is gone
from all refs, and the landed subject file names no READY stamp or sha for its own row.
What is measurable: commit->LANDED = 200 s, the derived filing->LANDED = 6878 s
(1h54m38s), and the 3601 s silence before the drain. Any READY->LANDED figure for this
row would be invented.

F5. **Order is preserved through the compression; both clocks agree on git50.** Hub order
equals commit order for all 18 allocated seats, and git50 is 10/18 in both clocks. The
-34 s of compression moved no seat across a neighbour; the single +1 s uptick in the lag
series (git4, 13:44:42Z after git47's 13:44:37Z) is a cadence wiggle inside the tail
regime, not a reordering. A seat whose hub rank diverged from its commit rank would be
the per-row signal worth investigating; none does here.

F6. **Layer and label discipline, second occurrence of the same trap.** The subject file
is itself an audit of an audit: inside it, the audited subject is the 11:42-layer landing
of the pool-health study (commit `689f1cb6724681a15...`, committer 11:40:31Z, LANDED
11:43:46Z, rank 14/23); carrying those stamps into this 13:44 table would misdate my
subject by ~120 minutes and a full wave. Symmetrically, the 19 files that landed in this
one 57 s hub window carry slug labels wave174/175/181/176 and fill tags 16/23/8/2b, and
the replacement rows themselves are tagged fill18: keying waves by slug label or fill tag
would split one landing wave into phantom waves. Pair by row id + timestamp window
(F1's method); cite ranks as allocated-n of cluster-N (here 10/18). This is the wave175
study's F4/F6 recurring on a second, larger wave — it graduates from caution to standing
rule.

F7. **The drain continued past the probe; the "wave" is a process, not an event.**
Between the 13:44:47Z probe and ~16:33Z, main took 34 further burst-agent commits
(measured): fill16/fill23 rows at 14:25-14:40Z, git11's plan-row commit `787251a` at
13:55:01Z, git20's fill16-row commit `eca83e9` at 14:54:57Z, and four supervisor salvage
commits at 16:25:02-58Z reading "the agent left these changes uncommitted" (rows
t_261212114932166abf `effcdc1`, t_2612121149397dec65 `8e728c8`,
t_2612121437031b0af4 `547e5c2`, t_261212145103d4f533 `8d3cb0e`). Every seat the probe
zeroed was refilled and drained again inside 45 minutes, so counting waves by probe
instants, or reading OPEN=0 as "no work exists", undercounts the fleet by more than half.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, so scores stay comparable across
waves; they sum to 0.95 as inherited): latency cut 0.35, cost/risk 0.25, measurability
0.20, board load 0.15. Scores 1-5, justified by F1-F7.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Read a landing wave's branch cadence before trusting any latency in it**: measure main's commit gap before the burst (here 12:40:05Z->13:40:06Z, 3601 s) and commit span vs hub span (91 s vs 57 s = -34 s); a drained backlog's per-row lag measures queue depth, not the row, and OPEN=0 at a probe means the hub caught up, not that no work exists. Costs one `git log main` pass and is the only step that separates a fleet-wide mirror outage from a fleet-wide slowdown (F2, F3, F7) | 5 | 5 | 4 | 5 | **4.55** |
| 2 | **Verify every burst LANDED sha before counting it, and read its lag as a local cadence slope**: stat (one file), sole path commit, sole row-grep commit, diff landed->HEAD empty, parent/child chain, message names the row, order in both clocks; then segment lags by cadence regime (here head 224->208, middle 208->195, tail 194->190) instead of reporting one wave median (202.5 s) or assuming one step. Six git checks per row converted the lander's relayed done_at into tree evidence across all 19 commits (F1, F3, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 3 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:102-106`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215-238`), join committer time at LANDED — still unshipped at this HEAD; it is what makes READY->LANDED measurable instead of absent for the sixth git50 landing running (F4) | 5 | 4 | 5 | 4 | **4.35** |
| 4 | **Key waves by timestamp window, never by slug label or fill tag**: allocations and slugs should carry the hub window (e.g. `wave186-1343`) because this one landing wave contains only wave174/175/181/176-labelled files from fills 16/23/8/2b, and the replacement rows are tagged fill18; pairing is by row id + window, ranks stated as allocated-n of cluster-N (F6) | 3 | 5 | 5 | 5 | **4.05** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the cheapest on the tree: one
`git log main` pass exposed the 3601 s pre-burst silence that re-frames all 18 done_at
stamps as queue-drain artefacts, showed the hub flipping faster than the squashes (-34 s
of compression, the mirror image of the 11:42 wave's +63 s expansion), and predicted —
confirmed at ~16:33Z — that the drain would continue past the probe with 34 more
commits (F7). Rule 2 remains the per-row verification discipline that turns note text
into tree evidence; it is ranked below rule 1 only because it cannot see the outage that
shapes the wave. Rule 3 is the standing fix for F4. Rule 4 outranks a naive median alarm
because slug/fill labels misled counting even when every sha verifies.

First executable builder step (rule 1, as its own row — not this row, which may touch
only its one studies file): add `tests/test_git50_wave186_landing_1212.py` encoding this
wave's measured chain — the 19 commits in order (git2 `f13d8bcef99` 13:40:06Z .. git25
`a963a122f71` 13:41:37Z, git50 `7a5cb772c3` 13:40:59Z, the unallocated git11
`2f2cec3731` 13:40:13Z), the pre-wave anchor `43a2505e` at 12:40:05Z, and the 18
brief-relayed done_at stamps (git2 13:43:50Z .. git25 13:44:47Z) — asserting, via git
plumbing only: each sha resolves with its row id in its message and touches exactly one
file equal to HEAD; git50's commit is parented by `344ac1f72453b98c7` and childed by
`e6c34ab44bf72bdd7`; ranks are 10/18 allocated in both clocks; lags segment by cadence
(head 224->208, middle 208->195, tail 194->190, git50 at 200 s); both identities hold
(hub span 57 s - commit span 91 s = -34 s; pre-burst gap 3601 s). Red first (fixture
sha or stamp perturbed must fail), then green on the real pairs. Check:
`python3 -m pytest tests/test_git50_wave186_landing_1212.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60
days of the reference date; method-class within 2 years; proven calendar arithmetic
(datetime subtraction) is named here and not counted.

- tool: 2026-12-12 — fill18 brief, this row t_2612121348136867f0 (git50 allocation:
  subject row t_261212114941a28f36 done 13:44:19Z; 19 landed in the 13:43:50Z-13:44:47Z
  window, 18 allocated; probe OPEN=0 at 13:44:47Z; git15 rc125 doors failed 13:43:35Z
  evidence only; fill16 rows claimed BURST brief-404 mirror lag; READY rows
  git20/git11-plan; HELP-blocked 7 + one READY-flipped blocked row; scoped landed
  >=827), brief text read 2026-12-12
- tool: 2026-12-12 — subject commit `7a5cb772c3731737768da0a873d4a98e6e1f06a1`
  (committer 2026-12-12T13:40:59Z, parent `344ac1f72453b98c7`, child
  `e6c34ab44bf72bdd7`, 1 file / +343 insertions, sole path commit, sole row-grep
  commit, empty diff to HEAD, ancestor of HEAD), `git show`/`git log` read 2026-12-12
  (this repo)
- tool: 2026-12-12 — the full wave chain measured on main: 19 commits 13:40:06Z-
  13:41:37Z (91 s), pre-wave anchor `43a2505e` at 12:40:05Z (3601 s gap), 18 brief-
  relayed hub flips 13:43:50Z-13:44:47Z (57 s), lags 190-224 s, each commit sole-path,
  sole-row-grep and 0 bytes diff to HEAD — `git log`/`git show` read 2026-12-12
  (this repo)
- tool: 2026-12-12 — post-probe drain measured on main: 34 further burst-agent commits
  13:44Z-16:26Z, incl. git11 plan row `787251a` 13:55:01Z, git20 fill16 row
  `eca83e9` 14:54:57Z, four supervisor salvage commits 16:25:02-58Z — `git log` read
  2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 wave175 landing, 343 lines, STUDY note
  `:28-69`, CHECK `:324-340`; its own subject is the 11:42-layer commit
  `689f1cb6724681a15...` LANDED 11:43:46Z, rank 14/23) —
  `studies/git50-wave175-landing-1212.md` (this repo)
- tool: 2026-12-12 — fill16 sibling study (E1-E7 leg grading, NIC wording for a vanished
  branch ref) — `studies/git14-wave174-landing-1212.md:126-152` (this repo)
- tool: 2026-12-12 — fill2b sibling study's preceding drain batch (commits
  12:39:58-12:40:05Z, hub flips 12:41:59-12:42:02Z, tier B) —
  `studies/git2-wave181-landing-1212.md:6` (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha prefix-match,
  SEEN in window, no later FIX) — `superleader/land_gate.py:110-159` (this repo;
  last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`; `_note_time`
  newest-only) — `burst/supervisor.py:102-106`, `superleader/fleet_aging.py:215-238`
  (this repo; last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave186-landing-1212.md`
  -> 54 at checker time on 2026-12-12 (floor 5), exit 0.
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave186-landing-1212.md`
  -> exit 0, no STALE line; `dated=18 oldest=2026-12-09 reference=2026-12-12`
  (checker sub-agent, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> exit 0, `5093 passed, 4 skipped, 312 xfailed in
  72.73s (0:01:12)` (checker sub-agent, 2026-12-12).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-wave186-landing-1212.md`
  was empty at build start and the file was absent at build start (direct path check), so
  no sibling landed it first.
- Scope (Done-when 2): this row's commit `3c715ecd53d72d77609eaded18b7246855eccedd`
  adds exactly one file (398 insertions); `git status --porcelain=v1` at checker time
  shows only the pre-existing ` M opencode.json` harness edit, not staged and not
  committed by this row.

## Row note (Done-when 3, for row t_2612121348136867f0)

READY burst/t_2612121348136867f0 3c715ecd53d72d77609eaded18b7246855eccedd

- CHECK output (checker sub-agent runs, 2026-12-12): brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` -> 54 dated lines at checker time (floor 5),
  exit 0; freshness -> exit 0, dated=18, oldest=2026-12-09, reference=2026-12-12, no
  STALE lines; full suite `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 72.73s`, exit 0. The final brief-CHECK count, re-run after this note's append, is
  carried on the row's RESULT line.
- What landed: the one allocated file `studies/git50-wave186-landing-1212.md` (398
  insertions at commit `3c715ec`); the CHECK section and this note were appended in
  commit `2a359ac` on the same branch. Both commits add only the one allocated file; no
  other file is staged or committed by this row.
- Subject of the audit: row t_261212114941a28f36, LANDED note sha
  `7a5cb772c3731737768da0a873d4a98e6e1f06a1` at 2026-12-12T13:44:19Z — verified from
  git, first-try by absence-of-FIX, READY->LANDED unmeasurable (F4).

## FILES

studies/git50-wave186-landing-1212.md (new)