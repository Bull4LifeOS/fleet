# git40 wave175 landing, 11:42Z wave: chunk 20/25, allocated 19/23 in both clocks, lag 221 s inside the 193-221 s middle band; the chunk holds 25 commits but only 23 hub notes are relayed

Study date: 2026-12-12
Seat: git40 · This row: t_2612121149286e3089 (SL-GOAL fill23, cycle175 replacements)
· Slug: `git40-wave175-landing-1212`
Subject row: t_261212103435013f15 (SL-GOAL fill38, cycle168) — the pool-health
study on decisive-note classification that git40's seat landed in the 11:42Z
wave. Subject of the audit: commit
`7886534505b8eefe8b4fa49fd93151fe983a0b8a` landing
`studies/git40-pool-health-decisive-class-1212.md` (1 file, 117 insertions),
board LANDED done_at 2026-12-12T11:44:23Z (brief-relayed).

Freeze times (stated, never smoothed over): brief-quoted wave window
2026-12-12T11:42:44Z-11:44:47Z (123 s, 23 allocated hub notes; brief states 25
landed in that window); leader probe 2026-12-12T11:46:38Z found OPEN=0 at the
fill23 seats (brief). Repo freeze: HEAD `a963a122f71fda5170671d0d5bd1a6746c87bc08`,
committer 2026-12-12T08:41:37-05:00 = 2026-12-12T13:41:37Z, measured this
session. Two clocks are kept apart throughout: committer UTC (`git show %cI`,
label G) vs hub-note UTC (brief-relayed, label B). Row-id filing times
(`t_YYMMDDHHMMSS` decode) are labelled D and are subordinate to both. No stamp
after the freeze HEAD is used.

Scope and stand-down (Done-when 0): `studies/git40-wave175-landing-1212.md`
was absent at build start on 2026-12-12 (direct `ls studies/git40*` check:
the seven earlier git40 slugs only) and
`git log --all --oneline -- studies/git40-wave175-landing-1212.md` was empty,
so no sibling landed this slug first and nothing is stood down. This row
changes only its one allocated file; the worktree's `opencode.json`
modification was already present before the first edit (harness seat
configuration) and is not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it
does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, measured 2026-12-12), so per in-tree precedent
(`studies/git50-wave175-landing-1212.md:28-34`) the note ships inside the
deliverable:

- ASKS: audit git40's own wave175 landing itself — subject row
  t_261212103435013f15's chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency (or an honest bound), first-try vs FIX-rounds,
  then >=5 dated sources and a ranked fleet lesson, winner first. The LANDED
  sha is verified from git, not assumed from the lander note. Deliverable is
  one new file, `studies/git40-wave175-landing-1212.md`.
- BEST: extend the two-clock method of the sibling wave175 studies
  (`studies/git50-wave175-landing-1212.md:102-166`, allocated cohort table)
  with this row's own contribution: a census of the squash *chunk*
  (`git log --first-parent` over the landing window) before any rank is
  quoted, because the brief's "25 landed" and the row's allocated rank use
  different denominators. Legs with no carrier stamps (SEEN, READY for this
  row) are reported absent, never interpolated.
- DATA: git-measured this session on 2026-12-12 at freeze HEAD `a963a122f71f`
  (committer 13:41:37Z): subject commit `7886534505b8` at 11:40:42Z (1 file /
  117 insertions), parent git47 `1c1b3e5f5136` (11:40:40Z), child git45
  `94a6ff230d8c` (11:40:44Z); hub LANDED 11:44:23Z (derived lag 221 s); probe
  11:46:38Z. All brief times are tier B, dated in Sources. All deltas are
  stdlib `datetime` subtraction computed 2026-12-12.
- PLAN: (1) stand-down check (done above); (2) census the 25-commit chunk and
  the 23 allocated notes apart; (3) evidence table with clock/tier per stamp;
  (4) squash-equivalence verification (stat, sole path commit, sole row-grep,
  diff to HEAD, ancestor, parent/child, subject names row); (5) READY->LANDED
  bounded, never invented; (6) first-try verdict as labelled inference;
  (7) findings F1-F7; (8) ranked fleet lessons with weights stated first;
  (9) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze
  times stated; >=5 dated sources inside thresholds (freshness tool exits 0);
  ranked conclusion, winner first; `git status` shows only this studies file
  added by this row; full `python3 -m pytest -q` green with its last line on
  the RESULT line. Stand-down checked above.

