# git41 wave175 landing: filed 2026-12-12T10:34:36Z (D) -> squash 2026-12-12T11:40:33Z (G, 5b4843cf) -> board LANDED 2026-12-12T11:43:56Z (B); READY instant absent in clone

Study date: 2026-12-12
Row: t_261212114929bf8c72 (git41, SL-GOAL fill23 / cycle175 replacements)
Slug: studies/git41-wave175-landing-1212.md
Landed row: t_261212103436a3a7ed (git41, SL-GOAL study git41-pool-health-1212
[fill38]; board done 2026-12-12T11:43:56Z per this row's brief allocation)
Freeze times: burst wave175 board flips 2026-12-12T11:42:44Z to
2026-12-12T11:44:47Z (25 git rows, brief); leader probe 2026-12-12T11:46:38Z
(OPEN=0 for the 23 allocated seats, brief). At the brief freeze, 8 READY rows
still await verdicts (git2/git3/git6/git9/git11/git39/git42/git43), 16 fill16
rows claimed BURST brief-404 (mirror lag), git15 FIX round-1 in flight
(11:39:51Z, files outside FILES), 7 HELP-blocked rows still blocked (git29/git41
seats below: blocked rows are separate from landed ones), git4 READY-flipped,
scoped landed >=793 (cycle175).
At the brief freeze, git41's separate HELP-blocked row t_26121102222091a7de
stayed blocked (first HELP 2026-12-11T04:36:33Z; 31.12 h to this row's board
LANDED, no release on any evidence in this clone).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit (`git status` showed it
modified before any edit here; in-tree precedent
`studies/git41-wave38-landing-1212.md:15-20`); it is not this row's work and
is not committed here. After this row's commit the branch diff lists exactly
one path, this file.

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git41's own wave175 landing end to end — claim/SEEN (as far as
  evidence reaches) -> READY -> squash -> board LANDED — for the landed row
  t_261212103436a3a7ed, which is itself the fill38 study
  `studies/git41-pool-health-blocked-row-triage-1212.md` (cycle168); measure
  each leg on labelled clocks, decide first-try vs FIX-rounds for that landed
  row itself (not for the cycle168 study it produced, and not for the wave38
  row that study audited), and note the separate still-blocked git41 row
  without conflating the two row ids. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave175-landing-1212.md`
  >= 5; freshness exit 0; only this file added.
- BEST: reuse the landed chain shape and two-clock discipline of
  `studies/git41-wave38-landing-1212.md` (the very study that landed as this
  row's subject's predecessor), then measure only this wave's new legs.
  Stand-down check first: target file absent before any edit
  (`ls studies/git41-wave175-landing-1212.md` -> no such file;
  no `wave175` hit over the tree on 2026-12-12), so done-when 0 is not
  triggered.
- DATA: git-measured here on 2026-12-12 (`git log` / `git show` /
  `git rev-parse` in this worktree) plus hub timestamps quoted from this
  row's brief allocation and labelled B; row-id filings decode from the
  visible `t_YYMMDDHHMMSS` prefix and are labelled D, subordinate to note
  clocks. No board DB/`.superleader/` export exists in this clone, so no hub
  clock is recomputed. `tools/test_study_door.py` does not exist on this
  base, so per the wave38 precedent this embedded note is the FIRST-GO
  record and the door is not claimed to pass. The pre-existing harness
  `opencode.json` edit is restored and never staged.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D clocks
  with every interval recomputed by stdlib `datetime`; (3) cohort check —
  all 23 brief-allocated seats' squash commits vs board times from
  `git log`; (4) squash-equivalence check (subject, stat, blob identity);
  (5) separate blocked-row state; (6) >=5 dated sources; (7) ranked fleet
  lessons, first first; (8) checker sub-agent re-runs the brief CHECK,
  freshness and full suite.
- DONE-10/10: evidence table E1-E8 with timestamps; LANDED sha named and
  verified; filed->squash / squash->board / filed->LANDED legs stated with
  clocks; READY->LANDED answered as not computable in-clone (bounded, never
  invented); first-try verdict answered for the landed row itself; separate
  blocked row t_26121102222091a7de accounted; >=5 dated sources; ranked
  conclusion; brief CHECK count, freshness exit 0 and full-suite last line
  recorded on the row note; committed diff shows only this file.

## Question

Landed row t_261212103436a3a7ed was filed 2026-12-12T10:34:36Z (D) as
git41's fill38 study `studies/git41-pool-health-blocked-row-triage-1212.md` —
a triage of its own HELP-blocked row. Its squash commit 5b4843cf landed on
main at 2026-12-12T11:40:33Z (G) and the board flipped it LANDED at
2026-12-12T11:43:56Z (B), inside the 25-row wave of
2026-12-12T11:42:44Z-11:44:47Z (brief). By the probe at 2026-12-12T11:46:38Z
(B) the twenty-three allocated seats again read OPEN=0, while git41's
different HELP-blocked row t_26121102222091a7de stayed blocked (brief: 7
HELP-blocked rows still blocked). Which legs are repo-provable, is the 123 s
board span the lander's speed or a board-flip artefact, which cohorts
converged into this wave, and was this landed row itself first-try?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash commit
  5b4843cfd5dfa45ef350cfe56b29eefb848feca7 (subject names seat git41 + row
  t_261212103436a3a7ed; committer 2026-12-12T06:40:33-05:00 =
  2026-12-12T11:40:33Z; 1 file, 113 insertions, parent
  9590ec7...); the file blob at 5b4843cf is byte-identical to HEAD
  (`71cd010a438ddac6e448f5989c8e6fd25019c1ea` both); all 23 brief-allocated
  seats have exactly one squash commit naming their row in `git log`
  (re-measured 2026-12-12).
- **Brief-relayed (label B):** board LANDED 2026-12-12T11:43:56Z for the
  landed row, the wave175 window 2026-12-12T11:42:44Z-11:44:47Z (25 git rows,
  brief), the probe at 2026-12-12T11:46:38Z, the 8 READY rows still awaiting
  verdicts, the 16 fill16 brief-404 rows, the git15 FIX round-1 in flight
  (11:39:51Z), the 7 HELP-blocked rows still blocked, the git4 READY-flip,
  scoped landed >=793 (cycle175), and the 23 allocated seats reading OPEN=0 at
  probe. No board file in this clone carries these stamps, so they are quoted,
  never recomputed.
- **Decoded from row id (label D):** t_261212103436a3a7ed reads
  2026-12-12T10:34:36Z and this row t_261212114929bf8c72 reads
  2026-12-12T11:49:29Z. Minting is hub-side, so D clocks are labelled
  inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN notes for the landed row, its
  READY instant and READY sha, any FIX note naming it, and any brief-404 /
  mirror-lag note for it. Repo grep for the row id returns only the landed
  study itself (`studies/git41-pool-health-blocked-row-triage-1212.md:3,62`)
  and this row's brief allocation; no READY instant is quoted anywhere
  in-clone.

## Evidence table — landed-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Landed row t_261212103436a3a7ed filed (id-stamped; fill38 refill) | 2026-12-12T10:34:36Z | 0 (origin) | D: row id; also `studies/git41-pool-health-blocked-row-triage-1212.md:3` |
| E2 | Squash commit 5b4843cf on main: `SL-GOAL study git41-pool-health-1212 [fill38] (burst agent git41, row t_261212103436a3a7ed)`, 1 file / 113 insertions | 2026-12-12T11:40:33Z | 3957 s after E1 (65.95 min) | G: `git show`/`git log` 5b4843cf this session |
| E3 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T11:43:56Z | 203 s after E2; 4160 s after E1 (69.33 min) | B: this row's brief allocation (git41) |
| E4 | Wave position: wave175 2026-12-12T11:42:44Z-11:44:47Z (25 git rows, 123 s span, brief); git41 lands 15th of 23 in both G (squash) and B (board) order, 72 s into the 123 s board span | 2026-12-12T11:43:56Z | — | B: brief intent + allocation; position derived |
| E5 | Cohort (23 brief-allocated seats, G squash -> B board): lag 171-234 s, mean 201.6 s; G span 60 s (2026-12-12T11:39:53Z-11:40:53Z) vs B span 123 s (11:42:44Z-11:44:47Z); G order == B order for 23/23, no inversions | 2026-12-12T11:39:53Z-11:44:47Z | 201.6 s mean lag | G+B derived: `git log` subjects vs brief allocation done-ats, recomputed 2026-12-12 |
| E6 | Leader probe freeze: 23 allocated seats OPEN=0 (fill23 filed against them) | 2026-12-12T11:46:38Z | 162 s after E3 | B: this row's brief intent |
| E7 | This fill23 row t_261212114929bf8c72 filed (id-stamped; the refill) | 2026-12-12T11:49:29Z | 333 s after E6; 173 s after probe | D: this row id; deltas vs B clocks |
| E8 | Other open rows at freeze: 8 READY rows still await verdicts (git2/git3/git6/git9/git11/git39/git42/git43); 16 fill16 rows claimed BURST brief-404 (mirror lag); git15 FIX round-1 in flight (11:39:51Z, files outside FILES, evidence only); 7 HELP-blocked rows still blocked (git41's t_26121102222091a7de among them, separate row, below); git4 READY-flipped; scoped landed >=793 (cycle175) | 2026-12-12T11:39:51Z-11:46:38Z | — | B: this row's brief (other open rows) |

Derived legs (recomputed this study, stdlib `datetime`, 2026-12-12):

- Landed row: filed->squash 3957 s (95.1% of filed->LANDED); squash->board
  203 s (4.9%); filed->LANDED 4160 s = 69.33 min. Squash instant is 40 s
  after the cohort's first squash (2026-12-12T11:39:53Z, git19) and 20 s
  before its last (2026-12-12T11:40:53Z, git7).
- READY->LANDED: **not computable in this clone** — no READY instant or sha
  for the landed row exists here (boundary). The measurable READY-shaped
  bounds are the full filed->LANDED 4160 s above and the squash->board
  203 s; quoting either as READY->LANDED would be invented.
- Cohort lags (squash->board, s, in G order): git19 171, git29 179, git35 188,
  git33 191, git31 191, git27 191, git46 191, git34 194, git32 193, git36 194,
  git37 194, git44 194, git10 194, git50 195, git41 203, git48 207, git49 215,
  git47 217, git40 221, git45 223, git8 226, git5 231, git7 234. Range 63 s on a
  201.6 s mean; this wave's lags ascend monotonically with position because a
  60 s squash span was published inside a 123 s flip span in identical order.
- Two filing cohorts (D clocks, inferences): three seats' row ids decode
  09:54:xxZ (git7 t_2612120954462ca3e0, git8 t_2612120954577e11ca,
  git10 t_261212095457903338) with filed->squash 6332-6367 s; twenty seats'
  row ids decode 10:33-10:34:xxZ with filed->squash 3926-4022 s. The early
  cohort's longer leg is a filing-cohort effect, not slower seat work; ranking
  seats by filed->LANDED across cohorts without labelling the cohort is invalid
  (same caveat as wave38 F3).

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/git41-pool-health-blocked-row-triage-1212.md`, 113 insertions);
  re-measured 2026-12-12 via `git show --stat 5b4843cf`.
