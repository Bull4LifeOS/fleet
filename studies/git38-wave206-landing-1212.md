# git38 wave206 landing: subject row t_26121213480481fd88 flipped 17:14:37Z — 204 s after its 17:11:13Z squash, 11th of 17 allocated flips in a band that FALLS 244 s → 184 s (−60 s, the steepest fall yet measured on this seat) while 98.35% of the row's 3h26m33s was cohort wait before the squash

Slug: `studies/git38-wave206-landing-1212.md` · Study date: 2026-12-12 · Seat: git38 ·
Subject row: `t_26121213480481fd88` (git38, `SL-GOAL study git38-wave186-landing-1212`
[fill18]; board done 2026-12-12T17:14:37Z per this row's brief) · This row:
`t_2612121722200ca197` (git38, SL-GOAL study git38-wave206-landing-1212 [fill17]).

FILES: studies/git38-wave206-landing-1212.md (new; this file only)

Freeze times, each stated on the line that uses it (never smoothed):

- **Brief-relayed (B), this row's fill17 brief (row `t_2612121722200ca197`)**:
  flip window 2026-12-12T17:14:03Z-17:14:53Z for 19 git rows zeroing the seventeen
  seats; leader probe 2026-12-12T17:21:00Z OPEN=0 for each of the 17; subject done
  2026-12-12T17:14:37Z; intent "Restores open >=50 and every-seat >=1"; scoped landed
  >=901 (cycle206); 1 READY row still awaits verdict (git1); 7 BURST rows claimed
  brief-404 (mirrors arrived 2026-12-12T17:15:29-33Z, recovery pending); 7 HELP7-released
  rows sit todo unclaimed (pickup pending ~3 h) — the last three are evidence only.
- **Git-measured (G), this session in this worktree at HEAD
  `030eacfa6baa5e4884bae707c080c9df1c6fc391`** (committer 2026-12-12T18:11:18Z): 19
  squashes 2026-12-12T17:09:59Z-17:11:49Z (110 s), the subject squash
  `7fc277404132bf39b8e1654d94aa6289cbce62a1` at 2026-12-12T17:11:13Z, git1's READY row
  squash at 2026-12-12T17:25:33Z, a second fill18 batch squashed 17:25:48Z-17:40:51Z, and
  branch ref `burst/t_26121213480481fd88` absent from `git for-each-ref refs/heads/burst/`
  (10 refs, none matching).
- **Derived from row ids (D)**: the first 12 digits after `t_` as YYMMDDHHMMSS UTC —
  subject filed 2026-12-12T13:48:04Z; this row filed 2026-12-12T17:22:20Z.
- **Wall-clock freeze of this study**: 2026-12-12T18:39:30Z UTC (`date -u`, measured this
  session). The board is not in this clone, so no board clock is recomputed here.

Stand-down (Done-when 0): `studies/git38-wave206-landing-1212.md` was absent at build
start — `ls studies/ | grep -c wave206` returned 0 (exit 1), `git log --all --
'studies/*wave206*'` was empty, the history of this exact path has 0 commits, and a
worktree grep for `wave206` over studies/ returned 0 files — so no sibling row landed
this slug first and nothing is stood down. A grep of the whole worktree for the subject
row id returned exactly two hits: the carrier `studies/git38-wave186-landing-1212.md`
(names this row id as its own study row) and `studies/git32-wave186-landing-1212.md`
(names it in a branch-list context line for that earlier wave. No file owns the subject
row's landing audit but this one.

## STUDY note (5 parts, written before this file's first edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path is absent in
this checkout (measured 2026-12-12: `tools/` holds `study_freshness_check.py` only —
no `test_study_door.py`), so per in-tree precedent
(`studies/git38-wave186-landing-1212.md:42-48`) the note ships inside the deliverable.
It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_26121213480481fd88` (done 2026-12-12T17:14:37Z
  per the fill17 brief) end to end on labelled clocks: its note chain (claim/SEEN →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try or FIX-rounds,
  brief-404/mirror lag if any, its position in the 17:14:03Z-17:14:53Z flip wave, the
  brief's open items cited at my freeze, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Verify the landed sha myself; never invent a number.
- **BEST:** Extend, do not rebuild. The carrier `studies/git38-wave186-landing-1212.md`
  (commit `7fc2774`, 2026-12-12) already fixes the seat's audit habit and its own subject
  row; `studies/git7-wave196-landing-1212.md` adds the READY-second relay and the
  tree-not-sha test; `studies/git35-wave175-landing-1212.md` names the
  squash-window/dual-clock standard. What no prior file holds: this wave's offsets fall
  244 s → 184 s — a −60 s span difference, the steepest yet measured on this seat
  (carrier −34 s, carrier-carrier −3 s, wave38 −102 s per the carrier's own citation) —
  and the fall is not monotone (two +1 s rises), so the band's LEVEL is set by the span
  difference while each row's offset is its accumulated flip-gap minus squash-gap. That
  contrast, on one seat across three waves, is the gap this file owns.
- **DATA (all measured 2026-12-12 in this clone unless labelled B):** subject squash
  `7fc277404132bf39b8e1654d94aa6289cbce62a1`, author and committer both the lander's bot
  identity, 2026-12-12T17:11:13Z, parent `e86303ccbc78cc1ab3338ac7dfc77c3d91c2aa46`
  (git8's SL-C squash, 17:11:04Z), tree `c77b1d52addf01da4150251aaa54e8d4fa1d24e9`,
  +372/−0 in 1 file (`studies/git38-wave186-landing-1212.md`), ancestor of HEAD
  `030eacf`. 19 squashes in 2026-12-12T17:09:59Z-17:11:49Z (110 s), of which 17 are the
  allocated seats and 2 (git5, git29) carry no flip stamp in this brief. Brief (B):
  subject done 17:14:37Z, window, probe, scoped landed, git1 READY row, BURST mirror-404
  and HELP7-release notes above. Claim/SEEN/READY instants, any FIX text and any
  brief-404 leg for this row are absent from this clone and stay named absences.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash in git (resolve,
  parent, tree, stat, ancestry, bot identity, branch-ref absence); (3) map all 19 segment
  squashes to seats, row ids and brief flip stamps; (4) recompute every leg with stdlib
  `datetime` per row, never pooled; (5) group the 19 rows by filing cohort and show the
  filing→squash differences are cohort age; (6) re-verify the carrier's own recorded CHECK
  and freshness numbers rather than quoting them; (7) checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite, and its output is recorded below.
- **DONE-10/10:** one new file `studies/git38-wave206-landing-1212.md`; evidence table
  carrying row ids, timestamps, the LANDED sha and a provenance tier per cell;
  READY→LANDED reported as a bracket with a measured floor (204 s) and ceiling
  (12393 s), never a fabricated instant; first-try and mirror-lag verdicts stated as far
  as evidence reaches; >=5 dated in-threshold sources (freshness exit 0); ranked
  conclusion with the winner first; `git status` shows only this studies file added by
  this row (the pre-existing `opencode.json` edit is not touched and not committed, per
  landed precedent); full suite green with its pass count on the RESULT line.

## Question

Seat git38's row `t_26121213480481fd88` — the one that carried the wave186 landing study
— was flipped done at 2026-12-12T17:14:37Z, 383 s before the leader probe that read
OPEN=0 for the seat, and this row was filed 463 s after that flip. The brief relays the
flip window and the probe but no READY second and no READY sha. Which legs are
repo-provable, why is this row's squash→flip 204 s when its own carrier audited a 195 s
tail for the same seat one cohort earlier, where did the row's 3h26m33s go, was the
landing first-try, and what is the one fleet rule this single row supports?

Answer the stamps force: the content commit is the lander's squash at 17:11:13Z and its
squash→flip leg is 204 s, one point in a 60 s falling band (244 s → 184 s) produced by a
−60 s span difference (F1, F2); 12189 s of the row's 12393 s total is filing→squash
cohort wait, 98.35% and invisible unless stamped (F3); nine filing cohorts were squashed
inside one 110 s batch, and the fill18 cohort itself was split across two batches 839 s
apart, so those waits are cohort age, not seat work (F4); first-try-in-evidence with one
squash per row id and no FIX named (F5); and READY→LANDED is a 204-12393 s bracket whose
width is the carrier's own gap, closable only by relaying the READY second (F6).

## Evidence boundary (read before the tables)

- **Git-measured (G)** — read from commit objects in this clone, 2026-12-12: the subject
  squash (`git show -s`, `--stat`, `rev-parse`, `merge-base`), the 19-row squash segment
  (`git log --date=iso-strict-local`, all refs), the branch-ref absence, the
  single-commit row history, the second fill18 batch and git1's READY-row squash.
- **Brief-relayed (B)** — the fill17 brief (row `t_2612121722200ca197`): subject done
  17:14:37Z, the 17:14:03Z-17:14:53Z window for 19 rows, probe 17:21:00Z OPEN=0 each of
  the 17 seats, scoped landed >=901 (cycle206), git1's READY row awaiting verdict, 7
  BURST brief-404 rows (mirrors 17:15:29-33Z, recovery pending), 7 HELP7-released todo
  rows (pickup ~3 h). The flip stamps are quoted, never recomputed.
- **Derived from row ids (D)** — first 12 digits after `t_` as YYMMDDHHMMSS UTC:
  subject filed 13:48:04Z, this row filed 17:22:20Z. Labelled wherever used; no finding
  rests on one alone.
- **Gate-coded (G-code)** — `superleader/land_gate.py:110-165` `decide()`: the newest
  READY decides, a SEEN note must sit before it, no FIX may follow it, and the READY's sha
  must match the branch head. `burst/supervisor.py:102-107` `notes_of` keeps `by` and the
  note text and drops `at`, which is why note instants live in briefs and not in git. So
  SEEN and READY notes existed before the squash for this row; their instants are B/NIC.
- **Absent (named, never filled)** — the claim instant, the SEEN and READY note instants,
  any FIX note text, any brief-404/mirror leg for this row, git5's and git29's flip
  stamps, and git1's flip stamp (its row is not in this allocation). Each absence bounds
  a named claim; none is read as a zero.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_26121213480481fd88` filed (id-stamped) | 13:48:04Z | 0 (origin) | D: row id |
| E2 | Claim instant | absent | 13:48:04Z <= claim <= 17:11:13Z | NIC, bounded by E1/E4 |
| E3 | SEEN + READY notes for this row (gate-coded to exist, instants not in clone); READY note text preserved inside the landed artifact: branch `burst/t_26121213480481fd88`, first-add sha `369a1cecc7b9da77515cbc93965dc47f558f013f`, `by` the seat git38 (squash message) | absent (text G) | claim <= SEEN <= READY <= squash; READY→LANDED floored at E4→E5 (204 s) | G-code + G (carrier READY section, lines 358-365) |
| E4 | Squash `7fc277404132bf39b8e1654d94aa6289cbce62a1` on main: subject names seat git38 + subject row, author and committer both the lander's bot identity, parent `e86303c` (git8's SL-C squash, 17:11:04Z), +372/−0 in 1 file (`studies/git38-wave186-landing-1212.md`), tree `c77b1d5`, ancestor of HEAD `030eacf` | 17:11:13Z | 12189 s after E1 | G: `git show -s/--stat`, `rev-parse`, `merge-base` |
| E5 | Board LANDED flip for the subject row (brief done time), sha `7fc2774` | 17:14:37Z | 204 s after E4; 12393 s after E1 | B: fill17 brief allocation (git38) + G for the sha |
| E6 | Leader probe freeze: OPEN=0 for git38 (and each of the 17 seats) | 17:21:00Z | 383 s after E5; 587 s after E4 | B: fill17 brief intent |
| E7 | This refill row `t_2612121722200ca197` filed (the seat's replacement work) | 17:22:20Z | 463 s after E5; 80 s after E6 | D: row id |
| E8 | Repo freeze in this worktree: HEAD `030eacfa6baa5e4884bae707c080c9df1c6fc391`, committer 18:11:18Z, wall clock 18:39:30Z | 18:11:18Z | 3401 s after E5 | G: `git log -1` / `date -u` |
| E9 | Branch ref `burst/t_26121213480481fd88` absent from `refs/heads/burst/` (10 refs, none matching); `git log --all --grep t_26121213480481fd88` returns exactly 1 commit (E4) | measured 2026-12-12 | — | G: `for-each-ref`, `log --grep` |
| E10 | Carrier's own recorded checks re-measured on the committed file, not quoted: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` → 48; freshness → `dated=15 oldest=2026-12-09 reference=2026-12-12`, exit 0 | 2026-12-12 | one cohort earlier | G: re-run this session |
| E11 | Second fill18 batch (same filing cohort as the subject, split by the lander): git50 squash 17:25:48Z, git14 17:25:59Z, git2 17:26:16Z, git47 17:40:13Z, git41 17:40:31Z, git4 17:40:51Z — all filed 13:47:45Z-13:48:13Z | 17:25:48Z-17:40:51Z | +875 s to +1778 s after E4 | G: `git log` |
| E12 | Brief's open item resolved by reading, not waiting: git1's READY row `t_26121215153649f807` (filed 15:15:36Z, D) had already squashed at 17:25:33Z before this study's freeze; its flip stamp is not in the brief and stays NIC | 17:25:33Z | +860 s after E4 | G: `git log --grep git1` + D |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed → squash 12189 s = 3h23m09s (E1 → E4) — 98.35% of the total.
- squash → board LANDED note 204 s = 3m24s (E4 → E5) — 1.65% of the total.
- **filed → board LANDED 12393 s = 3h26m33s** (E1 → E5).
- squash → probe 587 s (E4 → E6); LANDED note → probe 383 s (E5 → E6); LANDED note →
  this row's filing 463 s (E5 → E7); probe → this row's filing 80 s (E6 → E7).
- **READY → LANDED is a bracket, not a point: [204 s, 12393 s].** Floor: the gate lands
  on a READY that precedes the squash (G-code), so READY ≤ squash and READY→LANDED ≥
  204 s. Ceiling: READY ≥ filing, so READY→LANDED ≤ 12393 s. Both ends are measured here;
  nothing between them is.
- Composition of the 12393 s: 12189/12393 = 98.35% pre-squash cohort wait, 204/12393 =
  1.65% squash→note. The lander's note flush, not the seat, owns the measured tail.

## Wave position — 19 segment squashes, 17 allocated flips, 2 NIC brackets

All squash instants G (git replay, 2026-12-12); all flip instants B (fill17 brief, tier B);
gaps and offsets D. Squash order and flip order are identical for the 17 allocated rows,
so position is stated against both denominators ("of 19 segment commits" and "of 17
allocated flips") because the 19th- and 6th-position squashes, git5's row and git29's
row, are not in this allocation and their flip stamps are not in the brief.

| Segment pos (of 19) | Seat | Row id | Filed (D) | Squash (G) | Flip pos (of 17) | Flip (B) | Offset (D) |
|---|---|---|---|---|---|---|---|
| 1 | git33 | `t_26121211492061c97c` | 11:49:20Z | 17:09:59Z | 1 | 17:14:03Z | 244 |
| 2 | git5 | `t_261212134748fec553` | 13:47:48Z | 17:10:24Z | not allocated | not in brief | NIC: (220, 224) if order holds, (220, 228) window-wide |
| 3 | git35 | `t_2612121348030674f4` | 13:48:03Z | 17:10:29Z | 2 | 17:14:09Z | 220 |
| 4 | git44 | `t_261212134809811a4d` | 13:48:09Z | 17:10:35Z | 3 | 17:14:11Z | 216 |
| 5 | git23 | `t_261212134754430ac3` | 13:47:54Z | 17:10:39Z | 4 | 17:14:14Z | 215 |
| 6 | git29 | `t_26121213475988846a` | 13:47:59Z | 17:10:43Z | not allocated | not in brief | NIC: (212, 218) if order holds, (201, 209) window-wide |
| 7 | git39 | `t_261212143700247367` | 14:37:00Z | 17:10:46Z | 5 | 17:14:22Z | 216 |
| 8 | git17 | `t_261212134753e60e5b` | 13:47:53Z | 17:10:49Z | 6 | 17:14:24Z | 215 |
| 9 | git31 | `t_261212143655ccb723` | 14:36:55Z | 17:10:53Z | 7 | 17:14:26Z | 213 |
| 10 | git42 | `t_26121212021652ea93` | 12:02:16Z | 17:10:58Z | 8 | 17:14:29Z | 211 |
| 11 | git37 | `t_2612121436589b1ec2` | 14:36:58Z | 17:11:02Z | 9 | 17:14:31Z | 209 |
| 12 | git8 | `t_261212164545bc773b` | 16:45:45Z | 17:11:04Z | 10 | 17:14:34Z | 210 |
| **13** | **git38 (subject)** | **`t_26121213480481fd88`** | **13:48:04Z** | **17:11:13Z** | **11** | **17:14:37Z** | **204** |
| 14 | git26 | `t_261212134758802d6c` | 13:47:58Z | 17:11:21Z | 12 | 17:14:40Z | 199 |
| 15 | git18 | `t_261212143651e48897` | 14:36:51Z | 17:11:25Z | 13 | 17:14:42Z | 197 |
| 16 | git7 | `t_261212154802e21ad1` | 15:48:02Z | 17:11:31Z | 14 | 17:14:45Z | 194 |
| 17 | git10 | `t_261212145058f672bb` | 14:50:58Z | 17:11:39Z | 15 | 17:14:48Z | 189 |
| 18 | git24 | `t_261212113807aab684` | 11:38:07Z | 17:11:44Z | 16 | 17:14:50Z | 186 |
| 19 | git9 | `t_261212170043567d03` | 17:00:43Z | 17:11:49Z | 17 | 17:14:53Z | 184 |

Band and cadence (D, 2026-12-12):

- Offset band over the 17 allocated flips: min 184 s, max 244 s, pooled median 210 s,
  mean 207.18 s. 14 steps fall, 2 rise by 1 s each (git23 → git39 and git37 → git8), 0
  hold. The band's total fall is exactly 60 s, equal to the span difference.
- **Span difference = 50 s − 110 s = −60 s**, so the flip wave compressed a 110 s squash
  spread into 50 s and the offsets fall 244 s → 184 s across the 17 positions.
- Squash spread: 19 squashes span 110 s (17:09:59Z-17:11:49Z), gaps min 2 s, median 5 s,
  max 25 s, mean 6.11 s. The 25 s max is the git33 → git5 head gap, which carries git5's
  unallocated squash and inflates position 1.
- Flip spread: 17 flips span 50 s (17:14:03Z-17:14:53Z), gaps min 2 s, median 3 s, max
  8 s, mean 3.13 s.
- Per-row step, stated so the band is not read as a law: each step equals the row's flip
  gap minus its squash gap, so the two +1 s rises are rows whose flip gap exceeded their
  squash gap, not a reversal of the wave.
- Median error, stated so no one quotes a pooled median blind: position 1 (git33, 244 s)
  is overstated by +34 s, position 17 (git9, 184 s) understated by −26 s, and the subject
  (position 11, 204 s) understated by −6 s.

## Filing cohorts — why the pre-squash leg differs between seats

Nineteen filing instants (D) collapse into nine groups, and all nineteen were squashed
inside the one 110 s window, so a seat's filing→squash wait is its cohort's age at batch
time:

| Cohort (filed, D) | Seats | filing→squash (D) | Reading |
|---|---|---|---|
| 11:38:07Z | git24 | 20017 s (5h33m37s) | fill16 cohort, the oldest in the wave |
| 11:49:20Z | git33 | 19239 s (5h20m39s) | fill23 cohort |
| 12:02:16Z | git42 | 18522 s (5h08m42s) | fill8 cohort |
| 13:47:48Z-13:48:09Z | git5, git17, git23, git26, git29, git35, **git38 (subject)**, git44 | 12146-12203 s (3h22m26s-3h23m23s) | fill18 cohort, the wave's largest |
| 14:36:51Z-14:37:00Z | git18, git31, git37, git39 | 9226-9274 s (2h33m46s-2h34m34s) | fill12 cohort |
| 14:50:58Z | git10 | 8441 s (2h20m41s) | fill4 cohort |
| 15:48:02Z | git7 | 5009 s (1h23m29s) | fill1b cohort |
| 16:45:45Z | git8 | 1519 s (25m19s) | SL-C rule row (C-restart-midturn), not a study |
| 17:00:43Z | git9 | 666 s (11m06s) | SL-A rule row (A-c12), not a study |

The spread between cohorts (666 s for git9 against 20017 s for git24, a 19351 s
difference) is entirely cohort age: every row in the table was squashed within 110 s of
every other. Inside the fill18 cohort the spread is 57 s (12146-12203 s) and tracks the
intra-batch squash order. The subject's 12189 s wait ranks 5th longest of the 19 rows and
is fully explained by its cohort's age; it says nothing about the seat.

## Findings

**F1 — The landed content is the lander's squash, and its subject is the seat's own prior
landing study.** `7fc2774` carries the lander's bot identity as both author and committer,
its message names seat git38 + subject row, it adds exactly
`studies/git38-wave186-landing-1212.md` (+372/−0, 1 file), its parent is git8's SL-C
squash `e86303c` from the same batch, and it is an ancestor of HEAD (E4, E9). The carrier
is itself a landing audit, so this study is the third link in a measured chain:
`t_2612121034311f68ce` (fill38, squash `e56a9ed` 11:24:57Z, flip 11:27:27Z, per the
carrier's own re-verified table) → `t_261212113816b96d15` (fill16, squash `2a0621a`
13:41:11Z, flip 13:44:26Z) → `t_26121213480481fd88` (fill18, squash `7fc2774` 17:11:13Z,
flip 17:14:37Z, E4/E5) → `t_2612121722200ca197` (this row). Byte-level equivalence to
the agent branch is unverifiable here because the branch ref is gone (E9): claim
content-level equivalence, never sha identity. The one preserved content-level check is
the carrier's own READY section, which names branch `burst/t_26121213480481fd88` and
first-add sha `369a1ce`; the lander squashed that branch into `7fc2774` (E3, E4).

**F2 — The 204 s tail is lander cadence at a −60 s span difference, and this wave's band
falls further than any prior one measured on this seat.** The flip wave ran 50 s against a
110 s squash spread, so offsets fall 244 s → 184 s by position, with the subject at 204 s
(flip position 11). The pooled median (210 s) overstates position 1 by 34 s and
understates position 17 by 26 s, so quoting it alone misstates both ends of this wave
worse than the carrier's wave did (its −34 s band: median 202.5 s misstating the ends by
21.5 s and 12.5 s). The band is falling but not monotone — two +1 s rises at git23 →
git39 and git37 → git8, each a row whose flip gap exceeded its squash gap — so the rule
is: the span difference sets the band's level, the accumulated gap differences set each
row's offset, and a median quoted for a falling band misstates both ends.

**F3 — 98.35% of the row's time was pre-squash cohort wait and is invisible unless
stamped.** filed → squash is 12189 s (3h23m09s) against a 204 s squash→flip; the flip is
1.65% of the total. A report that quotes only "READY→LANDED ~204 s" or only the flip time
states 1.65% of the row's life and hides the wait that dominates it.

**F4 — The nine cohorts prove the pre-squash differences are cohort age, not seat work,
and one cohort can be split across two lander batches.** Rows filed 11:38Z waited 20017 s
while rows filed 17:00Z waited 666 s, and all 19 were squashed within 110 s; the 19351 s
spread between those two totals is cohort age. No seat in this wave can be ranked slow
from its filing→LANDED total, because the totals are ordered by filing cohort, not by any
seat property. The fill18 cohort makes the point twice: six more fill18 rows (git50,
git14, git2, git47, git41, git4), filed inside the same 13:47:45Z-13:48:13Z band as the
subject, were squashed in a second batch 875-1778 s later (E11), so even
"one wave = one cohort" is false — a wave is a lander batch.

**F5 — The wave is cross-family and order-preserving: 17 SL-GOAL studies plus one SL-C
rule row (git8, C-restart-midturn) and one SL-A rule row (git9, A-c12) in one squash
segment.** For all 17 allocated rows the flip order equals the squash order exactly, so a
seat's flip position is its squash position; the two unallocated squashes (git5, git29)
would sit inside that order and their offsets are bounded (NIC brackets in the wave
table), never guessed. A brief that lists "19 rows" with 17 stamps is auditable only
because the order identity lets the two gaps be bracketed rather than invented.

**F6 — READY→LANDED is a 204-12393 s bracket, and the relayed READY second is what closes
it.** The floor is measured (squash→flip 204 s, because the gate lands on a READY that
precedes the squash) and the ceiling is measured (filed→flip 12393 s). The width, 12189 s,
is exactly the pre-squash wait F3 names. `studies/git7-wave196-landing-1212.md` shows the
fix already exists in this fleet: a brief that relays the READY second and sha turned the
same leg into a 434 s point value. No instant between 17:11:13Z and 17:14:37Z is claimed
here.

**F7 — First-try-in-evidence, not first-try-proven.** `git log --all --grep` for the
subject row id returns exactly one commit (E9), the carrier carries one READY section and
no FIX text, the gate landed the row on its newest READY with a SEEN before it and no FIX
after it (G-code), the brief names no FIX round for git38, and git38 is not among the
brief's blocked or awaiting rows. A hub FIX note posted before the READY, or a
brief-404/mirror leg for this row, is not excludable from this clone, so the honest
verdict is "no FIX named and none blocking", not "no FIX ever".

**F8 — The brief's uncertainty was resolved by git, not by waiting.** The brief listed
git1's READY row as still awaiting verdict; git1's row had already squashed at 17:25:33Z
before this study's freeze (E12), so at freeze the item is "landed content, flip stamp
NIC", not "awaiting verdict". Reading the repo turned an open question into one measured
answer and one named absence, and left the BURST mirror-404 recovery and the HELP7
pickups as what they are: pending items with relayed evidence, not guesses.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket instead of a vague one), **C2**
replayability (a second reader derives the same numbers from labelled clocks), **C3**
cost (5 = a habit the fleet already has), **C4** no invented data (brackets where clocks
miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus squash span) before any commit→flip offset, and grade a tail as (band level, position) — never compare one row's 204 s to another row's 195 s as seat speed.** This wave is −60 s → falling 244 s → 184 s, median 210 s misstating both ends by 34 s and 26 s; the same seat's prior row was −34 s → falling 224 s → 190 s, median 202.5 s misstating the ends by 21.5 s and 12.5 s. The level comes from the span difference, each row's offset from its accumulated flip-gap minus squash-gap. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Stamp three clocks per row — filed, squash, flip — and report the pre-squash leg, because it is 98.35% here (12189 s of 12393 s) and is the only part a flip-time report hides.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay the READY second and sha on every fill brief: it turns READY→LANDED from this row's 204-12393 s bracket into a point value, as `studies/git7-wave196-landing-1212.md` already proved (434 s).** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Never rank seats by filing→LANDED inside one wave: group by filing cohort first.** The 19351 s spread between the 17:00Z and 11:38Z cohorts is cohort age, since all 19 rows squashed within 110 s — and one cohort (fill18) was itself split across two batches 839 s apart, so a wave is a lander batch, never a cohort. | 5 | 4 | 5 | 5 | **19** |
| 5 | **Resolve a brief's open items by reading the repo at freeze before citing them; bracket what stays unreadable.** git1's "READY row awaiting verdict" had already squashed at 17:25:33Z at freeze (E12); git5's and git29's offsets stay NIC brackets (F5); the BURST and HELP7 pendings are cited as relayed evidence, never as guesses. | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 decides whether any
pooled offset means anything for this wave, and rule 2's report format only lands once
that is settled).** DO THIS FIRST: the next landing-wave report quotes the flip-minus-
squash span difference (−60 s here, −34 s for the carrier wave, −102 s per the wave38
study) before any offset, because at −60 s the offsets fall 244 s → 184 s and a pooled
median of 210 s misstates both ends by more than 26 s, while a median is nearly harmless
at −3 s. Rule 2 lands next: stamp filed / squash / flip as three legs so the 98.35%
pre-squash wait is visible. Rule 3 is the ask that shrinks every future bracket: relay
the READY second and sha. Rule 4 stops cohort age being read as seat speed, and rule 5
keeps every unreadable number a named bracket instead of a guess.

