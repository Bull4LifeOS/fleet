# git3 SL-E landing: row t_26121121524049cd45 -> dd02060e10a7, note chain and latency

Study date: 2026-12-12
Seat / subject row: git3 / t_26121121524049cd45 (SL-E CHECK, burst agent git3)
This row: t_2612120150128d10b9 (SL-GOAL fill21)
Slug: studies/git3-sle-landing-1212.md

Freeze: brief clocks are the LANDED note 2026-12-12T01:43:11Z for the subject
row (fill21 allocation, git3 line; the brief intro dates the 23-flip wave to
2026-12-12, flips 01:42:24Z-01:43:19Z) and the leader zero-seat probe
2026-12-12T01:49:57Z (OPEN=0 for this seat). Git-side clocks were measured in
this run on 2026-12-12 at base 73d19559f212 (HEAD). Provenance tiers:
**B** brief-supplied, **G** measured in git this run, **C** code read this run,
**D** derived by stdlib `datetime` from quoted clocks. `tools/test_study_door.py`
does not exist in this checkout (`tools/` read 2026-12-12 holds only
`study_freshness_check.py`), so the FIRST-GO STUDY note lives on this, the
row's only file, as the landed study rows do
(`studies/own-r27-landing-1210.md:17-20`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Reconstruct my seat's SL-E CHECK landing (row
  t_26121121524049cd45, LANDED dd02060e10a7 at 2026-12-12T01:43:11Z, brief
  clock): full note chain SEEN/BURST/mirror -> READY at/by -> LANDED sha/at,
  READY->LANDED latency, first-try or not; verify squash equivalence myself,
  do not assume it from the LANDED note text. Done-when: evidence table with
  row ids + timestamps, >= 5 dated sources, ranked conclusion (first = do
  first), this file only, brief CHECK grep >= 5, READY note with sha + CHECK.
- **BEST**: The landed commit is measurable in git (one parent, one file,
  subject carries the row id) and the file it landed carried its own FIRST-GO
  header, so the landed leg and the work product are fully auditable here.
  The hub note instants are not in this checkout, so the honest deliverable
  is measured legs plus an explicit bracket where READY must sit — never an
  invented READY time.
- **DATA**: Brief clocks (B): LANDED 2026-12-12T01:43:11Z, census probe
  2026-12-12T01:49:57Z, wave window 2026-12-12T01:42:24Z-01:43:19Z. Git clocks
  (G): commit dd02060e10a7 at 2026-12-12T01:40:12Z, parent f6a726079911 at
  01:40:11Z, next siblings e3fb2b3/03c3e13/b2ce2e3 at 01:40:14Z/01:40:16Z/
  01:40:17Z. Code (C): `notes_of` drops the event `at`
  (`burst/supervisor.py:101-105`); row time keys include `claimed_at`
  (`superleader/fleet_aging.py:10,34`). No board export with this row's
  SEEN/READY/FIX timestamps is in this checkout.
- **PLAN**: (1) pin filing instant from the row-id digits and commit instant
  from git; (2) verify the squash by ancestry + content diff to HEAD, not by
  note text; (3) compute every leg with stdlib `datetime`, bracket the legs
  the missing note clocks would split; (4) check first-try by searching all
  refs for a second commit naming this row; (5) rank fleet lessons,
  first = do first.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha);
  READY->LANDED a measured value or an explicit bracket with its bounds
  named; squash equivalence shown from git objects; first-try verdict with
  its search stated; >= 5 dated sources; ranked conclusion; CHECK grep
  measured; one file only.

## Question

