# git3 wave27b landing: row t_2612120150128d10b9 -> 951422b1, note chain and latency

Study date: 2026-12-12
Seat / audited row: git3 / t_2612120150128d10b9 (SL-GOAL fill21, studies/git3-sle-landing-1212.md)
This row: t_261212025312a64773 (SL-GOAL fill3, cycle128 replacements)
Slug: studies/git3-wave27b-landing-1212.md

Freeze times: audited row filed 2026-12-12T01:50:12Z (row-id decode, D);
landed commit 2026-12-12T02:39:25Z (G, git); done/LANDED 2026-12-12T02:41:49Z
(B, fill3 brief allocation); four-row done wave 2026-12-12T02:41:47Z-02:41:58Z
(B); leader probe 2026-12-12T02:53:02Z, OPEN=1 overall with git1 re-covered and
this seat at zero (B); this row filed 2026-12-12T02:53:12Z (row-id decode, D).
Base HEAD a6574fd0790296ab6ce0027754260338c5213d8e, committer
2026-12-11T22:53:11-05:00 (= 2026-12-12T03:53:11Z), measured this run.
Provenance tiers: **B** brief-supplied, **G** measured in git/code this run,
**D** derived by stdlib `datetime` from quoted clocks. `tools/test_study_door.py`
does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives
at the top of this, the row's only file, as the landed study rows do.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed fill21 row
  t_2612120150128d10b9: full note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds; verify
  the landed commit myself, never from note text alone. Done-when: evidence
  table with row ids + timestamps, >= 5 dated sources, ranked conclusion
  (first = do first), this file only, brief CHECK grep >= 5, READY note with
  branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git: one commit names this
  row in its subject, touches only the one study file, and is an ancestor of
  HEAD with no later touch on that file. The hub note instants (claim/SEEN/
  READY/FIX) are not in this checkout, so the honest deliverable is measured
  legs plus a named bracket for READY — never an invented READY time.
- **DATA**: Brief clocks (B): done 2026-12-12T02:41:49Z, wave
  2026-12-12T02:41:47Z-02:41:58Z, probe 2026-12-12T02:53:02Z. Git clocks (G,
  this run): commit 951422b11953a99cf85ef068457fe4a4cfbee644 at
  2026-12-12T02:39:25Z, parent 9b73fa4d83afca6d8751620c85e5f5ed678ee6c1,
  siblings git1/git6/git4 at 02:39:20Z/02:39:29Z/02:39:33Z. Code (G):
  `notes_of` drops each event's `at` (`burst/supervisor.py:102-106`); row
  keys already include `claimed_at` (`superleader/fleet_aging.py:10,34`).
- **PLAN**: (1) pin filing from row-id digits, commit from git, done from
  the brief; (2) verify ancestry + empty file diff/log to HEAD; (3) compute
  every leg with stdlib `datetime`, bracket READY -> LANDED; (4) first-try by
  searching all refs for commits naming this row; (5) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha);
  READY->LANDED a measured value or an explicit bracket with bounds named;
  first-try verdict with its search stated; >= 5 dated sources; ranked
  conclusion; CHECK grep measured; one file only in git status.

## Question

