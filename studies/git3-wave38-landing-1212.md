# git3 wave38 landing: row t_261212054905446b27 -> e6349b83, note chain and latency

Study date: 2026-12-12
Seat / audited row: git3 / t_261212054905446b27 (SL-GOAL fill23,
cycle146 replacements; landed commit
e6349b8397b415003548adf977c7836c15a8af7e, 1 file
`studies/git3-wave35-landing-1212.md` +248/-0)
This row: t_2612120647522795f7 (SL-GOAL fill21c, cycle151 replacements)
Slug: studies/git3-wave38-landing-1212.md

Freeze times: audited row filed 2026-12-12T05:49:05Z (row-id decode, D);
landed commit 2026-12-12T06:27:09Z (G, git); done/LANDED
2026-12-12T06:30:20Z (B, fill21c brief allocation); twenty-one allocated
done flips 2026-12-12T06:29:22Z-06:30:23Z (B); leader probe
2026-12-12T06:47:42Z, OPEN=0 on the zeroed seats (B); this row filed
2026-12-12T06:47:52Z (row-id decode, D). Freeze measured
2026-12-12T06:58:05Z (`date -u` this run).
Base HEAD 406e28280acdd68a4f510f0145e637b0b03983a1, committer
2026-12-12T06:53:20Z, measured this run.
Provenance tiers: **B** brief-supplied, **G** measured in git/code this run,
**D** derived by stdlib `datetime` from quoted clocks.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note
lives in this, the row's only file, as the landed study rows do.
Stand-down check: this slug was absent from `studies/` and no commit named
it at freeze (G, this run: `git log --all -- studies/git3-wave38-landing-1212.md`
empty, `--grep=wave38` empty) — write, do not stand down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row t_261212054905446b27: full
  note chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, brief-404/mirror lag if
  any; verify the landed commit myself, never from note text alone.
  Done-when: evidence table with row ids + timestamps, >= 5 dated sources,
  ranked conclusion (first = do first), this file only, brief CHECK
  grep >= 5, READY with branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git: one commit names
  this row in its subject, touches only the one study file, and is an
  ancestor of HEAD with no later touch on that file in HEAD history. The
  wave is unusually clean: exactly 21 commits in the apply window, a
  single parent chain, apply order == flip order. The hub note instants
  (claim/SEEN/mirror/READY/FIX) are not in this checkout, so the honest
  deliverable is measured legs plus a named bracket for READY — never an
  invented READY time.
- **DATA**: Brief clocks (B): done 2026-12-12T06:30:20Z, allocated wave
  2026-12-12T06:29:22Z-06:30:23Z, probe 2026-12-12T06:47:42Z OPEN=0.
  Git clocks (G, this run): commit e6349b83 at 2026-12-12T06:27:09Z,
  parent c3fe99be; 21 applies 2026-12-12T06:24:38Z-06:27:21Z in one linear
  chain. Code (G): `notes_of` drops each event's `at`
  (`burst/supervisor.py:102-106`); row keys already include `claimed_at`
  (`superleader/fleet_aging.py:10,34`).
- **PLAN**: (1) stand-down check: slug absent, no landed commit names it
  (measured 2026-12-12); (2) pin filing from row-id digits, commit + apply
  order from git parents, done from the brief; (3) verify ancestry + empty
  file diff/log to HEAD; (4) compute every leg with stdlib `datetime`,
  bracket READY -> LANDED; (5) first-try by searching all refs for commits
  naming each of the 21 allocated rows; (6) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED
  sha); READY->LANDED a measured value or an explicit bracket with bounds
  named; first-try verdict with its search stated; >= 5 dated sources;
  ranked conclusion; CHECK grep measured; one file only in git status.

## Question

