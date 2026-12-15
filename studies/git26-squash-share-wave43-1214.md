# SL-GOAL study: git26 squash-share-wave43 - squash/share on the wave-43 cohort (fill15 cycle458)

Slug: `git26-squash-share-wave43-1214` · Seat: git26 · Row: `t_2612142254017fc81b`
(SL-GOAL fill15 cycle458, filed 2026-12-14T22:54:01Z by row-id decode, tier D) ·
Study date: 2026-12-14 · Freeze HEAD: `6a29207` (committer
2026-12-14T19:13:48-05:00 = 2026-12-15T00:13:48Z)

Subject: the wave-43 cohort - the 15 rows that emptied 15 seats when they landed
at hub 2026-12-14T22:47:40-48:12Z (git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48;
proofs PASS; tier B). This row is itself one of the fill15 cycle458 refill rows
created by that landing.

Scope boundary vs siblings (all 2026-12-14, same fill15 cycle458): git1 owns
double-landing wave-43 rework (`studies/git1-double-landing-wave43-rework-1214.md`),
git8 the second-cohort double facet, git4 FIX->READY->LANDED paths, git10 HELP
escape, git11 claimed->land cycle time, git18 claim-age distribution, git20
pulse-release outcomes. Their facets are cited, not duplicated. This file owns
only the squash-form share and the squash-only/Both evidence cross of the
wave-43 landing pass, gap-only against the seven earlier squash/share carriers.

FILES: studies/git26-squash-share-wave43-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill15 cycle458 git26 allocation:
  squash/share wave-43. For the 15 rows landed at hub 2026-12-14T22:47:40-48:12Z,
  what share of landings is squash-form (single-parent), what share carries
  squash-only evidence in this clone at this freeze, how is the batch composed
  by deliverable kind and seat, how broken up was the landing pass, and which
  lag does each filing cohort show? Done-when: question; method (row sets +
  time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope; >=5 dated
  citations; only this new file in the committed diff; full suite green.
- **BEST:** Extend, do not rebuild. The squash-form mechanism (parent count,
  1 commit/row, author==committer lander stamp, `(#NNN)` check), the
  squash-visible/branch-visible evidence cross, the >60 s landing-pass band and
  the filed-cohort lag bands are owned by `studies/git26-squash-share-wave37-1214.md`
  (2026-12-14: n=3, 3/3 squash-form, Both 0/3 at +45.7 min, cumulative 128/128
  over waves 1,2,6,7,20,27,37) and its five predecessors. Gap only this file
  fills: the wave-43 slice (n=15), priced by seat-matching the brief's list to
  first-parent commits - the method `studies/git18-seat-claim-age-distribution-wave43-1214.md`
  (branch commit `697d382`, 2026-12-15T00:16:22Z, not in HEAD ancestry at this
  freeze) independently used for claim ages. The cycle458 siblings on main
  (git1/git4/git8/git10, 2026-12-14) searched `t_261214224*` row ids - rows
  *filed* at 22:4xZ, i.e. the refills - and froze the landed cohort (filed
  18:11-21:51Z) as NIC; that search pattern is superseded for the squash facet
  by seat-matching here, stated openly, not silently overwritten.
- **DATA:** Tier B (this row's brief, 2026-12-14): hub window
  2026-12-14T22:47:40-48:12Z (32 s span), 15 seats, proofs PASS, probe
  claimed13/todo22/blocked15, zero-open exactly those 15 seats, scoped landed
  >=1863 (15 new since 22:41:48Z). Tier C (measured this run at HEAD `6a29207`):
  the 15 first-parent commits 2026-12-14T22:44:21-22:45:23Z carrying those 15
  seats, parent counts, author/committer identities and times, subjects,
  numstats; `--all` message-grep per cohort row token; `for-each-ref` for
  `burst/<row>` refs; first-parent merge count. Tier D: filed times from row-id
  chars 2-13 (YYMMDDHHMMSS UTC). Tier NIC: per-seat hub LANDED instants and hub
  note text (hub-side; `burst/supervisor.py:102-106` `notes_of` drops event
  `at`), any +0 min builder-commit reading for this pass.
- **PLAN:** (1) confirm slug free (`git log --all -- <path>` empty) and
  `tools/test_study_door.py` absent; (2) seat-match the brief's 15 seats to
  first-parent commits in the git-side image of the hub window; (3) price
  mechanism (parents, commits/row, author==committer, `(#NNN)`), evidence cross
  (squash-visible / branch-visible / squash-only / Both at freeze age),
  pass pace (gaps, passes at >60 s), deliverable kind and sizes, filed->squash
  lag by filing tag; (4) contrast with waves 1/2/6/7/20/27/30/37 cited carriers;
  (5) ranked recipe with deciding numbers; (6) checker sub-agent runs brief
  CHECK + freshness + full suite; (7) commit only this file (harness
  `opencode.json` edit, present before this row's first edit, restored to HEAD
  and never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`test -f` + dated-line count >= 5 + `python3 -m pytest -q`) passes;
  `tools/study_freshness_check.py --today 2026-12-14` exits 0; question/method/
  results (n + medians/rates)/ranked recipe/limits present; `git status` shows
  only this new file (harness `opencode.json` restored, never committed).

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO
check; re-measured 2026-12-14 this run, `tools/` holds only
`study_freshness_check.py`. The sibling 2026-12-14 studies use the embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): price the cohort by seat-matching (brief list -> first-parent
commits naming seat + row token), never by a filed-time row-id pattern or a
hub-window grep - the `t_261214224*` search prices 0/15 where seat-matching
prices 15/15, and the pattern error is the siblings' recorded NIC cause.
Tier-B hub numbers are never pooled with tier-C git numbers.

## Question

The burst lander puts one single-parent commit on main per landed row (the
squash SHA); the builder's branch head quoted in the READY note is a different
SHA. Seven squash/share carriers measured that split for waves 1, 2, 6, 7, 20,
27 and 37 (wave 30 the n=0 absence case), and wave 37 closed the chain at
128/128 squash-form with Both 0/3 at a +45.7 min freeze. This study is the
wave-43 slice only, gap-only against all seven: for the 15 rows whose hub
LANDED stamps fall in 2026-12-14T22:47:40-48:12Z (git image
22:44:21-22:45:23Z), what share of landings is squash-form, what share carries
squash-only evidence in this clone at this row's freeze, how is the batch
composed by deliverable kind and seat, how broken up was the landing pass, and
which lag does each filing cohort show?

One-line answer: **15/15 squash-form (single-parent, 1 commit/row,
author==committer, 0 merges), squash-only 15/15 at the +88.4 min freeze
(Both 0/15), one 62 s pass (median gap 5 s), 14/15 study-md + 1/15 plan-doc,
filed->squash median 173.15 min over eight filing clusters - taking the
measured chain to 143/143 squash-form, with the evidence share read strictly
freeze-relative.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated;
tiers: C = git committer `%cI` to UTC measured this run, D = row-id decode,
B = brief/hub relayed, NIC = not in clone):

