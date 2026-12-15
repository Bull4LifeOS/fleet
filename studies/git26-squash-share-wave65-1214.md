# SL-GOAL study: git26 squash-share-wave65 - squash/share on the wave-65 cohort (fill24 cycle492): the cohort is the 24-commit pass of 2026-12-15T04:43:58Z-04:44:57Z, 24/24 single-parent squash-form, Both 0/24 by both searches at +26.8 min; chain extended to 357/357

Reference date: 2026-12-15. Freeze HEAD `f513fbcdb3783ec332d24a3f837fc1298d2e426f`
(committer 2026-12-15T05:08:57Z, a Feed commit). Measurement freeze:
2026-12-15T05:11:42Z, i.e. +26.8 min after the wave-65 pass's last commit
(+27.7 min after its first). Row: `t_261215045846f1b621` (seat git26,
cycle492, filed 2026-12-15T04:58:46Z from the row token). This file is the
only changed file of the row.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- ASKS: one question - on the wave-65 cohort, what share landed as
  squash-form (single-parent, one commit per row), what share is also
  branch-visible (Both) versus squash-only at a stated freeze age, what
  pace did the landing run at, and what filed->squash lag does it show?
  Answer with dated evidence and a ranked rule the lander can apply.
- BEST: the prior git26 squash-share carriers at wave-58
  (`studies/git26-squash-share-wave58-1214.md`), wave-55, wave-53, wave-50,
  wave-43, wave-37, wave-27, wave-20, wave-7 and the wave-1 test
  (`tests/test_git28_lander_squash_share_1214.py`). Wave-58 is the template:
  interval n=1, 1/1 single-parent, Both 0/1 by both searches at +89.2 min,
  chain extended to 302/302 at freeze HEAD `535812e`; wave-55 supplies the
  young-freeze contrast (token-Both 6/8 vs file-touch Both 8/8 at +13.0 min).
- DATA: tier B = this row's brief only (hub facts: 24 seats emptied at
  probe - git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,
  49,50; 8 git landings at hub 2026-12-15T04:47:57Z-04:48:14Z, rest
  routing-out/lease-expiry, proofs PASS; probe git claimed32 todo0
  blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42; scoped landed
  >=2100, 8 new since 2026-12-15T04:47:54Z; blocked15 rows / 14 seats cited,
  not edited). Tier C = git in this clone, recomputed this run
  (`git log --first-parent`, committer `%cI` converted to UTC, parent
  counts, author/committer identity, subjects, `git show --numstat`,
  `git for-each-ref`, `git log --all --grep=<row token>` and `--all`
  file-touch, off-main = not on the first-parent chain). Tier D = filed
  times decoded from row-token chars 2-13 (YYMMDDHHMMSS, UTC),
  cross-checked against `[fillN-cycleM]` subject tags. Hub per-row instants
  are not in the clone (NIC) beyond the brief's hub window endpoints.
- PLAN: (1) seat/interval-match the brief's 24 seats and hub window to a
  first-parent pass; (2) measure mechanism (parent count, commits per row,
  identity stamp, subject form, branch-original search by token-grep and
  by file-touch, off-main only); (3) cross squash-visible / branch-visible
  / squash-only / Both by both searches at the freeze age above, with the
  neighbouring passes as freeze-age comparators; (4) pass pace (span,
  gaps, >60 s split band); (5) filed->squash lag per pass and per filing
  batch; (6) ranked recipe; (7) limits.
- DONE-10/10: file exists with question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe, limits/unscanned
  scope; >=5 dated citations; `git status` shows only this file (plus the
  pre-existing harness `opencode.json` modification, not this row);
  full `python3 -m pytest -q` passes.

