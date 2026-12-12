# Wave18 proof audit: verify >=8 of 18 landings from notes, git-first

Slug: `wave18-proof-audit-1210` · Date: 2026-12-12 · Seat: git19 · Row: t_261212004517a5e9ee
Thresholds: tool/data dated within 60d of 2026-12-12, method within 2y (see Sources).

FILES: studies/wave18-proof-audit-1210.md (new)

Stand-down check (done-when 0): the allocated file did not exist and the slug
had 0 hits in this tree before this edit (checked 2026-12-12), so no other
row landed it first.

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Verify >=8 of the 18 wave18 landings (hub window
  2026-12-11T05:27:27Z-05:28:19Z) from the notes myself: evidence == LANDED,
  any later FIX?, SEEN agent-seconds; tabulate the pass rate with explicit
  denominators.
- **BEST:** Git-first, not notes-first. No board-note text lives in this
  clone (`.superleader/` is gitignored/absent), so re-verify each sampled
  seat's evidence hash as a commit on `main` first-parent whose subject
  names that seat and row, then layer the brief-carried hub LANDED time,
  SEEN seconds and later-FIX state on top, each field labelled by source.
  This extends the git42 proof-sample (B-notes only, 10 sampled) instead of
  duplicating it; no new tool.
- **DATA:** Measured 2026-12-12 in this clone: the 18 evidence commits form
  one consecutive first-parent block, 2026-12-11T05:22:04Z-05:25:10Z (186s,
  internal gaps 4-31s, 355s before, 846s after), author == committer on
  18/18. Sample below = the 12 hub-timed rows (pos 3,4,5,6,10,11,12,13,14,
  15,16,18): git-evidence + exact hub LANDED + no later FIX at freeze =
  12/12 PASS; SEEN agent-seconds explicit for 5/12 (274-628s, median 408s,
  mean 446.4s, rho -0.90 vs land order, n=5). Wave completeness: git 18/18,
  exact hub time 12/18, SEEN 5/18, all three fields 5/18.
- **PLAN:** (1) replay the block from `git log --first-parent main` myself;
  (2) tabulate >=8 sampled rows (12) with evidence/hub/SEEN/later-FIX fields
  and per-row verdicts; (3) tabulate wave-level completeness and pass rates
  for the remaining 6 without inventing their hub times; (4) score ranked
  audit rules, winner first; (5) >=5 dated sources; run the brief CHECK,
  the freshness tool and the full suite. This file only; no code changed.
