# Verifying agent results: how a verifier knows a claimed result is fresh, not a replay

Slug: `git19-verify-results-refresh-1210b` · Date: 2026-12-10 · Seat: git19 · Row: t_261210211914d576d3
Study date: 2026-12-10
Thresholds applied: tools/APIs dated after 2026-10-11 (60 days), methods after 2024-12-10
(2 years); long-lived interfaces are flagged and not counted as recent.

FILES: studies/git19-verify-results-refresh-1210b.md (new)

## STUDY note (5 parts, before any edit on this row)

- **ASKS:** What verifies an agent's *result* — the pass a row claims — as a fresh
  measurement of the tree it will be judged on, rather than a replay of an older
  run? Which single, builder-executable change buys the most replay protection
  per unit of build cost, and what is the measurable check that proves it?
  Scope is result freshness (which tree a quoted result measured): not the
  independence of the actor (prior verify-gate study), not the shape of the
  proof line (prior ready-proof studies), not the suite-count meaning (prior
  suite-drift study). One claim, one answer, one measurable gate.
- **BEST:** Reuse, do not rewrite. The kit already checks the *ship* — a READY
  note's sha against the branch head (`superleader/land_gate.py:140-143` via
  `_prefix_ok:84-91`) — and already re-establishes a landed result by re-running
  the suite on main (`superleader/landing_verify.py:629`). What is missing is the
  same treatment for the *result* itself: nothing records which tree a quoted
  result measured, so nothing can refuse one measured elsewhere. Research the
  external method only for that gap (result binding / cache-key correctness /
  single-run verdicts), and extend the named modules rather than add a tool.
- **DATA:** Measured this run on HEAD lineage e0ac47d (2026-12-10): a live
  experiment against the real modules (A1-A3, B1-B2, C1-C2 below) shows a
  supplied result carrying a foreign `measured_sha` is accepted as a pass, a
  result with no sha is accepted, and a bare string `'exit 0'` is accepted,
  while the READY note's sha is correctly matched to the head. Suite baseline
  on this branch before any edit: `4203 passed, 4 skipped, 206 xfailed in
  75.31s` (`python3 -m pytest -q`). No board database exists in this clone
  (`.gitignore`), so no live-board tally is claimed; every proxy is named with
  path and commit.
- **PLAN:** (1) read prior landed work named below and record where each stops;
  (2) run the live experiment that locates the gap (done, recorded below);
  (3) fetch dated external sources for the gap only (result binding, cache-key
  correctness, single-run verdicts); (4) score >= 3 options on replay catches
  vs false-positive safety vs build cost vs red-green testability; name the
  winner and its first builder step with file and check; (5) have a checker
  re-run the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** File exists on branch and is non-empty; brief CHECK
  `test -s studies/git19-verify-results-refresh-1210b.md && grep -c "202"
  studies/git19-verify-results-refresh-1210b.md` exits 0; prior-work-read list
  present with file:line; dated sources table under `## Sources` with >= 3
  in-threshold rows; a ranked recipe with >= 3 scored options, a named winner
  and a measurable check; first builder step names a file and a check; full
  suite green; only this file changed.

## Question

When a builder (or a burst agent, or a caller of the landing decision) says
"the tests pass", what makes that *result* a measurement of the tree it is about
to be judged on, instead of a number quoted from some other run? Which single
builder-executable change buys the most replay protection per unit of build
cost, without ever refusing a fresh result? The answer must be a gate that can
be re-run red-then-green in this repository's pytest suite, not a narrative.

Definitions used below, stated once:

- **result** — a pass/fail claim about a test run: the pytest tail quoted in a
  `SEEN:` note, a `CHECK exit=0` note, or a `test_result` handed to the landing
  decision.
- **fresh** — the result was produced by a run against the tree the verifier is
  judging right now (the branch head at the decision point).
- **stale / replayed** — the result was produced against a different tree, or
  quoted again after the tree moved, and no new run establishes it.

## Prior work read (named; read in this clone this run)