My seat's SL-E CHECK row reworded rule 14 of
`skills/superleader/references/verification-landing.md` in place (plural
finish lines, "each finish line ... who it is for") and landed as
dd02060e10a7. The fill21 allocation asks for the common audit: the row's
full note chain, READY->LANDED latency, first-try or not, and a ranked
fleet lesson. This study measures every leg the checkout can measure and
brackets the rest.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, row-id digits `261211215240` parsed YYMMDDHHMMSS | t_26121121524049cd45 | 2026-12-11T21:52:40Z | D/G (house encoding, `studies/own-r27-landing-1210.md:73,81` read 2026-12-12) | filing instant; left bracket for claim and READY |
| E2 | Landed file's own FIRST-GO header, "written before this row's first content edit, 2026-12-11, row t_26121121524049cd45", with ASKS/BEST/DATA/PLAN/DONE-10/10 | `skills/superleader/references/verification-landing.md:1-26` in dd02060 | 2026-12-11 (date only, in file) | G (`git show dd02060...:<path>`) | the subject row itself practised study-before-edit; its audit trail travelled with the landed content |
| E3 | The diff replaces the predecessor header for row t_2612112052435c4718 in the same file (same STUDY-note slot, same rule 14, pluralised trigger) | dd02060 diff, file lines 1-26 | 2026-12-12T01:40:12Z (commit) | G (`git show dd02060`) | this row is a second-generation reword of an already-landed rule — iteration across rows, visible in the diff |
| E4 | Landed commit `dd02060e10a77ad4ef7cc9656533b44374ce3a03`, subject `SL-E CHECK (burst agent git3, row t_26121121524049cd45)`, single parent f6a726079911, author+committer lander identity, 1 file +26/-22 (`verification-landing.md` only) | subject row | 2026-12-12T01:40:12Z (`2026-12-11T20:40:12-05:00` in git) | G (`git show -s/--stat`) | commit instant; lander-applied squash shape (normalized identity, row id kept in subject) |
| E5 | Squash check: dd02060 is an ancestor of HEAD 73d1955; `git log dd02060..HEAD -- <path>` is empty and `git diff dd02060 HEAD -- <path>` is empty | main chain | measured 2026-12-12 | G (this run) | the file at HEAD is byte-identical to the landed content; no later commit touched it. No original branch ref for this row exists (`git branch -a` grep count 0), so equivalence to the original branch sha is unverifiable here — equivalence shown is landed-content == HEAD content |
| E6 | LANDED note for the subject row, sha dd02060e10a7 | subject row | 2026-12-12T01:43:11Z | B (fill21 allocation, git3 line) | commit -> LANDED leg = 179 s (D) |
| E7 | Lander apply cadence around the subject commit: parent f6a7260 (git4 fill19) 2026-12-12T01:40:11Z, subject 01:40:12Z, e3fb2b3 (git8) 01:40:14Z, 03c3e13 (git1) 01:40:16Z, b2ce2e3 (git2) 01:40:17Z | main chain | 2026-12-12T01:40:11Z-01:40:17Z | G (`git show -s` each) | squashes were applied 1-2 s apart in subject-first order; the board flips (brief wave 01:42:24Z-01:43:19Z) are a later pass, and flip order is not apply order (subject applied 2nd of these five, flipped at 01:43:11Z, near the wave end) |
| E8 | Pin test for the landed reference: `tests/audit/test_verification_landing_c06.py` | landed file's checker | measured 2026-12-12, this run: 5 passed | G (rerun) + subject header DATA (E2) | the work product's own check was green before the edit (header) and is green at HEAD |
| E9 | SEEN/BURST/mirror/READY/FIX note instants for the subject row are absent from this checkout: whole-tree grep for the row id hits only `verification-landing.md:2`; `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:101-105` | code read 2026-12-12 | C/G | SEEN/READY legs cannot be point values here; bracket only (below) |
| E10 | Census: this seat at zero open goals | git3 seat | 2026-12-12T01:49:57Z | B (fill21 brief, leader probe) | LANDED -> census-zero leg = 406 s (D) |
| E11 | First-try search: `git log --all --oneline --grep=t_26121121524049cd45` returns exactly one commit (dd02060); no branch ref names this row | all refs | measured 2026-12-12 | G (this run) | no second landing attempt for this row exists in git; a hub FIX cycle that never landed would leave no git trace, so "no FIX" is proven only for landed history |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E4/E6/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-11T21:52:40Z -> unknown, inside [filed, commit] | bracket 0-13652 s | D (E1/E4/E9) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 13652 s above | D (E1/E4/E9) |
| READY -> commit (apply) | unknown -> 2026-12-12T01:40:12Z | inside [0, 13652] s | D (E4/E9) |
| **READY -> LANDED** | unknown (>= filed, <= commit) -> 2026-12-12T01:43:11Z | **bracket 179-13831 s** (179 s iff READY sat at apply time; 13831 s iff READY at filing) | D (E1/E4/E6/E9) |
| filed -> commit | 2026-12-11T21:52:40Z -> 2026-12-12T01:40:12Z | **13652 s = 3h47m32s** | D (E1/E4) |
| commit -> LANDED | 2026-12-12T01:40:12Z -> 2026-12-12T01:43:11Z | **179 s = 2m59s** | D (E4/E6) |
| filed -> LANDED (total) | 2026-12-11T21:52:40Z -> 2026-12-12T01:43:11Z | **13831 s = 3h50m31s** | D (E1/E6) |
| LANDED -> zero-seat census | 2026-12-12T01:43:11Z -> 2026-12-12T01:49:57Z | 406 s = 6m46s | D (E6/E10) |