The fill21c allocation exists because the burst lander flipped 21 git
rows done on 2026-12-12 (done_at 06:29:22Z-06:30:23Z for the 21 allocated
seats, B), zeroing those seats, and the leader probed OPEN=0 at
06:47:42Z (B). The common audit for this seat: reconstruct row
t_261212054905446b27's chain from filing to LANDED, measure
READY->LANDED, price any brief-404/mirror leg the checkout allows, and
say whether it landed first-try. This seat has no separate blocked row
in the allocation (contrast git21/git29/git41, B).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212054905` parsed YYMMDDHHMMSS (house encoding, e.g. `studies/git3-wave35-landing-1212.md:82` read 2026-12-12) | t_261212054905446b27 | 2026-12-12T05:49:05Z | D/G | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `e6349b8397b415003548adf977c7836c15a8af7e`, subject `SL-GOAL study git3-wave35-landing-1212 [fill23] (burst agent git3, row t_261212054905446b27)`, single parent c3fe99be, 1 file +248/-0 (`studies/git3-wave35-landing-1212.md` only) | audited row | 2026-12-12T06:27:09Z (git `2026-12-12T01:27:09-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with row id kept in subject |
| E3 | Content check: e6349b83 is an ancestor of HEAD 406e2828; `git log e6349b83..HEAD -- <file>` empty and diff to HEAD on the file is 0 lines | main chain | measured 2026-12-12 | G (this run) | landed content == HEAD content; no later HEAD commit touched the file. Equivalence to the original branch sha is unverifiable here (no ref survives) |
| E4 | Done/LANDED for the audited row | t_261212054905446b27 | 2026-12-12T06:30:20Z | B (fill21c brief, git3 allocation line) | commit -> done leg = 191 s (D, E2/E4); 20th of 21 allocated flips |
| E5 | Apply cadence: 21 squashes 06:24:38Z-06:27:21Z in one linear parent chain (20/20 links checked this run); gaps 4/8/9/11/5/12/8/9/6/5/6/8/4/9/6/6/5/15/15/12 s; this row is 20th of 21 applied; no non-allocated commit lands in the window (`git log --all` window count = 21, G this run) | main chain | 2026-12-12T06:24:38Z-06:27:21Z | G (`git log` window + parent check, this run) | 163 s apply span; apply order is the sequencing clock |
| E6 | Done wave (allocated 21): flips 06:29:22Z (git24, first) .. 06:30:23Z (git6, last), 61 s span, gaps 2/3/2/3/3/2/4/2/3/4/2/5/4/4/3/4/3/3/2/3 s; per-row commit -> done legs 182-284 s (this row 191 s); flip order == apply order exactly, leg by leg in apply order 284/282/277/270/262/260/250/246/239/236/235/231/228/228/223/220/218/216/204/191/182 s | 21 git rows | 2026-12-12T06:29:22Z-06:30:23Z | B (fill21c brief) + G (E5) + D (legs) | batch flipper working in apply order; legs decline monotonically (non-increasing) 284 -> 182 s across the wave (D) |
| E7 | Claim/SEEN/mirror/READY/FIX note instants for the audited row are absent from this checkout: tree grep for the row id hits only the landed wave35 study's own header/census/source lines (`studies/git3-wave35-landing-1212.md:7,82,174`); `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:102-106` | code read 2026-12-12 | G/C | claim/READY/mirror legs cannot be point values here; bracket only (below). No brief-404/BURST evidence for *this* row exists in the checkout — the fill21c brief's brief-404 hold names the claimed BURST pool rows (fill16b/fill5b), a different cohort |
| E8 | First-try search: `git log --all --oneline --grep=<row id>` returns exactly one commit for each of the 21 allocated rows (checked row by row this run; audited row: e6349b83 only) | all refs | measured 2026-12-12 | G (this run) | no second landing for any allocated row in git; a hub FIX answered before any land would leave no git trace |
| E9 | Two filing cohorts in one wave: 10 seats filed 05:49:05Z-05:49:42Z (git3/git6/git18/git21/git24/git27/git29/git30/git31/git35, row-id decode, D) with filed -> done 2393-2476 s; 11 seats filed 05:21:13Z-05:21:30Z (git38/git41/git42/git43/git44/git45/git46/git47/git48/git49/git50, D) with filed -> done 4094-4141 s (D from E1 method + E6) | 21 git rows | 2026-12-12T05:21:13Z-05:49:42Z | D/G + B | the ~1670 s filed -> done cluster gap is a filing-time offset, not seat-speed evidence; causes of the offset are not in this checkout (E7) |
| E10 | Zero-seat census and refile: LANDED 06:30:20Z -> probe 06:47:42Z OPEN=0 = 1042 s; -> this row filed 06:47:52Z = 1052 s; probe -> this row = 10 s | git3 seat / this row t_2612120647522795f7 | 2026-12-12T06:47:42Z / 06:47:52Z | B + D (E1 method) | replacement filed 10 s after the probe again; the census leg, not the filing leg, dominates the zero window (F6) |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T05:49:05Z -> unknown, inside [filed, commit] | bracket 0-2284 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 2284 s above | D (E1/E2/E7) |
| brief-404 -> mirror | not evidenced for this row; if any, inside [filed, commit] | unpriceable here (E7) | B/D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit) -> 2026-12-12T06:27:09Z | inside [0, 2284] s | D (E2/E7) |
| **READY -> LANDED** | unknown (>= filed, <= commit) -> 2026-12-12T06:30:20Z | **bracket 191-2475 s** (191 s iff READY sat at apply time; 2475 s iff READY at filing) | D (E1/E2/E4/E7) |
| filed -> commit | 2026-12-12T05:49:05Z -> 2026-12-12T06:27:09Z | **2284 s = 38m04s** | D (E1/E2) |
| commit -> done | 2026-12-12T06:27:09Z -> 2026-12-12T06:30:20Z | **191 s = 3m11s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T05:49:05Z -> 2026-12-12T06:30:20Z | **2475 s = 41m15s** | D (E1/E4) |
| LANDED -> probe | 2026-12-12T06:30:20Z -> 2026-12-12T06:47:42Z | 1042 s = 17m22s | D (E4/E10) |
| LANDED -> this row filed | 2026-12-12T06:30:20Z -> 2026-12-12T06:47:52Z | 1052 s = 17m32s | D (E4/E10) |

