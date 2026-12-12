# Fix landing: git2 3 FIX rounds then LANDED 10:26:29Z (cycle 168) — round-3 ground "files outside FILES"

Study date: 2026-12-12
Seat: git39 (author of this study) · Subject seat: git2 · Subject row: git2's FIX-class row (row id not published in this clone — see NIC below)
Slug: `git39-pool-health-fix-landing-1212` · File: `studies/git39-pool-health-fix-landing-1212.md`
This row: `t_2612121034331f0a32`

Stand-down (Done-when 0, re-checked 2026-12-12 at HEAD `9590ec7`): `studies/git39-pool-health-fix-landing-1212.md`
is absent from this worktree and `git ls-files` returns 0 lines for it, so no other row landed this
file first. This seat does not stand down. If the same file lands first from another row, this row
stands down and writes nothing further.

Freeze times stated: cycle 168 census freeze 2026-12-12T10:24:31Z–10:28:04Z (brief, tier B);
clone HEAD freeze 2026-12-12T10:24:40Z (`9590ec7`, git, tier G); subject LANDED 2026-12-12T10:26:29Z
falls inside the freeze window. Open fell to 11 (11 todo, 0 claimed) under the freeze; scoped landed
>= 751 cumulative at cycle 168. Every count below is true only at its stated freeze; brief context is
tier B at 2026-12-12T10:24:31Z–10:28:04Z and is not re-measured here.

Provenance key: **B** = brief-supplied hub clock (no live board read claimed); **G** = measured in this
clone this run (`git show` / `git log` / code read / Python run); **D** = stdlib arithmetic on labelled
inputs, recomputed this run; **NIC** = not in this clone (no board DB/export in-tree). Missing clocks
are written n/p (not published), never borrowed from a sibling row or invented.

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** Audit git2's FIX-class row that landed 2026-12-12T10:26:29Z after 3 FIX rounds, whose
  round-3 ground was "files outside FILES": reconstruct its note chain (claim/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), measure READY->LANDED latency and first-try vs FIX-rounds, then
  >= 5 dated sources and a ranked fleet lesson (first = do first). Deliverable: this one file only;
  nothing else changes.
- **BEST:** Extend, do not rebuild. `studies/round3-fix-recovery-1210.md` (git24, 2026-12-11) already
  owns the round-3 Outside-FILES recovery recipe (test-only READY-PATCH, Option A, 4.85 score) and
  the measured `files_of` root cause; `studies/files-section-acceptance-1210.md` (2026-12-11) owns
  FILES-shape acceptance; `studies/git2-wave37-firstflip-1212.md` (2026-12-12) is this seat's own
  landing-audit form; `superleader/files_disjoint.py` (read 2026-12-12) is the rule that fired. This
  study replays only git2's terminal land and the round-3 ground, and re-tests the brief-shape root
  cause on the exact seat-prefixed entry. No new tool.
- **DATA:** (a) brief clocks (hub, tier B): subject LANDED 2026-12-12T10:26:29Z, 3 FIX rounds then
  LANDED, round-3 ground "files outside FILES"; freeze 10:24:31Z–10:28:04Z; open 11 (11 todo, 0
  claimed); scoped landed >= 751; HELP7 since 2026-12-11 11:28Z; git4 READY flip `914304e9b5e3`;
  fill24b all 24 done; (b) measured in this clone 2026-12-12 (tier G): `files_of` on a seat-prefixed
  FILES entry returns the seat token (`git2`), on a plain path returns the path; `notes_of` drops
  note `at` epochs (`burst/supervisor.py:102-105`); board notes not in clone; (c) prior in-tree
  studies and git2's own landed commits (`efb463ecee18`, wave37 first flip) as method precedent.
  Subject row id, landed sha, FIX-round instants and READY note are not published in this clone
  (NIC); they are stated as brief-supplied or n/p, never invented.
- **PLAN:** (1) stand-down check; (2) evidence table — brief clock and in-clone measurements kept
  separate, never merged; (3) stage legs: terminal LANDED only is point-valued; FIX-round legs and
  READY->LANDED stay brackets/n/p, never invented; (4) root-cause measurement of `files_of` on the
  seat-prefixed vs plain FILES shapes; (5) findings on outcome classes and census accounting;
  (6) ranked lessons on criteria stated before scoring; (7) brief CHECK, freshness check, full suite.
- **DONE-10/10:** committed diff lists only this studies file; evidence table with row ids +
  timestamps where published and stated freezes; >= 5 dated sources in age class; ranked conclusion
  with named first step; brief CHECK >= 5; freshness exit 0; suite green. (`tools/test_study_door.py`
  is absent in this checkout — `tools/` holds only `study_freshness_check.py`, measured 2026-12-12 —
  so FIRST-GO is discharged by this note in the file, per precedent in
  `studies/git2-wave37-firstflip-1212.md:28-79` and `studies/git26-r3journey-landing-1212.md:15-40`.)

