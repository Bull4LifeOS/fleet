# git41 wave31 landing: filed 2026-12-12T03:16:34Z (D) -> squash 2026-12-12T04:10:01Z (G, 214a91ac) -> board LANDED 2026-12-12T04:12:58Z (B); READY instant absent in clone

Study date: 2026-12-12
Row: t_261212041854775730 (git41, SL-GOAL fill16 / cycle137 replacements)
Slug: studies/git41-wave31-landing-1212.md
Landed row: t_261212031634ee3ff2 (git41, SL-GOAL study git41-wave28-landing-1212
[fill15]; board done 2026-12-12T04:12:58Z per this row's brief allocation)
Freeze times: burst wave board flips 2026-12-12T04:12:13Z to 2026-12-12T04:13:10Z
(25 flips, 57 s, brief); leader probe 2026-12-12T04:18:25Z (OPEN=0 for the 16
allocated seats, brief); repo freeze HEAD f4ea304727ec2e00dcf7b1b5fe41d7496c611a27
committer 2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z.
At the brief freeze, 36 READY rows still awaited lander verdicts and 7 HELP-blocked
rows stayed blocked — cited at that freeze only; the count decays as verdicts land.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit (`git status` showed it modified
before any edit here; in-tree precedent
`studies/git41-wave28-landing-1212.md:16-20`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly one
path, this file. (A temporary unlazy `GATES.md` used during the build was
deleted before commit for the same reason.)

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git41's own wave31 landing end to end — claim/SEEN (as far as
  evidence reaches) -> READY -> squash -> board LANDED — for the landed row
  t_261212031634ee3ff2, which is itself the fill15 study
  `studies/git41-wave28-landing-1212.md`; measure each leg on labelled clocks,
  decide first-try vs FIX-rounds for that landed row itself (not for the wave28
  row it audited), and note the separate still-blocked git41 row without
  conflating the two row ids. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave31-landing-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape and two-clock discipline of
  `studies/git41-wave28-landing-1212.md` (the very study that landed as this
  row's subject) and the wave30 study clock discipline
  (`studies/git29-wave30-landing-1212.md`), then measure only this wave's new
  legs. Stand-down check first: target file absent before any edit
  (`ls studies/git41-wave31-landing-1212.md` -> no such file;
  `grep wave31` over the tree -> 0 hits on 2026-12-12), so done-when 0 is
  not triggered.
- DATA: git-measured here on 2026-12-12 (`git log` / `git show` / `git
  rev-parse` in this worktree) plus hub timestamps quoted from this row's brief
  allocation and labelled B; row-id filings decode from the visible
  `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note clocks. No
  board DB/`.superleader/` export exists in this clone, so no hub clock is
  recomputed. `tools/test_study_door.py` does not exist on this base (`ls
  tools/` shows only `study_freshness_check.py`), so per the wave28 precedent
  this embedded note is the FIRST-GO record and the door is not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks with
  every interval recomputed by stdlib `datetime`; (3) cohort check — all 16
  brief-allocated seats' squash commits vs board times from `git log`;
  (4) squash-equivalence check (subject, stat, blob identity); (5) separate
  blocked-row state; (6) >=5 dated sources; (7) ranked fleet lessons, first
  first; (8) checker sub-agent re-runs the brief CHECK, freshness and full
  suite.
- DONE-10/10: evidence table E1-E7 with timestamps; LANDED sha named and
  verified; filed->squash / squash->board / filed->LANDED legs stated with
  clocks; READY->LANDED answered as not computable in-clone (bounded, never
  invented); first-try verdict answered for the landed row itself; separate
  blocked row `t_26121102222091a7de` accounted; >=5 dated sources; ranked
  conclusion; brief CHECK count, freshness exit 0 and full-suite last line
  recorded on the row note; committed diff shows only this file.

## Question

Landed row t_261212031634ee3ff2 was filed 2026-12-12T03:16:34Z (D) as git41's
fill15 study `studies/git41-wave28-landing-1212.md` — an audit of wave28's
landing. Its squash commit 214a91acf272 landed on main at
2026-12-12T04:10:01Z (G) and the board flipped it LANDED at
2026-12-12T04:12:58Z (B), inside the 25-flip wave of 2026-12-12T04:12:13Z-
04:13:10Z (brief). By the probe at 2026-12-12T04:18:25Z (B) the sixteen
allocated seats again read OPEN=0, while git41's different HELP-blocked row
t_26121102222091a7de stayed blocked. Which legs are repo-provable, is the
57 s board burst the lander's speed or a board-flip artefact, and was this
landed row itself first-try?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit
  214a91acf27237e706e9b872132c3356f748f671 (subject names seat git41 + row
  t_261212031634ee3ff2; committer 2026-12-11T23:10:01-05:00 =
  2026-12-12T04:10:01Z; 1 file, 262 insertions); the file blob at 214a91ac is
  byte-identical to HEAD (`a914271b527262b86fa6374fc42f6ff26889cfae` both);
  all 16 brief-allocated seats have exactly one squash commit naming their
  row in `git log` (re-measured 2026-12-12).
- **Brief-relayed (label B):** board LANDED 2026-12-12T04:12:58Z for the landed
  row, the wave window 2026-12-12T04:12:13Z-04:13:10Z (25 flips), the probe at
  2026-12-12T04:18:25Z, and the 36-READY / 7-HELP snapshot at freeze. Grep on
  2026-12-12 over this clone for `04:12:58` returns 0 hits: no board file here
  carries it, so it is quoted, never recomputed.
- **Decoded from row id (label D):** t_261212031634ee3ff2 reads
  2026-12-12T03:16:34Z and this row t_261212041854775730 reads
  2026-12-12T04:18:54Z. Minting is hub-side, so D clocks are labelled
  inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the landed row, its
  READY instant and READY sha, any FIX note naming it, and any brief-404 /
  mirror-lag note for it. Repo grep for the row id returns only the landed
  study itself (`studies/git41-wave28-landing-1212.md:4,91,111,206`), which
  records that its CHECK output went to the row READY note (hub-side) and
  quotes no READY instant (`studies/git41-wave28-landing-1212.md:261-262`).

## Evidence table — landed-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Landed row t_261212031634ee3ff2 filed (id-stamped; fill15 refill) | 2026-12-12T03:16:34Z | 0 (origin) | D: row id; also `studies/git41-wave28-landing-1212.md:91,111` |
| E2 | Squash commit 214a91acf272 on main: `SL-GOAL study git41-wave28-landing-1212 [fill15] (burst agent git41, row t_261212031634ee3ff2)`, 1 file / 262 insertions | 2026-12-12T04:10:01Z | 3207 s after E1 (53.45 min) | G: `git show`/`git log` 214a91ac this session |
| E3 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T04:12:58Z | 177 s after E2; 3384 s after E1 (56.40 min) | B: this row's brief allocation (git41) |
| E4 | Wave position: wave 2026-12-12T04:12:13Z-04:13:10Z (25 flips, 57 s span, brief); git41 lands 45 s in (78.9%), 12 s before the end; 11th of the 16 brief-listed flips in both G (squash) and B (board) order | 2026-12-12T04:12:58Z | — | B: brief intent + allocation; position derived |
| E5 | Cohort (16 brief-listed seats, G squash -> B board): lag 176-185 s, mean 179.5 s; G span 44 s (2026-12-12T04:09:25Z-04:10:09Z) vs B span 49 s for the 16 (04:12:21Z-04:13:10Z); G order == B order for 16/16, no inversions | 2026-12-12T04:09:25Z-04:13:10Z | 179.5 s mean lag | G+B derived: `git log` subjects vs brief allocation done-ats, recomputed 2026-12-12 |
| E6 | Leader probe freeze: 16 allocated seats OPEN=0 (fill16 filed against them) | 2026-12-12T04:18:25Z | 327 s after E3 | B: this row's brief intent |
| E7 | This fill16 row t_261212041854775730 filed (id-stamped; the refill) | 2026-12-12T04:18:54Z | 356 s after E3; 29 s after E6 | D: this row id; deltas vs B clocks |

Derived legs (recomputed this study, stdlib `datetime`, 2026-12-12):

- Landed row: filed->squash 3207 s (94.8% of filed->LANDED); squash->board
  177 s (5.2%); filed->LANDED 3384 s = 56.40 min. Squash instant is 36 s
  after the cohort's first squash (2026-12-12T04:09:25Z, git14).
- READY->LANDED: **not computable in this clone** — no READY instant or sha
  for the landed row exists here (boundary). The measurable READY-shaped
  bounds are the full filed->LANDED 3384 s above and the squash->board 177 s;
  quoting either as READY->LANDED would be invented.
- Cohort lags (squash->board, s): git14 176, git16 177, git17 185, git18 181,
  git19 178, git20 178, git21 177, git24 179, git33 180, git34 179, git36 180,
  git37 181, git41 177, git42 179, git47 185, git48 180. Range 9 s on a
  179.5 s mean; the predecessor wave's lag was 201-234 s, mean 211.33 s,
  range 33 s, n=15 (`studies/git41-wave28-landing-1212.md:109,122-127`) — the
  lag is re-measured per wave, never carried over as a constant.

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/git41-wave28-landing-1212.md`, 262 insertions); re-measured
  2026-12-12 via `git show --stat 214a91ac`.
- Blob identity: `studies/git41-wave28-landing-1212.md` at 214a91ac and at HEAD
  f4ea3047 are the same blob (`a914271b527262b86fa6374fc42f6ff26889cfae` both,
  `git rev-parse` this session). The change the board calls LANDED is
  byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object for this row is not in this clone (no READY sha is quoted
  anywhere in-clone), so a READY-tree -> squash-tree diff cannot be run here;
  `LANDED.sha != READY.sha` is the normal squash case (wave28 reading,
  `studies/git41-wave28-landing-1212.md:138-143`). The strong claim available
  is exactly: squash-to-main byte identity + subject/stat naming this row.
  Nothing stronger is claimed.

## Separate blocked row (do not conflate with the landed row)

Git41's HELP-blocked row t_26121102222091a7de is a different row from the
landed row above. Its first HELP-blocked instant is 2026-12-11T04:36:33Z and
it was still HELP-blocked at the 2026-12-12T03:16:09Z probe
(`studies/git41-wave28-landing-1212.md:147-153`); at this brief's freeze
(2026-12-12T04:18:25Z probe) it is again one of the 7 HELP-blocked rows still
blocked (brief). Derived duration: 85312 s = 23.70 h from first HELP to the
probe freeze, with no release in between on any evidence in this clone.
Landing the fill15 row at E3 released nothing about this row: a blocked row
frees its seat, not its assignee, and the seat was refilled by E7 while the
blocked row stayed lead-owned. Its release order stands as ranked in the
landed addendum (`studies/own-help-blocked-update-1210.md:395-411`, via
`studies/git41-wave28-landing-1212.md:153-158`); this study does not re-decide it.

## Findings

**F1 — First-try on available evidence; the wave28 in its slug is not this
row's FIX round.** No FIX note naming t_261212031634ee3ff2 exists in this
clone or in this row's brief (boundary; repo grep hits only the landed
study itself). "wave28" in `git41-wave28-landing-1212` names the wave the
landed study audited (subject row t_261212022438ed1223), not a FIX round on
the fill15 row itself. Bounded claim: no FIX round is evidenced; a hub-only
FIX note cannot be excluded from inside this clone.

