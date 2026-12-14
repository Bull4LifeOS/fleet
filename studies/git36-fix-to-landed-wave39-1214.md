# SL-GOAL study: git36 fix-to-landed-wave39 1214 — FIX->READY->LANDED paths on the wave-39 pass (4 landings, hub 21:46:36-44Z; a zero-recovery wave whose only rework-looking carrier is a study quoting the marker)

Slug: `git36-fix-to-landed-wave39-1214` · Seat: git36 · This row: `t_261214215146076a12`
(SL-GOAL fill4 cycle452; filed 2026-12-14T21:51:46Z by row-id decode, tier D) ·
Cohort: the 4 rows that emptied 4 seats when they landed git at 2026-12-14T21:46:36-44Z
(git8, git31, git36, git41; proofs PASS) — the engine's wave-39 pass.

Study date: 2026-12-14. FILES: studies/git36-fix-to-landed-wave39-1214.md (new, this file only).

## STUDY note (FIRST-GO, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
clone `tools/` holds only `study_freshness_check.py`, so the door path does not exist here
(same absence recorded by `studies/git36-fix-to-landed-wave30-1214.md:31` and
`studies/git41-seat-wave39-pace-1214.md`, both 2026-12-14). Per in-tree precedent the note
ships inside the deliverable ahead of the body; no door pass is claimed.

