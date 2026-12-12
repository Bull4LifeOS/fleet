# Wave34 landing audit: git42's fill16 row `t_261212041856c03ab1` — 2026-12-12

Slug: `git42-wave34-landing-1212` · Date: 2026-12-12 · Seat: git42 · This row: `t_261212052117de5310`
Subject row (just landed): `t_261212041856c03ab1` (`SL-GOAL study git42-wave31-landing-1212 [fill16]`,
brief-stated done 2026-12-12T05:14:13Z, in the 25-flip wave brief-stated
2026-12-12T05:13:55Z-05:14:52Z)

FILES: studies/git42-wave34-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git42-wave34-landing-1212.md`
  is absent in this worktree, `ls studies/ | grep wave34` is empty, and
  `git log --all -- studies/git42-wave34-landing-1212.md` is empty. No other row
  landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git42-wave34-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T05:20:55Z (OPEN=0 for each of the
  16 allocated seats, brief tier B); clone HEAD freeze =
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` at 2026-12-12T05:52:54Z (git, tier G).
  Every count below is true only at its stated freeze. Brief context at the probe
  (25 flips in the wave window, 35 READY rows still awaiting verdicts, git15
  re-offered todo at 2026-12-12T05:13:35Z with its pause ask standing, 7
  HELP-blocked with a separate git41 blocked row) is tier B and is not
  re-measured here, except where an in-clone row-id pairing is tested below.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git42's just-landed row `t_261212041856c03ab1` end to end: its
  note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), the
  READY->LANDED latency, first-try vs FIX-rounds, and brief-404/mirror lag if
  any; then >=5 dated sources and a ranked fleet lesson (first = do first).
  Done-when: an evidence table with timestamps + LANDED sha, >=5 dated source
  lines, `git status` showing only this studies file, and a READY note carrying
  branch/sha plus CHECK output.
- **BEST:** Re-measure the landed commit, its parent/child neighbours, and the
  whole 16-row allocated cohort in this clone; recompute every interval with
  stdlib datetime; label every timestamp B/G/D/NIC. Reuse the previous git42
  wave audit (`studies/git42-wave31-landing-1212.md`) re-measured, not copied
  on trust — its numbers for its own subject are prior-cycle facts, this
  study's subject is that study's own row.
- **DATA:** Measured 2026-12-12 in this clone: landed commit
  `18b72065c127030a32eef6eb11a317e004fb3b6d` authored
  2026-12-12T00:10:45-05:00 = 2026-12-12T05:10:45Z, 1 file
  (`studies/git42-wave31-landing-1212.md`, 358 insertions), parent
  `34d25e5f732e` (git48 wave31), child `6cc5576` (git1 wave33). Hub note
  seconds (claim/SEEN/mirror/READY/FIX) are absent from this clone; the LANDED
  flip instant is brief-sourced. Door check `tools/test_study_door.py` does not
  exist in this clone (`ls tools/test_study_door.py` -> no such file); this
  in-file note is the house substitute — the door is not claimed to pass.
- **PLAN:** (1) evidence table for the subject row's chain, tier per leg;
  (2) stage table filed -> commit -> hub, with READY left n/p and
  READY->LANDED bounded, not invented; (3) wave-order test on the 16 allocated
  rows (git clock vs hub clock, with the 25-flip subset disclaimer);
  (4) FIX/first-try, mirror-lag and git15-pairing checks against the brief;
  (5) >=5 dated sources and a ranked conclusion; (6) CHECK grep + freshness +
  full pytest, then commit only this file.
- **DONE-10/10:** 10/10 only when every leg above is graded with its tier (or
  n/p), the cohort order test is recomputed (not asserted), the source count
  is measured by the brief CHECK, the full suite passes, and `git status`
  shows this one file. Any leg that stays NIC is reported as bounded/n/p,
  never smoothed into a point estimate.

## Question

Did git42's fill16 row land cleanly on its first READY, how long did each
labelled stage take, and does its position in the wave34 drain track on both
the git clock and the hub clock — or do the records only bound those legs?

## Prior work read (named)

- `studies/git42-wave31-landing-1212.md` — the subject file itself: the same
  seat's previous-cycle audit, whose own row is this study's subject. Its
  freeze/provenance form, its READY line (`:354-356`) and its filed decode for
  this row (`:122`) are re-measured below, not trusted.