- **Row set (primary, tier C + tier B), n=15.** Every first-parent commit with
  committer time in [2026-12-14T22:44:21Z, 2026-12-14T22:45:23Z] whose subject
  names one of the brief's 15 seats with its full row token - the git-side
  image of the brief's hub window. The 15 commits name 15 distinct row tokens
  and exactly the 15 seats the brief names as emptied (git1,3,4,8,10,11,18,20,
  21,26,30,35,39,45,48) - verified this run. This seat-match is the cohort
  definition; a `t_261214224*` pattern search or a grep of the hub window
  itself matches 0 commits (the landed rows were filed 18:11-21:51Z, not at
  22:4xZ) and is not used. Freeze: HEAD `6a29207` (2026-12-15T00:13:48Z =
  `origin/main` tip in this clone); measured 2026-12-14, freeze age +88.4 min
  after the pass's last squash (88 min 25 s). The brief states the landings at
  22:47:40-48:12Z while the committer window here is 22:44:21-22:45:23Z: the
  cohort bracket is [137, 231] s (window start minus last commit = 137 s;
  window end minus first commit = 231 s). Per-seat hub instants are NIC, so
  the two clocks are never paired per seat here.
- **Bands.**
  - **Landing pass (tier C):** maximal runs with committer gap <= 60 s. Wave 43
    is a single pass: span 62 s, largest gap 8 s. The preceding first-parent
    commit `16813e3` (git46, 2026-12-14T22:28:38Z) is 943 s before the pass; the
    following main commit `7b947d1` (Feed, 2026-12-14T22:53:19Z) is 476 s after.
  - **Filed cohort (tier D row-id chars 2-13 as YYMMDDHHMMSS, cross-checked
    against tier C subject tags `[fillN-cycleM]`):** nine filing tags over
    18:11:38-21:51:43Z (cycle431, SL-PLAN round 53, cycle434, cycle438, cycle440,
    cycle442, cycle446, cycle449, cycle452); eight filed clusters at a >5 min
    gap split (the SL-PLAN row merges into the cycle434 cluster).
  - **Deliverable kind (tier C, from `git show --numstat`):** study-markdown
    only (all paths under `studies/`), plan doc (paths under `docs/`).
  - **Subject family (tier C):** `SL-GOAL study` vs `SL-PLAN` vs other.
  - **Mechanism (prior definitions):** parent count 1 = squash-form, >1 = merge;
    commits-per-row on main; author==committer (identity and time, the
    lander-stamp rule); `(#NNN)` GitHub suffix in the subject.
  - **Evidence visibility (same cross as the prior studies):** squash-visible =
    row token in a first-parent main subject; branch-visible = a distinct
    non-main commit in `git log --all` whose message carries the full row
    token, or a `burst/<row>` ref in `git for-each-ref`; squash-only / Both =
    that cross.
  - **Sizes:** files and insertions/deletions per squash commit vs its single
    parent (`git show --numstat`).
  - **Time fields:** committer time (tier C); filed time (tier D); hub window
    (tier B); freeze HEAD and freeze age.