Note on form: `tools/test_study_door.py` does not exist in this clone
(measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so
no study-door pass is claimed; the embedded STUDY note above, the brief
CHECK, and the freshness tool are the substitute, as in prior carriers.

DECIDED (H05): the wave-65 cohort is defined by seat-set equality plus the
brief's hub window, not by a `wave65` slug, because no commit subject
carries `wave65` or `cycle492` (0 hits in the measured slice, 2026-12-15).
Three independent checks identify the cohort as the 24-commit first-parent
pass of 2026-12-15T04:43:58Z-04:44:57Z: (i) its seats are exactly the
brief's 24 emptied seats (set equality 24/24, tier C vs tier B); (ii) its
last 8 commits (04:44:40Z-04:44:57Z) sit exactly +197 s before the brief's
hub window endpoints (04:47:57Z and 04:48:14Z - both ends match at +197 s,
the usual committer->hub flip offset band seen at wave-60/wave-62, e.g.
`studies/git41-seat-wave60-pace-1214.md:5`, 2026-12-15); (iii) the brief's
"8 new since 2026-12-15T04:47:54Z" brackets those last 8 hub flips.
Per-row hub seconds are NIC, so only the window endpoints are matched,
never imputed per row. The 24 cycle492 replacement rows are the secondary
cohort: 0/24 landed in this clone at freeze, so their squash share is
reported as "0 landed", never as 0%. The next pass (6 commits,
2026-12-15T04:58:55Z-04:59:12Z, starting 9 s after this row was filed)
is a post-filing comparator only, not part of the cohort.

DECIDED (gap definition): branch-visible is searched two ways, as at
wave-55 and wave-58: token-grep (`--all --grep=<row token>`, an off-main
commit carrying the token, or a `burst/<row>` ref) and file-touch
(`--all` commits touching the landed file). "Off-main" means not on the
first-parent chain (counting first-parent ancestors that touched the same
long-lived path would fabricate Both readings - measured this run on the
shared `docs/next_rows/*` paths of the comparator pass). Both rates are
reported side by side with freeze age + HEAD, never pooled.

GAP-ONLY vs PRIOR FILLS: wave-58 priced everything after wave-55's tip
`871754b` up to `535812e` (2026-12-15T03:44:05Z) - 113 row landings, chain
302/302 - and left the post-`535812e` passes unpriced. This study owns
only that distinct slice (57 first-parent commits, 2026-12-15T04:29:44Z to
05:08:57Z) with the wave-65 pass as cohort; the surrounding passes' own
facets (wave62-64 landings at 04:29Z/04:43Z seats' earlier filings, and
the post-filing SL-PLAN pass at 04:58Z) are owned by their landed sibling
carriers, cited below, never re-priced here beyond form, pace and lag.

## Question

On the wave-65 cohort (the fill24-cycle492 batch: seats git2,3,5,6,11,12,
13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50 emptied at probe,
zero-open in the brief, 8 hub landings at 2026-12-15T04:47:57Z-04:48:14Z,
the rest routing-out/lease-expiry; scoped landed >=2100, 8 new since
2026-12-15T04:47:54Z):

1. What share landed squash-form (single-parent, exactly one commit per row)?
2. What share is squash-only versus Both (also branch-visible) at freeze age,
   by token-grep and by file-touch?
3. At what pace did the landing run (span, gaps, number of passes)?
4. What is the filed->squash lag (cohort median, range, per-batch)?
5. What deliverable kind and subject form landed, and is the wave-65
   replacement cohort itself landed in-clone?

## Method

Row sets and time fields (three tiers, never pooled):

- Tier B (hub, from this row's brief of 2026-12-15 only): emptied seats
  git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50
  (8 git landings at hub 2026-12-15T04:47:57Z-04:48:14Z, rest
  routing-out/lease-expiry; proofs PASS); at probe git claimed32 todo0
  blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42, zero-open the same
  24 seats; scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z);
  blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP
  originals) cited, not edited. Scoped-floor ladder from landed neighbours
  (tier B via siblings): >=2064 at wave-63
  (`studies/git17-verdict-cluster-timing-wave63-1214.md:5`, 2026-12-15) ->
  >=2100 here (+8 since 2026-12-15T04:47:54Z per the brief). Floors are
  stated minima, not exact counts (see Limits).
- Tier C (git, recomputed 2026-12-15T05:11:42Z at HEAD `f513fbc`):
  `git log --first-parent --format='%H %cI %aI %P %an %cn %s'` with `%cI`
  converted to UTC (stamps in this clone read `-05:00`; all times below are
  UTC), parent counts, author==committer identity+time, subjects,
  `git show --numstat` paths, `git for-each-ref` (305 refs in this worktree
  clone at freeze, 9 of them `refs/heads/burst/*`, none naming a wave-65
  cohort token), `git log --all --grep=<exact token>` and `git log --all --
  <landed file>` file-touch, both restricted to off-first-parent commits.
  The full slice after the wave-58 freeze tip `535812e`
  (2026-12-15T03:44:05Z) was measured the same run: 57 first-parent
  commits, of which 55 carry a row token and 2 are Feed commits
  (`e4d1030` 2026-12-15T04:38:49Z, `f513fbc` 2026-12-15T05:08:57Z).
- Tier D: filed time = row-token chars 2-13 read as YYMMDDHHMMSS UTC,
  cross-checked vs the subject `[fillN-cycleM]` tag and the landed file
  path.

Bands and definitions (same bands as the wave-55, wave-53 and wave-58 carriers):

- Landing pass: maximal run of first-parent commits with committer gap
  <=60 s between consecutive commits; a gap >60 s starts a new pass.
- Squash-form: single parent + exactly 1 commit per row on first-parent +
  preserved row-token subject + author==committer lander stamp
  `B4L Fleet <fleet@b4l.invalid>`. Parent count alone separates merge from
  linear history, not squash from rebase-replay (stated limit, wave-43);
  at wave-55 retained originals closed that gap by diff equality - here
  the comparator pass's retained originals (below) show the same stamp
  pattern, but for the cohort itself no original survives in-clone, so
  form rests on stamp+subject.
- Squash-visible: row token in a first-parent subject naming the seat.
  Branch-visible (token): a distinct off-main (`--all`, off first-parent)
  commit carrying the row token, or a `burst/<row>` ref in this clone at
  freeze. Branch-visible (file-touch): a distinct off-main `--all` commit
  touching the same landed file. Squash-only = squash-visible and not
  branch-visible. Both = both visible. Every Both/squash-only share is
  quoted with its method, freeze age and HEAD.