- **ASKS:** One new file `studies/git36-fix-to-landed-wave39-1214.md` answering the fill4
  cycle452 git36 allocation: FIX->READY->LANDED paths wave-39. For the 4 rows that emptied
  4 seats at the wave-39 pass (hub LANDED 2026-12-14T21:46:36-44Z, seats git8,31,36,41,
  proofs PASS): what path did each row take (first-try READY->LANDED, a lander salvage of
  uncommitted work, or a FIX recovery READY-r1 -> FIX -> re-READY-r2 -> LANDED), which legs
  can wave-39 records still price, and what should a lead apply when reading the next
  wave's paths. Done-when: question; method (row sets + time fields + bands); results
  tables (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope;
  >=5 dated citations; full suite green; only this file in the committed diff.
- **BEST:** Reuse, do not rebuild. The four-state leg model
  (READY-r1 -> FIX -> re-READY-r2 -> LANDED, every leg tagged M/D/B/NIC) is owned by
  `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14); the recovery-marker protocol
  (round-1 quote, READY-PATCH pin, one-commit identity, branch tips) is owned by
  `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14) and was re-run on waves
  12/20/27/30 by `studies/git36-fix-landed-recovery-wave12-1214.md`,
  `studies/git30-fix-landed-recovery-wave20-1214.md`,
  `studies/git32-fix-landed-recovery-wave27-1214.md` (all 2026-12-14); this seat's own
  wave-30 cut — the immediate predecessor pass — is
  `studies/git36-fix-to-landed-wave30-1214.md` (2026-12-14: 0/7 recoveries, 176-178 s
  merge->hub displacement, ceiling median 37.62 min). Gap owned here: no file has measured
  the wave-39 paths, and wave-39 is the first pass in this clone whose carriers are
  *not* on main's first-parent line — each row's branch carrier is a separate commit from
  the lander's merge, so the path decomposes into four dated legs instead of two, and one
  carrier (git36's) carries the lander's "left these changes uncommitted" salvage subject.
  Same-cycle siblings cited gap-only: git41's pace study of this same probe window
  (`studies/git41-seat-wave39-pace-1214.md`, 2026-12-14) prices the seat clock, not the
  path; git8's and git31's wave-39 allocations (double-landing, verdict cluster) are other
  facets of the same pass.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `985c78beaf528fcfdea7b63abb917e63bb930fa`
  (committer 2026-12-14T16:43:58-05:00 = 21:43:58Z, -05:00 converted before every
  subtraction — the unconverted reading is 5 h wrong,
  `studies/git4-claim-to-landed-wave-1214.md:39-40`, re-verified this run). Tier M (git):
  the 4 branch carriers `406cd6f` `f2230fd` `306723f` `3dad3f1` at 21:36:02-21:41:21Z and
  the 4 main merges `9e2767f` `17cd0ff` `e8233c3` `985c78b` at 21:43:50-21:43:58Z, one row
  per commit, 4/4 `patch-id --stable` carry, 1 commit per carrier branch, 0 unreachable
  objects, 0 test files naming any of the 4 row ids. Tier D: row-id filing decodes
  (first 12 digits, YYMMDDHHMMSS UTC). Tier B: this row's brief — hub LANDED window
  21:46:36-44Z, proofs PASS, probe mix claimed46 / todo0 / blocked15 on 14 seats, zero-open
  git8,31,36,41, scoped landed >=1840 (4 new since 21:41:34Z). Tier NIC: every hub-side
  READY/FIX/re-READY/LANDED second — `burst/supervisor.py:102-105` `notes_of` keeps only
  `by` and `note` and drops the event `at` (verbatim re-read this run) and no board export
  or local event log exists in this clone (`ls -a` shows no `.superleader/`;
  `.gitignore:8` excludes it).
- **PLAN:** (1) stand-down, confirm the slug is free; (2) fix the cohort from the brief's
  4 seats and match it to the 4 carriers + 4 merges by row id (4/4 two-commit identity);
  (3) run the marker protocol per row, with the marker *scoped* to the commit message and
  to payload prose separately, so a study that quotes the marker cannot pass for a rework
  carrier; (4) measure the four legs (filed, carrier, merge, hub window); (5) measure the
  pass structure (carrier span, merge span, hub span, order vs ceiling); (6) census the
  landing forms (salvage vs descriptive-subject carrier) and the patch-id carry;
  (7) score the ranked recipe; (8) checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite; (9) commit only this file.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields + bands),
  results tables (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope; (2) >=5 dated citations (S1-S11 below); (3) brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 with the count pasted; (4)
  `tools/study_freshness_check.py` exits 0, no STALE line; (5) full suite green with the
  pass count on the RESULT line; (6) `git status --porcelain` shows only this file (the
  pre-existing harness `opencode.json` edit is restored to HEAD and never staged);
  (7) no engine/bot code, no keys, no account ids, no blocked row edited; (8) every number
  traces to S1-S11 or to a recomputation from them, stated with its tier.

Stand-down: `studies/git36-fix-to-landed-wave39-1214.md` absent before this write
(2026-12-14); `git log --all -- studies/git36-fix-to-landed-wave39-1214.md` = 0 lines and a
repo-wide exact-slug search returns no prior `git36-fix-to-landed-wave39` file. This seat's
prior facet files (wave-30 paths, wave-12 recovery, the 1212 wave-39 landing audit) are
cited, not duplicated.

## Question

For the 4 rows that emptied 4 seats at the engine's wave-39 pass on 2026-12-14 (hub LANDED
21:46:36-44Z, seats git8,31,36,41, proofs PASS — the brief's own reading): what
FIX->READY->LANDED path did each row take — first-try (READY -> LANDED, no FIX leg), a
landing-time salvage (READY with the work still uncommitted, the lander squashing it), or
a FIX recovery (READY-r1 -> FIX -> re-READY-r2 -> LANDED) — which legs of a recovery can
wave-39 records still price, and which single rule should a lead apply when reading the
next wave's paths?

**One-line answer:** wave-39 is a zero-recovery wave — 0/4 rows carry any evidenced FIX
marker (0 round-1 quotes in any commit message on any ref, 0 READY-PATCH test pins, 1
commit per carrier branch, 4/4 patch-id carry) so 4/4 rows took a first-try path; the only
carrier that *looks* like rework is git36's, which contains the marker string five times
inside a study payload's prose that describes the protocol itself and none in its message,
so the marker must be scoped to the message or a lander note line before it counts; what
wave-39 does price is a four-leg path (filed D -> branch carrier M -> main merge M -> hub
LANDED B) with carrier->merge 157-468 s (median 197 s), merge->hub 165-166 s
(order-preserved, bracket 158-174 s) and a 55.05-578.78 min ceiling (median 171.36) inside
an 8 s merge span. DECIDED: read a wave's paths by the evidenced, location-scoped markers
only, price the four legs, and read the branch->merge lag as the landing-form signature
rather than as a FIX (ranked rule 1 below).

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository
> and their own agents, and a lead agent plans, hands out, checks and lands work without a
> person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read
2026-12-14 (quoted in `studies/git36-fix-to-landed-wave30-1214.md:89`).

This study serves that goal through the leader's path-reading rule: a leader who cannot
tell a first-try landing from a recovery misprices both the wait and the rework, and a
leader whose rework detector fires on a study that merely mentions the marker routes work
that never happened.

## Method — row sets, time fields, bands

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B =
brief/hub relayed, NIC = not in clone):