**F2 — The 57 s wave is a board-flip burst, not lander throughput.** For the
16 brief-listed seats the squash commits span 44 s (G, E5) while the board
flips span 49 s (B) some 176-185 s later. "25 rows in 57 seconds" (brief
window 04:12:13Z-04:13:10Z) is true of done_at stamps and false as a
squash-rate claim: the lander created these commits over 44 s and the board
published them after a ~179.5 s lag. Quoting the 57 s figure as burst-lander
speed overstates it by construction.

**F3 — Order is preserved exactly, so position is batch order, not speed.**
G order == B order for 16/16 seats (E5); git41 is 11th in both (E4) with a
near-minimum lag (177 s vs 179.5 s mean, 176 s minimum). Position in the wave
carries no information about any seat's own chain speed — git41's
filed->LANDED leg (3384 s) is dominated by the 3207 s before its squash,
most of it seat-side work and queueing invisible to both wave clocks.

**F4 — The squash->board lag is a tight per-wave pipeline delay, not a
constant to carry over.** Range 9 s over n=16 (176-185 s) this wave, vs
range 33 s / mean 211.33 s in wave28 (E5 note). Any READY->LANDED figure
computed from board clocks inherits this wave's ~179.5 s lag. Quote the lag
for this wave, or subtract it — never silently include it in "lander time",
and never import wave28's 211 s into wave31.

