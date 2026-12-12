# git5 round-2 landing: FIX1 2026-12-12T01:40:06Z -> READY 2026-12-12T02:14:30Z (e61e76fe4fd2) -> FIX2 2026-12-12T02:39:38Z -> re-READY 2026-12-12T03:11:10Z -> LANDED 2026-12-12T03:41:29Z (squash 387d5f094738)

Study date: 2026-12-12
Row: t_2612120351496784f6 (git5, SL-GOAL fill5 / cycle134 replacements)
Slug: studies/git5-round2-landed-1212.md
Subject row: t_261212004828d58736 (git5, fill19 stand-down addendum on the
landed git13 study `studies/own-help-blocked-update-1210.md`; LANDED
2026-12-12T03:41:29Z by squash 387d5f094738)
Freeze times: brief wave 2026-12-12T03:41:14Z to 2026-12-12T03:41:29Z (5 flips,
15 s span); leader probe 2026-12-12T03:51:38Z (OPEN=0 for git5); repo freeze HEAD
a6574fd07902 committer 2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z.
At the brief freeze the 7 HELP-blocked rows stayed blocked — cited at that
freeze only; the count decays as verdicts land.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit (in-tree precedent
`studies/git41-round2-recovery-1212.md:16-20`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly one
path, this file.

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git5's own round-2 landing end to end — claim/SEEN (as far as
  evidence reaches) -> READY -> FIX1 -> re-READY -> FIX2 -> re-READY -> squash
  -> board LANDED — measure each leg on labelled clocks, decide first-try vs
  FIX-rounds (two, here), verify the squash equivalence myself rather than
  trusting the lander's note text, and note the separate still-blocked git5
  HELP row without conflating the two rows. Done-when: evidence table with row
  ids + timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-round2-landed-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape from `studies/git41-round2-recovery-1212.md`
  (labelled legs, missing instants named, never interpolated) and the
  two-clock discipline, then measure only this row's new legs. Stand-down check
  first: target file absent before any edit (`studies/` listing shows only
  `studies/git5-mirror-sync-freshness-1210.md` for git5; no
  `git5-round2-landed-1212.md`), so done-when 0 is not triggered.