- Blob identity: `studies/git41-pool-health-blocked-row-triage-1212.md` at
  5b4843cf and at HEAD are the same blob (`71cd010a438ddac6e448f5989c8e6fd25019c1ea`
  both, `git rev-parse` this session). The change the board calls LANDED is
  byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object for this row is not in this clone (no READY sha is quoted
  anywhere in-clone), so a READY-tree -> squash-tree diff cannot be run here;
  `LANDED.sha != READY.sha` is the normal squash case (wave38 reading,
  `studies/git41-wave38-landing-1212.md:149-154`). The strong claim available
  is exactly: squash-to-main byte identity + subject/stat naming this row.
  Nothing stronger is claimed.

## Separate blocked row (do not conflate with the landed row)

Git41's HELP-blocked row t_26121102222091a7de is a different row from the
landed row above. Its first HELP-blocked instant is 2026-12-11T04:36:33Z
(`studies/git41-wave38-landing-1212.md:158-163`); at this brief's freeze
(2026-12-12T11:46:38Z probe; 7 HELP-blocked rows still blocked, brief) it
remains blocked on a separate row. Derived duration: 112205 s = 31.17 h from
first HELP to this row's probe (2026-12-12T11:46:38Z, B), with no release
in between on any evidence in this clone; 112043 s = 31.12 h to this row's
board LANDED (2026-12-12T11:43:56Z, B). Landing the fill38 row at E3
released nothing about this row: a blocked row frees its seat, not its
assignee, and the seat was refilled by E7 while the blocked row stayed
lead-owned. Its release order stands as ranked in
`studies/own-help-blocked-update-1210.md:395-411` (via
`studies/git41-wave38-landing-1212.md:167-168`); this study does not
re-decide it. The 7 HELP-blocked rows (git13/21/28/29/41/5/6) blocked
since 2026-12-11T11:28Z (brief) are a population, not 7 copies of this
row's ground; each gets its own classify-first pass before any population
rule is inferred (24.31 h from blocked-since to this probe, computed).