- Filed cohort: clusters of tier-D filed times from one fill batch; cohort
  lag = committer time minus tier-D filed time, in minutes.
- Deliverable kind: from `git show --numstat` paths of the landing commit.
- Subject family: `SL-GOAL study ... [fillN-cycleM] (burst agent gitNN,
  row t_...)` versus other `SL-*` forms; `(#NNN)` hash suffix counted
  separately.

Comparators (cited, not re-measured except the form/lag slice above):
wave-58 n=1, 1/1 single-parent, Both 0/1 by both searches at +89.2 min,
median lag 36.47 min, chain 302/302; wave-55 n=8, 8/8, token-Both 6/8 vs
file-touch Both 8/8 at +13.0 min, span 15 s, median lag 21.38 min, chain
189/189; wave-53 n=8, 8/8, Both 8/8 at +12.2 min, span 13 s, median lag
26.52 min.

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure (tier C, freeze 2026-12-15T05:11:42Z, HEAD `f513fbc`) | n | Rate |
|---|---|---|
| Wave-65 cohort landings (pass 2026-12-15T04:43:58Z-04:44:57Z) | 24/24 | - |
| Single-parent (squash-form) | 24/24 | 100% |
| Merge commits (parent count >1) in the cohort pass | 0/24 | 0% |
| Exactly 1 commit for the row on first-parent (24 distinct tokens) | 24/24 | 100% |
| Author == committer (identity and time, lander stamp `B4L Fleet`) | 24/24 | 100% |
| `(#NNN)` hash suffix in subject | 0/24 | 0% |
| Squash-visible (row token on first-parent) | 24/24 | 100% |
| Live `burst/<cohort token>` ref at freeze (305 refs, 9 `burst/*`) | 0/24 | 0% |
| Branch-visible, token-grep (`--all --grep=<exact token>`, off-main) | 0/24 | 0% |
| Branch-visible, file-touch (off-main commit on same file) | 0/24 | 0% |
| Both, token-grep, at +26.8 min freeze age (pass end) | 0/24 | 0% |
| Squash-only, token-grep, at +26.8 min freeze age | 24/24 | 100% |
| Both, file-touch, at +26.8 min freeze age | 0/24 | 0% |
| Squash-only, file-touch, at +26.8 min freeze age | 24/24 | 100% |
| Files in the landing commits (`--numstat`) | 1 each, 24/24 | - |
| Cycle492 replacement rows landed in-clone at freeze | 0/24 | 0 landed |

All 24 cohort commits are single-parent `SL-GOAL study ...` landings with
a unique row token, the `B4L Fleet <fleet@b4l.invalid>` author==committer
stamp, and exactly one `studies/*.md` file each (6,213 additions / 0
deletions in total). At freeze (+26.8 min from pass end, 305 refs, none for
a cohort token) no off-main original exists by either search: exact-token
grep over `--all` returns only each landing itself, and file-touch over
`--all` on each landed path returns only the landing itself on the
off-main restriction. Both readings therefore agree - squash-only in this
clone at this freeze. It does NOT prove the originals were never retained;
it proves only that none survives in this clone at +26.8 min (see Limits,
and the younger comparator below).

Whole-history form check (tier C, same freeze): first-parent history holds
2781 commits with 0 merges. `--all` holds 3357 commits with exactly 1
merge (off the landing line, unchanged since wave-58). HEAD moved 2724 ->
2781 since wave-58's freeze at `535812e` (2026-12-15T03:44:05Z): exactly
the 57 commits measured here (55 row landings + 2 Feed commits), so no
intervening commit is unaccounted. All 55 row landings are single-parent
(55/55), carry unique row tokens (55 distinct), author==committer
identity and time with the `B4L Fleet` stamp (55/55), and 0 carry a
`(#NNN)` suffix; 53/55 touch exactly 1 file (2 touch 2), and 48/55 are
`SL-GOAL study ...` subjects (7 are other `SL-*` row landings - plans -
with the same stamp). The 2 Feed commits (`e4d1030` 2026-12-15T04:38:49Z,
`f513fbc` 2026-12-15T05:08:57Z) are also single-parent with the lander
stamp but carry no row token and are excluded from the row chain, listed
here for accounting. Extending the wave-58 cited chain (302/302) by the
measured row landings gives 302 + 55 = 357/357 squash-form in the measured
slices.