- DATA: git-measured here on 2026-12-12 (`git show` / `git ls-tree` /
  `git cat-file` in this worktree) plus hub note timestamps quoted from this
  row's brief allocation and labelled B. Row-id filings decode from the visible
  `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note clocks. No
  board DB/`.superleader/` export exists in this clone, so no hub clock is
  recomputed. `tools/test_study_door.py` does not exist on this base (`tools/`
  shows only `study_freshness_check.py`), so per the git41/git5-in-tree
  precedent this embedded note is the FIRST-GO record and the door is not
  claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks with
  every interval recomputed by stdlib `datetime`; (3) squash-equivalence check
  (subject, stat, blob identity, absent objects named); (4) separate
  blocked-row state; (5) >=5 dated sources; (6) ranked fleet lessons, first
  first; (7) checker sub-agent re-runs the brief CHECK, freshness and full
  suite.
- DONE-10/10: evidence table with timestamps; LANDED sha named and verified;
  FIX1/FIX2/READY legs stated with clocks; first-try verdict answered (two FIX
  rounds, not first-try); separate blocked HELP r7 row accounted; >=5 dated
  sources; ranked conclusion; brief CHECK count, freshness exit 0 and
  full-suite last line recorded; committed diff shows only this file.

## Question

Subject row t_261212004828d58736 was filed 2026-12-12T00:48:28Z (D) as git5's
fill19 stand-down addendum to the landed git13 study
`studies/own-help-blocked-update-1210.md`. It went FIX at
2026-12-12T01:40:06Z (B, same-file conflicts), re-READY at
2026-12-12T02:11:31Z-2026-12-12T02:14:30Z (commit e61e76f, sha e61e76fe4fd2,
G-note/B), then FIX again at 2026-12-12T02:39:38Z (B, same-file conflicts),
re-READY at 2026-12-12T03:11:10Z (B), and LANDED at board time
2026-12-12T03:41:29Z (B), last of 5 flips in a 15 s wave, by squash 387d5f0
(G). By the probe at 2026-12-12T03:51:38Z (B) the git5 seat again read OPEN=0,
while git5's different HELP-blocked row (HELP round 7) stayed blocked. Which
legs are repo-provable, where did the two-recovery time actually go, and what
must the fleet do first so the next contested file does not need two FIX
rounds?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit 387d5f094738aad23c12f7df54e4d8c2b801efac
  (subject names seat git5 + row t_261212004828d58736; committer
  2026-12-11T22:39:26-05:00 = 2026-12-12T03:39:26Z; 1 file, 113 insertions,
  parent 7741dbfbd63f); the file blob at 387d5f0 is byte-identical to HEAD
  (`254934a0f2fa35fa47725d305661595f0e412241` both); the landed addendum text
  at `studies/own-help-blocked-update-1210.md:430-535`; branch objects
  8881fb2, 73effcb and e61e76fe4fd2 are absent in this clone (`git cat-file`
  fatal, re-measured 2026-12-12).
- **Brief-relayed (label B):** FIX1 2026-12-12T01:40:06Z, FIX2
  2026-12-12T02:39:38Z (both `(same-file conflicts)`), re-READY
  2026-12-12T03:11:10Z, board LANDED done_at 2026-12-12T03:41:29Z, wave window
  2026-12-12T03:41:14Z-03:41:29Z and probe 2026-12-12T03:51:38Z. No board file
  in this clone carries them, so they are quoted, never recomputed.
- **Decoded from row id (label D):** t_261212004828d58736 reads
  2026-12-12T00:48:28Z and this row t_2612120351496784f6 reads
  2026-12-12T03:51:49Z. Minting is hub-side, so D clocks are labelled
  inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the subject row, the
  exact round-1 READY instant (commit 73effcb carries no instant in-tree),
  the re-READY object sha at 2026-12-12T03:11:10Z (not named in the brief),
  and all three branch objects (8881fb2, 73effcb, e61e76fe4fd2). The round-1
  leg is therefore bounded, not exact; the FIX1->LANDED chain is exact on
  B clocks G-checked at its squash leg.

## Evidence table — subject-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Census freeze: seats at zero open (fill19 filed against it) | 2026-12-12T00:47:00Z | 0 (freeze) | B: `studies/own-help-blocked-update-1210.md:461-463` |
| E2 | Subject row t_261212004828d58736 filed (id-stamped) | 2026-12-12T00:48:28Z | 88 s after E1 | D: row id; `studies/own-help-blocked-update-1210.md:478` |
| E3 | Dropped round-1 commits 8881fb2 (370-line own version) + 73effcb (READY line); git13 landed the slug first, git5 stands down as addendum | n/p (2026-12-12, no instant) | — | G-note: `studies/own-help-blocked-update-1210.md:436-443`; objects absent in-clone (measured) |
| E4 | FIX1 note on subject row (same-file conflicts; main-conflict/rebase cohort ground) | 2026-12-12T01:40:06Z | 3098 s after E2 | B: this row's brief allocation (git5); cohort ground `studies/git24-fill12first-landing-1212.md:20-22` |
| E5 | Round-2 commit e61e76f (base 73d1955): first rebase round, keeps git41 addendum intact, appends git5 section after it | 2026-12-12T02:11:31Z | 1885 s after E4 | G-note: `studies/own-help-blocked-update-1210.md:430-435`; `studies/git50-wave25-landing-1212.md:196-199`; object absent in-clone |
| E6 | Round-2 READY note, sha e61e76fe4fd2 (READY answering FIX1) | 2026-12-12T02:14:30Z | 179 s after E5; 2064 s after E4 | B: `studies/git41-round2-recovery-1212.md:11-12` |
| E7 | FIX2 note on subject row (same-file conflicts again) — READY2 superseded before landing | 2026-12-12T02:39:38Z | 1508 s after E6 | B: this row's brief allocation (git5) |
| E8 | Re-READY note (round-3 READY answering FIX2; object sha not named in brief) | 2026-12-12T03:11:10Z | 1892 s after E7 | B: this row's brief allocation (git5) |
| E9 | Squash commit 387d5f094738 on main: `SL-GOAL study own-help-blocked-update-1210 [fill19] (burst agent git5, row t_261212004828d58736)`, 1 file / 113 insertions, parent 7741dbfbd63f | 2026-12-12T03:39:26Z | 1696 s after E8; 3588 s after E7 | G: `git show`/`git ls-tree` 387d5f0 this session |
| E10 | Board LANDED flip for the row (`LANDED 387d5f094738` per brief allocation) | 2026-12-12T03:41:29Z | 123 s after E9; 1819 s after E8; 3711 s after E7 | B: brief allocation (git5, done 03:41:29Z) |
| E11 | Wave position: wave 2026-12-12T03:41:14Z-03:41:29Z (5 flips, 15 s span, brief); git5 lands last, 15 s in (100%), 5th of the 5 listed allocation flips | 2026-12-12T03:41:29Z | — | B: brief intent + allocation list; position derived |
| E12 | Leader probe freeze: OPEN=0 for git5 | 2026-12-12T03:51:38Z | 609 s after E10 | B: brief intent |
| E13 | This fill5 row t_2612120351496784f6 filed (id-stamped; the refill) | 2026-12-12T03:51:49Z | 620 s after E10; 11 s after E12 | D: this row id; deltas vs B clocks |

Derived legs (recomputed this round, stdlib `datetime`, 2026-12-12):

- Round 2 (FIX1 recovery): FIX1->commit 1885 s; commit->READY 179 s;
  FIX1->READY2 2064 s. READY2 then sat 1508 s before FIX2 superseded it.
- Round 3 (FIX2 recovery): FIX2->re-READY 1892 s (51.0% of FIX2->LANDED);
  re-READY->squash 1696 s; squash->board 123 s; re-READY->LANDED 1819 s;
  FIX2->LANDED 3711 s = 61.85 min.
- Whole row: filed->FIX1 3098 s; FIX1->LANDED 7283 s = 121.38 min;
  filed->LANDED 10381 s = 173.02 min. LANDED->probe 609 s; probe->this row
  11 s; LANDED->this row 620 s.
- Sibling comparator (same slug, same stand-down shape, one FIX round):
  git41 FIX 2026-12-12T01:39:44Z -> READY 2026-12-12T02:01:27Z (1303 s) ->
  LANDED 2026-12-12T02:13:02Z (695 s); FIX->LANDED 1998 s
  (`studies/git41-round2-recovery-1212.md:110-122`). Git5's FIX1->LANDED
  7283 s is 3.65x git41's 1998 s; git5's second leg alone (FIX2->LANDED
  3711 s) is 1.86x git41's whole recovery. The delta is the second FIX
  cycle (1508 s READY2->FIX2 exposure + 1892 s FIX2->re-READY), not slower
  per-leg work: git5 round-2 FIX->READY 2064 s vs git41 1303 s differ by
  761 s, inside the same order.

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/own-help-blocked-update-1210.md`, 113 insertions, parent
  7741dbfbd63f — git7's fill24 squash, so git5 landed immediately after
  git7 in the same parent chain); the diff appends the git5 addendum after
  the landed git13 text and the git41 addendum, winner text above untouched,
  re-measured 2026-12-12.