- **Set W39 — the wave-39 landed cohort (tier M + B, n=4 rows / 4 seats, 2026-12-14).** The
  4 commits on main's first-parent line at 2026-12-14T21:43:50Z-21:43:58Z
  (`9e2767f` git36, `17cd0ff` git8, `e8233c3` git41, `985c78b` git31), one per the brief's
  4 seats; the brief's hub LANDED window 21:46:36-44Z follows the merge span by 158-174 s.
  Each row's content arrives on a *separate* branch carrier (`406cd6f`, `f2230fd`,
  `306723f`, `3dad3f1`, one per `origin/burst/<row id>` ref, 21:36:02-21:41:21Z) that is
  squash-merged to main with a normalized subject — so wave-39 rows have a two-commit
  identity (carrier + merge) and 4/4 `patch-id --stable` carry, unlike wave-30 where the
  carrier *was* the main commit.
- **Set R39 — evidenced FIX recoveries (n=0, measured empty).** A recovery is counted only
  on dated in-clone evidence, the protocol owned by
  `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): (a) the landed carrier
  or its message quotes the lander's round-1 marker `[burst_lander round 1]`; or (b) a
  READY-PATCH test carrier pins the round-1 study text. Wave-39, run **with the marker
  scoped by location**: 0/4 commit *messages* contain the marker — and 0 commit messages
  contain it on *any* ref in this clone — while 1/4 carriers (git36's) contain the string
  5x inside payload prose. Mentioned separately, never pooled into one flag.
- **Set S39 — landing-time salvage carries (tier M, n=1).** Carriers whose subject is the
  lander's `the agent left these changes uncommitted`: 1/4 (git36's `406cd6f`).
- **Set N39 — first-try landings (tier M, n=4).** All 4 rows: one branch commit, no marker
  in the message, no READY-PATCH pin, patch-id carried to main — READY -> LANDED with no
  FIX leg evidenced in-clone.
- **Leg model (bands of one path, cited).** The recovery path decomposes into four states
  and three legs (`studies/git46-fix-to-landed-wave7-1214.md`, 2026-12-14):
  `READY-r1` -> (L1 filed->r1-READY, NIC) -> `FIX` -> (L2 FIX->re-READY, NIC) ->
  `re-READY-r2` -> (L3 re-READY->LANDED, NIC) -> `LANDED`. Wave-39's measurable ceiling
  splits into three dated legs instead: `filed(D) -> branch carrier(M) -> main merge(M) ->
  hub LANDED(B)`. Every leg is tagged; no leg is interpolated.
- **Bands.** Path shape (first-try / salvage carry / recovery); landing form
  (salvage-subject carrier vs descriptive-subject carrier; payload study `.md` vs a
  `skills/` doc); ceiling bands (fresh <= 60 min, 60-180 min, > 180 min); pass structure
  (carrier span, merge span, hub span, merge order vs ceiling). Every rate states its
  denominator; n=4, so bands are counts, never headline rates.

Censoring: the 4 cohort rows all landed inside the studied window, so no censoring applies;
the hub-side middle legs stay censored at filed (bounds only, NIC), never counted as zero
evidence — the marker protocol reads absence of evidence, never absence of the event.

## Results (n + medians/rates)

### Table 1 — the wave-39 cohort, row by row (tier M/D; merge clocks `%cI`, offset -05:00 converted)

| # | Seat | Row id | Filed (D) | Branch carrier (M) | Merge on main (M) | filed->carrier | carrier->merge | Payload | Carrier subject form |
|---|---|---|---|---|---|---|---:|---|---|
| 1 | git36 | `t_261214190655ede260` | 19:06:55 | `406cd6f` 21:36:02 | `9e2767f` 21:43:50 | 149.12 min (8947 s) | 468 s | `studies/git36-fix-to-landed-wave30-1214.md`, +414 | lander salvage ("left these changes uncommitted") |
| 2 | git8 | `t_26121420513337c9f5` | 20:51:33 | `f2230fd` 21:40:33 | `17cd0ff` 21:43:53 | 49.00 min (2940 s) | 200 s | `studies/git8-double-landing-wave37-rework-1214.md`, +154 | descriptive, row id in parentheses |
| 3 | git41 | `t_261214120749c7d6f7` | 12:07:49 | `306723f` 21:40:41 | `e8233c3` 21:43:55 | 572.87 min (34372 s) | 194 s | `skills/superleader/references/verification-landing.md`, +5/-5 | descriptive, row-id prefixed |
| 4 | git31 | `t_2612141843346b5b47` | 18:43:34 | `3dad3f1` 21:41:21 | `985c78b` 21:43:58 | 177.78 min (10667 s) | 157 s | `studies/git31-verdict-cluster-timing-wave28-1214.md`, +259 | descriptive, row-id prefixed |

Form census (n=4): 3/4 study `.md` payloads (git8,31,36), 1/4 `skills/` doc (git41); 4/4
payloads still present at HEAD; 0/4 test carriers, 0/4 READY-PATCH terminus. Payload
insertions: 5-414, median 206.5 (sorted 5, 154, 259, 414).

### Table 2 — path census and marker protocol, marker scoped by location (n=4; measured this run)

| Measure | Value | Reading |
|---|---|---|
| Rows named by exactly one branch carrier + one merge | 4/4 (2 commits each) | two-commit identity; carrier and merge are separate commits on wave-39 |
| Branch commits per carrier (`parent..tip`) | 1/1 on all four | no rework round reached any branch |
| Unreachable commit objects (`git fsck`) | 0 | nothing hidden |
| Refs tipping at a carrier | 1 per row (its own `origin/burst/<row id>`) | 0 extra tips |
| `patch-id --stable` carrier -> merge | 4/4 identical | main carried every payload unchanged |
| Lander round-1 marker in the commit **message** (any ref) | 0/4, and 0 on all refs | no quoted round-1 FIX ground in any message |
| Marker string present in **payload prose** | 1/4 carriers (git36's, 5 occurrences) | the grep-level false positive: the study describes the protocol |
| Test files naming a cohort row id (READY-PATCH pin) | 0/4 (`tests/` grep, 4 ids) | no pin |
| **Evidenced FIX recoveries** | **0/4 = 0%** | Set R39 empty by measurement |
| **Landing-time salvage carries** | **1/4 = 25%** | git36's row, `406cd6f` |
| First-try paths (READY -> LANDED, no FIX leg) | 4/4 = 100% | Set N39 |

### Table 3 — legs and pass structure (tier M/D/B)

| Measure | Value |
|---|---|
| filed -> carrier (min) | 49.00, 149.12, 177.78, 572.87 |
| Median (s) | 9807 s = 163.45 min |
| carrier -> merge (s) | 157, 194, 200, 468 — median 197, max 2.99x min |
| merge -> hub LANDED, order-preserved | 165-166 s |
| merge -> hub LANDED, unordered bracket | 158-174 s |
| Ceiling filed -> hub LANDED (min) | 55.05, 159.68, 183.03, 578.78 |
| Median ceiling (min) | 171.36 |
| Spread (max - min) | 523.73 min (578.78 / 55.05 = 10.5x) |
| Ceiling bands | fresh <= 60 min n=1; 60-180 min n=2; > 180 min n=1 |
| Carrier span (branch tips) | 319 s (5 m 19 s), 21:36:02-21:41:21 |
| Merge span (main) | 8 s, 21:43:50-21:43:58 |
| Hub LANDED window (tier B) | 21:46:36-21:46:44 (8 s span) |
| Merge order vs ceiling (min) | 159.7, 55.1, 578.8, 183.0 — age-blind (the oldest row merges 3rd, the 2nd-oldest last) |

### Table 4 — pass comparison across the evening waves (each row from its own dated file; never pooled)

| Pass (file, 2026-12-14) | Rows | Merge/carrier span | Hub LANDED window | commit -> hub bracket | Evidenced recoveries | Ceiling median |
|---|---:|---:|---|---|---:|---:|
| wave-30 (`studies/git36-fix-to-landed-wave30-1214.md`) | 7 | 22 s | 19:01:43-19:02:03 | 176-178 s | 0/7 | 37.62 min (filed -> commit) |
| wave-37 (`studies/git8-double-landing-wave37-rework-1214.md`) | 3 | 5 s | 20:46:21-20:46:27 | 161-172 s | 0/3 | 107.20 min (filed -> land: 96.77/107.20/123.98) |
| **wave-39 (this file)** | **4** | **8 s merges (319 s carriers)** | **21:46:36-21:46:44** | **158-174 s (165-166 order-preserved)** | **0/4** | **171.36 min (filed -> hub)** |

The wave-39 bracket sits inside wave-20's measured 157-165 s squash->hub offset
(`studies/git30-fix-landed-recovery-wave20-1214.md`, 2026-12-14) and wave-7's 175-188 s
(`studies/git17-verdict-cluster-timing-wave30-1214.md`, 2026-12-14, citing its wave-7
predecessor); the four-wave union is 157-188 s.

## Findings

F1. **Wave-39 is a zero-recovery wave: 0/4 rows carry any evidenced FIX marker, so 4/4 rows
took a first-try path.** The location-scoped protocol gives 0/4 marker quotes in commit
messages (0 on all refs in the clone), 0/4 READY-PATCH test pins, 1 branch commit per
carrier, 4/4 `patch-id` carry to main, 0 unreachable objects. The four-state recovery path
still exists in the machinery (wave-7's 4/15, 4/4 two-leg, `studies/git46-fix-to-landed-wave7-1214.md`,
2026-12-14) and was unused in this pass. The wave-30 count extends: 0/7 -> 0/4 across the
two most recent measured passes.

F2. **The marker protocol has a false-positive mode that fires on 1/4 of this wave: a study
that describes the marker quotes it.** git36's carrier contains the marker string five
times — every occurrence inside the payload's prose (the protocol description, the
falsifier table, the check line), none in its message. A grep-level rework detector scores
git36's row a recovery and misprices 25% of wave-39. The marker string also lives in test
fixtures repo-wide (measured this run: 239 files in `tests/` carry the string, most as a
`land_gate` note fixture), so any
grep-based count needs the location scope (message, or a lander-inserted note line) before
it can be evidence. This is the S07 shape: a detector that fails on a real case needs a
check, not a sentence.

F3. **Wave-39 prices a second landing form: a lander salvage of uncommitted work, and it
is visible in the legs, not in a marker.** git36's row reached READY with its work still
uncommitted; the lander squashed it onto the branch at 21:36:02Z with the explicit subject
`the agent left these changes uncommitted`, and that branch then waited 468 s to be merged
— 1.6x-3.0x the other three carrier->merge legs (157/194/200 s) and the pass's only merge
above 200 s. The salvage form is a path shape of its own (READY -> salvage -> LANDED), not
a FIX: 0 markers, patch-id carried. Total landed insertions 414, the pass's largest
payload, so payload size cannot separate the forms either.

F4. **The pass is a release, not a rework lane.** An 8 s merge span absorbs a 523.73-min
ceiling spread (10.5x), with the merge order age-blind (the 578.78-min oldest row merges
3rd; the 183.03-min 2nd-oldest merges last). Same absorption property as wave-30's 22 s
pass / 318.63-min spread and wave-37's 5 s pass — cited, not pooled.

F5. **The merge clock is the one that lines up with the hub, and wave-39's carrier clock
does not.** 4/4 merges precede their hub LANDED notes by 165-166 s (bracket 158-174 s),
inside the 157-188 s evening union; the branch carriers, 319 s across, sit 318-635 s
before the window and map 1:1 to rows only by row id, not by time. A lead who brackets the
hub window from the *carrier* span overstates the lag by ~2-4 min per row and cannot order
the rows at all.

F6. **Anchor a wave by its hub window plus its seat set, never by its label.** "wave-39" in
this repo's studies is the 2026-12-12 17-row batch (hub flips 07:13:43-07:15:04Z,
`studies/git13-wave39-landing-1212.md`, 2026-12-12, and the 1212 landing audits), while the
engine's wave-39 in *this* row's brief is the 2026-12-14T21:46Z pass; the same-cycle
sibling `studies/git41-seat-wave39-pace-1214.md` (2026-12-14) keeps the two cohorts in
separate sections and names the same probe window for its own facet. Label collisions, not
measurement, are what broke earlier wave reads (`studies/git36-fix-to-landed-wave30-1214.md:345-352`).

F7. **A READY that reached a branch is still not a landing (n=1, bounded).** The worktree
state the lander carried into the pass before wave-39 is a 4-payload commit `3a3f00d`
(2026-12-14T20:53:53Z, 849 insertions across 4 study files, on
`origin/burst/t_261214195128f5faaf`, subject "the agent left these changes uncommitted")
that is not an ancestor of HEAD. Of its 4 payloads, 2/4 reached HEAD under their own row
commits (`0c06987` 20:28:49Z, git16's row, 223 lines — its `3a3f00d` copy is a 200-line
draft that existed in that worktree at 20:53:53Z; `3d01682` 21:58:48Z, git33's row) and 2/4
(git15's, git20's files) are absent at HEAD. n=1 on one unmerged worktree carry: a carry
that did not merge proves nothing about a pass, and this row does not price it — it is
cited as the boundary case for rule 1's "patch-id carry 4/4 means the merge carried the
payload", which that unmerged carry fails.

## Ranked recipe (scored; winner first = do first; ties break on G)

Criteria (stated before scoring, same scheme as `studies/git36-fix-to-landed-wave30-1214.md`,
2026-12-14): **G** = moves the goal (passing + gain, C6); **M** = measurable next wave;
**D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Scores 1-5, total /25.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Read a wave's recoveries only on location-scoped markers — the lander's round-1 quote must sit in the commit message or a lander note line; a payload that merely quotes the marker (or a test fixture that carries it) is still a first-try. Price the four dated legs filed(D) -> branch carrier(M) -> main merge(M) -> hub LANDED(B), and read the branch->merge lag as the landing-form signature.** Deciding numbers: 0/4 messages contain the marker on any ref vs 1/4 carriers containing it 5x in prose — a grep-level detector misprices 25% of this wave; 4/4 patch-id carry and 1 branch commit per carrier show no rework round reached any branch; the single salvage carry is the 468 s leg, 1.6-3.0x the other three. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Bracket a pass's hub window from its merges, not from its branch carriers, and use the bracket as the pass's clock check.** Deciding numbers: merges at 21:43:50-58Z precede the hub window by 165-166 s (bracket 158-174), inside wave-30's 176-178 s, wave-37's 161-172 s, wave-20's 157-165 s and wave-7's 175-188 s (union 157-188 s); the 319 s carrier span maps to rows by row id only and overstates the lag by 2-4 min per row. | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Quote pass structure separately from path shape (merge span, carrier span, order vs ceiling), so an absorbing release pass is never read as a rework lane.** Deciding numbers: 8 s merge span absorbs a 523.73-min ceiling spread (10.5x); order age-blind on n=4 (the oldest row merges 3rd); consistent with wave-30's 22 s / 318.63-min and wave-37's 5 s passes. | 3 | 4 | 5 | 5 | 4 | **21** |
| 4 | **Anchor a wave id by hub window + seat set, never by the label; keep the 1212 "wave-39" batch and the 1214 pass in separate tables.** Deciding numbers: 0 in-clone records tie the 21:46Z window to any wave-39 label; every `wave39` study file is the 2026-12-12 07:13Z batch; the sibling pace study of this same window carries both cohorts and separates them. | 3 | 4 | 5 | 4 | 4 | **20** |
| 5 (REJECTED) | **Infer a FIX (or a recovery) from the marker string appearing anywhere in the diff, from ceiling age, or from payload size.** Against: 1/4 wave-39 carriers contain the string in prose with 0/4 in any message on any ref (F2); the 578.78-min oldest row is a clean first-try with a 194 s leg (F4); the 414-line payload is the salvage form and the 5-line payload is first-try (F3). Refuted on this cohort's own numbers. | 1 | 2 | 3 | 3 | 1 | **10** |

Arithmetic (G,M,D,C,N weights equal): rule 1 = 5+5+5+4+5 = 24; rule 2 = 4+5+5+4+4 = 22;
rule 3 = 3+4+5+5+4 = 21; rule 4 = 3+4+5+4+4 = 20; rule 5 = 1+2+3+3+1 = 10.

**Winner: rule 1.** It is the only rule that keeps wave-39's evidence exact: the path census
(0/4 recoveries, 4/4 first-try, 1/4 salvage) is read from location-scoped markers, the
ceiling is priced from four dated clocks, and the salvage form is read from the leg it
leaves behind rather than invented or ignored. Rules 2-4 instrument and bound it; rule 5 is
the error this facet exists to stop.

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). The next wave's path
read should record, per landing: row id, filed (D), branch carrier sha + time, main merge
sha + time, carrier->merge lag, marker flags **scoped** (message quote y/n, payload-prose
quote y/n, READY-PATCH test y/n, branch commit count, patch-id carry), and the hub window
minus the merge span. A second seat can then re-run the same table without re-deriving the
scoping rule.

### Measurable check (falsifier for the next wave)

Run the same location-scoped protocol on the next landing wave and record per row: exactly
one branch commit y/n, marker in message y/n, marker in payload prose y/n, READY-PATCH test
y/n, patch-id carrier->merge y/n, carrier->merge lag, merge->hub lag. Rule 1 predicts:
(a) a row is counted a recovery only when the marker is in the message or a lander note —
no message marker, no recovery, whatever the diff contains; (b) the merge->hub lag stays
inside 157-188 s; (c) the carrier->merge lag separates the forms (salvage >= ~300 s, clean
<= ~200 s on n=4 — a bracket to re-measure, not a threshold).

Three falsifiers: (a) a hub-side FIX note names one of the four rows — the protocol
under-counts, and the fix is the hub-side note (authoritative; NIC in-clone is the
boundary, not a claim of no-FIX); (b) the merge->hub lag leaves 157-188 s — the clock model
is wrong and the merges must be re-matched; (c) a second commit naming a wave-39 row id
appears, or a branch tip lands at one of the carriers — the two-commit identity check
makes it visible immediately.

## Limits / unscanned scope

- **Every hub-side READY/FIX/re-READY/LANDED second is NIC, wave-39 included.** Hub note
  seconds are not in this clone: `burst/supervisor.py:102-105` `notes_of` keeps only `by`
  and `note` and drops the event `at` (verbatim re-read this run), and no board export or
  local event log exists (`ls -a` shows no `.superleader/`; `.gitignore:8` excludes it). So
  L1/L2/L3 are NIC for 4/4 rows and the "0/4 recoveries" reading is an in-clone marker
  count, never a count of FIX events.
- **0/4 markers is not 0 FIX events.** A FIX whose round-1 artifact was never committed
  (no message marker, no carrier test) is invisible in-clone; only hub-side notes would see
  it. The honest reading is "no evidenced recovery", never "no FIX occurred".
- **The hub LANDED window is tier B from this row's brief and the displacement assumes
  order preservation.** Order-preserved the lag is 165-166 s; unordered, the bracket is
  158-174 s. If the hub did not preserve the merge order, per-row lag mapping is a bracket
  and so is any note-anchored value.
- **The carrier subject form does not prove an agent's own commit in-clone.** 3/4 carriers
  carry descriptive subjects (2 row-id-prefixed, 1 with the row id in parentheses) and 1/4
  carries the lander's salvage subject; the author and committer name on 4/4 is the seat
  name, which does not discriminate in this clone. The salvage row is identified by its
  subject and its leg, not by authorship.
- **The "wave-39" label collides across cohorts.** This row's wave-39 is the 2026-12-14
  21:46Z pass (this row's brief and the sibling pace study's probe window); every
  `wave39`/`wave-39` study file is the 2026-12-12 07:13Z 17-row batch. The two are never
  mixed in one table.
- **n=4 on one pass, one date.** Bands are counts, not rates; the 60-180-min band holds 2
  rows and the fresh band 1 row. Cross-wave rows in Table 4 are four separately-filed
  cohorts and pool no rate. Seats outside the 4, non-git seats, and engine/bot rows are
  unscanned.
- **The pre-wave-39 unmerged carry is n=1 and bounded.** `3a3f00d` is one branch that never
  reached HEAD; its 4 payloads' later fates are cited as measured but not priced, and no
  wave-38 hub window exists in-clone, so the pass before wave-39 is a context line, not a
  comparator.
- **Payload fate measured at HEAD only.** 4/4 wave-39 payloads are present at HEAD at this
  freeze; a later consumption commit would not change the path census but would change
  Table 1's "present at HEAD" column.
- **Study only.** This row changes no other file, edits no blocked row, and owns no
  engine/bot behaviour; no keys, tokens or account ids appear here.

## Dated sources (all accessed/read on the study date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read this run): tool/model/API
sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged
and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill4 cycle452 brief (row `t_261214215146076a12`) | 2026-12-14 | data (0d) | Cohort seats git8,31,36,41; hub LANDED window 21:46:36-44Z; proofs PASS; probe mix claimed46/todo0/blocked15 on 14 seats; zero-open; scoped landed >=1840 |
| S2 | `git log`/`git show`/`git patch-id --stable`/`git for-each-ref`/`git fsck` measured this run: carriers `406cd6f` `f2230fd` `306723f` `3dad3f1` (21:36:02-21:41:21Z) and merges `9e2767f` `17cd0ff` `e8233c3` `985c78b` (21:43:50-21:43:58Z, `%cI` -05:00 converted), 4/4 patch-id carry, 1 commit per branch, 0 unreachable, 1 ref per carrier, 0 marker quotes in any message on any ref, marker in 1/4 payloads prose (5 occurrences), 0 test files naming the 4 row ids, payloads 5-414 insertions, 4/4 payloads present at HEAD | 2026-12-14 | tool (git measurement) | Tables 1-3, F1-F3, F5 |
| S3 | `studies/git36-fix-to-landed-wave30-1214.md` (2026-12-14, this seat): wave-30 0/7 recoveries, 7/7 one-commit identities, 22 s pass, 176-178 s hub displacement, ceiling median 37.62 min, the four-state leg model's leg tags, the label-collision limit | 2026-12-14 | tool (0d) | Table 4 wave-30, F1, F4, leg model |
| S4 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): wave-37 3 rows, 5 s pass, hub 20:46:21-27Z, bracket [161,172] s, patch-id carry 3/3, 0 FIX rounds, the wave-id anchor chain (evening passes = waves 29-37) | 2026-12-14 | tool (0d) | Table 4 wave-37, F4, F6 |
| S5 | `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): four-state leg model READY-r1 -> FIX -> re-READY-r2 -> LANDED, 4/15 recoveries, 4/4 two-leg, cited leg scale 911 s + 732 s (n=4) for the NIC middle legs | 2026-12-14 | tool (0d) | leg model, Table 2 protocol, F1 |
| S6 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): the recovery-marker protocol (round-1 quote, READY-PATCH pin) | 2026-12-14 | tool (0d) | Set R39 protocol |
| S7 | `studies/git30-fix-landed-recovery-wave20-1214.md` (2026-12-14): wave-20 0/5, squash->hub offset 157-165 s, marker protocol re-run | 2026-12-14 | tool (0d) | Table 3 displacement union |
| S8 | `studies/git41-seat-wave39-pace-1214.md` (2026-12-14, same cycle, landed on `origin/burst/t_261214215148e7122e`): names the same 21:46:36-44Z probe window and the four merge commits 21:43:50-58Z for the seat facet, and keeps the 2026-12-12 wave-39 batch separate | 2026-12-14 | tool (0d) | F5, F6, sibling boundary |
| S9 | `studies/git13-wave39-landing-1212.md` (2026-12-12): the 2026-12-12 wave-39 batch, 17 allocated rows, hub flips 07:13:43-07:15:04Z — the other cohort that owns the label | 2026-12-12 | tool (2d) | F6 label collision |
| S10 | `burst/supervisor.py:102-105` (`notes_of` drops the event `at`; verbatim re-read this run) with `.gitignore:8` excluding `.superleader/` and no local event log at `ls -a` | 2026-12-09 | code (5d) | NIC boundary for every hub-side second |
| S11 | `burst/KIT_PREAMBLE.txt:29` (K05, FIX after READY is not landable) and `superleader/land_gate.py:134-137` (`return ('hold', 'FIX after READY')`; read this run) — the machinery that would have held a post-READY FIX, with no in-clone evidence of its firing on wave-39 | 2026-12-09 | code (5d) | K05 bounded negative |

