# SL-GOAL study: git28 squash-share-wave6 - squash form and evidence share in the wave-6 landings (fill18 cycle394)

Slug: `git28-squash-share-wave6-1214` · Seat: git28 · Row: `t_261214113442de2a4b`
(SL-GOAL fill18 cycle394) · Study date: 2026-12-14.

FILES: studies/git28-squash-share-wave6-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git28-squash-share-wave6-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git28-squash-share-wave6-1214.md` -> 0 lines.
The pre-existing harness `opencode.json` modification (present before this row's
first edit) is outside this row's brief, is restored before commit, and is never
staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked
  rule: in the 13 wave-6 landings (hub 2026-12-14T10:46-11:15Z, probe
  2026-12-14T11:17Z), what share is squash-form, what share carries squash-only
  evidence in-clone, and does wave 6 differ from the cited wave-1 (n=70) and
  wave-2 (n=14) shares? Done-when: question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope, >=5 dated citations, only this file changed,
  suite green.
- **BEST:** Extend the two landed git28 squash studies instead of rebuilding
  them: wave-1 (`tests/test_git28_lander_squash_share_1214.py`, row
  `t_261214065651f2f177`, 2026-12-14; 70/70 single-parent, 70/70 squash-only
  at HEAD `04bd28e`) and wave-2
  (`tests/test_git28_squash_share_wave2_1214.py`, landed `75acc2a`,
  2026-12-14T10:44:21Z; 14/14 single-parent, 14/14 squash-only at HEAD
  `69a590d`). Gap owned here: the wave-6 batch's own form/evidence shares,
  pace, and cohort lag under the same definitions and the same freeze
  discipline.
- **DATA:** Measured 2026-12-14 in this checkout at HEAD `f8b0d92`
  (committer 2026-12-14T11:13:07Z) from `git log --first-parent` /
  `--all`, `git show --shortstat`, `git for-each-ref`, and parent/identity
  fields (tier C, `%cI` converted to UTC). Filed times decoded from row-id
  prefixes (tier D). Hub landing window 2026-12-14T10:46-11:15Z and probe
  2026-12-14T11:17Z are brief-supplied (tier B); per-seat hub note instants
  are not in this clone.
- **PLAN:** (1) stand-down above; (2) reconstruct the 13-landing wave-6 batch
  from committer times; (3) classify mechanism (parent count, commits/row,
  author==committer, subject pattern) and evidence visibility (squash-only /
  Both under the prior definitions); (4) band by landing pass, filed cohort
  and subject family; (5) compare only against the cited wave-1/wave-2
  numbers; (6) ranked recipe with deciding numbers; (7) limits; (8) checker
  runs the brief CHECK + freshness + full suite.
- **DONE-10/10:** every Done-when line above met with its check's own output
  recorded in CHECK output below; any line the clone cannot support is marked
  unscanned, not claimed.

Note on form: the kit preamble names `tools/test_study_door.py` as the
FIRST-GO check; that path does not exist in this clone (measured 2026-12-14:
`tools/` holds only `study_freshness_check.py`). The sibling 2026-12-14
studies use the embedded STUDY note plus the brief CHECK and the freshness
tool; no door pass is claimed.

## Question

The burst lander puts one single-parent commit on main per landed row (the
squash SHA); the builder's branch head quoted in the READY note is a different
SHA. The two landed git28 predecessors measured that split for wave 1
(70/70 squash-form, 70/70 squash-only at HEAD `04bd28e`, 2026-12-14) and
wave 2 (14/14, 14/14 at HEAD `69a590d`, 2026-12-14). This study is the wave-6
slice only, gap-only against both: for the 13 seats whose hub LANDED stamps
fall in 2026-12-14T10:46-11:15Z (probe 2026-12-14T11:17Z), what share of
landings is squash-form, what share carries squash-only evidence in this clone
today, how broken up was the landing pass, and which SHA remains the durable
citation?

## Method

**Row set (primary, tier C git + tier B hub), n=13.** Every first-parent commit
with committer time in [2026-12-14T10:43:21Z, 2026-12-14T11:13:07Z] - the
git-side image of the brief's window. The 13 seats are git2, git5, git21,
git22, git23, git24, git25, git26, git28, git29, git30, git49, git50; each
commit subject names one row token `t_...`. Freeze: HEAD `f8b0d92`
(2026-12-14T11:13:07Z), i.e. the last landing of the batch. The brief states
the landings at 10:46-11:15Z while the committer window here is
10:43:21-11:13:07Z, a 2-3 min offset consistent with the ~3 min git->hub
trail the cited wave-2 carrier used; per-seat hub note instants are not in
this clone (tier B), so the two clocks are never paired per seat here.

**Bands.**

- **Landing pass (tier C):** maximal runs with committer gap <= 60 s. Three
  passes: A 2026-12-14T10:43:21-10:44:36Z, n=6 (opening lone landing plus a
  five-row sub-pass 52 s later); B 10:58:11-10:58:46Z, n=4; C
  11:12:58-11:13:07Z, n=3. A >30 s split would read four passes (the lone
  git2 landing separated); both readings are reported.
- **Filed cohort (tier D, row-id chars 2-13 as YYMMDDHHMMSS):** older cohort
  filed 2026-12-14T08:24:03-08:53:20Z (n=8: git24 08:24:03, git26 08:24:05,
  git21 08:43:39, git22/23/28/29/30 08:53:13-20) vs fresh cohort filed
  2026-12-14T10:22:25Z (git2) and 10:33:32-38Z (git5/25/49/50), n=5.
- **Subject family:** `SL-GOAL study` vs other.
- **Mechanism (prior definitions):** parent count 1 = squash-form, >1 = merge;
  commits-per-row on main; author==committer (identity and time, the
  lander-stamp rule); `(#NNN)` GitHub suffix in the subject.
- **Evidence visibility (same cross as the prior studies):** squash-visible =
  row token in a first-parent main subject; branch-visible = a distinct
  non-main commit in `git log --all` carrying the full row token, or a
  `burst/<row>` ref in `git for-each-ref`; squash-only / Both = that cross.
- **Sizes:** files and insertions/deletions per squash commit vs its single
  parent (`git show --shortstat`).
- **Time fields:** committer time (tier C, `%cI` to UTC); filed time (tier D);
  hub window (tier B); freeze HEAD.

**Comparators (cited, not re-measured):** wave-1 n=70 and wave-2 n=14 numbers
from the two landed git28 carriers below; no lineage or era re-census here
(allocation: gap-only, wave slice only).

## Results

### Mechanism: squash-form share

| Measure | Wave 6 (this study) | Wave 2 (cited) | Wave 1 (cited) |
|---|---|---|---|
| Landings (n) | 13 | 14 | 70 |
| Single-parent (squash-form) | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Merges | 0/13 | 0/14 | 0/70 (0/2202 lineage) |
| Commits per row on main = 1 | 13/13 rows | 14/14 rows | 70/70 rows |
| Author = committer (identity + time) | 13/13 | 14/14 | lander-stamp rule |
| `(#NNN)` subject suffix | 0/13 | 0/14 | 0/70 |
| Files per squash commit | median 1 (range 1-1) | median 1 (range 1-1) | median 1 (range 1-2) |
| Insertions per squash | median 319, mean 325.0, range 139-550 | median 417.0, mean 363.6, range 3-680 | median 188, range 2-511 |
| Deletions per squash | median 0 (range 0-0) | median 0 (range 0-6) | median 0 |

Subject families, wave 6: `SL-GOAL study` 13/13, other 0/13, `SL-PLAN` 0/13.
Wave 2 (cited): 12/14 study, 2/14 other; wave 1 (cited): 50/70 study, 10/70
plan, 10/70 other.

### Pace: wave 6 is three passes, not one tight pass

| Measure | Wave 6 | Wave 2 (cited) | Wave 1 (cited) |
|---|---|---|---|
| Span, first to last landing | 1786 s (29 min 46 s) | 60 s | wave spread |
| Inter-squash gap, median / mean / max | 7 s / 148.83 s / 852 s | 4 s / 4.62 s / 10 s | 10.0 s / 105.4 s / 2645 s |
| Passes at >60 s gap | 3 | 1 | not stated |
| Within-pass spans | 75 s (n=6), 35 s (n=4), 9 s (n=3) | 60 s (n=14) | - |

Gaps in committer order (s): `[52, 8, 2, 6, 7, 815, 7, 21, 7, 852, 2, 7]`.
The 52 s opening gap is below the 60 s pass split, so pass A contains the lone
git2 landing and the five-row sub-pass; the two long gaps (815 s, 852 s) are
real idle stretches between passes. The median gap (7 s) describes inside-pass
pace; the mean (148.83 s) is pulled by the two idle gaps.

**Pass share of the 13 landings:**

| Pass | Window (UTC 2026-12-14) | Seats | n | Share of 13 |
|---|---|---|---:|---:|
| A | 10:43:21-10:44:36Z | git2, git22, git28, git29, git23, git30 | 6 | 46.2% |
| B | 10:58:11-10:58:46Z | git50, git25, git49, git5 | 4 | 30.8% |
| C | 11:12:58-11:13:07Z | git26, git21, git24 | 3 | 23.1% |

Each seat contributes exactly one file and one commit (1/13 = 7.7% of the
batch); no row token resolves to more than one commit in `git log --all`
(0 double landings in wave 6).

### Filed -> squash lag, by cohort

| Band | n | Median lag | Range |
|---|---:|---:|---:|
| Fresh cohort (filed 10:22:25Z; 10:33:32-38Z) | 5 | 24.7 min | 20.9-25.2 min |
| Older 08:53Z cohort | 5 | 111.1 min | 111.0-111.3 min |
| Older 08:24-08:43Z cohort | 3 | 168.9 min | 149.3-169.1 min |
| **All wave 6** | **13** | **111.1 min** | **20.9-169.1 min** |
| Wave 2 (cited) | 14 | 107.3 min | 21.3-108.0 min |
| Wave 1 (cited) | 70 | 927.5 min | 20.6-1092.2 min |

The lag is cohort-determined and bimodal: the five fresh rows land in 20.9-25.2
min, while the eight older rows land in 111.0-169.1 min. The 111.1 min median
is a composition fact, not a wave-wide speed.

### Evidence visibility at freeze HEAD `f8b0d92` (2026-12-14T11:13:07Z)

| Measure | Wave 6 (this study) | Wave 2 (cited) | Wave 1 (cited) |
|---|---|---|---|
| Squash-visible (main subject token) | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Branch-visible (distinct non-main `--all` commit) | 0/13 | 0/14 | 0/70 |
| `burst/<row>` ref present in clone | 0/13 | 0/14 | 0/70 wave rows |
| Squash-only | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Both | 0/13 | 0/14 | 0/70 |
| Branch-only / neither (landed cohort) | 0 / 0 by construction | 0 / 0 | 0 / 0 |

Every wave-6 row resolves today only under its squash SHA. Full 40-char SHAs in
committer order: `b1dcd766ad121af896c214bae9b7e304f67c2542` (git2),
`30ae4afbb9c00f31019420378be66afa10c30a76` (git22),
`75acc2a3082acf17a83ffbc004ba0f9f5a0a002c` (git28),
`39f6daebcb72960bd68cefd37a5b399bb84da18a` (git29),
`d1028e0aa378af32ea4448c932f812949fb07da1` (git23),
`59bf04ec17927b7b58abaddfb069f2b8c50d96be` (git30),
`931e4d539fdb35271feb2e4bd097d9bfe5f5e3df` (git50),
`5fd90f15e2ce7dc1e4ac966160040c55e1f98f50` (git25),
`23378e787e590f597a8d95874920ddca46f7ba83` (git49),
`e6829070dbd4e817be96cb58953d0ac99d213aca` (git5),
`2298e59a8b2bbefd031fc09ecae830277f8ca200` (git26),
`52ce7112596e9719cd8e92e0c58f14a6387dbe19` (git21),
`f8b0d9208d87f25723031925267761423cac832b` (git24).

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files | Insertions |
|---|---|---|---|---|---|---:|---:|
| 10:43:21Z | `b1dcd766a` | git2 | `t_2612141022257c61cc` | 10:22:25Z | 20.9 | 1 | 163 |
| 10:44:13Z | `30ae4afbb` | git22 | `t_26121408531338fad3` | 08:53:13Z | 111.0 | 1 | 377 |
| 10:44:21Z | `75acc2a30` | git28 | `t_261214085317a77f0c` | 08:53:17Z | 111.1 | 1 | 413 |
| 10:44:23Z | `39f6daebc` | git29 | `t_261214085319f31ad4` | 08:53:19Z | 111.1 | 1 | 526 |
| 10:44:29Z | `d1028e0aa` | git23 | `t_261214085315b8029f` | 08:53:15Z | 111.2 | 1 | 319 |
| 10:44:36Z | `59bf04ec1` | git30 | `t_261214085320635994` | 08:53:20Z | 111.3 | 1 | 550 |
| 10:58:11Z | `931e4d539` | git50 | `t_261214103338b66d52` | 10:33:38Z | 24.6 | 1 | 139 |
| 10:58:18Z | `5fd90f15e` | git25 | `t_261214103334806a91` | 10:33:34Z | 24.7 | 1 | 291 |
| 10:58:39Z | `23378e787` | git49 | `t_261214103336025625` | 10:33:36Z | 25.1 | 1 | 142 |
| 10:58:46Z | `e6829070d` | git5 | `t_2612141033327b169c` | 10:33:32Z | 25.2 | 1 | 310 |
| 11:12:58Z | `2298e59a8` | git26 | `t_261214082405104828` | 08:24:05Z | 168.9 | 1 | 347 |
| 11:13:00Z | `52ce71125` | git21 | `t_261214084339ebdc58` | 08:43:39Z | 149.3 | 1 | 362 |
| 11:13:07Z | `f8b0d9208` | git24 | `t_261214082403818f8c` | 08:24:03Z | 169.1 | 1 | 286 |

Sub-band check: filed cohort, landing pass, and subject family all read
squash-form 13/13 and squash-only 13/13; no band moves the mechanism. The
batch's variation is all in pace (pass spans 9-75 s, inter-pass gaps 815 and
852 s) and lag (20.9-169.1 min), not in landing mode.