- Blob identity: `studies/own-help-blocked-update-1210.md` at 387d5f0 and at
  HEAD a6574fd are the same blob (`254934a0f2fa35fa47725d305661595f0e412241`
  both). The change the board calls LANDED is byte-for-byte the study on
  main: equivalence holds at the squash leg.
- The READY2 object e61e76fe4fd2, round-1 objects 8881fb2/73effcb, and the
  unnamed re-READY object are not in this clone (`git cat-file` fatal,
  re-measured 2026-12-12), so a READY-tree -> squash-tree diff cannot be run
  here; `LANDED.sha != READY.sha` is the normal squash case
  (`studies/git41-round2-recovery-1212.md:134-139`). The strong claim
  available is exactly: squash-to-main byte identity + subject/stat naming
  this row. Nothing stronger is claimed.

## Separate blocked row (do not conflate with the subject row)

Git5's own blocked row is a different row from the subject row above: HELP
round 7, latest update 11:29:16Z read as 2026-12-11 (date inference labelled
at source), still HELP-blocked at the 2026-12-12T00:47:00Z census
(`studies/own-help-blocked-update-1210.md:447-450,479-480`); at this brief's
freeze (2026-12-12T03:51:38Z probe) it is one of the 7 HELP-blocked rows still
blocked (brief). Derived duration: 58942 s = 16.37 h from latest HELP r7 to
the probe freeze, conditional on the 2026-12-11 date reading, with no release
in between on any evidence in this clone. Landing the subject row at E10
released nothing about this row: a blocked row frees its seat, not its
assignee, and the seat was refilled by E13 while the blocked row stayed
lead-owned. Its release order stands as ranked in the landed addendum (quote
the ground + count/kind verdict + gate triple first, then `files_of`
recompute; r7 sits below the rounds 11-15 FILES band so the count+kind read
is not optional, `studies/own-help-blocked-update-1210.md:500-524`); this
study does not re-decide it.

