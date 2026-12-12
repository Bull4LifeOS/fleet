# git3 wave35 landing: row t_26121204525855e141 -> 8d7799b2, note chain and latency

Study date: 2026-12-12
Seat / audited row: git3 / t_26121204525855e141 (SL-E E-c6-finish-line-endpoint;
landed commit 8d7799b2531453b3c6ec8b35d9d7439a9ad3181e, 1 file
`skills/superleader/references/verification-landing.md` +25/-24)
This row: t_261212054905446b27 (SL-GOAL fill23, cycle146 replacements)
Slug: studies/git3-wave35-landing-1212.md

Freeze times: audited row filed 2026-12-12T04:52:58Z (row-id decode, D);
landed commit 2026-12-12T05:40:22Z (G, git); done/LANDED 2026-12-12T05:44:06Z
(B, fill23 brief allocation); twenty-three allocated done flips
2026-12-12T05:43:28Z-05:44:26Z (B); leader probe 2026-12-12T05:48:55Z,
OPEN=0 on the zeroed seats (B); this row filed 2026-12-12T05:49:05Z
(row-id decode, D). Freeze measured 2026-12-12T06:02:51Z (`date -u`).
Base HEAD 2a2d6991d56150c67ccd4ce434e43d6cbd9d9483, committer
2026-12-12T00:54:36-05:00 (= 2026-12-12T05:54:36Z), measured this run.
Provenance tiers: **B** brief-supplied, **G** measured in git/code this run,
**D** derived by stdlib `datetime` from quoted clocks. `tools/test_study_door.py`
does not exist in this checkout (`tools/` holds `study_freshness_check.py`,
read 2026-12-12), so the FIRST-GO STUDY note lives in this, the row's only
file, as the landed study rows do. Stand-down check: this slug was absent
from `studies/` and no commit named it at freeze (G, this run) — write, do
not stand down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row t_26121204525855e141: full
  note chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, brief-404/mirror lag if
  any; verify the landed commit myself, never from note text alone.
  Done-when: evidence table with row ids + timestamps, >= 5 dated sources,
  ranked conclusion (first = do first), this file only, brief CHECK
  grep >= 5, READY with branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git: one commit names
  this row in its subject, touches only the one reference file, preserves
  its STUDY note (lines 2-26 of the landed file), and is an ancestor of
  HEAD with no later touch on that file in HEAD history. The hub note
  instants (claim/SEEN/mirror/READY/FIX) are not in this checkout, so the
  honest deliverable is measured legs plus a named bracket for READY —
  never an invented READY time.
- **DATA**: Brief clocks (B): done 2026-12-12T05:44:06Z, allocated wave
  2026-12-12T05:43:28Z-05:44:26Z, probe 2026-12-12T05:48:55Z OPEN=0.
  Git clocks (G, this run): commit 8d7799b2 at 2026-12-12T05:40:22Z,
  parent dd679f0; 25 applies 2026-12-12T05:39:23Z-05:41:18Z in one linear
  chain. Code (G): `notes_of` drops each event's `at`
  (`burst/supervisor.py:104`); row keys already include `claimed_at`
  (`superleader/fleet_aging.py:10,34`).
- **PLAN**: (1) stand-down check: slug absent, no landed commit names it
  (measured 2026-12-12); (2) pin filing from row-id digits, commit +
  apply order from git parents, done from the brief; (3) verify ancestry
  + empty file diff/log to HEAD; (4) compute every leg with stdlib
  `datetime`, bracket READY -> LANDED; (5) first-try by searching all refs
  for commits naming this row; (6) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED
  sha); READY->LANDED a measured value or an explicit bracket with bounds
  named; first-try verdict with its search stated; >= 5 dated sources;
  ranked conclusion; CHECK grep measured; one file only in git status.

## Question