1. **Verify-gate evidence standards** (seat git19, row t_261210154443cb1ec1,
   commit 4a37412, 2026-12-10, `studies/verify-gate-evidence-1210.md`): settles
   *who* may close a row — an independent `CHECK exit=0` with no later FIX
   (`superleader/verify_gate.py:547-636`, docstring :5-9). Its winner recipe
   A -> D -> C -> B is about actor identity and hostile input. It stops before
   *which tree* a check measured. This study is that next question and does not
   re-litigate its ranking.
2. **SEEN suite-count drift** (seat git6, row t_261210145046b173ab,
   `studies/seem-suite-drift-1210.md`): settles what a suite count *means* —
   passed growth confounds pin tests, xfail pins and real fixes, and the gate
   never reads the number anyway (`superleader/land_gate.py:51` is a prefix
   test). It also flags that a 160-char `SEEN:` truncation
   (`burst/supervisor.py:448`) can clip a long summary line. It stops before
   binding a count to a tree; it explicitly leaves "no re-run measurement
   exists" open.
3. **sl_measures freshness** (seat git46, row t_261210151452ea4d50,
   `studies/sl-measures-freshness-1210.md`): settles freshness of *data* —
   judge the newest timestamp inside the data, never mtime (lines 245-249),
   flag `AGE-UNKNOWN` rather than guess an age. It rejects an age clock as a
   freshness proxy, which is why option D below scores low.
4. **Land gate** `superleader/land_gate.py:140-143` (read this run): the READY
   note's sha must match the head when the head is known — the kit's one
   existing staleness rule, and the pattern this study extends to results.
   `_prefix_ok:84-91` (>= 7 hex, prefix match) is the already-built half.
