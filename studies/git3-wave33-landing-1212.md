# git3 wave33 landing: row t_261212025312a64773 -> 3eef2590, note chain and latency

Study date: 2026-12-12
Seat / audited row: git3 / t_261212025312a64773 (SL-GOAL fill3, cycle128 replacements; landed study `studies/git3-wave27b-landing-1212.md`)
This row: t_261212044758c383eb (SL-GOAL fill11, cycle140 replacements)
Slug: studies/git3-wave33-landing-1212.md

Freeze times: audited row filed 2026-12-12T02:53:12Z (row-id decode, D);
landed commit 2026-12-12T04:39:29Z (G, git); done/LANDED 2026-12-12T04:41:35Z
(B, fill11 brief allocation); eleven-row done wave 2026-12-12T04:41:23Z-04:41:45Z
(B); leader probe 2026-12-12T04:47:46Z, OPEN=0 on every seat (B); this row
filed 2026-12-12T04:47:58Z (row-id decode, D).
Base HEAD f4ea304727ec2e00dcf7b1b5fe41d7496c611a27, committer
2026-12-11T23:53:05-05:00 (= 2026-12-12T04:53:05Z), measured this run.
Provenance tiers: **B** brief-supplied, **G** measured in git/code this run,
**D** derived by stdlib `datetime` from quoted clocks. `tools/test_study_door.py`
does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives
at the top of this, the row's only file, as the landed study rows do.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed fill3 row
  t_261212025312a64773: full note chain claim/SEEN/mirror -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds,
  brief-404/mirror lag if any; verify the landed commit myself, never from
  note text alone. Done-when: evidence table with row ids + timestamps,
  >= 5 dated sources, ranked conclusion (first = do first), this file only,
  brief CHECK grep >= 5, READY note with branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git: one commit names this
  row in its subject, touches only the one study file, and is an ancestor of
  HEAD with no later touch on that file. The hub note instants (claim/SEEN/
  mirror/READY/FIX) are not in this checkout, so the honest deliverable is
  measured legs plus a named bracket for READY — never an invented READY time.
- **DATA**: Brief clocks (B): done 2026-12-12T04:41:35Z, wave
  2026-12-12T04:41:23Z-04:41:45Z, probe 2026-12-12T04:47:46Z OPEN=0. Git clocks
  (G, this run): commit 3eef25905486cca313b2bdbe4e80440da1974d88 at
  2026-12-12T04:39:29Z, parent ca09887, ten siblings applied
  2026-12-12T04:39:18Z-04:39:35Z in one linear chain. Code (G):
  `notes_of` drops each event's `at` (`burst/supervisor.py:102`); row
  keys already include `claimed_at` (`superleader/fleet_aging.py:10,34`).
- **PLAN**: (1) stand-down check: slug absent from `studies/` and no landed
  commit names it (measured 2026-12-12); (2) pin filing from row-id digits,
  commit + apply order from git parents, done from the brief; (3) verify
  ancestry + empty file diff/log to HEAD; (4) compute every leg with stdlib
  `datetime`, bracket READY -> LANDED; (5) first-try by searching all refs
  for commits naming this row; (6) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha);
  READY->LANDED a measured value or an explicit bracket with bounds named;
  first-try verdict with its search stated; >= 5 dated sources; ranked
  conclusion; CHECK grep measured; one file only in git status.

## Question