The fill23 allocation exists because the burst lander flipped 25 git
rows done on 2026-12-12 (done_at 05:43:28Z-05:44:26Z for the 23 allocated
seats, B), zeroing those seats, and the leader probed OPEN=0 at
05:48:55Z (B). The common audit for this seat: reconstruct row
t_26121204525855e141's chain from filing to LANDED, measure
READY->LANDED, price any brief-404/mirror leg the checkout allows, and
say whether it landed first-try.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212045258` parsed YYMMDDHHMMSS (house encoding, e.g. `studies/git3-wave33-landing-1212.md:66` read 2026-12-12) | t_26121204525855e141 | 2026-12-12T04:52:58Z | D/G | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `8d7799b2531453b3c6ec8b35d9d7439a9ad3181e`, subject `SL-E E-c6-finish-line-endpoint: end every finish line at its checks and a measured gain (burst agent git3, row t_26121204525855e141)`, single parent dd679f09, 1 file +25/-24 (`skills/superleader/references/verification-landing.md` only) | audited row | 2026-12-12T05:40:22Z (git `2026-12-12T00:40:22-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with row id kept in subject |
| E3 | Content check: 8d7799b2 is an ancestor of HEAD 2a2d6991; `git log 8d7799b2..HEAD -- <file>` empty and diff to HEAD on the file is 0 lines | main chain | measured 2026-12-12 | G (this run) | landed content == HEAD content; no later HEAD commit touched the file. Equivalence to the original branch sha is unverifiable here (no ref survives; see Risks for an unmerged parallel touch) |
| E4 | Done/LANDED for the audited row | t_26121204525855e141 | 2026-12-12T05:44:06Z | B (fill23 brief, git3 allocation line) | commit -> done leg = 224 s (D, E2/E4); 14th of 23 allocated flips |
| E5 | Apply cadence: 25 squashes 05:39:23Z-05:41:18Z in one linear parent chain (24/24 links checked this run); gaps 4/9/3/3/3/4/2/3/4/4/4/3/4/5/4/4/8/7/8/5/7/5/6/6 s; this row is 16th of 25 applied, 14th of the 23 allocated (git4 05:39:45Z and a plan row 05:40:02Z interleave but are outside this allocation) | main chain | 2026-12-12T05:39:23Z-05:41:18Z | G (`git log` window + parent check, this run) | 115 s apply span; apply order is the sequencing clock |
| E6 | Done wave (allocated 23): flips 05:43:28Z (git34, first) .. 05:44:26Z (git28, last), 58 s span, gaps 4/2/2/3/4/3/2/3/5/2/2/3/3/2/2/2/3/2/2/2/3/2 s; per-row commit -> done legs 188-245 s (this row 224 s); flip order == apply order exactly for the 23 allocated seats | 23 git rows | 2026-12-12T05:43:28Z-05:44:26Z | B (fill23 brief) + G (E5) + D (legs) | batch flipper working in apply order; legs decline monotonically 245 -> 188 s across the wave (D) |
| E7 | Claim/SEEN/mirror/READY/FIX note instants for the audited row are absent from this checkout: tree grep for the row id hits only the landed file's STUDY-note header (`skills/superleader/references/verification-landing.md:2`); `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:102-106` | code read 2026-12-12 | G/C | claim/READY/mirror legs cannot be point values here; bracket only (below). No brief-404/BURST evidence for *this* row exists in the checkout (grep 0 hits in the landed file) — the brief's brief-404 hold names fill16b rows, a different cohort |
| E8 | First-try search: `git log --all --oneline --grep=t_26121204525855e141` returns exactly one commit (8d7799b2) | all refs | measured 2026-12-12 | G (this run) | no second landing for this row in git; a hub FIX answered before any land would leave no git trace |
| E9 | Zero-seat census and refile: LANDED 05:44:06Z -> probe 05:48:55Z OPEN=0 = 289 s; -> this row filed 05:49:05Z = 299 s; probe -> this row = 10 s | git3 seat / this row t_261212054905446b27 | 2026-12-12T05:48:55Z / 05:49:05Z | B + D (E1 method) | replacement filed 10 s after the probe; clocks only, no causal claim beyond the brief's stated intent |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E9)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T04:52:58Z -> unknown, inside [filed, commit] | bracket 0-2844 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 2844 s above | D (E1/E2/E7) |
| brief-404 -> mirror | not evidenced for this row; if any, inside [filed, commit] | unpriceable here (E7) | B/D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit) -> 2026-12-12T05:40:22Z | inside [0, 2844] s | D (E2/E7) |
| **READY -> LANDED** | unknown (>= filed, <= commit) -> 2026-12-12T05:44:06Z | **bracket 224-3068 s** (224 s iff READY sat at apply time; 3068 s iff READY at filing) | D (E1/E2/E4/E7) |
| filed -> commit | 2026-12-12T04:52:58Z -> 2026-12-12T05:40:22Z | **2844 s = 47m24s** | D (E1/E2) |
| commit -> done | 2026-12-12T05:40:22Z -> 2026-12-12T05:44:06Z | **224 s = 3m44s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T04:52:58Z -> 2026-12-12T05:44:06Z | **3068 s = 51m08s** | D (E1/E4) |
| LANDED -> probe | 2026-12-12T05:44:06Z -> 2026-12-12T05:48:55Z | 289 s = 4m49s | D (E4/E9) |
| LANDED -> this row filed | 2026-12-12T05:44:06Z -> 2026-12-12T05:49:05Z | 299 s = 4m59s | D (E4/E9) |

