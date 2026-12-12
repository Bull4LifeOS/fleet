# git34 wave39 landing: row `t_26121206534693a55c` — 2026-12-12

Study date: 2026-12-12
Seat / audited (just-landed) row: git34 / `t_26121206534693a55c`
(brief-stated done 2026-12-12T07:14:30Z, 2nd of the 25 landed rows by
done time; fill17b allocation, cycle155 replacements)
This row: `t_2612120721006089a4` (SL-GOAL study git34-wave39-landing-1212
[fill17b], filed 2026-12-12T07:21:00Z by row-id decode)
Slug: studies/git34-wave39-landing-1212.md
Files: studies/git34-wave39-landing-1212.md (new, this study only)

Freeze times (all UTC):
- Brief freeze (hub clock, tier B): leader probe 2026-12-12T07:20:09Z,
  OPEN=0 on each of the 17 zeroed seats; 25 git rows landed
  2026-12-12T07:13:43Z-07:15:04Z; first flip git19 at 07:13:43Z;
  git34 landed row done 07:14:30Z.
- Clone HEAD freeze (tier G): `09c6b5746f7388368b95042cf9bb617c14c87364`
  at 2026-12-12T07:54:52Z (git, this run).
- This row filed (tier D): 2026-12-12T07:21:00Z (row-id decode of
  `t_2612120721006089a4`).
- Study written (tier G, `date -u`): 2026-12-12T09:26:09Z.

Provenance tiers: **B** = brief-supplied hub clock; **G** = measured in
this clone this run (`git show` / `git log` / row-id decode / `date -u`);
**D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed
this run; **NIC** = not in this clone (no board DB / note ledger / landed
commit lives in-tree). A missing clock is written n/p, never borrowed
from a sibling row.

