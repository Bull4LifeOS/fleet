# SL-GOAL study: git26 squash-share-wave50 - squash/share on the wave-50 cohort (fill10 cycle469)

Reference date: 2026-12-15. Freeze HEAD `a2009ece767eaeef35a528b5aa38884f0cf6e815`
(committer 2026-12-15T01:00:15Z). Measurement freeze: 2026-12-15T01:10:38Z,
i.e. +26.4 min after the wave-50 pass end and +26.7 min after its start.
Row: `t_2612150102218ddbab` (seat git26, cycle469, filed 2026-12-15 from the
row token). This file is the only changed file of the row.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- ASKS: one question - on the wave-50 landing cohort, what share landed as
  squash-form (single-parent, one commit per row), what share is also
  branch-visible (Both) versus squash-only at a stated freeze age, what pace
  did the landing pass run at, and what filed->squash lag distribution does
  the cohort show? Answer with dated evidence and a ranked rule the lander
  can apply to the next wave.
- BEST: the prior git26 squash-share carriers measured at wave-43
  (`studies/git26-squash-share-wave43-1214.md`), wave-37, wave-27, wave-20,
  wave-7 and the wave-1 test (`tests/test_git28_lander_squash_share_1214.py`).
  Wave-43 is the template: n=15, 15/15 single-parent, 0/15 Both at +88.4 min
  freeze, 62 s span, pooled filed->squash median 173.15 min, cumulative cited
  chain 143/143 squash-form across waves 1, 2, 6, 7, 20, 27, 37, 43.
- DATA: tier B = this row's brief only (hub facts: emptied seats
  git4,6,21,22,23,24,25,26,29,30 with no git landing since BASE; probe at
  filing claimed34 todo8 blocked15; scoped landed >=1914). Tier C = git in
  this clone, recomputed this run (`git log --first-parent`, committer `%cI`,
  parent lists, author/committer identity, subjects, `git show --numstat`,
  `git for-each-ref`, `--all` grep by row token). Tier D = filed times decoded
  from row-token chars 2-13 (YYMMDDHHMMSS, UTC), cross-checked against the
  `[fillN-cycleM]` subject tags. Hub per-row instants are not in the clone
  (NIC): the brief states no wave-50 hub LANDED window, so none is invented.
- PLAN: (1) seat-match the 10 brief seats to first-parent commits; (2) measure
  mechanism (parent count, commits per row, identity stamp, subject form);
  (3) evidence cross squash-visible / branch-visible / squash-only / Both at
  the freeze age above; (4) pass pace (span, gaps, >60 s split band);
  (5) filed->squash lag pooled and by filing cohort; (6) deliverable kind by
  numstat path; (7) ranked recipe with deciding numbers; (8) limits.
- DONE-10/10: file exists with question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe, limits/unscanned
  scope; >=5 dated citations; `git status` shows only this file; full
  `python3 -m pytest -q` passes.

DECIDED (H05): the wave-50 cohort is defined by seat-match, not by a hub
window, because the brief (tier B) names the 10 emptied seats and states no
hub LANDED timestamps for wave-50 - so the git image is the first-parent pass
whose subjects name exactly those 10 seats, and it is reported as tier C.

## Question

On the wave-50 cohort (the 10 seats emptied by routing-out/lease-expiry with
no git landing since BASE: git4, git6, git21, git22, git23, git24, git25,
git26, git29, git30):

1. What share landed squash-form (single-parent, exactly one commit per row)?
2. What share is squash-only versus Both (also branch-visible) at freeze age?
3. At what pace did the landing pass run (span, gaps, number of passes)?
4. What is the filed->squash lag (pooled median, range, by filing cohort)?
5. What deliverable kinds and subject forms landed?

## Method

Row sets and time fields (three tiers, never pooled):