Freeze-age contrast inside this slice (tier C, same freeze): the
post-filing pass of 2026-12-15T04:58:55Z-04:59:12Z (6 row landings, freeze
age +12.5 to +12.8 min) still has live originals - Both 5/6 by token-grep
and 6/6 by file-touch (off-main originals `81f4ea2`, `d5893e1`, `7404248`,
`1e875fa`, `7b32c0e`, each parented on the Feed `e4d1030`; the 6th row,
`c30206e`, has a file-touch hit on shared `docs/next_rows/*` paths but no
token hit). The preceding pass of 2026-12-15T04:29:44Z-04:30:56Z (25 row
landings, freeze age +40.8 to +42.0 min) reads Both 0/25 by token-grep and
1/25 by file-touch (the one file-touch hit is `2a16876` git21, whose
shared `docs/next_rows/G-c14-held-breakthrough-count.md` path is also
touched by the younger pass's original `7404248` - a cross-row file-touch
match, token-Both 0 for that row). So in one slice, at one freeze: Both
reads 5-6/6 at +13 min, 0/24 at +27 min, 0/25 at +41 min. Both is a
function of freeze age and path sharing, not of landing form - the form
is 100% single-parent in all three passes.

### Pace: three passes, one cohort

Under the <=60 s band the slice is five passes: 25 commits
2026-12-15T04:29:44Z-04:30:56Z (span 72 s, gaps 2-7 s), the Feed singleton
`e4d1030` at 04:38:49Z, the wave-65 cohort pass of 24 commits
2026-12-15T04:43:58Z-04:44:57Z (span 59 s, gaps 2-5 s, median gap 2 s),
the post-filing pass of 6 commits 2026-12-15T04:58:55Z-04:59:12Z (span
17 s, gaps 1-8 s), and the Feed singleton `f513fbc` at 05:08:57Z. The
cohort pass is bracketed by a 309 s gap after the Feed `e4d1030`
(04:38:49Z -> 04:43:58Z) and an 838 s gap before the post-filing pass.
The 24 cycle492 replacement rows had not landed by freeze (0 `wave65` /
0 `cycle492` subjects in first-parent history), so no wave-65 sweep of
replacements exists to pace; the pace measured is the triggering pass:
24 landings in 59 s. For scale, the brief's hub window for the last 8 of
the pass (04:47:57Z-04:48:14Z, span 17 s) is the flip-side image of the
59 s committer span compressed by the +197 s dwell - committer pace and
hub pace are different clocks and must not be pooled.

### Deliverable-kind, subject and seat share

- Deliverable kind: the cohort touches exactly 1 file per commit, 24/24
  `studies/*.md` (6,213 additions / 0 deletions) - study files, 0 code.
  Across the 55 measured row landings: 48 `studies/*.md` files, 8
  `docs/*` files, 1 `skills/*` file (57 files in 55 commits).
- Subject family: 24/24 `SL-GOAL study gitNN <slug> [fillN-cycleM]
  (burst agent gitNN, row t_...)`; 0/24 with a `(#NNN)` suffix. The slugs
  name the filings' own waves (wave58-wave63), not wave65 (the emptied-at
  batch) - see DECIDED.
- Seat share: the cohort's 24 seats are exactly the brief's zero-open 24
  (set equality, tier C vs tier B). Several are also blocked15 seats per
  the brief (git14, git16, git24 among them - cite, do not edit); their
  wave-58-wave-63 study landings in this pass are read only here. The 24
  wave-65 seats each had their previous row land in this pass - that
  landing is the tier-B premise for their emptiness at probe, and the
  tier-C record matches seat-for-seat.

### Filed -> squash lag

Tier-D filed times come from each row token (chars 2-13). Cohort lag
(committer minus filed): median 76.35 min, range 46.48-116.65 min (n=24).
Hub-referenced lag is NOT computable per row: the brief relays only the
hub window endpoints for the last 8 flips (04:47:57Z/04:48:14Z), which
match the last 8 committer instants at exactly +197 s at both ends; a
uniform +197 s bracket would put the hub-referenced cohort median at
79.6 min, stated as a bracket illustration, not a measurement. No
per-row hub-vs-git bracket beyond the endpoints is computable here.

| Cohort (pass, tier C) | n | Median lag (min) | Range (min) |
|---|---|---|---|
| 2026-12-15T04:29:44Z pass (pre-wave-65 slice) | 25 | 62.35 | 32.22-110.08 |
| **2026-12-15T04:43:58Z pass (wave-65 cohort)** | **24** | **76.35** | **46.48-116.65** |
| 2026-12-15T04:58:55Z pass (post-filing comparator) | 6 | 20.15 | 19.97-20.32 |

The cohort pass mixes five filing batches, and its lag spread is batch
age, not landing time (59 s span): cycle479 rows filed
2026-12-15T02:47:47Z-02:47:57Z lag 116.23-116.65 min; cycle481 rows filed
03:08:38Z-03:08:51Z lag 95.33-96.17 min; cycle480 git24 filed 02:57:46Z
lags 106.97 min; cycle483 rows filed 03:27:49Z-03:27:51Z lag 76.17-76.53
min; cycle484 rows filed 03:38:47Z-03:39:01Z lag 65.07-65.97 min;
cycle486 rows filed 03:57:56Z-03:58:01Z lag 46.48-46.92 min. Each batch
arrayed in the pass waited from its filing cluster to the sweep; the
landing itself took 59 s of span.

### Per-row batch table (wave-65 cohort pass, committer order)

