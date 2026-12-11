# Duplicate-row races: both READY, stand-down outcomes, first-land-wins — dated evidence and a ranked dedup recipe

Slug: `duplicate-race-outcomes-1210` · Seat: git27 · Row: t_2612102357274a46fc (SL-GOAL study, fill17)
Study date: 2026-12-10.

Thresholds: tool/model/API sources after 2026-10-11 (60 days before
2026-12-10); method sources after 2024-12-10 (2 years); proven
standards any age, flagged and not counted in the dated tally.

## STUDY note (5 parts, before any edit)

- **ASKS:** When a reset duplicate and its original both reach READY
  for the same deliverable (brief-relayed case: git49 vs git2, S03,
  11:51Z), who stands down, who lands, and what ranked dedup rule
  stops the second landing — answered from dated repo artifacts plus
  the brief-relayed hub race, with the two never conflated.
- **BEST:** The landed primitives already in tree, reused not rebuilt:
  atomic same-row claim refusal (`superleader/sqlite_board.py:319-334`),
  the per-row newest-READY land gate (`superleader/land_gate.py:110-159`),
  the FILES-disjoint check (`superleader/files_disjoint.py`, commit
  `34de7b2`, 2026-12-08), and the round-12R stand-down precedent
  measured below (`git log --all --grep=reset-1`, 2026-12-10).
- **DATA:** (1) Brief-relayed hub race, git49 vs git2 S03 both READY at
  11:51Z (2026-12-10 wave context) — labelled brief-relayed everywhere,
  because hub notes are not in this repo. (2) Repo-measured population:
  5 reset-1 rows on 2026-12-10 (`git log --all --grep=reset-1`), 3
  stand-downs and 2 reworks, tallied in the evidence table. (3) S03
  file sequence: 4 landed commits to one reference file on 2026-12-10,
  first an insert (2026-12-10T08:33:13-05:00, `1766a51`), then three
  2-insertion/2-deletion rewordings (`b4adac0` 2026-12-10T09:54:29-05:00,
  `0ebc134` 2026-12-10T15:38:40-05:00, `2f12116` 2026-12-10T17:40:50-05:00).
  Counts run 2026-12-10 in this clone; method stated with each tally.
- **PLAN:** This file only: prior-work table, evidence tables with row
  ids / SHAs + timestamps, stand-down outcome split, first-land-wins
  reading, >=5 dated sources, ranked dedup recipe with a named winner
  and a first executable step. No code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/duplicate-race-outcomes-1210.md`
  carries >=5 dated-source lines; freshness tool clean on this file;
  evidence table carries row ids + timestamps or artifact + at-time and
  labels brief-relayed hub facts; ranked recipe first = do first; full
  suite `python3 -m pytest -q` green; status lists only this file.

```
FILES: studies/duplicate-race-outcomes-1210.md (new)
```

## Question

Two distinct rows — an original and a reset duplicate — deliver the
same thing and both reach READY. The landed gate judges one row at a
time, so it cannot see the race. What actually happens next (measured
in repo), what should the second row do, and which dedup rule ranks
first?

Out of scope, owned elsewhere in the same wave: void stickiness after a
first void (git26 seat), fill8 lease-lifecycle and claim-wave topics.
This study is only the both-READY endgame: stand-down vs rework vs
second landing.

## Prior work read (fleet holdings first)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/s03-readypatch-pattern-1210.md:151-153,222-229` (commit `a7a75d6`, 2026-12-10) | Content-level duplicate: re-applying the S03 patch would duplicate marker and rule 15, guarded by the `count == 1` assert (`tests/audit/test_delegation_briefs_s03.py:65`). | The content-dupe hazard and its guard; the S03 timeline shape. | Row-level race: two rows, one deliverable. |
| `studies/exam-marker-lifecycle-1210.md:143-147` (commit `e3d1bdd`, 2026-12-10) | 3 of 7 exam markers unpinned, so a duplicate marker "fails no test" there; S03 is the pinned exception. | Pin-coverage caveat for every dedup rule below. | No dedup order for rows. |
| `studies/git9-planner-round-lessons-1210b.md:192-198` (commit `1c0c36b`, 2026-12-10) | Round-12R resets: `t_261210104208e18ebd` "wrote zero planner files and stood down after its original landed". | The stand-down precedent this study measures in full. | Counts 3 resets; the `--all` grep finds 5 (see scope note). |
| `tests/test_verify_burst_results.py:725-737,769-776` (commit `4b413df`, 2026-12-10) | Verify verdicts for the stand-down branches: guard-test stand-down verified, empty stand-down unverified, both `not_landed`. | Outcome evidence: stand-down form decides verifiability. | Sample of 5 branches only. |
| `superleader/sqlite_board.py:319-334` (commit `e7f6cc3`, 2026-12-09) | `BEGIN IMMEDIATE` claim: second claimant refused 409 naming the holder; same-holder re-claim is a no-op. | Same-row atomicity baseline — and its limit: it says nothing about a second row. | Duplicate filing is not a claim. |
| `superleader/land_gate.py:110-159` (commit `2bc5454`, 2026-12-09) | "The newest READY decides" per row: SEEN before it, no FIX after it, sha-prefix match, else hold. | Proves the gate is blind cross-row — the race this study fills. | No slug/FILES comparison across rows. |
| `superleader/files_disjoint.py` (commit `34de7b2`, 2026-12-08) | FILES-disjoint check so two open rows never edit the same file. | The existing cross-row overlap primitive the top recipe reuses. | Filing-time check; nothing at READY time. |
| `studies/git31-queue-claim-latency-1210.md:52-57` (commit `f706bdc`, 2026-12-10) | Claim-level duplicate safety and `duplicate_claim_rate` target 0. | Measurement vocabulary; claim race != row race distinction. | Same-row only. |

