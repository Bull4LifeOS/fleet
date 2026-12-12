# SL-GOAL study: git21 wave29 landing — fill20 wave27 row audited at its 03:29:35Z flip (fill24b)

Study date: 2026-12-12
Seat: git21 · This row: `t_26121203404310a391` (SL-GOAL fill24b,
wave29 replacements) · Subject row: `t_261212023456ccd978`
(`git21-wave27-landing-1212` [fill20], done 2026-12-12T03:29:35Z per
this row's brief) · Slug: `git21-wave29-landing-1212`

Freeze: git/clone scan measured 2026-12-12T03:56:05Z this run; brief-supplied
hub clocks (wave window, leader probe, every allocation done second) are
labelled B wherever used. Scan HEAD `a6574fd07902` (committer
2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z), 253 files in `studies/`
pre-write. Every count below is true only at its stated freeze.
Stand-down (done-when 0): `studies/git21-wave29-landing-1212.md` absent and
`git log main --oneline -- studies/git21-wave29-landing-1212.md` = 0 lines
this run, so no other row landed this file first — proceed.

FILES: studies/git21-wave29-landing-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: seat git21 holds zero open goals after its subject row
  `t_261212023456ccd978` flipped done at 2026-12-12T03:29:35Z in the
  wave29 burst (brief: burst_lander landed 25 git rows on 2026-12-12,
  done_at 2026-12-12T03:28:45Z-03:29:55Z window, leader probe
  2026-12-12T03:40:27Z OPEN=0 per listed seat). Audit that row's note
  chain (filed -> SEEN -> READY -> LANDED note), READY->LANDED latency,
  first-try or FIX-rounds, squash equivalence verified myself, then >=5
  dated sources + ranked conclusion (first = do first). Note separately:
  this seat also carries a HELP-blocked row at the brief freeze (B) — a
  different row, not cleared by this landing.
- BEST: reuse the same-seat predecessor (`studies/git21-wave27-landing-1212.md`,
  2026-12-12), which is the subject row's own landed output, and the
  rewritten-commit discipline it inherited from
  `studies/git24-fill12first-landing-1212.md` (2026-12-12). This file adds
  only what the predecessor cannot contain: the 03:29:35Z flip itself,
  18th of 24 enumerated, inside a 25-commit cluster whose lag band
  (200-233 s) is wider than wave27's (198-217 s).
- DATA: (G, measured this run) lander commit `eb0cfe72c4d3` at
  2026-12-11T22:25:48-05:00 = 2026-12-12T03:25:48Z, 1 file +316, parent
  `8658839faedef`; 25-commit cluster 2026-12-12T03:24:53Z-03:26:33Z;
  row-id filing decodes; a second 7-commit cluster at
  2026-12-12T03:39:14Z-03:39:26Z. (B) wave29 window / 24 allocation done
  seconds, leader probe, census counts. (D) stdlib-datetime intervals
  recomputed this run. Provenance key: **B** brief-supplied hub clock ·
  **G** measured in this clone · **D** derived arithmetic on labelled inputs.
- PLAN: (1) subject chain with tier per leg, n/p where censored; (2) stage
  table pricing filed->commit and commit->hub, READY->LANDED carried n/p
  with the measurable substitute named; (3) 24-row wave29 placement
  (commit position, done position, lag) + concordance counts; (4) the
  03:39 cluster against the brief's "7 READY awaiting verdicts" line;
  (5) ranked rules; (6) checker sub-agent runs brief CHECK + freshness
  + full suite.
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

Subject row `t_261212023456ccd978` (seat git21's fill20 wave27 study)
flipped done at 2026-12-12T03:29:35Z per this brief — 18th of the 24
enumerated wave29 allocations, 50 s after the brief-flagged first flip
(git36, 2026-12-12T03:28:45Z). **What is the row's clocked chain, and
what does an 18th position in a lander-rewritten drain actually prove —
in particular, when the same clone already shows the next 7 READY rows'
commits minutes before the brief says they still await verdicts?**

One-sentence answer: **filed->commit 3052 s and commit->done 227 s
(filed->done 3279 s) are clocked; commit order equals hub order on
276/276 enumerated pairs (n=24) while filing order is near-uninformative
(157/119, tau 0.138) — so 18th position is drain processing order under
rewritten commits, not seat speed; and git-main presence at
2026-12-12T03:39Z is not a hub verdict, which is why the brief could
truthfully say 7 READY rows still awaited verdicts at its freeze.**

## Evidence boundary (read before the tables)

- **In this clone (G):** row-id filing decodes; the lander commit
  `eb0cfe72c4d3` (sha, clocks, parent, stat); the subject study's contents
  and its own Check lines (`studies/git21-wave27-landing-1212.md:299-316`,
  2026-12-12); the 25-commit cluster clocks; the 03:39 second cluster;
  absence of any exported hub note chain (`.gitignore` excludes
  `.superleader/`, 2026-12-12 in-tree).
- **From this row's brief only (B):** wave29 frame
  2026-12-12T03:28:45Z-03:29:55Z and "25 flips"; each allocation's done
  second; leader probe 2026-12-12T03:40:27Z OPEN=0 per listed seat;
  census at the fill24b freeze (7 READY rows awaiting verdicts
  git2/git3/git4/git5/git7/git8/git29; HELP-blocked 7 including a
  separate git21 row; git15 FIX landed on fleet main `405c3d3`,
  proof pending next burst run — evidence only). `03:29:35` has no
  in-tree carrier pre-write this run (G, grep over the tree), so no B
  clock is re-derived here.
- **Consequence:** the done second for the 1 non-allocated cluster row
  (git6, E10) is n/p. Overall wave position beyond "18th enumerated" is
  conditional. No per-row SEEN/READY hub instant for the subject row
  exists in-tree. Hub verdict state at this freeze (2026-12-12T03:56:05Z)
  for the 03:39 cluster rows is likewise n/p (E11).

## Evidence table — subject chain (git21)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | Subject row `t_261212023456ccd978` filed | 2026-12-12T02:34:56Z | Row-id decode; 13th-earliest filing of the 24 enumerated (11 filed 02:24:27Z-02:24:53Z, 12 filed 02:34:53Z-02:35:17Z, 1 filed 02:52:50Z); also this refill's predecessor filing (`studies/git21-wave27-landing-1212.md:118`, 2026-12-12) | G/D |
| E2 | SEEN note for this row | n/p | No SEEN clock exists in this clone for `t_261212023456ccd978`: the row id occurs in-tree only inside its own landed file and its successors' citations (G, `git grep` this run). Filed->SEEN leg censored, refused not estimated | G (absence measured) |
| E3 | Agent's original commit (branch `burst/t_261212023456ccd978`) | n/p | The landed file's READY line names the branch and puts branch/sha "on the row note" (`studies/git21-wave27-landing-1212.md:315-316`); that note is not in the clone and no local branch ref for this row exists (G, `git branch -a` this run). Original agent commit time and patch-id unmeasurable here | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing (the landed file carries a READY section + a full-suite pass line, `:311-316`, 2026-12-12) but publishes no READY timestamp or author. READY->LANDED latency cannot be computed from clone evidence — carried n/p, with commit->hub 227 s as the named substitute (stage table) | G |
| E5 | Lander commit (LANDED sha, git side) `eb0cfe72c4d3b47c23402f87c328f7710ca8d960` | 2026-12-12T03:25:48Z | Subject `SL-GOAL study git21-wave27-landing-1212 [fill20] (burst agent git21, row t_261212023456ccd978)`; author = committer (fleet identity), equal clocks 2026-12-11T22:25:48-05:00; parent `8658839faedef` (git28); 1 file, +316/-0 (G, `git show` this run). Lander-rewritten, not a preserved agent commit. 18th of 25 commits in the 03:24:53Z-03:26:33Z cluster | G |
| E6 | Hub done/LANDED note | 2026-12-12T03:29:35Z | Done at 03:29:35Z per this brief's git21 allocation line (B); 227 s after the E5 committer clock (D). The hub note's own sha text is not quoted in this brief and no hub note exists in-tree (E2) — the git-side LANDED sha is E5, labelled G; equivalence below is verified at content level against E5, patch-id level stated n/p (E3) | B; interval D |
| E7 | Squash equivalence (content level, verified myself) | checked 2026-12-12 | `git diff eb0cfe72c4d3 HEAD -- studies/git21-wave27-landing-1212.md` = empty (0 lines, G) and `git log --all -- <file>` lists exactly 1 commit, `eb0cfe72c4d3` (G); E5 is an ancestor of HEAD `a6574fd07902` (G, `merge-base --is-ancestor` exit 0). The landed patch is byte-identical to main at HEAD. Patch-id vs the agent original: n/p per E3 — equivalence claimed at content level only, and said so | G |
| E8 | First-try? | wave window 2026-12-12T03:28:45Z-03:29:55Z | First-try landing *on brief+clone evidence*: the brief's wave accounting lands this row once among the 24 allocations and names no FIX for git21; the subject file's own Check lines record a clean full-suite pass (`5069 passed, 4 skipped, 309 xfailed`, 2026-12-12, `studies/git21-wave27-landing-1212.md:311`) with no later FIX section, and exactly one commit touches the file (E7). Any hub FIX note would live outside the clone (E2) — scoped claim, not asserted over hub notes | B/G |
| E9 | Separate blocked git21 row | still blocked at fill24b freeze | Brief (B): HELP-blocked 7 still blocked at freeze, git21 among them, and "blocked rows are separate from landed ones". This landing clears subject row `t_261212023456ccd978` only; the blocked row's id/clocks are n/p in this clone and are not touched or claimed here | B/G (absence) |
| E10 | Cohort frame | 2026-12-12T03:28:45Z-03:29:55Z | 24 enumerated allocations span 03:28:45Z-03:29:51Z (66 s, D on B inputs); matching 24 lander commits span 03:24:53Z-03:26:31Z inside a 25-commit cluster ending 03:26:33Z (100 s, G); commit->hub lags 200-233 s (D), git21 = 227 s. The 25th cluster commit is git6's `8818f13a4127` (03:26:33Z, G); its hub second is n/p — conditional on drain order it would close the brief's 70 s window | B/G/D |
| E11 | 7 READY rows (git2/git3/git4/git5/git7/git8/git29) | commits 2026-12-12T03:39:14Z-03:39:26Z | Brief (B) at its freeze: still awaiting verdicts. Clone (G) at HEAD `a6574fd07902`: all 7 lander commits already on main — git29 `29401354e39b` 03:39:14Z, git8 `bd291cc0325a` 03:39:16Z, git3 `b450b8dae771` 03:39:18Z, git2 `3fbb10af4a49` 03:39:20Z, git4 `e748c8fa7fe9` 03:39:21Z, git7 `7741dbfbd63f` 03:39:24Z, git5 `387d5f094738` 03:39:26Z — preceded by kit commit `5923f7da5577` at 03:39:02Z. Hub verdict state at this freeze is n/p in-tree; git presence is measured, verdict is not | B/G |

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration |
|---|---|---|
| Filed -> lander commit | 2026-12-12T02:34:56Z (G) -> 03:25:48Z (G) | 3052 s |
| Lander commit -> hub done | 2026-12-12T03:25:48Z (G) -> 03:29:35Z (B) | 227 s |
| Filed -> hub done (total) | 2026-12-12T02:34:56Z -> 03:29:35Z | 3279 s (= 3052 + 227) |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY -> LANDED | READY instant n/p (E4) | n/p — commit->hub 227 s is the measurable substitute and is *not* READY->LANDED: READY must precede the lander commit (E5), so READY->LANDED >= 227 s; no upper bound in clone evidence |
| LANDED -> leader probe | 2026-12-12T03:29:35Z (B) -> 03:40:27Z (B) | 652 s |
| Probe -> this refill row filed | 2026-12-12T03:40:27Z (B) -> 03:40:43Z (G decode, `t_26121203404310a391`) | 16 s |

## Wave29 placement — the 24 enumerated allocations (B seconds, G commits)

Commit position is within the 25-commit cluster
2026-12-12T03:24:53Z-03:26:33Z (G); done position within the 24 the
brief enumerates. Lag = done (B) minus committer (G), recomputed (D).

| Hub pos (of 24) | Seat | Done (B) | Gap (s) | Commit pos (of 25) | Commit sha | Commit (G, UTC) | Lag (D) |
|---|---|---|---|---|---|---|---|
| 1 | git36 | 03:28:45Z | — | 1 | `6fcf5e0` | 03:24:53Z | 232 s |
| 2 | git13 | 03:28:48Z | 3 | 2 | `5ce4a38` | 03:24:56Z | 232 s |
| 3 | git26 | 03:28:51Z | 3 | 3 | `08cce03` | 03:24:58Z | 233 s |
| 4 | git49 | 03:28:54Z | 3 | 4 | `dbba457` | 03:25:01Z | 233 s |
| 5 | git39 | 03:28:57Z | 3 | 5 | `a7e3029` | 03:25:04Z | 233 s |
| 6 | git23 | 03:28:59Z | 2 | 6 | `4f03f7a` | 03:25:07Z | 232 s |
| 7 | git1 | 03:29:02Z | 3 | 7 | `07ef445` | 03:25:09Z | 233 s |
| 8 | git37 | 03:29:05Z | 3 | 8 | `278dd3b` | 03:25:12Z | 233 s |
| 9 | git35 | 03:29:08Z | 3 | 9 | `c262a96` | 03:25:15Z | 233 s |
| 10 | git38 | 03:29:11Z | 3 | 10 | `246c51c` | 03:25:18Z | 233 s |
| 11 | git34 | 03:29:14Z | 3 | 11 | `38ed789` | 03:25:21Z | 233 s |
| 12 | git46 | 03:29:17Z | 3 | 12 | `d05d9b9` | 03:25:25Z | 232 s |
| 13 | git33 | 03:29:20Z | 3 | 13 | `6bbca5e` | 03:25:31Z | 229 s |
| 14 | git32 | 03:29:23Z | 3 | 14 | `6533d20` | 03:25:35Z | 228 s |
| 15 | git43 | 03:29:26Z | 3 | 15 | `a60d7a4` | 03:25:38Z | 228 s |
| 16 | git27 | 03:29:29Z | 3 | 16 | `e746074` | 03:25:41Z | 228 s |
| 17 | git28 | 03:29:32Z | 3 | 17 | `8658839` | 03:25:45Z | 227 s |
| **18** | **git21 (subject)** | **03:29:35Z** | **3** | **18** | **`eb0cfe7`** | **03:25:48Z** | **227 s** |
| 19 | git30 | 03:29:38Z | 3 | 19 | `59dfaf8` | 03:25:54Z | 224 s |
| 20 | git40 | 03:29:41Z | 3 | 20 | `59c38b0` | 03:26:00Z | 221 s |
| 21 | git50 | 03:29:44Z | 3 | 21 | `3f1d0c0` | 03:26:11Z | 213 s |
| 22 | git25 | 03:29:46Z | 2 | 22 | `5cb792f` | 03:26:15Z | 211 s |
| 23 | git22 | 03:29:49Z | 3 | 23 | `55e7985` | 03:26:27Z | 202 s |
| 24 | git24 | 03:29:51Z | 2 | 24 | `1a1c07f` | 03:26:31Z | 200 s |

Ordering arithmetic (D, recomputed 2026-12-12):

- Commit order = hub order for all 24 enumerated: commit positions in
  hub order are strictly increasing, **276/276 concordant pairs,
  0 discordant** (n=24, 24*23/2 = 276 pairs, every pair checked).
  One cluster commit sits after all enumerated ones (position 25:
  git6 `8818f13a4127`, 03:26:33Z, G) — its hub second is n/p, so
  overall-wave concordance is scored at n=24.
- Filing order vs hub order: **157 concordant / 119 discordant** of 276
  (tau = (157-119)/276 = 0.138) — near-uninformative, weaker than
  wave27's 0.368. Filing batches (02:24:27Z-02:24:53Z, 02:34:53Z-
  02:35:17Z, one 02:52:50Z straggler, G decode) interleave freely in
  drain order; the straggler (git1, E1) drained 7th.
- Lags: min 200 s, max 233 s, spread 33 s, mean 226.3 s, median 230.5 s
  (n=24). The head holds a flat 232-233 s for 12 commits; the tail
  decays (229 -> 200 s) as commit gaps widen (6 s, 11 s, 12 s at
  03:25:54Z-03:26:27Z) while hub gaps hold at 2-3 s — drain kept its
  cadence while commits slowed. git21's 227 s sits 3.5 s below median.
- Hub gaps: 2-3 s, sum 66 s (mean 2.9 s, median 3 s) over 23 gaps —
  inside the brief's 70 s window (03:28:45Z-03:29:55Z), whose end is
  consistent with, but does not measure, the 25th flip (E10).

## Findings

1. **18th position is drain order under rewritten commits, not speed.**
   E5's author = committer identity (equal clocks, fleet identity) marks
   a lander-rewritten commit, so commit order *is* the lander's
   processing order — same regime git24 named at E5
   (`studies/git24-fill12first-landing-1212.md:70`, 2026-12-12) and
   wave27 measured at n=20 (190/190). git21 at 18th = the lander reached
   it 18th; nothing about agent commit speed follows. Filing order
   predicts almost nothing here (tau 0.138).
2. **Git-main presence is not a hub verdict (new this wave).** The clone
   at this freeze already contains all 7 lander commits of the rows the
   brief (B) lists as "READY still await verdicts" (E11, commits
   03:39:14Z-03:39:26Z, minutes before the brief row was filed at
   03:40:43Z). Both statements are true at their tiers: commits land in
   git first, hub done flips follow after a lag (this wave: 200-233 s,
   so ~03:42:xxZ expected for the 03:39 cluster — an expectation, not a
   measured hub clock). Any report that reads git log as "landed"
   without the hub flip overclaims by exactly that lag.
3. **The priced subject legs are the ends; the middle stays censored.**
   Filed->commit 3052 s (G) and commit->done 227 s (G+B) are clocked;
   SEEN/READY instants are n/p (E2/E4), so READY->LANDED — the latency a
   leader manages — is still unmeasurable for this row, the second wave
   running. The substitute is labelled as such: READY->LANDED >= 227 s,
   no upper bound (stage table).
4. **Squash equivalence holds at content level, verified — and only
   there.** E7: sole commit touching the file, empty diff vs HEAD
   `a6574fd07902`, ancestor check passes. Patch-id vs the agent original
   is n/p (E3: branch ref and row note absent). "Verified squash"
   without the level named would overclaim (git24 rule, 2026-12-12).
5. **First-try on B+G evidence; the blocked sibling row is untouched.**
   No FIX is named for this row in the brief and its file records a
   clean suite pass (E8). The seat's separate HELP-blocked row (E9) is
   a different row id at the same freeze — landing this row neither
   clears nor evidences it. Seat-level "git21 landed, therefore
   unblocked" readings are refuted by the brief's own census wording.
6. **Honest negatives.** (a) The 25th cluster row's hub second is n/p —
   overall position "18th of 25" is conditional on drain order holding
   for it (proven only at n=24). (b) SEEN/READY/original-commit n/p
   (E2-E4). (c) Hub seconds are B; a hub export contradicting one
   re-opens the placement table, not silently. (d) Hub state at this
   freeze for the 03:39 cluster is n/p (E11) — Finding 2's expected
   ~03:42:xxZ flips are a falsifiable prediction, not evidence.
   (e) One wave: rules below are calibrated on n=24 priced pairs + a
   25-count cluster match and must be re-measured next wave.

## Proven math (flagged, any age — not counted as dated sources)

- **Concordance counting**: for n=24 the pair total is 24*23/2 = 276;
  tau = (C-D)/(C+D) is a pure order statistic on the labelled clocks
  above, recomputed 2026-12-12.
- **FIFO invariance**: a queue serving in arrival order preserves it
  regardless of service-gap jitter; the 33 s lag spread (200-233 s) is
  jitter accumulation (incl. the widening tail commit gaps), not
  reordering. Finding 1 measures exactly this shape.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py`: tool within 60 days,
method within 2 years. All dated sources below are fleet artifacts
dated 2026-12-11 to 2026-12-12, in-threshold.

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill24b brief — wave29 frame, 24 done seconds incl. subject 03:29:35Z, probe OPEN=0, census counts (7 READY awaiting, HELP-blocked 7, git15 FIX `405c3d3`) | 2026-12-12 | E6, E9, E10, E11, placement table (B) |
| S2 | `studies/git21-wave27-landing-1212.md` — subject file itself: READY section, suite pass line, predecessor filing decode | 2026-12-12 | E1, E3, E4, E8 |
| S3 | Lander commit `eb0cfe72c4d3` + 25-commit cluster + 03:39 cluster (`git show` / `git log`, this clone, HEAD `a6574fd07902`) | 2026-12-12 | E5, E7, E10, E11, placement table (G) |
| S4 | `studies/git21-helpr-landing-1212.md` — same-seat predecessor wave, preserved-commit regime contrast | 2026-12-12 | Finding 1 lineage |
| S5 | `studies/git24-fill12first-landing-1212.md` — rewritten-commit regime, squash-level discipline | 2026-12-12 | Findings 1, 4; ranked rules 1, 4 |
| S6 | `studies/git37-wave25-landing-1212.md` — tier grading, n/p discipline for censored legs | 2026-12-12 | Evidence boundary, E2/E4 grading |
| S7 | `studies/own-fill12-burst-first-1210.md` — commit order = landing order precedent | 2026-12-11 | Finding 1 law lineage |
| S8 | `tools/study_freshness_check.py` — 60-day tool / 2-year method freshness rule; plus clone state this run (`tools/test_study_door.py` absent, 253 studies files, stand-down log = 0 lines) | 2026-12-12 | Age-class labels; DONE-10/10 note |

In-threshold count (sources S1-S8): 8. Interval/concordance arithmetic
(3052 s, 227 s, 3279 s, 276 pairs, tau 0.138, lags 200-233 s) was
recomputed 2026-12-12 with stdlib datetime; it is proven arithmetic,
labelled D where used, and not counted.

## Ranked conclusion (first = do first)

1. **Classify the landed commit before reading any order from it
   (first = do first).** Rewritten (fleet identity, equal author/
   committer clocks, E5) => commit order is drain order and says nothing
   about agent speed. One `git show -s` per landing settles the regime;
   git21's 18th place here is a queue place, full stop.
2. **Never report "landed" from git-main presence alone.** E11: the
   03:39 commits sat on main while the brief still (truthfully) listed
   those rows as awaiting verdicts. A landing claim needs the hub done
   flip (or a probe reading OPEN=0) — git log alone overclaims by the
   commit->hub lag (200-233 s this wave).
3. **Publish the READY timestamp on the row.** E4 is n/p for the second
   consecutive git21 wave, so READY->LANDED is unmeasurable; only the
   227 s commit->hub substitute exists. A READY note carrying
   "READY <ISO time> by <seat>" closes the hole next wave (same rule
   wave27 ranked 2nd — still unimplemented in evidence).
4. **Verify squash equivalence at a named level.** Content level (E7)
   verified myself this run; patch-id level n/p (E3). State the level
   every time — the brief's done second is hub note text, not a proof
   by itself.
5. **Score order claims on the read-back n; keep the rest conditional.**
   n=24 enumerated here (276/276); the 25th cluster row rests on count
   match + window end only. Write "18th of 24 enumerated", never
   "18th of 25" as a measured fact.
6. **Keep rows separate at seat level.** A landed row does not clear a
   seat's other blocked row (E9): report per-row-id state (landed
   `t_261212023456ccd978` vs blocked sibling n/p), never per-seat
   verdicts merged across rows.

## First executable step

On the next wave this seat observes: write one line per row — filed
(row-id decode), READY instant from the hub note, lander commit class
(rewritten vs preserved), hub done second, git-ancestor check — then
check commit order against hub order and the lag band (this wave:
200-233 s), and record the hub flip separately from git presence
(E11). Check: the readout reproduces this file's stage table
(3052 s + 227 s = 3279 s; 276/276 concordant at n=24) from hub notes +
`git log` alone, with READY->LANDED filled rather than n/p and the
03:39 cluster's hub flips read back at their measured seconds
(falsifying or confirming Finding 2's ~03:42:xxZ expectation). This row
changes no code; its deliverable is this study.

## Risks and open questions

- Hub done seconds are B (no in-tree carrier, E6). If a hub export
  contradicts a brief instant, the placement table and Findings 1-3
  must be re-issued, not patched silently.
- The 25th cluster row's position is conditional (Finding 6a).
  Falsifier: any hub second for git6's `8818f13a4127` outside commit
  order or outside the 03:28:45Z-03:29:55Z window.
- The subject's SEEN/READY instants and original commit are outside
  the clone (E2-E4); a future hub export supersedes the n/p cells, not
  the G cells.
- Census counts (7 READY awaiting at brief freeze, HELP-blocked 7) are
  B; E11 shows git commits for the 7 by 03:39:26Z but no transition
  into or out of hub verdict state is claimed from this evidence.
- git15's pause/FIX state (`405c3d3`, 2026-12-12T03:33:12Z, G) is
  cited as brief context only; proof pending next burst run (B) is
  not this study's to give.
- This audit changes no code and no provider/model rule (C10/C12
  unaffected): it orders existing clocks only.

## FILES

- studies/git21-wave29-landing-1212.md (new; this row's only file)

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave29-landing-1212.md`
  -> `52` (exit 0; >= 5 required; 8 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave29-landing-1212.md`
  -> `dated=13 oldest=2026-12-11 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `git log main --oneline -- studies/git21-wave29-landing-1212.md`
  -> 0 lines pre-write (see header).
- Commit scope: only `studies/git21-wave29-landing-1212.md` is added by
  this row (pre-existing harness `opencode.json` edit is not this row's).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 163.04s` (checker sub-agent run, exit 0; this row adds no code).

## READY

READY: branch `burst/t_26121203404310a391`; branch/sha + CHECK output
recorded on the row note with the READY, per done-when 3.
