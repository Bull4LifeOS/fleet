# SL-GOAL study: git26 squash-share-wave55 - squash/share on the wave-55 cohort (fill8 cycle475): 8/8 single-parent in one 15 s pass, median filed->squash lag 21.38 min; token-Both 6/8 vs file-touch Both 8/8 at +13.0 min

Reference date: 2026-12-15. Freeze HEAD `871754bcf58c07a007a0b38fbfe3e44654a30dc8`
(committer 2026-12-15T01:59:00Z, the wave-55 cohort pass tip). Measurement freeze:
2026-12-15T02:11:57Z, i.e. +13.0 min after the pass end. Row:
`t_261215020720abf8bc` (seat git26, cycle475, filed 2026-12-15T02:07:20Z
from the row token). This file is the only changed file of the row.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- ASKS: one question - on the wave-55 landing cohort, what share landed as
  squash-form (single-parent, one commit per row), what share is also
  branch-visible (Both) versus squash-only at a stated freeze age, what pace
  did the landing pass run at, and what filed->squash lag does the cohort
  show? Answer with dated evidence and a ranked rule the lander can apply.
- BEST: the prior git26 squash-share carriers at wave-53
  (`studies/git26-squash-share-wave53-1214.md`), wave-50, wave-43, wave-37,
  wave-27, wave-20, wave-7 and the wave-1 test
  (`tests/test_git28_lander_squash_share_1214.py`). Wave-53 is the template:
  n=8, 8/8 single-parent, 8/8 Both at +12.2 min freeze, 13 s span, median
  filed->squash lag 26.52 min, cited chain extended to 180/180.
- DATA: tier B = this row's brief only (hub facts: 8 seats emptied when 8
  rows landed git21,22,23,24,25,26,29,30 at `2026-12-15T02:00:49-01:15Z`
  as written in the brief, proofs PASS; probe git claimed43 todo1
  blocked15, doubles git1,2,3,9,10,13,14,16,19,27,34,40,42, zero-open
  git21,22,23,24,25,26,29,30; scoped landed >=1960, 8 new since
  2026-12-15T01:57:06Z; blocked15 rows / 14 seats cited, not edited).
  Tier C = git in this clone, recomputed this run
  (`git log --first-parent`, committer `%cI`, parent lists, author/committer
  identity, subjects, `git show --numstat`, `git for-each-ref`,
  `git log --all --grep=<row token>` and `--all` file-touch on the landed
  file per row). Tier D = filed times decoded from row-token chars 2-13
  (YYMMDDHHMMSS, UTC), cross-checked against `[fillN-cycleM]` subject
  tags. Hub per-row instants are not in the clone (NIC): the brief gives
  only the hub window, so hub lags are bracketed, never assigned per row.
- PLAN: (1) seat-match the 8 brief seats to the top first-parent pass;
  (2) measure mechanism (parent count, commits per row, identity stamp,
  subject form, branch-original diff equality by file-touch);
  (3) cross squash-visible / branch-visible / squash-only / Both by BOTH
  token-grep and file-touch at the freeze age above, with the intervening
  1-commit pass as comparator; (4) pass pace (span, gaps, >60 s split
  band); (5) filed->squash lag pooled and by filing cohort, hub-vs-git
  bracket; (6) ranked recipe; (7) limits.
- DONE-10/10: file exists with question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe, limits/unscanned
  scope; >=5 dated citations; `git status` shows only this file; full
  `python3 -m pytest -q` passes.

