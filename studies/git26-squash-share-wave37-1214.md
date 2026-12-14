# SL-GOAL study: git26 squash-share-wave37 - squash form, evidence and composition share in the wave-37 landings (fill2 cycle446)

Slug: `git26-squash-share-wave37-1214` · Seat: git26 · Row: `t_26121420513581de6c`
(SL-GOAL fill2 cycle446) · Study date: 2026-12-14.

FILES: studies/git26-squash-share-wave37-1214.md (new; this file only)

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git26-squash-share-wave37-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git26-squash-share-wave37-1214.md` -> 0 lines.
The pre-existing harness `opencode.json` modification (present before this
row's first edit; the harness swapping the seat's model config to
`x-nvidia/stepfun-ai/step-5-preview`) is outside this row's brief, is restored
before commit, and is never staged.

DECIDED: restore (discard) the pre-existing `opencode.json` modification with
`git restore` before commit - it quotes no owner message, predates this row,
and Done-when #3 ("git status shows only your one new study file") forbids
staging it. This row edits no other file.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked
  rule: for the wave-37 landings (git image 2026-12-14T20:43:35-40Z; hub
  LANDED window 2026-12-14T20:46:21-27Z, tier B from this row's brief), what
  share is squash-form, what share carries squash-only evidence in-clone at
  this row's freeze, how is the batch composed by deliverable kind and seat,
  how broken up was the pass, and what are the filed->squash lags by cohort?
  Done-when: question, method (row sets + time fields, bands), results table
  (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned
  scope, >=5 dated citations, only this file changed, suite green.
- **BEST:** Extend the landed squash/share carriers under the same definitions
  and freeze discipline: wave-1 (n=70), wave-2 (n=14), wave-6 (n=13), wave-7
  (n=15), wave-20 (n=5), wave-27 (n=8), wave-30 (n=0 negative control). The
  double-landing/rework/recovery slice of this same wave is git8's allocation
  (`studies/git8-double-landing-wave37-rework-1214.md`, row
  `t_26121420513337c9f5`, branch commit `f2230fd8`) - cited, never re-owned.
  Gaps owned here: (1) the chain's smallest non-empty batch (n=3) measured end
  to end - mechanism, evidence cross, composition, pace, cohort lag; (2) the
  retention reading - the pass's three builder commits, live at git8's +0 min
  freeze, are absent at this row's +45.7 min freeze, which decides how a
  Both/squash-only share may be compared across waves; (3) git8's censored
  git26 refill leg, resolved by this row's own filing decode.
- **DATA:** Measured 2026-12-14 in this checkout at freeze HEAD `606b1c1`
  (= `origin/main`, committer 2026-12-14T21:29:23Z; read 2026-12-14T22:08:42Z)
  from `git log --first-parent` / `--all`, `git show --numstat`,
  `git for-each-ref`, `git rev-list` counts, `git cat-file` probes, and
  parent/identity/subject fields (tier C, `%cI` converted to UTC). Filed times
  decoded from row-id prefixes (tier D), cross-read against git8's independent
  decodes. Hub LANDED window 2026-12-14T20:46:21-27Z and the proofs-PASS note
  are brief-supplied (tier B); per-seat hub note instants are not in this clone.
- **PLAN:** (1) stand-down above; (2) freeze the 3-commit wave-37 pass from
  committer times; (3) classify mechanism, evidence visibility, deliverable
  kind, seat share, pace and cohort lag; (4) cross the retention reading
  against the cited carriers' freeze ages; (5) ranked recipe with deciding
  numbers; (6) limits; (7) checker runs the brief CHECK, the freshness tool
  and the full suite.
- **DONE-10/10:** every Done-when line above is met with its check's own output
  recorded in CHECK output below; any line the clone cannot support is marked
  unscanned, not claimed.

Note on form: the kit preamble names `tools/test_study_door.py` as the
FIRST-GO check; re-measured 2026-12-14 this run, `tools/` still holds no such
file (only `study_freshness_check.py`). The sibling 2026-12-14 studies use the
embedded STUDY note plus the brief CHECK and the freshness tool; no door pass
is claimed.

## Question

The burst lander puts one single-parent commit on main per landed row (the
squash SHA); the builder's branch head quoted in the READY note is a different
SHA. Six landed squash/share carriers measured that split and the in-clone
evidence share for waves 1, 2, 6, 7, 20 and 27, and the wave-30 study measured
the absence case (n=0). This study is the wave-37 slice only, gap-only against
all seven: for the 3 rows whose hub LANDED stamps fall in
2026-12-14T20:46:21-27Z (git image 20:43:35-40Z), what share of landings is
squash-form, what share carries squash-only evidence in this clone at this
row's freeze, how is the batch composed by deliverable kind and seat, how
broken up was the landing pass, and which lag does each filing cohort show?

## Method

**Row set (primary, tier C git + tier B hub), n=3.** Every first-parent commit
with committer time in [2026-12-14T20:43:35Z, 2026-12-14T20:43:40Z] - the
git-side image of the brief's window. The 3 commits name 3 distinct row tokens
and 3 distinct seats (git8, git26, git1 in committer order) - exactly the 3
seats the brief names as emptied by this wave. Freeze: HEAD `606b1c1`
(2026-12-14T21:29:23Z = `origin/main` tip in this clone); measured
2026-12-14T22:08:42Z, 45 min 43 s after the pass's last squash. The brief
states the landings at 20:46:21-27Z while the committer window here is
20:43:35-40Z, a 161-172 s offset inside the cited 157-188 s band (wave 20:
157-165 s; wave 27: 169-177 s; wave 7: 175-188 s); per-seat hub note instants
are not in this clone (tier B), so the two clocks are never paired per seat
here.

**Bands.**

- **Landing pass (tier C):** maximal runs with committer gap <= 60 s. Wave 37
  is a single pass: span 5 s, largest gap 3 s. The preceding main commit
  `0c06987` (git16, 2026-12-14T20:28:49Z) is 886 s before the pass; the
  following main commit `03df352` (git3, 2026-12-14T21:13:37Z) is 1797 s after.
- **Filed cohort (tier D row-id chars 2-13 as YYMMDDHHMMSS, cross-checked
  against tier C subject tags `[fillN-cycleM]` and against git8's decodes):**
  three filing instants inside a 27.25 min spread - a planned SL-X row
  (git8, 18:39:36Z), fill6-cycle435 (git1, 18:56:28Z), fill7-cycle436
  (git26, 19:06:51Z). This row's own fill2-cycle446 row was filed 20:51:35Z,
  after the window; no fresh fill row landed in this wave, as in wave 27.
- **Deliverable kind (tier C, from `git show --numstat`):** study-markdown only
  (all paths under `studies/`), kit-rule doc (paths under `skills/`).
- **Subject family (tier C):** `SL-GOAL study` vs `SL-X` vs other.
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
n=13, wave-7 n=15, wave-20 n=5, wave-27 n=8 and wave-30 n=0 numbers from the
landed carriers below; no lineage or era re-census here (allocation: gap-only,
wave slice only). The double-landing/rework/recovery slice of this same wave is
git8's row and is cited from its study file, not re-owned.

## Results

### Mechanism and evidence: squash-form and squash-only share

| Measure | Wave 37 (this study) | Wave 30 (cited) | Wave 27 (cited) | Wave 20 (cited) | Wave 7 (cited) |
|---|---|---|---|---|---|
| Landings (n) | **3** | 0 | 8 | 5 | 15 |
| Single-parent (squash-form) | **3/3 = 100%** | 0/0 = n/a | 8/8 = 100% | 5/5 = 100% | 15/15 = 100% |
| Merges | **0/3** | 0/0 | 0/8 | 0/5 | 0/15 |
| Commits per row on main = 1 | **3/3 rows** | n/a | 8/8 rows | 5/5 rows | 15/15 rows |
| Author = committer (identity + time) | **3/3** | n/a | 8/8 | 5/5 | 15/15 |
| `(#NNN)` subject suffix | **0/3** | n/a | 0/8 | 0/5 | 0/15 |
| Squash-visible (main subject token) | **3/3 = 100%** | n/a | 8/8 = 100% | 5/5 = 100% | 15/15 = 100% |
| Branch-visible (distinct non-main `--all` commit) | **0/3** | n/a | 2/8 = 25.0% | 0/5 | 0/15 |
| `burst/<row>` ref present in clone | **0/3** | n/a | 2/8 = 25.0% | 0/5 | 0/15 |
| Squash-only | **3/3 = 100%** | n/a | 6/8 = 75.0% | 5/5 = 100% | 15/15 = 100% |
| Both | **0/3 = 0%** | n/a | **2/8 = 25.0%** | 0/5 | 0/15 |
| Double landings (row token -> >1 commit on main) | **0/3** | 0/0 | 0/8 | 0/5 | 0/15 |

Wave 37 is the seventh measured wave with a 100% squash-form share and the
smallest non-empty batch of the chain (prior minimum n=5): with the cited
wave-1 (70/70), wave-2 (14/14), wave-6 (13/13), wave-7 (15/15), wave-20 (5/5)
and wave-27 (8/8), the squash SHA is the only SHA resolving for **128/128**
landed rows across seven disjoint 2026-12-14 windows; wave-30's n=0 slice adds
no rows. The mechanism is unchanged - and the evidence cross reads squash-only
3/3 at this row's freeze.

**The retention reading behind the 0/3 Both (tier C at two labelled freezes).**

| Row (landed_sha) | Seat | Builder commit cited at git8's +0 min freeze | Builder commit time | State at this row's freeze (+45.7 min) |
|---|---|---|---|---|
| `be74dd5c01b7a38c49c93bd947aec9b75b5a473c` | git8 (`t_26121418393608b591`) | `b1c313f` | 2026-12-14T20:27:58Z | absent: 0 in `git log --all`, `git cat-file -t` -> not a valid object name |
| `42d770e4bb090a403a18bf506bfdb54d1a813baa` | git26 (`t_261214190651cf79de`) | `da9aea0` | 2026-12-14T20:39:39Z | absent: 0 in `git log --all`, `git cat-file -t` -> not a valid object name |
| `16bcf3d4c087646451bf666b038477234c14a4a0` | git1 (`t_2612141856288b8c31`) | `f404373` | 2026-12-14T20:41:04Z | absent: 0 in `git log --all`, `git cat-file -t` -> not a valid object name |

Each of the 3 row tokens appears in exactly 1 commit in `git log --all` (its
squash), 1 first-parent main commit, and 0 refs in `git for-each-ref` at this
freeze; the clone's 9 local `burst/<row>` refs all point at HEAD `606b1c1` and
none matches a wave-37 token. The three builder commits are measured live at
git8's freeze HEAD `16bcf3d` (+0 min, tier C, cited from
`studies/git8-double-landing-wave37-rework-1214.md`, 2026-12-14) and are gone
- objects, not only refs - at this row's freeze HEAD `606b1c1` (+45.7 min).
So this wave's squash-only 3/3 is a retention statement at a labelled freeze
age, not a statement that builder branches never existed.

