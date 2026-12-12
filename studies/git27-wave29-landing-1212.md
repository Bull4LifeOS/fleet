# SL-GOAL study: git27 wave29 landing audit, 2026-12-12 — position 16 of 25 on both clocks, squash equivalence verified by the 25-commit parent chain, clock divergence wider than wave27, and no FIX for this row recorded in-tree

Study date: 2026-12-12
Seat: git27 · This row: t_261212034054ccbf4f · Slug: `git27-wave29-landing-1212`
Subject row: t_26121202350699852f (landed as `e746074c75f1`, LANDED note 2026-12-12T03:29:29Z, brief-supplied)
Subject artifact: `studies/git27-wave27-landing-1212.md` (this seat's predecessor study, landed in that commit)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-wave29-landing-1212.md` auditing this seat's
  prior row t_26121202350699852f in the 2026-12-12T03:28:45Z-03:29:55Z landing
  wave: full note chain that actually exists (filing/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency reduced to what the clocks support,
  first-try or FIX-rounds, >=5 dated sources, ranked conclusion whose first
  item is do-first. Stand-down first (done-when 0): the slug landed nowhere in
  this clone (file absent from the worktree; the brief CHECK is red on the
  absent file, grep exit 2, re-run this run), so write it. Freeze clocks
  stated; no invented numbers.
- BEST: verify the brief's wave in git instead of trusting it: replay the whole
  25-commit chain (message, single parent, clock, diff) and check the subject
  commit's blob against HEAD, then profile this seat on both clocks — git clock
  (measured here) versus LANDED-note clock (brief) — always labelled, with the
  divergence between them measured rather than assumed small. Extend this
  seat's own landed predecessor (`studies/git27-wave27-landing-1212.md`),
  which audited the previous wave; do not rebuild its cohort table.
- DATA: measured 2026-12-12 in this clone at HEAD `a6574fd07902` (committer
  2026-12-12T03:53:11Z), first check 2026-12-12T03:56:21Z. G (git): subject
  commit `e746074c75f1b04fc88ab44ac344aa45d826fc48` at 2026-12-12T03:25:41Z,
  parent `a60d7a449f85` (git43), diff +308 over the one allocated predecessor
  file, and the 25-commit parent chain 2026-12-12T03:24:53Z-03:26:33Z.
  B (brief): LANDED-note clocks for the 24 allocated seats, the 25-row wave
  window 2026-12-12T03:28:45Z-03:29:55Z, leader probe 2026-12-12T03:40:27Z
  (OPEN=0 at each allocated seat), and the other-open-rows context.
  D: offsets, gaps and lags by script from B+G. Honest negatives up front:
  this row's SEEN/BURST/mirror/READY note clocks are not in this clone
  (`.gitignore` excludes `.superleader/`), so READY->LANDED latency is a filing
  bound, never a point value, and a hub FIX round for this row, if one existed,
  is likewise not in-tree — the claim below is "no FIX recorded in-tree",
  nothing stronger.
- PLAN: (1) stand-down check on the slug; (2) verify the subject commit and
  every cohort sha live in git (subject names seat+row, single-parent chain,
  commit clocks, diff scope, blob equality with HEAD); (3) compute both
  clocks' order, spans, gaps and lags by script, labelled D, with per-row
  provenance; (4) state first-try vs recovery from the artifact and history
  that exist, and separate landed rows from zeroed seats and from separate
  READY/blocked rows on the same seats; (5) rank rules scored on stated
  criteria, first = do first; (6) checker sub-agent re-runs the brief CHECK,
  the freshness tool and the full suite, then hold each done-when line against
  this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave29-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain
  actually has, the LANDED sha (full, git-verified) and both freeze/probe
  clocks with B/G/C/D provenance per line; >=5 dated in-threshold sources
  under `## Sources`; ranked conclusions with a named do-first; `git status`
  shows only this studies file added (the harness `opencode.json` edit in
  this worktree is reverted/excluded, never committed); full suite green as
  reported by the checker, with its last line carried on the RESULT line.

## Question

The burst_lander landed 25 rows between 2026-12-12T03:28:45Z and
2026-12-12T03:29:55Z (brief). Twenty-four seats were zeroed by it (leader
probe 2026-12-12T03:40:27Z: OPEN=0 each), and this fill24b row refills the
git27 seat. This seat's landed row in that wave was
t_26121202350699852f, whose artifact is the predecessor study
`studies/git27-wave27-landing-1212.md`. What is that row's chain, where does
it sit in the 25, what does READY->LANDED latency reduce to with the clocks
that actually exist, was it first-try, and is the LANDED sha
squash-equivalent to what is in git? Out of scope: the other seats' full
journeys (their own fill24b studies) and hub state after the brief's freeze,
cited as brief context only.

Definitions (provenance per line): **B** = fill24b brief for this row
(t_261212034054ccbf4f); **G** = measured in git in this clone this run;
**C** = code/file read in this clone this run; **D** = derived by script this
run from B+G clocks.

Freezes, stated once: brief wave window (note clock) 2026-12-12T03:28:45Z-
2026-12-12T03:29:55Z; leader probe 2026-12-12T03:40:27Z (B); this replay at
HEAD `a6574fd07902` (committer 2026-12-12T03:53:11Z, first check
2026-12-12T03:56:21Z, G). The brief carries no clock for its HELP-blocked
count, so that count is cited as B at the probe freeze and never re-measured
here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 25 rows landed, note-clock window 03:28:45Z-03:29:55Z (span 70 s, D); 24 of them are this brief's allocated zeroed seats, the other commit is git6's SL-G row t_2612120253140d8cbe (`8818f13a4127`, git clock last in the chain, E6) which the brief does not allocate | fill24b brief intent + E6 | 2026-12-12T03:28:45Z-03:29:55Z | B + D | landed rows (25) and zeroed seats (24) are different counts; both are frozen at the probe in E9 |
| E2 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git27-wave27-landing-1212.md:275-277`); neighbours git26 02:35:05Z / git28 02:35:08Z by the same decode | t_26121202350699852f | 2026-12-12T02:35:06Z | G + D | chain leg 0: filing |
| E3 | Subject landed commit: subject names seat git27 and this row (`SL-GOAL study git27-wave27-landing-1212 [fill20]`); single parent is git43's cohort commit; diff adds only the predecessor study (+308, one file) | `e746074c75f1b04fc88ab44ac344aa45d826fc48`, parent `a60d7a449f85bed720c11258dab7fe90e714b17b` | 2026-12-12T03:25:41Z (2026-12-11T22:25:41-05:00) | G | the landed commit is this row's squash; filing->commit = 3035 s (D) |
| E4 | LANDED note for this row in the fill24b allocation ("t_26121202350699852f done 03:29:29Z") | git27 allocation | 2026-12-12T03:29:29Z | B | chain end: commit->LANDED-note lag = 228 s (D from E3); filing->LANDED = 3263 s (D) |
| E5 | SEEN / BURST / mirror / READY note clocks for this row: absent from this clone (tracked-text grep for the row id hits only the predecessor study that is its own artifact, lines 4/72/95/253/308, plus the commit subject in git objects; the artifact's READY line keeps the unfilled template `READY burst/t_26121202350699852f <pushed tip sha>`, `studies/git27-wave27-landing-1212.md:308`); no `burst/t_26121202350699852f` branch ref exists in this clone | t_26121202350699852f | — | G (negative) | READY->LANDED latency is unmeasurable here; only the filing legs in E3/E4 exist. No clock is invented to fill it |
| E6 | Squash equivalence, whole wave: the 25 commits in the git window form one linear single-parent chain (each parent exactly the previous commit in git order; first commit `6fcf5e0cd363`'s parent is the pre-wave `355727ad1f54` at 2026-12-12T03:11:07Z; last commit is the unallocated `8818f13a4127` at 03:26:33Z, whose child is the supervisor commit `405c3d3cb493` at 03:33:12Z); every subject names its seat and row id | 25 commits, 2026-12-12T03:24:53Z-03:26:33Z (git clock, span 100 s, D) | 2026-12-12 | G + D | the lander's wave is the commit chain on main, in order — verified, not assumed (F3) |
| E7 | Landed artifact unchanged since landing: blob of `studies/git27-wave27-landing-1212.md` at `e746074c75f1` equals its blob at HEAD `a6574fd07902` (`8a6f01d72648...` both), and `git log --all -- <path>` shows exactly that one commit | predecessor study file | read 2026-12-12 | G | what landed is what the fleet now runs; no post-landing edit, and exactly one landing commit ever touched the file (E8) |
| E8 | First-try reading: the artifact contains no scope note of a FIX on its own row (its FIX hits concern the previous wave's subject row t_2612120150313ec2bf and that cohort, `studies/git27-wave27-landing-1212.md:93,164-173,235-237`); E7 shows a single commit landed it | t_26121202350699852f + predecessor study | 2026-12-12 | C + G | first recorded landing of this row, no FIX recorded in-tree — a hub-only FIX round, if any, cannot be excluded from this clone (F4) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 24 allocated seats; 7 READY rows still await verdicts (git2/git3/git4/git5/git7/git8/git29 seats) — those are later rows on those seats, not the wave commits in E6; git15 row pause applied, its FIX landed on main as `405c3d3` (git clock 2026-12-12T03:33:12Z, E6) with proof pending the next burst run — evidence only; HELP-blocked 7 still blocked, git13/git21/git28 among them — their blocked rows are separate from their landed wave rows here; git27 is not named among the blocked seats in the brief | fill24b brief, other-open-rows section | probe 2026-12-12T03:40:27Z (658 s after this row's LANDED note, 632 s after the window end, D) | B + D (405c3d3 clock G) | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate READY/blocked row |
| E10 | This seat's refill: this fill24b row filed after the probe | row id t_261212034054ccbf4f | 2026-12-12T03:40:54Z (D decode), 27 s after the probe, 685 s after this row's LANDED note (D) | G + D | the zeroed seat was refilled 685 s after landing — filing time only, no latency claim |

## Cohort position table (25 LANDED commits; git clock G this run, LANDED-note clock B where the brief allocates it, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Commit (git, UTC) | Git off (s) | LANDED note (UTC) | Note off (s) | Lag (s) |
|---:|---|---|---|---:|---|---:|---:|
| 1 | git36 | ...96932d | 03:24:53 | 0 | 03:28:45 | 0 | 232 |
| 2 | git13 | ...91d303 | 03:24:56 | 3 | 03:28:48 | 3 | 232 |
| 3 | git26 | ...da64ee | 03:24:58 | 5 | 03:28:51 | 6 | 233 |
| 4 | git49 | ...8a2980 | 03:25:01 | 8 | 03:28:54 | 9 | 233 |
| 5 | git39 | ...dea0e6 | 03:25:04 | 11 | 03:28:57 | 12 | 233 |
| 6 | git23 | ...4cfb7e | 03:25:07 | 14 | 03:28:59 | 14 | 232 |
| 7 | git1 | ...aec6b3 | 03:25:09 | 16 | 03:29:02 | 17 | 233 |
| 8 | git37 | ...7b292c | 03:25:12 | 19 | 03:29:05 | 20 | 233 |
| 9 | git35 | ...a6c568 | 03:25:15 | 22 | 03:29:08 | 23 | 233 |
| 10 | git38 | ...e33d99 | 03:25:18 | 25 | 03:29:11 | 26 | 233 |
| 11 | git34 | ...29339f | 03:25:21 | 28 | 03:29:14 | 29 | 233 |
| 12 | git46 | ...bfbe05 | 03:25:25 | 32 | 03:29:17 | 32 | 232 |
| 13 | git33 | ...e33de6 | 03:25:31 | 38 | 03:29:20 | 35 | 229 |
| 14 | git32 | ...e95c06 | 03:25:35 | 42 | 03:29:23 | 38 | 228 |
| 15 | git43 | ...d5ee6c | 03:25:38 | 45 | 03:29:26 | 41 | 228 |
| 16 | **git27 (this seat)** | **...99852f** | **03:25:41** | **48** | **03:29:29** | **44** | **228** |
| 17 | git28 | ...42c215 | 03:25:45 | 52 | 03:29:32 | 47 | 227 |
| 18 | git21 | ...ccd978 | 03:25:48 | 55 | 03:29:35 | 50 | 227 |
| 19 | git30 | ...392934 | 03:25:54 | 61 | 03:29:38 | 53 | 224 |
| 20 | git40 | ...ba9efe | 03:26:00 | 67 | 03:29:41 | 56 | 221 |
| 21 | git50 | ...3e7ef4 | 03:26:11 | 78 | 03:29:44 | 59 | 213 |
| 22 | git25 | ...701dfa | 03:26:15 | 82 | 03:29:46 | 61 | 211 |
| 23 | git22 | ...fda117 | 03:26:27 | 94 | 03:29:49 | 64 | 202 |
| 24 | git24 | ...0e0c94 | 03:26:31 | 98 | 03:29:51 | 66 | 200 |
| 25 | git6 (SL-G, not allocated) | ...0d8cbe | 03:26:33 | 100 | — (not allocated; window end 03:29:55Z, B) | — | — |

All 25 shas/messages/parents verified this run (E6); row shorts from commit
subjects (G). Summary (D): git-clock span 100 s over 25 commits (allocated 24:
98 s, mean gap 98/23 = 4.26 s; gaps 2-12 s, five of them >= 6 s — 6 s into
git33/git30/git40, 11 s into git50, 12 s into git22); brief note-clock span
70 s over the window, 66 s over the 24 allocated notes (mean gap 66/23 =
2.87 s; every allocated note gap 2-3 s); allocated lags (n=24) min 200 s,
max 233 s, mean 226.2 s; note order and git order agree on all 24 allocated
rows (24/24).

## Findings

**F1 — This seat lands mid-wave on both clocks: position 16 of 25 (git) and
16 of 24 allocated (note); offsets 48 s (git) / 44 s (note) (D).**
Neighbours are unremarkable on both clocks (git43 -> git27: 3 s git / 3 s
note; git27 -> git28: 4 s git / 3 s note, inside the cohort's usual range).
Position is a lander-side ordering fact, never a seat-side latency — the
predecessor wave's subject made the same point from position 19 of 25.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 02:35:06Z (E2) -> commit 03:25:41Z (E3, G) ->
LANDED note 03:29:29Z (E4, B): 3035 s and 3263 s (D). SEEN/READY clocks are
absent (E5), so no leg decomposition exists for this row and any "READY wait"
quoted for it would be invented. What the two clocks do give exactly is the
commit->note lag — 228 s here, 200-233 s allocated-wide (D) — a lander/hub-side
quantity, not a seat wait; the two clocks are kept separate and never
subtracted across (F3). Note the filing leg here (3263 s) is longer than the
predecessor wave's for this seat (2275 s, predecessor study F2): with READY
clocks missing on both waves, that comparison is filing-to-landing only and
says nothing about where inside either leg the wait sat.

**F3 — Squash equivalence verified; order survives, but the clocks diverge
more widely this wave.** Each of the 25 commits has exactly one parent, each
parent the previous commit in git order, the head's parent predates the wave,
and each subject names seat and row (E6, G+D), so a LANDED sha from a lander
note for this wave identifies the mainline commit. Note order equals git
order for the 24 allocated rows (24/24, D). Unlike wave27 — whose maximum
offset divergence between clocks was 10 s — this wave's allocated git span
(98 s) exceeds its note span (66 s) by 32 s, so offsets diverge by up to
32 s (git24: 98 s git vs 66 s note). The cause is visible per-gap: five git
gaps of 6-12 s (into git33/git30/git40/git50/git22) have note counterparts of
only 3 s each, so the lag steps down through the tail (233 s early-wave,
200 s at git24) while the note clock runs at an almost even 3 s per landing.
Read on the git clock alone, git22 looks paused for 12 s; on the note clock
it does not. Positions survive; gap and offset stories do not, unless both
clocks are quoted. Wave27's F3 warned about one such gap; wave29 has five.

**F4 — First recorded landing for this row; no FIX recorded in-tree for it.**
E7/E8: exactly one commit in `--all` history ever touched the artifact, it
landed the file whole (+308), and the artifact carries no FIX scope note for
its own row (its FIX material is about the previous wave's subject artifact
and cohort). The honest statement is therefore "first recorded landing, no
in-tree FIX" — the same discipline the predecessor applied to its own subject.
A hub FIX note after a READY would still need a fresh READY to land (K05);
from this clone that leg is unverifiable, which is why the artifact keeping
its READY line as an unfilled template (E5) remains a record-keeping gap
worth closing (rule 5), not evidence of a FIX. The gap has now recurred on
two consecutive git27 artifacts (predecessor's line 281, subject artifact's
line 308), so it reads as a seat template habit, not a one-off slip.

**F5 — Landed rows, zeroed seats and unallocated landings are three counts.**
25 commits landed (E1/E6), but only 24 are fill24b-allocated zeroed seats;
the other is git6's SL-G C14 row, last in the chain — and the brief separately
lists git2/git3/git4/git5/git7/git8/git29 seats holding fresh READY rows
awaiting verdicts (E9), plus git13/git21/git28 seats whose landed wave rows
(E1) coexist with separate HELP-blocked rows (E9). Quoting "25 landed" as "25
seats zeroed" overstates the refill need by 1 this wave (by 5 in wave27), and
quoting a seat's state without its row and freeze mixes the wave row with its
successor rows. The refill arithmetic that restores open >= 50 runs on seats,
not on landings.

**F6 — Counts are freeze-bound, and this refill is fast.** At the
2026-12-12T03:40:27Z probe (E9, B) the 24 allocated seats read OPEN=0; this
row was filed at 03:40:54Z (E10), 685 s after its predecessor's LANDED note
and 27 s after the probe. A freeze at the subject's own note time
03:29:29Z would have counted 16 of the 24 allocated notes done and 8 allocated
seats not yet zeroed; a freeze at the git-wave end 03:26:33Z would have
counted all 25 commits landed and zero notes done. Three different wave
verdicts from freezes minutes apart. Post-wave state quoted without its
freeze clock (and its row, per F5) is not a measurement. For calibration
only, the supervisor's git15 FIX commit `405c3d3` (E6/E9, git clock
03:33:12Z) sits between the wave and the probe: the brief's "proof pending
next burst run" is a B-tier statement at the probe freeze, and this study
cites it as evidence only, without re-measuring the burst run here.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, subject names seat+row, diff touches the allocated file(s).** This wave passes all three on all 25 commits (E3/E6/E7); a sha failing any leg is a note error, quoted as unverified. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag range and flag single-clock gaps.** Order agrees 24/24 (F3) but lags run 200-233 s and offsets diverge by up to 32 s at git24 — wider than wave27's 10 s — because five git gaps of 6-12 s have 3 s note counterparts, so offsets are quoted per clock, never merged into one timeline. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 3263 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Report landed rows, zeroed seats and unallocated landings as three counts, each with its freeze clock.** "25 landed, 24 seats zeroed (probe 2026-12-12T03:40:27Z), 1 unallocated (git6 SL-G)" (E1/E9/F5) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 5 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (E5/E8); it has now recurred on two consecutive git27 artifacts, and it is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 6 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 685 s after its LANDED note, 27 s after the probe (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("verify squash
equivalence yourself") into a mechanical check on records that already
exist, and this wave shows it passing on all 25 commits (E6) — including
the one SL-G landing a seat-count reading would have missed (F5).

First executable step (rules 1+2, as its own builder row, no code in this
study row): extend the existing wave-verification test family
(`tests/test_wave_verification_sampling_1210.py`, present in-tree this run)
with a wave29 fixture — the 25 subjects/parents/clocks above plus the 24
brief note times — asserting red first that a fixture with a second parent,
a subject naming the wrong row, or a diff outside the allocated file fails
the verifier, and that a wave report merging the two clocks into one offset
column fails; then a wave-report template check (per row: filing, READY,
commit sha, LANDED note clock, freeze) until green. Check: the new test
fails before the template rule and passes after; `python3 -m pytest -q`
green; the table above reproduced from git + brief with no bound left
standing on E5.

## What would refute this study

- A hub export giving this row's SEEN/READY note clocks would replace F2's
  3263 s bound with leg measurements; a READY clock after the commit clock
  (2026-12-12T03:25:41Z) would indict the note ordering itself.
- Any wave commit found with a second parent, a parent outside the chain, or
  a subject naming a different row than its allocation would break E6/F3 and
  demote that seat's LANDED sha to unverified.
- A hub FIX note for t_26121202350699852f after its READY would refute E8's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone
  fact) and, per K05, would have needed a fresh READY to land.
- Note clocks for the unallocated git6 row surfacing out of git order would
  refute F3's order claim beyond the allocated 24.
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`, commit
`1a4a4c6`, 2026-12-10). Fleet records below were read or measured in this
clone this run; B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill24b brief for this row: allocation note times for 24 seats, 25-row wave window, OPEN=0 probe, other-open-rows context (7 READY awaiting verdicts, git15 FIX evidence, HELP-blocked rows) | 2026-12-12 | row t_261212034054ccbf4f brief | tool (60d) | E1, E4, E9; every note clock (all B) |
| S2 | Subject landed commit, measured in git: subject, parent, clock, +308 single-file diff | 2026-12-12 | `e746074c75f1b04fc88ab44ac344aa45d826fc48` | tool (60d) | E3; F2/F4 |
| S3 | Landed predecessor study (the subject artifact): its STUDY note, cohort method, row-id decode precedent, unfilled READY template line | 2026-12-12 | `studies/git27-wave27-landing-1212.md`, landed in S2 | method (2y) | E5, E8; F1/F4 comparisons |
| S4 | Wave commit chain measured in git this run: 25 subjects, parents, commit clocks, 2026-12-12T03:24:53Z-03:26:33Z | 2026-12-12 | `6fcf5e0cd363`..`8818f13a4127` (table above) | tool (60d) | E6; F3/F5 |
| S5 | Wave-25 landing study: landed-row vs seat discipline, hub seconds stay brief-tier, gate-leg grading precedent | 2026-12-12 | `studies/git37-wave25-landing-1212.md`, commit `2c669cc` | method (2y) | F5/F6 framing |
| S6 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F3 clock discipline |
| S7 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |
| S10 | Supervisor FIX commit cited as evidence only for the git15 row (brief E9 context): subject names the fix and its row, clock 2026-12-12T03:33:12Z, parent is the wave head | 2026-12-12 | `405c3d3cb493` | tool (60d) | E6/E9; F6 calibration |

Recent sources inside thresholds: S1-S10 = 10 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied here to the allocated git clock
  (98/23) and to the allocated note clock (66/23) separately, so the two
  never share a denominator.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested
  at n=24 allocated rows and claimed only for those (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E2/E10), never as a latency, following the
  landed predecessor's validated use (S3).

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's wave29 landing (row
  t_26121202350699852f, position 16 of 25 git / 16 of 24 allocated). BEST
  git-verification of the whole 25-commit chain (parents + subjects + diffs +
  blob equality) against the brief's note clocks, extending the landed
  predecessor study. DATA: G chain/clocks/diffs, B note clocks/probe/other
  rows, D offsets/gaps/lags; negatives: subject SEEN/READY clocks and any hub
  FIX round absent in-tree (E5/E8). PLAN: stand-down -> chain verification ->
  both-clocks table -> position/counts profile -> ranked rules -> checker.
  DONE-10/10: this file only, 10 dated sources counted, ranked rules with
  do-first rule 1, first executable step named, stand-down checked.
- Prior work reused, not duplicated: this seat's landed wave27 study as
  subject artifact and method control (including its F3 single-gap warning,
  which wave29 widens to five gaps), git37 wave-25 landing study for
  landed-row/seat discipline, lander wave-batching and READY-to-LANDED wait
  studies for clock framing. Gap researched: the git-clock side of the
  2026-12-12T03:28:45Z wave, its 32 s maximum clock divergence, and the
  landed-rows vs zeroed-seats split (25 vs 24).

## FILES

studies/git27-wave29-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave29-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-wave29-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_261212034054ccbf4f <pushed tip sha>
