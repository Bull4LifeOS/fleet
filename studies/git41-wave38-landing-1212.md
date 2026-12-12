# git41 wave38 landing: filed 2026-12-12T05:21:15Z (D) -> squash 2026-12-12T06:25:55Z (G, 7a3ba490) -> board LANDED 2026-12-12T06:29:50Z (B); READY instant absent in clone

Study date: 2026-12-12
Row: t_261212064812889548 (git41, SL-GOAL fill21c / cycle151 replacements)
Slug: studies/git41-wave38-landing-1212.md
Landed row: t_2612120521155bb0d6 (git41, SL-GOAL study git41-wave34-landing-1212
[fill16b]; board done 2026-12-12T06:29:50Z per this row's brief allocation)
Freeze times: burst wave38 board flips 2026-12-12T06:29:22Z to
2026-12-12T06:30:23Z (21 flips, 61 s, brief); git24 is the FIRST flip and
git6 the LAST flip (brief allocation); leader probe 2026-12-12T06:47:42Z
(OPEN=0 for the 21 allocated seats, brief).
At the brief freeze, 7 HELP-blocked rows stayed blocked — cited at that
freeze only; the count decays as releases land.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit (`git status` showed it
modified before any edit here; in-tree precedent
`studies/git41-wave34-landing-1212.md:16-22`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly
one path, this file.

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git41's own wave38 landing end to end — claim/SEEN (as far as
  evidence reaches) -> READY -> squash -> board LANDED — for the landed row
  t_2612120521155bb0d6, which is itself the fill16b study
  `studies/git41-wave34-landing-1212.md` (cycle143); measure each leg on
  labelled clocks, decide first-try vs FIX-rounds for that landed row itself
  (not for the wave34 study it produced, and not for the wave31 row that
  study audited), and note the separate still-blocked git41 row without
  conflating the two row ids. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave38-landing-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape and two-clock discipline of
  `studies/git41-wave34-landing-1212.md` (the very study that landed as this
  row's subject), then measure only this wave's new legs. Stand-down check
  first: target file absent before any edit
  (`ls studies/git41-wave38-landing-1212.md` -> no such file;
  no `wave38` hit over the tree on 2026-12-12), so done-when 0 is not
  triggered.
- DATA: git-measured here on 2026-12-12 (`git log` / `git show` /
  `git rev-parse` in this worktree) plus hub timestamps quoted from this
  row's brief allocation and labelled B; row-id filings decode from the
  visible `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note
  clocks. No board DB/`.superleader/` export exists in this clone, so no hub
  clock is recomputed. `tools/test_study_door.py` does not exist on this
  base (`ls tools/test_study_door.py` -> no such file, 2026-12-12), so per
  the wave34 precedent this embedded note is the FIRST-GO record and the
  door is not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks
  with every interval recomputed by stdlib `datetime`; (3) cohort check —
  all 21 brief-allocated seats' squash commits vs board times from
  `git log`; (4) squash-equivalence check (subject, stat, blob identity);
  (5) separate blocked-row state; (6) >=5 dated sources; (7) ranked fleet
  lessons, first first; (8) checker sub-agent re-runs the brief CHECK,
  freshness and full suite.
- DONE-10/10: evidence table E1-E8 with timestamps; LANDED sha named and
  verified; filed->squash / squash->board / filed->LANDED legs stated with
  clocks; READY->LANDED answered as not computable in-clone (bounded, never
  invented); first-try verdict answered for the landed row itself; separate
  blocked row `t_26121102222091a7de` accounted; >=5 dated sources; ranked
  conclusion; brief CHECK count, freshness exit 0 and full-suite last line
  recorded on the row note; committed diff shows only this file.

## Question

Landed row t_2612120521155bb0d6 was filed 2026-12-12T05:21:15Z (D) as
git41's fill16b study `studies/git41-wave34-landing-1212.md` — an audit of
wave34's landing. Its squash commit 7a3ba490 landed on main at
2026-12-12T06:25:55Z (G) and the board flipped it LANDED at
2026-12-12T06:29:50Z (B), inside the 21-flip wave of
2026-12-12T06:29:22Z-06:30:23Z (brief). By the probe at 2026-12-12T06:47:42Z
(B) the twenty-one allocated seats again read OPEN=0, while git41's
different HELP-blocked row t_26121102222091a7de stayed blocked (brief: 7
HELP-blocked rows still blocked). Which legs are repo-provable, is the 61 s
board burst the lander's speed or a board-flip artefact, which cohorts
converged into this wave, and was this landed row itself first-try?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit
  7a3ba49087242afa48822da110b848abc9eb14b7 (subject names seat git41 + row
  t_2612120521155bb0d6; committer 2026-12-12T01:25:55-05:00 =
  2026-12-12T06:25:55Z; 1 file, 290 insertions, parent
  b89baef37e0f9e59609e8cef809dbf9090d5fdb7); the file blob at 7a3ba490 is
  byte-identical to HEAD (`356f9584d99e2c69107de0e4eb5363dd141aa5b0` both);
  all 21 brief-allocated seats have exactly one squash commit naming their
  row in `git log` (re-measured 2026-12-12).
- **Brief-relayed (label B):** board LANDED 2026-12-12T06:29:50Z for the
  landed row, the wave38 window 2026-12-12T06:29:22Z-06:30:23Z (21 flips),
  the probe at 2026-12-12T06:47:42Z, and the 7-HELP snapshot at freeze. No
  board file in this clone carries these stamps, so they are quoted, never
  recomputed.
- **Decoded from row id (label D):** t_2612120521155bb0d6 reads
  2026-12-12T05:21:15Z and this row t_261212064812889548 reads
  2026-12-12T06:48:12Z. Minting is hub-side, so D clocks are labelled
  inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the landed row, its
  READY instant and READY sha, any FIX note naming it, and any brief-404 /
  mirror-lag note for it. Repo grep for the row id returns only the landed
  study itself (`studies/git41-wave34-landing-1212.md:4,97-98,117,233`),
  which records that its CHECK output went to the row READY note (hub-side)
  and quotes no READY instant (`studies/git41-wave34-landing-1212.md:289-290`).

## Evidence table — landed-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Landed row t_2612120521155bb0d6 filed (id-stamped; fill16b refill) | 2026-12-12T05:21:15Z | 0 (origin) | D: row id; also `studies/git41-wave34-landing-1212.md:97-98,117` |
| E2 | Squash commit 7a3ba4908724 on main: `SL-GOAL study git41-wave34-landing-1212 [fill16b] (burst agent git41, row t_2612120521155bb0d6)`, 1 file / 290 insertions | 2026-12-12T06:25:55Z | 3880 s after E1 (64.67 min) | G: `git show`/`git log` 7a3ba490 this session |
| E3 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T06:29:50Z | 235 s after E2; 4115 s after E1 (68.58 min) | B: this row's brief allocation (git41) |
| E4 | Wave position: wave38 2026-12-12T06:29:22Z-06:30:23Z (21 flips, 61 s span, brief); git41 lands 28 s in (45.9%), the median flip — 11th of 21 in both G (squash) and B (board) order | 2026-12-12T06:29:50Z | — | B: brief intent + allocation; position derived |
| E5 | Cohort (21 brief-listed seats, G squash -> B board): lag 182-284 s, mean 237.2 s; G span 163 s (2026-12-12T06:24:38Z-06:27:21Z) vs B span 61 s (06:29:22Z-06:30:23Z); G order == B order for 21/21, no inversions | 2026-12-12T06:24:38Z-06:30:23Z | 237.2 s mean lag | G+B derived: `git log` subjects vs brief allocation done-ats, recomputed 2026-12-12 |
| E6 | Leader probe freeze: 21 allocated seats OPEN=0 (fill21c filed against them) | 2026-12-12T06:47:42Z | 1072 s after E3 | B: this row's brief intent |
| E7 | This fill21c row t_261212064812889548 filed (id-stamped; the refill) | 2026-12-12T06:48:12Z | 1102 s after E3; 30 s after E6 | D: this row id; deltas vs B clocks |
| E8 | Other open rows at freeze: 7 HELP-blocked rows still blocked, git41's t_26121102222091a7de among them (separate row, below); git15 row todo (spine resume 2026-12-12T06:25:08Z per brief) — cited as evidence only, not re-decided here | 2026-12-12T06:25:08Z | 282 s before E3 | B: this row's brief (other open rows) |

Derived legs (recomputed this study, stdlib `datetime`, 2026-12-12):

- Landed row: filed->squash 3880 s (94.3% of filed->LANDED); squash->board
  235 s (5.7%); filed->LANDED 4115 s = 68.58 min. Squash instant is 797 s
  after the cohort's first squash (2026-12-12T06:24:38Z, git24) and 86 s
  before its last (2026-12-12T06:27:21Z, git6).
- READY->LANDED: **not computable in this clone** — no READY instant or sha
  for the landed row exists here (boundary). The measurable READY-shaped
  bounds are the full filed->LANDED 4115 s above and the squash->board
  235 s; quoting either as READY->LANDED would be invented.
- Cohort lags (squash->board, s, in G order): git24 284, git18 282, git38
  277, git21 270, git27 262, git35 260, git31 250, git29 246, git30 239,
  git47 236, git41 235, git48 231, git49 228, git43 228, git45 223, git44
  220, git46 218, git50 216, git42 204, git3 191, git6 182. Range 102 s on a
  237.2 s mean; the predecessor wave34 lag was 168-259 s, mean 199.9 s,
  n=16 (`studies/git41-wave34-landing-1212.md:115,130-138`) — the lag is
  re-measured per wave, never carried over as a constant. This wave's lags
  descend almost monotonically with position because a 163 s squash span
  was published inside a 61 s flip span in identical order.

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/git41-wave34-landing-1212.md`, 290 insertions); re-measured
  2026-12-12 via `git show --stat 7a3ba490`.
- Blob identity: `studies/git41-wave34-landing-1212.md` at 7a3ba490 and at
  HEAD are the same blob (`356f9584d99e2c69107de0e4eb5363dd141aa5b0` both,
  `git rev-parse` this session). The change the board calls LANDED is
  byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object for this row is not in this clone (no READY sha is quoted
  anywhere in-clone), so a READY-tree -> squash-tree diff cannot be run here;
  `LANDED.sha != READY.sha` is the normal squash case (wave34 reading,
  `studies/git41-wave34-landing-1212.md:149-154`). The strong claim available
  is exactly: squash-to-main byte identity + subject/stat naming this row.
  Nothing stronger is claimed.

## Separate blocked row (do not conflate with the landed row)

Git41's HELP-blocked row t_26121102222091a7de is a different row from the
landed row above. Its first HELP-blocked instant is 2026-12-11T04:36:33Z
(`studies/git41-wave34-landing-1212.md:158-163`); at this brief's freeze
(2026-12-12T06:47:42Z probe; 7 HELP-blocked rows still blocked, brief) it
remains blocked on a separate row. Derived duration: 93197 s = 25.89 h from
first HELP to this row's board LANDED (2026-12-12T06:29:50Z, B), with no
release in between on any evidence in this clone. Landing the fill16b row
at E3 released nothing about this row: a blocked row frees its seat, not
its assignee, and the seat was refilled by E7 while the blocked row stayed
lead-owned. Its release order stands as ranked in
`studies/own-help-blocked-update-1210.md:395-411` (via
`studies/git41-wave34-landing-1212.md:167-168`); this study does not
re-decide it.

## Findings

**F1 — First-try on available evidence; the wave34 in its slug is not this
row's FIX round.** No FIX note naming t_2612120521155bb0d6 exists in this
clone or in this row's brief (boundary; repo grep hits only the landed
study itself). "wave34" in `git41-wave34-landing-1212` names the wave the
landed study audited (subject row t_261212041854775730,
`studies/git41-wave34-landing-1212.md:1,6-7`), not a FIX round on the
fill16b row itself. Bounded claim: no FIX round is evidenced; a hub-only
FIX note cannot be excluded from inside this clone.