**Retention across the chain is freeze-age-relative, and not age-ordered:**

| Carrier | Freeze HEAD | Freeze age after its last squash | Both share |
|---|---|---|---|
| Wave 37 (this study) | `606b1c1` (2026-12-14T21:29:23Z) | **+45.7 min** | **0/3 = 0%** |
| Wave 27 (cited) | `e572c23` (2026-12-14T18:13:34Z) | +31.0 min | 2/8 = 25.0% |
| Wave 20 (cited) | `f1e3b3c` | +1 h 30 min | 0/5 = 0% |
| Wave 7 (cited) | `d80040d` | +2 h 44 min | 0/15 = 0% |

The cited wave-27 reading (25.0% Both) and this wave's reading (0%) are
compatible measurements at two freeze ages 14.7 min apart - never a trend line.

### Pace: 3 landings in one 5-second pass

| Measure | Wave 37 | Wave 27 (cited) | Wave 20 (cited) | Wave 7 (cited) | Wave 2 (cited) | Wave 6 (cited) |
|---|---|---|---|---|---|---|
| Landings (n) | 3 | 8 | 5 | 15 | 14 | 13 |
| Span, first to last landing | **5 s** | 13 s | 10 s | 47 s | 60 s | 1786 s (29 min 46 s) |
| Inter-squash gap, median / mean / max | 2.5 s / 2.5 s / 3 s | 2 s / 1.86 s / 3 s | 2.5 s / 2.5 s / 3 s | 2 s / 3.36 s / 10 s | 4 s / 4.62 s / 10 s | 7 s / 148.83 s / 852 s |
| Passes at >60 s gap | 1 | 1 | 1 | 1 | 1 | 3 |
| Landings per second | 0.60 | 0.62 | 0.50 | 0.32 | 0.23 | 0.007 |

