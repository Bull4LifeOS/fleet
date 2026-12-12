# Git40 wave27 landing 2026-12-12: own commit 02:24:29Z -> board done 02:28:01Z (lag 212s, the wave median) — and the 01:27:00Z stamp in the predecessor study belongs to the previous row, not this one

Study date: 2026-12-12
Row: t_261212023517ba9efe (SL-GOAL fill20, seat git40, slug `git40-wave27-landing-1212`)
Subject row: t_261212012822560e1d (SL-GOAL fill8, seat git40, landed file `studies/pulse-chain-landed-1212.md`)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill20 brief allocation (wave "25 git rows in 57 seconds",
`done_at 2026-12-12T02:27:41Z-02:28:38Z`, leader probe
`2026-12-12T02:34:33Z` OPEN=0 each) plus this clone at HEAD
`a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer stamp
`2026-12-11T21:53:28-05:00` = `2026-12-12T02:53:28Z`), read
`2026-12-12T02:58:29Z`. Nothing after the freeze is claimed and no
timestamp is invented. Stand-down checked before writing: no file at
this path existed in-tree (210 entries in `studies/`, 0 matching
`wave27`), no `burst/*012822*` ref, and `git log --all --oneline --
studies/git40-wave27-landing-1212.md` is empty, so nothing landed
first from another row. This worktree carried the pre-existing
unstaged `opencode.json` harness edit at turn start; it is restored
before commit and never staged, following
`studies/pulse-chain-landed-1212.md:17-21` (2026-12-12).

Provenance labels: **B** = brief-supplied (hub board, not in this
clone), **R** = repo-verified in this clone, **D** = derived by
`datetime` subtraction / row-id decode on labelled stamps, recomputed
2026-12-12. Board notes (claim/SEEN/READY/FIX/LANDED timestamps) are
not stored in this clone — `.superleader/` is gitignored
(`studies/pulse-chain-landed-1212.md:26-28`, 2026-12-12).

FILES: studies/git40-wave27-landing-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-wave27-landing-1212.md` auditing
  the just-landed git40 row `t_261212012822560e1d` (done `02:28:01Z`,
  fill20 allocation): note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds,
  >=5 dated sources, ranked conclusion (first = do first). Cite row
  ids + note timestamps, state freeze times, verify squash
  equivalence yourself; stand down only if this same file landed
  first from another row.
- BEST: update-not-duplicate the pulse-chain study, and correct its
  one load-bearing stamp error. `studies/pulse-chain-landed-1212.md`
  (2026-12-12) treats `01:27:00Z` as this row's LANDED stamp (its
  E1); sibling replays attribute that exact stamp to the predecessor
  row `t_26121200455130177c` (commit `4595c56ec63c` at
  `2026-12-12T01:24:27Z`, lag 153 s:
  `studies/wave-landing-0126-audit-1212.md:93`, 2026-12-12;
  `studies/fill19-fill27-landed-rate-1212.md:144`, 2026-12-12). This
  row's own replayable legs are different and new: filed
  `2026-12-12T01:28:22Z` (row-id decode, D) -> squash commit
  `1d7f6fb0cbbc` at `2026-12-12T02:24:29Z` (R) -> board done
  `2026-12-12T02:28:01Z` (B, fill20 brief), i.e. commit->done lag
  **212 s**, exactly the median of the 20 allocated wave27 rows
  (198-217 s, D). Hub legs before commit stay absent, labelled
  absent — not backfilled from the predecessor.
- DATA: snapshot = fill20 brief (subject row, done `02:28:01Z`, wave
  window, probe `02:34:33Z`, other-open-rows at freeze) + in-tree
  replay measured 2026-12-12: `git log --all` by row id for all 20
  allocated rows (20/20 resolved), `git show 1d7f6fb0cbbc` (single
  file, 251 insertions, parent `b3ef1551cdcd`), ancestor check vs
  HEAD `a6c08562fa2b`, the pulse-chain study and its two sibling
  wave audits named in BEST, plus `tools/study_freshness_check.py:30,65-77`
  thresholds (tool 60d, method 2y). Greps on 2026-12-12 for the
  subject row id outside the pulse-chain study return only its own
  commit subject; no READY/FIX note text for this row exists in the
  clone. `tools/test_study_door.py` named in the kit preamble does
  not exist in this clone (`tools/` holds only
  `study_freshness_check.py`), so the in-file STUDY note below plus
  the freshness checker substitute, as in the sibling studies.
- PLAN: (1) stand-down + slug check in tree and git history (done,
  clear); (2) replay all 20 allocated rows by row id and recompute
  commit->done lags, windows and order (done this run, stdlib
  `datetime`); (3) evidence + chain tables separating B/R/D/absent,
  correcting the predecessor stamp collision explicitly; (4) rank
  rules updated for a wave landing whose only stamped legs are
  filed/commit/done; (5) checker sub-agent re-runs brief CHECK +
  freshness + full suite; (6) restore harness `opencode.json`,
  commit only this studies file.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates B/R/D/absent with freezes named
  and the 01:27:00Z collision resolved by row id; ranked recipe
  names a winner and a first rule; `git status` shows only this
  file; full suite green; READY carries branch/sha + CHECK output.

## Question

Chain: claim/SEEN -> READY (at/by/sha) -> commit -> LANDED (note
sha/at). For subject row `t_261212012822560e1d` (fill20 brief: done
`2026-12-12T02:28:01Z`): which legs are stamped, what is the
READY->LANDED latency without inventing stamps, was it first-try or
FIX-rounds, and what should the next seat copy — ranked?

## Evidence table

All clock times 2026-12-12 unless stated. Derived gaps recomputed
2026-12-12 by `datetime` subtraction; row-id filed times decoded
from `t_261212HHMMSS…` (D, same decode as
`studies/fill19-fill27-landed-rate-1212.md` E4, 2026-12-12).

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, subject `t_261212012822560e1d` done `02:28:01Z` (LAST-flip note applies to git2, not this row) | fill20 brief, seat git40 (B) | The question and the own endpoint stamp: board done `2026-12-12T02:28:01Z`. No READY sha/at is named in the brief |
| E2 | Wave context: burst_lander flipped 25 git rows in 57 s, `done_at 02:27:41Z-02:28:38Z`, zeroing the 20 allocated seats; leader probe `02:34:33Z` read OPEN=0 each | fill20 brief Intent (B) | Own done is one flip inside a closed wave; probe is +392 s after own done and +355 s after wave end (D) — seats were measured zeroed before fill20 filed |
| E3 | Own filed stamp (row-id decode) | `t_261212012822560e1d` -> `2026-12-12T01:28:22Z` (D) | Chain start available in-clone: filed 332 s before the 01:27-wave predecessor stamp confusion window closes — a new row, filed after the predecessor flipped |
| E4 | Own squash commit (git clock) | `1d7f6fb0cbbc1bc5371a0ceda3c75da07485d77e` at `2026-12-11T21:24:29-05:00` = `2026-12-12T02:24:29Z`; subject names seat git40 + row id + slug `pulse-chain-landed-1212 [fill8]`; parent `b3ef1551cdcd`; diff exactly one file, `studies/pulse-chain-landed-1212.md`, 251 insertions; ancestor of HEAD `a6c08562fa2b` (R, `git show`/`merge-base` measured 2026-12-12) | Squash equivalence verified in-clone: the landed tree change for this row is that single studies file on mainline history. No lander-note sha text and no original READY branch ref exist in this clone (no `burst/*012822*` ref), so the commit sha above is the strongest in-clone LANDED identifier — the brief's LANDED sha is not quoted anywhere in tree |
| E5 | Commit -> board-done lag (own) | commit `02:24:29Z` (R) -> done `02:28:01Z` (B) = **212 s** (D) | The computable READY-side latency proxy: hub flip followed the squash commit by 212 s. Filed->commit = **3367 s**, filed->done = **3579 s** (D, E3+E4+E1) |
| E6 | Wave27 lag band + order (allocated cohort) | All 20 allocated rows replayed by row id: commit window `02:24:12Z-02:25:20Z` (68 s span), board-done window `02:27:41Z-02:28:38Z` (57 s span, B stamps); per-row lag 198-217 s, median 212 s; commit order == done order for 20/20 rows (R commits + B done stamps, D arithmetic, this run) | Own lag 212 s is exactly the cohort median, not an outlier; own rank is 7/20 in both orders (git13, git21, git19, git28, git12, git39 precede it). The lander worked the queue in commit order and flipped the board ~3.5 min later in the same order |
| E7 | Predecessor stamp collision (correction to pulse-chain E1) | `01:27:00Z` stamp belongs to predecessor `t_26121200455130177c`: commit `4595c56ec63c` at `01:24:27Z`, hub done `01:27:00Z`, lag 153 s (R+B, `studies/wave-landing-0126-audit-1212.md:93`, 2026-12-12; `studies/fill19-fill27-landed-rate-1212.md:144,189`, 2026-12-12) | The pulse-chain study's "done 01:27:00Z" is the seat's *previous* row flipping, filed 332 s before this row existed (E3). Any chain built on 01:27 for `t_261212012822560e1d` is a row-id collision; this file uses 02:28:01Z (E1) instead |
| E8 | Own claim / SEEN stamps | absent (R: no board DB in clone, `.superleader/` gitignored; tree-wide grep 2026-12-12 for the row id hits only the pulse-chain study + its commit subject) | No claim/SEEN leg computable for this row; cells stay absent |
| E9 | Own hub READY note (at/by/sha) | absent (R, same greps; fill20 brief names no READY sha/at for this row) | READY->LANDED duration is **not computable** as a hub-leg duration. Bounded only: READY <= commit `02:24:29Z` if chain order held, so READY->done <= 3579 s from filed (D bound, not a measurement) |
| E10 | FIX rounds / first-try | No FIX note for this row id anywhere in tree or commit subjects (R grep 2026-12-12 = 0 hits outside the pulse-chain study's generic text); exactly one commit in `--all` history names this row id (E4) | First-try is **indeterminate, bounded [0,1]**, not proven: one landing commit proves one landing, not zero FIX rounds (a FIX round would be a hub note + re-READY, neither stored in-clone). Same bound discipline as `studies/wave-landing-0126-audit-1212.md` tabulation (2026-12-12) and the census method (`studies/git48-lander-first-try-rate-1210.md`, 2026-12-10) |
| E11 | Other open rows at fill20 freeze (context, B) | 5 READY rows awaiting verdicts (git1/git3/git4/git5/git6, READYs 02:11-02:14Z, git5 = round-2 FIX recovery); Fill24: 23 rows todo unclaimed at cycle125 freeze; git15 PAUSED/FIX row untouched; 7 HELP-blocked rows still blocked | Cite as frozen snapshot at probe `02:34:33Z`, never as landed/failed outcomes. This study touches none of them |
| E12 | Wave-relative position of own done | wave `02:27:41Z`-`02:28:38Z`, own `02:28:01Z` (B stamps, D arithmetic) | **+20 s into the 57 s span, 35% through, 37 s before wave end**; commit-side +17 s into the 68 s commit span (E6). Position measures lander pass order (E6), not seat pace |
| E13 | Stand-down / slug uniqueness | allocated path absent pre-write; `studies/` = 210 entries, 0 `wave27` (R, measured 2026-12-12T02:58:29Z) | Done-when 0 clear: no same-file landing from another row precedes this write |

### Chain table (subject row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| filed -> claim -> SEEN | `01:28:22Z` (D decode) / absent / absent | — | filed decoded; claim/SEEN **absent** (E3, E8) |
| SEEN -> READY (hub) | absent / absent | not computable | **absent** (E8, E9) |
| READY -> commit | absent -> `02:24:29Z` (R) | not computable; bound READY->done <= 3579 s from filed | **endpoint stamped only** (E4, E9) |
| filed -> commit | `01:28:22Z` -> `02:24:29Z` | **3367 s** | derived (E3, E4) |
| commit -> LANDED (board done) | `02:24:29Z` -> `02:28:01Z` | **212 s** (= cohort median, E6) | derived (E1, E4) |
| filed -> done | `01:28:22Z` -> `02:28:01Z` | **3579 s** | derived (E1, E3) |
| wave start -> own done | `02:27:41Z` -> `02:28:01Z` | **20 s** (35% of 57 s span) | derived (E2, E12) |
| own done -> probe | `02:28:01Z` -> `02:34:33Z` | **392 s** | derived (E2) |

## Sources

Reference date: study date above (2026-12-12). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill20 brief, this allocation (wave window, probe, done 02:28:01Z, other open rows) | 2026-12-12 | row t_261212023517ba9efe brief, allocation git40 | tool (60d) | E1, E2, E11, E12: question, endpoint, freeze |
| 2 | Pulse-chain landed study (fill8, subject row's own landed file) | 2026-12-12 | `studies/pulse-chain-landed-1212.md:32-78,87-119` | tool (60d) | Predecessor chain this file updates; E7 collision source |
| 3 | Wave-landing 01:26 audit (fill8 sibling replay) | 2026-12-12 | `studies/wave-landing-0126-audit-1212.md:85-120` | tool (60d) | E7: 01:27:00Z attributed to predecessor row; E10 bound form |
| 4 | Fill19 landed-rate study (fill8 sibling replay) | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md:137-160` | tool (60d) | E7 corroboration; E3 decode method |
| 5 | Subject squash commit replay (git40 row landing) | 2026-12-12 | commit `1d7f6fb0cbbc1bc5371a0ceda3c75da07485d77e`, `git show` measured 2026-12-12 | tool (60d) | E4, E5, E6: commit stamp, single-file diff, ancestry |
| 6 | Own-pulse-chain predecessor study (fill27, predecessor row) | 2026-12-11 | `studies/own-pulse-chain-wave18-1210.md:70-93` | method (2y) | Base chain + 01:27-wave context not duplicated |
| 7 | Lander first-try census method | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2y) | E10: no-send-back bound discipline for first-try |
| 8 | Study freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:2-8,30,65-77` | tool (60d) | Age classes above; CHECK below |

## Findings

1. **This row's computable chain is filed -> commit -> done, and it
   is median-typical.** E3+E4+E5: filed `01:28:22Z` (D) -> commit
   `02:24:29Z` (R) = 3367 s, commit -> board done `02:28:01Z` (B) =
   212 s, total 3579 s. Against the allocated cohort (E6: lag
   198-217 s, median 212 s; order identical in both clocks, 20/20),
   this row is the median landing, rank 7/20 in commit order and in
   done order alike. Nothing about its pace is exceptional; its
   position (+20 s into the flip span, E12) is the lander's pass
   position.
2. **The pulse-chain study's endpoint stamp is a row-id collision,
   corrected here.** E7 vs E1/E3: `01:27:00Z` is the predecessor
   row's done stamp (commit `01:24:27Z`, lag 153 s, two sibling
   replays agree), and this row was filed 332 s *after* that stamp.
   The fill8 study inherited its brief's seat-level stamp without
   the row id attached. Severity is bounded — its absent-legs
   finding stands — but every duration it derives from own-done
   `01:27:00Z` (+11 s wave position, +55 s probe offset) describes
   the predecessor, not `t_261212012822560e1d`. Studies must key
   stamps by row id, never by seat.
3. **READY->LANDED latency remains not computable; commit->done is
   the honest proxy, and it is tight.** E9: no READY at/by/sha in
   brief or clone, so the hub leg has no lower anchor. But E5+E6
   show the board flip follows the squash commit by a narrow,
   order-preserving 198-217 s band across 20 rows — the lander
   flips in commit order ~3.5 min after committing. Report
   "commit->done 212 s (median)" and label the READY leg absent;
   never substitute one for the other silently.
4. **First-try: bounded, not proven.** E10: zero FIX-note evidence
   in-clone and exactly one landing commit — consistent with
   first-try landing, equally consistent with a FIX round whose
   notes live only on the hub. Quote the bound [0,1] with identity
   1/1 (E4), as the 01:26 audit does for its 8 rows. "No FIX found
   in clone" must never be upgraded to "first-try proven".
5. **Freeze-then-file worked again.** E2: probe at `02:34:33Z`
   (+355 s after the last flip) confirmed OPEN=0 before fill20
   allocated replacements, so the cohort is a closed wave, not a
   partial snapshot. E11's READY/blocked rows are cited as frozen
   at that probe, with verdicts explicitly not claimed.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 keeps every claimed duration stamped
by row id (0.35), C2 makes READY->LANDED measurable next wave
(0.25), C3 cuts post-commit flip lag (0.15), C4 no wasted
re-study of already-landed rows (0.25).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Row-id-keyed replay-and-bound: stamp filed/commit/done per row id at land time; correct seat-stamp collisions by row id; report commit->done lag band + order; keep hub legs absent until stored; first-try quoted as a bound | 5 | 5 | 4 | 5 | **4.85** |
| B. Trust the seat's last brief stamp as own done (pulse-chain E1 form) | 1 | 2 | 3 | 4 | 2.30 |
| C. Infer READY time from done minus cohort median lag | 1 | 2 | 3 | 3 | 1.95 |
| D. Declare first-try from absence of FIX evidence in clone | 2 | 1 | 3 | 4 | 2.40 |

**Winner: Option A.** B is the demonstrated failure (Finding 2:
one whole study's endpoint belonged to another row). C invents the
missing anchor. D upgrades absence to proof (Finding 4). A is the
only option under which the next wave27-style audit can time the
READY leg instead of re-bounding it.

### Leader rules (ranked — do first first)

1. **Do this first: key every stamp by row id — filed, READY
   (at/by/sha), commit sha, board done_at — in the lander note and
   in any brief that relays them.** This row needed a correction
   study because a seat-level stamp (`01:27:00Z`) was read as a
   row's own LANDED (E7, Finding 2). A stamp without its row id is
   a collision waiting for its next seat.
2. **Report READY->LANDED only when both stamps exist; otherwise
   report commit->done with its band.** Wave27 band measured
   2026-12-12: 198-217 s, median 212 s, order preserved 20/20
   (E5, E6). The band is the measurable proxy; the hub leg stays
   labelled absent (E9), never back-filled.
3. **Quote first-try as a bound until FIX notes are stored
   clone-side.** In-clone evidence here: identity 1/1, FIX
   evidence 0 either way (E4, E10). Bound [0,1] today; a stored
   READY/FIX note chain turns it into a measurement.
4. **Judge seats on filed->commit, judge the lander on
   commit->done and order fidelity — never on done_at position.**
   Own filed->commit 3367 s (E5) is seat+queue time; own +20 s
   wave position (E12) is pass order only. Pooling them rewards
   queue luck as seat speed.
5. **Freeze, probe, then file replacements; cite READY rows as
   frozen snapshots.** Probe +355 s after wave end here (E2);
   the 5 READY + 23 todo + 7 blocked rows (E11) are that freeze's
   contents, not outcomes.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave27-landing-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave27-landing-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured)

Measured by the checker sub-agent on this file (before this section
was filled; filling it adds no dated source): brief CHECK grep count
41 (>= 5); freshness dated=10, oldest source from Dec-10 batch,
reference = study date, exit 0; full suite 5069 passed, 4 skipped,
309 xfailed, exit 0. Re-measured after this fill in the commit step;
see READY note for branch/sha.

## FILES

studies/git40-wave27-landing-1212.md (new)