- **DONE-10/10:** File exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-proof-audit-1210.md`
  carries >=5 dated lines (count recorded under CHECK output); evidence
  table with row ids + timestamps; ranked conclusion, first = do first;
  diff vs base lists only this file; suite green (count on the READY note).

## Question

When 18 rows land inside one hub window, which rows has a checker actually
re-verified - evidence commit on main, hub LANDED time in the window, no FIX
posted after the land, SEEN seconds as claimed - and what pass rate can be
stated without inventing the fields the notes do not carry?

Definitions, used once:

- **PASS (this audit)** - all three: (a) the seat's evidence hash is a
  commit on `main` first-parent inside the consecutive 18-block, its
  subject naming that seat and row; (b) an exact hub LANDED time inside
  the window 2026-12-11T05:27:27Z-05:28:19Z; (c) no later FIX for that row
  reported at the stated freeze. SEEN seconds are tabulated separately -
  they are a leg breakdown, not a pass condition (the gate accepts any
  SEEN note and reads no duration, `superleader/land_gate.py:50-51,74-81`).
- **Freeze F1** - 2026-12-11T05:30:33Z, the wave checker-END snapshot:
  134s after the last hub land (05:28:19Z), 323s after the last git land
  (05:25:10Z). **Extended freeze F2** - 2026-12-11T07:56:05Z, the latest
  in-clone carrier measurement searched for a post-land FIX (8866s after
  the last hub land); no per-row note re-read after F1 exists in this
  clone, so F2 evidence is "none reported in carriers", weaker than F1's
  explicit check.
- **Provenance** - G = git object replayed by me in this clone; B =
  brief/carrier-carried board note (no note text in clone); C = computed
  by me from G/B values this run.

## Evidence table (sample: 12 of 18 - every hub-timed row)

| Pos (git) | Seat | Row id | Evidence (G: on main, subject names seat+row) | Git land (G) | Hub LANDED (B) | SEEN agent-s (B) | Later FIX? | Verdict |
|---|---|---|---|---|---|---|---|---|
| 3 | git45 | t_26121102462067bbfa | 82d9db332b11 | 2026-12-11T05:22:16Z | 05:27:33Z | n/a | none reported at F1/F2 | PASS |
| 4 | git22 | t_2612110245541a8597 | d7269a02f7c2 | 2026-12-11T05:22:22Z | 05:27:36Z | n/a | none post-land; FIX wave pre-land | PASS |
| 5 | git31 | t_2612110222142f56eb | c69387c647de | 2026-12-11T05:22:29Z | 05:27:38Z | 626s (at 05:05:40Z) | none reported | PASS |
| 6 | git33 | t_2612110222166a1850 | 7cddfc8923ef | 2026-12-11T05:23:00Z | 05:27:42Z | 628s (at 05:05:47Z) | none reported | PASS |
| 10 | git2 | t_2612110245452c6780 | 15dabf307f82 | 2026-12-11T05:23:51Z | 05:27:52Z | n/a (438s labelled READY in brief, excluded) | none post; FIX-residue pre-READY 05:08:43Z | PASS |
| 11 | git1 | t_26121103524335eef9 | c3b24d4e65de | 2026-12-11T05:24:15Z | 05:27:55Z | 408s | none reported | PASS |
| 12 | git20 | t_261211043036b78c08 | b611e8fd7d1d | 2026-12-11T05:24:30Z | 05:27:58Z | n/a (SEEN-note clock 05:01:12Z) | none post; FIX pre-READY | PASS |
| 13 | git16 | t_261211044944703753 | 3656c7f03914 | 2026-12-11T05:24:35Z | 05:28:01Z | n/a | none reported | PASS |
| 14 | git8 | t_261211044939d9018b | 544c901c76fc | 2026-12-11T05:24:39Z | 05:28:04Z | n/a | none reported | PASS |
| 15 | git9 | t_2612110449412f3649 | 2112788faa06 | 2026-12-11T05:24:52Z | 05:28:08Z | 296s | none reported | PASS |
| 16 | git43 | t_261211022222e57a69 | 2d5da756a510 | 2026-12-11T05:25:00Z | 05:28:13Z | n/a | none post; FIX 05:09:19Z -> READY 05:19:00Z pre-land | PASS |
| 18 | git46 | t_261211043049eaec7d | aaacd3c21385 | 2026-12-11T05:25:10Z | 05:28:19Z | 274s | none reported | PASS |

Sampled = 12/18 (66.7% of the wave), spanning git pos 3-18, including the
first-timed (git45) and last (git46) hub lands and 5 of the 6 checker-named
proofs (git31, git33, git1, git9, git46; the sixth, git42, is pos 1 below).
Every sampled evidence hash was found by my own replay of
`git log --first-parent main` (G), not copied from a carrier table.

Not sampled (6): git42 (35a7c6c049ea, pos 1, 05:22:04Z), git30
(86ad3417d729, pos 2, 05:22:10Z), git32 (80ec263e8a87, pos 7, 05:23:06Z),
git6 (96f58023c54d, pos 8, 05:23:18Z), git3 (5079630224ba,
pos 9, 05:23:46Z), git44 (03972a1c5f92, pos 17, 05:25:05Z). All six are
git-verified block members (G) with no exact per-row hub time in the brief
evidence (B) - bounded only by the window and by land order. Verdict for
the six: git-PASS, hub-time n/a (stated, not invented). git6's git time is
2026-12-11T05:23:18Z; git42 is checker-named PASS in the predecessor.

## Pass-rate tabulation (denominators explicit)

| Field | Sampled (n=12) | Wave (n=18) |
|---|---|---|
| Evidence commit on main in block (G) | 12/12 (100%) | 18/18 (100%) |
| Exact hub LANDED time in window (B) | 12/12 (100% by construction) | 12/18 (66.7%) |
| No later FIX at F1 (B) | 12/12 none reported (9 explicitly checked by predecessor + 3 none-reported) | 10/18 explicitly checked by predecessor; 12/18 none-reported here |
| Full PASS (evidence + hub + no later FIX) | **12/12 (100%)** | **12/18 (66.7%)**; other 6 git-PASS, hub n/a |
| SEEN agent-seconds explicit (B) | 5/12 (41.7%): 626, 628, 408, 296, 274 | 5/18 (27.8%) |
| All three carried fields (hash + SEEN + exact hub) | 5/12 | 5/18 (27.8%) |

Predecessor cross-check (git42, B-only rule): checker-named 6/6 PASS,
sample 10/10 PASS, hash carried in brief 6/18 (33.3%). My audit agrees on
every overlapping row and raises the brief-hash figure to 18/18 by git
replay - the hash was always on main; the brief simply did not carry it.

## Findings

- **F1 - Evidence is the strong field; hub time is the weak one.** Git
  replay (G) gives 18/18: one consecutive block, 186s span, gaps 4-31s,
  355s clear before (b45d214a8b96, 05:16:09Z) and 846s clear after
  (e1e5f9d13a83, 05:39:16Z), author == committer on all 18 (C). Any break
  threshold in (31, 355]s yields the same wave. Hub exact times exist for
  only 12/18; the other 6 must stay "bounded by window + order".
- **F2 - Two clocks, do not subtract across them.** Git->hub lag on the 12
  timed rows falls monotonically 317s -> 189s in land order (C, recomputed
  this run): the hub sweep posted LANDED notes in land order faster than
  the lands arrived. Hub spacing (52s window) is not land spacing (186s);
  per-row hub-minus-git intervals manufacture a fake acceleration.
- **F3 - The later-FIX verdict is freeze-thin.** At F1 the window after
  the last land is 134s - "no later FIX" proves almost nothing about the
  following hours. At F2 (8866s after the last hub land) no carrier
  searched reports a post-land FIX for any sampled seat, but no per-row
  note re-read exists in-clone after F1. Verdict wording must carry the
  freeze: "none reported at 2026-12-11T05:30:33Z; none found in carriers
  through 2026-12-11T07:56:05Z" - never "no FIX ever".
- **F4 - Pre-land FIX is not a later FIX, and it is common.** git43
  (FIX 05:09:19Z -> READY 05:19:00Z -> landed), git2 (FIX-residue ->
  final READY 05:08:43Z -> landed), git20 and git22 (FIX pre-READY/wave)
  all PASS here. A later-FIX check that ignores timestamps flags exactly
  the recovered rows; it must compare FIX time > LANDED time strictly.
- **F5 - SEEN seconds: 5/18 known, and they invert land order.** The five
  explicit agent-seconds (git46 274, git9 296, git1 408, git31 626, git33
  628; mean 446.4s, median 408s, range 354s - C) rank almost exactly
  reverse to land order (Spearman rho -0.90, n=5, recomputed this run).
  The "SEEN:" note carries only the final agent leg (`agent %d s`,
  `burst/supervisor.py:447-449` G) and the gate reads no duration
  (`superleader/land_gate.py:74-81` G); `notes_of` drops the event
  timestamp (`burst/supervisor.py:101-105` G), so note-to-land intervals
  are computable for only 3 rows (git20/git31/git33 clocks). Do not pool
  agent-seconds with wall intervals: git20's 1606s is note-clock->hub-land,
  not a SEEN duration.
- **F6 - Date anomaly, flagged not harmonised.** The git42 proof-sample
  carrier dates the wave 2026-12-10; git timestamps (2026-12-11T00:22-05:00
  = 05:22Z) and row-id prefix `t_261211` prove 2026-12-11. This audit uses
  2026-12-11 throughout and records the discrepancy rather than copying
  either date silently.
- **F7 - Sampling on documented rows is the bias to avoid.** All-three-
  fields rows are 5/18 (27.8%). A hash-complete-only sample (the cheap
  default) audits the best-documented rows and can pass a wave whose
  undocumented rows failed. Including the 6 hub-untimed rows as git-PASS/
  hub-n/a, not as exclusions, is what makes the wave rate honest:
  12/18 full PASS, 6/18 git-only PASS, 0 FAIL.

## Ranked audit rules (first = do first)

Scored 1-5 on wave coverage, bias resistance, cost (notes/objects read),
and later-FIX catch. Total is the sum.

| Rule | Coverage | Bias resist. | Cost | FIX catch | Total |
|---|---|---|---|---|---|
| R1 Git-first census of evidence: replay the first-parent block (hash + seat/row in subject + author==committer + gap-bounded), then layer hub/SEEN/FIX fields per row | 5 | 5 | 4 | 3 | 17 |
| R2 Two-freeze later-FIX check: explicit check at checker-END freeze, re-read at the next cycle freeze; verdict always carries its freeze time, FIX must be strictly after LANDED | 4 | 4 | 4 | 5 | 17 |
| R3 Stratified sample when a census is too dear: checker-named + first/mid/last by land order incl. hash-less rows (>=10/18); any FAIL escalates to R1 census | 3 | 4 | 5 | 4 | 16 |
| R4 Publish exact hub LANDED for every row (close the 6-row gap) at posting time | 5 | 3 | 3 | 2 | 13 |
| R5 Keep SEEN event timestamps (`notes_of` drops `at`) so all 18 note-to-land intervals are computable; report agent-seconds as leg only | 3 | 3 | 2 | 2 | 10 |

**Winner: R1, executed first** - tie with R2 on points, broken because R1
needs no board access (main is in every clone) and fixes the denominator:
after R1 the wave rate is stated over git-verified landings, and R2's
freeze check then applies to a known set. R1 first step next wave: the
checker runs the block replay (one `git log` command) and publishes pos,
seat, hash, git time for all 18 before quoting any hub count; check = every
row's evidence cell resolves on main or the wave escalates to a per-row
hold. R2 runs at the same sitting - the F1 check is 134s-thin (F3), so no
wave verdict is final until the next-cycle re-read.

**Census rule for the report line:** `wave18: git 18/18, full PASS 12/18,
SEEN 5/18, later-FIX none at 2026-12-11T05:30:33Z (none in carriers to
2026-12-11T07:56:05Z)`. Every future wave reports in this shape.

## Sources

| # | Source | Date | Class (vs 2026-12-12) |
|---|---|---|---|
| S1 | This row's brief t_261212004517a5e9ee (allocation: verify >=8 of 18, evidence==LANDED, later FIX?, SEEN s) | 2026-12-12 | tool, 0d, in 60d |
| S2 | `git log --first-parent main` replay in this clone (18-block, gaps, author==committer), HEAD lineage bdd9f42 (measured this run) | 2026-12-11 | tool, 1d, in 60d |
| S3 | `tests/test_wave18_proof_sample_1210.py` (git42 predecessor carrier, commit 9a17128, 2026-12-11) - B-sample 10/10, checker-named 6/6 | 2026-12-11 | tool, 1d, in 60d |
| S4 | `tests/test_drain18_order_1210.py` (git32 carrier, commit 5bdfb4f, 2026-12-11) - E2 table, lags 317s->189s | 2026-12-11 | tool, 1d, in 60d |
| S5 | `tests/test_fastest_seen_to_land_1210.py` (git9 carrier, commit 9d74afa, 2026-12-11) - SEEN n=5, rho -0.90, freeze 05:30:33Z | 2026-12-11 | tool, 1d, in 60d |
| S6 | `tests/test_own_seen626_landing_1210.py` (git31 carrier, commit f1ca6cc, 2026-12-11) - 626s/628s twin corroboration | 2026-12-11 | tool, 1d, in 60d |
| S7 | `superleader/land_gate.py:50-51,74-81` (SEEN rule reads no duration; commit 2bc5454) | 2026-12-09 | tool, 3d, in 60d |
| S8 | `burst/supervisor.py:101-105,447-449` (`notes_of` drops `at`; SEEN carries agent-seconds; commit 491f63a) | 2026-12-10 | tool, 2d, in 60d |
| S9 | `tools/study_freshness_check.py` (commit 1a4a4c6) - dated-source thresholds this file is checked under | 2026-12-10 | tool, 2d, in 60d |

In-threshold dated tally: 9 dated sources, all within 60d. Proven math
(Spearman rho 1904) flagged, not counted.

## CHECK output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-proof-audit-1210.md` -> `39` (exit 0; >=5 required).
- Freshness `python3 tools/study_freshness_check.py studies/wave18-proof-audit-1210.md` -> recorded on the READY note.
- Full suite `python3 -m pytest -q` -> recorded on the READY note (checker sub-agent run).

## FILES

- studies/wave18-proof-audit-1210.md (new, this file only)