## Findings

**F1 — Not first-try, not second-try: two FIX rounds, three READY states.**
Round-1 commits were dropped at the stand-down (E3), READY2 answered FIX1
(E6), then FIX2 superseded READY2 before it landed (E7), so by the kit's K05
rule only the post-FIX2 READY (E8) was landable, and it did land (E10). Any
"git5 landed round 2" summary that stops at E6 misstates the chain: the
landable READY was round 3.

**F2 — The same file is the cause, twice.** Both FIX notes are brief-labelled
`(same-file conflicts)` (E4, E7) on the one slug allocated to three seats
(git5/git13/git41, fill19; `studies/own-help-blocked-update-1210.md:436-443`),
resolved only by the guard-form stand-down: winner text byte-intact, each
loser appending after it (own-help:430-435 for round 2). Git41, resolving
the same slug in one cycle, took 1998 s FIX->LANDED; git5 took 7283 s from
FIX1 — the 3.65x delta is the extra conflict cycle, not per-leg speed
(derived legs above).

**F3 — A READY can expire in the queue.** READY2 stood from
2026-12-12T02:14:30Z to FIX2 at 2026-12-12T02:39:38Z — 1508 s landable, then
superseded (E6->E7). In batch landing, READY age is exposure: the longer a
READY waits behind other branches touching the same file, the more likely a
FIX lands on it instead. Git41's READY->LANDED was 695 s; git5's round-2
READY never got a lander verdict inside 1508 s.

**F4 — Recovery legs still dominate; the board leg is a batch stamp.**
FIX2->re-READY is 1892 s, 51.0% of FIX2->LANDED (E7-E10), against 1696 s to
the squash and 123 s squash->board. The 5 flips landed in a 15 s wave
(E11): board LANDED times in a wave are batch-stamped, so squash->board
123 s measures batch cadence, not lander work, and git5's last position
(15 s in) proves enqueue order, not recovery speed — its recovery speed
lived in E7->E8, 1892 s earlier.

