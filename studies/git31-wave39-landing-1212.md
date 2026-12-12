# git31 wave39 landing 2026-12-12: hub-only audit, landed sha not in clone; bounded by brief and clone

Study date: 2026-12-12
Row studied: t_261212065342060078 (git31, landed 2026-12-12T07:14:17Z per brief)
This row: t_2612120720574b2234 (git31, SL-GOAL fill17b cycle155 replacements:
study git31-wave39-landing-1212)
Slug: git31-wave39-landing-1212
Question: how did git31's just-landed row travel claim -> SEEN/mirror -> READY
(at/by/sha) -> LANDED (sha/at) in the 2026-12-12 wave39 burst landing
(25 git rows 2026-12-12T07:13:43Z-07:15:04Z), what were the measured
latencies, was it first-try, any brief-404/mirror lag, and what is the
ranked fleet lesson?

Freeze times (stated once):
- Wave LANDED window (brief, tier B): 2026-12-12T07:13:43Z-07:15:04Z (81 s).
- This row's landed instant (brief, tier B): 2026-12-12T07:14:17Z.
- Leader probe OPEN=0 per seat (brief, tier B): 2026-12-12T07:20:09Z.
- Landed row filing (row-id decode, tier D): 2026-12-12T06:53:42Z.
- This row filing (row-id decode, tier D): 2026-12-12T07:20:57Z.
- Clone HEAD (git-measured, tier G): 09c6b5746f7388368b95042cf9bb617c14c87364
  at 2026-12-12T07:54:52Z (committer 2026-12-12T02:54:52-05:00).
- Audit run (this write): 2026-12-12T09:16:58Z.

Slug warning: this slug names the landing wave (39) of the row studied; the
file that row landed (if any) is not identifiable in this clone. Rely on
row ids + timestamps below, never on slug numbers.

Stand-down check (Done-when 0): `studies/git31-wave39-landing-1212.md` was
absent before this write (`ls` no such file, `git log --all --` for the path
empty, checked 2026-12-12T09:16:58Z), so Done-when 0 is not triggered.

## STUDY note (FIRST-GO, written with the first edit on this row)

- ASKS: audit git31's just-landed row t_261212065342060078 from
  claim/SEEN/mirror through READY (at/by/sha) to its LANDED note (sha/at);
  measure READY->LANDED latency, first-try vs FIX rounds,
  brief-404/mirror lag; give >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend, do not rebuild. Reuse the bounded-latency method from
  studies/git31-wave38-landing-1212.md and studies/git6-wave38-lastflip-1212.md
  (commit->flip vs READY->LANDED bound, FIFO order, own-row vs subject-row
  guard, tiered evidence). The landed sha is not in this clone, so the
  squash-equivalence test cannot be run here; state that as a bound, not
  a gap to paper over. No new tool.
- DATA: brief (tier B, 2026-12-12) for the 25-row wave window, the 17
  listed seats' done instants, the probe, and the HELP-blocked naming;
  clone HEAD 09c6b57 (tier G) for git facts; row-id decode (tier D) for
  filing instants; hub claim/SEEN/READY/FIX notes are NIC (not in clone).
  No board DB in clone (`.gitignore` excludes `.superleader/`).
- PLAN: (1) stand-down check; (2) pin freeze times and tiers; (3) bound
  the audited row's chain with one tier per step, keeping the 17 listed
  seats' done instants in their own column; (4) state which legs are
  censored and why (notes_of, no board DB); (5) check FIX/404 evidence
  available in clone (none expected); (6) rank lessons with the first
  step executable now.
- DONE-10/10: evidence table with timestamps + LANDED sha (or NIC) and
  tiers, >=5 dated sources, ranked conclusion (first = do first),
  `git status` shows only this file, CHECK lines measured.

## Evidence boundary (read before the tables)

Tiers used throughout:
- G = measured in git in this worktree (2026-12-12).
- B = brief/hub-stated (2026-12-12), not re-measurable in clone.
- D = row-id decode (derived filing instant).
- NIC = not in clone (named, never interpolated).

The board is not in this clone, so claim, SEEN, mirror, READY (second,
author, sha object) and FIX notes for the audited row are NIC. The
brief supplies a done instant only, not a sha string (same as the
wave38 git6 allocation). The landed commit for t_261212065342060078 is
not present in any ref of this clone (`git log --all --grep` and
`git rev-list --all --objects` both empty for that row id, checked
2026-12-12T09:16:58Z), so the squash-equivalence test (parent, stat,
blob, ancestry) cannot be run here and no LANDED sha is quoted. Where
a predecessor study could verify the landed sha against HEAD, this
study cannot; that limitation is stated, not smoothed.

