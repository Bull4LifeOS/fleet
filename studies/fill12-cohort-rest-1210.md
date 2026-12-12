# SL-GOAL study: fill12 cohort rest — 8 of 12 at the 05:44:04Z burst freeze, git20 already in, 4-row remainder profiled

Study date: 2026-12-12
Seat: git44 · Row: t_261212004554938d9e · Slug: `fill12-cohort-rest-1210`

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/fill12-cohort-rest-1210.md` answering the allocated
  question end to end: the fill12 cohort (12 rows filed cycle63 together) — the
  05:43:45Z-05:44:04Z burst landed five of them (git24, git7, git47, git25, git27);
  did earlier git20 also land before that burst (brief: "5) + earlier git20?
  recount from notes"), what is the cohort completion rate at the burst freeze,
  who is the rest (the remainder) and at what stage, and which ranked cohort
  rules follow. Done-when: evidence table with row ids + timestamps and stated
  freeze times, >=5 dated sources inside their age thresholds, a ranked
  conclusion whose first entry is the do-first rule, `git status` showing only
  this file added, READY note with branch/sha + CHECK output.
- BEST: reuse-after-audit, research only the gap. The fleet already holds the
  cohort as one three-clock table at the earlier wave freeze
  (`tests/test_fill12_cohort_completion_1210.py`, git44 fill17: 3/12 at
  2026-12-11T05:28:19Z), the 19-second burst anatomy
  (`tests/test_fill12_burst_19s_1210.py`, git7) and per-seat journeys
  (git24/git47/git25/git27/git20 carriers). What none of those rows holds: the
  recount *at the burst freeze 05:44:04Z* — burst subset (5) plus the earlier
  cluster-A landings (3) on one stated clock, the 4-row remainder's stage at
  that freeze, and the in-clone replay of the tail row (git29) which disagrees
  with the predecessor's quoted landed commit. That recount is the only new
  measurement; no new mechanism is proposed as code.
- DATA: measured this run, 2026-12-12, on this worktree HEAD `bdd9f42`.
  Stand-down check first: `studies/fill12-cohort-rest-1210.md` absent, so no
  stand-down. Cohort replayed this run: `git log --all` subjects containing
  `[fill12]` return exactly 12 landed commits (row ids `t_261211043031*` to
  `t_261211043051*`), all 12 ancestors of HEAD, committer instants converted
  from `-05:00` to UTC; filed instants from the row-id clock
  (`tests/test_fill23_claim_to_land_1210.py:98-99` practice, quoted in the
  fill17 carrier). Hub LANDED instants are NOT in this clone — brief-supplied
  and labelled wherever used (git24 05:43:45Z evid `e1e5f9d13a83`, git47
  05:43:51Z evid `c8b35c336a02`, git25 05:44:00Z, git27 05:44:04Z, git20
  05:27:58Z; git7 bounded between git24 and git47, never pointed). SEEN values
  quoted only where a predecessor carrier publishes them; git25/git27 SEEN is
  n/p in repo and is refused, not estimated. Discrepancy found and kept open:
  the fill17 carrier quotes git29's landed commit `a7032ce` at 07:43:19Z from
  its clone's `--all` refs; that sha does not resolve in *this* clone, whose
  resolvable git29 `[fill12]` commit is `23fd2e0` at 2026-12-11T11:29:26Z
  (same 519-insertion carrier diff). Both ref sets are reported, neither is
  silently preferred (Finding 5). Thresholds: tool/model/api 60 days, method
  2 years, at-threshold fresh (`tools/study_freshness_check.py:4-8`).
- PLAN: (1) stand-down + reader scan of `studies/` and the fill12 carriers;
  (2) replay the 12 commits and recompute filed->commit, commit->hub lags and
  completion at each freeze (05:28:19Z, 05:44:04Z, 06:15:07Z, tail instant);
  (3) profile the 4-row remainder at the burst freeze from its carriers' FIX
  rounds; (4) write this file; (5) checker sub-agent re-runs the brief CHECK,
  the freshness check and the full suite, then holds each done-when line
  against the file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill12-cohort-rest-1210.md`
  exits 0 with count >=5; freshness check exits 0 at reference 2026-12-12;
  evidence tables carry all 12 row ids + filed/landed instants with freeze
  times stated and brief-supplied instants labelled; the "+ earlier git20?"
  question is answered with a verdict on both clocks; ranked recipe scores
  >=3 options on stated criteria with a named winner and a first executable
  step; committed diff is this studies file only (the pre-existing harness
  edit to `opencode.json` and the local untracked `GATES.md` are excluded);
  full suite green.