Note on form: `tools/test_study_door.py` does not exist in this clone
(measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so
no study-door pass is claimed; the embedded STUDY note above, the brief
CHECK, and the freshness tool are the substitute, as in prior carriers.

DECIDED (H05): the wave-55 cohort is defined by seat-match AND hub window,
because both agree here - the brief (tier B) names the 8 emptied seats and
the hub instant 2026-12-15T02:00:49Z (end of the brief's window string as
written, `2026-12-15T02:00:49-01:15Z`), and the first-parent pass at HEAD
whose subjects name exactly those 8 seats sits at committer
2026-12-15T01:58:45Z-01:59:00Z, i.e. inside a +109 s to +124 s bracket of
the hub start. The git image is reported as tier C, the hub window as
tier B; the two are never pooled into one instant. Only the hub start is
bracketed because the brief's window end is quoted verbatim above and is
not expanded here.

DECIDED (gap definition): branch-visible is searched two ways this wave.
The house token-grep (`--all --grep=<row token>`, an off-main commit
carrying the token, or a `burst/<row>` ref) is kept for chain comparability,
and a file-touch search (`--all` commits touching the landed file) is added,
because a retained builder original whose subject omits the row token is
invisible to token-grep but is still the row's branch original. Both rates
are reported side by side with freeze age + HEAD, never pooled.

GAP-ONLY vs PRIOR FILLS: wave-53 measured the 8-commit fill10-cycle469 pass
of 2026-12-15T01:28:40Z-01:28:53Z (plus a 6-commit comparator) and reported
Both 8/8 in its clone. This study measures the next distinct commits at
HEAD (the 1-commit pass of 2026-12-15T01:43:42Z as intervening comparator
and the 8-commit wave-53-slug pass at 2026-12-15T01:58:45Z-01:59:00Z as
cohort); no row token overlaps wave-53's table (those were
`t_2612150102...`, these are `t_2612150137...`), and no wave-54/wave-55
squash file exists in `studies/` to duplicate.

## Question

On the wave-55 cohort (the 8 seats emptied when 8 rows landed git at
2026-12-15T02:00:49Z per the brief window `2026-12-15T02:00:49-01:15Z`:
git21, git22, git23, git24, git25, git26, git29, git30):

1. What share landed squash-form (single-parent, exactly one commit per row)?
2. What share is squash-only versus Both (also branch-visible) at freeze age,
   by token-grep and by file-touch?
3. At what pace did the landing pass run (span, gaps, number of passes)?
4. What is the filed->squash lag (pooled median, range, by filing cohort,
   and the hub-vs-git bracket)?
5. What deliverable kinds and subject forms landed, and does the retained
   branch original carry the identical diff?

## Method

Row sets and time fields (three tiers, never pooled):

