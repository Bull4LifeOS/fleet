# Git40 wave35 landing 2026-12-12: own commit 05:40:18Z -> board done 05:44:03Z (lag 225s, cohort median 227s, band 188-245s) — READY leg absent, first-try bounded not proven

Study date: 2026-12-12
Row: t_261212054945386477 (SL-GOAL fill23, seat git40, slug `git40-wave35-landing-1212`)
Subject row: t_261212043109b7c98f (SL-GOAL fill22, seat git40, landed file `studies/git40-wave32-landing-1212.md`, done 05:44:03Z)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill23 brief allocation (wave "burst_lander landed 25 git
rows", `done_at 2026-12-12T05:43:28Z-05:44:26Z` window, leader probe
`2026-12-12T05:48:55Z` OPEN=0 each) plus this clone at HEAD
`7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer stamp
`2026-12-12T00:52:54-05:00` = `2026-12-12T05:52:54Z`), read
`2026-12-12T05:56:44Z` (shell `date -u` this run). Nothing after the
freeze is claimed and no timestamp is invented. Stand-down checked
before writing: no file at this path existed in-tree (345 entries in
`studies/`, 0 matching `wave35`), and
`git log --all -- studies/git40-wave35-landing-1212.md` is empty, so
nothing landed first from another row. This worktree carried the
pre-existing unstaged `opencode.json` harness edit at turn start; it
is never staged or committed by this study (only this studies file
is).

Provenance labels: **B** = brief-supplied (hub board, not in this
clone), **R** = repo-verified in this clone, **D** = derived by
`datetime` subtraction / row-id decode on labelled stamps, recomputed
2026-12-12. Board notes (claim/SEEN/mirror/READY/FIX/LANDED
timestamps) are not stored in this clone — `.superleader/` is
gitignored (`studies/git40-wave32-landing-1212.md:28-30`, 2026-12-12).

FILES: studies/git40-wave35-landing-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-wave35-landing-1212.md` auditing
  the just-landed git40 row `t_261212043109b7c98f` (done `05:44:03Z`,
  fill23 allocation): note chain claim/SEEN/mirror -> READY at/by/sha
  -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Cite row ids + note timestamps,
  state freeze times; stand down only if this same file landed first
  from another row.
- BEST: update-not-duplicate the wave32 study for this seat. This
  subject is that study's author row itself
  (`studies/git40-wave32-landing-1212.md:4`, 2026-12-12), so the
  wave35 legs are new and replayable: filed `2026-12-12T04:31:09Z`
  (row-id decode, D) -> squash commit `dd679f0957ef` at
  `2026-12-12T05:40:18Z` (R) -> board done `2026-12-12T05:44:03Z`
  (B, fill23 brief), i.e. commit->done lag **225 s**, against the
  allocated cohort band 188-245 s, median 227 s (D, this run,
  23/23 rows replayed). Hub legs before commit stay absent, labelled
  absent — not backfilled from the wave32 predecessor's subject
  chain (`t_26121203411262ee7d`, a different row).
- DATA: snapshot = fill23 brief (subject row, done `05:44:03Z`, wave
  window, probe `05:48:55Z`, other-open-rows at freeze) + in-tree
  replay measured 2026-12-12: `git log --all --grep=<row id>` for all
  23 allocated rows (23/23 resolved, exactly 1 commit each),
  `git show dd679f0957ef` (single file, 259 insertions, parent
  `164373f1a9aa`), ancestor check vs HEAD `7b37e40f2c6d`, the wave32
  predecessor study, plus `tools/study_freshness_check.py:30,73-77`
  thresholds (tool 60d, method 2y). Grep on 2026-12-12 for the subject
  row id in tree text hits only the wave32 study (2 lines); no
  READY/FIX note text for this row exists in the clone.
  `tools/test_study_door.py` named in the kit preamble does not exist
  in this clone (`tools/` holds only `study_freshness_check.py`), so
  the in-file STUDY note plus the freshness checker substitute, as in
  the sibling studies.