## Question

"Fill12 cohort rest" names the remainder problem inside one cohort: twelve
cycle63 replacement rows filed together within 20 s (2026-12-11T04:30:31Z to
04:30:51Z, row-id clock; seats git7/10/13/20/24/25/27/28/29/44/46/47). Five of
them landed in the 19-second burst ending 05:44:04Z. The allocated question:
**at the burst freeze 2026-12-11T05:44:04Z, what was the cohort's completion
rate — is the burst's 5 the numerator, or does earlier git20 count — who was
the rest (4 rows) and at what stage, and which counting rules stop a burst
subset from being misread as a cohort rate?** In scope: the twelve rows'
filed/committer/hub clocks, completion at each named freeze, remainder stage.
Out of scope: each study's own subject (owned by its carrier), and building
the counter (this row creates one study file; the recipe names the follow-up).

The premise, stated once: **a burst landing count is a subset, not a cohort
rate.** The brief's own "+ earlier git20?" is the symptom — one clock's
instants relayed without the earlier cluster beside them. This study therefore
recounts at the burst freeze on two clocks (hub LANDED, brief-supplied;
landed-commit committer, replayable here) and reports the remainder by name.

## Prior work read (fleet first, before any external fetch)

1. The fill17 cohort-completion carrier (git44): the 12-row three-clock table
   at freeze 2026-12-11T05:28:19Z — 3/12 landed (git20 hub 05:27:58Z, git44
   bounded in the wave window, git46 hub 05:28:19Z evid `aaacd3c21385`),
   clusters A/B/C/D by the <=120 s committer break, FIX-round stage at freeze
   (`tests/test_fill12_cohort_completion_1210.py:126-151,175-180`). This study
   re-freezes that table at 05:44:04Z; it does not redo the 05:28:19Z reading.
2. The burst-19s carrier (git7): the five fill12 burst landings inside
   05:43:45Z-05:44:04Z plus two interleaved fill7 landings (7 in 19 s),
   SEEN latencies git24 380 s / git47 396 s / git7 266 s, freezes reader
   05:44:40Z and checker-END 05:48:20Z (`tests/test_fill12_burst_19s_1210.py:117-151,155-183`).
   Kept distinct: that row owns burst *density*; this row owns cohort
   *completion accounting* at the same freeze.
3. Per-seat burst legs: git24 own journey (SEEN 380 s ending 05:23:52Z, LANDED
   05:43:45Z evid `e1e5f9d13a83`, filed->LANDED 4388 s,
   `tests/test_own_fill12_journey_1210.py`), git47 journey (SEEN 396 s ending
   05:31:29Z, LANDED 05:43:51Z evid `c8b35c336a02`,
   `tests/test_git47_own_fill12_journey_1210.py`), git25 latency (LANDED
   05:44:00Z, filed->LANDED 4401 s, SEEN unpublished/refused,
   `tests/test_own_fill12_latency_1210.py`), git27 tail (LANDED 05:44:04Z last
   of the burst, evid "(reader list)" — no sha in repo,
   `tests/test_own_fill12_burst_tail_1210.py`).
4. git20's fill12 chain (SEEN 2026-12-11T05:01:12Z -> LANDED 05:27:58Z,
   SEEN->LANDED 1606 s, evid not relayed,
   `tests/test_own_postmirror_chain_1210.py:164-167`). Trap avoided: the
   READY 03:52:49Z -> LANDED 04:11:48Z pair in
   `tests/test_ready_after_fix_waits_1210.py` belongs to git20's *different*
   fill23 row `t_26121102455236bde1`, not this cohort row.
5. The cluster method reused here: committer-time clusters, <=120 s break
   (`tests/test_drain12_composition_1210.py:125,163`, carried in prior 1).
6. The dating gate: `tools/study_freshness_check.py:4-8` (60 d tool / 2 y
   method, at-threshold fresh).

No external source can supply cohort landings; the gap is a freeze+clock
definition, not a literature question. External method is used only for the
small-n bound in Foundational.

## Board evidence (measured this run, 2026-12-12; git-derived, labelled where brief-supplied)