- `studies/git42-wave28-landing-1212.md` (landed commit `e706201a062f`,
  2026-12-12T04:10:04Z) — the wave28 row the subject file audited; its
  row-id decode convention is the house decode reused here.
- `studies/git1-wave33-landing-1212.md` — the newest predecessor wave's form
  (evidence table + stage bounds + sources), followed for comparability.
- `superleader/land_gate.py` — the lander's proof set: newest READY, a SEEN
  before it, no FIX after it, READY sha prefix when a head is given
  (`decide()`, lines 110-159). Grades the required shape; hub occurrences
  stay NIC in this clone.

## Evidence table — subject row `t_261212041856c03ab1`, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212041856c03ab1` (row-id decode `261212041856`) | 2026-12-12T04:18:56Z | G (decode; also stated in the landed file at `studies/git42-wave31-landing-1212.md:122`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Leader probe that created this row (previous cycle) | 2026-12-12T04:18:25Z, 31 s before row 1 | B (landed file `:122`) / G (decode) | The seat was zeroed by the prior wave, hence this fill16 row exists 31 s after that freeze | Anything about this row's own claim/READY seconds |
| 3 | Claim / SEEN note | second n/p | NIC (form: G, `superleader/land_gate.py:51,110-159`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 4 | Embedded STUDY note + READY form in the landed file | present: STUDY note `studies/git42-wave31-landing-1212.md:29-81`, READY `:354-356` naming branch `burst/t_261212041856c03ab1`, tip sha deferred to the row note | G (content) / NIC (posting second, tip sha) | The landed attempt carried a 5-part FIRST-GO note and a READY-form line | When it was posted on the row, or the tip sha it named |
| 5 | READY note naming the landed commit (`READY <branch> <sha>`) | second, by-line and sha as posted n/p | NIC (form: G, `superleader/land_gate.py:45-47,110-159`) | Nothing alone in clone | Its own occurrence/second; only row 7 corroborates that a landable sha existed |
| 6 | Brief-404 / mirror lag | no brief-not-readable complaint for this row in the landed file or elsewhere in this clone; row-id grep hits only the subject file | NIC/n/p | Nothing measurable — the leg cannot be graded from clone evidence | That mirror lag was zero; absence of a complaint in-tree is not a lag measurement |
| 7 | Landed commit (LANDED sha) | `18b72065c127030a32eef6eb11a317e004fb3b6d` at 2026-12-12T05:10:45Z (authored 2026-12-12T00:10:45-05:00), 1 file / 358 insertions, parent `34d25e5f732e` (git48), child `6cc5576` (git1-wave33) | G (`git show`/`git log` this run) | The exact sha the wave landed for this row id; neighbours are cohort commits, so chain identity rests on the row id in the subject, never on clock proximity | The READY second that authorised it |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T05:14:13Z | B (brief allocation) | Position in the allocated wave (table below); commit->hub apparent lag 208 s (D on G+B) | Git identity — pairing rests on the row id in the commit subject |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | `git log --all --grep=t_261212041856c03ab1` resolves to exactly 1 commit (row 7); the brief names no FIX leg for git42, and its git41-blocked note is explicitly about a *separate* blocked row, not a leg of git41's landed row | G (commit count) / NIC+B negative (hub FIX seconds) | A hold condition with no evidence of firing at the 2026-12-12T05:52:54Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Brief context pairing (git15 re-offer / FIX-closed sha) | brief (B) claims git15 row `t_261210102432740d25` was re-offered todo at 2026-12-12T05:13:35Z (pause ask stands) and the FIX leg closed at fleet main `3adb381`; in-clone: `3adb38101f92` at 2026-12-12T04:14:26Z names the git15 row itself (hygiene sweep, body citing a WORKFLOW-PATCH note on *its* row), while the FIX row `t_261212021054a428f4` resolves by `--grep` to `405c3d3cb493` at 2026-12-12T03:32:21Z | G contradicts a row-id pairing of `3adb381` to the FIX row; B instant NIC | The brief's topic-level pairing does not survive row-id pairing — identity by row id, never by topic or clock proximity | What the 2026-12-12T05:13:35Z hub instant was — no git object carries it, so it stays NIC |
| 11 | Leader OPEN=0 probe for this cycle; this row filed | probe 2026-12-12T05:20:55Z (402 s after row 8); this row `t_261212052117de5310` decodes to filed 2026-12-12T05:21:17Z, 22 s after the probe | B (probe) / G (decode) | The seat was zeroed again by this wave, hence this fill16b study exists 22 s after the freeze it cites | Anything about this row's own claim/READY seconds |

## Stage table — subject row, computed this run (D)

| Stage | Clock span (UTC) | Seconds | Reading |
|---|---|---|---|
| Filed -> landed commit | 2026-12-12T04:18:56Z -> 05:10:45Z | 3109 s | G clocks; contains claim, work, READY and lander application — unsplittable in clone |
| Landed commit -> hub LANDED | 05:10:45Z -> 05:14:13Z | 208 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 04:18:56Z -> 05:14:13Z | 3317 s | 208 s is 6.3% of the total |
| READY -> hub LANDED | READY at n/p -> 05:14:13Z | >208 s and <=3317 s (bounds only) | READY must precede the landed commit (gate shape, `land_gate.py:110-159`) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 05:14:13Z -> 05:20:55Z | 402 s | B clocks |

## Wave-order test — does position track on both clocks? (D, n=16 allocated)

All 16 allocated rows resolve by `--grep=<row id>` to exactly one commit each
(G). Hub seconds are brief-stated (B) for the 16 allocated seats; the brief's
25-flip window (2026-12-12T05:13:55Z-05:14:52Z) is wider than this subset in
count but identical in endpoints, because the brief labels git43 the FIRST
flip and git49 the LAST flip of the wave — positions *among the full 25* are
not claimable from this subset.

| # (by hub) | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) | Filed->commit s (D) |
|---|---|---|---|---|---|---|---|
| 1 | git43 | t_26121204311184d765 | 7d7ea9b3ccab | 2026-12-12T05:09:36Z | 2026-12-12T05:13:55Z | 259 | 2305 |
| 2 | git44 | t_261212043114204955 | 263e872a08df | 2026-12-12T05:10:36Z | 2026-12-12T05:14:06Z | 210 | 2362 |
| 3 | git14 | t_261212041834c381c7 | c51e579aaf9f | 2026-12-12T05:10:41Z | 2026-12-12T05:14:09Z | 208 | 3127 |
| 4 | git48 | t_26121204190032d3ab | 34d25e5f732e | 2026-12-12T05:10:43Z | 2026-12-12T05:14:11Z | 208 | 3103 |
| 5 | git42 | t_261212041856c03ab1 | 18b72065c127 | 2026-12-12T05:10:45Z | 2026-12-12T05:14:13Z | 208 | 3109 |
| 6 | git16 | t_261212041836c3f391 | 11a0f534c10b | 2026-12-12T05:10:50Z | 2026-12-12T05:14:18Z | 208 | 3134 |
| 7 | git46 | t_26121204311792bb7e | a12b573f281b | 2026-12-12T05:10:53Z | 2026-12-12T05:14:20Z | 207 | 2376 |
| 8 | git47 | t_261212041858982978 | 378c0a9e5a27 | 2026-12-12T05:10:58Z | 2026-12-12T05:14:25Z | 207 | 3120 |
| 9 | git50 | t_26121204312070bcf0 | 6c04e9eb249d | 2026-12-12T05:11:01Z | 2026-12-12T05:14:28Z | 207 | 2381 |
| 10 | git37 | t_261212041852acc350 | 61459a3c7d16 | 2026-12-12T05:11:18Z | 2026-12-12T05:14:32Z | 194 | 3146 |
| 11 | git36 | t_261212041850a7dfd2 | fee45e206523 | 2026-12-12T05:11:21Z | 2026-12-12T05:14:34Z | 193 | 3151 |
| 12 | git38 | t_26121204310683ef02 | cb972cfde3cf | 2026-12-12T05:11:23Z | 2026-12-12T05:14:37Z | 194 | 2417 |
| 13 | git45 | t_261212043115cc8cb9 | f9b5843a3620 | 2026-12-12T05:11:43Z | 2026-12-12T05:14:41Z | 178 | 2428 |
| 14 | git33 | t_261212041847c1e742 | 060ee118768b | 2026-12-12T05:11:51Z | 2026-12-12T05:14:46Z | 175 | 3184 |
| 15 | git41 | t_261212041854775730 | 1c48d82adb93 | 2026-12-12T05:11:54Z | 2026-12-12T05:14:48Z | 174 | 3180 |
| 16 | git49 | t_26121204311917fb7d | 4f6b3fa42f82 | 2026-12-12T05:12:04Z | 2026-12-12T05:14:52Z | 168 | 2445 |

Readings (all D on the table above):

1. **Order identity, 16/16.** Sorting by git commit UTC and by hub LANDED gives
   the identical seat sequence. The lander drained this allocated subset in
   commit order; git42 is 5th on both clocks, 18 s after the first allocated
   flip. This is a within-subset claim (reading above); the 9 unallocated
   flips of the 25 are not in this clone's table.
2. **Lag compresses across the drain.** Commit->hub lag falls from 259 s
   (git43, the outlier head) through a 208-210 s plateau (rows 2-6, git42
   included) to 168 s at git49. Hub flips are spaced 2-11 s apart over a 57 s
   window while the head commit gap (git43->git44) is 60 s — the compression
   is a spacing artefact of the two clocks, not a measured speed-up of any
   seat. No mechanism for the lander's scheduling is claimed (NIC).
3. **Filed->commit is bimodal by filing cohort, not by seat.** The
   2026-12-12T04:18-04:19 cohort (9 seats incl. git42: 3109 s) sits at
   3103-3184 s; the 2026-12-12T04:31 cohort (7 seats) sits at 2305-2445 s —
   yet all 16 commits land inside a 148 s window (05:09:36Z-05:12:04Z). The
   ~700 s cohort gap is filing-cohort wait, not work time; ranking seats by
   filed->commit across cohorts would rank their filing times.

## Findings

1. **Identity is by row id, and it holds.** Exactly one commit names the
   subject row; its parent and child are the adjacent cohort commits
   (git48, git1-wave33), and the file it added is present at HEAD. No leg of
   the chain needed clock proximity to pair commit to hub flip.
2. **READY->LANDED is bounded, not measured.** Claim/SEEN/mirror/READY
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (>208 s, <=3317 s] by the gate shape (READY precedes the
   landed commit and follows filing). The 208 s commit->hub leg is a
   sweep-mark lag; quoting it as READY->LANDED would manufacture a latency
   this clone cannot support. This is the same bound the subject file itself
   reported for its subject (its stage table, 2026-12-12) — unchanged, because
   the missing export is unchanged.
3. **First-try is not proven, and a blocked *seat* is not a FIX round on the
   landed *row*.** One in-clone commit and no FIX leg named in the brief is
   "no FIX evidenced at the 2026-12-12T05:52:54Z freeze", not a first-try
   PASS. The brief makes the same distinction for git41 (landed row plus a
   separate still-blocked row) — the two axes must never be merged.
4. **Wave order tracks exactly on both clocks for the allocated 16**, with
   the lag compression and cohort bimodality in readings 2-3 above. Both
   effects are scheduling artefacts; neither licenses a seat-speed claim.
5. **Mirror/brief-404 lag is n/p, not zero.** The subject file carries no
   brief-not-readable complaint for its own row, and no mirror second exists
   in this clone. Absence of a complaint is the only evidence available, and
   it is tier NIC.
6. **The git15 pairing still fails row-id pairing, one cycle later.** Brief
   context (tier B) attaches `3adb381` to the FIX leg's closure; in-clone,
   `3adb38101f92` (2026-12-12T04:14:26Z) names the git15 row
   `t_261210102432740d25` itself, and the FIX row `t_261212021054a428f4`
   resolves to `405c3d3cb493` (2026-12-12T03:32:21Z). The brief is kept as
   evidence-only context (its 2026-12-12T05:13:35Z re-offer instant is B-only),
   but its sha leg must be cited by row id or not at all.

## Ranked conclusion (first = do first)

1. **Export the hub note chain with the LANDED sha at landing time** — claim/
   SEEN/mirror second, READY second + branch/sha/by, any FIX exit kind, plus
   commit sha/time and hub flip second, in one machine-readable record per
   row. Until that leg exists in-clone, READY->LANDED stays a bound
   ((208 s, 3317 s] here), first-try stays unprovable, and mirror lag stays
   n/p — three of this study's six findings are this single missing export.
2. **Pair every brief context claim by row id in-clone before citing it.**
   The git15/`3adb381` pairing has now failed the same test in two
   consecutive cycles (subject file finding 6, evidence row 10 here); a
   wrong sha attached by topic propagates verbatim if specialists copy the
   brief instead of re-measuring. Identity by row id, then keep the brief
   as tier-B context, not as a pairing.
3. **Print both clocks beside any wave-position claim, with the subset
   disclaimer.** Commit UTC and hub flip second, their lag, and "16 of 25"
   must travel together: order identity (16/16 here) is a within-subset
   fact, and lag compression is a spacing artefact, not a speed-up.
4. **Grade filing cohorts separately before any speed comparison.** Split
   filed->commit by filing cohort (here 04:18 vs 04:31, a ~700 s gap with all
   commits inside 148 s); a cross-cohort ranking ranks filing times.
5. **Treat "no FIX evidenced in clone/brief" as a hold-condition absent at
   the freeze, never as a first-try PASS**, until the hub FIX leg is
   exported (rule 1). Seat-blocked and row-landed are different axes and
   must be reported on separate lines, as the brief itself does for git41.

**Winner: rule 1, executed first** — it is the only rule whose absence
forced bounds instead of measurements on three findings at once.

## Sources

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | This row's fill16b brief `t_261212052117de5310` (git42 allocation: subject done 2026-12-12T05:14:13Z, 25-flip window 2026-12-12T05:13:55Z-05:14:52Z, probe 2026-12-12T05:20:55Z OPEN=0, 35 READY context, git15 context, git41 separate blocked row) | 2026-12-12 | tool (hub ledger relay, tier B; git15 pairing tested at S7) |
| S2 | Landed subject commit `18b72065c127030a32eef6eb11a317e004fb3b6d` (`studies/git42-wave31-landing-1212.md`, 358 insertions, parent `34d25e5f732e`, child `6cc5576`) | 2026-12-12 | tool (within 60 d) |
| S3 | Subject file `studies/git42-wave31-landing-1212.md` (STUDY note :29-81, READY :354-356, filed decode :122, freeze HEAD `f4ea304` at 2026-12-12T04:53:05Z) | 2026-12-12 | tool (within 60 d) |
| S4 | Cohort git replay this run: 16 allocated rows, `git log --all --grep=<row id>` = exactly 1 commit each, commit-order == hub-order 16/16, lags 168-259 s | 2026-12-12 | tool (within 60 d) |
| S5 | `superleader/land_gate.py` (`decide()` proof set lines 110-159; READY form lines 45-47; SEEN form line 51; last commit to file `2bc54545dafc`, 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S6 | Landed predecessor commit `e706201a062f4b514eb86a59eec74c2729d7a255` (`studies/git42-wave28-landing-1212.md`, the row the subject file audited) | 2026-12-12 | tool (within 60 d) |
| S7 | Git15 pairing objects: `3adb38101f925b8d5d70d241877b344a4ad45d96` naming row `t_261210102432740d25`, and FIX-row commit `405c3d3cb493250514b722adb7bdcc75c7a4c0f5` naming `t_261212021054a428f4` | 2026-12-12 | tool (within 60 d; used for finding 6) |
| S8 | Clone HEAD freeze `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (subject file reachable; all 16 cohort commits reachable) | 2026-12-12 | tool (within 60 d) |
| S9 | `tools/study_freshness_check.py` (dated-source staleness checker; last commit `1a4a4c6cc213`, 2026-12-10) | 2026-12-10 | tool (within 60 d) |

Closure: 9 dated sources; tool sources S1-S9 are within 60 days of
2026-12-12. Hub note seconds (claim/SEEN/mirror/READY/FIX) are absent
(NIC/n/p) wherever graded above — no board ledger lives in this clone.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window, READY context) are
  tier B throughout: a brief error would move every lag in the tables by the
  same amount, while git-clock facts (sha, commit times, order) are tier G
  and unaffected.
- The filed->commit leg (3109 s for the subject) mixes claim, work, possible
  retries, filing-cohort wait and drain wait; no work-time or first-try claim
  is made from it. READY->LANDED stays a bound until a note export supplies
  the READY second (lesson 1).
- The wave-order test covers the 16 allocated rows of a 25-flip wave; the
  brief's FIRST/LAST labels for git43/git49 pin the subset endpoints to the
  wave endpoints, but positions among the full 25 are not claimable.
- Row-id decode is a house convention validated by the git42 wave28/wave31
  predecessors and cross-checked here by cohort order identity; a decode
  error would shift filed->commit legs but not commit->hub lags.

## FILES

studies/git42-wave34-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave34-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-wave34-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (pre-existing harness `opencode.json` edit excluded: restored
  unstaged this run, never staged).

## READY

READY: branch `burst/t_261212052117de5310`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-wave34-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