The fill11 allocation exists because eleven git rows flipped done in 22
seconds (2026-12-12T04:41:23Z-04:41:45Z), zeroing git1-git10 and git22, and
the leader probed OPEN=0 on every seat. The common audit for this seat:
reconstruct row t_261212025312a64773's chain from filing to LANDED, measure
READY->LANDED, price the BURST 404 -> mirror leg if the checkout allows, and
say whether it landed first-try.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212025312` parsed YYMMDDHHMMSS (house encoding, e.g. `studies/git3-wave27b-landing-1212.md:11-12` read 2026-12-12) | t_261212025312a64773 | 2026-12-12T02:53:12Z | D/G | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `3eef25905486cca313b2bdbe4e80440da1974d88`, subject `SL-GOAL study git3-wave27b-landing-1212 [fill3] (burst agent git3, row t_261212025312a64773)`, single parent ca09887, 1 file +200/-0 (`studies/git3-wave27b-landing-1212.md` only) | audited row | 2026-12-12T04:39:29Z (git `2026-12-11T23:39:29-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with row id kept in subject |
| E3 | Squash/content check: 3eef259 is an ancestor of HEAD f4ea304; `git log 3eef259..HEAD -- studies/git3-wave27b-landing-1212.md` empty and `git diff 3eef259 HEAD -- studies/git3-wave27b-landing-1212.md` empty (0 lines) | main chain | measured 2026-12-12 | G (this run) | landed content == HEAD content; no later commit touched the file. No original branch ref for this row survives, so equivalence to the original branch sha is unverifiable here |
| E4 | Done/LANDED for the audited row | t_261212025312a64773 | 2026-12-12T04:41:35Z | B (fill11 brief, git3 allocation line) | commit -> done leg = 126 s (D, E2/E4) |
| E5 | Apply cadence: eleven squashes 6600cf9 (git1) 04:39:18Z, 673ad4e (git22) 04:39:21Z, 86c8e7c (git10) 04:39:22Z, 2a068a1 (git4) 04:39:24Z, 640c05b (git5) 04:39:26Z, ca09887 (git2) 04:39:27Z, this row 3eef259 04:39:29Z, d67e425 (git7) 04:39:30Z, adeaeb0 (git6) 04:39:32Z, 5e37979 (git8) 04:39:34Z, 04e1ca7 (git9) 04:39:35Z; each commit's single parent is the previous one, chain rooted at 8cf267b | main chain | 2026-12-12T04:39:18Z-04:39:35Z | G (`git show -s --stat` each, this run) | eleven applies in 17 s, gaps 3/1/2/2/1/2/1/2/2/1 s; this row applied 7th of eleven |
| E6 | Done wave: eleven rows 04:41:23Z-04:41:45Z (22 s); per-row dones git1 04:41:23Z, git22 04:41:25Z, git10 04:41:27Z, git4 04:41:29Z, git5 04:41:31Z, git2 04:41:33Z, git3 04:41:35Z, git7 04:41:37Z, git6 04:41:40Z, git8 04:41:42Z, git9 04:41:45Z | eleven git rows | 2026-12-12T04:41:23Z-04:41:45Z | B (fill11 brief allocation lines) | flip order == apply order exactly; gaps 2/2/2/2/2/2/2/3/2/3 s; commit -> done leg 124-130 s on every row (D, E5/E6) |
| E7 | Claim/SEEN/mirror/READY/FIX note instants for the audited row are absent from this checkout: tree grep for the row id hits only the landed study itself (`studies/git3-wave27b-landing-1212.md:5,71`); `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:102` | code read 2026-12-12 | G/C | claim/READY/mirror legs cannot be point values here; bracket only (below). The brief asserts the chain "BURST 404 -> mirror -> READY -> LANDED" for this row (B); no instant for any leg is in the checkout |
| E8 | First-try search: `git log --all --oneline --grep=t_261212025312a64773` returns exactly one commit (3eef259); `git log --all -- studies/git3-wave27b-landing-1212.md` returns only that commit | all refs | measured 2026-12-12 | G (this run) | no second landing for this row in git; a hub FIX answered before any land would leave no git trace |
| E9 | Zero-seat census and refile: LANDED 04:41:35Z -> probe 04:47:46Z OPEN=0 = 371 s; -> this row filed (decode) 04:47:58Z = 383 s; probe -> this row = 12 s | git3 seat / this row t_261212044758c383eb | 2026-12-12T04:47:46Z / 04:47:58Z | B + D (E1 method) | this replacement row was filed 12 s after the probe that still found the seat zero (previous cycle: 10 s, `studies/git3-wave27b-landing-1212.md:71`); clocks only, no causal claim beyond the brief's stated intent |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E9)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T02:53:12Z -> unknown, inside [filed, commit] | bracket 0-6377 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 6377 s above | D (E1/E2/E7) |
| BURST 404 -> mirror | asserted by brief -> unknown, inside [filed, commit] | unpriceable here (E7) | B/D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit) -> 2026-12-12T04:39:29Z | inside [0, 6377] s | D (E2/E7) |
| **READY -> LANDED** | unknown (>= filed, <= commit) -> 2026-12-12T04:41:35Z | **bracket 126-6503 s** (126 s iff READY sat at apply time; 6503 s iff READY at filing) | D (E1/E2/E4/E7) |
| filed -> commit | 2026-12-12T02:53:12Z -> 2026-12-12T04:39:29Z | **6377 s = 1h46m17s** | D (E1/E2) |
| commit -> done | 2026-12-12T04:39:29Z -> 2026-12-12T04:41:35Z | **126 s = 2m06s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T02:53:12Z -> 2026-12-12T04:41:35Z | **6503 s = 1h48m23s** | D (E1/E4) |
| LANDED -> probe | 2026-12-12T04:41:35Z -> 2026-12-12T04:47:46Z | 371 s = 6m11s | D (E4/E9) |
| LANDED -> this row filed | 2026-12-12T04:41:35Z -> 2026-12-12T04:47:58Z | 383 s = 6m23s | D (E4/E9) |

