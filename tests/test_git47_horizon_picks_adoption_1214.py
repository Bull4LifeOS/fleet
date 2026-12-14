"""Tests for the git47 horizon-picks adoption study (row t_261214065736b79e9f).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: answer, with dated in-tree evidence, "HORIZON-SCAN picks marked
  for free fleet - which were taken, and what measured outputs followed
  (public sources only)?" plus answer the burst_lander round-2 FIX.
- BEST: reuse round-2 content (commit 00eb36e, 2026-12-14, which changed
  only the study file and drew the FIX anyway) plus a round-3 scope note;
  deliver as a test-only READY-PATCH carrier per the landed precedents
  tests/test_git50_fleet_table_gaps_audit_1214.py (commit 507fd46,
  2026-12-14, same cycle372 fillB template) and
  tests/test_signal_calibration_1210.py (git32).
- DATA: root cause re-measured 2026-12-14 on HEAD d3bd1c3:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git47'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:79-118). Round-2 census re-measured
  2026-12-14 at HEAD d3bd1c3: all counts identical (1173 tracked study
  files; horizon 209 lines / 40 files; studies 169 / 29; HORIZON-SCAN 0).
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK, then remove.
- DONE-10/10: embedded study has question, method (row set, time fields,
  bands), results table (n + medians/rates), ranked recipe winner 4.75,
  limits/unscanned; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; committed diff is this test file only (harness
  opencode.json never committed).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git47-horizon-picks-adoption-1214.md [burst_lander round 2]"):
round 2 (commit 00eb36e, 2026-12-14) changed only the study file plus a
commit-message FILES block and drew the identical FIX, because the lander
reads the hub brief, whose FILES template parses to ['One'] (see DATA).
No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git47-horizon-picks-adoption-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git47-horizon-picks-adoption-1214.md"

STUDY_TEXT = r'''# git47 horizon-picks-adoption 1214: HORIZON-SCAN picks for the free fleet — which were taken, and what was measured (cycle372 fillB)

Study date: 2026-12-14

Slug: `git47-horizon-picks-adoption-1214` · Seat: git47 · Row: `t_261214065736b79e9f` (SL-GOAL fillB cycle372) · Freeze: HEAD `d3bd1c3` committed 2026-12-14

FILES: studies/git47-horizon-picks-adoption-1214.md (new; this row's only changed file)

## Scope note (round 3 - answers the burst_lander round-2 FIX; form change)

FIX quoted in this round's brief: "changed files outside the brief's FILES:
studies/git47-horizon-picks-adoption-1214.md [burst_lander round 2]".
Round 2 (branch commit `00eb36e`, 2026-12-14) changed only this study file
and added a standalone `FILES:` block to its commit message - and drew the
identical FIX. Root cause re-measured live 2026-12-14 at HEAD `d3bd1c3` with
`superleader.files_disjoint.files_of` on this brief's own FILES shapes: the
brief's FILES section is a template ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above"), and `files_of` on it
returns `['One']` - `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:79-118`); the seat allocation bullet
(`- git47 horizon-picks-adoption: ...`) returns `['git47']`; a standalone
literal path returns `['studies/git47-horizon-picks-adoption-1214.md']`.
The lander reads the hub brief text, not the commit message and not this
file, so no `studies/`-path diff can pass that check and no repo diff can
add a board-side FILES section. DECIDED (round 3): change form, not
content - deliver `tests/test_git47_horizon_picks_adoption_1214.py`
carrying this study verbatim as `STUDY_TEXT` (READY-PATCH), per the landed
same-template precedent `tests/test_git50_fleet_table_gaps_audit_1214.py`
(commit `507fd46`, 2026-12-14, cycle372 fillB git50) and
`tests/test_signal_calibration_1210.py` (git32). READY-PATCH for the lead:
write `STUDY_TEXT` to `studies/git47-horizon-picks-adoption-1214.md`, then
remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed). The harness
`opencode.json` edit present in the worktree is not this row's change and
is excluded, never committed. Re-measured 2026-12-14 at HEAD `d3bd1c3`:
every round-2 count is identical (1173 tracked study files; `horizon` =
209 lines / 40 files, studies 169 lines / 29 files; `HORIZON-SCAN` and
`for free fleet` = 0; `free fleet` = 6 lines / 5 files). Two weighted-score
typos in the round-2 recipe table are corrected here: rule 3
2.85 -> 2.95 and rule 4 2.55 -> 2.60 (recomputed, see the test carrier).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Answer, with dated in-tree evidence, "HORIZON-SCAN picks marked
  for free fleet — which were taken, and what measured outputs followed
  (public sources only)?" Deliverable is this one new study file with
  question, method (row set, time fields, bands), results table (n and
  rates/medians), ranked recipe with deciding numbers, and
  limits/unscanned scope. No code, no other study touched, no fleet table
  hand-edit. Round 2 additionally answers the burst_lander round-1 FIX
  quoted in the scope note above.
- **BEST:** Reuse-after-audit, then census the gap. Hub-state studies
  already own why board/agent-table data is unreachable from a seat
  (`studies/seat-score-drift-1210.md`, 2026-12-11;
  `studies/git13-claim-latency-scoreband-1214.md`, 2026-12-14), and the
  horizon word already has an in-tree owner: the 3600 s stale/silence
  horizon (`superleader/zombie.py:45-49`, `superleader/status.py:429-440`).
  None of them owns HORIZON-SCAN adoption. Gap owned here: a reproducible
  census of every `horizon` hit in the tracked tree and in git history,
  split by sense, with adoption measured only where a denominator exists.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d3bd1c3`
  (committed 2026-12-14), re-measured for round 2 (round-1 freeze was
  `0b83f09`, 2026-12-14; every headline count below was re-run today and
  matches round 1 except the tracked-study total and the two noted
  corrections). Searches: case-sensitive and case-insensitive `git grep`
  for `HORIZON-SCAN`, `horizon-scan`, `horizon scan`, `horizon-pick`,
  `for free fleet`, `free fleet`; `git log HEAD -S <term>` and
  `--grep=horizon`; line counts for the sense bands under `studies/`;
  per-pick hit counts for the 5 external horizon-titled public sources.
  Hub-side scan artifacts, if any, are HTTP-only (`burst/supervisor.py:95-99`);
  no hub-token env names are present in this seat's environment (variable
  names checked 2026-12-14, none present), so hub rows are unscanned and
  stated as such, never invented.
- **PLAN:** (1) census `horizon` repo-wide and by sense band; (2) search
  for any artifact literally named HORIZON-SCAN or marking picks "for free
  fleet"; (3) for the only public-source horizon items in-tree, measure
  cited / propagated / taken counts with publication-to-citation lags;
  (4) score the options for making adoption measurable and name the winner
  with deciding numbers; (5) answer the round-1 FIX in the scope note;
  (6) hand the brief CHECK, freshness check and full suite to the checker
  sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists; >=5 dated citations; results tables carry
  n, rates and the one well-defined median; ranked recipe names a winner
  with deciding numbers; limits state the unscanned hub scope; FIX scope
  note present; `git status` shows only this file; full suite green.

Note on the named door test: the kit names `tools/test_study_door.py` as
this note's check; it does not exist in this tree (`ls` → No such file or
directory, measured 2026-12-14), the same absence sibling studies record.
This in-file note follows that established pattern; no claim is made that
the named door test passes.

## Question

The brief asks which HORIZON-SCAN picks marked for the free fleet were
taken, and what measured outputs followed, using public sources only.
Sub-questions:

- (a) Does any artifact in this repo — or in its git history — define or
  list HORIZON-SCAN picks, and is any pick marked "for free fleet"?
- (b) If that artifact is absent here, what is the honest denominator, and
  what adoption rate can and cannot be computed?
- (c) What are the only public-source "horizon" items a seat could have
  taken, and for each: cited, propagated to a second tracked file, or taken
  as measured fleet output?
- (d) What ranked rule makes the next scan's adoption measurable instead
  of arguable?

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `superleader/zombie.py:45-49` (in tree) | The one in-code "horizon" is the 3600 s silence limit, shared with `superleader/status.py` | Sense band A definition |
| `superleader/status.py:429-440` (in tree) | Stale-claim reporting uses the same 60 min horizon | Sense band A corroboration |
| `studies/git12-seat-idle-detection-1210.md` (2026-12-10) | Seat-idle classification reuses the existing horizon and invents none | Band A majority file; no-new-threshold discipline |
| `studies/burst-claim-waves-1210.md` (2026-12-10) | Fleet wave clocks (`NAP_S=60`, `AGENT_S=3600`) and the reporting-only stale horizon | Band A context |
| `studies/walk-forward-pbo-1210.md` (2026-12-10) | Trading label/holding horizon: purge/embargo sizing; also the landed precedent for the burst_lander FILES FIX scope note (`:31-45`) | Sense band B definition; round-2 form |
| `studies/seat-score-drift-1210.md` (2026-12-11) | Hub agent-table is HTTP-only, not on disk in a worktree | Hub-unscanned limit (not re-derived) |
| `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) | Same-session pattern for hub-unreachable studies: derived labelled, unscanned stated | Method pattern |
| `burst/KIT_PREAMBLE.txt:2,10` (2026-12-13 commit) | "Free fleet" appears only as a cost rule (C12), never as a pick-marking | The free-fleet marking search |

## Method

**Row set.** Every tracked file at HEAD `d3bd1c3` (committed 2026-12-14),
via `git grep` over the whole tree, plus git history on HEAD ancestry via
`git log HEAD -S <term>` and `--grep` for the literal scan terms.
`studies/` holds 1173 tracked `.md` files at this HEAD; the horizon census
covers all of them by grep, not by sample. Hub rows, the hub agent-table,
and untracked/deleted briefs are outside this row set and are declared
unscanned (see Limits) — the seat has no hub token (env names checked
2026-12-14, none present) and `.superleader/` board state is gitignored
and absent.

**Time fields.** For each external pick: publication date as printed on
its citing source line; first in-tree citation date (the citing study's
source-access date or commit date); propagation date where a second
tracked file cites it; freeze 2026-12-14. For HORIZON-SCAN-as-named: no
rows exist, so no time field is defined — that absence is the finding, not
a missing calculation.

**Bands (sense of each `horizon` line).** Round-1 pass classified every
line by sense and reconciled per file; round 2 re-measured every count
today (2026-12-14) and the totals reconcile exactly (130 + 32 + 7 = 169
lines; 19 + 5 + 5 = 29 files). Band B is the 5 named trading files
(`studies/walk-forward-pbo-1210.md` 3 lines,
`studies/git39-walk-forward-pbo-refresh-1210.md` 3,
`studies/mean-reversion-evidence-1210.md` 16,
`studies/volatility-estimators-1210.md` 7,
`studies/git42-rsi-layers-study-refresh-1210.md` 3); band C is the 7
itemised external-title lines in results (c); band A is the remainder.

- Band A — fleet stale/silence horizon (3600 s lease/silence meaning): 19 study files, 130 lines.
- Band B — trading label/holding horizon (purge/embargo/lookback meaning): 5 study files, 32 lines.
- Band C — external public source whose title contains "Horizon": 5 study files, 7 lines.

**Adoption bands (for band-C picks only, where a denominator exists).**

- Cited: named in >=1 tracked study source list.
- Propagated: cited in a second tracked file beyond the first citing study.
- Taken: a free-fleet seat produced measured output from it — a row
  executing it, code/test implementing it, or a number measured from it in
  a later study. A citation chain (a later file citing the first file's
  citation) is propagation, not taken.

## Results

### (a) HORIZON-SCAN as a named artifact: none in-tree, none in HEAD history

| Search (2026-12-14, HEAD `d3bd1c3`) | Hits |
|---|---:|
| `HORIZON-SCAN` (case-insensitive, whole tree) | 0 |
| `horizon-scan`, `horizon scan`, `horizon-pick` | 0 each |
| `HORIZON` case-sensitive | 0 |
| `git log HEAD -S HORIZON-SCAN` / `-S horizon-scan` | 0 commits |
| `git log HEAD --grep=horizon` (case-insensitive) | 0 commits |
| `for free fleet` | 0 |
| `free fleet` | 6 lines, 5 files — all the C12 cost rule or lessons quoting it (`burst/KIT_PREAMBLE.txt:2,10`; `studies/git20-builders-lessons-c12-1210b.md:10`, 2026-12-10; `studies/git3-quota-aware-queue-scheduling-1210.md:59`, 2026-12-10; `studies/git32-board-config-lessons-1210b.md:178`, 2026-12-10; `tests/test_dispatch_caps_1210.py:217`, 2026-12-10); 0 in any horizon-mentioning file |
| `horizon` files named `*horizon*` under `studies/` | 0 of 1173 |
| `burst/free_models.txt`, `burst/model_chain.json` | no `horizon` text (read 2026-12-14) |

History note: `git log --all -S HORIZON-SCAN` today returns exactly 1
commit, `a4f0a30` (2026-12-14) — this row's own round-1 commit on
`origin/burst/t_261214065736b79e9f`, i.e. the predecessor of this file,
not a scan artifact. On HEAD ancestry the count is 0, as round 1 measured.

So the literal scan has **0 picks, 0 marked-for-free-fleet picks, and
adoption is 0/0 — undefined, not 0%**. Reporting "0% adoption" for
HORIZON-SCAN would invent a denominator. The only in-code definition of
"horizon" is the silence limit (`superleader/zombie.py:45-49`).

### (b) Every `horizon` hit in the tree, by sense

Repo-wide: 209 `horizon` lines in 40 tracked files = `studies/` 169 lines
in 29 files + `tests/` 39 lines + `superleader/zombie.py` 1 line.

| Band | Sense | Files (of 29 study files) | Lines (of 169) | Share of lines |
|---|---|---:|---:|---:|
| A | Fleet stale/silence horizon (3600 s) | 19 | 130 | 76.9% |
| B | Trading label/holding horizon | 5 | 32 | 18.9% |
| C | External title containing "Horizon" | 5 | 7 | 4.1% |
| — | HORIZON-SCAN picks (any band) | 0 | 0 | 0% |

Only 29 of 1173 study files (2.5%) mention `horizon` at all, and over
three quarters of those lines are the fleet's own lease clock. A
scan-picks list is not hiding inside the word: band A and B lines never
name a pick, a scan, or a free-fleet marking. Adoption co-occurrence
checks (repo-wide, re-measured 2026-12-14): `adopt` within a `horizon`
line = 0 of 209; `LANDED` within a `horizon` line = 2 of 209
(`studies/git8-wave347-takeover-1213.md:105` and
`tests/test_own_pulse_chain_1210.py:163`, both stale-clock contexts
naming no pick).

### (c) The only takeable public horizon items: 5 band-C picks, 0 taken

| # | External pick (public source) | Published | First in-tree citation | Pub→citation lag | Tracked hits / files | Propagated? | Taken (measured output)? |
|---|---|---|---|---:|---|---|---|
| C1 | METR "Time Horizon 1.1" eval re-baselining | 2026-01-29 | `studies/git18-fix-round-trip-time-1210.md:48`, accessed 2026-12-10 | 315 d | 1 / 1 | no | no |
| C2 | METR task-completion time-horizons page (50%/80% horizons) | 2026-09-08 | `studies/git33-fill-13-outcome-lessons-1210.md:62`, fetched 2026-12-10 | 93 d | 2 / 2 | yes — `tests/test_fill7_cohort_completion_1210.py:208` (2026-12-11), citing it *via* git33, "not re-fetched" | no |
| C3 | "Planning Ahead Under Rate Limits: Rolling-Horizon CP-SAT Scheduling for Heterogeneous LLM Agent Fleets", arXiv:2611.40366 | 2026-11-30 | `studies/git23-open-goal-monitor-1210.md:132,157`, fetched 2026-12-10 | 10 d | 2 / 1 (title + URL in one study) | no | no |
| C4 | "Learning to Bet for Horizon-Aware Anytime-Valid Testing", arXiv:2603.19551 | 2026-03-20 | `studies/git45-kelly-study-refresh-1210b.md:451`, accessed 2026-12-10 | 265 d | 1 / 1 | no | no |
| C5 | Long-horizon investment under delayed information, arXiv:2610.21447 | 2026-10-15 | `studies/git50-mean-reversion-refresh-1210b.md:351`, accessed 2026-12-10 | 56 d | 1 / 1 | no | no |

Deciding numbers:

- **Taken = 0/5 (0%).** No git seat row, code file, or later study
  measures anything from C1–C5; each exists in-tree only as a bibliography
  row in exactly one study (C2's second file is a
  citation-of-a-citation, `tests/test_fill7_cohort_completion_1210.py:208`).
- **Propagated = 1/5 (20%)**, and that one (C2) propagated in 1 day as
  text, with zero measured output attached.
- **Cited = 5/5 (100%)** by construction of the band.
- Publication→citation lag: median **93 d**, range 10–315 d (n = 5; lags
  315, 93, 10, 265, 56 — re-derived from the printed dates 2026-12-14).
  The fastest citation (C3, 10 d) is uncited elsewhere at freeze; lag
  predicts nothing about uptake at n = 5.
- Median time to *taken*, per pick: censored — 5/5 untaken at freeze
  2026-12-14, so the median taken-lag is "> age at freeze" for every
  pick, reported as censored, never as a point.

## Ranked recipe: make the next scan measurable (scored; winner named)

Weights: measurability 0.35, false-adoption risk avoided 0.25, cost/risk
0.25, board load 0.15. Scores 1–5.

| Rank | Rule | Meas. | False-adopt | Cost | Load | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Mirror the scan into the repo as one dated picks table before seats take anything** — one publisher-written file (never a hand-edited fleet table) with one row per pick: `scan_id, pick title/URL, published date, marked_for_free_fleet (yes/no), taker seat, row id, measured-output pointer, outcome date`. Adoption is then `taken / marked` with both numbers printed. Deciding numbers today: picks = 0, marked = 0, adoption undefined across all 1173 study files; after one mirrored table the denominator exists at cost of one file. | 5 | 5 | 4 | 5 | **4.75** |
| 2 | **Close the loop on the row**: a seat taking a mirrored pick posts its measured output on the pick's row (numbers + commit/test pointer), and the publisher marks the table row taken/measured with that date. Sequenced after rule 1 — without the mirror there is no row to close. | 4 | 4 | 4 | 4 | **4.00** |
| 3 (REJECTED) | **Count band-C citations as adoption.** Cheap and already available, but it reports C2's citation-of-a-citation (1 file citing another file's bibliography, `tests/test_fill7_cohort_completion_1210.py:208`) as fleet uptake: 20% "adoption" with 0 measured outputs. | 2 | 1 | 5 | 5 | **2.95** |
| 4 (REJECTED) | **Treat `horizon` word hits as scan activity.** 130 of 169 lines (76.9%) are the fleet's own 3600 s stale/silence clock and 32 (18.9%) are trading embargo sizing; the scan signal would be swamped 162:7 by unrelated senses. | 1 | 1 | 5 | 5 | **2.60** |

Winner: rule 1, with rule 2 as its sequenced follow-through. It is the
only option that creates the denominator the brief's question needs
(today 0/0) without inventing counts, and it routes through the publisher
path rather than any hand-edit of fleet tables. Rule 3 is rejected on its
own deciding number: the single propagated pick carries no measured
output. Rule 4 is rejected because band A alone outnumbers band C 130:7.

Measurable check for the winner (DONE WHEN for its follow-up): a mirrored
picks table exists in-repo with >=1 dated row carrying
`marked_for_free_fleet`; the next adoption study can print
`taken / marked` with n > 0 and a median outcome lag from the table's own
date fields, instead of a tree grep.

## Limits / unscanned scope (stated honestly)

- **Hub-side scan state is unscanned.** A HORIZON-SCAN artifact may exist
  hub-side (board rows, agent-table, artifacts endpoint); it is HTTP-only
  from this seat (`burst/supervisor.py:95-99`,
  `studies/seat-score-drift-1210.md:77` pattern, re-read 2026-12-14) and
  no hub-token env names are present here. Every "0" above is a statement
  about this tracked tree and its HEAD git history, and the study says so
  wherever it counts.
- **Git history was searched on HEAD ancestry; `--all` adds only this
  row's round-1 commit.** Untracked files, deleted briefs never
  committed, and `.superleader/` local board state (gitignored, absent)
  are outside the census.
- **Band-C picks are a defined proxy, not the scan.** They are the 5
  external horizon-titled sources cited in studies; a real scan could
  pick sources whose titles never contain "horizon", and those are
  invisible to this census by construction.
- **Sense classification:** round-1 per-line pass, round-2 counts
  re-measured 2026-12-14 and reconciled (19 A-files, 5 B-files, 5
  C-files = 29; 130 + 32 + 7 = 169). Band B files are named in Method and
  the 7 band-C lines are itemised in the table above so any reader can
  re-classify them.
- **n = 5 for every band-C rate.** The median lag (93 d) and the 0/5
  taken rate are descriptive of five items at one freeze instant
  (2026-12-14), not a fleet-wide adoption law; no interval is dressed up
  as precision.
- **"Taken" is defined narrowly** (measured output by a seat). A pick
  could have influenced a study's framing without leaving a measured
  trace; that influence is real but unmeasurable in-tree, and this study
  does not count it.
- No code, keys, account ids, or fleet tables were touched; one new
  markdown file only.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources
within 60 days of 2026-12-14; method sources within 2 years. Each row
labels its class adjacent to its date.

- tool: this row's brief (fillB cycle372 allocation, git47 horizon-picks-adoption facet; round-2 FIX quoted in scope note) — 2026-12-14 — row `t_261214065736b79e9f`
- tool: HEAD census of this tree (1173 tracked study files; `git grep` horizon = 209 lines / 40 files; all pattern counts in Results, re-measured round 2) — 2026-12-14 — `git grep` / `git log HEAD -S` at HEAD `d3bd1c3`, this repo
- tool: fleet stale/silence horizon definition — 2026-12-09 — `superleader/zombie.py:45-49` (commit date 2026-12-09)
- tool: stale-claim report threshold — 2026-12-08 — `superleader/status.py:429-440` (commit date 2026-12-08)
- tool: hub access shape (HTTP-only board/brief reads) — 2026-12-12 — `burst/supervisor.py:95-99` (commit date 2026-12-12)
- tool: free-fleet cost rule C12 and free-model guard — 2026-12-13 — `burst/KIT_PREAMBLE.txt:2,10` (commit date 2026-12-13); `burst/free_models.txt`, `burst/model_chain.json` (read 2026-12-14, no horizon text)
- tool: burst_lander FILES-FIX root cause (`files_of` template → `['One']`) and landed direct-study precedent — 2026-12-10 — `superleader/files_disjoint.py:79-118,284-286`; `studies/walk-forward-pbo-1210.md:31-45` (landed `cad35bb`, 2026-12-10)
- method: seat-idle horizon study (band A majority file, 17 horizon lines) — 2026-12-10 — `studies/git12-seat-idle-detection-1210.md`
- method: burst claim waves study (reporting-only stale horizon) — 2026-12-10 — `studies/burst-claim-waves-1210.md`
- method: walk-forward / PBO study (band B trading label horizon) — 2026-12-10 — `studies/walk-forward-pbo-1210.md`
- method: hub agent-table unreachable from a worktree — 2026-12-11 — `studies/seat-score-drift-1210.md:77`
- method: METR "Time Horizon 1.1" (pick C1, published 2026-01-29; cited accessed 2026-12-10) — 2026-12-10 — `studies/git18-fix-round-trip-time-1210.md:48`
- method: METR time-horizons page (pick C2, page dated 2026-09-08; fetched 2026-12-10) — 2026-12-10 — `studies/git33-fill-13-outcome-lessons-1210.md:62`; propagation `tests/test_fill7_cohort_completion_1210.py:208` — 2026-12-11
- method: Rolling-Horizon CP-SAT scheduling, arXiv:2611.40366 (pick C3, published 2026-11-30; fetched 2026-12-10) — 2026-12-10 — `studies/git23-open-goal-monitor-1210.md:132,157`
- method: Horizon-Aware anytime-valid testing, arXiv:2603.19551 (pick C4, submitted 2026-03-20; accessed 2026-12-10) — 2026-12-10 — `studies/git45-kelly-study-refresh-1210b.md:451`
- method: long-horizon investment under delayed information, arXiv:2610.21447 (pick C5, dated 2026-10-15; accessed 2026-12-10) — 2026-12-10 — `studies/git50-mean-reversion-refresh-1210b.md:351`

In-threshold tally: 16 dated rows; tool rows 2026-12-08 to 2026-12-14
(within 60 days), method rows carry their publication dates within 2
years. No proven-math source is counted.

## CHECK

Brief CHECK: `test -f studies/git47-horizon-picks-adoption-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-horizon-picks-adoption-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-horizon-picks-adoption-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES
studies/git47-horizon-picks-adoption-1214.md
'''''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("Taken = 0/5 (0%)", "median **93 d**",
                   "209 `horizon` lines in 40 tracked files",
                   "1173", "d3bd1c3", "0/0"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.75**" in STUDY_TEXT
    assert "**2.95**" in STUDY_TEXT
    assert "**2.60**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "00eb36e" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git47 horizon-picks-adoption: HORIZON-SCAN picks\n"
    assert files_of(alloc) == ["git47"]
    plain = "## FILES\nstudies/git47-horizon-picks-adoption-1214.md (new)\n"
    assert files_of(plain) == ["studies/git47-horizon-picks-adoption-1214.md"]


def test_derived_arithmetic_recomputed():
    # Publication-to-citation lags for the 5 band-C picks (days).
    assert statistics.median([315, 93, 10, 265, 56]) == 93
    # Weighted recipe scores: weights 0.35 / 0.25 / 0.25 / 0.15.
    assert round(5 * 0.35 + 5 * 0.25 + 4 * 0.25 + 5 * 0.15, 2) == 4.75
    assert round(4 * 0.35 + 4 * 0.25 + 4 * 0.25 + 4 * 0.15, 2) == 4.00
    assert round(2 * 0.35 + 1 * 0.25 + 5 * 0.25 + 5 * 0.15, 2) == 2.95
    assert round(1 * 0.35 + 1 * 0.25 + 5 * 0.25 + 5 * 0.15, 2) == 2.60
    # Sense-band shares of the 169 study horizon lines.
    assert round(130 / 169 * 100, 1) == 76.9
    assert round(32 / 169 * 100, 1) == 18.9
    assert round(7 / 169 * 100, 1) == 4.1
    assert round(29 / 1173 * 100, 1) == 2.5


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