## Evidence

### E1 — Brief-relayed hub race (labelled, not repo-verified)

| Case | Relayed fact | Source class |
|---|---|---|
| git49 vs git2, S03, both READY | Reset duplicate and original both reached READY; relayed time 11:51Z on 2026-12-10 (day from the brief's wave context). Outcome (which row the lander took first) is not stated in the brief and hub notes are not readable from this worktree. | Brief-relayed hub fact, 2026-12-10 |

Honest negative: `grep -rn '11:51' studies/ tests/ superleader/` on
2026-12-10 finds no such timestamp, and no `both READY` /
`first-land-wins` string exists in tree (0 hits, measured 2026-12-10).
So E1 motivates the question; it decides nothing below. Every deciding
row is a repo artifact with a commit timestamp.

### E2 — Reset-1 population: stand-down vs rework (measured 2026-12-10)

Method: `git log --all --oneline --grep=reset-1` (5 rows), then
`git show -s --format='%h %cI %s'` and `git diff-tree --name-only` per
SHA, same run. Cross-checked against `tests/test_verify_burst_results.py:729-731`.

| # | Row id | Commit at-time (UTC as committed) | Outcome | Diff vs base |
|---|---|---|---|---|
| 1 | t_26121010420868ab83 | `4f91a1a` 2026-12-10T12:01:45Z | **Stand down** — "original claimed, zero planner files" | 0 files |
| 2 | t_2612101042083286e8 | `d6364ed` 2026-12-10T13:01:04Z | Rework — planner briefs for S03 and S07 after a FIX | 2 files (`docs/next_rows/I-s03-unready-brief.md`, `I-s07-...md`) |
| 3 | t_261210104208406b0f | `ed35066` 2026-12-10T13:45:58Z | Rework — C14 brief after FIX round 2 | 1 file (`docs/next_rows/G-c14-...md`) |
| 4 | t_261210104208e18ebd | `aba99fe` 2026-12-10T13:46:43Z | **Stand down** — "original landed, zero planner files, guard test only" | 1 guard-test file on its branch (`tests/test_sl_plan_round12_ef_standdown.py`, not at HEAD 2026-12-10) |
| 5 | t_2612101042084e502c | `1456858` 2026-12-10T13:47:19Z | **Stand down** — "original done, zero planner files" | 0 files |

Split: **3 stand-downs, 2 reworks of 5 (n=5).** Scope note: the git9
study above reports "3 reset commits" for round 12R proper (rows 2-4);
rows 1 and 5 are the same reset-1 shape for areas A-B and C-D found by
the `--all` grep. Both counts are stated so neither is silently
replaced by the other.

Verify outcomes split the stand-downs (`tests/test_verify_burst_results.py:729-730,769-776`, snapshot 2026-12-10):
row 4 (guard test) verifies; row 5 (empty commit) is **unverified**
because proof 1 (named files changed) fails — both lander-verdict
`not_landed`. A stand-down is therefore not free: its form decides
whether later verification can see it at all.

### E3 — S03 landed sequence: first insert wins, then reword landings (measured 2026-12-10)

Method: `git log --all --format='%h %cI %s' -- skills/superleader/references/delegation-briefs.md`
plus `git show` per SHA, same run. All four commits are ancestors of
HEAD `2804a73` (checked 2026-12-10).

| # | Commit at-time | Row | Shape | Reading |
|---|---|---|---|---|
| 1 | `1766a51` 2026-12-10T08:33:13-05:00 | t_2612101312058da0a3 (git11) | +5/-0, marker + rule 15 insert | **First land: creates the deliverable** |
| 2 | `b4adac0` 2026-12-10T09:54:29-05:00 | t_261210142212e1df2f (git11) | +2/-2 rewording | Second landing, no new content |
| 3 | `0ebc134` 2026-12-10T15:38:40-05:00 | t_261210155243e43872 (git4) | +2/-2 rewording, same rule 15 | Third landing, semantic duplicate |
| 4 | `2f12116` 2026-12-10T17:40:50-05:00 | t_2612102053552e471d (git3) | +2/-2 rewording, same rule 15 | Fourth landing, semantic duplicate |

Counts: 1 insert + 3 reword landings for one deliverable on 2026-12-10;
marker count stays exactly 1 throughout because every later diff is a
replacement, pinned by `tests/audit/test_delegation_briefs_s03.py:65`
(`lines.count(...) == 1`, commit `d2f8a99`, 2026-12-10T09:52:47-05:00 —
itself the git49 de-xfail row). So in repo the race did not produce a
duplicated marker; it produced three wasted landings whose only delta
is wording. The git49 test-file row (`d2f8a99`) is the correct
second-row move for this shape: de-xfail only, never re-apply.

### E4 — What the landed machinery can and cannot see (read 2026-12-10)

- Same-row double claim: refused atomically, 409 naming the holder
  (`superleader/sqlite_board.py:327-334`). Re-claim by the holder: no-op.
- Cross-row duplicate filing: no refusal exists. `burst/supervisor.py:74-83`
  dedupes re-listings by row id (`Hub.rows`), never by deliverable.
- Landing: `decide()` reads one row's notes only
  (`superleader/land_gate.py:110-118`); two rows for one slug both pass
  independently, and git ancestry then makes the first squashed land
  the winner by construction while the loser lands as reword/conflict
  or not at all.
- Overlap pre-check: `superleader/files_disjoint.py` catches two open
  rows editing the same file at filing/claim scope — the only
  cross-row primitive in tree, and it does not run at READY time.

## Findings

1. **First-land-wins is de facto, not enforced.** Nothing refuses the
   second READY; the loser is exposed only at squash time, as a
   conflict, an adds-nothing reword (E3 rows 2-4), or a stand-down
   after wasted work (E2). Ranking dedup rules is therefore about
   moving the loss earlier and cheaper, not about inventing the winner.
2. **Stand-down is the observed correct endgame — 3 of 5 (E2)** — and
   its two triggers are distinct: original *claimed* (row 1, nothing
   landed yet, stop before building) vs original *landed* (rows 4-5,
   stop before re-landing). Conflating them over-waits: row 1's seat
   could stand down hours before any land existed to copy.
3. **Stand-down form decides verifiability.** Guard-test stand-down
   (row 4) verifies; empty stand-down (row 5) fails the named-files
   proof and reads unverified forever after
   (`tests/test_verify_burst_results.py:769-772`). This is an error-cost
   asymmetry: the cheapest stand-down is the least provable one.
4. **Content pins decide whether a lost race is harmless or corrupting.**
   S03's `count == 1` semantic pin turned 3 duplicate landings into
   harmless rewords (E3); the 3 unpinned markers in
   `studies/exam-marker-lifecycle-1210.md:143-147` would have taken a
   duplicated marker silently. Dedup rules must never be ranked above
   pinning the deliverable shape — unpinned duplicates are the costly
   class.
5. **Rework is right only when the reset carries new scope.** E2 rows
   2-3 reworked because a FIX named wrong-area / wrong-base defects the
   original never addressed; rework-as-duplicate (E3 rows 3-4) added
   wording only. The tell is in the FIX note: defect-in-original ->
   rework; deliverable-already-landed -> stand down.
6. **Honest negatives.** (a) The git49-vs-git2 11:51Z hub outcome is
   brief-relayed only (E1); no repo artifact confirms which row landed
   first, so no finding rests on it. (b) n=5 reset-1 rows and n=4 S03
   landings are small, single-day (2026-12-10) populations — rates
   (3/5, 1/4) are counts, not fleet rates. (c) The row-4 guard test
   exists only on its branch at HEAD 2026-12-10, cited via the verify
   record, not read in-tree.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Land gate (`decide`, newest-READY rule) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc5454` | tool (60d) | Per-row gate blindness (E4) |
| 2 | FILES-disjoint check | 2026-12-08 | `superleader/files_disjoint.py`, commit `34de7b2` | tool (60d) | Only cross-row overlap primitive (E4) |
| 3 | Atomic claim board (`BEGIN IMMEDIATE`, 409) | 2026-12-09 | `superleader/sqlite_board.py:319-334`, commit `e7f6cc3` | tool (60d) | Same-row vs duplicate-row distinction |
| 4 | Study freshness checker + spec | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Age classes this file is judged by |
| 5 | S03 rule landing (first insert) | 2026-12-10 | commit `1766a51`, 2026-12-10T08:33:13-05:00 | method (2y) | First-land-wins anchor (E3 row 1) |
| 6 | S03 de-xfail builder row (git49) | 2026-12-10 | commit `d2f8a99`, 2026-12-10T09:52:47-05:00 | method (2y) | Correct second-row move; `count == 1` pin |
| 7 | Planner-round lessons incl. 12R stand-down | 2026-12-10 | `studies/git9-planner-round-lessons-1210b.md:192-198`, commit `1c0c36b` | method (2y) | Stand-down precedent (E2) |
| 8 | Verify-burst-results verdict record | 2026-12-10 | `tests/test_verify_burst_results.py:725-737`, commit `4b413df` | method (2y) | Guard-test vs empty stand-down split |
| 9 | Claim-latency study (duplicate_claim_rate) | 2026-12-10 | `studies/git31-queue-claim-latency-1210.md:52-57`, commit `f706bdc` | method (2y) | Claim race != row race; measurement vocab |
| 10 | S03 READY-PATCH pattern study | 2026-12-10 | `studies/s03-readypatch-pattern-1210.md`, commit `a7a75d6` | method (2y) | Content-duplicate hazard and guard |

## Foundational methods (not counted in the dated tally above)

- First-writer-wins via atomic compare-and-swap (the `BEGIN IMMEDIATE`
  pattern above): proven in concurrent systems long before this fleet;
  flagged any-age, not counted as a dated source.
- Exact-once / idempotent re-apply: a second application of an already
  landed patch must be a no-op or a refusal, never a second copy —
  the principle behind the `count == 1` pin (E3) and the de-xfail-only
  resolution (`d2f8a99`, 2026-12-10).

## Ranked dedup recipe (first = do first)

Criteria scored 1-5 (5 best): **C1** stops the second landing ·
**C2** error cost if wrong (5 = cheap, reversible) · **C3** reuse in
tree (5 = built already) · **C4** provability after the fact ·
**C5** covers unpinned deliverables.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Pre-READY duplicate scan + guard-form stand-down:** before READY, match slug/title + FILES set against open rows and `git log --all --grep=<deliverable>`; if twin exists, second seat stands down citing winner row+sha, with a guard test (or note naming winner sha) — never an empty commit | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Pin the deliverable shape first (`count == 1` / semantic test), then A: makes any surviving duplicate harmless reword, not corruption | 3 | 5 | 5 | 4 | 5 | 22 |
| 3 | C. Filing-time unique key: refuse a second row on same (slug, FILES tuple) using `files_disjoint` | 4 | 3 | 4 | 3 | 4 | 18 |
| 4 | D. Lander cross-row first-land-wins: at land time compare READY rows by slug, void the loser as adds-nothing | 4 | 3 | 2 | 4 | 3 | 16 |
| 5 | E. Status quo: let both land (E3 shape) | 1 | 2 | 5 | 2 | 1 | 11 |

**Winner: Option A (24/25), with B as its precondition where the
deliverable is unpinned** (Finding 4). Executed as a procedure:

1. **Scan** (before READY, seat-side, read-only): same deliverable key
   (slug, marker, or FILES tuple) among open rows + same-subject
   commits in `git log --all`. Any hit -> step 2; no hit -> READY as usual.
2. **Compare triggers** (Finding 2): twin claimed but not landed ->
   stand down now, do not build the duplicate; twin landed -> stand
   down with winner row + landing sha cited. FIX naming a defect the
   twin never addressed -> rework is legitimate (E2 rows 2-3), say so
   on the row.
3. **Stand down provably:** guard test or a note carrying winner
   row id + sha + at-time; empty stand-down commits are banned
   (Finding 3 — they verify as nothing, E2 row 5).
4. **If already landed twice:** second row becomes de-xfail-only /
   adds-nothing note (S03 `d2f8a99` shape), never a reword landing.

First executable step (this week, no new code): add the step-1 scan to
the pre-READY bundle seats already run — `git log --all --oneline
--grep='<slug>'` plus the `files_disjoint` FILES comparison — and
require its output line in the READY note. Check that decides it:
`python3 -m pytest -q` stays green and the READY note names the scan
result (hit row+sha, or `no twin` with the grep output).

## Check line

Brief CHECK (run 2026-12-10): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/duplicate-race-outcomes-1210.md` — dated-source lines counted
in the checker run reported on the row; freshness:
`python3 tools/study_freshness_check.py studies/duplicate-race-outcomes-1210.md`
must print `dated=` with no `STALE` line; suite: `python3 -m pytest -q`.
