# git41 wave34 landing: filed 2026-12-12T04:18:54Z (D) -> squash 2026-12-12T05:11:54Z (G, 1c48d82a) -> board LANDED 2026-12-12T05:14:48Z (B); READY instant absent in clone

Study date: 2026-12-12
Row: t_2612120521155bb0d6 (git41, SL-GOAL fill16b / cycle143 replacements)
Slug: studies/git41-wave34-landing-1212.md
Landed row: t_261212041854775730 (git41, SL-GOAL study git41-wave31-landing-1212
[fill16]; board done 2026-12-12T05:14:48Z per this row's brief allocation)
Freeze times: burst wave board flips 2026-12-12T05:13:55Z to 2026-12-12T05:14:52Z
(25 flips, 57 s, brief); git43 is the FIRST flip and git49 the LAST flip
(brief allocation); leader probe 2026-12-12T05:20:55Z (OPEN=0 for the 16
allocated seats, brief).
At the brief freeze, 35 READY rows still awaited lander verdicts and 7
HELP-blocked rows stayed blocked — cited at that freeze only; the count decays
as verdicts land.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit (`git status` showed it modified
before any edit here; in-tree precedent
`studies/git41-wave31-landing-1212.md:15-21`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly one
path, this file. (A temporary unlazy `GATES.md` used during the build was
deleted before commit for the same reason.)

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git41's own wave34 landing end to end — claim/SEEN (as far as
  evidence reaches) -> READY -> squash -> board LANDED — for the landed row
  t_261212041854775730, which is itself the fill16 study
  `studies/git41-wave31-landing-1212.md` (cycle137); measure each leg on
  labelled clocks, decide first-try vs FIX-rounds for that landed row itself
  (not for the wave31 study it produced, and not for the wave28 row that
  study audited), and note the separate still-blocked git41 row without
  conflating the two row ids. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave34-landing-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape and two-clock discipline of
  `studies/git41-wave31-landing-1212.md` (the very study that landed as this
  row's subject) and the wave33 predecessor discipline
  (`studies/git1-wave33-landing-1212.md`), then measure only this wave's new
  legs. Stand-down check first: target file absent before any edit
  (`ls studies/git41-wave34-landing-1212.md` -> no such file;
  `grep wave34` over the tree -> 0 hits on 2026-12-12), so done-when 0 is
  not triggered.
- DATA: git-measured here on 2026-12-12 (`git log` / `git show` / `git
  rev-parse` in this worktree) plus hub timestamps quoted from this row's brief
  allocation and labelled B; row-id filings decode from the visible
  `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note clocks. No
  board DB/`.superleader/` export exists in this clone, so no hub clock is
  recomputed. `tools/test_study_door.py` does not exist on this base (`ls
  tools/` shows only `study_freshness_check.py`), so per the wave31 precedent
  this embedded note is the FIRST-GO record and the door is not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks with
  every interval recomputed by stdlib `datetime`; (3) cohort check — all 16
  brief-allocated seats' squash commits vs board times from `git log`;
  (4) squash-equivalence check (subject, stat, blob identity); (5) separate
  blocked-row state; (6) >=5 dated sources; (7) ranked fleet lessons, first
  first; (8) checker sub-agent re-runs the brief CHECK, freshness and full
  suite.
- DONE-10/10: evidence table E1-E8 with timestamps; LANDED sha named and
  verified; filed->squash / squash->board / filed->LANDED legs stated with
  clocks; READY->LANDED answered as not computable in-clone (bounded, never
  invented); first-try verdict answered for the landed row itself; separate
  blocked row `t_26121102222091a7de` accounted; >=5 dated sources; ranked
  conclusion; brief CHECK count, freshness exit 0 and full-suite last line
  recorded on the row note; committed diff shows only this file.

## Question

Landed row t_261212041854775730 was filed 2026-12-12T04:18:54Z (D) as git41's
fill16 study `studies/git41-wave31-landing-1212.md` — an audit of wave31's
landing. Its squash commit 1c48d82a landed on main at 2026-12-12T05:11:54Z
(G) and the board flipped it LANDED at 2026-12-12T05:14:48Z (B), inside the
25-flip wave of 2026-12-12T05:13:55Z-05:14:52Z (brief). By the probe at
2026-12-12T05:20:55Z (B) the sixteen allocated seats again read OPEN=0, while
git41's different HELP-blocked row t_26121102222091a7de stayed blocked. Which
legs are repo-provable, is the 57 s board burst the lander's speed or a
board-flip artefact, and was this landed row itself first-try?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit
  1c48d82adb93370cbd07585398055a2568365539 (subject names seat git41 + row
  t_261212041854775730; committer 2026-12-12T00:11:54-05:00 =
  2026-12-12T05:11:54Z; 1 file, 278 insertions, parent
  060ee118768b6f88c1c1e5943b8f8bbb4be4f5ec); the file blob at 1c48d82a is
  byte-identical to HEAD (`beeacddb82b63cd3fcda234ef14169faa3e5aad5` both);
  all 16 brief-allocated seats have exactly one squash commit naming their
  row in `git log` (re-measured 2026-12-12).
- **Brief-relayed (label B):** board LANDED 2026-12-12T05:14:48Z for the landed
  row, the wave window 2026-12-12T05:13:55Z-05:14:52Z (25 flips), the probe at
  2026-12-12T05:20:55Z, and the 35-READY / 7-HELP snapshot at freeze. Grep on
  2026-12-12 over this clone for `05:14:48` returns 0 hits: no board file here
  carries it, so it is quoted, never recomputed.
- **Decoded from row id (label D):** t_261212041854775730 reads
  2026-12-12T04:18:54Z and this row t_2612120521155bb0d6 reads
  2026-12-12T05:21:15Z. Minting is hub-side, so D clocks are labelled
  inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the landed row, its
  READY instant and READY sha, any FIX note naming it, and any brief-404 /
  mirror-lag note for it. Repo grep for the row id returns only the landed
  study itself (`studies/git41-wave31-landing-1212.md:4,95,115,220`), which
  records that its CHECK output went to the row READY note (hub-side) and
  quotes no READY instant (`studies/git41-wave31-landing-1212.md:277-278`).

## Evidence table — landed-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Landed row t_261212041854775730 filed (id-stamped; fill16 refill) | 2026-12-12T04:18:54Z | 0 (origin) | D: row id; also `studies/git41-wave31-landing-1212.md:95,115` |
| E2 | Squash commit 1c48d82adb93 on main: `SL-GOAL study git41-wave31-landing-1212 [fill16] (burst agent git41, row t_261212041854775730)`, 1 file / 278 insertions | 2026-12-12T05:11:54Z | 3180 s after E1 (53.00 min) | G: `git show`/`git log` 1c48d82a this session |
| E3 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T05:14:48Z | 174 s after E2; 3354 s after E1 (55.90 min) | B: this row's brief allocation (git41) |
| E4 | Wave position: wave 2026-12-12T05:13:55Z-05:14:52Z (25 flips, 57 s span, brief); git41 lands 53 s in (93.0%), 4 s before the end; 15th of the 16 brief-listed flips in both G (squash) and B (board) order | 2026-12-12T05:14:48Z | — | B: brief intent + allocation; position derived |
| E5 | Cohort (16 brief-listed seats, G squash -> B board): lag 168-259 s, mean 199.9 s; G span 148 s (2026-12-12T05:09:36Z-05:12:04Z) vs B span 57 s for the 16 (05:13:55Z-05:14:52Z); G order == B order for 16/16, no inversions | 2026-12-12T05:09:36Z-05:14:52Z | 199.9 s mean lag | G+B derived: `git log` subjects vs brief allocation done-ats, recomputed 2026-12-12 |
| E6 | Leader probe freeze: 16 allocated seats OPEN=0 (fill16b filed against them) | 2026-12-12T05:20:55Z | 367 s after E3 | B: this row's brief intent |
| E7 | This fill16b row t_2612120521155bb0d6 filed (id-stamped; the refill) | 2026-12-12T05:21:15Z | 387 s after E3; 20 s after E6 | D: this row id; deltas vs B clocks |
| E8 | Other open rows at freeze: 35 READY rows still await verdicts; git15 row t_261210102432740d25 re-offered todo 2026-12-12T05:13:35Z (pause ask stands; FIX closed, main 3adb381) — cited as evidence only, not re-decided here | 2026-12-12T05:13:35Z | 73 s after E3 | B: this row's brief (other open rows) |

Derived legs (recomputed this study, stdlib `datetime`, 2026-12-12):

- Landed row: filed->squash 3180 s (94.8% of filed->LANDED); squash->board
  174 s (5.2%); filed->LANDED 3354 s = 55.90 min. Squash instant is 138 s
  after the cohort's first squash (2026-12-12T05:09:36Z, git43) and 10 s
  before its last (2026-12-12T05:12:04Z, git49).
- READY->LANDED: **not computable in this clone** — no READY instant or sha
  for the landed row exists here (boundary). The measurable READY-shaped
  bounds are the full filed->LANDED 3354 s above and the squash->board 174 s;
  quoting either as READY->LANDED would be invented.
- Cohort lags (squash->board, s, in G order): git43 259, git44 210, git14 208,
  git48 208, git42 208, git16 208, git46 207, git47 207, git50 207, git37 194,
  git36 193, git38 194, git45 178, git33 175, git41 174, git49 168. Range 91 s
  on a 199.9 s mean; the predecessor wave31 lag was 176-185 s, mean 179.5 s,
  range 9 s, n=16 (`studies/git41-wave31-landing-1212.md:113,126-131`) — the
  lag is re-measured per wave, never carried over as a constant. This wave's
  early lags cluster at 207-210 s (259 s for the first seat) and compress to
  168-194 s at the tail, because the board published a 148 s squash span
  inside a 57 s flip span in identical order.

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/git41-wave31-landing-1212.md`, 278 insertions); re-measured
  2026-12-12 via `git show --stat 1c48d82a`.
- Blob identity: `studies/git41-wave31-landing-1212.md` at 1c48d82a and at HEAD
  are the same blob (`beeacddb82b63cd3fcda234ef14169faa3e5aad5` both,
  `git rev-parse` this session). The change the board calls LANDED is
  byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object for this row is not in this clone (no READY sha is quoted
  anywhere in-clone), so a READY-tree -> squash-tree diff cannot be run here;
  `LANDED.sha != READY.sha` is the normal squash case (wave31 reading,
  `studies/git41-wave31-landing-1212.md:142-147`). The strong claim available
  is exactly: squash-to-main byte identity + subject/stat naming this row.
  Nothing stronger is claimed.

## Separate blocked row (do not conflate with the landed row)

Git41's HELP-blocked row t_26121102222091a7de is a different row from the
landed row above. Its first HELP-blocked instant is 2026-12-11T04:36:33Z
(`studies/git41-wave31-landing-1212.md:151-157`); at this brief's freeze
(2026-12-12T05:20:55Z probe) it is again one of the 7 HELP-blocked rows still
blocked (brief). Derived duration: 89062 s = 24.74 h from first HELP to the
probe freeze, with no release in between on any evidence in this clone.
Landing the fill16 row at E3 released nothing about this row: a blocked row
frees its seat, not its assignee, and the seat was refilled by E7 while the
blocked row stayed lead-owned. Its release order stands as ranked in the
landed addendum (`studies/own-help-blocked-update-1210.md:395-411`, via
`studies/git41-wave31-landing-1212.md:160-162`); this study does not re-decide it.

## Findings

**F1 — First-try on available evidence; the wave31 in its slug is not this
row's FIX round.** No FIX note naming t_261212041854775730 exists in this
clone or in this row's brief (boundary; repo grep hits only the landed
study itself). "wave31" in `git41-wave31-landing-1212` names the wave the
landed study audited (subject row t_261212031634ee3ff2), not a FIX round on
the fill16 row itself. Bounded claim: no FIX round is evidenced; a hub-only
FIX note cannot be excluded from inside this clone.

