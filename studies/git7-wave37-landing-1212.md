# git7 wave37 landing: SL-PLAN round 32 landed at 06:18:42Z — fifth of 23 on both clocks, squash->flip lag 398 s in a widening 274-493 s band

Row audited (just-landed): t_26121205525817a642 (SL-PLAN round 32 areas G H, git7), board done 2026-12-12T06:18:42Z. Slug: `git7-wave37-landing-1212`.
Subject landed commit: `204c0454b029` (see Evidence table). This audit row: t_2612120623205ff4ab (SL-GOAL study, git7, fill23b / cycle149 replacements). Study date: 2026-12-12. Seat: git7.

Date: 2026-12-12
Evidence freeze: at HEAD `406e28280acd` (committer 2026-12-12T06:53:20Z, branch burst/t_2612120623205ff4ab); brief freezes are labelled B below.
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the study date); method sources after 2024-12-12 (2 years); proven math flagged any age and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git7-wave37-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit and not row work (precedent `studies/git7-wave33-landing-1212.md:12-14`); it is neither committed nor reverted here. Only this study file is added by this row. The ~26 claimed git rows remaining post-wave at the brief freeze (brief, labelled B below), the fill16b/fill5b claimed-stuck BURST brief-404 rows (mirror lag per brief — this row's brief was readable, so no BRIEF-MIRROR wait applied here), the git15 todo row re-offered with FIX closed on main 3adb381 (brief, evidence only), and the separate HELP-blocked rows (git13/git28 seats per brief; no blocked row is named for git7 in this allocation) are context only — not touched.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git7's just-landed row
  `t_26121205525817a642` (SL-PLAN round 32, areas G H) LANDED at board time
  2026-12-12T06:18:42Z inside the wave37 burst_lander wave of
  2026-12-12T06:18:08Z-06:20:17Z — audit its full chain (row id -> READY ->
  squash -> board LANDED flip), bound READY->LANDED latency on stated clocks,
  say whether the landing was first-try and whether any brief-404/mirror lag
  touched it on the available evidence, verify the squash myself, and rank the
  fleet lesson. Done-when: evidence table with row ids + timestamps + the
  LANDED (squash) sha; >=5 dated sources inside thresholds; a ranked
  conclusion with the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave37-landing-1212.md`
  >= 5; freshness check exit 0; `git status` shows only this file added by
  this row. Stand-down (done-when 0): target file absent on this base and
  `git log --all -- studies/git7-wave37-landing-1212.md` empty (checked
  2026-12-12 before any edit; the brief CHECK ran red first, grep exit 2), so
  no sibling landing stands this row down.
- BEST: reuse-after-audit, then measure only the new wave. Read first (all
  in-tree): `studies/git7-wave33-landing-1212.md` (2026-12-12, this seat's
  prior wave audit — owns the tiered-clock discipline, the 127 s proxy form,
  and the notes_of() `at`-dropping precedent);
  `studies/git12-wave35-landing-1212.md` (2026-12-12, latest wave audit form,
  owns the two-clock cohort method and the 188-245 s predecessor lag band);
  `superleader/land_gate.py:110-159` (2026-12-09, owns the READY proof set:
  newest READY, SEEN in window, no later FIX, sha prefix-match).
  `tools/` on this base holds `study_freshness_check.py` and no
  `tools/test_study_door.py`, so this 5-part note rides in this file per the
  predecessor precedent and no door pass is claimed.
- DATA: measured on this base (HEAD `406e28280acd`, branch
  burst/t_2612120623205ff4ab) before any edit: target file absent; subject
  squash commit `204c0454b029` present in-clone (committer
  2026-12-12T01:12:04-05:00 = 2026-12-12T06:12:04Z; subject names row
  t_26121205525817a642, 1 file, 25 insertions, parent `9a4dd8a103e9`);
  subject blob md5 `316b831dfae14e43e5e1500717dc4d98` (2540 bytes) at the
  squash; the same path absent at HEAD because HEAD `406e28280acd`
  (2026-12-12T06:53:20Z) deletes it (25 deletions, "Feed: 7 planned briefs
  filed as board rows"); all 23 allocated cohort squash subjects contain
  their brief row id (23/23, `git log` this session). Board LANDED times and
  the 2026-12-12T06:23:03Z probe are brief-relayed (label B) — no board file
  exists in this clone. Row-id embedded times are decoded-from-id (label D:
  the id mint pattern `t_` + YYMMDDHHMMSS + hex suffix is hub-side, not in
  this clone, so D clocks are inferences cross-checked against G/B clocks,
  never the sole support for a finding). All deltas are stdlib `datetime`
  subtractions run this session.
- PLAN: (1) state the evidence boundary with clock labels G/B/D; (2) git7
  chain evidence table; (3) 23-row allocated cohort table from git committer
  times vs brief board times (two-clock audit); (4) findings on latency
  bounds, first-try status, brief-404/mirror evidence, squash equivalence,
  wave shape, and the refill recursion; (5) ranked options for the fleet
  lesson, winner first; (6) checker sub-agent re-runs the brief CHECK,
  freshness and full suite; (7) hold each DONE-10/10 line against the file.
  No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated
  sources inside thresholds (`python3 tools/study_freshness_check.py
  --today 2026-12-12` exit 0); git7 chain addressed end to end with the
  READY-object absence named; cohort two-clock lag measured over all 23
  allocated rows; ranked recipe with a named winner first and a measurable
  check; branch diff vs base lists only this file (harness `opencode.json`
  edit excluded, see Scope note); full suite green with its last line on the
  row note.

## Question

The predecessor audit for this seat (`studies/git7-wave33-landing-1212.md`,
2026-12-12) ranked the same winner the wave35 audit later re-ranked: trigger
refill filing on the squash commit, because every downstream leg (board flip,
leader probe) keeps re-inflating. Since then the git7 seat landed twice more
before this wave: its wave35 allocation never existed (git7 is absent from
the wave35 23-seat list, `studies/git12-wave35-landing-1212.md:41-43`
precedent form), and its next landed row is the subject here — SL-PLAN round
32 (areas G H), row t_26121205525817a642, squash `204c0454b029` (G clock
2026-12-12T06:12:04Z), board LANDED 2026-12-12T06:18:42Z (brief allocation
for this seat), inside the wave the brief counts at 25+ rows flipped between
2026-12-12T06:18:08Z and 2026-12-12T06:20:17Z (checker-counted, brief). At
the leader probe freeze **2026-12-12T06:23:03Z**, the twenty-three allocated
seats read OPEN=0 each (brief intent; this fill23b row is the refill).

The question, in one line: **by what chain did git7's SL-PLAN row land fifth
in the wave37 batch, what is its READY->LANDED latency on each clock, was it
first-try with no brief-404/mirror lag on the available evidence, and what
does the widened squash->flip band (274-493 s) rank first for the fleet?**

Out of scope: the grounds of the still-blocked HELP rows, the ~26 claimed
rows remaining post-wave at the brief freeze (cited as context only), the
other 22 seats' individual chains (sibling fill23b studies own them), and
the git15 row named in the brief (evidence only, not touched).

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit `204c0454b029` exists in
  this clone (`git show --stat`: 1 file, 25 insertions); its committer time
  2026-12-12T06:12:04Z (stored 2026-12-12T01:12:04-05:00); the subject blob at
  `204c0454b029` is md5 `316b831dfae14e43e5e1500717dc4d98`; the path is
  deleted at HEAD by `406e28280acd` (25 deletions, feed consumption); all 23
  allocated cohort squash subjects name their row id.
- **Brief-relayed (label B):** every board LANDED-note time including git7's
  06:18:42Z; the 25+-row wave span 06:18:08Z-06:20:17Z (checker-counted per
  brief); the probe freeze 2026-12-12T06:23:03Z with OPEN=0 for the 23
  allocated seats; the ~26 claimed rows remaining post-wave. No board file
  exists in this clone, so no B clock is in-tree verifiable here.
- **Decoded from row id (label D):** t_26121205525817a642 reads
  2026-12-12T05:52:58Z and this row t_2612120623205ff4ab reads
  2026-12-12T06:23:20Z under the visible YYMMDDHHMMSS pattern. The minting
  code is hub-side (not in this clone), so D clocks are labelled inferences;
  no finding rests on a D clock alone.
- **Absent (named, not filled):** no READY note, SEEN/BURST/mirror note, or
  READY commit object for the landed row exists in this clone — and unlike
  the study-form predecessors, the subject file itself
  (`docs/next_rows/G-c14-held-breakthrough-count.md` at the squash) carries
  no READY line at all, because it is a planned-brief file, not a study. The
  board's own reader also drops the note `at` (`burst/supervisor.py:102-106`,
  2026-12-12), so even a board read through that path carries no note
  instant. Exact READY time and any branch-internal FIX round therefore
  cannot be read here.

## Evidence table — git7 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E0 | Prior quiet: preceding main commit before the allocated git segment is git9 wave33 at 05:54:36Z; segment commit 1 (git2) follows 919 s later | 2026-12-12T05:54:36Z | 0 (freeze) | G: `git log` this session |
| E1 | Landed row t_26121205525817a642 filed (id-stamped); subject commit subject names seat git7 + this row id | 2026-12-12T05:52:58Z | — | D: row id, corroborated by G subject |
| E2 | READY note: not in evidence (subject file carries no READY line; board notes not in clone; `notes_of()` drops `at`, `burst/supervisor.py:102-106`) | instant unknown | READY lies in (E1, E3) — bounded, not exact | G-neg: `git show 204c0454b029:<path>`; repo grep |
| E3 | Squash commit `204c0454b029` on main (HEAD ancestry): `SL-PLAN round 32 (areas G H): plan the next 20 rows (burst agent git7, row t_26121205525817a642)`, 1 new file, 25 insertions, parent `9a4dd8a103e9` (git3, 06:11:33Z), child `6d693c9f2bb1` (git33, 06:12:15Z) | 2026-12-12T06:12:04Z | 1146 s after E1 | G: `git show`/`git log` 204c0454b029 this session |
| E4 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T06:18:42Z | 398 s after E3; 1544 s after E1 | B: this row's brief, git7 allocation |
| E5 | Leader probe freeze: 23 allocated seats OPEN=0, git7 among them | 2026-12-12T06:23:03Z | 261 s after E4; 659 s after E3 | B: this row's brief intent |
| E6 | This fill23b row t_2612120623205ff4ab filed (id-stamped) | 2026-12-12T06:23:20Z | 278 s after E4; 17 s after E5; 676 s after E3 | D: this row id; deltas vs B/G clocks |
| E7 | Subject file consumed: HEAD feed commit `406e28280acd` deletes `docs/next_rows/G-c14-held-breakthrough-count.md` (25 deletions) as one of 7 planned briefs filed as board rows | 2026-12-12T06:53:20Z | 2098 s after E4 | G: `git show --stat 406e28280acd` this session |

Chain reading: E2 -> E3 is the READY->squash leg (exact READY instant
unreadable in-clone, E2); E3 -> E4 is the lander-commit-to-board-flip leg,
398 s for this row; E4 -> E5 is the flip-to-probe leg, 261 s; E5 -> E6 is the
probe-to-refill leg, 17 s. No SEEN/BURST/mirror note for
t_26121205525817a642 exists in this clone, so the chain above is the complete
in-clone chain; the missing middle notes are named in the boundary, not
reconstructed. Brief-404/mirror lag: none stated for this row in the brief
allocation (contrast the fill16b seats git14/git16/git33/git36/git37 in the
same allocation, whose rows are themselves fill16b studies) and no 404 text
for this row in-clone; the mechanism exists (`burst/supervisor.py` brief
handling, 2026-12-12) but no occurrence is evidenced for git7.

## Cohort table — the 23 allocated rows on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log
--format=%cI` this session); board times are the brief's LANDED-note
(done_at) times (B), sorted by board time ascending. Lag = board minus git,
derived per row. Two further squashes sit inside the allocated git span with
no B clock in this brief — git3 SL-PLAN round 32 (areas I) at 06:11:33Z
(git7's parent) and git6 SL-PLAN round 32 (areas E F) at 06:15:23Z — and the
next git commits after the allocated span start at 06:24:38Z, after the
06:23:03Z probe. All are outside the 23-seat allocation and excluded from
every denominator below (named, not silently dropped).

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git2 | t_261212055254c35898 | 2026-12-12T06:09:55Z | 2026-12-12T06:18:08Z | 493 |
| 2 | git4 | t_2612120552571fee47 | 2026-12-12T06:10:16Z | 2026-12-12T06:18:14Z | 478 |
| 3 | git1 | t_261212055252cc1174 | 2026-12-12T06:10:40Z | 2026-12-12T06:18:21Z | 461 |
| 4 | git5 | t_2612120552587b3b06 | 2026-12-12T06:11:06Z | 2026-12-12T06:18:25Z | 439 |
| **5** | **git7** | **t_26121205525817a642** | **2026-12-12T06:12:04Z** | **2026-12-12T06:18:42Z** | **398** |
| 6 | git33 | t_2612120521088ab0cf | 2026-12-12T06:12:15Z | 2026-12-12T06:18:50Z | 395 |
| 7 | git20 | t_261212054918219503 | 2026-12-12T06:12:21Z | 2026-12-12T06:18:55Z | 394 |
| 8 | git32 | t_261212054939b740ef | 2026-12-12T06:12:26Z | 2026-12-12T06:18:58Z | 392 |
| 9 | git26 | t_261212054928b6bca4 | 2026-12-12T06:12:39Z | 2026-12-12T06:19:02Z | 383 |
| 10 | git28 | t_26121205493256da33 | 2026-12-12T06:12:45Z | 2026-12-12T06:19:08Z | 383 |
| 11 | git13 | t_2612120549104a1927 | 2026-12-12T06:12:55Z | 2026-12-12T06:19:13Z | 378 |
| 12 | git22 | t_261212054922e71b3d | 2026-12-12T06:13:11Z | 2026-12-12T06:19:19Z | 368 |
| 13 | git12 | t_261212054909f49213 | 2026-12-12T06:13:24Z | 2026-12-12T06:19:27Z | 363 |
| 14 | git14 | t_261212052105b54ca9 | 2026-12-12T06:13:31Z | 2026-12-12T06:19:31Z | 360 |
| 15 | git36 | t_2612120521109b09ae | 2026-12-12T06:13:38Z | 2026-12-12T06:19:36Z | 358 |
| 16 | git16 | t_26121205210787591d | 2026-12-12T06:13:45Z | 2026-12-12T06:19:42Z | 357 |
| 17 | git19 | t_26121205491705f2f7 | 2026-12-12T06:13:53Z | 2026-12-12T06:19:46Z | 353 |
| 18 | git37 | t_2612120521120fcf3e | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 19 | git17 | t_261212054914d6cd21 | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 20 | git34 | t_261212054940772b9b | 2026-12-12T06:15:02Z | 2026-12-12T06:19:58Z | 296 |
| 21 | git23 | t_26121205492324d83e | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 22 | git39 | t_261212054944d8d2ac | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 23 | git40 | t_261212054945386477 | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Git span over the 23 allocated rows: 348 s (06:09:55Z-06:15:43Z); board span:
129 s (06:18:08Z-06:20:17Z). Lag range 274-493 s, spread 219 s, median 368 s
(derived per row); git7's 398 s sits 30 s above the median (5th of 23 on both
clocks — order is preserved exactly, 23/23). The lag falls monotonically
across the wave (one 383 s tie at git26/git28): board flips compress a wider
git span into a narrower board span while holding squash order, the same
catching-up shape as wave35 but at roughly double the band width.