- **Boundary context (excluded, not cohort):** git6 `c414f469`
  (2026-12-14T22:43:16Z, branch-only `origin/burst/t_261214181136b61a3e`, not an
  ancestor of HEAD) and git33 `e60fbf87` (2026-12-14T22:48:47Z, branch-only) sit
  beside the pass in `--all` clock time but are neither on main nor in the
  brief's seat list; excluded by the seat-match definition, stated not hidden.
- **Comparators (cited, not re-measured):** wave-1 n=70, wave-2 n=14, wave-6
  n=13, wave-7 n=15, wave-20 n=5, wave-27 n=8, wave-30 n=0 and wave-37 n=3
  numbers from the landed carriers; the cumulative 128/128 (pre-wave-43) is
  wave-37's stated chain total, not re-summed here (see Limits on wave-30's
  internal arithmetic). The double-landing/rework and claim-age slices of this
  same wave are sibling rows and are cited, not re-owned.

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure | Wave 43 (this study) | Wave 37 (cited) | Wave 27 (cited) | Wave 20 (cited) | Wave 7 (cited) |
|---|---|---|---|---|---|
| Landings (n) | **15** | 3 | 8 | 5 | 15 |
| Single-parent (squash-form) | **15/15 = 100%** | 3/3 = 100% | 8/8 = 100% | 5/5 = 100% | 15/15 = 100% |
| Merges | **0/15** | 0/3 | 0/8 | 0/5 | 0/15 |
| Commits per row on main = 1 | **15/15 rows** | 3/3 rows | 8/8 rows | 5/5 rows | 15/15 rows |
| Author = committer (identity + time) | **15/15** | 3/3 | 8/8 | 5/5 | 15/15 |
| `(#NNN)` subject suffix | **0/15** | 0/3 | 0/8 | 0/5 | 0/15 |
| Squash-visible (main subject token) | **15/15 = 100%** | 3/3 = 100% | 8/8 = 100% | 5/5 = 100% | 15/15 = 100% |
| Branch-visible (distinct non-main `--all` commit) | **0/15** | 0/3 | 2/8 = 25.0% | 0/5 | 0/15 |
| `burst/<row>` ref present in clone | **0/15** | 0/3 | 2/8 = 25.0% | 0/5 | 0/15 |
| Squash-only | **15/15 = 100%** | 3/3 = 100% | 6/8 = 75.0% | 5/5 = 100% | 15/15 = 100% |
| Both | **0/15 = 0%** | 0/3 = 0% | **2/8 = 25.0%** | 0/5 | 0/15 |
| Double landings (row token -> >1 commit on main) | **0/15** | 0/3 | 0/8 | 0/5 | 0/15 |

Wave 43 is the eighth measured wave with a 100% squash-form share and ties
wave 7 as the largest non-empty batch of the chain (n=15): with the cited
wave-1 (70/70), wave-2 (14/14), wave-6 (13/13), wave-7 (15/15), wave-20 (5/5),
wave-27 (8/8) and wave-37 (3/3), the squash SHA is the only SHA resolving for
**143/143** landed rows across eight disjoint 2026-12-14 windows; wave-30's
n=0 slice adds no rows. The mechanism is unchanged on every element:
single-parent 15/15, exactly 1 main commit per row token, author==committer
15/15 (lander stamp `B4L Fleet <fleet@b4l.invalid>`, author time identical to
committer time on all 15), `(#NNN)` 0/15, and 0 merges on the 2538-commit
first-parent history of main measured at this freeze.

**The retention reading behind the 0/15 Both (tier C at this freeze).** Each of
the 15 row tokens appears in exactly 1 commit message in `git log --all` (its
squash), 1 first-parent main subject, and 0 `burst/<row>` refs at this freeze.
Unlike wave 37, no sibling recorded this pass's builder commits at a +0 min
freeze (git1/git8 froze the cohort as NIC by the filed-time pattern; see
STUDY note), so wave 43's squash-only 15/15 is a single-freeze retention
statement: nothing citable remains in-clone at +88.4 min. It does not measure
whether builder branches existed at landing.

**Retention across the chain is freeze-age-relative, and not age-ordered:**

| Carrier | Freeze HEAD | Freeze age after its last squash | Both share |
|---|---|---|---|
| Wave 43 (this study) | `6a29207` (2026-12-15T00:13:48Z) | **+88.4 min** | **0/15 = 0%** |
| Wave 37 (cited) | `606b1c1` (2026-12-14T21:29:23Z) | +45.7 min | 0/3 = 0% |
| Wave 27 (cited) | `e572c23` (2026-12-14T18:13:34Z) | +31.0 min | 2/8 = 25.0% |
| Wave 20 (cited) | `f1e3b3c` | +1 h 30 min | 0/5 = 0% |
| Wave 7 (cited) | `d80040d` | +2 h 44 min | 0/15 = 0% |

The cited wave-27 reading (25.0% Both at +31.0 min) and this wave's reading
(0% at +88.4 min) are compatible retention measurements at two freeze ages -
never a trend line, and wave 43 has no +0 min counter-reading to pair against.