Gaps in committer order (s): `[2, 3]`. Wave 37 is the smallest non-empty batch
measured (n=3) and the second-densest after wave 27's 0.62 landings/s; wave 6
remains the only measured multi-pass shape. A "wave" is a batch fact, not a
pace class - and at n=3 one landing moves any rate by 33 pp.

### Deliverable-kind, subject and seat share

| Share | Wave 37 n | Wave 37 share |
|---|---:|---:|
| Study-markdown only (`studies/`) | 2 | 66.7% |
| Kit-rule doc (`skills/superleader/references/`) | 1 | 33.3% |
| **Total** | **3** | **100%** |

Subject family, wave 37: `SL-GOAL study` 2/3 = 66.7% (git26 squash-share-wave30
`[fill7-cycle436]`, git1 double-landing-wave29-rework `[fill6-cycle435]`),
`SL-X` 1/3 = 33.3% (git8 I-s07-repeated-fault-check), agreeing 3/3 with the
deliverable kind (as in waves 20 and 27; wave 7 cited disagreed 13 study
subjects -> 9 study-md / 4 test-only / 2 plan-docs). Subject family still does
not classify a batch.

Per-seat share, wave 37: 3 distinct seats carry 3 rows, one each (33.3% per
seat), 0 same-pass doubles - agreeing with git8's independent no-double reading
for this same pass (3 rows / 3 seats, cited). "One row per seat per wave" is
observed in waves 6, 20, 27 and 37, violated in wave 7 - observed, not an
invariant.

