# git41 wave28 landing: filed 2026-12-12T02:24:38Z (D) -> squash 2026-12-12T03:10:12Z (G, d9e6e21) -> board LANDED 2026-12-12T03:13:38Z (B); READY instant absent in clone

Study date: 2026-12-12
Row: t_261212031634ee3ff2 (git41, SL-GOAL fill15 / cycle130 replacements)
Slug: studies/git41-wave28-landing-1212.md
Landed row: t_261212022438ed1223 (git41, SL-GOAL study git41-round2-recovery-1212
[fill24]; board done 2026-12-12T03:13:38Z per this row's brief allocation)
Freeze times: burst wave board flips 2026-12-12T03:13:17Z to 2026-12-12T03:14:30Z
(25 flips, 73 s, brief); leader probe 2026-12-12T03:16:09Z (OPEN=0 for git41,
brief); repo freeze HEAD a6574fd0790296ab6ce0027754260338c5213d8e committer
2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z.
At the brief freeze, ~35 READY rows (READYs 2026-12-12T03:01Z to 2026-12-12T03:11Z)
still awaited lander verdicts and 7 HELP-blocked rows stayed blocked — cited at
that freeze only; the count decays as verdicts land.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit (in-tree precedent
`studies/git41-round2-recovery-1212.md:16-20`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly one
path, this file.

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git41's own wave28 landing end to end — claim/SEEN (as far as
  evidence reaches) -> READY -> squash -> board LANDED — measure each leg on
  labelled clocks, decide first-try vs FIX-rounds for the landed row itself
  (not for the row it audited), and note the separate still-blocked git41 row
  without conflating the two row ids. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave28-landing-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape and two-clock discipline of
  `studies/git41-round2-recovery-1212.md` (the very study that landed) and the
  READY->LANDED latency framing of `studies/ready-to-landed-latency-1210.md`,
  then measure only this wave's new legs. Stand-down check first: target file
  absent before any edit (`ls studies/git41-wave28-landing-1212.md` -> no such
  file; `glob studies/*wave28*` -> 0 files on 2026-12-12), so done-when 0 is
  not triggered.
- DATA: git-measured here on 2026-12-12 (`git log` / `git show` / `git
  rev-parse` in this worktree) plus hub timestamps quoted from this row's brief
  allocation and labelled B; row-id filings decode from the visible
  `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note clocks. No
  board DB/`.superleader/` export exists in this clone, so no hub clock is
  recomputed. `tools/test_study_door.py` does not exist on this base (`ls
  tools/` shows only `study_freshness_check.py`), so per the git41-round2
  precedent this embedded note is the FIRST-GO record and the door is not
  claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks with
  every interval recomputed by stdlib `datetime`; (3) cohort check — all 15
  brief-allocated seats' squash commits vs board times from `git log`;
  (4) squash-equivalence check (subject, stat, blob identity); (5) separate
  blocked-row state; (6) >=5 dated sources; (7) ranked fleet lessons, first
  first; (8) checker sub-agent re-runs the brief CHECK, freshness and full
  suite.
- DONE-10/10: evidence table E1-E9 with timestamps; LANDED sha named and
  verified; filed->squash / squash->board / filed->LANDED legs stated with
  clocks; READY->LANDED answered as not computable in-clone (bounded, never
  invented); first-try verdict answered for the landed row itself; separate
  blocked row `t_26121102222091a7de` accounted; >=5 dated sources; ranked
  conclusion; brief CHECK count, freshness exit 0 and full-suite last line
  recorded on the row note; committed diff shows only this file.

## Question

Landed row t_261212022438ed1223 was filed 2026-12-12T02:24:38Z (D) as git41's
fill24 study `studies/git41-round2-recovery-1212.md` — an audit of a *different*
row's round-2 FIX recovery. Its squash commit d9e6e2137121 landed on main at
2026-12-12T03:10:12Z (G) and the board flipped it LANDED at
2026-12-12T03:13:38Z (B), inside the 25-flip wave of 2026-12-12T03:13:17Z-
03:14:30Z. By the probe at 2026-12-12T03:16:09Z (B) the git41 seat again read
OPEN=0, while git41's different HELP-blocked row t_26121102222091a7de stayed
blocked. Which legs are repo-provable, is the 73 s board burst the lander's
speed or a board-flip artefact, and was this row itself first-try?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit
  d9e6e2137121d8fcb24ec51736ca2f12d82cb2f0 (subject names seat git41 + row
  t_261212022438ed1223; committer 2026-12-11T22:10:12-05:00 =
  2026-12-12T03:10:12Z; 1 file, 248 insertions); the file blob at d9e6e21 is
  byte-identical to HEAD (`7f87afe0c2ef2f64007527d7aa973753766554f5` both); all
  15 brief-allocated seats have exactly one squash commit naming their row in
  `git log` (re-measured 2026-12-12).
- **Brief-relayed (label B):** board LANDED 2026-12-12T03:13:38Z for the landed
  row, the wave window 2026-12-12T03:13:17Z-03:14:30Z (25 flips), the probe at
  2026-12-12T03:16:09Z, and the ~35-READY / 7-HELP snapshot at freeze. Grep on
  2026-12-12 over this clone for `03:13:38` returns 0 hits: no board file here
  carries it, so it is quoted, never recomputed.
- **Decoded from row id (label D):** t_261212022438ed1223 reads
  2026-12-12T02:24:38Z and this row t_261212031634ee3ff2 reads
  2026-12-12T03:16:34Z. Minting is hub-side, so D clocks are labelled
  inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the landed row, its
  READY instant and READY sha, and any FIX note naming it. Repo grep for the
  row id returns only the landed study itself
  (`studies/git41-round2-recovery-1212.md:4,88,108,199`), which records that its
  CHECK output went to the row READY note (hub-side) and quotes no READY
  instant (`studies/git41-round2-recovery-1212.md:245-248`).

## Evidence table — landed-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Landed row t_261212022438ed1223 filed (id-stamped; fill24 refill) | 2026-12-12T02:24:38Z | 0 (origin) | D: row id; also `studies/git41-round2-recovery-1212.md:87-88,108` |
| E2 | Squash commit d9e6e2137121 on main: `SL-GOAL study git41-round2-recovery-1212 [fill24] (burst agent git41, row t_261212022438ed1223)`, 1 file / 248 insertions | 2026-12-12T03:10:12Z | 2734 s after E1 (45.57 min) | G: `git show`/`git log` d9e6e21 this session |
| E3 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T03:13:38Z | 206 s after E2; 2940 s after E1 (49.00 min) | B: this row's brief allocation (git41) |
| E4 | Wave position: wave 2026-12-12T03:13:17Z-03:14:30Z (25 flips, 73 s span, brief); git41 lands 21 s in (28.8%), 52 s before the end; 5th of the 15 brief-listed flips in both G (squash) and B (board) order | 2026-12-12T03:13:38Z | — | B: brief intent + allocation; position derived |
| E5 | Cohort (15 brief-listed seats, G squash -> B board): lag 201-234 s, mean 211.33 s; G span 102 s (2026-12-12T03:09:23Z-03:11:05Z) vs B span 71 s for the 15 (03:13:17Z-03:14:28Z); G order == B order for 15/15, no inversions | 2026-12-12T03:09:23Z-03:14:28Z | 211.33 s mean lag | G+B derived: `git log` subjects vs brief allocation done-ats, recomputed 2026-12-12 |
| E6 | Leader probe freeze: git41 seat OPEN=0 (fill15 filed against it) | 2026-12-12T03:16:09Z | 151 s after E3 | B: this row's brief intent |
| E7 | This fill15 row t_261212031634ee3ff2 filed (id-stamped; the refill) | 2026-12-12T03:16:34Z | 176 s after E3; 25 s after E6 | D: this row id; deltas vs B clocks |

Derived legs (recomputed this study, stdlib `datetime`, 2026-12-12):

- Landed row: filed->squash 2734 s (93.0% of filed->LANDED); squash->board
  206 s (7.0%); filed->LANDED 2940 s = 49.00 min. Squash instant is 49 s after
  the cohort's first squash (2026-12-12T03:09:23Z, git11).
- READY->LANDED: **not computable in this clone** — no READY instant or sha
  for the landed row exists here (boundary). The measurable READY-shaped
  bounds are the full filed->LANDED 2940 s above and the squash->board 206 s;
  quoting either as READY->LANDED would be invented.
- Cohort lags (squash->board, s): git11 234, git16 216, git18 217, git20 206,
  git41 206, git9 205, git12 212, git44 216, git10 216, git42 215, git45 217,
  git19 205, git48 201, git17 201, git47 203. Range 33 s on a 211.33 s mean;
  the predecessor row's squash->board leg was 211 s
  (`studies/git41-round2-recovery-1212.md:104-105,112-114`) — the same value
  to the second is an n=2-with-cohort observation, not a constant claim.

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/git41-round2-recovery-1212.md`, 248 insertions); re-measured
  2026-12-12 via `git show --stat d9e6e21`.