## Findings

- **F1 — READY->LANDED latency is bounded, not exact, for this row.** No
  READY note or object is in-clone (E2), and the subject file carries no
  READY line at all, so the READY instant cannot be read here. What the
  clocks do support: READY->squash lies in (0, 1146 s] and READY->board-flip
  in (0, 1544 s], with filed->squash = 1146 s and filed->board = 1544 s
  (E1/E3/E4). Quoting the 398 s squash->flip lag as READY->LANDED latency
  would be inventing the READY time; it is left bounded.
- **F2 — the squash->board leg widened again.** Over the 23 allocated rows
  the board flip trails the squash commit by 274-493 s (spread 219 s,
  median 368 s), vs the wave35 band of 188-245 s (spread 57 s,
  `studies/git12-wave35-landing-1212.md:213-221`) and the wave33 band of
  124-130 s (`studies/git7-wave33-landing-1212.md:125-133`). git7's leg is
  398 s, 30 s above this wave's median. The band centre has risen wave over
  wave (126 s -> 216 s midpoint -> 368 s median) and the spread has roughly
  quadrupled since wave35 — the downstream leg is not converging.
- **F3 — first-try on the available evidence; no brief-404/mirror lag
  in-clone.** Exactly one commit in-clone names this row
  (`git log --all --grep=t_26121205525817a642` = 1 hit, the squash
  `204c0454b029`), and no FIX text naming this row exists in-clone or in the
  brief allocations (2026-12-12). This row's own brief was readable, so no
  BRIEF-MIRROR wait applied to it; the fill16b brief-404 cohort in the brief
  is a separate seat set — five of its members (git14/git16/git33/git36/git37)
  are among this wave's allocated rows and landed regardless. Caveat named,
  not hidden: a branch-internal FIX round before the READY, or a mirror
  delay leaving no in-clone trace, cannot be excluded here because the READY
  object and the board notes are absent (E2, boundary). "No second landing
  and no stated FIX" is proven; "first board try" is not.