**F2 — The 61 s wave is a board-flip burst, not lander throughput.** For
the 21 brief-listed seats the squash commits span 163 s (G, E5) while the
board flips span 61 s (B) some 182-284 s later. "21 rows in 61 seconds"
(brief window 06:29:22Z-06:30:23Z) is true of done_at stamps and false as a
squash-rate claim: the lander created these commits over 163 s and the
board published them after a 182-284 s lag. Order is preserved exactly
(21/21, E5), so the burst width measures the publisher's batching, not the
producers' speed.

**F3 — Two filing cohorts converged on one batch.** The 21 seats mix two
earlier refills: eleven fill16b rows filed (D) 2026-12-12T05:21:xxZ
(git38, git41, git42, git43, git44, git45, git46, git47, git48, git49,
git50) and ten fill23 rows filed (D) 2026-12-12T05:49:xxZ (git3, git6,
git18, git21, git24, git27, git29, git30, git31, git35) — yet all
twenty-one squashed inside one 163 s window (06:24:38Z-06:27:21Z) and their
board lags interleave with no cohort pattern (git41, fill16b, sits at the
median, lag 235 s vs 237.2 s mean). Filed->LANDED therefore measures
time-to-batch as much as seat work (≈4115 s for git41's 05:21 cohort
member vs 2393-2476 s for the 05:49 cohort, derived the same way);
ranking seats by filed->LANDED across cohorts without labelling the cohort
is invalid.