## Findings

1. **Wave 6 is the third independent wave with a 100% squash-form share.**
   13/13 single-parent, 1 commit/row, 0 merges, 0 `(#NNN)`. Combined with the
   cited wave-1 (70/70) and wave-2 (14/14), the squash SHA is the only SHA
   resolving for 97/97 landed rows across three disjoint waves on 2026-12-14.
2. **Evidence visibility is still freeze-relative, even at a same-minute
   freeze.** 0/13 branch-visible and 0/13 `burst/<row>` refs at HEAD `f8b0d92`.
   The freeze is 0 min after the final pass landed, yet 15-30 min after the
   earlier passes; earlier rows had more time to lose refs. The 0 share means
   "nothing citable remains in-clone", not "no builder branch existed".
3. **Wave 6 is not one tight pass.** Three committer passes (six, four, three
   rows) span 29 min 46 s, with two idle gaps of 815 s and 852 s. A single-pace
   statistic hides this: within-pass median gap is ~7 s, but mean gap is
   148.83 s. Wave 2 was one 60 s pass; wave 6 sampled four filing cohorts.
4. **Lag is cohort-determined, not wave-determined.** Fresh rows filed
   10:22:25Z/10:33:32-38Z land in 20.9-25.2 min; older rows filed
   08:24-08:53Z land in 111.0-169.1 min. The 111.1 min median is a mix of the
   two, so read lag by cohort or it misleads.