**F5 — Two filing cohorts converge on one batch.** Of the 16 allocated rows,
ten were filed (D) at 2026-12-12T03:16:26Z-03:23:48Z with filed->squash
3173-3220 s (git14 the late outlier at 2737 s), and six (git21, git24, git33,
git34, git36, git37) at 2026-12-12T03:40:43Z-03:41:07Z with filed->squash
1712-1758 s — yet all sixteen squashed inside one 44 s window (E5) and their
board lags are interleaved with no cohort pattern. Filed->LANDED therefore
measures time-to-batch as much as seat work (≈56 min for the 03:16 cohort,
git41 included, vs 1891-1937 s ≈ 32 min for the 03:40 cohort); ranking seats
by filed->LANDED across cohorts without labelling the cohort is invalid.

**F6 — Honest negatives.** (a) Claim/SEEN instants, the READY instant/sha,
any FIX note, and any brief-404/mirror-lag note for the landed row are
absent from this clone (boundary): READY->LANDED latency for this row is
bounded only (filed->LANDED 3384 s, squash->board 177 s). (b) The 25-flip
wave's other 9 flips are not in this brief's allocation, so cohort claims
cover the 16 listed seats only. (c) The 36-READY / 7-HELP snapshot is frozen
at the brief freeze and decays immediately. (d) D-clock deltas (E7: 29 s
probe->refill) are labelled inferences subordinate to B clocks. Each missing
item bounds a named claim; none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212041854775730, fill16 allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E3, E4, E6; the question itself |
| S2 | tool: landed predecessor `studies/git41-wave28-landing-1212.md` (row t_261212031634ee3ff2 itself) | 2026-12-12 | tool (60d) | E1; blocked-row instants; wave28 lag comparison (F4) |
| S3 | tool: `git log`/`git show`/`git rev-parse` over squash commits 214a91ac et al., re-measured in this worktree | 2026-12-12 | tool (60d) | E2, E5; squash-equivalence section (blob/stat/subject) |
| S4 | tool: `studies/ready-to-landed-latency-1210.md` (READY->LANDED latency distribution, 2026-12-10 wave) | 2026-12-10 | tool (60d) | Latency-leg framing; F4 lag reading |
| S5 | tool: `studies/git48-lander-first-try-rate-1210.md` (first-try vs FIX rate) | 2026-12-10 | tool (60d) | F1 first-try classification |
| S6 | tool: `studies/zero-seat-recovery-1210.md` (zero-seat census + refill timing) | 2026-12-12 | tool (60d) | E6/E7 refill reading |
| S7 | tool: `studies/fix-wave-triage-1210.md` (39 fill23/fill24 FIXes triage) | 2026-12-11 | tool (60d) | FIX-round context for F1 |
| S8 | tool: `studies/git41-round2-recovery-1212.md` (git41 round-2 landed study) | 2026-12-12 | tool (60d) | Blocked-row lineage; subject-row context |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 327 s
  LANDED->probe leg (E3->E6, B clocks), not a shortage of rows.