**F4 — Brief-404/mirror lag: cohort-evidenced, per-row unproven.** The
fill16b cohort stood claimed-stuck on a BURST brief-404 (mirror lag) at the
2026-12-12T05:48:55Z freeze recorded in sibling studies
(`studies/git6-wave35-landing-1212.md:111,152-157`;
`studies/git19-wave35-landing-1212.md:192`). This row was filed
2026-12-12T05:21:15Z (D), 1660 s before that freeze, and squashed
2026-12-12T06:25:55Z (G), 2220 s after it; any mirror wait hides
unseparated inside its 3880 s filed->squash leg. No brief-404 or mirror
stamp names this row in clone or brief (boundary), and this brief itself
is readable — so the honest claim is cohort context plus an unseparated
bound, never a per-row mirror interval.

**F5 — The squash->board lag is a per-wave pipeline shape, not a constant
to carry over.** Range 102 s over n=21 (182-284 s) this wave, vs range
91 s / mean 199.9 s in wave34 (E5 note): the lag descends with wave
position because the flips are squeezed into 61 s. Any READY->LANDED
figure computed from board clocks inherits this wave's lag shape. Quote
the lag for this wave, or subtract it — never silently include it in
"lander time", and never import wave34's 199.9 s into wave38.

**F6 — Honest negatives.** (a) Claim/SEEN instants, the READY instant/sha,
any FIX note, and any brief-404/mirror-lag note for the landed row are
absent from this clone (boundary): READY->LANDED latency for this row is
bounded only (filed->LANDED 4115 s, squash->board 235 s). (b) The wave38
window's 21 flips are exactly this brief's allocation, so cohort claims
cover those 21 seats only. (c) The 7-HELP snapshot is frozen at the brief
freeze and decays immediately. (d) D-clock deltas (E7: 30 s probe->refill)
are labelled inferences subordinate to B clocks. Each missing item bounds
a named claim; none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212064812889548, fill21c allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E3, E4, E6, E8; the question itself |
| S2 | tool: landed predecessor `studies/git41-wave34-landing-1212.md` (row t_2612120521155bb0d6 itself) | 2026-12-12 | tool (60d) | E1; blocked-row instants; wave34 lag comparison (F5) |
| S3 | tool: `git log`/`git show`/`git rev-parse` over squash commits 7a3ba490 et al., re-measured in this worktree | 2026-12-12 | tool (60d) | E2, E5; squash-equivalence section (blob/stat/subject) |
| S4 | tool: `studies/ready-to-landed-latency-1210.md` (READY->LANDED latency distribution, 2026-12-10 wave) | 2026-12-10 | tool (60d) | Latency-leg framing; F5 lag reading |
| S5 | tool: `studies/git48-lander-first-try-rate-1210.md` (first-try vs FIX rate) | 2026-12-10 | tool (60d) | F1 first-try classification |
| S6 | tool: `studies/zero-seat-recovery-1210.md` (zero-seat census + refill timing) | 2026-12-12 | tool (60d) | E6/E7 refill reading |
| S7 | tool: `studies/fix-wave-triage-1210.md` (39 fill23/fill24 FIXes triage) | 2026-12-11 | tool (60d) | FIX-round context for F1 |
| S8 | tool: `studies/git6-wave35-landing-1212.md` + `studies/git19-wave35-landing-1212.md` (brief-404 cohort freezes) | 2026-12-12 | tool (60d) | F4 mirror-lag cohort context |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 1072 s
  LANDED->probe leg (E3->E6, B clocks), not a shortage of rows.
