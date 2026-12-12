# Git40 wave29 landing 2026-12-12: own commit 03:26:00Z -> board done 03:29:41Z (lag 221s, cohort median 230.5s) — READY leg absent, first-try bounded not proven

Study date: 2026-12-12
Row: t_26121203411262ee7d (SL-GOAL fill24b, seat git40, slug `git40-wave29-landing-1212`)
Subject row: t_261212023517ba9efe (SL-GOAL fill20, seat git40, landed file `studies/git40-wave27-landing-1212.md`, done 03:29:41Z)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill24b brief allocation (wave "burst_lander landed 25 git
rows", `done_at 2026-12-12T03:28:45Z-03:29:55Z` window, leader probe
`2026-12-12T03:40:27Z` OPEN=0 each) plus this clone at HEAD
`a6574fd0790296ab6ce0027754260338c5213d8e` (committer stamp
`2026-12-11T22:53:11-05:00` = `2026-12-12T03:53:11Z`), read
`2026-12-12T03:57:19Z` (shell `date -u` this run). Nothing after the
freeze is claimed and no timestamp is invented. Stand-down checked
before writing: no file at this path existed in-tree (253 entries in
`studies/`, 0 matching `wave29`), and
`git log --all -- studies/git40-wave29-landing-1212.md` is empty, so
nothing landed first from another row. This worktree carried the
pre-existing unstaged `opencode.json` harness edit at turn start; it
is restored before commit and never staged, following
`studies/git40-wave27-landing-1212.md:20-23` (2026-12-12).

Provenance labels: **B** = brief-supplied (hub board, not in this
clone), **R** = repo-verified in this clone, **D** = derived by
`datetime` subtraction / row-id decode on labelled stamps, recomputed
2026-12-12. Board notes (claim/SEEN/READY/FIX/LANDED timestamps) are
not stored in this clone — `.superleader/` is gitignored
(`studies/git40-wave27-landing-1212.md:28-30`, 2026-12-12).