Note chain as far as this checkout proves it: filed 2026-12-12T05:49:05Z
(E1, decoded) -> [claim / SEEN / mirror / READY / FIX instants not in
checkout, E7; all inside the 2284 s filed->commit bracket] -> lander
squash applied 2026-12-12T06:27:09Z as e6349b83 (E2/E5) -> done/LANDED
2026-12-12T06:30:20Z (E4). Commit -> done is 191 s = 7.72% of
filed -> done (D, 2026-12-12) — close to the previous git3 cycle's
224 s of 3068 s (7.30%, `studies/git3-wave35-landing-1212.md:103-106`
read 2026-12-12), on a shorter total life.

## Findings

**F1 - 92.28% of this row's life is pre-commit; total life keeps
shrinking for this seat.** Filed -> commit is 2284 s of the 2475 s
total (D); commit -> done is 191 s = 7.72%. The previous two git3
cycles ran 2844 s / 224 s (wave35, 3068 s total) and 6377 s / 126 s
(wave33, 6503 s total) (`studies/git3-wave35-landing-1212.md:110-115`,
`studies/git3-wave33-landing-1212.md:76-96`, read 2026-12-12). This
row's total is the shortest yet (2475 s) while its flip share stays
~7-8%. Filed -> LANDED mostly measures queue + seat work before any
commit existed, so it must not be read as landing speed — and the flip
leg must not be read as seat work either (F2).

**F2 - Applies stream, flips batch, order agrees exactly, legs
decline.** 21 squashes applied in 163 s (06:24:38Z-06:27:21Z, E5); the
21 flips came 61 s apart as one wave (06:29:22Z-06:30:23Z, E6). First
flip is 284 s after first apply and 133 s after this row's apply (D).
Per-row commit -> done legs run 284, 282, 277, 270, 262, 260, 250, 246,
239, 236, 235, 231, 228, 228, 223, 220, 218, 216, 204, 191, 182 s (D,
E6) — a batch flipper whose per-row latency shrinks as the queue
drains, with one tied pair (228, 228). Flip order == apply order for
all 21, so sequencing claims should use git apply order; this row's
191 s leg (20th of 21) is lander-batch latency, not seat time.

