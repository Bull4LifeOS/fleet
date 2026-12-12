# git31 seen-wave18 landing 2026-12-12: SEEN->READY->LANDED timing with censored B legs

Study date: 2026-12-12
Row: t_2612120133160111a6 (git31, SL-GOAL fill17 cycle119 replacements)
Slug: studies/git31-seen-wave18-landing-1212.md
Question: my predecessor row t_261212004539ea6ef2 (own-seen-wave18, fill27) landed
2026-12-12T01:27:12Z (brief). What is its SEEN->READY->LANDED chain timing, which
legs are measured vs censored, and how does it compare with the landing that row
studied?

Freeze: burst wave 2026-12-12T01:26:49Z-2026-12-12T01:27:42Z (25 flips, brief);
leader census probe 2026-12-12T01:32:52Z (brief); this study froze at HEAD
73d19559f212 on 2026-12-12. Stand-down probe: this file absent and slug grep 0 hits
before writing — no same-file landing from another row, so this row proceeds.
Predecessor cited, not duplicated: `studies/own-seen-wave18-1210.md` (row
t_261212004539ea6ef2, subject landing A below) and its git33 twin
`studies/own-seen628-wave18-1210.md`. This is the fill17-cycle119 update: landing B
is the predecessor study row's own landing, one wave later.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Time landing B's SEEN->READY->LANDED chain from evidence only; keep
  landing A (2026-12-11, L47 row) and landing B (2026-12-12, study row) as separate
  labelled events; state every censored leg as censored; rank timing-evidence rules
  for the next landing study, first = do first.
- **BEST**: B's commit->land leg is measurable at 155s (git commit 2026-12-12T01:24:37Z,
  brief LANDED 2026-12-12T01:27:12Z) and READY->land is bounded by it, but B's SEEN
  stamp, READY stamp and agent-seconds are absent in-repo: the burst lane drops note
  event times (E10). B landed +23s into the 53s brief wave (43.4%), 4th of the 17
  allocated flips; its rank among all 25 is censored (8 flips unlisted).
- **DATA**: This row's brief (allocation + wave/census clocks, 2026-12-12) labelled
  brief-relayed wherever used; git commit 6f9253f (2026-12-12) and HEAD 73d1955
  (2026-12-12) read live; predecessor/twin studies (2026-12-12); SEEN writer and
  land gate in code read 2026-12-12. No board-note export exists in this clone, so no
  SEEN/READY stamp for B is invented.
- **PLAN**: (1) Separate A from B and pin each clock in code. (2) Compute B's
  measurable/bounded legs and wave position from the brief allocation list.
  (3) Compare commit->land A vs B leg-for-leg only. (4) Rank evidence rules.
- **DONE-10/10**: Evidence table with row ids + timestamps / artifact + at-time for
  every number; >=5 dated sources; ranked conclusion first = do first; CHECK section
  carries measured output, not a claim; git status shows only this file added.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Landing B identity | Row t_261212004539ea6ef2 (git31, own-seen-wave18 fill27); LANDED 2026-12-12T01:27:12Z, brief-relayed (0 in-repo hits for 01:27:12) | This row's brief allocation, 2026-12-12 |
