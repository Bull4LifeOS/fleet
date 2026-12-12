# Git50 wave175 landing, 11:42Z wave: squash-verified, rank 14/23 in both clocks, lag 195 s on a 60 s commit span vs 123 s hub span

Study date: 2026-12-12
Seat: git50 · Subject row: t_2612121034518617b8 (SL-GOAL study, fill38 cycle168 replacements) ·
This row: t_261212114941a28f36 (SL-GOAL fill23, cycle175 replacements) · Slug: `git50-wave175-landing-1212`
Subject of the audit: the study that row landed, `studies/git50-pool-health-report-chain-1212.md`,
as commit `689f1cb6724681a15bb0e86f8779c55f2da17596`, hub LANDED note 2026-12-12T11:43:46Z
(fill23 brief, git50 allocation).

Freeze times (stated, never smoothed over): this wave's allocated committer stamps run
2026-12-12T11:39:53Z-11:40:53Z (60 s, 23 allocated commits); hub LANDED notes run
2026-12-12T11:42:44Z-11:44:47Z allocated (123 s, 23 allocated seconds; the brief states 25
landed in the 11:42:44Z-11:44:47Z window); leader probe 2026-12-12T11:46:38Z found OPEN=0
at the fill23 seats (fill23 brief). HEAD at build start is the tip of
`burst/t_261212114941a28f36` on 2026-12-12. No stamp after that HEAD is used. Two clocks
are kept apart throughout: committer UTC (`git show %cI`) vs hub-note UTC (the brief's
LANDED allocations). The landed subject file's own slug says "pool-health-report-chain"
but its landing wave is this 11:42 wave; every ranking below is keyed by timestamp and
row id, not by the wave label in a filename (F4).

Scope and stand-down (Done-when 0): `studies/git50-wave175-landing-1212.md` was absent at
build start on 2026-12-12 (direct path check), and
`git log --all --oneline -- studies/git50-wave175-landing-1212.md` was empty, so no sibling
landed it first and nothing is stood down. This row changes only its one allocated file;
the worktree's `opencode.json` modification was already present before the first edit
(harness seat configuration), is not this row's work, and is not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist
in this checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`), and no
local board-writing tool exists here, so per in-tree precedent
(`studies/git50-wave29-landing-1212.md:29-34`) the note ships inside the deliverable:

- ASKS: audit seat git50's own wave175 landing itself — subject row
  t_2612121034518617b8's chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds — then >=5 dated sources + a ranked fleet
  lesson, winner first. The LANDED sha is the lander's own note text relayed by the brief:
  verify it from git yourself, do not assume it. Deliverable is one new file,
  `studies/git50-wave175-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, diff to HEAD,
  parent/child in the linear chain), then rank this land in both clocks against the other
  22 allocated fills from the fill23 brief's allocation table, and read the lag as a
  slope set by commit-cadence vs hub-cadence — extending the two-clock method the landed
  subject study itself used for the 2026-12-12T03:29 wave
  (`studies/git50-wave29-landing-1212.md:107-166`, lags 200-233 s there). Legs with no
  carrier stamps (SEEN, READY for this row) are reported absent, never interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below).
  Subject commit `689f1cb67246` at 2026-12-12T11:40:31Z, hub LANDED 2026-12-12T11:43:46Z
  (derived lag 195 s). Wave: 23 allocated commits 11:39:53-11:40:53Z, allocated hub notes
  11:42:44-11:44:47Z; git50 ranks 14/23 allocated in both clocks. Allocated lags run
  171-234 s, median 194 s, mean 201.61 s; the band slopes because the commit span (60 s)
  is 63 s narrower than the hub span (123 s). First-try is inferred only from the brief's
  FIX cohort (git15 FIX in flight; git50 not named) and the single-commit grep — labelled
  inference, not a stamp. All deltas computed 2026-12-12 by stdlib datetime subtraction
  over `git show %cI` stamps.
- PLAN: (1) tabulate the subject row's stamps with clock and tier, separating the
  2026-12-12 11:40 landing layer from the 10:34 derived filing inside the landed file;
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

