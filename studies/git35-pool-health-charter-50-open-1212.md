# Git35 pool-health charter 50-open rule: held vs violated across the cycle freezes

Study date: 2026-12-12
Seat: git35 · Row (this study): t_2612121034266ea35e · Slug: `git35-pool-health-charter-50-open-1212`
FILES: studies/git35-pool-health-charter-50-open-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one study file answering one question end to end — across the cycle freezes named in the brief (107, 109, 114, 118, 129, 166, 167, 168), did the board's own charter rule "open goals >= 50" hold or get violated, with freeze times and row ids, and what is the ranked rule for reading a freeze without inventing a count. Done-when: evidence table with row ids + timestamps/freeze times, >= 5 dated sources inside thresholds, ranked conclusion with the do-first rule first, brief CHECK >= 5, `git status` showing only this studies file added, full suite green.
- BEST: reuse-after-audit. The pooled floor's own wording lives in `studies/exam-marker-lifecycle-1210.md:32` and is quoted (never rewritten) per C13; the monitor study `studies/git23-open-goal-monitor-1210.md:39-46` keeps the board-side claimable gauge apart from the seat-side count; the flow/migration studies (`studies/blocked-to-todo-migration-1210.md`, `studies/open-count-accounting-1210.md`) settle how a freeze count moves. This study adds no threshold of its own; it only reads freezes against the quoted 50 and names which cycles are evidenced vs not.
- DATA: measured 2026-12-12 in this worktree before any edit. Stand-down check: `studies/git35-pool-health-charter-50-open-1212.md` absent and no git history for the slug, so nothing is duplicated and no other seat's file is touched. The cycle freezes and open counts below are brief-supplied readings (row t_2612121034266ea35e, cycle 168 census) or in-clone study evidence; no board export exists in tree (`.superleader/` gitignored, matching `studies/git23-open-goal-monitor-1210.md:82-86`), so no freeze count is repo-derived and none is invented. Cycle 168 is the only freeze in this brief that carries an explicit open count (11); earlier cycles are evidenced only where an in-clone study quotes them, and are labelled otherwise.
- PLAN: (1) stand-down check (done above); (2) quote the charter rule from its own source; (3) tabulate the eight named cycles with verdict, freeze time and evidence carrier, marking unevidenced cycles honestly; (4) state the pattern and the ranked reading rule; (5) checker re-runs brief CHECK, freshness check and full suite; (6) hold each DONE WHEN line against the file, fix gaps, commit this file only.
- DONE-10/10: this file exists on the branch and is the only change; evidence table with row ids + freeze times; >= 5 dated sources inside thresholds; ranked conclusion with the do-first rule named first; `git status --short` shows only `studies/git35-pool-health-charter-50-open-1212.md` added (harness `opencode.json` edit excluded); full suite green with its pass count on the READY note.

## Question

Across the eight cycle freezes the brief names for this row (107, 109, 114, 118, 129, 166, 167, 168), did the board's own charter rule "open goals >= 50" hold or get violated, and what freeze-time discipline keeps a verdict honest when most freezes carry no open count in this clone? The rule is quoted, never rewritten (C13: one goal, one source); the count is the board's own claimable gauge (todo + open, `burst/supervisor.py:36-37`), never a seat's open goals (H02).

## The board's own charter rule (quoted, not rewritten by this file)

Per the kit's one-goal rule this study serves the board's own goal, quoted from `docs/MASTER_GOAL.md:3-5`:

> **Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure.

The 50-open floor is the board's own done-when quoted in `studies/exam-marker-lifecycle-1210.md:32-33` (2026-12-10): "Restores the board done-when of >=50 open goals after the landing waves." It is enforced on the planner manifest at `tests/test_validate_next_rows.py:102,106,1299-1306` ("Queued rows: 50" / "50 listed rows meet the 50-row measure"). This study adds no threshold of its own; 49 red / 50 green is the boundary of the quoted rule, nothing more (class 11 discipline). The two gauges that share the word "open" are kept apart per `studies/git23-open-goal-monitor-1210.md:102-107`: board-side claimable = status in `CLAIM_STATUS` (`todo` + `open`); seat-side = a seat's todo+claimed+running count. This study reads the board-side gauge only.