| # | Commit | Committer (UTC, 2026-12-15) | Seat | Row token | Filed (tier D, UTC) | Lag (min) | Parents | Branch original | Files |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `68f3e75` | 04:43:58 | git3 | t_2612150338485e8d3f | 2026-12-15T03:38:48Z | 65.17 | 1 | none by either search at +27.7 min | studies/git3-seat-wave62-pace-1214.md |
| 2 | `29031a0` | 04:44:01 | git6 | t_2612150327518a50ba | 2026-12-15T03:27:51Z | 76.17 | 1 | none by either search at +27.7 min | studies/git6-claimed-to-land-cycle-time-wave61b-1214.md |
| 3 | `333dbb6` | 04:44:03 | git23 | t_261215024749956edf | 2026-12-15T02:47:49Z | 116.23 | 1 | none by either search at +27.7 min | studies/git23-verdict-wave58-ordering-1214.md |
| 4 | `8614985` | 04:44:05 | git16 | t_26121503390149ad52 | 2026-12-15T03:39:01Z | 65.07 | 1 | none by either search at +27.7 min | studies/git16-blocked-seat-recovery-wave62b-1214.md |
| 5 | `0305890` | 04:44:07 | git47 | t_261215030847b31b41 | 2026-12-15T03:08:47Z | 95.33 | 1 | none by either search at +27.7 min | studies/git47-verdict-wave60-cluster-1214.md |
| 6 | `9514807` | 04:44:10 | git44 | t_261215030842ab1e08 | 2026-12-15T03:08:42Z | 95.47 | 1 | none by either search at +27.7 min | studies/git44-seat-wave60b-pace-1214.md |
| 7 | `d28875a` | 04:44:13 | git46 | t_2612150308463c6a32 | 2026-12-15T03:08:46Z | 95.45 | 1 | none by either search at +27.7 min | studies/git46-fix-to-landed-wave60b-1214.md |
| 8 | `3a1f630` | 04:44:16 | git14 | t_261215033858dfba68 | 2026-12-15T03:38:58Z | 65.30 | 1 | none by either search at +27.7 min | studies/git14-help-escape-resolution-rate-wave62b-1214.md |
| 9 | `824b8dd` | 04:44:21 | git5 | t_2612150327498fbf0d | 2026-12-15T03:27:49Z | 76.53 | 1 | none by either search at +27.7 min | studies/git5-claimed-to-land-cycle-time-wave61-1214.md |
| 10 | `7e6a2b5` | 04:44:24 | git2 | t_26121503384747d3c4 | 2026-12-15T03:38:47Z | 65.62 | 1 | none by either search at +27.7 min | studies/git2-refill-claim-latency-wave62-1214.md |
| 11 | `4d25a69` | 04:44:27 | git18 | t_261215035758d3373c | 2026-12-15T03:57:58Z | 46.48 | 1 | none by either search at +27.7 min | studies/git18-seat-claim-age-distribution-wave63-1214.md |
| 12 | `c414a2f` | 04:44:30 | git26 | t_26121502475283a997 | 2026-12-15T02:47:52Z | 116.63 | 1 | none by either search at +27.7 min | studies/git26-squash-share-wave58-1214.md |
| 13 | `4603e5c` | 04:44:32 | git45 | t_261215030844124889 | 2026-12-15T03:08:44Z | 95.80 | 1 | none by either search at +27.7 min | studies/git45-seat-wave60c-pace-1214.md |
| 14 | `238da3b` | 04:44:34 | git50 | t_2612150308515f91fc | 2026-12-15T03:08:51Z | 95.72 | 1 | none by either search at +27.7 min | studies/git50-fix-to-landed-wave60c-1214.md |
| 15 | `0ce167a` | 04:44:36 | git30 | t_261215024757fa3e2b | 2026-12-15T02:47:57Z | 116.65 | 1 | none by either search at +27.7 min | studies/git30-fix-landed-recovery-wave58-1214.md |
| 16 | `2610a9e` | 04:44:38 | git20 | t_2612150358011d3f5c | 2026-12-15T03:58:01Z | 46.62 | 1 | none by either search at +27.7 min | studies/git20-pulse-release-outcomes-wave63-1214.md |
| 17 | `806bdc7` | 04:44:40 | git13 | t_26121503385665da88 | 2026-12-15T03:38:56Z | 65.73 | 1 | none by either search at +27.7 min | studies/git13-blocked-seat-recovery-wave62-1214.md |
| 18 | `9bc9d2f` | 04:44:42 | git49 | t_26121503084989e397 | 2026-12-15T03:08:49Z | 95.88 | 1 | none by either search at +27.7 min | studies/git49-verdict-wave60-cluster-b-1214.md |
| 19 | `7cf8044` | 04:44:44 | git24 | t_261215025746462ff2 | 2026-12-15T02:57:46Z | 106.97 | 1 | none by either search at +27.7 min | studies/git24-ready-to-land-speed-wave59-1214.md |
| 20 | `d67c860` | 04:44:46 | git11 | t_26121503385379d4ae | 2026-12-15T03:38:53Z | 65.88 | 1 | none by either search at +27.7 min | studies/git11-claimed-to-land-cycle-time-wave62-1214.md |
| 21 | `6c8924f` | 04:44:48 | git41 | t_2612150308386c9d3d | 2026-12-15T03:08:38Z | 96.17 | 1 | none by either search at +27.7 min | studies/git41-seat-wave60-pace-1214.md |
| 22 | `aab4168` | 04:44:51 | git17 | t_261215035756b4514a | 2026-12-15T03:57:56Z | 46.92 | 1 | none by either search at +27.7 min | studies/git17-verdict-cluster-timing-wave63-1214.md |
| 23 | `e3ac96b` | 04:44:53 | git12 | t_261215033855bd7c6c | 2026-12-15T03:38:55Z | 65.97 | 1 | none by either search at +27.7 min | studies/git12-claimed-to-land-cycle-time-wave62b-1214.md |
| 24 | `ba43b44` | 04:44:57 | git15 | t_2612150339003d1a63 | 2026-12-15T03:39:00Z | 65.95 | 1 | none by either search at +27.7 min | studies/git15-seat-claim-age-distribution-wave62-1214.md |