### Pace: 15 landings in one 62-second pass

| Measure | Wave 43 | Wave 37 (cited) | Wave 27 (cited) | Wave 20 (cited) | Wave 7 (cited) | Wave 2 (cited) | Wave 6 (cited) |
|---|---|---|---|---|---|---|---|
| Landings (n) | 15 | 3 | 8 | 5 | 15 | 14 | 13 |
| Span, first to last landing | **62 s** | 5 s | 13 s | 10 s | 47 s | 60 s | 1786 s (29 min 46 s) |
| Inter-squash gap, median / mean / max | **5 s / 4.43 s / 8 s** | 2.5 s / 2.5 s / 3 s | 2 s / 1.86 s / 3 s | 2.5 s / 2.5 s / 3 s | 2 s / 3.36 s / 10 s | 4 s / 4.62 s / 10 s | 7 s / 148.83 s / 852 s |
| Passes at >60 s gap | 1 | 1 | 1 | 1 | 1 | 1 | 3 |
| Landings per second | 0.242 | 0.60 | 0.62 | 0.50 | 0.32 | 0.23 | 0.007 |

Gaps in committer order (s): `[8, 3, 2, 3, 2, 5, 2, 6, 5, 5, 3, 5, 5, 8]`.
Wave 43 ties wave 7 for the largest measured batch (n=15) and is the
second-slowest single-pass density after wave 2 (0.242 vs 0.23 landings/s):
the pass is one sweep, not three (wave 6 remains the only multi-pass shape).
At n=15 one landing moves any share by 6.7 pp.

### Deliverable-kind, subject and seat share

| Share | Wave 43 n | Wave 43 share |
|---|---:|---:|
| Study-markdown only (`studies/`) | 14 | 93.3% |
| Plan doc (`docs/next_rows/`) | 1 | 6.7% |
| **Total** | **15** | **100%** |

Subject family, wave 43: `SL-GOAL study` 14/15 = 93.3%, `SL-PLAN` 1/15 = 6.7%
(git21 round 53, the sole `docs/` carrier), agreeing 15/15 with the
deliverable kind - but wave 7 (cited) shows the subject never classifies a
batch by itself (13 study subjects -> 9 study-md / 4 test-only / 2 plan-docs).

Per-seat share, wave 43: 15 distinct seats carry 15 rows, one each (6.7% per
seat), 0 same-pass doubles - the brief's zero-open list and the commit subjects
agree seat-for-seat. "One row per seat per wave" is observed in waves 6, 20,
27, 37 and 43, violated in wave 7 - observed, not an invariant.

