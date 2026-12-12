# SL-GOAL study: git21 wave35 landing — fill16 wave31 row audited at its 05:44:19Z flip (fill23)

Study date: 2026-12-12
Seat: git21 · This row: `t_2612120549205a0bf6` (SL-GOAL fill23,
cycle146 replacements) · Subject row: `t_2612120418442d629b`
(git21-wave31-landing-1212 [fill16], done 2026-12-12T05:44:19Z per
this row's brief) · Slug: `git21-wave35-landing-1212`

Freeze: git/clone scan measured 2026-12-12T05:55:44Z this run; brief-supplied
hub clocks (wave window, leader probe, every allocation done second) are
labelled B wherever used. Scan HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43`
(committer 2026-12-12T05:52:54Z), 345 files in `studies/` pre-write.
Every count below is true only at its stated freeze.
Stand-down (done-when 0): `studies/git21-wave35-landing-1212.md` absent and
`git log --all --oneline -- studies/git21-wave35-landing-1212.md` = 0 lines
this run, so no other row landed this file first — proceed.

FILES: studies/git21-wave35-landing-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: seat git21 holds zero open goals after its subject row
  `t_2612120418442d629b` flipped done at 2026-12-12T05:44:19Z in the
  wave35 burst (brief: burst_lander landed 25 git rows on 2026-12-12,
  done_at 2026-12-12T05:43:28Z-05:44:26Z window, leader probe
  2026-12-12T05:48:55Z OPEN=0 per listed seat). Audit that row's note
  chain (filed -> SEEN/mirror -> READY -> LANDED note), READY->LANDED
  latency, first-try or FIX-rounds, brief-404/mirror lag if any, squash
  equivalence verified myself, then >=5 dated sources + ranked
  conclusion (first = do first). Note separately: this seat also carries
  a blocked row at the brief freeze (B) — a different row, not cleared
  by this landing.
- BEST: reuse the same-seat predecessor chain (`studies/git21-wave31-landing-1212.md`,
  2026-12-12 — the subject row's own landed output — audited against
  `studies/git21-wave29-landing-1212.md`, 2026-12-12) and the nearest-wave
  precedent (`studies/git8-wave30-landing-1212.md`, 2026-12-12). This file
  adds only what neither can contain: the 05:44:19Z flip itself, 20th of
  23 enumerated, inside a 25-commit cluster whose commit->hub lag band
  widened to 188-245 s (spread 57 s) from wave31's 176-185 s (spread 9 s),
  with an exact lag-shrink identity (hub span 58 s minus commit span
  115 s = -57 s) and filing order only weakly predictive (tau +0.178).
- DATA: (G, measured this run) lander commit `4bc3a2fbf7d4ce061eeb89d3ae47bb07a69daaad`
  at 2026-12-12T00:41:01-05:00 = 2026-12-12T05:41:01Z, 1 file +367, parent
  `616c8241301db`; 25-commit cluster 2026-12-12T05:39:23Z-05:41:18Z;
  row-id filing decodes. (B) wave35 window / 23 allocation done
  seconds, leader probe, census counts. (D) stdlib-datetime intervals
  recomputed this run. Provenance key: **B** brief-supplied hub clock ·
  **G** measured in this clone · **D** derived arithmetic on labelled inputs.
- PLAN: (1) subject chain with tier per leg, n/p where censored,
  mirror/404 leg stated scoped; (2) stage table pricing filed->commit
  and commit->hub, READY->LANDED carried n/p with the measurable
  substitute named; (3) 23-row wave35 placement (commit position, done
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

Subject row `t_2612120418442d629b` (seat git21's fill16 wave31 study)
flipped done at 2026-12-12T05:44:19Z per this brief — 20th of the 23
enumerated wave35 allocations, 51 s after the brief-flagged first
enumerated flip (git34, 2026-12-12T05:43:28Z) and 7 s before the last
(git28, 2026-12-12T05:44:26Z). **What is the row's clocked chain, and
what does a 20th position prove when the lag band has widened from 9 s
to 57 s purely because the hub span (58 s) is half the commit span
(115 s)?**

One-sentence answer: **filed->commit 4937 s and commit->done 198 s
(filed->done 5135 s) are clocked; commit order equals hub order on
253/253 enumerated pairs (n=23) while filing order is only weakly
predictive (149/104, tau +0.178) — so 20th position is drain processing
order under rewritten commits, not seat speed; the filed->commit leg
tracks the filing batch (4834-4937 s for the 04:18 batch vs 4114-4223 s
for the 04:30 batch), not work done; and git-main presence at 05:41:01Z
still preceded the hub flip by 198 s, inside a band that now stretches
188-245 s and shrinks exactly 57 s across the wave because the hub
flips compressed into 58 s while commits took 115 s.**

## Evidence boundary (read before the tables)

- **In this clone (G):** row-id filing decodes; the lander commit
  `4bc3a2fbf7d4ce061eeb89d3ae47bb07a69daaad` (sha, clocks, parent, stat);
  the subject study's contents and its own Check lines
  (`studies/git21-wave31-landing-1212.md:350-367`, 2026-12-12); the
  25-commit cluster clocks on HEAD ancestry; absence of any exported
  hub note chain (`.gitignore` excludes `.superleader/`, 2026-12-12
  in-tree); lane code `burst/supervisor.py:102-106` (2026-12-12 in-tree).
- **From this row's brief only (B):** wave35 frame
  2026-12-12T05:43:28Z-05:44:26Z and "25 flips"; each of the 23
  allocation done seconds; leader probe 2026-12-12T05:48:55Z OPEN=0 per
  listed seat; census at the fill23 freeze (~10 READY rows awaiting
  verdicts; HELP-blocked 7 still blocked; git15 row todo re-offered,
  FIX closed (main `3adb381`), orchestrator resume pending engine —
  evidence only; Fill16b rows claimed-stuck BURST brief-404 (mirror
  lag) — waiting on BRIEF-MIRROR, a different row set). `05:44:19` has
  no in-tree carrier pre-write this run (G, grep over the tree), so no
  B clock is re-derived here.
- **Consequence:** the done seconds for the 2 non-allocated cluster rows
  (E11) are n/p. Overall wave position beyond "20th enumerated" is
  conditional. No per-row SEEN/READY hub instant for the subject row
  exists in-tree, so mirror/brief readability lag is unmeasurable
  directly (E9) — absence of a mirror complaint is not a zero reading.

## Evidence table — subject chain (git21)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | Subject row `t_2612120418442d629b` filed | 2026-12-12T04:18:44Z | Row-id decode; 5th-earliest filing of the 23 enumerated (7 filed 04:18:37Z-04:18:49Z, 13 filed 04:30:45Z-04:31:09Z, git22 04:48:11Z, git3 04:52:58Z, git6 04:53:05Z); also this row's predecessor filing (`studies/git21-wave31-landing-1212.md:135`, 2026-12-12) | G/D |
| E2 | SEEN note for this row | n/p | No SEEN clock exists in this clone for `t_2612120418442d629b`: the row id occurs in-tree only inside its own landed file (3 lines: `:4`, `:135`, `:366-367`, 2026-12-12, G `grep` this run). Filed->SEEN leg censored, refused not estimated | G (absence measured) |
| E3 | Agent's original commit (branch `burst/t_2612120418442d629b`) | n/p | The landed file's READY line names the branch and puts branch/sha "on the row note" (`studies/git21-wave31-landing-1212.md:366-367`); that note is not in the clone and no local branch ref for this row exists (G, `git branch -a --list '*2612120418442d629b*'` this run = empty). Original agent commit time and patch-id unmeasurable here | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing (the landed file carries a READY section + a full-suite pass line, `:362-367`, 2026-12-12) but publishes no READY timestamp or author. READY->LANDED latency cannot be computed from clone evidence — carried n/p, with commit->hub 198 s as the named substitute (stage table). Fourth consecutive git21 wave with this cell n/p (wave27, wave29, wave31, here — lineage at `studies/git21-wave31-landing-1212.md:115`, 2026-12-12) | G |
| E5 | Lander commit (LANDED sha, git side) `4bc3a2fbf7d4ce061eeb89d3ae47bb07a69daaad` | 2026-12-12T05:41:01Z | Subject `SL-GOAL study git21-wave31-landing-1212 [fill16] (burst agent git21, row t_2612120418442d629b)`; author = committer (fleet identity), equal clocks 2026-12-12T00:41:01-05:00; parent `616c82413` (git30); 1 file, +367/-0 (G, `git show` this run). Lander-rewritten, not a preserved agent commit. 22nd of 25 commits in the 05:39:23Z-05:41:18Z cluster | G |
| E6 | Hub done/LANDED note | 2026-12-12T05:44:19Z | Done at 05:44:19Z per this brief's git21 allocation line (B); 198 s after the E5 committer clock (D). The hub note's own sha text is not quoted in this brief and no hub note exists in-tree (E2) — the git-side LANDED sha is E5, labelled G; equivalence below is verified at content level against E5, patch-id level stated n/p (E3) | B; interval D |
| E7 | Squash equivalence (content level, verified myself) | checked 2026-12-12 | `git diff 4bc3a2fbf7d4 HEAD -- studies/git21-wave31-landing-1212.md` = empty (0 lines, G) and `git log HEAD -- <file>` lists exactly 1 commit, `4bc3a2fbf7d4` (G); E5 is an ancestor of HEAD `7b37e40f2c6d` (G, `merge-base --is-ancestor` exit 0). The landed patch is byte-identical to main at HEAD. Patch-id vs the agent original: n/p per E3 — equivalence claimed at content level only, and said so | G |
| E8 | First-try? | wave window 2026-12-12T05:43:28Z-05:44:26Z | First-try landing *on brief+clone evidence*: the brief's wave accounting lands this row once among the 23 allocations and names no FIX for git21; the subject file's own Check lines record a clean full-suite pass (`studies/git21-wave31-landing-1212.md:362`, 2026-12-12) with no later FIX section, and exactly one commit touches the file (E7). Any hub FIX note would live outside the clone (E2) — scoped claim, not asserted over hub notes | B/G |
| E9 | Brief-404 / mirror lag for this row | n/p (no evidence either way) | No mirror, 404 or brief-not-readable mention for `t_2612120418442d629b` exists in its landed file beyond the generic template question inherited from its predecessor and its own E9 about a prior row (G, `grep` this run), or in this brief's git21 allocation. This brief's brief-404 context names Fill16b rows (B, Other open rows) — a different row set from this fill16 subject, not git21 evidence. The agent plainly executed from a readable brief to produce the landed file (G, E7), but with SEEN n/p (E2) any mirror lag before SEEN is unmeasurable — recorded as n/p, not 0 s | B/G (absence) |
| E10 | Separate blocked git21 row | still blocked at fill23 freeze | Brief (B): HELP-blocked 7 still blocked at freeze, and this brief's git21 allocation line says "note your separate blocked row" — "blocked rows separate" from landed ones. This landing clears subject row `t_2612120418442d629b` only; the blocked row's id/clocks are n/p in this clone and are not touched or claimed here | B/G (absence) |
| E11 | Cohort frame | 2026-12-12T05:43:28Z-05:44:26Z | 23 enumerated allocations span 05:43:28Z-05:44:26Z (58 s, D on B inputs); matching cluster commits span 05:39:23Z-05:41:18Z (115 s, G) with 25 commits; commit->hub lags 188-245 s (D), git21 = 198 s. The other 2 cluster commits are git4 `1ef064a27` (commit pos 6, 05:39:45Z) and git9 SL-PLAN `5cdc6a264` (commit pos 11, 05:40:02Z) (G) — their hub seconds are n/p in the brief; conditionally on drain order they fill commit-order positions 6 and 11 of 25. Brief window start equals the first enumerated flip (git34), so no non-enumerated flip precedes it on brief evidence | B/G/D |
| E12 | Freeze context (evidence only) | commits 2026-12-12T05:52:54Z | Brief (B): ~10 READY rows still await verdicts at freeze; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine. Clone (G): HEAD `7b37e40f2c6d` is a post-wave feed commit at 05:52:54Z. Census/resume state is n/p here and is not this study's to prove | B/G |

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration |
|---|---|---|
| Filed -> lander commit | 2026-12-12T04:18:44Z (G) -> 05:41:01Z (G) | 4937 s |
| Lander commit -> hub done | 2026-12-12T05:41:01Z (G) -> 05:44:19Z (B) | 198 s |
| Filed -> hub done (total) | 2026-12-12T04:18:44Z -> 05:44:19Z | 5135 s (= 4937 + 198) |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY -> LANDED | READY instant n/p (E4) | n/p — commit->hub 198 s is the measurable substitute and is *not* READY->LANDED: READY must precede the lander commit (E5), so READY->LANDED >= 198 s; no upper bound in clone evidence |
| LANDED -> leader probe | 2026-12-12T05:44:19Z (B) -> 05:48:55Z (B) | 276 s |
| Probe -> this refill row filed | 2026-12-12T05:48:55Z (B) -> 05:49:20Z (G decode, `t_2612120549205a0bf6`) | 25 s |

## Wave35 placement — the 23 enumerated allocations (B seconds, G commits)

Commit position is within the 25-commit cluster
2026-12-12T05:39:23Z-05:41:18Z (G); done position within the 23 the
brief enumerates. Lag = done (B) minus committer (G), recomputed (D).

| Hub pos (of 23) | Seat | Filed (G) | Done (B) | Gap (s) | Commit pos (of 25) | Commit sha | Commit (G, UTC) | Lag (D) |
|---|---|---|---|---|---|---|---|---|
| 1 | git34 | 04:18:49Z | 05:43:28Z | — | 1 | `627154fdc` | 05:39:23Z | 245 s |
| 2 | git18 | 04:18:39Z | 05:43:32Z | 4 | 2 | `d090a739e` | 05:39:27Z | 245 s |
| 3 | git32 | 04:31:02Z | 05:43:34Z | 2 | 3 | `75bc166a8` | 05:39:36Z | 238 s |
| 4 | git13 | 04:30:47Z | 05:43:36Z | 2 | 4 | `c4052dd52` | 05:39:39Z | 237 s |
| 5 | git20 | 04:18:42Z | 05:43:39Z | 3 | 5 | `de7b06468` | 05:39:42Z | 237 s |
| 6 | git35 | 04:31:04Z | 05:43:43Z | 4 | 7 | `61db0baba` | 05:39:49Z | 234 s |
| 7 | git39 | 04:31:07Z | 05:43:46Z | 3 | 8 | `126f40625` | 05:39:51Z | 235 s |
| 8 | git26 | 04:30:52Z | 05:43:48Z | 2 | 9 | `f2f0a796e` | 05:39:54Z | 234 s |
| 9 | git24 | 04:18:45Z | 05:43:51Z | 3 | 10 | `4f2a28dd1` | 05:39:58Z | 233 s |
| 10 | git19 | 04:18:40Z | 05:43:56Z | 5 | 12 | `7f60ab7a9` | 05:40:06Z | 230 s |
| 11 | git31 | 04:31:01Z | 05:43:58Z | 2 | 13 | `572c534e0` | 05:40:09Z | 229 s |
| 12 | git12 | 04:30:45Z | 05:44:00Z | 2 | 14 | `164373f1a` | 05:40:13Z | 227 s |
| 13 | git40 | 04:31:09Z | 05:44:03Z | 3 | 15 | `dd679f095` | 05:40:18Z | 225 s |
| 14 | git3 | 04:52:58Z | 05:44:06Z | 3 | 16 | `8d7799b25` | 05:40:22Z | 224 s |
| 15 | git17 | 04:18:37Z | 05:44:08Z | 2 | 17 | `e84fd845e` | 05:40:26Z | 222 s |
| 16 | git27 | 04:30:54Z | 05:44:10Z | 2 | 18 | `55a39e84d` | 05:40:34Z | 216 s |
| 17 | git6 | 04:53:05Z | 05:44:12Z | 2 | 19 | `4f75c7b01` | 05:40:41Z | 211 s |
| 18 | git29 | 04:30:57Z | 05:44:15Z | 3 | 20 | `7c4146401` | 05:40:49Z | 206 s |
| 19 | git30 | 04:30:59Z | 05:44:17Z | 2 | 21 | `616c82413` | 05:40:54Z | 203 s |
| **20** | **git21 (subject)** | **04:18:44Z** | **05:44:19Z** | **2** | **22** | **`4bc3a2fbf`** | **05:41:01Z** | **198 s** |
| 21 | git22 | 04:48:11Z | 05:44:21Z | 2 | 23 | `0dc8334c3` | 05:41:06Z | 195 s |
| 22 | git23 | 04:30:49Z | 05:44:24Z | 3 | 24 | `3f18963fc` | 05:41:12Z | 192 s |
| 23 | git28 | 04:30:55Z | 05:44:26Z | 2 | 25 | `e52887505` | 05:41:18Z | 188 s |

Ordering arithmetic (D, recomputed 2026-12-12):

- Commit order = hub order for all 23 enumerated: commit positions in
  hub order are strictly increasing, **253/253 concordant pairs,
  0 discordant** (n=23, 23*22/2 = 253 pairs, every pair checked).
  2 cluster commits sit outside the enumerated set (positions 6 and
  11; E11) — their hub seconds are n/p, so overall-wave concordance
  is scored at n=23.
- Filing order vs hub order: **149 concordant / 104 discordant** of
  253 (tau = (149-104)/253 = +0.178) — weakly predictive, opposite in
  sign to wave31's -0.117. Filing batches (seven at
  04:18:37Z-04:18:49Z, thirteen at 04:30:45Z-04:31:09Z, then git22
  04:48:11Z, git3 04:52:58Z, git6 04:53:05Z, G decode) interleave in
  drain order; the earliest-filed row (git17, 04:18:37Z) drained 15th,
  the subject (5th filed) 20th, and the latest-filed (git6, 04:53:05Z)
  17th.
- Lags: min 188 s, max 245 s, spread 57 s, mean 221.9 s, median 227 s
  (n=23) — against wave31's 176-185 s (spread 9 s) and wave29's
  200-233 s (spread 33 s). The fall is monotone in tendency from 245 s
  at the head to 188 s at the tail (small non-monotonicities at
  git39/git26: 235 s after 234 s). git21's 198 s sits 29 s below the
  median and 10 s above the minimum.
- Lag identity (proven arithmetic on the labelled clocks):
  last-minus-first lag = hub span minus commit span =
  58 s - 115 s = -57 s, exactly the observed 188 - 245 = -57 s. The
  widened band is therefore fully accounted for by span compression:
  the hub flipped 25 rows in 58 s while the lander committed them over
  115 s, so early commits necessarily waited longer. It is not, by
  itself, evidence that the hub slowed or sped up per row.
- Hub gaps: 2-5 s, sum 58 s (mean 2.6 s, median 2 s) over 22 gaps —
  exactly the brief's 58 s window (05:43:28Z-05:44:26Z). Commit gaps
  in the cluster: 2-9 s over 115 s (24 gaps, G).
- Filed->commit bands by filing batch (D): the 04:18 batch (7 rows)
  spans 4834-4937 s; the 04:30-04:31 batch (13 rows) spans
  4114-4223 s; git22 alone 3175 s; git3 2844 s; git6 2856 s. The
  subject's 4937 s is the highest of its batch (28 s above git17's
  4909 s). The leg mixes agent build, READY wait and drain queue
  (SEEN/READY n/p), so the band is an upper envelope on queue-plus-build,
  and its batch tracking is consistent with queue wait dominating —
  not a per-seat speed ranking.

## Findings

1. **20th position is drain order under rewritten commits, not speed.**
   E5's author = committer identity (equal clocks, fleet identity) marks
   a lander-rewritten commit, so commit order *is* the lander's
   processing order — same regime wave29 measured at n=24 (276/276),
   wave31 at n=16 (120/120), and here at n=23 (253/253). git21 at 20th
   enumerated / 22nd commit = the lander reached it there; nothing
   about agent commit speed follows. Filing order predicts only
   weakly here (tau +0.178), so even filing age does not explain the
   position.
2. **The lag band widened for an arithmetic reason; git presence is
   still not a hub verdict.** Lags 188-245 s (spread 57 s) vs wave31's
   176-185 s (spread 9 s): the identity above (58 - 115 = -57) accounts
   for the whole spread, so per-row hub latency cannot be read off the
   raw lag trend without removing span compression. Reliably-lagged
   is still not simultaneous — E5 sat on main at 05:41:01Z while the
   hub flip is clocked 05:44:19Z. At this brief's probe (05:48:55Z) the
   enumerated wave had converged: last flip 05:44:26Z is 269 s before
   the probe, and this row's refill was filed 25 s after the probe
   (stage table). Hub state for the brief's "~10 READY rows awaiting
   verdicts" (B) is n/p in-tree at this freeze.
3. **The priced legs are the ends; the middle stays censored for the
   fourth git21 wave running — and the censor is in lane code.**
   Filed->commit 4937 s (G) and commit->done 198 s (G+B) are clocked;
   SEEN/READY instants are n/p (E2/E4). The board events carry `at`
   (`superleader/status.py:19-23`, 2026-12-12 in-tree), but the burst
   lane's `notes_of` rebuilds each note as `{by, note}` and discards
   `at` (`burst/supervisor.py:102-106`, G this run). Every study in
   this lineage has inherited that censoring from the lane, not from
   the seats: READY->LANDED — the latency a leader manages — remains
   unmeasurable here, with only the labelled substitute
   READY->LANDED >= 198 s (stage table).
4. **Squash equivalence holds at content level, verified — and only
   there.** E7: sole commit touching the file, empty diff vs HEAD
   `7b37e40f2c6d`, ancestor check passes. Patch-id vs the agent original
   is n/p (E3: branch ref and row note absent). "Verified squash"
   without the level named would overclaim (git24 rule, 2026-12-12).
5. **First-try on B+G evidence; no mirror evidence for this row; the
   blocked sibling is untouched.** No FIX is named for this row in the
   brief and its file records a clean suite pass (E8). No mirror/404
   complaint exists for this row in clone or brief, but SEEN n/p makes
   mirror lag unmeasurable rather than zero (E9) — the brief's
   brief-404 context names Fill16b rows, a different set. The seat's
   separate blocked row (E10) is a different row id at the same freeze —
   landing this row neither clears nor evidences it.
6. **Honest negatives.** (a) The 2 non-enumerated cluster rows' hub
   seconds are n/p — overall position "22nd of 25" for commits is
   measured (G), hub position is conditional on drain order holding
   for them (proven only at n=23). (b) SEEN/READY/original-commit n/p
   (E2-E4). (c) Hub seconds are B; a hub export contradicting one
   re-opens the placement table, not silently. (d) Filed->commit mixes
   build + waits (placement arithmetic above) — batch bands are not
   seat speeds, and the subject's batch-highest 4937 s must not be read
   as "slowest seat". (e) One wave: rules below are calibrated on n=23
   priced pairs + a 25-count cluster match and must be re-measured
   next wave.

## Proven math (flagged, any age — not counted as dated sources)

- **Concordance counting**: for n=23 the pair total is 23*22/2 = 253;
  tau = (C-D)/(C+D) is a pure order statistic on the labelled clocks
  above, recomputed 2026-12-12.
- **Lag span identity**: lag_last - lag_first = (done_last - done_first)
  - (commit_last - commit_first) = 58 - 115 = -57 s, identically, on
  any clocks; here it exactly explains the 188-245 s band (245-57 =
  188). Any widened/narrowed band claim must first subtract this term.
- **FIFO invariance**: a queue serving in arrival order preserves it
  regardless of service-gap jitter; Finding 1 measures exactly this
  shape at n=23.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py`: tool within 60 days,
method within 2 years. All dated sources below are fleet artifacts
dated 2026-12-12, in-threshold.

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill23 brief — wave35 frame, 23 done seconds incl. subject 05:44:19Z, probe OPEN=0, census counts (~10 READY awaiting, HELP-blocked 7, git15 FIX closed) | 2026-12-12 | E6, E10, E11, E12, placement table (B) |
| S2 | `studies/git21-wave31-landing-1212.md` — subject file itself: file/check/READY lines, predecessor filing decode | 2026-12-12 | E1, E3, E4, E8, E9 |
| S3 | Lander commit `4bc3a2fbf7d4ce061eeb89d3ae47bb07a69daaad` + 25-commit cluster (`git show` / `git log`, this clone, HEAD `7b37e40f2c6d`) | 2026-12-12 | E5, E7, E11, placement table (G) |
| S4 | `studies/git21-wave29-landing-1212.md` — same-seat lineage, wave29 lag band contrast | 2026-12-12 | Findings 1-2 lineage; E1 filing chain |
| S5 | `studies/git8-wave30-landing-1212.md` — preceding wave, READY bracket discipline | 2026-12-12 | Findings 1, 3 lineage |
| S6 | `studies/git24-fill12first-landing-1212.md` — rewritten-commit regime, squash-level discipline | 2026-12-12 | Findings 1, 4; ranked rules 1, 4 |
| S7 | `studies/git37-wave25-landing-1212.md` — tier grading, n/p discipline for censored legs | 2026-12-12 | Evidence boundary, E2/E4 grading |
| S8 | `tools/study_freshness_check.py` — 60-day tool / 2-year method freshness rule; plus clone state this run (`tools/test_study_door.py` absent, 345 studies files, stand-down log = 0 lines); lane censor `burst/supervisor.py:102-106` | 2026-12-12 | Age-class labels; Finding 3; DONE-10/10 note |

In-threshold count (sources S1-S8): 8. Interval/concordance arithmetic
(4937 s, 198 s, 5135 s, 253 pairs, tau +0.178, lags 188-245 s, identity
58-115=-57) was recomputed 2026-12-12 with stdlib datetime; it is proven
arithmetic, labelled D where used, and not counted.

## Ranked conclusion (first = do first)

1. **Classify the landed commit before reading any order from it
   (first = do first).** Rewritten (fleet identity, equal author/
   committer clocks, E5) => commit order is drain order and says nothing
   about agent speed. One `git show -s` per landing settles the regime;
   git21's 20th place here is a queue place, full stop.
2. **Stop discarding note timestamps in the lane.** `notes_of` drops
   `at` (`burst/supervisor.py:102-106`, G), censoring SEEN/READY for the
   fourth consecutive git21 wave (E2/E4, Finding 3). Preserving `at`
   makes READY->LANDED measurable next wave — the latency leaders
   actually manage — instead of another n/p cell.
3. **Remove span compression before reading any lag band, and never
   report "landed" from git-main presence alone.** E5 sat on main
   198 s before its hub flip, and the raw band (188-245 s) overstates
   per-row variance by exactly the 57 s span term. A landing claim
   needs the hub done flip (or a probe reading OPEN=0); a latency claim
   needs lag minus position trend, stated.
4. **Verify squash equivalence at a named level.** Content level (E7)
   verified myself this run; patch-id level n/p (E3). State the level
   every time — the brief's done second is hub note text, not a proof
   by itself.
5. **Score order claims on the read-back n; keep the rest conditional.**
   n=23 enumerated here (253/253); the other 2 cluster rows rest on
   count match only. Write "20th of 23 enumerated", never "22nd landed"
   as a measured hub fact.
6. **Keep rows separate at seat level.** A landed row does not clear a
   seat's other blocked row (E10): report per-row-id state (landed
   `t_2612120418442d629b` vs blocked sibling n/p), never per-seat
   verdicts merged across rows.

