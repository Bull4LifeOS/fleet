# Own SEEN 626s in wave18: long final leg, early land — profile vs the wave distribution

Study date: 2026-12-12
Row: t_261212004539ea6ef2 (git31, SL-GOAL fill27 cycle113 replacements)
Slug: studies/own-seen-wave18-1210.md
Question: my landed row carried SEEN 626s -> LANDED 2026-12-11T05:27:38Z (evidence
c69387c647de). How long is 626s against the wave18 distribution I can compute here,
which clock does 626s belong to, and did the long leg make the landing late?

Freeze: wave18 lands 2026-12-11T05:27:27Z-05:28:19Z; checker END freeze
2026-12-11T05:30:33Z; reader scan 2026-12-11T05:27Z. This study froze at HEAD
bdd9f42ca994 on 2026-12-12. Stand-down probe: this file absent and slug grep 0 hits
before writing — no same-file landing from another row, so this row proceeds.
Predecessors cited, not duplicated: `studies/own-seen626-landing-1210.md` (git31
fill17, carried in tests/test_own_seen626_landing_1210.py) and the git33 twin study
(tests/test_own_seen628_landing_1210.py). This is the fill27 update: fuller cohort
clocks (commit times from git), the carrier definition conflict settled, and the
date discrepancy in one carrier flagged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Profile my own 626s SEEN case against the wave18 distribution computable in
  this clone; separate the three clocks (agent-seconds, SEEN-note-to-land wall,
  commit-to-land lag); state coverage honestly; rank rules for reading a "long SEEN"
  next wave, first = do first.
- **BEST**: 626s is 2nd-highest of the 5 explicitly quoted wave18 SEEN values (n=5,
  median 408s), yet the row landed +11s into the 52s window. The long leg did not make
  it late: post-SEEN residual (692s) beat the leg itself (626s), and land order tracks
  commit/enqueue order, not SEEN length. One carrier mislabels agent-seconds as a
  note-to-land interval; code settles it.
- **DATA**: Brief-supplied wave18 figures (fill17/fill27 allocations, dated 2026-12-11
  and 2026-12-12) as carried in the test carriers under Sources; in-repo git commit
  timestamps for the five evidence shas (read 2026-12-12); SEEN writer and land gate in
  code. No board-note export exists in this clone (0 hits for the wave18 clocks in
  studies/), so no figure is invented and every wave18 number is labelled brief-supplied.
- **PLAN**: (1) Pin what 626s measures in code. (2) Compute the explicit-SEEN
  distribution (n=5, sensitivity n=6) and the three-clock split for my row and twins.
  (3) Resolve the two carrier discrepancies (definition, date). (4) Rank reading rules.
- **DONE-10/10**: Evidence table with row ids + timestamps / artifact + at-time for
  every number; >=5 dated sources; ranked conclusion first = do first; CHECK section
  carries measured output, not a claim.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Own landed row | Row t_2612110222142f56eb; commit c69387c647de at 2026-12-11T05:22:29Z ("SEEN+READY pairing rate [fill24]", git31); LANDED 2026-12-11T05:27:38Z; SEEN 626s at SEEN-note 05:05:40Z | git show c69387c647de (2026-12-11T00:22:29-05:00); fill17/fill27 brief allocations 2026-12-11/2026-12-12 |