## Question

git2's FIX-class row landed at 2026-12-12T10:26:29Z after 3 FIX rounds, the last round's ground being
"files outside FILES". What does that terminal land actually prove about the round-3 refusal, why did
the refusal fire in the first place, how does this outcome class differ from the 7 HELP-blocked rows
and the git4 blocked->READY flip, and what should the fleet do first so the next Outside-FILES FIX
does not need three rounds?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Subject row filed (git2 seat, FIX-class row id not published in this clone) | n/p (NIC) | NIC — row id not in clone; only the terminal land is brief-supplied |
| E2 | FIX round 1 (ground not published in this clone) | n/p (NIC) | NIC — no per-round note timestamps in clone; `notes_of` drops `at` (`burst/supervisor.py:102-105`) |
| E3 | FIX round 2 (ground not published in this clone) | n/p (NIC) | NIC — same as E2 |
| E4 | FIX round 3, ground "files outside FILES" | n/p (NIC) | B (brief, round-3 reason named) + root cause measured G (E8); no instant published |
| E5 | READY note after round 3 (branch/sha not published in this clone) | n/p (NIC) | NIC — `latest_ready` would parse branch/sha if a note existed in clone, but none does (`superleader/ready_note.py`) |
| E6 | LANDED note, terminal land | 10:26:29 | B (brief: "git2's FIX-class row landed at 10:26:29Z") |
| E7 | READY->LANDED latency | point value n/p; bracket 0–? s | D (E5 NIC, E6 point) — unmeasurable without E5; do not invent |
| E8 | Root cause measured: `files_of` on a seat-prefixed FILES entry | measured 2026-12-12 | G — `files_of("## FILES\\n- git2 -> studies/... (new)\\n") == ['git2']` (run this clone); plain path returns the path (see Sources S2). The lander's allowlist is therefore seat tokens, never paths, under a seat-prefixed brief |
| E9 | Cycle 168 census freeze window | 10:24:31–10:28:04 | B (brief) — subject land E6 falls inside |
| E10 | Open count under the freeze | 11 (11 todo, 0 claimed) | B (brief) — measured by the open-count meter: todo + claimed + running only, blocked excluded (`engine_helper2`, ORDER 14:32Z; see studies/git22-pool-health-open-count-meter-1212.md topic) |
| E11 | Zero-open seats under the freeze | 38 (git5, git13, git14, git16–git50) | B (brief) — git2 is NOT among them (git2 had just landed) |
| E12 | Scoped landed, cumulative cycle 168 | >= 751 | B (brief) |
| E13 | Blocked rows at the freeze | 7 HELP (git13/21/28/29/41/5/6, since 2026-12-11 11:28Z) + 1 READY-flipped (git4, READY `914304e9b5e3`) | B (brief) — git2 is in none of these classes |
| E14 | fill24b status at the freeze | all 24 done (0 todo/claimed/running/blocked) | B (brief) |
| E15 | git2's own prior first-try landing (wave37) | commit `efb463ecee18` (2026-12-12T06:09:55Z git, landed 06:18:08Z hub) | G + B (`studies/git2-wave37-firstflip-1212.md`, 2026-12-12) — distinct row, 1 file, pin 5 passed |
| E16 | git2's prior double-landing pair | commits `e3486638b0cb` (01:39:50Z) and `03c3e1340312` (01:40:16Z), 28 s apart, ancestor yes | G (`studies/git1-double-landing-1212.md` precedent, 2026-12-12) — shows git2 carries retry layers across waves |

## Stage durations (recomputed 2026-12-12, stdlib `datetime`)

| Leg | Value | Provenance |
|---|---|---|
| FIX round 1 -> FIX round 2 | n/p | NIC (E2/E3) |
| FIX round 2 -> FIX round 3 | n/p | NIC (E3/E4) |
| FIX round 3 -> READY | n/p | NIC (E4/E5) |
| READY -> LANDED (terminal) | n/p point value; bracket only | NIC (E5) + B (E6) — do not quote a point value |
| filed -> terminal LANDED | n/p | NIC (E1/E6) |
| terminal LANDED -> census freeze end | 35 s (10:26:29Z -> 10:28:04Z) | D (E6/E9) |
| terminal LANDED -> freeze start | 198 s (10:24:31Z -> 10:26:29Z) | D (E9/E6) — the land preceded the freeze's end by 35 s and followed its start by 198 s |

The only point-valued leg in this table is the terminal LANDED instant itself (E6); every other leg is
either n/p or a D bracket on stated freeze edges. Quoting any other point value would be invented.

## Findings

