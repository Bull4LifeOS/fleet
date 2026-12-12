# Git40 wave39 landing 2026-12-12: own in-clone commit absent -> board done 07:14:23Z (filed->done 1229 s; cohort filed 06:53:26Z-06:53:56Z, done 07:13:43Z-07:14:31Z, 48 s span) — READY leg absent, first-try not proven

Study date: 2026-12-12
Row: t_261212072107b62153 (SL-GOAL fill17b, seat git40, slug `git40-wave39-landing-1212`)
Subject row: t_26121206535439503a (SL-GOAL fill17b allocation, seat git40, landed file `studies/git40-wave39-landing-1212.md`, done 07:14:23Z)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill17b brief allocation (wave "burst_lander landed 25 git rows",
`done_at 2026-12-12T07:13:43Z-07:15:04Z` checker-counted window, wave may
have continued, leader probe `2026-12-12T07:20:09Z` OPEN=0 each) plus this
clone at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (committer stamp
`2026-12-12T02:54:52-05:00` = `2026-12-12T07:54:52Z`), read
`2026-12-12T09:17:06Z` (shell `date -u` this run). Nothing after the
freeze is claimed and no timestamp is invented. Stand-down checked
before writing: no file at this path existed in-tree (439 entries in
`studies/`, 0 matching `wave39` for this seat), and
`git log --all -- studies/git40-wave39-landing-1212.md` is empty, so
nothing landed first from another row. This worktree carried the
pre-existing unstaged `opencode.json` harness edit at turn start; it
is never staged or committed by this study (only this studies file
is).

Provenance labels: **B** = brief-supplied (hub board, not in this
clone), **R** = repo-verified in this clone, **D** = derived by
`datetime` subtraction / row-id decode on labelled stamps, recomputed
2026-12-12. Board notes (claim/SEEN/mirror/READY/FIX/LANDED
timestamps) are not stored in this clone — `.superleader/` is
gitignored (`.gitignore:7-8`, 2026-12-12;
`studies/git40-wave37-landing-1212.md:28-30`, 2026-12-12).

