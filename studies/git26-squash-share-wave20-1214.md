# SL-GOAL study: git26 squash-share-wave20 - squash form, evidence and composition share in the wave-20 landings (fill5 cycle417)

Slug: `git26-squash-share-wave20-1214` · Seat: git26 · Row: `t_2612141540377b13bb`
(SL-GOAL fill5 cycle417) · Study date: 2026-12-14.

FILES: studies/git26-squash-share-wave20-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git26-squash-share-wave20-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git26-squash-share-wave20-1214.md` -> 0 lines.
The pre-existing harness `opencode.json` modification (present before this
row's first edit) is outside this row's brief, is restored before commit, and
is never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked
  rule: in the 5 wave-20 landings (hub 2026-12-14T15:30:51-15:31:09Z; git image
  2026-12-14T15:28:14-24Z), what share is squash-form, what share carries
  squash-only evidence in-clone, what is the deliverable/seat share and pace,
  and does wave 20 differ from the cited wave-1 (n=70), wave-2 (n=14), wave-6
  (n=13) and wave-7 (n=15) shares? Done-when: question, method (row sets + time
  fields, bands), results table (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned scope, >=5 dated citations, only this file
  changed, suite green.
- **BEST:** Extend the four landed squash/share carriers instead of rebuilding
  them: wave-1 (`tests/test_git28_lander_squash_share_1214.py`, row
  `t_261214065651f2f177`, 2026-12-14; 70/70 single-parent, 70/70 squash-only
  at HEAD `04bd28e`, window 04:02:36-06:55:57Z), wave-2
  (`tests/test_git28_squash_share_wave2_1214.py`, landed `75acc2a`,
  2026-12-14T10:44:21Z; 14/14, 14/14 at HEAD `69a590d`, window
  08:43:50-08:44:50Z), wave-6 (`studies/git28-squash-share-wave6-1214.md`;
  13/13, 13/13 at HEAD `f8b0d92`, window 10:43:21-11:13:07Z) and wave-7
  (`studies/git26-squash-share-wave7-1214.md`, landed `e2be85b`,
  2026-12-14T15:28:19Z - itself a wave-20 landing; 15/15, 15/15 at HEAD
  `d80040d`, window 11:58:01-48Z). Gap owned here: the wave-20 batch's own
  form/evidence/composition shares, pace and cohort lag under the same
  definitions and freeze discipline.
- **DATA:** Measured 2026-12-14 in this checkout at HEAD `f1e3b3c`
  (committer 2026-12-14T16:58:34Z) from `git log --first-parent` / `--all`,
  `git show --numstat`, `git for-each-ref`, `git rev-list`, and
  parent/identity/subject fields (tier C, `%cI` converted to UTC). Filed times
  decoded from row-id prefixes (tier D). Hub landing window
  2026-12-14T15:30:51-15:31:09Z and the proofs-PASS note are brief-supplied
  (tier B); per-seat hub note instants are not in this clone.
- **PLAN:** (1) stand-down above; (2) reconstruct the 5-landing wave-20 batch
  from committer times; (3) classify mechanism (parent count, commits/row,
  author==committer, subject pattern), evidence visibility (squash-only /
  Both under the prior definitions), deliverable kind (study-md / test-only /
  plan-docs) and per-seat share; (4) band by filing cohort and landing pass;
  (5) compare only against the cited wave-1/2/6/7 numbers; (6) ranked recipe
  with deciding numbers; (7) limits; (8) checker runs the brief CHECK,
  freshness and full suite.
- **DONE-10/10:** every Done-when line above is met with its check's own
  output recorded in CHECK output below; any line the clone cannot support is
  marked unscanned, not claimed.

Note on form: the kit preamble names `tools/test_study_door.py` as the
FIRST-GO check; re-measured 2026-12-14 this run, `tools/` still holds no such
file (only `study_freshness_check.py`). The sibling 2026-12-14 studies use the
embedded STUDY note plus the brief CHECK and the freshness tool; no door pass
is claimed.

## Question

The burst lander puts one single-parent commit on main per landed row (the
squash SHA); the builder's branch head quoted in the READY note is a different
SHA. The four landed squash/share carriers measured that split and the
in-clone evidence share for wave 1 (70/70 at HEAD `04bd28e`), wave 2 (14/14 at
HEAD `69a590d`), wave 6 (13/13 at HEAD `f8b0d92`) and wave 7 (15/15 at HEAD
`d80040d`), all 2026-12-14. This study is the wave-20 slice only, gap-only
against all four: for the 5 rows whose hub LANDED stamps fall in
2026-12-14T15:30:51-15:31:09Z (git image 15:28:14-24Z), what share of landings
is squash-form, what share carries squash-only evidence in this clone today,
how is the batch composed by deliverable kind and seat, how broken up was the
landing pass, and which SHA remains the durable citation?

## Method

**Row set (primary, tier C git + tier B hub), n=5.** Every first-parent
commit with committer time in [2026-12-14T15:28:14Z, 2026-12-14T15:28:24Z] -
the git-side image of the brief's window. The 5 commits name 5 distinct row
tokens and 5 distinct seats: git30, git29, git26, git28, git23 in committer
order. Freeze: HEAD `f1e3b3c` (2026-12-14T16:58:34Z), 1 h 30 min 10 s after
the last wave-20 commit; 12 further landings happened in between and are
counted as freeze context only (later fills are other seats' allocations).
The brief states the landings at 15:30:51-15:31:09Z while the committer
window here is 15:28:14-24Z, a 157-165 s offset consistent with the
hub-note trail the cited wave-2, wave-6 and wave-7 carriers recorded (wave 7:
175-188 s); per-seat hub note instants are not in this clone (tier B), so the
two clocks are never paired per seat here.

**Bands.**

- **Landing pass (tier C):** maximal runs with committer gap <= 60 s. Wave 20
  is a single pass: span 10 s, largest gap 3 s.
- **Filed cohort (tier D, row-id chars 2-13 as YYMMDDHHMMSS):** three filing
  instants - 12:13:50-55Z (git23, git26, git30, n=3), 12:42:38Z (git28, n=1),
  14:51:09Z (git29, n=1). All five rows come from fills filed on 2026-12-14;
  no fresh fill landed in this wave.
- **Deliverable kind (tier C, from `git show --numstat`):** study-markdown only
  (all paths under `studies/`), test-only (all paths under `tests/`),
  plan-docs only (all paths under `docs/`).
- **Subject family (tier C):** `SL-GOAL study` vs `SL-PLAN` vs other.
- **Mechanism (prior definitions):** parent count 1 = squash-form, >1 = merge;
  commits-per-row on main; author==committer (identity and time, the
  lander-stamp rule); `(#NNN)` GitHub suffix in the subject.
- **Evidence visibility (same cross as the prior studies):** squash-visible =
  row token in a first-parent main subject; branch-visible = a distinct
  non-main commit in `git log --all` carrying the full row token, or a
  `burst/<row>` ref in `git for-each-ref`; squash-only / Both = that cross.
- **Sizes:** files and insertions/deletions per squash commit vs its single
  parent (`git show --numstat`).
- **Time fields:** committer time (tier C, `%cI` to UTC); filed time (tier D);
  hub window (tier B); freeze HEAD.

**Comparators (cited, not re-measured):** wave-1 n=70, wave-2 n=14, wave-6
n=13 and wave-7 n=15 numbers from the four landed carriers below; no lineage
or era re-census here (allocation: gap-only, wave slice only).

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure | Wave 20 (this study) | Wave 7 (cited) | Wave 6 (cited) | Wave 2 (cited) | Wave 1 (cited) |
|---|---|---|---|---|---|
| Landings (n) | 5 | 15 | 13 | 14 | 70 |
| Single-parent (squash-form) | 5/5 = 100% | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Merges | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 (0/2202 lineage) |
| Commits per row on main = 1 | 5/5 rows | 15/15 rows | 13/13 rows | 14/14 rows | 70/70 rows |
| Author = committer (identity + time) | 5/5 | 15/15 | 13/13 | 14/14 | lander-stamp rule |
| `(#NNN)` subject suffix | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |
| Squash-visible (main subject token) | 5/5 = 100% | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Branch-visible (distinct non-main `--all` commit) | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |
| `burst/<row>` ref present in clone | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 wave rows |
| Squash-only | 5/5 = 100% | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Both | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |
| Double landings (row token -> >1 commit) | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |

Wave 20 adds a fifth independent 100% squash-form / 100% squash-only slice at
a disjoint window (15:28Z, after wave 7's 11:58Z); the four cited waves total
112/112 and this wave 5/5, each measured independently, 117/117 cumulative.
The 5 wave-20 commits are one linear chain (`fd10910`'s parent is the wave-7
study's freeze HEAD `d80040d`; each later commit's parent is the previous
one), so the batch is 5 stacked single-parent commits, not 5 merges.

### Pace: wave 20 is the tightest window measured - one 10-second pass

| Measure | Wave 20 | Wave 7 (cited) | Wave 2 (cited) | Wave 6 (cited) |
|---|---|---|---|---|
| Span, first to last landing | 10 s | 47 s | 60 s | 1786 s (29 min 46 s) |
| Inter-squash gap, median / mean / max | 2.5 s / 2.5 s / 3 s | 2 s / 3.36 s / 10 s | 4 s / 4.62 s / 10 s | 7 s / 148.83 s / 852 s |
| Passes at >60 s gap | 1 | 1 | 1 | 3 |
| Within-pass span | 10 s (n=5) | 47 s (n=15) | 60 s (n=14) | 75 s (n=6), 35 s (n=4), 9 s (n=3) |

Gaps in committer order (s): `[2, 3, 3, 2]`. Five landings in ten seconds is
the tightest of the five measured windows; wave 7 (47 s, one pass) and wave 2
(60 s, one pass) were wider sweeps and wave 6 was three passes over 29 min
46 s with 815 s and 852 s idle gaps. Pooling "waves" as one pace would
misprice both shapes.

### Deliverable-kind, subject and seat share

| Share | Wave 20 n | Wave 20 share | Wave 7 cited n | Wave 7 cited share | Wave 6 cited share |
|---|---:|---:|---:|---:|---:|
| Study-markdown only (`studies/`) | 5 | 100.0% | 9 | 60.0% | 38.5% |
| Test-only (`tests/`) | 0 | 0% | 4 | 26.7% | 61.5% |
| Plan-docs only (`docs/`) | 0 | 0% | 2 | 13.3% | 0% |
| **Total** | **5** | **100%** | **15** | **100%** | 100% |

Subject family, wave 20: `SL-GOAL study` 5/5 = 100% (wave 7 cited: 13/15 =
86.7% plus 2/15 `SL-PLAN`). Wave 20 is the first measured wave in which the
subject family and the deliverable kind agree 5/5 - wave 7 (cited) had 13
`SL-GOAL study` subjects but only 9 study-markdown files, so subject family
is still not a predictor; classify from paths.

Per-seat share, wave 20: 5 distinct seats carry 5 rows, one each (20.0% per
seat), 0 double landings. Wave 7 (cited) had git6 carrying 2/15 = 13.3% and
wave 6 (cited) one row per seat; "one row per seat per wave" is therefore
observed, not an invariant.

Lineage note (this slug's own share): 1/5 = 20.0% of the wave-20 batch is the
squash/share carrier itself - `e2be85b` lands `studies/git26-squash-share-wave7-1214.md`,
389 insertions, the largest commit of the batch. The wave-20 batch lands
directly on the wave-7 study's freeze HEAD (`d80040d` is `fd10910`'s parent,
0 intervening commits): each new squash/share study begins exactly where the
previous one froze.

Sizes, wave 20: files per squash commit median 1, mean 1.0, range 1-1.
Insertions per squash: median 315, mean 303.0, range 169-389. Deletions 0 in
5/5. Wave 7 (cited): median 198, mean 246.2, range 86-414; wave 6 (cited):
median 319, mean 325.0, range 139-550; wave 2 (cited): median 417.0, mean
363.6, range 3-680; wave 1 (cited): median 188, range 2-511.

### Filed -> squash lag, by cohort

| Band | n | Median lag | Range |
|---|---:|---:|---:|
| 12:13:50-55Z cohort (fills of 12:13Z) | 3 | 194.42 min | 194.32-194.57 min |
| 12:42:38Z cohort | 1 | 165.73 min | 165.73 min |
| 14:51:09Z cohort | 1 | 37.12 min | 37.12 min |
| **All wave 20** | **5** | **194.32 min** | **37.12-194.57 min** |
| Wave 7 (cited) | 15 | 24.2 min | 23.3-214.5 min |
| Wave 6 (cited) | 13 | 111.1 min | 20.9-169.1 min |
| Wave 2 (cited) | 14 | 107.3 min | 21.3-108.0 min |
| Wave 1 (cited) | 70 | 927.5 min | 20.6-1092.2 min |

The lag is cohort-determined and bimodal again, but the mix is inverted: no
fresh fill landed in wave 20, so 3/5 rows are ~3.2 h old at landing and the
pooled median (194.32 min) is a genuine wait, whereas wave 7's pooled 24.2 min
median was an artefact of 8/15 fresh fill18 rows. The same rule reads both:
quote the cohort mix with any median lag.

Hub-vs-git offset, wave 20 (tier B vs tier C): hub first 15:30:51Z is 157 s
after the first git squash; hub last 15:31:09Z is 165 s after the last (wave 7
cited: 188 s and 175 s). The hub span (18 s) is longer than the git span
(10 s) here, while wave 7's hub span (34 s) was shorter than its git span
(47 s) - the hub window is not a function of the git window; never derive one
from the other.

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files | Insertions | Deliverable |
|---|---|---|---|---|---:|---:|---:|---|
| 15:28:14Z | `fd10910` | git30 | `t_261214121355923ad0` | 12:13:55Z | 194.3 | 1 | 327 | study-md |
| 15:28:16Z | `4ad3eac` | git29 | `t_261214145109d1f6ae` | 14:51:09Z | 37.1 | 1 | 315 | study-md |
| 15:28:19Z | `e2be85b` | git26 | `t_261214121354d945c7` | 12:13:54Z | 194.4 | 1 | 389 | study-md |
| 15:28:22Z | `b44780f` | git28 | `t_261214124238911e41` | 12:42:38Z | 165.7 | 1 | 315 | study-md |
| 15:28:24Z | `3869654` | git23 | `t_261214121350674b10` | 12:13:50Z | 194.6 | 1 | 169 | study-md |

Full 40-char SHAs in committer order:
`fd10910fa8a5b9769abbddb057a422a4f439f4e8` (git30),
`4ad3eac3bd2c438de56e20c2b0165d229c108f80` (git29),
`e2be85bd1ca642d6fc21b482a741485c356cfbf4` (git26),
`b44780f535f7d9e74d96fadf7af6104e6539a3e2` (git28),
`3869654bf4b65970ee27d2b7cbf7c794e0a904a3` (git23).

Sub-band check: all three filing cohorts, the single subject family and the
single deliverable kind read squash-form 5/5 and squash-only 5/5; no band
moves the mechanism. The batch's variation is all in pace (10 s), lag
(37.12-194.57 min, cohort-bimodal) and size (169-389 insertions), not in
landing mode.

## Findings

1. **Wave 20 is the fifth independent wave with a 100% squash-form share.**
   5/5 single-parent, 1 commit/row, 0 merges, 0 `(#NNN)`, author==committer
   5/5. With the cited wave-1 (70/70), wave-2 (14/14), wave-6 (13/13) and
   wave-7 (15/15), the squash SHA is the only SHA resolving for 117/117
   landed rows across five disjoint 2026-12-14 windows (04:02-06:55Z,
   08:43-08:44Z, 10:43-11:13Z, 11:58Z, 15:28Z).
2. **Evidence visibility is still freeze-relative.** 0/5 branch-visible and
   0/5 `burst/<row>` refs at HEAD `f1e3b3c` (2026-12-14T16:58:34Z), measured
   1 h 30 min 10 s after the last wave-20 commit (0/248 refs match any of the
   5 row tokens). The 0 share means "nothing citable remains in-clone", not
   "no builder branch existed".
3. **Wave 20 is the tightest landing pass measured.** One 10 s pass, gaps
   2-3 s (median 2.5 s), 5 landings. Wave 7 (cited) was 47 s and wave 2
   (cited) 60 s, also single-pass; wave 6 (cited) was 3 passes over 29 min
   46 s. Pace is a per-wave fact.
4. **Wave 20 is pure study-md with one row per seat.** 5/5 study-md (wave 7
   cited: 9 study-md / 4 test-only / 2 plan-docs with git6 at 2/15). Wave 20
   is also the first window where subject family (5/5 `SL-GOAL study`) and
   deliverable kind (5/5 study-md) agree - the agreement is a fact of this
   wave, not a rule (wave 7's 13 study-subject rows were 9 study-md files).
5. **Lag is cohort-determined, and this wave's mix is old-skewed.** 3/5 rows
   filed 12:13:50-55Z land after a median 194.42 min; the lone fresh-ish row
   (filed 14:51:09Z) lands in 37.12 min. Wave 7's pooled 24.2 min median came
   from 8/15 fresh rows; wave 20's 194.32 min median comes from 0/5 fresh
   rows. Same rule, opposite direction.
6. **The squash/share measurement chain is continuous.** Wave 20's first
   landing's parent is the wave-7 study's freeze HEAD `d80040d`
   (2026-12-14T14:43:10Z, 0 intervening commits), and 1/5 of the wave is the
   wave-7 squash/share study itself. No gap sits between the freeze of one
   carrier and the first landing it later cites.
7. **No double landing.** Each of the 5 row tokens resolves to exactly one
   commit in `git log --all`; `--grep` subject search returns 1 and
   first-parent main search 1 for each token.

## Ranked recipe (deciding numbers; winner first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Cite by claim kind, always labelled** (reaffirmed from all four predecessors): landed/on-main claims cite `landed_sha=<squash full40>` + row id; tested claims cite labelled `ready_sha=<branch sha12>`; never substitute one for the other. | Wave 20: squash-visible 5/5, branch-visible 0/5, merges 0/5, 1 commit/row 5/5. Plus the cited wave-1 70/70, wave-2 14/14, wave-6 13/13 and wave-7 15/15: the squash SHA is the only SHA resolving for 117/117 landed rows on 2026-12-14. |
| 2 | **Persist the `(ready_sha, landed_sha, row)` triple at landing time, before any branch ref or builder commit is pruned.** | At freeze `f1e3b3c` (2026-12-14T16:58:34Z), 1 h 30 min 10 s after the last wave-20 commit, branch visibility is 0/5 and `burst/<row>` refs 0/5 (0/248 refs match the 5 row tokens). Retention is not a storage guarantee, and a late freeze cannot reconstruct it. |
| 3 | **Record deliverable kind and per-seat share per wave; never infer them from the subject family.** | Wave 20: 5 subjects = 5 `SL-GOAL study` and 5 files = 5 study-md (agree); wave 7 (cited): 13 `SL-GOAL study` subjects -> 9 study-md / 4 test-only / 2 plan-docs, git6 = 2/15 (13.3%); wave 6 (cited): one row per seat. |
| 4 | **Split by landing pass before any pace claim, and do not assume a wave is multi-pass.** A wave can be one tight sweep or several passes over different filing cohorts. | Wave 20: 1 pass, span 10 s, gaps 2-3 s (median 2.5 s); wave 7 (cited): 1 pass, 47 s, gaps 1-10 s; wave 2 (cited): 1 pass, 60 s; wave 6 (cited): 3 passes, span 1786 s, gaps 815/852 s. |
| 5 | **Band lag and share claims by filed cohort and quote the freeze HEAD + window.** A bare "median lag" or "squash-only share" without them is not a measurement. | Wave 20 lag: 12:13:50-55Z cohort median 194.42 min (n=3, 194.32-194.57), 12:42:38Z n=1 165.73, 14:51:09Z n=1 37.12; pooled median 194.32. Wave 7 (cited): fresh 24.0 min (n=8, 23.3-24.2) vs older 158.6 min (n=7, 95.6-214.5); pooled 24.2. Both shares are retention-driven; mechanism stayed 0 merges throughout. |
| 6 (REJECTED) | **Infer landing mode from subject tokens (`(#NNN)`, the word squash) or branch-ref presence.** | Wave 20 has 0/5 `(#NNN)` and 0/5 branch refs yet is 5/5 single-parent squash-form. Both signals read "absent" on a pure squash batch; parent count + commits/row + author==committer classify. |

Winner: rule 1. It is the only citation form that resolves for all 117 rows
across the five measured 2026-12-14 waves; rule 6 is rejected on measurement,
not taste.

## Limits and unscanned scope

- **Evidence visibility is freeze-relative.** Branch-visible and Both shares
  are measured in this clone at HEAD `f1e3b3c` (2026-12-14T16:58:34Z) only,
  1 h 30 min 10 s after the last wave-20 commit. The in-clone 0/5 means
  "nothing citable remains in-clone"; it does not measure how many builder
  branches existed at landing.
- **Hub note text unscanned.** READY/LANDED note SHA spellings and per-seat
  hub instants are not in this clone. The hub window 2026-12-14T15:30:51-15:31:09Z
  and the proofs-PASS note are tier B from the brief; no per-row hub lag is
  computed, and the hub span is not derived from the git span (they disagree
  in direction between wave 7 and wave 20).
- **Parent count alone separates merge from linear**, not squash-collapse from
  rebase-replay. The squash-form call is joint: single parent + exactly 1
  commit/row + preserved row-token subject + author==committer (5/5 on every
  element).
- **Deliverable kind is read from paths, not from intent.** A test-only commit
  can carry a study slug (4/15 in wave 7, cited); wave 20 classifies by the
  files the squash touches, which is the only in-clone evidence.
- **Small n.** n=5: one row is 20 pp of any share. The 100% shares can only be
  read together with the cited 112/112, not alone.
- **Landed cohort is circular for landing rates.** All 5 rows are in the set
  because they landed; nothing here estimates a branch->land probability.
- **Wave slice only.** No lineage, day or era re-census was run for this row
  (allocation: gap-only). Prior lineage numbers (0 merges / 2202; Both
  121/2075 = 5.8%) are cited as reported at HEAD `04bd28e` on 2026-12-14, not
  re-measured. The 12 landings between the last wave-20 commit and this freeze
  are freeze context only, not census.
- **Carrier gap between waves.** Searched 2026-12-14 this run: no squash/share
  carrier for waves 8-19 is present in this clone's `studies/` or `tests/`
  (only `studies/git28-squash-share-wave6-1214.md`,
  `studies/git26-squash-share-wave7-1214.md`,
  `tests/test_git28_squash_share_wave2_1214.py`,
  `tests/test_git28_lander_squash_share_1214.py`). The citation chain jumps
  wave-7 -> wave-20; whether waves 8-19 had carriers elsewhere is unscanned.
- **Single wave, single date (2026-12-14).** Span, gap, composition and lag
  describe this one batch's three filing cohorts; synchrony against other
  same-day batches is another seat's allocation and is not duplicated.
- **Unscanned:** commits on other refs after the 16:58:34Z freeze, true
  builder-branch SHAs behind each squash, and any hub SEEN/READY/FIX text.
  `git for-each-ref` at this freeze shows 0 `burst/<row>` refs for the 5
  wave-20 rows (0/248 refs match any of the 5 row tokens).
- No code was changed by this row; the brief limits the change to this one
  study file.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_2612141540377b13bb` (hub wave-20 landing window
  2026-12-14T15:30:51-15:31:09Z; 5 landed seats git23,26,28,29,30; proofs
  PASS; scoped landed >=1764) - 2026-12-14 - row brief.
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC),
  parent lists, author/committer identities, subjects, numstats,
  `git for-each-ref` and `git rev-list` counts in this checkout at HEAD
  `f1e3b3c` (2026-12-14T16:58:34Z) - 2026-12-14 - this repo, recomputed this
  run.
- method: git26 squash-share wave-7 study (n=15, 15/15 single-parent, 15/15
  squash-only at HEAD `d80040d`; landed as `e2be85b`
  2026-12-14T15:28:19Z inside the wave-20 batch; span 47 s, 1 pass; lag
  median 24.2 min; study-md 9/15) - 2026-12-14 -
  `studies/git26-squash-share-wave7-1214.md:126-222`.
- method: git28 squash-share wave-6 study (n=13, 13/13 single-parent, 13/13
  squash-only at HEAD `f8b0d92`, window 10:43:21-11:13:07Z; span 1786 s,
  3 passes; lag median 111.1 min; median insertions 319) - 2026-12-14 -
  `studies/git28-squash-share-wave6-1214.md:120-222`.
- method: git28 squash-share wave-2 study (n=14, 14/14 single-parent, 14/14
  squash-only at HEAD `69a590d`, landed `75acc2a` 2026-12-14T10:44:21Z;
  window 08:43:50-08:44:50Z; span 60 s; lag median 107.3 min; median
  insertions 417.0) - 2026-12-14 -
  `tests/test_git28_squash_share_wave2_1214.py:140-221`.
- method: git28 lander squash-share wave-1 study (n=70, 70/70 single-parent,
  70/70 squash-only at HEAD `04bd28e`, window 04:02:36-06:55:57Z; 0 merges /
  2202 lineage; Both 121/2075 = 5.8%; era bands) - 2026-12-14 -
  `tests/test_git28_lander_squash_share_1214.py:140-221,286-289`.
- method: evidence-SHA discipline study (three-SHA taxonomy; linear/squash
  landing; READY SHA never the landed SHA) - 2026-12-11 -
  `studies/evidence-sha-discipline-1210.md:107-117,156`.
- method: batch landing synchrony carrier (batch committer window and
  author==committer stamp rule) - 2026-12-14 -
  `tests/test_git41_batch_landing_synchrony_1214.py`.
- method: landed-row file counts carrier (per-seat commit/file table; builder
  branches pruned before freeze) - 2026-12-14 -
  `tests/test_git44_landed_row_file_counts_1214.py`.
- tool: study freshness checker used by the brief CHECK - 2026-12-14 -
  `tools/study_freshness_check.py`.
- tool: `tools/test_study_door.py` named by the kit preamble, re-measured
  ABSENT in this clone - 2026-12-14 - `tools/` listing.

In-threshold tally: 11 dated sources, all 2026-12-11 to 2026-12-14, inside the
60-day tool window at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git26-squash-share-wave20-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave20-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-squash-share-wave20-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14, in this worktree:

- Brief CHECK: exit 0; dated-line count 47 (>= 5);
  `python3 -m pytest -q` last line `5709 passed, 4 skipped, 407 xfailed in
  80.29s (0:01:20)` (0 failed).
- Freshness: `studies/git26-squash-share-wave20-1214.md: dated=18
  oldest=2026-12-11 reference=2026-12-14`, exit 0 (no STALE line).
- Independent git re-verification (checker, not read from this file): 5/5 one
  parent, 5/5 author==committer identity+time, numstat 1 file / 0 deletions
  with insertions 327/315/389/315/169; committer UTC 15:28:14/16/19/22/24Z;
  parent chain 3869654 -> b44780f -> e2be85b -> 4ad3eac -> fd10910 -> d80040d;
  each of the 5 row tokens in exactly 1 `--all` commit subject, exactly 1 main
  first-parent subject, 0 refs of 248 total; `d80040d..fd10910` = 1,
  `3869654..f1e3b3c` = 12; all four comparator carriers present in tree.

`git status --short` before commit shows only this new study file untracked
plus the pre-existing harness `opencode.json` modification, which is restored
and never staged.