- Batch-release / pipeline delay: an order-preserving publisher with a
  182-284 s lag (F5, n=21) compresses apparent completion bursts (163 s of
  squash work published in a 61 s flip span for the 21) without changing
  throughput; burst width measures the publisher, not the producer.

## Ranked conclusion (first = do first)

1. **R1 — Report G (squash) and B (board) times in separate labelled
   columns, and never quote the 61 s board burst as lander speed: squashes
   span 163 s and board flips lag them 182-284 s (mean 237.2 s, n=21) in
   identical order (E2-E5, F2, F5).**
2. **R2 — Make READY computable in-clone: land the READY instant + sha
   where the study can cite it (this row: absent — READY->LANDED bounded
   only by filed->LANDED 4115 s and squash->board 235 s, F6).** A latency
   that cannot be recomputed cannot be ranked.
3. **R3 — Stamp mirror release per row when a BURST brief-404 clears: the
   fill16b cohort stood mirror-stuck at 2026-12-12T05:48:55Z (F4) but no
   per-row mirror stamp exists for this row, so its share of the 3880 s
   filed->squash leg is unmeasurable (F4, F6).**
4. **R4 — Refill on probe evidence, fast: probe 2026-12-12T06:47:42Z (B)
   -> this row filed by 2026-12-12T06:48:12Z (D, 30 s labelled inference);
   every-seat >=1 is restored by probe-triggered filing, not by waiting
   for the board wave to finish decaying (E6-E7).**
5. **R5 — Never merge a seat's rows: landing the fill16b row at
   2026-12-12T06:29:50Z left the separate HELP-blocked row
   t_26121102222091a7de blocked (25.89 h from first HELP to the LANDED
   flip); refill the seat, keep the blocked row lead-owned, release it
   only on its own ranked evidence.**
6. **R6 — Classify first-try on stated evidence, not on slugs: this row
   shows no FIX round in clone or brief (F1); "wave34" in its slug belongs
   to the wave it audited. State the bound ("hub-only FIX cannot be
   excluded in-clone") instead of importing any subject row's FIX leg.**
7. **R7 — Label the filing cohort and the freeze on every latency claim:
   filed->LANDED ≈4115 s for git41's 05:21 (fill16b) cohort member vs 2393-2476 s
   for the 05:49 (fill23) cohort in the same batch (F3); wave38
   2026-12-12T06:29:22Z-06:30:23Z, probe 2026-12-12T06:47:42Z; the 7-HELP
   snapshot is brief-freeze state, not current state.**

## FILES

- studies/git41-wave38-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave38-landing-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git41-wave38-landing-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
