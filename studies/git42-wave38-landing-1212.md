# Wave38 landing audit: git42's fill16b row `t_261212052117de5310` — 2026-12-12

Slug: `git42-wave38-landing-1212` · Date: 2026-12-12 · Seat: git42 · This row: `t_261212064814fd7d40`
Subject row (just landed): `t_261212052117de5310` (`SL-GOAL study
git42-wave34-landing-1212 [fill16b]`, brief-stated done 2026-12-12T06:30:18Z,
in the 21-row wave brief-stated 2026-12-12T06:29:22Z-06:30:23Z)

FILES: studies/git42-wave38-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git42-wave38-landing-1212.md`
  is absent in this worktree, `ls studies/ | grep wave38` is empty, and no commit
  names this slug. No other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git42-wave38-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T06:47:42Z (OPEN=0 for each of the
  21 allocated seats, brief tier B); clone HEAD freeze =
  `406e28280acdd68a4f510f0145e637b0b03983a1` at 2026-12-12T06:53:20Z (git, tier G).
  Every count below is true only at its stated freeze. Brief context at the probe
  (git15 row todo, resumed 2026-12-12T06:25:08Z spine seq1162812, seat not yet
  claimed; 7 HELP-blocked rows, with separate blocked rows noted for git21/git29/git41
  but none for git42) is tier B and is not re-measured here, except where an
  in-clone row-id pairing is tested below.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git42's just-landed row `t_261212052117de5310` end to end: its
  note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), the
  READY->LANDED latency, first-try vs FIX-rounds, and brief-404/mirror lag if
  any; then >=5 dated sources and a ranked fleet lesson (first = do first).
  Done-when: an evidence table with timestamps + LANDED sha, >=5 dated source
  lines, `git status` showing only this studies file, and a READY note carrying
  branch/sha plus CHECK output.
- **BEST:** Re-measure the landed commit, its parent/child neighbours, and the
  whole 21-row allocated cohort in this clone; recompute every interval with
  stdlib datetime; label every timestamp B/G/D/NIC. Reuse the previous git42
  wave audit (`studies/git42-wave34-landing-1212.md`) re-measured, not copied
  on trust — its numbers for its own subject are prior-cycle facts, and this
  study's subject is that study's own row.
- **DATA:** Measured 2026-12-12 in this clone: landed commit
  `c3fe99be71cc5abab9b64460adcc476d93123fd0` authored
  2026-12-12T01:26:54-05:00 = 2026-12-12T06:26:54Z, 1 file
  (`studies/git42-wave34-landing-1212.md`, 278 insertions), parent
  `bcaef9f85af5` (git50 wave34), child `e6349b8397b4` (git3 wave35). Hub note
  seconds (claim/SEEN/mirror/READY/FIX) are absent from this clone; the LANDED
  flip instant is brief-sourced. Door check `tools/test_study_door.py` does not
  exist in this clone (`ls tools/test_study_door.py` -> no such file); this
  in-file note is the house substitute — the door is not claimed to pass.
- **PLAN:** (1) evidence table for the subject row's chain, tier per leg;
  (2) stage table filed -> commit -> hub, with READY left n/p and
  READY->LANDED bounded, not invented; (3) wave-order test on the 21 allocated
  rows (git clock vs hub clock, with the mixed filing-cohort disclaimer);
  (4) FIX/first-try, mirror-lag and git15-context checks against the brief;
  (5) >=5 dated sources and a ranked conclusion; (6) CHECK grep + freshness +
  full pytest, then commit only this file.
- **DONE-10/10:** 10/10 only when every leg above is graded with its tier (or
  n/p), the cohort order test is recomputed (not asserted), the source count
  is measured by the brief CHECK, the full suite passes, and `git status`
  shows this one file. Any leg that stays NIC is reported as bounded/n/p,
  never smoothed into a point estimate.

## Question

Did git42's fill16b row land cleanly on its first READY, how long did each
labelled stage take, and does its position in the wave38 drain track on both
the git clock and the hub clock — or do the records only bound those legs?

## Prior work read (named)

- `studies/git42-wave34-landing-1212.md` — the subject file itself: the same
  seat's previous-cycle audit, whose own row is this study's subject. Its
  freeze/provenance form, its READY line (`:274-278`) and its filed decode for
  this row (`:103`) are re-measured below, not trusted.
- `studies/git42-wave31-landing-1212.md` (landed commit `18b72065`) — the
  subject file's own subject; its row-id decode convention is the house decode
  reused here.
- `studies/git42-wave28-landing-1212.md` (landed commit `e706201a062f`,
  2026-12-12T04:10:04Z) — the wave28 predecessor in this seat's chain.
- `superleader/land_gate.py` — the lander's proof set: newest READY, a SEEN
  before it, no FIX after it, READY sha prefix when a head is given
  (`decide()`, lines 110-159). Grades the required shape; hub occurrences
  stay NIC in this clone.

## Evidence table — subject row `t_261212052117de5310`, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212052117de5310` (row-id decode `261212052117`) | 2026-12-12T05:21:17Z | G (decode; also stated in the landed file at `studies/git42-wave34-landing-1212.md:103`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Leader probe that created this row (previous cycle) | 2026-12-12T05:20:55Z, 22 s before row 1 | B (landed file `:103`) / G (decode) | The seat was zeroed by the prior wave, hence this fill16b row exists 22 s after that freeze | Anything about this row's own claim/READY seconds |
| 3 | Claim / SEEN note | second n/p | NIC (form: G, `superleader/land_gate.py:51,110-159`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 4 | Embedded STUDY note + READY form in the landed file | present: STUDY note `studies/git42-wave34-landing-1212.md:30-65`, READY `:274-278` naming branch `burst/t_261212052117de5310`, tip sha deferred to the row note | G (content) / NIC (posting second, tip sha) | The landed attempt carried a 5-part FIRST-GO note and a READY-form line | When it was posted on the row, or the tip sha it named |
| 5 | READY note naming the landed commit (`READY <branch> <sha>`) | second, by-line and sha as posted n/p | NIC (form: G, `superleader/land_gate.py:45-47,110-159`) | Nothing alone in clone | Its own occurrence/second; only row 7 corroborates that a landable sha existed |
| 6 | Brief-404 / mirror lag | no brief-not-readable complaint for this row in the landed file or elsewhere in this clone; the landed file's only mirror-lag lines are its own audit of its predecessor (`:98,185-188`) | NIC/n/p | Nothing measurable — the leg cannot be graded from clone evidence | That mirror lag was zero; absence of a complaint in-tree is not a lag measurement |
| 7 | Landed commit (LANDED sha) | `c3fe99be71cc5abab9b64460adcc476d93123fd0` at 2026-12-12T06:26:54Z (authored 2026-12-12T01:26:54-05:00), 1 file / 278 insertions, parent `bcaef9f85af5` (git50), child `e6349b8397b4` (git3-wave35) | G (`git show`/`git log` this run) | The exact sha the wave landed for this row id; neighbours are cohort commits, so chain identity rests on the row id in the subject, never on clock proximity | The READY second that authorised it |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T06:30:18Z | B (brief allocation) | Position in the allocated wave (table below); commit->hub apparent lag 204 s (D on G+B) | Git identity — pairing rests on the row id in the commit subject |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | `git log --all --grep=t_261212052117de5310` resolves to exactly 1 commit (row 7); the brief names no FIX leg for git42, and unlike git21/git29/git41 its allocation carries no separate blocked-row note either | G (commit count) / NIC+B negative (hub FIX seconds) | A hold condition with no evidence of firing at the 2026-12-12T06:53:20Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Brief context (git15 re-offer) | brief (B) claims the git15 row was re-offered todo at 2026-12-12T06:25:08Z (spine seq1162812, seat not yet claimed); this brief gives no git15 row id and no git object in this clone carries that instant | B-only / NIC | Context only, kept evidence-only as the brief instructs; it touches no leg of the subject row | What the hub instant was, or any pairing to a sha — no row-id pairing is claimable this cycle |
| 11 | Leader OPEN=0 probe for this cycle; this row filed | probe 2026-12-12T06:47:42Z (1044 s after row 8); this row `t_261212064814fd7d40` decodes to filed 2026-12-12T06:48:14Z, 32 s after the probe | B (probe) / G (decode) | The seat was zeroed again by this wave, hence this fill21c study exists 32 s after the freeze it cites | Anything about this row's own claim/READY seconds |

## Stage table — subject row, computed this run (D)

| Stage | Clock span (UTC) | Seconds | Reading |
|---|---|---|---|
| Filed -> landed commit | 2026-12-12T05:21:17Z -> 06:26:54Z | 3937 s | G clocks; contains claim, work, READY and lander application — unsplittable in clone |
| Landed commit -> hub LANDED | 06:26:54Z -> 06:30:18Z | 204 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 05:21:17Z -> 06:30:18Z | 4141 s | 204 s is 4.9% of the total |
| READY -> hub LANDED | READY at n/p -> 06:30:18Z | >204 s and <=4141 s (bounds only) | READY must precede the landed commit (gate shape, `land_gate.py:110-159`) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 06:30:18Z -> 06:47:42Z | 1044 s | B clocks |

## Wave-order test — does position track on both clocks? (D, n=21 allocated)

All 21 allocated rows resolve by `--grep=<row id>` to exactly one commit each
(G). Hub seconds are brief-stated (B) for the 21 allocated seats; the brief
labels git24 the FIRST flip and git6 the LAST flip of the wave, so the subset
endpoints are the wave endpoints — positions *among any wider drain* are not
claimable from this subset. The 21 span two filing cohorts (11 rows filed
2026-12-12T05:21, fill16b/wave34; 10 rows filed 2026-12-12T05:49, fill23/wave35)
yet drained interleaved in one sequence: the subject's parent is a wave34
commit (git50) and its child a wave35 commit (git3), so "wave38" is the hub
drain label, not a filing cohort.

| # (by hub) | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) | Filed->commit s (D) |
|---|---|---|---|---|---|---|---|
| 1 | git24 | t_26121205492559b054 | 8a57cfb35e2f | 2026-12-12T06:24:38Z | 2026-12-12T06:29:22Z | 284 | 2113 |
| 2 | git18 | t_26121205491507893f | 3d096327cf9c | 2026-12-12T06:24:42Z | 2026-12-12T06:29:24Z | 282 | 2127 |
| 3 | git38 | t_26121205211374c3ed | dd541743f9ef | 2026-12-12T06:24:50Z | 2026-12-12T06:29:27Z | 277 | 3817 |
| 4 | git21 | t_2612120549205a0bf6 | b0d29177a0f1 | 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 | 2139 |
| 5 | git27 | t_2612120549306893b9 | d76f22abc885 | 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 | 2140 |
| 6 | git35 | t_26121205494265e245 | 399f508bb125 | 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 | 2133 |
| 7 | git31 | t_261212054937248079 | 144e7b7de584 | 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 | 2150 |
| 8 | git29 | t_261212054934f3dbc2 | 6655a05dd287 | 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 | 2161 |
| 9 | git30 | t_2612120549352223b6 | 8c88275df1c5 | 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 | 2169 |
| 10 | git47 | t_2612120521251a5872 | b89baef37e0f | 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 | 3865 |
| 11 | git41 | t_2612120521155bb0d6 | 7a3ba4908724 | 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 | 3880 |
| 12 | git48 | t_2612120521279bdfbd | 924e5ad63056 | 2026-12-12T06:26:01Z | 2026-12-12T06:29:52Z | 231 | 3874 |
| 13 | git49 | t_261212052128134594 | 45865badda6e | 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 | 3881 |
| 14 | git43 | t_261212052118cf7e6c | 29be340429c3 | 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 | 3895 |
| 15 | git45 | t_26121205212245949b | 97d7b8354881 | 2026-12-12T06:26:22Z | 2026-12-12T06:30:05Z | 223 | 3900 |
| 16 | git44 | t_261212052120cf9b6e | e2dd1ff6125b | 2026-12-12T06:26:28Z | 2026-12-12T06:30:08Z | 220 | 3908 |
| 17 | git46 | t_2612120521236e8736 | 085d5c1ba786 | 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 | 3911 |
| 18 | git50 | t_261212052130502363 | bcaef9f85af5 | 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 | 3909 |
| 19 | git42 | t_261212052117de5310 | c3fe99be71cc | 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 | 3937 |
| 20 | git3 | t_261212054905446b27 | e6349b8397b4 | 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 | 2284 |
| 21 | git6 | t_2612120549078f2d47 | 3ac874c776f5 | 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 | 2294 |

Readings (all D on the table above):

1. **Order identity, 21/21.** Sorting by git commit UTC and by hub LANDED gives
   the identical seat sequence. The lander drained this allocated subset in
   commit order; git42 is 19th on both clocks, 136 s after the first allocated
   flip on the git clock (06:24:38Z -> 06:26:54Z). This is a within-subset
   claim (reading above); flips outside the 21 are not in this clone's table.
2. **Lag compresses monotonically across the drain.** Commit->hub lag falls
   without exception from 284 s (git24) to 182 s (git6); git42's 204 s sits in
   the tail run (216 s git50 -> 204 s git42 -> 191 s git3). Hub flips are
   spaced 2-5 s apart over a 61 s window while the git commits span 163 s —
   the compression is a spacing artefact of the two clocks, not a measured
   speed-up of any seat. No mechanism for the lander's scheduling is claimed (NIC).
3. **Filed->commit is bimodal by filing cohort, not by seat.** The
   2026-12-12T05:21 cohort (11 seats incl. git42: 3937 s, the cohort maximum)
   sits at 3817-3937 s; the 2026-12-12T05:49 cohort (10 seats) sits at
   2113-2294 s — yet the two cohorts interleave in commit order and all 21
   commits land inside a 163 s window. The ~1700 s cohort gap is filing-cohort
   wait, not work time; ranking seats by filed->commit across cohorts would
   rank their filing times. Git42's cohort-maximum filed->commit is exactly
   that artefact: it filed 3rd of its cohort (2026-12-12T05:21:17Z) yet landed
   latest of its cohort on the git clock.

## Findings

1. **Identity is by row id, and it holds.** Exactly one commit names the
   subject row; its parent and child are the adjacent cohort commits
   (git50-wave34, git3-wave35), and the file it added is present at HEAD. No leg of
   the chain needed clock proximity to pair commit to hub flip.
2. **READY->LANDED is bounded, not measured.** Claim/SEEN/mirror/READY
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (>204 s, <=4141 s] by the gate shape (READY precedes the
   landed commit and follows filing). The 204 s commit->hub leg is a
   sweep-mark lag; quoting it as READY->LANDED would manufacture a latency
   this clone cannot support. This is the same bound shape the subject file
   itself reported for its subject (its stage table, 2026-12-12) — unchanged,
   because the missing export is unchanged.
3. **First-try is not proven, and a blocked *seat* is not a FIX round on the
   landed *row*.** One in-clone commit and no FIX leg named in the brief is
   "no FIX evidenced at the 2026-12-12T06:53:20Z freeze", not a first-try
   PASS. The brief makes the same distinction for git21/git29/git41 (landed
   rows plus separate still-blocked rows) — and, notably, makes no such note
   for git42, so this seat's subject has neither a FIX leg nor a blocked
   companion stated. The two axes must never be merged.
4. **Wave order tracks exactly on both clocks for the allocated 21**, with
   the monotonic lag compression and cohort bimodality in readings 2-3 above.
   Both effects are scheduling artefacts; neither licenses a seat-speed claim.
   The drain also crosses filing-wave labels (wave34 parent, wave35 child), so
   a wave label names the drain, not the cohort a row was filed in.
5. **Mirror/brief-404 lag is n/p, not zero.** The subject file carries no
   brief-not-readable complaint for its own row, and no mirror second exists
   in this clone. The brief's warning that the claimed pool is mirror-lag
   BURST rows (fill16b/fill5b brief-404s) describes the pool this cycle drew
   from, not a measured lag for this row: absence of a complaint is the only
   evidence available, and it is tier NIC.
6. **The git15 context is evidence-only this cycle and stays unpairable.**
   The brief gives a hub instant (2026-12-12T06:25:08Z, spine seq1162812) but
   no git15 row id, so no in-clone pairing can be tested — unlike the previous
   cycle, where a row-id pairing was testable and failed. Cited by row id or
   not at all remains the rule; this cycle there is no id to cite.

## Ranked conclusion (first = do first)

1. **Export the hub note chain with the LANDED sha at landing time** — claim/
   SEEN/mirror second, READY second + branch/sha/by, any FIX exit kind, plus
   commit sha/time and hub flip second, in one machine-readable record per
   row. Until that leg exists in-clone, READY->LANDED stays a bound
   ((204 s, 4141 s] here), first-try stays unprovable, and mirror lag stays
   n/p — three of this study's six findings are this single missing export.
2. **Print the filing cohort beside any wave-position claim.** This drain
   interleaves two filing cohorts (05:21 and 05:49, a ~1700 s filed->commit
   gap) under one wave label; cross-cohort rankings rank filing times, and a
   wave label alone no longer identifies the cohort. Both clocks and the
   cohort must travel together.
3. **Print both clocks beside any wave-position claim, with the subset
   disclaimer.** Commit UTC and hub flip second, their lag, and "21 allocated"
   must travel together: order identity (21/21 here) is a within-subset
   fact, and the monotonic 284 s -> 182 s lag compression is a spacing
   artefact, not a speed-up.
4. **Pair every brief context claim by row id in-clone before citing it, and
   mark it unpairable when the brief carries no id.** The git15 context this
   cycle has an instant but no row id, so it stays tier-B context; previous
   cycles show a topic-paired sha propagating verbatim when specialists copy
   the brief instead of re-measuring.
5. **Treat "no FIX evidenced in clone/brief" as a hold-condition absent at
   the freeze, never as a first-try PASS**, until the hub FIX leg is
   exported (rule 1). Seat-blocked and row-landed are different axes and
   must be reported on separate lines, as the brief itself does for
   git21/git29/git41.

**Winner: rule 1, executed first** — it is the only rule whose absence
forced bounds instead of measurements on three findings at once.

## Sources

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | This row's fill21c brief `t_261212064814fd7d40` (git42 allocation: subject done 2026-12-12T06:30:18Z, 21-row window 2026-12-12T06:29:22Z-06:30:23Z, probe 2026-12-12T06:47:42Z OPEN=0, git15 context, git21/git29/git41 separate blocked rows) | 2026-12-12 | tool (hub ledger relay, tier B; git15 context unpairable, finding 6) |
| S2 | Landed subject commit `c3fe99be71cc5abab9b64460adcc476d93123fd0` (`studies/git42-wave34-landing-1212.md`, 278 insertions, parent `bcaef9f85af5`, child `e6349b8397b4`) | 2026-12-12 | tool (within 60 d) |
| S3 | Subject file `studies/git42-wave34-landing-1212.md` (STUDY note :30-65, READY :274-278, filed decode :103, freeze HEAD `7b37e40f` at 2026-12-12T05:52:54Z) | 2026-12-12 | tool (within 60 d) |
| S4 | Cohort git replay this run: 21 allocated rows, `git log --all --grep=<row id>` = exactly 1 commit each, commit-order == hub-order 21/21, lags 182-284 s monotonic | 2026-12-12 | tool (within 60 d) |
| S5 | `superleader/land_gate.py` (`decide()` proof set lines 110-159; READY form lines 45-47; SEEN form line 51; last commit to file `2bc54545dafc`, 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S6 | Landed predecessor commit `e706201a062f4b514eb86a59eec74c2729d7a255` (`studies/git42-wave28-landing-1212.md`, the row two cycles before the subject file) | 2026-12-12 | tool (within 60 d) |
| S7 | Subject neighbours: parent `bcaef9f85af585b1923471fd56f07aa8c3e9e986` (git50 wave34) and child `e6349b8397b415003548adf977c7836c15a8af7e` (git3 wave35) | 2026-12-12 | tool (within 60 d; used for findings 1 and 4) |
| S8 | Clone HEAD freeze `406e28280acdd68a4f510f0145e637b0b03983a1` (subject file reachable; all 21 cohort commits reachable) | 2026-12-12 | tool (within 60 d) |
| S9 | `tools/study_freshness_check.py` (dated-source staleness checker; last commit `1a4a4c6cc213`, 2026-12-10) | 2026-12-10 | tool (within 60 d) |

Closure: 9 dated sources; tool sources S1-S9 are within 60 days of
2026-12-12. Hub note seconds (claim/SEEN/mirror/READY/FIX) are absent
(NIC/n/p) wherever graded above — no board ledger lives in this clone.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window) are tier B
  throughout: a brief error would move every lag in the tables by the same
  amount, while git-clock facts (sha, commit times, order) are tier G
  and unaffected.
- The filed->commit leg (3937 s for the subject, its cohort's maximum) mixes
  claim, work, possible retries, filing-cohort wait and drain wait; no
  work-time or first-try claim is made from it. READY->LANDED stays a bound
  until a note export supplies the READY second (lesson 1).
- The wave-order test covers the 21 allocated rows; the brief's FIRST/LAST
  labels for git24/git6 pin the subset endpoints to the wave endpoints, but
  positions among any wider drain are not claimable.
- Row-id decode is a house convention validated by the git42 wave28/wave31/
  wave34 predecessors and cross-checked here by cohort order identity; a
  decode error would shift filed->commit legs but not commit->hub lags.

## FILES

studies/git42-wave38-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave38-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-wave38-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (pre-existing harness `opencode.json` edit excluded: restored
  unstaged this run, never staged).

## READY

READY: branch `burst/t_261212064814fd7d40`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-wave38-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
