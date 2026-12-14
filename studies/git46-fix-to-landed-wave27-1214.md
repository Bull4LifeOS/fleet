# git46 fix-to-landed-wave27 1214: FIX->re-READY->LANDED paths on the wave-27 cohort (8 landings, 18:13:21-34Z)

Study date: 2026-12-14

Slug: `git46-fix-to-landed-wave27-1214` · Seat: git46 · This row: `t_261214182122b87a7e`
(SL-GOAL fill8 cycle432, allocation git46 fix-to-landed-wave27; filed 2026-12-14T18:21:22Z by
row-id decode) · Scope: for the 8 rows the brief names as landed `git` at 2026-12-14T18:16:10-31Z
(seats git11,20,24,26,32,43,46,49; proofs PASS), what FIX->re-READY->LANDED path did each row
take — how many FIX rounds are evidenced per row, at which ground, with which form change, which
legs the wave-27 records still price, and what joins a recovery claim to the row it belongs to.
Gap-only vs the landed wave-27 siblings (all cited, none re-derived): git11 owns claimed->land
cycle time (ages 97.75-359.50 min), git20 release->refill->outcome (L-same 8/8, recovered 7/8,
B 1/8), git26 squash/share (8/8 one-file squashes, hub-vs-git offsets 169/177 s), git49 verdict
cluster timing (13 s burst, hub lag band [156, 190] s, builder tips 4/8), git43 verdict ordering
(hub order unassigned), git32 FIX->LANDED recovery classification. This file owns the path
decomposition (the four-state leg model per row) and the row-id join that keeps a path claim on
its own row — the one thing no wave-27 sibling has yet checked, and the one thing this wave
already got wrong once.