| E2 | Twin row (git33) | Row t_2612110222166a1850; commit 7cddfc8923ef at 05:23:00Z; SEEN 628s at 05:05:47Z -> LANDED 05:27:42Z | git show 7cddfc8923ef; brief allocations 2026-12-11 |
| E3 | Sibling explicit SEEN values | git1 408s, commit c3b24d4e65de 05:24:15Z, LANDED 05:27:55Z (row t_26121103524335eef9); git9 296s, commit 2112788faa06 05:24:52Z, LANDED 05:28:08Z (row t_2612110449412f3649); git46 274s, commit aaacd3c21385 05:25:10Z, LANDED 05:28:19Z last of 18 (row t_261211043049eaec7d) | git show per sha; brief allocations 2026-12-11 |
| E4 | Third SEEN-note stamp (git20) | SEEN-note 05:01:12Z -> LANDED 05:27:58Z; no agent-seconds quoted. Wall = 1606s (computed) | Brief allocation 2026-12-11; arithmetic 2026-12-12 |
| E5 | Ambiguous sibling (git2) | "READY 05:08:43Z (438s)" -> LANDED 05:27:52Z; 438s not labelled SEEN in the brief | Brief allocation 2026-12-11; sensitivity only |
| E6 | Explicit SEEN distribution (derived) | n=5 sorted [274, 296, 408, 626, 628]: min 274, median 408, mean 446.4, max 628, range 354. 626s is +218s (+53.4%) above median, 2nd highest, 2s below max. Sensitivity with git2 438s (E5): n=6, median 423, mean 445.0 — no finding changes | Arithmetic on E1-E3/E5, computed 2026-12-12 |
| E7 | Three clocks, own row (derived) | Agent leg 626s; SEEN-note->land wall 1318s (05:05:40Z->05:27:38Z), so agent = 47.5% of wall, residual 692s; commit->land lag 309s (05:22:29Z->05:27:38Z). Twin: 628s, wall 1315s, residual 687s, commit lag 282s | Arithmetic on E1/E2, computed 2026-12-12 |
| E8 | Commit->land lags, n=5 (derived) | git31 309s, git33 282s, git1 220s, git9 196s, git46 189s. Longest lag lands earliest because it committed first; lag order = commit order reversed by land position | Arithmetic on E1-E3 commit/land times, computed 2026-12-12 |
| E9 | Wave window and own position | 18 lands in 52s (05:27:27Z-05:28:19Z); git31 at +11s. Rank depends on denominator: 3rd of the 12 brief-timed lands, 5th of 18 in commit order (drain18 carrier) — never quote a bare rank without its denominator | Brief allocations 2026-12-11; tests/test_drain18_order_1210.py:263-280 |
| E10 | What a SEEN number is | `SEEN: pytest on the branch: ... (agent %d s, ...)` — the agent leg's took-seconds, posted on green pytest after push, immediately before READY | burst/supervisor.py:448, read 2026-12-12 |
| E11 | Gate ignores duration | `_is_seen` = lstrip startswith `SEEN:`; `_had_seen` accepts any SEEN between previous READY and newest READY, records no duration or timestamp | superleader/land_gate.py:50-51,74-81, read 2026-12-12 |
| E12 | Burst lane drops event time | `notes_of` keeps `by`+`note`, drops the event `at`, so a full-18 SEEN distribution is not recomputable from that lane in this checkout | burst/supervisor.py:101-105, read 2026-12-12 |
| E13 | Definition conflict in carriers | Feeder carrier defines SEEN duration as SEEN-note->LANDED and derives git31's SEEN clock as 05:17:12Z; brief stamp is 05:05:40Z and code (E10) makes 626s the agent leg. The feeder's git20 "1606s" is a genuine wall interval (E4); its E1-E5 durations are agent-seconds mislabelled as intervals | tests/test_wave18_feeder_rows_1210.py:100-102,136-141 vs E1/E10 |
| E14 | Date conflict in carriers | Proof-sample carrier dates the wave 2026-12-10; row-id decode (t_26121102... -> 2026-12-11T02:22:14Z) and git commit timestamps (E1: 2026-12-11T00:22:29-05:00) support 2026-12-11. This study uses 2026-12-11 | tests/test_wave18_proof_sample_1210.py:106,123 vs tests/test_drain18_order_1210.py:267; git show E1 |
| E15 | Coverage | 5/18 seats (27.8%) carry an explicit SEEN value; 3/18 carry a SEEN-note stamp; 12/18 carry a brief-timed land. The 5 are brief-selected (long-SEEN and last/fast seats), not a random sample | Brief allocations 2026-12-11; arithmetic 2026-12-12 |
| E16 | Earlier-wave comparator | Cycle46 first-SEEN median 2324s (n=35), cycle47 landed last-SEEN median 2621s (n=21) — different selector and population, not like-for-like with E6 | studies/first-seen-duration-drivers-1210.md:6-7, study date 2026-12-11 |