FILES: studies/git40-wave29-landing-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-wave29-landing-1212.md` auditing
  the just-landed git40 row `t_261212023517ba9efe` (done `03:29:41Z`,
  fill24b allocation): note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds,
  >=5 dated sources, ranked conclusion (first = do first). Cite row
  ids + note timestamps, state freeze times, verify squash
  equivalence yourself; stand down only if this same file landed
  first from another row.
- BEST: update-not-duplicate the wave27 study for this seat. Its
  subject is this row itself (`studies/git40-wave27-landing-1212.md:4`,
  2026-12-12), so the wave29 legs are new and replayable: filed
  `2026-12-12T02:35:17Z` (row-id decode, D) -> squash commit
  `59c38b0edfe7` at `2026-12-12T03:26:00Z` (R) -> board done
  `2026-12-12T03:29:41Z` (B, fill24b brief), i.e. commit->done lag
  **221 s**, against the allocated cohort band 200-233 s, median
  230.5 s (D, this run, 24/24 rows replayed). Hub legs before commit
  stay absent, labelled absent — not backfilled from wave27's
  predecessor chain.
- DATA: snapshot = fill24b brief (subject row, done `03:29:41Z`, wave
  window, probe `03:40:27Z`, other-open-rows at freeze) + in-tree
  replay measured 2026-12-12: `git log --all --grep=<row id>` for all
  24 allocated rows (24/24 resolved, exactly 1 commit each),
  `git show 59c38b0edfe7` (single file, 253 insertions, parent
  `59dfaf829be3`), ancestor check vs HEAD `a6574fd07902`, the wave27
  predecessor study, plus `tools/study_freshness_check.py:30,73-77`
  thresholds (tool 60d, method 2y). Grep on 2026-12-12 for the subject
  row id in tree text hits only the wave27 study (2 lines); no
  READY/FIX note text for this row exists in the clone.
  `tools/test_study_door.py` named in the kit preamble does not exist
  in this clone (`tools/` holds only `study_freshness_check.py`), so
  the in-file STUDY note plus the freshness checker substitute, as in
  the sibling studies.
- PLAN: (1) stand-down + slug check in tree and git history (done,
  clear); (2) replay all 24 allocated rows by row id and recompute
  commit->done lags, windows and order (done this run, stdlib
  `datetime`); (3) evidence + chain tables separating B/R/D/absent,
  keying every stamp by row id (not seat, per wave27 Finding 2);
  (4) rank rules updated for a wave landing whose only stamped legs
  are filed/commit/done; (5) checker sub-agent re-runs brief CHECK +
  freshness + full suite; (6) restore harness `opencode.json`,
  commit only this studies file.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates B/R/D/absent with freezes named
  and the allocated-wave span distinguished from the 25-row brief
  wave span; ranked recipe names a winner and a first rule;
  `git status` shows only this file; full suite green; READY carries
  branch/sha + CHECK output.

## Question

Chain: claim/SEEN -> READY (at/by/sha) -> commit -> LANDED (note
sha/at). For subject row `t_261212023517ba9efe` (fill24b brief: done
`2026-12-12T03:29:41Z`): which legs are stamped, what is the
READY->LANDED latency without inventing stamps, was it first-try or
FIX-rounds, and what should the next seat copy — ranked?

## Evidence table

All clock times 2026-12-12 unless stated. Derived gaps recomputed
2026-12-12 by `datetime` subtraction; row-id filed times decoded
from `t_261212HHMMSS…` (D, same decode as
`studies/git40-wave27-landing-1212.md:99-101`, 2026-12-12).

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, subject `t_261212023517ba9efe` done `03:29:41Z` | fill24b brief, seat git40 (B) | The question and the own endpoint stamp: board done `2026-12-12T03:29:41Z`. No READY sha/at is named in the brief |
| E2 | Wave context: burst_lander flipped 25 git rows in `03:28:45Z-03:29:55Z` window, zeroing the 24 allocated seats; leader probe `03:40:27Z` read OPEN=0 each | fill24b brief Intent (B) | Own done is one flip inside a closed wave; probe is +646 s after own done and +632 s after brief wave end (D) — seats were measured zeroed before fill24b filed |
| E3 | Own filed stamp (row-id decode) | `t_261212023517ba9efe` -> `2026-12-12T02:35:17Z` (D) | Chain start available in-clone |
| E4 | Own squash commit (git clock) | `59c38b0edfe7bb7d995b800c399373b172ab4ef6` at `2026-12-11T22:26:00-05:00` = `2026-12-12T03:26:00Z`; subject names seat git40 + row id + slug `git40-wave27-landing-1212 [fill20]`; parent `59dfaf829be3`; diff exactly one file, `studies/git40-wave27-landing-1212.md`, 253 insertions; ancestor of HEAD `a6574fd07902` (R, `git show`/`merge-base` measured 2026-12-12) | Squash equivalence verified in-clone: the landed tree change for this row is that single studies file on mainline history. No lander-note sha text and no original READY branch ref exist in this clone, so the commit sha above is the strongest in-clone LANDED identifier — the brief's LANDED sha is not quoted anywhere in tree |
| E5 | Commit -> board-done lag (own) | commit `03:26:00Z` (R) -> done `03:29:41Z` (B) = **221 s** (D) | The computable READY-side latency proxy: hub flip followed the squash commit by 221 s. Filed->commit = **3043 s**, filed->done = **3264 s** (D, E3+E4+E1) |
| E6 | Wave29 lag band + order (allocated cohort) | All 24 allocated rows replayed by row id 2026-12-12: commit window `03:24:53Z-03:26:31Z` (98 s span), board-done window `03:28:45Z-03:29:51Z` (66 s span, B stamps); per-row lag 200-233 s, median 230.5 s; commit order == done order for 24/24 rows (R commits + B done stamps, D arithmetic, this run) | Own lag 221 s is inside the band, 9.5 s below the median, not an outlier; own rank is 20/24 in both orders (git36, git13, git26, git49, git39, git23, git1, git37, git35, git38, git34, git46, git33, git32, git43, git27, git28, git21, git30 precede it). The lander worked the queue in commit order and flipped the board ~3.8 min later in the same order |
| E7 | Allocated span vs brief wave span (do not conflate) | Allocated 24 done stamps span `03:28:45Z-03:29:51Z` (66 s, B); brief wave window for 25 rows is `03:28:45Z-03:29:55Z` (70 s, B) | The 25th row is not in this allocation and is not named here; quoting 70 s as the cohort span for the 24 measured rows would overstate it by 4 s. Own done is +56 s into the allocated span (85%) and +56 s into the brief span (80%) — label which span is meant |
| E8 | Own claim / SEEN stamps | absent (R: no board DB in clone, `.superleader/` gitignored; tree-wide grep 2026-12-12 for the row id hits only the wave27 study, 2 lines) | No claim/SEEN leg computable for this row; cells stay absent |
| E9 | Own hub READY note (at/by/sha) | absent (R, same grep; fill24b brief names no READY sha/at for this row) | READY->LANDED duration is **not computable** as a hub-leg duration. Bounded only: READY <= commit `03:26:00Z` if chain order held, so READY->done <= 3264 s from filed (D bound, not a measurement) |
| E10 | FIX rounds / first-try | No FIX note for this row id anywhere in tree or commit subjects (R grep 2026-12-12 = 0 hits outside the wave27 study); exactly one commit in `--all` history names this row id (E4) | First-try is **indeterminate, bounded [0,1]**, not proven: one landing commit proves one landing, not zero FIX rounds (a FIX round would be a hub note + re-READY, neither stored in-clone). Same bound discipline as the wave27 study E10 (2026-12-12) and the census method (`studies/git48-lander-first-try-rate-1210.md`, 2026-12-10) |
| E11 | Other open rows at fill24b freeze (context, B) | 7 READY rows awaiting verdicts (git2/git3/git4/git5/git7/git8/git29); Fill15/fill3/fill2: 20 claimed-stuck BURST brief-404 (mirror lag) rows noted in-flight; git15 row: pause applied, FIX landed on fleet main `405c3d3` (supervisor patch, `2026-12-11T22:33:12-05:00` = `2026-12-12T03:33:12Z`, R) proof pending next burst run; HELP-blocked 7 still blocked (git13/git21/git28 seats have separate blocked rows distinct from their landed rows in E6) | Cite as frozen snapshot at probe `03:40:27Z`, never as landed/failed outcomes. This study touches none of them. Note git40 has no separate blocked-row flag in the brief |
| E12 | Wave-relative position of own done | allocated wave `03:28:45Z`-`03:29:51Z`, own `03:29:41Z` (B stamps, D arithmetic) | **+56 s into the 66 s allocated span, 85% through, 10 s before allocated end** (14 s before brief wave end `03:29:55Z`); commit-side +67 s into the 98 s commit span (68%). Position measures lander pass order (E6), not seat pace |
| E13 | Stand-down / slug uniqueness | allocated path absent pre-write; `studies/` = 253 entries, 0 `wave29` (R, measured 2026-12-12T03:57:19Z) | Done-when 0 clear: no same-file landing from another row precedes this write |

### Chain table (subject row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| filed -> claim -> SEEN | `02:35:17Z` (D decode) / absent / absent | — | filed decoded; claim/SEEN **absent** (E3, E8) |
| SEEN -> READY (hub) | absent / absent | not computable | **absent** (E8, E9) |
| READY -> commit | absent -> `03:26:00Z` (R) | not computable; bound READY->done <= 3264 s from filed | **endpoint stamped only** (E4, E9) |
| filed -> commit | `02:35:17Z` -> `03:26:00Z` | **3043 s** | derived (E3, E4) |
| commit -> LANDED (board done) | `03:26:00Z` -> `03:29:41Z` | **221 s** (cohort band 200-233 s, median 230.5 s, E6) | derived (E1, E4) |
| filed -> done | `02:35:17Z` -> `03:29:41Z` | **3264 s** | derived (E1, E3) |
| wave start -> own done | `03:28:45Z` -> `03:29:41Z` | **56 s** (85% of 66 s allocated span) | derived (E2, E7, E12) |
| own done -> probe | `03:29:41Z` -> `03:40:27Z` | **646 s** | derived (E2) |

## Sources

Reference date: study date above (2026-12-12). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill24b brief, this allocation (wave window, probe, done 03:29:41Z, other open rows) | 2026-12-12 | row t_26121203411262ee7d brief, allocation git40 | tool (60d) | E1, E2, E7, E11, E12: question, endpoint, freeze |
| 2 | Wave27 landing study, same seat (subject row's own landed file) | 2026-12-12 | `studies/git40-wave27-landing-1212.md:1-6,20-30,96-130` | tool (60d) | Stub/predecessor chain this file updates; row-id keying rule; E8/E10 bound form |
| 3 | Subject squash commit replay (git40 row landing) | 2026-12-12 | commit `59c38b0edfe7bb7d995b800c399373b172ab4ef6`, `git show` measured 2026-12-12 | tool (60d) | E4, E5, E6: commit stamp, single-file diff, ancestry |
| 4 | Wave29 cohort replay, 24 allocated rows (this run) | 2026-12-12 | `git log --all --grep=<row id>` for 24 rows + `datetime` lags, measured 2026-12-12 | tool (60d) | E6, E7, E12: lag band 200-233 s, median 230.5 s, order 24/24, spans |
| 5 | Wave-landing 01:26 audit (seat-stamp collision corroboration) | 2026-12-12 | `studies/wave-landing-0126-audit-1212.md:85-120` | tool (60d) | Row-id keying precedent; E10 bound form |
| 6 | Fill19 landed-rate study (row-id decode method) | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` | tool (60d) | E3 decode method (`t_261212HHMMSS…`) |
| 7 | Lander first-try census method | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2y) | E10: no-send-back bound discipline for first-try |
| 8 | Study freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:2-8,30,65-77` | tool (60d) | Age classes above; CHECK below |

## Findings

1. **This row's computable chain is filed -> commit -> done, and it
   is band-typical.** E3+E4+E5: filed `02:35:17Z` (D) -> commit
   `03:26:00Z` (R) = 3043 s, commit -> board done `03:29:41Z` (B) =
   221 s, total 3264 s. Against the allocated cohort (E6: lag
   200-233 s, median 230.5 s; order identical in both clocks, 24/24),
   this row sits 9.5 s below the median, rank 20/24 in commit order
   and in done order alike. Nothing about its pace is exceptional;
   its position (+56 s into the flip span, E12) is the lander's pass
   position.
2. **Two spans must not be conflated: 66 s allocated vs 70 s brief
   wave.** E7: the 24 measured done stamps span 66 s; the brief's
   25-row wave window spans 70 s. The 25th row is not in this
   allocation and is not named. Any "wave span" claim must say which
   population it counts — the same labelling discipline that fixed
   the wave27 seat-stamp collision, applied to spans.
3. **READY->LANDED latency remains not computable; commit->done is
   the honest proxy, and it is tight.** E9: no READY at/by/sha in
   brief or clone, so the hub leg has no lower anchor. But E5+E6
   show the board flip follows the squash commit by a narrow,
   order-preserving 200-233 s band across 24 rows — the lander
   flips in commit order ~3.8 min after committing. Report
   "commit->done 221 s (band 200-233 s)" and label the READY leg
   absent; never substitute one for the other silently.
4. **First-try: bounded, not proven.** E10: zero FIX-note evidence
   in-clone and exactly one landing commit — consistent with
   first-try landing, equally consistent with a FIX round whose
   notes live only on the hub. Quote the bound [0,1] with identity
   24/24 cohort commits (E6), 1/1 for this row (E4). "No FIX found
   in clone" must never be upgraded to "first-try proven".
5. **Freeze-then-file worked again.** E2: probe at `03:40:27Z`
   (+632 s after brief wave end) confirmed OPEN=0 before fill24b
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
| A. Row-id-keyed replay-and-bound: stamp filed/commit/done per row id at land time; label allocated vs brief-wave spans; report commit->done lag band + order; keep hub legs absent until stored; first-try quoted as a bound | 5 | 5 | 4 | 5 | **4.85** |
| B. Quote the brief's 25-row wave span (70 s) as the measured cohort span | 2 | 2 | 3 | 4 | 2.65 |
| C. Infer READY time from done minus cohort median lag | 1 | 2 | 3 | 3 | 2.05 |
| D. Declare first-try from absence of FIX evidence in clone | 2 | 1 | 3 | 4 | 2.40 |

**Winner: Option A.** B mislabels the measured population (Finding
2: 66 s, not 70 s, for the 24 allocated rows). C invents the missing
anchor. D upgrades absence to proof (Finding 4). A is the only
option under which the next wave-style audit can time the READY leg
instead of re-bounding it.

### Leader rules (ranked — do first first)

1. **Do this first: key every stamp by row id — filed, READY
   (at/by/sha), commit sha, board done_at — in the lander note and
   in any brief that relays them.** Wave27 needed a correction
   study because a seat-level stamp was read as a row's own LANDED;
   wave29 repeats the lesson at span level (E7). A stamp or span
   without its population is a collision waiting for its next seat.
2. **Report READY->LANDED only when both stamps exist; otherwise
   report commit->done with its band.** Wave29 band measured
   2026-12-12: 200-233 s, median 230.5 s, order preserved 24/24
   (E5, E6). The band is the measurable proxy; the hub leg stays
   labelled absent (E9), never back-filled.
3. **Quote first-try as a bound until FIX notes are stored
   clone-side.** In-clone evidence here: identity 1/1, FIX evidence
   0 either way (E4, E10). Bound [0,1] today; a stored READY/FIX
   note chain turns it into a measurement.
4. **Judge seats on filed->commit, judge the lander on
   commit->done and order fidelity — never on done_at position.**
   Own filed->commit 3043 s (E5) is seat+queue time; own +56 s wave
   position (E12) is pass order only. Pooling them rewards queue
   luck as seat speed.
5. **Freeze, probe, then file replacements; cite READY rows as
   frozen snapshots.** Probe +632 s after brief wave end here (E2);
   the 7 READY + 20 brief-404 + 7 HELP-blocked rows (E11) are that
   freeze's contents, not outcomes.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave29-landing-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave29-landing-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured)

Measured by the checker sub-agent on this file (before this section
was filled; filling it adds no dated source): brief CHECK grep count
39 (>= 5); freshness dated=11, oldest source 2026-12-10, reference =
study date, exit 0; full suite 5069 passed, 4 skipped, 309 xfailed,
exit 0. Re-measured after this fill in the commit step; see READY
note for branch/sha.

## FILES

studies/git40-wave29-landing-1212.md (new)