- Blob identity: `studies/git41-round2-recovery-1212.md` at d9e6e21 and at HEAD
  a6574fd are the same blob (`7f87afe0c2ef2f64007527d7aa973753766554f5` both,
  `git rev-parse` this session). The change the board calls LANDED is
  byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object for this row is not in this clone (no READY sha is quoted
  anywhere in-clone), so a READY-tree -> squash-tree diff cannot be run here;
  `LANDED.sha != READY.sha` is the normal squash case (predecessor reading,
  `studies/git41-round2-recovery-1212.md:134-139`). The strong claim available
  is exactly: squash-to-main byte identity + subject/stat naming this row.
  Nothing stronger is claimed.

## Separate blocked row (do not conflate with the landed row)

Git41's HELP-blocked row t_26121102222091a7de is a different row from the
landed row above. Its first HELP-blocked instant is 2026-12-11T04:36:33Z and
it was still HELP-blocked at the 2026-12-12T02:24:04Z probe
(`studies/git41-round2-recovery-1212.md:143-155`); at this brief's freeze
(2026-12-12T03:16:09Z probe) it is again one of the 7 HELP-blocked rows still
blocked (brief). Derived duration: 81576 s = 22.66 h from first HELP to the
probe freeze, with no release in between on any evidence in this clone.
Landing the fill24 row at E3 released nothing about this row: a blocked row
frees its seat, not its assignee, and the seat was refilled by E7 while the
blocked row stayed lead-owned. Its release order stands as ranked in the
landed addendum (`studies/own-help-blocked-update-1210.md:395-411`, via
`studies/git41-round2-recovery-1212.md:153-155`); this study does not re-decide it.