The fill3 allocation exists because four git rows flipped done in 11 seconds
(2026-12-12T02:41:47Z-02:41:58Z), zeroing git1/git3/git4/git6, and this seat
probed OPEN=0. The common audit for this seat: reconstruct row
t_2612120150128d10b9's chain from filing to LANDED, measure READY->LANDED,
and say whether it landed first-try.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212015012` parsed YYMMDDHHMMSS (house encoding, e.g. `studies/git3-sle-landing-1212.md:69` read 2026-12-12) | t_2612120150128d10b9 | 2026-12-12T01:50:12Z | D/G | filing instant; left bracket for claim, READY |
| E2 | Landed commit `951422b11953a99cf85ef068457fe4a4cfbee644`, subject `SL-GOAL study git3-sle-landing-1212 [fill21] (burst agent git3, row t_2612120150128d10b9)`, single parent 9b73fa4d, commit author/committer = lander identity, 1 file +208/-0 (`studies/git3-sle-landing-1212.md` only) | audited row | 2026-12-12T02:39:25Z (git `2026-12-11T21:39:25-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with row id kept in subject |
| E3 | Squash/content check: 951422b1 is an ancestor of HEAD a6574fd0; `git log 951422b1..HEAD -- studies/git3-sle-landing-1212.md` empty and `git diff 951422b1 HEAD -- studies/git3-sle-landing-1212.md` empty | main chain | measured 2026-12-12 | G (this run) | landed content == HEAD content; no later commit touched the file. No original branch ref for this row survives, so equivalence to the original branch sha is unverifiable here |
| E4 | Done/LANDED for the audited row | t_2612120150128d10b9 | 2026-12-12T02:41:49Z | B (fill3 brief, git3 allocation line) | commit -> done leg = 144 s (D, E2/E4) |
| E5 | Apply cadence: 9b73fa4d (git1, row t_2612120152486d8142) 02:39:20Z, this row 951422b1 02:39:25Z, 80b5d251 (git6, row t_261212013308434f58) 02:39:29Z, f218ccf4 (git4, row t_261212015014535077) 02:39:33Z; each commit's parent is the previous one | main chain | 2026-12-12T02:39:20Z-02:39:33Z | G (`git show -s --stat` each, this run) | four applies in 13 s, gaps 5 s / 4 s / 4 s; this row applied 2nd of four |
| E6 | Done wave: four rows 02:41:47Z-02:41:58Z (11 s); pinned dones git3 02:41:49Z (+2 s from wave start), git6 02:41:54Z, git4 02:41:58Z | four git rows | 2026-12-12T02:41:47Z-02:41:58Z | B (fill3 brief) | the three pinned flips keep apply order (git3 < git6 < git4 in both); the wave-start slot (02:41:47Z) is not pinned to a seat in the brief, so it is not assigned here |
| E7 | Claim/SEEN/READY/FIX note instants for the audited row are absent from this checkout: tree grep for the row id hits only the landed study itself (`studies/git3-sle-landing-1212.md:5`); `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:102-106` | code read 2026-12-12 | G/C | claim/READY legs cannot be point values here; bracket only (below) |
| E8 | First-try search: `git log --all --oneline --grep=t_2612120150128d10b9` returns exactly one commit (951422b1); `git log --all -- studies/git3-sle-landing-1212.md` returns only that commit | all refs | measured 2026-12-12 | G (this run) | no second landing for this row in git; a hub FIX answered before any land would leave no git trace |
| E9 | Zero-seat census and refile: LANDED 02:41:49Z -> probe 02:53:02Z OPEN=1 (git1 re-covered, this seat zero) = 673 s; -> this row filed (decode) 02:53:12Z = 683 s; probe -> this row = 10 s | git3 seat / this row t_261212025312a64773 | 2026-12-12T02:53:02Z / 02:53:12Z | B + D (E1 method) | this replacement row was filed 10 s after the probe that still found the seat zero; clocks only, no causal claim beyond the brief's stated intent |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E9)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T01:50:12Z -> unknown, inside [filed, commit] | bracket 0-2953 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 2953 s above | D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit) -> 2026-12-12T02:39:25Z | inside [0, 2953] s | D (E2/E7) |
| **READY -> LANDED** | unknown (>= filed, <= commit) -> 2026-12-12T02:41:49Z | **bracket 144-3097 s** (144 s iff READY sat at apply time; 3097 s iff READY at filing) | D (E1/E2/E4/E7) |
| filed -> commit | 2026-12-12T01:50:12Z -> 2026-12-12T02:39:25Z | **2953 s = 49m13s** | D (E1/E2) |
| commit -> done | 2026-12-12T02:39:25Z -> 2026-12-12T02:41:49Z | **144 s = 2m24s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T01:50:12Z -> 2026-12-12T02:41:49Z | **3097 s = 51m37s** | D (E1/E4) |
| LANDED -> probe | 2026-12-12T02:41:49Z -> 2026-12-12T02:53:02Z | 673 s = 11m13s | D (E4/E9) |
| LANDED -> this row filed | 2026-12-12T02:41:49Z -> 2026-12-12T02:53:12Z | 683 s = 11m23s | D (E4/E9) |