5. **No double landing and no seat surplus in wave 6.** Each of the 13 row
   tokens resolves to exactly one commit, and each seat contributes one file
   (per-seat share 1/13 = 7.7%). The batch's "share" variation is per pass
   (46.2% / 30.8% / 23.1%), not per seat.

## Ranked recipe (deciding numbers; winner first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Cite by claim kind, always labelled** (reaffirmed from both predecessors): landed/on-main claims cite `landed_sha=<squash full40>` + row id; tested claims cite labelled `ready_sha=<branch sha12>`; never substitute one for the other. | Wave 6: squash-visible 13/13, branch-visible 0/13, merges 0/13, 1 commit/row 13/13. Combined with cited wave 1 (70/70) and wave 2 (14/14): the squash SHA is the only SHA resolving for 97/97 landed rows on 2026-12-14. |
| 2 | **Persist the `(ready_sha, landed_sha, row)` triple at landing time, before any branch ref or builder commit is pruned.** | At freeze `f8b0d92` (2026-12-14T11:13:07Z) the wave-6 branch visibility is already 0/13 and `burst/<row>` refs 0/13 - including rows that landed only 15-30 min earlier. Retention is not a storage guarantee. |
| 3 | **Split by landing pass before any pace or share-over-time claim.** A "wave" can be several sweeps over different filing cohorts. | Wave 6: 3 passes, span 1786 s, gaps 815/852 s, within-pass spans 75/35/9 s; median gap 7 s vs mean 148.83 s. Wave 2 (cited): a single 60 s pass. Pooling the two forms would misprice both. |
| 4 | **Band lag and share claims by filed cohort and quote the freeze HEAD + window.** A bare "median lag" or "squash-only share" without them is not a measurement. | Wave 6 lag: fresh cohort 24.7 min (n=5, 20.9-25.2) vs older 111.1-168.9 min (n=8, 111.0-169.1); median 111.1. Both share is retention-driven: cited wave-1 lineage swung 83.2% (2026-12-06) -> 0% (2026-12-08..13) -> 19.8% (2026-12-14) with mechanism flat at 0 merges / 2202. |
| 5 (REJECTED) | **Infer landing mode from subject tokens (`(#NNN)`, the word squash) or branch-ref presence.** | Wave 6 has 0/13 `(#NNN)` and 0/13 branch refs yet is 13/13 single-parent squash-form. Both signals read "absent" on a pure squash batch; parent count + commits/row + author==committer classify. |