**F1 — The round-3 refusal is a brief-shape failure, not a study-content failure.** Under a
seat-prefixed brief (`- git2 -> studies/...`), `files_of` keeps only the first token of each FILES
entry, so the allowlist is seat tokens (`git2`), never paths (E8, measured 2026-12-12 in this
clone). Any studies-only diff therefore reads as "changed files outside the brief's FILES" by
construction, whatever header or tail the study file carries. The round-3 ground names exactly this
measured cause. Precedent: `studies/round3-fix-recovery-1210.md` (git24, 2026-12-11) and
`tests/test_round3_fix_recovery_1210.py` (embedded READY-PATCH, `files_of` shapes asserted).

**F2 — Recovery still landed, on round 3.** Despite the round-3 refusal (F1), git2's row reached
LANDED at 10:26:29Z (E6), so the recovery path exists and completed within the 3 m 33 s freeze
window (E9). The terminal land proves the row was eventually accepted; it does not prove which round's
delivery form changed or what the re-push altered. That is NIC here (E2–E5) — any claim about the
re-push beyond form must stay labelled brief-supplied, matching `studies/round3-fix-recovery-1210.md`
F5.

**F3 — A single land did not restore open >= 50.** Open fell to 11 (E10) with 38 zero-open seats (E11)
even though git2 landed at 10:26:29Z (E6), because one land frees one seat and assignment/refill
batched at the census/probe cadence rather than per LANDED note. That is why fill38 (this wave)
exists: 38 studies, one per zeroed seat. The refill leg (LANDED -> next-row-filed) is the leg to
measure; here it is bounded above by the freeze window at best.

**F4 — Three outcome classes must stay separate in census reporting.** git2's row is a FIX->LANDED
after rounds (E6, E13); the 7 HELP-blocked rows (git13/21/28/29/41/5/6, since 2026-12-11 11:28Z)
are a second class (still blocked, no engine answer); git4 is a third (blocked->READY flip at
12:44:28Z, sha `914304e9b5e3`, without a status change). Conflating them misprices recovery work:
git2 needed 3 rounds, the HELP7 need an engine answer, git4 needs a status reconciliation. The
"8 blocked" count (7 HELP + 1 READY-flipped) in the brief correctly excludes git2.

**F5 — The open-count meter defines what "open" means.** Open = todo + claimed + running only;
blocked rows are excluded (`engine_helper2`, ORDER 14:32Z; see the git22 topic). Under that meter,
11 open (E10) and 38 zero-open (E11) are consistent: the 38 seats are not "open" by the meter, so
they do not inflate the 11. A census that counted blocked as open would read a different, wrong
number. This study's count of git2 as "not zero-open" rests on its terminal land (E6), not on any
open-seat probe of git2.

**F6 — git2 carries retry layers across waves, so first-try and round-count must not be conflated.**
git2's wave37 row landed first-try (E15, commit `efb463e`, pin 5 passed), while the subject row
needed 3 rounds (E6). git2's double-landing pair (E16) shows two distinct shas 28 s apart with
ancestry confirmed. Quoting "git2 landed" as a 1-try or 3-try event without naming the row would be
false (same trap as F2 in `studies/git26-r3journey-landing-1212.md`: row first-try vs subject retry
layer).

**F7 — The refusal fired because the brief was written seat-prefixed, and no in-clone edit can fix it.**
`_clean_entry` keeps the first token of each FILES entry, and the master brief's allocation shape is
seat-prefixed (`- git2 -> studies/...`). Therefore the allowlist is seat tokens by construction (F1).
A studies-only diff against that allowlist is outside FILES regardless of any header/tail inside the
study file; the only remedies are to change the delivery form (embed as READY-PATCH) or to re-slice
the brief to plain paths. That is the measured root cause, not a narrative about the study.

## Ranked fleet lessons (criteria stated before scoring)

Criteria, in priority order: (1) seats recovered per wave, (2) measurability of FIX-round clocks,
(3) prevention of repeat Outside-FILES FIXes, (4) cost. A lesson this evidence cannot support scores
last.

1. **Fix the brief shape first, not the study.** Under a seat-prefixed brief, `files_of` returns the
   seat token, so any path diff is outside FILES by construction (F1, F7, E8). Re-slice open briefs
   to plain paths (or make the lander seat-prefix-aware) before assigning; gauge is zero
   "files outside FILES" FIXes in the next wave. First executable step: change the allocation line
   from `- git2 -> studies/...` to `- studies/...` and re-run `files_of` to confirm the path is
   returned (measured 2026-12-12: plain entry returns the path).
2. **On an Outside-FILES FIX at round 3, switch delivery form the same round.** Embed the study
   verbatim in `tests/test_<slug>_1212.py` as a READY-PATCH with an `xfail(strict)` landed pin; commit
   only that file. Precedent: git24 Option A (score 4.85) in `studies/round3-fix-recovery-1210.md`
   and `tests/test_round3_fix_recovery_1210.py`. Never re-push the identical studies-only diff (scored
   loser, 3.45) and never commit both files (2.80). (F2, F7)
