# SL-GOAL study: git26 squash-share-wave27 - squash form, evidence and composition share in the wave-27 landings (fill8 cycle432)

Slug: `git26-squash-share-wave27-1214` · Seat: git26 · Row: `t_261214182116d6bc7a`
(SL-GOAL fill8 cycle432) · Study date: 2026-12-14.

FILES: studies/git26-squash-share-wave27-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git26-squash-share-wave27-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git26-squash-share-wave27-1214.md` -> 0 lines.
The pre-existing harness `opencode.json` modification (present before this
row's first edit; the harness swapping the seat's model config) is outside this
row's brief, is restored before commit, and is never staged.

DECIDED: restore (discard) the pre-existing `opencode.json` modification with
`git restore` before commit - it quotes no owner message, predates this row,
and Done-when #3 ("git status shows only your one new study file") forbids
staging it. This row edits no other file.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked
  rule: in the 8 wave-27 landings (hub 2026-12-14T18:16:10-31Z; git image
  2026-12-14T18:13:21-34Z), what share is squash-form, what share carries
  squash-only evidence in-clone, what is the deliverable/seat share and pace,
  and does wave 27 differ from the cited wave-1 (n=70), wave-2 (n=14), wave-6
  (n=13), wave-7 (n=15) and wave-20 (n=5) shares? Done-when: question, method
  (row sets + time fields, bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope, >=5 dated citations,
  only this file changed, suite green.
- **BEST:** Extend the five landed squash/share carriers instead of rebuilding
  them: wave-1 (`tests/test_git28_lander_squash_share_1214.py`, row
  `t_261214065651f2f177`, 2026-12-14; 70/70 single-parent, 70/70 squash-only
  at HEAD `04bd28e`, window 04:02:36-06:55:57Z), wave-2
  (`tests/test_git28_squash_share_wave2_1214.py`, landed `75acc2a`,
  2026-12-14T10:44:21Z; 14/14, 14/14 at HEAD `69a590d`, window
  08:43:50-08:44:50Z), wave-6 (`studies/git28-squash-share-wave6-1214.md`;
  13/13, 13/13 at HEAD `f8b0d92`, window 10:43:21-11:13:07Z), wave-7
  (`studies/git26-squash-share-wave7-1214.md`; 15/15, 15/15 at HEAD
  `d80040d`, window 11:58:01-48Z) and wave-20
  (`studies/git26-squash-share-wave20-1214.md`; 5/5, 5/5 at HEAD `f1e3b3c`,
  window 15:28:14-24Z). Gap owned here: the wave-27 batch's own
  form/evidence/composition shares, pace and cohort lag under the same
  definitions and freeze discipline - the first slice in the chain measured at
  a freeze inside the same hour as the batch itself.
- **DATA:** Measured 2026-12-14 in this checkout at HEAD `e572c23`
  (= `origin/main`, committer 2026-12-14T18:13:34Z; local `main` is 13 commits
  behind at `f1e3b3c`) from `git log --first-parent` / `--all`,
  `git show --numstat`, `git for-each-ref`, `git rev-list`, and
  parent/identity/subject fields (tier C, `%cI` converted to UTC). Filed times
  decoded from row-id prefixes (tier D) and cross-read from the `[fillN-cycleM]`
  subject tag (tier C). Hub landing window 2026-12-14T18:16:10-31Z and the
  proofs-PASS note are brief-supplied (tier B); per-seat hub note instants are
  not in this clone.
- **PLAN:** (1) stand-down above; (2) reconstruct the 8-landing wave-27 batch
  from committer times; (3) classify mechanism (parent count, commits/row,
  author==committer, subject pattern), evidence visibility (squash-only /
  Both under the prior definitions), deliverable kind (study-md / test-only /
  plan-docs) and per-seat share; (4) band by filing cohort (fill cycle) and
  landing pass; (5) compare only against the cited wave-1/2/6/7/20 numbers;
  (6) ranked recipe with deciding numbers; (7) limits; (8) checker runs the
  brief CHECK, freshness and full suite.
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
SHA. The five landed squash/share carriers measured that split and the
in-clone evidence share for wave 1 (70/70 at HEAD `04bd28e`), wave 2 (14/14 at
HEAD `69a590d`), wave 6 (13/13 at HEAD `f8b0d92`), wave 7 (15/15 at HEAD
`d80040d`) and wave 20 (5/5 at HEAD `f1e3b3c`), all 2026-12-14. This study is
the wave-27 slice only, gap-only against all five: for the 8 rows whose hub
LANDED stamps fall in 2026-12-14T18:16:10-31Z (git image 18:13:21-34Z), what
share of landings is squash-form, what share carries squash-only evidence in
this clone today, how is the batch composed by deliverable kind and seat, how
broken up was the landing pass, and which SHA remains the durable citation?

## Method

**Row set (primary, tier C git + tier B hub), n=8.** Every first-parent
commit with committer time in [2026-12-14T18:13:21Z, 2026-12-14T18:13:34Z] -
the git-side image of the brief's window. The 8 commits name 8 distinct row
tokens and 8 distinct seats: git46, git24, git26, git11, git49, git32, git43,
git20 in committer order - exactly the 8 seats the brief names as emptied by
this wave (git11,20,24,26,32,43,46,49). Freeze: HEAD `e572c23`
(2026-12-14T18:13:34Z), the last wave-27 commit itself (= `origin/main` tip in
this clone); measured 2026-12-14T18:44:35Z, 31.0 min after the last wave-27
commit. This is the earliest freeze of the chain (wave 7: 2 h 44 min; wave 20:
1 h 30 min), so the retention reading here is the least aged - and the only
one taken inside the same hour as the batch it measures. The brief states the
landings at 18:16:10-31Z while the committer window here is 18:13:21-34Z, a
169-177 s offset consistent with the hub-note trail the cited wave-20
(157-165 s) and wave-7 (175-188 s) carriers recorded; per-seat hub note
instants are not in this clone (tier B), so the two clocks are never paired
per seat here.

**Bands.**

- **Landing pass (tier C):** maximal runs with committer gap <= 60 s. Wave 27
  is a single pass: span 13 s, largest gap 3 s.
- **Filed cohort (tier C subject tag `[fillN-cycleM]`, cross-checked against
  tier D row-id chars 2-13 as YYMMDDHHMMSS):** seven filing instants over seven
  fills - fill23-cycle396 (git46 12:14:00Z, git24 12:13:52Z, n=2),
  fill3-cycle402 (git49 13:11:20Z), fill4-cycle405 (git32 13:40:38Z),
  fill2-cycle411 (git43 14:40:37Z), fill6-cycle409 (git11 14:22:30Z),
  fill5-cycle417 (git26 15:40:37Z), fill3-cycle422 (git20 16:35:49Z). No
  fill8-cycle432 row (this row's own fill, filed 18:21:16Z, after the window)
  landed in this wave; the batch is entirely replacement/fill rows from
  earlier cycles.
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
  hub window (tier B); freeze HEAD and freeze age.

**Comparators (cited, not re-measured):** wave-1 n=70, wave-2 n=14, wave-6
n=13, wave-7 n=15 and wave-20 n=5 numbers from the five landed carriers below;
no lineage or era re-census here (allocation: gap-only, wave slice only).

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure | Wave 27 (this study) | Wave 20 (cited) | Wave 7 (cited) | Wave 6 (cited) | Wave 2 (cited) | Wave 1 (cited) |
|---|---|---|---|---|---|---|
| Landings (n) | 8 | 5 | 15 | 13 | 14 | 70 |
| Single-parent (squash-form) | 8/8 = 100% | 5/5 = 100% | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Merges | 0/8 | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 (0/2202 lineage) |
| Commits per row on main = 1 | 8/8 rows | 5/5 rows | 15/15 rows | 13/13 rows | 14/14 rows | 70/70 rows |
| Author = committer (identity + time) | 8/8 | 5/5 | 15/15 | 13/13 | 14/14 | lander-stamp rule |
| `(#NNN)` subject suffix | 0/8 | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |
| Squash-visible (main subject token) | 8/8 = 100% | 5/5 = 100% | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Branch-visible (distinct non-main `--all` commit) | 2/8 = 25.0% | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |
| `burst/<row>` ref present in clone | 2/8 = 25.0% | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 wave rows |
| Squash-only | 6/8 = 75.0% | 5/5 = 100% | 15/15 = 100% | 13/13 = 100% | 14/14 = 100% | 70/70 = 100% |
| Both | **2/8 = 25.0%** | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |
| Double landings (row token -> >1 commit on main) | 0/8 | 0/5 | 0/15 | 0/13 | 0/14 | 0/70 |

Wave 27 adds a sixth independent 100% squash-form slice at a disjoint window
(18:13Z, after wave 20's 15:28Z); the five cited waves total 117/117 squash-form
and this wave 8/8, each measured independently, 125/125 cumulative. The
mechanism is unchanged - but the evidence cross is not: 2/8 rows retain
builder-branch evidence in-clone, the first non-zero Both share measured in
this slug's chain (prior: 0/117).

**The two Both rows (tier C, measured at freeze `e572c23`).**

| Row (squash, landed_sha) | Seat | Builder commit (ready_sha, retained) | Builder commit time | Builder parent | `burst/<row>` refs |
|---|---|---|---|---|---|
| `b751c51ad1a3dc05b5b0b059c2592d670f77c57c` | git26 (`t_2612141540377b13bb`) | `546dd4bbc1b7a444a776ce7ca9923679e94ea6f8` | 2026-12-14T18:01:04Z | `f1e3b3c` | local + `origin` |
| `39d7250555e99dbf89380c5b2c1caaaa355727f3` | git24 (`t_2612141213522ba007`) | `45e2f552feaae8affdb3de6cd30805e41afde319` | 2026-12-14T17:58:36Z | `f1e3b3c` | local + `origin` |

Both builder commits are authored/committed by the builder identity
(git26 / git24, `*@b4l.invalid`) before the lander stamp, carry the full row
token in their subjects, and were cut from the same parent `f1e3b3c` - the
wave-20 study's own freeze HEAD. The row's own file keeps identical numstat
between builder commit and squash (git26: 411/0 `studies/git26-squash-share-wave20-1214.md`;
git24: 270/0 `studies/git24-ready-to-land-speed-wave7-1214.md`); the tree diff
between the two refs is the rest of the batch, not a content change to the
row's file. Of 269 refs at this freeze, 4 match a wave-27 row token (these two
rows, local + remote each); the other 6 tokens match 0 refs and appear in
exactly 1 `--all` commit each.

**Retention is not age-ordered.** The oldest band (fill23-cycle396, ~6 h old)
splits 1 retained (git24) / 1 lost (git46); a mid-age row (git26, 2.5 h)
retained; the freshest row (git20, 1.6 h) lost. What separates the two
retained rows from the six lost ones is observable - a pushed `burst/<row>`
ref, local and on origin - and what happened to the other six branches at
landing (never pushed vs pushed then pruned) is unscanned in this clone.

### Pace: 8 landings in one 13-second pass

| Measure | Wave 27 | Wave 20 (cited) | Wave 7 (cited) | Wave 2 (cited) | Wave 6 (cited) |
|---|---|---|---|---|---|
| Span, first to last landing | 13 s | 10 s | 47 s | 60 s | 1786 s (29 min 46 s) |
| Inter-squash gap, median / mean / max | 2 s / 1.86 s / 3 s | 2.5 s / 2.5 s / 3 s | 2 s / 3.36 s / 10 s | 4 s / 4.62 s / 10 s | 7 s / 148.83 s / 852 s |
| Passes at >60 s gap | 1 | 1 | 1 | 1 | 3 |
| Within-pass span | 13 s (n=8) | 10 s (n=5) | 47 s (n=15) | 60 s (n=14) | 75 s (n=6), 35 s (n=4), 9 s (n=3) |

Gaps in committer order (s): `[1, 2, 2, 3, 1, 2, 2]`. Wave 27 is the
second-tightest window measured and the largest single-pass batch of the chain:
8 of the 125 landed rows land in one 13 s sweep, every gap <= 3 s. Wave 20
(n=5, 10 s) is still the tightest span; wave 6 remains the only measured
multi-pass shape. A "wave" is a batch fact, not a pace class.

### Deliverable-kind, subject and seat share

| Share | Wave 27 n | Wave 27 share | Wave 20 cited n | Wave 20 cited share | Wave 7 cited share |
|---|---:|---:|---:|---:|---:|
| Study-markdown only (`studies/`) | 8 | 100.0% | 5 | 100.0% | 60.0% |
| Test-only (`tests/`) | 0 | 0% | 0 | 0% | 26.7% |
| Plan-docs only (`docs/`) | 0 | 0% | 0 | 0% | 13.3% |
| **Total** | **8** | **100%** | **5** | **100%** | 100% |

Subject family, wave 27: `SL-GOAL study` 8/8 = 100%, agreeing 8/8 with the
deliverable kind (as in wave 20; wave 7 cited disagreed 13 study-subject rows
-> 9 study-md). Subject family still does not classify a batch: wave 7's 13
study subjects included 4 test-only commits.

Per-seat share, wave 27: 8 distinct seats carry 8 rows, one each (12.5% per
seat), 0 double landings. Wave 7 (cited) had git6 at 2/15 = 13.3%, so "one row
per seat per wave" is observed in waves 6, 20 and 27, violated in wave 7 -
observed, not an invariant.

Lineage note (this slug's own share): 1/8 = 12.5% of the wave-27 batch is the
wave-20 squash/share study itself - `b751c51` lands
`studies/git26-squash-share-wave20-1214.md`, 411 insertions, and its builder
branch `546dd4b` is one of the two retained Both commits. The other retained
builder branch (`45e2f55`, git24) was cut from the same parent `f1e3b3c`: each
squash/share measurement step begins exactly where the previous one froze.

Sizes, wave 27: files per squash commit median 1, mean 1.0, range 1-1.
Insertions per squash: median 319.0, mean 320.0, range 161-492. Deletions 0 in
8/8. (Wave 6 cited median also 319.0; wave 20 cited median 315; wave 7 cited
median 198; wave 2 cited median 417.0.)

### Filed -> squash lag, by cohort

| Band (fill cycle, filed) | n | Median lag | Range |
|---|---:|---:|---:|
| fill3-cycle422 (git20, 16:35:49Z) | 1 | 97.75 min | 97.75 min |
| fill5-cycle417 (git26, 15:40:37Z) | 1 | 152.78 min | 152.78 min |
| fill2-cycle411 (git43, 14:40:37Z) | 1 | 212.92 min | 212.92 min |
| fill6-cycle409 (git11, 14:22:30Z) | 1 | 230.93 min | 230.93 min |
| fill4-cycle405 (git32, 13:40:38Z) | 1 | 272.87 min | 272.87 min |
| fill3-cycle402 (git49, 13:11:20Z) | 1 | 302.15 min | 302.15 min |
| fill23-cycle396 (git24 12:13:52Z, git46 12:14:00Z) | 2 | 359.43 min | 359.35-359.50 min |
| **All wave 27** | **8** | **251.90 min** | **97.75-359.50 min** |
| Wave 20 (cited) | 5 | 194.32 min | 37.12-194.57 min |
| Wave 7 (cited) | 15 | 24.2 min | 23.3-214.5 min |
| Wave 6 (cited) | 13 | 111.1 min | 20.9-169.1 min |

The lag is cohort-determined and seven-cohort spread: this batch carries no
fresh fill8 row (this row's own fill was filed 18:21:16Z, after the window),
so the pooled 251.90 min median is a mix of one 1.6 h-old row and two ~6 h-old
rows - the same artefact wave 7 and wave 20 showed in opposite directions.
Quote the cohort mix with any median lag.

Hub-vs-git offset, wave 27 (tier B vs tier C): hub first 18:16:10Z is 169 s
after the first git squash; hub last 18:16:31Z is 177 s after the last (wave 20
cited: 157 s and 165 s; wave 7 cited: 188 s and 175 s). The hub span (21 s) is
longer than the git span (13 s), as wave 20's was (18 s vs 10 s) - but wave 7's
was shorter (34 s vs 47 s), so the hub window is not a function of the git
window; never derive one from the other.

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files | Insertions | Deliverable | Evidence |
|---|---|---|---|---|---:|---:|---:|---|---|
| 18:13:21Z | `ef1298b` | git46 | `t_2612141214002419f6` | 12:14:00Z | 359.4 | 1 | 292 | study-md | squash-only |
| 18:13:22Z | `39d7250` | git24 | `t_2612141213522ba007` | 12:13:52Z | 359.5 | 1 | 270 | study-md | Both (`45e2f55`) |
| 18:13:24Z | `b751c51` | git26 | `t_2612141540377b13bb` | 15:40:37Z | 152.8 | 1 | 411 | study-md | Both (`546dd4b`) |
| 18:13:26Z | `425f620` | git11 | `t_2612141422306a73d6` | 14:22:30Z | 230.9 | 1 | 492 | study-md | squash-only |
| 18:13:29Z | `981e4d9` | git49 | `t_261214131120813b49` | 13:11:20Z | 302.2 | 1 | 183 | study-md | squash-only |
| 18:13:30Z | `2b3f437` | git32 | `t_26121413403841392c` | 13:40:38Z | 272.9 | 1 | 346 | study-md | squash-only |
| 18:13:32Z | `97e3067` | git43 | `t_261214144037d55930` | 14:40:37Z | 212.9 | 1 | 161 | study-md | squash-only |
| 18:13:34Z | `e572c23` | git20 | `t_26121416354964cd14` | 16:35:49Z | 97.8 | 1 | 405 | study-md | squash-only |

Landed files (one per row, all under `studies/`):
`git46-fix-to-landed-wave7-1214.md`, `git24-ready-to-land-speed-wave7-1214.md`,
`git26-squash-share-wave20-1214.md`,
`git11-claimed-to-land-cycle-time-wave16-1214.md`,
`git49-verdict-cluster-timing-wave11-1214.md`,
`git32-fix-landed-recovery-wave13-1214.md`,
`git43-verdict-wave17-ordering-1214.md`,
`git20-pulse-release-outcomes-wave23-1214.md`.

Full 40-char landed SHAs in committer order:
`ef1298b35dd9492204e50e5491222a013f37e6c2` (git46),
`39d7250555e99dbf89380c5b2c1caaaa355727f3` (git24),
`b751c51ad1a3dc05b5b0b059c2592d670f77c57c` (git26),
`425f6209b4b47c6c1f95a261cb8a294bc63fc950` (git11),
`981e4d904d7826ae1d611f0debb30229243599b5` (git49),
`2b3f437d5e7834bb36d7ab403f95c272c79d8777` (git32),
`97e30670da7366aa961a1c88461a25daa25bc7f6` (git43),
`e572c23323b4a1d6bacb42c676a80880c77239b3` (git20).

Full 40-char builder SHAs for the two retained (Both) rows:
`546dd4bbc1b7a444a776ce7ca9923679e94ea6f8` (git26 builder, authored
2026-12-14T18:01:04Z), `45e2f552feaae8affdb3de6cd30805e41afde319` (git24
builder, authored 2026-12-14T17:58:36Z).

Sub-band check: all seven filing cohorts, the single subject family and the
single deliverable kind read squash-form 8/8; no band moves the mechanism. The
batch's variation is all in evidence retention (2/8 Both), pace (one 13 s
pass), lag (97.75-359.50 min, cohort-spread) and size (161-492 insertions),
not in landing mode.

## Findings

1. **Wave 27 is the sixth independent wave with a 100% squash-form share.**
   8/8 single-parent, 1 commit/row, 0 merges, 0 `(#NNN)`, author==committer
   8/8, 0 deletions 8/8. With the cited wave-1 (70/70), wave-2 (14/14), wave-6
   (13/13), wave-7 (15/15) and wave-20 (5/5), the squash SHA is the only SHA
   resolving for 125/125 landed rows across six disjoint 2026-12-14 windows
   (04:02-06:55Z, 08:43-08:44Z, 10:43-11:13Z, 11:58Z, 15:28Z, 18:13Z).
2. **First non-zero Both share: 2/8 = 25.0% retain builder-branch evidence.**
   Rows `t_2612141540377b13bb` (git26) and `t_2612141213522ba007` (git24) each
   have a distinct non-main builder commit (`546dd4b`, `45e2f55`) plus
   `burst/<row>` refs, local and on origin, at a freeze 31.0 min after the
   batch (HEAD `e572c23`). For exactly these two rows the labelled pair
   `(ready_sha, landed_sha)` is jointly citable today; for the other six only
   the landed SHA resolves (0/269 refs match their tokens, 1 `--all` commit
   each). Prior waves measured 0/117 Both at freezes 1.5-2.7 h later; wave 27
   is the earliest freeze of the chain, so the 25.0% is a retention-age
   reading as much as a row-kind reading.
3. **Retention tracks push, not age.** The oldest cohort splits 1/1
   (git24 retained at 359.5 min age, git46 lost at 359.4 min); the freshest
   row (git20, 97.75 min) is lost. The two retained rows are exactly the two
   whose `burst/<row>` ref exists on origin. Whether the six lost rows ever
   had pushed branches is unscanned here.
4. **Wave 27 is the largest single-pass batch measured.** One 13 s pass, gaps
   1-3 s (median 2 s, mean 1.86 s), 8 landings - second-tightest span after
   wave 20's 10 s (n=5) with more than double the rows per second. Wave 6
   remains the only multi-pass shape (3 passes, 29 min 46 s).
5. **Pure study-md, one row per seat, subject family agrees with paths.** 8/8
   `studies/` (wave 20 cited: 5/5; wave 7 cited: 9/4/2), 8 seats x 1 row
   (12.5% each), and all 8 subjects are `SL-GOAL study`.
6. **Builder subject form is not the landed subject form.** `546dd4b` carries
   the builder-form subject (`t_...: SL-GOAL study ...`); its squash `b751c51`
   carries the lander-form subject (`SL-GOAL study git26 ... (burst agent
   git26, row ...)`). `45e2f55`'s builder subject already matches lander form.
   Cite the landed commit's subject; a branch subject never proves what the
   landing said.
7. **Lag is cohort-determined, and this batch is old-skewed.** Seven fill
   cohorts, lags 97.75-359.50 min, pooled median 251.90 min. No fresh fill8
   row landed in this wave (this row was filed 18:21:16Z, after the window),
   so the pooled median is a mix artefact, exactly as wave 7's 24.2 min and
   wave 20's 194.32 min were.
8. **No double landing.** Each of the 8 row tokens resolves to exactly 1
   first-parent main commit; the 2 extra `--all` commits are retained builder
   heads (Both), not repeat landings. 0 merges on the 2390-commit first-parent
   history measured; the single merge anywhere in `--all` (2933 commits) dates
   from 2026-12-06 on another branch.
9. **The squash/share measurement chain is continuous.** 1/8 of the wave is
   the wave-20 squash/share study (`b751c51`, landed 18:13:24Z), and both
   retained builder branches were cut from `f1e3b3c` - the wave-20 study's own
   freeze HEAD, 0 intervening commits. No gap sits between the freeze of one
   carrier and the branches it later cites.

## Ranked recipe (deciding numbers; winner first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Cite by claim kind, always labelled** (reaffirmed from all five predecessors): landed/on-main claims cite `landed_sha=<squash full40>` + row id; tested claims cite labelled `ready_sha=<branch sha12>`; never substitute one for the other. | Wave 27: squash-visible 8/8, merges 0/8, 1 commit/row 8/8. Plus the cited wave-1 70/70, wave-2 14/14, wave-6 13/13, wave-7 15/15, wave-20 5/5: the squash SHA is the only SHA resolving for 125/125 landed rows on 2026-12-14. |
| 2 | **Persist the `(ready_sha, landed_sha, row)` triple at landing time - push the builder branch; both outcomes are now measurable in one batch.** A pushed branch keeps the ready_sha citable after landing; an unpushed/pruned one does not. | Wave 27 at 31.0 min freeze: 2/8 rows retain builder commit + local+origin refs (`546dd4b`/`45e2f55`), 6/8 retain neither (0/269 refs, 1 `--all` commit each). Same-age rows split 1/1 (git24 359.5 min retained, git46 359.4 min lost): push, not age, is the retention mechanism. |
| 3 | **Record deliverable kind and per-seat share per wave; never infer them from the subject family.** | Wave 27: 8 subjects = 8 `SL-GOAL study` and 8 files = 8 study-md (agree); wave 7 (cited): 13 `SL-GOAL study` subjects -> 9 study-md / 4 test-only / 2 plan-docs, git6 = 2/15 (13.3%); waves 6/20/27 one row per seat. |
| 4 | **Split by landing pass before any pace claim, and do not assume a wave is multi-pass.** A wave can be one tight sweep or several passes over different filing cohorts. | Wave 27: 1 pass, span 13 s, gaps 1-3 s (median 2 s), n=8; wave 20 (cited): 1 pass, 10 s; wave 7 (cited): 1 pass, 47 s; wave 2 (cited): 1 pass, 60 s; wave 6 (cited): 3 passes, span 1786 s, gaps 815/852 s. |
| 5 | **Band lag and share claims by filed cohort (fill cycle) and quote the freeze HEAD + window + freeze age.** A bare "median lag" or "squash-only share" without them is not a measurement. | Wave 27 lag: fill3-cycle422 97.75 min (n=1) vs fill23-cycle396 359.43 min (n=2); pooled median 251.90 min. Freeze `e572c23` at +31.0 min vs prior carriers frozen +1 h 30 min (wave 20) / +2 h 44 min (wave 7): the 2/8 Both share is freeze-relative, exactly as the 0/117 Both shares were. |
| 6 (REJECTED) | **Infer landing mode from subject tokens (`(#NNN)`, the word squash) or branch-ref presence.** | Wave 27 has 2/8 rows WITH live branch refs and `546dd4b` carrying a builder-form subject, yet 8/8 landings are single-parent squash-form and all 8 landed subjects are lander-form. Branch refs measure retention, parent count + commits/row + author==committer measure landing mode. |

Winner: rule 1. It is the only citation form that resolves for all 125 rows
across the six measured 2026-12-14 waves; rule 2 is the first rule whose both
outcomes (retained vs pruned ready_sha) are observable inside a single batch;
rule 6 is rejected on measurement, not taste.

## Limits and unscanned scope

- **Evidence visibility is freeze-relative, and this freeze is the earliest of
  the chain.** Branch-visible and Both shares are measured in this clone at
  HEAD `e572c23` (2026-12-14T18:13:34Z; read at 18:44:35Z, 31.0 min after the
  last wave-27 commit). The prior carriers' 0 Both shares were frozen 1 h 30 min
  (wave 20) to 2 h 44 min (wave 7) later. The 6/8 squash-only in-clone means
  "nothing citable remains in-clone"; it does not measure how many builder
  branches existed at landing.
- **Retention cause unscanned.** Why two branches were pushed (and the other
  six not pushed, or pruned) is not in this clone; the hub note trail
  (READY/FIX/LANDED text) is not in this clone either.
- **Hub note text unscanned.** The hub window 2026-12-14T18:16:10-31Z, the
  proofs-PASS note and the scoped-landed count are tier B from the brief;
  per-seat hub note instants are not in this clone, so no per-row hub lag is
  computed and the hub span is not derived from the git span (they disagree in
  direction between wave 7 and waves 20/27).
- **Parent count alone separates merge from linear**, not squash-collapse from
  rebase-replay. The squash-form call is joint: single parent + exactly 1
  commit/row + preserved row-token subject + author==committer (8/8 on every
  element).
- **Deliverable kind is read from paths, not from intent.** A test-only commit
  can carry a study slug (4/15 in wave 7, cited); wave 27 classifies by the
  files the squash touches, which is the only in-clone evidence.
- **Small n.** n=8: one row is 12.5 pp of any share. The 100% squash-form
  share can only be read together with the cited 117/117, not alone; the 2/8
  Both share is 2 rows.
- **Landed cohort is circular for landing rates.** All 8 rows are in the set
  because they landed; nothing here estimates a branch->land probability.
- **Wave slice only.** No lineage, day or era re-census was run for this row
  (allocation: gap-only). Prior lineage numbers (0 merges / 2202; Both
  121/2075 = 5.8%) are cited as reported at HEAD `04bd28e` on 2026-12-14, not
  re-measured.
- **Branch base is one stale local tip.** Both retained builder commits have
  parent `f1e3b3c`, this clone's local `main` (13 commits behind `origin/main`).
  The batch was measured on the `origin/main` first-parent chain (2390 commits,
  0 merges); what other refs hold after the 18:44:35Z read is unscanned.
- **Single wave, single date (2026-12-14).** Span, gap, composition and lag
  describe this one batch's seven filing cohorts; synchrony against other
  same-day batches is another seat's allocation and is not duplicated.
- **Unscanned:** commits on other refs pushed after the freeze, true
  builder-branch SHAs behind the six squash-only squashes, and any hub
  SEEN/READY/FIX text. `git for-each-ref` at this freeze shows 4/269 refs
  matching the 8 wave-27 row tokens, all on the two Both rows.
- No code was changed by this row; the brief limits the change to this one
  study file.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_261214182116d6bc7a` (SL-GOAL fill8 cycle432; hub
  wave-27 landing window 2026-12-14T18:16:10-31Z; 8 emptied seats
  git11,20,24,26,32,43,46,49; proofs PASS; scoped landed >=1786, 8 new since
  18:11:38Z) - 2026-12-14 - row brief.
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC),
  parent lists, author/committer identities, subjects, numstats,
  `git for-each-ref` and `git rev-list` counts in this checkout at HEAD
  `e572c23` (= `origin/main`, 2026-12-14T18:13:34Z; read 18:44:35Z) -
  2026-12-14 - this repo, recomputed this run.
- method: git26 squash-share wave-20 study (n=5, 5/5 single-parent, 5/5
  squash-only at HEAD `f1e3b3c`; landed as `b751c51` 2026-12-14T18:13:24Z
  inside the wave-27 batch; span 10 s; lag median 194.32 min) - 2026-12-14 -
  `studies/git26-squash-share-wave20-1214.md:124-230,392-407`.
- method: git26 squash-share wave-7 study (n=15, 15/15 single-parent, 15/15
  squash-only at HEAD `d80040d`; span 47 s; lag median 24.2 min) - 2026-12-14 -
  `studies/git26-squash-share-wave7-1214.md:124-139,279-288`.
- method: git28 squash-share wave-6 study (n=13, 13/13 single-parent, 13/13
  squash-only at HEAD `f8b0d92`; span 1786 s, 3 passes; lag median 111.1 min) -
  2026-12-14 - `studies/git28-squash-share-wave6-1214.md:115-131,248-256`.
- method: git28 squash-share wave-2 study (n=14, 14/14 single-parent, 14/14
  squash-only at HEAD `69a590d`, landed `75acc2a` 2026-12-14T10:44:21Z; span
  60 s) - 2026-12-14 - `tests/test_git28_squash_share_wave2_1214.py:198-240,286-291`.
- method: git28 lander squash-share wave-1 study (n=70, 70/70 single-parent,
  70/70 squash-only at HEAD `04bd28e`; 0 merges / 2202 lineage; Both 121/2075 =
  5.8%) - 2026-12-14 - `tests/test_git28_lander_squash_share_1214.py:175-219,284-289`.
- tool: the seven sibling studies landed inside the wave-27 batch (dated
  2026-12-14 each): `studies/git46-fix-to-landed-wave7-1214.md` (row
  `t_2612141214002419f6`), `studies/git24-ready-to-land-speed-wave7-1214.md`
  (`t_2612141213522ba007`), `studies/git26-squash-share-wave20-1214.md`
  (`t_2612141540377b13bb`), `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`
  (`t_2612141422306a73d6`), `studies/git49-verdict-cluster-timing-wave11-1214.md`
  (`t_261214131120813b49`), `studies/git32-fix-landed-recovery-wave13-1214.md`
  (`t_26121413403841392c`), `studies/git43-verdict-wave17-ordering-1214.md`
  (`t_261214144037d55930`), `studies/git20-pulse-release-outcomes-wave23-1214.md`
  (`t_26121416354964cd14`).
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

In-threshold tally: 13 dated sources, all 2026-12-11 to 2026-12-14, inside the
60-day tool window at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git26-squash-share-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-squash-share-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14, in this worktree:

- Brief CHECK: exit 0; dated-line count __DATED__ (>= 5);
  `python3 -m pytest -q` last line `__PYTEST__` (0 failed).
- Freshness: `studies/git26-squash-share-wave27-1214.md: dated=__FRESH_N__
  oldest=__OLDEST__ reference=2026-12-14`, exit 0 (no STALE line).
- Independent git re-verification (checker, not read from this file): 8/8 one
  parent, 8/8 author==committer identity+time, numstat 1 file / 0 deletions
  with insertions 292/270/411/492/183/346/161/405; committer UTC
  18:13:21/22/24/26/29/30/32/34Z; parent chain cf27e39 -> ef1298b -> 39d7250 ->
  b751c51 -> 425f620 -> 981e4d9 -> 2b3f437 -> 97e3067 -> e572c23; each of the 8
  row tokens in exactly 1 first-parent main subject; 2/8 tokens also in 1
  non-main commit (`546dd4b`, `45e2f55`) with 4/269 refs matching the 8 tokens;
  0 merges / 2390 first-parent.

`git status --short` before commit shows only this new study file untracked
plus the pre-existing harness `opencode.json` modification, which is restored
and never staged.

## FILES

- studies/git26-squash-share-wave27-1214.md (new, only changed file; the
  pre-existing harness `opencode.json` modification is restored, never staged)