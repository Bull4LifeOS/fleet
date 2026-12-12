# SL-GOAL study: git21 wave31 landing — fill24b wave29 row audited at its 04:12:56Z flip (fill16)

Study date: 2026-12-12
Seat: git21 · This row: `t_2612120418442d629b` (SL-GOAL fill16,
cycle137 replacements) · Subject row: `t_26121203404310a391`
(`git21-wave29-landing-1212` [fill24b], done 2026-12-12T04:12:56Z per
this row's brief) · Slug: `git21-wave31-landing-1212`

Freeze: git/clone scan measured 2026-12-12T04:56:20Z this run; brief-supplied
hub clocks (wave window, leader probe, every allocation done second) are
labelled B wherever used. Scan HEAD `f4ea304727ec` (committer
2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z), 302 files in `studies/`
pre-write. Every count below is true only at its stated freeze.
Stand-down (done-when 0): `studies/git21-wave31-landing-1212.md` absent and
`git log main --oneline -- studies/git21-wave31-landing-1212.md` = 0 lines
this run, so no other row landed this file first — proceed.

FILES: studies/git21-wave31-landing-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: seat git21 holds zero open goals after its subject row
  `t_26121203404310a391` flipped done at 2026-12-12T04:12:56Z in the
  wave31 burst (brief: burst_lander landed 25 git rows on 2026-12-12,
  done_at 2026-12-12T04:12:13Z-04:13:10Z window, leader probe
  2026-12-12T04:18:25Z OPEN=0 per listed seat). Audit that row's note
  chain (filed -> SEEN -> READY -> LANDED note), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, squash
  equivalence verified myself, then >=5 dated sources + ranked
  conclusion (first = do first). Note separately: this seat also carries
  a HELP-blocked row at the brief freeze (B) — a different row, not
  cleared by this landing.
- BEST: reuse the same-seat predecessor (`studies/git21-wave29-landing-1212.md`,
  2026-12-12), which is the subject row's own landed output, and the
  nearest-wave precedent (`studies/git8-wave30-landing-1212.md`,
  2026-12-12). This file adds only what neither can contain: the
  04:12:56Z flip itself, 10th of 16 enumerated, inside a 25-commit
  cluster whose lag band (176-185 s) is far tighter than wave29's
  (200-233 s), with filing order scoring negative against hub order.
- DATA: (G, measured this run) lander commit `78ee31141c005` at
  2026-12-11T23:09:59-05:00 = 2026-12-12T04:09:59Z, 1 file +352, parent
  `194600737ae4`; 25-commit cluster 2026-12-12T04:09:16Z-04:10:09Z;
  row-id filing decodes. (B) wave31 window / 16 allocation done
  seconds, leader probe, census counts. (D) stdlib-datetime intervals
  recomputed this run. Provenance key: **B** brief-supplied hub clock ·
  **G** measured in this clone · **D** derived arithmetic on labelled inputs.
- PLAN: (1) subject chain with tier per leg, n/p where censored,
  mirror/404 leg stated scoped; (2) stage table pricing filed->commit
  and commit->hub, READY->LANDED carried n/p with the measurable
  substitute named; (3) 16-row wave31 placement (commit position, done
  position, lag) + concordance counts; (4) the root cause of the
  censored middle in lane code; (5) ranked rules; (6) checker sub-agent
  runs brief CHECK + freshness + full suite.
- DONE-10/10: this file exists non-empty; brief CHECK count >= 5 recorded
  in Check lines; every dated source inside its age class
  (`tools/study_freshness_check.py` exit 0, no STALE); evidence table
  carries row ids + timestamps with B/G/D labels and n/p cells named;
  ranked conclusion (first = do first); commit diff lists this one studies
  file only; full-suite last line recorded with READY. The STUDY note
  ships inside this file by in-tree precedent (`tools/test_study_door.py`,
  named by the kit FIRST-GO rule, does not exist in this checkout this
  run — G, `ls` exit 2; `tools/study_freshness_check.py` does).

## Question

Subject row `t_26121203404310a391` (seat git21's fill24b wave29 study)
flipped done at 2026-12-12T04:12:56Z per this brief — 10th of the 16
enumerated wave31 allocations, 35 s after the brief-flagged first
enumerated flip (git14, 2026-12-12T04:12:21Z). **What is the row's
clocked chain, and what does a 10th position in a lander-rewritten drain
prove when the lag band has tightened to 9 s and filing order no longer
predicts drain order at all?**

One-sentence answer: **filed->commit 1756 s and commit->done 177 s
(filed->done 1933 s) are clocked; commit order equals hub order on
120/120 enumerated pairs (n=16) while filing order is anti-predictive
(53/67, tau -0.117) — so 10th position is drain processing order under
rewritten commits, not seat speed; the filed->commit leg tracks the
filing batch (1712-1758 s for the 03:40 batch vs 3173-3220 s for the
03:16 batch), not work done; and git-main presence at 04:09:59Z still
preceded the hub flip by 177 s, though here both clocks had converged
329 s before the leader probe.**

## Evidence boundary (read before the tables)

- **In this clone (G):** row-id filing decodes; the lander commit
  `78ee31141c005` (sha, clocks, parent, stat); the subject study's contents
  and its own Check lines (`studies/git21-wave29-landing-1212.md:339-352`,
  2026-12-12); the 25-commit cluster clocks; the separate git15 commit
  `3adb38101f` at 2026-12-12T04:14:26Z; absence of any exported hub note
  chain (`.gitignore` excludes `.superleader/`, 2026-12-12 in-tree);
  lane code `burst/supervisor.py:102-106` (2026-12-12 in-tree).
- **From this row's brief only (B):** wave31 frame
  2026-12-12T04:12:13Z-04:13:10Z and "25 flips"; each of the 16
  allocation done seconds; leader probe 2026-12-12T04:18:25Z OPEN=0 per
  listed seat; census at the fill16 freeze (36 READY rows awaiting
  verdicts; HELP-blocked 7 including a separate git21 row; git15 FIX row
  `t_261212021054a428f4` DONE, fleet main `3adb381`, orchestrator resume
  pending engine — evidence only). `04:12:56` has no in-tree carrier
  pre-write this run (G, grep over the tree), so no B clock is
  re-derived here.
- **Consequence:** the done seconds for the 9 non-allocated cluster rows
  (E11) are n/p. Overall wave position beyond "10th enumerated" is
  conditional. No per-row SEEN/READY hub instant for the subject row
  exists in-tree, so mirror/brief readability lag is unmeasurable
  directly (E9) — absence of a mirror complaint is not a zero reading.

## Evidence table — subject chain (git21)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | Subject row `t_26121203404310a391` filed | 2026-12-12T03:40:43Z | Row-id decode; 11th-earliest filing of the 16 enumerated (9 filed 03:16:26Z-03:16:44Z, git14 03:23:48Z, 6 filed 03:40:43Z-03:41:07Z); also this row's predecessor filing (`studies/git21-wave29-landing-1212.md:131`, 2026-12-12) | G/D |
| E2 | SEEN note for this row | n/p | No SEEN clock exists in this clone for `t_26121203404310a391`: the row id occurs in-tree only inside its own landed file (3 lines: `:4`, `:131`, `:351-352`, 2026-12-12, G `grep` this run). Filed->SEEN leg censored, refused not estimated | G (absence measured) |
| E3 | Agent's original commit (branch `burst/t_26121203404310a391`) | n/p | The landed file's READY line names the branch and puts branch/sha "on the row note" (`studies/git21-wave29-landing-1212.md:351-352`); that note is not in the clone and no local branch ref for this row exists (G, `git branch -a` this run). Original agent commit time and patch-id unmeasurable here | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing (the landed file carries a READY section + a full-suite pass line, `:347-352`, 2026-12-12) but publishes no READY timestamp or author. READY->LANDED latency cannot be computed from clone evidence — carried n/p, with commit->hub 177 s as the named substitute (stage table). Third consecutive git21 wave with this cell n/p (wave27, wave29, here) | G |
| E5 | Lander commit (LANDED sha, git side) `78ee31141c00557262e1c87df19e3ce15935985b` | 2026-12-12T04:09:59Z | Subject `SL-GOAL study git21-wave29-landing-1212 [fill24b] (burst agent git21, row t_26121203404310a391)`; author = committer (fleet identity), equal clocks 2026-12-11T23:09:59-05:00; parent `194600737ae4` (git16); 1 file, +352/-0 (G, `git show` this run). Lander-rewritten, not a preserved agent commit. 19th of 25 commits in the 04:09:16Z-04:10:09Z cluster | G |
| E6 | Hub done/LANDED note | 2026-12-12T04:12:56Z | Done at 04:12:56Z per this brief's git21 allocation line (B); 177 s after the E5 committer clock (D). The hub note's own sha text is not quoted in this brief and no hub note exists in-tree (E2) — the git-side LANDED sha is E5, labelled G; equivalence below is verified at content level against E5, patch-id level stated n/p (E3) | B; interval D |
| E7 | Squash equivalence (content level, verified myself) | checked 2026-12-12 | `git diff 78ee31141c005 HEAD -- studies/git21-wave29-landing-1212.md` = empty (0 lines, G) and `git log --all -- <file>` lists exactly 1 commit, `78ee31141c005` (G); E5 is an ancestor of HEAD `f4ea304727ec` (G, `merge-base --is-ancestor` exit 0). The landed patch is byte-identical to main at HEAD. Patch-id vs the agent original: n/p per E3 — equivalence claimed at content level only, and said so | G |
| E8 | First-try? | wave window 2026-12-12T04:12:13Z-04:13:10Z | First-try landing *on brief+clone evidence*: the brief's wave accounting lands this row once among the 16 allocations and names no FIX for git21; the subject file's own Check lines record a clean full-suite pass (line 347, 2026-12-12) with no later FIX section, and exactly one commit touches the file (E7). Any hub FIX note would live outside the clone (E2) — scoped claim, not asserted over hub notes | B/G |
| E9 | Brief-404 / mirror lag for this row | n/p (no evidence either way) | No mirror, 404 or brief-not-readable mention for `t_26121203404310a391` exists in its landed file (G, `grep -niE 'FIX\|mirror\|404'` this run: hits are the generic FIX-rounds question, the git15 FIX context, and E8's scoped claim) or in this brief's git21 allocation. The agent plainly executed from a readable brief to produce the landed file (G, E7), but with SEEN n/p (E2) any mirror lag before SEEN is unmeasurable — recorded as n/p, not 0 s. The same-cluster mirror-recovery row (`86552c1263`, 04:09:42Z) is git7's `t_261212035151d9a59c`, a different seat and row — not git21 evidence | B/G (absence) |
| E10 | Separate blocked git21 row | still blocked at fill16 freeze | Brief (B): HELP-blocked 7 still blocked at freeze, git21 among them, and "blocked rows are separate from landed ones". This landing clears subject row `t_26121203404310a391` only; the blocked row's id/clocks are n/p in this clone and are not touched or claimed here | B/G (absence) |
| E11 | Cohort frame | 2026-12-12T04:12:13Z-04:13:10Z | 16 enumerated allocations span 04:12:21Z-04:13:10Z (49 s, D on B inputs); matching 16 lander commits span 04:09:25Z-04:10:09Z inside a 25-commit cluster 04:09:16Z-04:10:09Z (53 s, G); commit->hub lags 176-185 s (D), git21 = 177 s. The other 9 cluster commits are git4 `584248046f` (04:09:16Z), git11 `2990836c4f`, git3 `6bef4fb320`, git12 `6c6a4dfe3d`, git10 `9b195f114c`, git1 `74beb8a7ae`, git5 `822d67821e`, git6 `eda106d969`, git7 `86552c1263` (04:09:42Z, G) — their hub seconds are n/p in the brief; conditionally on drain order they fill positions 1-4, 6, 7, 8, 11, 15 of 25. Brief window start 04:12:13Z precedes the first enumerated flip by 8 s, consistent with one of those 9 flipping first | B/G/D |
| E12 | git15 context (evidence only) | commits 2026-12-12T04:14:26Z | Brief (B): git15 WORKFLOW-PATCH proof landed 04:01:19Z, FIX row `t_261212021054a428f4` DONE (fleet main `3adb381`), orchestrator resume pending engine. Clone (G): `3adb38101f` at 04:14:26Z is the first commit after the 25-cluster (04:09:16Z-04:10:09Z), 257 s after its end. Resume state is n/p here and is not this study's to prove | B/G |

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration |
|---|---|---|
| Filed -> lander commit | 2026-12-12T03:40:43Z (G) -> 04:09:59Z (G) | 1756 s |
| Lander commit -> hub done | 2026-12-12T04:09:59Z (G) -> 04:12:56Z (B) | 177 s |
| Filed -> hub done (total) | 2026-12-12T03:40:43Z -> 04:12:56Z | 1933 s (= 1756 + 177) |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY -> LANDED | READY instant n/p (E4) | n/p — commit->hub 177 s is the measurable substitute and is *not* READY->LANDED: READY must precede the lander commit (E5), so READY->LANDED >= 177 s; no upper bound in clone evidence |
| LANDED -> leader probe | 2026-12-12T04:12:56Z (B) -> 04:18:25Z (B) | 329 s |
| Probe -> this refill row filed | 2026-12-12T04:18:25Z (B) -> 04:18:44Z (G decode, `t_2612120418442d629b`) | 19 s |

## Wave31 placement — the 16 enumerated allocations (B seconds, G commits)

Commit position is within the 25-commit cluster
2026-12-12T04:09:16Z-04:10:09Z (G); done position within the 16 the
brief enumerates. Lag = done (B) minus committer (G), recomputed (D).

| Hub pos (of 16) | Seat | Done (B) | Gap (s) | Commit pos (of 25) | Commit sha | Commit (G, UTC) | Lag (D) |
|---|---|---|---|---|---|---|---|
| 1 | git14 | 04:12:21Z | — | 5 | `c791499` | 04:09:25Z | 176 s |
| 2 | git20 | 04:12:30Z | 9 | 9 | `e846c82` | 04:09:32Z | 178 s |
| 3 | git34 | 04:12:33Z | 3 | 10 | `15d78e2` | 04:09:34Z | 179 s |
| 4 | git48 | 04:12:37Z | 4 | 12 | `430e497` | 04:09:37Z | 180 s |
| 5 | git33 | 04:12:39Z | 2 | 13 | `72e3292` | 04:09:39Z | 180 s |
| 6 | git37 | 04:12:42Z | 3 | 14 | `86de7de` | 04:09:41Z | 181 s |
| 7 | git47 | 04:12:49Z | 7 | 16 | `ff037d6` | 04:09:44Z | 185 s |
| 8 | git17 | 04:12:51Z | 2 | 17 | `00167a0` | 04:09:46Z | 185 s |
| 9 | git16 | 04:12:54Z | 3 | 18 | `1946007` | 04:09:57Z | 177 s |
| **10** | **git21 (subject)** | **04:12:56Z** | **2** | **19** | **`78ee311`** | **04:09:59Z** | **177 s** |
| 11 | git41 | 04:12:58Z | 2 | 20 | `214a91a` | 04:10:01Z | 177 s |
| 12 | git19 | 04:13:01Z | 3 | 21 | `fc4cd6f` | 04:10:03Z | 178 s |
| 13 | git42 | 04:13:03Z | 2 | 22 | `e706201` | 04:10:04Z | 179 s |
| 14 | git24 | 04:13:05Z | 2 | 23 | `0d00abf` | 04:10:06Z | 179 s |
| 15 | git36 | 04:13:08Z | 3 | 24 | `b7871b5` | 04:10:08Z | 180 s |
| 16 | git18 | 04:13:10Z | 2 | 25 | `ff871c1` | 04:10:09Z | 181 s |

Ordering arithmetic (D, recomputed 2026-12-12):

- Commit order = hub order for all 16 enumerated: commit positions in
  hub order are strictly increasing, **120/120 concordant pairs,
  0 discordant** (n=16, 16*15/2 = 120 pairs, every pair checked).
  9 cluster commits sit outside the enumerated set (positions 1-4, 6,
  7, 8, 11, 15; E11) — their hub seconds are n/p, so overall-wave
  concordance is scored at n=16.
- Filing order vs hub order: **53 concordant / 67 discordant** of 120
  (tau = (53-67)/120 = -0.117) — anti-predictive, weaker than wave29's
  0.138 and opposite in sign. Filing batches (nine at
  03:16:26Z-03:16:44Z, git14 alone at 03:23:48Z, six at
  03:40:43Z-03:41:07Z, G decode) interleave freely in drain order; the
  earliest-filed row (git16, 03:16:26Z) drained 9th, the subject (11th
  filed) 10th.
- Lags: min 176 s, max 185 s, spread 9 s, mean 179.5 s, median 179 s
  (n=16) — against wave29's 200-233 s (spread 33 s). The two 185 s lags
  (git47, git17) sit either side of the cluster's one 11 s commit gap
  (04:09:46Z -> 04:09:57Z, G; hub gap there only 3 s). git21's 177 s
  sits 2 s below median.
- Hub gaps: 2-9 s, sum 49 s (mean 3.3 s, median 3 s) over 15 gaps —
  inside the brief's 57 s window (04:12:13Z-04:13:10Z), whose start
  predates the first enumerated flip by 8 s and is consistent with, but
  does not measure, the first of the 9 non-enumerated flips (E11).
- Filed->commit bands by filing batch (D): the 03:40 batch (6 rows)
  spans 1712-1758 s; the 03:16 batch (9 rows) spans 3173-3220 s; git14
  alone 2737 s. The subject's 1756 s is the second-highest of its batch.
  The leg mixes agent build, READY wait and drain queue (SEEN/READY
  n/p), so the band is an upper envelope on queue-plus-build, and its
  batch tracking is consistent with queue wait dominating — not a
  per-seat speed ranking.

## Findings

1. **10th position is drain order under rewritten commits, not speed.**
   E5's author = committer identity (equal clocks, fleet identity) marks
   a lander-rewritten commit, so commit order *is* the lander's
   processing order — same regime wave29 measured at n=24 (276/276) and
   wave30 at its enumerated set. git21 at 10th enumerated / 19th commit
   = the lander reached it there; nothing about agent commit speed
   follows. Filing order predicts negatively here (tau -0.117).
2. **The commit->hub lag tightened; git presence is still not a hub
   verdict.** Lags 176-185 s (spread 9 s) vs wave29's 200-233 s (spread
   33 s): the hub flip now follows the git commit by ~3 min reliably,
   but reliably-lagged is not simultaneous — E5 sat on main at
   04:09:59Z while the hub flip is clocked 04:12:56Z. Unlike wave29's
   E11 anomaly, at this brief's probe (04:18:25Z) the whole wave31
   cluster had converged: last flip 04:13:10Z is 315 s before the
   probe, and the next cluster's commits (04:24:18Z+) postdate this
   row's filing (04:18:44Z), so no statement in the brief is contradicted
   by this clone. Hub state for the brief's "36 READY rows awaiting
   verdicts" (B) is n/p in-tree at this freeze.
3. **The priced legs are the ends; the middle stays censored for the
   third git21 wave running — and the censor is in lane code.**
   Filed->commit 1756 s (G) and commit->done 177 s (G+B) are clocked;
   SEEN/READY instants are n/p (E2/E4). The board events carry `at`
   (`superleader/status.py:20`, 2026-12-12 in-tree), but the burst
   lane's `notes_of` rebuilds each note as `{by, note}` and discards
   `at` (`burst/supervisor.py:102-106`, G this run). Every study in
   this lineage has inherited that censoring from the lane, not from
   the seats: READY->LANDED — the latency a leader manages — remains
   unmeasurable here, with only the labelled substitute
   READY->LANDED >= 177 s (stage table).
4. **Squash equivalence holds at content level, verified — and only
   there.** E7: sole commit touching the file, empty diff vs HEAD
   `f4ea304727ec`, ancestor check passes. Patch-id vs the agent original
   is n/p (E3: branch ref and row note absent). "Verified squash"
   without the level named would overclaim (git24 rule, 2026-12-12).
5. **First-try on B+G evidence; no mirror evidence for this row; the
   blocked sibling is untouched.** No FIX is named for this row in the
   brief and its file records a clean suite pass (E8). No mirror/404
   complaint exists for this row in clone or brief, but SEEN n/p makes
   mirror lag unmeasurable rather than zero (E9) — the same-cluster
   mirror-recovery row is git7's, not git21's. The seat's separate
   HELP-blocked row (E10) is a different row id at the same freeze —
   landing this row neither clears nor evidences it.
6. **Honest negatives.** (a) The 9 non-enumerated cluster rows' hub
   seconds are n/p — overall position "19th of 25" for commits is
   measured (G), hub position is conditional on drain order holding
   for them (proven only at n=16). (b) SEEN/READY/original-commit n/p
   (E2-E4). (c) Hub seconds are B; a hub export contradicting one
   re-opens the placement table, not silently. (d) Filed->commit mixes
   build + waits (placement arithmetic above) — batch bands are not
   seat speeds. (e) One wave: rules below are calibrated on n=16 priced
   pairs + a 25-count cluster match and must be re-measured next wave.

## Proven math (flagged, any age — not counted as dated sources)

- **Concordance counting**: for n=16 the pair total is 16*15/2 = 120;
  tau = (C-D)/(C+D) is a pure order statistic on the labelled clocks
  above, recomputed 2026-12-12.
- **FIFO invariance**: a queue serving in arrival order preserves it
  regardless of service-gap jitter; the 9 s lag spread (176-185 s) is
  jitter accumulation (incl. the one 11 s commit gap), not reordering.
  Finding 1 measures exactly this shape.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py`: tool within 60 days,
method within 2 years. All dated sources below are fleet artifacts
dated 2026-12-12, in-threshold.

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill16 brief — wave31 frame, 16 done seconds incl. subject 04:12:56Z, probe OPEN=0, census counts (36 READY awaiting, HELP-blocked 7, git15 FIX `3adb381`) | 2026-12-12 | E6, E10, E11, E12, placement table (B) |
| S2 | `studies/git21-wave29-landing-1212.md` — subject file itself: READY section, suite pass line, predecessor filing decode | 2026-12-12 | E1, E3, E4, E8, E9 |
| S3 | Lander commit `78ee31141c005` + 25-commit cluster + git15 commit `3adb38101f` (`git show` / `git log`, this clone, HEAD `f4ea304727ec`) | 2026-12-12 | E5, E7, E11, E12, placement table (G) |
| S4 | `studies/git8-wave30-landing-1212.md` — nearest preceding wave, READY bracket discipline | 2026-12-12 | Findings 1, 3 lineage |
| S5 | `studies/git21-wave27-landing-1212.md` — same-seat lineage, wave27 lag band contrast | 2026-12-12 | Finding 1 lineage; E1 filing chain |
| S6 | `studies/git24-fill12first-landing-1212.md` — rewritten-commit regime, squash-level discipline | 2026-12-12 | Findings 1, 4; ranked rules 1, 4 |
| S7 | `studies/git37-wave25-landing-1212.md` — tier grading, n/p discipline for censored legs | 2026-12-12 | Evidence boundary, E2/E4 grading |
| S8 | `tools/study_freshness_check.py` — 60-day tool / 2-year method freshness rule; plus clone state this run (`tools/test_study_door.py` absent, 302 studies files, stand-down log = 0 lines); lane censor `burst/supervisor.py:102-106` | 2026-12-12 | Age-class labels; Finding 3; DONE-10/10 note |

In-threshold count (sources S1-S8): 8. Interval/concordance arithmetic
(1756 s, 177 s, 1933 s, 120 pairs, tau -0.117, lags 176-185 s) was
recomputed 2026-12-12 with stdlib datetime; it is proven arithmetic,
labelled D where used, and not counted.

## Ranked conclusion (first = do first)

1. **Classify the landed commit before reading any order from it
   (first = do first).** Rewritten (fleet identity, equal author/
   committer clocks, E5) => commit order is drain order and says nothing
   about agent speed. One `git show -s` per landing settles the regime;
   git21's 10th place here is a queue place, full stop.
2. **Stop discarding note timestamps in the lane.** `notes_of` drops
   `at` (`burst/supervisor.py:102-106`, G), censoring SEEN/READY for the
   third consecutive git21 wave (E2/E4, Finding 3). Preserving `at`
   makes READY->LANDED measurable next wave — the latency leaders
   actually manage — instead of another n/p cell.
3. **Never report "landed" from git-main presence alone.** E5 sat on
   main 177 s before its hub flip; only the tightened band (176-185 s)
   lets presence predict the flip. A landing claim needs the hub done
   flip (or a probe reading OPEN=0).
4. **Verify squash equivalence at a named level.** Content level (E7)
   verified myself this run; patch-id level n/p (E3). State the level
   every time — the brief's done second is hub note text, not a proof
   by itself.
5. **Score order claims on the read-back n; keep the rest conditional.**
   n=16 enumerated here (120/120); the other 9 cluster rows rest on
   count match + window start only. Write "10th of 16 enumerated",
   never "19th landed" as a measured hub fact.
6. **Keep rows separate at seat level.** A landed row does not clear a
   seat's other blocked row (E10): report per-row-id state (landed
   `t_26121203404310a391` vs blocked sibling n/p), never per-seat
   verdicts merged across rows.

## First executable step

On the next wave this seat observes: write one line per row — filed
(row-id decode), SEEN/READY instants from hub notes with `at`
preserved (rule 2), lander commit class (rewritten vs preserved), hub
done second, git-ancestor check — then check commit order against hub
order and the lag band (this wave: 176-185 s), and record the hub flip
separately from git presence. Check: the readout reproduces this
file's stage table (1756 s + 177 s = 1933 s; 120/120 concordant at
n=16) from hub notes + `git log` alone, with READY->LANDED filled
rather than n/p and the 9 non-enumerated cluster rows' hub seconds
read back (falsifying or confirming Finding 6a's conditional
positions). This row changes no code; its deliverable is this study.

## Risks and open questions

- Hub done seconds are B (no in-tree carrier, E6). If a hub export
  contradicts a brief instant, the placement table and Findings 1-2
  must be re-issued, not patched silently.
- The 9 non-enumerated cluster rows' positions are conditional
  (Finding 6a). Falsifier: any hub second for a position 1-4/6/7/8/11/15
  commit outside commit order or outside the
  2026-12-12T04:12:13Z-04:13:10Z window.
- The subject's SEEN/READY instants, original commit and any mirror lag
  are outside the clone (E2-E4, E9); a future hub export supersedes the
  n/p cells, not the G cells. Finding 3 names the lane code that
  drops the timestamps at source.
- Census counts (36 READY awaiting at brief freeze, HELP-blocked 7) are
  B; this clone's later clusters (04:24:18Z+) postdate the brief filing
  and say nothing about hub verdict state at the brief freeze (Finding 2).
- git15's resume state (`3adb381`, 2026-12-12T04:14:26Z, G) is cited as
  brief context only; pending-engine proof (B) is not this study's to give.
- This audit changes no code and no provider/model rule (C10/C12
  unaffected): it orders existing clocks only.

## FILES

- studies/git21-wave29-landing-1212.md is the subject (read only);
  studies/git21-wave31-landing-1212.md is new — this row's only file.

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave31-landing-1212.md`
  -> `53` (exit 0; >= 5 required; 8 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave31-landing-1212.md`
  -> `dated=12 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `git log main --oneline -- studies/git21-wave31-landing-1212.md`
  -> 0 lines pre-write (see header).
- Commit scope: only `studies/git21-wave31-landing-1212.md` is added by
  this row (pre-existing harness `opencode.json` edit is not this row's).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 297.09s` (checker sub-agent run, exit 0; this row adds no code).

## READY

READY: branch `burst/t_2612120418442d629b`; branch/sha + CHECK output
recorded on the row note with the READY, per done-when 3.
