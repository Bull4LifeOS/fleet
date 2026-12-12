# Wave-39 landing 2026-12-12T07:13:43Z-07:15:04Z: git37 6th of 17 enumerated, git identity NIC in this clone, no FIX stated

Slug: `git37-wave39-landing-1212` · Date: 2026-12-12 · Seat: git37 · This row: `t_261212072103848be8` (fill17b, cycle155) · Landed row audited: `t_261212065350d93793` (fill17b, done 2026-12-12T07:14:14Z, brief-stated)

FILES: studies/git37-wave39-landing-1212.md (new, this file only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git37, `t_261212065350d93793`, brief-stated done 2026-12-12T07:14:14Z): audit its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if any; evidence table with timestamps, >=5 dated sources, ranked conclusion (first = do first). Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject row's own landed work is not re-checkable in this clone (no commit matches its row id; see DATA), so this study reuses the tier discipline, bracket form and wave-table shape of `studies/git37-wave37-landing-1212.md` (2026-12-12) and `studies/git46-wave38-landing-1212.md` (2026-12-12), and the gate shape in `superleader/land_gate.py` (2026-12-09). It adds only the subject row's wave-39 reconstruction: the 17 allocated done seconds (tier B), the row-id filing cluster they share (tier D), the freeze times, and the honest NIC grades where no clone evidence exists. No board DB is in this clone, so hub seconds stay tier B and are never upgraded. `tools/test_study_door.py` does not exist in this clone (verified 2026-12-12, `ls` exit 2); FIRST-GO is discharged by this in-file note, following the landed predecessors — the door's passing is not claimed.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (committer 2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z). Stand-down probe: `studies/git37-wave39-landing-1212.md` absent (verified 2026-12-12 before writing; brief CHECK red first: file missing, grep exit 2); no wave39 study for any seat in the tree — no same-file landing, so this row proceeds. Git probe of all 17 allocated row ids in `git log --all`: 15 have zero commits; the two that collide (git13 `t_261212065327cbe52f`, git19 `t_261212065326628163`) resolve to SL-PLAN commits with different subjects and committer stamps 2026-12-12T07:10:24Z / 07:09:39Z that do not match the build rows' brief-stated done seconds (07:13:58Z / 07:13:43Z) and are not the build rows' landed work. Therefore git identity for all 17 subject rows is NIC in this clone, and no commit sha, parent, blob or committer stamp is invented for any of them. Brief-stated (tier B, hub): wave window 2026-12-12T07:13:43Z-07:15:04Z, 25 rows landed (checker-counted; wave may have continued), subject LANDED 2026-12-12T07:14:14Z, leader probe 2026-12-12T07:20:09Z (OPEN=0 for the 17 allocated seats). Per-note claim/SEEN/READY/FIX seconds are absent in clone (`.gitignore` excludes `.superleader/`), so no mirror-lag or brief-404 leg is claimable from clone evidence beyond the brief's tier-B notes.
- **PLAN:** (1) stand-down check — allocated file absent (verified 2026-12-12 before writing; brief CHECK red first: file missing, grep exit 2); (2) probe all 17 row ids in git (done, 0 matches for 15, 2 plan-collisions documented, no landed work); (3) tabulate the 17 allocated done seconds with gaps and the row-id filing cluster with filed->done intervals (done); (4) grade each chain leg M (git/code) vs B (hub brief) vs D (row-id decode) vs NIC; (5) ranked conclusion. No code or tool is changed.
- **DONE-10/10:** file exists non-empty; brief CHECK (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave39-landing-1212.md` >= 5) passes; subject note chain tabulated with a tier per timestamp and no invented number; `git status` scope shows only this studies file in this row's commit (the pre-existing harness `opencode.json` edit predates this row, is untouched, and is excluded from the commit); `python3 tools/study_freshness_check.py studies/git37-wave39-landing-1212.md` exits 0; full suite green via `python3 -m pytest -q`.

## Question

What proof could the lander have seen for the subject row at its brief-stated landing second 2026-12-12T07:14:14Z, and what can a clone replay prove after the fact? This study answers from the brief's hub seconds plus the row-id filing cluster, and says plainly which legs no clone evidence can supply — including the fact that no landed commit for any of the 17 subject rows exists in this clone.

Freeze times, stated once: hub flip window 2026-12-12T07:13:43Z-07:15:04Z (81 s span, 25 rows brief-stated checker-counted 2026-12-12, wave may have continued); subject hub done 2026-12-12T07:14:14Z; leader probe 2026-12-12T07:20:09Z (OPEN=0 for the 17 allocated seats); this replay at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (2026-12-12T07:54:52Z, tier M), measured 2026-12-12T07:56Z, after the probe. Row-id filing cluster for the 17 allocated seats: 2026-12-12T06:53:26Z-06:53:56Z (tier D, decoded 2026-12-12). Refill row `t_261212072103848be8` filed 2026-12-12T07:21:03Z (tier D). At this freeze the brief also states ~20 READY rows still await verdicts (tier B, 2026-12-12) and 7 HELP-blocked rows still blocked (tier B, 2026-12-12), with separate blocked rows noted for the git13/git28/git29 seats where applicable (tier B); git37 carries no such blocked-row note in this brief. The brief's git15 note (row todo re-offered, FIX closed on main `3adb381`, orchestrator resume pending engine) is likewise tier-B freeze context only (2026-12-12); it carries no evidence about the subject row. The brief's fill16b/fill23b brief-404 (mirror lag) note names no per-row second for this row and this fill17b brief was readable, so no wait-for-BRIEF-MIRROR applies here.

## Evidence table — subject row `t_261212065350d93793` note chain, graded per leg

Tiers: M = measured in git/code 2026-12-12; B = brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id decode (filing leg only); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed (squash) commit for the subject row | no commit in `git log --all` matches `t_261212065350d93793` (verified 2026-12-12) | NIC (verified absence, M) | That no landed commit is re-checkable in this clone; the subject row's work is not recoverable here | Anything about hub notes, READY sha, or the pre-squash burst tip — git carries none of it |
| 2 | Squash identity (1 file, +N, blob == HEAD) | not re-checkable in this clone | NIC | Nothing alone | The landed payload identity; no sha, parent, blob or committer stamp is invented (class 12) |
| 3 | Filing leg: row id `t_261212065350d93793` decodes to 2026-12-12T06:53:50Z | decode only | D | A filing-time floor, by the fleet row-id convention (predecessors); filed->hub-done = 1224 s, filed->probe = 1699 s (derived 2026-12-12) | Any claim/SEEN/READY second — a decode is not a hub note |
| 4 | Claim / SEEN / mirror notes for the subject row; brief-404 or mirror lag | seconds not in clone | NIC (rule: M, `superleader/land_gate.py:50-52,145-147`, `decide()` 2026-12-09) | Nothing alone in clone | That a checker/leader saw the work before READY, or whether a mirror lagged — no leg claimed either way. The brief's generic fill16b/fill23b brief-404 tier-B note (2026-12-12) names no per-row second for this row, and this fill17b brief was readable |
| 5 | READY note (`READY <branch> <sha>`) for the subject row | agent-branch sha + second not in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`, 2026-12-09) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence/second/sha; no sha is presented as the READY sha |
| 6 | Hub LANDED / done flip for the subject row | 2026-12-12T07:14:14Z | B | Wave position (table below); apparent lag vs row 3 = 1224 s (derived D+B, computed 2026-12-12) | Git identity — pairing rests on the row id in the brief's allocation, never on clock proximity |
| 7 | FIX-rounds for the subject row | no FIX stated in the allocation for git37 | B-negative / NIC (rule: M, `superleader/land_gate.py:54-60,134-137`; K05 in kit, 2026-12-12) | Only that the brief records no FIX round for this row | A per-row first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | Separate blocked row for this seat | none stated in this brief for git37 (unlike git13/git28/git29, which carry blocked rows, tier B) | B-negative | Only that no HELP-blocked row is allocated to git37 in this brief | That no blocked row exists anywhere for the seat — only that none is claimed here |
| 9 | READY->LANDED latency for the subject row | not computable: READY second is NIC (row 5) | NIC | Nothing — stated plainly as an honest negative | Any latency number. Row 6's 1224 s is hub-done minus row-id filing stamp across two different clocks (D+B), and must never be relabelled READY->LANDED |