- **F4 — squash equivalence verified, with the consumption twist.** The
  squash subject names row t_26121205525817a642 and seat git7, the stat is
  1 file / 25 insertions, parent `9a4dd8a103e9` (git3, 06:11:33Z), child
  `6d693c9f2bb1` (git33, 06:12:15Z), and the blob at the squash is md5
  `316b831dfae14e43e5e1500717dc4d98`. That blob is *absent* at HEAD — not a
  mismatch: HEAD `406e28280acd` (2026-12-12T06:53:20Z) deletes the path
  (25 deletions) when the feed files the 7 planned briefs as board rows
  (E7). So the house check "blob identical at HEAD" must be replaced here by
  "blob at squash + named deletion commit at HEAD" — the landed content was
  consumed exactly as a planned brief should be. All 23 allocated cohort
  squash subjects contain their brief row id (23/23 measured).
- **F5 — wave shape: 23 allocated in a 348 s git span, 129 s board span,
  order preserved exactly.** git7 is 5th of 23 on both clocks (E3/E4, cohort
  table). Git gaps between allocated squashes run 5-58 s (the 58 s gap is
  git5->git7, spanning the non-allocated git3 squash at 06:11:33Z); board
  gaps run 2-17 s. Batch squashing itself (348 s for 23) is not the
  bottleneck: the measured losses are the 274-493 s commit->flip lag (F2)
  and the 261 s flip->probe leg (F6), both downstream of the squash.
