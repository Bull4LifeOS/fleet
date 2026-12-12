# Git40 wave37 landing 2026-12-12: own commit 06:15:43Z -> board done 06:20:17Z (lag 274s, cohort band 274-493s median 368s, own = band minimum and last 23/23) — READY leg absent, first-try bounded not proven

Study date: 2026-12-12
Row: t_261212062352db08e1 (SL-GOAL fill23b, seat git40, slug `git40-wave37-landing-1212`)
Subject row: t_261212054945386477 (SL-GOAL fill23, seat git40, landed file `studies/git40-wave35-landing-1212.md`, done 06:20:17Z)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill23b brief allocation (wave "burst_lander landed 25+ git
rows", `done_at 2026-12-12T06:18:08Z-06:20:17Z` checker-counted window,
wave may have continued, leader probe `2026-12-12T06:23:03Z` OPEN=0
each) plus this clone at HEAD
`406e28280acdd68a4f510f0145e637b0b03983a1` (committer stamp
`2026-12-12T01:53:20-05:00` = `2026-12-12T06:53:20Z`), read
`2026-12-12T06:57:08Z` (shell `date -u` this run). Nothing after the
freeze is claimed and no timestamp is invented. Stand-down checked
before writing: no file at this path existed in-tree (390 entries in
`studies/`, 0 matching `wave37`), and
`git log --all -- studies/git40-wave37-landing-1212.md` is empty, so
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
`studies/git40-wave35-landing-1212.md:28-30`, 2026-12-12).