Note chain as far as this checkout proves it: filed 2026-12-12T04:52:58Z
(E1, decoded) -> [claim / SEEN / mirror / READY / FIX instants not in
checkout, E7; all inside the 2844 s filed->commit bracket] -> lander
squash applied 2026-12-12T05:40:22Z as 8d7799b2 (E2/E5) -> done/LANDED
2026-12-12T05:44:06Z (E4). Commit -> done is 224 s = 7.30% of
filed -> done (D, 2026-12-12) — a longer flip share than the previous
git3 cycle's 126 s of 6503 s (1.94%, `studies/git3-wave33-landing-1212.md:76-96`
read 2026-12-12).

## Findings

**F1 - 92.70% of this row's life is pre-commit, but the flip leg is the
longest yet for this seat.** Filed -> commit is 2844 s of the 3068 s
total (D); commit -> done is 224 s = 7.30%. The previous git3 cycle ran
6377 s filed -> commit with a 126 s flip leg
(`studies/git3-wave33-landing-1212.md:100-107` read 2026-12-12); this
row's total life is less than half that, yet its flip leg is 98 s
longer. Filed -> LANDED mostly measures queue + seat work before any
commit existed, so it must not be read as landing speed — and the flip
leg must not be read as seat work either (F2).

**F2 - Applies stream, flips batch, order agrees, legs decline.** 25
squashes applied in 115 s (05:39:23Z-05:41:18Z, E5); the 23 allocated
flips came 58 s apart as one wave (05:43:28Z-05:44:26Z, E6). First flip
is 245 s after first allocated apply and 186 s after this row's apply
(D). Per-row commit -> done legs run 245, 245, 238, 237, 237, 234 s ...
down to 188 s (D, E6) — a batch flipper whose per-row latency shrinks
as the queue drains. Flip order == apply order, so sequencing claims
should use git apply order; the 224 s leg is lander-batch latency, not
seat time.

**F3 - First-try: yes in git history, unprovable on the hub.** Exactly
one commit names this row across all refs and no later HEAD commit
touched its file (E8/E3), so nothing landed twice and no FIX -> reland
cycle is visible. A hub FIX answered before first land leaves no trace
in this checkout (E7), so first-try is claimed only for landed history.

**F4 - The missing clock is a code shape, not missing data.** The board
keeps per-event `at` epochs, but `notes_of` drops them
(`burst/supervisor.py:104`, read 2026-12-12); the row schema already
carries `claimed_at` (`superleader/fleet_aging.py:10,34`). Same cause as
every bracketed leg in this study family (E7).

**F5 - No brief-404/mirror leg is evidenced for this row.** The fill23
brief attributes brief-404 holds to fill16b rows (B, "claimed-stuck
BURST brief-404 (mirror lag)"); for t_26121204525855e141 the landed
file and all refs carry no BURST/mirror note (E7). Any mirror wait sits
unpriced inside the 2844 s bracket and cannot be separated from queue +
seat work here; no mirror-lag number is claimed.

**F6 - Zero-seat window was ~5 min and again closed by filing, fast
after the probe.** LANDED -> probe is 289 s and LANDED -> this
replacement row is 299 s (D, E9); probe -> filing is 10 s, matching the
10 s of the wave27 cycle and near the wave33 cycle's 12 s
(`studies/git3-wave33-landing-1212.md:140-145` read 2026-12-12). The
window shrank (683 s -> 383 s -> 299 s across three cycles, D/B), but
the probe -> file gap is unchanged; the gain is census cadence.

**F7 - The landed file is a contention point.** `verification-landing.md`
is the single file for repeated finish-line rows (its log shows this
row's predecessors on 2026-12-12 and 2026-12-11, G this run), and an
unmerged parallel branch commit `6374a728` at 2026-12-12T05:57:20Z
renews the same file's STUDY note on `burst/t_261212055252cc1174`
(not an ancestor of HEAD, G this run). Landed content == HEAD content
(E3) holds today, but the next land on this file will meet that branch.

## Sources

All dated sources are this fleet's own records of 2026-12-12 (within 60
days); no external dated fact is needed — the subject is this fleet's
git history and the brief's clocks.

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | Landed commit 8d7799b2 (`git show -s --stat`), 1 file +25/-24, parent dd679f09 | 2026-12-12T05:40:22Z | E2: commit instant, squash shape, row id in subject |
| S2 | fill23 brief (this row t_261212054905446b27): 25-row land, allocated done clocks, probe OPEN=0 | 2026-12-12 (probe 05:48:55Z) | E4/E6/E9: done clock, wave window, census clock |
| S3 | 25-commit apply window (`git log` 05:35Z-05:50Z + parent-chain check) | 2026-12-12T05:39:23Z-05:41:18Z | E5: 115 s apply span, linear chain, this row 16th of 25 |
| S4 | Ancestry + content check this run (ancestor of HEAD 2a2d6991, empty log/diff to HEAD) | measured 2026-12-12 | E3: landed content == HEAD content |
| S5 | First-try search this run (`git log --all --grep=<row id>`, file log) | measured 2026-12-12 | E8: exactly one landing commit names this row |
| S6 | `studies/git3-wave33-landing-1212.md` (previous git3 cycle audit; legs 6377 s / 126 s / 383 s / 12 s) | landed 2026-12-12T04:39:29Z, read 2026-12-12 | F1/F6 previous-cycle comparison |
| S7 | `burst/supervisor.py:102-106`; `superleader/fleet_aging.py:10,34` | code read 2026-12-12 | E7/F4: `at` dropped by `notes_of`; `claimed_at` already a row key |
| S8 | `skills/superleader/references/verification-landing.md:2-26` STUDY note carried in the landed commit | 2026-12-12 | E2/E7: landed file proves its own FIRST-GO note; no BURST/mirror text |
| S9 | Parallel branch commit 6374a728 on `burst/t_261212055252cc1174` (`git branch --contains`, not ancestor of HEAD) | 2026-12-12T05:57:20Z | F7: same-file contention pending land |

Dated-source tally: 9 sources, all 2026-12-12.

## Ranked conclusion (first = do first)

1. **Export the note clocks.** Carry each event's `at` (and row
   `claimed_at`) wherever notes are exported for audits, so filed ->
   claim -> READY -> LANDED is measured instead of bracketed. Winner,
   because F4 shows the data already exists on the board and only
   `notes_of` drops it (`burst/supervisor.py:104`); it is the single
   change that collapses every bracket in this study family.