Lineage note (this slug's own share): 1/15 = 6.7% of the wave-43 batch is this
slug's chain itself - `524167ea` lands `studies/git26-squash-share-wave37-1214.md`
(minutes after that carrier's own +45.7 min freeze reading), the same relay
shape as wave 37's 1/3 (the wave-30 carrier) and wave 27's 1/8 (the wave-20
carrier).

Sizes, wave 43: files per squash 1 on all 15 (median 1.0). Insertions per
squash median 201, mean 275.1, range 34-493 (smallest git21's plan doc, 34;
largest git35, 493). Deletions 0/15 - every carrier is a pure addition, as in
waves 20 and 27 (0/5, 0/8); wave 37's single deletion-bearing carrier (git8,
8+/8-) remains the chain's only deletion case.

### Filed -> squash lag, by cohort

| Band (filing cohort) | n | Median lag | Range |
|---|---:|---:|---:|
| cycle431 (git18, filed 18:11:38Z) | 1 | 273.40 min | 273.40 min |
| SL-PLAN round 53 (git21, filed 18:39:44Z) | 1 | 244.75 min | 244.75 min |
| cycle434 (git35, git39, git48, filed 18:43:37-44Z) | 3 | 240.92 min | 240.68-241.25 min |
| cycle438 (git11, git30, filed 19:33:31-37Z) | 2 | 191.60 min | 191.57-191.63 min |
| cycle440 (git20, filed 19:51:28Z) | 1 | 173.15 min | 173.15 min |
| cycle442 (git45, filed 20:11:54Z) | 1 | 153.27 min | 153.27 min |
| cycle446 (git26, filed 20:51:35Z) | 1 | 112.95 min | 112.95 min |
| cycle449 (git1, git3, git4, git10, filed 21:21:39-45Z) | 4 | 83.01 min | 82.87-83.73 min |
| cycle452 (git8, filed 21:51:43Z) | 1 | 53.23 min | 53.23 min |
| **All wave 43** | **15** | **173.15 min** | **53.23-273.40 min** |
| Wave 37 (cited) | 3 | 107.20 min | 96.77-123.98 min |
| Wave 27 (cited) | 8 | 251.90 min | 97.75-359.50 min |
| Wave 20 (cited) | 5 | 194.32 min | 37.12-194.57 min |
| Wave 7 (cited) | 15 | 24.2 min | 23.3-214.5 min |

The nine filing tags sit inside a 220.08 min spread (18:11:38-21:51:43Z) -
the widest cohort spread of the chain (wave 37: 27.25 min; wave 27: seven
cohorts over ~6.4 h on a different basis). The 13205 s filed spread collapses
into the 62 s land window (62/13205 = 0.47%). Lag is cluster-tight: cohorts
filed 6 s apart (cycle449 quad, cycle438 pair) land within 0.86 / 0.06 min of
each other. Landing order is not filing order: the earliest-filed row (git18,
18:11:38Z) landed 11th of 15; the latest-filed (git8, 21:51:43Z) landed 10th,
55 s after it - the sweep, not the filing clock, sets the order.

Hub-vs-git offset, wave 43 (tier B vs tier C): the cohort bracket is
[137, 231] s (hub start minus last git squash = 137 s; hub end minus first git
squash = 231 s), independently computed the same way by git18's wave-43 study.
It overlaps the cited family brackets (wave 37 [161, 172] s; wave 20 157-165 s;
wave 27 169-177 s; wave 7 175-188 s) and extends the family's upper end by
19 s - expected arithmetic when the git span (62 s) exceeds the hub span
(32 s), not a per-seat offset drift. The hub span (32 s) and the git span
(62 s) are both quoted, and neither is derived from the other.

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files | + / - | Deliverable | Evidence |
|---|---|---|---|---|---:|---:|---|---|---|
| 22:44:21Z | `8f7f06e` | git39 | `t_2612141843406e6f24` | 18:43:40Z | 240.68 | 1 | 218 / 0 | study-md | squash-only |
| 22:44:29Z | `ad222cf` | git21 | `t_261214183944801bf3` | 18:39:44Z | 244.75 | 1 | 34 / 0 | plan-doc | squash-only |
| 22:44:32Z | `524167e` | git26 | `t_26121420513581de6c` | 20:51:35Z | 112.95 | 1 | 477 / 0 | study-md | squash-only |
| 22:44:34Z | `b9fe5c2` | git3 | `t_261214212142decc8b` | 21:21:42Z | 82.87 | 1 | 145 / 0 | study-md | squash-only |
| 22:44:37Z | `ab0dc2b` | git20 | `t_261214195128f5faaf` | 19:51:28Z | 173.15 | 1 | 201 / 0 | study-md | squash-only |
| 22:44:39Z | `131afe7` | git48 | `t_261214184344301343` | 18:43:44Z | 240.92 | 1 | 425 / 0 | study-md | squash-only |
| 22:44:44Z | `161c5b3` | git4 | `t_261214212144565908` | 21:21:44Z | 83.00 | 1 | 390 / 0 | study-md | squash-only |
| 22:44:46Z | `558cca0` | git10 | `t_2612142121456922b4` | 21:21:45Z | 83.02 | 1 | 410 / 0 | study-md | squash-only |
| 22:44:52Z | `1d51510` | git35 | `t_261214184337a81b1c` | 18:43:37Z | 241.25 | 1 | 493 / 0 | study-md | squash-only |
| 22:44:57Z | `e50e8df` | git8 | `t_261214215143ad1644` | 21:51:43Z | 53.23 | 1 | 177 / 0 | study-md | squash-only |
| 22:45:02Z | `12915af` | git18 | `t_2612141811385daa06` | 18:11:38Z | 273.40 | 1 | 169 / 0 | study-md | squash-only |
| 22:45:05Z | `09f624b` | git11 | `t_261214193331716cc6` | 19:33:31Z | 191.57 | 1 | 192 / 0 | study-md | squash-only |
| 22:45:10Z | `c50419e` | git45 | `t_2612142011549cf91a` | 20:11:54Z | 153.27 | 1 | 199 / 0 | study-md | squash-only |
| 22:45:15Z | `0dd9690` | git30 | `t_26121419333756a073` | 19:33:37Z | 191.63 | 1 | 424 / 0 | study-md | squash-only |
| 22:45:23Z | `890262a` | git1 | `t_261214212139076ba1` | 21:21:39Z | 83.73 | 1 | 173 / 0 | study-md | squash-only |

Landed files (one per row): 14 study carriers under `studies/` plus
`docs/next_rows/G-c14-held-count-on-card.md` (git21). Full 40-char landed SHAs
in committer order: `8f7f06e2968636f49f909c73d56703655bf3ea68` (git39),
`ad222cf9e4943a421cdc162d6442ac9afa20ec82` (git21),
`524167ea4f3398293046659d81803d3446ef1797` (git26),
`b9fe5c2b60e486725272ef25f3796dbc41f46a38` (git3),
`ab0dc2b55c587a2ecd0fbd759249ce8e382fb5a9` (git20),
`131afe7bc37ff34d7daf48dc0d3b99ca8ad65caf` (git48),
`161c5b3e4b73bc114b33f3a4ca2a2458d34b3c01` (git4),
`558cca0aa50995ef5e03b5eac08a5f343d9b092c` (git10),
`1d51510f9f24ed9e3bd527c600e0a970214e57f6` (git35),
`e50e8df3b5e64d0c28c2f24222c5110b719fa126` (git8),
`12915afde6bd6361c8b92a6828a630c6d1256902` (git18),
`09f624b0395d38354c42b329ee7b685dbf827ff7` (git11),
`c50419eb50c7a97fb5a9bc6bbbf4f5c943add81a` (git45),
`0dd9690aee3bee87ef3d5542936c7e047354e8ac` (git30),
`890262a38ab992f22ef8b9355ebab903642cb2e3` (git1).
Parent chain: `16813e3` (22:28:38Z) -> the 15 above in order -> `7b947d1`
(22:53:19Z Feed); 0 merges on the 2538-commit first-parent history of main
measured at this freeze.

Sub-band check: all nine filing cohorts, both subject families and both
deliverable kinds read squash-form 15/15; no band moves the mechanism. The
batch's variation is all in evidence retention (0/15 Both at +88.4 min),
composition (14/1 study/plan split), pace (one 62 s pass, n=15) and lag
(53.23-273.40 min by cohort), not in landing mode.

## Findings

1. **Wave 43 is a 100% squash-form slice on a joint-largest batch.** 15/15
   single-parent, 1 commit/row, 0 merges (0/2538 first-parent at freeze),
   0 `(#NNN)`, author==committer identity+time 15/15 (the lander stamp
   `B4L Fleet <fleet@b4l.invalid>`). With the cited seven measured waves, the
   squash SHA is the only SHA resolving for 143/143 landed rows across eight
   disjoint 2026-12-14 windows; wave-30's n=0 slice adds none.
2. **The evidence cross reads squash-only 15/15, freeze-relative.** At freeze
   HEAD `6a29207` (+88.4 min after the pass): 0/15 tokens in any non-main
   commit, 0/15 `burst/<row>` refs. Wave 27's 2/8 Both was frozen at +31.0 min;
   wave 43's 0/15 at +88.4 min, with no +0 min builder reading for this pass.
   Both are retention readings; neither is a trend, and "0 branch-visible"
   never means "no builder branch existed".
3. **The cohort is findable only by seat-matching.** A filed-time pattern
   (`t_261214224*`) or a hub-window grep prices 0/15 - the recorded NIC cause
   in the git1/git4/git8/git10 siblings - while seat-matching the brief's list
   to first-parent subjects prices 15/15 (the method git18's branch study
   reached independently for claim ages). Landing rows are filed hours before
   they land; any search keyed on the landing clock's row-id prefix misses
   the cohort by construction.
4. **Composition is near-pure study-md.** 14/15 `studies/` + 1/15 `docs/`
   plan-doc (git21, smallest carrier, 34 insertions); subjects agree 15/15
   (`SL-GOAL study` 14, `SL-PLAN` 1). Sizes: 1 file per squash, insertions
   median 201 (34-493), deletions 0/15.
5. **One 62 s pass drains nine filing cohorts.** Gaps `[8,3,2,3,2,5,2,6,5,5,3,5,5,8]` s,
   median 5 s, 0.242 landings/s, 1 pass isolated by 943 s / 476 s main-commit
   gaps. Filed spread 13205 s (18:11:38-21:51:43Z) collapses to 62 s (0.47%);
   lag is filing-cluster-tight (cycle449 quad 82.87-83.73 min; cycle438 pair
   191.57-191.63 min) and pooled median 173.15 min (n=15) describes no single
   cohort - the sweep, not the filing clock, sets landing order.
6. **The hub clock trails the git clock on a wider bracket.** Cohort bracket
   [137, 231] s, overlapping the cited family brackets and extending the upper
   end by 19 s (git span 62 s > hub span 32 s). No per-seat hub instant is in
   this clone, so no per-row hub lag is computed.
7. **The measurement chain lands inside this wave again.** 1/15 of the batch
   is the previous carrier (`524167ea` lands the wave-37 study itself), as in
   waves 37 (1/3) and 27 (1/8): each squash/share step lands inside the next
   wave it measures.

## Ranked recipe (deciding numbers; winner first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Seat-match the cohort: price a wave from the brief's seat list matched to first-parent commits naming seat + row token, never from a filed-time row-id pattern or a hub-window grep; quote every evidence share with its freeze age and ref state.** | Wave 43: seat-match prices 15/15 (commits 22:44:21-22:45:23Z, seats = brief list exactly) where `t_261214224*` and hub-window greps price 0/15 in the git1/git4/git8/git10 siblings; Both 0/15 at +88.4 min (HEAD `6a29207`) vs wave 27's 2/8 = 25.0% at +31.0 min - retention readings, never comparable across freeze ages. |
| 2 | **Pool the squash-form verdict across waves; never pool the evidence-share verdict.** | 143/143 single-parent, 1 commit/row, 0 merges (0/2538 first-parent), 0 `(#NNN)`, author==committer 15/15 across eight disjoint windows (wave 43: 15/15 on every element). Evidence visibility is a per-freeze reading, not a wave property. |
| 3 | **Classify a batch by the files the squash touches, never by the subject.** | Wave 43: studies/ 14/15 = 93.3%, docs/ 1/15 = 6.7% (34 insertions, the smallest carrier), files/squash 1, deletions 0/15. Subjects agree 15/15 here; wave 7 cited disagreed (13 study subjects -> 9/4/2). |
| 4 | **Split by landing pass and filing cohort before any pace or lag claim; never quote the pooled lag median as a cohort lag.** | Wave 43: 1 pass, span 62 s, gaps `[8,3,2,3,2,5,2,6,5,5,3,5,5,8]` s; 9 filing tags / 8 clusters over 220.08 min, pooled median lag 173.15 min (53.23-273.40) describes none of them (cycle449 quad 83.01 min n=4; cycle431 git18 273.40 min n=1); 13205 s filed spread -> 62 s land window (0.47%). |
| 5 | **Cite landed_sha for landed claims and ready_sha for ready claims, always labelled; at this freeze only landed SHAs resolve for wave-43 rows.** | Wave 43: squash-visible 15/15 (row token in each landed subject); 0/15 tokens in any non-main commit or ref at `6a29207`; no +0 min ready_sha reading exists for this pass in-clone. |
| 6 (REJECTED) | **Read the pattern-search NIC as "0% squash", or 0/15 branch-visible as "no builder branch ever existed" / a fall from wave 27's 25.0%.** | Seat-matching prices 15/15 squash-form where the filed-time pattern priced 0/15 - the NIC was a search artifact, not a landing mode. At +88.4 min neither objects nor refs resolve builder commits, and no +0 min reading exists for this pass (wave 37's paired +0/+45.7 min readings are the form); 25.0% and 0% are two retention readings 57.4 min apart in freeze age. |

