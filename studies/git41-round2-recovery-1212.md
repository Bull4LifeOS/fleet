# git41 round-2 FIX recovery: FIX 2026-12-12T01:39:44Z -> READY 2026-12-12T02:01:27Z (cda2b5406d22) -> LANDED 2026-12-12T02:13:02Z (squash e6120e8)

Study date: 2026-12-12
Row: t_261212022438ed1223 (git41, SL-GOAL fill24 / cycle124 replacements)
Slug: studies/git41-round2-recovery-1212.md
Subject row: t_26121200484947d669 (git41, fill19 own-help-blocked-update study,
stand-down addendum on the landed git13 study; LANDED 2026-12-12T02:13:02Z)
Freeze times: brief wave 2026-12-12T02:12:49Z to 2026-12-12T02:13:47Z (25 flips);
leader probe 2026-12-12T02:24:04Z (OPEN=0 for git41); repo freeze HEAD
a6c08562fa2b committer 2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z.
At the brief freeze, 30 READY rows (READYs 2026-12-12T02:04Z to 2026-12-12T02:14Z,
including git5 round-2 READY 2026-12-12T02:14:30Z sha e61e76fe4fd2) still awaited
lander verdicts and 7 HELP-blocked rows stayed blocked — cited at that freeze only;
the count decays as verdicts land.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit (in-tree precedent
`studies/git12-zero-recovery-landing-1212.md:13-16`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly one
path, this file.

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git41's own round-2 recovery end to end — claim/SEEN (as far as
  evidence reaches) -> FIX -> re-READY -> squash -> board LANDED — measure each
  leg on labelled clocks, decide first-try vs FIX-rounds, verify the squash
  equivalence myself rather than trusting the lander's note text, and note the
  separate still-blocked git41 row without conflating the two row ids.
  Done-when: evidence table with row ids + timestamps + LANDED sha; >=5 dated
  sources inside thresholds; ranked conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-round2-recovery-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape from `studies/git43-refix-landing-1212.md`
  (labelled legs, missing instants named, never interpolated) and the two-clock
  discipline from `studies/git12-zero-recovery-landing-1212.md`, then measure only
  this row's new legs. Stand-down check first: target file absent before any edit
  (`ls studies/git41*` showed only `studies/git41-landing-recovery-recipe-1210.md`;
  repo grep for the slug returned 0 hits on 2026-12-12), so done-when 0 is not
  triggered.