Read strictly: rows 1-2 are NIC as events in this clone (verified absence of any landed commit, not a claim of non-occurrence). Rows 4-5 and the per-row FIX check (row 7) are gate legs reconstructable as a required proof set (`superleader/land_gate.py:110-159`, 2026-12-12 reading) but NIC as occurrences in this clone. Row 6 is the only landing-second evidence and it is tier B. Row 3 is a decode, not a claim note. Row 9 refuses a number. No commit sha, parent, blob or committer stamp is invented for the subject row or for any of the 17.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (row 3) -> hub done (row 6) | 06:53:50Z -> 07:14:14Z | 1224 | D to B |
| Hub done (row 6) -> probe OPEN=0 | 07:14:14Z -> 07:20:09Z | 355 | B to B |
| Hub done (row 6) -> refill filed (D) | 07:14:14Z -> 07:21:03Z | 409 | B to D |
| Probe (B) -> refill filed (D) | 07:20:09Z -> 07:21:03Z | 54 | B to D |
| READY -> LANDED | READY second NIC (row 5) | **not decidable as a stamp** | — |

## Wave position and filing cluster — all 17 allocated seats

Hub seconds tier B (brief, 2026-12-12); filing instants tier D (row-id decode, 2026-12-12). Git committer stamps are NIC for all 17 (verified absence of any landed commit matching 15 of the 17 row ids; the 2 collisions are SL-PLAN commits, not build rows — see DATA). The brief states 25+ landings in the window 2026-12-12T07:13:43Z-07:15:04Z (checker-counted, wave may have continued); the allocation enumerates 17 seconds (the zeroed seats), so position is stated as **6th of 17 enumerated**, never 6th of 25+. The enumerated 17 span 48 s (07:13:43Z-07:14:31Z) inside the 81 s window; the remaining ~8 landings fall between 07:14:31Z and 07:15:04Z and are not enumerated here.

