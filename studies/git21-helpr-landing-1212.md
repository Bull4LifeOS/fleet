# SL-GOAL study: git21 own-help-r-path landing, last flip of the 25-wave — chain + flip-order evidence (fill17)

Study date: 2026-12-12
Seat: git21 · This row: `t_261212013315acfa7d` (SL-GOAL fill17, cycle119
replacements) · Subject row: `t_26121200452052bd22`
(`own-help-r-path-1210`, landed 2026-12-12T01:27:42Z per this row's brief)
· Slug: `git21-helpr-landing-1212`

Freeze: git/clone scan measured 2026-12-12T01:55:31Z this run (1669 s
after the subject LANDED clock); brief-supplied clocks (wave window,
leader probe, every allocation LANDED second) are labelled B wherever
used — they have 0 hits in this clone pre-write (`01:27:42` grep over
`studies/*.md` measured this run). Scan HEAD `73d1955`, branch
`burst/t_261212013315acfa7d`, 164 files in `studies/` pre-write.
Stand-down (done-when 0): `studies/git21-helpr-landing-1212.md` absent
and `git log main --oneline -- studies/git21-helpr-landing-1212.md`
empty this run, so no other row landed this file first — proceed.

FILES: studies/git21-helpr-landing-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: from this row's brief — seat git21 holds zero open goals after
  its just-landed row `t_26121200452052bd22` landed 01:27:42Z, the
  last flip of the 25-row burst wave (2026-12-12T01:26:49Z-01:27:42Z,
  53 s). Build this row's note chain with timestamps, price the
  flip-order evidence against the 16 sibling allocations, >=5 dated
  sources, ranked conclusion (first = do first). Done-when: evidence
  table (row ids + timestamps), `git status` shows only this one
  studies file added, READY note names branch/sha + CHECK output.
  Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git21-helpr-landing-1212.md` >= 5 (red pre-write: file
  absent, grep exit 2, measured this run).
- BEST: update-only reuse. The subject study already exists in-tree
  (`studies/own-help-r-path-1210.md`, 2026-12-12; commit `6987594`);
  this file adds only what it cannot contain: the landing itself.
  Flip-order reading follows the fill12-burst-first precedent
  (`studies/own-fill12-burst-first-1210.md:93-99,138-145`, 2026-12-11:
  landing order = commit order, not filing/SEEN order), and the
  land -> zero-census -> refill chain follows the fill7 update
  (`studies/own-fill7-landed-update-1210.md:87-118`, 2026-12-11).
  Gap held here: hub SEEN/READY instants for the subject row are n/p
  in this clone, so the middle legs stay censored, never invented.
- DATA: (G, measured this run) subject commit `6987594` at
  2026-12-11T20:25:02-05:00 = 2026-12-12T01:25:02Z; all 17 allocation
  commits and the 8 preceding wave commits in the 01:24:19-01:25:02Z
  window (25 commits, flip-order table below); row-id filing decodes.
  (B, this row's brief) wave 01:26:49-01:27:42Z / 25 flips, leader
  probe 2026-12-12T01:32:52Z OPEN=0 per listed seat, 17 allocation
  LANDED seconds, 26 READY rows awaiting verdicts at census, 7
  HELP-blocked. (D) stdlib-datetime intervals recomputed this run.
  Provenance key: **B** brief-supplied hub clock · **G** measured in
  this clone · **D** derived arithmetic on labelled inputs.
- PLAN: (1) subject chain filed -> commit -> LANDED -> probe ->
  this refill row, pricing only clocked legs; (2) 17-row flip-order
  table (filed/commit/LANDED/lag) + concordance counts vs filing;
  (3) 25-commit window count vs the brief's 25 flips, conditional;
  (4) ranked flip-order evidence rules; (5) checker sub-agent runs
  brief CHECK + freshness + full suite.
- DONE-10/10: this file exists non-empty; brief CHECK count >= 5
  recorded in Check lines; every dated source inside its age class
  (`tools/study_freshness_check.py` exit 0, no STALE); evidence table
  carries row ids + timestamps with B/G/D labels and n/p cells named;
  ranked conclusion (first = do first); commit diff lists this one
  studies file only; full-suite last line recorded with READY. The
  STUDY note ships inside this file by in-tree precedent
  (`tools/test_study_door.py`, named by the kit FIRST-GO rule, does
  not exist in this checkout; `tools/` holds only the freshness
  checker — verified this run).

## Question

Subject row `t_26121200452052bd22` (seat git21's `own-help-r-path`
study) LANDED at 2026-12-12T01:27:42Z per this brief — `17th of the
17` zeroed-seat allocations and, per the brief's wave frame, the
25th and last flip of a 25-row wave in 53 s. **What is the row's
clocked chain, and what does its last position actually prove —
seat speed, filing order, or drain position?**

One-sentence answer: **the chain prices filed->commit (2382 s) and
commit->LANDED (160 s, filed->LANDED 2542 s); flip order equals
commit order seat-for-seat (136/136 concordant pairs, n=17) while
filing order is near-chance against it (76/60, tau 0.118) — so last
flip is a drain-position fact about the latest commit in a 25-commit
window (01:24:19-01:25:02Z), not a verdict on this seat, and the
SEEN/READY legs stay n/p until read off the hub notes.**

## Evidence boundary (read before the tables)

- **In this clone (G):** row-id filing decodes; every commit sha +
  committer clock in the flip-order and window tables; the subject
  study's contents (`studies/own-help-r-path-1210.md`) and its
  predecessor personal-row clocks (`tests/test_own_help_blocked_path_1210.py`,
  2026-12-11).
- **From this row's brief only (B):** the wave frame
  2026-12-12T01:26:49Z-01:27:42Z and "25 flips / 53 s"; each
  allocation's LANDED second; the leader probe
  2026-12-12T01:32:52Z with OPEN=0 for the 17 seats; "26 READY rows
  still await lander verdicts" and "HELP-blocked 7" at the cycle119
  census. `01:27:42` has 0 pre-write hits in `studies/*.md` in this
  clone (measured this run), so no B clock is re-derived here.
- **Consequence:** LANDED seconds for the 8 non-allocated wave rows
  are n/p. Their count matching the 25-commit window (below) is a
  derived conditional, not 8 read-back verdicts. No per-row
  SEEN/READY hub instant for the subject row exists in-tree.

## Evidence table — subject chain (git21)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | Subject row `t_26121200452052bd22` filed | 2026-12-12T00:45:20Z | Row-id decode (2nd-earliest filing of the 17; see flip table) | G/D |
| E2 | Subject personal predecessor `t_261211022205d0d2a7` | READY 2026-12-11 04:16:32Z -> HELP 04:22:32Z -> repeat 04:36:38Z | The HELP-blocked row the subject study updates; arcs 360 s / 846 s computed in predecessor. Context only — not this row's chain | G/B (`tests/test_own_help_blocked_path_1210.py:264-266`) |
| E3 | Subject commit `6987594614b6` (`own-help-r-path-1210`, 1 file, 331 insertions) | 2026-12-11T20:25:02-05:00 = 2026-12-12T01:25:02Z | Latest commit of the 25-commit window; E1->E3 = 2382 s (39m42s, computed) | G |
| E4 | Subject row LANDED | 2026-12-12T01:27:42Z | Last flip of the 25-wave (wave = 2026-12-12T01:26:49Z-01:27:42Z, 53 s); E3->E4 = 160 s; E1->E4 = 2542 s = 2382 + 160 (computed) | B; intervals D |
| E5 | Leader probe | 2026-12-12T01:32:52Z | OPEN=0 for git21 (and the other 16 listed seats); E4->E5 = 310 s | B; interval D |
| E6 | This refill row `t_261212013315acfa7d` filed | 2026-12-12T01:33:15Z | Row-id decode; E5->E6 = 23 s — the fill17 refill that ends this seat's measured zero | G/D |
| E7 | Subject SEEN / READY hub instants | n/p | No in-tree carrier quotes them (grep: subject id hits only `studies/own-help-r-path-1210.md` pre-write, measured this run); filed->SEEN and SEEN->READY legs censored, refused not estimated | G (absence measured) |
| E8 | Clone / stand-down state | measured 2026-12-12T01:55:31Z, HEAD `73d1955` | `studies/git21-helpr-landing-1212.md` absent; `git log main` for the slug = 0 lines; 164 files in `studies/`; `tools/test_study_door.py` absent | G |

## Flip-order table — the 17 allocations (B LANDED seconds, G commits)

| Pos | Seat | Subject row | Filed (G decode) | Commit (G, UTC) | Commit sha | LANDED (B) | Commit->LANDED (D) |
|---|---|---|---|---|---|---|---|
| 9/25 | git35 | `t_261212004846a5a99e` | 2026-12-12T00:48:46Z | 01:24:32Z | `41db765` | 01:27:06Z | 154 s |
| 10/25 | git6 | `t_26121121524521ea6a` | 2026-12-11T21:52:45Z | 01:24:34Z | `6ac1ded` | 01:27:08Z | 154 s |
| 11/25 | git39 | `t_261212004549cf078a` | 2026-12-12T00:45:49Z | 01:24:36Z | `fc25496` | 01:27:10Z | 154 s |
| 12/25 | git31 | `t_261212004539ea6ef2` | 2026-12-12T00:45:39Z | 01:24:37Z | `6f9253f` | 01:27:12Z | 155 s |
| 13/25 | git32 | `t_261212004541282886` | 2026-12-12T00:45:41Z | 01:24:39Z | `6ba8b74` | 01:27:14Z | 155 s |
| 14/25 | git13 | `t_2612120048385ea68d` | 2026-12-12T00:48:38Z | 01:24:41Z | `8bb5549` | 01:27:17Z | 156 s |
| 15/25 | git37 | `t_261212004848a8f008` | 2026-12-12T00:48:48Z | 01:24:43Z | `293b3fc` | 01:27:19Z | 156 s |
| 16/25 | git34 | `t_2612120045443406d3` | 2026-12-12T00:45:44Z | 01:24:44Z | `176e4e3` | 01:27:21Z | 157 s |
| 17/25 | git16 | `t_261212004841fa3315` | 2026-12-12T00:48:41Z | 01:24:46Z | `2551481` | 01:27:23Z | 157 s |
| 18/25 | git47 | `t_26121200455749ec04` | 2026-12-12T00:45:57Z | 01:24:49Z | `9f25d89` | 01:27:25Z | 156 s |
| 19/25 | git48 | `t_261212004558c9c3ac` | 2026-12-12T00:45:58Z | 01:24:50Z | `771202b` | 01:27:27Z | 157 s |
| 20/25 | git42 | `t_26121200455208fc78` | 2026-12-12T00:45:52Z | 01:24:52Z | `e00a22b` | 01:27:29Z | 157 s |
| 21/25 | git20 | `t_261212004519d7cb35` | 2026-12-12T00:45:19Z | 01:24:54Z | `1cd0c6c` | 01:27:32Z | 158 s |
| 22/25 | git43 | `t_261212004851832a99` | 2026-12-12T00:48:51Z | 01:24:56Z | `5489719` | 01:27:34Z | 158 s |
| 23/25 | git46 | `t_2612120048533b5001` | 2026-12-12T00:48:53Z | 01:24:58Z | `80781df` | 01:27:38Z | 160 s |
| 24/25 | git44 | `t_261212004554938d9e` | 2026-12-12T00:45:54Z | 01:25:00Z | `8e318fc` | 01:27:40Z | 160 s |
| **25/25** | **git21 (head)** | `t_26121200452052bd22` | 2026-12-12T00:45:20Z | 2026-12-12T01:25:02Z | `6987594` | **2026-12-12T01:27:42Z** | **160 s** |

Positions 9-25 of 25 are read off the brief wave frame (first flip
01:26:49Z, git35 — brief-flagged first flip of "wave 2" — at
01:27:06Z): the 8 positions before git35 are the non-allocated flips,
whose LANDED seconds are n/p (next section). All intervals in the
last column recomputed this run (D).

Ordering arithmetic (D, recomputed this run):

- Commit order = LANDED order for all 17: **136/136 concordant
  pairs, 0 discordant** (n=17, every pair checked).
- Filing order vs LANDED order: **76 concordant / 60 discordant**
  of 136 (Kendall tau = (76-60)/136 = 0.118) — near-chance. Filing
  order is `git6, git20, git21, git31, git32, git34, git39, git42,
  git44, git47, git48, git13, git16, git35, git37, git43, git46`;
  it interleaves the two filing batches (00:45:19-00:45:58Z and
  00:48:38-00:48:53Z, plus git6 filed 2026-12-11T21:52:45Z) that the
  commit order scrambles.
- Commit->LANDED lags: min 154 s, max 160 s, spread 6 s, mean
  156.7 s, median 157 s (n=17). Commit gaps in landing order sum
  30 s over 16 gaps (mean 1.9 s); LANDED gaps sum 36 s (mean 2.25 s)
  — the drain runs slightly slower than the commits arrived, which
  is why the lag creeps 154 -> 160 s down the queue.
- Filed->LANDED (D): git21 2542 s is the largest of the 16 rows
  filed 2026-12-12 (next git20 2533 s) despite filing 2nd-earliest —
  early filing + last commit position compound. git6 (12863 s,
  filed the previous evening) is excluded from that same-day
  comparison, stated, not pooled.
- Wave frame (B): 25 flips / 53 s = mean gap 2.21 s; the 17
  allocations span 36 s of it (01:27:06-01:27:42Z).

## The 25-commit window (G) — count match, positions conditional

All commits with committer clock in 2026-12-12T01:24:19Z-01:25:02Z
(UTC conversion of the -05:00 face clocks), measured this run:
**exactly 25 commits, span 43 s, gaps 1-3 s**. The first 8 precede
git35 and are prior to every allocation, in this order: git17
`16ffac0` 01:24:19Z, git18 `eab287b` 01:24:20Z, git33 `299c8c6`
01:24:22Z, git19 `13c56eb` 01:24:23Z, git11 `fee5bf2` 01:24:25Z,
git40 `4595c56` 01:24:27Z, git45 `44b56b0` 01:24:28Z, git36
`4eaeb16` 01:24:30Z. Then the 17 allocation commits above.

- Window count (25) = brief wave count (25 flips) (G+B). Wave start
  01:26:49Z (B) is 150 s after the first window commit and 107 s
  after the last (D) — the drain starts after the commit burst ends.
- Conditional reading, labelled as such: if the 8 non-allocated
  flips drained in the same commit order (proven for the 17,
  Finding 1), they occupy wave positions 1-8 in the commit order
  listed, and git35's 01:27:06Z is position 9 after 17 s. Their
  individual LANDED seconds are **not** read back here — 8 send-side
  clocks do not become 8 verdicts by analogy (LANE-READ discipline).
- What would falsify the conditional: any hub LANDED second for
  git17/git18/git33/git19/git11/git40/git45/git36 outside
  01:26:49-01:27:06Z, or out of commit order. Until read, score the
  flip-order claim on n=17, not n=25.

## Findings

1. **Flip order is drain/commit order, exactly (n=17).** 136/136
   concordant pairs, 0 discordant, between commit clock (G) and
   brief LANDED second (B) — the same law the fill12 burst showed
   at n=5 (`studies/own-fill12-burst-first-1210.md:93-99`). Last
   flip = last commit of the window, full stop: git21 committed
   last (01:25:02Z) and flipped last (01:27:42Z).
2. **Filing order carries no signal here (tau 0.118, n=17).** The
   2nd-earliest filer (git21, 00:45:20Z) landed last; the
   earliest same-day filer (git20, 00:45:19Z) landed 21st; git6,
   filed ~3 h before the same-day batches, landed 10th. Any
   "filed first, landed first" or seat-speed reading of this wave
   is refuted by its own clocks.
3. **Last position cost this row 6 s, not minutes.** Lag spread
   across the whole 17 is 6 s (154-160 s); git21's 160 s is the
   maximum but by 0-6 s over every sibling. Its filed->LANDED
   total (2542 s) is the same-day cohort maximum only because the
   filed->commit leg (2382 s) was the longest — a claim/READY-time
   fact, not a drain fact. Position and total answer different
   questions (predecessor rule, `own-fill12-burst-first-1210.md:142-145`).
4. **The subject chain's priced legs are the ends; the middle is
   censored.** Filed->commit 2382 s and commit->LANDED 160 s are
   clocked (G+B). SEEN/READY hub instants are n/p (E7), so no
   "slow to SEEN" or "READY waited N" claim survives for this row.
   The predecessor personal row (E2) is context, not a substitute
   leg: its READY->HELP clocks belong to a different row id and a
   different day.
5. **The zero is the land's shadow, refilled in 23 s of clock (B/G).**
   LANDED 01:27:42Z -> probe OPEN=0 01:32:52Z (310 s, B) -> this
   row filed 01:33:15Z (23 s after probe, G decode). Elapsed is
   not zero-duration (fill7 discipline): whether git21 held zero
   continuously is censored between E4 and E6, but the refill
   row's own filing decode bounds the measured zero reading at
   the probe freeze. Census-state at freeze (B): 26 READY rows
   still awaited verdicts and 7 seats stayed HELP-blocked — cite
   as census state, not as transitions proved here.
6. **Honest negatives.** (a) 8 non-allocated LANDED seconds n/p —
   positions 1-8 conditional only. (b) Subject SEEN/READY n/p (E7).
   (c) Commit clocks are git committer clocks at -05:00 face;
   hub clocks are B — same-zone subtraction guarded by stating
   both, per precedent. (d) One wave, one drain: rules below are
   calibrated on n=17 priced pairs + a 25-count match, and must be
   re-measured next wave before treated as settled. (e) This study
   reads no board DB (absent from this clone); nothing here claims
   a live read.

## Proven math (flagged, any age — not counted as dated sources)

- **Concordance counting**: for n=17 the pair total is
  17*16/2 = 136; tau = (C-D)/(C+D) is a pure order statistic on
  the labelled clocks above, recomputed this run.
- **FIFO invariance**: a queue that serves in arrival (commit)
  order preserves that order exactly regardless of service-gap
  jitter; the 6 s lag creep is the jitter's accumulation, not
  reordering. Finding 1 measures exactly this shape.

## Sources

Reference date is the study date at the top of this file
(2026-12-12). Age classes per `tools/study_freshness_check.py:73-77`:
tool within 60 days, method within 2 years. All dated sources below
are fleet artifacts dated 2026-12-11 to 2026-12-12, in-threshold.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: this row's brief — wave frame, 17 LANDED seconds, probe OPEN=0, census counts | 2026-12-12 | row `t_261212013315acfa7d` brief (allocation git21) | tool (60d) | E4-E5, flip table LANDED column, Finding 5 |
| 2 | tool, 2026-12-12: subject predecessor study `own-help-r-path-1210` — chain, freeze discipline, READY-subject framing | 2026-12-12 | `studies/own-help-r-path-1210.md:1-13,326-331`; commit `6987594` | tool (60d) | E3-E4 subject identity |
| 3 | tool, 2026-12-12: git log window this run — 25 commits 01:24:19-01:25:02Z with shas, all 17 allocation commits matched | 2026-12-12 | `git log --all` measured this session; HEAD `73d1955` | tool (60d) | Flip table, 25-window, Finding 1-3 |
| 4 | tool, 2026-12-11: fill12-burst-first precedent — landing order = commit order (n=5), position vs total rule | 2026-12-11 | `studies/own-fill12-burst-first-1210.md:93-99,138-145` | tool (60d) | Findings 1, 3 law |
| 5 | tool, 2026-12-11: fill7 landed-update precedent — land->census->refill chain, elapsed-vs-zero-duration censoring | 2026-12-11 | `studies/own-fill7-landed-update-1210.md:87-118` | tool (60d) | Finding 5 chain shape |
| 6 | tool, 2026-12-11: predecessor personal-row carrier — READY/HELP clocks 2026-12-11 04:16:32Z/04:22:32Z/04:36:38Z | 2026-12-11 | `tests/test_own_help_blocked_path_1210.py:264-266` | tool (60d) | E2 context leg only |

In-threshold count (sources 1-6): 6. Interval/concordance
arithmetic (2382 s, 160 s, 2542 s, 154-160 s lags, 136 pairs,
tau 0.118) was recomputed 2026-12-12 with stdlib datetime; it is
proven arithmetic, labelled D where used, and not counted.

## Ranked conclusion (first = do first)

1. **Read flip order as drain order: check commit order before
   crediting or blaming any seat (first = do first).** Here commit
   order reproduces LANDED order on 136/136 pairs (Finding 1) —
   a wave readout that prints only LANDED seconds credits queue
   position as speed. Print commit sha + clock beside every LANDED.
2. **Report position and total separately, with lags.** git21 is
   last (25/25) with the cohort-max lag by <=6 s and the
   same-day-max filed->LANDED total (2542 s) — three different
   facts. A retro that merges them misranks the tail row.
3. **Publish SEEN/READY instants per row at commit time.** The
   subject chain's middle legs are n/p (E7) solely because no hub
   instant was carried into this clone; one SEEN-clock + READY-sha
   line per row closes it — no new instrumentation.
4. **Score flip-order claims on the read-back n, state the rest
   conditional.** n=17 read back here; the 8 head positions rest
   on a count match (25 commits = 25 flips), not read verdicts.
   State freezes, n and n/p cells on every comparison — a claim
   at n=25 on n=17 evidence manufactures a ranking.
5. **REJECTED: filing-order / early-filer advantage readings.**
   Tau 0.118 (76/60) refutes them for this wave (Finding 2);
   filing batches interleave in commit order. Rank seats by
   commit-order position and priced legs only.

## First executable step

On the next wave this seat observes: write one line per row —
filed (row-id decode), commit sha + clock, SEEN/READY instants
from hub notes, LANDED second — into the wave readout, then apply
rule 1 before any per-seat comment. Check: the readout reproduces
this file's table (git21 2542 s = 2382 s + 160 s; commit order =
landing order 136/136; window count 25 = wave count) from hub
notes + `git log` alone. This row changes no code; its deliverable
is this study.

## Risks and open questions

- **Hub LANDED seconds are B** (0 in-tree hits pre-write, E8). If a
  hub export contradicts a brief instant, the flip table and
  Findings 1-3 must be re-issued, not patched silently.
- **Positions 1-8 are conditional** on the 8 head flips draining
  in commit order (count match only, Finding 6a). The falsifier
  is named in the window section; until read, score n=17.
- **Commit clocks are committer clocks** converted from -05:00
  face values; a same-zone hub/git skew would move lags by that
  skew uniformly — order claims (136/136) survive any uniform
  skew, lag absolutes do not, and are quoted with that bound.
- **Census counts (26 READY awaiting, 7 HELP-blocked) are B**
  at the cycle119 census freeze; no transition into or out of
  them is claimed from this evidence.
- This audit changes no code and no provider/model rule
  (C10/C12 unaffected): it orders existing clocks only.

## FILES

- studies/git21-helpr-landing-1212.md (new; this row's only file)

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-helpr-landing-1212.md`
  -> `50` (exit 0; >= 5 required; 6 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git21-helpr-landing-1212.md`
  -> `studies/git21-helpr-landing-1212.md: dated=17 oldest=2026-12-11 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `git log main --oneline -- studies/git21-helpr-landing-1212.md`
  -> 0 lines pre-write (E8).
- Commit scope: this branch changes only `studies/git21-helpr-landing-1212.md`.
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 190.11s` (checker sub-agent run, exit 0; this row adds no code).

## READY

READY: branch `burst/t_261212013315acfa7d`; branch/sha + CHECK
output recorded on the row note with the READY, per done-when 3.