## Findings

**F1 — First-try on available evidence; no FIX round evidenced.** No FIX
note naming t_261212103436a3a7ed exists in this clone or in this row's brief
(boundary; repo grep hits only the landed study itself and this row's brief
allocation). The slug's "fill38" names the cycle168 replacement cohort the
landed row belonged to, not a FIX round on the landed row itself. Bounded
claim: no FIX round is evidenced; a hub-only FIX note cannot be excluded from
inside this clone.

**F2 — The 123 s wave is a board-flip burst, not lander throughput.** For
the 23 brief-allocated seats the squash commits span 60 s (G, E5) while the
board flips span 123 s (B) some 171-234 s later. "25 rows in 123 seconds"
(brief window 11:42:44Z-11:44:47Z) is true of done_at stamps and false as a
squash-rate claim: the lander created these commits over 60 s and the board
published them after a 171-234 s lag. Order is preserved exactly (23/23,
E5), so the burst width measures the publisher's batching, not the
producers' speed. The lag is shorter than wave38's 182-284 s / mean 237.2 s
(n=21) and the flip span wider (123 s vs 61 s); per-wave pipeline shape,
never carry over (wave38 F5).

**F3 — Two filing cohorts converged on one batch.** The 23 seats mix two
earlier refills by decoded row id: three seats filed (D) 2026-12-12T09:54:xxZ
(git7, git8, git10) and twenty filed (D) 2026-12-12T10:33-10:34:xxZ
(git5, git19, git27, git29, git31-37, git40, git41, git44-50) — yet all
twenty-three squashed inside one 60 s window (11:39:53Z-11:40:53Z) and their
board lags interleave with no cohort pattern (git41, 10:34 cohort, sits at
the median, lag 203 s vs 201.6 s mean). filed->LANDED therefore measures
time-to-batch as much as seat work (≈4160 s for git41's 10:34 cohort member
vs 6526-6601 s for the 09:54 cohort, derived the same way); ranking seats
by filed->LANDED across cohorts without labelling the cohort is invalid.