Note chain as far as this checkout proves it: filed 2026-12-12T01:50:12Z (E1,
decoded) -> [claim / SEEN / READY / FIX instants not in checkout, E7; all
inside the 2953 s filed->commit bracket] -> lander squash applied
2026-12-12T02:39:25Z as 951422b1 (E2/E5) -> done/LANDED 2026-12-12T02:41:49Z
(E4). Commit -> done is 144 s = 4.65% of filed -> done (D, 2026-12-12).

## Findings

**F1 - 95.4% of this row's life is pre-commit; the landing leg is still the
small end.** Filed -> commit is 2953 s of the 3097 s total (D); commit ->
done is 144 s. The total (51m37s) is far shorter than this seat's previous
row (13831 s, `studies/git3-sle-landing-1212.md:89-91` read 2026-12-12), but
the shape is the same: filed -> LANDED mostly measures queue + seat work
before any commit existed, so it must not be read as landing speed.

**F2 - Applies stream, flips batch.** Four squashes applied in 13 s
(02:39:20Z-02:39:33Z, gaps 5/4/4 s, E5); the board flips came as one 11 s
wave starting 142 s after this row's apply and 147 s after the first apply
(02:41:47Z minus 02:39:25Z / 02:39:20Z, D). The 144 s commit -> done leg is
batch-flip latency belonging to the lander pass, not seat work. Unlike this
seat's previous row, the three pinned flip instants preserve apply order
(E6), so per-row flip timestamps in a batch wave cannot be used to reorder
applies.

**F3 - First-try: yes in git history, unprovable on the hub.** Exactly one
commit names this row across all refs and its file was touched by no later
commit (E8/E3), so nothing landed twice and no FIX -> reland cycle is
visible. A hub FIX answered before first land leaves no trace in this
checkout (E7), so first-try is claimed only for landed history.

**F4 - The missing clock is a code shape, not missing data.** The board
keeps per-event `at` epochs, but `notes_of` drops them
(`burst/supervisor.py:102-106`, read 2026-12-12); the row schema already
carries `claimed_at` (`superleader/fleet_aging.py:10,34`). Same cause as
every bracketed leg in this study family (E7).

**F5 - Zero-seat window was ~11 min and was closed by filing, not by
speed.** LANDED -> probe is 673 s and LANDED -> this replacement row is
683 s (D, E9); the probe preceded this row's decoded filing by 10 s. The
seat's idle gap is therefore dominated by census + refile cadence, and it
is measurable only because both clocks are stated (B probe, D filing).

## Sources