## First executable step

On the next wave this seat observes: write one line per row — filed
(row-id decode), SEEN/READY instants from hub notes with `at`
preserved (rule 2), lander commit class (rewritten vs preserved), hub
done second, git-ancestor check — then check commit order against hub
order, subtract the span term (hub span minus commit span; this wave
58 - 115 = -57 s) from the lag band, and record the hub flip
separately from git presence. Check: the readout reproduces this
file's stage table (4937 s + 198 s = 5135 s; 253/253 concordant at
n=23; lag band 188-245 s explained by the -57 s term) from hub notes +
`git log` alone, with READY->LANDED filled rather than n/p and the 2
non-enumerated cluster rows' hub seconds read back (falsifying or
confirming Finding 6a's conditional positions). This row changes no
code; its deliverable is this study.

## Risks and open questions

- Hub done seconds are B (no in-tree carrier, E6). If a hub export
  contradicts a brief instant, the placement table and Findings 1-2
  must be re-issued, not patched silently.
- The 2 non-enumerated cluster rows' positions are conditional
  (Finding 6a). Falsifier: any hub second for a position 6 or 11
  commit outside commit order or outside the
  2026-12-12T05:43:28Z-05:44:26Z window.
- The subject's SEEN/READY instants, original commit and any mirror lag
  are outside the clone (E2-E4, E9); a future hub export supersedes the
  n/p cells, not the G cells. Finding 3 names the lane code that
  drops the timestamps at source.