**F5 — Honest negatives.** (a) Claim/SEEN instants, the round-1 READY instant
and the re-READY object sha are absent from this clone (boundary); round 1
is bounded by E2->E4 (3098 s filed->FIX1), nothing tighter claimed. (b)
Branch objects 8881fb2/73effcb/e61e76fe4fd2 are absent, so branch-internal
rounds before E8 cannot be excluded or counted beyond the two brief-named
FIX rounds. (c) FIX texts are known only as `(same-file conflicts)` from the
brief; verbatim FIX notes are not in this clone. (d) The 7-HELP snapshot is
frozen at the 2026-12-12T03:51:38Z probe and decays immediately. Each missing
item bounds a named claim; none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_2612120351496784f6, git5 allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E4, E7, E8, E10, E11, E12; the question itself |
| S2 | tool: squash commit 387d5f094738 `git show`/`git ls-tree`/`git cat-file` re-measured in this worktree | 2026-12-12 | tool (60d) | E9; squash-equivalence section (blob/stat/subject) |
| S3 | tool: landed subject study `studies/own-help-blocked-update-1210.md` git5 addendum (row t_261212004828d58736) | 2026-12-12 | tool (60d) | E1-E3, E5; blocked-row table; release order |
| S4 | tool: `studies/git41-round2-recovery-1212.md` (one-FIX sibling recovery, READY2 clock) | 2026-12-12 | tool (60d) | E6; sibling comparator legs; squash reading |
| S5 | tool: `studies/git50-wave25-landing-1212.md` (round-2 commit e61e76f record) | 2026-12-12 | tool (60d) | E5 committer instant and base |
| S6 | tool: `studies/git24-fill12first-landing-1212.md` (FIX cohort ground: git5 sent FIX->todo) | 2026-12-12 | tool (60d) | E4 ground |
| S7 | tool: `studies/duplicate-race-outcomes-1210.md` guard-form stand-down precedent | 2026-12-11 | tool (60d) | E3 stand-down form |
| S8 | tool: `tests/test_own_help_grounds_1210.py` (git5 HELP r7 carrier, via landed addendum H2/H3) | 2026-12-12 | tool (60d) | Blocked row latest HELP instant |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 609 s
  LANDED->probe leg, not a shortage of rows.
- Rule of three: with n=2 same-slug recoveries (git5, git41), no rate is
  stated; the 3.65x total ratio is an observation on this cohort, not a
  distribution.

## Ranked conclusion (first = do first)

1. **R1 — Allocate a contested slug to one seat, or pre-slot the addendum
   order in the brief: the same-file allocation to git5/git13/git41 bought
   git5 two FIX rounds and 7283 s FIX1->LANDED against git41's 1998 s on the
   identical slug and stand-down form (E4, E7, F2).** Guard-form appends
   work, but only sequentially; scheduling the sequence up front removes the
   second conflict cycle entirely.
2. **R2 — Start the rebase the moment a FIX note posts, and treat READY age
   as exposure: READY2 sat 1508 s then took FIX2 (E6->E7, F3); FIX legs were
   2064 s and 1892 s (51.0% of the final FIX2->LANDED). A fresh READY
   answering the newest FIX (K05) is the only landable state.**
3. **R3 — Keep B (board) and G (git) clocks in separate labelled columns and
   verify the squash mechanically (subject + stat + blob identity), never
   trusting the lander's `LANDED.sha` text alone; wave board times are batch
   stamps (5 flips / 15 s, E9-E11, F4).**
4. **R4 — Never merge a seat's rows: landing the subject row at
   2026-12-12T03:41:29Z left the separate HELP r7 row blocked (16.37 h from
   latest HELP to the probe freeze, conditional reading); refill the seat,
   keep the blocked row lead-owned, release it only on its own ranked
   evidence (`studies/own-help-blocked-update-1210.md:500-524`).**
5. **R5 — Name absent objects and missing instants (claim/SEEN, round-1
   READY instant, re-READY sha, 8881fb2/73effcb/e61e76fe4fd2) and bound the
   claims they limit instead of inventing them (F5).**
6. **R6 — State every freeze on the line that uses it: wave
   2026-12-12T03:41:14Z-03:41:29Z, probe 2026-12-12T03:51:38Z, repo HEAD
   2026-12-12T03:53:11Z; the 7-HELP snapshot is probe-freeze state, not
   current state.**

## FILES

- studies/git5-round2-landed-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-round2-landed-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git5-round2-landed-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