FILES: studies/git40-wave39-landing-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-wave39-landing-1212.md` auditing
  the just-landed git40 row `t_26121206535439503a` (done `07:14:23Z`,
  fill17b allocation): note chain claim/SEEN/mirror -> READY at/by/sha
  -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Cite row ids + note timestamps,
  state freeze times; stand down only if this same file landed first
  from another row.
- BEST: update-not-duplicate the wave37/wave38 studies for this seat.
  This subject is a new row, not a predecessor's author row, so the
  wave39 legs are new and replayable: filed `2026-12-12T06:53:54Z`
  (row-id decode, D) -> board done `2026-12-12T07:14:23Z` (B,
  fill17b brief), i.e. filed->done lag **1229 s**, against the
  allocated cohort filed `06:53:26Z-06:53:56Z` (30 s span) and done
  `07:13:43Z-07:14:31Z` (48 s span), filed->done 1217-1252 s. No
  in-clone commit resolves for this row id (R replay, 2026-12-12), so
  commit->done and READY legs stay absent, labelled absent — not
  backfilled from any predecessor's subject chain.
- DATA: snapshot = fill17b brief (subject row, done `07:14:23Z`, wave
  window, probe `07:20:09Z`, other-open-rows at freeze) + in-tree
  replay measured 2026-12-12: `git log --all --grep=<row id>` for all
  17 allocated rows (2/17 resolved to commits — git13
  `e3684fe91366`, git19 `8cbc5014c8c5` — both SL-PLAN round 33;
  15/17 absent, including own), `git log --all --grep=t_2612120653`
  (12 commits, none for the 06:53:34Z-06:53:56Z ids), ancestor check
  vs HEAD `09c6b5746f73`, the wave37/wave35/wave32 predecessor
  studies, plus `tools/study_freshness_check.py:30,73-77` thresholds
  (tool 60d, method 2y, read 2026-12-12). Grep on 2026-12-12 for
  the subject row id in tree text hits nothing (0 lines); no
  READY/FIX note text for this row exists in the clone. `tools/test_study_door.py`
  named in the kit preamble does not exist in this clone (`tools/`
  holds only `study_freshness_check.py`, 2026-12-12), so the
  in-file STUDY note plus the freshness checker substitute, as in
  the sibling studies.
- PLAN: (1) stand-down + slug check in tree and git history (done,
  clear); (2) decode filed stamps and recompute filed->done for all
  17 allocated rows by row id (done this run, stdlib `datetime`);
  (3) in-clone commit replay for all 17 row ids (done this run, 2/17
  resolved); (4) evidence + chain tables separating B/R/D/absent,
  keying every stamp by row id (not seat); (5) rank rules updated
  for a wave landing whose only stamped legs are filed/done, with
  commit and hub legs absent and a 48 s done span; (6) checker
  sub-agent re-runs brief CHECK + freshness + full suite; (7) commit
  only this studies file, never the harness `opencode.json` edit.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates B/R/D/absent with freezes named
  and the allocated-wave span distinguished from the 25+ brief wave
  span; ranked recipe names a winner and a first rule; `git status`
  shows only this file staged by this row; full suite green; READY
  carries branch/sha + CHECK output.

## Question

Chain: claim/SEEN/mirror -> READY (at/by/sha) -> commit -> LANDED
(note sha/at). For subject row `t_26121206535439503a` (fill17b brief:
done `2026-12-12T07:14:23Z`): which legs are stamped, what is the
READY->LANDED latency without inventing stamps, was it first-try or
FIX-rounds, was there brief-404/mirror lag, and what should the next
seat copy — ranked?

## Evidence table

All clock times 2026-12-12 unless stated. Derived gaps recomputed
2026-12-12 by `datetime` subtraction; row-id filed times decoded
from `t_261212HHMMSS…` (D, same decode as
`studies/git40-wave37-landing-1212.md:96-99`, 2026-12-12). Commit
clocks are git committer stamps converted to UTC this run.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, subject `t_26121206535439503a` done `07:14:23Z` | fill17b brief, seat git40 (B) | The question and the own endpoint stamp: board done `2026-12-12T07:14:23Z`. No READY sha/at is named in the brief |
| E2 | Wave context: burst_lander flipped 25 git rows in `07:13:43Z-07:15:04Z` window (checker-counted, wave may have continued), zeroing the 17 allocated seats; leader probe `07:20:09Z` read OPEN=0 each | fill17b brief Intent (B) | Own done is inside a closed wave; probe is +346 s after own done and +338 s after the last allocated flip `07:14:31Z` (D, E12) — seats were measured zeroed before fill17b filed replacements. Allocated (17) done span `07:13:43Z-07:14:31Z` (48 s) is a strict sub-span of the brief wave span (81 s); do not conflate populations even though endpoints are close |
| E3 | Own filed stamp (row-id decode) | `t_26121206535439503a` -> `2026-12-12T06:53:54Z` (D) | Chain start available in-clone |
| E4 | Own in-clone commit replay | no commit in `git log --all` names this row id (R, measured 2026-12-12; 2/17 allocated ids resolve — git13 `e3684fe91366`, git19 `8cbc5014c8c5`, both SL-PLAN round 33) | No commit sha, no parent, no diff, no committer clock for this row in this clone. The strongest in-clone LANDED identifier is absent; the brief's board done `07:14:23Z` is the only stamped LANDED endpoint. Do not invent a commit sha |
| E5 | filed -> board-done lag (own) | filed `06:53:54Z` (D) -> done `07:14:23Z` (B) = **1229 s** (D) | The computable latency proxy: hub flip followed the filed stamp by 1229 s. No commit leg exists to split it (E4) |
| E6 | Wave39 filed/done spans + order (allocated cohort) | All 17 allocated rows replayed by row id 2026-12-12: filed window `06:53:26Z-06:53:56Z` (30 s span, D), board-done window `07:13:43Z-07:14:31Z` (48 s span, B stamps); per-row filed->done 1217-1252 s (D arithmetic, this run) | Own filed->done 1229 s sits inside the 1217-1252 s band, 12 s above the minimum (git19/git22, 1217 s) and 23 s below the maximum (git16, 1252 s). Filed order and done order are **not** identical (e.g. git37 filed 06:53:50 done 07:14:14, before git26 filed 06:53:37 done 07:14:23), so pass order is not strictly filed order — but the band is narrow (35 s wide) and filed->done stays within 1217-1252 s for all 17 |
| E7 | Allocated span vs brief wave span (do not conflate populations even when endpoints are close) | Allocated 17 done stamps span `07:13:43Z-07:14:31Z` (48 s, B); brief wave window is `07:13:43Z-07:15:04Z` (81 s, B, "25 rows", wave may have continued); allocated filed stamps span `06:53:26Z-06:53:56Z` (30 s, D) | Endpoints share the first flip (`07:13:43Z`, git19) because git19 is allocated, but the brief wave runs 33 s longer to `07:15:04Z` and contains 8 rows outside the allocated 17 (consistent with "25"). Those 8 rows' filed/done stamps are absent here (brief warns the wave may have continued), so their filed->done and any lag band must not be folded into 1217-1252 s. Quote "17 allocated rows, 48 s span" with the population named |
| E8 | Own claim / SEEN / mirror stamps | absent (R: no board DB in clone, `.superleader/` gitignored `.gitignore:7-8`; tree grep 2026-12-12 for the row id returns 0 hits) | No claim/SEEN/mirror leg computable for this row; cells stay absent. No brief-404 evidence for this row exists in clone or brief — the fill16b/fill23b brief-404 rows in E11 are other seats at freeze, not this row |
| E9 | Own hub READY note (at/by/sha) | absent (R, same grep; fill17b brief names no READY sha/at for this row) | READY->LANDED duration is **not computable** as a hub-leg duration. Bounded only: READY <= board done `07:14:23Z` if chain order held, and filed->done = 1229 s (D) is an outer bound, not a measurement |
| E10 | FIX rounds / first-try | No FIX note for this row id anywhere in tree or commit subjects (R grep 2026-12-12 = 0 hits); in-clone commit count for this row id = 0 (E4) | First-try is **indeterminate, bounded [0,1]**, not proven: zero commits in-clone proves no landing commit was replayed, not zero FIX rounds (a FIX round would be a hub note + re-READY, neither stored in-clone). Same bound discipline as the wave37 study E10 (`studies/git40-wave37-landing-1212.md:113`, 2026-12-12) and the census method (`studies/git48-lander-first-try-rate-1210.md`, 2026-12-10) |
| E11 | Other open rows at fill17b freeze (context, B) | ~20 READY rows still await verdicts — cite at freeze time; fill16b/fill23b rows claimed-stuck BURST brief-404 (mirror lag) — if a brief shows the same, wait for BRIEF-MIRROR; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, and the allocation flags separate blocked rows for git13 and git28 seats distinct from their landed wave39 rows in E6 (all B, fill17b brief "Other open rows" + allocation) | Cite as frozen snapshot at probe `07:20:09Z`, never as landed/failed outcomes. This study touches none of them. Note git40 has no separate blocked-row flag in the brief allocation |
| E12 | Wave-relative position of own done | allocated wave `07:13:43Z`-`07:14:31Z`, own `07:14:23Z` (B stamps, D arithmetic) | **+40 s into the 48 s allocated span, 83% through, 8 s before allocated end**; position measures lander pass order (E6), not seat pace. Probe `07:20:09Z` is +346 s after own done (D) |
| E13 | Stand-down / slug uniqueness | allocated path absent pre-write; `studies/` = 439 entries, 0 `wave39` for this seat (R, measured 2026-12-12T09:17:06Z) | Done-when 0 clear: no same-file landing from another row precedes this write |
| E14 | Cohort filing cluster (queue age is not seat pace) | Row-id filed decodes (D): all 17 allocated rows filed in one 30 s cluster `06:53:26Z-06:53:56Z`; filed->done 1217-1252 s (E6) | The allocated cohort is a single filing wave landing in one lander pass, and E5's filed->done (1229 s, own) sits mid-band because the lander flipped in roughly filed order (done span 48 s vs filed span 30 s). Filed->done mixes queue age with seat time — judge seats and lander on their own legs, never pooled. The 2 rows whose row ids resolve to commits (git13, git19, both SL-PLAN round 33, filed 06:53:26-06:53:27) are the only ones with an in-clone LANDED identifier; the other 15 have none (E4) |

### Chain table (subject row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| filed -> claim -> SEEN -> mirror | `06:53:54Z` (D decode) / absent / absent / absent | — | filed decoded; claim/SEEN/mirror **absent** (E3, E8) |
| SEEN -> READY (hub) | absent / absent | not computable | **absent** (E8, E9) |
| READY -> commit | absent -> absent | not computable | **absent** (E4, E9) |
| commit -> LANDED (board done) | absent -> `07:14:23Z` (B) | not computable; filed->done 1229 s is an outer bound only | **endpoint stamped only** (E4, E5, E9) |
| filed -> done | `06:53:54Z` -> `07:14:23Z` | **1229 s** | derived (E1, E3) |
| wave start -> own done | `07:13:43Z` -> `07:14:23Z` | **40 s** (83% of 48 s allocated span) | derived (E2, E7, E12) |
| own done -> probe | `07:14:23Z` -> `07:20:09Z` | **346 s** | derived (E2) |

## Sources

Reference date: study date above (2026-12-12). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py:30,73-77`,
read 2026-12-12).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill17b brief, this allocation (wave window, probe, done 07:14:23Z, other open rows) | 2026-12-12 | row t_261212072107b62153 brief, allocation git40 | tool (60d) | E1, E2, E7, E11, E12: question, endpoint, freeze |
| 2 | Wave37 landing study, same seat (predecessor) | 2026-12-12 | `studies/git40-wave37-landing-1212.md:1-6,28-30,94-130,146-191` | tool (60d) | Chain-absence bound form; row-vs-subject distinction; E8/E10 discipline |
| 3 | Wave35 landing study, same seat | 2026-12-12 | `studies/git40-wave35-landing-1212.md` | tool (60d) | Board-absence and row-id decode precedents; wave35 band context |
| 4 | Wave32 landing study, same seat | 2026-12-12 | `studies/git40-wave32-landing-1212.md` | tool (60d) | Board-absence and row-id decode precedents; wave32 band context |
| 5 | In-clone commit replay, wave39 allocated cohort (this run) | 2026-12-12 | `git log --all --grep=<row id>` for 17 rows + `git log --all --grep=t_2612120653` + `datetime` lags, measured 2026-12-12 | tool (60d) | E4, E5, E6, E7, E14: 2/17 resolved, 15/17 absent, filed/done spans, filed->done band 1217-1252 s |
| 6 | Lander first-try census method | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2y) | E10: no-send-back bound discipline for first-try |
| 7 | Study freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:2-8,30,65-77` | tool (60d) | Age classes above; CHECK below |

## Findings

1. **This row's computable chain is filed -> board done, and its
   in-clone commit leg is absent.** E3+E5: filed `06:53:54Z` (D) ->
   board done `07:14:23Z` (B) = 1229 s. Against the allocated cohort
   (E6: filed->done 1217-1252 s, 17 rows, filed span 30 s, done span
   48 s), this row sits mid-band (12 s above the minimum, 23 s below
   the maximum). Nothing about its seat pace is exceptional; the
   whole cohort lands inside a 35 s band, which is a lander pass, not
   17 independent seat speeds. Unlike wave37, where every allocated
   row resolved to a commit (23/23) and a commit->done band could be
   measured (274-493 s), here only 2/17 row ids resolve to commits
   (E4, E14), so no commit->done band exists for this wave and the
   honest proxy is filed->done with the population named.
2. **The allocated wave is a strict sub-span of the brief wave, and
   "25 rows" is not "17 allocated".** E7: allocated 17 done stamps span
   `07:13:43Z-07:14:31Z` (48 s); brief wave spans `07:13:43Z-07:15:04Z`
   (81 s, 25 rows, may have continued). The first flip is shared
   (git19 is allocated), but the brief wave runs 33 s longer and
   contains 8 rows outside the allocated 17. Their filed/done stamps are
   absent here (brief warns the wave may have continued past
   `07:15:04Z`), so no lag band may claim them. Name the population on
   every span, even when the endpoints are close (same lesson as
   wave37 E7, wave35, wave32).
3. **READY->LANDED latency remains not computable; filed->done is the
   outer bound, not the measurement.** E9: no READY at/by/sha in brief
   or clone, so the hub leg has no lower anchor; only the filed bound
   (1229 s, own) exists. The cohort is a single filing cluster (E14),
   so filed->done mixes queue age with seat time — judge seats and lander
   on their own legs, never pooled.
4. **First-try: bounded, not proven; mirror lag: absent here.** E10:
   zero FIX-note evidence in-clone and zero in-clone commits for this
   row — consistent with first-try landing, equally consistent with a
   FIX round whose notes live only on the hub. E8: no brief-404/mirror
   evidence for this row in clone or brief (the fill16b/fill23b-404
   rows are freeze context for other seats, E11). Quote the bound [0,1]
   with identity 0/0 commits in-clone for this row (E4). "No FIX found
   in clone" must never be upgraded to "first-try proven", and "no mirror
   note in clone" must never be upgraded to "no mirror lag on the hub".
5. **Freeze-then-file worked again.** E2: probe at `07:20:09Z`
   (+346 s after own done / +338 s after the last allocated flip) confirmed
   OPEN=0 before fill17b allocated replacements, so the allocated cohort
   is a closed wave, not a partial snapshot. E11's ~20 READY + fill16b/
   fill23b brief-404 + 7 HELP-blocked rows are cited as frozen at that
   probe, with verdicts explicitly not claimed. Note git40 has no
   separate blocked-row flag in the brief allocation, unlike git13 and
   git28 seats.
6. **In-clone commit availability differs sharply between waves.**
   E4+E14: wave37 replayed 23/23 allocated row ids to commits; wave39
   replays 2/17 (git13 and git19, both SL-PLAN round 33 commits filed
   06:53:26-06:53:27). The other 15 allocated row ids (06:53:34-06:53:56)
   resolve to no commit in this clone. This is a real, measured
   difference in auditability, not a gap to paper over: a row whose
   commit cannot be replayed cannot have its READY->LANDED latency
   measured, only bounded. Treat "0 commits found in-clone" as a
   property of the row's evidence, not as evidence of absence on the hub.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 keeps every claimed duration stamped
by row id (0.35), C2 makes READY->LANDED measurable next wave
(0.25), C3 cuts post-commit flip lag (0.15), C4 no wasted
re-study of already-landed rows (0.25).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Row-id-keyed replay-and-bound: stamp filed/commit/done per row id at land time; label allocated vs brief-wave populations even when spans are close; report filed->done band + order + spans; keep hub legs absent until stored; first-try quoted as a bound; treat 0 in-clone commits as an evidence property, not absence | 5 | 5 | 4 | 5 | **4.85** |
| B. Quote the brief's 25-row wave span as the measured cohort span for the 17 allocated rows | 2 | 2 | 3 | 4 | 2.65 |
| C. Infer READY time from done minus cohort median filed->done | 1 | 2 | 3 | 3 | 2.05 |
| D. Declare first-try (and no mirror lag) from absence of FIX/mirror evidence in clone | 2 | 1 | 3 | 4 | 2.40 |
| E. Treat 0 in-clone commits as proof the rows never landed | 1 | 1 | 2 | 2 | 1.60 |

**Winner: Option A.** B mislabels the measured population, however
close the endpoints (Finding 2). C invents the missing anchor and
hides this wave's tight 1217-1252 s band behind a median (Finding 1).
D upgrades absence to proof (Finding 4). E upgrades "not found in
clone" to "never landed", which contradicts the brief's board done
stamps (E1, E2). A is the only option under which the next wave-style
audit can time the READY leg instead of re-bounding it, and under
which a row with no replayable commit is still audited honestly.

### Leader rules (ranked — do first first)

1. **Do this first: key every stamp by row id — filed, READY
   (at/by/sha), commit sha, board done_at — and name the population
   (allocated N vs brief-wave N) on every span.** Wave27 needed a
   correction study because a seat-level stamp was read as a row's
   own LANDED; wave29 repeated the lesson at span level; wave32,
   wave35, wave37 and wave39 show endpoints can coincide or be close
   while populations still differ (E7). A stamp or span without its
   population is a collision waiting for its next seat.
2. **Report READY->LANDED only when both stamps exist; otherwise
   report filed->done with band, order, spans and trend — never the
   median alone, never the last row's lag as typical.** Wave39
   measured 2026-12-12: band 1217-1252 s, 17 rows, filed span 30 s,
   done span 48 s, own 1229 s (E5, E6). The hub READY leg stays
   labelled absent (E9), never back-filled.
3. **Quote first-try as a bound until FIX notes are stored
   clone-side.** In-clone evidence here: commits 0/0 for this row,
   FIX evidence 0 either way (E4, E10). Bound [0,1] today; a stored
   READY/FIX note chain turns it into a measurement. Same for mirror
   lag: absent-in-clone is not absent-on-hub (E8).
4. **Judge seats on filed->done within their filing cluster, judge the
   lander on commit->done (when replayable), spans and order fidelity
   — never on done_at position.** Own filed->done 1229 s (E5) sits
   mid-band (E6); own +40 s wave position (E12) is pass order only.
   Pooling them rewards queue luck as seat speed. Where commits are
   not replayable, say so and bound instead of measuring (Finding 6).
5. **Freeze, probe, then file replacements; cite READY rows as
   frozen snapshots.** Probe +346 s after own done here (E2); the
   ~20 claimed + fill16b/fill23b brief-404 + 7 HELP-blocked rows
   (E11) are that freeze's contents, not outcomes. Note git13 and
   git28 seats carry separate blocked rows; git40 does not.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave39-landing-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave39-landing-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured)

Filled in after the checker sub-agent run; see READY note for
branch/sha + CHECK output.

## FILES

studies/git40-wave39-landing-1212.md (new)