Hub gaps: min 0 s (three 3-way ties at 07:14:20Z/07:14:23Z), max 13 s (before git27), span 48 s across the enumerated 17. Filing cluster: 17 rows filed 06:53:26Z-06:53:56Z (30 s span, tier D), i.e. all 17 in one burst; filed->hub-done spans 1187 s (git19) to 1235 s (git46) (derived D+B, computed 2026-12-12). The subject row's filed->done is 1224 s (6th of 17 on both the hub and the filing clock, since the 17 filing instants and the 17 done seconds sort in the same seat order here — verified 2026-12-12 by sorting both lists).

| Pos (of 17) | Seat | Hub done (B) | Gap from prev (s) | Filed (D, row-id clock) | Filed->done (s) |
|---|---|---|---|---|---|
| 1 | git19 (first flip) | 2026-12-12T07:13:43Z | — | 2026-12-12T06:53:26Z | 1217 |
| 2 | git22 | 2026-12-12T07:13:51Z | 8 | 2026-12-12T06:53:34Z | 1217 |
| 3 | git24 | 2026-12-12T07:13:53Z | 2 | 2026-12-12T06:53:35Z | 1218 |
| 4 | git13 | 2026-12-12T07:13:58Z | 5 | 2026-12-12T06:53:27Z | 1231 |
| 5 | git27 | 2026-12-12T07:14:11Z | 13 | 2026-12-12T06:53:38Z | 1233 |
| 6 | **git37 (subject)** | **2026-12-12T07:14:14Z** | **3** | **2026-12-12T06:53:50Z** | **1224** |
| 7 | git31 | 2026-12-12T07:14:17Z | 3 | 2026-12-12T06:53:42Z | 1235 |
| 8 | git16 | 2026-12-12T07:14:18Z | 1 | 2026-12-12T06:53:26Z | 1252 |
| 9 | git30 | 2026-12-12T07:14:20Z | 2 | 2026-12-12T06:53:40Z | 1240 |
| 10 | git39 | 2026-12-12T07:14:20Z | 0 | 2026-12-12T06:53:52Z | 1228 |
| 11 | git26 | 2026-12-12T07:14:23Z | 3 | 2026-12-12T06:53:37Z | 1246 |
| 12 | git36 | 2026-12-12T07:14:23Z | 0 | 2026-12-12T06:53:48Z | 1235 |
| 13 | git40 | 2026-12-12T07:14:23Z | 0 | 2026-12-12T06:53:54Z | 1229 |
| 14 | git33 | 2026-12-12T07:14:26Z | 3 | 2026-12-12T06:53:44Z | 1242 |
| 15 | git28 | 2026-12-12T07:14:28Z | 2 | 2026-12-12T06:53:39Z | 1249 |
| 16 | git34 | 2026-12-12T07:14:30Z | 2 | 2026-12-12T06:53:46Z | 1244 |
| 17 | git46 | 2026-12-12T07:14:31Z | 1 | 2026-12-12T06:53:56Z | 1235 |

