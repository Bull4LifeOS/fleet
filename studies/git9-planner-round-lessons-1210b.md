# Lessons from planner rounds: what 15 rounds of briefs that never became rows teach

Slug: `git9-planner-round-lessons-1210b` · Date: 2026-12-10 · Seat: git9 · Row: `t_261210211911d40de0`

FILES: studies/git9-planner-round-lessons-1210b.md (new)

## STUDY note (5 parts, written before the first edit, per FIRST-GO)

- **ASKS:** What do the 15 planner rounds teach about how many planned
  briefs become board rows, where the yield is lost, and which single
  builder-executable change recovers the most planner rounds per unit of
  cost — with a measurable check runnable on the next round.
- **BEST:** Reuse. `superleader/brief_lint.py` already validates a brief
  and already has the file-existence checks (linted with `repo_root`);
  `docs/MASTER_GOAL.md` already states the four feeder drop rules;
  `docs/howto/briefs.md` already documents the `repo_root` call;
  `superleader/files_disjoint.py` already parses FILES. Gap: the shipped
  call site passes no `repo_root`, so the existence rules never fire.
- **DATA:** All 23 feed commits on this lineage, 408 offered briefs, re-linted
  with the linter shipped in that feed's own parent tree.
- **PLAN:** Write this file only; change no code, no docs, no tests.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `test -s studies/git9-planner-round-lessons-1210b.md && grep -c "202"`
  passes; >=5 dated sources under `## Sources`; ranked recipe with >=3
  scored options and a named winner; winner check passes; full suite green;
  only this file changed.

## Question

Fifteen planner rounds wrote `docs/next_rows/` briefs. Of every brief
offered to the feeder, some became rows and some were dropped. Which
single pre-READY gate recovers the most planner rounds per build cost, and
what is the check that decides it?

## Prior work read (read this run, in this clone)

1. **Lander FIX taxonomy** — row `t_261210141929157b66`, seat git7, commit
   `b7c9315` lineage, 2026-12-10, `studies/lander-fix-taxonomy-1210.md`.
   Five send-back grounds G1-G5, ranked G1 > G2 > G3 > G4 = G5. This study
   reuses the ground vocabulary for the planner rounds that drew FIXes, not
   the taxonomy itself.
2. **Lander census** — row `t_2612101011150748cd`, commit `61e5190`,
   2026-12-10, `tests/test_lander_census.py`. 182 examined branches, 43
   named send-backs, 139 no-send-back-evidence. Used for the same ground
   vocabulary and its prevalence caveat.
3. **Reference-file conflicts with main** — row `t_2612101501517316d3`,
   seat git20, 2026-12-10T15:16:59Z,
   `studies/reference-conflicts-1210.md`. The P1-P5 pattern set (marker
   already landed, same checklist line twice, same-numbered add/add,
   already-landed empty diff, strict-xfail pin wait) and its merge-tree
   method. This study extends that method from builder rows to planner rows.
4. **C12 brief-lint rule** — row `t_261210205348d9924a`, seat git1, commit
   `a1581f2`, 2026-12-10, `skills/superleader/references/cost-routing.md`.
   The landed example of a brief-lint rule gaining its rule and checklist
   line — the precedent for wiring a gate into a doc rather than a new tool.
5. **`superleader/brief_lint.py`** (read 2026-12-10, HEAD). `lint()`
   at :152, the `repo_root` branch at :211-240, `main()` calling
   `lint(text)` with no root at :290.
6. **`superleader/cli.py:75`** — `problems = brief_lint.lint(text)`, no root.
7. **`skills/superleader/scripts/superleader/__main__.py:34`** — same call,
   no root.
8. **`docs/MASTER_GOAL.md:44-49`** — the four feeder rules, and the planner
   brief format at :39-42.
9. **`docs/howto/briefs.md:40-51`** — documents both existence checks and
   the `repo_root="."` call, while the command it prints at :47 passes no root.