- **F6 — the refill recursion repeated; the probe leg is again the second
  leg.** git7's own landing re-zeroed the seat and the refill (this row) was
  filed 278 s after the board flip: 261 s flip->probe (E4->E5) + 17 s
  probe->filing (E5->E6). Total squash->refill-row-filed for git7 this wave:
  676 s (E3->E6) = 398 s flip lag + 261 s probe leg + 17 s filing pass. The
  filing pass is again trivial; both downstream legs remain large and, per
  F2, the flip lag is still widening wave over wave.

## Ranked fleet lesson (first = do first)

1. **Trigger refill filing on the squash commit (G clock), in the lander
   pass itself — do this first.** The squash is in-clone verifiable the
   moment it lands (F4) and precedes the board flip by a measured 398 s for
   git7 (274-493 s cohort band, F2). Filing the refill row at squash time
   removes all 676 s of the squash->refill span (F6): the 398 s flip lag,
   the 261 s probe leg, and the 17 s filing pass. Three waves of evidence
   now say neither downstream leg self-limits: flip-lag bands have gone
   124-130 s (wave33) -> 188-245 s (wave35) -> 274-493 s (wave37), widening
   every wave, while probe legs have swung 137 s -> 175 s -> 295 s -> 261 s.
   Baseline to beat next wave: flip->refill 278 s and squash->refill 676 s
   for git7 (E3->E6).