Winner: rule 1. It is the only rule that prices wave 43 at all: the cohort
exists in-clone (15/15 seat-matched commits) and disappears under the two
search patterns the siblings used (0/15), so the match key - not the freeze
age - is the deciding variable this wave. Rules 2-5 carry the unchanged
mechanism verdict (143/143), the composition reading and the cohort-split
discipline; rule 6 is rejected on measurement, not taste.

## Limits and unscanned scope

- **Evidence visibility is freeze-relative, and this freeze is 88.4 min after
  the pass.** Branch-visible and Both shares are measured at HEAD `6a29207`
  (2026-12-15T00:13:48Z). The squash-only 15/15 means "nothing citable remains
  in-clone"; it does not measure how many builder branches existed at landing,
  and unlike wave 37 no +0 min builder reading exists for this pass to pair
  against (the git1/git8 siblings froze the cohort as NIC by pattern search).
- **Sibling NIC scopings are superseded for this facet only.** git1
  (`studies/git1-double-landing-wave43-rework-1214.md`), git4
  (`studies/git4-fix-to-landed-wave43-1214.md`), git8 and git10 (all 2026-12-14)
  report the wave-43 landing commits NIC after `t_261214224*` searches.
  Seat-matching at HEAD `6a29207` prices the same cohort 15/15 for squash
  purposes; their own facets (doubles, FIX paths, HELP escape) are untouched
  and not re-owned here. git18's wave-43 claim-age study and git20's wave-43
  pulse study exist at this freeze only as branch commits (`697d382`
  2026-12-15T00:16:22Z, `20036159` 2026-12-15T00:19:25Z, neither in HEAD
  ancestry); git18's seat-matched cohort is cited as independent corroboration
  of the match, git20's tier-B recovery split is cited, not re-derived.