**F3 - First-try: yes in git history for all 21 rows, unprovable on
the hub.** Exactly one commit names each allocated row across all refs
and no later HEAD commit touched this row's file (E8/E3), so nothing
landed twice and no FIX -> reland cycle is visible. A hub FIX answered
before first land leaves no trace in this checkout (E7), so first-try
is claimed only for landed history.

**F4 - The missing clock is a code shape, not missing data.** The board
keeps per-event `at` epochs, but `notes_of` drops them
(`burst/supervisor.py:104`, read 2026-12-12); the row schema already
carries `claimed_at` (`superleader/fleet_aging.py:10,34`). Same cause as
every bracketed leg in this study family (E7).

**F5 - No brief-404/mirror leg is evidenced for this row, and wave
totals split by filing cohort.** The fill21c brief attributes
brief-404 holds to the claimed BURST pool (B); for
t_261212054905446b27 the checkout carries no BURST/mirror note (E7).
What *is* measured: 11 seats filed ~1670 s earlier than the other 10
and their filed -> done totals cluster ~1650 s higher (E9) — an offset
carried through the land, not explained here. Any mirror wait sits
unpriced inside each row's bracket and cannot be separated from queue +
seat work here; no mirror-lag number is claimed for either cohort.

**F6 - The zero-seat window regressed on the census leg, while filing
after the probe stayed at 10 s.** LANDED -> probe is 1042 s here vs
289 s (wave35) and 371 s (wave33) (D, E10;
`studies/git3-wave35-landing-1212.md:149-155` read 2026-12-12).
LANDED -> this replacement row is 1052 s vs 299 s and 383 s. Probe ->
filing is 10 s for the third git3 cycle in a row (10 s wave35, 12 s
wave33). 1042 of the 1052 s window (99.0%, D) is probe wait; the filing
step itself is not the bottleneck — census cadence is.

**F7 - The audited artefact is this seat's own previous study.** The
landed file is `studies/git3-wave35-landing-1212.md` itself (E2), so
this audit closes a loop: the prior cycle's study landed first-try,
content-identical to HEAD (E3), and its own ranked rule 1 (export note
clocks) is still the open defect (F4). Study-on-study chains preserve
their evidence well; they do not fix clocks.

## Sources

All dated sources are this fleet's own records of 2026-12-12 (within 60
days); no external dated fact is needed — the subject is this fleet's
git history and the brief's clocks.

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | Landed commit e6349b83 (`git show -s --stat`), 1 file +248/-0, parent c3fe99be | 2026-12-12T06:27:09Z | E2: commit instant, squash shape, row id in subject |
| S2 | fill21c brief (this row t_2612120647522795f7): 21-row land, allocated done clocks, probe OPEN=0 | 2026-12-12 (probe 06:47:42Z) | E4/E6/E10: done clock, wave window, census clock |
| S3 | 21-commit apply window (`git log --all` 06:24Z-06:28Z + parent-chain check) | 2026-12-12T06:24:38Z-06:27:21Z | E5: 163 s apply span, linear chain, this row 20th of 21 |
| S4 | Ancestry + content check this run (ancestor of HEAD 406e2828, empty log/diff to HEAD) | measured 2026-12-12 | E3: landed content == HEAD content |
| S5 | First-try search this run (`git log --all --grep=<row id>` for all 21 allocated rows) | measured 2026-12-12 | E8: exactly one landing commit per row |
| S6 | `studies/git3-wave35-landing-1212.md` (this seat's previous cycle audit; legs 2844 s / 224 s / 289 s / 10 s) | landed 2026-12-12T06:27:09Z, read 2026-12-12 | F1/F6/F7 previous-cycle comparison; the audited file itself |
| S7 | `burst/supervisor.py:102-106`; `superleader/fleet_aging.py:10,34` | code read 2026-12-12 | E7/F4: `at` dropped by `notes_of`; `claimed_at` already a row key |
| S8 | `studies/git3-wave33-landing-1212.md` (two cycles back; legs 6377 s / 126 s / 371 s / 12 s) | landed 2026-12-12, read 2026-12-12 | F1/F6 trend: total life and census-leg comparison |

Dated-source tally: 8 sources, all 2026-12-12.

## Ranked conclusion (first = do first)

1. **Export the note clocks.** Carry each event's `at` (and row
   `claimed_at`) wherever notes are exported for audits, so filed ->
   claim -> READY -> LANDED is measured instead of bracketed. Winner,
   because F4 shows the data already exists on the board and only
   `notes_of` drops it (`burst/supervisor.py:104`); it is the single
   change that collapses every bracket in this study family — still
   open after being ranked first last cycle (F7).