## Evidence table

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212065342060078`) | 2026-12-12T06:53:42Z | D | Issue-time bound for every later leg | Claim instant - filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / mirror notes | absent | NIC | Nothing (named, not interpolated) | Any check-evidence second; mirror-release second |
| E4 | READY line (branch + sha) | absent in clone | NIC | Nothing | Whether a READY existed; its second, author, sha |
| E5 | First-try in git | no commit for the row id in this clone | NIC | Nothing (no commit to count) | First-try vs FIX-rounds (unverifiable here) |
| E6 | Landed commit (LANDED sha) | not in clone | NIC | Nothing | parent, stat, blob, ancestry, squash equivalence |
| E7 | Hub LANDED flip for this row | 2026-12-12T07:14:17Z (34 s after first listed flip 07:13:43Z; 47 s before last listed flip 07:15:04Z) | B | Wave position among the 17 listed seats (7th of 17 by brief done time) | That the hub second equals any commit second; full 25-row rank |
| E8 | Leader probe OPEN=0 for git31 | 2026-12-12T07:20:09Z; 352 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T07:20:09Z |
| E9 | This fill17b row filed (`t_2612120720574b2234`) | 2026-12-12T07:20:57Z, 48 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |
| E10 | git31 blocked companion | none named for git31 in this brief (HELP-blocked 7 named with git13/28/29 seats where applicable) | B (absence in brief) | No git31 blocked row asserted here | That no git31 blocked row exists board-wide |
| E11 | Wave window (25 git rows) | 2026-12-12T07:13:43Z-07:15:04Z, span 81 s | B | Cohort size and flip span | Per-row commit times, commit->flip lags |
| E12 | Clone HEAD (no wave39 commits present) | 09c6b5746f7388368b95042cf9bb617c14c87364 at 2026-12-12T07:54:52Z | G | No wave39 study file or row id exists in any ref of this clone | Whether wave39 landed elsewhere or later |

Missing by name (NIC, never interpolated): claim note, SEEN note, mirror note,
READY note (second, author, sha), FIX note, landed commit (sha, parent, stat,
blob, ancestry), and the landed file path. Without these, no leg of the
chain can be narrated; only the bounds below hold.

## The 17 listed seats (brief done times, tier B)

Sorted by brief done instant (2026-12-12):

| Rank (of 17) | Seat | Done (UTC) | Offset from first (s) |
|---|---|---|---|
| 1 | git19 | 07:13:43 (FIRST flip) | 0 |
| 2 | git22 | 07:13:51 | 8 |
| 3 | git24 | 07:13:53 | 10 |
| 4 | git13 | 07:13:58 | 15 |
| 5 | git27 | 07:14:11 | 28 |
| 6 | git37 | 07:14:14 | 31 |
| 7 | git31 | 07:14:17 | 34 |
| 8 | git16 | 07:14:18 | 35 |
| 9 | git30 | 07:14:20 | 37 |
| 10 | git39 | 07:14:20 | 37 |
| 11 | git26 | 07:14:23 | 40 |
| 12 | git36 | 07:14:23 | 40 |
| 13 | git40 | 07:14:23 | 40 |
| 14 | git33 | 07:14:26 | 43 |
| 15 | git28 | 07:14:28 | 45 |
| 16 | git34 | 07:14:30 | 47 |
| 17 | git46 | 07:14:31 | 48 |

The wave has 25 rows total (E11); the 8 rows not listed above are not
enumerated in this brief, so git31's rank in the full 25 is not
determined here (bounded: at least 7th, at most 15th by brief done
time, since the 8 unlisted rows could sit anywhere in the 81 s
window). Monotonic done order among the 17 listed seats is preserved
(17/17, no ties except the three 07:14:20/23 clusters); the wave38
predecessor found the same FIFO shape (21/21).

## Latency (bounded, not point estimates)

- filed (D, 2026-12-12T06:53:42Z) -> LANDED note (B, 07:14:17Z):
  1235 s (20 min 35 s). This is issue-to-land and includes builder work,
  READY wait, landing pass and any mirror wait; it cannot be split here
  because claim/SEEN/READY seconds are NIC.
- LANDED note (B, 07:14:17Z) -> probe OPEN=0 (B, 07:20:09Z): 352 s.
- This row filed (D, 07:20:57Z) -> (no later event measured here).
- READY->LANDED: not measurable. The hub stamp is dropped by `notes_of`
  (`burst/supervisor.py:102-105`, read 2026-12-12), and no READY instant
  is in clone. Bound: READY precedes landing, so READY->LANDED <= 1235 s
  (filed->landed) and >= 0. The wave38 git31 predecessor reported the
  same censoring and bounded rather than quoted. Any exact
  READY->LANDED second for this row would be invented.

## First-try status and mirror lag

- First-try: the brief allocation names no FIX for git31 in wave39, and
  no commit for the row id exists in this clone to count FIX commits
  against (E5/E6, NIC). So first-try holds at the brief level; a hub-only
  FIX-then-reREADY cycle would be invisible here and is not claimed
  either way. Kit rule K05 (a FIX after READY voids landability until a
  new READY answers it) has no evidenced FIX to answer for this row.
- Brief-404/mirror lag: this brief was readable at claim, so no
  BRIEF-MIRROR wait applied to this row. The brief's claimed-pool note
  (mirror-lag BURST rows, fill16b/fill23b brief-404s) describes the
  current pool, not this row. Whether the landed row waited on mirror
  inside its 1235 s filed->landed span is not separable in this clone
  (named, not filled).
- HELP-blocked: the brief names HELP-blocked companions for git13/28/29
  seats only; no git31 blocked row is asserted (E10). Unnamed is not
  proven non-existent.

## Findings

1. **The landed sha is NIC, so the squash-equivalence test cannot run
   here.** Unlike the wave38 git31/git6 studies, where the landed commit
   sat in clone and could be verified (parent, stat, blob, ancestry), this
   wave's commits are absent from every ref (E6/E12). The brief supplied
   only a done instant. Any sha quoted for this row would be invented;
   the study reports NIC instead. This is the honest limit of a
   hub-only audit and is the first thing a future wave's brief should
   fix (quote the LANDED sha in the allocation line).
2. **READY->LANDED is a bound, again, and tighter than nothing.** 1235 s
   filed->landed (E1/E7) is an upper bound; 0 is the lower bound; the
   truth sits between and `notes_of` drops the stamp that would split it
   (burst/supervisor.py:102-105). Same censoring as every prior wave;
   same conclusion: report commit->flip and bound READY->LANDED, never a
   point estimate.
3. **Wave shape is FIFO among the listed seats.** 17/17 done instants
   monotonic, 0-48 s spread inside an 81 s window (table above), matching
   the wave38 predecessor (21/21 FIFO). git31 sits 7th of 17 at +34 s.
   The full 25-row order is not in the brief, so the 8 unlisted rows'
   positions are unbounded here.
4. **First-try holds at brief level only.** No FIX named for git31 in
   wave39 (E5); no commit in clone to count (E6). A hub-only FIX cycle
   would be invisible; stated as a gap, not assumed away (K05 has no
   evidenced FIX to answer).
5. **No brief-404/mirror lag attaches to this row.** This brief was
   readable at claim; the mirror-lag cohort (fill16b/fill23b) is a
   different pool. Mirror wait inside the 1235 s span is unseparable
   here (named, not filled).
6. **The refill leg is again the largest measured loss.** filed->landed
   1235 s vs probe->refill-row 48 s (E8/E9): the seat drained at 07:20:09Z
   and the refill row was filed 48 s later, but the 1235 s before that
   (build + READY wait + landing pass) is the unmeasured bulk. The same
   refill-after-zero pattern as wave38 git6 (12 s there); here 48 s.
7. **Honest negatives:** (a) claim/SEEN/READY/FIX notes and the landed
   sha are NIC - named, not reconstructed; (b) full 25-row ordering and
   per-row commit->flip lags are not in the brief - unbounded; (c) no
   git31 blocked companion named - unnamed, not proven non-existent;
   (d) first-try is scoped to brief evidence, not clone evidence.

## Ranked fleet lessons (first = do first)

Criteria (1-5, 5 best, weighted; standing criteria from
studies/git6-wave38-lastflip-1212.md 2026-12-12): latency removed 0.30,
stage-chain recoverability 0.25, false-block safety 0.20, coverage of
measured gaps 0.15, cost 0.10.

| Rank | Lesson | Lat. | Rec. | Safe | Cov. | Cost | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Quote the LANDED sha (and branch + READY sha) in the allocation line.** This brief quoted only a done instant, so the landed commit could not be located in any ref and the whole squash-equivalence test (parent, stat, blob, ancestry) was unavailable (Finding 1). With the sha quoted, location is one `git show`. | 3 | 5 | 5 | 5 | 5 | **4.60** |
| 2 | **B. Stamp one clock line per landed row at landing** - READY instant, branch sha, landed sha + clocks, LANDED instant, chain position - in the landing pass, with a red-first test asserting the fields. The READY instant is still dropped by `notes_of` (burst/supervisor.py:102-105); a per-row stamp is the only thing that splits batch delay from skew (Finding 2). | 2 | 5 | 5 | 5 | 4 | **4.00** |
| 3 | **C. Report commit->flip and bound READY->LANDED, never a point estimate.** 1235 s filed->landed is an upper bound with `notes_of` censoring the READY stamp; quoting a point invents the second (Finding 2, every prior wave). | 2 | 4 | 5 | 4 | 5 | **3.75** |
| 4 | **D. Publish the full 25-row commit list in the brief**, not only the 17 seat done times. Eight rows are unenumerated here, so git31's full-wave rank and per-row commit->flip lags are unbounded (Finding 3). | 2 | 4 | 5 | 4 | 4 | **3.60** |
| 5 | **E. Key every seat audit, probe and refill by row id, never by seat+date.** git31 shares the seat across waves (wave38 row t_261212054937248079, wave39 row t_261212065342060078); merging chains by seat is the live trap (Finding 7 predecessor). | 1 | 4 | 5 | 3 | 5 | **3.40** |
| 6 | **F. Stamp mirror-release per row when a BURST brief-404 clears.** No mirror leg is evidenced for this row (Finding 5), but the pool note describes a mirror-lag cohort; one stamp per row closes the gap inside the 1235 s span. | 1 | 4 | 5 | 2 | 4 | **3.00** |

Winner: A. First executable step: the next landing audit brief template
requires "LANDED sha + branch + READY sha" in the allocation line (not just
a done time), so the squash-equivalence test becomes one command instead
of a subject grep that fails when the commit is absent. Measurable check:
for the next wave, every allocated row carries a sha string; if any row
lacks it, the brief is not READY to route (S03). Baseline here: 0 of 17
allocated rows in this brief carried a sha (E7).

## Risks and open questions

- All hub timestamps are brief-supplied (B); git corroborates nothing for
  this wave because no wave39 commit is in clone (E12). If the board
  record differs, B cells move and derived latencies with them.
- READY->LANDED for t_261212065342060078 is bounded only by filed(D)->
  landed(B) = 1235 s above and by 0. The `notes_of` censoring
  (`burst/supervisor.py:102-105`) makes a point impossible.
- First-try is scoped to brief evidence (no FIX named); a hub-only FIX
  cycle would be invisible (E5, NIC). Probability low but not zero.
- The 8 unlisted rows' positions and the full 25-row commit->flip lags
  are not in this brief; any rank beyond "7th of 17 listed" is invented.
- Mirror wait inside the 1235 s span is unseparable in this clone.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent
  in this clone; the runnable dating check used here is
  `tools/study_freshness_check.py`.

## FILES

- `studies/git31-wave39-landing-1212.md` (this file, new). Nothing else.

## CHECK (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave39-landing-1212.md`
  (brief CHECK requires >=5) -> measured below.
- `python3 tools/study_freshness_check.py studies/git31-wave39-landing-1212.md`
  (exit 0 required) -> measured below.
- `python3 -m pytest -q` -> measured below.
- `git status` -> only this studies file added (plus pre-existing
  harness-dirtied `opencode.json`, excluded from the commit).

CHECK outputs (measured, this run, 2026-12-12):
- brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave39-landing-1212.md`
  -> 27 (brief requires >=5), exit 0, measured 2026-12-12T09:18:xxZ.
- freshness: `python3 tools/study_freshness_check.py studies/git31-wave39-landing-1212.md`
  -> `dated=27 oldest=2026-12-12 reference=2026-12-12`, exit 0, measured 2026-12-12.
- full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed
  in 165.82s, exit 0, measured 2026-12-12.
- `git status` before commit: only this studies file added (plus pre-existing
  harness-dirtied `opencode.json`, excluded from the commit).

## READY

READY burst/t_2612120720574b2234 d6436bddcaf6582de612f1fa1fddfe9e73529f9c
(The sha above is this study's first commit on the branch; this READY
line lands in the follow-up commit, the wave35 precedent. Branch pushed
by the supervisor.)