2. **Fall back to triggering on the board LANDED note, never on the probe.**
   If a git-clock trigger is unavailable on the filing side, the LANDED note
   (B) still cuts the 261 s flip->probe leg (F6) and keeps the 398 s lag as a
   known, measured cost. This ranks second only because option 1 removes
   strictly more of the measured span.
3. **Carry note instants and the READY sha out of the board reader so
   READY->LANDED is exact, not bounded.** F1's bound exists because no READY
   note/object is in-clone — worse here than in the study-form waves, where
   the subject file at least carried a READY line: a planned-brief subject
   carries none. Fix at the source: keep `at` in the note dict
   (`burst/supervisor.py:102-106`) and land the READY line (timestamp + real
   branch sha) in the commit, so the next audit measures the latency instead
   of labelling a bound. This removes no latency; it removes the named
   ignorance — do it alongside option 1, not instead of it.
4. **Quote lag as cohort range + median with its denominator, never a seat
   proxy.** Write "274-493 s, median 368 s, n=23 allocated (2026-12-12);
   git7 squash->flip 398 s" — a bare 398 s latency claim would be wrong in
   kind (squash->flip, not READY->LANDED) and silent on a 219 s spread.
5. **Name the allocated denominator before any rank, and verify the squash
   before interpreting position.** "5 of 23 allocated" (both clocks,
   2026-12-12) is the claim; the two intervening non-allocated squashes
   (git3 06:11:33Z, git6 06:15:23Z) and the post-probe 06:24:38Z+ commits
   must never enter the denominator. Squash verification here takes the
   consumption form (F4): subject + stat + blob at squash + named deletion
   commit at HEAD, since HEAD-blob identity is false by design for a fed
   brief.

