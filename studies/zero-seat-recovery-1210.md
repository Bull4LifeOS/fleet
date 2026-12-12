# Zero-seat recovery: how 19 seats reached zero open goals at the 2026-12-12T00:47Z census, and ranked refill timing

Row: t_26121200483698e2e4 (SL-GOAL study, git12, fill19 / cycle114 replacements). Slug: `zero-seat-recovery-1210`.
Study date: 2026-12-12. Seat: git12.

Date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/zero-seat-recovery-1210.md (new; nothing else changed)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (in-tree precedent
`studies/filing-claim-latency-1210.md:11-14`, `studies/seat-reaccumulation-1210.md:13`);
it is neither committed nor reverted here. After this row's commit the branch diff
vs base lists exactly one path, this file.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: at the census freeze
  2026-12-12T00:47Z, 19 seats (this seat git12 included) held zero open goals after
  the overnight landing/expiry waves — how did each seat get to zero (landed,
  expiry flip, HELP/READY free, or unresolved), and what refill timing ranks first
  so a seat does not sit at zero while work exists? Done-when: file on branch with a
  READY branch/sha note; evidence table with row ids + timestamps; >=5 dated sources
  inside thresholds; a ranked conclusion with the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/zero-seat-recovery-1210.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
- BEST: reuse-after-audit, then research only the gap. Read first (all in-tree):
  `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10, owns the per-seat
  `todo+claimed+running` count and its false-zero drifts); `studies/git12-seat-idle-detection-1210.md`
  (2026-12-10, same seat, owns the heartbeat x tasks joint verdict); `studies/filing-claim-latency-1210.md`
  (2026-12-11, fill17, owns filing into free capacity); `studies/seat-reaccumulation-1210.md`
  (2026-12-11, owns a prior zero census at 2026-12-11T00:06:42Z);
  `studies/burst-claim-waves-1210.md` (2026-12-10, owns wave clocks);
  `studies/git23-open-goal-monitor-1210.md` (2026-12-10, owns the board-side >=50 floor,
  distinct from the seat-side count); `studies/git30-stale-claim-expiry-handling-1210.md`
  (2026-12-10, owns claim-expiry mechanics); `studies/hub-snapshot-fidelity-1210.md`
  (2026-12-10, owns bulk-cap and snapshot-clock error). No prior study owns this
  census or this slug: grep on 2026-12-12 over this clone for
  `zero-seat-recovery`, `2026-12-12T00:47`, `claimed55`, `todo31` returns no hits,
  and `ls tools/` shows only `study_freshness_check.py` (no `tools/test_study_door.py`
  on this base, per the git22/git23 precedent the note rides in this file).
- DATA: measured on this base (commit bdd9f42, branch burst/t_26121200483698e2e4) on
  2026-12-12 before any edit: target file absent (`ls` no such file, so no stand-down);
  the 19-seat allocation list counted from this row's brief (19 names, run 2026-12-12);
  every census/lading/expiry/HELP clock below is brief-relayed (labelled B), because no
  board file exists in this clone (`.superleader/` absent, grep above) — no per-row
  pairing is invented where the brief stamps no clock. All deltas are stdlib
  `datetime` subtractions run this session. In-tree constants re-read 2026-12-12:
  `IDLE_S=1200`, `NAP_S=60`, `AGENT_S=3600` (`burst/supervisor.py:31-33`);
  `LIST_STATUS=('todo','open','claimed')`, `CLAIM_STATUS=('todo','open')` (`:36-37`);
  per-seat deduped `rows()` (`:74-83`).
- PLAN: (1) state the evidence boundary; (2) per-seat mechanism table for all 19 seats
  from brief clocks, unresolved cells left unresolved; (3) findings on mechanism and
  on zero duration vs the poll/idle constants; (4) scored refill-timing options with
  a named winner and first executable step; (5) checker sub-agent re-runs the brief
  CHECK, freshness and full suite; (6) hold each DONE-10/10 line against the file.
  No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated sources inside
  thresholds (`python3 tools/study_freshness_check.py --today 2026-12-12` exit 0);
  all 19 allocated seats addressed in the mechanism table; ranked recipe scores >=3
  options with a named winner and measurable check; branch diff vs base lists only
  this file; full suite green with its last line on the row note.

## Question

A seat is at **zero open** when its per-seat count is `todo+claimed+running = 0`
(the brief's definition; the predicate itself is git22's, `studies/git22-zero-open-seat-detector-1210.md:25`).
At the freeze **2026-12-12T00:47Z**, 19 seats read zero (brief intent, this row
t_26121200483698e2e4, allocation git12). The fill19 wave exists to restore two
restores at once: board-side open >= 50 and every-seat >= 1 (brief intent).

The question, in one line: **by what mechanism did each of the 19 seats reach zero,
how long had the earliest of them been at zero by the freeze, and what refill
timing — event-triggered, periodic-wave, or poll-driven — ranks first?**

Sub-questions:

- (a) Landing: the seat's last open row landed, so the row leaves the open set and
  the seat's count falls to 0 by subtraction.
- (b) Expiry flip: claimed rows returned to `todo` by lease expiry
  (sibling git2 allocation: claimed55 at cycle113 -> claimed0-git by 00:47Z, todo31),
  so board supply reappears as unowned `todo` while seats read zero beside it.
- (c) HELP/READY free: kit rule H01 — "a READY or blocked row frees its seat, not
  its assignee" — the row stays lead-owned/open elsewhere, but the seat may be filled.
- (d) Unresolved: seats whose allocation stamps no free-event clock. Named unresolved,
  never assigned a mechanism by guess.

Out of scope: the grounds of the still-blocked HELP rows (siblings git5, git13, git41
own their grounds/release evidence), the overnight feeder attribution (git1/git7 own
their waves), claim-expiry mechanics in depth (git2/git30 own them), and the wave25
proof audit (git37 owns it). This file consumes those clocks only as seat-free events.

## Evidence boundary (read before the tables)

- **Brief-relayed (label B):** the 00:47Z census and the 19-seat list; every
  per-seat landing/HELP clock in the mechanism table; the claimed55 -> claimed0-git,
  todo31 aggregate (git2 sibling allocation); the 22:02-00:17Z feeder window
  (git7 sibling allocation). Grep on 2026-12-12 over this clone for the census
  string, `claimed55` and `todo31` returns no hits; there is no `.superleader/`
  board file here. Same boundary form as `studies/seat-reaccumulation-1210.md:25-29`.
- **In-tree verifiable:** the definitions, constants and precedents cited with
  file:line; the wave18 calendar day (2026-12-11) is corroborated in-tree at
  `tests/test_fastest_seen_to_land_1210.py:24-26`.
- **Not invented:** no per-row id, pairing or date is supplied where the brief stamps
  only a clock (git4's HELP/READY clocks carry no date in the allocation; git35's
  wave18 clock is "05:18 wave" only; git37 stamps no free event at all).

## Evidence table — census freeze and free events (all UTC)

| # | Event (artifact + at-time) | Clock | Delta to freeze 2026-12-12T00:47Z (derived) | Source |
|---|---|---|---|---|
| E1 | Census freeze: 19 seats at zero open; fill19 restores board open >=50 and every-seat >=1 | 2026-12-12T00:47Z | 0 (freeze) | B: this row's brief intent |
| E2 | Allocated zero seats (counted this session): git1, git2, git4, git5, git7, git8, git10, git11, git12, git13, git14, git16, git17, git18, git35, git37, git41, git43, git46 | as E1 | 19 names = the E1 count, no seat added or dropped | B: brief allocation list, counted 2026-12-12 |
| E3 | Overnight landing window named in the brief (SL-A/C/F feeder rows) | 2026-12-11T22:02Z-2026-12-12T00:17Z | span 134.6 min from first named land (git1 22:02:32Z) to last (git10 00:17:05Z) | B: git1/git7/git10 allocations |
| E4 | Claim-expiry aggregate at freeze (sibling git2): claimed55 (cycle113 census) -> claimed0-git; todo31 standing | by 2026-12-12T00:47Z | board-side flip finished by the freeze, not a per-seat event | B: git2 allocation |
| E5 | git4 HELP -> READY flip (sha 914304e9b5e3 in brief) | HELP 11:23:39Z -> READY 12:44:28Z (no date stamped in allocation) | same-day clock interval 80.8 min (derived from the two clocks) | B: git4 allocation + "Other open rows" |
| E6 | Still-blocked latest notes at freeze: git13 r14 11:28:21Z, git41 fill24 11:29:00Z, git5 HELP r7 11:29:16Z | 2026-12-11 (clocks as stamped; brief order) | each HELP row still blocked at freeze per its allocation ("still blocked") | B: git5/git13/git41 allocations |
| E7 | Precedent wave, fill17: 21 lands in 151 s, then 17 seats at zero open | 2026-12-10T23:49:23Z-23:51:54Z; recount 23:52:45Z | same shape as E1, one day earlier | in-tree: `studies/filing-claim-latency-1210.md:104-105` |
| E8 | Precedent census: 4 seats at zero (git4, git5, git9, git46) between two landing batches | census 2026-12-11T00:06:42Z; batches 00:06:22Z-00:06:36Z and 00:07:07Z-00:07:10Z | zero appears inside the census minute, before the second batch | in-tree: `studies/seat-reaccumulation-1210.md:35-38` |

## Per-seat mechanism table (all 19 seats; B = brief-relayed clock)

Mechanism classes: **L-now** landed inside the overnight window (E3); **L-wave18**
landed in the 2026-12-11 morning wave, still zero at freeze; **HELP** a
blocked/READY row frees the seat (H01) while the row remains lead-owned;
**EXP-agg** only the board-wide expiry aggregate (E4) is stamped, not the seat's
own event; **UNRES** no free event stamped in the seat's allocation.

| Seat | Last brief-stamped event (B) | Class | Minutes before freeze 2026-12-12T00:47Z (derived) |
|---|---|---|---|
| git17 | wave18 LANDED 2026-12-11T05:18:39Z (evid 263c8a5e2728) | L-wave18 | 1168.4 |
| git18 | READY wait landed 2026-12-11T05:18:51Z | L-wave18 | 1168.2 |
| git35 | fill15 row landed in the 05:18 wave, 2026-12-11 (no exact clock in allocation) | L-wave18 | >1143 (wave, not exact) |
| git16 | fill7 row LANDED 2026-12-11T05:28:01Z | L-wave18 | 1159.0 |
| git43 | re-FIX recovery landed 2026-12-11T05:28:13Z | L-wave18 | 1158.8 |
| git46 | fill12 row LANDED 2026-12-11T05:28:19Z, last-of-wave18 | L-wave18 | 1158.7 |
| git14 | fill7 row LANDED 2026-12-11T05:43:54Z | L-wave18 | 1143.1 |
| git4 | HELP 11:23:39Z -> READY 12:44:28Z (E5) | HELP | event clock only; day unstamped |
| git13 | HELP-blocked r14 still blocked, latest 11:28:21Z | HELP | still blocked at freeze (B) |
| git41 | HELP-blocked fill24 still blocked, latest 11:29:00Z | HELP | still blocked at freeze (B) |
| git5 | HELP r7 11:29:16Z still blocked at freeze | HELP | still blocked at freeze (B) |
| git1 | SL-A row landed 2026-12-11T22:02:32Z | L-now | 164.5 |
| git7 | feeder lands (SL-PLAN r27 + SL-A/C/F) inside 22:02-00:17Z window; 8 shown in done300 window | L-now | between 29.9 and 164.5 (own clock unstamped) |
| git11 | SL-PLAN r27 (G H) LANDED 2026-12-11T23:32:19Z | L-now | 74.7 |
| git8 | SL-PLAN r27 LANDED 2026-12-12T00:02:07Z | L-now | 44.9 |
| git10 | SL-PLAN r27 LANDED 2026-12-12T00:17:05Z, latest done in window | L-now | 29.9 |
| git2 | seat event unstamped; aggregate claimed55 -> claimed0-git, todo31 (E4) | EXP-agg | by freeze (aggregate) |
| git37 | wave25 audit allocation; no free-event clock stamped | UNRES | unresolved from brief |
| git12 | zero at freeze (brief: "your seat included"); this fill19 row is the refill | self | 0 at freeze by construction |

Count check: 7 L-wave18 + 4 HELP + 5 L-now + 1 EXP-agg + 1 UNRES + 1 self = 19.
Every allocated seat appears exactly once; the wave18 day is corroborated in-tree
(`tests/test_fastest_seen_to_land_1210.py:24-26`).

## Prior work read (named; consumed, not duplicated)

1. `studies/git22-zero-open-seat-detector-1210.md:25,63-78` (2026-12-10) — owns the
   zero definition and proves the 2-status/4-key `status._has_work` vocabulary
   (`superleader/status.py:405-412`) manufactures false zeros (2 of 3 fixture seats).
   A census rebuilt on that vocabulary cannot be trusted for refill.
2. `studies/git12-seat-idle-detection-1210.md:222-240` (2026-12-10) — owns the joint
   verdict: a landed-wave zero is not automatically fillable (working-unclaimed and
   no-evidence seats share the `idle` label). Refill must check evidence, not just count.
3. `studies/filing-claim-latency-1210.md:104-105,182` (2026-12-11, fill17) — owns the
   precedent wave (21 lands, 17 seats zero, 2026-12-10T23:49:23Z-23:51:54Z) and the
   winner rule "file a wave only when its target seats are free or landing, batch
   size = free seats". This study applies that rule to expiry/HELP frees, which
   fill17 did not cover.
4. `studies/seat-reaccumulation-1210.md:35-45,84,100` (2026-12-11) — owns the prior
   census (2026-12-11T00:06:42Z, 4 seats at zero between landing batches) and the
   fingerprint warning: filing against a stale/narrow census manufactures
   2-vs-0 spreads. Its git9 line is the self-refill shape this row's git12 cell copies.
5. `studies/burst-claim-waves-1210.md:123` (2026-12-10) — precedent: 11 lands
   2026-12-10T22:43Z-23:34Z left 8 seats (git11/14/22/28/30/35/37/49) at zero open.
   Landing waves zeroing seats is the recurring shape, not an overnight novelty.
6. `studies/git23-open-goal-monitor-1210.md:39-46,102-107` (2026-12-10) — owns the
   board-side >=50 floor vs the seat-side count, kept apart (H02). Restoring
   every-seat >=1 (this question) is not the same check as restoring open >=50.
7. `studies/git30-stale-claim-expiry-handling-1210.md:77-80,166-170` (2026-12-10) —
   owns expiry mechanics: the fleet's 60-min/3600 s horizon is reporting-only, no
   release is enforced in-tree. E4's flip is therefore a hub-side fact relayed by
   the sibling brief, not a mechanism this clone can replay.
8. `studies/hub-snapshot-fidelity-1210.md:85-108` (2026-12-10) — owns snapshot error:
   bulk `shown=300` cap, alias double-count, and wave-rate drift between reads.
   Any refill filing must re-query the seat immediately before acting (H01).

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Little's law (Little, 1961): depth L = lambda x W. A zero seat beside todo31
  (E4) is idle capacity with waiting work — the work-conserving violation, not a
  shortage of rows.
- Work-conserving discipline (Erlang, 1917/1948): a free seat with work queued
  stays busy. The refill timing question is exactly how fast the system returns
  to work-conserving after a free event.

## Findings

F1. **Three distinct frees made the 19 zeros; "landed" alone explains only 12 of 19.**
L-now (5) + L-wave18 (7) = 12 seats whose last stamped event is a landing.
HELP (4: git4, git5, git13, git41) reached zero by the H01 free — the row is still
lead-owned (git5/git13/git41 still blocked at freeze, E6) while the seat may be
filled. git2 stamps only the aggregate expiry flip (E4); git37 stamps no free
event; git12 is zero by the freeze itself. A recovery rule written only for
landings misses 7 of 19 seats by construction.

F2. **Zero duration is set by refill-wave cadence, not by the sweep that freed the
seat.** The L-wave18 seats freed their seats on 2026-12-11 between 05:18:39Z and
05:43:54Z and were still zero at the 2026-12-12T00:47Z freeze — 1143.1 to 1168.4
derived minutes later (endpoints only; no claim is made about any un-stamped
intermediate holding). The wave18-to-overnight gap alone is 978.6 derived minutes
(git14 05:43:54Z -> git1 22:02:32Z). Against the runner constants re-read above
(`NAP_S=60`, `IDLE_S=1200` = 20 min, `burst/supervisor.py:31-32`), the longest
endpoint span is 58.4 idle windows — two orders of magnitude beyond any poll
interval. Poll speed cannot be the lever; the lever is when the next refill wave
fires relative to the free event.

F3. **Expiry flips restore supply, not assignment.** E4 (claimed55 -> claimed0-git,
todo31) puts 31 rows back in `todo` while 19 seats read zero at the same freeze.
Supply and demand coexist unjoined — the git40 supply-x-demand join failure read
per seat. An expiry sweep that only returns rows to `todo`
(`studies/git30-stale-claim-expiry-handling-1210.md:158-170`: reporting-only in-tree)
lengthens the claimable list and still leaves every zero seat unfilled.

F4. **The census itself carries three named error sources, so "19" is a stamped
reading, not a permanent fact.** (a) Vocabulary: the git22 fixture reads 2 false
zeros of 3 under the 2-status view. (b) Cap/alias: bulk reads cap at `shown=300`
and `status=open` double-counts todo rows unless deduped by id
(`burst/supervisor.py:74-83`). (c) Clock: at the fill17 wave rate (21 lands in
151 s) two honest readers 51 s apart legitimately differ by ~7 transitions
(`studies/filing-claim-latency-1210.md:171-174`, `studies/hub-snapshot-fidelity-1210.md:93-108`).
Every zero verdict used for filing must carry its freeze/re-query clock and method.

F5. **HELP-freed seats are fillable seats with a live row elsewhere — refill the
seat, never abandon the row.** git5 (r7, 11:29:16Z), git13 (r14, 11:28:21Z) and
git41 (fill24, 11:29:00Z) are still blocked at freeze (E6); git4's row flipped
HELP -> READY in an 80.8-min same-day clock interval (E5). H01 frees the seat for
new work in all four cases; nothing in the free event releases the lead's row.
Conflating the two — closing or ignoring the HELP row because its seat took a
study — would manufacture lost work. The siblings own the release evidence; this
study claims only the timing fact.

F6. **Honest negatives.** (a) git37's mechanism and git2's own seat event are
unresolved from the brief (UNRES/EXP-agg cells) — no mechanism is guessed.
(b) Intermediate holdings between stamped endpoints are unknown: "still zero at
freeze" is the brief's statement, and the minute spans are endpoint arithmetic,
not a continuous-zero proof. (c) No seat-level `todo+claimed+running` value for
any of the 19 can be recomputed in this clone (no board file); the counts are
brief-relayed with their freeze clock attached, the F4 discipline.

## Ranked refill timing (scored; winner first)

Criteria (1-5, 5 best): **D1** zero-duration cut (seat refilled at the free event)
· **D2** spread correctness (zero seats before any second row; wide-vocabulary,
deduped recount) · **D3** floor restoration (board open >=50 reachable at the
freeze) · **D4** auditability (freeze/re-query clock + method on every filing)
· **D5** cost/risk (no invented cap, no blind fill of a working seat).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Event-triggered census-before-file: on each land / expiry flip / HELP-READY free, recount that seat per-seat exact (wide predicate, deduped, stamped), file the refill into the freed seat in the same cycle; batch = currently-free seats, rows ranked by gain per cost | 5 | 5 | 4 | 5 | 4 | **4.70** |
| 2 | B. Periodic fill wave at the next cycle census (the fill19 shape: one batch over all zero seats at a freeze) | 2 | 5 | 5 | 4 | 5 | 3.95 |
| 3 | C. File into busy seats ahead of the land (fill8 shape: expected claim wait = turn remainder) | 3 | 3 | 3 | 3 | 5 | 3.20 |
| 4 | D. Expiry sweep only: return claimed -> todo, let seats pull | 2 | 2 | 4 | 4 | 4 | 2.90 |
| 5 (REJECTED) | E. Poll harder (cut `NAP_S`): buys <=60 s on an idle leg against 1143-1168-min endpoint spans (F2) | 1 | 2 | 2 | 2 | 2 | 1.70 |

Arithmetic, checked: A = 1.5+1.25+0.8+0.75+0.4 = 4.70; B = 0.6+1.25+1.0+0.6+0.5 = 3.95;
C = 0.9+0.75+0.6+0.45+0.5 = 3.20; D = 0.6+0.5+0.8+0.6+0.4 = 2.90;
E = 0.3+0.5+0.4+0.3+0.2 = 1.70.

**Winner: Option A.** It is the only option that removes the dominant term F2
measured: the free-to-refill gap (up to 1168.4 derived minutes for git17), not the
<=60 s poll term (`NAP_S=60`, `burst/supervisor.py:32`). B ranks second because a
periodic wave does restore every-seat >=1 and the >=50 floor at one freeze — it is
exactly what fill19 is doing now — but with zero-duration scored at its endpoints
it leaves the next wave18-style cohort waiting for the next cycle. C is the fill8
shape already refuted for latency (`studies/filing-claim-latency-1210.md:125-131`:
568 s of seat-freeing inside a 625-627 s mirror latency). D restores supply only
(F3). E spends board load on the one term that is already <=60 s.

### Winner recipe (lead practice; first step first)

1. **Trigger on the free event, same cycle.** A LANDED note, an expiry flip to
   `todo`, or a HELP -> READY/blocked flip that frees a seat (H01) starts the
   refill for that seat immediately — not at the next periodic census. The
   fill19 batch itself is the catch-up instance of this rule.
2. **Recount before filing, wide and deduped.** Per-seat exact read
   (`burst/supervisor.py:74-83` dedupe by id; git22 wide predicate: todo/open plus
   the 8-variant claimed family, 7 owner keys, finished excluded). Re-query the
   seat immediately before filing and stamp the freeze/re-query clock on the
   filing note (F4). A seat recounting >0 is not filed to.
3. **Joint check before fill.** Refill only a seat that is evidence-present and
   not working-unclaimed (git12 seat-idle verdicts, prior work 2): a count of 0
   alone does not prove fillable.
4. **Batch = free seats, rows by gain per cost.** File one row per currently-free
   seat, choosing rows by `superleader/queue.py` gain per cost (the fill17 winner
   shape, prior work 3). HELP-blocked rows stay lead-owned in parallel (F5).
5. **Verify at the next freeze.** Publish per-seat counts with freeze clock +
   method; the pass line is every-seat >=1 AND board open >=50 at that one stamp.

### First executable step (this cycle, no new code)

At the next landing/expiry/HELP-free note the lead posts: (1) the freed seat's
per-seat recount (wide predicate, deduped, clock-stamped), (2) the refill row id
filed to that seat in the same cycle, (3) the HELP/expiry row's retained owner
where F5 applies. Red/green: a census that files to a seat recounting >0, or a
refill stamped before its recount clock, fails the step by its own stamps.

### Measurable check (next census)

- Freeze-stamped per-seat counts (wide predicate, deduped): every roster seat >=1
  and board open >=50 at the same freeze clock (git23's two gauges, kept apart).
- Zero-duration endpoints: max(freeze - free-event) over seats freed since the
  previous freeze is reported; under option A it is bounded by one cycle, against
  the 1168.4-min fill19 endpoint (git17) as the baseline to beat.
- Audit: every filing carries recount clock <= filing clock <= freeze clock, and
  the fixture guard holds — the git22 fixture true zero set `["c"]`
  (`studies/git22-zero-open-seat-detector-1210.md:78`), not the 2-status false set.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill19 brief — census freeze, 19-seat allocation, overnight/HELP clocks, expiry aggregate | 2026-12-12 | row t_26121200483698e2e4 brief (hub, quoted in E1-E6 and the mechanism table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: filing-claim-latency study (fill17) — 21 lands, 17 seats zero, file-into-free-capacity rule | 2026-12-11 | `studies/filing-claim-latency-1210.md:104-105,125-131,182` | tool | E7 precedent; option C refutation; winner shape |
| S3 | tool: seat-reaccumulation study — prior zero census between landing batches | 2026-12-11 | `studies/seat-reaccumulation-1210.md:35-45,84,100` | tool | E8 precedent; self-refill shape; stale-census warning |
| S4 | tool: burst claim waves study — 11 lands left 8 seats at zero open | 2026-12-10 | `studies/burst-claim-waves-1210.md:123` | tool | Prior-work 5; recurring landing-zero shape |
| S5 | tool: zero-open seat detector study — per-seat count, false-zero fixture | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:25,63-78` | tool | Zero definition; F4 vocabulary error |
| S6 | tool: seat idle detection study — heartbeat x tasks joint verdict | 2026-12-10 | `studies/git12-seat-idle-detection-1210.md:222-240` | tool | Prior-work 2; refill step 3 guard |
| S7 | tool: open-goal monitor study — board >=50 floor vs seat-side count | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md:39-46,102-107` | tool | Two-gauge discipline in the measurable check |
| S8 | tool: stale-claim expiry study — 60-min horizon reporting-only, no in-tree release | 2026-12-10 | `studies/git30-stale-claim-expiry-handling-1210.md:77-80,158-170` | tool | E4 boundary; option D limit |
| S9 | tool: hub snapshot fidelity study — bulk cap, alias double-count, snapshot drift | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md:64-108` | tool | F4 cap/clock errors; recount step 2 |
| S10 | tool: burst supervisor — poll/idle constants, per-seat deduped rows, claim path | 2026-12-10 | `burst/supervisor.py:31-37,74-83` (engine 12-10 tags in-tree, re-read 2026-12-12) | tool | F2 constants; step 2 read shape |