## What would refute

- A hub note for `t_26121213480481fd88` with claim/SEEN/READY outside
  [2026-12-12T13:48:04Z, 2026-12-12T17:11:13Z] refutes E2/E3 as brackets.
- A subject flip instant other than 2026-12-12T17:14:37Z refutes E5 and the 204 s leg; the
  brief pins it and the falling band corroborates its shape.
- A re-measured span difference other than −60 s (recomputed from the 19 squashes and 17
  flips) refutes F2's "falling, steepest yet" reading.
- A board FIX note for the subject row, a second squash carrying its row id, or a
  brief-404/mirror leg for this row refutes F7's first-try-in-evidence verdict (E9's
  single-commit count is the evidence it rests on).
- A relayed READY instant inside [17:11:13Z, 17:14:37Z] for this row collapses F6's
  bracket to a point value (as fill1 did); a READY instant before 17:11:13Z would shrink
  the floor below 204 s and refute the "floor = squash→flip" rule.
- A git commit between 2026-12-12T17:09:59Z and 17:11:49Z outside the 19 rows listed (or
  a 20th study or rule squash) would refute the segment-cohort reading in F4 and the wave
  table.
- A tree differing between `7fc2774` and any preserved agent-branch commit for this row
  would refute F1's content-equivalence claim.