10. **Verifying Coordination in Parallel Coding Agents (NP-Bench)**,
    2026-10-05, arXiv 2610.07261 — disjoint scopes up front, conflicts 13
    to 0, clean integration 1/9 to 9/9. Confirms the method direction.
11. **Claim Plane** (arXiv 2608.00947, 2026-08-02) — pre-write admission
    raised integration success 65.6% to 96.7% but serialized 96.7% of
    executions; the negative result is why option D below ranks last.

## Method

Three runs, all rerunnable from this clone (git 2.56.1, HEAD `e0ac47d`):

1. **Feed census.** `git log --all --date=short --pretty="%h|%ad|%s"`, take
   every `Feed: N planned briefs filed as board rows, M dropped` commit
   (23 found, 2026-12-06 to 2026-12-10), and each brief it removed from
   `docs/next_rows/`. A brief exists on this lineage only if a planner
   commit wrote it and a feed commit removed it: verified 0 non-Feed
   deletions of `docs/next_rows/*.md`. So offered = 408 distinct brief
   file removals over 317 distinct slugs.
2. **As-the-feeder-saw lint.** For each feed commit, `superleader/brief_lint.py`
   and the full file list were read from that commit's own parent, so a
   brief is judged against the tree that shipped when it was offered — no
   hindsight. Linting the same 408 briefs against today's tree instead
   yields 397 problems in 244 briefs; that is hindsight about the tree, not
   evidence about the round, so it is reported here once and excluded from
   every tally below.
3. **Yield and re-offer.** Filed/dropped summed per day; a slug counted
   "re-offered" when it appears in more than one feed commit.

## Board evidence (measured 2026-12-10; git-derived, nothing invented)

### Yield by day (23 feed commits, 408 offered briefs)

| Date | Offered | Filed | Dropped | Drop rate |
|---|---:|---:|---:|---:|
| 2026-12-06 | 75 | 68 | 7 | 9.3% |
| 2026-12-07 | 5 | 3 | 2 | 40.0% |
| 2026-12-08 | 10 | 10 | 0 | 0.0% |
| 2026-12-09 | 290 | 135 | 155 | 53.4% |
| 2026-12-10 | 28 | 22 | 6 | 21.4% |
| **total** | **408** | **238** | **170** | **41.7%** |

Two structural facts stand above the daily noise. First, 2026-12-09 alone
offered 290 of the 408 briefs (71.1%) and dropped 155 of the 170 (91.2%)
— one day of bulk planning set the whole lineage's yield. Second, the drop
rate on that day is the highest, so yield is a property of the round's
shape, not of the feeder's strictness across days.

### Lint as the feeder saw it (in-tree linter, in-tree root)

| Measure | Count |
|---|---:|
| Briefs offered | 408 |
| Briefs with >=1 lint problem | 12 (2.9%) |
| Lint problems reported | 13, every one `claims new but exists` |
| Briefs with any other problem kind | 0 |

The 12, all on 2026-12-09: `B-shell-adapter.md` (claims
`superleader/shell_adapter.py` new; it existed), `G-notice-doc.md`
(`docs/howto/notify.md`), and ten H-area edge-test briefs claiming
`tests/test_clean_edge.py`, `tests/test_fleet_aging_edge.py`,
`tests/test_land_gate_edge.py`, `tests/test_landing_bisect_edge.py`,
`tests/test_meter_edge.py`, `tests/test_setup_check_edge.py`,
`tests/test_verify_gate_edge.py`, `tests/test_worktree_changes_edge.py`,
`tests/test_worktree_status_edge.py`, `tests/test_github_board_edge.py`.

**The drop reason is almost never a brief-shape problem.** Only 12 of the
408 offered briefs (2.9%) carried any lint problem at all, and every one of
them was offered on 2026-12-09 inside feeds that also dropped other briefs.
Since the feeder's rule 1 (`docs/MASTER_GOAL.md:46`) drops a brief that
fails lint, those 12 are expected among the 170 drops — at most 7.1% of the
drops are explained by brief shape. The remaining drops come from the
feeder's other three rules (FILES disjointness, standard library / no
network, builds on what exists), whose reasons are not recorded anywhere in
git. That is the first finding in one number: the dominant loss is
invisible, not mis-shaped.