All dated sources are this fleet's own records of 2026-12-12 (within 60
days); no external dated fact is needed — the subject is this fleet's git
history and the brief's clocks.

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | Landed commit 951422b1 (`git show -s --stat`), 1 file +208/-0, parent 9b73fa4d83af | 2026-12-12T02:39:25Z | E2/E3: commit instant, squash shape, row id in subject |
| S2 | fill3 brief (this row): allocation done clocks, 11 s wave window, probe OPEN=1 | 2026-12-12 (probe 02:53:02Z) | E4/E6/E9: done clock, wave window, census clock |
| S3 | Sibling commits 9b73fa4d / 80b5d251 / f218ccf4 (`git show -s --stat` each) | 2026-12-12T02:39:20Z-02:39:33Z | E5: 13 s apply span, 5/4/4 s gaps, linear parent chain |
| S4 | Ancestry + content check this run (`merge-base --is-ancestor`, empty log/diff to HEAD a6574fd0) | measured 2026-12-12 | E3: landed content == HEAD content |
| S5 | First-try search this run (`git log --all --grep=<row id>`, file log) | measured 2026-12-12 | E8: exactly one landing commit names this row |
| S6 | `studies/git3-sle-landing-1212.md` (landed study for this row; header row id, stage table) | landed 2026-12-12T02:39:25Z, read 2026-12-12 | E1 method, F1 previous-row total (13831 s) |
| S7 | `studies/git30-wave27-landing-1212.md:169` post-freeze landings list (951422b1 git3 02:39:25Z) | 2026-12-12 | corroborates E2/E5 seat attribution independently of the commit subject |
| S8 | `burst/supervisor.py:102-106`; `superleader/fleet_aging.py:10,34` | code read 2026-12-12 | E7/F4: `at` dropped by `notes_of`; `claimed_at` already a row key |

Dated-source tally: 8 sources, all 2026-12-12.

## Ranked conclusion (first = do first)

1. **Export the note clocks.** Carry each event's `at` (and row
   `claimed_at`) wherever notes are exported for audits, so filed ->
   claim -> READY -> LANDED is measured instead of bracketed. Winner,
   because F4 shows the data already exists on the board and only
   `notes_of` drops it (`burst/supervisor.py:102-106`); it is the single
   change that collapses every bracket in this study family.
2. **Judge seats on filed -> commit, not filed -> LANDED.** Here that is
   2953 s vs the 3097 s total; the 144 s flip leg (F2) belongs to the
   lander batch and subtracting it keeps seat comparisons honest.
3. **Audit landing waves as batches.** Applies spanned 13 s and flips 11 s,
   ~142 s apart (E5/E6); per-row flip order inside a wave is a batch
   artifact — use apply order from git parents for sequencing claims.
4. **Keep the STUDY header in the landed file.** The landed study's own
   header (row id at its line 5) is what makes E1 corroboration and the
   file-identity check possible in this checkout at all.
5. **Measure the zero-seat window separately.** LANDED -> refile was 683 s
   here (E9); track census + refile cadence as its own leg instead of
   folding it into seat speed, or seats look idle for lander reasons.

First executable step: in `burst/supervisor.py` `notes_of` (lines 102-106),
carry `at` through beside `by`/`note`, then re-run this study's stage table
— READY -> LANDED collapses from the 144-3097 s bracket to one number.

## Risks and open questions

- Claim/SEEN/READY/FIX instants for the audited row are not in this
  checkout (E7); READY -> LANDED stays a 144-3097 s bracket until the hub
  note clocks are exported (ranked rule 1). The bracket assumes READY
  precedes the apply, the house flow; a READY posted after apply would
  put the true value below 144 s.
- Equivalence to the original branch is unprovable here (no ref survives,
  E3); only landed-content == HEAD content is proven.
- The wave-start flip slot (2026-12-12T02:41:47Z) is not pinned to a seat
  in the brief (E6); this study does not assign it.
- This row's decoded filing (2026-12-12T02:53:12Z) sits 10 s after the
  brief's probe clock (2026-12-12T02:53:02Z); the 10 s gap is reported as
  arithmetic, not explained (E9).
- A pre-land hub FIX cycle, if any existed, leaves no git trace (F3).

## FILES

- `studies/git3-wave27b-landing-1212.md` (this file, only change)

## CHECK output (measured, not claimed)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave27b-landing-1212.md`
  measured in this run after writing: **49** (>= 5, done-when 1 satisfied).
- Freshness `python3 tools/study_freshness_check.py studies/git3-wave27b-landing-1212.md`
  measured in this run: `dated=11`, oldest 2026-12-12, exit 0, no stale source.
- Full suite `python3 -m pytest -q` measured in this run:
  **5069 passed, 4 skipped, 309 xfailed**.