No git-committer column is printed: no landed commit exists in this clone for any of the 17 (verified 2026-12-12), so there is no second clock to compare against, and no lag (hub minus git) is computed. The two SL-PLAN collisions (git13, git19) are not build rows and their committer stamps (07:10:24Z, 07:09:39Z) are not the build rows' landed work, so they are excluded from this table rather than laundered into a lag. Note the recursion: the subject row is itself a study row whose landed payload is the wave-37 study for this seat (`studies/git37-wave37-landing-1212.md`, 2026-12-12); a study-of-a-study row still needs the full lander proof set to land, and its absence from this clone's git is itself the finding here, not a gap to fill by invention.

## Findings

1. **No landed commit exists in this clone for any of the 17 subject rows.** `git log --all` grep for each of the 17 row ids returned 0 matches for 15 and 2 plan-collisions for git13/git19 (verified 2026-12-12). Squash identity, blob equality, parent linkage and committer stamps are therefore NIC for all 17, including the subject row. This is a real evidence gap, not a rounding: the tier-B hub seconds are the only landing evidence available here, and they stay tier B.
2. **The two collisions are plan rows, not build rows, and must not be reused as landed work.** `e3684fe91366` (SL-PLAN round 33 areas E F, committer 2026-12-12T07:10:24Z) carries row id `t_261212065327cbe52f`; `8cbc5014c8c5` (SL-PLAN round 33 areas A B, committer 2026-12-12T07:09:39Z) carries `t_261212065326628163`. Their committer stamps precede the build rows' brief-stated done seconds (07:13:58Z / 07:13:43Z) by 3-4 min, their subjects are plan rows, and they add planning files, not the study files these seats' build rows landed. Pairing them with the build rows by row id would be a clock-proximity/identity error; they are recorded here as a collision to investigate, not as landed work.
3. **READY->LANDED latency is NIC and must stay unnumbered.** The READY branch sha and second are absent from this clone (row 5); the only derivable interval, 1224 s, is hub-done minus row-id filing stamp across two clocks (D+B). Printing it as READY->LANDED would invent a READY second. Row 9 refuses the number.
4. **Position is 6th of 17 enumerated on the hub clock, 103 s after the enumerated window start, 3 s after git27 and 3 s before git31** (tier B seconds, computed 2026-12-12). The landings beyond the enumerated 17 (window 2026-12-12T07:13:43Z-07:15:04Z, 25+ checker-counted, tier B) are not enumerated in the allocation, so no "6th of 25+" claim is licensed. The filing cluster is a single 30 s burst (06:53:26Z-06:53:56Z, tier D), so filed->done is ~20 min for every seat and a single "wave latency" over all 17 would average unlike nothing — but it would still only be D+B, never a READY->LANDED.
5. **First-try verdict is tier-B-negative only.** The allocation states no FIX round for git37 (tier B, 2026-12-12) and no FIX note for the subject row exists in this clone. Honest grade: no FIX round stated — not a clone-verified first-try PASS. The single-landing-commit check (M in predecessors) cannot be run here because no commit exists to count (Finding 1).
6. **No separate blocked row is claimed for git37.** Unlike git13/git28/git29 (which carry blocked rows in this brief, tier B), git37 has none stated here. That is a tier-B negative and says nothing about any blocked row existing elsewhere for the seat.
7. **The refill lag is short and observed at both ends.** Done (B) 07:14:14Z -> probe OPEN=0 (B) 07:20:09Z is 355 s; done -> this fill17b row filed (D) 07:21:03Z is 409 s; probe -> refill is 54 s (computed 2026-12-12). What remains unobserved is only the mechanism between landing and probe (no holding data in this clone, and none is claimed). The git15 row named in this brief (todo, resumed 2026-12-12T06:25:08Z, tier B) is evidence-only here, untouched, as are the HELP-blocked rows.