- DATA: git-measured here on 2026-12-12 (`git show` / `git log --all` /
  `git cat-file` / `git ls-tree` in this worktree) plus hub note timestamps quoted
  from this row's brief allocation and labelled B. Row-id filings decode from the
  visible `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note clocks.
  No board DB/`.superleader/` export exists in this clone, so no hub clock is
  recomputed. `tools/test_study_door.py` does not exist on this base (`ls tools/`
  shows only `study_freshness_check.py`), so per the git12/git43 precedent this
  embedded note is the FIRST-GO record and the door is not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks with
  every interval recomputed by stdlib `datetime`; (3) squash-equivalence check
  (subject, stat, blob identity, absent READY object named); (4) separate
  blocked-row state; (5) >=5 dated sources; (6) ranked fleet lessons, first first;
  (7) checker sub-agent re-runs the brief CHECK, freshness and full suite.
- DONE-10/10: evidence table E1-E14 with timestamps; LANDED sha named and
  verified; FIX->READY / READY->LANDED / FIX->LANDED legs stated with clocks;
  first-try verdict answered (round-2, not first-try); separate blocked row
  `t_26121102222091a7de` accounted; >=5 dated sources; ranked conclusion;
  brief CHECK count, freshness exit 0 and full-suite last line recorded on the
  row note; committed diff shows only this file.

## Question

Subject row t_26121200484947d669 was filed 2026-12-12T00:48:49Z (D) as git41's
fill19 stand-down addendum to the landed git13 study
`studies/own-help-blocked-update-1210.md`. It went FIX at 2026-12-12T01:39:44Z (B),
re-READY at 2026-12-12T02:01:27Z with sha cda2b5406d22 (B), and LANDED at board
time 2026-12-12T02:13:02Z (B) inside the 25-flip wave, by squash e6120e8 (G).
By the probe at 2026-12-12T02:24:04Z (B) the git41 seat again read OPEN=0, while
git41's different HELP-blocked row t_26121102222091a7de stayed blocked. Which
legs are repo-provable, where did the recovery time actually go, and what must
the fleet do first so the next FIX recovers on the measured leg, not by luck?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit e6120e826a01c66d9982c3ec752798f12c27043f
  (subject names seat git41 + row t_26121200484947d669; committer
  2026-12-11T21:09:31-05:00 = 2026-12-12T02:09:31Z; 1 file, 94 insertions, parent
  f3dae454da97); the file blob at e6120e8 is byte-identical to HEAD
  (`2eb4e24d771e50034fcc87644340668ad49d9358` both, md5
  `b2d7500159f142f55ce534f18f6f5a0a` both); the landed addendum text at
  `studies/own-help-blocked-update-1210.md:330-422`; READY object cda2b5406d22 and
  competing commit c107be4 are absent (`git cat-file` fatal, re-measured 2026-12-12).
- **Brief-relayed (label B):** FIX 2026-12-12T01:39:44Z, READY 2026-12-12T02:01:27Z
  sha cda2b5406d22, board LANDED 2026-12-12T02:13:02Z, wave window and probe above,
  and the 30-READY / 7-HELP snapshot at freeze. Grep on 2026-12-12 over this clone
  for `01:39:44`, `02:01:27`, `02:13:02`, `cda2b5406d22` returns 0 hits: no board
  file here carries them, so they are quoted, never recomputed.
- **Decoded from row id (label D):** t_26121200484947d669 reads 2026-12-12T00:48:49Z
  and this row t_261212022438ed1223 reads 2026-12-12T02:24:38Z. Minting is hub-side,
  so D clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the subject row, the exact
  pre-FIX first-READY instant, and both branch objects (c107be4, cda2b5406d22).
  The round-1 chain is therefore bounded, not exact; the round-2 chain is exact
  on B clocks G-checked at its squash leg.

## Evidence table — subject-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Census freeze: 19 seats at zero open (fill19 filed against it) | 2026-12-12T00:47:00Z | 0 (freeze) | B: `studies/own-help-blocked-update-1210.md:356-359` |
| E2 | Subject row t_26121200484947d669 filed (id-stamped) | 2026-12-12T00:48:49Z | 109 s after E1 | D: row id |
| E3 | Competing commit c107be4, git41's own 146-line version, dropped in the rebase | 2026-12-12T01:01:09Z | 740 s after E2 | G-note: `studies/own-help-blocked-update-1210.md:338-340`; object absent in-clone |
| E4 | FIX note on subject row (main-conflict/rebase cohort ground) | 2026-12-12T01:39:44Z | 3055 s after E2; 2315 s after E3 | B: this row's brief allocation (git41); ground: `studies/git12-zero-recovery-landing-1212.md:176-179` |
| E5 | Re-READY note, sha cda2b5406d22 (round-2 READY answering the FIX) | 2026-12-12T02:01:27Z | 1303 s after E4 | B: this row's brief allocation (git41) |
| E6 | Squash commit e6120e826a01 on main: `SL-GOAL study own-help-blocked-update-1210 [fill19] (burst agent git41, row t_26121200484947d669)`, 1 file / 94 insertions | 2026-12-12T02:09:31Z | 484 s after E5; 2322 s after E4 | G: `git show`/`git log` e6120e8 this session |
| E7 | Board LANDED flip for the row (`LANDED … e6120e8` note per brief allocation) | 2026-12-12T02:13:02Z | 211 s after E6; 695 s after E5; 1998 s after E4 | B: this row's brief allocation (git41); 1998 s = 33.30 min (derived) |
| E8 | Wave position: wave 2026-12-12T02:12:49Z-02:13:47Z (25 flips, 58 s span, brief); git41 lands 13 s in (22.4%), 45 s before the end; 6th of the 24 listed allocation flips (25th flip unlisted, so not a mainland ordinal in 25) | 2026-12-12T02:13:02Z | — | B: brief intent + allocation list; position derived |
| E9 | Leader probe freeze: 24 seats OPEN=0, git41 among them | 2026-12-12T02:24:04Z | 662 s after E7 | B: this row's brief intent |
| E10 | This fill24 row t_261212022438ed1223 filed (id-stamped; the refill) | 2026-12-12T02:24:38Z | 696 s after E7; 34 s after E9 | D: this row id; deltas vs B clocks |

Derived legs (recomputed this round, stdlib `datetime`, 2026-12-12):

- Round 2 (the audited recovery): FIX->READY 1303 s (65.2% of FIX->LANDED);
  READY->squash 484 s; squash->board 211 s; READY->LANDED 695 s (READY->squash
  is 69.6% of it); FIX->LANDED 1998 s = 33.30 min.
- Whole row: filed->competing commit 740 s; filed->FIX 3055 s; filed->READY
  4358 s; filed->LANDED 5053 s = 84.22 min. LANDED->probe 662 s; probe->this row
  34 s; LANDED->this row 696 s.
- Sibling comparator (same brief, same round-2 shape): git14 FIX 2026-12-12T01:39:21Z
  -> READY 2026-12-12T02:00:02Z (1241 s) -> LANDED 2026-12-12T02:12:51Z (769 s);
  FIX->LANDED 2010 s. The two totals differ by 12 s (1998 s vs 2010 s) while the
  legs inside differ by 62 s and 74 s in opposite directions (n=2; a coincidence
  bound, not a rate).

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/own-help-blocked-update-1210.md`, 94 insertions, parent f3dae454da97);
  the diff appends the git41 addendum after the landed git13 text
  (`@@ -326,3 +326,97 @@`, winner text above untouched), re-measured 2026-12-12.