Parent chain: the pass opens on the Feed `e4d1030` (2026-12-15T04:38:49Z)
and its tip `ba43b44` is followed 838 s later by the post-filing pass
head `c30206e` (2026-12-15T04:58:55Z). Gaps 309 s / 838 s are
between-pass gaps, outside the <=60 s band.

## Findings

1. Squash-form is total on the wave-65 cohort (tier C): 24/24
   single-parent, 1 commit per row, author==committer stamp, 0 merges -
   and total on the whole measured slice after wave-58's tip (55/55 row
   landings single-parent with the lander stamp; 0 merges in 2781
   first-parent commits at HEAD `f513fbc`). Cumulative measured slices
   now 357/357.
2. The cohort is identifiable three ways that agree: seat-set equality
   24/24 with the brief's emptied list, hub-window endpoints at exactly
   +197 s over the pass's last 8 committer instants, and the brief's
   "8 new since 2026-12-15T04:47:54Z" bracketing those 8 flips. A
   slug-counted study would report n=0 (`wave65`/`cycle492` subjects = 0);
   seat+interval counting gives the measured n=24.
3. Both share is 0/24 by BOTH searches at +26.8 min (token-grep and
   file-touch agree; 0 live cohort `burst/<row>` refs among 305 refs).
   Inside the same slice at the same freeze, the younger post-filing pass
   reads Both 5/6 token / 6/6 file at +12.5 min and the older preceding
   pass reads 0/25 token / 1/25 file at +40.8 min. "No original survives
   in this clone at freeze" is therefore a freeze-age statement; wave-55's
   numstat-equality proof shape (originals live at +13 min) is reproduced,
   but for the cohort itself that closure is unavailable at +26.8 min.
4. Pace is one 59 s sweep (median gap 2 s, max 5 s), bracketed by 309 s /
   838 s between-pass gaps. The brief's 17 s hub span for the last 8 flips
   is a different clock (flip dwell +197 s) from the 59 s committer span;
   quoting either pace without naming its clock misstates the other by
   minutes.
5. Filed->squash lag median 76.35 min (range 46.48-116.65) is batch queue
   age: the five filing batches arrayed into the pass lag 46.5 / 65 /
   76 / 95 / 116 min by filing time, while the pass itself spanned 59 s.
   A pooled median without batch breakdown would attribute sweep wait to
   landing speed.
6. Every landing in the slice keeps the preserved-token subject form with
   the lander stamp and no `(#NNN)` suffix (55/55 row landings); the
   cohort is 24 one-file study deliverables (6,213/0). File-touch Both on
   shared long-lived paths (`docs/next_rows/*`) cross-matches other rows'
   originals (1/25 in the preceding pass, 6/6 in the younger pass) - for
   shared paths the token search is the deciding search.

## Ranked recipe (deciding numbers; winner first = do first)

1. **Define the wave cohort by seat-set equality + the brief's hub window,
   never by the wave slug in subjects.** Deciding numbers: cohort seats =
   brief's 24 emptied seats 24/24 (tier C pass 2026-12-15T04:43:58Z-
   04:44:57Z vs tier B list); `wave65`/`cycle492` subject hits = 0 at HEAD
   `f513fbc` (2026-12-15T05:08:57Z); hub window endpoints match the pass's
   last 8 committer instants at exactly +197 s at both ends (04:44:40Z ->
   04:47:57Z, 04:44:57Z -> 04:48:14Z). Slug-counting gives n=0;
   seat+window counting gives the measured n=24.
2. **Land waves as one single-parent squash pass per row.** Deciding
   numbers: wave-65 cohort 24/24, slice after wave-58's tip 55/55, cited
   chain at wave-58 302/302 extended here to 357/357, and 0 merges in
   2781 first-parent commits at HEAD `f513fbc` (2026-12-15T05:08:57Z).
   Keep the lander stamp and row-token subject; never introduce a merge
   landing.