- PLAN: (1) stand-down + slug check in tree and git history (done,
  clear); (2) replay all 23 allocated rows by row id and recompute
  commit->done lags, windows and order (done this run, stdlib
  `datetime`); (3) evidence + chain tables separating B/R/D/absent,
  keying every stamp by row id (not seat); (4) rank rules updated for
  a wave landing whose only stamped legs are filed/commit/done and
  whose lag band widened to 188-245 s; (5) checker sub-agent re-runs
  brief CHECK + freshness + full suite; (6) commit only this studies
  file, never the harness `opencode.json` edit.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates B/R/D/absent with freezes named
  and the allocated-wave span distinguished from the 25-row brief
  wave span; ranked recipe names a winner and a first rule;
  `git status` shows only this file staged; full suite green; READY
  carries branch/sha + CHECK output.

## Question

Chain: claim/SEEN/mirror -> READY (at/by/sha) -> commit -> LANDED
(note sha/at). For subject row `t_261212043109b7c98f` (fill23 brief:
done `2026-12-12T05:44:03Z`): which legs are stamped, what is the
READY->LANDED latency without inventing stamps, was it first-try or
FIX-rounds, was there brief-404/mirror lag, and what should the next
seat copy — ranked?

## Evidence table

All clock times 2026-12-12 unless stated. Derived gaps recomputed
2026-12-12 by `datetime` subtraction; row-id filed times decoded
from `t_261212HHMMSS…` (D, same decode as
`studies/git40-wave32-landing-1212.md:96-99`, 2026-12-12). Commit
clocks are git committer stamps converted to UTC this run.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, subject `t_261212043109b7c98f` done `05:44:03Z` | fill23 brief, seat git40 (B) | The question and the own endpoint stamp: board done `2026-12-12T05:44:03Z`. No READY sha/at is named in the brief |
| E2 | Wave context: burst_lander flipped 25 git rows in `05:43:28Z-05:44:26Z` window, zeroing the 23 allocated seats (2 of the 25 not in this allocation, E7); leader probe `05:48:55Z` read OPEN=0 each | fill23 brief Intent (B) | Own done is one flip inside a closed wave; probe is +292 s after own done and +269 s after brief wave end (D) — seats were measured zeroed before fill23 filed |
| E3 | Own filed stamp (row-id decode) | `t_261212043109b7c98f` -> `2026-12-12T04:31:09Z` (D) | Chain start available in-clone |
| E4 | Own squash commit (git clock) | `dd679f0957efcb7f8112eb99c338c14009783b1a` at `2026-12-12T00:40:18-05:00` = `2026-12-12T05:40:18Z`; subject names seat git40 + row id + slug `git40-wave32-landing-1212 [fill22]`; parent `164373f1a9aa9284ff0004d9869ad2883b24b0ec`; diff exactly one file, `studies/git40-wave32-landing-1212.md`, 259 insertions; ancestor of HEAD `7b37e40f2c6d` (R, `git show`/`merge-base` measured 2026-12-12) | Squash equivalence verified in-clone: the landed tree change for this row is that single studies file on mainline history. No lander-note sha text and no original READY branch ref exist in this clone, so the commit sha above is the strongest in-clone LANDED identifier — the brief's LANDED sha is not quoted anywhere in tree |
| E5 | Commit -> board-done lag (own) | commit `05:40:18Z` (R) -> done `05:44:03Z` (B) = **225 s** (D) | The computable READY-side latency proxy: hub flip followed the squash commit by 225 s. Filed->commit = **4149 s**, filed->done = **4374 s** (D, E3+E4+E1) |
| E6 | Wave35 lag band + order (allocated cohort) | All 23 allocated rows replayed by row id 2026-12-12: commit window `05:39:23Z-05:41:18Z` (115 s span), board-done window `05:43:28Z-05:44:26Z` (58 s span, B stamps); per-row lag 188-245 s, median 227 s; commit order == done order for 23/23 rows (R commits + B done stamps, D arithmetic, this run) | Own lag 225 s is inside the band, 2 s below the median, not an outlier; own rank is 13/23 in both orders (git34, git18, git32, git13, git20, git35, git39, git26, git24, git19, git31, git12 precede it). The lander worked the queue in commit order and flipped the board in the same order. Unlike wave32 (band 149-161 s, `studies/git40-wave32-landing-1212.md:108`, 2026-12-12), this band is 57 s wide: lags fall almost monotonically in commit order (first git34 245 s -> last git28 188 s) because the done span (58 s) is compressed against the commit span (115 s) — a lander catching up, not a constant flip delay |
| E7 | Allocated span vs brief wave span (do not conflate populations even when endpoints coincide) | Allocated 23 done stamps span `05:43:28Z-05:44:26Z` (58 s, B); brief wave window for 25 rows is also `05:43:28Z-05:44:26Z` (58 s, B); allocated commits span `05:39:23Z-05:41:18Z` (115 s, R); the 2 unallocated wave rows are git4 (`1ef064a27f6a`, wave33 study, commit `05:39:45Z`) and git9 (`5cdc6a264657`, SL-PLAN round 31, commit `05:40:02Z`) (R) | Endpoints coincide because first (git34) and last (git28) flips are both allocated — as in wave32 (`studies/git40-wave32-landing-1212.md:109`, 2026-12-12). But the 2 unallocated rows' individual done stamps are absent here, so their lags are not computable and must not be folded into the 188-245 s band. Quote "23 allocated rows, 58 s span" with the population named |
| E8 | Own claim / SEEN / mirror stamps | absent (R: no board DB in clone, `.superleader/` gitignored; tree-wide grep 2026-12-12 for the row id hits only the wave32 study, 2 lines at `:4` and `:137`) | No claim/SEEN/mirror leg computable for this row; cells stay absent. No brief-404 evidence for this row exists in clone or brief — the fill16b brief-404 rows in E11 are other seats at freeze, not this row |
| E9 | Own hub READY note (at/by/sha) | absent (R, same grep; fill23 brief names no READY sha/at for this row) | READY->LANDED duration is **not computable** as a hub-leg duration. Bounded only: READY <= commit `05:40:18Z` if chain order held, so READY->done <= 4374 s from filed (D bound, not a measurement) |
| E10 | FIX rounds / first-try | No FIX note for this row id anywhere in tree or commit subjects (R grep 2026-12-12 = 0 hits outside the wave32 study); exactly one commit in `--all` history names this row id (E4) | First-try is **indeterminate, bounded [0,1]**, not proven: one landing commit proves one landing, not zero FIX rounds (a FIX round would be a hub note + re-READY, neither stored in-clone). Same bound discipline as the wave32 study E10 (2026-12-12) and the census method (`studies/git48-lander-first-try-rate-1210.md`, 2026-12-10) |
| E11 | Other open rows at fill23 freeze (context, B) | ~10 READY rows still await verdicts — cite at freeze time; Fill16b rows: claimed-stuck BURST brief-404 (mirror lag) — if a brief shows the same, wait for BRIEF-MIRROR; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, and the allocation flags separate blocked rows for git13, git21, git28 and git29 seats distinct from their landed wave35 rows in E6 (all B, fill23 brief "Other open rows" + allocation) | Cite as frozen snapshot at probe `05:48:55Z`, never as landed/failed outcomes. This study touches none of them. Note git40 has no separate blocked-row flag in the brief allocation |
| E12 | Wave-relative position of own done | allocated wave `05:43:28Z`-`05:44:26Z`, own `05:44:03Z` (B stamps, D arithmetic) | **+35 s into the 58 s allocated span, 60% through, 23 s before allocated end** (same 23 s before brief wave end, E7); commit-side +55 s into the 115 s commit span (48%). Position measures lander pass order (E6), not seat pace |
| E13 | Stand-down / slug uniqueness | allocated path absent pre-write; `studies/` = 345 entries, 0 `wave35` (R, measured 2026-12-12T05:56:44Z) | Done-when 0 clear: no same-file landing from another row precedes this write |

