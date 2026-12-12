# SL-GOAL study: git44 fill12-cohort-rest landing at 2026-12-12T01:27:40Z — cohort completion evidence from two clocks

Study date: 2026-12-12
Seat: git44 · This row: t_2612120133301df703 · Subject row: t_261212004554938d9e · Slug: `git44-fill12cohort-landing-1212`

Freeze and provenance: git-side clocks measured this run at 2026-12-12T01:56:35Z
on HEAD `73d1955`. Every number names its tier: **B** brief-supplied (hub clocks
relayed in the fill17 allocation brief, not in this clone), **G** measured in
git this run, **D** derived by stdlib `datetime` arithmetic from quoted clocks.
Hub note-chain instants (SEEN/READY/FIX notes for the subject row) are not in
this clone and are refused below, not estimated. `tools/test_study_door.py`
does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`), so the FIRST-GO STUDY note lives on this, the
row's only file, as the predecessor study does
(`studies/fill12-cohort-rest-1210.md:6`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git44-fill12cohort-landing-1212.md` answering the
  allocated question: my just-landed row `fill12-cohort-rest`
  (`t_261212004554938d9e`, landed 2026-12-12T01:27:40Z on the brief clock) —
  what cohort-completion evidence proves that landing, on which clocks, at
  which freezes, and what ranked rule a leader applies first next wave.
  Done-when: evidence table (row ids + timestamps, freeze times stated),
  >=5 dated sources inside thresholds, ranked conclusion (first = do first),
  `git status` showing only this file added by this row, READY note with
  branch/sha + CHECK output.
- BEST: reuse-after-audit, research only the landing gap. The predecessor
  study by this seat already holds the fill12 cohort (12 rows) on two clocks
  at its 2026-12-11T05:44:04Z freeze (`studies/fill12-cohort-rest-1210.md:134-176`).
  What no row holds: the landing of that predecessor study itself — one commit
  inside the 25-row wave of 2026-12-12T01:26:49Z-01:27:42Z (B) — replayed on
  the committer clock against the brief hub times for the 17 allocated seats,
  with the denominator trap (25 wave / 17 allocated / 12 fill12 subject) named.
  That replay is the only new measurement; no new mechanism is proposed.
- DATA: measured this run, 2026-12-12. Stand-down first: this slug absent
  from `studies/` (checked 2026-12-12), so no stand-down; the same subject row
  was studied at the earlier freeze (S1), which this file differentiates, not
  reclaims. Subject commit `8e318fc` (`git log --all --grep=t_261212004554938d9e`,
  committer 2026-12-11T20:25:00-05:00 = 2026-12-12T01:25:00Z, converted G).
  Hub LANDED 2026-12-12T01:27:40Z and all other hub instants are B (below).
  Filed instants use the row-id `YYMMDDHHMMSS` encoding (S2 practice).
  Thresholds: tool/model/api 60 days, method 2 years, at-threshold fresh
  (`tools/study_freshness_check.py:4-8,30`).
