# SL-GOAL study: git26 squash-share-wave58 - squash/share on the wave-58 interval (fill7 cycle479): the interval holds exactly 1 row landing, 1/1 single-parent squash-form, Both 0/1 by both searches at +89.2 min; chain extended to 302/302

Reference date: 2026-12-15. Freeze HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9`
(committer 2026-12-15T03:44:05Z, the wave-60 second-sweep tip). Measurement
freeze: 2026-12-15T04:12:59Z, i.e. +89.2 min after the wave-58-interval
landing. Row: `t_26121502475283a997` (seat git26, cycle479, filed
2026-12-15T02:47:52Z from the row token). This file is the only changed
file of the row.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- ASKS: one question - on the wave-58 cohort, what share landed as
  squash-form (single-parent, one commit per row), what share is also
  branch-visible (Both) versus squash-only at a stated freeze age, what
  pace did the landing run at, and what filed->squash lag does it show?
  Answer with dated evidence and a ranked rule the lander can apply.
- BEST: the prior git26 squash-share carriers at wave-55
  (`studies/git26-squash-share-wave55-1214.md`), wave-53, wave-50, wave-43,
  wave-37, wave-27, wave-20, wave-7 and the wave-1 test
  (`tests/test_git28_lander_squash_share_1214.py`). Wave-55 is the template:
  n=8, 8/8 single-parent, token-Both 6/8 vs file-touch Both 8/8 at +13.0 min
  freeze, 15 s span, median filed->squash lag 21.38 min, cited chain
  extended to 189/189.
- DATA: tier B = this row's brief only (hub facts: 7 seats emptied by
  routing-out/lease-expiry with no git landing since BASE - git22,23,25,26,
  28,29,30; probe git claimed42 todo1 blocked15, doubles
  git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git22,23,25,26,28,
  29,30; scoped landed >=2009, 1 new since 2026-12-15T02:37:43Z: git24
  2026-12-15T02:45:49Z, seat still covered; blocked15 rows / 14 seats cited,
  not edited). Tier C = git in this clone, recomputed this run
  (`git log --first-parent`, committer `%cI`, parent lists,
  author/committer identity, subjects, `git show --numstat`,
  `git for-each-ref`, `git log --all --grep=<row token>` and `--all`
  file-touch on the landed file). Tier D = filed times decoded from
  row-token chars 2-13 (YYMMDDHHMMSS, UTC), cross-checked against
  `[fillN-cycleM]` subject tags. Hub per-row instants are not in the clone
  (NIC) beyond the one git24 instant the brief names.
- PLAN: (1) seat/interval-match the brief seats and the scoped-probe
  interval to first-parent commits; (2) measure mechanism (parent count,
  commits per row, identity stamp, subject form, branch-original search by
  token-grep and by file-touch); (3) cross squash-visible /
  branch-visible / squash-only / Both by both searches at the freeze age
  above; (4) pass pace (span, gaps, >60 s split band); (5) filed->squash
  lag for the interval landing, with the surrounding passes as comparators
  and the hub-vs-git bracket; (6) ranked recipe; (7) limits.
- DONE-10/10: file exists with question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe, limits/unscanned
  scope; >=5 dated citations; `git status` shows only this file (plus the
  pre-existing harness `opencode.json` modification, not this row);
  full `python3 -m pytest -q` passes.

Note on form: `tools/test_study_door.py` does not exist in this clone
(measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so
no study-door pass is claimed; the embedded STUDY note above, the brief
CHECK, and the freshness tool are the substitute, as in prior carriers.

DECIDED (H05): the wave-58 cohort is defined by the brief's interval, not
by a `wave58` slug, because no commit subject and no study file in this
clone carries `wave58` or `cycle479` (0 hits, measured 2026-12-15). Wave-58
is the fill7-cycle479 replacement batch itself: the 7 seats above were
emptied with no git landing since BASE and read zero-open at probe. The
landings that triggered the filing are therefore the row landings in the
interval since the previous scoped probe 2026-12-15T02:37:43Z named in the
brief: exactly one, git24 at hub 2026-12-15T02:45:49Z (tier B), commit
`00e5b8f` at committer 2026-12-15T02:43:45Z (tier C). That singleton is the
primary wave-58 cohort (n=1). The 7 cycle479 replacement rows are the
secondary cohort: 0/7 landed in this clone at freeze (their squash share
is undefined, reported as 0 landed, never as 0% squash-form). The
singleton's own subject carries the older slug `ready-to-land-speed-
wave55 [fill8-cycle475]` - counting by subject slug would wrongly give
n=0 for wave-58; counting by brief interval gives the measured n=1.

DECIDED (gap definition): branch-visible is searched two ways, as at
wave-55: token-grep (`--all --grep=<row token>`, an off-main commit
carrying the token, or a `burst/<row>` ref) and file-touch (`--all`
commits touching the landed file). Both rates are reported side by side
with freeze age + HEAD, never pooled. Here both searches agree.

GAP-ONLY vs PRIOR FILLS: wave-55 measured the 8-commit pass of
2026-12-15T01:58:45Z-01:59:00Z plus a 1-commit comparator and extended the
cited chain to 189/189. Wave-60 carriers state that waves 58/59 have no
facet in this clone (`studies/git13-blocked-seat-recovery-wave60-1214.md:14`,
2026-12-15) and are absent, never read as 0%. This study measures the
distinct interval after wave-55's tip that no squash carrier has priced:
the 115 first-parent commits from 2026-12-15T02:14:38Z to
2026-12-15T03:44:05Z, with the wave-58 singleton as cohort and the other
passes as form/lag comparators only (their facets - wave56, wave57,
wave60 - are owned by landed sibling studies, cited below, not duplicated).

## Question

On the wave-58 cohort (the fill7-cycle479 batch: seats git22,23,25,26,28,
29,30 emptied with no git landing since BASE, zero-open at probe; triggered
by the sole row landing since the 2026-12-15T02:37:43Z scoped probe -
git24 at hub 2026-12-15T02:45:49Z):

1. What share landed squash-form (single-parent, exactly one commit per row)?
2. What share is squash-only versus Both (also branch-visible) at freeze age,
   by token-grep and by file-touch?
3. At what pace did the landing run (span, gaps, number of passes)?
4. What is the filed->squash lag (the interval landing's lag, comparator
   pass medians, and the hub-vs-git bracket)?
5. What deliverable kind and subject form landed, and is the wave-58
   replacement cohort itself landed in-clone?

## Method

Row sets and time fields (three tiers, never pooled):

- Tier B (hub, from this row's brief of 2026-12-15 only): emptied seats
  git22,23,25,26,28,29,30 with no git landing since BASE (limit100-verified);
  at probe git claimed42 todo1 blocked15, doubles
  git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git22,23,25,26,28,
  29,30; scoped landed >=2009 (1 new since 2026-12-15T02:37:43Z: git24
  2026-12-15T02:45:49Z, seat still covered); blocked15 rows / 14 seats
  (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) cited, not
  edited. Scoped-floor ladder from landed neighbours (tier B via siblings):
  >=2008 at wave-57 (`studies/git33-fix-landed-recovery-wave57-1214.md:477`,
  2026-12-15) -> >=2009 here (+1, the git24 singleton) -> >=2034 at wave-60
  (`studies/git10-help-escape-resolution-rate-wave60-1214.md:4`, 2026-12-15).
  Floors are stated minima, not exact counts (see Limits).
- Tier C (git, recomputed 2026-12-15T04:12:59Z at HEAD `535812e`):
  `git log --first-parent --format='%H %cI %aI %P %an %cn %s'`, parent
  counts, author==committer identity+time, subjects, `git show --numstat`
  paths, `git for-each-ref` (280 refs in this worktree clone at freeze, 9
  of them `refs/heads/burst/*`, none for the singleton's row token),
  `git log --all --grep=t_261215020717ef3f15` (exact token), and
  `git log --all -- <landed file>` file-touch. The full slice after the
  wave-55 freeze tip `871754b` (2026-12-15T01:59:00Z) was measured the same
  run: 115 commits, of which 113 carry a row token and 2 are Feed commits
  (`59f18ce` 2026-12-15T02:39:30Z, `4379a4c` 2026-12-15T03:09:05Z).
- Tier D: filed time = row-token chars 2-13 read as YYMMDDHHMMSS UTC,
  cross-checked vs the subject `[fillN-cycleM]` tag and the landed file
  path.

Bands and definitions (same bands as the wave-55 and wave-53 carriers):

- Landing pass: maximal run of first-parent commits with committer gap
  <=60 s between consecutive commits; a gap >60 s starts a new pass.
- Squash-form: single parent + exactly 1 commit per row on first-parent +
  preserved row-token subject + author==committer lander stamp
  `B4L Fleet <fleet@b4l.invalid>`. Parent count alone separates merge from
  linear history, not squash from rebase-replay (stated limit, wave-43);
  at wave-55 retained originals closed that gap by diff equality - here no
  original survives in-clone (see Results), so form rests on stamp+subject.
- Squash-visible: row token in a first-parent subject naming the seat.
  Branch-visible (token): a distinct non-main (`--all`, off first-parent)
  commit carrying the row token, or a `burst/<row>` ref in this clone at
  freeze. Branch-visible (file-touch): a distinct non-main `--all` commit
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
wave-55 n=8, 8/8 single-parent, token-Both 6/8 vs file-touch Both 8/8 at
+13.0 min, span 15 s, median filed->squash lag 21.38 min, chain 189/189;
wave-53 n=8, 8/8, Both 8/8 at +12.2 min, span 13 s, median lag 26.52 min;
wave-50 n=10, 10/10, Both 0/10 at +26.4 min, span 19 s, median lag 91.42 min.

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure (tier C, freeze 2026-12-15T04:12:59Z, HEAD `535812e`) | n | Rate |
|---|---|---|
| Wave-58-interval landings (scoped probe 02:37:43Z -> filing 02:47:52Z) | 1/1 | - |
| Single-parent (squash-form), the singleton `00e5b8f` | 1/1 | 100% |
| Merge commits (parent count >1) in the interval pass | 0/1 | 0% |
| Exactly 1 commit for the row on first-parent | 1/1 | 100% |
| Author == committer (identity and time, lander stamp `B4L Fleet`) | 1/1 | 100% |
| `(#NNN)` hash suffix in subject | 0/1 | 0% |
| Squash-visible (row token on first-parent) | 1/1 | 100% |
| Live `burst/<row>` ref at freeze | 0/1 | 0% |
| Branch-visible, token-grep (`--all --grep=<exact token>`) | 0/1 | 0% |
| Branch-visible, file-touch (off-main commit on same file) | 0/1 | 0% |
| Both, token-grep, at +89.2 min freeze age | 0/1 | 0% |
| Squash-only, token-grep, at +89.2 min freeze age | 1/1 | 100% |
| Both, file-touch, at +89.2 min freeze age | 0/1 | 0% |
| Squash-only, file-touch, at +89.2 min freeze age | 1/1 | 100% |
| Files in the landing commit (`--numstat`: 410 additions / 0 deletions) | 1, 1/1 | - |
| Cycle479 replacement rows landed in-clone at freeze | 0/7 | 0 landed |

The singleton is `00e5b8f1575873acd3c127e7ba71c235b68ae267`, parent
`59f18ce4d019741d3f04b9db8461778860393e6f` (the Feed commit of
2026-12-15T02:39:30Z), committer 2026-12-15T02:43:45Z, subject
`SL-GOAL study git24 ready-to-land-speed-wave55 [fill8-cycle475]
(burst agent git24, row t_261215020717ef3f15)`, touching exactly
`studies/git24-ready-to-land-speed-wave55-1214.md` (410/0). It is the last
of its 8-row filing batch to land: the other 7 `[fill8-cycle475]` rows
landed in the preceding 25-commit pass of 2026-12-15T02:29:14Z-02:31:25Z
(tier C, this run). At freeze (+89.2 min, 280 refs, 9 `burst/*` starter
refs, none for this token) no off-main original exists by either search:
exact-token grep over `--all` returns only the landing itself, and
file-touch over `--all` on the landed path returns only the landing
itself. Both readings therefore agree - a genuine squash-only reading in
this clone at this freeze, the same shape as wave-55's intervening
comparator `0497e03` (Both 0/1 by both searches at +28.3 min). It does
NOT prove the original was never retained; it proves only that none
survives in this clone at +89.2 min (see Limits).

Whole-history form check (tier C, same freeze): first-parent history holds
2724 commits with 0 merges. `--all` holds 3274 commits with exactly 1
merge (off the landing line). HEAD moved 2609 -> 2724 since wave-55's
freeze at `871754b` (2026-12-15T01:59:00Z): exactly the 115 commits
measured here (113 row landings + 2 Feed commits), so no intervening
commit is unaccounted. All 113 row landings are single-parent (113/113),
carry unique row tokens (113 distinct), author==committer identity and
time with the `B4L Fleet <fleet@b4l.invalid>` stamp (113/113), and 0 carry
a `(#NNN)` suffix; 110/113 touch exactly 1 file (3 touch 2), and 99/113
subjects are `SL-GOAL study ...` (14 are other `SL-*` row landings -
plans and checks - with the same stamp). The 2 Feed commits
(`59f18ce`, `4379a4c`) are also single-parent with the lander stamp but
carry no row token and are excluded from the row chain, listed here for
accounting. Extending the wave-55 cited chain (189/189) by the measured
row landings gives 189 + 113 = 302/302 squash-form in the measured slices.

### Pace: a singleton pass between two >60 s gaps

The wave-58 interval is one landing pass of itself under the <=60 s band:
span 0 s at 2026-12-15T02:43:45Z (n=1, no within-pass gaps). Its neighbours
in committer time: the preceding 25-commit pass ends 2026-12-15T02:31:25Z
(gap 485 s to the Feed `59f18ce` at 02:39:30Z, then 255 s to the
singleton), and the following 25-commit pass starts 2026-12-15T02:58:55Z
(gap 910 s). In the scoped-probe interval itself: probe
2026-12-15T02:37:43Z -> Feed 02:39:30Z (107 s) -> singleton 02:43:45Z
(255 s) -> this row filed 02:47:52Z (247 s). The 7 cycle479 replacement
rows had not landed by freeze (0 `cycle479` / 0 `wave58` subjects in
first-parent history at HEAD), so no wave-58 sweep exists to pace; the
pace of the triggering landing is n=1 in 0 s, bracketed by 255 s / 910 s
between-pass gaps. For scale, the surrounding measured passes ran sweeps
of 53 s (n=25, 2026-12-15T02:14:38Z-02:15:31Z), 131 s (n=25,
2026-12-15T02:29:14Z-02:31:25Z), 57 s (n=25, 2026-12-15T02:58:55Z-
02:59:52Z), 27 s (n=15, 2026-12-15T03:13:53Z-03:14:20Z), 71 s (n=15,
2026-12-15T03:28:55Z-03:30:06Z) and 13 s (n=7, 2026-12-15T03:43:52Z-
03:44:05Z), median gaps 2-4.5 s, max within-pass gap 40 s - none
approaches the 60 s split band except by pass separation.

### Deliverable-kind, subject and seat share

- Deliverable kind: the singleton touches exactly 1 file,
  `studies/git24-ready-to-land-speed-wave55-1214.md` (410 additions /
  0 deletions) - a study file, 0 code. Across the 113 measured row
  landings: 99 `studies/*.md` files, 9 `skills/*`, 8 `docs/*` (116 files
  in 113 commits).
- Subject family: 1/1 `SL-GOAL study git24 <slug> [fill8-cycle475]
  (burst agent git24, row t_...)`; 0/1 with a `(#NNN)` suffix. The slug
  names wave55 (its filing batch), not wave58 (the interval) - see DECIDED.
- Seat share: the singleton's seat is git24, which the brief lists among
  the blocked15 rows / 14 seats (cite, do not edit) and marks "seat still
  covered" at probe; its landing is read only here. The 7 wave-58 seats
  (git22,23,25,26,28,29,30) each had no landing in the interval - that
  emptiness is the brief's tier-B premise (limit100-verified) and matches
  the tier-C record (no first-parent commit naming those seats between
  the scoped probe 2026-12-15T02:37:43Z and this row's filing
  2026-12-15T02:47:52Z except the git24 singleton).

### Filed -> squash lag

Tier-D filed time for the singleton: 2026-12-15T02:07:17Z (row token
`t_261215020717ef3f15`, chars 2-13). Committer lag: 36.47 min (committer
2026-12-15T02:43:45Z minus filed; author time equals committer time).
Hub bracket: the tier-B hub landed instant for git24, 2026-12-15T02:45:49Z,
minus the tier-C committer instant 2026-12-15T02:43:45Z gives +124 s, so
the hub-referenced lag is 36.47 min + 2.07 min = 38.53 min. Per-row hub
instants for any other row are NIC; only this one bracket is computable.

| Cohort (pass, tier C) | n | Median lag (min) | Range (min) |
|---|---|---|---|
| 2026-12-15T02:14:38Z pass (pre-wave56 interval) | 25 | 62.90 | 52.57-182.45 |
| 2026-12-15T02:29:14Z pass (wave-57 interval) | 25 | 77.60 | 23.82-217.58 |
| **2026-12-15T02:43:45Z singleton (wave-58 interval)** | **1** | **36.47** | **36.47** |
| 2026-12-15T02:58:55Z pass (wave-60 interval) | 25 | 30.90 | 19.28-32.02 |
| 2026-12-15T03:13:53Z pass | 15 | 46.13 | 36.20-46.38 |
| 2026-12-15T03:28:55Z pass (wave-60 filings) | 15 | 21.10 | 19.90-21.80 |
| 2026-12-15T03:43:52Z pass (wave-60 filings) | 7 | 35.45 | 35.27-35.57 |

Wave-58 has n=1, so its "median" is the single lag; the comparator passes
show why a pooled lag would mislead: pass medians span 21.10-77.60 min
with wide within-pass ranges in the mixed-batch passes (52.57-217.58 min)
and tight ranges in single-batch passes (19.90-21.80 min). The singleton
lagged 36.47 min because it landed alone, 12 min after its 7 batch-mates
in the preceding pass - filing/queue time, not landing time (0 s span).

### Per-row batch table (wave-58 interval, committer order)

| # | Commit | Committer (UTC, 2026-12-15) | Seat | Row token | Filed (tier D, UTC) | Lag (min) | Parents | Branch original | Files |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `59f18ce` | 02:39:30 | (Feed) | - | - | - | 1 | n/a (non-row) | feed commit |
| 2 | `00e5b8f` | 02:43:45 | git24 | t_261215020717ef3f15 | 2026-12-15T02:07:17Z | 36.47 | 1 | none by either search at +89.2 min | studies/git24-ready-to-land-speed-wave55-1214.md |

Parent chain: the singleton sits directly on the Feed `59f18ce`
(2026-12-15T02:39:30Z), which sits on the preceding pass tip `64c3f6b`
(2026-12-15T02:31:25Z). Gaps 485 s / 255 s / 910 s are between-pass gaps,
outside the <=60 s band.

## Findings

1. Squash-form is total on the wave-58 interval (tier C): 1/1
   single-parent, 1 commit for the row, author==committer stamp, 0 merges -
   and total on the whole measured slice after wave-55's tip (113/113 row
   landings single-parent with the lander stamp; 0 merges in 2724
   first-parent commits at HEAD `535812e`). Cumulative measured slices
   now 302/302.
2. The wave-58 cohort is a singleton, and that is the measurement: between
   the scoped probes 2026-12-15T02:37:43Z (>=2008) and this filing
   (>=2009) exactly one row landed - git24 `00e5b8f`. Wave-58 has no pass,
   no `wave58`/`cycle479` subject, and no landed replacement rows (0/7) in
   this clone. A slug-counted study would report n=0 and miss the only
   landing that defines the wave.
3. Both share is 0/1 by BOTH searches at +89.2 min (token-grep and
   file-touch agree; 0 live `burst/<row>` refs among 280 refs at freeze).
   Unlike wave-55 (token 6/8 vs file 8/8 at +13.0 min), no search-method
   gap exists here - but at +89.2 min a collected original is
   indistinguishable from a never-retained one, so "no original survives
   in this clone at freeze" is the strongest claim the evidence carries.
4. Pace is a single instant, not a sweep: span 0 s, bracketed by 255 s
   (Feed -> singleton) and 910 s (singleton -> next pass) between-pass
   gaps. The surrounding passes are ordinary sweeps (13-131 s spans,
   median gaps 2-4.5 s); a fill wave can still arrive as one landing.
5. Filed->squash lag for the singleton is 36.47 min (committer) / 38.53 min
   (hub-referenced, +124 s bracket) - the tail of its filing batch: its 7
   `[fill8-cycle475]` batch-mates landed 12 min earlier in a 25-commit
   pass whose median lag was 77.60 min. Lag is batch queue time; the
   landing itself took 0 s of span.
6. Every landing in the slice keeps the preserved-token subject form with
   the lander stamp and no `(#NNN)` suffix (113/113 row landings); the
   singleton is a one-file study deliverable (410/0). With no surviving
   original, the squash inference here rests on form+stamp only - weaker
   than wave-55's numstat-equality proof, and stated as such.

## Ranked recipe (deciding numbers; winner first = do first)

1. **Define the wave cohort by the brief's scoped interval + seat list,
   never by the wave slug in subjects.** Deciding numbers: `wave58` /
   `cycle479` subject hits = 0 in first-parent history at HEAD `535812e`
   (2026-12-15T03:44:05Z), while the brief interval (scoped probe
   2026-12-15T02:37:43Z -> filing 2026-12-15T02:47:52Z) contains exactly
   1 row landing, git24 `00e5b8f` (committer 2026-12-15T02:43:45Z, hub
   2026-12-15T02:45:49Z), whose subject slug reads `wave55`. Slug-counting
   gives n=0; interval-counting gives the measured n=1.
2. **Land waves as one single-parent squash pass per row - including
   singleton waves.** Deciding numbers: wave-58 interval 1/1, slice after
   wave-55's tip 113/113, cited chain at wave-55 189/189 extended here to
   302/302, and 0 merges in 2724 first-parent commits at HEAD `535812e`
   (2026-12-15T03:44:05Z). Keep the lander stamp and row-token subject;
   never introduce a merge landing, and never skip a one-landing wave
   because it has no sweep.
3. **Quote any squash-only/Both share only with freeze age + HEAD + clone
   ref state AND search method (token-grep or file-touch).** Deciding
   numbers: singleton Both 0/1 by both searches at +89.2 min (freeze
   2026-12-15T04:12:59Z, HEAD `535812e`, 280 refs, 0 for the token) vs
   wave-55's same-freeze split token-Both 6/8=75.0% / file-touch Both
   8/8=100% at +13.0 min. Squash-only may only be claimed for the stated
   clone at the stated freeze; "original never existed" needs a search
   nearer landing than +89.2 min.
4. **Report the replacement cohort's landed count separately from the
   triggering landing.** Deciding numbers: triggering landing 1/1
   squash-form; cycle479 replacements landed in-clone 0/7 at freeze (0
   `cycle479` subjects). A wave filed on emptied seats has shape
   "1 trigger + 7 pending" - quoting 1/8 or 0% squash-form for the 7
   pending rows would fabricate a denominator.
5. **Split passes only on a >60 s committer gap; expect sweeps but accept
   singletons.** Deciding numbers: wave-58 pass span 0 s (n=1), gaps
   255 s before / 910 s after; surrounding sweeps span 13-131 s with
   median gaps 2-4.5 s and max within-pass gap 40 s (2026-12-15). Report
   pass count and per-pass n every wave.
6. **Report filed->squash lag by filing cohort/pass, with the hub-vs-git
   bracket, never pooled alone.** Deciding numbers: singleton lag 36.47 min
   committer / 38.53 min hub (+124 s); pass medians 21.10-77.60 min on
   2026-12-15 with mixed-batch ranges up to 217.58 min. Speed claims must
   name the pass (tier D) and whether the instant is hub or git.
7. **Account every intervening commit; exclude Feed commits from the row
   chain by name.** Deciding numbers: 2609 -> 2724 first-parent commits
   since wave-55's freeze = 113 row landings + 2 Feeds (`59f18ce`
   2026-12-15T02:39:30Z, `4379a4c` 2026-12-15T03:09:05Z), both Feeds
   single-parent with the lander stamp but no row token. Counting `--all`
   hits or refs as landings would double-count; dropping Feeds silently
   would break the arithmetic.

## Limits and unscanned scope

- Hub per-row LANDED/READY/FIX instants are NIC (not in this clone)
  except the one git24 instant the brief names (2026-12-15T02:45:49Z,
  tier B). The singleton's hub lag is therefore a bracket (+124 s over
  committer time), not a per-row hub measurement set; no hub-vs-git
  per-row bracket beyond this row is computable here.
- Squash-form is inferred from tier-C form (single parent, 1 commit/row,
  author==committer stamp, preserved subject). Parent count alone cannot
  separate squash from rebase-replay of a one-commit branch; at wave-55
  retained originals closed most of that gap (8/8 numstat-identical) -
  here no original survives in-clone by either search, so that closure
  is unavailable and the inference rests on form+stamp (113/113 with the
  identical stamp in the slice).
- Branch-visible is measured only in this worktree clone at freeze
  2026-12-15T04:12:59Z (280 refs). Remote refs, other clones, and
  originals garbage-collected before freeze are unscanned; the Both 0/1
  reading is a statement about this clone at +89.2 min and cannot
  distinguish "never retained" from "retained then collected" (wave-55
  read Both 8/8 by file-touch at +13.0 min for its cohort; its comparator
  already read 0/1 at +28.3 min).
- Scoped landed floors (>=2008 wave-57, >=2009 wave-58, >=2034 wave-60)
  are stated minima from sibling briefs, not exact counts; the +1 step
  into wave-58 is the brief's own statement ("1 new since
  2026-12-15T02:37:43Z: git24") and matches the tier-C interval exactly,
  but floor deltas elsewhere (e.g. >=1960 -> >=2008) are not reconciled
  here and no finding rests on them beyond the bracketing in Method.
- Tier-D filed times are decoded from row tokens (chars 2-13), not
  observed hub events; they are cross-checked against subject
  `[fillN-cycleM]` tags and landed file paths, but a systematic
  token-parse offset would shift all lags together. The singleton's
  batch-mates (7 `[fill8-cycle475]` rows in the preceding pass) share its
  tag, corroborating the decode for this lag.
- Unscanned: wave-59 (cycle480) has no brief or facet in this clone and
  is not measured here; the 6 sibling cycle479 studies (git22,23,25,28,
  29,30) are in flight on other seats and absent from `studies/` at
  filing (0 `*wave58*` files before this one, measured 2026-12-15), cited
  gap-only. Per-row re-measurement of the comparator passes' facets
  (wave56/57/60) is owned by their landed carriers; this study prices
  only their form and lag for the chain extension. Blocked15 rows are
  cited from the brief, not edited or re-derived; the git24 singleton
  landing is read only.

## Sources (dated; reference date 2026-12-15)

- 2026-12-15 - this row's brief (tier B): 7 seats emptied with no git
  landing since BASE (git22,23,25,26,28,29,30); probe git claimed42
  todo1 blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42,
  zero-open git22,23,25,26,28,29,30; scoped landed >=2009 (1 new since
  2026-12-15T02:37:43Z: git24 2026-12-15T02:45:49Z, seat still covered);
  blocked15 rows / 14 seats cited, not edited; row `t_26121502475283a997`.
- 2026-12-15T02:43:45Z - wave-58-interval singleton landing, tier C
  (`00e5b8f`, parent `59f18ce`, 1 file 410/0,
  `studies/git24-ready-to-land-speed-wave55-1214.md`; author==committer
  `B4L Fleet <fleet@b4l.invalid>`).
- 2026-12-15T02:39:30Z - intervening Feed commit `59f18ce` (1 planned
  brief filed, 1 dropped; single-parent, no row token), tier C.
- 2026-12-15T02:07:17Z - tier-D filed time decoded from the singleton's
  row token `t_261215020717ef3f15` (lag 36.47 min committer / 38.53 min
  hub-referenced).
- 2026-12-15T01:59:00Z - wave-55 freeze HEAD `871754b` (first-parent 2609
  commits, 0 merges at that freeze; 2724 here, exactly +115 = 113 row
  landings + 2 Feeds).
- 2026-12-15T02:14:38Z-03:44:05Z - the 7 comparator passes measured this
  run (n=25/25/25/15/15/7 row landings plus the singleton; spans 0-131 s;
  pass lag medians 21.10-77.60 min), tier C.
- 2026-12-15T04:12:59Z - measurement freeze (singleton age +89.2 min;
  280 refs, 9 `burst/*`, 0 for the singleton token; branch-visible 0/1 by
  exact-token grep and by file-touch over `--all`).
- 2026-12-15 - wave-55 carrier `studies/git26-squash-share-wave55-1214.md`
  (n=8, 8/8 single-parent, token-Both 6/8 vs file-touch Both 8/8 at
  +13.0 min, span 15 s, median lag 21.38 min, chain 189/189) - cited, not
  re-measured except the slice after its tip.
- 2026-12-15 - wave-57 scoped floor >=2008 (25 new since
  2026-12-15T02:28:21Z), `studies/git33-fix-landed-recovery-wave57-1214.md:477`
  - cited for the ladder into wave-58's >=2009.
- 2026-12-15 - wave-60 scoped floor >=2034 (25 new since
  2026-12-15T02:57:46Z) and waves-58/59 absence statement,
  `studies/git10-help-escape-resolution-rate-wave60-1214.md:4,13` and
  `studies/git13-blocked-seat-recovery-wave60-1214.md:14,53` - cited, not
  re-derived.
- 2026-12-15 - `tools/study_freshness_check.py` present in this clone
  (`tools/` holds no `test_study_door.py`, measured 2026-12-15) - the
  freshness gate substituted for the absent study door.

## CHECK

`test -f studies/git26-squash-share-wave58-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave58-1214.md) -ge 5 && python3 -m pytest -q`

## CHECK output (measured, not claimed)

Checker sub-agent ran the CHECK command on 2026-12-15 (date-grep 84 on the
pre-append text, pytest `5727 passed, 4 skipped, 409 xfailed in 156.94s`),
and the builder re-ran the full CHECK on the final text the same day:
date-grep count 88 (>=5), freshness `study_freshness_check.py --today
2026-12-15` exit 0 (`dated=16 oldest=2026-12-15`), `git status --porcelain`
showed the new study file plus one pre-existing harness `opencode.json`
modification not part of this row, exit code 0, pytest last line
`5727 passed, 4 skipped, 409 xfailed in 121.15s`. Tier-C spot-checks matched
(first-parent 2724 commits / 0 merges at `535812e`; singleton `00e5b8f`
single-parent on `59f18ce`, author==committer `B4L Fleet`, committer
2026-12-15T02:43:45Z, numstat 410/0; exact-token grep and file-touch over
`--all` each return only `00e5b8f`).

## FILES

- `studies/git26-squash-share-wave58-1214.md` (new, only changed file)