FILES: studies/git40-wave37-landing-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-wave37-landing-1212.md` auditing
  the just-landed git40 row `t_261212054945386477` (done `06:20:17Z`,
  fill23b allocation): note chain claim/SEEN/mirror -> READY at/by/sha
  -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Cite row ids + note timestamps,
  state freeze times; stand down only if this same file landed first
  from another row.
- BEST: update-not-duplicate the wave35 study for this seat. This
  subject is that study's author row itself
  (`studies/git40-wave35-landing-1212.md:4`, 2026-12-12), so the
  wave37 legs are new and replayable: filed `2026-12-12T05:49:45Z`
  (row-id decode, D) -> squash commit `1bea9e646745` at
  `2026-12-12T06:15:43Z` (R) -> board done `2026-12-12T06:20:17Z`
  (B, fill23b brief), i.e. commit->done lag **274 s**, against the
  allocated cohort band 274-493 s, median 368 s (D, this run,
  23/23 rows replayed) — own lag is the band minimum because this
  row committed last and the lander flipped in commit order.
  Hub legs before commit stay absent, labelled absent — not
  backfilled from the wave35 predecessor's subject chain
  (`t_261212043109b7c98f`, a different row).
- DATA: snapshot = fill23b brief (subject row, done `06:20:17Z`, wave
  window, probe `06:23:03Z`, other-open-rows at freeze) + in-tree
  replay measured 2026-12-12: `git log --all --grep=<row id>` for all
  23 allocated rows (23/23 resolved, exactly 1 commit each),
  `git show 1bea9e646745` (single file, 263 insertions, parent
  `3cf525ba64d0`), ancestor check vs HEAD `406e28280acd`, the wave35
  predecessor study, plus `tools/study_freshness_check.py:30,73-77`
  thresholds (tool 60d, method 2y, read 2026-12-12). Grep on
  2026-12-12 for the subject row id in tree text hits only the
  wave35 study (2 lines, `:4` and `:138`); no READY/FIX note text
  for this row exists in the clone. `tools/test_study_door.py`
  named in the kit preamble does not exist in this clone (`tools/`
  holds only `study_freshness_check.py`, 2026-12-12), so the
  in-file STUDY note plus the freshness checker substitute, as in
  the sibling studies.
- PLAN: (1) stand-down + slug check in tree and git history (done,
  clear); (2) replay all 23 allocated rows by row id and recompute
  commit->done lags, windows and order (done this run, stdlib
  `datetime`); (3) evidence + chain tables separating B/R/D/absent,
  keying every stamp by row id (not seat); (4) rank rules updated
  for a wave landing whose only stamped legs are filed/commit/done
  and whose lag band widened again to 274-493 s, monotone in commit
  order (done this run, see E6); (5) checker sub-agent re-runs
  brief CHECK + freshness + full suite; (6) commit only this
  studies file, never the harness `opencode.json` edit.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates B/R/D/absent with freezes named
  and the allocated-wave span distinguished from the 25+ brief wave
  span; ranked recipe names a winner and a first rule; `git status`
  shows only this file staged by this row; full suite green; READY
  carries branch/sha + CHECK output.

## Question

Chain: claim/SEEN/mirror -> READY (at/by/sha) -> commit -> LANDED
(note sha/at). For subject row `t_261212054945386477` (fill23b brief:
done `2026-12-12T06:20:17Z`): which legs are stamped, what is the
READY->LANDED latency without inventing stamps, was it first-try or
FIX-rounds, was there brief-404/mirror lag, and what should the next
seat copy — ranked?

## Evidence table

All clock times 2026-12-12 unless stated. Derived gaps recomputed
2026-12-12 by `datetime` subtraction; row-id filed times decoded
from `t_261212HHMMSS…` (D, same decode as
`studies/git40-wave35-landing-1212.md:96-99`, 2026-12-12). Commit
clocks are git committer stamps converted to UTC this run.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, subject `t_261212054945386477` done `06:20:17Z` | fill23b brief, seat git40 (B) | The question and the own endpoint stamp: board done `2026-12-12T06:20:17Z`. No READY sha/at is named in the brief |
| E2 | Wave context: burst_lander flipped 25+ git rows in `06:18:08Z-06:20:17Z` window (checker-counted, wave may have continued), zeroing the 23 allocated seats; leader probe `06:23:03Z` read OPEN=0 each | fill23b brief Intent (B) | Own done is the last allocated flip inside a closed wave; probe is +166 s after own done and +166 s after the checker-counted window end (D, E12) — seats were measured zeroed before fill23b filed (this row filed `06:23:52Z`, D decode of `t_261212062352db08e1`, probe +49 s) |
| E3 | Own filed stamp (row-id decode) | `t_261212054945386477` -> `2026-12-12T05:49:45Z` (D) | Chain start available in-clone |
| E4 | Own squash commit (git clock) | `1bea9e646745e200dff10484fc78b0c739180140` at `2026-12-12T01:15:43-05:00` = `2026-12-12T06:15:43Z`; subject `SL-GOAL study git40-wave35-landing-1212 [fill23] (burst agent git40, row t_261212054945386477)`; parent `3cf525ba64d0267646be32bc04c9265bc7f8d735`; diff exactly one file, `studies/git40-wave35-landing-1212.md`, 263 insertions; ancestor of HEAD `406e28280acd` (R, `git show`/`merge-base` measured 2026-12-12) | Squash equivalence verified in-clone: the landed tree change for this row is that single studies file on mainline history. No lander-note sha text and no original READY branch ref exist in this clone, so the commit sha above is the strongest in-clone LANDED identifier — the brief's LANDED sha is not quoted anywhere in tree |
| E5 | Commit -> board-done lag (own) | commit `06:15:43Z` (R) -> done `06:20:17Z` (B) = **274 s** (D) | The computable READY-side latency proxy: hub flip followed the squash commit by 274 s. Filed->commit = **1558 s**, filed->done = **1832 s** (D, E3+E4+E1) |
| E6 | Wave37 lag band + order (allocated cohort) | All 23 allocated rows replayed by row id 2026-12-12: commit window `06:09:55Z-06:15:43Z` (348 s span, R), board-done window `06:18:08Z-06:20:17Z` (129 s span, B stamps); per-row lag 274-493 s, median 368 s; commit order == done order for 23/23 rows (R commits + B done stamps, D arithmetic, this run) | Own lag 274 s is the **band minimum**, 94 s below the median, not an outlier in the other direction: own rank is 23/23 (last) in both orders — git2, git4, git1, git5, git7, git33, git20, git32, git26, git28, git13, git22, git12, git14, git36, git16, git19, git37, git17, git34, git23, git39 precede it in both clocks. Lags fall **monotonically (non-increasing)** in commit order, 493 s (first, git2) -> 274 s (last, git40): the done span (129 s) is compressed against the commit span (348 s), a lander catching up at ~5.9 s/flip against commits arriving ~15.8 s apart. Unlike wave35 (band 188-245 s, `studies/git40-wave35-landing-1212.md:109`, 2026-12-12) this band is 219 s wide and its trend is the finding, not its median |
| E7 | Allocated span vs brief wave span (do not conflate populations even when endpoints coincide) | Allocated 23 done stamps span `06:18:08Z-06:20:17Z` (129 s, B); brief wave window is `06:18:08Z-06:20:17Z` (129 s, B, "25+ rows", wave may have continued); allocated commits span `06:09:55Z-06:15:43Z` (348 s, R); exactly 2 other commits fall inside that commit window (R replay 2026-12-12): git3 (`9a4dd8a103e9`, row `t_2612120552575c3eae`, commit `06:11:33Z`) and git6 (`375a53e85349`, row `t_261212055258ad8e44`, commit `06:15:23Z`), both SL-PLAN round 32 | Endpoints coincide because first (git2) and last (git40) flips are both allocated, as in wave32/wave35 (`studies/git40-wave35-landing-1212.md:110`, 2026-12-12). The 2 candidate unallocated rows' individual done stamps are absent here (brief says 25+ and "may have continued"), so their lags are not computable and must not be folded into the 274-493 s band — 23+2 consistent with "25" proves nothing about flips past the checker window. Quote "23 allocated rows, 129 s span" with the population named |
| E8 | Own claim / SEEN / mirror stamps | absent (R: no board DB in clone, `.superleader/` gitignored `.gitignore:7-8`; tree grep 2026-12-12 for the row id hits only the wave35 study, 2 lines at `:4` and `:138`) | No claim/SEEN/mirror leg computable for this row; cells stay absent. No brief-404 evidence for this row exists in clone or brief — the fill16b/fill5b brief-404 rows in E11 are other seats at freeze, not this row |
| E9 | Own hub READY note (at/by/sha) | absent (R, same grep; fill23b brief names no READY sha/at for this row) | READY->LANDED duration is **not computable** as a hub-leg duration. Bounded only: READY <= commit `06:15:43Z` if chain order held, so READY->done <= 1832 s from filed (D bound, not a measurement) |
| E10 | FIX rounds / first-try | No FIX note for this row id anywhere in tree or commit subjects (R grep 2026-12-12 = 0 hits outside the wave35 study); exactly one commit in `--all` history names this row id (E4) | First-try is **indeterminate, bounded [0,1]**, not proven: one landing commit proves one landing, not zero FIX rounds (a FIX round would be a hub note + re-READY, neither stored in-clone). Same bound discipline as the wave35 study E10 (`studies/git40-wave35-landing-1212.md:113`, 2026-12-12) and the census method (`studies/git48-lander-first-try-rate-1210.md`, 2026-12-10) |
| E11 | Other open rows at fill23b freeze (context, B) | ~26 claimed git rows remain post-wave (READY-no-verdict pre-wave snapshot) — cite at freeze time; fill16b/fill5b rows claimed-stuck BURST brief-404 (mirror lag) — if a brief shows the same, wait for BRIEF-MIRROR; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, and the allocation flags separate blocked rows for git13 and git28 seats distinct from their landed wave37 rows in E6 (all B, fill23b brief "Other open rows" + allocation) | Cite as frozen snapshot at probe `06:23:03Z`, never as landed/failed outcomes. This study touches none of them. Note git40 has no separate blocked-row flag in the brief allocation |
| E12 | Wave-relative position of own done | allocated wave `06:18:08Z`-`06:20:17Z`, own `06:20:17Z` (B stamps, D arithmetic) | **+129 s into the 129 s allocated span, 100% through, 0 s before allocated end**; commit-side +348 s into the 348 s commit span (100%). Position measures lander pass order (E6), not seat pace |
| E13 | Stand-down / slug uniqueness | allocated path absent pre-write; `studies/` = 390 entries, 0 `wave37` (R, measured 2026-12-12T06:57:08Z) | Done-when 0 clear: no same-file landing from another row precedes this write |
| E14 | Cohort filing clusters (queue age is not seat pace) | Row-id filed decodes (D): 5 rows filed `05:21:05Z-05:21:12Z` (git14, git16, git33, git36, git37 — fill16b wave34 studies), 13 rows filed `05:49:09Z-05:49:45Z` (fill23 wave35 studies incl. own), 5 rows filed `05:52:52Z-05:52:58Z` (git1 SL-E, git2 SL-X, git4/git5/git7 SL-PLAN round 32); filed->commit 3067-3171 s / 1367-1558 s / 1021-1146 s respectively (D, E6 replay) | The allocated cohort is three filing waves landing in one lander pass, and E5's filed->commit (1558 s, own) is the top of its cluster because it committed last — queue/pass position again, not seat speed. Subjects are heterogeneous (studies + SL-PLAN/SL-E/SL-X rows), so this wave's band is not a studies-only band |

### Chain table (subject row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| filed -> claim -> SEEN -> mirror | `05:49:45Z` (D decode) / absent / absent / absent | — | filed decoded; claim/SEEN/mirror **absent** (E3, E8) |
| SEEN -> READY (hub) | absent / absent | not computable | **absent** (E8, E9) |
| READY -> commit | absent -> `06:15:43Z` (R) | not computable; bound READY->done <= 1832 s from filed | **endpoint stamped only** (E4, E9) |
| filed -> commit | `05:49:45Z` -> `06:15:43Z` | **1558 s** | derived (E3, E4) |
| commit -> LANDED (board done) | `06:15:43Z` -> `06:20:17Z` | **274 s** (cohort band 274-493 s, median 368 s, E6) | derived (E1, E4) |
| filed -> done | `05:49:45Z` -> `06:20:17Z` | **1832 s** | derived (E1, E3) |
| wave start -> own done | `06:18:08Z` -> `06:20:17Z` | **129 s** (100% of 129 s allocated span) | derived (E2, E7, E12) |
| own done -> probe | `06:20:17Z` -> `06:23:03Z` | **166 s** | derived (E2) |

## Sources

Reference date: study date above (2026-12-12). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py:30,73-77`,
read 2026-12-12).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill23b brief, this allocation (wave window, probe, done 06:20:17Z, other open rows) | 2026-12-12 | row t_261212062352db08e1 brief, allocation git40 | tool (60d) | E1, E2, E7, E11, E12: question, endpoint, freeze |
| 2 | Wave35 landing study, same seat (subject row's own landed file) | 2026-12-12 | `studies/git40-wave35-landing-1212.md:1-6,94-130,146-191` | tool (60d) | Predecessor chain this file updates; row-vs-subject distinction; E8/E10 bound form |
| 3 | Subject squash commit replay (git40 row landing) | 2026-12-12 | commit `1bea9e646745e200dff10484fc78b0c739180140`, `git show` measured 2026-12-12 | tool (60d) | E4, E5, E6: commit stamp, single-file diff, ancestry |
| 4 | Wave37 cohort replay, 23 allocated rows (this run) | 2026-12-12 | `git log --all --grep=<row id>` for 23 rows + `datetime` lags, measured 2026-12-12 | tool (60d) | E6, E7, E12, E14: lag band 274-493 s, median 368 s, monotone fall, order 23/23, spans, filing clusters |
| 5 | Wave32 landing study, same seat (pre-predecessor) | 2026-12-12 | `studies/git40-wave32-landing-1212.md` | tool (60d) | Board-absence and row-id decode precedents; wave32 band context (149-161 s) |
| 6 | Lander first-try census method | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2y) | E10: no-send-back bound discipline for first-try |
| 7 | Study freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:2-8,30,65-77` | tool (60d) | Age classes above; CHECK below |

## Findings

1. **This row's computable chain is filed -> commit -> done, and its
   lander lag is extreme only because it landed last.** E3+E4+E5:
   filed `05:49:45Z` (D) -> commit `06:15:43Z` (R) = 1558 s, commit
   -> board done `06:20:17Z` (B) = 274 s, total 1832 s. Against the
   allocated cohort (E6: lag 274-493 s, median 368 s; order identical
   in both clocks, 23/23), this row is the band minimum and rank
   23/23 in commit order and in done order alike. Nothing about its
   seat pace is exceptional; its position (+129 s into the flip
   span = the end, E12) is the lander's pass position.
2. **The lag trend steepened again — quote the trend, never the
   median alone.** E6: lags fall monotonically in commit order from
   493 s to 274 s because the done span (129 s, ~5.9 s/flip) is
   compressed against the commit span (348 s, ~15.8 s/commit). The
   cross-wave context (different populations, context only): wave32
   band 149-161 s (`studies/git40-wave32-landing-1212.md`, 2026-12-12),
   wave35 band 188-245 s median 227 s with commit span 115 s
   (`studies/git40-wave35-landing-1212.md:109`, 2026-12-12), wave37
   band 274-493 s median 368 s with commit span 348 s. Each wave the
   lander flips faster than commits arrive late in the pass, so the
   last row's lag is structurally the smallest. Report
   "commit->done 274 s (band 274-493 s, median 368 s, monotone,
   order 23/23)" and label the READY leg absent.
3. **Coinciding endpoints do not make the populations equal, and
   "25+" is not "25".** E7: allocated (23) and checker-counted wave
   done spans share both endpoints (129 s) because git2/git40 bound
   both, as in wave32/wave35. Exactly 2 other commits (git3, git6,
   both SL-PLAN round 32) fall in the allocated commit window, which
   is *consistent with* a 25-row wave but proves nothing: their done
   stamps are absent here and the brief warns the wave may have
   continued past `06:20:17Z`. No lag band may claim them. Name the
   population on every span, even when the numbers match.
4. **READY->LANDED latency remains not computable; commit->done is
   the honest proxy.** E9: no READY at/by/sha in brief or clone, so
   the hub leg has no lower anchor; only the filed bound (<= 1832 s)
   exists. The cohort is also three filing waves in one pass (E14),
   so filed->commit mixes queue age with seat time — judge seats
   and lander on their own legs, never pooled.
5. **First-try: bounded, not proven; mirror lag: absent here.**
   E10: zero FIX-note evidence in-clone and exactly one landing
   commit — consistent with first-try landing, equally consistent
   with a FIX round whose notes live only on the hub. E8: no
   brief-404/mirror evidence for this row in clone or brief (the
   fill16b/fill5b-404 rows are freeze context for other seats, E11).
   Quote the bound [0,1] with identity 23/23 cohort commits (E6),
   1/1 for this row (E4). "No FIX found in clone" must never be
   upgraded to "first-try proven", and "no mirror note in clone"
   must never be upgraded to "no mirror lag on the hub".
6. **Freeze-then-file worked again.** E2: probe at `06:23:03Z`
   (+166 s after own done / checker window end) confirmed OPEN=0
   before fill23b allocated replacements, so the allocated cohort
   is a closed wave, not a partial snapshot. E11's ~26 claimed /
   brief-404 / HELP-blocked rows are cited as frozen at that probe,
   with verdicts explicitly not claimed.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 keeps every claimed duration stamped
by row id (0.35), C2 makes READY->LANDED measurable next wave
(0.25), C3 cuts post-commit flip lag (0.15), C4 no wasted
re-study of already-landed rows (0.25).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Row-id-keyed replay-and-bound: stamp filed/commit/done per row id at land time; label allocated vs brief-wave populations even when spans coincide; report commit->done lag band + order + spans + trend (monotone or not); keep hub legs absent until stored; first-try quoted as a bound | 5 | 5 | 4 | 5 | **4.85** |
| B. Quote the brief's 25+ wave span as the measured cohort span for the 23 allocated rows | 2 | 2 | 3 | 4 | 2.65 |
| C. Infer READY time from done minus cohort median lag | 1 | 2 | 3 | 3 | 2.05 |
| D. Declare first-try (and no mirror lag) from absence of FIX/mirror evidence in clone | 2 | 1 | 3 | 4 | 2.40 |
| E. Quote own 274 s lag as seat speed (it is the band minimum) | 1 | 1 | 2 | 3 | 1.80 |

**Winner: Option A.** B mislabels the measured population, however
coincident the endpoints (Finding 3). C invents the missing anchor
and hides this wave's monotone lag trend behind a median (Finding 2).
D upgrades absence to proof (Finding 5). E pools lander pass order
into seat pace (Finding 1). A is the only option under which the
next wave-style audit can time the READY leg instead of re-bounding
it.

### Leader rules (ranked — do first first)

1. **Do this first: key every stamp by row id — filed, READY
   (at/by/sha), commit sha, board done_at — and name the population
   (allocated N vs brief-wave N) on every span.** Wave27 needed a
   correction study because a seat-level stamp was read as a row's
   own LANDED; wave29 repeated the lesson at span level; wave32,
   wave35 and wave37 show endpoints can coincide while populations
   still differ (E7). A stamp or span without its population is a
   collision waiting for its next seat.
2. **Report READY->LANDED only when both stamps exist; otherwise
   report commit->done with band, order, spans and trend — never the
   median alone, never the last row's lag as typical.** Wave37
   measured 2026-12-12: band 274-493 s, median 368 s, monotone fall
   in commit order, order preserved 23/23, commit span 348 s vs
   done span 129 s (E5, E6) — the trend is the finding. The hub
   READY leg stays labelled absent (E9), never back-filled.
3. **Quote first-try as a bound until FIX notes are stored
   clone-side.** In-clone evidence here: identity 1/1, FIX evidence
   0 either way (E4, E10). Bound [0,1] today; a stored READY/FIX
   note chain turns it into a measurement. Same for mirror lag:
   absent-in-clone is not absent-on-hub (E8).
4. **Judge seats on filed->commit within their filing cluster,
   judge the lander on commit->done, spans and order fidelity —
   never on done_at position.** Own filed->commit 1558 s (E5) tops
   its 05:49 cluster only because it committed last (E14); own
   +129 s wave position (E12) is pass order only. Pooling them
   rewards queue luck as seat speed.
5. **Freeze, probe, then file replacements; cite READY rows as
   frozen snapshots.** Probe +166 s after own done here (E2); the
   ~26 claimed + fill16b/fill5b brief-404 + 7 HELP-blocked rows
   (E11) are that freeze's contents, not outcomes.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave37-landing-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave37-landing-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured)

Measured by the checker sub-agent on this file (before this section
was filled; filling it adds no dated source): brief CHECK grep count
42 (>= 5); freshness dated=11, oldest source 2026-12-10, reference =
study date, exit 0; full suite 5069 passed, 4 skipped, 309 xfailed,
exit 0. Independent replay by the checker re-derived the E6 band
(274-493 s, median 368 s, own lag 274 s, order 23/23, monotone,
commit span 348 s, done span 129 s) with zero mismatches. RED
before write verified this run: grep on the absent path exited 2
(no file), so the CHECK could not pass vacuously. Re-measured after
this fill in the commit step; see READY note for branch/sha.

## FILES

studies/git40-wave37-landing-1212.md (new)