- **Retention cause unscanned.** Whether builder commits for these 15 rows
  were pruned, never pushed, or sit on refs outside this clone is not in this
  clone; the hub note trail (READY/FIX text) is not in this clone either.
- **Hub note text unscanned.** The hub window 2026-12-14T22:47:40-48:12Z, the
  proofs-PASS note and the scoped-landed count are tier B from the brief;
  per-seat hub note instants are not in this clone, so no per-row hub lag is
  computed and the hub span is not derived from the git span. The brief's
  "40 s window" phrasing in one sibling (git8) is arithmetic on tier-B stamps;
  22:48:12 - 22:47:40 = 32 s, quoted here as 32 s.
- **Parent count alone separates merge from linear**, not squash-collapse from
  rebase-replay. The squash-form call is joint: single parent + exactly 1
  commit/row + preserved row-token subject + author==committer (15/15 on every
  element here).
- **Landed cohort is circular for landing rates.** All 15 rows are in the set
  because they landed; nothing here estimates a branch->land probability.
- **Wave slice only, and wave ids are engine-assigned.** No lineage, day or
  era re-census was run (allocation: gap-only). The cumulative 143/143 cites
  wave-37's stated 128/128 (waves 1,2,6,7,20,27,37) plus this wave's measured
  15/15; the wave-30 carrier's internal totals are not re-summed here.
  Boundary branch commits git6 `c414f469` and git33 `e60fbf87` are context
  only, never pooled (see Method).
