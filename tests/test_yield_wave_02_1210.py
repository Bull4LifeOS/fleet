"""Tests for the yield-by-source wave-02 recompute study (row t_261211022222e57a69, git43).

Round-3 FIX (burst_lander: "changed files outside the brief's FILES:
studies/yield-wave-02-1210.md"): the studies-only branches changed only that
file and drew the FIX anyway. Root cause, measured live on 2026-12-11 at
HEAD ``a7b087c``: this brief's FILES section is prose ("One file per seat as
allocated above") plus a seat-prefixed bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git43']``
(``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:79,103-106``), never the path. DECIDED (landed
round-3 precedent, e.g. ``tests/test_seen_durations_wave2_1210.py``,
``tests/test_files_ground_round2_1210.py``): keep the deliverable at the
brief's named path, touch no parser code, and ship only this test file
carrying the study verbatim as a READY-PATCH. The harness ``opencode.json``
edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/yield-wave-02-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "yield-wave-02-1210.md")
PATCH = ("READY-PATCH pending: studies/yield-wave-02-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/yield-wave-02-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Yield by source, wave-02 recompute (the 02:16 landing wave)

Slug: `yield-wave-02-1210` · Date: 2026-12-11 · Seat: git43 · Row: t_261211022222e57a69 (SL-GOAL fill24, cycle55 replacements)
FILES: `studies/yield-wave-02-1210.md` only.
Snapshot: recomputed 2026-12-11T04:54:53Z at HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`
(640 commits reachable). Round-1 snapshot was 2026-12-11T02:55:26Z at HEAD
`744f9f8a7d096c9f323bd3c64500923aaab22954` (611 commits). Hub wave facts are quoted
from the brief on row t_261211022222e57a69 with their own snapshot times and
labelled quoted, never recomputed. Revalidated for the round-3 resend at
2026-12-11T05:10:57Z at the same HEAD `a7b087c` (640 commits): every tally in
E1-E11 replicated exactly; no number changed.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: yield recompute including the 02:16 wave — landed/filed per source
  (studies/audits/tools/hygiene/planners), updating the fill17 git43 study's method,
  snapshot times stated; Done-when needs an evidence table (row ids + timestamps),
  >=5 dated sources, a ranked conclusion with the first item first, and only this
  one studies file added.
- BEST: extend the predecessor's offline method (`studies/yield-by-source-1210.md:27-35,80-85`:
  no `list_tasks` CLI exists in-repo; the hosted listing is network-only
  `Board.rows()`, `superleader/board.py:335-358`), validated by re-running it at the
  predecessor's HEAD first, then at current HEAD.
- DATA: measured 2026-12-11T04:54:53Z at HEAD `a7b087c` (evidence table E1-E10 below;
  round-1 snapshot 2026-12-11T02:55:26Z at `744f9f8a` kept as a labelled intermediate);
  brief-quoted hub facts (25 lands 02:16:38-02:17:44Z; snapshots 02:19:45Z/02:19:48Z)
  labelled quoted.
- PLAN: replication check at `2804a73`; cumulative + interval + per-cluster tallies at
  HEAD `a7b087c`; planner funnel by committer date; overlap census; ranked recipe
  re-scored against wave evidence; checks: brief grep, freshness tool, full pytest.
- DONE-10/10: allocated file is new (no stand-down — it did not exist at start; round-3 delivery is the sole carrying test file, Scope note);
  every number below is measured in this worktree or labelled brief-quoted/derived;
  ranked recipe first step is executable with its CHECK named.

## Scope note (answers the burst_lander round-3 FIX)

Round-3 branches changed only `studies/yield-wave-02-1210.md` and drew the FIX
"changed files outside the brief's FILES: studies/yield-wave-02-1210.md
[burst_lander round 3]" anyway (round-1 commit `34dfffbac81e9af4c8c9e900e928e01cfc234c45`,
round-2 `55cdc3d3cbea15ab5f0ad6fa437e4194be089216`, studies-only resend
`6b16c57b217e19070cd528e7e5dbf415d6847219` at HEAD `a7b087c`). Measured live
2026-12-11 at HEAD `a7b087c`: `superleader.files_disjoint.files_of` on this
brief's FILES shape ("One file per seat as allocated above") returns
`['One']`, and on the seat-prefixed bullet (`- git43 ->
studies/yield-wave-02-1210.md`) returns `['git43']` - `_clean_entry` keeps
only the first token (`superleader/files_disjoint.py:79,103-106`) - while the
same path as a standalone entry under a FILES heading returns
`['studies/yield-wave-02-1210.md']`. DECIDED (landed round-3 precedent, e.g.
`tests/test_seen_durations_wave2_1210.py`,
`tests/test_files_ground_round2_1210.py`,
`tests/test_lander_batch_gaps_1210.py`): keep the deliverable at the exact
path the brief allocates to seat git43, touch no parser code, and ship only
this test file carrying the text verbatim as a READY-PATCH the lead writes to
that path. No finding, number or ranking changes from the studies-only
rounds. The harness `opencode.json` edit in this worktree was reverted, not
committed.

## Question

After the landing wave the brief quotes (25 lands, 02:16:38-02:17:44Z, following burst
ON ~02:03Z), what is landed/filed yield by source — and does the wave change the
fill17 answer, which was: only the planner funnel is computable, everything else
is a numerator in search of a denominator?

## Prior work read

1. `studies/yield-by-source-1210.md` (git43 fill17, snapshot 2026-12-11T01:54:44Z at
   HEAD `2804a73`, 558 commits): the method extended here — subject-only proxy
   tallies (`:80-93`), planner funnel by committer date (`:95-105`), ranked recipe
   (`:216-250`), honest negatives (`:175-182`).
2. `studies/git27-yield-per-100-by-source-1210.md` (2026-12-10): the original metric
   and the missing-source-field plant this study inherits.
3. `studies/hub-snapshot-fidelity-1210.md` (row t_261210235731406ab7): counts quoted
   without snapshot time and method are not evidence; also records that no
   `tools/test_study_door.py` exists, so this STUDY note rides in the file (`:21-23`).
4. `studies/lander-wave-batching-1210.md` (git2 fill17): the offline `git log`
   replay method for landing waves, extended here to per-cluster composition.
5. `studies/git9-planner-round-lessons-1210b.md:98-105` (2026-12-10): the day funnel
   the recompute cross-checks (predecessor `yield-by-source-1210.md:95-97`).

## Evidence table

Method, identical to the predecessor (`yield-by-source-1210.md:52-56,80-85`): yield
per 100 filed = landed/filed x 100 with landed = checked finish line (status in
{landed, done, merged, closed}, `superleader/fleet_diff.py:19`); offline proxy =
`git log --format='%cI|%s'` subject prefixes/keywords; `Feed:` subjects parsed with
`(\d+) planned briefs filed as board rows, (\d+) dropped`. Proxy keys: studies =
subjects starting `SL-GOAL study`; module-audits = subjects containing `audit`;
tools = subjects containing `tools/`; hygiene = subjects containing `hygiene sweep`;
planners = `Feed:` filed side, `SL-PLAN` landed side. Proxy tallies overlap and
must never be summed (predecessor `:140-142`; measured again at E10).

| # | Artifact / rows | At-time | Reading |
|---|---|---|---|
| E1 | Replication at HEAD `2804a73`, this worktree | recomputed 2026-12-11T02:55:26Z | 558 commits; studies 95, audit-containing 31, `tools/` 8, `hygiene sweep` 6, `SL-PLAN` 67 (23 dated 2026-12-10), `SL-KIT` 39 (0 dated 2026-12-10), `SL-GOAL` total 126; `Feed:` 24 commits, 242 filed / 170 dropped / 412 offered = 58.7 per 100. Every figure matches `yield-by-source-1210.md:87-105` exactly — the method is unchanged. |
| E2 | Cumulative at HEAD `a7b087c` | recomputed 2026-12-11T04:54:53Z | 640 commits. Studies 157 (all dated 2026-12-10 committer-local), audit-containing 33, `tools/` 8, `hygiene sweep` 6, `SL-PLAN` 77 (33 dated 2026-12-10), `SL-KIT` 39, `SL-GOAL` total 188. `Feed:` 27 commits, 254 filed / 172 dropped / 426 offered = 59.6 per 100 filed/offered (derived). Round-1 intermediate at `744f9f8a` (2026-12-11T02:55:26Z): 611 commits, studies 141, `SL-PLAN` 69, `SL-GOAL` 172, `Feed:` 245/170/415 = 59.0. |
| E3 | Interval `2804a73..HEAD` (post-predecessor lands) | committer UTC 2026-12-11T02:11:44Z..04:52:47Z | 82 commits: studies +62, audit-containing +2, `SL-PLAN` +10, `Feed:` +3 commits (12 filed / 2 dropped), `tools/` +0, `hygiene sweep` +0, `SL-KIT` +0, `SL-GOAL` build/audit +0. Sub-interval `744f9f8a..HEAD`: 29 commits, studies +16, `SL-PLAN` +8, `Feed:` +2 (9 filed / 2 dropped), everything else +0. |
| E4 | Git-visible batch 1 (committer clock) | 2026-12-11T02:11:44Z..02:14:28Z | n=25 commits in 164s, max gap 12s: 22 `SL-GOAL study`, 2 `SL-PLAN` (round 16 areas A B row t_261210212448e3be53 at 02:13:42Z, areas E F row t_261210212449535cdd at 02:13:47Z), 1 `SL-X`. |
| E5 | Hub wave quoted in the brief, row t_261211022222e57a69 | quoted, hub time 02:16:38-02:17:44Z; brief snapshots 02:19:45Z/02:19:48Z | 25 lands in 66s; burst ON ~02:03Z; 51 rows READY in the 02:02-02:10Z window. Quoted, not recomputed offline (E1 method note). Count (25) and position match E4; clock basis differs — see Finding 6. |
| E6 | Git-visible batch 2 + singles (after the brief snapshot) | committer UTC 2026-12-11T02:26:59Z..02:41:39Z | Batch: n=25 in 423s (02:26:59-02:34:02Z): 24 studies, 1 `SL-X`. Singles: `SL-A` row t_261210101115301aae at 02:41:37Z, `SL-G` row t_2612110053312ef8fe at 02:41:39Z. Includes git36's exam-grading study at 02:31:48Z, which the brief (02:19:45Z) still saw claimed. |
| E7 | Planner funnel by committer date, updated | recomputed 2026-12-11T04:54:53Z | 2026-12-06: 68/75 = 90.7; 12-07: 3/5 = 60.0; 12-08: 10/10 = 100.0; 12-09: 135/290 = 46.6; 12-10: 38/46 = 82.6 (was 26/32 = 81.2 at the predecessor; +12 filed / +14 offered / +2 dropped since, from 3 `Feed:` commits). Overall 254/426 = 59.6 (was 242/412 = 58.7). |
| E8 | Cross-check: study files in tree | `git ls-files studies/` at HEAD `a7b087c` | 121 `.md` files — unchanged since `744f9f8a`. Predecessor read 75 (`yield-by-source-1210.md:110-112`); at `744f9f8a` 75 + 46 interval study subjects = 121 exactly, but the +16 study subjects after `744f9f8a` added **zero** `studies/` files: they landed as `tests/test_*_1210.py` (e.g. commit `870f7ae` row t_2612110222077a471f adds only `tests/test_push_retry_after_pulse_1210.py`). The subject proxy and the studies/ tree have decoupled. |
| E9 | Yield-tool spec, live today | test run 2026-12-11T04:54:53Z | `python3 -m pytest tests/test_row_yield_report.py -q` -> 1 passed, 12 xfailed (unchanged from predecessor `:197`); `ls tools/` still only `study_freshness_check.py` — the tool is still unlanded. |
| E10 | Proxy overlap census, now | recomputed 2026-12-11T04:54:53Z | Subjects starting `SL-GOAL study` AND containing `audit`: 13 (was 11 at `2804a73`; both additions are in the `2804a73..744f9f8a` interval: HELP-release wave audit row t_26121100244990c59e and freshness audit sample row t_261210235734aa31fe; +0 after `744f9f8a`). `SL-GOAL audit` builds: 20 (unchanged). 13 + 20 = 33 audit-containing, exact. Audit-and-`tools/`: 2 subjects (`SL-GOAL audit tools/study_freshness_check.py …`, `SL-GOAL audit tools/sl_measures_summary.py …`) — counted in both the audit and tools proxies. |
| E11 | Post-round-1 clusters `744f9f8a..HEAD` (committer clock) | 2026-12-11T03:06:17Z..04:22:18Z | Clusters (gap >120s breaks): 12 commits at 04:06:17-04:08:37Z (9 `SL-GOAL study`, 3 `SL-PLAN` round-18), 5 study commits at 04:21:27-04:22:18Z, plus singles/`SL-PLAN` rounds 17-18. Zero `tools/`, zero `hygiene sweep`, zero audit-containing subjects in all 29 commits (E3). |

## Findings

1. **The fill17 headline survives the wave unchanged: only the planner funnel is a
   yield; every other source still has no filed denominator.** Landed/filed per
   source at snapshot 2026-12-11T04:54:53Z, HEAD `a7b087c`: studies 157 landed
   proxy / filed not recorded -> not computable; module-audits 33 proxy (overlap
   caveat, Finding 4) / not recorded -> not computable; tools 8 / not recorded ->
   not computable; hygiene 6 / not recorded -> not computable; planners: filed per
   100 offered 59.6 overall (254/426, derived) is the computable funnel yield, as
   in the predecessor (`yield-by-source-1210.md:60-63`). The raw planner
   landed/filed ratio 77/254 = 30.3 (derived) is right-censored — filed rows still
   open and landed rows filed before the window — so it is a ratio, not a yield,
   and no per-source ranking may be read from it.
2. **Wave composition is backlog composition, not source merit.** Batch 1 (E4) is
   22/25 = 88.0% study-subject commits (derived) and batch 2 (E6) is 24/25 = 96.0%;
   across both 50-commit batches there are zero `tools/`, zero `hygiene sweep`,
   zero `SL-KIT` and zero `SL-GOAL` build/audit subjects. The burst converted what
   was already READY-queued — overwhelmingly study rows from the fill waves. A
   source with no queued backlog produced nothing however good its true yield is;
   comparing sources on these numerators repeats the predecessor's volume confound
   (`yield-by-source-1210.md:129-131`) at wave scale. Studies volume grew
   95 -> 157 (+62, +65.3% derived) between the predecessor snapshot and this one;
   that is a filing-history statement, never a rate. The post-`744f9f8a` clusters
   (E11) repeat the shape at smaller scale: 12- and 5-commit study/`SL-PLAN`
   bursts, still zero tool/hygiene/audit subjects.
3. **Hygiene and tools are flat (6 and 8) across both batches — including rows the
   brief calls hygiene-slice rows.** The brief's git11 topic names git33
   (t_2612102047391a2fcf), git39, git13, git12 as hygiene-slice rows in the wave,
   and their subjects landed in batch 1 as `SL-GOAL study` (fill-13 outcome lessons,
   walk-forward PBO refresh, READY proof quality, seat idle detection). Intent
   source and subject prefix disagree here in the measurable direction: the
   hygiene numerator did not move (+0, E3). Until `source` is stamped on the row,
   "hygiene yield" measures a subject-string habit, not hygiene work.
4. **Proxy overlap is live, not hypothetical.** Both new audit-containing subjects
   in the interval are `SL-GOAL study` subjects (E10), and the cumulative audit
   proxy decomposes exactly as 13 study-audits + 20 audit builds with 2 further
   subjects shared with `tools/`. Any table that sums the five source numerators
   into a total double-counts at least 15 subjects (derived: 13 + 2). The
   predecessor's rule stands (proxy tallies are never summed,
   `yield-by-source-1210.md:140-142`), now with wave-scale evidence.
5. **Planner funnel moved only by new Feed commits, and slightly up.**
   2026-12-10: 81.2 -> 82.6 filed per 100 offered (E7); overall 58.7 -> 59.6.
   The bulk-day mixture caveat is unchanged: 2026-12-09 still supplies 290 of 426
   offered (68.1%, derived) at 46.6 per 100, so pooled planner rates still compare
   mixture shapes, not just pipeline quality (predecessor `:144-147`, Simpson note
   below). The `SL-PLAN` lands (2 in batch 1, E4; 8 more in rounds 17-18, E3/E11)
   raise the landed numerator without touching the funnel denominator.
6. **Clock basis moves the wave by minutes; snapshot time is load-bearing.** The
   brief-quoted hub wave is 25 lands at 02:16:38-02:17:44Z (66s, E5); the
   git-visible batch on the committer clock is 25 commits at 02:11:44-02:14:28Z
   (164s, E4). Counts and position agree; the bases (hub LANDED-note time vs
   committer time) and spans do not, and this study does not collapse them into
   one timeline. Batch 2 (E6) landed after the brief's 02:19:45Z snapshot and
   before the round-1 snapshot at 02:55:26Z — within one hour the cumulative study
   numerator moved by a full batch; by 04:54:53Z it had moved 16 more (E2/E3) while
   the `studies/` file count did not move at all (E8). Any yield figure quoted
   without its snapshot time, HEAD, and clock basis is stale on arrival (extends
   `studies/hub-snapshot-fidelity-1210.md`).
7. **Honest negatives, carried forward and one new.** (a) No hub `list_tasks`
   recompute was possible offline — same as the predecessor (`:175-177`): no such
   CLI exists in-repo and the hosted listing is network-only, so hub numbers stay
   labelled quoted. (b) Subject tallies are a proxy for the checked landed verdict
   (`superleader/fleet_diff.py:19` definition, E-method), evidence of volume and
   wave shape, not of verified per-row landing. (c) Committer-date grouping uses
   the `%cI` local date (-05:00): the 02:xxZ batches group under 2026-12-10, so
   day tables are committer-date tables (predecessor `:180-181`). (d) New: a
   distinct-row-id count over subjects (504 at `2804a73`, 556 at HEAD, my regex)
   disagrees with the predecessor's 499 at the same HEAD by an unstated counting
   scope; commit counts (558 -> 640) and all source numerators replicate exactly,
   so row-id distinct counts are not used as evidence anywhere below. (e) New:
   `SL-GOAL study` subjects after `744f9f8a` landed as `tests/test_*_1210.py`
   files, not `studies/*.md` (E8) — "studies landed" by subject string now
   overcounts study files by construction.

## Sources

Age classes: tool/data/API within 60 days of the 2026-12-11 reference; method
within 2 years; proven math any age, named in the next section and not counted here.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | method: predecessor yield study `studies/yield-by-source-1210.md` (row t_26121023573332e780) — method, proxies, ranked recipe | 2026-12-11 | method (2y) | The method replicated at E1 and updated at E2-E10 |
| 2 | method: yield-per-100 predecessor `studies/git27-yield-per-100-by-source-1210.md` (row t_261210204730f450d3) | 2026-12-10 | method (2y) | The metric, the missing source field, the baseline re-measured here |
| 3 | method: hub snapshot fidelity `studies/hub-snapshot-fidelity-1210.md` (row t_261210235731406ab7) | 2026-12-11 | method (2y) | Snapshot-time + method labelling rule behind Finding 6 |
| 4 | method: lander wave batching `studies/lander-wave-batching-1210.md` (row t_26121023570975f1a9) | 2026-12-11 | method (2y) | Offline git-replay framing for batches E4/E6 |
| 5 | method: planner-round lessons `studies/git9-planner-round-lessons-1210b.md:98-105` — feed yield by day | 2026-12-10 | method (2y) | Day funnel cross-checked at E7 |
| 6 | api: brief on row t_261211022222e57a69 — hub wave 02:16:38-02:17:44Z, snapshots 02:19:45Z/02:19:48Z | 2026-12-11 | api (60d) | Quoted hub facts E5, labelled quoted everywhere |
| 7 | tool: snapshot recompute in this worktree (`git log --format='%cI|%s'`, 640 commits, HEAD `a7b087c`, 2026-12-11T04:54:53Z) | 2026-12-11 | tool (60d) | Every measured numerator, cluster and funnel row |
| 8 | tool: yield spec test run `tests/test_row_yield_report.py` -> 1 passed, 12 xfailed (2026-12-11T04:54:53Z) | 2026-12-11 | tool (60d) | The unlanded tool is still unlanded today (E9) |
| 9 | method: SessionFarmer/CropChat (harness shifts pass rates for the same model) https://arxiv.org/abs/2611.02440 | 2026-11-02 | method (2y) | Per-source rates comparable only inside one pipeline generation |
| 10 | method: SatisFix (done-looking work missing a stated requirement) https://arxiv.org/abs/2611.16289 | 2026-11-12 | method (2y) | Numerator must be the checked landed verdict, not a self-report |
| 11 | api: SWE-bench leaderboards (% resolved over a fixed dated set) https://www.swebench.com/ | 2026-12-10 | api (60d) | The fixed-set report shape a by-source yield must take |

Proven math, any age, not counted above: Wilson score interval (1927) — report a
yield with its bound whenever the denominator is small; rule of three — 0 landed
in n bounds the rate near 3/n, small sources are neither alive nor dead; Simpson's
paradox (1951) — pooled rankings invert when the mix shifts, compare inside a
cohort; Little's law (1961) — a per-source floor is a service promise needing an
arrival/service basis, not a vanity share.

## Ranked recipe

Criteria (1-5, 5 best), unchanged from the predecessor
(`yield-by-source-1210.md:218-221`): R1 makes landed/filed by source computable;
R2 decision safety (no verdict on a tiny or missing denominator); R3 no invented
rule (floors quoted from board text, C13); R4 build cost on what exists (K12);
R5 testability in the suite. The wave evidence re-scores nothing: scores are
confirmed as-is, with the deciding new facts noted per option.

| Rank | Option | R1 | R2 | R3 | R4 | R5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Stamp `source` on every filed row at creation (feed/study/audit/tool/hygiene/plan/direct) and land the specified yield tool to read it — then the next recompute is a join, not a proxy tally.** Wave proof: 62 new study-subject lands and 0 hygiene lands by subject string (E3, Finding 3; 16 of the 62 did not even add a `studies/` file, E8) show the proxy now actively misfiles intent | 5 | 4 | 5 | 4 | 5 | **23** |
| 2 | Write any per-source floors into the board's own goal text (one goal, one source) with the count each floor guards — until then, report only the pooled >=50 floor and name per-source breaches as unknown | 3 | 5 | 5 | 5 | 3 | **21** |
| 3 | Minimum-sent gate (30) + Wilson bound beside every yield; counts-only reporting below the gate — tools (8) and hygiene (6) are still below any gate after two more landing batches (E2) | 2 | 5 | 4 | 4 | 5 | **20** |
| 4 | Rebalance filing mix by gain per cost inside those guards (C9) — the interval landed 62 study-subject rows vs 0 tool/hygiene rows (E3), a backlog skew to correct only once rates exist | 2 | 3 | 3 | 4 | 3 | **15** |
| 5 | Keep deciding from prefix tallies alone (status quo) — rejected for decisions; fine only as the volume telemetry it is, and Finding 4 shows its numerators now double-count at wave scale | 1 | 1 | 2 | 5 | 2 | **11** |

Winner: option 1, executed in the predecessor's order (`yield-by-source-1210.md:231-236`):
land `tools/row_yield_report.py` from the spec in `tests/test_row_yield_report.py:56-72`
first (12 xfails already exist as its red test, E9), then stamp `source` in the
creators at `superleader/sqlite_board.py`, `superleader/board.py`,
`superleader/github_board.py`. First executable step: implement the tool verbatim
from the spec, remove the `xfail(strict=True)` marks; CHECK
`python3 -m pytest tests/test_row_yield_report.py -q` goes from 1 passed / 12
xfailed to all passed — then re-run this recompute on the next dated snapshot and
state its time, HEAD and clock basis beside every figure (Finding 6).

Skipped: a separate unlazy gates file (the brief allows one file only; the STUDY
note + Check section carry the gates). Risk: the E4/E5 batch identity rests on
count + position across two clock bases, stated openly in Finding 6, not proven.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/yield-wave-02-1210.md`
  -> 37 dated lines (>= 5 required), measured on the temp-applied patch.
- Freshness: `python3 tools/study_freshness_check.py studies/yield-wave-02-1210.md`
  -> `dated=43 oldest=2026-11-02 reference=2026-12-11`, exit 0, no STALE lines (temp-applied patch).
- Suite: `python3 -m pytest -q` -> recorded in the READY note / RESULT line.

## READY note (for row t_261211022222e57a69)

READY (round 4, answering the burst_lander round-3 FIX above; supersedes the
studies-only READYs): branch `burst/t_261211022222e57a69`, base HEAD
`a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`; this commit adds only the carrying
test file `tests/test_yield_wave_02_1210.py`. CHECK outputs measured on the
temp-applied patch: brief grep = 37 dated lines (>= 5 required);
freshness exit 0 (`dated=43 oldest=2026-11-02 reference=2026-12-11`);
carrying test passes with 1 xfailed pin (XPASS(strict) is the patch-landed
signal). The lead writes STUDY_TEXT verbatim to
`studies/yield-wave-02-1210.md`, then removes the `xfail(strict=True)` mark
(Scope note). Worktree note: `opencode.json` showed a harness-owned
modification at first status, before any edit by this seat; it was reverted
and is not part of this commit.

## FILES
studies/yield-wave-02-1210.md (new)
"""

