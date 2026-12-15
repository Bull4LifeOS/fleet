# SL-GOAL study: git26 squash-share-wave53 - squash/share on the wave-53 cohort (fill8 cycle472)

Reference date: 2026-12-15. Freeze HEAD `a9c39d31a45cd19ce06b7e2659f3c9839b6f1e7a`
(committer 2026-12-15T01:28:53Z, the wave-53 pass tip). Measurement freeze:
2026-12-15T01:41:02Z, i.e. +12.2 min after the pass end. Row:
`t_261215013734eb367e` (seat git26, cycle472, filed 2026-12-15 from the row
token). This file is the only changed file of the row.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- ASKS: one question - on the wave-53 landing cohort, what share landed as
  squash-form (single-parent, one commit per row), what share is also
  branch-visible (Both) versus squash-only at a stated freeze age, what pace
  did the landing pass run at, and what filed->squash lag does the cohort
  show? Answer with dated evidence and a ranked rule the lander can apply.
- BEST: the prior git26 squash-share carriers at wave-50
  (`studies/git26-squash-share-wave50-1214.md`), wave-43, wave-37, wave-27,
  wave-20, wave-7 and the wave-1 test
  (`tests/test_git28_lander_squash_share_1214.py`). Wave-50 is the template:
  n=10, 10/10 single-parent, 0/10 Both at +26.4 min freeze, 19 s span,
  pooled filed->squash median 91.42 min, cited chain extended to 166/166.
- DATA: tier B = this row's brief only (hub facts: 8 seats emptied when 8
  rows landed git21,22,23,24,25,26,29,30 at 2026-12-15T01:30:59-01:31:17Z,
  proofs PASS; probe claimed11 todo33 blocked15; scoped landed >=1951, 8 new
  since 2026-12-15T01:22:23Z). Tier C = git in this clone, recomputed this
  run (`git log --first-parent`, committer `%cI`, parent lists,
  author/committer identity, subjects, `git show --numstat`,
  `git for-each-ref`, `--all` grep by row token). Tier D = filed times
  decoded from row-token chars 2-13 (YYMMDDHHMMSS, UTC), cross-checked
  against `[fillN-cycleM]` subject tags. Hub per-row instants are not in the
  clone (NIC): the brief gives only the hub window range, so hub lags are
  bracketed, never assigned per row.
- PLAN: (1) seat-match the 8 brief seats to the top first-parent pass;
  (2) measure mechanism (parent count, commits per row, identity stamp,
  subject form, branch-original diff equality); (3) evidence cross
  squash-visible / branch-visible / squash-only / Both at the freeze age
  above, with the preceding 6-commit pass as comparator; (4) pass pace
  (span, gaps, >60 s split band); (5) filed->squash lag pooled and by
  filing cohort, hub-vs-git bracket; (6) ranked recipe; (7) limits.
- DONE-10/10: file exists with question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe, limits/unscanned
  scope; >=5 dated citations; `git status` shows only this file; full
  `python3 -m pytest -q` passes.

DECIDED (H05): the wave-53 cohort is defined by seat-match AND hub window,
because both agree here - the brief (tier B) names the 8 emptied seats and
the hub window 2026-12-15T01:30:59-01:31:17Z, and the first-parent pass at
HEAD whose subjects name exactly those 8 seats sits at committer
2026-12-15T01:28:40Z-01:28:53Z, i.e. inside a +139 s to +144 s bracket of
the hub window. The git image is reported as tier C, the hub window as
tier B; the two are never pooled into one instant.

GAP-ONLY vs PRIOR FILLS: wave-50 measured the 10-commit pass of
2026-12-15T00:43:57Z-00:44:16Z and reported Both 0/10 in its clone. This
study measures the next distinct passes (the 6-commit pass of
2026-12-15T01:13:43Z-01:14:04Z as comparator and the 8-commit wave-53 pass
at HEAD); no row token overlaps wave-50's table, and no wave-51/wave-52
squash file exists in `studies/` to duplicate.

## Question