### FILES-entry shape (657 entries parsed across the 408 briefs)

| Measure | Count |
|---|---:|
| FILES entries parsed | 657 |
| marked `(new)` | 460 |
| unmarked (an existing path) | 79 |
| whose path already existed in the offered tree | 92 |
| of those, a `superleader/*.py` module | 50 |
| of those, a `tests/` file | 17 |
| `(new)`-marked but already existing | 13 |
| entries naming `superleader/cli.py` | 7 |

14.0% of FILES entries (92/657) name a path that already existed when the
brief was offered. Under `docs/MASTER_GOAL.md:47` ("One row = one new
module plus its test, or tests only, or one doc") those are the entries a
disjointness rule would catch; 7 of them name `superleader/cli.py`, the
one file rule 2 reserves to a single `CLI:`-titled row.

### Re-offers (the same slug offered again)

| Measure | Count |
|---|---:|
| Distinct slugs offered | 317 |
| Slugs offered more than once | 53 (16.7% of slugs) |
| Feed-commit appearances beyond the first | 91 of 408 offers (22.3%) |

Worst slugs: `B-shell-adapter.md` at 6 offers; five slugs at 5 offers
(`A-hosted-create-row.md`, `A-sqlite-exclusive-claim.md`,
`B-agent-adapter-runner.md`, `B-agent-run-row.md` and one further board-factory
slug); then `A-cli-board-check.md`, `B-agent-registry-shell.md`,
`G-notice-file-edge.md`, `E-c6-finish-line-endpoint.md`,
`I-s03-unready-brief.md` and `I-s07-repeated-fault-check.md` at 4, 4, 4, 4, 4
and 4 respectively.

Round 15 (2026-12-10T14:17-16:05 -05:00, five seats) is the clean example:
its six briefs are `A-c12-free-label-not-proof.md` (2nd offer),
`E-c6-finish-line-endpoint.md` (4th), `F-c13-one-source-for-shown-facts.md` (3rd),
`G-c14-held-breakthrough-count.md` (2nd), `I-s03-unready-brief.md` (4th) and
`I-s07-repeated-fault-check.md` (4th). **Zero of the six was a first offer.**
The round spent five whole seats re-planning slugs that earlier rounds had
already offered and that the feeder had already ruled on.

### Planner-round history (66 SL-PLAN commits)

| Round | Seats | Briefs per seat |
|---|---:|---:|
| 1-2 (2026-12-06, per-area seats) | 14 | five briefs each |
| 3-10 (2026-12-06 to 2026-12-09) | 3 per round | "the next 8 rows" |
| 11-15 (2026-12-09 to 2026-12-10) | 5 per round | "the next 20 rows" |
| 12R (2026-12-10) | 3 reset commits | after lander FIXes |

Round 12R is the direct cost evidence: `t_261210104208e18ebd` wrote zero
planner files and stood down after its original landed,
`t_261210104208406b0f` re-planned one C14 brief after a round-2 FIX named
the wrong area file, `t_2612101042083286e8` re-planned two briefs after a
FIX over the diff base. Three planner turns spent repairing planner turns.

### The FIXed test files and the planner-side FIX grounds (measured on this HEAD)

| Measure | Count |
|---|---:|
| Test files mentioning `burst_lander` | 41 |
| whose text cites a `burst_lander` FIX round | 28 |
| of those naming a files-outside-FILES ground (G1) | 27 (96.4%) |
| of those carrying a generic `NNNN passed` line | 16 |
| of those mentioning `CHECK exit=0` | 1 |

Planner rows sit inside that population. Two of the three round-12R resets
name G1-shaped grounds verbatim in their subjects ("in-FILES G file, not the
flagged H file"; "real diff vs origin/main"). So the same ground tops both
populations: 19 of 43 named census send-backs (44.2%) among examined
branches, and 2 of the 3 planner-side resets seen in this clone, with 27 of
28 FIXed test files naming it too.

## Findings

1. **The yield is 58.3% and its shape is a round-shape problem.**
   238 of 408 offered briefs became rows. The loss is not spread: one day
   (2026-12-09) offered 71.1% of all briefs and dropped 91.2% of all
   drops. A round that plans 20 rows per seat into a feeder that keeps
   about half loses its second half silently.
2. **Drop reasons are not recorded, so the loss cannot be managed.**
   At most 12 of the 170 drops (7.1%) are attributable to brief shape; the
   rest have no recorded reason at all, and the only trace of any drop is
   the count in the feeder's commit subject. Any recipe that does not first
   make the reason visible is guessing.
3. **Re-offering is the largest measured, fixable waste.**
   22.3% of offers re-offered a slug. Round 15 offered zero first-offer
   briefs. A re-offered slug is a planner seat re-deciding what an earlier
   seat already decided, with no statement of what changed.
4. **The one broken check is a two-line fix, and it is already written.**
   `docs/MASTER_GOAL.md:46` and `docs/howto/briefs.md:49-51` both specify
   `lint(text, repo_root=".")`, and `brief_lint.lint` implements it
   (:211-240). All three shipped call sites pass no root:
   `superleader/cli.py:75`, `superleader/brief_lint.py:290`, and
   `skills/superleader/scripts/superleader/__main__.py:34`. Live check this
   run: `python3 -m superleader lint` on a brief claiming an existing
   module printed only `empty: OPEN` and exited 1 — the existence problem
   never appeared, while `brief_lint.lint(text, repo_root=".")` on the same
   text printed `claims new but exists: superleader/board_backend.py`.
   The rule is real, documented, implemented and unreachable.
5. **The planner's own exposure is G1.** Two of the three round-12R resets
   name G1-shaped grounds, 27 of the 28 FIXed test files name the same
   ground, and the census's top ground is G1 (19 of 43 named send-backs,
   44.2%). A planner row that writes files outside its FILES loses the same
   round a builder row loses, one level earlier.
6. **One row = one file is the rule the bulk rounds broke.** 14.0% of
   FILES entries name an existing path, and 7 name `superleader/cli.py`,
   which `docs/MASTER_GOAL.md:48` reserves to one `CLI:`-titled row at a
   time. The rule exists in the doc and is enforced nowhere before the
   feeder makes its silent decision.
7. **Honest negatives.** (a) No board database is in this clone
   (`.superleader/` is gitignored), so no live-row tally and no feeder
   reason strings are claimed; every number above is git-derived and the
   per-brief filed/dropped split comes only from feed commit subjects.
   (b) The 12 lint problems are counted against the tree at offer time;
   against today's tree 397 more would fire, which is hindsight and is
   excluded. (c) The re-offer count measures offers, not wasted seats: a
   re-offer that adds a real clause is not waste, and nothing in git
   records the delta a re-offer carried. (d) External sources are
   benchmark-level evidence about other fleets, not measurements of this
   one.

## Sources

Age classes per the study freshness rules (tool/model/API > 60 d is stale,
method > 2 y is stale; reference date 2026-12-10).

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This study's feed census: 23 feed commits, 408 briefs, in-tree lint rerun | 2026-12-10 | `git log --all -- docs/next_rows`; run 2026-12-10 | Tool, within 60d |
| 2 | `superleader/brief_lint.py` (exists checks at :211-240, `main()` at :290) | 2026-12-08 | commit `298aad1` | Tool, within 60d |
| 3 | `superleader/cli.py:75` — lint call without `repo_root` | 2026-12-06 | commit `7598878` | Tool, within 60d |
| 4 | `skills/superleader/scripts/superleader/__main__.py:34` — same | 2026-12-08 | commit `6951e6a` | Tool, within 60d |
| 5 | `docs/MASTER_GOAL.md:44-49` — feeder rules and planner brief format | 2026-12-09 | commit `86d806e` | Method, within 2y |
| 6 | `docs/howto/briefs.md:40-51` — documents the `repo_root` call | 2026-12-06 | commit `c4f5d6c` | Method, within 2y |
| 7 | `docs/next_rows/README.md` — feeder reads and removes each brief | 2026-12-06 | commit `3bd7737` | Method, within 2y |
| 8 | Landed lander census (182 examined, 43 named send-backs) | 2026-12-10 | commit `61e5190`, `tests/test_lander_census.py` | Method, within 2y |
| 9 | Reference-conflicts study (P1-P5, merge-tree method, 2026-12-10T15:16:59Z) | 2026-12-10 | `studies/reference-conflicts-1210.md` | Method, within 2y |
| 10 | Verifying Coordination in Parallel Coding Agents: NP-Bench (declared scopes; conflicts 13 to 0; clean integration 1/9 to 9/9; the planner is proactive, not reactive) | 2026-10-05 | https://arxiv.org/abs/2610.07261 | Method, within 2y |
| 11 | Claim Plane: pre-write admission over versioned change intents (integration 65.6% to 96.7%; but static admission serialized 96.7% of executions — reliability bought by collapsing toward serial) | 2026-08-02 | https://arxiv.org/abs/2608.00947 | Method, within 2y |
| 12 | CompCert4Lean: one expert directing parallel agents; 88.8% of 1,071 human interactions were workflow and coordination, only 3 technical | 2026-11-16 | https://arxiv.org/abs/2611.21084 | Method, within 2y |
| 13 | Passes Alone, Fails Together (semantic-coordination benchmark; a message describing the completed concurrent change recovered 82% of runs) | 2026-09-21 | https://arxiv.org/abs/2609.25396 | Method, within 2y |
| 14 | AI Agent Pull Requests on GitHub (cross-agent textual conflict 41.7% vs intra-agent 19.8%; ~42% of conflicts structural) | 2026-07-06 | https://arxiv.org/abs/2607.04697 | Method, within 2y |
| 15 | Choosing the Right Git Workflow (trunk-based favours fast, small, experienced teams) | 2025-07-11 | https://arxiv.org/abs/2507.08943 | Method, within 2y |

In-threshold dated sources: 15 (rows 1-15).

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** planner rounds recovered (re-offers + silent drops made visible) ·
**C2** false-positive safety (5 = a valid brief never blocked) ·
**C3** build cost (5 = change only shipped lines already in tree) ·
**C4** grounds covered ·
**C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Wire the existing existence checks into the shipped door: pass `repo_root` to `brief_lint.lint` at all three call sites (`superleader/cli.py:75`, `superleader/brief_lint.py:290`, `skills/.../__main__.py:34`), then a planner-side pre-READY `lint(text, repo_root=".")` self-check on every brief it writes** | 4 | 5 | 5 | 3 | 5 | **22** |
| 2 | C. Record the feeder's per-brief drop reason (the feeder's count already exists in its commit subject; carry the reason string into the board note on the row) | 5 | 5 | 3 | 5 | 3 | **21** |
| 3 | B. Re-offer gate: a planner round refuses (in its own brief text) to re-offer a slug unless it states the delta from the last offer; the gate is the round's DONE WHEN, enforced by a `git log -- docs/next_rows/<slug>` count | 4 | 5 | 5 | 2 | 4 | **20** |
| 4 | D. Pre-READY FILES-disjointness gate: `files_of(brief)` vs the open rows' FILES, refusing a brief that names an existing path or `superleader/cli.py` without a `CLI:` title | 4 | 3 | 4 | 4 | 4 | 19 |
| 5 | E. Fix the round size first: plan fewer briefs per seat (20 to 8, the round-10 shape) | 3 | 2 | 5 | 1 | 2 | 17 |