| E2 | Landing B commit (measured) | Commit 6f9253ff114b at 2026-12-11T20:24:37-05:00 = 2026-12-12T01:24:37Z, subject names row t_261212004539ea6ef2, adds only studies/own-seen-wave18-1210.md | git show 6f9253f, read 2026-12-12 |
| E3 | B commit->land (derived, mixed-source) | 155s (2026-12-12T01:24:37Z git -> 2026-12-12T01:27:12Z brief) | Arithmetic on E1/E2, computed 2026-12-12 |
| E4 | B in the brief wave | Wave 2026-12-12T01:26:49Z-2026-12-12T01:27:42Z = 53s; B at +23s, 30s before wave end, 43.4% through | Brief, 2026-12-12; arithmetic 2026-12-12 |
| E5 | B among the 17 allocated flips | Sorted brief times: git35 01:27:06, git6 01:27:08, git39 01:27:10, git31 01:27:12, git32 01:27:14, git13 01:27:17, git37 01:27:19, git34 01:27:21, git16 01:27:23, git47 01:27:25, git48 01:27:27, git42 01:27:29, git20 01:27:32, git43 01:27:34, git46 01:27:38, git44 01:27:40, git21 01:27:42. B is 4th of 17 allocated; allocated span 36s; gaps [2,2,2,2,3,2,2,2,2,2,2,3,2,4,2,2]s, median 2s, mean 2.25s | Brief allocations, 2026-12-12; arithmetic 2026-12-12 |
| E6 | Census after B | Probe 2026-12-12T01:32:52Z: OPEN=0 for the 17 seats (brief). B land->census 340s; wave-end->census 310s; commit->census 495s | Brief, 2026-12-12; arithmetic 2026-12-12 |
| E7 | Landing A chain (measured, predecessor subject) | Row t_2612110222142f56eb; SEEN 626s at SEEN-note 2026-12-11T05:05:40Z; commit c69387c647de 2026-12-11T05:22:29Z; LANDED 2026-12-11T05:27:38Z | studies/own-seen-wave18-1210.md:47 (study date 2026-12-12); git show c69387c647de |
| E8 | Landing A clocks (derived) | Agent leg 626s; SEEN-note->commit 1009s; commit->land 309s; SEEN-note->land wall 1318s; post-note residual 692s | Arithmetic on E7, 2026-12-12 |
| E9 | A vs B commit->land | A 309s (fully in-repo) vs B 155s (git+brief): B is 50.2% of A on this leg only | Arithmetic on E3/E8, computed 2026-12-12 |
| E10 | What SEEN/READY are in code | Burst lane runs pytest, pushes, then posts `SEEN: pytest ... (agent %d s, ...)` and READY on the next line; `took` is the agent-run seconds | burst/supervisor.py:440-450,448, read 2026-12-12 |
| E11 | Gate records no timing | `_is_seen` is a prefix test; `_had_seen` accepts any SEEN between previous READY and newest READY; neither records a duration or timestamp | superleader/land_gate.py:50-51,74-81, read 2026-12-12 |
| E12 | Lane drops note times | `notes_of` keeps `by`+`note`, drops the event `at`, so B's SEEN/READY stamps are not recomputable from this lane in this checkout | burst/supervisor.py:101-105, read 2026-12-12 |
| E13 | B legs censored | SEEN stamp, READY stamp, agent-seconds and evid sha for row t_261212004539ea6ef2: 0 in-repo hits (row id appears only as predecessor-study metadata). Ordering bound only: push precedes SEEN precedes READY precedes LANDED (E10), and READY follows the 2026-12-12T01:24:37Z commit, so READY->land is in (0, 155]s | Grep 2026-12-12; burst/supervisor.py:443-450 |
| E14 | Fleet state at freeze (context) | At the 2026-12-12T01:32:52Z census (brief): 26 READY rows still awaited lander verdicts, 7 HELP-blocked rows stayed blocked; git4 READY stands with its row still blocked. Cited as state at freeze, not re-measured in-repo | This row's brief, 2026-12-12 |

## Findings

**F1 - A and B are different landings; merging them is the live error.**
Landing A (E7) is the 2026-12-11 subject chain inside the predecessor study:
SEEN 626s -> LANDED 2026-12-11T05:27:38Z, evid c69387c647de. Landing B (E1/E2) is
that study row's own landing on 2026-12-12: commit 6f9253f at 2026-12-12T01:24:37Z,
LANDED 2026-12-12T01:27:12Z brief-relayed. Any sentence of the form "row
t_261212004539ea6ef2 landed at 05:27:38Z" swaps A's instants onto B's row id.