FILES: studies/git46-fix-to-landed-wave27-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git46-fix-to-landed-wave27-1214.md` answering the fill8
  cycle432 git46 allocation: FIX->READY->LANDED paths on the wave-27 cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates); ranked
  recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green;
  only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The four-state leg model (READY-r1 -> FIX -> re-READY-r2 ->
  LANDED), the Mq tier for round stamps quoted inside a landed diff, the NIC boundary for hub
  FIX/re-READY seconds, and the cited leg scales (911 s + 732 s, n=4 each, git47; 1274 s, n=13,
  git39) are this seat's own wave-7 cut, `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14,
  landed `ef1298b3` 18:13:21Z inside this very batch as a wave-27 cohort row). The cohort
  reconstruction is cited from the four landed siblings (git11, git20, git26, git49), not
  re-derived. Gap this file fills: nobody has priced the wave-27 paths row by row, and nobody has
  yet tested the join that a path claim depends on — git32's landed wave-27 recovery claim fails
  it (Set J below), grafting the wave-13 recovery row onto a clean wave-27 row.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `606b1c16` (committer
  2026-12-14T16:29:23-05:00 = 21:29:23Z) with stdlib `datetime` over `git log --all`
  (`%cI` committer times, offset -05:00 converted to UTC; an unconverted reading is 5 h wrong),
  `git log --all --grep=<row id>` per cohort row, `git show --stat` per landing commit, and
  row-id filing decode (first 12 digits YYMMDDHHMMSS UTC, tier D). Landing instants are git
  committer times (tier M); the hub LANDED window 2026-12-14T18:16:10-31Z and the probe counts
  (claimed7 / todo40 / blocked13; doubles git1,2,9,10,13,14,16,19,21,27,40,41,42; zero-open
  git11,20,24,26,32,43,46,49; scoped landed >=1786, 8 new since 18:11:38Z) are tier B from this
  row's brief. Per-row FIX and re-READY note seconds are NIC (`burst/supervisor.py:102-106`
  `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-14). Round
  evidence is tier Mq: the quoted FIX line inside each row's own landed diff.
- **PLAN:** (1) fix the wave-27 cohort by the window-bounded commit census plus the siblings'
  tables; (2) tabulate per row: filed (D), squash (M), ceiling, delivery form, own-row FIX
  evidence (Mq), terminus gauge; (3) model each path as the four states and mark every leg
  M/Mq/NIC; (4) verify the one sibling recovery claim against the row-id join (`git log --all
  --grep` plus decode) and record the result either way; (5) census against wave-7/wave-6/wave-13
  without pooling tiers; (6) score the ranked recipe; (7) the checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path (the
  pre-existing harness `opencode.json` edit is restored before commit and never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates (NIC stated where a
  leg cannot be computed); ranked recipe with deciding numbers and a named winner;
  limits/unscanned scope stated; freshness exit 0; only this file in the committed diff; full
  suite green.

## Question

For the eight rows the brief names as landed `git` at 2026-12-14T18:16:10-31Z (seats
git11,20,24,26,32,43,46,49; proofs PASS; git clock 2026-12-14T18:13:21-34Z, tier M), what did
each row's FIX->re-READY->LANDED path look like: which rows carry an own-row FIX marker, at which
ground, with which form change, which legs the wave-27 records still price, and what must a lead
join before quoting any row's recovery path — so that no row inherits another row's FIX history?

One-line answer: **the wave-27 cohort shows 1/8 rows with an own-row FIX marker (git24
`t_2612141213522ba007`: round-1 FIX on a stray `GATES.md` edit, an in-diff ground repaired
same-form, landed in the same 13 s pass) and 7/8 with none — a censored lower bound, not a
first-try rate — with all three middle legs NIC for 8/8 and ceilings of 5865-21570 s (median
15114 s) that overread the cited in-recovery scale (~1643 s, git47 n=4) by 9.2x; the one landed
wave-27 recovery claim beyond that (git32's, a 2-round escalator) fails the row-id join — its
commit `e40cbf6` and filed 10:07:40Z belong to row `t_2612141007408c761b`, while the wave-27
cohort row is `t_26121413403841392c` (`2b3f437d` 18:13:30Z, clean). DECIDED: join on the row id
first — round marker, landing commit and filed decode must all name the same row — then read the
path by legs (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed diff, B = brief/hub relayed, D = row-id decode, NIC = not in clone):

- **Set W27 — wave-27 landed cohort (tier M + D, n=8 rows / 8 seats, 2026-12-14).** The window
  census measured this run: `git log --all --since=2026-12-14T18:11:38Z --until=18:16:10Z`
  returns exactly 8 row commits, 2026-12-14T18:13:21Z-18:13:34Z (13 s), one per seat on the
  brief's list — the "8 new since 18:11:38Z" of the brief's scoped-landed count. Each commit
  lands exactly one study file (insertions 292 / 270 / 411 / 492 / 183 / 346 / 161 / 405).
  Cited, not re-derived, for the same cohort: git11's and git26's and git49's committer tables
  and git20's per-row outcome table (all 2026-12-14). Per-row landing is the squash committer
  time (M); the hub window 18:16:10-31Z (B) is a batch window bracketing the pass by 156-190 s
  (git49), never a per-row LANDED stamp.
- **Set F — wave-27 rows with own-row FIX evidence (tier Mq, n=1).** One row quotes a FIX on
  itself in its landed diff: git24 `t_2612141213522ba007`
  (`studies/git24-ready-to-land-speed-wave7-1214.md:44,264-265`, landed `39d72505` 18:13:22Z):
  "the round-1 FIX (stray `GATES.md` edit) is verified absent from this worktree before commit".
  The lander note's verbatim text is NIC; the row's own quote is the Mq evidence.
- **Set N — rows with no own-row FIX marker (n=7).** git46, git26, git11, git49, git32, git43,
  git20: 0 `burst_lander`/round strings and 0 carrier tests name their row (repo-wide grep over
  `studies/` and `tests/` for the 8 row ids returns no test file; each row id is named by exactly
  one commit — its squash). This is "no FIX evidenced", never "zero FIX occurred".
- **Set J — the landed sibling claim checked against the join (n=1 claim, checked this run).**
  git32's wave-27 study (`studies/git32-fix-landed-recovery-wave27-1214.md`, row
  `t_26121418211880e316`) states the wave-27 git32 landing is commit `e40cbf6` 13:28:32Z with row
  `t_26121413403841392c` filed 10:07:40Z, a 2-FIX-round recovery landing at round 3. This run
  re-joined all three fields against git (Results, Set J).
- **Context sets, cited never pooled (all 2026-12-14):** wave-7 (n=15, 4/4 two-leg recovery
  paths, `studies/git30-fix-landed-recovery-wave7-1214.md` classification and this seat's
  `studies/git46-fix-to-landed-wave7-1214.md` leg model), wave-6 (n=13, 8/13 rounds evidenced,
  `studies/git50-fix-to-landed-wave6-1214.md`), wave-13 (n=4, 2 FIX recoveries,
  `studies/git32-fix-landed-recovery-wave13-1214.md`), and the leg scales
  (`tests/test_git47_post_fix_ready_quality_1214.py`: FIX->re-READY 911 s, re-READY->LANDED 732 s,
  FIX->LANDED 1603 s, n=4 each; `tests/test_git39_fix_to_ready_cycle_time_1214.py`: P13 median
  1274 s, n=13).
- **Leg model (bands of one path).** A recovery path is READY-r1 -> (L1: filed->r1-READY, NIC) ->
  FIX -> (L2: FIX->re-READY, NIC) -> re-READY-r2 -> (L3: re-READY->LANDED, NIC) -> LANDED, with
  the ceiling filed->LANDED (D->M) as the only computable whole. Ground-location bands (the
  git33 wave-30 split, 2026-12-14, cited): in-diff (stray file / content conflict inside the
  builder diff) vs brief-parse (the allocated path absent from `files_of(brief FILES)`); live
  re-measure this run on the three FILES shapes: prose -> `['One', 'only']`, seat-prefixed bullet
  -> `['git46', 'only']`, standalone plain path -> the real path
  (`superleader/files_disjoint.py` `_clean_entry` first-token rule). Every rate states its
  denominator; bands with n < 5 are counts, never headline rates.

## Results table (n + medians/rates)

### Set W27 — the eight wave-27 paths (tiers stated per cell; 2026-12-14)

| Seat · row | Filed (D) | Squash (M, UTC) | Ceiling filed->squash | Form | Own-row FIX evidence (Mq) | Ground (Mq) | Terminus at freeze |
|---|---|---|---:|---|---|---|---|
| git46 · `t_2612141214002419f6` | 12:14:00Z | `ef1298b3` 18:13:21Z | 21561 s (359.35 min) | study `.md` | none | — | materialized |
| git24 · `t_2612141213522ba007` | 12:13:52Z | `39d72505` 18:13:22Z | 21570 s (359.50 min) | study `.md` | **round-1 FIX** (own landed file :44, :264-265) | **stray `GATES.md` edit (in-diff)**, verified absent at commit | materialized |
| git26 · `t_2612141540377b13bb` | 15:40:37Z | `b751c51a` 18:13:24Z | 9167 s (152.78 min) | study `.md` | none | — | materialized |
| git11 · `t_2612141422306a73d6` | 14:22:30Z | `425f6209` 18:13:26Z | 13856 s (230.93 min) | study `.md` | none | — | materialized |
| git49 · `t_261214131120813b49` | 13:11:20Z | `981e4d90` 18:13:29Z | 18129 s (302.15 min) | study `.md` | none | — | materialized |
| git32 · `t_26121413403841392c` | 13:40:38Z | `2b3f437d` 18:13:30Z | 16372 s (272.87 min) | study `.md` | none (see Set J) | — | materialized |
| git43 · `t_261214144037d55930` | 14:40:37Z | `97e30670` 18:13:32Z | 12775 s (212.92 min) | study `.md` | none | — | materialized |
| git20 · `t_26121416354964cd14` | 16:35:49Z | `e572c233` 18:13:34Z | 5865 s (97.75 min) | study `.md` | none | — | materialized |

Set W27 aggregates: n=8; pass span 13 s (18:13:21-34Z, tier M); ceilings 5865-21570 s, median
15114 s (251.9 min), mean 14911.9 s (recomputed this run; per-row values agree with git49's
proxy-age column and git11's 97.75-359.50 min range, cited); own-row FIX evidence 1/8 = 12.5%
(git24 only); delivery form 8/8 direct study `.md`, 1 file per commit, single-parent squash 8/8
(cited from git26, re-measured `git show --stat` this run); terminus 8/8 materialized inside the
landing commit.

### Leg clocks: what wave-27 prices, and the cited scale for the NIC legs (2026-12-14)

| Leg | Wave-27 value (this study) | Predecessor scale (cited, dated) |
|---|---|---|
| L1 filed->READY-r1 | NIC for 8/8 (each row id is named by exactly one commit — its squash; the round-1 submission never committed, as in wave-7 4/4) | — |
| L2 FIX->re-READY | NIC for 8/8 (hub seconds; `notes_of` drops `at`) | **911 s median (n=4, 308-1303)**, git47 |
| L3 re-READY->LANDED | NIC for 8/8; in-clone bound: it ends inside the same 13 s pass, and the hub window sits 156-190 s after the pass (git49; pairing width 34 s) | **732 s median (n=4, 553-900)**, git47 |
| L2+L3 end-to-end | not computable in-clone | **1603 s median (n=4, 1134-2010)**, git47; P13 1274 s (n=13), git39 |
| Ceiling filed->LANDED | **5865-21570 s, median 15114 s (n=8)** (this study, D->M) | wave-7 recoveries 9518-12872 s (median 10616 s, n=4) |

The cited in-recovery scale (L2+L3) is 1643 s by leg sum, 1603 s end-to-end (n=4, git47);
against the wave-27 ceiling median of 15114 s the ceiling is a **9.2x overread**
(15114/1643 = 9.20). The rest of the ceiling is the filing-cohort wait: the cohort spans seven
dispatch fills and 4:21:57 of filed times (cited, git49), and the two oldest rows are the
fill23-cycle396 pair git24 (359.50 min) and git46 (359.35 min) — the same filing cohort as
wave-7's carried rows.

### Path census against the dated predecessors (never pooled)

| Cohort (dated) | n | Rounds evidenced | Share | Path shape | Middle legs |
|---|---:|---|---:|---|---|
| **Wave-27, 2026-12-14 (this study)** | **8** | **1 (git24, round 1)** | **1/8 = 12.5%** | 1/8 two-leg (r1->FIX->r2, in-diff ground, same-form repair), 7/8 single-state or censored | NIC 8/8 |
| Wave-7, 2026-12-14 (`git30` + this seat's wave-7 file) | 15 | 4 | 4/15 = 26.7% | 4/4 two-leg, all brief-parse ground, all form change | NIC 4/4 |
| Wave-6, 2026-12-14 (`git50`) | 13 | 8 | 8/13 = 61.5% (evidenced) | round-1 n=5, round-2 n=2, round>=3 n=1 (+HELP) | NIC (no dated intervals) |
| Wave-13, 2026-12-14 (`git32` wave-13 file) | 4 | 2 | 2/4 = 50% | git4 r1->r2 form change; git32 r1->r3 identical resubmission | NIC |

### Set J — the joined and the mis-joined (tier M join check, this run)

| Field | git32's wave-27 study quote | Measured this run (`git log --all --grep`, decode) |
|---|---|---|
| Row id named | `t_26121413403841392c` | the wave-27 cohort git32 row (brief's seat list; 4 sibling tables) |
| Squash quoted | `e40cbf6` 2026-12-14T13:28:32Z | `e40cbf6` names row `t_2612141007408c761b` (SL-GOAL study git32 sweep-exit-wave4, fill14-cycle390) |
| Filed quoted | 10:07:40Z | decodes from `t_2612141007408c761b`; the cohort row `t_26121413403841392c` decodes to 13:40:38Z |
| Commits naming the cohort row | — | exactly 1: `2b3f437d` 18:13:30Z, `studies/git32-fix-landed-recovery-wave13-1214.md`, no own-row FIX marker |
| Commits in the brief's window | "refill row, not a new landing" | 8 commits 18:13:21-34Z, one per brief seat = the brief's "8 new since 18:11:38Z" |
| The quoted 2-round recovery | wave-27's git32 slot | already recorded by the same seat's wave-13 study (landed `2b3f437d` 18:13:30Z inside this batch) for row `t_2612141007408c761b` |

The join fails on two of three fields (commit and filed time both belong to the other row), so
the wave-27 cohort's evidenced recovery rate stays 1/8 and the round-3 escalator instance is
wave-13's, not wave-27's. The recovery itself is real and correctly priced — in wave-13.

## Findings

F1. **Wave-27's evidenced path census is 1/8 FIX-recovery, 7/8 with no own-row marker.**
    git24's row quotes its own round-1 FIX (stray `GATES.md` edit, verified absent at commit,
    tier Mq); the other seven quote none and carry no carrier. The 7/8 are censored, not clean:
    a hub FIX note that left no landed trace is invisible on the git clock (0/131 FIX-subject
    commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`, cited). Any
    "wave-27 first-try rate" that reads 7/8 as 0-occurred is a censoring artefact, the same one
    wave-6's 5/13 NIC rows carried (git50, 2026-12-14).