**Winner: Option A, then C, then B.** A is the smallest change that is
already fully specified and already live in every doc: the rule is in
`docs/MASTER_GOAL.md:46`, the call shape is in `docs/howto/briefs.md:51`,
the implementation is at `brief_lint.py:211-240`, and the only gap is three
call sites that drop the argument. It turns the 12 measured `(new)`-but-existing
problems into a red failure before READY instead of a silent feed-time drop,
and it costs two lines per site with no new tool. It cannot block a valid
brief (C2 = 5): the check only fires when a brief claims `(new)` for a path
that exists, which is the definition of a false claim. C ranks second on
C1 because 158 of the 170 drops are invisible today and no recipe can manage an
unrecorded reason; it is a feeder-side change this row cannot make, so it is
filed as the planner-visible half (record the reason on the row, then let a
later round re-plan from it). B is third: it needs a decision from the
planner seat, not code, and its value depends on the planner writing the
delta honestly. D is rejected as the *first* step because
`files_of`-style disjointness against live rows needs the board DB, which
this clone does not carry, so a red test cannot be written green here
without inventing the ground. E is rejected because it treats the symptom
(20 briefs per seat) and not the cause (no recorded drop reason), and a
round-size cut with no reason recorded would just re-plan the same
briefs in two rounds — the round-12R pattern.