## Findings

**F1 - "Long" is true only inside the brief-visible sample, and that sample is selected.**
626s is 2nd of 5 explicit values and +53.4% above their median (E6), at 91.5% of the
brief's 174-668s reader range — but that range is labelled "05:18 wave" in the
allocation, an ambiguous wave label, so E6 is the defensible statement and the
reader-range position is a named comparator only. Against E16's medians 626s looks
short; those use a different selector. Neither comparison survives without its sample
and method named (E15).

**F2 - The long leg did not make this row land late; the batch did the timing.**
The row landed +11s into a 52s window (E9) with the joint-second-longest SEEN (E6).
Its wall was 47.5% agent leg, 52.5% post-SEEN residual (692s, E7), and its
commit-to-land lag was the longest of the five (309s, E8) precisely because it
committed first (05:22:29Z). Land order in this wave tracks commit/enqueue order
(drain18 carrier, E9), while SEEN rank inverts against land rank on the n=5
intersection (Spearman -0.90, computed by predecessor carriers) — a descriptive
number on a self-selected subset, reported as a caution, not a law. The shortest
SEEN (git46, 274s) landed last; the two longest landed first and fourth of the timed
subset. Optimising agent-seconds attacks the smaller half of this row's wall.

**F3 - Three clocks, three different answers; mixing them is the live error.**
Agent-seconds 626s (E10), note-to-land wall 1318s (E7), commit-to-land lag 309s (E8)
describe the same row. The feeder carrier's redefinition (E13) quietly swaps clock 1
for clock 2 and derives a SEEN stamp (05:17:12Z) that contradicts the brief stamp
(05:05:40Z) by 692s — exactly the residual. Any wave report that publishes one bare
"SEEN duration" per row will reproduce this error.

**F4 - The git31/git33 twin pair is a cadence check, not a speed contest.**
SEEN stamps 7s apart, agent-seconds 2s apart, commits 31s apart, lands 4s apart
(E1/E2/E7/E8). Near-equal legs landing near-together inside a 52s batch is what a
shared wake cadence plus a shared landing batch produces. The pair's value is
reproducibility of E7's split, not a 2s seat-speed signal.

**F5 - Carrier hygiene is part of the measurement.**
Two fill17-cycle67 carriers disagree with the primary record: one redefines SEEN
(E13), one dates the wave a day early (E14). Both settle in minutes against code
(E10/E11) and git timestamps (E1) — cheaper than propagating either error into a
wave-level median. A distribution computed from carriers without this check inherits
their clocks.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief t_261212004539ea6ef2 (fill27): own SEEN 626s -> LANDED 05:27:38Z evid c69387c647de; freeze/wave allocations | 2026-12-12 | data, 0d | E1, question |
| S2 | Fill17 brief allocations as carried in tests/test_own_seen626_landing_1210.py (predecessor own-seen626 study, git31): sibling SEEN values, land times, reader range | 2026-12-11 | data, 0d | E2-E6, E9 |
| S3 | tests/test_own_seen628_landing_1210.py (git33 twin study): 628s twin chain, freeze 05:30:33Z | 2026-12-11 | study, 0d | E2, F4 |
| S4 | tests/test_wave18_feeder_rows_1210.py (git1 feeder subset): SEEN-note->landed definition and derived clocks | 2026-12-11 | study carrier, 0d | E13, F3 |
| S5 | tests/test_drain18_order_1210.py (git32): 18-commit order/times, row-id decode, land positions | 2026-12-11 | study carrier, 0d | E9, E14 |
| S6 | tests/test_wave18_proof_sample_1210.py (git19): proof sample table; wave dated 2026-12-10 (flagged in E14) | 2026-12-11 | study carrier, 0d | E14, F5 |
| S7 | studies/first-seen-duration-drivers-1210.md (git18): cycle46/47 medians, first-vs-last SEEN method warning | 2026-12-11 | study, 0d | E16, F1 |
| S8 | burst/supervisor.py:101-105,448 and superleader/land_gate.py:50-51,74-81 at HEAD bdd9f42ca994 | 2026-12-12 read | tool/code, 0d | E10-E12 |
| S9 | git show c69387c647de, 7cddfc8923ef, c3b24d4e65de, 2112788faa06, aaacd3c21385 (author/committer instants, row ids in subjects) | 2026-12-11 | artifact, 1d | E1-E3, E8, E14 |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class
(tools/study_freshness_check.py:30 sets 60 days; method sources get 2 years, :65-77).
Proven math (not counted): median/mean/range definitions, Spearman rho as a
descriptive statistic, any age. No external sources were needed.