## Limits and unscanned scope

- **Evidence visibility is freeze-relative.** Branch-visible and Both shares
  are measured in this clone at HEAD `f8b0d92` (2026-12-14T11:13:07Z) only.
  The Both share at each landing instant is unscanned; 0/13 means "nothing
  citable remains in-clone", never "no branch commit ever existed".
- **Hub note text unscanned.** READY/LANDED note SHA spellings and per-seat hub
  instants are not in this clone. The hub window 2026-12-14T10:46-11:15Z and
  probe 11:17Z are tier B from the brief; no per-row hub lag is computed.
- **Parent count alone separates merge from linear**, not squash-collapse from
  rebase-replay. The squash-form call is joint: single parent + exactly 1
  commit/row + preserved row-token subject + author==committer (13/13 on every
  element).
- **Small n.** n=13: one row is 7.7pp of any share. The 100% shares can only be
  read together with the cited wave-1 70/70 and wave-2 14/14, not alone.
- **Landed cohort is circular for landing rates.** All 13 rows are in the set
  because they landed; nothing here estimates a branch->land probability.
- **Wave slice only.** No lineage, day or era re-census was run for this row
  (allocation: gap-only). Prior lineage numbers (0 merges / 2202; Both
  121/2075 = 5.8%) are cited as reported at HEAD `04bd28e` on 2026-12-14, not
  re-measured.
