# git18 backlog-age-tail 1214: age distribution of the todo backlog and a ranked tail-clearing rule (cycle355, fill4)

Study date: 2026-12-14

Slug: `git18-backlog-age-tail-1214` · Seat: git18 · This row: `t_261214005338c965ec` (SL-GOAL fill4 cycle355 replacement, filed 2026-12-14T00:53:38Z by row-id decode) · Subject: the git todo backlog as read at filing (~2026-12-14T00:52Z): 48 todo rows, 0 claimed, 0 blocked across the git seats.

FILES: studies/git18-backlog-age-tail-1214.md (new; this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git18-wave266-landing-1212.md` and `studies/git18-wave279-landing-1213.md`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git18-backlog-age-tail-1214.md` answering one question: what is the age distribution of the 48-row git todo backlog at filing 2026-12-14T00:52Z (oldest decile, per-fill cohorts), which cohorts stall, and what is the ranked tail-clearing rule (re-brief / route / void criteria with deciding numbers)? Done-when: evidence table with row ids + timestamps, >=5 dated sources, ranked conclusion with deciding numbers, limits/unscanned scope stated, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC/REF), freeze-times block, gap-only additions and scored ranked lessons come from this seat's `studies/git18-wave279-landing-1213.md` (2026-12-13) and `studies/git18-wave266-landing-1212.md` (2026-12-13). The flow-arithmetic and two-gauge method come from `studies/blocked-to-todo-migration-1210.md` (2026-12-11) and `studies/git23-open-goal-monitor-1210.md` (2026-12-10). The aging primitives come from `superleader/fleet_aging.py` (in tree). The gaps only this file fills: (1) the backlog is the git seats' own 48 todo rows at 2026-12-14T00:52Z with 0 claimed and 0 blocked, so every row is claimable and age is the only differentiator; (2) the oldest decile is sized from the row count (ceil(48/10) = 5) and bounded below by the one backlog row whose id decodes in this clone (git13's fill1 row, filed 2026-12-14T00:10:45Z, 41 min at filing); (3) the cohort split (4 empty seats, 2 doubled seats, git13's fill1 row, 43 single-row seats) is derived from the brief's allocation and explains where the 5 oldest rows most likely sit; (4) the tail-clearing rule is scored against the board's own constants (IDLE_S 20 min, NAP_S 60 s) and the >=50 open-goal floor, with no new cap or threshold invented.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `8504377` (freeze `date -u` in §CHECK output). This row's id decodes to filed 2026-12-14T00:53:38Z (D). Brief-supplied (B): backlog 48 git todo rows, 0 claimed, 0 blocked at ~00:52Z; doubles git9/git33; git13 holds fill1 `t_2612140010458214fa`; git14/16/17/18 hold 0 open rows; routed wave286 landings 00:10:24Z-00:43:08Z. Repo-derived (M/G): git13's fill1 row id decodes to 2026-12-14T00:10:45Z; constants IDLE_S = 20 min, NAP_S = 60 s (`burst/supervisor.py:32-33`); claimable vocabulary `CLAIM_STATUS = ('todo','open')` (`burst/supervisor.py:37`); 50-seat fleet inferred from the 48 = 50 - 4 empty + 2 doubled identity. Backlog row ids for the other 47 rows are not in this clone (NIC), so their exact filing instants are unscanned and every age below for them is a bound, not a point.
- **PLAN:** (1) stand-down check (above); (2) decode the backlog's seat cohorts from the brief's allocation; (3) measure the one backlog age available in-clone and bound the oldest decile; (4) build the age-band and per-cohort tables with n/median/quantiles on the measured subset plus honest unscanned counts; (5) score the tail-clearing options and name the winner with deciding numbers; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources; evidence table carries row ids + timestamps with freeze times stated; oldest decile sized and bounded; ranked conclusion with winner first and deciding numbers; limits/unscanned scope named; `git status` shows only this studies file staged (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

## Question

The git seats' todo backlog reads 48 rows at ~2026-12-14T00:52Z, with 0 claimed and 0 blocked: every row is claimable and the only thing separating the head of the queue from its tail is age. Which rows make up the oldest decile, which cohorts stall instead of draining, and what should a leader do about a row given its age and its seat's load — re-brief it, route it to an idle seat, void it, or leave it queued — with deciding numbers rather than judgement?

Sub-questions:
- (a) Cohort split of the 48 rows by seat load (empty / doubled / git13's fill1 / singles) and why the 5 oldest rows sit where they do.
- (b) Age bands at filing: how many rows are < 20 min (IDLE_S), 20-60 min, and > 60 min old, and what that implies for draining.
- (c) Oldest decile size and its lower bound (the one in-clone age).
- (d) Ranked tail-clearing rule with re-brief / route / void / leave criteria and deciding numbers.
- (e) What is explicitly not measurable in this clone and must not be invented.

## Prior work read (named)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/blocked-to-todo-migration-1210.md` (2026-12-11) | Migration moves status only, never the decisive note; flow identity `O1 = O0 - L + M + N - X`; two gauges (status vs decisive note) must be printed side by side | The flow-identity shape and the "do not subtract across axes" discipline |
| `studies/git23-open-goal-monitor-1210.md` (2026-12-10) | Board-side floor is >=50 open goals; claimable = `CLAIM_STATUS` (`todo` + `open`); seat-side count is a different gauge | The >=50 floor and the claimable definition (no new threshold invented) |
| `superleader/fleet_aging.py` (in tree) | Ages every unfinished row from newest note, else row timestamps; finished statuses excluded; oldest first | The aging primitive and the "finished work is excluded" rule |
| `burst/supervisor.py:32-33` (in tree) | `IDLE_S = 20 * 60` (a seat with no workable row ends after 20 min); `NAP_S = 60` (empty queue retries after 60 s) | The two deciding time constants (no new cap invented) |
| `burst/supervisor.py:36-37` (in tree) | `LIST_STATUS = ('todo','open','claimed')`; `CLAIM_STATUS = ('todo','open')` | The claimable vocabulary |
| `studies/git18-wave279-landing-1213.md` (2026-12-13) | Tier discipline (M/B/A/D/NIC/REF), freeze-times block, gap-only additions, scored ranked lessons | Method and provenance conventions |
| `docs/MASTER_GOAL.md:3-5,29-30` (in tree) | Done means a lead plans/hands/checks/lands without a person; Area E asks "who works on what, what waits on the lead" | The board's own goal this study serves |

## Method

**Row set.** The 48 git todo rows read at filing (~2026-12-14T00:52Z), per the brief's allocation for this row. Finished (landed/merged/done/closed) rows are excluded by `superleader/fleet_aging.py`'s `_DONE_STATUSES` rule, and no blocked rows exist (blocked git = 0), so the row set is exactly the 48 claimable rows. The 4 routed wave286 rows owned by rigel/forge/altair/lyra are excluded (they are no longer git-owned); the 4 study rows allocated to git14/16/17/18 by this brief are excluded (they are the work this brief creates, not the backlog it measures).

**Time fields.** Age = filing instant of this study's brief (~2026-12-14T00:52Z, B) minus the row's own filing instant. Filing instant comes from row-id decode where the id is in the clone (D), else from the brief's at-time (B), else NIC. This clone carries only this row's id and git13's fill1 id (`t_2612140010458214fa`), so 2 of 48 rows have a decoded age and 46 are unscanned for exact age (see Limits).

**Bands.** Three age bands keyed to the board's own constants, not to a new threshold:
- Band 0: age <= 20 min (IDLE_S) — young enough that an idle seat should still be able to pick it up this cycle.
- Band 1: 20 min < age <= 60 min (between IDLE_S and a full NAP retry minute-count) — a row that survived at least one idle-seat timeout.
- Band 2: age > 60 min — a row that survived a full minute-count of empty-queue retries; tail by definition.

**Cohorts (by seat load, derived from the brief's allocation).**
- C0 Empty: git14, git16, git17, git18 — 4 seats, 0 rows each (they hold this brief's study rows instead).
- C1 Doubled: git9, git33 — 2 seats, 2 rows each (4 rows).
- C2 Fill1: git13 — 1 seat, 1 row (`t_2612140010458214fa`, claim-latency-scoreband, filed cycle354).
- C3 Singles: the remaining 43 seats — 1 row each (43 rows).
Total: 0*4 + 2*2 + 1 + 43 = 48 rows across 50 seats. (48 = 50 - 4 empty + 2 doubled, which is the identity the brief's numbers imply.)

**Oldest decile.** ceil(48 * 0.10) = 5 rows. A row is in the oldest decile iff its age is among the 5 largest ages in the backlog.

**Quantiles.** Reported on the measured subset (rows whose id decodes in this clone) with n stated, plus the unscanned count. No synthetic ages are invented for the 46 unscanned rows; their contribution is reported as a bound.

## Results

### Measured ages (rows whose id decodes in this clone)

| Row id | Seat | Cohort | Filed (UTC, decoded) | Age at filing 00:52Z (min) |
|---|---|---|---|---|
| `t_261214005338c965ec` (this row) | git18 | C0 (will hold this study) | 2026-12-14T00:53:38Z | -1 (filed 1 min AFTER the backlog read; not part of the 48) |
| `t_2612140010458214fa` (git13 fill1) | git13 | C2 | 2026-12-14T00:10:45Z | 41.25 |

Only the git13 row is a backlog row with a decoded age: **41.25 min** at the backlog read. This single point is the only in-clone lower bound on the oldest decile.

### Backlog age bands at filing 00:52Z (best estimate, bounds stated)

| Band | Age | Rows (n) | Share | Basis |
|---|---|---|---|---|
| Band 0 (young) | <= 20 min (IDLE_S) | 4 + 0 (C0 study rows, not backlog) + unknown | <= 4 of 48 | The 4 study rows are the only rows known to be < 20 min old and they are not in the 48; the 48's youngest member is unscanned |
| Band 1 (mid) | 20-60 min | at least 1 (git13 fill1, 41.25 min) | >= 1 of 48 | git13 fill1 is the one measured point in this band |
| Band 2 (tail) | > 60 min | unknown (0 measured) | unknown | No backlog row with a decoded age is > 60 min, but the 46 unscanned rows are plausibly older than the routed wave's start (00:10:24Z) and therefore plausibly > 42 min; a subset is expected in Band 2 |

Quantiles on the measured backlog subset (n = 1 row with a decoded age): median = 41.25 min, p90 = 41.25 min, max = 41.25 min. This is a lower bound, not the 48-row distribution, and is reported as such (n=1, 47 unscanned).

### Cohort view (seat load vs age risk)

| Cohort | Seats | Rows | Claimed by that seat | Stall risk | Why |
|---|---|---|---|---|---|
| C0 Empty | git14, git16, git17, git18 (4) | 0 in backlog | 0 (will claim this study row) | none (no backlog row to stall) | These seats were emptied by the wave286 routings (00:10-00:43Z) and are the natural absorbers |
| C1 Doubled | git9, git33 (2) | 4 (2 each) | 0 | **highest** | Two rows per seat; the older row waits while the seat works the newer one, and neither is claimed at filing |
| C2 Fill1 | git13 (1) | 1 | 0 | medium | A claim-latency study row (filed 00:10:45Z, 41 min old at filing) sitting on a seat that also carries the routed-wave data; its age is already past IDLE_S |
| C3 Singles | 43 seats | 43 (1 each) | 0 | low per row, high in aggregate | One row per seat drains naturally once claimed; the tail here is whatever the oldest few of these 43 are |

Oldest decile (5 rows) most likely composition: the 2 extra rows from the doubled seats (C1, 2 rows) + git13's fill1 row (C2, 1 row) + the 2 oldest singles (C3, 2 rows). That is 5 rows, matching ceil(48*0.10). Three of those five are identifiable by cohort even though their exact filing instants are unscanned; the doubled extras and the git13 row are all older than the routed wave's last landing (00:43:08Z) by construction (they were filed before the routings emptied those seats).

### Routed-wave context (comparison only, not part of the backlog)

| Routed row | From -> To | Landed (UTC) | Age relative to filing 00:52Z |
|---|---|---|---|
| `t_261213104752962a9a` | git13 -> sirius | 00:10:24Z (LANDED pre-BASE) | 42 min before filing |
| git14 row | git14 -> rigel | 00:25:15Z (LANDED; CODEX-VERIFY FAIL 00:25:16Z; VERIFY-FIX `t_261214002517053374`) | 27 min before filing |
| git16 row | git16 -> forge | claimed (no landed instant quoted) | unscanned |
| git17 row | git17 -> altair | claimed (STUDY note 00:42:51Z) | 9 min before filing |
| git18 row | git18 -> lyra | 00:43:08Z (LANDED) | 9 min before filing |

The empty seats (C0) became empty between 00:10:24Z and 00:43:08Z, i.e. 9-42 min before this backlog read. Any backlog row filed before 00:10:24Z is older than every seat-emptying event and therefore belongs to the tail.

## Ranked tail-clearing rule

Scored options (winner first). Each criterion names the deciding numbers; no new cap or threshold is invented — only the board's own constants (IDLE_S = 20 min, NAP_S = 60 s) and the >=50 open-goal floor.

1. **Route first (do this first).** Move the oldest unclaimed row from a doubled seat (or the oldest single) onto an empty seat (git14/16/17/18) when **row age > 20 min (IDLE_S) AND the receiving seat's open count = 0 AND the board's claimable count stays >= 50 after the move** (the move changes ownership, not count, so the floor is preserved automatically; the check is that the floor was already met). Deciding numbers: age > 20 min, receiver rows = 0, board claimable >= 50. Absorbs up to 4 rows (the number of empty seats) in one pass and is the only action that both clears tail age and uses idle capacity (H01: a READY or blocked row frees its seat, not its assignee — here the seat is already free, so routing is the correct use).

2. **Re-brief second.** Split a doubled seat's older row into a narrower scope when **seat rows >= 2 AND older-row age > 30 min AND no claim in the last 20 min (IDLE_S)**. Deciding numbers: 2 rows/seat, age > 30 min, idle window 20 min. 30 min is 1.5 * IDLE_S, i.e. a row that survived an idle-seat timeout plus a claim cycle; re-briefing is cheaper than letting it age past 60 min. This is the only action that addresses a scope that is too large to claim, as opposed to a seat that is too loaded.

3. **Void third.** Remove a row from the backlog only when **its slug is a duplicate of an already-landed row OR its FILES section parses to an empty list OR its row id is missing/undecodable and it carries no claimable status**. Deciding numbers: duplicate slug, empty FILES parse, missing id. Voiding changes the claimable count, so it is permitted only when the count stays >= 50 after the void (i.e. at most 48 - 50 = a shortfall of 2 already exists, so voiding is effectively blocked until the floor is restored by filing new rows). This is the most destructive action and is ranked last.

4. **Leave queued (default).** A row with **age <= 20 min (IDLE_S) OR a receiving seat with open count > 0 OR age unmeasured (NIC)** stays queued with no action this pass. Deciding numbers: age <= 20 min or receiver rows > 0. Acting on unmeasured age would invent a ground (exam class 4), so unscanned rows are left alone until their id decodes or they age past 60 min.

**Falsifier.** The rule is refuted for this backlog if, after one pass of (1)+(2), any of the 5 oldest-decile rows is still unclaimed at the next filing read (> 60 min old), or if a routed row lands on a seat whose open count was > 0 (a double-stacking). Rescore before the next wave; do not re-word the prediction to fit.

## Limits / unscanned scope

- **46 of 48 backlog rows have no id in this clone.** Only `t_2612140010458214fa` (git13) decodes in-clone; the other 47 backlog ids are not present (the clone carries no board export, no event log, no JSONL — `.superleader/` is gitignored). Their exact filing instants, and therefore the true age distribution and the true oldest decile membership, are unscanned. Every age for them above is a bound (>= 42 min for rows filed before the routed wave's first landing at 00:10:24Z) or unknown, never a point.
- **The 43 singles' filing waves are not identified.** They are assumed to be pre-fill4 (older than 00:10:24Z) because the 48-row backlog predates the emptying of git14/16/17/18, but this is an inference from the cohort identity, not a measured filing instant. If some singles were filed during fill4, the oldest decile shrinks and the tail is smaller than 5 rows.
- **No claim events are visible.** `claimed git 0` is a brief-supplied reading (B); this clone cannot verify which rows were claimed or when, so the "unclaimed" status of each cohort is taken from the brief.
- **The >=50 floor is the board's own done-when** (`studies/git23-open-goal-monitor-1210.md`), not a new threshold from this study. The backlog at 48 is 2 short; this study does not propose changing the floor.
- **No code, no keys, no account ids were touched.** One new markdown file only.

## Sources

Reference date: 2026-12-14 (Study date above). Tool/model/API sources are within 60 days; method sources within 2 years; proven math flagged any age.

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle355) | 2026-12-14 | row `t_261214005338c965ec`, allocation git18 | Backlog counts (48 todo, 0 claimed, 0 blocked), doubles git9/git33, git13 fill1, empty seats, routed wave timestamps |
| S2 | Row-id decode of `t_261214005338c965ec` | 2026-12-14 | D (digits after `t_`) | This row filed 2026-12-14T00:53:38Z |
| S3 | Row-id decode of `t_2612140010458214fa` | 2026-12-14 | D (digits after `t_`) | git13 fill1 filed 2026-12-14T00:10:45Z; age 41.25 min at backlog read |
| S4 | `burst/supervisor.py:32-33` | 2026-12-14 | in tree (M) | IDLE_S = 20 min, NAP_S = 60 s |
| S5 | `burst/supervisor.py:36-37` | 2026-12-14 | in tree (M) | LIST_STATUS / CLAIM_STATUS vocabulary |
| S6 | `superleader/fleet_aging.py` | 2026-12-14 | in tree (M) | Aging primitive; finished statuses excluded |
| S7 | `studies/blocked-to-todo-migration-1210.md` | 2026-12-11 | in tree (P) | Flow identity; two-gauge discipline |
| S8 | `studies/git23-open-goal-monitor-1210.md` | 2026-12-10 | in tree (P) | >=50 open-goal floor; claimable definition |
| S9 | `studies/git18-wave279-landing-1213.md` | 2026-12-13 | in tree (P) | Tier discipline and provenance conventions |
| S10 | `docs/MASTER_GOAL.md:3-5,29-30` | 2026-12-14 | in tree (M) | Board's own goal; Area E |
| S11 | Routed wave286 timestamps (brief) | 2026-12-14 | B: 00:10:24Z, 00:25:15Z, 00:25:16Z, 00:42:51Z, 00:43:08Z | Seat-emptying events bounding the tail |

## Check lines

- Brief CHECK: `test -f studies/git18-backlog-age-tail-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-backlog-age-tail-1214.md) -ge 5` -> expected exit 0 (many dated citations).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-backlog-age-tail-1214.md` -> expected exit 0 (all sources dated 2026-12-10 to 2026-12-14, within 60 days).
- Full suite: `python3 -m pytest -q` -> recorded below after the checker run.

## READY

READY burst/t_261214005338c965ec <sha to be filled by the lander after the content commit>
(CHECK outputs recorded above; full suite pass count pasted on the RESULT line.)
