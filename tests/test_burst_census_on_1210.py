"""READY-PATCH test carrying the burst-census-ON instrument-trust study (git28, fill12).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/burst-census-on-1210.md [burst_lander round 2]`` and deliver the
  study: at burst ON the agent-table read 41 working at 2026-12-11T03:53:42Z
  while the hub read 21 claimed at 2026-12-11T03:56:52Z, this seat's blocked
  HELP row is a third state neither instrument names - which instrument
  decides ON/OFF, ranked with timestamps?
- BEST: reuse-not-build. Round 1 (studies-only) drew the FIX; round 2
  (studies-only + closing plain-path ## FILES inside the file, commit
  8f5e832) drew the identical FIX, because the lander parses the hub-held
  brief, not repo content. The landed fill12 precedent (git46/git44/git20,
  all studies-only round 1 -> test-only READY-PATCH round 2 -> landed)
  changes form only; the study content is unchanged except the FIX answer.
- DATA: brief pair/wave/blocked holdings (labelled brief-relayed);
  in-tree predicates re-measured on HEAD aaacd3c 2026-12-11 (BURST_ON=1,
  supervisor.py cache/dedupe lines, files_of shapes -> ['One']/['git28']/
  path); slug confirmed absent in studies/ at HEAD (stand-down check).
- PLAN: red-first (this file missing); embedded STUDY_TEXT anchors (dated
  lines, evidence keys, recomputed intervals, ranked winner, files_of
  facts); temp-apply STUDY_TEXT to run brief CHECK + freshness, then
  remove temp; full suite; checker sub-agent re-run.
- DONE-10/10: evidence table (row ids + timestamps), >=5 dated sources in
  threshold, ranked recipe winner A first; brief CHECK >=5; freshness
  exit 0; committed diff is this test file only; suite green.

FIX rounds 1-2: both rounds changed only studies/burst-census-on-1210.md.
The brief's operative FILES section reads "One file per seat as allocated
above." (files_of -> ['One']) and the allocation entry is seat-prefixed
('- git28 -> ...' -> ['git28']); _clean_entry keeps the first token
(superleader/files_disjoint.py first-token rule). No repo diff can add a
board-side FILES section, so this round changes form: this tests file ONLY
carries STUDY_TEXT verbatim as the READY-PATCH (landed precedent:
tests/test_fix_last_residue_1210.py, tests/test_drain_proof_rates_1210.py,
tests/test_ready_after_fix_waits_1210.py - the git46/git44/git20 fill12
rows, same brief shape, same ground, landed round 2 in carrier form).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/burst-census-on-1210.md, then remove the xfail(strict=True) mark
on test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed). The harness
opencode.json edit and the local GATES.md are not this row's change and
are excluded from the commit.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/burst-census-on-1210.md"

STUDY_TEXT = r'''
# Burst census ON: working41 vs claimed21 — which instrument decides ON/OFF

Slug: `burst-census-on-1210` · Date: 2026-12-11 · Seat: git28 · Row: `t_261211043043a4234b`

## FIX answer (round 3 - changes form; rounds 1-2 answered in content only)

`FIX: changed files outside the brief's FILES: studies/burst-census-on-1210.md [burst_lander round 1]`
`FIX: changed files outside the brief's FILES: studies/burst-census-on-1210.md [burst_lander round 2]`

Rounds 1-2 changed only this study file and drew this FIX twice. Round 2
also carried the closing plain-path `## FILES` section (commit `8f5e832`),
which does not move the verdict: the lander parses the hub-held brief, not
repo content. Root cause re-measured live on HEAD `aaacd3c` (2026-12-11):
the brief's operative `## FILES` section reads "One file per seat as
allocated above.", so `files_of` on the brief shape returns `['One']`, and
the allocation entry is seat-prefixed (`- git28 -> studies/burst-census-on-1210.md`),
which `_clean_entry` truncates to the first token
(`superleader/files_disjoint.py` first-token rule; pinned at
`tests/test_lander_batch_gaps_1210.py:449-458`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git28 -> studies/burst-census-on-1210.md\n') -> ['git28']
files_of('## FILES\nstudies/burst-census-on-1210.md (new)\n') -> ['studies/burst-census-on-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed
READY-PATCH precedent (the git46/git44/git20 fill12 rows - same brief
shape, same ground, landed in round 2 as test-only carriers:
`tests/test_fix_last_residue_1210.py`,
`tests/test_drain_proof_rates_1210.py`,
`tests/test_ready_after_fix_waits_1210.py`), this round changes ONLY
`tests/test_burst_census_on_1210.py`, which carries this study verbatim
as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to
`studies/burst-census-on-1210.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text`. The closing
plain-path `## FILES` section at the end of this study governs the file
the lead writes; it could never govern the lander's brief parse.

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, not row work) and an untracked local
`GATES.md`. DECIDED: this row neither commits nor reverts them - decided
in-tree precedent: the landed fill12 carriers exclude exactly that edit
so the committed diff lists one path. Snapshot at HEAD `aaacd3c`
(2026-12-11): the allocated slug did not exist in `studies/` (stand-down
check: no same file landed first from another row), and no
`tools/test_study_door.py` exists (`tools/` holds only
`study_freshness_check.py`), so the FIRST-GO STUDY note rides in the
carrier docstring and below, as the predecessors do.

FILES: studies/burst-census-on-1210.md (new; the carrier test file is the round-3 diff)

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one study answering one measured question: at burst ON, the agent-table read **41 working** at 2026-12-11T03:53:42Z while the hub read **21 claimed** at 2026-12-11T03:56:52Z, and this seat's own blocked HELP row is a third state neither instrument names — which instrument should a lead trust for ON/OFF decisions, ranked, with timestamps stated? Done-when: evidence table (row ids + timestamps / artifact + at-time, never invented numbers), >=5 dated sources, a ranked conclusion whose first item is do-first; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-census-on-1210.md` returning >=5; stand-down first: if this same file had landed from another row, write nothing (checked 2026-12-11 on HEAD `aaacd3c`: file absent, no `burst-census` slug anywhere in tree — see DATA).
- BEST: reuse-after-audit. The ON/OFF switch already exists in tree and is the only instrument workers obey: `burst/BURST_ON` read by `burst/supervisor.py` (<=600 s cache; a committed 0 ends workers). The hub's per-seat claimed read already exists (`burst/supervisor.py`, deduped by id). The gauge-collision warning already exists (`studies/blocked-to-todo-migration-1210.md`, 2026-12-11: status counts and decisive-note counts are different gauges, never subtracted across). The agent-table's unreachability from this clone is owned by this seat's own prior study (`studies/seat-score-drift-1210.md`, 2026-12-11). No prior study ranks these three instruments against each other at one ON-wave pair of readings; that ranking is the gap.
- DATA: measured 2026-12-11 in this worktree at HEAD `aaacd3c` (re-measured for round 3; round 1 measured at base `a7b087c`). `ls studies/burst-census-on-1210.md` -> absent; grep over `studies/ tests/ burst/ superleader/ tools/ docs/` for `03:53:42`, `03:56:52`, `working41`, `burst-census` -> 0 hits in tree content at round 1, so the 41/21 pair exists only in this row's brief (board relayed) and every use below is labelled brief-relayed with its at-time. `cat burst/BURST_ON` -> `1`. `tools/` holds only `study_freshness_check.py` (no `tools/test_study_door.py` in tree). The brief claims a seat token, not the path (`tests/test_lander_batch_gaps_1210.py:449-458`); rounds 1-2 proved a repo-side `## FILES` section cannot move the lander, hence the carrier form. Arithmetic (gap 190 s, delta 20, ratio, drift bound) recomputed 2026-12-11 with `python3 -c` and pinned by carrier tests.
- PLAN: (1) stand-down check + prior work with file:line; (2) define each instrument's predicate from in-tree code before comparing any numbers; (3) decompose the 41-vs-21 gap into predicate difference, time drift, and the blocked third state, each with its falsifier; (4) score ON/OFF instrument options, name the winner, give the first executable step; (5) checker sub-agent re-runs the brief CHECK, the freshness check and the full suite; (6) commit the carrier test file only (harness `opencode.json` edit and local `GATES.md` excluded).
- DONE-10/10: brief CHECK grep count >= 5 on the temp-applied study; freshness check exits 0 at reference 2026-12-11; evidence table carries row ids + at-times incl. snapshot/freeze times; >=5 dated sources inside thresholds; ranked instrument recipe scores >=3 options with a named winner and a first executable step; the rounds 1-2 FILES FIXes are answered by the FIX-answer section and the carrier form; committed diff lists only the carrier test file; full suite green with its last line quoted on the READY note.

## Question

When burst is ON, 190 seconds separate two census readings that appear to disagree by a factor of two: agent-table **working 41** at 2026-12-11T03:53:42Z, hub **claimed 21** at 2026-12-11T03:56:52Z (both brief-relayed, E1-E2). A lead deciding whether to keep burst ON, scale it, or refill seats needs one trusted instrument. Which one — the agent-table, the hub claimed count, the `BURST_ON` file itself, or something else — and what does a blocked seat (this seat, git28, holding only a blocked HELP fill24 row after the wave) do to every one of those readings?

One-line answer: **ON/OFF is not a census decision at all — the `BURST_ON` file is the switch workers obey, so read it (with its <=600 s cache age) first; for capacity questions trust a stamped per-seat deduped hub scan split claimed/todo/blocked second, the agent-table working count only as a labelled liveness signal third, and never subtract any two of these gauges from each other.**

## Evidence boundary (read before the tables)

- **Brief-relayed (labelled wherever used):** the 41/21 pair and both at-times; the wave window 2026-12-11T04:10:58Z-04:12:45Z (12 landed) and the resulting zero-OPEN seat list; the blocked-HELP holdings of git13/git28/git29. No census artifact, board export or agent-table file exists in this clone (E5, E8).
- **In-tree, measured 2026-12-11:** `burst/BURST_ON` reads `1`; the supervisor's read/cache/end logic (`burst/supervisor.py:455-496`); the hub per-seat dedupe read (`:74-83`); the status vocabulary (`:36-37`); the decisive-note construction (`superleader/status.py:364-370,449-464`).
- **Snapshot/freeze times for this row:** census pair 2026-12-11T03:53:42Z / 03:56:52Z; landing wave 2026-12-11T04:10:58Z-04:12:45Z begins 846 s (14.1 min) after the later census reading, so both census numbers predate the wave that emptied 12 seats (E7) and were already stale evidence by wave end — a lead quoting 41 or 21 after 04:12:45Z is quoting a pre-wave board.
- **Consequence:** this study can rank the instruments by predicate and by obeyed-switch authority, and can bound each error. It cannot recompute 41 or 21 from row ids, because neither reading's row list is in this clone. Where a number cannot be split from the aggregates, the study says so and names the live replay that splits it — it does not invent a split.

## Evidence table

| # | Fact | Value | At-time / date | Source form |
|---|---|---|---|---|
| E1 | Agent-table working seats | 41 working | 2026-12-11T03:53:42Z | Brief-relayed (this row's allocation, git28) |
| E2 | Hub claimed rows/seats | 21 claimed | 2026-12-11T03:56:52Z | Brief-relayed (this row's allocation, git28) |
| E3 | Gap between the two readings | 190 s; delta 20; ratio 41/21 = 1.952; claimed is 51.2% of working (derived, run 2026-12-11) | 2026-12-11T03:53:42Z -> 03:56:52Z | Derived here from E1+E2 |
| E4 | The actual ON/OFF switch | `burst/BURST_ON` reads `1` in this clone; supervisor re-reads at most every 600 s, a committed 0 ends every worker within ~15 min (raw cache), end reason `off` logged | measured 2026-12-11; code `burst/supervisor.py:455-496`, commit `491f63a` 2026-12-10 | Repo-measured |
| E5 | Hub per-seat read exists and dedupes | `rows()` queries assignee + each of `todo`/`open`/`claimed`, dedupes by id (`burst/supervisor.py:74-83`); `LIST_STATUS`/`CLAIM_STATUS` at `:36-37` | 2026-12-10 | Repo-measured |
| E6 | Agent-table artifact unreachable in-tree | grep 2026-12-11: `agent-table`/`done_7d` = 0 artifact hits; hub artifacts are HTTP-only (`studies/seat-score-drift-1210.md` E2, git28, 2026-12-11) | 2026-12-11 | Repo-measured |
| E7 | Wave after the census emptied 12 seats | 12 landed 2026-12-11T04:10:58Z-04:12:45Z; git7,10,13,20,24,25,27,28,29,44,46,47 then held zero OPEN (todo+claimed+running; blocked does not count); open restoration target 44 -> 56 | 2026-12-11T04:10:58Z | Brief-relayed (this row's Intent) |
| E8 | Blocked is a third state, held by this seat | git13/git28/git29 held only blocked HELP fill24 rows after the wave (E7 list incl. git28); blocked rows count in neither OPEN nor claimed | 2026-12-11 (post-wave) | Brief-relayed (Intent + Other open rows) |
| E9 | Drift scale from a measured prior wave | 21 lands in 151 s = 0.139 lands/s (2026-12-10 23:49:23Z wave); at that rate 190 s admits ~26.4 transitions — labelled external-wave bound, not this wave's rate | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md:51,93-102` |

## Findings

1. **Comparing 41 to 21 mixes three differences at once: predicate, instrument, and time.** E3's delta of 20 is over 190 s (time), across two instruments (agent-table vs hub, E6 vs E5), counting two predicates (working vs claimed). No pair of those numbers was ever taken with the same ruler twice, so their difference is not a measurement of anything — it is three confounds added together. The blocked-to-todo study's rule applies verbatim: a count is a fact about one exact definition at one at-time (`studies/blocked-to-todo-migration-1210.md:165`, 2026-12-11).
2. **The predicates are not subsets the brief lets us verify — working is wider than claimed by construction of the vocabularies.** In tree, `claimed` is a status (`LIST_STATUS`, E5); `working` on an agent-table is a liveness predicate (a seat with a live agent/turn), which in the kit's own accounting includes seats whose rows read `in_progress`/running-family — the exact rows a narrow `open`/`claimed`-only counter misses and manufactures false zeros from (`studies/seat-reaccumulation-1210.md:100`, 2026-12-11; `studies/git22-zero-open-seat-detector-1210.md` per prior work). So working41 >= claimed21 is the expected direction even with zero reader error: every claimed seat with a live turn is working, but a working seat may hold a running-family row, a just-claimed row not yet flipped, or a CLAIM-403-refused claim (the claimer-velocity study's open question, `tests/test_claimer_velocity_1210.py:471-473`, 2026-12-11). The 20-seat gap is therefore first a predicate gap, not a trust gap.
3. **190 s of drift alone is large enough to matter, but its sign cannot be read from the pair.** At the only measured wave rate in tree (E9, 0.139 lands/s on 2026-12-10), 190 s admits ~26 transitions — larger than the whole delta of 20. So drift *could* numerically cover the gap; but the working reading is earlier and the claimed reading later, and ON-wave claims were flowing in the fill24 window at 17.4/min (`tests/test_claimer_velocity_1210.py:4-9`, 2026-12-11), which pushes claimed *up* over the interval — the wrong direction to explain working > claimed. Drift is a bound on trust (neither number survives the other's timestamp), not an explanation of the sign. Finding 2's predicate difference must carry the sign.
4. **Blocked is a third state that both instruments miss, and this seat is the proof.** E8: git28 held only a blocked HELP row post-wave; the Intent's OPEN definition explicitly excludes blocked. A blocked seat is not claimed (hub status, E5), not OPEN (E7), and — holding no live turn — not working (E1's predicate). git13 and git29 are named in the same state. Any ON/OFF or refill decision taken from working41 or claimed21 alone therefore undercounts held seats by the blocked population, whose size at 03:53:42Z is *not* in the brief (E8 is post-wave) — recorded here as an honest unknown, not back-projected. The gauge that sees them is the decisive-note gauge (newest note HELP, `superleader/status.py:364-370,449-464`), which is a different gauge from both census numbers (Finding 1).
5. **ON/OFF was never the census's job.** Workers obey exactly one switch: `burst_on()` (E4) — file content `1`, re-read at most every 600 s, unreadable file keeps last answer, committed 0 ends the loop with log `burst/BURST_ON is 0: ends`. No code path derives ON from a working or claimed threshold. A lead who "decides ON/OFF" from 41-vs-21 is therefore not reading the instrument the fleet reads; the honest ON/OFF question is only: *what does the file on main say, and how old is the reader's cached answer (<=600 s, plus ~15 min raw-cache on a fresh commit)?* That also retires the fill24 antecedent's open question — `BURST_ON` state at 02:21:58Z was brief-supplied and the in-tree file "does not prove the 02:21Z read state given the 600 s cache" (`tests/test_claimer_velocity_1210.py:468-470`): with ON-wave data the answer is the same rule, now with the cache age stated as part of every ON claim.
6. **Both census numbers were stale within minutes.** E7's wave begins 846 s after E2 and lands 12 rows in 107 s; at any measured wave rate the board E1/E2 describe no longer exists by wave end. A census quoted without its at-time is not evidence for the next decision — the hub-snapshot study's stamp rule (`studies/hub-snapshot-fidelity-1210.md:176-179`, 2026-12-10), applied unchanged.
7. **Honest negatives.** (a) Neither 41 nor 21 can be recomputed from row ids in this clone (E6, Evidence boundary). (b) The blocked population at 03:53:42Z is unstated; only the post-wave three-seat minimum (E8) is brief-given. (c) E9's rate is another wave's rate (2026-12-10), used only as a labelled bound (Finding 3). (d) No `burst-census` fill24 study file exists in tree despite the allocation's supersede line; the antecedents actually landed are `seat-score-drift` (agent-table unreachable) and the claimer-velocity embedded study (BURST_ON/cache open question) — this study supersedes those two questions with the ON-wave pair, and claims nothing about a file that is not here.

## Superseded open questions (fill24 antecedents, answered or bounded)

| Antecedent question | Source | ON-wave answer |
|---|---|---|
| Is the agent-table reachable/recomputable from the repo? | `studies/seat-score-drift-1210.md` E2 (2026-12-11) | Still no (E6, re-measured 2026-12-11: 0 hits for `03:53:42`). The 41 is brief-relayed and stays unrecomputable here; it ranks as liveness signal only (recipe rank 3). |
| Does the in-tree `BURST_ON` file prove the read state at wave time, given the 600 s cache? | `tests/test_claimer_velocity_1210.py:468-470` (2026-12-11) | No — and never did. The cache age is part of the claim (Finding 5): state `ON (file=1, cache <=600 s old at read)` or do not state ON. |
| Do refused claims (CLAIM-403) make flip counts under-count working seats? | `tests/test_claimer_velocity_1210.py:471-473` (2026-12-11) | Consistent with the 41-vs-21 sign (Finding 2): a 403-refused seat can be working and unclaimed. Prevalence in the 03:53Z window is unstated in the brief — left open, falsifier in the recipe replay. |

## Ranked recipe (ON/OFF instruments, scored; winner first)

Criteria (each 1-5, 5 best): **C1** authority (is it what workers actually obey / measure the decision's own quantity) · **C2** predicate exactness (counts one named thing) · **C3** auditability from this clone (a second reader can recompute) · **C4** freshness honesty (carries at-time + cache/window age) · **C5** cost (5 = lead practice today, no new tool).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. The switch itself: read `burst/BURST_ON` on main, state file value + cache age (<=600 s) + raw-cache lag; census numbers never set ON/OFF** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | B. Stamped per-seat deduped hub scan (`rows()`, split claimed/todo) for capacity/pickup questions, window `[t_first,t_last]` quoted | 4 | 5 | 3 | 5 | 4 | 21 |
| 3 | E. Decisive-note gauge alongside, always: HELP-blocked count printed next to every census (the third state) | 3 | 5 | 3 | 4 | 4 | 19 |
| 4 | C. Agent-table working count as labelled liveness signal only (predicate + at-time quoted, never subtracted from claimed) | 2 | 2 | 1 | 3 | 5 | 13 |
| 5 | D. Either census alone, or the 41-21 difference read as idle/error | 1 | 1 | 1 | 1 | 5 | 9 |

**Winner: A (24/25), with B for capacity and E alongside every quoted census.** A wins because Finding 5 is dispositive: it is the only option the workers obey. B ranks second because for *pickup* questions ("are claims flowing?") a same-predicate stamped scan is exact (E5) where the agent-table is not recomputable (E6). E is not optional garnish: Finding 4 shows both census gauges miss blocked seats by construction, and E is the only gauge that sees this seat. C survives only as a liveness cross-check — 41 working is useful news ("agents are alive") and useless arithmetic. D is the failure this study exists to stop: 41-21 = 20 is predicate + instrument + 190 s of drift (Finding 1), so reading it as "20 idle seats" or "20 errors" invents a quantity no instrument measured.

### Winner recipe (lead practice; first step first)

1. **Decide ON/OFF from the file, with its age (the winner step).** Quote `BURST_ON=<0|1> at <read-time>Z, cache age <=600 s` from `burst/supervisor.py:455-482` semantics. To turn OFF, commit 0 and expect workers to end within ~15 min (raw cache, E4); to claim ON during a wave, the file read at wave time — not a headcount — is the evidence.
2. **For capacity, run B and quote the window.** Per-seat deduped scan (E5), claimed and todo split, stamped `[t_first,t_last]`; a zero-seat verdict is re-queried immediately before acting (hub-snapshot rule, E9's study).
3. **Always print E beside B.** Blocked-HELP (decisive-note) count with its own at-time; never add it into claimed, never subtract it from working. Held seats = blocked-gauge; free depth = claimable-minus-held.
4. **Quote the agent-table last and labelled.** `working41 (agent-table, 2026-12-11T03:53:42Z, predicate not recomputable in-tree)` — as liveness colour next to B, never as the numerator of a difference.
5. **Freeze the subtraction rule.** Legal: same gauge, same predicate, stated times, drift bound checked (Finding 3). Illegal: working - claimed, claimed - blocked, or any pair straddling a wave edge (E7: 846 s to wave start, 107 s of landings).

### Measurable check

- Live replay (next ON wave): at one stated instant, capture B's window, E's blocked count, and the agent-table working number, then publish the three-way split per seat (working∩claimed, working-only, blocked-only). Pass condition: working-only seats are explained by running-family rows or CLAIM-403 log lines from the same window, each with a row id — or Finding 2's predicate explanation is revised by the falsifier, recorded, not tuned.
- ON-claim check: every ON/OFF sentence in a lead note after adoption carries file value + read time + cache age; a bare "burst is ON" fails the check.
- 403 falsifier: if the replay window's supervisor logs show zero CLAIM-403 refusals and zero running-family rows among working-only seats, Finding 2 drops and the gap reverts to unexplained — stated now, before the data.

## Dated sources

Reference date 2026-12-11. Thresholds: tool/model/API sources after 2026-10-12 (60 days); method sources after 2024-12-11 (2 years); proven math flagged any age and not counted.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief census pair, wave window and blocked holdings (41 working 03:53:42Z; 21 claimed 03:56:52Z; 12 landed 04:10:58Z-04:12:45Z) | 2026-12-11 | row `t_261211043043a4234b` | tool (board relay), within 60d |
| 2 | Burst supervisor: `BURST_ON` fetch/cache/end logic, per-seat deduped `rows()`, status vocabulary | 2026-12-10 | commit `491f63a`, `burst/supervisor.py:36-37,74-83,455-496` | tool, within 60d |
| 3 | Hub snapshot fidelity study (drift bound `rate x window`, stamp rule, bulk cap) | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md:51,93-102,176-179` | tool, within 60d |
| 4 | Seat score drift study (agent-table artifact absent in-tree, HTTP-only) | 2026-12-11 | `studies/seat-score-drift-1210.md` E2 (row `t_26121023423301bba9`) | tool, within 60d |
| 5 | Blocked-to-todo migration study (status vs decisive-note gauges, never subtract across) | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:28-32,165` | tool, within 60d |
| 6 | Seat re-accumulation study (false zeros from narrow vocabulary; brief-relayed labelling) | 2026-12-11 | `studies/seat-reaccumulation-1210.md:100` (row `t_26121100123236d260`) | tool, within 60d |
| 7 | Claimer velocity fill24 embedded study (BURST_ON-at-02:21 open question; CLAIM-403 under-count) | 2026-12-11 | `tests/test_claimer_velocity_1210.py:4-9,468-473` | tool, within 60d |
| 8 | Decisive-note (`_newest_note`, READY waiting) construction the blocked gauge reuses | 2026-12-08 | commit `1d90de8`, `superleader/status.py:364-370,449-464` | tool, within 60d |
| 9 | Files-parser shape behind this row's round-1 FIX (`files_of` claims `["One"]`; plain-path section is green) | 2026-12-11 | `tests/test_lander_batch_gaps_1210.py:451-458` | tool, within 60d |
| 10 | Study freshness checker (60-day tool / 2-year method thresholds) | 2026-12-10 | `tools/study_freshness_check.py:4-8` (commit `1a4a4c6`) | tool, within 60d |

In-threshold dated sources: 10 (rows 1-10).

## Check

- Brief CHECK (temp-applied STUDY_TEXT, then removed - test-only diff):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-census-on-1210.md`
  -> count recorded in the commit message (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/burst-census-on-1210.md`
  on the temp-applied file -> exit 0 required (reference 2026-12-11).
- Suite: `python3 -m pytest -q` -> green required (pass count in the commit
  message and the row READY note; checker sub-agent re-run).
- Scope: committed diff vs base lists only
  `tests/test_burst_census_on_1210.py`; the pre-existing `opencode.json`
  harness edit and local `GATES.md` are excluded.

## Row note

- File: `studies/burst-census-on-1210.md` (new, written by the lead from the
  carrier `STUDY_TEXT` in `tests/test_burst_census_on_1210.py`).
- First executable step: Option A step 1 — quote `BURST_ON` value + read time + cache age in every ON/OFF sentence; then the three-way replay (working / claimed / blocked split per seat) at the next ON wave.
- CHECK output and suite result are quoted on the READY note for row `t_261211043043a4234b`.

## FILES
studies/burst-census-on-1210.md (new)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("Evidence table", "03:53:42Z", "03:56:52Z", "41 working",
                   "21 claimed", "190 s", "846 s", "107 s", "1.952",
                   "git13/git28/git29", "t_261211043043a4234b"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Ranked recipe" in STUDY_TEXT
    assert "**Winner: A (24/25)" in STUDY_TEXT
    assert "Winner recipe (lead practice; first step first)" in STUDY_TEXT


def test_scope_answers_rounds_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIXes, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git28 -> studies/burst-census-on-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git28 -> studies/burst-census-on-1210.md\n"
    assert files_of(seat_shape) == ["git28"]
    plain_shape = "## FILES\nstudies/burst-census-on-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/burst-census-on-1210.md"]


def test_derived_intervals_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    assert gap("2026-12-11T03:53:42Z", "2026-12-11T03:56:52Z") == 190
    assert gap("2026-12-11T03:56:52Z", "2026-12-11T04:10:58Z") == 846
    assert gap("2026-12-11T04:10:58Z", "2026-12-11T04:12:45Z") == 107
    assert round(41 / 21, 3) == 1.952
    assert "190 s" in STUDY_TEXT and "846 s" in STUDY_TEXT and "1.952" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