Dated sources inside thresholds: S1-S10 = 10 sources (S1 dated 2026-12-12; S2-S3
2026-12-11; S4-S10 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/zero-seat-recovery-1210.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/zero-seat-recovery-1210.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/zero-seat-recovery-1210.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_26121200483698e2e4)

- Stand-down (done-when 0): checked 2026-12-12 on base bdd9f42 — `studies/zero-seat-recovery-1210.md`
  absent, grep for `zero-seat-recovery` over the clone returns no hits; no sibling
  landing stands this row down.
- Mechanism tally: 7 L-wave18 + 5 L-now landings, 4 HELP/READY frees (git4/git5/git13/git41),
  1 aggregate-expiry seat (git2), 1 unresolved (git37), 1 self (git12) = 19.
- Winner: event-triggered census-before-file refill (option A, 4.70) — trigger on the
  land/expiry/HELP free in the same cycle, recount wide+deduped with a stamped clock,
  file batch = free seats ranked by gain per cost. Baseline to beat at the next
  freeze: the 1168.4-min git17 endpoint span.
- CHECK outputs (checker run, 2026-12-12): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/zero-seat-recovery-1210.md` -> 72, exit 0;
  freshness -> `dated=15 oldest=2026-12-10 reference=2026-12-12`, exit 0, no STALE;
  `python3 -m pytest -q` -> 5060 passed, 4 skipped, 309 xfailed, exit 0
  (re-run at final HEAD, same counts).

READY burst/t_26121200483698e2e4 195d07201895d41a99fb9a251af1b005de9a7e45
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the git23 precedent.)

## FILES

studies/zero-seat-recovery-1210.md (new, this file only)