**F2 - B's chain timing is one measured leg, one bounded leg, two censored legs.**
commit->land = 155s is computable, but mixes a git-measured commit instant (E2)
with a brief-relayed land instant (E1), so it inherits brief error bars (E3).
READY->land is bounded in (0, 155]s by code order (E10/E13): READY is posted after
push, which is after the commit exists. SEEN->READY and agent-seconds for B cannot
be computed at all: the stamps are absent in-repo (E13) and the lane drops note
times (E12). Estimating a split of the 155s would invent the two numbers this
question asks for.

**F3 - B's wave position is early-mid, with the denominator doing the work.**
+23s into the 53s brief wave is 43.4% (E4). Among the 17 allocated flips whose
times the brief lists, B is 4th (E5) and the first allocated flip (git35,
2026-12-12T01:27:06Z) sits +17s after the stated wave start, leaving the first
17s and 8 of the 25 flips unlisted: B's rank among all 25 is censored by the
allocation list itself. Quote "+23s / 53s, 4th of 17 allocated" or say rank
unknown — never a bare "4th of 25".

**F4 - The ~2s allocated gaps describe the drain, not seat speed.**
The 17 allocated landings span 36s with median gap 2s and mean 2.25s (E5), close to
the brief wave's 53s over 25 flips (24 intervals, mean 2.21s if endpoints are the
first/last flips). That cadence is consistent with a sequential lander draining a
READY queue; E14 shows 26 READY rows still queued at census. Flip order inside such
a drain tracks queue order, so B landing 4th is evidence about its queue position,
not about git31's agent-seconds (which are censored for B, E13). For landing A the
mirror result held: longest SEEN landed early because it committed first
(predecessor F2, 2026-12-12).

**F5 - A vs B is comparable on exactly one leg.**
commit->land shrank from 309s (A, E8) to 155s (B, E3), 50.2% (E9). Every other A
clock (agent 626s, wall 1318s, residual 692s) has no B counterpart in-repo, so no
"git31 got faster/slower" claim survives: A's wall was 52.5% post-SEEN residual,
and for B that residual is inside the censored 155s. Census timing (E6) closes the
story: 340s after B landed, the probe read OPEN=0 for all 17 seats — the zeroed
seats this fill17 cohort restores are a consequence of the wave, however B's own
legs split.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief t_2612120133160111a6 (fill17 cycle119): B LANDED 2026-12-12T01:27:12Z, wave window, census probe, 17 allocated land times | 2026-12-12 | data, 0d | E1, E4-E6, E14 |
| S2 | studies/own-seen-wave18-1210.md (row t_261212004539ea6ef2, git31 fill27): landing A chain E1-E16, three-clock split | 2026-12-12 | study, 0d | E7, E8, F1, F4 |
| S3 | studies/own-seen628-wave18-1210.md (git33 twin): READY stamps absent, legs bounded only | 2026-12-12 | study, 0d | E13, F2 |
| S4 | git show 6f9253ff114b (B commit, row t_261212004539ea6ef2 in subject) | 2026-12-12 | artifact, 0d | E2, E3 |
| S5 | git show c69387c647de (A evid commit, 2026-12-11T05:22:29Z) via S2 | 2026-12-11 | artifact, 1d | E7-E9 |
| S6 | burst/supervisor.py:101-105,440-450 at HEAD 73d19559f212 | 2026-12-12 read | tool/code, 0d | E10, E12, E13 |
| S7 | superleader/land_gate.py:50-51,74-81 at HEAD 73d19559f212 | 2026-12-12 read | tool/code, 0d | E11 |
| S8 | tools/study_freshness_check.py:30,65-77 (60-day tool/data, 2-year method classes) | 2026-12-12 read | tool, 0d | tally below |
| S9 | git show 73d19559f212 (HEAD freeze anchor, 2026-12-12T01:52:47Z) | 2026-12-12 | artifact, 0d | freeze |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class
(tools/study_freshness_check.py:30 sets 60 days; method sources get 2 years, :65-77).
Proven math (not counted): interval subtraction, median/mean, percentages, any age.
No external sources were needed; board notes are absent from this clone (E12/E13).