- Blob identity: `studies/own-help-blocked-update-1210.md` at e6120e8 and at HEAD
  a6c0856 are the same blob (`2eb4e24d771e50034fcc87644340668ad49d9358`; md5
  `b2d7500159f142f55ce534f18f6f5a0a`, 29839 bytes both). The change the board calls
  LANDED is byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object cda2b5406d22 is not in this clone (`git cat-file` fatal,
  re-measured 2026-12-12), so a READY-tree -> squash-tree diff cannot be run here;
  `LANDED.sha != READY.sha` is the normal squash case
  (`studies/git12-zero-recovery-landing-1212.md:200-202,243-251`). The strong
  claim available is exactly: squash-to-main byte identity + subject/stat naming
  this row. Nothing stronger is claimed.

## Separate blocked row (do not conflate with the subject row)

Git41's fill24 row t_26121102222091a7de is a different row from the subject row
above. Its first HELP-blocked instant is 2026-12-11T04:36:33Z, its latest update
reads 2026-12-11T11:29:00Z (date inference labelled at source), and it was still
HELP-blocked at the 2026-12-12T00:47:00Z census
(`studies/own-help-blocked-update-1210.md:373,377-378`); at this brief's freeze
(2026-12-12T02:24:04Z probe) it is one of the 7 HELP-blocked rows still blocked
(git13/21/28/29/41/5/6, brief). Derived duration: 78451 s = 21.79 h from first
HELP to the probe freeze, with no release in between on any evidence in this
clone. Landing the subject row at E7 released nothing about this row: a blocked
row frees its seat, not its assignee, and the seat was refilled by E10 while the
blocked row stayed lead-owned. Its release order stands as ranked in the landed
addendum (gate-triple read + `files_of` recompute first,
`studies/own-help-blocked-update-1210.md:395-411`); this study does not re-decide it.

## Findings

**F1 — Not first-try: a genuine round-2 recovery, and the FIX leg dominates.**
The batch allocation names a FIX note at 2026-12-12T01:39:44Z before the
2026-12-12T02:01:27Z READY and the 2026-12-12T02:13:02Z landing (E4-E7), so by
the kit's K05 rule only this post-FIX READY is landable, and it did land. Of the
1998 s FIX->LANDED total, 1303 s (65.2%) is FIX->READY — seat-side triage and
rebase — against 484 s to the squash and 211 s from squash to the board flip.
The lander leg is not the bottleneck on this row; the recovery leg is.

**F2 — The total is stable, the split is not (n=2, stated as bound).** Git41 and
git14, the two round-2 FIX rows in this brief, land 1998 s and 2010 s after their
FIX notes (12 s apart) with leg splits differing by 62 s / 74 s (E4-E7 + sibling
comparator). With n=2 this bounds nothing statistically; what it does refute is
quoting either leg alone as "the recovery time": any single-leg number for this
cohort moves by more than the total moves.

**F3 — Early wave position proves batching, not recovery speed.** Git41 lands
13 s into a 58 s, 25-flip wave (E8), 6th of the 24 listed flips, yet its
READY->LANDED leg (695 s) is the long pole of its own chain after the FIX leg.
Position in a lander wave is enqueue/batch order; the recovery speed lived in
E4->E5, 1303 s earlier and invisible to the wave clock.