Dated tally: S1-S11 = 11 dated sources, oldest code class 2026-12-09 (5 days) — all inside
the 60-day tool threshold at the 2026-12-14 reference date. Foundational methods (flagged,
not counted): ordinary medians over the stated 4-value tables; stdlib `datetime` interval
arithmetic on quoted stamps with the -05:00 committer offset converted first
(8947 s = 21:36:02 - 19:06:55; 34372 s = 21:40:41 - 12:07:49); 523.73 = 578.78 - 55.05;
10.5x = 578.78 / 55.05; set arithmetic (4 seats = 4 carriers = 4 merges);
`git patch-id --stable` equality as the carry test.

## FILES

studies/git36-fix-to-landed-wave39-1214.md (new, this file only)

## Check line

Brief CHECK: `test -f studies/git36-fix-to-landed-wave39-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-to-landed-wave39-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git36-fix-to-landed-wave39-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file (the pre-existing harness
`opencode.json` edit is restored to HEAD and never staged).

## CHECK output

- `test -f studies/git36-fix-to-landed-wave39-1214.md` -> OK (FILE-OK, exit 0).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-to-landed-wave39-1214.md` -> `49` (>= 5 required; 11 dated source rows plus dated stamps throughout; freshness tool counts dated=23, oldest 2026-12-09).
- `python3 tools/study_freshness_check.py studies/git36-fix-to-landed-wave39-1214.md --today 2026-12-14` -> exit 0: "dated=23 oldest=2026-12-09 reference=2026-12-14", no STALE line.
- `git status --porcelain` before this commit -> ` M opencode.json` (pre-existing harness edit, never staged) plus `?? studies/git36-fix-to-landed-wave39-1214.md`; after the harness edit is restored to HEAD the committed diff holds this file only.
- `python3 -m pytest -q` -> full suite: 5727 passed, 4 skipped, 409 xfailed in 71.29 s, measured this run before the commit; this row touches no code.