F2. **The one evidenced path is the in-diff band, and it closed same-form inside the pass.**
    git24's ground was a stray file in the builder diff (`GATES.md`, outside the brief FILES but
    in-diff): the row removed the stray edit, resubmitted the same studies-only form, and landed
    `39d72505` at 18:13:22Z inside the same 13 s pass. This is the git33 wave-30 split's in-diff
    prediction (repair same-form, land) meeting wave-27 data for the first time; the
    form-change rule stays reserved for the brief-parse ground, where files_of's first-token
    parse loses the allocated path (live re-measure this run: prose -> `['One', 'only']`,
    seat-prefixed bullet -> `['git46', 'only']`).
F3. **Every middle leg is NIC for 8/8, and the ceiling is a filing-cohort clock.**
    Each row id is named by exactly one commit (its squash), so no round-1 or round-2 submission
    exists in-clone; hub FIX/re-READY seconds are NIC (`burst/supervisor.py:102-106`). The
    ceiling median 15114 s overreads the cited leg sum 1643 s by 9.2x, and the two longest
    ceilings (git24 21570 s, git46 21561 s) are the same fill23-cycle396 filing pair — one of
    them the FIX row, one clean — so age does not separate a recovery from a clean land
    (wave-7 rule 5's rejection re-confirmed on a new cohort).
F4. **The wave-27 paths ended materialized: 8/8 on the file gauge, 0 deferred.**
    All eight rows landed their allocated study file inside the landing commit
    (`git show --stat`: 1 file each; the files are present at this freeze). This answers the
    follow-up this seat's wave-7 rule 3 set — wave-7 closed 0/4 recoveries on the file gauge
    (4/4 READY-PATCH carriers) — with the first fully materialized cohort on this facet.
F5. **The one landed wave-27 recovery claim beyond Set F fails the row-id join (Set J).**
    git32's wave-27 study paired cohort row `t_26121413403841392c` with `e40cbf6` 13:28:32Z and
    filed 10:07:40Z — three fields, two of them belonging to `t_2612141007408c761b`. Its
    escalator finding is its own wave-13 result, landed in this very batch at 18:13:30Z; quoted
    under a wave-27 label it is both a wrong-row citation and a repeat. The join that catches
    it is one line: `git log --all --grep=<row>` must return the quoted squash and the decode
    must return the quoted filed time, for the row id the study names.
F6. **The hub clock adds no path leg.**
    L3 is bounded inside the pass plus the relay band (156-190 s, pairing width 34 s, cited from
    git49); the window is 8 s wider than the burst it records, so no per-row re-READY->LANDED
    point exists to quote. Waves print the bracket, never a point.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Join on the row id before quoting any FIX path: a recovery claim's round marker, landing commit and filed decode must all name the same row — `git log --all --grep=<row>` returns the quoted squash (exactly one) and the decode returns the quoted filed time; a seat-plus-wave label is not a join.** Deciding numbers: wave-27 8/8 cohort rows join clean (8 commits 18:13:21-34Z = the brief's "8 new since 18:11:38Z"); git32's wave-27 study fails two of three fields (row `t_26121413403841392c` quoted with `e40cbf6`/10:07:40Z, both `t_2612141007408c761b`'s), which would graft wave-13's 2-round escalator onto a clean wave-27 row and inflate the cohort's evidenced recovery rate past 1/8; the same recovery is already landed by the same seat at `2b3f437d` 18:13:30Z. Falsifiable next wave: any wave-numbered study whose quoted squash or filed time fails the grep join or the decode for the row id it names. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Report a cohort's paths as (rows with own-row markers, ground location, form-change point, cited leg scale, ceiling) — never as a first-try rate: the no-marker rows are censored, not clean.** Deciding numbers: wave-27 1/8 evidenced (git24, round 1, in-diff stray-file ground, same-form repair, landed in-pass), 7/8 NIC; the cited middle legs 911 s + 732 s (n=4 each, git47 2026-12-14) price the recovery at ~1643 s against a ceiling median of 15114 s — a 9.2x overread — and the git clock cannot see a FIX that left no commit (0/131 FIX-subject commits, 2026-12-14). Falsifiable next wave: a hub export carrying per-row FIX/re-READY stamps converts the NIC 7/8 to measured and this label must be dropped, not kept. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Diagnose the ground's location at the FIX before repairing: a stray in-diff file is removed and the same form resubmitted (wave-27 git24: FIX round 1, `GATES.md` absent at commit, study `.md` landed); the brief-parse ground — the allocated path lost to the first-token parse — is the one that forces a form change.** Deciding numbers: git24's path closed same-form inside the 13 s pass; wave-7's 4/4 brief-parse recoveries each changed form and landed at round 2; wave-13's git32 resubmitted the identical studies-only form and paid round 3; live re-measure this run: prose FILES -> `['One', 'only']`, seat-prefixed bullet -> `['git46', 'only']`, plain path -> the real path. Falsifiable next wave: a plain-path study row drawing a brief-parse FIX, or an identical-form resubmission passing, refutes the split. | 5 | 5 | 5 | 3 | 4 | 22 |