**F2 — The 57 s wave is a board-flip burst, not lander throughput — more so
this wave.** For the 16 brief-listed seats the squash commits span 148 s
(G, E5) while the board flips span 57 s (B) some 168-259 s later. "25 rows
in 57 seconds" (brief window 05:13:55Z-05:14:52Z) is true of done_at stamps
and false as a squash-rate claim: the lander created these commits over
148 s and the board published them after a 168-259 s lag. In wave31 the
squash span (44 s) roughly matched the flip span (49 s for the 16); here
the flip span is barely a third of the squash span, so quoting the 57 s
figure as burst-lander speed overstates it by construction, and by more
than last wave.

**F3 — Order is preserved exactly, so position is batch order, not speed.**
G order == B order for 16/16 seats (E5); git41 is 15th in both (E4) with a
near-minimum lag (174 s vs 199.9 s mean, 168 s minimum at git49). Position
in the wave carries no information about any seat's own chain speed —
git41's filed->LANDED leg (3354 s) is dominated by the 3180 s before its
squash, most of it seat-side work and queueing invisible to both wave
clocks.

**F4 — The squash->board lag is a per-wave pipeline shape, not a constant
to carry over.** Range 91 s over n=16 (168-259 s) this wave, vs range 9 s /
mean 179.5 s in wave31 (E5 note): the early seats ride a ~207-210 s lag
(git43, the first squash, 259 s) and the tail compresses to 168-194 s
because the flips are squeezed into 57 s. Any READY->LANDED figure computed
from board clocks inherits this wave's lag shape. Quote the lag for this
wave, or subtract it — never silently include it in "lander time", and
never import wave31's 179.5 s into wave34.