2. **Judge seats on filed -> commit, not filed -> LANDED.** Here that is
   2844 s vs the 3068 s total; the 224 s flip leg (F2) belongs to the
   lander batch and subtracting it keeps seat comparisons honest.
3. **Audit landing waves as batches.** Applies spanned 115 s (25 rows)
   and flips 58 s (23 allocated), flip order == apply order, per-row
   legs 188-245 s declining (E5/E6); use git parent order for sequencing
   and treat flip timestamps inside a wave as batch artifacts.
4. **Do not assert a mirror leg without its clock.** No brief-404
   evidence exists for this row (F5) while the brief holds other rows
   for it; exporting BURST/mirror event `at` prices the leg where it
   actually occurred instead of smearing it across cohorts.
5. **Measure the zero-seat window separately.** LANDED -> refile was
   299 s here vs 383 s and 683 s in the two prior git3 cycles (E9/F6);
   track census + refile cadence as its own leg, or seats look idle for
   lander reasons.
6. **Spread single-file study/rule rows.** One file taking repeated
   rows (+ an unmerged parallel renewal, F7) invites header conflicts
   at land time; keep the stable rule text and rotate the STUDY-note
   surface per row where the house pattern allows.

First executable step: in `burst/supervisor.py` `notes_of` (line 104),
carry `at` through beside `by`/`note`, then re-run this study's stage
table — READY -> LANDED collapses from the 224-3068 s bracket to one
number, and any mirror leg (F5) becomes priceable at the same time.

## Risks and open questions

- Claim/SEEN/mirror/READY/FIX instants for the audited row are not in
  this checkout (E7); READY -> LANDED stays a 224-3068 s bracket until
  the hub note clocks are exported (ranked rule 1). The bracket assumes
  READY precedes the apply, the house flow; a READY posted after apply
  would put the true value below 224 s.
- Equivalence to the original branch is unprovable here (no ref
  survives, E3); only landed-content == HEAD content is proven. A
  parallel renewal of the same file sits unmerged (F7/S9) and may
  change that equivalence at its land.
- This row's decoded filing (2026-12-12T05:49:05Z) sits 10 s after the
  brief's probe clock (2026-12-12T05:48:55Z); the 10 s gap is reported
  as arithmetic, not explained (E9).
- A pre-land hub FIX cycle, if any existed, leaves no git trace (F3).
- The flip-leg growth 126 s -> 224 s vs the previous git3 cycle (F1) is
  reported as arithmetic on two clocks (D); the batch pattern (F2) is
  the measured explanation available, no deeper cause is claimed.

## FILES

- `studies/git3-wave35-landing-1212.md` (this file, only change)

## CHECK output (measured, not claimed)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave35-landing-1212.md`
  measured in this run after writing: **56** (>= 5, done-when 1 satisfied).
- Freshness `python3 tools/study_freshness_check.py studies/git3-wave35-landing-1212.md`
  measured in this run: `dated=12`, oldest 2026-12-12, exit 0, no stale source.
- Full suite `python3 -m pytest -q` measured in this run (checker sub-agent):
  **5069 passed, 4 skipped, 309 xfailed in 69.83s**.