- No code was changed by this row; the brief limits the change to this one
  study file.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_2612142254017fc81b` (SL-GOAL fill15 cycle458; hub
  wave-43 LANDED window 2026-12-14T22:47:40-48:12Z; emptied seats
  git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; proofs PASS; probe
  claimed13/todo22/blocked15; scoped landed >=1863, 15 new since 22:41:48Z) -
  2026-12-14 - row brief.
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC),
  parent lists, author/committer identities, subjects, numstats,
  `git for-each-ref`, `git rev-list` counts in this checkout at freeze HEAD
  `6a29207e01e042bec7da7b8969e6f8d7dadada4b` (= `origin/main`,
  2026-12-15T00:13:48Z) - 2026-12-14 - this repo, recomputed this run.
- method: git26 squash-share wave-37 study (n=3, 3/3 single-parent, Both 0/3
  at +45.7 min, lag median 107.20 min, hub bracket [161, 172] s, cumulative
  128/128) - 2026-12-14 - `studies/git26-squash-share-wave37-1214.md`.
- method: git26 squash-share wave-27 study (n=8, 8/8 single-parent, Both 2/8 =
  25.0% at +31.0 min, lag median 251.90 min, hub offsets 169-177 s, span 13 s)
  - 2026-12-14 - `studies/git26-squash-share-wave27-1214.md`.
- method: git26 squash-share wave-20 study (n=5, 5/5 squash-only at +1 h 30
  min, lag median 194.32 min, span 10 s) - 2026-12-14 -
  `studies/git26-squash-share-wave20-1214.md`.
- method: git26 squash-share wave-7 study (n=15, 9/4/2 kind split, span 47 s,
  lag median 24.2 min) - 2026-12-14 - `studies/git26-squash-share-wave7-1214.md`.
- method: git28 squash-share wave-6 study (n=13, span 1786 s, 3 passes) and
  wave-2 study (n=14, span 60 s) - 2026-12-14 -
  `studies/git28-squash-share-wave6-1214.md`,
  `tests/test_git28_squash_share_wave2_1214.py`.
- method: git28 lander squash-share wave-1 study (n=70, 70/70 single-parent,
  70/70 squash-only) - 2026-12-14 - `tests/test_git28_lander_squash_share_1214.py`.
- tool: cycle458 wave-43 sibling studies reporting the pattern-search NIC
  (git1 double-landing, git4 fix-to-landed, git8 double-landing-wave43b, git10
  help-escape; all freezes 2026-12-14T23:14:46Z-23:23:22Z) - 2026-12-14 -
  `studies/git1-double-landing-wave43-rework-1214.md`,
  `studies/git4-fix-to-landed-wave43-1214.md`,
  `studies/git8-double-landing-wave43b-rework-1214.md`,
  `studies/git10-help-escape-resolution-rate-wave43-1214.md`.
- tool: git18 seat claim-age wave-43 study at branch commit `697d382`
  (2026-12-15T00:16:22Z; seat-matched n=15 cohort 22:44:21-22:45:23Z, bracket
  [137, 231] s, the `t_261214224*` search-artifact reading) - 2026-12-14 -
  `studies/git18-seat-claim-age-distribution-wave43-1214.md` (branch-only at
  this freeze, cited for the match method only).
- tool: git20 pulse-release wave-43 study at branch commit `20036159`
  (2026-12-15T00:19:25Z; tier-B landed 15/15, recovered-B 12/15, blocked-B
  3/15 git1/10/21) - 2026-12-14 -
  `studies/git20-pulse-release-outcomes-wave43-1214.md` (branch-only at this
  freeze, cited for the tier-B split only).
- tool: `burst/supervisor.py:102-106` (`notes_of` keeps `by`/`note`, drops
  event `at`) - the reason per-seat hub instants are NIC in this clone -
  2026-12-14 - `burst/supervisor.py`.
- tool: study freshness checker used by the brief CHECK - 2026-12-14 -
  `tools/study_freshness_check.py`.
- tool: `tools/test_study_door.py` named by the kit preamble, re-measured
  ABSENT in this clone - 2026-12-14 - `tools/` listing.

In-threshold tally: 14 dated sources, all 2026-12-14, inside the 60-day tool
window at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git26-squash-share-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave43-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-squash-share-wave43-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14, in this worktree:

- Brief CHECK: exit 0; dated-line count 55 at the checker run (57 after this
  CHECK-output section was written in, >= 5);
  `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in
  105.61s (0:01:45)` (0 failed).
- Freshness: `studies/git26-squash-share-wave43-1214.md: dated=21
  oldest=2026-12-14 reference=2026-12-14`, exit 0 (no STALE line).
- Independent git re-verification (checker, not read from this file):
  15/15 cohort commits single-parent in committer order
  `8f7f06e`...`890262a`; each of the 15 row tokens in exactly 1 `--all`
  message (its squash SHA) and 0 `burst/<row>` refs; first-parent history
  2538 commits, 0 merges at HEAD `6a29207`.

`git status --short` before commit shows only this new study file untracked
plus the pre-existing harness `opencode.json` modification, which is restored
and never staged.

## FILES

- studies/git26-squash-share-wave43-1214.md (new, only changed file; the
  pre-existing harness `opencode.json` modification is restored, never staged)
