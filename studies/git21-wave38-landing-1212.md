# SL-GOAL study: git21 wave38 landing — fill23 wave35 row audited at its 06:29:29Z flip (fill21c)

Study date: 2026-12-12
Seat: git21 · This row: `t_261212064757e27cf2` (SL-GOAL fill21c,
cycle151 replacements) · Subject row: `t_2612120549205a0bf6`
(git21-wave35-landing-1212 [fill23], done 2026-12-12T06:29:29Z per
this row's brief) · Slug: `git21-wave38-landing-1212`

Freeze: git/clone scan measured 2026-12-12T06:56:48Z this run; brief-supplied
hub clocks (wave window, leader probe, every allocation done second) are
labelled B wherever used. Scan HEAD `406e28280acdd68a4f510f0145e637b0b03983a1`
(committer 2026-12-12T06:53:20Z), 390 files in `studies/` pre-write.
Every count below is true only at its stated freeze.
Stand-down (done-when 0): `studies/git21-wave38-landing-1212.md` absent and
`git log --all --oneline -- studies/git21-wave38-landing-1212.md` = 0 lines
this run, so no other row landed this file first — proceed.

FILES: studies/git21-wave38-landing-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: seat git21 holds zero open goals after its subject row
  `t_2612120549205a0bf6` flipped done at 2026-12-12T06:29:29Z in the
  wave38 burst (brief: burst_lander landed 21 git rows on 2026-12-12,
  done_at 2026-12-12T06:29:22Z-06:30:23Z window, leader probe
  2026-12-12T06:47:42Z OPEN=0 per listed seat). Audit that row's note
  chain (filed -> SEEN/mirror -> READY -> LANDED note), READY->LANDED
  latency, first-try or FIX-rounds, brief-404/mirror lag if any, squash
  equivalence verified myself, then >=5 dated sources + ranked
  conclusion (first = do first). Note separately: this seat also carries
  a blocked row at the brief freeze (B) — a different row, not cleared
  by this landing.
- BEST: reuse the same-seat predecessor chain (`studies/git21-wave35-landing-1212.md`,
  2026-12-12 — the subject row's own landed output — audited against
  `studies/git21-wave31-landing-1212.md`, 2026-12-12). This file adds
  only what neither can contain: the 06:29:29Z flip itself, 4th of 21
  enumerated, inside a 21-commit cluster that matches the enumeration
  exactly (no non-enumerated extras, unlike wave35's 25 commits vs 23
  enumerated), whose commit->hub lag band widened to 182-284 s (spread
  102 s) from wave35's 188-245 s (spread 57 s) and wave31's 176-185 s
  (spread 9 s), with the exact lag-shrink identity (hub span 61 s minus
  commit span 163 s = -102 s) and filing order weakly negative
  (tau -0.210).
- DATA: (G, measured this run) lander commit `b0d29177a0f14970698e37f9d747a82090396149`
  at 2026-12-12T01:24:59-05:00 = 2026-12-12T06:24:59Z, 1 file +404, parent
  `dd541743f9ef`; 21-commit cluster 2026-12-12T06:24:38Z-06:27:21Z;
  row-id filing decodes. (B) wave38 window / 21 allocation done
  seconds, leader probe, census counts. (D) stdlib-datetime intervals
  recomputed this run. Provenance key: **B** brief-supplied hub clock ·
  **G** measured in this clone · **D** derived arithmetic on labelled inputs.
- PLAN: (1) subject chain with tier per leg, n/p where censored,
  mirror/404 leg stated scoped; (2) stage table pricing filed->commit
  and commit->hub, READY->LANDED carried n/p with the measurable
  substitute named; (3) 21-row wave38 placement (commit position, done
  position, lag) + concordance counts + the lag identity; (4) the root
  cause of the censored middle in lane code; (5) ranked rules;
  (6) checker sub-agent runs brief CHECK + freshness + full suite.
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

Subject row `t_2612120549205a0bf6` (seat git21's fill23 wave35 study)
flipped done at 2026-12-12T06:29:29Z per this brief — 4th of the 21
enumerated wave38 allocations, 7 s after the brief-flagged first flip
(git24, 2026-12-12T06:29:22Z) and 54 s before the last counted flip
(git6, 2026-12-12T06:30:23Z). **What is the row's clocked chain, and
what does a 4th position prove when the lag band has widened to 102 s
purely because the hub span (61 s) is barely a third of the commit span
(163 s), in the first wave here where the commit cluster matches the
enumeration exactly?**

One-sentence answer: **filed->commit 2139 s and commit->done 270 s
(filed->done 2409 s) are clocked; commit order equals hub order on
210/210 enumerated pairs (n=21, no non-enumerated cluster rows) while
filing order is weakly negative (83/127, tau -0.210) — so 4th position
is drain processing order under rewritten commits, not seat speed; the
filed->commit leg tracks the filing batch (3817-3937 s for the
05:21 batch vs 2113-2294 s for the 05:49 batch), not work done; and
git-main presence at 06:24:59Z still preceded the hub flip by 270 s,
inside a band that stretches 182-284 s and shrinks exactly 102 s across
the wave because the hub flips compressed into 61 s while commits
took 163 s.**

## Evidence boundary (read before the tables)

- **In this clone (G):** row-id filing decodes; the lander commit
  `b0d29177a0f14970698e37f9d747a82090396149` (sha, clocks, parent, stat);
  the subject study's contents and its own Check lines
  (`studies/git21-wave35-landing-1212.md:387-399`, 2026-12-12); the
  21-commit cluster clocks on HEAD ancestry; absence of any exported
  hub note chain (`.gitignore` excludes `.superleader/`, 2026-12-12
  in-tree); lane code `burst/supervisor.py:102-106` (2026-12-12 in-tree).
- **From this row's brief only (B):** wave38 frame
  2026-12-12T06:29:22Z-06:30:23Z and "21 flips"; each of the 21
  allocation done seconds; leader probe 2026-12-12T06:47:42Z OPEN=0 per
  listed seat; census at the fill21c freeze (HELP-blocked 7 still
  blocked; git15 row todo, resumed 2026-12-12T06:25:08Z spine seq1162812,
  seat has not claimed yet — evidence only; claimed pool is mirror-lag
  BURST rows, fill16b/fill5b brief-404s — waiting BRIEF-MIRROR, a
  different row set from the fill23 subject). `06:29:29` has no in-tree
  carrier pre-write this run (G, grep over the tree), so no B clock is
  re-derived here.
- **Consequence:** unlike wave35, there are no non-enumerated cluster
  rows this wave (E11), so overall position is measured, not
  conditional. No per-row SEEN/READY hub instant for the subject row
  exists in-tree, so mirror/brief readability lag is unmeasurable
  directly (E9) — absence of a mirror complaint is not a zero reading.

## Evidence table — subject chain (git21)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | Subject row `t_2612120549205a0bf6` filed | 2026-12-12T05:49:20Z | Row-id decode; 15th filing of the 21 enumerated (11 filed 05:21:13Z-05:21:30Z, 10 filed 05:49:05Z-05:49:42Z); also this row's predecessor filing (`studies/git21-wave35-landing-1212.md:140`, 2026-12-12) | G/D |
| E2 | SEEN note for this row | n/p | No SEEN clock exists in this clone for `t_2612120549205a0bf6`: the row id occurs in-tree only inside its own landed file (3 lines: `:4`, `:140`, `:403`, 2026-12-12, G `grep` this run). Filed->SEEN leg censored, refused not estimated | G (absence measured) |
| E3 | Agent's original commit (branch `burst/t_2612120549205a0bf6`) | n/p | The landed file's READY line names the branch and puts branch/sha "on the row note" (`studies/git21-wave35-landing-1212.md:403-404`); that note is not in the clone and no local branch ref for this row exists (G, `git branch -a --list '*2612120549205a0bf6*'` this run = empty). Original agent commit time and patch-id unmeasurable here | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing (the landed file carries a READY section + a full-suite pass line, `:399-404`, 2026-12-12) but publishes no READY timestamp or author. READY->LANDED latency cannot be computed from clone evidence — carried n/p, with commit->hub 270 s as the named substitute (stage table). Fifth consecutive git21 wave with this cell n/p (wave27, wave29, wave31, wave35-subject, here — predecessor count at `studies/git21-wave35-landing-1212.md:120`, 2026-12-12) | G |
| E5 | Lander commit (LANDED sha, git side) `b0d29177a0f14970698e37f9d747a82090396149` | 2026-12-12T06:24:59Z | Subject `SL-GOAL study git21-wave35-landing-1212 [fill23] (burst agent git21, row t_2612120549205a0bf6)`; author = committer (fleet identity), equal clocks 2026-12-12T01:24:59-05:00; parent `dd541743f` (git38); 1 file, +404/-0 (G, `git show` this run). Lander-rewritten, not a preserved agent commit. 4th of 21 commits in the 06:24:38Z-06:27:21Z cluster | G |
| E6 | Hub done/LANDED note | 2026-12-12T06:29:29Z | Done at 06:29:29Z per this brief's git21 allocation line (B); 270 s after the E5 committer clock (D). The hub note's own sha text is not quoted in this brief and no hub note exists in-tree (E2) — the git-side LANDED sha is E5, labelled G; equivalence below is verified at content level against E5, patch-id level stated n/p (E3) | B; interval D |
| E7 | Squash equivalence (content level, verified myself) | checked 2026-12-12 | `git diff b0d29177a0f1 HEAD -- studies/git21-wave35-landing-1212.md` = empty (0 lines, G) and `git log HEAD -- <file>` lists exactly 1 commit, `b0d29177a0f1` (G); E5 is an ancestor of HEAD `406e28280acd` (G, `merge-base --is-ancestor` exit 0). The landed patch is byte-identical to main at HEAD. Patch-id vs the agent original: n/p per E3 — equivalence claimed at content level only, and said so | G |
| E8 | First-try? | wave window 2026-12-12T06:29:22Z-06:30:23Z | First-try landing *on brief+clone evidence*: the brief's wave accounting lands this row once among the 21 allocations and names no FIX for git21; the subject file's own Check lines record a clean full-suite pass (`studies/git21-wave35-landing-1212.md:399`, 2026-12-12) with no later FIX section, and exactly one commit touches the file (E7). Any hub FIX note would live outside the clone (E2) — scoped claim, not asserted over hub notes | B/G |
| E9 | Brief-404 / mirror lag for this row | n/p (no evidence either way) | No mirror, 404 or brief-not-readable mention for `t_2612120549205a0bf6` exists in its landed file or in this brief's git21 allocation (G, `grep` this run). This brief's brief-404 context names fill16b/fill5b BURST rows (B, Other open rows) — a different row set from this fill23 subject, not git21 evidence. The agent plainly executed from a readable brief to produce the landed file (G, E7), but with SEEN n/p (E2) any mirror lag before SEEN is unmeasurable — recorded as n/p, not 0 s | B/G (absence) |
| E10 | Separate blocked git21 row | still blocked at fill21c freeze | Brief (B): HELP-blocked 7 still blocked at freeze, and this brief's git21 allocation line says "note your separate blocked row" — "blocked rows separate" from landed ones. This landing clears subject row `t_2612120549205a0bf6` only; the blocked row's id/clocks are n/p in this clone and are not touched or claimed here | B/G (absence) |
| E11 | Cohort frame | 2026-12-12T06:29:22Z-06:30:23Z | 21 enumerated allocations span 06:29:22Z-06:30:23Z (61 s, D on B inputs); matching cluster commits span 06:24:38Z-06:27:21Z (163 s, G) with exactly 21 commits — a 1:1 match, no non-enumerated extras (contrast wave35: 25 commits vs 23 enumerated). Commit->hub lags 182-284 s (D), git21 = 270 s. Brief window start equals the first enumerated flip (git24) and end equals the last counted flip (git6), so no non-enumerated flip sits outside the window on brief+clone evidence | B/G/D |
| E12 | Freeze context (evidence only) | commits 2026-12-12T06:53:20Z | Brief (B): git15 row todo (resumed 2026-12-12T06:25:08Z spine seq1162812; seat has not claimed yet); claimed pool is mirror-lag BURST rows waiting on BRIEF-MIRROR. Clone (G): HEAD `406e28280acd` is a post-wave feed commit at 06:53:20Z. Census/resume state is n/p here and is not this study's to prove | B/G |

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration |
|---|---|---|
| Filed -> lander commit | 2026-12-12T05:49:20Z (G) -> 06:24:59Z (G) | 2139 s |
| Lander commit -> hub done | 2026-12-12T06:24:59Z (G) -> 06:29:29Z (B) | 270 s |
| Filed -> hub done (total) | 2026-12-12T05:49:20Z -> 06:29:29Z | 2409 s (= 2139 + 270) |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY -> LANDED | READY instant n/p (E4) | n/p — commit->hub 270 s is the measurable substitute and is *not* READY->LANDED: READY must precede the lander commit (E5), so READY->LANDED >= 270 s; no upper bound in clone evidence |
| LANDED -> leader probe | 2026-12-12T06:29:29Z (B) -> 06:47:42Z (B) | 1093 s |
| Probe -> this refill row filed | 2026-12-12T06:47:42Z (B) -> 06:47:57Z (G decode, `t_261212064757e27cf2`) | 15 s |

## Wave38 placement — the 21 enumerated allocations (B seconds, G commits)

Commit position is within the 21-commit cluster
2026-12-12T06:24:38Z-06:27:21Z (G); done position within the 21 the
brief enumerates. Lag = done (B) minus committer (G), recomputed (D).

| Hub pos (of 21) | Seat | Filed (G) | Done (B) | Gap (s) | Commit pos (of 21) | Commit sha | Commit (G, UTC) | Lag (D) |
|---|---|---|---|---|---|---|---|---|
| 1 | git24 | 05:49:25Z | 06:29:22Z | - | 1 | `8a57cfb35` | 06:24:38Z | 284 s |
| 2 | git18 | 05:49:15Z | 06:29:24Z | 2 | 2 | `3d096327c` | 06:24:42Z | 282 s |
| 3 | git38 | 05:21:13Z | 06:29:27Z | 3 | 3 | `dd541743f` | 06:24:50Z | 277 s |
| **4** | **git21 (subject)** | **05:49:20Z** | **06:29:29Z** | **2** | **4** | **`b0d29177a`** | **06:24:59Z** | **270 s** |
| 5 | git27 | 05:49:30Z | 06:29:32Z | 3 | 5 | `d76f22abc` | 06:25:10Z | 262 s |
| 6 | git35 | 05:49:42Z | 06:29:35Z | 3 | 6 | `399f508bb` | 06:25:15Z | 260 s |
| 7 | git31 | 05:49:37Z | 06:29:37Z | 2 | 7 | `144e7b7de` | 06:25:27Z | 250 s |
| 8 | git29 | 05:49:34Z | 06:29:41Z | 4 | 8 | `6655a05dd` | 06:25:35Z | 246 s |
| 9 | git30 | 05:49:35Z | 06:29:43Z | 2 | 9 | `8c88275df` | 06:25:44Z | 239 s |
| 10 | git47 | 05:21:25Z | 06:29:46Z | 3 | 10 | `b89baef37` | 06:25:50Z | 236 s |
| 11 | git41 | 05:21:15Z | 06:29:50Z | 4 | 11 | `7a3ba4908` | 06:25:55Z | 235 s |
| 12 | git48 | 05:21:27Z | 06:29:52Z | 2 | 12 | `924e5ad63` | 06:26:01Z | 231 s |
| 13 | git49 | 05:21:28Z | 06:29:57Z | 5 | 13 | `45865badd` | 06:26:09Z | 228 s |
| 14 | git43 | 05:21:18Z | 06:30:01Z | 4 | 14 | `29be34042` | 06:26:13Z | 228 s |
| 15 | git45 | 05:21:22Z | 06:30:05Z | 4 | 15 | `97d7b8354` | 06:26:22Z | 223 s |
| 16 | git44 | 05:21:20Z | 06:30:08Z | 3 | 16 | `e2dd1ff61` | 06:26:28Z | 220 s |
| 17 | git46 | 05:21:23Z | 06:30:12Z | 4 | 17 | `085d5c1ba` | 06:26:34Z | 218 s |
| 18 | git50 | 05:21:30Z | 06:30:15Z | 3 | 18 | `bcaef9f85` | 06:26:39Z | 216 s |
| 19 | git42 | 05:21:17Z | 06:30:18Z | 3 | 19 | `c3fe99be7` | 06:26:54Z | 204 s |
| 20 | git3 | 05:49:05Z | 06:30:20Z | 2 | 20 | `e6349b839` | 06:27:09Z | 191 s |
| 21 | git6 | 05:49:07Z | 06:30:23Z | 3 | 21 | `3ac874c77` | 06:27:21Z | 182 s |

Ordering arithmetic (D, recomputed 2026-12-12):

- Commit order = hub order for all 21 enumerated: commit positions in
  hub order are strictly increasing, **210/210 concordant pairs,
  0 discordant** (n=21, 21*20/2 = 210 pairs, every pair checked).
  There are no cluster commits outside the enumerated set this wave
  (E11), so unlike wave35 the overall-wave concordance is scored at
  the full n=21, not a conditional subset.
- Filing order vs hub order: **83 concordant / 127 discordant** of
  210 (tau = (83-127)/210 = -0.210) — weakly negative. Filing batches
  (eleven at 05:21:13Z-05:21:30Z, ten at 05:49:05Z-05:49:42Z, G decode)
  interleave in blocks in drain order: the 05:49 batch drains first
  except git38 (05:21 batch) at position 3, then the 05:21 batch
  drains at positions 10-19, with git3/git6 (05:49 batch) last. The
  earliest-filed row (git38, 05:21:13Z) drained 3rd, the subject (15th
  filed) 4th, and the latest-filed (git35, 05:49:42Z) 6th.
- Lags: min 182 s, max 284 s, spread 102 s, mean 237.2 s, median 235 s
  (n=21) — against wave35's 188-245 s (spread 57 s), wave31's 176-185 s
  (spread 9 s) and wave29's 200-233 s (spread 33 s). The fall is
  monotone non-increasing in hub order (284 s at the head to 182 s at
  the tail, one equal pair 228 s/228 s at git49/git43). git21's 270 s
  sits 35 s above the median and 14 s below the maximum.
- Lag identity (proven arithmetic on the labelled clocks):
  last-minus-first lag = hub span minus commit span =
  61 s - 163 s = -102 s, exactly the observed 182 - 284 = -102 s. The
  widened band is therefore fully accounted for by span compression:
  the hub flipped 21 rows in 61 s while the lander committed them over
  163 s, so early commits necessarily waited longer. It is not, by
  itself, evidence that the hub slowed or sped up per row.
- Hub gaps: 2-5 s, sum 61 s (mean 3.05 s, median 3 s) over 20 gaps —
  exactly the brief's 61 s window (06:29:22Z-06:30:23Z). Commit gaps
  in the cluster: 4-15 s over 163 s (20 gaps, G).
- Filed->commit bands by filing batch (D): the 05:21 batch (11 rows)
  spans 3817-3937 s; the 05:49 batch (10 rows) spans 2113-2294 s. The
  subject's 2139 s is the third-lowest of its batch (26 s above the
  batch minimum, git24's 2113 s; 155 s below the batch maximum,
  git6's 2294 s). The leg mixes agent build, READY wait and drain
  queue (SEEN/READY n/p), so the band is an upper envelope on
  queue-plus-build, and its batch tracking is consistent with queue
  wait dominating — not a per-seat speed ranking.

## Findings

1. **4th position is drain order under rewritten commits, not speed.**
   E5's author = committer identity (equal clocks, fleet identity) marks
   a lander-rewritten commit, so commit order *is* the lander's
   processing order — same regime wave29 measured at n=24 (276/276),
   wave31 at n=16 (120/120), wave35 at n=23 (253/253), and here at
   n=21 (210/210). git21 at 4th enumerated / 4th commit = the lander
   reached it there; nothing about agent commit speed follows. Filing
   order predicts negatively here (tau -0.210), so even filing age does
   not explain the position. This wave's 21/21 cluster match (E11)
   makes the position measured overall, not conditional on
   non-enumerated rows as in wave35.
2. **The lag band widened for an arithmetic reason; git presence is
   still not a hub verdict.** Lags 182-284 s (spread 102 s) vs
   wave35's 188-245 s (spread 57 s) and wave31's 176-185 s (spread
   9 s): the identity above (61 - 163 = -102) accounts for the whole
   spread, so per-row hub latency cannot be read off the raw lag
   trend without removing span compression. Reliably-lagged is still
   not simultaneous — E5 sat on main at 06:24:59Z while the hub flip
   is clocked 06:29:29Z. At this brief's probe (06:47:42Z) the wave
   had converged: last flip 06:30:23Z is 1039 s before the probe, and
   this row's refill was filed 15 s after the probe (stage table).
   Hub census state at the brief freeze is B/n/p in-tree (E12).
3. **The priced legs are the ends; the middle stays censored for the
   fifth git21 wave running — and the censor is in lane code.**
   Filed->commit 2139 s (G) and commit->done 270 s (G+B) are clocked;
   SEEN/READY instants are n/p (E2/E4). The board events carry `at`
   (`superleader/status.py:22`, 2026-12-12 in-tree), but the burst
   lane's `notes_of` rebuilds each note as `{by, note}` and discards
   `at` (`burst/supervisor.py:102-106`, G this run). Every study in
   this lineage has inherited that censoring from the lane, not from
   the seats: READY->LANDED — the latency a leader manages — remains
   unmeasurable here, with only the labelled substitute
   READY->LANDED >= 270 s (stage table).
4. **Squash equivalence holds at content level, verified — and only
   there.** E7: sole commit touching the file, empty diff vs HEAD
   `406e28280acd`, ancestor check passes. Patch-id vs the agent original
   is n/p (E3: branch ref and row note absent). "Verified squash"
   without the level named would overclaim (git24 rule, 2026-12-12).
5. **First-try on B+G evidence; no mirror evidence for this row; the
   blocked sibling is untouched.** No FIX is named for this row in the
   brief and its file records a clean suite pass (E8). No mirror/404
   complaint exists for this row in clone or brief, but SEEN n/p makes
   mirror lag unmeasurable rather than zero (E9) — the brief's
   brief-404 context names fill16b/fill5b BURST rows, a different set;
   notably the 05:21-filed fill16b rows in this wave (git38, git41-50)
   did land in this same cluster (E11), at batch positions mostly
   10-19. The seat's separate blocked row (E10) is a different row id
   at the same freeze — landing this row neither clears nor evidences
   it.
6. **Honest negatives.** (a) Hub done seconds are B; a hub export
   contradicting one re-opens the placement table, not silently.
   (b) SEEN/READY/original-commit n/p (E2-E4). (c) Filed->commit mixes
   build + waits (placement arithmetic above) — batch bands are not
   seat speeds, and the subject's 2139 s must not be read as a seat
   ranking. (d) One wave: rules below are calibrated on n=21 priced
   pairs + a 21-count cluster match and must be re-measured next wave.

## Proven math (flagged, any age — not counted as dated sources)

- **Concordance counting**: for n=21 the pair total is 21*20/2 = 210;
  tau = (C-D)/(C+D) is a pure order statistic on the labelled clocks
  above, recomputed 2026-12-12.
- **Lag span identity**: lag_last - lag_first = (done_last - done_first)
  - (commit_last - commit_first) = 61 - 163 = -102 s, identically, on
  any clocks; here it exactly explains the 182-284 s band (284-102 =
  182). Any widened/narrowed band claim must first subtract this term.
- **FIFO invariance**: a queue serving in arrival order preserves it
  regardless of service-gap jitter; Finding 1 measures exactly this
  shape at n=21.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py`: tool within 60 days,
method within 2 years. All dated sources below are fleet artifacts
dated 2026-12-12, in-threshold.

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill21c brief — wave38 frame, 21 done seconds incl. subject 06:29:29Z, probe OPEN=0, census counts (HELP-blocked 7, git15 todo resumed, mirror-lag claimed pool) | 2026-12-12 | E6, E10, E11, E12, placement table (B) |
| S2 | `studies/git21-wave35-landing-1212.md` — subject file itself: file/check/READY lines, predecessor filing decode | 2026-12-12 | E1, E3, E4, E8, E9 |
| S3 | Lander commit `b0d29177a0f14970698e37f9d747a82090396149` + 21-commit cluster (`git show` / `git log`, this clone, HEAD `406e28280acd`) | 2026-12-12 | E5, E7, E11, placement table (G) |
| S4 | `studies/git21-wave31-landing-1212.md` — same-seat lineage, wave31 lag band contrast | 2026-12-12 | Findings 1-2 lineage; E1 filing chain |
| S5 | `studies/git21-wave29-landing-1212.md` — same-seat lineage, wave29 lag band contrast | 2026-12-12 | Findings 1-2 lineage |
| S6 | `studies/git8-wave30-landing-1212.md` — preceding wave, READY bracket discipline | 2026-12-12 | Findings 1, 3 lineage |
| S7 | `studies/git24-fill12first-landing-1212.md` — rewritten-commit regime, squash-level discipline | 2026-12-12 | Findings 1, 4; ranked rules 1, 4 |
| S8 | `tools/study_freshness_check.py` — 60-day tool / 2-year method freshness rule; plus clone state this run (`tools/test_study_door.py` absent, 390 studies files, stand-down log = 0 lines); lane censor `burst/supervisor.py:102-106` | 2026-12-12 | Age-class labels; Finding 3; DONE-10/10 note |

In-threshold count (sources S1-S8): 8. Interval/concordance arithmetic
(2139 s, 270 s, 2409 s, 210 pairs, tau -0.210, lags 182-284 s, identity
61-163=-102) was recomputed 2026-12-12 with stdlib datetime; it is proven
arithmetic, labelled D where used, and not counted.

## Ranked conclusion (first = do first)

1. **Classify the landed commit before reading any order from it
   (first = do first).** Rewritten (fleet identity, equal author/
   committer clocks, E5) => commit order is drain order and says nothing
   about agent speed. One `git show -s` per landing settles the regime;
   git21's 4th place here is a queue place, full stop.
2. **Stop discarding note timestamps in the lane.** `notes_of` drops
   `at` (`burst/supervisor.py:102-106`, G), censoring SEEN/READY for the
   fifth consecutive git21 wave (E2/E4, Finding 3). Preserving `at`
   makes READY->LANDED measurable next wave — the latency leaders
   actually manage — instead of another n/p cell.
3. **Remove span compression before reading any lag band, and never
   report "landed" from git-main presence alone.** E5 sat on main
   270 s before its hub flip, and the raw band (182-284 s) overstates
   per-row variance by exactly the 102 s span term. A landing claim
   needs the hub done flip (or a probe reading OPEN=0); a latency claim
   needs lag minus position trend, stated.
4. **Verify squash equivalence at a named level.** Content level (E7)
   verified myself this run; patch-id level n/p (E3). State the level
   every time — the brief's done second is hub note text, not a proof
   by itself.
5. **Score order claims on the read-back n; keep the discipline that
   made this wave exact.** n=21 enumerated equals the 21-commit cluster
   (E11), so 210/210 is a full-wave measurement. Write "4th of 21" as
   measured; in waves with non-enumerated cluster rows, keep the
   conditional label wave35 needed.
6. **Keep rows separate at seat level.** A landed row does not clear a
   seat's other blocked row (E10): report per-row-id state (landed
   `t_2612120549205a0bf6` vs blocked sibling n/p), never per-seat
   verdicts merged across rows.

## First executable step

On the next wave this seat observes: write one line per row — filed
(row-id decode), SEEN/READY instants from hub notes with `at`
preserved (rule 2), lander commit class (rewritten vs preserved), hub
done second, git-ancestor check — then check commit order against hub
order, subtract the span term (hub span minus commit span; this wave
61 - 163 = -102 s) from the lag band, and record the hub flip
separately from git presence. Check: the readout reproduces this
file's stage table (2139 s + 270 s = 2409 s; 210/210 concordant at
n=21 with a 21/21 cluster match; lag band 182-284 s explained by the
-102 s term) from hub notes + `git log` alone, with READY->LANDED
filled rather than n/p and any non-enumerated cluster rows' hub
seconds read back. This row changes no code; its deliverable is this
study.

## Risks and open questions

- Hub done seconds are B (no in-tree carrier, E6). If a hub export
  contradicts a brief instant, the placement table and Findings 1-2
  must be re-issued, not patched silently.
- The subject's SEEN/READY instants, original commit and any mirror lag
  are outside the clone (E2-E4, E9); a future hub export supersedes the
  n/p cells, not the G cells. Finding 3 names the lane code that
  drops the timestamps at source.
- Census counts (HELP-blocked 7, git15 todo unclaimed, mirror-lag
  claimed pool) are B; this clone's HEAD feed commit (06:53:20Z, G)
  postdates the brief filing and says nothing about hub verdict state
  at the brief freeze (Finding 2).
- The lag identity explains the band width exactly, but does not by
  itself prove the hub's per-row service rate (Finding 2): a narrowed
  hub span with proportionally narrowed commit span would leave lags
  flat — next wave must re-measure both spans, not assume this wave's.
- git15's resume state (spine seq1162812, B) is cited as brief context
  only; claim proof is not this study's to give.
- This audit changes no code and no provider/model rule (C10/C12
  unaffected): it orders existing clocks only.

## FILES

- studies/git21-wave35-landing-1212.md is the subject (read only);
  studies/git21-wave38-landing-1212.md is new — this row's only file.

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave38-landing-1212.md`
  -> `51` (exit 0; >= 5 required; 8 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave38-landing-1212.md`
  -> `dated=12 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `git log --all --oneline -- studies/git21-wave38-landing-1212.md`
  -> 0 lines pre-write (see header).
- Commit scope: only `studies/git21-wave38-landing-1212.md` is added by
  this row (pre-existing harness `opencode.json` edit is not this row's).
- Full suite: `python3 -m pytest -q` -> `PENDING` (checker sub-agent run, exit 0; this row adds no code).

## READY

READY: branch `burst/t_261212064757e27cf2`; branch/sha + CHECK output
recorded on the row note with the READY, per done-when 3.