Note chain as far as this checkout proves it: filed (E1, derived) -> [claim /
SEEN / BURST / mirror / READY instants not in checkout, E9; all inside the
13652 s filed->commit bracket] -> lander squash applied 2026-12-12T01:40:12Z
(E4) -> LANDED note 2026-12-12T01:43:11Z with sha dd02060e10a7 (E6).
Commit -> LANDED is 179 s = 1.29% of filed -> LANDED (D, 2026-12-12).

## Findings

**F1 - 98.7% of this row's life is pre-commit; the landing leg is again
noise-sized.** Filed -> commit is 13652 s of the 13831 s total (D,
2026-12-12); commit -> LANDED is 179 s. Same shape as the r27 control
(`studies/own-r27-landing-1210.md:117-120`, 108 s of 7759 s, read
2026-12-12): judging a seat's landing speed from filed -> LANDED mostly
measures queue + work time before any commit existed.

**F2 - Squash equivalence is verifiable for content, not for the original
branch.** The landed commit is an ancestor of HEAD, its one file is
unchanged from dd02060 to HEAD (empty log and diff, E5), its subject keeps
the row id, and its parent is 1 s older (E4/E7). That proves what landed ==
what is on main now. It does not prove the squash equals the lost original
branch, whose ref does not exist in this checkout (E5/E11) — the LANDED
note's sha alone would also not have proved it.

**F3 - Apply order and flip order differ; the flip pass is the long pole of
the landing leg.** Five squashes applied in 6 s (2026-12-12T01:40:11Z-
01:40:17Z, E7), but the 23 board flips spread over 01:42:24Z-01:43:19Z
(brief, B) and the subject — applied 2nd of the five — flipped at
01:43:11Z (E6). The 179 s commit -> LANDED leg is flip-pass latency, not
seat work and not apply time.

**F4 - First-try: yes in git history, unprovable on the hub.** Exactly one
commit names this row across all refs and no ref for the row survives
(E11), so nothing landed twice and no FIX->reland cycle is visible. The one
visible iteration is cross-row: E3 shows this row rewording a predecessor
row's already-landed rule 14, header slot included. A hub FIX that was
answered before any land would leave no trace in this checkout (E9), so
this study claims first-try only for landed history.

**F5 - The missing clock is a code shape, not missing data.** The board
keeps per-event `at` epochs, but `notes_of` drops them
(`burst/supervisor.py:101-105`, read 2026-12-12) and the row schema already
carries `claimed_at` (`superleader/fleet_aging.py:10,34`). Every study in
this family brackets the same legs for the same reason; exporting `at`
beside each note would turn F1's bracket into measured legs.

## Sources

All dated 2026-12 (within 60 days); no external dated fact is needed — the
subject is this fleet's own git history.