External evidence agrees on direction only: source 10's disjoint-scope
planner cut conflicts 13 to 0 and lifted clean integration 1/9 to 9/9 by
deciding scope up front rather than reacting after the edit; source 11's
negative result warns that an over-strict admission gate buys reliability by
serializing the fleet (static admission serialized 96.7% of executions),
which is why this recipe's gate fires only on a false claim and never on a
brief's size or topic; source 12's coordination-over-technical ratio (88.8%
of 1,071 interactions) is the external shape of finding 3 — the round's cost
is coordination, not coding.

### Winner catch spec (for the follow-up builder row)

- **A:** pass `repo_root` at the three lint call sites so the shipped door
  reports `claims new but exists: <path>` and
  `claims no <name> module exists` for the two INTENT/OPEN phrasings. Then
  a brief whose FILES marks an existing path `(new)` fails lint instead of
  reaching the feeder: on this lineage that is 12 of 408 offered briefs
  made red before READY.
- **C:** carry the feeder's per-brief reason onto the row's note, so a
  dropped slug is never re-offered blind.
- **B:** a re-offered slug states its delta in the round's brief; zero
  first offers in a round is itself a failing signal (round 15, this study).

### Execution steps (red first)

1. **Red first (A):** a test that a brief whose FILES marks an existing
   path `(new)` produces a problem from the shipped door — currently it does
   not (live this run: `python3 -m superleader lint` printed only
   `empty: OPEN`). Watch it fail.
2. **Wire A:** `repo_root="."` at `superleader/cli.py:75`,
   `superleader/brief_lint.py:290`, and
   `skills/superleader/scripts/superleader/__main__.py:34`; the test goes
   green. No new module, no new tool.
3. **C (feeder-visible half):** state on the planner row that a re-offered
   slug carries its delta; the reason string is recorded on the row note.
4. **B:** add to the planner brief template that a round must contain at
   least one first-offer slug, else it says so and why (round 15 offered
   none).
5. **Verify:** the named test file green in sequence, then
   `python3 -m pytest -q` green; re-run the feed census on the next wave and
   record the new yield and the new re-offer count.

## Row note and first executable step

- **File:** `tests/test_brief_lint_repo_root.py` (new; red test for step 1),
  then the three call-site edits it drives.
- **Check:** `python3 -m pytest tests/test_brief_lint_repo_root.py -q` —
  must fail before step 2 and pass after; full gate `python3 -m pytest -q`.

## Check

`test -s studies/git9-planner-round-lessons-1210b.md && grep -c "202" studies/git9-planner-round-lessons-1210b.md`
and `python3 tools/study_freshness_check.py studies/git9-planner-round-lessons-1210b.md`
(0 stale sources, reference date 2026-12-10).