- **Single wave, single date (2026-12-14).** Span, gap and lag describe this
  batch's four filing cohorts; synchrony against other same-day batches is
  another seat's allocation and is not duplicated.
- **Unscanned:** commits on other refs after the 11:13:07Z freeze (the
  11:17-12:10Z burst branches in `--all`), true builder-branch SHAs behind
  each squash, and any hub SEEN/READY/LANDED text. `git for-each-ref` at the
  freeze shows no `burst/<row>` ref for any of the 13 rows; the refs that
  point at `f8b0d92` are this cycle's worktree branches, not the row's builder
  branch.
- No code was changed by this row; the brief limits the change to this one
  study file.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_261214113442de2a4b` (hub landing window
  2026-12-14T10:46-11:15Z; probe 2026-12-14T11:17Z; 13 landed seats git2,5,21,
  22,23,24,25,26,28,29,30,49,50) - 2026-12-14 - row brief.
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC),
  parent lists, author/committer identities, subjects, shortstats and
  `git for-each-ref` in this checkout at HEAD `f8b0d92`
  (2026-12-14T11:13:07Z) - 2026-12-14 - this repo, recomputed this run.
- method: git28 squash-share wave-2 study (n=14, 14/14 single-parent,
  14/14 squash-only at HEAD `69a590d`; median insertions 417.0; span 60 s;
  lag median 107.3 min) - 2026-12-14 -
  `tests/test_git28_squash_share_wave2_1214.py:196-291`.
- method: git28 lander squash-share wave-1 study (n=70, 70/70 single-parent,
  70/70 squash-only at HEAD `04bd28e`; 0 merges / 2202 lineage; Both
  121/2075 = 5.8%; era bands) - 2026-12-14 -
  `tests/test_git28_lander_squash_share_1214.py:138-221,286-289`.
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

In-threshold tally: 9 dated rows, all 2026-12-11 to 2026-12-14, inside the
60-day tool window at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git28-squash-share-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-squash-share-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git28-squash-share-wave6-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14, in this worktree:

- Brief CHECK: `BRIEF_CHECK_OK`, exit 0; dated-line count 45 (>=5).
- Freshness: `studies/git28-squash-share-wave6-1214.md: dated=15 oldest=2026-12-11 reference=2026-12-14`, exit 0 (no STALE line).
- `python3 -m pytest -q`: exit 0, last line `5516 passed, 4 skipped, 380 xfailed in 64.58s (0:01:04)` (0 failed).
- Independent git re-verification: 13/13 one parent, 13/13 one file, 13/13 author==committer identity+time, insertions/deletions exact, span 1786 s, gaps exact, 0/257 refs match any wave-6 row id.

`git status --short` before commit shows only this new study file plus the
pre-existing harness `opencode.json` modification, which is restored and not
staged.

## FILES

- studies/git28-squash-share-wave6-1214.md (new, only changed file; the
  pre-existing harness `opencode.json` modification is restored, never staged)