**F4 — The chain closes at the squash, on two clocks that must not merge.**
READY->squash is 484 s (B->G) and squash->board is 211 s (G->B); READY->LANDED
695 s (B->B) is their sum only because the G instant sits between them. Quoting
695 s as "lander time" overstates the lander's own leg (484 s to the commit it
created) by the 211 s board-flip offset, and quoting 484 s as time-to-visible
understates it by the same offset. This study keeps E5/E7 (B) and E6 (G) separate.

**F5 — Honest negatives.** (a) Claim/SEEN instants and the pre-FIX first READY
for the subject row are absent from this clone (boundary); the round-1 leg is
bounded by E2->E4 (3055 s filed->FIX), nothing tighter is claimed. (b) READY
object cda2b5406d22 and competing commit c107be4 are absent, so branch-internal
rounds before E5 cannot be excluded or counted. (c) The 30-READY snapshot is
frozen at the 2026-12-12T02:24:04Z probe and decays immediately. (d) The sibling
comparator is n=2 (F2). Each missing item bounds a named claim; none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212022438ed1223, git41 allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E4, E5, E7, E8, E9; the question itself |
| S2 | tool: squash commit e6120e826a01 `git show`/`git log`/`git ls-tree` re-measured in this worktree | 2026-12-12 | tool (60d) | E6; squash-equivalence section (blob/stat/subject) |
| S3 | tool: landed predecessor `studies/own-help-blocked-update-1210.md` git41 addendum (row t_26121200484947d669) | 2026-12-12 | tool (60d) | E1, E3; blocked-row G-table; release order |
| S4 | tool: `studies/git12-zero-recovery-landing-1212.md` (FIX cohort context + LANDED-note semantics) | 2026-12-12 | tool (60d) | E4 ground; squash-equivalence reading |
| S5 | tool: `studies/git43-refix-landing-1212.md` (two-generation FIX-chain predecessor, labelled legs) | 2026-12-12 | tool (60d) | Method shape; F1/F4 leg labelling |
| S6 | tool: `studies/fill19-fill27-landed-rate-1212.md` (cohort freeze discipline, two clocks) | 2026-12-12 | tool (60d) | Freeze labelling; E8 subset-position caution |
| S7 | tool: commit 22575e3c6fb1 (git14 sibling squash, row t_2612120048395b90af) `git show -s` re-measured | 2026-12-12 | tool (60d) | F2 sibling comparator legs |
| S8 | tool: `tests/test_own_help_grounds_1210.py` (git41 blocked row carrier) | 2026-12-11 | tool (60d) | Blocked row first-HELP instant 2026-12-11T04:36:33Z |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 662 s
  LANDED->probe leg, not a shortage of rows.
- Rule of three: with n=2 sibling recoveries (F2), no rate is stated; the
  12 s total gap is an observation, not a distribution.

## Ranked conclusion (first = do first)

1. **R1 — Start the rebase the moment the FIX note posts, and budget the recovery
   there: FIX->READY was 1303 s (65.2% of the 1998 s FIX->LANDED), against
   484 s READY->squash and 211 s squash->board (E4-E7, F1).** A fresh READY
   answering the FIX (K05) is the only landable state; triage delay before it is
   the dominant, seat-owned term in every round-2 leg measured here.
2. **R2 — Keep B (board) and G (git) clocks in separate labelled columns and
   verify the squash mechanically (subject + stat + blob identity), never trusting
   the lander's `LANDED.sha` text alone (E5-E7, F4).**
3. **R3 — Never merge a seat's rows: landing the subject row at
   2026-12-12T02:13:02Z left the separate HELP-blocked row t_26121102222091a7de
   blocked (21.79 h from first HELP to the probe freeze); refill the seat, keep
   the blocked row lead-owned, release it only on its own ranked evidence.**
4. **R4 — Quote FIX->LANDED totals, not single legs, for recovery speed: the two
   sibling totals sit 12 s apart while their legs move 62-74 s (F2, n=2 bound).**
5. **R5 — Name absent objects and missing instants (claim/SEEN, pre-FIX READY,
   cda2b5406d22, c107be4) and bound the claims they limit instead of inventing
   them (F5).**
6. **R6 — State every freeze on the line that uses it: wave 2026-12-12T02:12:49Z-
   02:13:47Z, probe 2026-12-12T02:24:04Z, repo HEAD 2026-12-12T02:53:28Z; the
   30-READY / 7-HELP snapshot is probe-freeze state, not current state.**

## FILES

- studies/git41-round2-recovery-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-round2-recovery-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git41-round2-recovery-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