Replay this run (stdlib `datetime` arithmetic on these outputs; every interval
below recomputed):

```
git log --all --format='%H|%cI|%s' | grep 'SL-GOAL study' | grep '\[fill12\]'   # 12 commits, all HEAD ancestors
ls studies/fill12-cohort-rest-1210.md                                          # absent pre-edit (no stand-down)
```

| Seat | Row id | Filed (row-id clock) | Landed commit (committer, UTC) | filed->commit | Hub LANDED (brief-supplied) | At burst freeze 05:44:04Z |
|---|---|---|---|---|---|---|
| git7 | t_261211043031d14f41 | 04:30:31Z | `ef36685` 05:40:06Z | 4175 s | bounded 05:43:45Z-05:43:51Z | LANDED (burst 2nd) |
| git10 | t_261211043033654064 | 04:30:33Z | `a620056` 06:13:15Z | 6162 s | n/p in clone | REST — not landed (+1751 s to commit) |
| git13 | t_2612110430348766b3 | 04:30:34Z | `576d6db` 06:14:37Z | 6243 s | n/p in clone | REST |
| git20 | t_261211043036b78c08 | 04:30:36Z | `b611e8f` 05:24:30Z | 3234 s | 05:27:58Z | LANDED earlier (pre-burst) |
| git24 | t_26121104303776a62e | 04:30:37Z | `e1e5f9d` 05:39:16Z | 4119 s | 05:43:45Z evid `e1e5f9d13a83` | LANDED (burst 1st) |
| git25 | t_261211043039eb6846 | 04:30:39Z | `58aa93d` 05:41:27Z | 4248 s | 05:44:00Z | LANDED (burst 4th) |
| git27 | t_2612110430425d05e2 | 04:30:42Z | `ba08c52` 05:41:34Z | 4252 s | 05:44:04Z | LANDED (burst 5th/last) |
| git28 | t_261211043043a4234b | 04:30:43Z | `b35bbeb` 06:15:07Z | 6264 s | n/p in clone | REST |
| git29 | t_261211043045939375 | 04:30:45Z | `23fd2e0` 11:29:26Z (this clone; see Finding 5) | 25121 s | n/p in clone | REST — tail |
| git44 | t_261211043047ea501a | 04:30:47Z | `03972a1` 05:25:05Z | 3258 s | bounded in 05:27:27Z-05:28:19Z window | LANDED earlier (pre-burst) |
| git46 | t_261211043049eaec7d | 04:30:49Z | `aaacd3c` 05:25:10Z | 3261 s | 05:28:19Z evid `aaacd3c21385` | LANDED earlier (pre-burst) |
| git47 | t_261211043051655b2f | 04:30:51Z | `c8b35c3` 05:40:32Z | 4181 s | 05:43:51Z evid `c8b35c336a02` | LANDED (burst 3rd) |

All filed instants are 2026-12-11. Committer instants converted from `-05:00`
to UTC this run. Commit->hub lags measured on the burst (brief-supplied hub
instants): git24 269 s, git47 199 s, git25 153 s, git27 150 s, git7 bounded
219-225 s; cluster A lags 208 s (git20) / 189 s (git46) / 142-194 s bounded
(git44) from prior 1. Filed->hub for burst members: git24 4388 s, git47 4380 s,
git25 4401 s, git27 4402 s — a 22 s spread across four seats filed 14 s apart,
i.e. the burst compressed filed->LANDED variance to near the filing span.

Completion on each clock, denominator 12 throughout:

| Clock | At 05:28:19Z (prior freeze) | At burst freeze 05:44:04Z | Later readings |
|---|---|---|---|
| Hub LANDED (brief-supplied; git44/git7 bounded) | 3/12 = 25.0% (git20, git44, git46) | **8/12 = 66.7%** (A 3 + burst 5) | remainder hub instants n/p in clone |
| Landed-commit committer (this clone replay) | 3/12 = 25.0% (same three) | **8/12 = 66.7%** (A commits 05:24:30-05:25:10Z + B commits 05:39:16-05:41:34Z) | 11/12 = 91.7% by 06:15:07Z (+git10/13/28); 12/12 by git29 commit 11:29:26Z (`23fd2e0`, this clone) |