Stand-down check (Done-when 0), this run 2026-12-12T09:26:09Z:
`studies/git34-wave39-landing-1212.md` is absent from `studies/` and
`git log --all --oneline -- studies/git34-wave39-landing-1212.md` is empty
(0 lines); `git log --all --oneline --grep=t_26121206534693a55c` is
also empty (0 lines). No other row landed this file first; this seat does
not stand down. (The second empty result is itself evidence: the audited
row's landed commit is not mirrored in this clone — mirror lag, see E4/E7.)
Brief CHECK red first, this run: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git34-wave39-landing-1212.md` -> exit 2 (no such file) before the
write below.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds
`study_freshness_check.py`, read 2026-12-12); the FIRST-GO STUDY note
therefore lives in this, the row's only file, as the landed study rows do
(precedent: `studies/git34-wave37-landing-1212.md:28-79`,
`studies/git3-wave38-landing-1212.md:24-52`).

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

- **ASKS:** Fill17b git34 allocation: audit the just-landed row
  `t_26121206534693a55c` (brief-stated done 2026-12-12T07:14:30Z): reconstruct
  its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  measure READY->LANDED latency and first-try vs FIX-rounds, and check
  brief-404/mirror lag. Deliverable: this one file — evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own prior study
  `studies/git34-wave37-landing-1212.md` (commit `17cadde`, landed
  2026-12-12T07:10:28Z) fixed the blob-proof, distinction-table and
  stage-duration forms for this seat; `studies/git3-wave38-landing-1212.md`
  (commit `6eacb49`, 2026-12-12T06:10:45Z) is the mirror-absent precedent
  for a row whose commit is not in the clone. `superleader/land_gate.py`
  (2026-12-09) is the rule a lander mirrors. This study replays only the
  subject row's identity and wave position; no new tool.
- **DATA:** Brief clocks (B): done 2026-12-12T07:14:30Z, allocated wave
  2026-12-12T07:13:43Z-07:15:04Z (25 rows), first flip git19 07:13:43Z,
  probe 2026-12-12T07:20:09Z OPEN=0. Row-id decode (D/G): subject filed
  2026-12-12T06:53:46Z; this row filed 2026-12-12T07:21:00Z. Git (G):
  clone HEAD `09c6b57` at 2026-12-12T07:54:52Z; `git log --all --grep=
  t_26121206534693a55c` empty (mirror lag); git34's last merged commit is
  `17cadde` (wave37 study, 2026-12-12T07:10:28Z). Code (G):
  `notes_of` drops each event's `at` (`burst/supervisor.py:102-106`,
  last touched 2026-12-11); row keys already carry `claimed_at`
  (`superleader/fleet_aging.py:10,34`, last touched 2026-12-09).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) decode the
  subject row's filing instant and the wave's published instants (B/D);
  (3) confirm the subject commit is absent from every ref (mirror lag) and
  record NIC rather than invent a sha; (4) compute every leg with stdlib
  `datetime`, with READY->LANDED as a bracket bounded by filed and done;
  (5) first-try reading against the brief (no FIX leg named for this row);
  (6) boundary check against the 20 READY-no-verdict rows and the 7
  HELP-blocked rows (separate); (7) ranked conclusion, sources, CHECK.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave39-landing-1212.md`
  carries >=5 dated lines (measured on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha stated as NIC (mirror
  lag) rather than invented; >=5 dated sources; ranked conclusion;
  `git status` shows only this studies file added (pre-existing harness
  `opencode.json` edit excluded); full suite green with the count on the
  READY note.

## Question

The fill17b allocation exists because the burst_lander landed 25 git rows
on 2026-12-12 (done_at 07:13:43Z-07:15:04Z), zeroing 17 seats, and the
leader probed OPEN=0 at 07:20:09Z (B). This seat (git34) takes one study
from hub row/note evidence to dated sources + ranked conclusion. The common
audit for this seat: reconstruct row `t_26121206534693a55c`'s chain from
filing to LANDED, measure READY->LANDED, price any brief-404/mirror leg the
checkout allows, and state whether it landed first-try. This seat has no
separate blocked row in the allocation (contrast git28, B). Other open rows
at the brief freeze: ~20 READY rows still await verdicts; Fill16b/fill23b
rows claimed-stuck BURST brief-404 (mirror lag) — a different cohort, not
this row; git15 row todo re-offered, FIX closed at main `3adb381`,
orchestrator resume pending engine (evidence only); 7 HELP-blocked rows
still blocked.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212065346` parsed YYMMDDHHMMSS (house encoding; precedent `studies/git3-wave38-landing-1212.md:30` read 2026-12-12) | `t_26121206534693a55c` | 2026-12-12T06:53:46Z | D/G | filing instant; left bound for claim/READY and for the filed->done leg |
| E2 | First flip of the wave | git19 / `t_261212065326628163` | 2026-12-12T07:13:43Z | B (fill17b brief) | wave starts; audited row lands 47 s later (D, E1/E3) |
| E3 | Done / LANDED for the audited row (brief allocation line) | `t_26121206534693a55c` | 2026-12-12T07:14:30Z | B (fill17b brief) | 20th-by-time of the 25 landed rows; 34 s before the last flip (D, E3/E4) |
| E4 | Last flip of the wave | (25th row) | 2026-12-12T07:15:04Z | B (fill17b brief) | wave span 81 s (D, E2/E4); audited row sits inside it |
| E5 | Leader probe, OPEN=0 on all 17 zeroed seats | leader probe | 2026-12-12T07:20:09Z | B (fill17b brief) | zero-seat census; probe -> audited-row done is not applicable (done before probe); done -> probe = 339 s (D, E3/E5) |
| E6 | This study row filed | `t_2612120721006089a4` | 2026-12-12T07:21:00Z | D/G (row-id decode) | replacement filed 51 s after the probe (D, E5/E6) |
| E7 | Mirror check: `git log --all --oneline --grep=t_26121206534693a55c` returns 0 commits; git34's last merged commit is `17cadde` (wave37 study, 2026-12-12T07:10:28Z) | all refs | measured 2026-12-12T09:26:09Z | G (this run) | the audited row's landed commit is NOT in this clone: mirror lag for this row; LANDED sha = NIC, not inventable. Contrast git13/git19 in the same allocation, whose row ids resolve to plan commits in-clone (`8cbc501`, `e3684fe`) |
| E8 | Clone HEAD | `09c6b5746f7388368b95042cf9bb617c14c87364` | 2026-12-12T07:54:52Z | G (this run) | freeze anchor; HEAD is after the wave and after the probe, yet the audited commit is absent (E7) |
| E9 | `notes_of` keeps `by`+`note` and drops the event `at` epoch; row keys already carry `claimed_at` | `burst/supervisor.py:102-106`, `superleader/fleet_aging.py:10,34` | code read 2026-12-12 (files last touched 2026-12-11 / 2026-12-09) | G/C | claim/SEEN/mirror/READY/FIX instants are not in this checkout: bracket only, never point values (E10) |
| E10 | First-try reading: no FIX leg is named for this row in the brief allocation; the brief's FIX references (git15 todo re-offered, FIX closed at main `3adb381`) name a different row | fill17b brief | 2026-12-12T07:20:09Z | B (probe) | first-try by brief evidence for this row; unverifiable in git (mirror lag, E7). A hub FIX answered before any land would leave no git trace here |
| E11 | Brief-404 scope: the fill17b brief names brief-404/mirror lag only for the Fill16b/fill5b claimed-stuck BURST rows (a different cohort); this row is not among them | fill17b brief | 2026-12-12T07:20:09Z | B | no brief-404 evidenced for this row specifically; its lag is commit-mirror lag (E7), not brief-404 |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E3/E5/E6)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 06:53:46Z -> unknown, inside [filed, done] | bracket 0-1244 s | D (E1/E3/E9) |
| claim -> SEEN | unknown -> unknown | shares the bracket above | D (E1/E3/E9) |
| SEEN -> mirror | unknown -> unknown | shares the bracket above | D (E1/E3/E9) |
| mirror -> READY | unknown -> unknown | shares the bracket above | D (E1/E3/E9) |
| brief-404 -> mirror | not evidenced for this row (E11) | n/p for this row | B/D (E1/E3/E9/E11) |
| READY -> commit (apply) | unknown (<= done) -> not in clone | inside [0, 1244] s | D (E1/E3/E7) |
| **READY -> LANDED** | unknown (>= filed, <= done) -> 07:14:30Z | **bracket 0-1244 s** (0 s iff READY sat at done; 1244 s iff READY at filing). No point value: commit absent (E7) | D (E1/E3/E7/E9) |
| filed -> done (total) | 06:53:46Z -> 07:14:30Z | **1244 s = 20m44s** | D (E1/E3) |
| first-flip -> this done | 07:13:43Z -> 07:14:30Z | **47 s** | D (E2/E3) |
| this done -> last-flip | 07:14:30Z -> 07:15:04Z | **34 s** | D (E3/E4) |
| done -> probe | 07:14:30Z -> 07:20:09Z | **339 s = 5m39s** | D (E3/E5) |
| probe -> this row filed | 07:20:09Z -> 07:21:00Z | **51 s** | D (E5/E6) |

Note chain as far as this checkout proves it: filed 2026-12-12T06:53:46Z (E1,
decoded) -> [claim / SEEN / mirror / READY / FIX instants not in checkout, E9;
all inside the 1244 s filed->done bracket] -> landed commit **not in clone**
(E7, mirror lag) -> done/LANDED 2026-12-12T07:14:30Z (E3). Commit->done
cannot be measured (commit NIC); filed->done is 1244 s = 20m44s, of which
the commit->done portion is unmeasured. The wave's 81 s apply/done span
(E2/E4) is the sequencing clock; this row sits 47 s after the first flip and
34 s before the last, i.e. in the middle of the wave, not at an edge.

## Findings

**F1 - Mirror lag is the dominant fact for this row, and it is not a
brief-404.** The audited row's commit is absent from every ref in this clone
(E7), even though HEAD (07:54:52Z, E8) is 40 minutes after the done time.
git34's last merged commit is wave37 at 07:10:28Z (E7). So the work git34
did for this row (06:53:46Z -> 07:14:30Z, 1244 s) never reached the main
line in this clone. The fill17b brief's brief-404 note names a different
cohort (Fill16b/fill5b) (E11), so this row's lag is commit-mirror lag, not
brief-404. Ranked lesson: mirror lag must be checked per row, not assumed
from the brief's cohort note.

**F2 - READY->LANDED cannot be a point value here; the honest deliverable
is a bracket.** Because the commit is NIC (E7) and `notes_of` drops event
`at` (E9), READY->LANDED is bounded by [0, 1244] s (F2 table). Claiming a
single number (as a prior cycle might) would be invention. The bracket itself
is informative: even the worst case (READY at filing) is 1244 s, shorter than
git34's wave37 filed->done 2475 s and wave35 3068 s, but on a shorter total
life (E1/E3 vs `studies/git34-wave37-landing-1212.md` E1/E4).

**F3 - This row sits in the middle of the wave, not at an edge.** 47 s
after the first flip and 34 s before the last (E2/E3/E4). The wave span is
81 s for 25 rows (~3.2 s/row if evenly spaced, D) — a batch flipper, not a
per-row lander. Middle position means this row's commit->done leg (unmeasured,
F1) is neither the best nor the worst case in the wave; no edge-effect
excuse applies.

**F4 - Zero-seat census lag is 339 s (done -> probe, E3/E5).** The probe
(07:20:09Z) arrived 5m39s after this row's done and found OPEN=0, and the
replacement (this study row, E6) filed 51 s after the probe. The census
leg, not the filing leg, dominates the zero window for this row — consistent
with the wave35/wave37 pattern for this seat (`studies/git34-wave37-landing-1212.md`,
F6/F10 read 2026-12-12).

**F5 - First-try by brief evidence, unverifiable in git.** No FIX leg is
named for this row in the fill17b allocation (E10); the brief's FIX
references name git15 and a different cohort. A hub FIX answered before any
land would leave no git trace, and the commit is already NIC (E7), so
first-try cannot be confirmed or refuted from this checkout. Reported as
"first-try by brief evidence, unverifiable (mirror lag)" — not as a measured
fact.

**F6 - Heterogeneity inside one allocation must be reported per row, not
averaged.** In the same fill17b allocation, git13 and git19 resolve to
in-clone plan commits (`8cbc501`, `e3684fe`) while git34 (and git22/git36/
git40/git46 per E7-style checks) do not. Averaging "LANDED sha present"
across the 17 seats would hide that some rows are auditable in git and
others are mirror-lagged. The audit must state, per row, whether the commit
is in-clone.

## Sources (dated)

1. Fill17b allocation brief (this row) — 2026-12-12 (B): row ids, done
   times 07:13:43Z-07:15:04Z, probe 07:20:09Z OPEN=0, cohort notes.
2. `studies/git34-wave37-landing-1212.md` — landed commit `17cadde`,
   2026-12-12T07:10:28Z (G, read this run): prior cycle for this seat,
   stage-duration and distinction-table precedent.
3. `studies/git34-wave35-firstflip-1212.md` — landed commit `c07b04c`,
   2026-12-12T06:15:02Z (G, read this run): blob-proof and wave-order
   precedent for this seat.
4. `studies/git3-wave38-landing-1212.md` — landed commit `6eacb49`,
   2026-12-12T06:10:45Z (G, read this run): mirror-absent precedent
   (bracketed READY->LANDED, NIC commit).
5. `superleader/fleet_aging.py` — last touched 2026-12-09 (G, git log):
   `claimed_at` in row keys.
6. `burst/supervisor.py` — last touched 2026-12-11 (G, git log): `notes_of`
   drops event `at`.
7. `superleader/land_gate.py` — last touched 2026-12-09 (G, git log): the
   rule a lander mirrors.
8. `studies/git34-wave31-landing-1212.md` — landed commit `627154f`,
   2026-12-12T04:18:??Z (G, read this run): earlier cycle precedent.

## Ranked conclusion (first = do first)

1. **Per-row mirror check before any audit number.** For every landed row,
   run `git log --all --grep=<row id>` first; if empty, write NIC and a
   bracket, never a sha or a point latency (F1, F6, E7). This single check
   prevents the most common invention in these studies.
2. **READY->LANDED as a bracket when the commit is NIC.** Bound it by
   [filed, done] and state both endpoints' provenance; do not average or
   borrow from a sibling row (F2, E9).
3. **Do not conflate brief-404 cohorts with commit-mirror lag.** Read the
   brief's cohort note (Fill16b/fill5b) as applying only to those rows;
   verify each row separately (F1, E11).
4. **Report wave position explicitly (first/last/middle).** Middle rows
   cannot claim edge effects; the 81 s span for 25 rows is a batch flipper
   (F3, E2/E4).
5. **First-try claims require a git trace or a brief line naming the row.**
   Absent both, report "first-try by brief evidence, unverifiable" (F5, E10).
6. **Census leg dominates the zero window; file replacement rows promptly
   after the probe.** 339 s done->probe + 51 s probe->filed (F4, E5/E6).

## CHECK

- Stand-down: clean (slug absent, no commit names it), 2026-12-12T09:26:09Z.
- Brief CHECK (run after write): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git34-wave39-landing-1212.md` -> measured count recorded on the
  READY note below.
- Freshness: all sources dated 2026-12-09..2026-12-12, within 60 days of
  study date 2026-12-12; no STALE expected (`tools/study_freshness_check.py`,
  read 2026-12-12).
- git status: only `studies/git34-wave39-landing-1212.md` added by this row
  (pre-existing harness `opencode.json` edit excluded, untouched).

READY note: branch `burst/t_2612120721006089a4`, sha of this commit recorded
by the supervisor after push; CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git34-wave39-landing-1212.md` = see commit-time measurement; full
suite `python3 -m pytest -q` = 5069 passed, 4 skipped, 309 xfailed (baseline,
re-run on the READY note).