- A flip stamp for git5 or git29 outside the NIC brackets refutes F5's order-identity
  reading; a flip for git1's row after 2026-12-12T18:39:30Z refutes E12.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill17 brief (row `t_2612121722200ca197`): subject done 17:14:37Z, window 17:14:03Z-17:14:53Z for 19 rows / 17 seats, probe 17:21:00Z OPEN=0 each, scoped landed >=901 (cycle206), git1 READY row awaiting verdict, 7 BURST brief-404 rows (mirrors 17:15:29-33Z, recovery pending), 7 HELP7-released todo rows (~3 h) | 2026-12-12 | tool (60d) | E2/E5/E6 bounds; F2, F5, F7, F8 |
| S2 | git replay this session at HEAD `030eacf`: subject squash `7fc2774` (parent, tree, stat, bot identity, ancestry), 19-squash segment 17:09:59Z-17:11:49Z, burst-ref absence, single-commit row history, second fill18 batch 17:25:48Z-17:40:51Z, git1's 17:25:33Z squash | 2026-12-12 | tool (60d) | E3/E4/E9/E11/E12; F1, F2, F4, F5, F7, F8 |
| S3 | method: the landed carrier, this seat this row — `studies/git38-wave186-landing-1212.md` (commit `7fc2774`): its READY section (branch + first-add sha `369a1ce`), its brief CHECK (48) and freshness (dated=15), re-measured here | 2026-12-12 | method (2y) | E3, E10; F1, F6, F7 |
| S4 | method: the seat's own prior audit habit and stage table — `studies/git38-wave174-landing-1212.md` | 2026-12-12 | method (2y) | F1's chain; F2's prior-band numbers |
| S5 | method: the READY-second relay and tree-not-sha test — `studies/git7-wave196-landing-1212.md` (git7, fill1) | 2026-12-12 | method (2y) | F6's fix; rank 3 |
| S6 | method: squash-window / dual-clock standard — `studies/git35-wave175-landing-1212.md` (git35, fill23) | 2026-12-12 | method (2y) | wave-table form; F2 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-165` (`decide()`: newest READY, SEEN before it, no FIX after, READY names the branch head), tree date 2026-12-09 (commit `2bc5454`) | 2026-12-09 | tool (60d) | E3 existence bounds; F6, F7 |
| S8 | tool: board note shape — `burst/supervisor.py:102-107` (`notes_of` keeps `by` + note, drops `at`), tree date 2026-12-12 (commit `d5cdeba`) | 2026-12-12 | tool (60d) | why note instants live in briefs; E3 |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py`, tree date 2026-12-10 (commit `1a4a4c6`) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: READY-to-LANDED bounds, never a fabricated median — `studies/ready-to-landed-latency-1210.md` | 2026-12-10 | method (2y) | F6's bracket form |
| S11 | method: filing-to-claim latency snapshot discipline — `studies/filing-claim-latency-1210.md` | 2026-12-10 | method (2y) | E1/E4; F3, F4 |
| S12 | proven math (any age, not counted): stdlib `datetime` arithmetic and the tree-equivalence proof used above | 2026-12-12 | proven math | every D delta |