5. **Ready note vocabulary** `superleader/ready_note.py:48-65,107-130` (read this
   run): `parse` fills `sha` only for READY (line 111: "branch and sha are
   filled only for READY and ..."); a `SEEN:` note keeps no tree binding.
6. **Check note format** `superleader/verify_gate.py:192-211` (read this run):
   `check_note(exit_code, command)` renders `CHECK exit=0 <command>` — no tree
   field, so a close check carries no tree either.
7. **Landing decision** `superleader/landing_decide.py:419-548,775-793` (read
   this run): `_extract_test_result` accepts ten key aliases and any string
   containing "pass"/"fail"; `_passed:440-486` and `_failing:489-538` read only
   pass/fail; `_try_run_runner:540-548` re-runs the suite *only when no result
   was supplied* (:778-781).
8. **Post-land re-verify** `superleader/landing_verify.py:629` `verify_landed`
   with `_run_suite:579` (read this run): the result is re-established only
   *after* the land, and a failure rolls the merge back. This is the kit's real
   backstop and it is post-hoc by construction.
9. **Landing runner** `superleader/landing_runner.py:9-19` (read this run):
   `run_tests(worktree, timeout=300)` reports `.passed/.failing_test/
   .timed_out` — the first failing nodeid, not a vague "tests failed".
10. **Burst seat posting** `burst/supervisor.py:441-449` (read this run): the
    suite is run with `-p no:cacheprovider` (deliberately no cross-run cache),
    the last output line is quoted, `git rev-parse HEAD` runs *after* the tests,
    the branch is pushed, then `SEEN: pytest on the branch: <tail>` (:448,
    truncated to 160 chars) and `READY <branch> <sha12>` (:449). The result is
    bound to the head only by the order of statements, never by content.
11. **Study freshness rules** `tools/study_freshness_check.py:1-9,30,73-77`
    pinned by `tests/test_study_freshness_check.py:44-56` (read this run): a
    dated line is a date on a non-heading line under `## Sources`;
    tool/model/API > 60 d is STALE, method > 2 y is STALE, boundary values are
    fresh (2026-04-02 exactly 60 d fresh; 2024-06-01 exactly 2 y fresh).

## Board evidence (measured 2026-12-10; in-repo proxies, nothing invented)

A live experiment against the real modules on this branch (not a claim read
from notes). Exact input and exact output:

| # | Input | Output | Reading |
|---|---|---|---|
| A1 | `landing_decide._passed({'passed': True, 'measured_sha': 'deadbeef'})` | `True` | a result naming a *foreign* tree is accepted as a pass |
| A2 | `landing_decide._passed({'passed': True})` | `True` | a result naming no tree is accepted as a pass |
| A3 | `landing_decide._passed('exit 0')` | `True` | a bare string with no tree is accepted as a pass |
| B1 | `ready_note.parse('SEEN: pytest on the branch: 4015 passed in 40s')['sha']` | `None` | a quoted result keeps no tree binding |
| B2 | `ready_note.parse('READY burst/x 1234567890ab')['sha']` | `'1234567890ab'` | the READY note is bound — the asymmetry |
| C1 | `land_gate.decide(['READY burst/x 1234567890ab'], head_sha='abcdef1234567890')` | `('hold', 'READY names 1234567890ab, the branch head is abcdef1234567890')` | the ship's tree is checked |
| C2 | `land_gate.decide(['SEEN: x','READY burst/x abcdef1234567890'], head_sha='abcdef1234567890')` | `('land', 'SEEN before READY abcdef1234567890')` | presence and order, never content |
| D1 | `verify_gate.check_note(0, 'pytest -q')` | `CHECK exit=0 pytest -q` | the close check has no tree field |

Derived, labelled: the kit refuses a *ship* whose READY names the wrong tree
(C1) and accepts a *result* with no tree at all (A1-A3). The asymmetry is the
gap this study prices.

Second tally — where a result can enter the decision with no tree, read from
the code this run:

| Entry point | Path | Tree required? |
|---|---|---|
| `landing_decide` kwargs (10 aliases, :419-437) | `superleader/landing_decide.py:775-793` | No |
| `landing_decide` positional bool / dict / str (:424-435) | same | No |
| `SEEN:` note quoted at READY (:448) | `burst/supervisor.py:441-449` | No (order only) |
| `CHECK exit=0` note (:192-211) | `superleader/verify_gate.py:192-211` | No |
| `READY <branch> <sha>` note (:48-65) | `superleader/ready_note.py:48-65` | Yes (matched at :140-143) |

Baseline for the suite on this branch: `4203 passed, 4 skipped, 206 xfailed in
75.31s` (`python3 -m pytest -q`, run 2026-12-10 before any edit). This row
changes one markdown file, so the baseline is the pass condition for its own
CHECK: unchanged after the edit.

Honest negatives. (a) No board database exists in this clone, so no live count
of how often a stale result was actually quoted in this fleet; the gap is
proven from the code paths above, not from an incident log. (b) The 160-char
`SEEN:` truncation (`burst/supervisor.py:448`) is a separate defect already
owned by the suite-drift study and is not re-scoped here. (c) `landing_verify`
does catch a stale result eventually, so the cost of doing nothing is a
rollback round, not a silent bad land; the savings claimed below are rework
rounds avoided, not correctness gained from zero.

## Sources

Age classes per the brief: tools/APIs after 2026-10-11 (60 days before the
2026-12-10 study date), methods after 2024-12-10 (2 years). In-repo files are
dated by their last commit on this lineage.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | pytest 9.2.0 release (tool) | 2026-10-27 | https://pypi.org/project/pytest/ | tool, 44d, within 60d |
| 2 | pytest how-to: re-run failed tests and keep state, `cacheprovider`, `--lf`, `--cache-show`, `--cache-clear` recommended for CI "where isolation and correctness is more important than speed" (tool) | 2026-12-10 | https://docs.pytest.org/en/stable/how-to/cache.html | tool/API, accessed, within 60d |
| 3 | Gradle user manual: build cache, v9.9.4 — "Missing task inputs can cause incorrect cache hits, where different results are treated as identical because the same cache key is used by both executions" (tool) | 2026-12-10 | https://docs.gradle.org/current/userguide/build_cache.html | tool/API, accessed, within 60d |
| 4 | Systemic Flakiness: An Empirical Analysis of Co-Occurring Flaky Test Failures (method; flaky tests "produce inconsistent outcomes without code changes") | 2025-04-23 | https://arxiv.org/abs/2504.16777 | method, within 2y |
| 5 | Test flimsiness: characterizing flakiness induced by mutation to the code under test, ICSE '26, DOI 10.1145/3744916.3773125 (method; outcomes are not deterministic even against a fixed tree, so a single run is not a verdict about it) | 2026-09-11 | https://eprints.whiterose.ac.uk/id/eprint/236716/ | method, within 2y |
| 6 | Landing decision module (in repo) | 2026-12-08 | `superleader/landing_decide.py` | tool/API, within 60d |
| 7 | Land gate module (in repo) | 2026-12-09 | `superleader/land_gate.py` | tool/API, within 60d |
| 8 | Ready-note vocabulary (in repo) | 2026-12-08 | `superleader/ready_note.py` | tool/API, within 60d |
| 9 | Verify gate and `check_note` (in repo) | 2026-12-09 | `superleader/verify_gate.py` | tool/API, within 60d |
| 10 | Burst seat posting loop, `-p no:cacheprovider` (in repo) | 2026-12-10 | `burst/supervisor.py:441-449` | tool/API, within 60d |
| 11 | Post-land re-verify, `verify_landed` (in repo) | 2026-12-10 | `superleader/landing_verify.py:629` | tool/API, within 60d |
| 12 | Study freshness thresholds (in repo) | 2026-12-10 | `tools/study_freshness_check.py` | tool/API, within 60d |

## Findings

1. **The kit checks the ship's tree and never the result's tree.** C1 vs A1-A3
   (measured above): a READY naming the wrong sha is held
   (`land_gate.py:140-143`), while a result naming no tree — or a foreign one —
   is accepted as a pass (`landing_decide.py:440-486`). The one rule that would
   decide freshness for results is the rule already applied to ships.
2. **A quoted result has no tree binding anywhere in the note vocabulary.**
   `ready_note.parse` fills `sha` only for READY (`superleader/ready_note.py:111`
   and B1/B2), `check_note` renders no tree field
   (`superleader/verify_gate.py:192-211`, D1), and the burst `SEEN:` note is
   generated after `git rev-parse HEAD` but quotes only the output tail
   (`burst/supervisor.py:441-449`, truncated at :448). Ordering, not content,
   is what carries freshness today.
3. **Result content is never read for currency.** The landing decision's
   `_passed`/`_failing` read pass/fail only
   (`superleader/landing_decide.py:440-538`); `_extract_test_result:419-437`
   accepts ten aliases plus any string containing "pass"/"fail", with no sha
   and no age field anywhere in the accepted shapes. A result supplied from an
   older run of the same tree is indistinguishable from a fresh one.
4. **Ordering is not currency.** A FIX after a CHECK invalidates the check
   (`superleader/verify_gate.py:5-9`) — that works when the tree moved *and was
   noticed*. A result re-quoted across an edit that nobody FIXed stays valid
   forever. The kit's invalidation rule keys off notes, not off the tree.
5. **The only backstop is post-hoc and destructive.**
   `landing_verify.verify_landed:629` re-runs the suite on main *after* the
   land and rolls the merge back on failure. So a stale result is caught, but
   the price is a rollback round (a FIX plus a re-land) rather than a refusal.
   Rounds are the unit the fleet already prices (round economics, prior
   study), which is why moving the catch before the land is worth building.
6. **The fleet already made the freshness choice in one place.** The burst seat
   runs the suite with `-p no:cacheprovider` (`burst/supervisor.py:441`) —
   the same choice pytest's own how-to recommends for CI ("isolation and
   correctness is more important than speed", source 2). The clean run's own
   result is then transported as unbound text (finding 2). The gap is the
   transport, not the run.
7. **The external method agrees that a single run is not a verdict about a
   tree.** Flaky tests "produce inconsistent outcomes without code changes"
   (source 4), and mutation-induced flakiness shows outcomes are not
   deterministic even against a fixed tree (source 5). So "a result was quoted"
   is never the same claim as "this tree passes"; binding a result to the tree
   it measured, and re-establishing it when the tree moves, is the cheapest
   honest substitute.
8. **Cache-key correctness is the shape to copy, and its failure mode too.**
   Gradle's build cache reuses a stored result only when the key covers the
   inputs, and warns that missing inputs cause "incorrect cache hits, where
   different results are treated as identical because the same cache key is
   used by both executions" (source 3). A result note without a tree field is
   exactly a cache key with a missing input.
9. **Honest negatives (recorded so they are not re-discovered).** (a) The
   asymmetry above is proven from code paths, not from a counted incident
   history; no board database exists in this clone. (b) Nothing here prices the
   160-char `SEEN:` truncation, owned by the suite-drift study. (c) The
   predicted saving is rework rounds avoided before the land, not correctness
   gained from zero — the post-land re-verify already lands the correctness.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring:
**C1** replay/stale catches (does it refuse a result measured on another tree?) ·
**C2** false-positive safety (5 = a fresh result quoted at the head is never
refused) · **C3** build cost (5 = extend named modules, stdlib only, no new
tool) · **C4** grounds covered (supplied result, SEEN note, CHECK note) ·
**C5** red-green testability in this repository's `tests/` suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Bind each quoted result to the tree it measured** — a result note (`SEEN:`/`CHECK`) carries the head sha it measured; the gate refuses a quoted result whose measured sha is neither the head nor a prefix of it, reusing `_prefix_ok` and the READY-sha rule. Unbound result = provenance unknown, never assumed fresh. | 4 | 5 | 5 | 3 | 5 | **22** |
| 2 | B. **Re-run parity at the decision site** — `landing_decide` re-runs the suite on the head and compares the fresh counts with the quoted result, refusing on mismatch and naming both numbers | 5 | 4 | 3 | 4 | 4 | **20** |
| 3 | C. **Result ledger keyed by tree state** — store each claimed result keyed by head sha plus a suite-inventory digest, reusable only on an exact key match (the build-cache-key shape of source 3) | 5 | 5 | 2 | 3 | 3 | **18** |
| 4 | E. Status quo — post-land re-run only (`landing_verify.py:629`), a rollback as the catcher | 1 | 5 | 5 | 1 | 5 | **17** |
| 5 | D. Age clock on a quoted result — refuse a result older than T minutes | 2 | 2 | 4 | 2 | 3 | **13** |

**Winner: Option A, executed first, then B; the sequence is A -> B.**
A removes the largest ground at the lowest cost: the parser already carries a
sha for one note kind (`ready_note.py:48-65,111`), the comparison already
exists (`_prefix_ok:84-91` + `land_gate.py:140-143`), and the change is pure
set/prefix comparison with no new tool. A is also the prerequisite for B and C:
without a measured sha in the note there is nothing to compare a fresh re-run
against (B) and nothing to key a ledger on (C). Expected effect: a result
measured on another tree, or quoting no tree at all, is refused *before* the
read instead of costing a rollback round *after* the land.

**Why the losers lose.** B is the strongest detector but re-runs the whole
suite per decision; the re-run half already exists
(`landing_decide.py:540-548,778-781` and `landing_verify.py:629`), so B's
marginal value is precisely the comparison A enables, which is why it is second
and not first. C buys hub-side reuse protection that no current caller needs
(a caller does not re-use results across trees today) at twice the build cost.
E is today's behaviour and prices each stale result at a rollback round. D is
rejected on two grounds: an age limit is a cap invented by this study rather
than by an owner's word (exam class 11), and it does not prove the result
measured this tree — it refuses an old-but-correct result and accepts a
freshly-quoted stale one; the sl_measures freshness study already rejected an
age clock as a freshness proxy for the same reason.

### Winner catch spec (for the follow-up builder)

- A result note (`SEEN:` or `CHECK exit=0`) carries the head sha it measured, in
  the same 7-hex-or-longer form `ready()` already enforces
  (`superleader/ready_note.py:48-65`).
- At the decision point the quoted result's measured sha is compared with the
  head being judged, prefix match allowed (`_prefix_ok:84-91`); a mismatch
  holds with both shas named, in the same shape as the READY mismatch already
  produces (`land_gate.py:140-143`).
- A result note with no measured sha is reported as provenance unknown — never
  silently read as fresh, never silently read as stale (flag, never a guessed
  verdict; the sl_measures shape, source row 3 of that study).
- Verdicts only move for tree provenance; an out-of-tree result must never
  change whether an in-tree result lands or closes (criterion C2 pinned by a
  test).
- Parser behaviour on hostile input (bytes, unicode, missing field, truncated
  note) stays fail-closed: the run is held, nothing raises — the trust boundary
  this kit already applies at `land_gate.py:94-108` and
  `verify_gate.py:68-84`.

### Execution steps (A -> B, winner first)

1. **Red first (A):** a test that a `SEEN:`/`CHECK` note's parsed record
   carries the measured sha, and that a quoted result whose measured sha is not
   the head is refused naming both shas, while the same result quoted at the
   head still lands. Watch it fail on current wiring (B1/D1 prove there is no
   field and no comparison today).
2. Wire A: extend `ready_note.parse` to fill the measured tree for result
   notes, and add the comparison at the existing READY-sha site in
   `land_gate.py` (and the verify-gate site for `CHECK` notes) — reuse
   `_prefix_ok`, no new module.
3. **B:** at `landing_decide.py:775-793`, when a quoted result disagrees with a
   fresh re-run on the head, refuse naming both counts; keep the supplied
   result accepted when it matches.
4. **C (only when a hub-side re-use path appears):** key the ledger on head sha
   plus a suite-inventory digest, exact match only.
5. **Verify:** the named test file green in sequence, then
   `python3 -m pytest -q` green (baseline on this branch: 4203 passed, 4
   skipped, 206 xfailed).

## Measurable check

Recipe targets (what the follow-up builder must hit; each is a number, not an
adjective):

- **Replay acceptance = 0.** A quoted result whose measured sha is not the head
  is refused 100% of the time and refuses with both shas named. Today it is
  accepted 100% of the time (A1-A3, measured).
- **False positives = 0.** A result quoted at the head sha still lands and
  still closes; C2's pin test.
- **Unbound rate = 0.** After A, every result note carries a tree; an unbound
  note is reported as provenance unknown, never assumed fresh.
- **Rounds avoided (the gain this study claims).** Each stale result caught
  before the decision is one rollback round avoided — a FIX plus a re-land —
  priced against the already-landed round-economics baseline rather than
  against a new estimate.
- **File checks (this row).** `test -s studies/git19-verify-results-refresh-1210b.md`
  and `grep -c "202" studies/git19-verify-results-refresh-1210b.md` exit 0;
  `python3 tools/study_freshness_check.py studies/git19-verify-results-refresh-1210b.md`
  exits 0 with no STALE line against the 2026-12-10 reference date; the full
  suite still reports 4203 passed, 4 skipped, 206 xfailed.

## Row note and first executable step for the follow-up builder row

Prior work reused: `land_gate._prefix_ok` and the READY-sha rule, the
`ready_note` vocabulary, the `check_note` format, the landing-decision result
extraction, the post-land re-verify, and the burst `SEEN:` posting site. Gap
researched externally: a result must be bound to the tree it measured, a
cache key must cover its inputs or it produces incorrect hits, and a single run
is not a verdict about a tree. Nothing new is built here: this row changes one
markdown file.

- **File:** `tests/test_result_refresh_binding.py` (new; red tests for step 1),
  then the parser and gate wiring it drives in `superleader/ready_note.py`,
  `superleader/land_gate.py` and `superleader/verify_gate.py`.
- **Check:** `python3 -m pytest tests/test_result_refresh_binding.py -q` — must
  fail before step 2 and pass after; full gate `python3 -m pytest -q`.

## Check

`test -s studies/git19-verify-results-refresh-1210b.md && grep -c "202" studies/git19-verify-results-refresh-1210b.md`

## Row handoff

READY `burst/t_261210211914d576d3` `fa373f2` — the content commit of this study
on this row's branch; the supervisor posts the row note with the landing sha.