## Findings

**F1 — First-try on available evidence; the round-2 in its title is not this
row's.** No FIX note naming t_261212022438ed1223 exists in this clone or in
this row's brief (boundary; repo grep hits only the landed study itself). The
"round-2" in `git41-round2-recovery-1212` names the audited subject row
t_26121200484947d669 (FIX 2026-12-12T01:39:44Z -> READY 2026-12-12T02:01:27Z ->
LANDED 2026-12-12T02:13:02Z, `studies/git41-round2-recovery-1212.md:62-70,102-105`),
not a FIX round on the fill24 row itself. Bounded claim: no FIX round is
evidenced; a hub-only FIX note cannot be excluded from inside this clone.

**F2 — The 73 s wave is a board-flip burst, not lander throughput.** For the
15 brief-listed seats the squash commits span 102 s (G, E5) while the board
flips span 71 s (B) some 201-234 s later. "25 rows in 73 seconds" (brief) is
true of done_at stamps and false as a squash-rate claim: the lander created
these commits over 102 s and the board published them after a ~211 s lag.
Quoting the 73 s figure as burst-lander speed overstates it by construction.

**F3 — Order is preserved exactly, so position is batch order, not speed.**
G order == B order for 15/15 seats (E5); git41 is 5th in both (E4) with a
mid-pack lag (206 s vs 211.33 s mean). Position in the wave carries no
information about any seat's own chain speed — git41's filed->LANDED leg
(2940 s) is dominated by the 2734 s before its squash, most of it seat-side
work and queueing invisible to both wave clocks.

**F4 — The squash->board lag is a stable pipeline delay, not noise to
average away.** Range 33 s over n=15 (201-234 s), no trend with wave position
(first-listed git11 has the max lag, 234 s; last-listed git47 has 203 s). Any
READY->LANDED figure computed from board clocks inherits this ~211 s; the
predecessor study measured 211 s on the same seat one wave earlier (E5 note).
Quote the lag, or subtract it — never silently include it in "lander time".