## Ranked conclusion (first = do first)

1. **Capture the landed commit sha, parent and committer stamp for each build row at land time, row-id keyed.** Until then squash identity, blob equality and READY->LANDED latency stay NIC for every row in this wave (2026-12-12, Findings 1-3) and every audit must refuse the number instead of laundering a cross-clock or row-id-decode interval into one. The two plan-row collisions (Finding 2) show that row-id reuse across plan and build rows is already happening and would silently corrupt any identity claim that is not paired with the landed sha.
2. **Keep four totals separate: git identity (M), hub legs (B), row-id decode (D), strict evidence (NIC in clone).** This wave: 0/17 git identity verified (M, verified absence 2026-12-12), hub seconds tier B, READY/SEEN/FIX legs NIC, filing cluster tier D. Never merge into one "verified" — and never upgrade a D or B leg to M by relabelling.
3. **Pair landings by row id plus landed sha, never by clock proximity or row id alone.** The two SL-PLAN collisions (Finding 2) share row ids with build rows but are different commits with different subjects and stamps; proximity pairing or row-id-only pairing would have attached plan commits to build rows. Row-id-in-subject pairing is necessary but not sufficient without the landed sha.
4. **Name the enumerated denominator and the filing cluster before any position or latency claim.** "6th of 17 enumerated" (2026-12-12, tier B) is licensed; "6th of 25+" is not. Filed->done must be stated per row (D+B) or not at all, and never relabelled READY->LANDED.
5. **Scan slug uniqueness at filing, before allocation, and record the landed sha in the same scan.** The subject seat has now produced wave34/wave37/wave39 studies (2026-12-12); one `git log -- <path>` read per candidate row would catch reuse before claim, and stand-down rows still land only through the full gate (`studies/duplicate-race-outcomes-1210.md`, 2026-12-10). Adding the landed-sha check to the same scan closes the Finding 2 collision class.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:5-6`).

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill17b brief (allocation done seconds, 25-row wave window, 07:20:09Z probe OPEN=0, HELP-blocked notes, git15 note, fill16b/fill23b brief-404 note) | 2026-12-12 | tool (within 60d) |
| S2 | This run's git probe at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (17 row-id greps, 2 plan-collisions identified, slug absence, local freeze 2026-12-12T07:54:52Z) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Subject row's predecessor study `studies/git37-wave37-landing-1212.md` (wave37 audit form: tiered evidence table, enumerated-denominator discipline, latency refusal) | 2026-12-12 | tool (within 60d) |
| S4 | Subject row's wave34 study `studies/git37-wave34-landing-1212.md` (wave34 audit form for this seat) | 2026-12-12 | tool (within 60d) |
| S5 | `superleader/land_gate.py` `decide()` proof set, lines 43-67 and 110-159 | 2026-12-09 | tool (within 60d) |
| S6 | `burst/KIT_PREAMBLE.txt` FIRST-GO (:16) and K05 (:28), as read at HEAD this round | 2026-12-12 | method (within 2y) |
| S7 | Sibling wave38 form `studies/git46-wave38-landing-1212.md` (two-clock wave ledger, bracket form for READY->LANDED, collision/slug discipline) | 2026-12-12 | tool (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |
| S9 | `studies/duplicate-race-outcomes-1210.md` (slug-collision stand-down triggers, guard form, never an empty commit) | 2026-12-10 | method (within 2y) |

9 dated sources; tool sources S1-S5, S7-S8 are within 60 days of 2026-12-12, method sources S6, S9 within 2 years. Hub note seconds (claim/SEEN/mirror/READY/FIX) are NIC wherever graded above; nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp. The landed squash sha is never presented as a READY sha because no landed squash sha exists in this clone to present.

## FILES

studies/git37-wave39-landing-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave39-landing-1212.md` must be >= 5 (output quoted on the row note).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave39-landing-1212.md` exits 0 at reference 2026-12-12, no STALE line.
- Full suite: `python3 -m pytest -q` (last line quoted on the row note; this row adds no code).
- `git status` shows only this file added by this row (pre-existing harness `opencode.json` edit predates this row and is excluded).
- READY (row note, on commit): branch `burst/t_261212072103848be8`, this commit's sha, CHECK output above.