Note chain as far as this checkout proves it: filed 2026-12-12T02:53:12Z (E1,
decoded) -> [claim / SEEN / BURST 404 / mirror / READY / FIX instants not in
checkout, E7; all inside the 6377 s filed->commit bracket] -> lander squash
applied 2026-12-12T04:39:29Z as 3eef259 (E2/E5) -> done/LANDED
2026-12-12T04:41:35Z (E4). Commit -> done is 126 s = 1.94% of filed -> done
(D, 2026-12-12).

## Findings

**F1 - 98.06% of this row's life is pre-commit; the landing leg is still the
small end, and smaller than last cycle.** Filed -> commit is 6377 s of the
6503 s total (D); commit -> done is 126 s = 1.94%. Last cycle the same seat's
audited row ran 2953 s filed -> commit of 3097 s total with a 144 s flip leg
(`studies/git3-wave27b-landing-1212.md:73-91` read 2026-12-12); this row is
2.16x longer filed -> commit but its flip leg is 18 s shorter. Filed ->
LANDED mostly measures queue + seat work (including any mirror wait, F5)
before any commit existed, so it must not be read as landing speed.

**F2 - Applies stream, flips batch, and the order agrees exactly.** Eleven
squashes applied in 17 s (04:39:18Z-04:39:35Z, gaps 3/1/2/2/1/2/1/2/2/1 s,
E5); the board flips came as one 22 s wave starting 114 s after this row's
apply and 125 s after the first apply (04:41:23Z minus 04:39:29Z /
04:39:18Z, D). Per-row commit -> done legs span only 124-130 s across all
eleven rows (E6) — a ~2 s/row batch flipper working in apply order. The
126 s leg is batch-flip latency belonging to the lander pass, not seat work;
per-row flip timestamps inside a batch wave must not be used to reorder
applies, and here they do not need to be: flip order == apply order (E6).

**F3 - First-try: yes in git history, unprovable on the hub.** Exactly one
commit names this row across all refs and its file was touched by no later
commit (E8/E3), so nothing landed twice and no FIX -> reland cycle is
visible. A hub FIX answered before first land leaves no trace in this
checkout (E7), so first-try is claimed only for landed history.

**F4 - The missing clock is a code shape, not missing data.** The board
keeps per-event `at` epochs, but `notes_of` drops them
(`burst/supervisor.py:102`, read 2026-12-12); the row schema already
carries `claimed_at` (`superleader/fleet_aging.py:10,34`). Same cause as
every bracketed leg in this study family (E7), now including the mirror leg
(F5).

**F5 - The BURST 404 -> mirror leg is asserted but unpriceable in git.** The
fill11 brief names this row's chain "BURST 404 -> mirror -> READY -> LANDED"
(B); sibling fill3 studies record the same absence for their rows
(`studies/git4-wave27b-landing-1212.md:28,271` read 2026-12-12: hub SEEN/BURST
notes not in clone). Within the 6377 s filed->commit bracket (D) the mirror
wait cannot be separated from queue + seat work, so no mirror-lag number is
claimed here; the leg needs the same event-clock export as READY (F4).

**F6 - Zero-seat window was ~6 min and was closed by filing, not by speed.**
LANDED -> probe is 371 s and LANDED -> this replacement row is 383 s (D,
E9); the probe preceded this row's decoded filing by 12 s (previous cycle:
10 s, `studies/git3-wave27b-landing-1212.md:71`). The window is shorter than
last cycle's 683 s to refile, but the probe -> file gap is essentially
unchanged; the improvement is in census cadence, not in filing speed.

## Sources