## Question

Did git40's fill38 decisive-classification study land cleanly in the 11:42Z
burst — same file, same tree, first try — and what does its position in the
wave say that a LANDED note alone cannot? The hub relayed "25 landed" for the
window and this seat's allocation says 11:44:23Z; git itself shows a 25-commit
squash chunk of which only 23 hub note times reach the brief. So the audit
questions are: which number is git40's rank (chunk 20/25 or allocated 19/23),
how long was the READY->LANDED leg (unmeasurable, or only bounded), and was
this first-try?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git40-pool-health-decisive-class-1212.md`
   (117 lines, fill38, cycle168): STUDY note `:1-49`, priority order
   `SEEN > BURST > READY > FIX > HELP > LANDED` `:46-61`, histogram method
   `:63-85`, CHECK `:114-117`. Its own audit layer is cycle168, not this
   landing; its inner anchors (`superleader/status.py:355-360`,
   `superleader/land_gate.py:110-159`, `superleader/ready_note.py:84-115`) were
   re-dated this session in Sources below. Its recorded CHECK lines are
   placeholder text filled at its landing; the two that can be re-measured
   (brief CHECK count, freshness) were re-run this session and are reported in
   the CHECK section.
2. `studies/git50-wave175-landing-1212.md` (git50, same wave): the two-clock
   method, the allocated cohort table (`:160-187`, 23 allocated rows,
   171-234 s lags, median 194 s, mean 201.61 s) and the expansion identity
   reused here (`:257-269`).
3. `studies/git29-wave175-landing-1212.md` (git29, same wave): its cohort
   table (`:186-210`) is the disclosure that the chunk carries 25 commits —
   git1 `85233ca6` at 11:40:23Z (chunk #12) and git4 `05448d74` at 11:40:46Z
   (chunk #22) sit inside the squash run with "(not in brief)" hub notes. That
   finding is re-verified from git this session (evidence table, wave position)
   and is the basis of F1 here.
4. `studies/git5-wave175-landing-1212.md` (git5, same wave): the G/B/D/G-code
   labelling scheme and the "first-try-visible, not first-try-proven"
   verdict wording reused here (`:83-117`, `:140-153`).
5. Code re-read 2026-12-12 at freeze HEAD: `land_gate.decide` still requires
   newest READY + sha prefix-match + SEEN in window + no later FIX
   (`superleader/land_gate.py:110-159`, last commit 2bc5454 2026-12-09);
   `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:102-105`, last commit 405c3d3 2026-12-11); the ageing
   reducer still keeps only the newest note time
   (`superleader/fleet_aging.py:215-238`, last commit 1b0bd68 2026-12-09).
   The instrument defect behind F3 is unchanged at this HEAD.
6. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60
   days, method after 2 years; the thresholds applied in Sources below
   (last commit 1a4a4c6 2026-12-10).
7. fill23 brief (this row t_2612121149286e3089, git40 allocation): subject
   done 11:44:23Z, wave window, probe OPEN=0 at 11:46:38Z, other-open-rows
   state, scoped landed >=793 — read 2026-12-12, quoted as tier B.

## Method (clocks labelled; absence reported, never filled)

Per stamp position, one clock and one tier is recorded: `commit_at` (committer
UTC from `git show`, G), `landed_at` (hub LANDED note relayed by the brief, B),
`filed_at` (decoded from the row id's `t_YYMMDDHHMMSS` prefix, D — minting is
hub-side, so D is a labelled inference no finding rests on alone), and
gate-coded existence (G-code: `land_gate.decide` proves a SEEN and a READY
existed before the squash, without giving their instants). Claim/SEEN/READY
instants, the READY sha and any FIX text appear in no carrier read (grep
2026-12-12: the subject row id occurs in-tree only in the landed subject
file's own header line `:3` and in commit `7886534505b8`'s subject), so every
leg touching them is reported absent or bounded. Deltas are stdlib datetime
subtractions computed 2026-12-12.

## Evidence table (computed 2026-12-12; freeze HEAD a963a122f71f, 13:41:37Z)

Subject row t_261212103435013f15 — its own landing layer (fill38 row, landed
in the 11:42Z wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 10:34:35Z | derived (D) | id `t_261212103435013f15` (`261212103435` digits); convention per Prior work 4 |
| 2 | Claim / SEEN / BURST notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in subject file `:3` + commit `7886534505b8` subject |
| 3 | READY note (at/by/sha) | no second or sha in brief or tree (absent, NIC); landed subject file `studies/git40-pool-health-decisive-class-1212.md:3` names the row but carries no READY stamp or sha | hub note | subject file `:3`; gate form `superleader/land_gate.py:110-159` |
| 4 | Commit `7886534505b8eefe8b4fa49fd93151fe983a0b8a`, msg `SL-GOAL study git40-pool-health-1212 [fill38] (burst agent git40, row t_261212103435013f15)` | 11:40:42Z | committer (G) | `git show 7886534505b8` 2026-12-12 (`2026-12-12T06:40:42-05:00`) |
| 5 | LANDED note, done_at 11:44:23Z (burst_lander text relayed by brief) | 11:44:23Z | hub note (B) | fill23 brief, git40 allocation |
| 6 | Leader probe: OPEN=0 at seat git40 | 11:46:38Z | hub probe (B) | fill23 brief, Intent |
| 7 | This refill row t_2612121149286e3089 filed (id-stamped) | 11:49:28Z | derived (D) | this row's id; deltas vs B/G clocks |

Squash-equivalence verification (2026-12-12, this session — the brief's
"verify yourself", not the lander's word):

| Check | Result |
|---|---|
| `git show --stat 7886534505b8` | 1 file, 117 insertions: `studies/git40-pool-health-decisive-class-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `7886534` (2026-12-12T11:40:42Z) |
| `git log --all --grep=t_261212103435013f15` | exactly one commit: `7886534` |
| `git diff 7886534505b8 HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `1c1b3e5f51363f061a0a4c7ce959b69901e5b934` (git47, commit 11:40:40Z); child `94a6ff230d8c14d79626c5a5009c049369d37bed` (git45, commit 11:40:44Z) — a link in one linear chain |
| READY branch object | `git branch -a` has no `burst/t_261212103435013f15` (absent in clone, measured 2026-12-12); no READY-tree diff possible here |
| Pin test for the subject file | none: its path appears in `tests/test_git2_pool_health_1212b.py`/`...c.py` only in docstring citations and source tables (0 assert lines, measured 2026-12-12) |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (10:34:35Z) -> commit (11:40:42Z) | 3967 s (66m07s) | D->G | measured, labelled derived (row 1) |
| commit -> LANDED (11:44:23Z) | **221 s (3m41s)** | G->B (G+B) | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY second); bounded 221 s < x <= 4188 s | note->note | **unmeasured point; bound only** |
| READY -> commit | ABSENT (no READY second/sha) | note->commit | **unmeasured** |
| derived filing -> LANDED | 4188 s (69m48s) | D->B | measured, labelled derived |
| LANDED -> probe | 135 s (2m15s) | B->B | measured |
| probe -> this row filed | 170 s (2m50s) | B->D | measured |
| LANDED -> this row filed | 305 s (5m05s) | B->D | measured |

Wave position — the two denominators kept apart (measured 2026-12-12):

| Fact | Value |
|---|---|
| Chunk census (`git log --first-parent`, landing window) | **25 commits**, 11:39:53Z-11:40:53Z (60 s), one linear first-parent chain |
| Allocated (brief-relayed hub notes) | 23 rows, 11:42:44Z-11:44:47Z (123 s) |
| Chunk members without a relayed hub note | git1 `85233ca6` 11:40:23Z (SL-A C12 row, chunk #12); git4 `05448d74` 11:40:46Z (SL-F C13 row, chunk #22) — hub note "(not in brief)", tier NIC |
| Git40, chunk rank | **20/25** (`git log --first-parent` order; preceded by git47 `1c1b3e5`, followed by git45 `94a6ff2`) |
| Git40, allocated rank | **19/23 in commit order and 19/23 in hub-note order**; 49 s after the first allocated commit (11:39:53Z), 99 s after the first allocated hub note (11:42:44Z), 24 s before the last allocated hub note |
| Git40's lag step from git47 | commit gap 2 s vs hub gap 6 s (11:44:17Z -> 11:44:23Z) = +4 s of lag expansion |
| Allocated lags (n=23, sibling table, Prior work 2) | 171-234 s, median 194 s, mean 201.61 s; git40's 221 s is in the middle band (193-221 s), 27 s above the median |
| Expansion identity | last lag - first lag = 234 - 171 = 63 s = hub span (123 s) - commit span (60 s), exactly (Prior work 2 `:269`) |
| Hub order vs commit order (allocated 23) | identical sequence (Prior work 2 `:155`); no seat crosses a neighbour |

First-try verdict: **first-try-visible, not first-try-proven (labelled
inference).** The fill23 brief names the git15 FIX round-1 separately
(11:39:51Z, files outside FILES, evidence only) and names no FIX round for
this subject row; the single-commit greps above show exactly one commit for
row `t_261212103435013f15`, so no re-attempt exists in-tree. A hub-side FIX
before the squash cannot be excluded from this clone, so "no FIX" is an
evidence statement, not a hub fact (method of Prior work 4 `:146-153`).
Corroboration quoted, not re-run: the landed subject file's own CHECK
(`:114-117`) records its brief CHECK and freshness lines as text — the two
re-measurable ones were re-run this session and are in the CHECK section.

Other open rows at this freeze (brief tier B, cited as state at the stated
freeze, not measured): 8 READY rows still await verdicts
(git2/git3/git6/git9/git11/git39/git42/git43) at probe 11:46:38Z; 16 fill16
rows claimed-stuck on a BURST brief-404 mirror lag (wait for BRIEF-MIRROR,
not rebuilt here); git15 FIX round-1 in flight (11:39:51Z, files outside
FILES) — evidence only; 7 HELP-blocked rows still blocked (the brief notes
git29/git41 among the seats below carry separate blocked rows); git4
READY-flipped; scoped landed >=793 (cycle175).

## Findings

F1. **The wave is 25 commits, not 23 rows — every rank needs its denominator.**
The first-parent census of the landing window shows 25 commits in 60 s
(evidence table). Two of them are not study rows and carry no relayed hub
note: git1 `85233ca6` "SL-A A-c12-free-model-price" at chunk #12 (11:40:23Z)
and git4 `05448d74` "SL-F C13: one goal has one source" at chunk #22
(11:40:46Z) — kit-code rows that landed in the same lander pass. So the
hub's "25 landed" and the row's "23 allocated" describe different
populations, and git40 is 20/25 by chunk and 19/23 by allocated hub notes.
Quoting either number without its denominator misplaces this seat by one
rank and silently drops the two non-study rows from every wave census.
The sibling wave29 study's "(not in brief)" disclosure (Prior work 3) is what
makes this visible; the chunk census is what proves it.

F2. **Squash equivalence: verified, not assumed.** One file, 117 insertions,
one commit ever to touch the path, one commit for the row id, empty diff
landed->HEAD, ancestor of HEAD, message naming this row, parent the git47
land 2 s earlier and child the git45 land 2 s later (evidence table). The
brief's LANDED done_at 11:44:23Z pairs with commit
`7886534505b8eefe8b4fa49fd93151fe983a0b8a` by row id in the commit subject —
the note text and the tree agree at every checkable point. The READY branch
object is absent in this clone, so equivalence rests on squash-to-main byte
identity, which is the normal squash case.

F3. **READY->LANDED is unmeasurable for git40 — the same instrument gap.**
`land_gate.decide` (G-code) proves a SEEN and a READY existed before the
squash, but their instants and the READY sha are in no carrier read, and the
defect is unchanged at this HEAD: `notes_of` drops `at`
(`burst/supervisor.py:102-105`, last commit 405c3d3 2026-12-11) and
`_note_time` keeps the newest only (`superleader/fleet_aging.py:215-238`,
last commit 1b0bd68 2026-12-09). What is measurable is the bound
commit->LANDED = 221 s and, labelled derived, filing->LANDED = 4188 s;
conditional on READY falling after filing and before the squash,
221 s < READY->LANDED <= 4188 s. Any point value would be invented, and the
bind is wider this landing (3967 s of invisible pre-commit queue time) than
the 221 s it would replace.

F4. **First-try-visible; no FIX and no mirror leg named for this row.** No FIX
round for `t_261212103435013f15` appears in the brief allocation or the clone,
and the row-grep shows a single commit (evidence table). The landed subject
file's CHECK (`:114-117`) is placeholder text, corroborating nothing either
way; the re-measurable parts (its brief CHECK count, its freshness) were
re-run this session. The verdict is absence-of-FIX evidence — weaker than a
stamped READY, which is exactly the gap F3 records.

F5. **The 221 s lag is middle-band slope, not a git40 property.** Git40's
step from git47 is +4 s (commit gap 2 s vs hub gap 6 s) and the wave's
expansion closes exactly: 234 - 171 = 63 s = 123 s hub span - 60 s commit
span (Prior work 2). Its 221 s sits inside the 193-221 s middle band; a wave
median (194 s) would misstate this seat by 27 s and the tail (223-234 s) by up
to 40 s. The band exists because committer stamps are the lander's squash
times in queue order while hub flips follow at a steadier, wider cadence —
so every uncompressed squash second adds to the lag of everything after it.

F6. **Second-order audit trap: the subject file's subject is not this
subject.** Inside the landed pool-health file the audited layer is cycle168
(freeze 10:24:31Z-10:28:04Z, HEAD `9590ec7` at its build, scoped landed
>=751, open 11, 38 zero-open seats). This audit's layer is wave175 (scoped
landed >=793). Carrying an inner number (">=751", "open 11") into this
landing would misdate it by ~76 minutes and understate the wave by 42 lands;
the subject row id's D decode (10:34:35Z) is a third stratum, between the
cycle168 freeze and the squash, and is never used as a hub clock. Label the
layer on every number.

F7. **Honest negatives.** (a) Claim/SEEN instants, READY at/by/sha and FIX
texts are absent from this clone (evidence table); every leg touching them is
bounded or named absent. (b) git40 carries no separate blocked row: the
landed subject study's cycle168 HELP set is git13/21/28/29/41/5/6
(`studies/git40-pool-health-decisive-class-1212.md:39`, blocked since
2026-12-11T11:28Z) and this brief flags git29/git41 only — git40's seat was
zeroed solely by the landing it made, and its refill is row
`t_2612121149286e3089` itself. (c) The READY branch object is absent, so no
READY->squash tree diff was run. (d) No pin test exists for the subject file
(measured). Each missing item bounds a named claim; none is filled.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the sibling wave175 studies, so scores stay comparable
across waves; they sum to 0.95 as inherited): latency cut 0.35, cost/risk
0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F7.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Census the squash chunk before counting the wave, and state every rank's denominator**: one `git log --first-parent` pass over the landing window gives the true commit population (25 here, 60 s) including rows whose hub notes never reach the brief (git1 C12 chunk #12, git4 C13 chunk #22); rank git40 as chunk 20/25 *and* allocated 19/23, never one number bare. Costs minutes and is the only step that keeps the hub's "25 landed" and the row's rank from describing different populations (F1) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Verify every relayed LANDED sha mechanically before counting it**: subject names the row, stat (one file / 117 insertions), sole path commit, sole row-grep commit, empty diff landed->HEAD, ancestor check, parent/child chain (git47 `1c1b3e5` / git45 `94a6ff2`). Turns note text into tree evidence and is what makes rule 1's chunk census trustworthy (F1, F2) | 3 | 5 | 5 | 5 | **4.30** |
| 3 | **Make the READY leg clone-visible**: keep `at` in `notes_of` (`burst/supervisor.py:102-105`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215-238`), and carry the READY sha beside the LANDED sha in the relay. Still unshipped at this HEAD; it is what turns F3's 221 s < x <= 4188 s bound into a measurement (F3, F4) | 5 | 4 | 5 | 4 | **4.35** |
| 4 | **Label the layer on every number, inner and outer**: a landed study's inner freeze (cycle168, >=751, open 11) and the landing wave it lands in (wave175, >=793) are different strata ~76 min apart; the row-id D decode is a third. Never carry one across (F6) | 3 | 5 | 4 | 5 | **3.85** |
| 5 | **Slope-aware lag alarm**: flag a land against its local cadence segment (git40's 221 s against the 193-221 s middle band, not the 171-234 s whole wave) and flag the expansion itself (63 s = 123 - 60) for a lander-queue look before counting the wave clean (F5) | 3 | 4 | 4 | 5 | **3.60** |
| 6 (REJECTED) | Count the wave from the hub's "25 landed" alone and rank seats inside it — the exact assumption that hides git1/git4 from every census and that F1 corrects; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed beyond verification:
the chunk census turned "25 landed / 23 allocated" from a counting ambiguity
into a stated denominator (chunk 20/25, allocated 19/23) and exposed two
kit-code rows (C12 free-model pricing, C13 one-goal-one-source) that the
study-row allocation table cannot see. Rule 3 (4.35) stays the standing fix
for F3's unmeasurable READY leg, ranked directly under the winner because the
READY leg is the widest blind spot in the audit; rule 2 (4.30) is its enabler —
rule 1's census is only as good as the mechanical sha verification beside it.

First executable builder step (rule 1, as its own row — not this row, which
may touch only its one studies file): add
`tests/test_git40_wave175_landing_1212.py` encoding the 25-commit chunk
(git19 `fb4eee3139a1` 11:39:53Z .. git7 `b4ff8933ad0b` 11:40:53Z, with git1
`85233ca6` at 11:40:23Z and git4 `05448d74` at 11:40:46Z) plus the 23
brief-relayed hub times, asserting via git plumbing only: each allocated sha
resolves with its row id in its message; git40's commit `7886534505b8` is
parented by `1c1b3e5f5136` and childed by `94a6ff230d8c`; its chunk position is
20/25 and its allocated rank is 19/23 in both clocks; lags segment by cadence
(head 171-191 s, middle 193-221 s, tail 223-234 s, git40 at 221 s) and the
expansion identity holds (123 s - 60 s = 63 s); and no hub note exists in the
brief for git1/git4. Red first (a perturbed chunk order must fail), then green
on the real pairs. Check: `python3 -m pytest tests/test_git40_wave175_landing_1212.py -q`,
then `python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are
within 60 days of the reference date; method-class within 2 years; proven
calendar arithmetic (datetime subtraction) is named in Proven math and not
counted.

- tool: 2026-12-12 — fill23 brief, this row t_2612121149286e3089 (git40
  allocation: subject row t_261212103435013f15 done 11:44:23Z; wave hub window
  11:42:44-11:44:47Z, 25 landed / 23 allocated; probe OPEN=0 at 11:46:38Z;
  8 READY awaiting verdicts; 16 fill16 BURST brief-404 claims; git15 FIX
  round-1 in flight 11:39:51Z; 7 HELP-blocked; git4 READY-flipped; scoped
  landed >=793), brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `7886534505b8eefe8b4fa49fd93151fe983a0b8a`
  (committer 2026-12-12T11:40:42Z, parent `1c1b3e5f5136`, child
  `94a6ff230d8c`, 1 file / 117 insertions, sole path commit, sole row-grep
  commit, empty diff to HEAD, ancestor of HEAD), `git show`/`git log`/
  `git merge-base` read 2026-12-12 (this repo)
- tool: 2026-12-12 — chunk census: `git log --first-parent` 25 commits
  11:39:53Z-11:40:53Z, including git1 `85233ca6` (SL-A C12 row
  t_2612120954099eeb72, 11:40:23Z) and git4 `05448d74` (SL-F C13 row
  t_261212095427687639, 11:40:46Z) with no brief-relayed hub note,
  `git show` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git40 decisive classification,
  117 lines, STUDY `:1-49`, priority order `:46-61`, histogram `:63-85`,
  CHECK `:114-117`, cycle168 layer `:11`) —
  `studies/git40-pool-health-decisive-class-1212.md` (this repo)
- tool: 2026-12-12 — sibling wave175 study, allocated cohort table and
  two-clock method — `studies/git50-wave175-landing-1212.md:102-166,257-269`
  (this repo)
- tool: 2026-12-12 — sibling wave175 study, chunk disclosure (git1/git4 in
  the chunk, notes "(not in brief)") — `studies/git29-wave175-landing-1212.md:186-210`
  (this repo)
- tool: 2026-12-12 — sibling wave175 study, G/B/D labelling and
  first-try-visible verdict wording — `studies/git5-wave175-landing-1212.md:83-153`
  (this repo)
- tool: 2026-12-12 — pin-test check for the subject file: path appears only in
  docstring citations and source tables of `tests/test_git2_pool_health_1212b.py`
  and `tests/test_git2_pool_health_1212c.py` (0 assert lines), read 2026-12-12
  (this repo)
- tool: 2026-12-09 — lander-mirror gate (`decide()`: newest READY, sha
  prefix-match, SEEN before READY, no later FIX) —
  `superleader/land_gate.py:110-159` (this repo; last commit 2bc5454
  2026-12-09)
- tool: 2026-12-11 — note-time instrument defect (`notes_of` drops `at`) —
  `burst/supervisor.py:102-105` (this repo; last commit 405c3d3 2026-12-11)
- tool: 2026-12-09 — ageing reducer keeps newest note time only —
  `superleader/fleet_aging.py:215-238` (this repo; last commit 1b0bd68
  2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo; last commit 1a4a4c6
  2026-12-10)

In-threshold dated sources: 12 (>= 5 required), oldest 2026-12-09, newest
2026-12-12 — every source inside its threshold at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Arithmetic: filing(D)->commit 3967 s = 11:40:42 - 10:34:35 = 66 min 7 s;
  commit->LANDED 221 s; filing->LANDED 4188 s = 69 min 48 s; LANDED->probe
  135 s; probe->refill filing 170 s; first-commit->git40-commit 49 s;
  first-note->git40-note 99 s.
- Compression identity: last lag - first lag = 234 - 171 = 63 s = hub span
  (123 s) - commit span (60 s); git40's step from git47 = hub gap 6 s -
  commit gap 2 s = 4 s, one link of that same slope.
- Little's law: one lander pass serving 25 READY rows makes a seat's
  filing->done time dominated by queue age at batch time; the pre-commit legs
  cluster (3926-4022 s for the 10:33-10:34 filing wave into one 60 s squash
  batch, per the sibling cohort tables), so filed->done grades the queue, not
  the seat.
- Rule of three: with one wave175 batch (n=25 commits, one pass), no rate is
  stated; the 171-234 s commit->note band is an observation on this batch, not
  a distribution.

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave175-landing-1212.md`
  -> **62** (>= 5 required), exit 0. Measured 2026-12-12 at the committed
  state; the checker sub-agent's run before the CHECK/READY lines were filled
  measured 60 (same tool, same file, date instances added by the fill).
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave175-landing-1212.md`
  -> exit 0, no STALE line;
  `studies/git40-wave175-landing-1212.md: dated=25 oldest=2026-12-09 reference=2026-12-12`
  (checker sub-agent, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> exit 0,
  `5093 passed, 4 skipped, 312 xfailed in 76.62s (0:01:16)`
  (checker sub-agent, 2026-12-12).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git40-wave175-landing-1212.md`
  empty at build start; file absent at build start.
- Squash checks re-run: full sha
  `7886534505b8eefe8b4fa49fd93151fe983a0b8a`, parent `1c1b3e5f5136`, child
  `94a6ff230d8c`, 1 file / 117 insertions, sole path commit, sole row-grep
  commit, `git diff 7886534505b8 HEAD -- studies/git40-pool-health-decisive-class-1212.md`
  = 0 bytes, ancestor of HEAD; no burst branch for the subject row in the clone.
- Landed subject file re-measured this session: brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-pool-health-decisive-class-1212.md`
  -> **13** (>= 5); freshness on that file exits 0 with
  `studies/git40-pool-health-decisive-class-1212.md: dated=8 oldest=2026-12-12 reference=2026-12-12`
  — its own
  CHECK lines (`:114-117`) were placeholders at landing; the re-measurable
  parts now carry this session's numbers.
- `git status --porcelain=v1` at checker time: ` M opencode.json`
  (pre-existing harness edit, not staged) and
  `?? studies/git40-wave175-landing-1212.md` (this file, only addition).

## FILES

studies/git40-wave175-landing-1212.md (new)

## READY note (Done-when 3; hub row t_2612121149286e3089, branch
burst/t_2612121149286e3089)

READY: branch `burst/t_2612121149286e3089`, commit
`f92dd15ad5565e983dc4e4d6e4b5cd584c5cb69c` (`t_2612121149286e3089: git40
wave175 landing audit study (SL-GOAL fill23)`), 1 file / 434 insertions —
`studies/git40-wave175-landing-1212.md` only; the worktree's pre-existing
`opencode.json` harness edit is not staged and not committed. CHECK output
(2026-12-12, all exit 0): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave175-landing-1212.md`
-> 62 (>= 5); `python3 tools/study_freshness_check.py studies/git40-wave175-landing-1212.md`
-> `dated=25 oldest=2026-12-09 reference=2026-12-12`; full suite
`python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 76.62s
(0:01:16)`; stand-down (Done-when 0) checked at build start — slug absent,
`git log --all -- <slug>` empty; squash re-verified: `7886534` parent
`1c1b3e5`, child `94a6ff2`, sole path/row commit, 0-byte diff to HEAD,
ancestor of HEAD. Branch pushed by the supervisor.