- Tier B (hub, from this row's brief of 2026-12-15 only): emptied seats
  git4,6,21,22,23,24,25,26,29,30; at probe claimed34 todo8 blocked15;
  zero-open seats git4,6,21,22,23,24,25,26,29,30; scoped landed >=1914;
  blocked15 rows / 14 seats cited, not edited. No hub LANDED window for
  wave-50 is stated in the brief, so no hub instant is used for wave-50.
- Tier C (git, recomputed 2026-12-15T01:10:38Z at HEAD `a2009ec`):
  `git log --first-parent --format='%H %cI %aI %P %an %cn %s'`, parent counts,
  author==committer identity+time, subjects, `git show --numstat` paths,
  `git for-each-ref` (253 refs in this worktree clone at freeze), and
  `git log --all --grep=<row token>` per row. Comparator pass measured the
  same run: the immediately preceding wave-49 pass (13 commits,
  2026-12-15T00:28:39Z-00:29:08Z, seats git31,1,15,8,13,17,18,16,14,19,12,20,11
  in committer order).
- Tier D: filed time = row-token chars 2-13 read as YYMMDDHHMMSS UTC,
  cross-checked vs the subject `[fillN-cycleM]` tag and the study slug in
  the landed file path.

Bands and definitions (same bands as the wave-43 carrier):

- Landing pass: maximal run of first-parent commits with committer gap
  <=60 s between consecutive commits; a gap >60 s starts a new pass.
- Squash-form: single parent + exactly 1 commit per row on first-parent +
  preserved row-token subject + author==committer lander stamp
  `B4L Fleet <fleet@b4l.invalid>`. Parent count alone separates merge from
  linear history, not squash from rebase-replay (stated limit, wave-43).
- Squash-visible: row token in a first-parent subject naming the seat.
  Branch-visible: a distinct non-main (`--all`, off first-parent) commit
  carrying the row token, or a `burst/<row>` ref in this clone at freeze.
  Squash-only = squash-visible and not branch-visible. Both = both visible.
  Every Both/squash-only share is quoted with its freeze age and HEAD.
- Filed cohort: clusters of tier-D filed times from one fill batch; cohort
  lag = committer time minus tier-D filed time, in minutes.
- Deliverable kind: from `git show --numstat` paths of the landing commit.
- Subject family: `SL-GOAL study ... [fillN-cycleM] (burst agent gitNN, row t_...)`
  versus other forms; `(#NNN)` hash suffix counted separately.

Comparators (cited, not re-measured except wave-49 pass form/pace above):
wave-43 n=15, 15/15 single-parent, Both 0/15 at +88.4 min, span 62 s,
median filed->squash lag 173.15 min; wave-37 n=3, 3/3, Both 0/3 at +45.7 min;
wave-27 n=8, 8/8, Both 2/8=25.0% at +31.0 min (the chain's only Both>0
reading); cumulative cited chain 143/143 squash-form (waves 1,2,6,7,20,27,37,43).

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure (tier C, freeze 2026-12-15T01:10:38Z, HEAD `a2009ec`) | n | Rate |
|---|---|---|
| Seat-matched wave-50 landings (brief seats = git subjects) | 10/10 | 100% |
| Single-parent (squash-form) | 10/10 | 100% |
| Merge commits (parent count >1) in the pass | 0/10 | 0% |
| Exactly 1 commit per row on first-parent | 10/10 | 100% |
| Author == committer (identity and time, lander stamp) | 10/10 | 100% |
| `(#NNN)` hash suffix in subject | 0/10 | 0% |
| Squash-visible (row token on first-parent) | 10/10 | 100% |
| Branch-visible (off-main row-token commit or `burst/<row>` ref) | 0/10 | 0% |
| Squash-only at +26.4 min freeze age | 10/10 | 100% |
| Both at +26.4 min freeze age | 0/10 | 0% |
| Files per landing commit (`--numstat`) | 1 each, 10/10 | - |

Whole-history form check (tier C, same freeze): first-parent history holds
2586 commits with 0 merges. `--all` holds 3101 commits with exactly 1 merge
(off the landing line). The wave-49 comparator pass measured this run:
13/13 single-parent, 0 merges. Extending the cited wave-43 chain
(143/143 across waves 1, 2, 6, 7, 20, 27, 37, 43) by the two measured passes
gives 143 + 13 + 10 = 166/166 squash-form in the measured slices; the
2586-commit zero-merge first-parent count covers the form of the slices in
between, but those intermediate passes were not re-measured per row here.

### Pace: 10 landings in one 19-second pass

The wave-50 pass is one landing pass under the <=60 s band: committer times
2026-12-15T00:43:57Z (git30, `498fe41`) to 2026-12-15T00:44:16Z (git6,
`34dee8a`), span 19 s, 9 gaps [4,2,2,2,2,2,2,1,2] s, median gap 2 s,
max gap 4 s. The wave-49 comparator pass the same run: span 29 s, gaps
[1,2,2,3,3,2,2,1,2,3,2,6] s, median gap 2 s, max gap 6 s. No gap in either
pass approaches the 60 s split band, so pass splitting is not exercised.

### Deliverable-kind, subject and seat share

- Deliverable kind: 10/10 landings touch exactly one file each, and 10/10
  are `studies/*.md` study files (the wave-50 study slugs of cycle469's
  predecessors: wave41/43/44/45/47 studies). 0/10 are code, plans or other.
- Subject family: 10/10 `SL-GOAL study gitNN <slug> [fillN-cycleM]
  (burst agent gitNN, row t_...)`; 0/10 carry a `(#NNN)` suffix.
- Seat share: each of the 10 brief seats lands exactly once - git30, git23,
  git22, git29, git21, git24, git26, git25, git4, git6 in committer order.
  The git24 landing (`aca45f2`, 2026-12-15T00:44:09Z) is this cohort's
  blocked-seat row landing as a normal single-parent study commit; the
  brief marks git24 study-only (do not edit blocked15), and this study
  likewise only reads it.

### Filed -> squash lag, by cohort

Tier-D filed times span 2026-12-14T22:21:43Z to 2026-12-15T00:07:32Z.
Pooled lag (n=10): median 91.42 min, mean 92.29 min, range 36.70-142.55 min.
By filing cohort (one fill batch each):

| Filed cohort (tier D) | Seats | n | Median lag (min) | Range (min) |
|---|---|---|---|---|
| 2026-12-14T22:21:43Z (cycle455 filed batch) | git6 | 1 | 142.55 | 142.55 |
| 2026-12-14T22:54:00Z-22:54:03Z (fill15-cycle458 batch) | git21, git26, git30 | 3 | 110.12 | 109.90-110.17 |
| 2026-12-14T23:12:38Z-23:12:40Z (fill9-cycle460 batch) | git22, git29 | 2 | 91.42 | 91.42-91.42 |
| 2026-12-14T23:27:13Z-23:27:16Z (fill11-cycle461 batch) | git23, git24, git25 | 3 | 76.90 | 76.80-76.95 |
| 2026-12-15T00:07:32Z (fill5-cycle464 batch) | git4 | 1 | 36.70 | 36.70 |

The pooled median (91.42 min) is therefore a mixture artefact: within a
cohort the lags agree to <0.3 min (same filed minute, same 19 s landing
sweep), while across cohorts they spread over 105.85 min. The landing pass
itself compresses every cohort to the same 19 s window - lag variance is
filing/queue time, not landing time. Wave-43 showed the same shape pooled
(median 173.15 min over a 62 s span); wave-50's pooled median is lower
because its oldest filed cohort is younger (142.55 min max vs wave-43's
273.40 min max), not because the sweep slowed or sped up (19 s vs 62 s spans
on n=10 vs n=15 are both one-pass sweeps at median gap 2 s vs 5 s).

### Per-row batch table (committer order)

| # | Commit | Committer (UTC, 2026-12-15) | Seat | Row token | Filed (tier D, UTC) | Lag (min) | Parents | Files |
|---|---|---|---|---|---|---|---|---|
| 1 | `498fe41` | 00:43:57 | git30 | t_261214225403800 | 2026-12-14T22:54:03Z | 109.90 | 1 | studies/git30-fix-landed-recovery-wave43-1214.md |
| 2 | `f4094fa` | 00:44:01 | git23 | t_261214232713 | 2026-12-14T23:27:13Z | 76.80 | 1 | studies/git23-verdict-wave45-ordering-1214.md |
| 3 | `b71d36c` | 00:44:03 | git22 | t_2612142312380 | 2026-12-14T23:12:38Z | 91.42 | 1 | studies/git22-claimed-to-land-cycle-time-wave44-1214.md |
| 4 | `020435b` | 00:44:05 | git29 | t_261214231240511 | 2026-12-14T23:12:40Z | 91.42 | 1 | studies/git29-fix-to-landed-wave44-1214.md |
| 5 | `c7547be` | 00:44:07 | git21 | t_261214225400 | 2026-12-14T22:54:00Z | 110.12 | 1 | studies/git21-blocked-seat-recovery-wave43-1214.md |
| 6 | `aca45f2` | 00:44:09 | git24 | t_26121423271513 | 2026-12-14T23:27:15Z | 76.90 | 1 | studies/git24-ready-to-land-speed-wave45-1214.md |
| 7 | `9877b5d` | 00:44:11 | git26 | t_2612142254017 | 2026-12-14T22:54:01Z | 110.17 | 1 | studies/git26-squash-share-wave43-1214.md |
| 8 | `cc80da8` | 00:44:13 | git25 | t_261214232716 | 2026-12-14T23:27:16Z | 76.95 | 1 | studies/git25-seat-wave45-pace-1214.md |
| 9 | `cda363d` | 00:44:14 | git4 | t_2612150007325 | 2026-12-15T00:07:32Z | 36.70 | 1 | studies/git4-fix-to-landed-wave47-1214.md |
| 10 | `34dee8a` | 00:44:16 | git6 | t_261214222143426246 | 2026-12-14T22:21:43Z | 142.55 | 1 | studies/git6-claimed-to-land-cycle-time-wave41-1214.md |

Parent chain: the pass sits directly on the wave-49 tip `9f8ddf0`
(2026-12-15T00:29:08Z) and runs `498fe41` -> ... -> `34dee8a`, whose child
on first-parent is the next pass opening 2026-12-15T00:58:43Z. The 14 min
29 s gap between the wave-49 tip and the wave-50 opener is a between-pass
gap, outside the <=60 s band, and is not a within-pass gap.

## Findings

1. Squash-form is total on this cohort (tier C): 10/10 single-parent,
   1 commit/row, author==committer stamp, 0 merges - and total on the whole
   first-parent line (0 merges in 2586 commits at freeze HEAD `a2009ec`).
2. Squash-only share at an early freeze (+26.4 min) is already 10/10 with
   Both 0/10: no `burst/<row>` ref and no off-main row-token commit exists
   in this clone for any wave-50 row at freeze. `--all` grep by row token
   returns exactly the one first-parent landing commit per row.
3. The pass is a single 19 s sweep (median gap 2 s, max gap 4 s), the same
   one-pass shape as wave-49 (29 s, median gap 2 s) and wave-43 (62 s).
4. Filed->squash lag is cohort-clustered, not landing-driven: pooled median
   91.42 min, but within-cohort spread <0.3 min and between-cohort spread
   105.85 min (36.70 to 142.55 min). Quoting only the pooled median would
   misstate every cohort.
5. Every landing is a one-file study deliverable with the preserved
   `SL-GOAL study ... (burst agent ..., row t_...)` subject and no `(#NNN)`
   suffix - the subject carries the full provenance the squash discards
   from the branch.

## Ranked recipe (deciding numbers; winner first = do first)

1. **Land waves as one single-parent squash pass per row.** Deciding numbers:
   wave-50 10/10 single-parent, wave-49 13/13 (measured this run), cited
   chain 143/143 (waves 1, 2, 6, 7, 20, 27, 37, 43), and 0 merges in 2586
   first-parent commits at HEAD `a2009ec` (2026-12-15T01:00:15Z). Keep the
   lander stamp and the row-token subject; never introduce a merge landing.
2. **Quote any squash-only/Both share only with freeze age + HEAD.**
   Deciding numbers: wave-50 Both 0/10 at +26.4 min (freeze
   2026-12-15T01:10:38Z) versus wave-27 Both 2/8=25.0% at +31.0 min and
   wave-43 Both 0/15 at +88.4 min. An early-freeze Both count measures
   branch-ref lifetime in the clone, not the landing form.
3. **Split passes only on a >60 s committer gap; expect one sweep.**
   Deciding numbers: wave-50 span 19 s / median gap 2 s / max gap 4 s;
   wave-49 span 29 s / median gap 2 s / max gap 6 s. A wave arriving as
   several passes separated by >60 s gaps is a different landing event -
   report pass count and per-pass n, as wave-6 did (3 passes, 1786 s span).
4. **Report filed->squash lag by filing cohort, never pooled alone.**
   Deciding numbers: wave-50 pooled median 91.42 min (range 36.70-142.55)
   hides cohort medians 36.70 / 76.90 / 91.42 / 110.12 / 142.55 min with
   within-cohort spread <0.3 min. Speed claims must name the cohort and its
   filed times (tier D, dated above).
5. **Keep one commit and one subject-carried provenance per row.** Deciding
   numbers: 10/10 wave-50 landings are 1 commit / 1 file / 0 `(#NNN)`
   suffixes, with the row token in the subject - provenance survives the
   squash without a branch ref (Both 0/10 needs no branch to audit).
6. **Seat-match before counting; exclude branch-only traps by ancestry.**
   Deciding numbers: brief tier-B seats (git4,6,21,22,23,24,25,26,29,30 on
   2026-12-15) match git subjects 10/10, while `--all` holds 3101 commits
   including 1 off-line merge and live burst branches whose row tokens must
   not be counted as landings.

## Limits and unscanned scope

- Hub per-row LANDED/READY/FIX instants are NIC (not in this clone): the
  measurement vocabulary exists in code (`superleader/ready_note.py`,
  `superleader/landing_apply.py`) but per-row hub timestamps are not
  recoverable here. Wave-50 has no tier-B hub window in the brief, so no
  hub-vs-git bracket (cf. wave-49's [128,184] s) is computed for wave-50.
- Squash-form is inferred from tier-C form (single parent, 1 commit/row,
  author==committer stamp, preserved subject). Parent count alone cannot
  separate squash from rebase-replay of a one-commit branch; the stamp and
  1-commit-per-row test are the discriminators available in-clone, and the
  branch-side originals are deleted/absent at freeze (0 refs, 0 off-main
  commits per row), so no direct branch-vs-squash diff is possible.
- Branch-visible is measured only in this worktree clone at freeze
  2026-12-15T01:10:38Z (253 refs). Remote refs, other clones, and branches
  already garbage-collected before freeze are unscanned; a Both reading
  could only have been missed where a branch ref died before freeze with
  no off-main commit retained.
- Tier-D filed times are decoded from row tokens (chars 2-13), not observed
  hub events; they are cross-checked against subject `[fillN-cycleM]` tags
  and landed file slugs, but a systematic token-parse offset would shift
  all lags together. Cohort clustering (<0.3 min within-cohort spread) is
  evidence the decode is internally consistent for this cohort.
- Unscanned: per-row re-measurement of the intermediate passes between the
  cited wave-43 chain (143/143, waves 1, 2, 6, 7, 20, 27, 37, 43) and the
  wave-49/wave-50 passes measured here - only their form is covered by the
  0-merges-in-2586 first-parent count. The pass after wave-50 (committer
  2026-12-15T00:58:43Z-01:00:15Z, cycle466/467 landings) is outside the
  cohort and not measured. Blocked15 rows are cited from the brief, not
  edited or re-derived.
- Wave ids are engine-assigned per cycle and are not pooled across eras;
  this study owns only the wave-50 slice defined by the brief's seat list.

## Sources (dated; reference date 2026-12-15)

- 2026-12-15 - this row's brief (tier B): emptied seats
  git4,6,21,22,23,24,25,26,29,30; probe claimed34 todo8 blocked15;
  zero-open list; scoped landed >=1914; row `t_2612150102218ddbab`.
- 2026-12-15T00:43:57Z-00:44:16Z - wave-50 landing pass, tier C (10 commits
  `498fe41^..34dee8a`, table above; `git log --first-parent`, `--numstat`).
- 2026-12-15T00:28:39Z-00:29:08Z - wave-49 comparator pass, tier C measured
  this run (13 commits `49b5c05`..`9f8ddf0`, 13/13 single-parent, span 29 s).
- 2026-12-15T01:00:15Z - freeze HEAD `a2009ec` (first-parent 2586 commits,
  0 merges; `--all` 3101 commits, 1 merge; 253 refs at freeze).
- 2026-12-15T01:10:38Z - measurement freeze (wave-50 age +26.4 min from pass
  end; branch-visible cross per row token).
- 2026-12-14 - wave-43 carrier `studies/git26-squash-share-wave43-1214.md`
  (n=15, 15/15 single-parent, Both 0/15 at +88.4 min, span 62 s, median lag
  173.15 min, cited chain 143/143) - cited, not re-measured.
- 2026-12-14 - wave-37, wave-27, wave-20, wave-7 carriers and
  `tests/test_git28_lander_squash_share_1214.py` (wave-1 measurement method)
  - cited for chain counts and the wave-27 Both 2/8 at +31.0 min reading.
- 2026-12-14T22:21:43Z to 2026-12-15T00:07:32Z - tier-D filed times decoded
  from the 10 wave-50 row tokens (table above).

## CHECK

`test -f studies/git26-squash-share-wave50-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave50-1214.md) -ge 5 && python3 -m pytest -q`

## CHECK output (measured, not claimed)

Checker sub-agent ran the CHECK command verbatim on 2026-12-15: date-grep
count 43 (>=5), `git status --short` = only
`?? studies/git26-squash-share-wave50-1214.md`, exit code 0, pytest last line
`5727 passed, 4 skipped, 409 xfailed in 94.80s`. Tier-C spot-checks by the
checker matched (pass count 10, span 19 s, 10/10 single-parent, 0 first-parent
merges; first-parent total corrected to 2586 by `git rev-list
--first-parent --count HEAD`).

## FILES

- `studies/git26-squash-share-wave50-1214.md` (new, only changed file)
