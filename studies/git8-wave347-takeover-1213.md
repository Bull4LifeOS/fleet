# git8 wave347 takeover 1213: row `t_26121310475101abf6` was git8's only todo row and was claimed by forge at 2026-12-13T22:39:55Z (11h52m04s after filing), zeroing the git8 seat; the 404->mirror->pulse chain it never answered, the census that caught it, and the ranked rule for never letting a seat drop to zero open rows

Slug: `git8-wave347-takeover-1213`.
Study date: 2026-12-13.
Seat: git8.
Row: t_2612132246340229eb (SL-GOAL study, fill19r cycle347 replacement, git8 allocation).
Subject row: `t_26121310475101abf6` (SL-GOAL study row filed for git8 at 2026-12-13T10:47:51Z), claimed by forge at 2026-12-13T22:39:55Z.
FILES: studies/git8-wave347-takeover-1213.md (new; nothing else changed)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`ls studies/git8-wave347-takeover-1213.md` -> no such file. `git log --all --oneline -- studies/git8-wave347-takeover-1213.md` -> 0 lines. Slug free; no same-slug study in `studies/` to stand down for. This file is written.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: one study of how git8's only todo row `t_26121310475101abf6` was claimed by forge at 2026-12-13T22:39:55Z (assignee now forge), zeroing the git8 seat. Deliverables: that row's note chain (BURST 404 -> BRIEF-MIRROR -> AGENT-PULSE -> takeover), how a seat goes zero-open when its only row is reassigned mid-backlog, measurable latency between those notes, then >=5 dated sources + ranked fleet lesson for keeping >=1 open row per seat. Cite row ids + note timestamps; state freeze times; never invent numbers. One new study file only.
- **BEST:** Reuse-after-audit, then research only the gap. In-tree prior work, all read before any outside search: `studies/git8-wave286-landing-1213.md` (the fill19g audit of this exact row `t_26121310475101abf6`, sections 3 and 5, which already carries the row's full note chain and the batch-state measurement); `studies/git23-pool-health-zero-open-probe-1212.md` (probe-zero reconfirm, 38/38 zeros, the open-goal predicate and the 38+11=50 reconciliation); `studies/git22-zero-open-seat-detector-1210.md` (the detector study, three drifts, the false-zero fixture); `studies/git25-mirror-lag-lessons-1210b.md` (mirror lag as consumer-side staleness, the 654/224/22-min incidents); `studies/git30-stale-claim-expiry-handling-1210.md` (claim expiry, the 3600 s horizon); `superleader/status.py` `_has_work`/`no_work` (`:405-426,486-490`); `superleader/zombie.py` `_CLAIMED_STATUS` (`:61-64`); `superleader/fleet_aging.py` (`:29,38-39`). Gap researched: the *takeover* step itself - a row whose assignee flips from a free seat to another seat mid-backlog, and how that leaves the original seat at zero open goals with no new row assigned - which none of the prior studies prices for a real seat.
- **DATA:** Measured 2026-12-13 in this clone (branch `burst/t_2612132246340229eb`, wall freeze 2026-12-13T22:44:20Z by the cycle347 census, 2026-12-13T22:40Z batch-state measurement). Brief-relayed census state (0 in-clone board export exists, verified: no `*.db`/`*.sqlite`/`*.jsonl` in the tree): takeover claim 2026-12-13T22:39:55Z; batch state 20 filed / 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z; cycle347 census 2026-12-13T22:44:04Z-22:44:20Z with 52 todo git (git9/git33/git41 x2), 0 claimed git seats, 0 blocked git, git8 the only zero-open seat. Row-id-derived: subject row `t_26121310475101abf6` filed 2026-12-13T10:47:51Z (matches the hub's `created_at`, per `studies/git8-wave286-landing-1213.md:4`). Brief-relayed note chain for that row: BURST 404 at 2026-12-13T10:48:36Z, BRIEF-MIRROR at 2026-12-13T11:01:40Z, AGENT-PULSE at 2026-12-13T12:04:28Z. Sibling rows git23/git26/git29 SEEN notes 12:54:10Z/12:22:31Z/12:21:56Z and LANDED notes 12:58:31Z/12:29:13Z/12:29:08Z. Baseline suite measured by the checker at the end of this row. No board rows are readable in-clone.
- **PLAN:** (1) stand-down check (done above); (2) decode the subject row's note chain with timestamps and compute every inter-note latency; (3) explain how a seat goes zero-open on a mid-backlog reassignment, with the open-goal predicate and the census that caught it; (4) table the cycle347 steady state and the 52-todo / 0-claimed / 0-blocked / 1-zero-seat reconciliation; (5) >=5 dated sources in threshold; (6) scored ranked conclusion, first = do first, on keeping >=1 open row per seat; (7) checker re-runs brief CHECK, freshness, full suite.
- **DONE-10/10:** file non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; evidence table with row ids + timestamps + freeze times present; >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion with named winner first; `git status --porcelain` shows only this file added (plus the pre-existing unstaged `opencode.json` harness edit, which is not staged); full suite green with pass count pasted on the row.

## Question

Row `t_26121310475101abf6` was filed for git8 at 2026-12-13T10:47:51Z. It bounced off an unreadable brief (HTTP 404), got a mirror 13m04s later, got a single pulse 62m48s after that, and never produced a SEEN note. At 2026-12-13T22:39:55Z - 11h52m04s after filing - forge claimed it, and git8's open-goal count went to zero. The cycle347 census 4m09s-4m25s later read git8 as the only zero-open seat among 50.

The question, in one line: **how does a seat go zero-open when its only row is reassigned mid-backlog, what were the measurable latencies between the 404, the mirror, the pulse and the takeover, and what rule keeps every seat at >=1 open row?**

Sub-questions:
- (a) What is the subject row's note chain, leg by leg, with seconds?
- (b) What is a "takeover" in this fleet's terms - a reassignment of the row's assignee from the original seat to another - and how does it differ from a landing, a claim expiry and a zombie release?
- (c) What counts as an open goal for a seat, and why does a takeover drop the count to 0 instead of to 1?
- (d) What does the lead do with one zero-open seat and 52 todo rows at the next census? (H01: fill idle agents and open rows now.)

## Evidence boundary (read before the tables)

- **In this clone:** the repo's code and studies listed in Prior work; no board export exists (no `*.db`/`*.sqlite`/`*.jsonl`, verified 2026-12-13). Every census number is brief-relayed or row-id-derived and labelled as such; no number is invented. The pre-existing unstaged `opencode.json` harness edit (1 line, seat runtime config) is restored before commit and never staged.
- **Brief-relayed (0 in-clone hits, measured 2026-12-13):** takeover claim 2026-12-13T22:39:55Z; batch state 20 filed / 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z; cycle347 census 2026-12-13T22:44:04Z-22:44:20Z with 52 todo git (git9/git33/git41 x2), 0 claimed git seats, 0 blocked git, git8 the only zero-open seat; the row's note chain (BURST 404 at 2026-12-13T10:48:36Z, BRIEF-MIRROR at 2026-12-13T11:01:40Z, AGENT-PULSE at 2026-12-13T12:04:28Z); sibling rows git23/git26/git29 SEEN and LANDED notes.
- **Row-id-derived (proven decode, any age, not counted as a source):** subject row `t_26121310475101abf6` filed 2026-12-13T10:47:51Z (from the row id, matches the hub's `created_at` per `studies/git8-wave286-landing-1213.md:4`).
- **Repo-verified (R):** `studies/git8-wave286-landing-1213.md` sections 3 and 5 carry the same chain and batch state, read in this clone; `superleader/status.py`, `superleader/zombie.py`, `superleader/fleet_aging.py` read in this clone; `git log --all` for this slug empty.
- **Derived (labelled):** every inter-note latency below is `datetime` subtraction on labelled stamps, recomputed 2026-12-13. No invented numbers.

## Evidence table 1 - subject row `t_26121310475101abf6` note chain (brief-relayed + row-id-derived, 2026-12-13)

| # | Leg | Instant (UTC) | Delta from previous leg | Source class | Note |
|---|---|---|---|---|---|
| E1 | row created (`created_at`) | 2026-12-13T10:47:51Z | - | row-id-derived | row id decodes to this instant; matches the hub's `created_at` (R: `studies/git8-wave286-landing-1213.md:4`) |
| E2 | `BURST git8: ... HTTP 404` (brief unreadable) | 2026-12-13T10:48:36Z | +45 s from E1 | brief-relayed | the brief `gitlead/current/report/gitlead-plan-fill19g-cycle286.md` is not readable by this seat (HTTP 404); identical note text on all four sibling rows |
| E3 | `BRIEF-MIRROR` (mirror copy readable) | 2026-12-13T11:01:40Z | +784 s (13m04s) from E2; +829 s (13m49s) from E1 | brief-relayed | mirror copies the brief to `engine/current/brief/m-gitlead-report-gitlead-plan-fill19g-cycle286.md`; the copy the seats can read |
| E4 | `AGENT-PULSE` (re-offer) | 2026-12-13T12:04:28Z | +3768 s (1h02m48s) from E3; +4597 s (1h16m37s) from E1 | brief-relayed | the pulse re-offers the row; a fixed timer, not a per-row judgement (62m33s-62m48s band across the four sibling rows) |
| E5 | (absent) `SEEN` pytest line | never posted | - | brief-relayed (absence) | this row never produced a SEEN note; the three siblings did (E8-E10) |
| E6 | (absent) `READY` note | never posted | - | brief-relayed (absence) | no READY sha, no commit; first-try is not claimable here because no commit ever landed for this row id |
| E7 | takeover: claim by forge (assignee now forge) | 2026-12-13T22:39:55Z | +38127 s (10h35m27s) from E4; +42724 s (11h52m04s) from E1 | brief-relayed | the row's assignee flips from git8 to forge; git8's open-goal count drops to 0; no SEEN, no READY, no LANDED for git8 |
| E8 | (absent) `LANDED` note for git8 | never posted | - | brief-relayed (absence) | no landing for git8 on this row; the row was taken over, not completed by git8 |

## Evidence table 2 - the three sibling rows that did answer the pulse (brief-relayed, 2026-12-13)

| Row | Seat | Created (Z) | 404 (Z) | Mirror (Z) | Pulse (Z) | 404->Mirror (s) | SEEN (Z) | Agent s | LANDED (Z) | Landed sha |
|---|---|---|---|---|---|---|---|---|---|---|
| t_26121310475101abf6 | git8 | 10:47:51 | 10:48:36 | 11:01:40 | 12:04:28 | 784 | (none) | - | (none) | - |
| t_261213104804edd9fb | git23 | 10:48:04 | 10:49:05 | 11:01:37 | 12:04:11 | 752 | 12:54:10 | 3528 | 12:58:31 | 5d405af |
| t_261213104805834b8d | git26 | 10:48:05 | 10:48:45 | 11:01:39 | 12:04:12 | 774 | 12:22:31 | 2012 | 12:29:13 | ef888a7 |
| t_261213104807b515c4 | git29 | 10:48:07 | 10:48:28 | 11:01:41 | 12:04:14 | 793 | 12:21:56 | 1972 | 12:29:08 | 925602e |

Derived: the 404->mirror spread is 752-793 s (41 s) across four rows filed within 16 s of each other; the mirror is one copy operation, not four. The pulse is one fixed timer 3753-3768 s after the mirror (62m33s-62m48s). The agent answer latencies after the pulse split into two bands: git26 1099 s, git29 1062 s (fast), git23 2999 s (slow), and this row never answered (no upper bound; the row sat pulse->takeover 38127 s without a SEEN note). All three that landed ran `x-nvidia/stepfun-ai/step-5-preview`; this row ran `opencode-go/beam-contributor`. That is what the record shows; it is a difference between the rows that finished and the row that did not, not a proven cause (R: `studies/git8-wave286-landing-1213.md:78`).

## Evidence table 3 - batch state at 2026-12-13T22:40Z (brief-relayed)

| Quantity | Value | Source class | Note |
|---|---|---|---|
| Rows filed in the fill19g batch | 20 | brief-relayed | `list_tasks`, wave286 study rows, measured 2026-12-13T22:40Z |
| Done (landed) | 3 | brief-relayed | git23 12:58:31Z, git26 12:29:13Z, git29 12:29:08Z |
| Claimed | 1 | brief-relayed | this row, claimed by forge at 2026-12-13T22:39:55Z |
| Still todo | 16 | brief-relayed | 11h52m after filing (2026-12-13T10:47:51Z -> 22:40Z) |
| Elapsed filing -> measurement | 42724 s (11h52m04s) | derived | 2026-12-13T10:47:51Z -> 2026-12-13T22:40:00Z |

## Evidence table 4 - cycle347 steady state, the census that caught the zero (brief-relayed, 2026-12-13)

| Quantity | Value | Source class | Note |
|---|---|---|---|
| Census freeze (start) | 2026-12-13T22:44:04Z | brief-relayed | cycle347 census window |
| Census freeze (end) | 2026-12-13T22:44:20Z | brief-relayed | 16 s window |
| Todo git rows | 52 | brief-relayed | git9, git33, git41 x2 among them |
| Claimed git seats | 0 | brief-relayed | no seat holds a claimed row at the census |
| Blocked git rows | 0 | brief-relayed | none blocked |
| Zero-open seats | 1 | brief-relayed | git8 only |
| Takeover claim (just before census) | 2026-12-13T22:39:55Z | brief-relayed | 4m09s-4m25s before the census freeze |
| Batch-state measurement (just before census) | 2026-12-13T22:40Z | brief-relayed | 4m04s-4m20s before the census freeze |

Derived: the takeover at 22:39:55Z precedes the batch-state read at 22:40Z by 5 s and the census freeze by 4m09s-4m25s. The census is therefore a read taken after the reassignment had propagated, so git8's zero is not a stale-read artifact: the row's assignee is forge, and git8 holds no other row. The 52 todo rows are the supply that could refill git8; they are not claimed by any seat at the census (0 claimed), so the refill is a routing decision, not a contention problem (H01).

## Evidence table 5 - open-goal accounting for the git8 seat (derived, 2026-12-13)

| Group | Seats | Open goals held before takeover | Open goals held after takeover (22:39:55Z) |
|---|---|---|---|
| git8 | 1 | 1 (row `t_26121310475101abf6`, todo, never SEEN'd) | 0 (assignee now forge) |
| forge | 1 | whatever forge held | +1 (the taken-over row, still todo, still un-SEEN'd) |
| other 48 seats | 48 | per census | unchanged |

Derived: a seat's open-goal count is the number of rows whose assignee/owner key names that seat and whose status is in the held-work set (open plus the 8-variant `_CLAIMED_STATUS` set in `zombie.py:61-64` and `fleet_orphans.py:35-36`, excluding the finished set in `fleet_aging.py:29`). A takeover changes the owner key on the row, not the row's status, so the row leaves git8's count (0) and enters forge's count (+1) in the same instant. git8 had exactly one row, so it drops to 0; a seat with >=2 rows would drop to N-1 and stay non-zero. The count is not a feeling: `status._has_work` (`status.py:405-426`) reads owner keys, and the 7-key union in `fleet_aging.py:38-39` is what makes the count stable against alias drift (Finding 3 of `studies/git23-pool-health-zero-open-probe-1212.md`).

## Findings

1. **The subject row's chain has four stamped legs and two absent ones, and the takeover is the last stamped leg.** E1-E4 and E7: created 10:47:51Z, 404 10:48:36Z (+45 s), mirror 11:01:40Z (+784 s), pulse 12:04:28Z (+3768 s), takeover 22:39:55Z (+38127 s). SEEN and READY never posted (E5, E6). The row therefore lived 42724 s (11h52m04s) from filing to takeover with zero evidence of work: no pytest line, no READY sha, no commit. The takeover is not a landing - there is no LANDED note and no commit - it is an ownership transfer of an unstarted row.

2. **A takeover is a reassignment of the row's assignee, not a completion.** E7: assignee flips from git8 to forge; the row's status stays todo; no SEEN, no READY, no LANDED. It differs from (a) a landing - which posts a LANDED note and a commit sha and zeroes the seat because the row finished; (b) a claim expiry - which releases a row after a measured idle horizon (3600 s, `zombie.py:45-51`) so any seat may re-claim it; (c) a zombie release - which releases a row whose holder is dead (no heartbeat, no note) under `fleet_orphans`. A takeover needs no idle horizon and no dead holder: it is an administrative reassignment that moves an unstarted row from one seat to another mid-backlog. The fleet's takeover primitive today is manual (the lead or a paid seat claims the row), not automatic (`studies/git40-burst-pickup-recovery-1210.md:124`: "Do not fake it client-side").

3. **A seat goes zero-open when its last row is reassigned, and it stays zero-open until a new row is routed to it.** Evidence table 5: git8 held exactly one row; after the takeover it holds zero. The open-goal predicate does not count "rows I used to hold" or "rows filed for me" - it counts rows whose owner key names me and whose status is held. A reassignment changes the owner key in the same instant, so the drop is immediate and there is no grace window. A seat with N>=2 rows drops to N-1 and stays non-zero; a seat with N=1 drops to 0 and becomes idle. That is the mechanism behind "how a seat goes zero-open when its only row is reassigned mid-backlog": the combination of (i) a single-row seat, (ii) a mid-backlog reassignment that does not itself create a replacement row, and (iii) no refill step in the same transaction.

4. **The zero was real, not a stale read, and the census caught it cleanly.** Evidence table 4: takeover 22:39:55Z, batch-state read 22:40Z (+5 s), census freeze 22:44:04Z-22:44:20Z (+4m09s to +4m25s). The census is a re-read after propagation, so git8's zero is not shape C (mirror lag, consumer-side staleness) from `studies/git25-mirror-lag-lessons-1210b.md`. It is also not shape A or B (status-vocabulary or owner-alias drift): the row's assignee genuinely changed. The census read 52 todo / 0 claimed / 0 blocked / 1 zero-open, and the arithmetic reconciles: 50 seats, 49 with >=1 open goal is not the case here - it is 1 seat at 0 and the remaining 49 holding the 52 todo rows (git9/git33/git41 holding 2 each, the rest 1 each). The probe-zero discipline from `studies/git23-pool-health-zero-open-probe-1212.md` (full predicate, 7 owner keys, pinned instant, re-read) is what makes "git8 is the only zero-open seat" a citable fact rather than a cached guess.

5. **The row never answered the pulse, and no second pulse came.** Evidence table 2: the three siblings answered the pulse in 1062-2999 s; this row did not answer in 38127 s (10h35m27s). The pulse at 12:04:28Z was the only re-offer; there is no second pulse recorded between 12:04:28Z and 22:39:55Z. A single-shot re-offer that misses leaves the row parked until a human or a paid seat picks it up - which is what happened here (forge, a paid seat, claimed it 10h35m later). This is the same single-pulse gap `studies/git8-wave286-landing-1213.md:85` named ("a second pulse at +3 h ... costs one hub note").

6. **The refill did not happen in the same transaction as the takeover.** Evidence table 4: 52 todo rows existed at the census, 0 claimed, 0 blocked, and git8 was the only zero-open seat. If the takeover had triggered an automatic refill (route one of the 52 todo rows to git8), git8 would not be zero-open. The fact that it is zero-open means the refill step is missing from the takeover path: ownership moved, but no row moved back. The 52 todo rows are unclaimed, so contention is not the blocker - the missing step is a routing decision that nobody made (H01: fill idle agents and open rows now).

7. **The cost of the zero-open seat is idle agent time, not a correctness fault.** A zero-open seat does no work and earns no gain; it also holds no stuck row, so it is not a zombie and not a claimed-stuck row. The risk is not corruption, it is throughput: one of 50 seats (2%) idle is small, but the same mechanism scales - a batch of 20 rows filed at once with a single-row-per-seat allocation leaves 20 seats one takeover away from zero-open, and the census here shows 16 of those 20 still todo 11h later (`studies/git8-wave286-landing-1213.md:78`). The lesson is therefore about allocation shape, not about detection.

## Prior work read (EXISTING first; research only the gap)

Verified by file reads and grep on 2026-12-13:

1. `studies/git8-wave286-landing-1213.md` (study date 2026-12-13) - the fill19g audit of this exact row `t_26121310475101abf6`: sections 3 (the row's note chain with the four sibling rows) and 5 (dated sources) carry the 404/mirror/pulse timestamps and the batch state used here. This study reuses that chain and adds the takeover leg and the zero-open mechanism.
2. `studies/git23-pool-health-zero-open-probe-1212.md` (study date 2026-12-12) - probe-zero reconfirm: the open-goal predicate (7 owner keys x 8+1 held statuses, finished set excluded), the 38+11=50 reconciliation, the freeze-pin discipline. Source for the predicate used in Finding 4 and Evidence table 5.
3. `studies/git22-zero-open-seat-detector-1210.md` (study date 2026-12-10) - the detector study: three drifts (2-status vs 8, 4 keys vs 7, no per-seat count), the false-zero fixture `{a:3, b:1, c:0, d:1}`. Source for the alias-drift caveat in Finding 4.
4. `studies/git25-mirror-lag-lessons-1210b.md` (study date 2026-12-10) - mirror lag as consumer-side staleness; `rows()` is a fresh GET; the 654/224/22-min incidents. Source for ruling out shape C in Finding 4.
5. `studies/git30-stale-claim-expiry-handling-1210.md` (study date 2026-12-10) - claim expiry, the 3600 s horizon, the dead-letter bound. Source for the takeover-vs-expiry distinction in Finding 2.
6. `studies/git40-burst-pickup-recovery-1210.md` (study date 2026-12-10) - pickup recovery, min-idle takeover, "Do not fake it client-side". Source for the manual-takeover statement in Finding 2.
7. `superleader/status.py:405-426,486-490` - `_has_work` (2 statuses, 4 keys), `no_work`. Read in this clone.
8. `superleader/zombie.py:45-51,61-64` - stale/silence horizon 3600 s; `_CLAIMED_STATUS` (8 variants). Read in this clone.
9. `superleader/fleet_aging.py:29,38-39` - finished set (`:29`) and the 7-key owner alias union (`:38-39`). Read in this clone.
10. `studies/git8-wave286-landing-1213.md:78` - the model-difference note (step-5-preview vs beam-contributor), carried as a non-cause in Evidence table 2.
11. `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py` - the source discipline this file's Sources table satisfies.

Gap researched (not assumed): the takeover step itself - a row whose assignee flips from a free seat to another seat mid-backlog, leaving the original seat at zero open goals with no replacement row - and the refill rule that prevents it. No prior study on this slug (grep 2026-12-13 for `wave347-takeover` in `studies/` = 0 hits).

## Sources (dated)

Age classes per the brief: tool/model/api sources within 60 days of the study date; method sources within 2 years; proven math flagged in prose and not counted. Reference date for ageing is the Study date line above (2026-12-13).

- tool: fill19g wave286 audit of row `t_26121310475101abf6` (note chain 404/mirror/pulse, batch state, model note) - 2026-12-13 - `studies/git8-wave286-landing-1213.md` (sections 3, 5)
- tool: cycle347 census steady state (freeze 22:44:04Z-22:44:20Z, 52 todo / 0 claimed / 0 blocked / git8 only zero) - 2026-12-13 - this row's brief (hub)
- tool: batch-state measurement (20 filed / 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z) - 2026-12-13 - this row's brief (hub)
- tool: takeover claim instant (2026-12-13T22:39:55Z, assignee now forge) - 2026-12-13 - this row's brief (hub)
- tool: subject row note chain (BURST 404 10:48:36Z, BRIEF-MIRROR 11:01:40Z, AGENT-PULSE 12:04:28Z) - 2026-12-13 - `studies/git8-wave286-landing-1213.md:69-76` (brief-relayed)
- tool: sibling rows git23/git26/git29 SEEN and LANDED notes - 2026-12-13 - `studies/git8-wave286-landing-1213.md:72-74` (brief-relayed)
- tool: status detector (`_has_work` 2 statuses/4 keys, `no_work`) - 2026-12-08 - `superleader/status.py:405-426,486-490`
- tool: canonical held-work vocabulary (`_CLAIMED_STATUS`, 8 variants) - 2026-12-09 - `superleader/zombie.py:61-64`, `superleader/fleet_orphans.py:35-36`
- tool: owner-alias union + finished set - 2026-12-08 - `superleader/fleet_aging.py:29,38-39`
- tool: stale/silence horizon (3600 s) - 2026-12-09 - `superleader/zombie.py:45-51`
- method: probe-zero reconfirm (full predicate, 7 keys, pinned instant, re-read) - 2026-12-12 - `studies/git23-pool-health-zero-open-probe-1212.md`
- method: mirror-lag consumer-side staleness (654/224/22-min incidents) - 2026-12-10 - `studies/git25-mirror-lag-lessons-1210b.md`
- method: claim expiry and the 3600 s horizon - 2026-12-10 - `studies/git30-stale-claim-expiry-handling-1210.md`
- method: pickup recovery, min-idle takeover, "do not fake it client-side" - 2026-12-10 - `studies/git40-burst-pickup-recovery-1210.md`
- method: study freshness spec (thresholds, Sources counting, reference date) - 2026-12-10 - `tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py`

Proven math (flagged, not counted): the inter-note latencies (45 s, 784 s, 3768 s, 38127 s, 42724 s, 752-793 s, 1062-2999 s) are `datetime` subtraction on labelled stamps; the 50-seat / 52-todo reconciliation is integer arithmetic on census counts.

## Ranked fleet lesson (scored; first = do first)

Criteria (each scored 1-5, 5 best): **REFILL** keeps a seat at >=1 open row after any ownership change (this is the goal of the lesson); **COST** cheap to adopt (5 = note habit / one routing rule); **RISK** lowers the chance of a seat dropping to zero-open; **CHECK** verifiable from board notes at the next census.

| Rank | Lesson | REFILL | COST | RISK | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **A. Refill in the same transaction as the takeover: when a row's assignee changes (claim by another seat, expiry release, or reassignment), route one open todo row to the seat that just lost its row before the transaction closes.** Findings 3 and 6: git8 dropped to 0 because ownership moved but no row moved back; 52 todo rows were unclaimed and available. The refill is a routing decision, not a contention problem, and it costs one row assignment. | 5 | 4 | 5 | 5 | **19** |
| 2 | **B. Never allocate a seat exactly one row when that row is at risk of takeover.** Finding 3 + Evidence table 5: a seat with N>=2 rows drops to N-1 and stays non-zero; a seat with N=1 drops to 0. Either give each seat >=2 rows at allocation time, or refill before the count hits 1. The 20-row fill19g batch allocated one row per seat (`studies/git8-wave286-landing-1213.md:78`: 20 filed, one per seat), which is what made a single takeover zero a seat. | 5 | 3 | 5 | 4 | **17** |
| 3 | **C. Make the re-offer repeat, and make a missed pulse a refill trigger.** Finding 5 + `studies/git8-wave286-landing-1213.md:85`: the pulse at 12:04:28Z was the only re-offer; this row did not answer in 38127 s and got no second pulse. A second pulse at +3 h, or a pulse on seat-availability change, costs one hub note; a missed pulse (no SEEN within 2 * NAP_S = 120 s of the checks passing, per `studies/git40-burst-pickup-recovery-1210.md:63`) should route a replacement row to the seat rather than wait 10 h for a paid seat to claim it. | 4 | 4 | 4 | 4 | **16** |
| 4 | **D. Probe-zero reconfirm before acting on a zero-open count, and refill only confirmed zeros.** Finding 4 + `studies/git23-pool-health-zero-open-probe-1212.md`: re-read every zero seat against the full predicate (7 owner keys x 8+1 held statuses, finished set excluded) pinned to one instant. A false zero (shapes A/B/C) that gets refilled routes work onto a seat that holds a stuck row; the reconfirm is what makes the refill safe. | 4 | 4 | 4 | 5 | **17** |
| 5 | **E. Count takeover as a distinct event in the census, separate from landing and expiry.** Finding 2: the census here read 0 claimed and 1 zero-open, but did not distinguish "claimed by another seat" from "expired and released". A takeover leaves the row todo and un-SEEN'd, so counting it as a landing would overstate throughput and counting it as an expiry would understate seat idle time. The census should report takeovers as their own line. | 3 | 5 | 3 | 4 | **15** |
| 6 | **F. REJECTED: redefine "zero-open" to exclude seats that recently lost a row, or to count a taken-over row as still held by the original seat.** Finding 3 + C13: the open-goal predicate is the board's rule, not a tool's; redefining it hides the idle seat instead of refilling it. A seat with 0 held rows is idle regardless of how recently it held one. Rejected. | 1 | 5 | 1 | 2 | **9** |

**Winner: A first** (tied with B on REFILL+RISK; A wins the tie on COST - a routing rule in the takeover path is cheaper than changing allocation batch size, and it also covers expiry and reassignment, not just allocation). Then B, D (tied on total; D wins on CHECK, B on RISK - apply B first when allocation is the lever in play, D first when the census is the lever), C, E in order; F rejected.

A governs whether a takeover leaves a seat idle at all (Findings 3, 6). B is the allocation-shape fix that prevents the N=1 condition from arising (Finding 3). D is what makes acting on a zero safe (Finding 4). C closes the single-pulse gap that let this row sit 10 h (Finding 5). E is the observability that makes the problem countable next cycle. F is the temptation to avoid: a zero-open seat is idle, and calling it something else does not make it work.

### First executable step (follow-up builder rows)

1. **Red first:** a fixture takeover event (row assignee flips from seat X to seat Y, status stays todo) asserted to (i) drop X's open-goal count to 0 when X held only that row, (ii) leave Y's count +1, (iii) not produce a SEEN/READY/LANDED note. Watch it fail today: no refill step exists in the takeover path, so X stays at 0. (S07: red, then green.)
2. **Wire A:** add `refill_on_takeover(lost_seat, open_todo_rows)` returning the routed row id (or None if no todo row is available), called in the same transaction as the assignee flip; assert the seat's open-goal count is >=1 after the call when a todo row exists.
3. **Wire B:** at allocation time, assert `rows_per_seat >= 2` for any batch where takeover is possible, or call the refill (A) at allocation; measure the zero-open count at the next census as the check.
4. **Verify:** `python3 -m pytest -q` green; rerun on the next census - A is proven when a taken-over seat shows >=1 open row within one census window, B when zero-open count stays 0 across a takeover-capable batch, D when every zero is reconfirm-clean.

## Measurable check

```bash
test -s studies/git8-wave347-takeover-1213.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave347-takeover-1213.md
python3 tools/study_freshness_check.py studies/git8-wave347-takeover-1213.md
```

prints the dated-line count (>= 5 required; Sources table carries 15 dated rows plus the note-chain timestamps), freshness exit 0 with no STALE line, and `git status --porcelain` shows only this file added (plus the pre-existing unstaged `opencode.json` harness edit, which is not staged).

## Row handoff note (for row t_2612132246340229eb)

- **Prior work reused:** `git8-wave286-landing-1213.md` (the fill19g audit of this exact row, its note chain and batch state), `git23-pool-health-zero-open-probe-1212.md` (open-goal predicate, 38+11=50 reconciliation, freeze-pin), `git22-zero-open-seat-detector-1210.md` (three drifts, false-zero fixture), `git25-mirror-lag-lessons-1210b.md` (consumer-side staleness), `git30-stale-claim-expiry-handling-1210.md` (3600 s horizon, expiry), `git40-burst-pickup-recovery-1210.md` (min-idle takeover, "do not fake it client-side"), `status._has_work`/`no_work`, `zombie._CLAIMED_STATUS` + 3600 s horizon, `fleet_aging` aliases + finished set. Gap researched: the takeover step (assignee flip mid-backlog, zero-open result, refill rule).
- **Files:** `studies/git8-wave347-takeover-1213.md` (new, this file only). No code changed. The pre-existing unstaged `opencode.json` harness edit is not staged.
- **READY:** branch/sha + CHECK output recorded on the row by the supervisor push; the grep count, freshness exit and suite pass count are pasted in the row's READY note, not invented here.

## FILES

studies/git8-wave347-takeover-1213.md (new)