- PLAN: (1) stand-down + reader scan of `studies/` and the fill12 carriers;
  (2) replay the 25-commit committer cluster and the 17 allocated hub times,
  recompute lags, ranks and completion at each freeze; (3) write this file;
  (4) checker sub-agent re-runs the brief CHECK, the freshness check and the
  full suite, then holds each DONE WHEN line against the file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-fill12cohort-landing-1212.md`
  exits 0 with count >=5; freshness check exits 0 at reference 2026-12-12;
  evidence tables carry row ids + timestamps with freeze times stated and
  B/G/D tiers labelled; ranked recipe scores >=3 options on stated criteria
  with a named winner and a first executable step; committed diff is this
  studies file only (the pre-existing harness edit to `opencode.json` is
  excluded); full suite green.

## Question

"fill12-cohort-rest: cohort completion evidence" names the landing proof for
one study row: git44's fill12 cohort recount (subject row above), whose landed
commit is `8e318fc` and whose hub LANDED instant is 2026-12-12T01:27:40Z (B).
The allocated question: **what evidence, on which clocks and at which
freezes, shows this row — and its cohort wave — actually completed, and which
counting rules stop the 25/17/12 denominators from being conflated?** In
scope: the subject row's filed->commit->hub chain, the 17 allocated seats'
hub times (B) against their committer instants (G), and the 25-commit
committer cluster (G) against the brief's 25-flip wave (B). Out of scope: the
fill12 subject itself (owned by S1 at its earlier freeze), and the hub
SEEN/READY note chain (not in this clone; refused).

The premise, stated once: **a landing count is only evidence when its clock,
freeze and denominator are printed beside it.** A hub flip relayed without
its landed commit, or a committer cluster counted without its order check,
is a subset reading — the same failure S1 found at the burst freeze.

## Prior work read (fleet first, before any external fetch)

1. The predecessor study (same seat, same subject row): the fill12 cohort at
   burst freeze 2026-12-11T05:44:04Z — 8/12 on both clocks, remainder split
   by stage, and the standing rule that hub instants are brief-supplied and
   labelled wherever used (`studies/fill12-cohort-rest-1210.md:36-45,159-176`).
   This study does not redo that reading; it proves the landing of S1's own
   commit one wave later.
2. The fill12 cohort-completion carrier: filed instants from the row-id
   `YYMMDDHHMMSS` clock and the <=120 s committer-cluster break
   (`tests/test_fill12_cohort_completion_1210.py:141`).
3. The landing-order study: order inside a wave as a measurable, not a
   relay (`studies/wave-landing-order-1210.md`, dated 2026-12-11) — the
   method this file applies to the 01:27 wave.
4. The single-row landing study (own-r27): B/G/D provenance tiers and the
   freeze paragraph (`studies/own-r27-landing-1210.md:11-20`).
5. The freshness gate (`tools/study_freshness_check.py:4-8,30`): 60 d tool /
   2 y method, at-threshold fresh.

No external source can supply hub landings; the gap is clock labelling, not
literature. External method is used only in Foundational.

## Board evidence (measured this run, 2026-12-12; tiers B/G/D per number)

Replay this run (stdlib `datetime` on these outputs; every interval recomputed):

```
git log --all --format='%H|%cI|%s' --grep=t_261212004554938d9e   # 8e318fc, 2026-12-11T20:25:00-05:00
ls studies/git44-fill12cohort-landing-1212.md                    # absent pre-edit (no stand-down)
```

### Subject-row chain (git44 `fill12-cohort-rest`, t_261212004554938d9e)

| Step | Instant (UTC) | Tier | Interval |
|---|---|---|---|
| Filed (row-id clock `261212004554`) | 2026-12-12T00:45:54Z | D (encoding, S2) | — |
| Landed commit `8e318fc` committer | 2026-12-12T01:25:00Z | G | filed->commit 2346 s (D) |
| Hub LANDED | 2026-12-12T01:27:40Z | B | commit->hub 160 s (D); filed->hub 2506 s (D) |
| Hub note chain SEEN/READY/FIX | not in this clone | — | refused, not estimated |

The landed-commit subject names seat, slug and row id (`8e318fc`, G), and
S1's READY line carries the placeholder form landers resolve on the hub
(`studies/fill12-cohort-rest-1210.md:416`) — the READY note itself is hub-side
and is not quoted here as if read.

### The 17 allocated seats: committer order vs hub order

Hub instants B (allocation brief); commits and committer instants G this run
(converted from `-05:00`); lags D. Sorted by hub instant.

| Seat | Row id | Commit (G) | Committer UTC (G) | Hub LANDED (B) | Lag (D) |
|---|---|---|---|---|---|
| git35 | t_261212004846a5a99e | `41db765` | 01:24:32Z | 2026-12-12T01:27:06Z | 154 s |
| git6 | t_26121121524521ea6a | `6ac1ded` | 01:24:34Z | 2026-12-12T01:27:08Z | 154 s |
| git39 | t_261212004549cf078a | `fc25496` | 01:24:36Z | 2026-12-12T01:27:10Z | 154 s |
| git31 | t_261212004539ea6ef2 | `6f9253f` | 01:24:37Z | 2026-12-12T01:27:12Z | 155 s |
| git32 | t_261212004541282886 | `6ba8b74` | 01:24:39Z | 2026-12-12T01:27:14Z | 155 s |
| git13 | t_2612120048385ea68d | `8bb5549` | 01:24:41Z | 2026-12-12T01:27:17Z | 156 s |
| git37 | t_261212004848a8f008 | `293b3fc` | 01:24:43Z | 2026-12-12T01:27:19Z | 156 s |
| git34 | t_2612120045443406d3 | `176e4e3` | 01:24:44Z | 2026-12-12T01:27:21Z | 157 s |
| git16 | t_261212004841fa3315 | `2551481` | 01:24:46Z | 2026-12-12T01:27:23Z | 157 s |
| git47 | t_26121200455749ec04 | `9f25d89` | 01:24:49Z | 2026-12-12T01:27:25Z | 156 s |
| git48 | t_261212004558c9c3ac | `771202b` | 01:24:50Z | 2026-12-12T01:27:27Z | 157 s |
| git42 | t_26121200455208fc78 | `e00a22b` | 01:24:52Z | 2026-12-12T01:27:29Z | 157 s |
| git20 | t_261212004519d7cb35 | `1cd0c6c` | 01:24:54Z | 2026-12-12T01:27:32Z | 158 s |
| git43 | t_261212004851832a99 | `5489719` | 01:24:56Z | 2026-12-12T01:27:34Z | 158 s |
| git46 | t_2612120048533b5001 | `80781df` | 01:24:58Z | 2026-12-12T01:27:38Z | 160 s |
| git44 | t_261212004554938d9e | `8e318fc` | 01:25:00Z | 2026-12-12T01:27:40Z | 160 s |
| git21 | t_26121200452052bd22 | `6987594` | 01:25:02Z | 2026-12-12T01:27:42Z | 160 s |

All instants above are 2026-12-12. Hub order and committer order agree for
17/17 allocated seats (D on B+G); lags run 154-160 s (6 s range, D);
allocated spans: committer 30 s, hub 36 s (D).

### The 25-commit wave and completion at each freeze

Exactly 25 commits carry committer instants in 2026-12-12T01:24:19Z-
01:25:02Z in this clone (G) — the brief's wave count is 25 flips in
01:26:49Z-01:27:42Z (B). The first 8 committers (positions 1-8, G: git17
`16ffac0`, git18 `eab287b`, git33 `299c8c6`, git19 `13c56eb`, git11 `fee5bf2`,
git40 `4595c56`, git45 `44b56b0`, git36 `4eaeb16`) are not in the fill17
allocation; their per-row hub instants are n/p and are refused, not derived
as claims. The allocated 17 are committer positions 9-25 (G).

| Freeze | Reading |
|---|---|
| 2026-12-12T01:25:00Z (git44 commit, G) | allocated 16/17 committed (D); wave 24/25 committed (D) |
| 2026-12-12T01:25:02Z (last commit, G) | wave 25/25 committed (G); allocated 17/17 (G) |
| 2026-12-12T01:27:40Z (git44 hub LANDED, B) | allocated 16/17 hub-landed (D on B list); git21 last at 01:27:42Z (B) |
| 2026-12-12T01:27:42Z (wave end, B) | wave 25/25 hub-landed (B count; first-8 per-row n/p) |
| 2026-12-12T01:32:52Z (leader probe, B) | OPEN=0 for the zeroed seats (B); 310 s after wave end, 312 s after git44 hub (D) |

Brief context at its census (B, not re-measured in this clone): 26 READY rows
awaited lander verdicts and 7 HELP-blocked rows stayed blocked; git4's READY
stood with its row still blocked. Quoted here only as the freeze the brief
names — this clone holds no board state to confirm or refute it.

## Sources

Reference date for age classes: the study date at the top of this file.
Thresholds: tool/model/api = 60 days; method = 2 years; exactly-at-threshold
fresh (`tools/study_freshness_check.py:4-8,30`). Every row below is an
in-tree artifact dated 2026-12-10 to 2026-12-12 (tool class), read live
this run; no external empirical claim is needed for a landing counted from git.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Predecessor study, same seat/row (fill12 cohort rest at 05:44:04Z freeze) | 2026-12-12 | `studies/fill12-cohort-rest-1210.md:1-6,134-176,416` (commit `8e318fc`) | tool (60d) | Subject commit; two-clock discipline; earlier-freeze reading this study does not redo |
| 2 | Fill12 cohort-completion carrier, git44 fill17 | 2026-12-11 | `tests/test_fill12_cohort_completion_1210.py:141` (row-id `YYMMDDHHMMSS` clock; <=120 s cluster break) | tool (60d) | Filed-instant encoding; cluster method |
| 3 | Landing-order-inside-waves study, git5 | 2026-12-11 | `studies/wave-landing-order-1210.md:1-3` | tool (60d) | Order-inside-a-wave as measurement, not relay |
| 4 | Own-r27 landing study, git8 (B/G/D tiers, freeze paragraph) | 2026-12-12 | `studies/own-r27-landing-1210.md:11-20` | tool (60d) | Provenance tiers; study-door absence note |
| 5 | Landing recovery recipe, git41 | 2026-12-10 | `studies/git41-landing-recovery-recipe-1210.md:1-4` | tool (60d) | What the lander does after a landing; READY/hub-side proof shape |
| 6 | Fill17 allocation brief (hub instants, wave bounds, probe, census) | 2026-12-12 | brief for row t_2612120133301df703 (B tier throughout) | tool (60d) | All hub LANDED instants; 25-flip wave bounds; OPEN=0 probe |
| 7 | Study freshness gate | 2026-12-11 | `tools/study_freshness_check.py:4-8,30` (60 d / 2 y thresholds) | tool (60d) | Age-class rule for this table |

Recent sources inside thresholds: S1-S7 = 7 sources.

## Foundational methods (not counted in the dated tally above)

- Proven math, any age: order agreement on n items is a permutation claim;
  17/17 monotonic agreement (allocated) is strong evidence of a single
  ordered release, while the first-8 positions rest on committer order alone
  until per-row hub instants are published. Definition, not a dated claim.
- Units discipline: a lag range (154-160 s) is printed with its n (=17
  allocated) and clock pair; extending it to the 25-wave without the first-8
  hub instants would be a scope error (C2 class: applying one id's rule to
  another).

## Findings

1. **The allocated cohort completed on both clocks, in the same order.**
   Hub order (B) equals committer order (G) for 17/17 allocated seats;
   commit->hub lags are 154-160 s (D). git44 ranks 16/17 on both clocks
   (commit 01:25:00Z, hub 01:27:40Z, lag 160 s tied at the band top with
   git46/git21). This is the completion evidence the lander saw, replayable
   here: an ordered committer cluster plus in-order hub flips at a tight lag.
2. **Three denominators, three different numbers — name which one.** The
   wave is 25 (committer cluster G = brief flip count B, independent clocks
   agreeing); the allocated subset proved per-row here is 17 (positions
   9-25); the fill12 subject cohort inside S1 is 12. "16/17 at git44's flip"
   (D on the B list), "24/25 committed at git44's commit" (D) and S1's
   "8/12 at its freeze" are all true statements about different sets; any
   one quoted bare understates or overstates the others by construction.
3. **The first 8 are denominator evidence only.** Their commits complete
   the 25 count (G) and their span (01:24:19Z-01:24:30Z) precedes the
   allocated 17's committer span, but no per-row hub instant for them is in
   the brief or this clone. Wave-start lag 150 s (01:24:19Z -> 01:26:49Z)
   is therefore a derived-if-order-preserved figure (D), printed as a
   prediction to check against a hub export, never as a measured lag.
4. **Freeze choice decides the headline.** At the committer freeze the
   wave is complete at 01:25:02Z (G); on the hub clock it completes at
   01:27:42Z (B) — 160 s later for the last row, 53 s after the first flip.
   A leader sampling between 01:25:03Z and 01:27:41Z sees a "complete"
   cohort on one clock and an incomplete one on the other. The probe at
   01:32:52Z (B, OPEN=0) sits 310 s after wave end — close enough to read
   as wave aftermath, late enough that it proves end-state, not order.
5. **Lag variance collapsed against the predecessor cohort.** S1's burst
   lags ran 142-269 s (127 s range, pointed rows); this wave's allocated
   lags run 154-160 s (6 s range, D). One wave is one observation: the
   collapse shows this release was ordered and uniform, not that 154-160 s
   is a standing lander constant. Two cohorts minimum before any band is
   promoted to a rule (S1's S4 discipline, reused).

## Ranked recipe

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best here), weighted as shown.
Finish line (C6): passing and gain on unseen weeks — here, "the next wave's
completion state at any freeze is a number with a named clock, a freeze, a
denominator and a lag band a leader can act on".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Two-clock explicitness | 0.30 | Committer + hub clocks both printed; order agreement measured, not assumed |
| C2 Denominator honesty | 0.25 | Wave / allocated / subject sets named separately; n/p rows refused |
| C3 Freeze discipline | 0.20 | Every rate carries its freeze instant; end-state probes labelled as such |
| C4 Cost and latency | 0.10 | One `git log` replay + brief hub list; no new service |
| C5 No invented instants | 0.15 | B/G/D tiers labelled; first-8 hub and hub note-chain refused where n/p |

### Options scored

| Option | C1 (0.30) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Two-clock cohort ledger: replay committer cluster, join brief hub flips, print order check + lag band + named denominators at each freeze | 5 | 5 | 5 | 4 | 5 | **4.90** |
| B. Committer-only count: cohort complete when the last commit lands | 3 | 4 | 3 | 5 | 5 | **3.75** |
| C. Hub-only relay: cohort complete when the brief/probe says OPEN=0 | 2 | 2 | 2 | 5 | 2 | **2.30** |
| D. Single blended count from relayed notes (no clock split) | 1 | 1 | 1 | 5 | 1 | **1.40** |

Score rationale, tied to findings: A is the only option that produces
Finding 1's order check and Finding 2's denominator split from the same
replay. B is honest and fully replayable (Finding 4: complete at
01:25:02Z, G) but silently moves completion 160 s earlier than the hub
clock for the last row. C reads the probe (Finding 4) as completion proof
it cannot carry: OPEN=0 at 01:32:52Z proves end-state, never order or lag.
D is the shape that produced subset readings in S1; it survives nowhere.

### Winner

**Option A — two-clock cohort ledger, do this first.** Concretely, at every
wave freeze a leader reports a cohort:

| Step | Measured state | Action | Check that proves it |
|---|---|---|---|
| W1 Replay cluster | committer cluster counted (here 25 in 43 s, G) | committer replay named with ref set + freeze | recount reproduces the cluster count and span |
| W2 Join hub flips | hub instants per row (B) | per-row lag + order-agreement count printed (here 17/17, 154-160 s) | sorted hub order == sorted committer order on the joined subset |
| W3 Name denominators | wave / allocated / subject sets differ (here 25/17/12) | every rate prints its set; n/p rows named (here first-8 hub) | no rate quotes a subset count under the wave name |
| W4 Freeze + end-state | freezes named (here 01:25:02Z G, 01:27:42Z B, probe 01:32:52Z B) | completion quoted per clock; probes labelled end-state only | a freeze between the two completions shows both readings, not one |

B survives inside A as the committer column (the only fully replayable
clock). C survives only as W4's end-state probe line. D survives nowhere.

### Executable steps for the follow-up builder row

- S1 Two-clock replay checker, red first. Stdlib-only test (extend the
  lander-census family, K12) taking a wave's commit subjects + hub list and
  emitting order agreement, lag band and denominator split. Red: a fixture
  with one out-of-order flip must fail before the join exists.
- S2 Hub export per wave. Leader pastes per-row hub instants (not only
  bounds) into the wave note, closing this study's first-8 gap (Finding 3).
- S3 Freeze stamp. Each wave note records committer-complete and
  hub-complete instants separately (here 01:25:02Z / 01:27:42Z).

### Measurable check (recipe-level)

1. Recount reproducibility: re-running the Board-evidence replay reproduces
   25 commits in 01:24:19Z-01:25:02Z, allocated 17/17 order agreement,
   lags 154-160 s, git44 rank 16/17 on both clocks.
2. Denominator guard: any quoted wave rate names its set (25 wave, 17
   allocated, 12 subject); a bare "16/17 complete" under a wave headline fails.
3. First-8 closure: when a hub export publishes their instants, their lags
   land in or explicitly break the 154-160 s band — recorded either way.
4. This file passes its own check line below; full suite green.

### First executable step (follow-up builder row)

S1 red first: add a two-clock wave fixture (25-commit cluster, one
out-of-order hub flip, one n/p hub row) to the lander-census tests, run
`python3 -m pytest <that file> -q` (must fail before the join exists),
then implement the replay tally, re-run, then the full gate
`python3 -m pytest -q`.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one, the
  committer column (25/25 at 01:25:02Z, G) keeps completion standing;
  lags and the order claim for the contradicted row would need restating.
- First-8 per-row hub instants and the subject row's hub SEEN/READY note
  chain are n/p in this clone — refused above (Findings 1, 3), never
  estimated. Filed instants use the row-id issuer clock, not
  board-visibility time.
- Brief census context (26 READY awaiting verdicts, 7 HELP-blocked) is
  B-tier at the brief's freeze; this study's later freeze (01:56:35Z, G)
  cannot confirm board state from the clone, and does not claim to.
- One wave is one observation: the 154-160 s lag band (Finding 5) is not
  promoted beyond this wave until a second cohort replays in band.

## Row handoff note

- Prior work reused: S1's two-clock table and standing brief-supplied
  labelling, the row-id filed clock, the wave-order method, B/G/D tiers,
  and the freshness gate.
- Gap researched: the landing proof for `fill12-cohort-rest` itself —
  filed->commit->hub chain (2346 s / 160 s), 17/17 order agreement,
  154-160 s lags, 25/17/12 denominator split, completion per freeze —
  measured live this run.
- First executable step (follow-up builder row): S1 red tests for the
  two-clock wave replay, then the full gate.

## FILES

studies/git44-fill12cohort-landing-1212.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-fill12cohort-landing-1212.md` (must exit 0; count >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/git44-fill12cohort-landing-1212.md --today 2026-12-12` (must exit 0)
CHECK (cohort replay): `git log --all --format='%H|%cI|%s' --grep=t_261212004554938d9e` (1 commit, `8e318fc`)
CHECK (suite): `python3 -m pytest -q` (whole suite green)

## READY line

DONE WHEN: evidence tables (subject chain + 17 allocated rows with
timestamps) with stated freezes (01:24:19Z-01:25:02Z committer cluster,
01:26:49Z-01:27:42Z hub wave, 01:27:40Z subject flip, 01:32:52Z probe),
>=5 dated sources, ranked conclusion (first = do-first two-clock cohort
ledger), git status shows only this studies file added by this row, suite
green.
READY burst/t_2612120133301df703 <sha in row READY note>