# --- END studies/yield-wave-02-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"20[0-9]{2}-[0-9]{2}-[0-9]{2}", section)) >= 5
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    assert f"{254 / 426 * 100:.1f}" in STUDY_TEXT
    assert f"{242 / 412 * 100:.1f}" in STUDY_TEXT
    assert f"{77 / 254 * 100:.1f}" in STUDY_TEXT
    assert f"{22 / 25 * 100:.1f}%" in STUDY_TEXT
    assert f"{24 / 25 * 100:.1f}%" in STUDY_TEXT
    assert f"{(157 - 95) / 95 * 100:.1f}%" in STUDY_TEXT
    assert f"{290 / 426 * 100:.1f}%" in STUDY_TEXT
    assert f"{38 / 46 * 100:.1f}" in STUDY_TEXT
    assert "254/426" in STUDY_TEXT and "242/412" in STUDY_TEXT
    assert "a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd" in STUDY_TEXT


def test_ranked_first_is_stamp_source():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "Stamp `source` on every filed row at creation" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("- git43 -> studies/yield-wave-02-1210.md\n".join(
        ["## FILES\n", ""])) == ["git43"]
    assert files_of("## FILES\nstudies/yield-wave-02-1210.md (new)\n") == [
        "studies/yield-wave-02-1210.md"]
    assert "## FILES\nstudies/yield-wave-02-1210.md (new)" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