- Tier B (hub, from this row's brief of 2026-12-15 only): emptied seats
  git21,22,23,24,25,26,29,30 landed at `2026-12-15T02:00:49-01:15Z` as
  written (proofs PASS); at probe git claimed43 todo1 blocked15, doubles
  git1,2,3,9,10,13,14,16,19,27,34,40,42, zero-open seats
  git21,22,23,24,25,26,29,30; scoped landed >=1960 (8 new since
  2026-12-15T01:57:06Z); blocked15 rows / 14 seats (git1,2,9,10,13,14,16,
  19,21,24,27,34,40,42 HELP originals) cited, not edited.
- Tier C (git, recomputed 2026-12-15T02:11:57Z at HEAD `871754b`):
  `git log --first-parent --format='%H %cI %aI %P %an %cn %s'`, parent
  counts, author==committer identity+time, subjects, `git show --numstat`
  paths for both the landing commit and its branch original,
  `git for-each-ref` (297 refs in this worktree clone at freeze, 9 of
  them `refs/heads/burst/*`, all 9 the wave-55 starter refs at HEAD),
  `git log --all --grep=<row token>` per row, and `git log --all -- <file>`
  file-touch per landed file. Comparator measured the same run: the
  intervening 1-commit pass (2026-12-15T01:43:42Z, seat git28,
  `0497e03`, fill25-cycle470) between the wave-53 freeze tip `a9c39d3`
  (2026-12-15T01:28:53Z) and the cohort opener.
- Tier D: filed time = row-token chars 2-13 read as YYMMDDHHMMSS UTC,
  cross-checked vs the subject `[fillN-cycleM]` tag and the study slug in
  the landed file path.

Bands and definitions (same bands as the wave-53 and wave-50 carriers,
plus the DECIDED file-touch search above):

- Landing pass: maximal run of first-parent commits with committer gap
  <=60 s between consecutive commits; a gap >60 s starts a new pass.
- Squash-form: single parent + exactly 1 commit per row on first-parent +
  preserved row-token subject + author==committer lander stamp
  `B4L Fleet <fleet@b4l.invalid>`. Parent count alone separates merge from
  linear history, not squash from rebase-replay (stated limit, wave-43);
  here the branch originals survive, so diff equality is measured directly.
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
- Subject family: `SL-GOAL study ... [fillN-cycleM] (burst agent gitNN, row t_...)`
  versus other forms; `(#NNN)` hash suffix counted separately.

Comparators (cited, not re-measured except the 1-commit pass above):
wave-53 n=8, 8/8 single-parent, Both 8/8 at +12.2 min in its clone,
span 13 s, median filed->squash lag 26.52 min; wave-50 n=10, 10/10
single-parent, Both 0/10 at +26.4 min, span 19 s, median lag 91.42 min;
wave-27 n=8, 8/8, Both 2/8=25.0% at +31.0 min (the chain's only other
token-Both reading between 0 and full at the time); cumulative cited
chain at wave-53 180/180 squash-form (166 at wave-50 across waves
1,2,6,7,20,27,37,43 plus wave-49, plus wave-53's own 6+8).

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure (tier C, freeze 2026-12-15T02:11:57Z, HEAD `871754b`) | n | Rate |
|---|---|---|
| Seat-matched wave-55 landings (brief seats = git subjects) | 8/8 | 100% |
| Single-parent (squash-form) | 8/8 | 100% |
| Merge commits (parent count >1) in the pass | 0/8 | 0% |
| Exactly 1 commit per row on first-parent | 8/8 | 100% |
| Author == committer (identity and time, lander stamp) | 8/8 | 100% |
| `(#NNN)` hash suffix in subject | 0/8 | 0% |
| Squash-visible (row token on first-parent) | 8/8 | 100% |
| Live `burst/<row>` ref at freeze | 0/8 | 0% |
| Branch-visible, token-grep (`--all --grep=<token>`) | 6/8 | 75.0% |
| Branch-visible, file-touch (off-main commit on same file) | 8/8 | 100% |
| Both, token-grep, at +13.0 min freeze age | 6/8 | 75.0% |
| Squash-only, token-grep, at +13.0 min freeze age | 2/8 | 25.0% |
| Both, file-touch, at +13.0 min freeze age | 8/8 | 100% |
| Squash-only, file-touch, at +13.0 min freeze age | 0/8 | 0% |
| Files per landing commit (`--numstat`) | 1 each, 8/8 | - |
| Branch-original diff identical to landing diff (`--numstat` equal) | 8/8 | 100% |
| Row token present in branch-original subject | 6/8 | 75.0% |

The token-vs-file gap is exactly 2 rows. At +13.0 min every wave-55
`burst/<row>` ref is already dead (0/8 refs; the 9 live `burst/*` refs
are the wave-55 starters at HEAD) and every branch original is retained
off-main by file-touch (8/8). Six originals carry the row token in their
subject (e.g. git26: `1cc573b`, author+committer `git26`, parent
`a9c39d3` 2026-12-15T01:28:53Z, subject
`t_261215013734eb367e: git26 squash-share-wave53 study (...)`,
369 additions / 0 deletions on the same file), while the landing commits
carry the lander stamp, the rewritten
`SL-GOAL study ... (burst agent ..., row t_...)` subject, and the identical
numstat diff. The other two originals carry no row token in their subject:
git24 `b65a83d` (`SL-GOAL study git24 ready-to-land-speed-wave53
[fill8-cycle472]`, 373/0) and git23 `6848e2e` (`SL-GOAL study git23
verdict-wave53-ordering [fill8-cycle472]: tip-FIFO ordering ...`, 222/0).
Token-grep therefore reads those two as squash-only although their
originals are retained and numstat-identical (8/8 equal by file-touch).
The lander subject restores the token on landing (8/8), so the token
appears only at landing for those two rows. The intervening comparator
at the same freeze (+28.3 min): 1/1 single-parent, no off-main original
by token-grep OR by file-touch, no ref - Both 0/1 under both definitions,
a genuine squash-only reading.

Whole-history form check (tier C, same freeze): first-parent history holds
2609 commits with 0 merges. `--all` holds 3167 commits with exactly 1
merge (off the landing line). HEAD moved 2600 -> 2609 since wave-53's
freeze at `a9c39d3` (2026-12-15T01:28:53Z): exactly the 9 commits measured
here (1 comparator + 8 cohort), so no intervening pass is unaccounted.
Extending the wave-53 cited chain (180/180) by the two measured slices
gives 180 + 1 + 8 = 189/189 squash-form in the measured slices.

### Pace: 8 landings in one 15-second pass

The wave-55 pass is one landing pass under the <=60 s band: committer times
2026-12-15T01:58:45Z (git21, `6400631`) to 2026-12-15T01:59:00Z (git26,
`871754b`), span 15 s, 7 gaps [2,2,2,2,2,2,3] s, median gap 2 s, max gap
3 s. The comparator is a pass of itself: span 0 s at 2026-12-15T01:43:42Z.
Between-pass gaps: wave-53 tip `a9c39d3` (2026-12-15T01:28:53Z) to
comparator `0497e03` (2026-12-15T01:43:42Z) is 889 s, and comparator to
cohort opener `6400631` (2026-12-15T01:58:45Z) is 903 s - both outside the
<=60 s band, neither a within-pass gap. No gap in the cohort pass
approaches the 60 s split band.

### Deliverable-kind, subject and seat share

- Deliverable kind: 8/8 landings touch exactly one file each, and 8/8 are
  `studies/*.md` study files (the wave-53 study slugs of fill8-cycle472).
  0/8 are code, plans or other. The comparator is likewise 1/1 one-file
  study (`studies/git28-seat-claim-age-distribution-wave51b-1214.md`).
- Subject family: 8/8 `SL-GOAL study gitNN <slug> [fillN-cycleM]
  (burst agent gitNN, row t_...)`; 0/8 carry a `(#NNN)` suffix.
- Seat share: each of the 8 brief seats lands exactly once - git21, git30,
  git29, git22, git24, git23, git25, git26 in committer order. The git24
  and git21 landings (`7aa2e8a`, 2026-12-15T01:58:53Z; `6400631`,
  2026-12-15T01:58:45Z) are blocked-seat rows landing as normal
  single-parent study commits; the brief marks git21/git24 study-only
  (do not edit blocked15), and this study likewise only reads them.

### Filed -> squash lag, by cohort

Tier-D filed times span only 2026-12-15T01:37:25Z to 2026-12-15T01:37:37Z
(one fill batch, fill8-cycle472). Pooled lag (n=8): median 21.38 min,
mean 21.35 min, range 21.17-21.43 min (spread 0.27 min).

| Filed cohort (tier D) | Seats | n | Median lag (min) | Range (min) |
|---|---|---|---|---|
| 2026-12-15T01:37:25Z-01:37:37Z (fill8-cycle472 batch) | git21,22,23,24,25,26,29,30 | 8 | 21.38 | 21.17-21.43 |

This cohort is again a single filing batch, so the pooled median is
meaningful - within-cohort spread 0.27 min is the whole spread, and there
is no between-cohort mixture to hide (wave-53: single batch, median
26.52 min, spread 0.35 min; wave-50 pooled median 91.42 min hid cohorts
36.70-142.55 min). The comparator's lag is 31.30 min (filed
2026-12-15T01:12:24Z, committer 2026-12-15T01:43:42Z, an older batch).
Hub-vs-git bracket: the tier-B hub start 2026-12-15T02:00:49Z minus the
tier-C committer pass 2026-12-15T01:58:45Z-01:59:00Z gives +109 s to
+124 s, so the hub filed->landed lag brackets to roughly +1.8 min to
+2.1 min over the committer median 21.38 min (about 23.2-23.5 min at the
hub start; the brief window end is quoted verbatim in Method and not
expanded). Per-row hub instants are NIC, so no per-row hub lag is
assigned; only the bracket is quoted.

### Per-row batch table (committer order)

| # | Commit | Committer (UTC, 2026-12-15) | Seat | Row token | Filed (tier D, UTC) | Lag (min) | Parents | Branch original (file-touch) | Files |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `6400631` | 01:58:45 | git21 | t_26121501372532a024 | 2026-12-15T01:37:25Z | 21.33 | 1 | `66912f7` (token in subject) | studies/git21-blocked-seat-recovery-wave53-1214.md |
| 2 | `6c1db5b` | 01:58:47 | git30 | t_26121501373738e144 | 2026-12-15T01:37:37Z | 21.17 | 1 | `7a85d36` (token in subject) | studies/git30-fix-landed-recovery-wave53-1214.md |
| 3 | `5639a63` | 01:58:49 | git29 | t_26121501373620bdb1 | 2026-12-15T01:37:36Z | 21.22 | 1 | `9f23566` (token in subject) | studies/git29-fix-to-landed-wave53-1214.md |
| 4 | `f2b092e` | 01:58:51 | git22 | t_2612150137274a5731 | 2026-12-15T01:37:27Z | 21.40 | 1 | `b236cf6` (token in subject) | studies/git22-claimed-to-land-cycle-time-wave53-1214.md |
| 5 | `7aa2e8a` | 01:58:53 | git24 | t_261215013731550fdf | 2026-12-15T01:37:31Z | 21.37 | 1 | `b65a83d` (NO token in subject) | studies/git24-ready-to-land-speed-wave53-1214.md |
| 6 | `d5ac083` | 01:58:55 | git23 | t_261215013729ddce68 | 2026-12-15T01:37:29Z | 21.43 | 1 | `6848e2e` (NO token in subject) | studies/git23-verdict-wave53-ordering-1214.md |
| 7 | `551f72c` | 01:58:57 | git25 | t_261215013732856a23 | 2026-12-15T01:37:32Z | 21.42 | 1 | `c65f42f` (token in subject) | studies/git25-seat-wave53-pace-1214.md |
| 8 | `871754b` | 01:59:00 | git26 | t_261215013734eb367e | 2026-12-15T01:37:34Z | 21.43 | 1 | `1cc573b` (token in subject) | studies/git26-squash-share-wave53-1214.md |

Parent chain: the pass sits directly on the comparator `0497e03`
(2026-12-15T01:43:42Z) and runs `6400631` -> ... -> `871754b` (HEAD at
freeze). The 903 s gap between the comparator and the cohort opener is a
between-pass gap, outside the <=60 s band.

## Findings

1. Squash-form is total on this cohort (tier C): 8/8 single-parent,
   1 commit/row, author==committer stamp, 0 merges - and total on the
   whole first-parent line (0 merges in 2609 commits at freeze HEAD
   `871754b`). Cumulative measured slices now 189/189.
2. Both share depends on the search, not the landing form: token-grep
   reads Both 6/8 (75.0%) at +13.0 min, file-touch reads Both 8/8 (100%)
   at the same freeze, because git23/git24 originals (`6848e2e`,
   `b65a83d`) are retained and numstat-identical but their subjects omit
   the row token, and 0/8 burst refs are live. Wave-53's cohort read
   Both 8/8 at +12.2 min with its refs live; wave-50's Both 0/10 at
   +26.4 min and wave-27's Both 2/8 at +31.0 min were likewise clone
   retention readings. A token-only squash-only claim (2/8 here) would
   be a measurement artefact.
3. A genuine squash-only reading does exist in the interval: the
   comparator `0497e03` (2026-12-15T01:43:42Z) has no off-main original
   by either search at +28.3 min - Both 0/1. Originals are sometimes
   collected before a later freeze; that, not token presence, is what
   moves a row from Both to squash-only.
4. The pass is a single 15 s sweep (median gap 2 s, max gap 3 s), the same
   one-pass shape as wave-53 (13 s), its comparator (21 s) and wave-50
   (19 s); the two surrounding passes are 889 s and 903 s away.
5. Filed->squash lag is cohort-clustered and this cohort is one batch:
   pooled median 21.38 min, range 21.17-21.43 min, spread 0.27 min -
   filing/queue time, compressed by the sweep to one 15 s window. The
   hub start brackets the hub lag to +109 s/+124 s over committer time.
6. Every landing is a one-file study deliverable with the preserved
   `SL-GOAL study ... (burst agent ..., row t_...)` subject and no `(#NNN)`
   suffix; the retained branch originals prove the squash rewrites
   identity+subject only, not the diff (8/8 numstat-equal) - and for
   git23/git24 the rewrite also adds the row token the original lacked.

## Ranked recipe (deciding numbers; winner first = do first)

1. **Land waves as one single-parent squash pass per row.** Deciding
   numbers: wave-55 8/8 single-parent, comparator 1/1 (measured this run),
   wave-53 8/8, wave-50 10/10, cited chain 180/180 at wave-53, extended
   here to 189/189, and 0 merges in 2609 first-parent commits at HEAD
   `871754b` (2026-12-15T01:59:00Z). Keep the lander stamp and row-token
   subject; never introduce a merge landing.
2. **Quote any squash-only/Both share only with freeze age + HEAD + clone
   ref state AND search method (token-grep or file-touch).** Deciding
   numbers: same cohort, same freeze (2026-12-15T02:11:57Z, +13.0 min,
   HEAD `871754b`) - token-Both 6/8=75.0% vs file-touch Both 8/8=100%,
   gap exactly git23/git24 whose originals (`6848e2e`, `b65a83d`) omit
   the token; 0/8 burst refs live. Prior readings to compare against:
   wave-53 Both 8/8 at +12.2 min (refs live), comparator here Both 0/1
   at +28.3 min (no original by either search), wave-50 Both 0/10 at
   +26.4 min, wave-27 Both 2/8 at +31.0 min. Squash-only may only be
   claimed once refs AND off-main originals are gone under BOTH searches.
3. **Put the row token in the builder (branch-original) subject, not only
   in the lander subject.** Deciding numbers: 6/8 wave-55 originals carry
   the token (`t_2612150137...:` prefix) and are token-visible before
   landing; 2/8 (git24 `b65a83d`, git23 `6848e2e`) do not and are
   token-invisible until the lander rewrites the subject (8/8 landing
   subjects carry it). Token-in-original makes the pre-land audit grep
   the lander actually runs find the row.
4. **Split passes only on a >60 s committer gap; expect one sweep.**
   Deciding numbers: wave-55 span 15 s / median gap 2 s / max gap 3 s;
   between-pass gaps 889 s (2026-12-15T01:28:53Z -> 01:43:42Z) and 903 s
   (2026-12-15T01:43:42Z -> 01:58:45Z). A wave arriving as several passes
   separated by >60 s gaps is a different landing event - report pass
   count and per-pass n.
5. **Report filed->squash lag by filing cohort, never pooled alone -
   and bracket hub vs git.** Deciding numbers: wave-55 single batch,
   median 21.38 min, spread 0.27 min, hub-start bracket +109 s/+124 s
   (2026-12-15T02:00:49Z vs 01:58:45Z-01:59:00Z); wave-53 single batch,
   median 26.52 min, spread 0.35 min; wave-50 pooled median 91.42 min hid
   cohort medians 36.70-142.55 min. Speed claims must name the cohort
   (tier D) and whether the instant is hub or git.
6. **Seat-match before counting; exclude live burst refs by ancestry and
   account every intervening commit.** Deciding numbers: brief tier-B
   seats (git21,22,23,24,25,26,29,30 on 2026-12-15) match git subjects
   8/8, while this clone holds 297 refs (9 `burst/*`, all wave-55 starters
   at HEAD, 0 of them this cohort's) and `--all` holds 3167 commits
   including the 8 retained originals - counting refs or `--all` hits as
   landings would double-count every row. The 2600 -> 2609 first-parent
   move since wave-53's freeze is exactly 1 comparator + 8 cohort.

## Limits and unscanned scope

- Hub per-row LANDED/READY/FIX instants are NIC (not in this clone): the
  brief gives only the window `2026-12-15T02:00:49-01:15Z` as written, so
  hub lags are bracketed from the hub start (+109 s/+124 s over committer
  time), never assigned per row, and the window end is not expanded here.
  No hub-vs-git per-row bracket (cf. wave-43) is computable here.
- Squash-form is inferred from tier-C form (single parent, 1 commit/row,
  author==committer stamp, preserved subject). Parent count alone cannot
  separate squash from rebase-replay of a one-commit branch; here the
  retained originals close most of that gap (8/8 numstat-identical
  diffs, identity+subject rewritten, token added for 2/8), but a
  byte-level tree diff of original vs landing was not run - numstat
  equality is the evidence.
- Branch-visible is measured only in this worktree clone at freeze
  2026-12-15T02:11:57Z (297 refs). Remote refs, other clones, and
  branches already garbage-collected before freeze are unscanned; the
  Both readings are statements about this clone at +13.0 min (cohort) /
  +28.3 min (comparator) and will decay as originals are collected
  (comparator: already gone, 0/1 by both searches).
- Token-grep branch-visibility depends on builder subject discipline
  (6/8 originals carry the token, 2/8 do not); file-touch depends on the
  landed file being the original's only touched path (true 8/8 here,
  1 file each). A multi-file or token-bearing-body original would move
  these rates; neither form was measured beyond this cohort.
- Tier-D filed times are decoded from row tokens (chars 2-13), not
  observed hub events; they are cross-checked against subject
  `[fillN-cycleM]` tags and landed file slugs, but a systematic
  token-parse offset would shift all lags together. The tight 12 s filed
  cluster (2026-12-15T01:37:25Z-01:37:37Z) across 8 seats is evidence the
  decode is internally consistent for this cohort.
- Unscanned: per-row re-measurement of passes older than the comparator
  (only their form is covered by the 0-merges-in-2609 first-parent count
  and the cited 180/180 chain at wave-53). The 9 commits between
  wave-53's freeze HEAD `a9c39d3` (2026-12-15T01:28:53Z) and HEAD
  `871754b` are fully accounted (1 comparator + 8 cohort). Blocked15
  rows are cited from the brief, not edited or re-derived; git21/git24
  cohort landings are read only.
- Wave ids are engine-assigned per cycle and are not pooled across eras;
  this study owns only the wave-55 slice defined by the brief's seat
  list and hub window. Prior fills in flight (wave-54 seats) are cited
  as absent from `studies/` at filing, not duplicated. The 8 sibling
  wave-55 studies in flight on other seats are unscanned here beyond
  their seat match.

## Sources (dated; reference date 2026-12-15)

- 2026-12-15 - this row's brief (tier B): emptied seats
  git21,22,23,24,25,26,29,30 landed `2026-12-15T02:00:49-01:15Z` as written
  (proofs PASS); probe git claimed43 todo1 blocked15, doubles
  git1,2,3,9,10,13,14,16,19,27,34,40,42; scoped landed >=1960 (8 new since
  2026-12-15T01:57:06Z); row `t_261215020720abf8bc`.
- 2026-12-15T01:58:45Z-01:59:00Z - wave-55 cohort landing pass, tier C
  (8 commits `6400631`..`871754b`, table above; `git log --first-parent`,
  `--numstat`, `--all` token-grep and file-touch).
- 2026-12-15T01:47:05Z-01:50:37Z - the 8 retained branch originals,
  tier C (`66912f7`, `7a85d36`, `9f23566`, `b236cf6`, `b65a83d`, `6848e2e`,
  `c65f42f`, `1cc573b`; 6/8 token in subject, 8/8 numstat-equal).
- 2026-12-15T01:43:42Z - intervening comparator pass, tier C measured this
  run (1 commit `0497e03`, 1/1 single-parent, no original by either
  search, lag 31.30 min).
- 2026-12-15T01:28:53Z - wave-53 freeze HEAD `a9c39d3` (first-parent 2600
  commits, 0 merges at that freeze; 2609 at this freeze, exactly +9).
- 2026-12-15T02:11:57Z - measurement freeze (cohort age +13.0 min from
  pass end, comparator age +28.3 min; 297 refs, 9 `burst/*` wave-55
  starters, 0 cohort refs; branch-visible cross per row token and file).
- 2026-12-15T01:37:25Z-01:37:37Z - tier-D filed times decoded from the 8
  cohort row tokens (table above).
- 2026-12-15 - wave-53 carrier `studies/git26-squash-share-wave53-1214.md`
  (n=8, 8/8 single-parent, Both 8/8 at +12.2 min, span 13 s, median lag
  26.52 min, chain 180/180) - cited, not re-measured.
- 2026-12-15 - wave-50 carrier `studies/git26-squash-share-wave50-1214.md`
  (n=10, 10/10 single-parent, Both 0/10 at +26.4 min, span 19 s, median lag
  91.42 min, chain 166/166) - cited, not re-measured.
- 2026-12-14 - wave-43, wave-37, wave-27, wave-20, wave-7 carriers and
  `tests/test_git28_lander_squash_share_1214.py` (wave-1 method) - cited
  for chain counts and the wave-27 Both 2/8 at +31.0 min reading.
- 2026-12-15 - `tools/study_freshness_check.py` present in this clone
  (`tools/` holds no `test_study_door.py`, measured 2026-12-15) - the
  freshness gate substituted for the absent study door.

## CHECK

`test -f studies/git26-squash-share-wave55-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave55-1214.md) -ge 5 && python3 -m pytest -q`

## CHECK output (measured, not claimed)

Checker sub-agent ran the CHECK command on 2026-12-15: date-grep count 72
(>=5), freshness `study_freshness_check.py --today 2026-12-15` exit 0
(`dated=14 oldest=2026-12-14`), `git status --porcelain` showed the new
study file plus one pre-existing harness `opencode.json` modification not
part of this row, exit code 0, pytest last line
`5727 passed, 4 skipped, 409 xfailed in 159.26s`. Tier-C spot-checks matched
(8/8 single-parent, 15 s span 2026-12-15T01:58:45Z-01:59:00Z with gaps
[2,2,2,2,2,2,3] s, seat order git21,30,29,22,24,23,25,26, median lag
21.38 min, first-parent 2609 commits / 0 merges, token absent from
`b65a83d`/`6848e2e` originals and present on `1cc573b`).

## FILES

- `studies/git26-squash-share-wave55-1214.md` (new, only changed file)