**F5 — Two filing cohorts converge on one batch.** Of the 16 allocated rows,
nine were filed (D) at 2026-12-12T04:18:34Z-04:19:00Z with filed->squash
3103-3184 s, and seven (git38, git43, git44, git45, git46, git49, git50) at
2026-12-12T04:31:06Z-04:31:20Z with filed->squash 2305-2445 s — yet all
sixteen squashed inside one 148 s window (E5) and their board lags are
interleaved with no cohort pattern. Filed->LANDED therefore measures
time-to-batch as much as seat work (≈3311-3359 s ≈ 55-56 min for the 04:18
cohort, git41 included, vs 2564-2613 s ≈ 43 min for the 04:31 cohort);
ranking seats by filed->LANDED across cohorts without labelling the cohort
is invalid.

**F6 — Honest negatives.** (a) Claim/SEEN instants, the READY instant/sha,
any FIX note, and any brief-404/mirror-lag note for the landed row are
absent from this clone (boundary): READY->LANDED latency for this row is
bounded only (filed->LANDED 3354 s, squash->board 174 s). (b) The 25-flip
wave's other 9 flips are not in this brief's allocation, so cohort claims
cover the 16 listed seats only. (c) The 35-READY / 7-HELP snapshot is frozen
at the brief freeze and decays immediately. (d) D-clock deltas (E7: 20 s
probe->refill) are labelled inferences subordinate to B clocks. Each missing
item bounds a named claim; none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_2612120521155bb0d6, fill16b allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E3, E4, E6, E8; the question itself |
| S2 | tool: landed predecessor `studies/git41-wave31-landing-1212.md` (row t_261212041854775730 itself) | 2026-12-12 | tool (60d) | E1; blocked-row instants; wave31 lag comparison (F4) |
| S3 | tool: `git log`/`git show`/`git rev-parse` over squash commits 1c48d82a et al., re-measured in this worktree | 2026-12-12 | tool (60d) | E2, E5; squash-equivalence section (blob/stat/subject) |
| S4 | tool: `studies/ready-to-landed-latency-1210.md` (READY->LANDED latency distribution, 2026-12-10 wave) | 2026-12-10 | tool (60d) | Latency-leg framing; F4 lag reading |
| S5 | tool: `studies/git48-lander-first-try-rate-1210.md` (first-try vs FIX rate) | 2026-12-10 | tool (60d) | F1 first-try classification |
| S6 | tool: `studies/zero-seat-recovery-1210.md` (zero-seat census + refill timing) | 2026-12-12 | tool (60d) | E6/E7 refill reading |
| S7 | tool: `studies/fix-wave-triage-1210.md` (39 fill23/fill24 FIXes triage) | 2026-12-11 | tool (60d) | FIX-round context for F1 |
| S8 | tool: `studies/git1-wave33-landing-1212.md` (wave33 landing audit, immediate predecessor wave) | 2026-12-12 | tool (60d) | Wave-to-wave discipline; absent-READY precedent |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 367 s
  LANDED->probe leg (E3->E6, B clocks), not a shortage of rows.