- Batch-release / pipeline delay: an order-preserving publisher with a
  near-constant ~179.5 s lag (F4, n=16) compresses apparent completion
  bursts (44 s of squash work published in a 49 s flip span for the 16)
  without changing throughput; burst width measures the publisher, not
  the producer.

## Ranked conclusion (first = do first)

1. **R1 — Report G (squash) and B (board) times in separate labelled columns,
   and never quote the 57 s board burst as lander speed: squashes span 44 s
   and board flips lag them 176-185 s (mean 179.5 s, n=16) in identical
   order (E2-E5, F2-F4).**
2. **R2 — Make READY computable in-clone: land the READY instant + sha where
   the study can cite it (this row: absent — READY->LANDED bounded only by
   filed->LANDED 3384 s and squash->board 177 s, F6).** A latency that cannot
   be recomputed cannot be ranked.
3. **R3 — Refill on probe evidence, fast: probe 2026-12-12T04:18:25Z (B) ->
   this row filed by 2026-12-12T04:18:54Z (D, 29 s labelled inference);
   every-seat >=1 is restored by probe-triggered filing, not by waiting for
   the board wave to finish decaying (E6-E7).**
4. **R4 — Never merge a seat's rows: landing the fill15 row at
   2026-12-12T04:12:58Z left the separate HELP-blocked row
   t_26121102222091a7de blocked (23.70 h from first HELP to the probe freeze);
   refill the seat, keep the blocked row lead-owned, release it only on its
   own ranked evidence.**
5. **R5 — Classify first-try on stated evidence, not on slugs: this row shows
   no FIX round in clone or brief (F1); "wave28" in its slug belongs to the
   wave it audited. State the bound ("hub-only FIX cannot be excluded
   in-clone") instead of importing any subject row's FIX leg.**
6. **R6 — Label the filing cohort and the freeze on every latency claim:
   filed->LANDED ≈3384 s for the 03:16 cohort vs ≈1891-1937 s for the 03:40
   cohort in the same batch (F5); wave 2026-12-12T04:12:13Z-04:13:10Z,
   probe 2026-12-12T04:18:25Z, repo HEAD 2026-12-12T04:53:05Z; the 36-READY /
   7-HELP snapshot is brief-freeze state, not current state.**

## FILES

- studies/git41-wave31-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave31-landing-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git41-wave31-landing-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