- Census counts (~10 READY awaiting at brief freeze, HELP-blocked 7)
  are B; this clone's HEAD feed commit (05:52:54Z, G) postdates the
  brief filing and says nothing about hub verdict state at the brief
  freeze (Finding 2).
- The lag identity explains the band width exactly, but does not by
  itself prove the hub's per-row service rate (Finding 2): a narrowed
  hub span with proportionally narrowed commit span would leave lags
  flat — next wave must re-measure both spans, not assume this wave's.
- git15's resume state (`3adb381`, B) is cited as brief context only;
  pending-engine proof is not this study's to give.
- This audit changes no code and no provider/model rule (C10/C12
  unaffected): it orders existing clocks only.

## FILES

- studies/git21-wave31-landing-1212.md is the subject (read only);
  studies/git21-wave35-landing-1212.md is new — this row's only file.

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave35-landing-1212.md`
  -> `53` (exit 0; >= 5 required; 8 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave35-landing-1212.md`
  -> `dated=12 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `git log --all --oneline -- studies/git21-wave35-landing-1212.md`
  -> 0 lines pre-write (see header).
- Commit scope: only `studies/git21-wave35-landing-1212.md` is added by
  this row (pre-existing harness `opencode.json` edit is not this row's).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 157.83s` (checker sub-agent run, exit 0; this row adds no code).

## READY

READY: branch `burst/t_2612120549205a0bf6`; branch/sha + CHECK output
recorded on the row note with the READY, per done-when 3.
