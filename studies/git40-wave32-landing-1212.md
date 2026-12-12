# Git40 wave32 landing 2026-12-12: own commit 04:24:46Z -> board done 04:27:25Z (lag 159s, cohort median 156.5s) — READY leg absent, first-try bounded not proven

Study date: 2026-12-12
Row: t_261212043109b7c98f (SL-GOAL fill22, seat git40, slug `git40-wave32-landing-1212`)
Subject row: t_26121203411262ee7d (SL-GOAL fill24b, seat git40, landed file `studies/git40-wave29-landing-1212.md`, done 04:27:25Z)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill22 brief allocation (wave "burst_lander landed 25 git
rows", `done_at 2026-12-12T04:26:47Z-04:27:41Z` window, leader probe
`2026-12-12T04:30:34Z` OPEN=0 each) plus this clone at HEAD
`f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer stamp
`2026-12-11T23:53:05-05:00` = `2026-12-12T04:53:05Z`), read
`2026-12-12T04:57:40Z` (shell `date -u` this run). Nothing after the
freeze is claimed and no timestamp is invented. Stand-down checked
before writing: no file at this path existed in-tree (302 entries in
`studies/`, 0 matching `wave32`), and
`git log --all -- studies/git40-wave32-landing-1212.md` is empty, so
nothing landed first from another row. This worktree carried the
pre-existing unstaged `opencode.json` harness edit at turn start; it
is never staged or committed by this study (only this studies file
is).

Provenance labels: **B** = brief-supplied (hub board, not in this
clone), **R** = repo-verified in this clone, **D** = derived by
`datetime` subtraction / row-id decode on labelled stamps, recomputed
2026-12-12. Board notes (claim/SEEN/mirror/READY/FIX/LANDED
timestamps) are not stored in this clone — `.superleader/` is
gitignored (`studies/git40-wave29-landing-1212.md:28-30`, 2026-12-12).

FILES: studies/git40-wave32-landing-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-wave32-landing-1212.md` auditing
  the just-landed git40 row `t_26121203411262ee7d` (done `04:27:25Z`,
  fill22 allocation): note chain claim/SEEN/mirror -> READY at/by/sha
  -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, >=5 dated sources, ranked
  conclusion (first = do first). Cite row ids + note timestamps,
  state freeze times, verify squash equivalence yourself; stand down
  only if this same file landed first from another row.
- BEST: update-not-duplicate the wave29 study for this seat. This
  subject is that study's author row itself
  (`studies/git40-wave29-landing-1212.md:4`, 2026-12-12), so the
  wave32 legs are new and replayable: filed `2026-12-12T03:41:12Z`
  (row-id decode, D) -> squash commit `90e104939f7c` at
  `2026-12-12T04:24:46Z` (R) -> board done `2026-12-12T04:27:25Z`
  (B, fill22 brief), i.e. commit->done lag **159 s**, against the
  allocated cohort band 149-161 s, median 156.5 s (D, this run,
  22/22 rows replayed). Hub legs before commit stay absent, labelled
  absent — not backfilled from the wave29 predecessor's subject
  chain (`t_261212023517ba9efe`, a different row).
- DATA: snapshot = fill22 brief (subject row, done `04:27:25Z`, wave
  window, probe `04:30:34Z`, other-open-rows at freeze) + in-tree
  replay measured 2026-12-12: `git log --all --grep=<row id>` for all
  22 allocated rows (22/22 resolved, exactly 1 commit each),
  `git show 90e104939f7c` (single file, 245 insertions, parent
  `9b8a6fe7bcc3`), ancestor check vs HEAD `f4ea304727ec`, the wave29
  predecessor study, plus `tools/study_freshness_check.py:30,73-77`
  thresholds (tool 60d, method 2y). Grep on 2026-12-12 for the subject
  row id in tree text hits only the wave29 study (2 lines); no
  READY/FIX note text for this row exists in the clone.
  `tools/test_study_door.py` named in the kit preamble does not exist
  in this clone (`tools/` holds only `study_freshness_check.py`), so
  the in-file STUDY note plus the freshness checker substitute, as in
  the sibling studies.