Lineage note (this slug's own share): 1/3 = 33.3% of the wave-37 batch is this
slug's chain itself - `42d770e` lands
`studies/git26-squash-share-wave30-1214.md` (the wave-30 negative-control
carrier, n=0 in its named window 19:01:43-19:02:03Z), the same relay shape as
wave 27's 1/8 (the wave-20 carrier landing inside the wave-27 batch).

Sizes, wave 37: files per squash 1, 1, 1 (median 1.0). Insertions per squash
median 154.0, mean 130.3, range 8-229 (git8 8, git26 229, git1 154).
Deletions 1/3 (git8's carrier is 8+/8-; both study carriers 0-): the first
deletion-bearing carrier measured in this slug's chain (waves 20 and 27
measured 0/5 and 0/8 deletions; wave-30 n=0).

### Filed -> squash lag, by cohort

| Band (filing cohort) | n | Median lag | Range |
|---|---:|---:|---:|
| Planned SL-X row (git8, filed 18:39:36Z) | 1 | 123.98 min | 123.98 min |
| fill6-cycle435 (git1, filed 18:56:28Z) | 1 | 107.20 min | 107.20 min |
| fill7-cycle436 (git26, filed 19:06:51Z) | 1 | 96.77 min | 96.77 min |
| **All wave 37** | **3** | **107.20 min** | **96.77-123.98 min** |
| Wave 27 (cited) | 8 | 251.90 min | 97.75-359.50 min |
| Wave 20 (cited) | 5 | 194.32 min | 37.12-194.57 min |
| Wave 7 (cited) | 15 | 24.2 min | 23.3-214.5 min |

The three filing cohorts sit inside a 27.25 min spread (18:39:36-19:06:51Z) -
the tightest cohort spread of the chain (wave 27: seven cohorts over ~6.4 h;
wave 20: 37.12-194.57 min). The 1635 s filed spread collapses into the 5 s land
window (5/1635 = 0.31%, the same 0.31% git8 measured independently). Landing
order inverts filing order once: git26 filed 643 s after git1
(19:06:51Z vs 18:56:28Z) and landed 3 s before it (20:43:37Z vs 20:43:40Z) -
the queue, not the filing clock, sets the order.

Hub-vs-git offset, wave 37 (tier B vs tier C): hub first 20:46:21Z is 166 s
after the first git squash; hub last 20:46:27Z is 167 s after the last; the
full bracket is [161, 172] s (the same bracket git8 computed). Wave 37 sits
inside the cited 157-188 s band (wave 20: 157-165 s; wave 27: 169-177 s;
wave 7: 175-188 s). The hub span (20:46:21-27Z, 6 s) and the git span (5 s)
are both quoted, and neither is derived from the other.

### Per-row batch table (committer order)

| Committer UTC 2026-12-14 | Short SHA | Seat | Row | Filed (tier D) | Filed->squash min | Files | + / - | Deliverable | Evidence |
|---|---|---|---|---|---:|---:|---|---|---|
| 20:43:35Z | `be74dd5` | git8 | `t_26121418393608b591` | 18:39:36Z | 123.98 | 1 | 8 / 8 | kit-rule doc | squash-only |
| 20:43:37Z | `42d770e` | git26 | `t_261214190651cf79de` | 19:06:51Z | 96.77 | 1 | 229 / 0 | study-md | squash-only |
| 20:43:40Z | `16bcf3d` | git1 | `t_2612141856288b8c31` | 18:56:28Z | 107.20 | 1 | 154 / 0 | study-md | squash-only |

Landed files (one per row): `skills/superleader/references/self-improvement-retro.md`
(git8, the I-s07 rule reword), `studies/git26-squash-share-wave30-1214.md`
(git26, this slug's wave-30 carrier),
`studies/git1-double-landing-wave29-rework-1214.md` (git1).

Full 40-char landed SHAs in committer order:
`be74dd5c01b7a38c49c93bd947aec9b75b5a473c` (git8),
`42d770e4bb090a403a18bf506bfdb54d1a813baa` (git26),
`16bcf3d4c087646451bf666b038477234c14a4a0` (git1).
Parent chain: `0c06987` (20:28:49Z) -> `be74dd5` -> `42d770e` -> `16bcf3d` ->
`03df352` (21:13:37Z); 0 merges on the 2458-commit first-parent history of
main measured at this freeze.

Sub-band check: all three filing cohorts, the mixed subject families and the
mixed deliverable kinds read squash-form 3/3; no band moves the mechanism. The
batch's variation is all in evidence retention (0/3 Both at +45.7 min),
composition (2/3 study-md + 1/3 kit-rule doc), pace (one 5 s pass, n=3) and
size (8-229 insertions), not in landing mode.

## Findings

1. **Wave 37 is a 100% squash-form slice on the chain's smallest non-empty
   batch.** 3/3 single-parent, 1 commit/row, 0 merges (0/2458 first-parent at
   freeze), 0 `(#NNN)`, author==committer identity+time 3/3 (the lander stamp
   `B4L Fleet <fleet@b4l.invalid>`, author time identical to committer time on
   all three - the same stamp form the wave-27-era commits `e572c23`,
   `b751c51`, `39d7250` carry, re-checked this run). With the cited six
   measured waves, the squash SHA is the only SHA resolving for 128/128 landed
   rows across seven disjoint 2026-12-14 windows; wave-30's n=0 slice adds none.
2. **The evidence cross reads squash-only 3/3, and the deciding numbers are
   freeze-relative.** At freeze HEAD `606b1c1` (+45.7 min after the pass):
   0/3 tokens in any non-main commit, 0/3 `burst/<row>` refs, 9 local burst
   refs all at HEAD and none matching a wave-37 token. The same pass's three
   builder commits (`b1c313f` 20:27:58Z, `da9aea0` 20:39:39Z, `f404373`
   20:41:04Z) were measured live at git8's +0 min freeze
   and are absent at +45.7 min - objects, not only refs. Wave 27's 2/8 Both
   was frozen at +31.0 min; this wave's 0/3 at +45.7 min. Both are retention
   readings; neither is a trend.
3. **The first non-study carrier of the chain landed in this wave.** 2/3
   `studies/` (study-md) + 1/3 `skills/superleader/references/` (8+/8-), the
   chain's first deletion-bearing squash (waves 20 and 27 measured 0/5 and 0/8
   deletions). Subject families (`SL-GOAL study` 2/3, `SL-X` 1/3) agree with
   the paths 3/3 here, but wave 7 (cited) shows the subject never classifies a
   batch by itself.
4. **One 5 s pass, three cohorts, 27.25 min of filing spread collapsed.**
   Gaps `[2, 3]` s, median 2.5 s, 0.60 landings/s (second-densest after wave
   27's 0.62). Filed order git8 -> git1 -> git26 vs landed order
   git8 -> git26 -> git1: one inversion (git26 filed 643 s after git1, landed
   3 s before). Filed->squash lags 96.77-123.98 min, pooled median 107.20 min
   (n=3) - mid-chain against the cited 24.2 / 194.32 / 251.90 min medians.
5. **The hub clock trails the git clock inside the standing band.** Hub first
   166 s after git first, hub last 167 s after git last (bracket [161, 172] s),
   inside the cited 157-188 s band (waves 20, 27, 7). No per-seat hub instant
   is in this clone, so no per-row hub lag is computed.
6. **This row's own filing clears git8's censored git26 leg.** git8's study
   records git26's replacement-row id as NIC at its freeze; this row is it -
   `t_26121420513581de6c`, filed 2026-12-14T20:51:35Z (tier D decode),
   a 478 s refill-filed lag after git26's land `42d770e` (20:43:37Z), the same
   478 s leg git8 measured for its own seat.
7. **The squash/share measurement chain is continuous.** 1/3 of the wave is
   the previous carrier (`42d770e` lands the wave-30 study, a negative
   control), as 1/8 of wave 27 was the wave-20 carrier - each measurement step
   lands inside the next wave it measures.

## Ranked recipe (deciding numbers; winner first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Quote every evidence share with its freeze age and ref state; retention is freeze-relative, and Both shares are never comparable across freeze ages.** | Wave 37: Both 0/3 at +45.7 min (HEAD `606b1c1`) with the pass's 3 builder commits live at +0 min (git8's freeze `16bcf3d`) and absent at +45.7 min (0 in `git log --all`, objects gone). Wave 27: Both 2/8 = 25.0% at +31.0 min. Waves 20/7: 0/5 and 0/15 at +1 h 30 min / +2 h 44 min. |
| 2 | **Pool the squash-form verdict across waves; never pool the evidence-share verdict.** | 128/128 single-parent, 1 commit/row, 0 merges (0/2458 first-parent), 0 `(#NNN)`, author==committer 3/3 across seven disjoint windows (wave 37: 3/3 on every element). Evidence visibility is a per-freeze reading, not a wave property. |
| 3 | **Classify a batch by the files the squash touches, never by the subject; this wave is the chain's first non-study carrier.** | Wave 37: studies/ 2/3 = 66.7%, skills/superleader/references/ 1/3 = 33.3% (8+/8-), insertions 8/229/154 (median 154), deletions 1/3. Subjects: `SL-GOAL study` 2/3 + `SL-X` 1/3, agreeing 3/3 here; wave 7 cited disagreed (13 study subjects -> 9/4/2). |
| 4 | **Split by landing pass and filing cohort before any pace or lag claim; at n=3 one row is 33 pp of any share.** | Wave 37: 1 pass, span 5 s, gaps `[2, 3]` s; 3 cohorts inside 27.25 min (18:39:36-19:06:51Z), pooled median lag 107.20 min (96.77-123.98); 1635 s filed spread -> 5 s land window (0.31%), 1 inversion (643 s). |
| 5 | **Cite landed_sha for landed claims and ready_sha for ready claims, always labelled; at this freeze only landed SHAs resolve for wave-37 rows.** | Wave 37: squash-visible 3/3 (row token in each landed subject); 0/3 tokens in any non-main commit or ref at `606b1c1`; the 3 ready_shas exist only as cited tier-C readings at git8's +0 min freeze. |
| 6 (REJECTED) | **Read 0/3 branch-visible as "no builder branch ever existed", or as a fall from wave 27's 25.0%.** | git8 measured the three builder commits live at +0 min (`b1c313f`, `da9aea0`, `f404373`); at +45.7 min neither objects nor refs resolve them. The 25.0% and the 0% are two retention readings 14.7 min apart in freeze age, same pass family. |

Winner: rule 1. It is the only citation form that keeps a Both share honest
across freezes: wave 37 contributes the chain's first case where the same
pass's builder commits are measurable at one freeze and gone at another, which
is exactly the ambiguity the wave-27 carrier flagged as "freeze-relative".
Rules 2-5 carry the unchanged mechanism verdict, the new composition reading
and the lag/pace bands; rule 6 is rejected on measurement, not taste.

## Limits and unscanned scope

- **Small n.** n=3: one row is 33.3 pp of any share. The 100% squash-form
  share can only be read together with the cited 125/125, not alone; the
  sizes (8/229/154 insertions) and the single deletion-bearing carrier are 3
  rows.
- **Evidence visibility is freeze-relative, and this freeze is 45.7 min after
  the pass.** Branch-visible and Both shares are measured at HEAD `606b1c1`
  (2026-12-14T21:29:23Z; read 22:08:42Z). The squash-only 3/3 means "nothing
  citable remains in-clone"; it does not measure how many builder branches
  existed at landing - and this wave is the chain's first case where the
  branches' existence at +0 min is directly evidenced (by git8's study) while
  their objects are gone by +45.7 min.
- **Retention cause unscanned.** Why the three builder commits were pruned
  (never pushed vs pushed then pruned) is not in this clone; the hub note
  trail (READY/FIX text) is not in this clone either.
- **Hub note text unscanned.** The hub window 2026-12-14T20:46:21-27Z, the
  proofs-PASS note and the scoped-landed count are tier B from the brief;
  per-seat hub note instants are not in this clone, so no per-row hub lag is
  computed and the hub span is not derived from the git span.
- **Parent count alone separates merge from linear**, not squash-collapse from
  rebase-replay. The squash-form call is joint: single parent + exactly 1
  commit/row + preserved row-token subject + author==committer (3/3 on every
  element here, and on the wave-27-era commits re-checked for the stamp form).
- **Landed cohort is circular for landing rates.** All 3 rows are in the set
  because they landed; nothing here estimates a branch->land probability.
- **Wave slice only, and wave ids are engine-assigned.** No lineage, day or
  era re-census was run (allocation: gap-only). This "wave-37" is the
  2026-12-14 fill-cycle pass named by this row's brief; the 2026-12-12
  burst_lander wave-37 (n=23) is a different wave, cited for naming hygiene
  only. Post-wave passes visible at this freeze (the 5-commit 21:13:37-49Z
  pass; the 21:29:23Z tip) and clone-newest `3dad3f1` (git31, 2026-12-14T21:41:21Z,
  row `t_2612141843346b5b47`, in-flight) are other waves or unlanded context,
  never pooled.
- **git8's parallel slice is cited, not re-owned.** The no-double reading,
  the 3/3 patch-id carry, the builder-commit instants and the [161, 172] s
  bracket are quoted from `studies/git8-double-landing-wave37-rework-1214.md`
  (branch commit `f2230fd8`, in-flight at this freeze) and cross-checked
  against this row's own git fields wherever both exist; divergence would be
  reported, none was found.
- No code was changed by this row; the brief limits the change to this one
  study file.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_26121420513581de6c` (SL-GOAL fill2 cycle446; hub
  wave-37 LANDED window 2026-12-14T20:46:21-27Z; emptied seats git8, git26,
  git1 with row tokens; proofs PASS; git1 still covered; scoped landed >=1831,
  3 new since 20:41:29Z) - 2026-12-14 - row brief.
- tool: `git log --first-parent` / `--all` committer times (`%cI` to UTC),
  parent lists, author/committer identities, subjects, numstats,
  `git for-each-ref`, `git rev-list` counts and `git cat-file` probes in this
  checkout at freeze HEAD `606b1c1` (= `origin/main`, 2026-12-14T21:29:23Z;
  read 22:08:42Z) - 2026-12-14 - this repo, recomputed this run.
- method: git8 double-landing wave-37 rework study (the same wave's other
  slice: 3 rows/3 seats no-double, patch-id carry 3/3, builder commits
  `b1c313f`/`da9aea0`/`f404373` at freeze `16bcf3d` +0 min, git26 refill leg
  NIC, hub bracket [161, 172] s) - 2026-12-14 -
  `studies/git8-double-landing-wave37-rework-1214.md` (branch commit
  `f2230fd8`).
- method: git26 squash-share wave-30 study (n=0 negative control in window
  19:01:43-19:02:03Z; landed as `42d770e` 2026-12-14T20:43:37Z inside the
  wave-37 pass) - 2026-12-14 -
  `studies/git26-squash-share-wave30-1214.md`.
- method: git26 squash-share wave-27 study (n=8, 8/8 single-parent, Both 2/8 =
  25.0% at +31.0 min, lag median 251.90 min, hub offsets 169-177 s, span 13 s)
  - 2026-12-14 - `studies/git26-squash-share-wave27-1214.md`.
- method: git26 squash-share wave-20 study (n=5, 5/5 squash-only at +1 h 30
  min, lag median 194.32 min, span 10 s) - 2026-12-14 -
  `studies/git26-squash-share-wave20-1214.md`.
- method: git26 squash-share wave-7 study (n=15, 9/4/2 kind split, span 47 s,
  lag median 24.2 min) - 2026-12-14 -
  `studies/git26-squash-share-wave7-1214.md`.
- method: git28 squash-share wave-6 study (n=13, span 1786 s, 3 passes) and
  wave-2 study (n=14, span 60 s) - 2026-12-14 -
  `studies/git28-squash-share-wave6-1214.md`,
  `tests/test_git28_squash_share_wave2_1214.py`.
- method: git28 lander squash-share wave-1 study (n=70, 70/70 single-parent,
  70/70 squash-only) - 2026-12-14 -
  `tests/test_git28_lander_squash_share_1214.py`.
- method: batch landing synchrony carrier (author==committer lander-stamp
  rule) - 2026-12-14 - `tests/test_git41_batch_landing_synchrony_1214.py`.
- tool: the other wave-37 (2026-12-12 burst pass, n=23; cited for naming
  hygiene only, not pooled) - 2026-12-12 -
  `studies/git7-wave37-landing-1212.md`,
  `studies/git13-wave37-landing-1212.md`.
- tool: study freshness checker used by the brief CHECK - 2026-12-14 -
  `tools/study_freshness_check.py`.
- tool: `tools/test_study_door.py` named by the kit preamble, re-measured
  ABSENT in this clone - 2026-12-14 - `tools/` listing.

In-threshold tally: 13 dated sources, all 2026-12-12 to 2026-12-14, inside the
60-day tool window at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git26-squash-share-wave37-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-squash-share-wave37-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-squash-share-wave37-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-14, in this worktree:

- Brief CHECK: exit 0; dated-line count 52 (>= 5);
  `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in
  79.07s (0:01:19)` (0 failed).
- Freshness: `studies/git26-squash-share-wave37-1214.md: dated=20
  oldest=2026-12-12 reference=2026-12-14`, exit 0 (no STALE line).
- Independent git re-verification (checker, not read from this file): 3/3 one
  parent; 3/3 author==committer identity+time; numstat 1 file per squash with
  insertions 8/229/154 and deletions 8/0/0; committer UTC 20:43:35/37/40Z;
  parent chain 0c06987 -> be74dd5 -> 42d770e -> 16bcf3d; each of the 3 row
  tokens in exactly 1 first-parent main subject, 0 non-main commits in
  `git log --all`, 0 refs in `git for-each-ref`; builder commits b1c313f /
  da9aea0 / f404373 absent (not valid object names) at HEAD `606b1c1`; 0 merges
  / 2458 first-parent.

`git status --short` before commit shows only this new study file untracked
plus the pre-existing harness `opencode.json` modification, which is restored
and never staged.

## FILES

- studies/git26-squash-share-wave37-1214.md (new, only changed file; the
  pre-existing harness `opencode.json` modification is restored, never staged)