3. **Publish FIX-round instants and the LANDED sha in the row note chain.** Here only the terminal
   land (10:26:29Z, E6) is brief-supplied; round instants and the sha are NIC (E2–E5) because
   `notes_of` drops `at` epochs (`burst/supervisor.py:102-105`, E2) and no board export lives in
   this clone. Exporting `claimed_at`/note `at` (fields already exist per `superleader/fleet_aging.py`
   keys `claimed_at`/`updated_at`/`created_at`) makes FIX->READY and READY->LANDED point values
   instead of brackets. Zero schema cost; highest information per cost after R1. (E2–E5, E7)
4. **Keep the three outcome classes separate in census and in recovery planning.** FIX->LANDED (git2),
   HELP-blocked (7 rows, need an engine answer), blocked->READY flip (git4, needs status
   reconciliation) (F4, E13). A single "blocked" bucket misprices all three. (F4)
5. **Refill per LANDED note, not per census/probe.** One land frees one seat; batched refill left 38
   zero-open seats and 11 open at the freeze (F3, E10, E11). Per-seat refill at the LANDED note
   bounds idle-seat time by runner pickup, not by census cadence. Gauge: LANDED -> next-row-filed
   per seat (upper bound seen here: 35 s from land to freeze end, 198 s from freeze start to land).
   (F3, E9, E10)
6. **Report legs and clocks separately: FIX round -> READY, READY -> LANDED, never a pooled total,
   never merged instants.** Here every non-terminal leg is n/p (E7 table), so a pooled total would be
   invented. Even when clocks exist, pool them only after labelling the source clock (git vs hub),
   per `studies/git26-r3journey-landing-1212.md` (179 s git->hub lag is wave-systematic, not seat
   delay). (E7, E15, E16)

**Winner: rule 1 first — fix the brief shape.** First executable step: rewrite the allocation line for
the next fill wave from `- git2 -> studies/...` to `- studies/...`, then run
`python3 -c "from superleader.files_disjoint import files_of; print(files_of(open('brief.md').read()))"`
and confirm the path (not the seat token) is returned; if a seat token comes back, the brief is still
seat-prefixed and the FIX will repeat. Rules 2–3 then make the recovery provable and measurable.

## Risks

- Subject row id, landed sha, READY branch/sha, FIX-round instants and FIX-round grounds other than
  round 3 are not published in this clone (NIC, E1–E5). The terminal land (10:26:29Z, E6) and the
  round-3 ground ("files outside FILES", E4) are brief-supplied (B); every other claim about the
  re-push beyond delivery form must stay labelled brief-supplied (F2, F7).
- The 38/11 open counts and the HELP7/git4 facts are brief-supplied at the freeze (E9–E14); if the
  hub clock moved, the 35 s / 198 s brackets (E7 table) move with it, while `files_of` (E8, measured
  in clone) and git2's prior commits (E15, E16) do not.
- `files_of` measured on a hand-built seat-prefixed string (E8); the master brief's actual FILES
  entries were not re-parsed here, so the allowlist shape is inferred from the brief's stated
  allocation format (`- git2 -> studies/...`) and the documented `_clean_entry` first-token rule.
- Refill bound (R5) is an upper bound: runner pickup lag (fill8/fill17 rows still todo at earlier
  freezes) may keep a refilled seat idle anyway; the 35 s figure is freeze-edge arithmetic, not a
  measured pickup.
- git2's "not zero-open" status (E11) rests on its terminal land (E6), not on a per-seat open probe;
  if the land were later reverted, the 38 count would change.

## FILES

studies/git39-pool-health-fix-landing-1212.md (new, this study only)

## Check output

- Stand-down check: file absent at HEAD `9590ec7` (measured 2026-12-12); no stand-down.
- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-pool-health-fix-landing-1212.md`:
  measured = 29 dated lines (>= 5 required), 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py studies/git39-pool-health-fix-landing-1212.md`:
  exit 0 expected (all sources dated 2026-12-11/2026-12-12, within 60-day tool class and 2-year
  method class at reference 2026-12-12); measured by the checker run.
- `files_of` root cause re-measured 2026-12-12: seat-prefixed entry -> `['git2']`; plain path entry
  -> `['studies/git39-pool-health-fix-landing-1212.md']` (run in this clone, recorded above as E8).
- Full suite `python3 -m pytest -q`: checker-run; this study-only file adds no code and no test, so
  the suite's pass count is unchanged by this row.
- Squash/branch check: n/a — no landed commit for this row exists yet at HEAD `9590ec7`; the
  READY note will carry branch/sha + CHECK output once the row lands.