3. **Quote any squash-only/Both share only with freeze age + HEAD + clone
   ref state AND search method - and never compare Both across freeze
   ages.** Deciding numbers, one slice one freeze (2026-12-15T05:11:42Z):
   post-filing pass Both 5/6 token / 6/6 file at +12.5 min; wave-65 cohort
   Both 0/24 by both searches at +26.8 min; preceding pass Both 0/25 token
   / 1/25 file at +40.8 min. Squash-only may only be claimed for the stated
   clone at the stated freeze; "original never existed" needs a search
   nearer landing than +26.8 min, and a +13 min reading (wave-55: 6/8 vs
   8/8) is the last age at which originals were still readable here.
4. **On shared long-lived paths, decide Both by token-grep, not file-touch.**
   Deciding numbers: preceding pass file-touch Both 1/25 vs token Both
   0/25 - the single file hit (`2a16876`) is the younger pass's original
   `7404248` touching the same `docs/next_rows/G-c14-*.md` path; younger
   pass file 6/6 vs token 5/6 for the same reason. Cohort study paths are
   unique per row, so both searches agree 0/24 there - agreement is a
   property of path uniqueness, not of the form.
5. **Report the replacement cohort's landed count separately from the
   triggering pass.** Deciding numbers: triggering pass 24/24 squash-form;
   cycle492 replacements landed in-clone 0/24 at freeze (0 `cycle492`
   subjects). A wave filed on emptied seats has shape "24 trigger + 24
   pending" - quoting 24/48 or 0% squash-form for the pending rows would
   fabricate a denominator.
6. **Split passes only on a >60 s committer gap; report committer pace and
   hub pace on their own clocks.** Deciding numbers: cohort span 59 s
   (median gap 2 s, max 5 s), gaps 309 s before / 838 s after; hub span
   for the last 8 flips 17 s at +197 s dwell. Report pass count, per-pass
   n, span and clock every wave.
7. **Report filed->squash lag by filing batch, with the hub bracket at
   endpoints only, never pooled alone.** Deciding numbers: cohort median
   76.35 min, range 46.48-116.65; batch medians 46.5 (cycle486) to 116.5
   (cycle479) min on 2026-12-15. Speed claims must name the batch (tier D)
   and whether the instant is committer or hub.
8. **Account every intervening commit; exclude Feed commits from the row
   chain by name.** Deciding numbers: 2724 -> 2781 first-parent commits
   since wave-58's freeze = 55 row landings + 2 Feeds (`e4d1030`
   2026-12-15T04:38:49Z, `f513fbc` 2026-12-15T05:08:57Z), both Feeds
   single-parent with the lander stamp but no row token. Counting `--all`
   hits or refs as landings would double-count; dropping Feeds silently
   would break the arithmetic.

## Limits and unscanned scope

- Hub per-row LANDED/flip instants are NIC (not in this clone) except the
  brief's hub window endpoints for the last 8 flips
  (2026-12-15T04:47:57Z-04:48:14Z, tier B). The +197 s endpoint match is a
  two-point bracket, not a per-row hub measurement set; the illustrative
  hub-referenced median (79.6 min) assumes a uniform offset the evidence
  does not carry per row, and no finding rests on it.
- Squash-form is inferred from tier-C form (single parent, 1 commit/row,
  author==committer stamp, preserved subject). Parent count alone cannot
  separate squash from rebase-replay of a one-commit branch; at wave-55
  retained originals closed most of that gap (8/8 numstat-identical), and
  in this slice the younger pass's 5 retained originals confirm the same
  stamp pattern - but for the cohort itself no original survives in-clone
  by either search at +26.8 min, so that closure is unavailable and the
  inference rests on form+stamp (55/55 with the identical stamp in the
  slice).
- Branch-visible is measured only in this worktree clone at freeze
  2026-12-15T05:11:42Z (305 refs). Remote refs, other clones, and
  originals garbage-collected before freeze are unscanned; the Both 0/24
  reading cannot distinguish "never retained" from "retained then
  collected" - and the slice's own age gradient (Both 5-6/6 at +12.5 min,
  0/24 at +26.8 min) shows collection, not form, is what changed.
- File-touch on shared paths (`docs/next_rows/*`, `skills/*`) can match
  other rows' originals and ancestors' touches; this study restricts
  file-touch to off-first-parent commits and still reports the token
  search as deciding there (Finding 6). Cohort paths are unique study
  files, so the restriction does not move the cohort reading.
- Scoped landed floors (>=2064 wave-63, >=2100 wave-65) are stated minima
  from sibling briefs, not exact counts; the +8 step into wave-65 is the
  brief's own statement ("8 new since 2026-12-15T04:47:54Z") and matches
  the tier-C last-8 flip bracket, but floor deltas elsewhere are not
  reconciled here and no finding rests on them beyond the bracketing in
  Method.
- Tier-D filed times are decoded from row tokens (chars 2-13), not
  observed hub events; they are cross-checked against subject
  `[fillN-cycleM]` tags and landed file paths, but a systematic
  token-parse offset would shift all lags together. Batch clusters
  (five distinct filing batches in the cohort pass) corroborate the
  decode for the lag spread.