## Ranked conclusion (first = do first)

1. **R1 - Name the clock and the sample before calling any SEEN long.** Every figure
   carries its clock (agent-seconds / note-to-land wall / commit-to-land lag), its n
   and denominator (here n=5 explicit of 18 seats), and its selector. A bare "SEEN
   626s" is not a finding (E6, E13, F3).
2. **R2 - Publish the three-clock split per landed row.** One table row per seat:
   SEEN agent-s, SEEN-note stamp, commit instant, land instant, residual, lag —
   with unknowns marked unknown, never substituted across clocks (E7/E8).
3. **R3 - Never order or prioritise lands by SEEN seconds.** The gate records no
   duration (E11) and this wave's n=5 subset inverts (longest landed first, shortest
   last); treat that inversion as a caution against ranking, not as a new law (F2).
4. **R4 - Settle carrier conflicts against code + git before computing.** Definition
   (E13) and date (E14) disagreements cost minutes to refute from
   burst/supervisor.py:448 and `git show`; propagating them costs a wrong median.
5. **R5 - Fix the plumbing once, then recompute the full 18.** Keep board-note `at`
   epochs through `notes_of` (burst/supervisor.py:101-105) so the next wave's
   distribution is recomputable from notes, not reconstructed from brief allocations
   after the fact (E12, E15).
6. **R6 - Twin-check before any per-seat speed claim.** A second seat within seconds
   on leg, commit and land (git33 here, F4) downgrades a seat-speed story to wave
   cadence until a discriminating variable is shown.

First executable step: **R1+R2+R4** on the next wave report — one three-clock table
per landed row (R2), each cell clock- and sample-labelled (R1), with any borrowed
carrier figure re-checked against code/git first (R4).

## Risks and open questions

- E7 assumes the brief's 05:05:40Z is the SEEN-note stamp. If it is a claim time
  instead, the 692s residual absorbs pre-leg queue wait; only the note's own `at`
  (dropped at E12) settles it.
- The 174-668s reader range is labelled "05:18 wave" in the allocation; if that is a
  different wave from wave18, its 91.5% position for 626s is cross-wave and only E6
  stands.
- A FIX before the quoted SEEN cannot be excluded from this checkout; E1's chain
  (SEEN -> READY -> LANDED) is brief-bound. Per E10 a fresh SEEN posts per leg, so
  626s is the final leg's duration, not necessarily the row's total agent work.
- E15's n=5 is brief-selected (long-SEEN seats git31/git33, last/fast seats
  git46/git9): E6's median describes those five rows, not wave18's 18.

## FILES

- studies/own-seen-wave18-1210.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

Measured 2026-12-12 in this worktree (HEAD bdd9f42ca994), before commit:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-seen-wave18-1210.md`
  returned **33** dated lines (Done-when 1 threshold: at least 5). PASS.
- `python3 tools/study_freshness_check.py studies/own-seen-wave18-1210.md`:
  dated=10, oldest = the E14-flagged carrier date, reference = study date,
  exit 0. PASS.
- Arithmetic recomputed from E1-E3 instants (not copied): n=5 median 408,
  mean 446.4, range 354, 626s at +53.4% above median; walls 1318s/1315s,
  residuals 692s/687s; commit lags 309/282/220/196/189s; twin gaps 7s/31s/4s;
  wave span 52s, own offset +11s; Spearman rho -0.90 on the labelled n=5
  ranks — all match the tables above.
- `git status` at commit shows only this studies file added by this row.