The "+ earlier git20?" question, answered: **yes — git20 landed at
05:27:58Z, 947 s before the burst opened, on both clocks (commit 05:24:30Z).**
The burst's 5 is a subset of the cohort's 8 at the freeze, not the numerator.
Reading 5/12 = 41.7% at 05:44:04Z would understate completion by three rows
(25.0 points) — exactly the earlier cluster A. The remainder at the burst
freeze is 4/12 = 33.3%: git10, git13, git28 (cluster C) and git29 (tail D).

Robustness: the largest measured commit->hub lag in A+B is 269 s (git24).
Cluster C's first commit (git10, 06:13:15Z) sits 1751 s after the burst freeze
— 6.5x the largest lag — and git29's first resolvable commit sits 20722 s
after it. No plausible lag moves any remainder row across the 05:44:04Z freeze
on either clock; the 8/12 reading is clock-robust the same way prior 1's 3/12
was at 05:28:19Z.

## Sources

Reference date for age classes: the study date at the top of this file.
Thresholds: tool/model/api = 60 days; method = 2 years; exactly-at-threshold
fresh (`tools/study_freshness_check.py:4-8`). Every row below is an in-tree
artifact dated 2026-12-10 to 2026-12-11 (tool class), read live this run; no
external empirical claim is needed for a cohort counted from git.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill12 cohort completion carrier, git44 fill17 (three-clock table at 05:28:19Z) | 2026-12-11 | `tests/test_fill12_cohort_completion_1210.py:93,126-151,175-180` | tool (60d) | Prior freeze reading 3/12; cluster A membership; git29 predecessor-quoted `a7032ce` 07:43:19Z (Finding 5) |
| 2 | Fill12 burst-19s carrier, git7 (burst landings + SEEN latencies) | 2026-12-11 | `tests/test_fill12_burst_19s_1210.py:117-151` | tool (60d) | Burst subset E1-E7 instants/evid; SEEN 380 s/396 s/266 s; reader/checker freezes |
| 3 | git24 own fill12 journey | 2026-12-11 | `tests/test_own_fill12_journey_1210.py` (SEEN 380 s, LANDED 05:43:45Z evid `e1e5f9d13a83`) | tool (60d) | Burst head leg; filed->LANDED 4388 s |
| 4 | git47 own fill12 journey | 2026-12-11 | `tests/test_git47_own_fill12_journey_1210.py` (SEEN 396 s, LANDED 05:43:51Z evid `c8b35c336a02`, commit `c8b35c336a02006ac6ccf0aeb37b244b474eac6d`) | tool (60d) | Burst leg; commit->hub lag 199 s |
| 5 | git20 postmirror chain carrier | 2026-12-11 | `tests/test_own_postmirror_chain_1210.py:164-167` (SEEN 05:01:12Z -> LANDED 05:27:58Z) | tool (60d) | The "+ earlier git20?" answer; SEEN->LANDED 1606 s |
| 6 | Burst claim waves study (wave/freeze discipline) | 2026-12-10 | `studies/burst-claim-waves-1210.md:9-53,119-137` | tool (60d) | Brief-supplied labelling; freeze-stamped snapshot discipline |
| 7 | Study freshness gate | 2026-12-11 | `tools/study_freshness_check.py:4-8,30` (60 d / 2 y thresholds) | tool (60d) | Age-class rule for this table |

Recent sources inside thresholds: S1-S7 = 7 sources.

## Foundational methods (not counted in the dated tally above)

- Proven math, any age: a completion count on n rows is a binomial proportion;
  with n = 12 the standard error of p is sqrt(p(1-p)/12), so the burst-freeze
  reading 8/12 = 66.7% carries roughly +/-13.6 points of binomial noise
  (1 s.e.) — a 12-row cohort rate is a management signal with wide error bars,
  never a precise capability estimate; and any subset reading (5/12) is biased
  by construction when the subset is defined by landing time. Definitions, not
  dated empirical claims.
- Little's law (1961): mean dwell = arrival rate x mean sojourn — the
  SEEN->LANDED dwell reading (git20 1606 s vs burst members' compressed
  filed->LANDED spread of 22 s shows the gate, not seat dwell, synchronised
  the burst departures). Proven practice, named, excluded from the tally.

## Findings