2. **Trigger the census from the flip, not ~17 min after it.** LANDED
   -> probe was 1042 s here (99.0% of the zero window, F6) vs 289 s and
   371 s in the prior two git3 cycles, while probe -> filing held at
   10 s. Filing replacements off the lander flip event (or a census
   interval well under the flip cadence) attacks the measured leg;
   faster filing after the probe gains at most 10 s.
3. **Judge seats on filed -> commit, not filed -> LANDED.** Here that is
   2284 s vs the 2475 s total; the 191 s flip leg (F2) belongs to the
   lander batch and subtracting it keeps seat comparisons honest.
4. **Audit landing waves as batches, and split by filing cohort.**
   Applies spanned 163 s (21 rows) and flips 61 s, flip order == apply
   order, per-row legs 182-284 s declining (E5/E6); use git parent
   order for sequencing. And never compare filed -> done totals across
   cohorts filed ~1670 s apart in the same wave (E9/F5) — the offset
   is filing time, not seat speed.
5. **Do not assert a mirror leg without its clock.** No brief-404
   evidence exists for this row (F5) while the brief holds other rows
   for it; exporting BURST/mirror event `at` prices the leg where it
   actually occurred instead of smearing it across cohorts.
6. **Keep study-on-study chains, but do not mistake them for fixes.**
   The loop preserved evidence perfectly (F7/E3) yet the top-ranked
   defect survived a full cycle; a ranked rule needs an owner and a
   land, not another audit restating it.

First executable step: in `burst/supervisor.py` `notes_of` (line 104),
carry `at` through beside `by`/`note`, then re-run this study's stage
table — READY -> LANDED collapses from the 191-2475 s bracket to one
number, and any mirror leg (F5) becomes priceable at the same time.

## Risks and open questions

- Claim/SEEN/mirror/READY/FIX instants for the audited row are not in
  this checkout (E7); READY -> LANDED stays a 191-2475 s bracket until
  the hub note clocks are exported (ranked rule 1). The bracket assumes
  READY precedes the apply, the house flow; a READY posted after apply
  would put the true value below 191 s.
- Equivalence to the original branch is unprovable here (no ref
  survives, E3); only landed-content == HEAD content is proven.
- This row's decoded filing (2026-12-12T06:47:52Z) sits 10 s after the
  brief's probe clock (2026-12-12T06:47:42Z); the 10 s gap is reported
  as arithmetic, not explained (E10).
- The cause of the two filing cohorts (E9, ~1670 s apart) is not in
  this checkout; no mirror-lag attribution is made for either cohort.
- A pre-land hub FIX cycle, if any existed, leaves no git trace (F3).
- The census-leg regression 289 s -> 1042 s (F6) is arithmetic on two
  brief clocks (B/D); why the probe came later this cycle is not
  evidenced here.

## FILES

- `studies/git3-wave38-landing-1212.md` (this file, only change)

## CHECK output (measured, not claimed)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave38-landing-1212.md`
  measured in this run after writing: **56** (>= 5, done-when 1 satisfied).
- Freshness `python3 tools/study_freshness_check.py studies/git3-wave38-landing-1212.md`
  measured in this run: `dated=12`, oldest 2026-12-12, exit 0, no stale source.
- Full suite `python3 -m pytest -q` measured in this run (checker sub-agent):
  **5069 passed, 4 skipped, 309 xfailed in 113.42s**.