| 4 | **Close a path at the deliverable gauge in the same pass: while the row's file is absent at the freeze the path is open even though git shows the land — wave-27 runs 8/8 materialized, 0 deferred.** Deciding numbers: 8/8 cohort rows landed exactly one study file inside the landing commit (insertions 292/270/411/492/183/346/161/405); wave-7 was 4/4 READY-PATCH deferred with the `xfail(strict=True)` pin kept (this seat's wave-7 file, F4); the payload cost of the carrier form (254-414 insertions vs batch median 198) is the price of deferral. Falsifiable next wave: a cohort whose carrier rows hold the pin past the landing pass re-opens the gauge. | 4 | 5 | 5 | 4 | 3 | 21 |
| 5 (REJECTED) | **Price a path by its filed->squash ceiling, or infer rounds from age.** Deciding numbers against: ceiling median 15114 s vs cited leg sum 1643 s = 9.2x overread; the two longest ceilings (21570 s git24, 21561 s git46) are one FIX row and one clean row from the same fill23-cycle396 filing pair; wave-5's git5 survived >=3 rounds in the shortest age (4128 s, cited). Age ranks filing cohorts, not recoveries. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 — join on the row id, then read the path.** It is the only rule that would have
stopped this wave's one mis-attributed recovery before it printed, it costs one `git log
--grep` plus one decode, and it leaves the honest numbers intact: 1/8 evidenced, 7/8 censored,
legs NIC, ceilings quoted as ceilings. Rule 2 keeps the censoring visible; rule 3 spends the
repair on the right ground; rule 4 keeps the file gauge closed. Rule 5 is rejected on the 9.2x
overread and the same-filing-pair counterexample.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, for
every wave-numbered study that quotes a FIX path, the row id it names has exactly one naming
commit whose committer time equals the quoted squash and a decode equal to the quoted filed
time; any mismatch is a finding row, not a wave statistic (wave-27 baseline: 8/8 cohort rows
join clean; 1 landed sibling claim fails two of three fields, 2026-12-14).

## Limits and unscanned scope

- **L1, L2 and L3 are NIC for 8/8 wave-27 rows.** No board export in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-14); the
  round-1 and round-2 submissions never committed (each row id is named by exactly one commit,
  its squash, measured this run). The 911 s / 732 s / 1603 s figures are git47's earlier set
  (n=4 each, 2026-12-14), cited as scale and never pooled into wave-27 bands.
- **Seven rows are "no FIX evidenced", not "zero FIX occurred".** The evidence surface is each
  row's own landed diff (tier Mq) plus carrier tests (0 of the 8 row ids appears in any test
  file); a hub FIX note that left no landed trace is invisible (git clock is LANDED-only, 0/131
  FIX-subject commits on 2026-12-14). The 1/8 line is a lower bound on the cohort's FIX
  exposure and an upper bound on its first-try share.
- **git24's FIX is quoted, not verbatim.** The row's landed text carries "the round-1 FIX
  (stray `GATES.md` edit)"; the lander's own note text and second are NIC, so the ground is
  labelled in-diff from the quoted description, and the round count is 1 with no inter-round
  interval claimed.
- **The hub window is a batch window, not per-row stamps.** 18:16:10-31Z (tier B) brackets the
  13 s pass by 156-190 s with pairing width 34 s (cited, git49); L3's in-pass termination is
  bounded to that pass, not to a second, and no per-row relay lag is quoted.
- **Ceilings are D->M ages, not path prices.** Filed times are row-id decodes (tier D) and
  contain claim+build+queue legs; the 9.2x overread and the fill23-cycle396 pair
  (git24/git46) are this study's own recomputation (proven arithmetic on stated values).
- **Set J audits one sibling's join, not its facts.** git32's wave-27 recovery finding is true
  of row `t_2612141007408c761b` in wave-13 (that seat's wave-13 study, landed 18:13:30Z); the
  audit is on the row attribution and the wave label, and the sibling's other rules are cited,
  not re-judged.
- **Small, selected n.** n=8 landings, n=1 evidenced path, one batch, one day. The 12.5% and
  8/8 materialized lines are counts, not fleet prevalence; the predecessor table is context.
- **This row's own ground exposure is measured, not claimed.** This brief's FILES bullets
  (`- git46: studies/...`) re-measure to `['git46', 'only']` under the first-token parse
  (live, 2026-12-14), so this row carries the same brief-parse exposure the wave-7 carriers
  drew; whether it draws a FIX is after this freeze and is not counted here.
- **Sibling overlap, bounded.** git11 cycle time, git20 release outcomes, git26 squash/share,
  git49 cluster timing, git43 ordering, git24 READY->LAND speed (its wave-27 row is blocked;
  `studies/git24-ready-to-land-speed-wave27-1214.md` is absent at this freeze) and git32
  FIX->LANDED recovery are cited, not duplicated; their tier-M numbers supersede relayed parts.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8 cycle432, allocation git46 fix-to-landed-wave27): 8 rows landed `git` at 2026-12-14T18:16:10-31Z (git11,20,24,26,32,43,46,49; proofs PASS); probe claimed7/todo40/blocked13; doubles git1,2,9,10,13,14,16,19,21,27,40,41,42; zero-open git11,20,24,26,32,43,46,49; scoped landed >=1786, 8 new since 18:11:38Z | 2026-12-14 | data (0d) | Cohort definition, hub window, probe counts |
| S2 | `git log --all --since=2026-12-14T18:11:38Z --until=18:16:10Z` measured this run: exactly 8 row commits 18:13:21-34Z (13 s), one per brief seat; `git show --stat` per commit: 1 file each, insertions 292/270/411/492/183/346/161/405; HEAD this run `606b1c16` (committer 2026-12-14T21:29:23Z) | 2026-12-14 | tool (git measurement) | Cohort census, ceilings, forms, terminus |
| S3 | `git log --all --grep=<row id>` per cohort row, measured this run: each of the 8 cohort row ids named by exactly 1 commit; `e40cbf6` (13:28:32Z) names `t_2612141007408c761b`; row-id decodes (filed 12:13:52Z-16:35:49Z; the cohort git32 row decodes 13:40:38Z) | 2026-12-14 | tool (git measurement) | Set J join check, tier-D filed times |
| S4 | `studies/git24-ready-to-land-speed-wave7-1214.md` (landed `39d72505` 18:13:22Z, row `t_2612141213522ba007`): own-row round-1 FIX on a stray `GATES.md` edit, verified absent before commit (:44, :264-265) | 2026-12-14 | tool (0d) | Set F: the one evidenced wave-27 FIX path |
| S5 | `studies/git32-fix-landed-recovery-wave27-1214.md` (row `t_26121418211880e316`): wave-27 git32 slot quoted as `e40cbf6` 13:28:32Z, filed 10:07:40Z, 2 FIX rounds, round-3 land | 2026-12-14 | tool (0d) | Set J claim audited |
| S6 | `studies/git32-fix-landed-recovery-wave13-1214.md` (landed `2b3f437d` 18:13:30Z, row `t_26121413403841392c`): wave-13 cohort 4 landings, 2 FIX recoveries (git4 r1->r2, git32 r1->r3), `e40cbf6` context for row `t_2612141007408c761b` | 2026-12-14 | tool (0d) | Where the mis-joined recovery actually lives |
| S7 | `studies/git49-verdict-cluster-timing-wave27-1214.md` (2026-12-14): cohort committer table, proxy ages median 15114 s, hub lag band [156, 190] s, pairing width 34 s, builder tips 4/8, LANDED-only git clock (0/131 FIX-subject commits) | 2026-12-14 | tool (0d) | Cohort table cross-check, leg bounds, verdict-scope limit |
| S8 | `studies/git26-squash-share-wave27-1214.md` (2026-12-14): 8/8 one-file squashes, hub-vs-git offsets 169/177 s, git24 builder branch `45e2f552` 17:58:36Z | 2026-12-14 | tool (0d) | Cohort form, hub offsets |
| S9 | `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (2026-12-14): ages 97.75-359.50 min, one-band regime, post-probe second wave excluded | 2026-12-14 | tool (0d) | Ceiling band cross-check |
| S10 | `studies/git20-pulse-release-outcomes-wave27-1214.md` (2026-12-14): L-same 8/8, recovered 7/8, B 1/8 (git24), refill median 242 s (n=3), sweep 13 s, bracket 156-190 s | 2026-12-14 | tool (0d) | Outcome context for the FIX row (git24), bracket |
| S11 | `studies/git46-fix-to-landed-wave7-1214.md` (this seat's predecessor, landed `ef1298b3` 18:13:21Z inside this batch): four-state leg model, wave-7 4/4 two-leg paths, 6.5x overread, rule-3 deliverable-gauge follow-up | 2026-12-14 | tool (0d) | Leg model, method, F4 follow-up |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 median 1274 s (n=13) | 2026-12-14 | method | Cited leg scales |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`) and `superleader/files_disjoint.py` `_clean_entry` first-token rule; live re-measure this run: prose FILES -> `['One', 'only']`, seat-prefixed bullet -> `['git46', 'only']`, plain path -> the real path | 2026-12-09 to 2026-12-14 | tool | NIC boundary, ground-location test |
| S14 | `studies/git33-fix-landed-recovery-wave30-1214.md` (2026-12-14): ground-location split (in-diff repairs same-form vs brief-parse needs a form change); `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): 8/13 evidenced rounds, 5/13 NIC censoring precedent | 2026-12-14 | tool (0d) | Ground-location bands, censoring discipline |

Dated tally: S1-S14 = 14 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n, stdlib
`datetime` interval arithmetic, and the 15114/1643 and 21570-5865 ratios — all recomputed
2026-12-14 from the values cited above.

## CHECK

Brief CHECK: `test -f studies/git46-fix-to-landed-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-fix-to-landed-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git46-fix-to-landed-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit is restored before commit and never staged.

## FILES

studies/git46-fix-to-landed-wave27-1214.md (new, this file only)