Did git50's pool-health study land cleanly in the 11:42 burst — same file, same tree,
first try — and what does its position in the wave (commit clock vs hub clock, and the lag
slope from the first 171 s up to the 234 s tail) say that a LANDED note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git50-pool-health-report-chain-1212.md`
   (260 lines): STUDY note `:1-49`, evidence `:50-90`, findings `:180-220`, CHECK
   `:246-257`. This study audits that file's own landing (commit `689f1cb67246`, below);
   it does not re-measure the cycle168 subject chain inside it except as labelled
   context (F6). Its own recorded checks at landing (`:246-257`: brief CHECK placeholder,
   freshness placeholder, pytest placeholder) are first-try corroboration quoted, not
   re-run.
2. `studies/git50-wave29-landing-1212.md` (git50, 03:29 wave, winner 4.40, lags
   200-233 s, ranks 21/24) — the two-clock method and the "allocated-n of cluster-N"
   rank discipline reused here (`:107-166`, `:250-258`).
3. `studies/git50-mirrorchain-landing-1212.md` — earlier git50 landing audited inside
   the wave25 file; cited as layer precedent only.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-105`); the ageing reducer still keeps only the newest
   note time (`superleader/fleet_aging.py:215-238`); `land_gate.decide` still requires
   newest READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`). The instrument defect is unchanged at this HEAD.
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days,
   method after 2 years; the thresholds applied in Sources below.
6. fill23 brief (this row t_261212114941a28f36): allocations, done_at stamps, probe
   OPEN=0 at 11:46:38Z, 8 READY rows awaiting verdicts, 7 HELP-blocked, scoped landed
   >=793, read 2026-12-12.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/git50-wave29-landing-1212.md:109-110` states), `commit_at` (committer UTC from
`git show`), `landed_at` (hub LANDED note, relayed by the fill23 brief's allocations).
SEEN/BURST/READY seconds and the READY sha for the subject row appear in no carrier read
(grep 2026-12-12: the row id occurs in-tree in the landed subject file and commit
`689f1cb67246` subject only), so every leg touching them is reported absent/unmeasured.
Deltas are stdlib datetime subtractions computed 2026-12-12. Freeze: HEAD of
`burst/t_261212114941a28f36` on 2026-12-12. Tiers: M = measured in git/code this round;
B = brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in clone.

## Evidence table (computed 2026-12-12; freeze 2026-12-12)

Subject row t_2612121034518617b8 — its own landing layer (fill38 row, landed in the 11:42 wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 10:34:51Z | derived | id `t_2612121034518617b8` (`261212103451` digits); convention per Prior work 2 |
| 2 | Claim / SEEN / BURST notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file + commit `689f1cb67246` subject |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); landed subject file `studies/git50-pool-health-report-chain-1212.md:4` names the row but carries no READY stamp or sha | hub note | subject file `:4`; gate form `superleader/land_gate.py:110-159` |
| 4 | Commit `689f1cb6724681a15bb0e86f8779c55f2da17596`, msg `SL-GOAL study git50-pool-health-1212 [fill38] (burst agent git50, row t_2612121034518617b8)` | 11:40:31Z | committer (M) | `git show 689f1cb67246` 2026-12-12 (`2026-12-12T06:40:31-05:00`) |
| 5 | LANDED note, done_at 11:43:46Z (burst_lander text relayed by brief) | 11:43:46Z | hub note (B) | fill23 brief, git50 allocation |
| 6 | Leader probe: OPEN=0 at seat git50 | 11:46:38Z | hub probe (B) | fill23 brief, Intent |

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 689f1cb67246` | 1 file, 260 insertions: `studies/git50-pool-health-report-chain-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `689f1cb` (2026-12-12T11:40:31Z) |
| `git log --all --grep=t_2612121034518617b8` | exactly one commit: `689f1cb` |
| `git diff 689f1cb67246 HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `8dc8eba2e66cd06cee5abbab4265b33235dbb135` (git10, commit 11:40:29Z); child `5b4843cfd5dfa45ef350cfe56b29eefb848feca7` (git41, commit 11:40:33Z) — a link in one linear chain |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (10:34:51Z) -> commit (11:40:31Z) | 3580 s (59m40s) | derived->commit | measured, labelled derived (row 1) |
| commit -> LANDED (11:43:46Z) | **195 s (3m15s)** | commit->note (M+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED | 3775 s (1h02m55s) | derived->note | measured, labelled derived |

Wave position (25 landed brief-stated; 23 allocated hub seconds read here; the brief's
remaining 2 of 25 are not among the seats allocated to this fill23 wave's study rows):

| Fact | Value |
|---|---|
| First lander (allocated) | git19 `fb4eee3139a1`: commit 11:39:53Z -> LANDED 11:42:44Z (lag 171 s) |
| Git50 | commit rank **14/23 allocated** at 11:40:31Z; hub rank **14/23 allocated** at 11:43:46Z; 38 s after first allocated commit, 62 s after first hub note, 61 s before last allocated hub note, 1 s before brief window end 11:44:47Z |
| Last lander (allocated) | git7 `b4ff8933ad0b`: commit 11:40:53Z -> LANDED 11:44:47Z (lag 234 s) |
| Commit span / hub span | 60 s (11:39:53-11:40:53Z, 23 allocated) / 123 s (11:42:44-11:44:47Z, allocated) |
| Hub order vs commit order (allocated 23) | identical sequence (git19, git29, git35, git33, git31, git27, git46, git34, git32, git36, git37, git44, git10, **git50**, git41, git48, git49, git47, git40, git45, git8, git5, git7) |
| Allocated lags (n=23) | 171-234 s, median 194 s, mean 201.61 s; git50's 195 s sits at the median, not an outlier |
| Lag slope (cadence regimes) | first 7 (git19..git46): lags 171-191 s, commit span 17 s vs hub span 37 s; middle 9 (git34..git40): lags 193-221 s, commit span 32 s vs hub span 62 s; tail 7 (git45..git7): lags 223-234 s as commit gaps hold at 2 s while hub gaps widen to 4-7 s |
| The compression | last lag - first lag = 234 - 171 = 63 s = hub span (123 s) - commit span (60 s), exactly; git50's own step from git10 is +1 s = hub gap 3 s - commit gap 2 s |

Allocated wave table (commit UTC tier M from `git show`, hub tier B from the brief;
lag derived M+B, computed 2026-12-12; git50 bold):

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
| 11 | git37 `bb9b4d0e9a63` | 11:40:21Z | 11:43:35Z | 194 |
| 12 | git44 `7ee7c8c19d1e` | 11:40:26Z | 11:43:40Z | 194 |
| 13 | git10 `8dc8eba2e66c` | 11:40:29Z | 11:43:43Z | 194 |
| 14 | **git50 `689f1cb67246`** | **11:40:31Z** | **11:43:46Z** | **195** |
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
and the separate HELP-blocked rows separately; git50 is not named as a FIX seat for this landed
row, and the single-commit grep above shows no second attempt commit for row
`t_2612121034518617b8`. The landed subject file's own CHECK section (`:246-257`) records
placeholder brief CHECK, freshness and pytest lines (filled by checker at its landing). No FIX
note for this row is relayed in the brief. That is absence-of-FIX evidence, weaker than a
stamped READY — which is precisely the measurement gap F2 records. (Seats git29/git41 have
separate blocked rows, per the brief — tier B context; git41's blocked row is separate from its
landed row here.)

Other open rows at this freeze (brief tier B, cited as state, not measured): 8 READY rows still
await verdicts (git2/git3/git6/git9/git11/git39/git42/git43) at probe 11:46:38Z; fill16 rows
claimed-stuck on a brief-404 mirror lag (wait for BRIEF-MIRROR, not rebuilt here); git15
FIX round-1 in flight (11:39:51Z, files outside FILES) — evidence only; 7 HELP-blocked rows
still blocked, separate from the landed rows above; scoped landed >=793.

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 260 insertions, one commit ever
to touch the path, empty diff landed->HEAD, message naming this row, ancestor of HEAD, parent
the git10 land 2 s earlier and child the git41 land 2 s later (evidence table). The brief's
LANDED done_at 11:43:46Z pairs with full commit `689f1cb6724681a15bb0e86f8779c55f2da17596`
by row id in the commit subject — the lander note text and the tree agree at every checkable
point.

F2. **READY->LANDED latency is still unmeasurable for git50 — fifth landing, same gap.** The
cycle168 subject chain, the 01:39 landing, the 02:10 landing, the 03:26 landing audited inside
the wave29 file, and now this 11:40 landing all lack SEEN/READY seconds in every carrier
read. The instrument defect is unchanged at this HEAD (`notes_of` drops `at` at
`burst/supervisor.py:103`, `_note_time` keeps newest only at `superleader/fleet_aging.py:215`).
The landed subject file names the row at its `:4` but carries no READY stamp or sha. What is
measurable is the bound commit->LANDED = 195 s and, labelled derived, filing->LANDED = 3775 s.
Any READY->LANDED figure for this row would be invented.

F3. **The lag band slopes; it does not step once this wave.** Where the 03:29 wave inside the
wave29 study split into tight/middle/tail bands at a 17 s commit gap, this wave's lag rises
continuously: 171-191 s for the first 7 allocated (commit span 17 s vs hub span 37 s), 193-221 s
for the middle 9, then 223-234 s for the tail 7 as commit gaps hold at 2 s while hub gaps
widen to 4-7 s. The arithmetic closes exactly: last-minus-first lag = 234 - 171 = 63 s =
hub span 123 s - commit span 60 s. Interpretation, labelled as such: committer stamps are the
lander's squash times in queue order and hub flips follow at a steadier cadence, so every extra
second between squash commits that the hub cadence does not reproduce compresses the lag of
everything after it. Git50's 195 s (step +1 s from git10 = 3 s hub gap - 2 s commit gap) is
ordinary slope, not a git50 property; a wave-wide median (194 s) happens to land on git50 by
one second and would misstate the tail by up to 40 s.

F4. **Filename wave labels do not name the landing wave at all here.** The 23 allocated
subjects landed studies whose slugs say pool-health (fill38 cohort) — yet all 23 committed and
flipped in the single 11:39:53Z-11:44:47Z window this study calls wave175. Pairing or counting
by the "waveNN" in a slug would split one landing wave into phantom waves and merge each with
earlier waves of the same label. Pair by row id + timestamp window (F1's method); cite ranks as
allocated-n of cluster-N (here 14/23).

F5. **Order is preserved through the slope; both clocks agree on git50.** Hub order equals
commit order for all 23 allocated seats (evidence table), and git50 is 14/23 in both clocks. The
63 s of lag expansion moved no seat across a neighbour: a slope in translation is not a
reordering. A seat whose hub rank diverged from its commit rank would be the per-row signal;
none does here.

F6. **Second-order audit trap: the subject file's subject is not this subject.** Inside the
landed pool-health file, the audited subject is the cycle168 standing-row chain (row
`t_2612121034518617b8`, commit `689f1cb67246`, 11:40:31Z -> 11:43:46Z, rank 14/23 here).
Carrying "cycle168 freeze 10:24:31Z-10:28:04Z", "open fell to 11", or sha `309d0ba673cb`
over from an inner layer to this landing would misdate it by ~76 minutes and a full wave — the
same layer-conflation the wave29 study warns against one level up (`studies/git50-wave29-
landing-1212.md:267-275`).

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, so scores stay comparable across waves;
they sum to 0.95 as inherited): latency cut 0.35, cost/risk 0.25, measurability 0.20, board
load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha before counting it, and read its lag as a cadence slope**: stat (one file), sole path commit, diff landed->HEAD empty, parent/child chain, message names the row; then rank in both clocks and segment lags by commit-gap regime (here head 171-191 s, middle 193-221 s, tail 223-234 s) instead of reporting one wave median (194 s) or assuming one step. Costs minutes, and is the only step that turns lander note text into tree evidence (F1, F3, F5) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:103`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — still unshipped at this HEAD; it is what makes READY->LANDED measurable instead of absent for the fifth git50 landing running (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Key waves by timestamp window, never by slug label**: allocations and slugs should carry the hub window (e.g. `wave175-1142`) because this one landing wave contains only pool-health-labelled subjects, and "pool-health" already denotes cycle168 work; pairing is by row id + window, ranks stated as allocated-n of cluster-N (F4, F6) | 3 | 5 | 5 | 5 | **4.05** |
| 4 | **Slope-aware lag alarm**: flag a land only against its local cadence segment (here git50's 195 s against the 193-221 s middle, not the wave-wide 171-234 s), and flag the expansion itself (commit span 60 s vs hub span 123 s = 63 s) for a lander-queue look before counting the wave clean (F3, F5) | 3 | 4 | 4 | 5 | **3.60** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable from the
tree alone today: six git checks (evidence table) converted the lander's relayed done_at into a
verified land, placed it 14/23 in both clocks, and showed its 195 s lag is ordinary middle-band
slope (commit span vs hub span = 63 s of expansion across the wave) while a single wave median
would hide it. Rule 2 remains the standing fix for F2. Rule 3 is ranked above rule 4 because slug
labels mislead counting even when every sha verifies.

First executable builder step (rule 1, as its own row — not this row, which may touch only its
one studies file): add `tests/test_git50_wave175_landing_1212.py` encoding this wave's 23
allocated sha->hub-time pairs (git19 `fb4eee3139a1` 11:42:44Z .. git7 `b4ff8933ad0b`
11:44:47Z, git50 `689f1cb67246` 11:43:46Z) and asserting, via git plumbing only: each sha
resolves with the named row in its message; each touches exactly its allocated file; git50's
commit `689f1cb67246` is parented by `8dc8eba2e66c` and childed by `5b4843cfd5df`; ranks are
14/23 in both clocks; lags segment by cadence (head 7 at 171-191 s, middle 9 at 193-221 s,
tail 7 at 223-234 s with git50 at 195 s) and the expansion identity holds (123 s hub span -
60 s commit span = 63 s). Red first (fixture sha perturbed must fail), then green on the real
pairs. Check: `python3 -m pytest tests/test_git50_wave175_landing_1212.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days
of the reference date; method-class within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted.

- tool: 2026-12-12 — fill23 brief, this row t_261212114941a28f36 (git50 allocation:
  subject row t_2612121034518617b8 done 11:43:46Z; wave hub window 11:42:44-11:44:47Z,
  25 landed, 23 allocated; probe OPEN=0 at 11:46:38Z; 8 READY awaiting verdicts; git15 FIX
  round-1 in flight 11:39:51Z; HELP-blocked 7 separate; scoped landed >=793), brief text
  read 2026-12-12
- tool: 2026-12-12 — squash commit `689f1cb6724681a15bb0e86f8779c55f2da17596`
  (committer 2026-12-12T11:40:31Z, parent `8dc8eba2e66c`, child `5b4843cfd5df`,
  1 file / 260 insertions, sole path commit, sole row-grep commit, empty diff to HEAD,
  ancestor of HEAD), `git show`/`git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 pool-health report chain, 260 lines,
  STUDY note `:1-49`, CHECK `:246-257`) —
  `studies/git50-pool-health-report-chain-1212.md` (this repo)
- tool: 2026-12-12 — earlier wave29 study (git50, hub flips 03:24:53-03:29:51Z,
  winner 4.40, lags 200-233 s, ranks 21/24) —
  `studies/git50-wave29-landing-1212.md:1-34,107-166,250-258,267-275` (this repo)
- tool: 2026-12-12 — supervisor FIX commit `405c3d3` precedent cited via wave29 study
  Prior work 4 (committer 2026-12-12T03:33:12Z; `notes_of` re-read unchanged at
  `burst/supervisor.py:102-105` at HEAD `a6574fd07902`), `git show` read 2026-12-12
  (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha prefix-match,
  SEEN in window, no later FIX) — `superleader/land_gate.py:110-159` (this repo;
  last commit 2026-12-09)
- tool: 2026-12-09 — note-time instrument defect (`notes_of` drops `at`;
  `_note_time` newest-only) — `burst/supervisor.py:102-105`,
  `superleader/fleet_aging.py:215-238` (this repo; ageing last commit 2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo)

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave175-landing-1212.md`
  -> 44 at checker time on 2026-12-12 (>= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave175-landing-1212.md`
  -> exit 0, no STALE line; `dated=16 oldest=2026-12-09 reference=2026-12-12`
  (checker sub-agent, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> exit 0, `5093 passed, 4 skipped, 312 xfailed in 86.28s`
  (checker sub-agent, 2026-12-12).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-wave175-landing-1212.md`
  empty at build start; file absent at build start.
- Squash checks: full sha `689f1cb6724681a15bb0e86f8779c55f2da17596`, parent `8dc8eba2e66c`,
  child `5b4843cfd5df`, 1 file / 260 insertions, sole path commit, sole row-grep commit,
  `git diff 689f1cb67246 HEAD -- studies/git50-pool-health-report-chain-1212.md` = 0 bytes,
  ancestor of HEAD; no burst branch for the subject row in the clone.
- `git status --porcelain=v1` at checker time: ` M opencode.json` (pre-existing harness edit,
  not staged) and `?? studies/git50-wave175-landing-1212.md` (this file, only addition).

## FILES
studies/git50-wave175-landing-1212.md (new)