## Ranked conclusion (first = do first)

1. **R1 - Label every leg's source class before quoting any duration.** Per leg:
   in-repo measured (git instant), brief-relayed (brief instant), derived
   (arithmetic on named instants), or censored (bounded only). A chain number
   without its leg labels is not evidence (E3, E13, F2).
2. **R2 - Never merge landing A with landing B.** Cite row id + calendar date +
   evid/commit sha together; A = row t_2612110222142f56eb, 2026-12-11,
   c69387c647de; B = row t_261212004539ea6ef2, 2026-12-12, 6f9253f (E1, E2, E7, F1).
3. **R3 - When SEEN/READY stamps are censored, publish commit->land and bound
   READY->land by code order; never split the remainder.** B: 155s measured-bounded,
   READY->land in (0, 155]s (E3, E13). An estimated split is an invented number.
4. **R4 - Fix the plumbing once: keep board-note `at` epochs through `notes_of`.**
   burst/supervisor.py:101-105 drops event times (E12); until it keeps them, every
   SEEN-chain study in this lane is censored the same way B is.
5. **R5 - Report wave position with its denominator.** "+23s of 53s; 4th of 17
   allocated; rank of 25 censored (8 unlisted, first 17s unlisted)" — a bare rank
   or bare offset misstates what E4/E5 actually measure (F3).
6. **R6 - Read flip gaps as lander cadence, not seat speed.** Median allocated gap
   2s describes a sequential drain of the READY queue (E5, E14); per-seat speed
   claims need a leg that survives R1, which B's agent-seconds do not (F4).

First executable step: **R1+R3** on the next landing study — an evidence table with
one source-class label per leg (R1) and commit->land published with censored legs
bounded, not split (R3); check with the grep in CHECK below.

## Risks and open questions

- E3's 155s inherits brief accuracy: if the brief's 2026-12-12T01:27:12Z is a
  rounded or batch-stamped land instant, the true commit->land moves by that error;
  no in-repo land timestamp for B exists to settle it (E1, E13).
- E13's READY->land bound assumes the burst order at burst/supervisor.py:443-450
  (push, then SEEN, then READY) held for row t_261212004539ea6ef2; the commit at
  2026-12-12T01:24:37Z precedes READY under that order, but B's actual notes are
  absent from this clone.
- Wave-start discrepancy stands: brief window opens 2026-12-12T01:26:49Z yet the
  first allocated flip is 2026-12-12T01:27:06Z (git35, "first flip of wave 2").
  Whether flips in the first 17s belong to a prior wave or to unlisted rows of
  the 25 is not decidable from the allocation list (E4, E5).
- E14's 26 READY / 7 HELP-blocked state is brief-relayed at the
  2026-12-12T01:32:52Z census freeze; by this study's HEAD freeze
  (2026-12-12T01:52:47Z, S9) it may already have moved.

## FILES

- studies/git31-seen-wave18-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

Measured 2026-12-12 in this worktree (HEAD 73d19559f212), before commit:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-seen-wave18-landing-1212.md`
  returned **52** dated lines (Done-when 1 threshold: at least 5). PASS.
- `python3 tools/study_freshness_check.py studies/git31-seen-wave18-landing-1212.md`:
  dated=12, oldest = 2026-12-11, reference = study date 2026-12-12, exit 0. PASS.
- `python3 -m pytest -q`: 5069 passed, 4 skipped, 309 xfailed in 75.20s. PASS.
- Arithmetic recomputed from E1/E2/E5 instants (not copied): commit->land 155s;
  wave span 53s, B offset +23s (43.4%), 30s to wave end; allocated span 36s,
  B 4th of 17, gaps median 2s / mean 2.25s; land->census 340s, wave-end->census
  310s, commit->census 495s; A-vs-B commit->land 309s vs 155s (50.2%) — all match
  the tables above.
- `git status` at commit shows only this studies file added by this row
  (harness-edited opencode.json excluded, per burst/supervisor.py:430 precedent).