On the wave-53 cohort (the 8 seats emptied when 8 rows landed git at
2026-12-15T01:30:59-01:31:17Z: git21, git22, git23, git24, git25, git26,
git29, git30):

1. What share landed squash-form (single-parent, exactly one commit per row)?
2. What share is squash-only versus Both (also branch-visible) at freeze age?
3. At what pace did the landing pass run (span, gaps, number of passes)?
4. What is the filed->squash lag (pooled median, range, by filing cohort,
   and the hub-vs-git bracket)?
5. What deliverable kinds and subject forms landed, and does the retained
   branch original carry the identical diff?

## Method

Row sets and time fields (three tiers, never pooled):

- Tier B (hub, from this row's brief of 2026-12-15 only): emptied seats
  git21,22,23,24,25,26,29,30 landed at 2026-12-15T01:30:59-01:31:17Z
  (proofs PASS); at probe claimed11 todo33 blocked15; zero-open seats
  git21,22,23,24,25,26,29,30; scoped landed >=1951 (8 new since
  2026-12-15T01:22:23Z); blocked15 rows / 14 seats cited, not edited.
- Tier C (git, recomputed 2026-12-15T01:41:02Z at HEAD `a9c39d3`):
  `git log --first-parent --format='%H %cI %aI %P %an %cn %s'`, parent
  counts, author==committer identity+time, subjects, `git show --numstat`
  paths for both the landing commit and its branch original,
  `git for-each-ref` (271 refs in this worktree clone at freeze, 17 of
  them `refs/heads/burst/*`), and `git log --all --grep=<row token>` per
  row. Comparator pass measured the same run: the immediately preceding
  6-commit pass (2026-12-15T01:13:43Z-01:14:04Z, seats git37,39,38,32,36,35
  in committer order).
- Tier D: filed time = row-token chars 2-13 read as YYMMDDHHMMSS UTC,
  cross-checked vs the subject `[fillN-cycleM]` tag and the study slug in
  the landed file path.

Bands and definitions (same bands as the wave-50 and wave-43 carriers):

- Landing pass: maximal run of first-parent commits with committer gap
  <=60 s between consecutive commits; a gap >60 s starts a new pass.
- Squash-form: single parent + exactly 1 commit per row on first-parent +
  preserved row-token subject + author==committer lander stamp
  `B4L Fleet <fleet@b4l.invalid>`. Parent count alone separates merge from
  linear history, not squash from rebase-replay (stated limit, wave-43);
  here the branch originals survive, so diff equality is measured directly.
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

Comparators (cited, not re-measured except the 6-commit pass above):
wave-50 n=10, 10/10 single-parent, Both 0/10 at +26.4 min in its clone,
span 19 s, median filed->squash lag 91.42 min; wave-43 n=15, 15/15
single-parent, Both 0/15 at +88.4 min, span 62 s, median lag 173.15 min;
wave-27 n=8, 8/8, Both 2/8=25.0% at +31.0 min (the chain's only prior
Both>0 reading); cumulative cited chain at wave-50 166/166 squash-form
(143 across waves 1,2,6,7,20,27,37,43, plus wave-49 13/13 and wave-50
10/10 measured there).

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure (tier C, freeze 2026-12-15T01:41:02Z, HEAD `a9c39d3`) | n | Rate |
|---|---|---|
| Seat-matched wave-53 landings (brief seats = git subjects) | 8/8 | 100% |
| Single-parent (squash-form) | 8/8 | 100% |
| Merge commits (parent count >1) in the pass | 0/8 | 0% |
| Exactly 1 commit per row on first-parent | 8/8 | 100% |
| Author == committer (identity and time, lander stamp) | 8/8 | 100% |
| `(#NNN)` hash suffix in subject | 0/8 | 0% |
| Squash-visible (row token on first-parent) | 8/8 | 100% |
| Branch-visible (off-main row-token commit or `burst/<row>` ref) | 8/8 | 100% |
| Squash-only at +12.2 min freeze age | 0/8 | 0% |
| Both at +12.2 min freeze age | 8/8 | 100% |
| Files per landing commit (`--numstat`) | 1 each, 8/8 | - |
| Branch-original diff identical to landing diff (`--numstat` equal) | 8/8 | 100% |

The Both reading is the gap vs wave-50: at +12.2 min every wave-53 branch
ref (`refs/heads/burst/t_2612150102...`, 8 refs) is still live in this
clone and every branch original is retained off-main. The originals are
the pre-land commits (e.g. git26: `44a4529`, author+committer `git26`,
parent `a2009ec` 2026-12-15T01:00:15Z, subject
`git26 t_2612150102218ddbab: git26 squash-share-wave50 study (...)`,
324 additions / 0 deletions on the same file), while the landing commits
carry the `B4L Fleet` stamp, the rewritten
`SL-GOAL study ... (burst agent ..., row t_...)` subject, and the identical
numstat diff. The comparator 6-commit pass at the same freeze (+27.0 min):
6/6 single-parent, Both 5/6 (off-main originals retained for 5 rows even
after their burst refs died; 1/6 neither ref nor off-main commit).

Whole-history form check (tier C, same freeze): first-parent history holds
2600 commits with 0 merges. `--all` holds 3124 commits with exactly 1
merge (off the landing line). HEAD moved 2586 -> 2600 since wave-50's
freeze at `a2009ec` (2026-12-15T01:00:15Z): exactly the 14 commits measured
here (6 comparator + 8 wave-53), so no intervening pass is unaccounted.
Extending the wave-50 cited chain (166/166) by the two measured passes
gives 166 + 6 + 8 = 180/180 squash-form in the measured slices.

### Pace: 8 landings in one 13-second pass

The wave-53 pass is one landing pass under the <=60 s band: committer times
2026-12-15T01:28:40Z (git30, `0a77b76`) to 2026-12-15T01:28:53Z (git29,
`a9c39d3`), span 13 s, 7 gaps [2,2,2,2,2,1,2] s, median gap 2 s, max gap
2 s. The comparator pass the same run: span 21 s, gaps [3,9,3,3,3] s,
median gap 3 s, max gap 9 s. The between-pass gap from the comparator tip
`5cd2387` (2026-12-15T01:14:04Z) to the wave-53 opener `0a77b76`
(2026-12-15T01:28:40Z) is 876 s, outside the <=60 s band, and is not a
within-pass gap. No gap in either pass approaches the 60 s split band.

### Deliverable-kind, subject and seat share

- Deliverable kind: 8/8 landings touch exactly one file each, and 8/8 are
  `studies/*.md` study files (the wave-50 study slugs of fill10-cycle469).
  0/8 are code, plans or other.
- Subject family: 8/8 `SL-GOAL study gitNN <slug> [fillN-cycleM]
  (burst agent gitNN, row t_...)`; 0/8 carry a `(#NNN)` suffix.
- Seat share: each of the 8 brief seats lands exactly once - git30, git26,
  git25, git22, git24, git21, git23, git29 in committer order. The git24
  and git21 landings (`e1bb5ef`, 2026-12-15T01:28:48Z; `69d7328`,
  2026-12-15T01:28:50Z) are blocked-seat rows landing as normal
  single-parent study commits; the brief marks git21/git24 study-only
  (do not edit blocked15), and this study likewise only reads them.

### Filed -> squash lag, by cohort

Tier-D filed times span only 2026-12-15T01:02:13Z to 2026-12-15T01:02:24Z
(one fill batch, fill10-cycle469). Pooled lag (n=8): median 26.52 min,
mean 26.48 min, range 26.27-26.62 min (spread 0.35 min).

| Filed cohort (tier D) | Seats | n | Median lag (min) | Range (min) |
|---|---|---|---|---|
| 2026-12-15T01:02:13Z-01:02:24Z (fill10-cycle469 batch) | git21,22,23,24,25,26,29,30 | 8 | 26.52 | 26.27-26.62 |

This cohort is the control case wave-50 lacked: a single filing batch, so
the pooled median is meaningful - within-cohort spread 0.35 min is the
whole spread, and there is no between-cohort mixture to hide (wave-50:
within <0.3 min, between 105.85 min, pooled median 91.42 min a mixture
artefact). Hub-vs-git bracket: the tier-B hub window
2026-12-15T01:30:59Z-01:31:17Z minus the tier-C committer pass
2026-12-15T01:28:40Z-01:28:53Z gives +139 s to +144 s, so the hub
filed->landed lag brackets to roughly 28.6-29.0 min around the committer
median 26.52 min. Per-row hub instants are NIC, so no per-row hub lag is
assigned; only the bracket is quoted.

### Per-row batch table (committer order)

| # | Commit | Committer (UTC, 2026-12-15) | Seat | Row token | Filed (tier D, UTC) | Lag (min) | Parents | Branch original | Files |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `0a77b76` | 01:28:40 | git30 | t_2612150102243aa2ad | 2026-12-15T01:02:24Z | 26.27 | 1 | `2b56345` (ref live) | studies/git30-fix-landed-recovery-wave50-1214.md |
| 2 | `c63519b` | 01:28:42 | git26 | t_2612150102218ddbab | 2026-12-15T01:02:21Z | 26.35 | 1 | `44a4529` (ref live) | studies/git26-squash-share-wave50-1214.md |
| 3 | `80d9e47` | 01:28:44 | git25 | t_261215010219e94a17 | 2026-12-15T01:02:19Z | 26.42 | 1 | `0e355e7` (ref live) | studies/git25-seat-wave50-pace-1214.md |
| 4 | `612dd89` | 01:28:46 | git22 | t_261215010214971df4 | 2026-12-15T01:02:14Z | 26.53 | 1 | `18fce11` (ref live) | studies/git22-claimed-to-land-cycle-time-wave50b-1214.md |
| 5 | `e1bb5ef` | 01:28:48 | git24 | t_261215010217b5b165 | 2026-12-15T01:02:17Z | 26.52 | 1 | `467e4dd` (ref live) | studies/git24-ready-to-land-speed-wave50-1214.md |
| 6 | `69d7328` | 01:28:50 | git21 | t_261215010213d1f1dc | 2026-12-15T01:02:13Z | 26.62 | 1 | `14e806f` (ref live) | studies/git21-blocked-seat-recovery-wave50-1214.md |
| 7 | `9d99ba0` | 01:28:51 | git23 | t_261215010216738059 | 2026-12-15T01:02:16Z | 26.58 | 1 | `d3c5886` (ref live) | studies/git23-verdict-wave50-ordering-1214.md |
| 8 | `a9c39d3` | 01:28:53 | git29 | t_26121501022264f4da | 2026-12-15T01:02:22Z | 26.52 | 1 | `3eb5d5a` (ref live) | studies/git29-fix-to-landed-wave50b-1214.md |

Parent chain: the pass sits directly on the comparator tip `5cd2387`
(2026-12-15T01:14:04Z) and runs `0a77b76` -> ... -> `a9c39d3` (HEAD at
freeze). The 876 s gap between the comparator tip and the wave-53 opener
is a between-pass gap, outside the <=60 s band.

## Findings

1. Squash-form is total on this cohort (tier C): 8/8 single-parent,
   1 commit/row, author==committer stamp, 0 merges - and total on the
   whole first-parent line (0 merges in 2600 commits at freeze HEAD
   `a9c39d3`). Cumulative measured slices now 180/180.
2. Both share at an early freeze is 8/8 here, not 0: at +12.2 min all 8
   branch refs are still live and all 8 originals retained off-main, each
   with a numstat diff identical to its landing commit (8/8 equal). The
   comparator pass at +27.0 min still reads Both 5/6 via retained
   off-main originals after its refs died. Wave-50's Both 0/10 at
   +26.4 min therefore measured that clone's ref/original retention at
   freeze, not a different landing form - the form readings agree
   (10/10, 6/6, 8/8 single-parent).
3. The pass is a single 13 s sweep (median gap 2 s, max gap 2 s), the same
   one-pass shape as the comparator (21 s) and wave-50 (19 s).
4. Filed->squash lag is cohort-clustered and this cohort is one batch:
   pooled median 26.52 min, range 26.27-26.62 min, spread 0.35 min -
   filing/queue time, compressed by the sweep to one 13 s window. The
   hub window brackets the hub lag to +139 s/+144 s over committer time.
5. Every landing is a one-file study deliverable with the preserved
   `SL-GOAL study ... (burst agent ..., row t_...)` subject and no `(#NNN)`
   suffix; the retained branch originals prove the squash rewrites
   identity+subject only, not the diff (8/8 numstat-equal).

## Ranked recipe (deciding numbers; winner first = do first)

1. **Land waves as one single-parent squash pass per row.** Deciding
   numbers: wave-53 8/8 single-parent, comparator 6/6 (measured this run),
   wave-50 10/10, cited chain 166/166 at wave-50, extended here to
   180/180, and 0 merges in 2600 first-parent commits at HEAD `a9c39d3`
   (2026-12-15T01:28:53Z). Keep the lander stamp and row-token subject;
   never introduce a merge landing.
2. **Quote any squash-only/Both share only with freeze age + HEAD + clone
   ref state.** Deciding numbers: wave-53 Both 8/8=100% at +12.2 min
   (8/8 burst refs live, freeze 2026-12-15T01:41:02Z) versus comparator
   Both 5/6 at +27.0 min (refs dead, originals retained) versus wave-50
   Both 0/10 at +26.4 min and wave-27 Both 2/8 at +31.0 min. An early-freeze
   Both count measures branch-ref/original lifetime in the clone, not
   the landing form; squash-only may only be claimed once refs AND
   off-main originals are gone.
3. **Split passes only on a >60 s committer gap; expect one sweep.**
   Deciding numbers: wave-53 span 13 s / median gap 2 s / max gap 2 s;
   comparator span 21 s / median gap 3 s / max gap 9 s; between-pass gap
   876 s (2026-12-15T01:14:04Z -> 01:28:40Z). A wave arriving as several
   passes separated by >60 s gaps is a different landing event - report
   pass count and per-pass n.
4. **Report filed->squash lag by filing cohort, never pooled alone -
   and bracket hub vs git.** Deciding numbers: wave-53 single batch,
   median 26.52 min, spread 0.35 min, hub bracket +139 s/+144 s
   (2026-12-15T01:30:59Z-01:31:17Z vs 01:28:40Z-01:28:53Z); wave-50 pooled
   median 91.42 min hid cohort medians 36.70-142.55 min. Speed claims
   must name the cohort (tier D) and whether the instant is hub or git.
5. **Keep one commit and one subject-carried provenance per row, and audit
   against the branch original while it lives.** Deciding numbers: 8/8
   wave-53 landings are 1 commit / 1 file / 0 `(#NNN)` suffixes with
   numstat-identical retained originals (e.g. git26 `44a4529` 324/0 ->
   `c63519b` 324/0), so the squash is auditable diff-for-diff until the
   originals are collected.
6. **Seat-match before counting; exclude live burst refs by ancestry.**
   Deciding numbers: brief tier-B seats (git21,22,23,24,25,26,29,30 on
   2026-12-15) match git subjects 8/8, while this clone holds 271 refs
   (17 `burst/*`, 8 of them this cohort's originals pointing at
   off-main commits) and `--all` holds 3124 commits including those
   originals - counting refs as landings would double-count every row.

## Limits and unscanned scope

- Hub per-row LANDED/READY/FIX instants are NIC (not in this clone): the
  brief gives only the window 2026-12-15T01:30:59Z-01:31:17Z, so hub lags
  are bracketed (+139 s/+144 s over committer time), never assigned per
  row. No hub-vs-git per-row bracket (cf. wave-43) is computable here.
- Squash-form is inferred from tier-C form (single parent, 1 commit/row,
  author==committer stamp, preserved subject). Parent count alone cannot
  separate squash from rebase-replay of a one-commit branch; here the
  retained originals close most of that gap (8/8 numstat-identical
  diffs, identity+subject rewritten), but a byte-level tree diff of
  original vs landing was not run - numstat equality is the evidence.
- Branch-visible is measured only in this worktree clone at freeze
  2026-12-15T01:41:02Z (271 refs). Remote refs, other clones, and
  branches already garbage-collected before freeze are unscanned; the
  Both 8/8 reading is a statement about this clone at +12.2 min and will
  decay as refs die (comparator: 5/6 at +27.0 min via retained originals).
- Tier-D filed times are decoded from row tokens (chars 2-13), not
  observed hub events; they are cross-checked against subject
  `[fillN-cycleM]` tags and landed file slugs, but a systematic
  token-parse offset would shift all lags together. The tight 11 s filed
  cluster (2026-12-15T01:02:13Z-01:02:24Z) across 8 seats is evidence the
  decode is internally consistent for this cohort.
- Unscanned: per-row re-measurement of passes older than the comparator
  (only their form is covered by the 0-merges-in-2600 first-parent
  count and the cited 166/166 chain at wave-50). The 14 commits between
  wave-50's freeze HEAD `a2009ec` (2026-12-15T01:00:15Z) and HEAD
  `a9c39d3` are fully accounted (6 comparator + 8 wave-53). Blocked15
  rows are cited from the brief, not edited or re-derived.
- Wave ids are engine-assigned per cycle and are not pooled across eras;
  this study owns only the wave-53 slice defined by the brief's seat
  list and hub window. Prior fills in flight (wave-51/wave-52 seats) are
  cited as absent from `studies/` at filing, not duplicated.

## Sources (dated; reference date 2026-12-15)

- 2026-12-15 - this row's brief (tier B): emptied seats
  git21,22,23,24,25,26,29,30 landed 2026-12-15T01:30:59-01:31:17Z
  (proofs PASS); probe claimed11 todo33 blocked15; scoped landed >=1951
  (8 new since 2026-12-15T01:22:23Z); row `t_261215013734eb367e`.
- 2026-12-15T01:28:40Z-01:28:53Z - wave-53 landing pass, tier C (8 commits
  `0a77b76`..`a9c39d3`, table above; `git log --first-parent`, `--numstat`).
- 2026-12-15T01:13:43Z-01:14:04Z - comparator pass, tier C measured this
  run (6 commits `596ae72`..`5cd2387`, 6/6 single-parent, span 21 s,
  Both 5/6 at freeze).
- 2026-12-15T01:00:15Z - wave-50 freeze HEAD `a2009ec` (first-parent 2586
  commits, 0 merges at that freeze; 2600 at this freeze, exactly +14).
- 2026-12-15T01:41:02Z - measurement freeze (wave-53 age +12.2 min from
  pass end; 271 refs, 17 `burst/*`; branch-visible cross per row token).
- 2026-12-15T01:02:13Z-01:02:24Z - tier-D filed times decoded from the 8
  wave-53 row tokens (table above).
- 2026-12-15 - wave-50 carrier `studies/git26-squash-share-wave50-1214.md`
  (n=10, 10/10 single-parent, Both 0/10 at +26.4 min, span 19 s, median lag
  91.42 min, chain 166/166) - cited, not re-measured.
- 2026-12-14 - wave-43, wave-37, wave-27, wave-20, wave-7 carriers and
  `tests/test_git28_lander_squash_share_1214.py` (wave-1 method) - cited
  for chain counts and the wave-27 Both 2/8 at +31.0 min reading.

## CHECK

`test -f studies/git26-squash-share-wave53-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave53-1214.md) -ge 5 && python3 -m pytest -q`

## CHECK output (measured, not claimed)

Checker sub-agent ran the CHECK command on 2026-12-15: date-grep count 60
(>=5), `git status --short` = only
`?? studies/git26-squash-share-wave53-1214.md`, exit code 0, pytest last line
`5727 passed, 4 skipped, 409 xfailed in 130.21s`. Tier-C spot-checks matched
(8/8 single-parent, 13 s span 2026-12-15T01:28:40Z-01:28:53Z, seat order
git30,26,25,22,24,21,23,29, 8/8 live `burst/<row>` refs, first-parent 2600
commits / 0 merges).

## FILES

- `studies/git26-squash-share-wave53-1214.md` (new, only changed file)