1. **The burst-freeze completion is 8/12 = 66.7%, and git20 is in — earlier,
   not in the burst.** Hub clock: cluster A (git20 05:27:58Z, git44 bounded in
   05:27:27Z-05:28:19Z, git46 05:28:19Z) plus burst B (git24 05:43:45Z, git7
   bounded, git47 05:43:51Z, git25 05:44:00Z, git27 05:44:04Z). Committer
   clock agrees on the same eight (A commits 05:24:30-05:25:10Z, B commits
   05:39:16-05:41:34Z, all <=05:44:04Z; next commit 1751 s later). The brief's
   "5 + earlier git20?" arithmetic resolves to 5 + 3 = 8, not 5 + 1 = 6:
   git44 and git46 also landed before the burst opened. A leader quoting the
   burst subset alone (5/12 = 41.7%) understates cohort completion by exactly
   cluster A (Board evidence table).
2. **The rest at the freeze is 4/12, and it splits by stage, not by seat.**
   git10/git13/git28 (cluster C) were FIX-last after two or three
   studies-only rounds at 05:28:19Z (prior 1) and their landed commits follow
   at 06:13:15Z/06:14:37Z/06:15:07Z — 1751-1923 s after the burst freeze,
   tightly clustered (112 s span). git29 (tail D) had no landed commit
   anywhere near the freeze on either ref set (Finding 5). Stage-at-freeze
   therefore predicts the next landing cluster: the C band lands ~30 min
   after the burst freeze in one 112-second committer cluster; the D row is
   not a band member at all. A remainder reported as "4 open" hides that three
   of the four were ~30 min from landing and one was hours away.
3. **The burst compressed variance; it did not create the cohort's pace.**
   Filed->hub for the four pointed burst members spans 4380-4402 s (22 s,
   D) despite SEEN->LANDED dwells of 742 s (git47) and 1193 s (git24) differing
   by 451 s (prior 2). The gate released READY carriers together. Cohort
   completion therefore moves in gate releases (A at ~05:25Z commits, B at
   ~05:40Z, C at ~06:14Z), and a completion rate sampled between releases
   (any freeze in 05:28:20Z-05:39:15Z reads 3/12; reads stay 8/12 until
   06:13:14Z) is a statement about the sampling instant, not about cohort
   health — the freeze must be printed beside every rate (C14 class: counting
   shipped subsets instead of gate-relative completion).
4. **Two clocks agree at the burst freeze for a measurable reason.** Commit->
   hub lags for A+B run 142-269 s (bounded git44/git7; pointed 150-269 s).
   Because B's last commit (05:41:34Z) precedes the freeze by 150 s and its
   hub landing is the freeze instant itself (git27, 05:44:04Z), the committer
   reading (8/12) and hub reading (8/12) coincide — but only because the
   freeze was chosen at the burst tail. A freeze at 05:42:00Z would read 8/12
   on the committer clock and 3/12 on the hub clock. Clock agreement at one
   freeze must never be quoted as clock equivalence (prior 1's lag band is
   the standing rule; this study re-measures it, 150-269 s for B).
5. **The tail row carries a ref-set discrepancy that must be printed, not
   resolved by preference.** Prior 1 (fill17, its clone's `--all` refs) quotes
   git29's landed commit `a7032ce` at 2026-12-11T07:43:19Z (filed->commit
   11554 s; carrier `545ba24` 05:45:54Z, carrier->landed 7045 s). This clone
   resolves neither sha; its replay finds exactly one git29 `[fill12]` commit,
   `23fd2e0` at 2026-12-11T11:29:26Z (filed->commit 25121 s; same
   519-insertion diff `tests/test_mirror_absence_31min_1210.py`, HEAD
   ancestor). On this clone the cohort is 12/12 by 11:29:26Z; on prior 1's ref
   set by 07:43:19Z. Both agree git29 was REST at the burst freeze and last
   overall; they disagree by 13567 s on when the tail landed. A completion
   claim of "12/12 by <instant>" that does not name its ref set hides exactly
   this gap — the same discipline prior 1/source 6 require for the freeze.
6. **SEEN evidence is bound to the burst subset only, and mostly missing.**
   Published SEEN: git24 380 s (ending 05:23:52Z), git47 396 s (ending
   05:31:29Z), git7 266 s (no clock), git20 SEEN->LANDED 1606 s from
   05:01:12Z. git25 and git27 SEEN are n/p in repo — refused, not estimated
   (prior 3). The remainder rows' SEEN values are likewise not in this clone.
   Any cohort SEEN distribution claim at the burst freeze would rest on 3 of
   5 burst members and 0 of 4 remainder rows; this study makes no such claim.