Measurable check for the next wave (same clocks, same labels): squash->refill-row
filed for git7 drops from 676 s toward one filing pass under option 1, or
flip->refill drops from 278 s toward one filing pass under option 2;
READY->LANDED reports a point value (not a bound) under option 3; no seat is
filed twice under option 4's rejection of proxy quotes. A squash->board lag
outside the 274-493 s band, or a flip->refill leg still >=261 s (the current
probe leg alone), is reported as the trigger not landing, not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill23b brief — LANDED times for the 23 seats, 25+-row wave, 06:23:03Z probe, ~26 claimed rows remaining, fill16b mirror-lag context | 2026-12-12 | row t_2612120623205ff4ab brief (hub, quoted in E4-E5 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: cohort squash commits on HEAD ancestry — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` 204c0454b029 + 22 sibling shas (cohort table) | tool | E3; F2 two-clock lag; F4 equivalence |
| S3 | tool: subject landed commit + file (this seat's deliverable, a planned brief) | 2026-12-12 | commit `204c0454b029` at 06:12:04Z, `docs/next_rows/G-c14-held-breakthrough-count.md` (25 lines at squash) | tool | LANDED sha, stat, no-READY-line finding |
| S4 | tool: HEAD feed-consumption commit (deletes the subject file, files 7 planned briefs) | 2026-12-12 | commit `406e28280acd` at 06:53:20Z | tool | E7; F4 consumption form of squash verification |
| S5 | tool: same-seat prior wave audit (wave33, fill11) — tiered clocks, 124-130 s band, notes_of() precedent | 2026-12-12 | commit `cd7eb12` (one-line: `cd7eb12` in log), `studies/git7-wave33-landing-1212.md:111-141` | tool | Form precedent; F2/F5 baselines |
| S6 | tool: wave35 landing audit (git12) — two-clock method, 188-245 s predecessor band, recursion legs | 2026-12-12 | commit `eea772fd2bc4`, `studies/git12-wave35-landing-1212.md:160-221` | tool | Method for F2/cohort table; ranked-winner precedent |
| S7 | tool: lander wave batching study — batching rule and clock shift | 2026-12-10 | commit `0cbf4e2`, `studies/lander-wave-batching-1210.md` | tool | F2/F5 reading |
| S8 | tool: landing gate (`decide()`: newest READY, SEEN in window, no later FIX, sha prefix-match) | 2026-12-09 | commit `2bc5454`, `superleader/land_gate.py:110-159` | tool | Required proof set the lander mirrors; legs graded NIC above |
| S9 | tool: dating spec | 2026-12-10 | commit `1a4a4c6`, `tools/study_freshness_check.py:2-30` | tool | Freshness thresholds in CHECK below |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S6 dated 2026-12-12;
S7/S9 2026-12-10; S8 2026-12-09).

Foundational (not counted above): interval arithmetic over named instants
(stdlib `datetime`); a rank preserved on two clocks proves queue order, not
causation — definitions, any age.

## Risks and limits

- Tier B dependence: all LANDED instants, the 2026-12-12T06:23:03Z probe, the
  wave span bound and the cohort membership come from the fill23b brief; the
  board itself is not in this clone. If a board export contradicts a brief
  second, the Tier A replay above stands and only the lag column and
  ranks-by-LANDED change.
- READY/SEEN/FIX/404 unknowns are structural here (no board fetch;
  `notes_of()` drops `at`; subject file carries no READY line), not evidence
  of absence on the board. "No FIX stated" is a brief/clone negative, and
  board first-try stays unknown (F3).
- HEAD-blob identity fails by design for this subject (F4/E7): the file was
  consumed by the feed at 06:53:20Z. Any future checker re-running a
  HEAD-identity test on this path gets a false mismatch; use the named
  deletion commit instead.
- Scope: timing/attribution audit only; it does not judge the subject
  brief's content (the C14 rule rewording it plans is a later row's work).
- Freeze: everything above is measured at HEAD `406e28280acd`
  (2026-12-12T06:53:20Z). Later board notes or commits are not evidence here.

## Row handoff note

- Prior work reused: subject commit `204c0454b029` (2026-12-12), its
  consumption commit `406e28280acd` (2026-12-12), prior wave audits
  `studies/git7-wave33-landing-1212.md` (2026-12-12) and
  `studies/git12-wave35-landing-1212.md` (2026-12-12), gate
  `superleader/land_gate.py` (2026-12-09).
- Gap researched: git7's chain + rank in the 2026-12-12T06:09:55Z-
  06:20:17Z git/board wave — 5/23 allocated on both clocks, squash->flip
  398 s (cohort 274-493 s, median 368 s), consumption-verified planned
  brief, READY/FIX legs bounded-unknown.
- First executable step (follow-up): ranked item 1 — trigger refill filing
  on the squash commit in the lander pass, removing the full 676 s
  squash->refill span (398 s flip lag + 261 s probe leg + 17 s filing pass).
- Only file changed: `studies/git7-wave37-landing-1212.md` (new). The
  pre-existing `opencode.json` harness modification is not this row's and is
  excluded from the commit.

## FILES

studies/git7-wave37-landing-1212.md (new, this file only)

## CHECK

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave37-landing-1212.md` (must print >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git7-wave37-landing-1212.md` (exit 0, no STALE line)
CHECK (replay): `git show -s --format='%H %s' 204c0454b029` + allocated git span 2026-12-12T06:09:55Z-06:15:43Z (23 commits, lags 274-493 s)
CHECK (suite): `python3 -m pytest -q`

## Row note (for row t_2612120623205ff4ab)

- Stand-down (done-when 0): checked 2026-12-12 on base `406e28280acd` — target
  file absent in `studies/`; `git log --all -- studies/git7-wave37-landing-1212.md`
  empty; brief CHECK ran red first (grep exit 2).
- Chain: id-filed 2026-12-12T05:52:58Z (D) -> READY unknown in-clone (no READY
  line in subject file, bounded filed<squash) -> squash `204c0454b029`
  2026-12-12T06:12:04Z (G, 1146 s after id) -> board flip 2026-12-12T06:18:42Z
  (B, lag 398 s) -> probe OPEN=0 2026-12-12T06:23:03Z (B) -> this refill row
  2026-12-12T06:23:20Z (D) -> subject consumed by feed `406e28280acd`
  2026-12-12T06:53:20Z (G).
- First-try: no second landing and no stated FIX in-clone/brief (single grep
  hit for the row); board first-try stays unknown (F3).
- Squash equivalence: verified in consumption form (subject + 1-file/25-
  insertion stat + blob md5 `316b831dfae14e43e5e1500717dc4d98` at squash +
  named deletion commit at HEAD); cohort subjects 23/23 (F4).
- Winner: trigger refill filing on the squash commit in the lander pass
  (ranked lesson 1) — removes the full 676 s squash->refill span (398 s flip
  lag + 261 s probe leg + 17 s filing pass, F6); baseline to beat next wave:
  flip->refill 278 s, squash->refill 676 s for git7 (F6).
- CHECK outputs (checker sub-agent run, 2026-12-12; grep re-measured after
  this note was written into the file): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave37-landing-1212.md` -> 89,
  exit 0; freshness -> `dated=13 oldest=2026-12-09 reference=2026-12-12`,
  exit 0, no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped,
  309 xfailed, exit 0 (last line: `5069 passed, 4 skipped, 309 xfailed in
  118.45s (0:01:58)`); adversarial spot-checks (204c0454b029 subject/time/
  stat, blob md5, single grep hit, HEAD deletion) all match this file.

## READY line

READY burst/t_2612120623205ff4ab 2696ebfc69f10fefe01c02a2b585c012b5352e77
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the predecessor precedent.)
