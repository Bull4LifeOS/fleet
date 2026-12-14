# SL-GOAL study: git26 squash-share-wave7 - squash form, evidence and composition share in the wave-7 landings (fill23 cycle396)

Slug: `git26-squash-share-wave7-1214` · Seat: git26 · Row: `t_261214121354d945c7`
(SL-GOAL fill23 cycle396) · Study date: 2026-12-14.

FILES: studies/git26-squash-share-wave7-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git26-squash-share-wave7-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git26-squash-share-wave7-1214.md` -> 0 lines.
The pre-existing harness `opencode.json` modification (present before this
row's first edit) is outside this row's brief, is restored before commit, and
is never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked
  rule: in the 15 wave-7 landings (hub 2026-12-14T12:01:09-43Z; git image
  2026-12-14T11:58:01-48Z), what share is squash-form, what share carries
  squash-only evidence in-clone, what is the deliverable/seat share and pace,
  and does wave 7 differ from the cited wave-1 (n=70), wave-2 (n=14) and
  wave-6 (n=13) shares? Done-when: question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope, >=5 dated citations, only this file
  changed, suite green.
- **BEST:** Extend the three landed squash/share carriers instead of
  rebuilding them: wave-1 (`tests/test_git28_lander_squash_share_1214.py`, row
  `t_261214065651f2f177`, 2026-12-14; 70/70 single-parent, 70/70 squash-only
  at HEAD `04bd28e`, window 04:02:36-06:55:57Z), wave-2
  (`tests/test_git28_squash_share_wave2_1214.py`, landed `75acc2a`,
  2026-12-14T10:44:21Z; 14/14, 14/14 at HEAD `69a590d`, window
  08:43:50-08:44:50Z), and wave-6
  (`studies/git28-squash-share-wave6-1214.md`, landed `75acc2a`'s sibling at
  `e5d4fb5`; 13/13, 13/13 at HEAD `f8b0d92`, window 10:43:21-11:13:07Z). Gap
  owned here: the wave-7 batch's own form/evidence/composition shares, pace,
  and cohort lag under the same definitions and freeze discipline.
- **DATA:** Measured 2026-12-14 in this checkout at HEAD `d80040d`
  (committer 2026-12-14T09:43:10-05:00 = 14:43:10Z) from
  `git log --first-parent` / `--all`, `git show --numstat`, `git
  for-each-ref`, and parent/identity/subject fields (tier C, `%cI` converted
  to UTC). Filed times decoded from row-id prefixes (tier D). Hub landing
  window 2026-12-14T12:01:09-43Z is brief-supplied (tier B); per-seat hub note
  instants are not in this clone.
- **PLAN:** (1) stand-down above; (2) reconstruct the 15-landing wave-7 batch
  from committer times; (3) classify mechanism (parent count, commits/row,
  author==committer, subject pattern), evidence visibility (squash-only /
  Both under the prior definitions), deliverable kind (study-md / test-only /
  plan-docs) and per-seat share; (4) band by filing cohort and landing pass;
  (5) compare only against the cited wave-1/2/6 numbers; (6) ranked recipe
  with deciding numbers; (7) limits; (8) checker runs the brief CHECK,
  freshness and full suite.
- **DONE-10/10:** every Done-when line above is met with its check's own
  output recorded in CHECK output below; any line the clone cannot support is
  marked unscanned, not claimed.

Note on form: the kit preamble names `tools/test_study_door.py` as the
FIRST-GO check; that path does not exist in this clone (measured 2026-12-14:
`tools/` holds no such file). The sibling 2026-12-14 studies use the embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is
claimed.

## Question

The burst lander puts one single-parent commit on main per landed row (the
squash SHA); the builder's branch head quoted in the READY note is a different
SHA. The three landed squash/share predecessors measured that split and the
in-clone evidence share for wave 1 (70/70 at HEAD `04bd28e`), wave 2 (14/14 at
HEAD `69a590d`) and wave 6 (13/13 at HEAD `f8b0d92`), all 2026-12-14. This
study is the wave-7 slice only, gap-only against all three: for the 15 rows
whose hub LANDED stamps fall in 2026-12-14T12:01:09-43Z (git image
11:58:01-48Z), what share of landings is squash-form, what share carries
squash-only evidence in this clone today, how is the batch composed by
deliverable kind and seat, how broken up was the landing pass, and which SHA
remains the durable citation?

## Method

**Row set (primary, tier C git + tier B hub), n=15.** Every first-parent
commit with committer time in [2026-12-14T11:58:01Z, 2026-12-14T11:58:48Z] -
the git-side image of the brief's window. The 15 commits name 15 distinct row
tokens and 14 distinct seats: git9, git41, git50, git5, git6, git2, git15,
git30, git17, git26, git6, git21, git23, git8, git24 in committer order.
Freeze: HEAD `d80040d` (2026-12-14T14:43:10Z), 2 h 44 min 22 s after the last
wave-7 commit. The brief states the landings at 12:01:09-43Z while the
committer window here is 11:58:01-48Z, a ~3 min offset consistent with the
hub-note trail the cited wave-2 and wave-6 carriers recorded; per-seat hub
note instants are not in this clone (tier B), so the two clocks are never
paired per seat here.

**Bands.**

- **Landing pass (tier C):** maximal runs with committer gap <= 60 s. Wave 7
  is a single pass: span 47 s, largest gap 10 s, so even a >20 s split reads
  one pass.
- **Filed cohort (tier D, row-id chars 2-13 as YYMMDDHHMMSS):** six filing
  instants. Fresh fill18 cohort filed 2026-12-14T11:34:28-49Z (n=8:
  git2 11:34:28, git5 11:34:29, git21 11:34:31, git23 11:34:34, git24
  11:34:37, git26 11:34:40, git30 11:34:45, git50 11:34:49). Older cohorts:
  10:22:28Z (git41, n=1), 09:23:33Z (git9 + git6 plan, n=2), 09:19:39-43Z
  (git6 test + git8, n=2), 08:43:38Z (git15, n=1), 08:24:01Z (git17, n=1).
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

**Comparators (cited, not re-measured):** wave-1 n=70, wave-2 n=14 and wave-6
n=13 numbers from the three landed carriers below; no lineage or era re-census
here (allocation: gap-only, wave slice only).

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure | Wave 7 (this study) | Wave 6 (cited) | Wave 2 (cited) | Wave 1 (cited) |
|---|---|---|---|---|
| Landings (n) | 15 | 13 | 14 | 70 |
| Single-parent (squash-form) | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Merges | 0/15 | 0/13 | 0/14 | 0/70 (0/2202 lineage) |
| Commits per row on main = 1 | 15/15 rows | 13/13 rows | 14/14 rows | 70/70 rows |
| Author = committer (identity + time) | 15/15 | 13/13 | 14/14 | lander-stamp rule |
| `(#NNN)` subject suffix | 0/15 | 0/13 | 0/14 | 0/70 |
| Squash-visible (main subject token) | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Branch-visible (distinct non-main `--all` commit) | 0/15 | 0/13 | 0/14 | 0/70 |
| `burst/<row>` ref present in clone | 0/15 | 0/13 | 0/14 | 0/70 wave rows |
| Squash-only | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Both | 0/15 | 0/13 | 0/14 | 0/70 |
| Double landings (row token -> >1 commit) | 0/15 | 0/13 | 0/14 | 0/70 |

Wave 7 adds a fourth independent 100% squash-form / 100% squash-only slice at
a disjoint window (11:58Z, after wave 6's 11:13Z freeze); the three cited waves
total 97/97 and this wave 15/15, each measured independently.

### Pace: wave 7 is one tight 47-second pass

| Measure | Wave 7 | Wave 6 (cited) | Wave 2 (cited) |
|---|---|---|---|
| Span, first to last landing | 47 s | 1786 s (29 min 46 s) | 60 s |
| Inter-squash gap, median / mean / max | 2 s / 3.36 s / 10 s | 7 s / 148.83 s / 852 s | 4 s / 4.62 s / 10 s |
| Passes at >60 s gap | 1 | 3 | 1 |
| Within-pass span | 47 s (n=15) | 75 s (n=6), 35 s (n=4), 9 s (n=3) | 60 s (n=14) |

Gaps in committer order (s): `[3, 1, 10, 2, 10, 2, 2, 2, 2, 2, 2, 3, 3, 3]`.
Every gap is <=10 s; the whole batch lands in less than a minute, so wave 7 is
a single sweep, not the three-pass shape wave 6 showed. A "wave" is therefore
not a fixed number of passes: the same lander produced one 47 s pass (wave 7),
one 60 s pass (wave 2) and three passes over 29 min 46 s (wave 6) on one day.

### Deliverable-kind and seat share

| Share | Wave 7 n | Wave 7 share | Wave 6 cited n | Wave 6 cited share |
|---|---:|---:|---:|---:|
| Study-markdown only (`studies/`) | 9 | 60.0% | 5 | 38.5% |
| Test-only (`tests/`) | 4 | 26.7% | 8 | 61.5% |
| Plan-docs only (`docs/`) | 2 | 13.3% | 0 | 0% |
| **Total** | **15** | **100%** | **13** | **100%** |

Subject family, wave 7: `SL-GOAL study` 13/15 = 86.7%, `SL-PLAN` 2/15 =
13.3%, other 0/15. Every one of the 15 subjects names a row token and a
`burst agent gitN`, so subject family alone does not tell the deliverable: 13
`SL-GOAL study` rows split 9 study-markdown + 4 test-only.

Per-seat share, wave 7: 14 distinct seats carry 15 rows. git6 carries 2/15
= 13.3% (rows `t_261214091939141a65` test-only and `t_261214092333d1b88a`
plan-docs, 20 s apart); each of the other 13 seats carries 1/15 = 6.7%. Wave 6
had exactly one row per seat (13 seats, 13 rows, 0 double landings), so "one
row per seat per wave" is not an invariant.

Sizes, wave 7: files per squash commit median 1, mean 1.07, range 1-2 (the two
plan commits each touch two `docs/next_rows/` files; every other commit
touches one). Insertions per squash: median 198, mean 246.2, range 86-414.
Deletions 0 in 15/15. By deliverable: study-markdown median 197 (n=9,
range 158-378), test-only median 382.5 (n=4, range 254-414), plan-docs median
96.5 (n=2, range 86-107). Wave 6 (cited) insertions median 319, mean 325.0,
range 139-550; wave 2 (cited) median 417.0, mean 363.6, range 3-680.

### Filed -> squash lag, by cohort

| Band | n | Median lag | Range |
|---|---:|---:|---:|
| Fresh fill18 cohort (filed 11:34:28-49Z) | 8 | 24.0 min | 23.3-24.2 min |
| Older cohorts (filed 08:24-10:22Z) | 7 | 158.6 min | 95.6-214.5 min |
| **All wave 7** | **15** | **24.2 min** | **23.3-214.5 min** |
| Wave 6 (cited) | 13 | 111.1 min | 20.9-169.1 min |
| Wave 2 (cited) | 14 | 107.3 min | 21.3-108.0 min |
| Wave 1 (cited) | 70 | 927.5 min | 20.6-1092.2 min |

The lag is cohort-determined and bimodal. The eight fresh fill18 rows land in
23.3-24.2 min (a 0.9 min spread); the seven older rows land in 95.6-214.5 min.
The 24.2 min pooled median is an artefact of 8/15 being fresh, not a
wave-wide speed: wave 6's 111.1 min median was likewise a cohort mix.

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files | Insertions | Deliverable |
|---|---|---|---|---|---:|---:|---:|---|
| 11:58:01Z | `23bcb00` | git9 | `t_26121409233367b5c8` | 09:23:33Z | 154.5 | 2 | 86 | plan-docs |
| 11:58:04Z | `423cf9b` | git41 | `t_2612141022289f38e1` | 10:22:28Z | 95.6 | 1 | 197 | study-md |
| 11:58:05Z | `a05660b` | git50 | `t_261214113449509e6b` | 11:34:49Z | 23.3 | 1 | 158 | study-md |
| 11:58:15Z | `f7e85c2` | git5 | `t_2612141134295e4e91` | 11:34:29Z | 23.8 | 1 | 171 | study-md |
| 11:58:17Z | `9ce9007` | git6 | `t_261214091939141a65` | 09:19:39Z | 158.6 | 1 | 375 | test-only |
| 11:58:27Z | `dbbd9a9` | git2 | `t_261214113428799680` | 11:34:28Z | 24.0 | 1 | 179 | study-md |
| 11:58:29Z | `664e676` | git15 | `t_2612140843380624d6` | 08:43:38Z | 194.8 | 1 | 414 | test-only |
| 11:58:31Z | `e223182` | git30 | `t_26121411344549c20c` | 11:34:45Z | 23.8 | 1 | 271 | study-md |
| 11:58:33Z | `5b9d886` | git17 | `t_26121408240197b49c` | 08:24:01Z | 214.5 | 1 | 390 | test-only |
| 11:58:35Z | `547a293` | git26 | `t_26121411344015f7f8` | 11:34:40Z | 23.9 | 1 | 343 | study-md |
| 11:58:37Z | `02c982e` | git6 | `t_261214092333d1b88a` | 09:23:33Z | 155.1 | 2 | 107 | plan-docs |
| 11:58:39Z | `4c23860` | git21 | `t_261214113431eb534f` | 11:34:31Z | 24.1 | 1 | 198 | study-md |
| 11:58:42Z | `d5c86de` | git23 | `t_261214113434658719` | 11:34:34Z | 24.1 | 1 | 172 | study-md |
| 11:58:45Z | `06362ae` | git8 | `t_261214091943e44c84` | 09:19:43Z | 159.0 | 1 | 254 | test-only |
| 11:58:48Z | `9634ba6` | git24 | `t_26121411343729bf0d` | 11:34:37Z | 24.2 | 1 | 378 | study-md |

Full 40-char SHAs in committer order:
`23bcb00debc8eae9e3a49722893a0e0e4d68b9cd` (git9),
`423cf9beec67dd12ec626cfe347708bc119b13a1` (git41),
`a05660b00b38aeb2a122d40ce813b41d7c616150` (git50),
`f7e85c23798b96e7629856bacf353bd734989847` (git5),
`9ce90073c7f6ee6fe15a561a0172ea7aba0eb4e7` (git6),
`dbbd9a9c0bd2c4641b6969948286a8441c68e31c` (git2),
`664e676fb88f54a8a1e91824201767034995518b` (git15),
`e2231824f68fdaf617e13d667c8bfd0f1caed533` (git30),
`5b9d88692e596ddb31cde1d1658b274a769848ad` (git17),
`547a293f30841caf3dcec7bc42584291af1ed271` (git26),
`02c982eef44bb2567671bc70affdea21d02b9c34` (git6),
`4c2386002023664ac443fcb54f8d876c59c6461b` (git21),
`d5c86de78dab3c96208ad53b533c134791f59c3c` (git23),
`06362ae6c67e6e815fd47eeabe5c0bbe5c429244` (git8),
`9634ba6f3930ae4a03a77d5e8f08abd6ea56d844` (git24).

Sub-band check: every filing cohort, both subject families and all three
deliverable kinds read squash-form 15/15 and squash-only 15/15; no band moves
the mechanism. The batch's variation is all in pace (one 47 s pass), lag
(23.3-214.5 min, cohort-bimodal) and composition (9/4/2 deliverable split,
one double-row seat), not in landing mode.

## Findings

1. **Wave 7 is the fourth independent wave with a 100% squash-form share.**
   15/15 single-parent, 1 commit/row, 0 merges, 0 `(#NNN)`, author==committer
   15/15. With the cited wave-1 (70/70), wave-2 (14/14) and wave-6 (13/13),
   the squash SHA is the only SHA resolving for 112/112 landed rows across
   four disjoint 2026-12-14 windows (04:02-06:55Z, 08:43-08:44Z,
   10:43-11:13Z, 11:58Z).
2. **Evidence visibility is still freeze-relative.** 0/15 branch-visible and
   0/15 `burst/<row>` refs at HEAD `d80040d`, measured 2 h 44 min after the
   last wave-7 commit. The 0 share means "nothing citable remains in-clone",
   not "no builder branch existed"; the longer freeze makes this a weaker
   retention reading than wave 6's same-minute freeze, and it is reported as
   such.
3. **Wave 7 is one tight pass, not the wave-6 three-pass shape.** One 47 s
   pass, gaps 1-10 s (median 2 s, mean 3.36 s). Wave 2 was also a single pass
   (60 s) but wave 6 was three passes over 29 min 46 s with 815 s and 852 s
   idle gaps. Pooling "waves" as one pace would misprice both shapes.
4. **A wave is mixed by deliverable and can double-assign a seat.** The 15
   subjects are 13 `SL-GOAL study` + 2 `SL-PLAN`, but the actual files are 9
   study-markdown (60.0%), 4 test-only (26.7%) and 2 plan-docs (13.3%). git6
   carries 2/15 = 13.3% of the batch while 13 seats carry 6.7% each. Wave 6
   was 5 study-md / 8 test-only with one row per seat. State deliverable kind
   and seat share per wave; do not infer them from the subject family.
5. **Lag is cohort-determined, not wave-determined.** The eight fill18 rows
   filed 11:34:28-49Z land in 23.3-24.2 min; the seven older rows filed
   08:24-10:22Z land in 95.6-214.5 min. The pooled 24.2 min median is a
   composition fact (8 fresh of 15), exactly as wave 6's 111.1 min median was.
6. **No double landing.** Each of the 15 row tokens resolves to exactly one
   commit in `git log --all`; git6's two rows are two distinct row tokens, not
   one row landed twice.

## Ranked recipe (deciding numbers; winner first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Cite by claim kind, always labelled** (reaffirmed from all three predecessors): landed/on-main claims cite `landed_sha=<squash full40>` + row id; tested claims cite labelled `ready_sha=<branch sha12>`; never substitute one for the other. | Wave 7: squash-visible 15/15, branch-visible 0/15, merges 0/15, 1 commit/row 15/15. Plus the cited wave-1 70/70, wave-2 14/14 and wave-6 13/13: the squash SHA is the only SHA resolving for 112/112 landed rows on 2026-12-14. |
| 2 | **Persist the `(ready_sha, landed_sha, row)` triple at landing time, before any branch ref or builder commit is pruned.** | At freeze `d80040d` (2026-12-14T14:43:10Z), 2 h 44 min after the last wave-7 commit, branch visibility is already 0/15 and `burst/<row>` refs 0/15. Retention is not a storage guarantee, and a late freeze cannot reconstruct it. |
| 3 | **Record deliverable kind and per-seat share per wave; never infer them from the subject family.** | Wave 7: 15 subjects = 13 `SL-GOAL study` + 2 `SL-PLAN`, but files = 9 study-md / 4 test-only / 2 plan-docs (60.0% / 26.7% / 13.3%); git6 = 2/15 (13.3%) vs 13 seats at 6.7%. Wave 6 (cited) = 5 study-md / 8 test-only, one row per seat. |
| 4 | **Split by landing pass before any pace claim, and do not assume a wave is multi-pass.** A wave can be one tight sweep or several passes over different filing cohorts. | Wave 7: 1 pass, span 47 s, gaps 1-10 s (median 2 s); wave 2 (cited): 1 pass, 60 s; wave 6 (cited): 3 passes, span 1786 s, gaps 815/852 s, within-pass spans 75/35/9 s. |
| 5 | **Band lag and share claims by filed cohort and quote the freeze HEAD + window.** A bare "median lag" or "squash-only share" without them is not a measurement. | Wave 7 lag: fill18 24.0 min (n=8, 23.3-24.2) vs older 158.6 min (n=7, 95.6-214.5); pooled 24.2 min. Wave 6 (cited): fresh 24.7 min (n=5) vs older 111.1-168.9 min (n=8); pooled 111.1. Both shares are retention-driven; mechanism stayed 0 merges throughout. |
| 6 (REJECTED) | **Infer landing mode from subject tokens (`(#NNN)`, the word squash) or branch-ref presence.** | Wave 7 has 0/15 `(#NNN)` and 0/15 branch refs yet is 15/15 single-parent squash-form. Both signals read "absent" on a pure squash batch; parent count + commits/row + author==committer classify. |

Winner: rule 1. It is the only citation form that resolves for all 112 rows
across the four measured 2026-12-14 waves; rule 6 is rejected on measurement,
not taste.

## Limits and unscanned scope

- **Evidence visibility is freeze-relative.** Branch-visible and Both shares
  are measured in this clone at HEAD `d80040d` (2026-12-14T14:43:10Z) only,
  2 h 44 min after the last wave-7 commit. The in-clone 0/15 means "nothing
  citable remains in-clone"; it does not measure how many builder branches
  existed at landing.
- **Hub note text unscanned.** READY/LANDED note SHA spellings and per-seat
  hub instants are not in this clone. The hub window 2026-12-14T12:01:09-43Z
  is tier B from the brief; no per-row hub lag is computed.
- **Parent count alone separates merge from linear**, not squash-collapse from
  rebase-replay. The squash-form call is joint: single parent + exactly 1
  commit/row + preserved row-token subject + author==committer (15/15 on
  every element).
- **Deliverable kind is read from paths, not from intent.** A test-only commit
  can carry a study slug (4/15 here do); the table classifies by the files the
  squash touches, which is the only in-clone evidence.
- **Small n.** n=15: one row is 6.7 pp of any share and one seat is 13.3%.
  The 100% shares can only be read together with the cited 97/97, not alone.
- **Landed cohort is circular for landing rates.** All 15 rows are in the set
  because they landed; nothing here estimates a branch->land probability.
- **Wave slice only.** No lineage, day or era re-census was run for this row
  (allocation: gap-only). Prior lineage numbers (0 merges / 2202; Both
  121/2075 = 5.8%) are cited as reported at HEAD `04bd28e` on 2026-12-14, not
  re-measured.
- **Single wave, single date (2026-12-14).** Span, gap, composition and lag
  describe this one batch's six filing cohorts; synchrony against other
  same-day batches is another seat's allocation and is not duplicated.
- **Unscanned:** commits on other refs after the 14:43:10Z freeze, true
  builder-branch SHAs behind each squash, and any hub SEEN/READY/LANDED text.
  `git for-each-ref` at this freeze shows 0 `burst/<row>` refs for the 15
  wave-7 rows (0/246 refs match any of the 15 row tokens).
- No code was changed by this row; the brief limits the change to this one
  study file.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_261214121354d945c7` (hub wave-7 landing window
  2026-12-14T12:01:09-43Z; 15 landed seats git2,5,6x2,8,9,15,17,21,23,24,26,
  30,41,50; 8 fill18 rows; sample proof `a05660b00b38`) - 2026-12-14 - row
  brief.
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC),
  parent lists, author/committer identities, subjects, numstats and
  `git for-each-ref` in this checkout at HEAD `d80040d`
  (2026-12-14T14:43:10Z) - 2026-12-14 - this repo, recomputed this run.
- method: git28 squash-share wave-6 study (n=13, 13/13 single-parent, 13/13
  squash-only at HEAD `f8b0d92`, window 10:43:21-11:13:07Z; span 1786 s,
  3 passes; lag median 111.1 min; median insertions 319) - 2026-12-14 -
  `studies/git28-squash-share-wave6-1214.md:113-222`.
- method: git28 squash-share wave-2 study (n=14, 14/14 single-parent, 14/14
  squash-only at HEAD `69a590d`, window 08:43:50-08:44:50Z; span 60 s; lag
  median 107.3 min; median insertions 417.0) - 2026-12-14 -
  `tests/test_git28_squash_share_wave2_1214.py:164-291`.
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
- tool: `tools/test_study_door.py` named by the kit preamble, measured ABSENT
  in this clone - 2026-12-14 - `tools/` listing.

In-threshold tally: 10 dated sources, all 2026-12-11 to 2026-12-14, inside the
60-day tool window at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git26-squash-share-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-squash-share-wave7-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14, in this worktree:

- Brief CHECK: `BRIEF_CHECK_OK`, exit 0; dated-line count >= 5.
- Freshness: `studies/git26-squash-share-wave7-1214.md: dated=... oldest=2026-12-11 reference=2026-12-14`, exit 0 (no STALE line).
- `python3 -m pytest -q`: exit 0, last line `5696 passed, 4 skipped, 406 xfailed in 89.15s (0:01:29)` (0 failed).
- Independent git re-verification: 15/15 one parent, 15/15 author==committer identity+time, insertions/deletions exact, span 47 s, gaps exact, 0/246 refs match any wave-7 row id.

`git status --short` before commit shows only this new study file; the
pre-existing harness `opencode.json` modification is restored and not staged.

## FILES

- studies/git26-squash-share-wave7-1214.md (new, only changed file; the
  pre-existing harness `opencode.json` modification is restored, never staged)
