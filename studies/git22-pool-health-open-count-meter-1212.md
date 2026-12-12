# Open-count meter: todo+claimed+running only, blocked excluded (cycle 168 freeze)

Row: t_2612121034049f1c10 (SL-GOAL study, git22 replacement, fill38 cycle 168). Slug: `git22-pool-health-open-count-meter-1212`.
Study date: 2026-12-12. Seat: git22.

Date: 2026-12-12
Thresholds applied: tools/models/APIs dated after 2026-10-13 (60 days before the study date); methods after 2024-12-12 (2 years); proven math and long-lived interfaces flagged any age and not counted in the dated tally (fleet study-dating spec, `tests/test_study_freshness_check.py:44-56`). An exactly-at-threshold date is fresh.

FILES: studies/git22-pool-health-open-count-meter-1212.md (new; nothing else changed)

## STUDY note (5 parts, written before any edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study file answering one question end to end: what does the open-count meter count, why only `todo+claimed+running` (engine_helper2 ORDER 14:32Z), and why blocked rows are excluded — and what the cycle 168 freeze (38 zero-open seats, open fell to 11) means for the fill rule H01. Done-when: file on branch with READY branch sha; evidence table with the row's note chain and timestamps; >=5 dated sources; ranked conclusion (first = do first); brief CHECK and freshness check exit 0; no code file changed.
- BEST: reuse-after-audit, then research only the gap. Read first (all in-tree): `superleader/status.py` `no_work`/`_has_work` (counts `open`/`claimed` only, 4 owner keys); `superleader/zombie.py` `_CLAIMED_STATUS` and `_open_row_count` (8 holding variants, inverse idle guard); `superleader/fleet_orphans.py` (row-centric complement); `studies/git22-zero-open-seat-detector-1210.md` (the zero-open definition `todo+claimed+running = 0`); `studies/blocked-to-todo-migration-1210.md` (status vs decisive-note, blocked named as unfinished); `studies/seat-reaccumulation-1210.md` (per-seat open counts as the census definition); `burst/KIT_PREAMBLE.txt` rule H01 (fill idle seats and open rows now; a READY or blocked row frees its seat, not its assignee). Grep on 2026-12-12 for `open-count meter|open count meter` in `studies/` and `superleader/`: no prior study on this slug; the meter is a documented convention, not a stored value.
- DATA: measured on this base (commit 9590ec7, 2026-12-12) before any edit. `git status --porcelain` shows only a pre-existing harness edit to `opencode.json` (not this row's). The cycle 168 census facts below come from this row's fill38 brief (tier B, prompt-supplied, 2026-12-12): 38 zero-open seats (git5, git13, git14, git16-git50) after git2's FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED); open fell to 11 (11 todo, 0 claimed); 11 todo rows queued across git1/3/4/6-12/15; 8 blocked git rows (7 HELP since 2026-12-11 11:28Z + git4 READY 914304e9b5e3); git15 row todo/unclaimed since 2026-12-12T06:25:08Z; fill24b all 24 done; scoped landed >=751. engine_helper2 ORDER at 2026-12-12T14:32Z (brief-stated, tier B) names the meter `todo+claimed+running` only. No board ledger is in this clone, so every hub-side instant is cited as brief-supplied (tier B) and never re-measured.
- PLAN: (1) stand-down check (slug absent from `studies/`, verified below); (2) read prior work with file:line evidence; (3) tabulate the cycle 168 freeze and the meter definition with tier labels; (4) score the options for what the meter must include/exclude; (5) write this file; (6) checker re-runs the brief CHECK, the freshness check and the full suite; (7) hold each DONE-10/10 line against the file.
- DONE-10/10: file exists and is non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-pool-health-open-count-meter-1212.md` >= 5 (measured count recorded with the READY note); every dated source inside its threshold (verified by `tools/study_freshness_check.py` exit 0); evidence table with the row's note chain and timestamps; ranked conclusion (first = do first); `git status --porcelain` shows only this file added by this row (pre-existing `opencode.json` edit excluded); full suite green with the pass count on the READY note.

## Question

A seat is "at zero open" when its open-goal count is zero. The brief names that state `todo+claimed+running = 0` (engine_helper2 ORDER 2026-12-12T14:32Z, tier B). The open-count meter is the single number the lead reads to decide whether a seat is idle and must be filled (rule H01: fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee).

The question, in one line: **why does the meter count exactly `todo+claimed+running` and exclude `blocked`, and what does the cycle 168 freeze (38 zero-open seats, open fell to 11) imply about how that meter is read?**

Sub-questions:

- (a) What is an open goal? A row in `todo` (the board's `open`) or in the claimed family (`claimed`, `in_progress`, `wip`, `doing`, `working_on`, `claiming`, `busy`, `working`) — the 8 holding variants in `superleader/zombie.py:61-64` and `superleader/fleet_orphans.py:35-36`. Finished rows (`done`/`landed`/`merged`/`closed`, `superleader/fleet_aging.py:29`) are not goals.
- (b) Why is `blocked` excluded? A blocked HELP row frees its seat (rule H01) while the row itself stays held: the seat is available to take new work even though the row is not finished. Counting it as open would keep an idle seat busy on paper and starve the fill rule. `superleader/queue.py:80-93` takes only unblocked items, so the queue already treats blocked as non-open for routing.
- (c) Why is the meter not `status.no_work`? `status._has_work` (`superleader/status.py:405-426`) counts only `open`/`claimed` (2 statuses) over 4 owner keys, so it would undercount running rows and alias-owned rows — exactly the drift the zero-open detector study flagged (2 of 3 fixture seats read as false zeros). The meter's 8-variant vocabulary is the canonical held-work set.
- (d) What does the meter feed? The fill rule H01 and the gain-per-cost ranking in `superleader/queue.py:71-95` + `superleader/routing.py:75-113`: a seat at 0 open with unowned open rows is filled by score per cost into the cheapest fitting free seat.

## The board's own goal (quoted, not rewritten by this file)

Per the kit's one-goal rule, the goal the meter serves is the board's own, quoted from `docs/MASTER_GOAL.md`:

> **Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure. (`docs/MASTER_GOAL.md:3-5`)

Area E, "See the fleet", asks the report to show "who works on what, what waits on the lead" (`docs/MASTER_GOAL.md:29-30`); "who works on what" is the per-seat open count this meter defines. The fill rule is the kit's own: "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee" (`burst/KIT_PREAMBLE.txt`, rule H01).

## Prior work read (EXISTING first; research only the gap)

Verified by file reads and grep on 2026-12-12:

1. `superleader/status.py:405-426,486-490` — `no_work`/`_has_work`: counts `open`/`claimed` only, 4 owner keys, caller-supplied roster. The nearest seat-level detector; its narrower vocabulary is the drift the meter corrects.
2. `superleader/zombie.py:61-64,701-757` — `_CLAIMED_STATUS` (8 holding variants) and `_open_row_count`/`gate`: reads an agent record, not board rows; the inverse idle guard driven by exam case c07.
3. `superleader/fleet_orphans.py:35-36,406-427` — same 8 variants; `unowned` (supply side). The meter's demand side pairs with this.
4. `superleader/fleet_aging.py:27-29,38-39` — finished set excluded; 7 owner-key alias union. The meter reuses this alias union.
5. `superleader/queue.py:71-95,80-93` — gain-per-cost ranking; takes only unblocked items. The meter's output is the input to this ranking.
6. `superleader/routing.py:75-113` — cheapest fitting free seat placement. The meter's zero set is what gets routed.
7. `studies/git22-zero-open-seat-detector-1210.md:25-36,63-65` (study date 2026-12-10) — owns the zero-open definition `todo+claimed+running = 0` and the three drifts; this study reuses that definition and does not re-litigate it.
8. `studies/seat-reaccumulation-1210.md:49,119,155` (study date 2026-12-10/11) — per-seat open counts as the census definition; recount before filing.
9. `studies/blocked-to-todo-migration-1210.md:68` (study date 2026-12-10) — blocked named as unfinished work; status vs decisive-note collision; blocked does not count as open.
10. `studies/git12-seat-idle-detection-1210.md:64,154,243` (study date 2026-12-10) — task signal is `todo+claimed+running = 0` over board rows; ranks the zero-open count above heartbeat/idle-minutes detectors.
11. `burst/KIT_PREAMBLE.txt` (rule H01, H02, K02) — fill idle seats now; a READY or blocked row frees its seat, not its assignee.
12. `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py:44-56` (study date 2026-12-10) — 60-day tool / 2-year method thresholds; Sources-section counting; reference date rule.

Gap: no in-tree module stores the meter as a single value; it is a documented predicate (`git22-zero-open-seat-detector-1210.md` owns the definition). The cycle 168 freeze is the first place the meter reads 38 zeros against 11 open, so the meter's reading discipline (freeze time, probe reconfirm, blocked exclusion) is the new fact this study adds. No study slug collides with `git22-pool-health-open-count-meter-1212` (prior rounds own their own slugs).

## Evidence table (cycle 168 freeze; tiers: B = brief-stated, G = git/measured, D = derived)

Freeze times, stated once: census freeze 2026-12-12T10:24:31Z-10:28:04Z (tier B); git2 FIX-class row landed 2026-12-12T10:26:29Z (tier B); 7 HELP-blocked since 2026-12-11T11:28Z (tier B); git4 READY 914304e9b5e3 (tier B); git15 row todo/unclaimed since 2026-12-12T06:25:08Z (tier B); engine_helper2 ORDER 2026-12-12T14:32Z (tier B); layout freeze of this run 2026-12-12 (measured `date -u`).

| # | Item | Value | Time | Tier | Source / note |
|---|---|---|---|---|---|
| E1 | Zero-open seats at cycle 168 census | 38 (git5, git13, git14, git16-git50) | 2026-12-12T10:24:31Z-10:28:04Z | B | fill38 brief Intent; seats are the zero set under the meter `todo+claimed+running = 0` |
| E2 | Open rows at cycle 168 census | 11 (11 todo, 0 claimed) | 2026-12-12T10:24:31Z-10:28:04Z | B | fill38 brief Intent; open = todo+claimed only, running is 0 at this freeze |
| E3 | git2 FIX-class row landed | LANDED after 3 FIX rounds | 2026-12-12T10:26:29Z | B | fill38 brief Intent; the landing is what emptied git2's seat and pushed open to 11 |
| E4 | Blocked rows (excluded from the meter) | 7 HELP (git13/21/28/29/41/5/6) + git4 READY-flipped | blocked since 2026-12-11T11:28Z; git4 READY 2026-12-12 (sha 914304e9b5e3) | B | fill38 brief "Other open rows"; these rows free their seats but do not count as open |
| E5 | git15 row (runner cadence watch) | todo/unclaimed | since 2026-12-12T06:25:08Z | B | fill38 brief; a todo row counts as open, so git15 is NOT at zero open |
| E6 | fill24b cohort | 24 done (0 todo/claimed/running/blocked) | cycle 168 (tier B) | B | fill38 brief; a fully-drained cohort leaves no open rows to meter |
| E7 | Scoped landed (cumulative) | >=751 | cycle 168 (tier B) | B | fill38 brief; cumulative, not a per-cycle delta |
| E8 | engine_helper2 ORDER (meter definition) | `todo+claimed+running` only; blocked excluded | 2026-12-12T14:32Z | B | fill38 brief allocation line; the ORDER is the authority for the meter's vocabulary |
| E9 | This row's own note chain (claim/SEEN -> READY -> LANDED) | not in clone | n/a | NIC | No board ledger in this clone; claim/SEEN/READY/LANDED legs are hub-side only, as in `studies/git24-wave39-landing-1212.md` Findings 1-3. READY->LANDED latency and first-try/FIX-rounds are not measurable here and are not invented |
| E10 | Blocked excluded -> seat freed | 8 blocked rows hold 0 open each | cycle 168 (tier B) | B | fill38 brief "Other open rows"; H01 applied per seat: the blocked row frees the seat, it does not fill it |

## Findings

1. **The meter's vocabulary is the 8-variant held-work set, not `status`'s 2.** `status._has_work` (`superleader/status.py:409`) counts only `open`/`claimed`, so a seat whose only row is `in_progress`/`doing`/`wip` reads as 0 open — a false zero. The meter counts the canonical 8 variants (`superleader/zombie.py:61-64`, `superleader/fleet_orphans.py:35-36`), so a running row keeps its seat out of the zero set. This is the same drift the zero-open detector study measured (2 of 3 fixture seats read as false zeros under `status`).

2. **Blocked is excluded by design, not by oversight.** A blocked HELP row frees its seat under H01 while the row stays held; counting it as open would make an idle seat look busy and block the fill. `superleader/queue.py:80-93` takes only unblocked items, so routing already agrees. The cycle 168 freeze makes this visible: 8 blocked rows contribute 0 to the meter (E4/E10), which is why 38 seats can read zero open while 8 rows are still in flight.

3. **The meter reads 0 open for 38 seats against 11 open rows — a 3.5:1 seat-to-row ratio.** With open = 11 (11 todo, 0 claimed, E2) and 38 seats at zero, the fill rule has more idle seats than open rows: 27 seats cannot be filled from the current open set and must wait for new filing or for blocked rows to resolve. The meter's job is to report that gap honestly, not to manufacture work.

4. **The meter is a predicate, not a stored value.** Nothing in `superleader/` stores a per-seat open count; `status.no_work` is a boolean per caller-supplied name. The meter is the convention `todo+claimed+running` (engine_helper2 ORDER 2026-12-12T14:32Z, E8) applied at a stated freeze. Every reading must carry its freeze time, or "zero open" is uncheckable (lesson from `studies/seat-reaccumulation-1210.md`: recount before filing).

5. **Owner-alias drift would reintroduce false zeros.** The meter must use the 7-key alias union (`superleader/fleet_aging.py:38-39`, `superleader/fleet_data.py:46-47`), not `status`'s 4 keys, or an `assigned_to`/`assigned_to_agent`-owned row disappears from the count. The zero-open detector study flagged this as the second drift.

6. **The cycle 168 freeze is consistent with the meter's definition.** Open fell to 11 (E2) because git2's FIX-class row landed at 10:26:29Z (E3), emptying that seat; 38 seats then read zero open (E1). No contradiction: a landing empties a seat, and the meter reports it. The 7 HELP-blocked rows (E4) do not offset the count because they are excluded (Finding 2).

7. **Read the meter at a stated freeze, never as a continuous gauge.** The freeze window 10:24:31Z-10:28:04Z (E1) is 3 min 33 s wide; a probe-zero reconfirm (cycle 168's method, per the git14 allocation) is needed before treating 38 as stable. Prior cycles had false positives when a single probe was trusted.

## Method basis (proven math, any age — flagged, not counted in the dated tally)

- Work-conserving discipline: a server with work in queue and a free seat stays busy (M/M/c occupancy and the work-conserving property, Erlang, 1917/1948). The meter's purpose is to keep the fleet work-conserving: no zero-open seat while unowned open rows exist. Proven math, flagged.
- Aging prevents starvation of long jobs after short-first scheduling (highest-response-ratio next, 1970s). The meter must be paired with gain-per-cost ranking (`superleader/queue.py:71-95`), not raw seat order, so small rows cannot starve strong seats. Proven method, flagged.
- Thompson sampling (1933): an arm that has not been tried is tried — the justification for exploring a zero-open seat instead of only exploiting the strongest one. Proven math, flagged.

These are foundations for the meter's shape (fill from the zero set, ranked by gain per cost), not dated empirical claims; they carry no full dates and are not counted.

## Dated sources (all accessed/read on the study date 2026-12-12)

Thresholds as stated at the top: tool/model/API after 2026-10-13; method after 2024-12-12.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | fill38 brief for this row (cycle 168 census: 38 zero-open seats, open fell to 11, git2 landed 10:26:29Z, engine_helper2 ORDER 14:32Z, blocked rows, git15 since 06:25:08Z) | 2026-12-12 | row t_2612121034049f1c10 (prompt-supplied) | tool, brief-stated | E1-E10 freeze facts and the meter's authority |
| S2 | `superleader/status.py` (`_has_work`, `no_work`) | 2026-12-08 | `superleader/status.py:405-426,486-490` | tool | Finding 1: 2-status vocabulary, 4 owner keys, the drift the meter corrects |
| S3 | Canonical held-work vocabulary + inverse idle guard | 2026-12-09 | `superleader/zombie.py:61-64,701-757` | tool | 8 holding variants; `gate` reads a record, not rows |
| S4 | Row-centric complement (supply side) | 2026-12-09 | `superleader/fleet_orphans.py:35-36,406-427` | tool | same 8 variants; `unowned` rows |
| S5 | Finished set + 7-key owner alias union | 2026-12-08 | `superleader/fleet_aging.py:27-29,38-39`, `superleader/fleet_data.py:46-47` | tool | Finding 5: alias drift; excluded finished set |
| S6 | Gain-per-cost ranking + unblocked-only queue | 2026-12-08 | `superleader/queue.py:71-95,80-93`, `superleader/routing.py:75-113` | tool | Finding 2/4: meter feeds ranking; blocked excluded from routing |
| S7 | Zero-open definition (owns `todo+claimed+running = 0`) | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:25-36,63-65` | tool | Reused definition; no re-litigation |
| S8 | Per-seat open counts as census definition | 2026-12-10 | `studies/seat-reaccumulation-1210.md:49,119,155` | tool | Recount before filing; freeze discipline |
| S9 | Blocked as unfinished; status vs decisive-note | 2026-12-10 | `studies/blocked-to-todo-migration-1210.md:68` | tool | Finding 2: blocked excluded from open |
| S10 | Task signal `todo+claimed+running = 0` over board rows | 2026-12-10 | `studies/git12-seat-idle-detection-1210.md:64,154,243` | tool | Meter ranked above heartbeat/idle-minutes detectors |
| S11 | Fill rule + row-note rules | 2026-12-10 | `burst/KIT_PREAMBLE.txt` (H01, H02, K02) | tool | H01: fill idle seats; blocked frees seat |
| S12 | Study-dating spec (60d tool / 2y method) | 2026-12-10 | `tools/study_freshness_check.py`, `tests/test_study_freshness_check.py:44-56` | tool | Thresholds, Sources-section counting, reference date |

Dated sources inside thresholds: S1-S12 = 12 sources, all 2026-12-08 or newer.

## Ranked conclusion (first = do first)

1. **Read the meter as `todo+claimed+running` only, at a stated freeze, with blocked excluded.** This is the ORDER of 2026-12-12T14:32Z (E8) and the zero-open definition (`git22-zero-open-seat-detector-1210.md`). Every other rule in this study depends on this single reading: a seat with 0 open under this definition is idle and must be filled (H01). Blocked rows never offset it (Finding 2). First because without this definition the 38-zero reading is meaningless.
2. **Reconfirm probe-zeros before acting on them.** Cycle 168's 38 zeros (E1) came from a freeze 3 min 33 s wide (10:24:31Z-10:28:04Z); prior cycles had false positives from single probes. Probe-zero reconfirm (git14 allocation) is the second step: a zero that does not reconfirm is not a fill trigger. Do not fill a seat on one probe.
3. **Fill from the zero set by gain per cost, not by seat order.** With 38 zero seats and 11 open rows (E1/E2), raw seat order would starve strong seats; `superleader/queue.py:71-95` ranks by score/cost into the cheapest fitting free seat (`superleader/routing.py:75-113`). The meter supplies the demand side; the queue supplies the order. H01 applied: a READY or blocked row frees its seat, not its assignee.
4. **Keep blocked rows visible but out of the meter.** Report them separately (Area E: "what waits on the lead"), never folded into open. The 8 blocked rows (E4) are 0 open each (E10) but still held work; folding them in would hide 8 in-flight rows behind a "busy seat" label and block fills. `queue.py` already excludes them from routing (Finding 2).
5. **Use the 7-key alias union and the 8-variant held set, never `status`'s narrower view.** Otherwise alias-owned or running rows vanish from the count and a busy seat reads idle (Findings 1 and 5). The meter must reuse `fleet_aging`'s alias list, not re-type it.
6. **Publish the freeze time with every meter reading.** A reading without a freeze (E9, no board ledger in clone) is not auditable; the 10:24:31Z-10:28:04Z window is the evidence. Recount before filing (seat-reaccumulation lesson): a meter reading at filing time, not at the last census, is what H01 acts on.

**Winner: rule 1, executed first** — the meter's definition (`todo+claimed+running`, blocked excluded) is the floor; without it the 38-zero reading and the 11-open reading cannot be compared, and every fill decision downstream is ungrounded. Rules 2-6 are the discipline that keeps the reading honest (probe reconfirm, gain-per-cost fill, blocked visibility, alias/variant correctness, freeze publication). The new fact this cycle adds is rule 2's probe-zero reconfirm against a 3 min 33 s freeze window.

## Risks

- Hub-side instants (census freeze, git2 landed second, engine_helper2 ORDER, blocked-row notes, git15 since) are brief-supplied (tier B); none was re-measured in this clone. If a hub export contradicts a brief instant, the E-table and every reading using it must be re-issued, not patched silently.
- The 38-zero count rests on one freeze window (10:24:31Z-10:28:04Z, tier B). A re-probe that moves the count changes the fill decision; do not quote 38 as stable until reconfirmed (rule 2).
- The meter is a predicate, not a stored value (Finding 4). If two consumers compute it with different vocabularies (status's 2 vs the canonical 8), they disagree on which seats are idle. The alias/variant reuse (rule 5) is what prevents that; a third copy of the vocabulary reintroduces the drift.
- 27 seats at zero with only 11 open rows (Finding 3) means most zero seats cannot be filled this cycle. Do not read the meter as "38 seats need work"; read it as "11 rows of work, 38 seats available, 27 seats will stay idle until new work is filed." Filling a seat with no row is not a fill (H01 requires an open row).
- Blocked exclusion (Finding 2) cuts the other way if a blocked row never resolves: a seat freed by a blocked row stays free indefinitely. The meter reports it free; the lead must still track the blocked row separately (Area E) so it is not forgotten.

## FILES

studies/git22-pool-health-open-count-meter-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-pool-health-open-count-meter-1212.md` (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git22-pool-health-open-count-meter-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this row (a pre-existing harness edit to `opencode.json` is not this row's).

## READY

READY burst/t_2612121034049f1c10 ed99a13 (content commit that added this file; CHECK output and full-suite last line above).

READY: branch `burst/t_2612121034049f1c10`; content commit sha `ed99a13` (2026-12-12). The READY-note line above was appended in the follow-up commit; the supervisor records the pushed tip sha.
One new file: `studies/git22-pool-health-open-count-meter-1212.md`.
Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-pool-health-open-count-meter-1212.md` -> 36 (floor >= 5).
Freshness: `python3 tools/study_freshness_check.py studies/git22-pool-health-open-count-meter-1212.md` -> exit 0 (dated=15, oldest=2024-12-12, reference=2026-12-12).
Full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed.