**F5 — Honest negatives.** (a) Claim/SEEN instants, the READY instant/sha,
and any FIX note for the landed row are absent from this clone (boundary):
READY->LANDED latency for this row is bounded only (filed->LANDED 2940 s,
squash->board 206 s). (b) The 25-flip wave's other 10 flips are not in this
brief's allocation, so cohort claims cover the 15 listed seats only.
(c) The ~35-READY / 7-HELP snapshot is frozen at the brief freeze and decays
immediately. (d) D-clock deltas (E7: 25 s probe->refill) are labelled
inferences subordinate to B clocks. Each missing item bounds a named claim;
none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212031634ee3ff2, fill15 allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E3, E4, E6; the question itself |
| S2 | tool: landed predecessor `studies/git41-round2-recovery-1212.md` (row t_261212022438ed1223 itself) | 2026-12-12 | tool (60d) | E1; subject-row chain context (F1); blocked-row instants |
| S3 | tool: `git log`/`git show`/`git rev-parse` over squash commits d9e6e21 et al., re-measured in this worktree | 2026-12-12 | tool (60d) | E2, E5; squash-equivalence section (blob/stat/subject) |
| S4 | tool: `studies/ready-to-landed-latency-1210.md` (READY->LANDED latency distribution, 2026-12-10 wave) | 2026-12-10 | tool (60d) | Latency-leg framing; F4 lag reading |
| S5 | tool: `studies/git48-lander-first-try-rate-1210.md` (first-try vs FIX rate) | 2026-12-10 | tool (60d) | F1 first-try classification |
| S6 | tool: `studies/zero-seat-recovery-1210.md` (zero-seat census + refill timing) | 2026-12-12 | tool (60d) | E6/E7 refill reading |
| S7 | tool: `studies/fix-wave-triage-1210.md` (39 fill23/fill24 FIXes triage) | 2026-12-11 | tool (60d) | FIX-round context for F1 |
| S8 | tool: `studies/burst-claim-waves-1210.md` (burst claim-wave timing) | 2026-12-10 | tool (60d) | F2/F3 wave-position reading |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 151 s
  LANDED->probe leg (E3->E6, B clocks), not a shortage of rows.
- Batch-release / pipeline delay: an order-preserving publisher with a
  near-constant ~211 s lag (F4, n=15) compresses apparent completion bursts
  (102 s of squash work published in a 71 s flip span for the 15) without
  changing throughput; burst width measures the publisher, not the producer.

## Ranked conclusion (first = do first)

1. **R1 — Report G (squash) and B (board) times in separate labelled columns,
   and never quote the 73 s board burst as lander speed: squashes span 102 s
   and board flips lag them 201-234 s (mean 211.33 s, n=15) in identical
   order (E2-E5, F2-F4).**
2. **R2 — Make READY computable in-clone: land the READY instant + sha where
   the study can cite it (this row: absent — READY->LANDED bounded only by
   filed->LANDED 2940 s and squash->board 206 s, F5).** A latency that cannot
   be recomputed cannot be ranked.
3. **R3 — Refill on probe evidence, fast: probe 2026-12-12T03:16:09Z (B) ->
   this row filed by 2026-12-12T03:16:34Z (D, 25 s labelled inference);
   every-seat >=1 is restored by probe-triggered filing, not by waiting for
   the board wave to finish decaying (E6-E7).**
4. **R4 — Never merge a seat's rows: landing the fill24 row at
   2026-12-12T03:13:38Z left the separate HELP-blocked row
   t_26121102222091a7de blocked (22.66 h from first HELP to the probe freeze);
   refill the seat, keep the blocked row lead-owned, release it only on its
   own ranked evidence.**
5. **R5 — Classify first-try on stated evidence, not on titles: this row shows
   no FIX round in clone or brief (F1); the "round-2" in its slug belongs to
   the row it audited. State the bound ("hub-only FIX cannot be excluded
   in-clone") instead of importing the subject row's 1303 s FIX leg.**
6. **R6 — State every freeze on the line that uses it: wave
   2026-12-12T03:13:17Z-03:14:30Z, probe 2026-12-12T03:16:09Z, repo HEAD
   2026-12-12T03:53:11Z; the ~35-READY / 7-HELP snapshot is brief-freeze
   state, not current state.**

## FILES

- studies/git41-wave28-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave28-landing-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git41-wave28-landing-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