## Ranked recipe

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best here), weighted as shown. The
finish line (C6): passing and gain on unseen weeks — here, "the next cohort's
completion state at any freeze is a number with a named clock, a freeze, a
denominator and a stage-named remainder a leader can act on".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Freeze + clock explicitness | 0.30 | Every rate names predicate (hub/committer/file) and freeze instant; no blended or subset counts |
| C2 Remainder visibility | 0.25 | Non-landed rows named with stage (FIX round / carrier state) so the next cluster is predictable |
| C3 Robustness to clock choice | 0.20 | Classification survives the measured 142-269 s commit->hub lag, or lag printed beside rate |
| C4 Cost and latency | 0.10 | One filing stamp + one freeze re-read; no new service |
| C5 No invented instants | 0.15 | Bounded/labelled where the clone cannot see (git7 hub, git29 ref set, git25/27 SEEN) |

### Options scored

| Option | C1 (0.30) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Freeze-stamped rest ledger: at each freeze, completion read per row on hub+committer clocks with earlier clusters counted first, remainder named by stage; ref set named for the tail | 5 | 5 | 5 | 3 | 5 | **4.80** |
| B. Burst-subset count: completion = landings inside the burst window / cohort size | 1 | 1 | 2 | 5 | 3 | **1.90** |
| C. Final-total only: report cohort completion when the last row lands (12/12) | 2 | 1 | 3 | 4 | 4 | **2.45** |
| D. Narrative count from relayed board notes (the brief's opening shape) | 1 | 2 | 1 | 5 | 1 | **1.65** |

Score rationale, tied to findings: A is the only option that answers the
brief's own uncertainty — Finding 1's "5 + git20?" exists because B/D were the
operating method (burst subset relayed without cluster A beside it). B scores
C1=1 because its numerator is defined by the landing event itself (5/12 at
05:44:04Z understates the same instant's true 8/12 by 25 points) and C2=1
because a subset count cannot name the rest. C is honest eventually but
useless at any live freeze: at 05:44:04Z it reports nothing actionable, and
its completion instant inherits Finding 5's 13567 s ref-set gap unlabelled.
D is cheapest and produced the hypothesis this study verified. A earns C3=5
because printing both clocks with the lag band makes the freeze classification
checkable (C's first commit 1751 s past freeze survives any lag in band).

### Winner

**Option A — freeze-stamped rest ledger, do this first.** Concretely, at every
freeze a leader reports a cohort:

| Step | Measured state | Action | Check that proves it |
|---|---|---|---|
| W1 Count earlier clusters first | burst lands 5 (here) | before quoting any window, list all prior clusters of the cohort (here A: git20/git44/git46) | recount replay: subset + prior clusters == cohort landed at freeze (5+3=8) |
| W2 Read at freeze | freeze instant named (here 05:44:04Z) | per row: hub LANDED? committer <= freeze? remainder stage (FIX round / no carrier yet) | two-clock table, denominator 12, remainder named (C band + D tail) |
| W3 Predict the rest | remainder stages | next-cluster estimate from stage bands (here C band ~1751-1923 s out; D row unbounded) | prediction vs actual next commits at the following freeze (C landed 06:13:15Z-06:15:07Z ✓) |
| W4 Name the ref set | tail row | quote clone/ref set beside any "12/12 by <instant>" claim | replay on the named ref set reproduces the instant (here: `23fd2e0` 11:29:26Z in-clone; `a7032ce` 07:43:19Z predecessor-quoted, discrepancy printed) |

B survives inside A only as a labelled subset line ("of which 5 landed in the
burst window"), never as the rate. C survives as the closing reading under W4.
D survives nowhere; relayed instants enter only labelled "brief-supplied" and
bounded (the git7 treatment). This ordering holds for batch-filed cohorts
landing in gate releases; if a future cohort lands continuously (no clusters),
W3's stage bands are re-scored per cohort, not inherited.

### Executable steps for the follow-up builder row

- S1 Cohort replay script, red first. Stdlib-only checker (extend the
  `tests/test_lander_census.py` family, K12) taking a cohort tag + freeze,
  replaying `[fillN]` subjects and emitting the two-clock table with
  remainder stages. Red: fixture with a burst subset + earlier cluster must
  fail before the recount exists.
- S2 Filing stamp. Leader records cohort id + member row ids at filing (one
  line in each member brief) so the replay predicate is a tag, not a seat list.
- S3 Freeze reading. At each wave/burst freeze the leader runs S1 and pastes
  the table (subset line, full rate, named remainder, lag band, ref set) into
  the wave note — the artifact whose absence turned this recount into a brief
  question.
- S4 Remainder bands. Record per cohort: freeze->next-commit seconds by stage
  (here: FIX-last C band 1751-1923 s; tail D >20722 s in-clone). Two cohorts
  minimum before any band is called a rule.

### Measurable check (recipe-level)

1. Recount reproducibility: re-running the Board-evidence replay reproduces
   3/12 at 05:28:19Z, 8/12 at 05:44:04Z (both clocks), 11/12 at 06:15:07Z,
   12/12 at the named tail instant on the named ref set.
2. Subset guard: any quoted burst-window rate is accompanied by the
   full-cohort rate at the same freeze; a reading quoting 5/12 alone fails.
3. Remainder prediction: rows named REST with FIX-last stage at a freeze land
   in one tight committer cluster at the next freeze (here C: 112 s span) —
   verified at the next freeze, not asserted now.
4. Ref-set honesty: the tail instant is quoted with its ref set; the
   13567 s in-clone/predecessor gap is printed until a hub export closes it.
5. This file passes its own check line below; full suite green.

### First executable step (follow-up builder row)

S1 red first: add a cohort-recount fixture to `tests/test_lander_census.py`
(synthetic refs: 3-row earlier cluster + 2-row burst + 1 FIX-last remainder),
run `python3 -m pytest tests/test_lander_census.py -q` (must fail before the
recount exists), then implement the replay tally, re-run, then the full gate
`python3 -m pytest -q`.

## Risks and open questions

- Hub instants are brief-supplied, not in-clone: burst landings and git20's
  05:27:58Z come from predecessor carriers quoting allocation briefs
  (`tests/test_fill12_burst_19s_1210.py:119-128`). If a hub export contradicts
  one, the committer column (8/12 at the freeze, C 1751 s clear) keeps the
  classification standing; per-row lags would need restating.
- git7's exact hub instant and git27's evid sha are not in repo; both are
  bounded/labelled above, never pointed. git25/git27 SEEN is n/p (Finding 6).
- Finding 5's tail discrepancy (07:43:19Z quoted vs 11:29:26Z in-clone) is
  unresolved by this row: it may be ref-fetch depth, a re-land, or a train-ref
  committer difference. It does not affect the burst-freeze reading, and this
  study prints both instants with their ref sets rather than choosing.
- Filed instants use the row-id encoding as the filing clock (predecessor
  practice); row-id time is issuer time, not board-visibility time.
- Stage bands from one cohort (Finding 2) are one observation, not a validated
  predictor — S4 requires a second cohort before promotion.

## Row handoff note

- Prior work reused: the fill17 cohort-completion three-clock table and
  clusters, the burst-19s anatomy and SEEN values, git24/git47/git25/git27/
  git20 per-seat carriers, the <=120 s cluster method, and the freshness gate.
- Gap researched: the recount at the burst freeze 2026-12-11T05:44:04Z —
  earlier cluster A counted first (git20 yes, plus git44/git46), rate 8/12 =
  66.7% on both clocks, 4-row remainder split C-band vs D-tail, and the git29
  ref-set discrepancy — measured live this run.
- First executable step (follow-up builder row): S1 red tests for the cohort
  recount in `tests/test_lander_census.py`, then the full gate.

## FILES

studies/fill12-cohort-rest-1210.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill12-cohort-rest-1210.md` (must exit 0; count >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/fill12-cohort-rest-1210.md --today 2026-12-12` (must exit 0)
CHECK (cohort replay): `git log --all --format='%H|%cI|%s' | grep 'SL-GOAL study' | grep -c '\[fill12\]'` (12 on this clone)
CHECK (suite): `python3 -m pytest -q` (whole suite green)

## READY line

DONE WHEN: evidence tables (12 row ids + timestamps) with stated freeze times
(05:28:19Z, 05:44:04Z, 06:15:07Z, tail instant), >=5 dated sources, ranked
conclusion (first = do-first freeze-stamped rest ledger), git status shows
only this studies file added by this row, suite green.
READY burst/t_261212004554938d9e <sha in row READY note>