All dated sources are this fleet's own records of 2026-12-12 (within 60
days); no external dated fact is needed — the subject is this fleet's git
history and the brief's clocks.

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | Landed commit 3eef259 (`git show -s --stat`), 1 file +200/-0, parent ca09887 | 2026-12-12T04:39:29Z | E2/E3: commit instant, squash shape, row id in subject |
| S2 | fill11 brief (this row t_261212044758c383eb): allocation done clocks, 22 s wave window, probe OPEN=0 | 2026-12-12 (probe 04:47:46Z) | E4/E6/E9: done clock, wave window, census clock |
| S3 | Sibling commits 6600cf9 / 673ad4e / 86c8e7c / 2a068a1 / 640c05b / ca09887 / d67e425 / adeaeb0 / 5e37979 / 04e1ca7 (`git show -s --stat` each) | 2026-12-12T04:39:18Z-04:39:35Z | E5: 17 s apply span, linear parent chain, this row 7th |
| S4 | Ancestry + content check this run (ancestor of HEAD f4ea304, empty log/diff to HEAD) | measured 2026-12-12 | E3: landed content == HEAD content |
| S5 | First-try search this run (`git log --all --grep=<row id>`, file log) | measured 2026-12-12 | E8: exactly one landing commit names this row |
| S6 | `studies/git3-wave27b-landing-1212.md` (landed study of the audited row; header row id line 5, stage table) | landed 2026-12-12T04:39:29Z, read 2026-12-12 | E1 method, F1/F6 previous-cycle legs (2953 s / 144 s / 683 s / 10 s) |
| S7 | `studies/git4-wave27b-landing-1212.md:28,271` (sibling fill3 audit; hub SEEN/BURST absence) | read 2026-12-12 | E7/F5: mirror-leg instants absent from clone for the fill3 cohort |
| S8 | `burst/supervisor.py:102`; `superleader/fleet_aging.py:10,34` | code read 2026-12-12 | E7/F4: `at` dropped by `notes_of`; `claimed_at` already a row key |

Dated-source tally: 8 sources, all 2026-12-12.

## Ranked conclusion (first = do first)

1. **Export the note clocks.** Carry each event's `at` (and row
   `claimed_at`) wherever notes are exported for audits, so filed ->
   claim -> READY -> LANDED is measured instead of bracketed. Winner,
   because F4 shows the data already exists on the board and only
   `notes_of` drops it (`burst/supervisor.py:102`); it is the single
   change that collapses every bracket in this study family, including
   the mirror leg (F5).
2. **Judge seats on filed -> commit, not filed -> LANDED.** Here that is
   6377 s vs the 6503 s total; the 126 s flip leg (F2) belongs to the
   lander batch and subtracting it keeps seat comparisons honest.
3. **Audit landing waves as batches.** Applies spanned 17 s and flips
   22 s, ~114-125 s apart (E5/E6); per-row commit -> done legs cluster at
   124-130 s, so use apply order from git parents for sequencing claims
   and treat flip order inside a wave as batch artifact.
4. **Stamp the mirror leg with the same clock.** The BURST 404 -> mirror
   wait sits unpriced inside the 6377 s bracket (F5); exporting event
   `at` for BURST/mirror events prices it and shows whether the 404 is
   queue delay or mirror delay.
5. **Measure the zero-seat window separately.** LANDED -> refile was
   383 s here (E9) and 683 s last cycle; track census + refile cadence
   as its own leg instead of folding it into seat speed, or seats look
   idle for lander reasons.

First executable step: in `burst/supervisor.py` `notes_of` (line 102),
carry `at` through beside `by`/`note`, then re-run this study's stage table
— READY -> LANDED collapses from the 126-6503 s bracket to one number, and
the mirror leg (F5) becomes priceable at the same time.

## Risks and open questions

- Claim/SEEN/mirror/READY/FIX instants for the audited row are not in this
  checkout (E7); READY -> LANDED stays a 126-6503 s bracket and the mirror
  leg stays unpriced until the hub note clocks are exported (ranked rules
  1 and 4). The bracket assumes READY precedes the apply, the house flow;
  a READY posted after apply would put the true value below 126 s.
- Equivalence to the original branch is unprovable here (no ref survives,
  E3); only landed-content == HEAD content is proven.
- This row's decoded filing (2026-12-12T04:47:58Z) sits 12 s after the
  brief's probe clock (2026-12-12T04:47:46Z); the 12 s gap is reported as
  arithmetic, not explained (E9).
- A pre-land hub FIX cycle, if any existed, leaves no git trace (F3).
- The 2.16x filed -> commit growth vs last cycle (F1) is reported as
  arithmetic on two clocks (D); no cause is claimed, since the split
  inside the bracket is unmeasured (E7/F5).

## FILES

- `studies/git3-wave33-landing-1212.md` (this file, only change)

## CHECK output (measured, not claimed)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave33-landing-1212.md`
  measured in this run after writing: **52** (>= 5, done-when 1 satisfied).
- Freshness `python3 tools/study_freshness_check.py studies/git3-wave33-landing-1212.md`
  measured in this run: `dated=11`, oldest 2026-12-12, exit 0, no stale source.
- Full suite `python3 -m pytest -q` measured in this run:
  **5069 passed, 4 skipped, 309 xfailed**.