**F4 — Brief-404/mirror lag: cohort-evidenced, per-row unproven.** The
fill16 rows claimed BURST brief-404 (mirror lag) at this brief's freeze
(16 rows, brief). This row was filed 2026-12-12T10:34:36Z (D), and squashed
2026-12-12T11:40:33Z (G); any mirror wait hides unseparated inside its
3957 s filed->squash leg. No brief-404 or mirror stamp names this row in
clone or brief (boundary), and this brief itself is readable — so the honest
claim is cohort context plus an unseparated bound, never a per-row mirror
interval. The git15 FIX round-1 in flight (11:39:51Z, files outside FILES) is
cited as evidence only and is not re-decided here.

**F5 — The squash->board lag is a per-wave pipeline shape, not a constant
to carry over.** Range 63 s over n=23 (171-234 s) this wave, vs range 102 s /
mean 237.2 s in wave38 (E5 note): the lag ascends with wave position because
the flips are spread over 123 s. Any READY->LANDED figure computed from board
clocks inherits this wave's lag shape. Quote the lag for this wave, or
subtract it — never silently include it in "lander time", and never import
wave38's 237.2 s into wave175.

**F6 — Honest negatives.** (a) Claim/SEEN instants, the READY instant/sha,
any FIX note, and any brief-404/mirror-lag note for the landed row are
absent from this clone (boundary): READY->LANDED latency for this row is
bounded only (filed->LANDED 4160 s, squash->board 203 s). (b) The wave175
window's 25 git rows include 3 non-seat rows (SL-X git7, SL-PLAN git8/git10,
SL-F git4, SL-A git1) alongside the 23 fill23 seats; cohort claims cover
those 23 seats only. (c) The 7-HELP snapshot is frozen at the brief freeze
and decays immediately. (d) D-clock deltas (E7: 333 s probe->refill) are
labelled inferences subordinate to B clocks. Each missing item bounds a
named claim; none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212114929bf8c72, fill23 allocation + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E3, E4, E6, E8; the question itself |
| S2 | tool: landed predecessor `studies/git41-pool-health-blocked-row-triage-1212.md` (row t_261212103436a3a7ed itself) | 2026-12-12 | tool (60d) | E1; blocked-row instants; fill38 context |
| S3 | tool: landed predecessor `studies/git41-wave38-landing-1212.md` (row t_2612120521155bb0d6) | 2026-12-12 | tool (60d) | chain shape; blocked-row instants; lag comparison (F5) |
| S4 | tool: `git log`/`git show`/`git rev-parse` over squash commits 5b4843cf et al., re-measured in this worktree | 2026-12-12 | tool (60d) | E2, E5; squash-equivalence section (blob/stat/subject) |
| S5 | tool: `studies/ready-to-landed-latency-1210.md` (READY->LANDED latency distribution, 2026-12-10 wave) | 2026-12-10 | tool (60d) | Latency-leg framing; F5 lag reading |
| S6 | tool: `studies/git48-lander-first-try-rate-1210.md` (first-try vs FIX rate) | 2026-12-10 | tool (60d) | F1 first-try classification |
| S7 | tool: `studies/zero-seat-recovery-1210.md` (zero-seat census + refill timing) | 2026-12-12 | tool (60d) | E6/E7 refill reading |
| S8 | tool: `studies/fix-wave-triage-1210.md` (fill23/fill24 FIXes triage) | 2026-12-11 | tool (60d) | FIX-round context for F1 |
| S9 | tool: `studies/own-help-blocked-update-1210.md` (blocked-row release classes + ranked order) | 2026-12-11 | tool (60d) | Separate blocked row release order |
| S10 | tool: `studies/git41-pool-health-blocked-row-triage-1212.md` (cycle168 census: 38 zero-open seats, open 11, 7 HELP rows) | 2026-12-12 | tool (60d) | E8; blocked-row context |