- Batch-release / pipeline delay: an order-preserving publisher with a
  168-259 s lag (F4, n=16) compresses apparent completion bursts (148 s of
  squash work published in a 57 s flip span for the 16) without changing
  throughput; burst width measures the publisher, not the producer.

## Ranked conclusion (first = do first)

1. **R1 — Report G (squash) and B (board) times in separate labelled columns,
   and never quote the 57 s board burst as lander speed: squashes span
   148 s and board flips lag them 168-259 s (mean 199.9 s, n=16) in
   identical order (E2-E5, F2-F4).**
2. **R2 — Make READY computable in-clone: land the READY instant + sha where
   the study can cite it (this row: absent — READY->LANDED bounded only by
   filed->LANDED 3354 s and squash->board 174 s, F6).** A latency that cannot
   be recomputed cannot be ranked.
3. **R3 — Refill on probe evidence, fast: probe 2026-12-12T05:20:55Z (B) ->
   this row filed by 2026-12-12T05:21:15Z (D, 20 s labelled inference);
   every-seat >=1 is restored by probe-triggered filing, not by waiting for
   the board wave to finish decaying (E6-E7).**
4. **R4 — Never merge a seat's rows: landing the fill16 row at
   2026-12-12T05:14:48Z left the separate HELP-blocked row
   t_26121102222091a7de blocked (24.74 h from first HELP to the probe freeze);
   refill the seat, keep the blocked row lead-owned, release it only on its
   own ranked evidence.**
5. **R5 — Classify first-try on stated evidence, not on slugs: this row shows
   no FIX round in clone or brief (F1); "wave31" in its slug belongs to the
   wave it audited. State the bound ("hub-only FIX cannot be excluded
   in-clone") instead of importing any subject row's FIX leg.**
6. **R6 — Label the filing cohort and the freeze on every latency claim:
   filed->LANDED ≈3311-3359 s for the 04:18 cohort vs ≈2564-2613 s for the
   04:31 cohort in the same batch (F5); wave
   2026-12-12T05:13:55Z-05:14:52Z, probe 2026-12-12T05:20:55Z; the 35-READY /
   7-HELP snapshot is brief-freeze state, not current state.**

## FILES

- studies/git41-wave34-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave34-landing-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git41-wave34-landing-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