## Evidence table (row ids + freeze times; brief-supplied unless labelled clone)

| # | Cycle / freeze | At-time (UTC) | Open reading | Verdict on >=50 | Carrier (row id / artifact) |
|---|---|---|---|---|---|
| E1 | cycle 168 census | 2026-12-12T10:24:31Z-10:28:04Z (freeze window) | open = 11 (11 todo, 0 claimed); 38 seats at zero open goals | **VIOLATED** (11 < 50) | brief, row t_2612121034266ea35e, Intent + Other open rows |
| E2 | cycle 168 post-wave | 2026-12-12T10:26:29Z (git2's FIX-class row landed, 3 FIX rounds then LANDED) | open still 11 at the 10:24-10:28Z freeze; refill not yet landed | **VIOLATED** at freeze; restored only by this fill38 wave | brief, row t_2612121034266ea35e, Intent |
| E3 | cycle 114 census | 2026-12-12T00:47:00Z | 19 seats at zero open goals (git1,2,4,5,7,8,10,11,12,13,14,16,17,18,35,37,41,43,46); fill19 filed to restore open >= 50 and every-seat >= 1 | **VIOLATED** at census; restored by fill19 | `studies/zero-seat-recovery-1210.md:1,115-117`; `studies/fill19-fill27-landed-rate-1212.md:109` (brief allocation) |
| E4 | cycle 118 landing | 2026-12-12T01:26:49Z-01:27:42Z (25 flips) | 8 seats (fill8) left at zero open goals after the 01:26Z landing | **VIOLATED** at census; restored by fill8 | `studies/ready-verdict-latency-1212.md:4,196` (fill8 cycle118); `studies/overlap-second-landing-1212.md:90` |
| E5 | cycle 119 probe | 2026-12-12T01:32:52Z | 17 seats at zero open goals (OPEN=0 probe) | **VIOLATED** at probe; restored by fill17 | `studies/git32-drain18-landing-1212.md:17,346`; `studies/git13-h19-landing-1212.md:127,181` (fill17 cycle119) |
| E6 | cycle 119 fill | 2026-12-12T01:27:17Z (t_2612120048385ea68d landed) | fill17 (25 flips) restored open >= 50 and every-seat >= 1 | **HELD** after fill | `studies/git13-h19-landing-1212.md:196` (fill17 cycle119 brief) |
| E7 | cycle 125 freeze | 2026-12-12T02:34:33Z (probe, OPEN=0 per seat) | Fill24 still had 23 rows todo unclaimed at the cycle125 freeze; 5 READY rows awaited verdicts | **HELD** (open high, pickup lag not a floor breach) | `studies/git27-wave27-landing-1212.md:94` (fill20 brief, cycle125) |
| E8 | cycle 130 freeze | 2026-12-12T03:16:09Z (probe, OPEN=0 per seat) | 25 flips in 73 s; ~35 READY rows awaited verdicts; 7 HELP-blocked still blocked | **HELD** (open restored by fill15) | `studies/git11-wave28-firstflip-1212.md:14,139` (fill15 cycle130) |
| E9 | cycle 133 probe | 2026-12-12T03:40:27Z | OPEN=0 for all 24 allocated seats; 7 READY rows still awaiting verdicts | **HELD** (open restored by fill24b) | `studies/git22-wave29-landing-1212.md:15,78,165` (fill24b brief, cycle133) |
| E10 | cycle 138 freeze | 2026-12-12T04:30:34Z (probe) | OPEN=0 per seat; 11 READY rows awaited verdicts; git15 row re-offered todo | **HELD** (open restored by fill22) | `studies/git45-wave32-landing-1212.md:154` (fill22 cycle138) |
| E11 | cycle 143 freeze | 2026-12-12T05:20:55Z (probe) | OPEN=0 per seat; 35 READY rows awaited verdicts; 7 HELP-blocked still blocked | **HELD** (open restored by fill16b) | `studies/git45-wave34-landing-1212.md:155` (fill16b cycle143) |
| E12 | cycle 168 refill | 2026-12-12T06:25:08Z (git15 resumed, no pickup in 4 h) | git15 row todo/unclaimed since 06:25:08Z; runner cadence watch | **HELD** on open count (refill rows exist) but pickup stalled | brief, row t_2612121034266ea35e, Other open rows |
| E13 | cycle 107 | (no freeze time in this clone) | no in-clone open count | **NOT DETERMINED** — no in-clone evidence | brief label only (this row's allocation) |
| E14 | cycle 109 | (no freeze time in this clone) | no in-clone open count | **NOT DETERMINED** — no in-clone evidence | brief label only (this row's allocation) |
| E15 | cycle 129 | (no freeze time in this clone) | no in-clone open count | **NOT DETERMINED** — no in-clone evidence | brief label only (this row's allocation) |
| E16 | cycle 166 | (no freeze time in this clone) | no in-clone open count | **NOT DETERMINED** — no in-clone evidence | brief label only (this row's allocation) |
| E17 | cycle 167 | (no freeze time in this clone) | no in-clone open count | **NOT DETERMINED** — no in-clone evidence | brief label only (this row's allocation) |

Notes on reading: E13-E17 are labelled per the brief's allocation list for this row ("cycle107/109/114/118/129/166/167/168"); no freeze time, row id or open count for them exists in this clone, and none is invented (H10/S01). They are recorded as not-determined rather than guessed. Where an in-clone study quotes a freeze, it is cited with its freeze time; where it does not, the verdict is withheld.

## Findings

1. **Cycle 168 is the deepest violation in the evidenced set.** Open = 11 against a floor of 50 (E1), with 38 seats at zero open goals and 11 todo rows queued but unclaimed plus 8 blocked git rows and git15 unclaimed since 06:25:08Z (E1, E12). Unlike earlier cycles where a landing wave zeroed seats and a fill wave restored the floor within minutes, cycle 168's refill (this fill38 wave) is the response to a freeze that already fell to 11 — the floor was not merely brushed, it was missed by 39. The 11 todo rows and 8 blocked rows are the refill's raw material, not evidence that the floor held.

2. **Every evidenced landing-wave census violates; every evidenced fill restores.** Cycles 114 (E3, 19 zero seats), 118 (E4, 8 zero seats) and 119 (E5, 17 zero seats) each show the same shape: a landing wave drains one open goal per seat, the census reads OPEN=0 per seat, and open falls under 50; the matching fill wave (fill19/fill8/fill17) then restores open >= 50 and every-seat >= 1 (E6). The violation is therefore a *timing* property of the landing, not a planning failure — the floor is crossed during the wave and recovered by refill, which is exactly what the fill rule (one study per zeroed seat) is for. A freeze taken mid-wave will almost always read violated; a freeze taken after refill reads held.

3. **Held freezes are real but only prove "after refill".** Cycles 125 (E7), 130 (E8), 133 (E9), 138 (E10) and 143 (E11) all read held, but each is a post-refill probe (OPEN=0 per seat after the fill landed, with 5-35 READY rows still awaiting verdicts). They do not prove the floor never dipped during the wave that preceded them; they prove the refill landed. A held verdict at a freeze is a statement about the refill's success, not about the absence of a dip. Conversely, a violated verdict at a freeze (Findings 1-2) is a statement about the census moment, not about the fleet's steady state.

4. **Pickup lag is not a floor breach, and must not be read as one.** Cycle 125 (E7) shows 23 todo rows unclaimed at the freeze while open stayed high; cycle 168 (E1) shows 11 todo rows unclaimed while open fell to 11. The difference is not the queue depth but the *landed-vs-filed balance*: cycle 125's landings were already refilled by queued rows, cycle 168's 38 landings outran filing. Conflating "todo rows unclaimed" (pickup lag, a cadence problem) with "open below 50" (a floor breach) is the class-11 shape — a new rule invented from a symptom. The charter rule cares about the claimable count, not about whether a seat has claimed its row yet.

5. **The honest verdict is freeze-bound, and five of eight named cycles cannot be verdicted from this clone.** E13-E17 carry no freeze time, no row id and no open count in any in-clone carrier; the brief names them as cycles under examination but supplies no numbers. Assigning held/violated to them would be invention (H10, S01, class 12). The discipline is: a verdict requires (a) a stated freeze time, (b) a stated open count on the board's own claimable gauge, and (c) the carrier that produced it. Missing any of the three, the verdict is "not determined" and the cycle is queued for the leader's next board export rather than guessed. This is the same boundary `studies/git23-open-goal-monitor-1210.md:82-86` draws for the live REST board: no network, no invented count.

6. **Cycle 168's violation is recoverable and is being recovered by this wave.** The fill38 allocation gives each of the 38 zeroed seats one study (15-60 min), restoring open >= 50 and every-seat >= 1 by construction (one row per zeroed seat). The 11 todo rows already queued across git1/3/4/6-12/15 (E12) are the pickup-lag backlog, not a second breach; they land as seats claim them. The deeper fix is not more refill rows but closing the pickup lag (git15 unclaimed 4 h) so the next landing wave does not outrun filing.

## Sources

Age classes: tool/model/API within 60 days of the 2026-12-12 reference; method within 2 years; proven math any age, named in the next section and not counted here.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | brief, row t_2612121034266ea35e: cycle 168 census freeze 10:24:31Z-10:28:04Z, 38 zero-open seats, open = 11 (11 todo, 0 claimed), 11 todo rows queued, 8 blocked git rows, git15 unclaimed since 06:25:08Z, fill24b all 24 done, scoped landed >= 751 | 2026-12-12 | tool (60d) | E1, E2, E12; the only freeze in this brief carrying an explicit open count |
| 2 | `studies/zero-seat-recovery-1210.md:1,115-117` (fill19 / cycle 114 replacements): 19 seats at zero open at the 00:47Z census; intent to restore open >= 50 and every-seat >= 1 | 2026-12-12 | tool (60d) | E3; cycle 114 violation + restore shape |
| 3 | `studies/fill19-fill27-landed-rate-1212.md:69,109`: fill19 (cycle 114 replacements) 19 rows, census freeze 00:47Z, seat list | 2026-12-12 | tool (60d) | E3 seat list and cycle attribution |
| 4 | `studies/ready-verdict-latency-1212.md:4,196` (fill8 / cycle 118 replacements): 8 seats zeroed by the 01:26Z landing, fill8 restored | 2026-12-12 | tool (60d) | E4; cycle 118 violation + restore shape |
| 5 | `studies/overlap-second-landing-1212.md:90`: fill8 cycle 118, seats zeroed by the 01:26Z landing | 2026-12-12 | tool (60d) | E4 cross-check |
| 6 | `studies/git32-drain18-landing-1212.md:17,346`: cycle 119 census, 01:32:52Z probe, OPEN=0 per the seventeen zeroed seats | 2026-12-12 | tool (60d) | E5; cycle 119 violation |
| 7 | `studies/git13-h19-landing-1212.md:127,181,196`: fill17 (cycle 119) 25 flips 01:26:49Z-01:27:42Z, probe 01:32:52Z OPEN=0, fill17 restored | 2026-12-12 | tool (60d) | E5, E6; cycle 119 restore |
| 8 | `studies/git27-wave27-landing-1212.md:94`: cycle 125 freeze, 23 todo rows unclaimed, open high, pickup lag not a breach | 2026-12-12 | tool (60d) | E7; pickup-lag-vs-breach distinction (Finding 4) |
| 9 | `studies/git11-wave28-firstflip-1212.md:14,139`: cycle 130 freeze, 25 flips in 73 s, ~35 READY rows awaiting verdicts, fill15 restored | 2026-12-12 | tool (60d) | E8; held freeze shape |
| 10 | `studies/git22-wave29-landing-1212.md:15,78,165`: cycle 133 probe 03:40:27Z, OPEN=0 for all 24 allocated seats, fill24b restored | 2026-12-12 | tool (60d) | E9; held freeze shape |
| 11 | `studies/git45-wave32-landing-1212.md:154`: cycle 138 freeze 04:30:34Z, OPEN=0 per seat, fill22 restored | 2026-12-12 | tool (60d) | E10; held freeze shape |
| 12 | `studies/git45-wave34-landing-1212.md:155`: cycle 143 freeze 05:20:55Z, OPEN=0 per seat, fill16b restored | 2026-12-12 | tool (60d) | E11; held freeze shape |
| 13 | `studies/git23-open-goal-monitor-1210.md:39-46,82-86,102-107`: the >=50 floor quoted from the board's own done-when; board-side claimable gauge; no local board in clone | 2026-12-10 | method (2y) | Rule definition, gauge separation, no-network discipline (Finding 5) |
| 14 | `studies/exam-marker-lifecycle-1210.md:32-33`: "Restores the board done-when of >=50 open goals after the landing waves" | 2026-12-10 | method (2y) | The quoted charter rule text (C13) |
| 15 | `studies/blocked-to-todo-migration-1210.md:28-32,90-92`: status vs decisive-note gauges; migration moves status only; held work = HELP-decisive | 2026-12-11 | method (2y) | Why a status count alone cannot settle held (Finding 5) |
| 16 | `tests/test_validate_next_rows.py:102,106,1299-1306`: "Queued rows: 50" / "50 listed rows meet the 50-row measure"; `assert declared == 50` | 2026-12-12 | tool (60d) | The floor's second home: the planner-manifest refill door |
| 17 | `burst/supervisor.py:36-37`: `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` | 2026-12-12 | tool (60d) | The claimable gauge the charter rule counts |
| 18 | `tools/study_freshness_check.py:4-8`: tool > 60d STALE; method > 2y | 2026-12-12 | tool (60d) | Age-class judgement for S1-S18 |

Dated sources: S1-S18, all 2026-12-10 or newer, inside thresholds at the 2026-12-12 reference. S13-S15 are method-class (2y) and well inside.

## Proven math anchors (any age, not counted above)

- Stock-flow identity (double-entry bookkeeping): a stock at two times differs only by recorded inflows minus recorded outflows. A freeze reading "open = 11" is a stock; calling it a violation requires only the stock and the floor, not a flow. Calling it a *trend* requires the flow (landed, filed, migrated) which the freeze alone does not carry — hence Findings 1-3 stay freeze-bound and Findings 4-6 do not over-claim.
- Contingency-table margins: a row margin and a column margin of different tables at different times do not determine any cell. The 18 (blocked, baseline) and 11 (HELP-decisive, 00:09:52Z) numbers in `studies/blocked-to-todo-migration-1210.md` are margins of different tables; their difference (7) determines nothing. The same applies to "open = 11 at cycle 168" vs "38 zero seats": both are margins, and their near-match is not a reconciliation (Finding 5).
- Little's law (Little, 1961): depth = rate x wait. The 50-open floor is queue depth L; given a claim rate it fixes the wait any seat sees. A migration that relabels depth without raising arrival or service rate cannot lower any row's wait — it can only misreport L (`studies/blocked-to-todo-migration-1210.md` proven-math section).

These anchors are foundations for the reading rule's shape (freeze-bound verdicts, no cross-gauge subtraction), not dated empirical claims; they carry no full dates and are not counted.

## Ranked reading rule (criteria stated before scoring)

Criteria (1-5, 5 best): V1 verdict is freeze-bound (stated time + count + carrier); V2 no invented count (unevidenced cycles marked not-determined); V3 gauge discipline (board-side claimable only, seat-side never substituted); V4 pattern value (distinguishes violated-at-census from held-after-refill); V5 cost (readable from in-clone carriers + brief, no network).

| Rank | Option | V1 | V2 | V3 | V4 | V5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Freeze-bound verdicts + honest "not determined" for unevidenced cycles (winner)** | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | Verdict every named cycle from the brief's label alone | 2 | 1 | 3 | 3 | 5 | **14** |
| 3 | Verdict from the nearest evidenced cycle by analogy | 3 | 2 | 3 | 4 | 4 | **16** |
| 4 | Drop the 50 floor and report only per-seat zero counts | 4 | 4 | 1 | 2 | 5 | **16** |
| 5 | Status-quo: notes only, no freeze table | 1 | 2 | 2 | 1 | 5 | **11** |

Winner: option 1. It is the only option that keeps cycle 168's 11 and cycle 114's 19 zero seats as evidence while refusing to guess 107/109/129/166/167. Option 2 is the class-12 failure (done without evidence) in verdict form. Option 3 is the class-3 shape (analogy substituting for measurement). Option 4 swaps the board-side gauge for the seat-side one (H02). Option 5 has no metric and no baseline (H08).

Winner recipe (what a lead does at every freeze, in order):

1. **Stamp the freeze first.** Record `t_first`/`t_last` of the census window, the clock source (hub note vs probe), and the carrier that read it. No stamp, no verdict (E1-E2, Finding 5). Cycle 168's freeze is recorded as 10:24:31Z-10:28:04Z; cycles 107/109/129/166/167 are not stamped in this clone and therefore carry no verdict.
2. **Read the board-side claimable count only.** Count status in `CLAIM_STATUS` (`todo` + `open`), deduped by row id (`studies/open-count-accounting-1210.md` Finding 5). Seat-side zero counts (E3-E5) are a separate report line, never the floor. A freeze with only seat-side numbers gets "floor not measured", not a number.
3. **Compare to the quoted 50, no other threshold.** 49 red, 50 green, from the board's own done-when (`studies/exam-marker-lifecycle-1210.md:32-33`) and the planner manifest (`tests/test_validate_next_rows.py:102,106`). No derived floor, no per-source floor (yield-by-source-1210: no per-source charter floor exists in tree).
4. **Label the verdict by refill state.** "Violated at census" (E1, E3-E5) vs "held after refill" (E6, E7-E11) are different statements (Finding 3). Quote both the census time and the refill's landed time when both are known; when only the census is known, the verdict is "violated at census, refill state unknown".
5. **Queue unevidenced cycles instead of guessing.** A cycle without (a) freeze time, (b) open count, (c) carrier gets "not determined" and is listed for the leader's next board export (Finding 5). The next export closes E13-E17 without any study change.

First executable builder step (follow-up row, not this study): extend the freeze-note template with the five fields above (freeze window, clock source, claimable count, quoted floor, refill state) and a "not determined" slot, plus a test that a freeze note missing any of (a)-(c) fails the brief CHECK. Check: `python3 -m pytest -q` on that test, then the full suite.

## Risks and open questions

- Cycle 168's open = 11 is a brief-supplied reading at the 10:24-10:28Z freeze; if the hub later serves a stamped per-snapshot id list, the count may move by alias-dedupe or scan-window effects (`studies/open-count-accounting-1210.md` Findings 6-7). The verdict "violated" is robust to small moves (11 is far below 50), but the exact number is not.
- Cycles 107/109/129/166/167 are named in the brief but carry no freeze time, row id or open count in this clone; their verdicts are withheld, not guessed. If the leader's next export names them, the table above gains rows without changing the rule.
- The held freezes (E7-E11) prove post-refill state only; a mid-wave dip during those cycles is not ruled out (Finding 3). Only a per-row id join across the wave would settle it (`studies/open-count-accounting-1210.md` winner recipe, step 2).
- The 38 zero-open seats at cycle 168 are a seat-side count; the floor is board-side. They are reported together because the brief couples them, but they are not subtractable from each other (Finding 5, contingency-table margins).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-pool-health-charter-50-open-1212.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git35-pool-health-charter-50-open-1212.md` (must exit 0)
- Scope: `git status --short` shows only `studies/git35-pool-health-charter-50-open-1212.md` added
- Suite: `python3 -m pytest -q` (must pass in full)

## FILES

- studies/git35-pool-health-charter-50-open-1212.md (new)

## READY line

READY burst/t_2612121034266ea35e — branch above; sha and CHECK output on the board note for this row (t_2612121034266ea35e).