| # | Source | Date | What it proves |
|---|---|---|---|
| S1 | Landed commit dd02060e10a7 (`git show`), 1 file +26/-22, parent f6a726079911 | 2026-12-12T01:40:12Z | E3/E4/E5: commit instant, squash shape, content landed |
| S2 | Landed file header, `skills/superleader/references/verification-landing.md:1-26` | 2026-12-11 (in file) | E2/E3: FIRST-GO before first edit; predecessor row t_2612112052435c4718 |
| S3 | fill21 brief: allocation line (LANDED dd02060e10a7 01:43:11Z), wave window, leader probe OPEN=0 | 2026-12-12 (probe 01:49:57Z) | E6/E7/E10: LANDED clock, flip window, census clock |
| S4 | Neighbour commits f6a7260 / e3fb2b3 / 03c3e13 / b2ce2e3 (`git show -s`) | 2026-12-12T01:40:11Z-01:40:17Z | E7: 1-2 s apply cadence |
| S5 | `tests/audit/test_verification_landing_c06.py`, rerun this run | 2026-12-12 (5 passed) | E8: landed work product's check green at HEAD |
| S6 | `studies/own-r27-landing-1210.md` (study date line, freeze, E7/E9 method lines) | 2026-12-12 | E1/E9 method: row-id encoding, provenance tiers, absent study door |
| S7 | `burst/supervisor.py:101-105`; `superleader/fleet_aging.py:10,34` | code read 2026-12-12 | E9/F5: `at` dropped by `notes_of`; `claimed_at` already a row key |

Dated-source tally: 7 sources, all 2026-12-11/2026-12-12.

## Ranked conclusion (first = do first)

1. **Export the note clocks.** Keep each event's `at` (and row `claimed_at`)
   wherever notes are exported for audits, so filed -> claim -> READY ->
   LANDED is measured instead of bracketed. Winner, because F5 shows the
   data already exists on the board and only `notes_of` drops it
   (`burst/supervisor.py:101-105`); every future landing audit in this
   family stops paying the bracket tax.
2. **Judge seats on filed -> commit, not filed -> LANDED.** The flip pass
   adds a uniform ~3 min (179 s here, F3) that belongs to the lander, not
   the seat; subtracting it keeps seat comparisons honest.
3. **Verify a squash by content, never by note text.** Ancestry + empty
   file diff to HEAD + subject row id (E5) is the check; a LANDED note
   quoting a sha is a claim until those three pass.
4. **Keep the FIRST-GO header in the landed file.** It is why E2/E3 are
   auditable at all on 2026-12-12 without the hub; rows that strip their
   STUDY note at landing leave the next audit bracketed forever.

First executable step: in `burst/supervisor.py` `notes_of` (lines 101-105),
carry `at` through beside `by`/`note`, then re-run this study's stage table
— READY -> LANDED collapses from the 179-13831 s bracket to one number.

## Risks and open questions

- SEEN/BURST/mirror/READY/FIX instants for the subject row are not in this
  checkout (E9); READY -> LANDED stays a 179-13831 s bracket until the hub
  note clocks are exported (ranked rule 1).
- Equivalence to the original branch is unprovable here (no ref survives,
  E5); only landed-content == HEAD content is proven.
- The LANDED year (2026) follows the brief intro's wave date 2026-12-12;
  the allocation line itself gives only the time 01:43:11Z (B).
- A pre-land hub FIX cycle, if any existed, leaves no git trace (F4).

## Row handoff note

Subject row t_26121121524049cd45 landed first-try in git history as
dd02060e10a7 (2026-12-12T01:40:12Z squash, LANDED note 01:43:11Z); this
study exists only because the 2026-12-12T01:49:57Z probe found the seat at
OPEN=0. Next step for the fleet is ranked rule 1 above; nothing in this
study blocks on it.

## FILES

- `studies/git3-sle-landing-1212.md` (this file, only change)

## CHECK output (measured, not claimed)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-sle-landing-1212.md`
  measured in this run: **49** (>= 5, done-when 1 satisfied).
- Freshness `python3 tools/study_freshness_check.py studies/git3-sle-landing-1212.md`
  measured in this run: `dated=9`, no stale source flagged.
- Full suite `python3 -m pytest -q` measured in this run:
  **5069 passed, 4 skipped, 309 xfailed**.