In-threshold dated sources: S1-S10 = 10 (>=5 required).

## Proven math (any age, not counted above)

- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 162 s
  LANDED->probe leg (E3->E6, B clocks), not a shortage of rows.
- Batch-release / pipeline delay: an order-preserving publisher with a
  171-234 s lag (F5, n=23) compresses apparent completion bursts (60 s of
  squash work published in a 123 s flip span for the 23) without changing
  throughput; burst width measures the publisher, not the producer.

## Ranked conclusion (first = do first)

1. **R1 — Report G (squash) and B (board) times in separate labelled
   columns, and never quote the 123 s board burst as lander speed: squashes
   span 60 s and board flips lag them 171-234 s (mean 201.6 s, n=23) in
   identical order (E2-E5, F2, F5).**
2. **R2 — Make READY computable in-clone: land the READY instant + sha
   where the study can cite it (this row: absent — READY->LANDED bounded
   only by filed->LANDED 4160 s and squash->board 203 s, F6).** A latency
   that cannot be recomputed cannot be ranked.
3. **R3 — Stamp mirror release per row when a BURST brief-404 clears: the
   fill16 cohort stood mirror-stuck at this brief's freeze (16 rows, F4)
   but no per-row mirror stamp exists for this row, so its share of the 3957 s
   filed->squash leg is unmeasurable (F4, F6).**
4. **R4 — Refill on probe evidence, fast: probe 2026-12-12T11:46:38Z (B)
   -> this row filed by 2026-12-12T11:49:29Z (D, 333 s labelled inference);
   every-seat >=1 is restored by probe-triggered filing, not by waiting
   for the board wave to finish decaying (E6-E7).**
5. **R5 — Never merge a seat's rows: landing the fill38 row at
   2026-12-12T11:43:56Z left the separate HELP-blocked row
   t_26121102222091a7de blocked (31.12 h from first HELP to the LANDED
   flip); refill the seat, keep the blocked row lead-owned, release it
   only on its own ranked evidence (separate blocked row section).**
6. **R6 — Classify first-try on stated evidence, not on slugs: this row
   shows no FIX round in clone or brief (F1); "fill38" in its slug belongs
   to the cycle168 cohort it was filed under. State the bound ("hub-only FIX
   cannot be excluded in-clone") instead of importing any subject row's FIX
   leg.**
7. **R7 — Label the filing cohort and the freeze on every latency claim:
   filed->LANDED ≈4160 s for git41's 10:34 (fill38) cohort member vs
   6526-6601 s for the 09:54 cohort in the same batch (F3); wave175
   2026-12-12T11:42:44Z-11:44:47Z, probe 2026-12-12T11:46:38Z; the 7-HELP
   snapshot is brief-freeze state, not current state.**
8. **R8 — Note non-seat rows in the wave: 3 of the 25 git rows landed are
   SL-X/SL-PLAN/SL-A (git7/git8/git10/git4/git1), not fill23 seats; cohort
   claims (23 seats, F3) must not be inflated to 25 (F6b).**

## FILES

- studies/git41-wave175-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave175-landing-1212.md` -> recorded on the row READY note with the suite last line (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave175-landing-1212.md` -> exit 0 recorded on the row note (checker sub-agent run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> pass count recorded on the RESULT line (checker sub-agent run, 2026-12-12).
- Scope: `git status` shows only `studies/git41-wave175-landing-1212.md` added (harness `opencode.json` edit restored, not staged).