- Unscanned: the 23 sibling cycle492 studies (git2,3,5,6,11,12,13,14,15,
  16,17,18,20,23,24,30,41,44,45,46,47,49,50) are in flight on other seats
  and absent from `studies/` at filing (0 `*wave65*` files before this
  one, measured 2026-12-15), cited gap-only; their facets are not priced
  here. The post-filing pass's own wave (SL-PLAN round 56) has no facet
  in this study beyond comparator form/Both. Blocked15 rows are cited
  from the brief, not edited or re-derived; cohort members who are also
  blocked15 seats are read only.

## Sources (dated; reference date 2026-12-15)

- 2026-12-15 - this row's brief (tier B): 24 seats emptied at probe
  (git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50;
  8 git landings at hub 2026-12-15T04:47:57Z-04:48:14Z, rest
  routing-out/lease-expiry, proofs PASS); probe git claimed32 todo0
  blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42; scoped landed
  >=2100 (8 new since 2026-12-15T04:47:54Z); blocked15 rows / 14 seats
  cited, not edited; row `t_261215045846f1b621`.
- 2026-12-15T04:43:58Z-04:44:57Z - wave-65 cohort pass, tier C (24
  commits `68f3e75`..`ba43b44`, all single-parent `SL-GOAL study`
  subjects, 1 `studies/*.md` file each, 6,213/0; seats exactly the
  brief's 24).
- 2026-12-15T04:47:57Z-04:48:14Z - brief hub window (tier B) for the
  pass's last 8 flips; endpoints exactly +197 s over committer instants
  04:44:40Z/04:44:57Z (tier C), measured this run.
- 2026-12-15T04:38:49Z and 2026-12-15T05:08:57Z - intervening Feed
  commits `e4d1030` and `f513fbc` (single-parent, no row token, excluded
  from the row chain), tier C.
- 2026-12-15T04:29:44Z-04:30:56Z and 2026-12-15T04:58:55Z-04:59:12Z - the
  neighbouring passes measured this run (n=25, median lag 62.35 min /
  n=6 post-filing, median lag 20.15 min), tier C.
- 2026-12-15T05:11:42Z - measurement freeze (cohort age +26.8 min; 305
  refs, 9 `burst/*`, 0 for a cohort token; branch-visible 0/24 by
  exact-token grep and by file-touch over `--all`, off-main only;
  younger pass Both 5/6 token / 6/6 file at +12.5 min).
- 2026-12-15 - wave-58 carrier `studies/git26-squash-share-wave58-1214.md`
  (interval n=1, 1/1 single-parent, Both 0/1 by both searches at +89.2
  min, span 0 s, median lag 36.47 min, chain 302/302 at HEAD `535812e`
  2026-12-15T03:44:05Z) - cited, not re-measured except the slice after
  its tip.
- 2026-12-15 - wave-55 carrier `studies/git26-squash-share-wave55-1214.md`
  (n=8, 8/8 single-parent, token-Both 6/8 vs file-touch Both 8/8 at
  +13.0 min, span 15 s, median lag 21.38 min, chain 189/189) - cited for
  the young-freeze Both shape.
- 2026-12-15 - wave-60/wave-62 hub-vs-git offsets and scoped floors
  >=2034 / >=2058 / >=2064, `studies/git41-seat-wave60-pace-1214.md:5`,
  `studies/git3-seat-wave62-pace-1214.md:5`,
  `studies/git17-verdict-cluster-timing-wave63-1214.md:5` - cited, not
  re-derived.
- 2026-12-15 - `tools/study_freshness_check.py` present in this clone
  (`tools/` holds no `test_study_door.py`, measured 2026-12-15) - the
  freshness gate substituted for the absent study door.

## CHECK

`test -f studies/git26-squash-share-wave65-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave65-1214.md) -ge 5 && python3 -m pytest -q`

## CHECK output (measured, not claimed)

Checker sub-agent ran the CHECK command on 2026-12-15 (date-grep 92,
pytest `5727 passed, 4 skipped, 409 xfailed, 1 warning in 121.42s`, exit
0), and the builder re-ran the full CHECK on the final text the same day:
date-grep count 94 (>=5), freshness `study_freshness_check.py --today
2026-12-15` exit 0 (`dated=16 oldest=2026-12-15`), `git status --porcelain`
showed the new study file plus one pre-existing harness `opencode.json`
modification not part of this row, exit code 0, pytest last line
`5727 passed, 4 skipped, 409 xfailed in 103.45s`. Tier-C spot-checks by the
checker matched (first-parent 2781 commits / 0 merges at `f513fbc`; cohort
`68f3e75..ba43b44` 24/24 single-parent with the brief's 24 seats; all 24
cohort tokens exactly 1 `--all` hit, the landing itself; slice after
`535812e` = 57 = 55 row landings + 2 Feeds, chain 302+55=357; tail-8 hub
endpoints exactly +197 s at both ends).

## FILES

- `studies/git26-squash-share-wave65-1214.md` (new, only changed file)