### Chain table (subject row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| filed -> claim -> SEEN -> mirror | `04:31:09Z` (D decode) / absent / absent / absent | — | filed decoded; claim/SEEN/mirror **absent** (E3, E8) |
| SEEN -> READY (hub) | absent / absent | not computable | **absent** (E8, E9) |
| READY -> commit | absent -> `05:40:18Z` (R) | not computable; bound READY->done <= 4374 s from filed | **endpoint stamped only** (E4, E9) |
| filed -> commit | `04:31:09Z` -> `05:40:18Z` | **4149 s** | derived (E3, E4) |
| commit -> LANDED (board done) | `05:40:18Z` -> `05:44:03Z` | **225 s** (cohort band 188-245 s, median 227 s, E6) | derived (E1, E4) |
| filed -> done | `04:31:09Z` -> `05:44:03Z` | **4374 s** | derived (E1, E3) |
| wave start -> own done | `05:43:28Z` -> `05:44:03Z` | **35 s** (60% of 58 s allocated span) | derived (E2, E7, E12) |
| own done -> probe | `05:44:03Z` -> `05:48:55Z` | **292 s** | derived (E2) |

## Sources

Reference date: study date above (2026-12-12). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill23 brief, this allocation (wave window, probe, done 05:44:03Z, other open rows) | 2026-12-12 | row t_261212054945386477 brief, allocation git40 | tool (60d) | E1, E2, E7, E11, E12: question, endpoint, freeze |
| 2 | Wave32 landing study, same seat (subject row's own landed file) | 2026-12-12 | `studies/git40-wave32-landing-1212.md:1-6,64-67,94-130` | tool (60d) | Predecessor chain this file updates; row-vs-subject distinction; E8/E10 bound form |
| 3 | Subject squash commit replay (git40 row landing) | 2026-12-12 | commit `dd679f0957efcb7f8112eb99c338c14009783b1a`, `git show` measured 2026-12-12 | tool (60d) | E4, E5, E6: commit stamp, single-file diff, ancestry |
| 4 | Wave35 cohort replay, 23 allocated rows (this run) | 2026-12-12 | `git log --all --grep=<row id>` for 23 rows + `datetime` lags, measured 2026-12-12 | tool (60d) | E6, E7, E12: lag band 188-245 s, median 227 s, order 23/23, spans |
| 5 | Wave29 landing study, same seat (pre-predecessor) | 2026-12-12 | `studies/git40-wave29-landing-1212.md` | tool (60d) | Board-absence and row-id decode precedents |
| 6 | Lander first-try census method | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2y) | E10: no-send-back bound discipline for first-try |
| 7 | Study freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:2-8,30,65-77` | tool (60d) | Age classes above; CHECK below |

## Findings

1. **This row's computable chain is filed -> commit -> done, and it
   is band-typical.** E3+E4+E5: filed `04:31:09Z` (D) -> commit
   `05:40:18Z` (R) = 4149 s, commit -> board done `05:44:03Z` (B) =
   225 s, total 4374 s. Against the allocated cohort (E6: lag
   188-245 s, median 227 s; order identical in both clocks, 23/23),
   this row sits 2 s below the median, rank 13/23 in commit order
   and in done order alike. Nothing about its pace is exceptional;
   its position (+35 s into the flip span, E12) is the lander's pass
   position.
2. **Coinciding endpoints do not make the populations equal.** E7:
   allocated (23) and brief-wave (25) done spans share both
   endpoints (58 s) here because git34/git28 bound both, as in
   wave32. The 2 unallocated rows (git4 wave33 study, git9 SL-PLAN
   round 31) have commits inside the same 115 s window but no done
   stamps in this allocation, so no lag band may claim them. Name
   the population on every span, even when the numbers match.
3. **READY->LANDED latency remains not computable; commit->done is
   the honest proxy, and this wave it widened into a trend.** E9: no
   READY at/by/sha in brief or clone, so the hub leg has no lower
   anchor. But E6 shows the board flip follows the squash commit in
   commit order across 23 rows with lag falling 245 s (first) -> 188 s
   (last): the done span (58 s) is half the commit span (115 s), so
   the lander was catching up through the pass. Report "commit->done
   225 s (band 188-245 s, median 227 s, order 23/23)" and label the
   READY leg absent; never substitute one for the other silently,
   and never quote the median alone when the band carries a trend.
   Cross-wave band comparison is context only: different rows,
   different populations (wave32 band was 149-161 s,
   `studies/git40-wave32-landing-1212.md:108`, 2026-12-12).
4. **First-try: bounded, not proven; mirror lag: absent here.**
   E10: zero FIX-note evidence in-clone and exactly one landing
   commit — consistent with first-try landing, equally consistent
   with a FIX round whose notes live only on the hub. E8: no
   brief-404/mirror evidence for this row in clone or brief (the
   fill16b-404 rows are freeze context for other seats, E11). Quote
   the bound [0,1] with identity 23/23 cohort commits (E6), 1/1 for
   this row (E4). "No FIX found in clone" must never be upgraded to
   "first-try proven", and "no mirror note in clone" must never be
   upgraded to "no mirror lag on the hub".
5. **Freeze-then-file worked again.** E2: probe at `05:48:55Z`
   (+269 s after brief wave end) confirmed OPEN=0 before fill23
   allocated replacements, so the cohort is a closed wave, not a
   partial snapshot. E11's READY/blocked/404 rows are cited as
   frozen at that probe, with verdicts explicitly not claimed.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 keeps every claimed duration stamped
by row id (0.35), C2 makes READY->LANDED measurable next wave
(0.25), C3 cuts post-commit flip lag (0.15), C4 no wasted
re-study of already-landed rows (0.25).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Row-id-keyed replay-and-bound: stamp filed/commit/done per row id at land time; label allocated vs brief-wave populations even when spans coincide; report commit->done lag band + order + spans (trend visible); keep hub legs absent until stored; first-try quoted as a bound | 5 | 5 | 4 | 5 | **4.85** |
| B. Quote the brief's 25-row wave span as the measured cohort span for the 23 allocated rows | 2 | 2 | 3 | 4 | 2.65 |
| C. Infer READY time from done minus cohort median lag | 1 | 2 | 3 | 3 | 2.05 |
| D. Declare first-try (and no mirror lag) from absence of FIX/mirror evidence in clone | 2 | 1 | 3 | 4 | 2.40 |

**Winner: Option A.** B mislabels the measured population, however
coincident the endpoints (Finding 2). C invents the missing anchor
and hides this wave's lag trend behind a median. D upgrades absence
to proof (Finding 4). A is the only option under which the next
wave-style audit can time the READY leg instead of re-bounding it.

### Leader rules (ranked — do first first)

1. **Do this first: key every stamp by row id — filed, READY
   (at/by/sha), commit sha, board done_at — and name the population
   (allocated N vs brief-wave N) on every span.** Wave27 needed a
   correction study because a seat-level stamp was read as a row's
   own LANDED; wave29 repeated the lesson at span level; wave32 and
   wave35 show endpoints can coincide while populations still differ
   (E7). A stamp or span without its population is a collision
   waiting for its next seat.
2. **Report READY->LANDED only when both stamps exist; otherwise
   report commit->done with band, order and spans — never the median
   alone.** Wave35 measured 2026-12-12: band 188-245 s, median
   227 s, order preserved 23/23, commit span 115 s vs done span
   58 s (E5, E6) — the trend is the finding. The hub READY leg stays
   labelled absent (E9), never back-filled from a median.
3. **Quote first-try as a bound until FIX notes are stored
   clone-side.** In-clone evidence here: identity 1/1, FIX evidence
   0 either way (E4, E10). Bound [0,1] today; a stored READY/FIX
   note chain turns it into a measurement. Same for mirror lag:
   absent-in-clone is not absent-on-hub (E8).
4. **Judge seats on filed->commit, judge the lander on
   commit->done, spans and order fidelity — never on done_at
   position.** Own filed->commit 4149 s (E5) is seat+queue time;
   own +35 s wave position (E12) is pass order only. Pooling them
   rewards queue luck as seat speed.
5. **Freeze, probe, then file replacements; cite READY rows as
   frozen snapshots.** Probe +269 s after brief wave end here (E2);
   the ~10 READY + fill16b brief-404 + 7 HELP-blocked rows (E11) are
   that freeze's contents, not outcomes.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave35-landing-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave35-landing-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured)

Measured by the checker sub-agent on this file (before this section
was filled; filling it adds no dated source): brief CHECK grep count
38 (>= 5); freshness dated=10, oldest source 2026-12-10, reference =
study date, exit 0; full suite 5069 passed, 4 skipped, 309 xfailed,
exit 0. Independent replay by the checker re-derived the E6 band
(188-245 s, median 227 s, order 23/23) with zero mismatches.
Re-measured after this fill in the commit step; see READY note for
branch/sha.

## FILES

studies/git40-wave35-landing-1212.md (new)