- PLAN: (1) stand-down + slug check in tree and git history (done,
  clear); (2) replay all 22 allocated rows by row id and recompute
  commit->done lags, windows and order (done this run, stdlib
  `datetime`); (3) evidence + chain tables separating B/R/D/absent,
  keying every stamp by row id (not seat); (4) rank rules updated for
  a wave landing whose only stamped legs are filed/commit/done;
  (5) checker sub-agent re-runs brief CHECK + freshness + full
  suite; (6) commit only this studies file, never the harness
  `opencode.json` edit.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates B/R/D/absent with freezes named
  and the allocated-wave span distinguished from the 25-row brief
  wave span; ranked recipe names a winner and a first rule;
  `git status` shows only this file staged; full suite green; READY
  carries branch/sha + CHECK output.

## Question

Chain: claim/SEEN/mirror -> READY (at/by/sha) -> commit -> LANDED
(note sha/at). For subject row `t_26121203411262ee7d` (fill22 brief:
done `2026-12-12T04:27:25Z`): which legs are stamped, what is the
READY->LANDED latency without inventing stamps, was it first-try or
FIX-rounds, was there brief-404/mirror lag, and what should the next
seat copy — ranked?

## Evidence table

All clock times 2026-12-12 unless stated. Derived gaps recomputed
2026-12-12 by `datetime` subtraction; row-id filed times decoded
from `t_261212HHMMSS…` (D, same decode as
`studies/git40-wave29-landing-1212.md:94-97`, 2026-12-12).

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, subject `t_26121203411262ee7d` done `04:27:25Z` | fill22 brief, seat git40 (B) | The question and the own endpoint stamp: board done `2026-12-12T04:27:25Z`. No READY sha/at is named in the brief |
| E2 | Wave context: burst_lander flipped 25 git rows in `04:26:47Z-04:27:41Z` window, zeroing the 22 allocated seats (3 of the 25 not in this allocation, E7); leader probe `04:30:34Z` read OPEN=0 each | fill22 brief Intent (B) | Own done is one flip inside a closed wave; probe is +189 s after own done and +173 s after brief wave end (D) — seats were measured zeroed before fill22 filed |
| E3 | Own filed stamp (row-id decode) | `t_26121203411262ee7d` -> `2026-12-12T03:41:12Z` (D) | Chain start available in-clone |
| E4 | Own squash commit (git clock) | `90e104939f7c13a09d73130bcf10cfb9fddbbbc0` at `2026-12-11T23:24:46-05:00` = `2026-12-12T04:24:46Z`; subject names seat git40 + row id + slug `git40-wave29-landing-1212 [fill24b]`; parent `9b8a6fe7bcc3eeee11c608c8ee9fe406b3f72b9d`; diff exactly one file, `studies/git40-wave29-landing-1212.md`, 245 insertions; ancestor of HEAD `f4ea304727ec` (R, `git show`/`merge-base` measured 2026-12-12) | Squash equivalence verified in-clone: the landed tree change for this row is that single studies file on mainline history. No lander-note sha text and no original READY branch ref exist in this clone, so the commit sha above is the strongest in-clone LANDED identifier — the brief's LANDED sha is not quoted anywhere in tree |
| E5 | Commit -> board-done lag (own) | commit `04:24:46Z` (R) -> done `04:27:25Z` (B) = **159 s** (D) | The computable READY-side latency proxy: hub flip followed the squash commit by 159 s. Filed->commit = **2614 s**, filed->done = **2773 s** (D, E3+E4+E1) |
| E6 | Wave32 lag band + order (allocated cohort) | All 22 allocated rows replayed by row id 2026-12-12: commit window `04:24:18Z-04:25:00Z` (42 s span), board-done window `04:26:47Z-04:27:41Z` (54 s span, B stamps); per-row lag 149-161 s, median 156.5 s; commit order == done order for 22/22 rows (R commits + B done stamps, D arithmetic, this run) | Own lag 159 s is inside the band, 2.5 s above the median, not an outlier; own rank is 14/22 in both orders (git32, git28, git45, git38, git31, git39, git13, git43, git49, git50, git44, git26, git11 precede it). The lander worked the queue in commit order and flipped the board ~2.6 min later in the same order |
| E7 | Allocated span vs brief wave span (do not conflate populations even when endpoints coincide) | Allocated 22 done stamps span `04:26:47Z-04:27:41Z` (54 s, B); brief wave window for 25 rows is also `04:26:47Z-04:27:41Z` (54 s, B); allocated commits span `04:24:18Z-04:25:00Z` (42 s, R); the 3 unallocated wave rows are git2 (`cf2d564018d6`, wave30 study, commit `04:24:40Z`), git8 (`f3920975ff9d`, PLAN docs, `04:24:37Z`) and git9 (`ab61862c2769`, PLAN docs, `04:24:41Z`) (R) | Endpoints coincide because first (git32) and last (git23) flips are both allocated — unlike wave29, where allocated 66 s vs brief 70 s differed (`studies/git40-wave29-landing-1212.md:107`, 2026-12-12). But the 3 unallocated rows' individual done stamps are absent here, so their lags are not computable and must not be folded into the 149-161 s band. Quote "22 allocated rows, 54 s span" with the population named |
| E8 | Own claim / SEEN / mirror stamps | absent (R: no board DB in clone, `.superleader/` gitignored; tree-wide grep 2026-12-12 for the row id hits only the wave29 study, 2 lines at `:4` and `:135`) | No claim/SEEN/mirror leg computable for this row; cells stay absent. No brief-404 evidence for this row exists in clone or brief — the fill16 brief-404 rows in E11 are other seats at freeze, not this row |
| E9 | Own hub READY note (at/by/sha) | absent (R, same grep; fill22 brief names no READY sha/at for this row) | READY->LANDED duration is **not computable** as a hub-leg duration. Bounded only: READY <= commit `04:24:46Z` if chain order held, so READY->done <= 2773 s from filed (D bound, not a measurement) |
| E10 | FIX rounds / first-try | No FIX note for this row id anywhere in tree or commit subjects (R grep 2026-12-12 = 0 hits outside the wave29 study); exactly one commit in `--all` history names this row id (E4) | First-try is **indeterminate, bounded [0,1]**, not proven: one landing commit proves one landing, not zero FIX rounds (a FIX round would be a hub note + re-READY, neither stored in-clone). Same bound discipline as the wave29 study E10 (2026-12-12) and the census method (`studies/git48-lander-first-try-rate-1210.md`, 2026-12-10) |
| E11 | Other open rows at fill22 freeze (context, B) | 11 READY rows still await verdicts — cite at freeze time; Fill16 rows: 16 claimed-stuck BURST brief-404 (mirror lag) — if a brief shows the same, wait for BRIEF-MIRROR; git15 row: WORKFLOW-PATCH proof landed, FIX closed (fleet main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, git13/git21/git28/git29 seats among them have separate blocked rows distinct from their landed wave32 rows in E6 (all B, fill22 brief "Other open rows") | Cite as frozen snapshot at probe `04:30:34Z`, never as landed/failed outcomes. This study touches none of them. Note git40 has no separate blocked-row flag in the brief allocation |
| E12 | Wave-relative position of own done | allocated wave `04:26:47Z`-`04:27:41Z`, own `04:27:25Z` (B stamps, D arithmetic) | **+38 s into the 54 s allocated span, 70% through, 16 s before allocated end** (same 16 s before brief wave end, E7); commit-side +28 s into the 42 s commit span (67%). Position measures lander pass order (E6), not seat pace |
| E13 | Stand-down / slug uniqueness | allocated path absent pre-write; `studies/` = 302 entries, 0 `wave32` (R, measured 2026-12-12T04:57:40Z) | Done-when 0 clear: no same-file landing from another row precedes this write |

### Chain table (subject row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| filed -> claim -> SEEN -> mirror | `03:41:12Z` (D decode) / absent / absent / absent | — | filed decoded; claim/SEEN/mirror **absent** (E3, E8) |
| SEEN -> READY (hub) | absent / absent | not computable | **absent** (E8, E9) |
| READY -> commit | absent -> `04:24:46Z` (R) | not computable; bound READY->done <= 2773 s from filed | **endpoint stamped only** (E4, E9) |
| filed -> commit | `03:41:12Z` -> `04:24:46Z` | **2614 s** | derived (E3, E4) |
| commit -> LANDED (board done) | `04:24:46Z` -> `04:27:25Z` | **159 s** (cohort band 149-161 s, median 156.5 s, E6) | derived (E1, E4) |
| filed -> done | `03:41:12Z` -> `04:27:25Z` | **2773 s** | derived (E1, E3) |
| wave start -> own done | `04:26:47Z` -> `04:27:25Z` | **38 s** (70% of 54 s allocated span) | derived (E2, E7, E12) |
| own done -> probe | `04:27:25Z` -> `04:30:34Z` | **189 s** | derived (E2) |

## Sources

Reference date: study date above (2026-12-12). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill22 brief, this allocation (wave window, probe, done 04:27:25Z, other open rows) | 2026-12-12 | row t_261212043109b7c98f brief, allocation git40 | tool (60d) | E1, E2, E7, E11, E12: question, endpoint, freeze |
| 2 | Wave29 landing study, same seat (subject row's own landed file) | 2026-12-12 | `studies/git40-wave29-landing-1212.md:1-6,64-67,94-130` | tool (60d) | Predecessor chain this file updates; row-vs-subject distinction; E8/E10 bound form |
| 3 | Subject squash commit replay (git40 row landing) | 2026-12-12 | commit `90e104939f7c13a09d73130bcf10cfb9fddbbbc0`, `git show` measured 2026-12-12 | tool (60d) | E4, E5, E6: commit stamp, single-file diff, ancestry |
| 4 | Wave32 cohort replay, 22 allocated rows (this run) | 2026-12-12 | `git log --all --grep=<row id>` for 22 rows + `datetime` lags, measured 2026-12-12 | tool (60d) | E6, E7, E12: lag band 149-161 s, median 156.5 s, order 22/22, spans |
| 5 | Wave27 landing study, same seat (pre-predecessor) | 2026-12-12 | `studies/git40-wave27-landing-1212.md:20-30` | tool (60d) | Board-absence and row-id decode precedents |
| 6 | Lander first-try census method | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2y) | E10: no-send-back bound discipline for first-try |
| 7 | Study freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:2-8,30,65-77` | tool (60d) | Age classes above; CHECK below |

## Findings

1. **This row's computable chain is filed -> commit -> done, and it
   is band-typical.** E3+E4+E5: filed `03:41:12Z` (D) -> commit
   `04:24:46Z` (R) = 2614 s, commit -> board done `04:27:25Z` (B) =
   159 s, total 2773 s. Against the allocated cohort (E6: lag
   149-161 s, median 156.5 s; order identical in both clocks, 22/22),
   this row sits 2.5 s above the median, rank 14/22 in commit order
   and in done order alike. Nothing about its pace is exceptional;
   its position (+38 s into the flip span, E12) is the lander's pass
   position.
2. **Coinciding endpoints do not make the populations equal.** E7:
   allocated (22) and brief-wave (25) done spans share both
   endpoints (54 s) here because git32/git23 bound both, unlike
   wave29's 66 s vs 70 s. The 3 unallocated rows (git2 study, git8/
   git9 PLAN docs) have commits in the same 42 s window but no done
   stamps in this allocation, so no lag band may claim them. Name
   the population on every span, even when the numbers match.
3. **READY->LANDED latency remains not computable; commit->done is
   the honest proxy, and it tightened.** E9: no READY at/by/sha in
   brief or clone, so the hub leg has no lower anchor. But E5+E6
   show the board flip follows the squash commit by a narrow,
   order-preserving 149-161 s band across 22 rows (wave29 band was
   200-233 s for its 24 rows, `studies/git40-wave29-landing-1212.md:106`,
   2026-12-12) — the lander flipped ~2.6 min after committing, in
   commit order. Report "commit->done 159 s (band 149-161 s)" and
   label the READY leg absent; never substitute one for the other
   silently. Cross-wave band comparison is context only: different
   rows, different populations.
4. **First-try: bounded, not proven; mirror lag: absent here.**
   E10: zero FIX-note evidence in-clone and exactly one landing
   commit — consistent with first-try landing, equally consistent
   with a FIX round whose notes live only on the hub. E8: no
   brief-404/mirror evidence for this row in clone or brief (the
   fill16-404 rows are freeze context for other seats, E11). Quote
   the bound [0,1] with identity 22/22 cohort commits (E6), 1/1 for
   this row (E4). "No FIX found in clone" must never be upgraded to
   "first-try proven", and "no mirror note in clone" must never be
   upgraded to "no mirror lag on the hub".
5. **Freeze-then-file worked again.** E2: probe at `04:30:34Z`
   (+173 s after brief wave end) confirmed OPEN=0 before fill22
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
| A. Row-id-keyed replay-and-bound: stamp filed/commit/done per row id at land time; label allocated vs brief-wave populations even when spans coincide; report commit->done lag band + order; keep hub legs absent until stored; first-try quoted as a bound | 5 | 5 | 4 | 5 | **4.85** |
| B. Quote the brief's 25-row wave span as the measured cohort span for the 22 allocated rows | 2 | 2 | 3 | 4 | 2.65 |
| C. Infer READY time from done minus cohort median lag | 1 | 2 | 3 | 3 | 2.05 |
| D. Declare first-try (and no mirror lag) from absence of FIX/mirror evidence in clone | 2 | 1 | 3 | 4 | 2.40 |

**Winner: Option A.** B mislabels the measured population, however
coincident the endpoints (Finding 2). C invents the missing anchor.
D upgrades absence to proof (Finding 4). A is the only option under
which the next wave-style audit can time the READY leg instead of
re-bounding it.

### Leader rules (ranked — do first first)

1. **Do this first: key every stamp by row id — filed, READY
   (at/by/sha), commit sha, board done_at — and name the population
   (allocated N vs brief-wave N) on every span.** Wave27 needed a
   correction study because a seat-level stamp was read as a row's
   own LANDED; wave29 repeated the lesson at span level; wave32
   shows endpoints can coincide while populations still differ
   (E7). A stamp or span without its population is a collision
   waiting for its next seat.
2. **Report READY->LANDED only when both stamps exist; otherwise
   report commit->done with its band.** Wave32 band measured
   2026-12-12: 149-161 s, median 156.5 s, order preserved 22/22
   (E5, E6). The band is the measurable proxy; the hub leg stays
   labelled absent (E9), never back-filled.
3. **Quote first-try as a bound until FIX notes are stored
   clone-side.** In-clone evidence here: identity 1/1, FIX evidence
   0 either way (E4, E10). Bound [0,1] today; a stored READY/FIX
   note chain turns it into a measurement. Same for mirror lag:
   absent-in-clone is not absent-on-hub (E8).
4. **Judge seats on filed->commit, judge the lander on
   commit->done and order fidelity — never on done_at position.**
   Own filed->commit 2614 s (E5) is seat+queue time; own +38 s wave
   position (E12) is pass order only. Pooling them rewards queue
   luck as seat speed.
5. **Freeze, probe, then file replacements; cite READY rows as
   frozen snapshots.** Probe +173 s after brief wave end here (E2);
   the 11 READY + 16 brief-404 + 7 HELP-blocked rows (E11) are that
   freeze's contents, not outcomes.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave32-landing-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave32-landing-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured)

Measured by the checker sub-agent on this file (before this section
was filled; filling it adds no dated source): brief CHECK grep count
38 (>= 5); freshness dated=10, oldest source 2026-12-10, reference =
study date, exit 0; full suite 5069 passed, 4 skipped, 309 xfailed,
exit 0. Independent replay by the checker re-derived the E6 band
(149-161 s, median 156.5 s, order 22/22) with zero mismatches.
Re-measured after this fill in the commit step; see READY note for
branch/sha.

## FILES

studies/git40-wave32-landing-1212.md (new)