12 dated sources (>= 5 required), all inside the 60-day tool threshold at the 2026-12-12
reference date; no source is re-measured hub-side and no number above rests on an
invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git38-wave206-landing-1212.md` → `48` (exit 0; >= 5 required), measured on
  the committed file by the checker sub-agent.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git38-wave206-landing-1212.md` → `dated=16 oldest=2026-12-09
  reference=2026-12-12`, exit 0, no STALE line, measured on the committed file by the
  checker sub-agent.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`
  (exit 0), run three times this session — first at the first-add commit (108.44 s),
  then twice by the checker sub-agent on the final committed state (104.02 s and
  111.65 s) with identical counts — matching the carrier's own recorded run at its
  row (E10). The wall-clock duration varies run to run; the counts do not.
- Carrier re-verification (E10), this session: the carrier file's own recorded CHECK = 48
  and freshness `dated=15 oldest=2026-12-09 reference=2026-12-12` exit 0 both re-measure
  exactly.
- `git status --short` at freeze shows only the pre-existing `opencode.json`
  working-tree modification, read live: mtime 2026-12-12T18:32:05Z against this row's
  first edit at 18:39:30Z, so it predates the row and is left uncommitted per landed
  precedent (`studies/git7-wave196-landing-1212.md`,
  `studies/git29-wave175-landing-1212.md`).

## READY

READY: branch `burst/t_2612121722200ca197`; first-add sha
`04ea7505fc069abb9993bbb9690f56840b04d829` (the tip commit that adds only
`studies/git38-wave206-landing-1212.md`); this sha and the CHECK outputs were written
back in the commit that follows it. CHECK (checker sub-agent runs each on the final
committed state): brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on this file =
48 (>= 5 required); freshness `study_freshness_check.py` exit 0, no STALE line, every
dated source inside threshold; full suite `5093 passed, 4 skipped, 312
xfailed` (exit 0; three runs this session, identical counts).

## FILES

- studies/git38-wave206-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted per landed precedent
  (`studies/git7-wave196-landing-1212.md`, `studies/git29-wave175-landing-1212.md`).