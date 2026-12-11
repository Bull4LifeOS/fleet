# READY-to-LANDED wait from the seat side: wave-quantized waits and ranked seat rules

Slug: `ready-to-landed-wait-1210` · Date: 2026-12-11 · Seat: git48 · Row: t_261211005244bafdd1

FILES: studies/ready-to-landed-wait-1210.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** From the seat side, what fills the READY-to-LANDED wait, does its
  length depend on when READY was posted, do door retries (rc125) happen
  during it, and what should a seat do while it waits (renew a lease, re-push,
  or wait for a wave)? Anchor case: git48's own row, READY 2026-12-11T00:28:47Z
  to LANDED 2026-12-11T00:43:59Z (15m12s), lease expired meanwhile per the
  checker scan, BURST rc125 no-change history at 2026-12-10T22:20:41Z.
  Compare with other READY rows landed 2026-12-11T00:17Z-00:44Z. Scope is the
  wait itself: not the FIX grounds (git48 first-try study, landed), not queue
  order or fairness (git8 study, landed), not claim latency (git31, landed).
- **BEST:** Reuse, do not duplicate. Read the named predecessor for this seat
  (git2 fill17 lander-wave-batching, cited in the brief; see Prior work item 1
  for its absence on this branch base) and the landed lander studies, the
  landing-pass code (`landing_process.process_queue`), the burst door code
  (`burst/supervisor.py` rc125 path), and the waiting-row reader
  (`superleader/fleet_waiting.py`). Then measure the wait from the only
  timestamped landing record in this clone — git commit times on `main`,
  recomputed by script this run — plus the two board-note timestamp pairs the
  briefs supply. Keep three clocks separate: READY-to-commit (commit-apply
  lag), commit-to-LANDED-note, and the board READY-to-LANDED wait. Never
  convert one into another without naming the lag.
- **DATA:** Board-note pairs supplied by the briefs dated 2026-12-11: git48
  READY 2026-12-11T00:28:47Z, LANDED 2026-12-11T00:43:59Z (912 s); sister row
  git24 `t_261210204728fb3bd1` READY 2026-12-11T00:37:35Z, LANDED
  2026-12-11T00:44:12Z (397 s). Landing commits recomputed this run from
  `git log` on this clone (base tip `2804a73cff3a`, 2026-12-11T01:27:30Z):
  51 burst row commits between 2026-12-10T23:00Z and 2026-12-11T00:55Z fall
  into 6 waves (table below); the git48 commit is `6cef54a39973` at
  2026-12-11T00:41:31Z and the git24 commit is `147a8891f066` at
  2026-12-11T00:41:43Z. The board database is absent in this clone
  (`.superleader/` is gitignored, per the git48 first-try study), so no
  READY timestamps beyond the two brief-supplied pairs are claimed; every
  other row's wait is bounded by its wave, not point-measured.
- **PLAN:** (1) read prior landed work named below; (2) recompute the wave
  clustering and both waits by script (commands in Check); (3) read the
  rc125 door path and the landing snapshot pass for the mechanism; (4) test
  the four candidate seat actions (wait for wave, read-only recheck, renew
  lease, re-push) against the same-wave evidence pair; (5) deliver a ranked
  seat-rule recipe, first rule = do first, with a measurable check.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-to-landed-wait-1210.md`
  returns >=5 dated lines; evidence table with row ids + timestamps present;
  >=5 dated sources under `## Sources`, each in-threshold for this
  2026-12-11 study date, and `python3 tools/study_freshness_check.py
  studies/ready-to-landed-wait-1210.md` exits 0; ranked conclusion with the
  first action named; full suite `python3 -m pytest -q` green; `git status`
  shows only this one studies file added.

## Question

When a seat posts READY, what determines how long it waits to LANDED, and what
— if anything — should the seat do during that wait? Candidates from the
brief: renew the lease, re-push, or wait for the next landing wave. The
answer must come from timestamped rows, not from session feel: every wait
below is either a board-note timestamp pair quoted from a brief dated
2026-12-11 or a git commit time recomputed in this clone.

## Prior work read (named; read on this branch base this run)

1. **Named predecessor, not on this base (honest negative).** The brief cites
   git2 fill17 lander-wave-batching as the predecessor to cite, not duplicate.
   No file or mention of `fill17` or `lander-wave-batching` exists on this
   branch base (`2804a73cff3a`, 2026-12-11T01:27:30Z): this clone branched
   before that study landed. The wave pattern is therefore measured directly
   from `git log` in this run (Board evidence), not borrowed. The closest
   in-tree git2 study is `studies/git2-burst-claim-fairness-refresh-1210b.md`
   (claim-side burst fairness, commit `091ed6c8970d`, 2026-12-10T23:44:44Z),
   which covers the claim race, not the landing wave; it is read for boundary
   only and not used as wave evidence.
2. **Lander queue fairness** (seat git8, row `t_261210204709d0b8f5`): commit
   `dfc7e4fc0d88`, 2026-12-10T23:13:12Z,
   `studies/git8-lander-queue-fairness-1210.md`. The queue is plain FIFO
   (`landing_queue.py` dequeue at `:480` per that study) and
   `landing_process.py:987-1013` iterates one snapshot in queue order.
   Reused here: FIFO order plus snapshot passes explain wave shape; fairness
   itself is that study's scope, not repeated.
3. **Lander round economics** (seat git11, row `t_2612101544431190fa`):
   commit `aeebbb85c919`, 2026-12-10T20:37:27Z,
   `studies/lander-round-economics-1210.md`. Rounds priced per family; its
   bucket split (rework rounds vs lander latency vs stall/wait burn) is
   reused: this study measures only the lander-latency bucket.
4. **Lander first-try rate** (seat git48, row `t_2612101948517f1432`): commit
   `29687f43a406`, 2026-12-10T21:06:43Z,
   `studies/git48-lander-first-try-rate-1210.md`. Grounds G1-G5 for FIX
   send-backs and the SEEN-before-READY land-gate rule. Reused here for one
   rule only: a FIX after READY holds the branch, so "no new note" vs "FIX
   note" is the seat's read-only check during a wait.
5. **Stale-claim expiry handling** (seat git30, row
   `t_261210204736b0d88f`): commit `3df41a335210`, 2026-12-10T23:18:24Z,
   `studies/git30-stale-claim-expiry-handling-1210.md:71-80`. The fleet's
   de-facto lease horizon is 60 min (`status.py` `stale_claim_min=60`;
   `zombie.py` `DEFAULT_SILENCE_LIMIT_SECONDS=3600.0`) and no module enforces
   it: reporting, never acting.
6. **Queue-claim latency** (seat git31, row `t_26121019245285c0c5`): commit
   `f706bdc25d013a`, 2026-12-10T21:08:40Z,
   `studies/git31-queue-claim-latency-1210.md:61-62`. A hub claim has no
   lease/TTL in-tree: "a claim is permanent until a READY/FIX note or a
   status change".
7. **Waiting-row reader**: `superleader/fleet_waiting.py:78-84,115-117`
   (read this run). A row counts as waiting when its newest note is READY and
   older than `min_minutes` (default 30); a later FIX removes the wait. No
   lease, push, or claim state is consulted there.
8. **Landing pass**: `superleader/landing_process.py:1-18,973-987` (read this
   run). "One call per wake"; `process_queue` loads one snapshot
   (`_load_records`, `:983`) and processes each record in order (`:987`);
   landed and sent-back rows leave the queue, held/conflicted rows stay.
9. **Burst door path**: `burst/supervisor.py:126-169,337-342,406-452`
   (read this run). rc125 is a stall cut (`STALL_S=7*60` at `:35`, assigned
   at `:158-160`), classified as a door fault (`door_failed`, `:340-341`),
   the door cools for `HANG_COOL_S` (`:421`) and the *same* `run_row` loop
   tries the next door (`:406-422`). A READY is posted only after a green
   suite and a successful push (`:447-450`), after which `run_row` returns
   `'ready'` and the seat loop claims the next row (`agent_loop`, `:476+`).

## Board evidence (measured 2026-12-11; brief-supplied note pairs + git-recomputed landing commits)

### The two rows with both READY and LANDED note timestamps

Only two rows in the 2026-12-11T00:17Z-00:44Z window carry both timestamps in
the evidence available to this clone. Both are brief-supplied (board notes
are not in this clone); the commit-apply times are recomputed from
`git log` this run. Commit times in git log carry a `-05:00` offset; all
times below are converted to UTC.

| Row | READY (board note) | Landing commit (git log) | LANDED (board note) | Board wait | READY-to-commit | Commit-to-LANDED-note |
|---|---|---|---|---|---|---|
| git48 `t_2612102120007cab0f` (volatility refresh) | 2026-12-11T00:28:47Z | `6cef54a39973` 2026-12-11T00:41:31Z | 2026-12-11T00:43:59Z | 912 s (15m12s) | 764 s (12m44s) | 148 s |
| git24 `t_261210204728fb3bd1` (median task time audit) | 2026-12-11T00:37:35Z | `147a8891f066` 2026-12-11T00:41:43Z | 2026-12-11T00:44:12Z | 397 s (6m37s) | 248 s (4m08s) | 149 s |

Attribution note: the brief names git48's own row by its timestamps, not by
id. `t_2612102120007cab0f` is the only git48 burst commit in the
2026-12-11T00:17Z-00:44Z window (the other recent git48 commit,
`5cb9538fd40b`, is at 2026-12-11T00:14:09Z, before the window), so the
attribution is by elimination, flagged as such. The git24 row id, READY and
LANDED times are stated in the sister brief for git24's fix-supersession
study (cycle51 replacements, dated 2026-12-11).

Same-wave test (the decisive pair): both rows landed in the same wave,
12 s apart at commit time. git24's READY is 528 s later than git48's
(2026-12-11T00:37:35Z minus 2026-12-11T00:28:47Z), and its READY-to-commit
wait is 516 s shorter (764 s minus 248 s). The 12 s residue is exactly the
commit gap. In other words: wait = (time of the wave both rows caught) minus
(READY time), with no seat-side term left over. A seat action during the
2026-12-11T00:14Z-00:41Z gap cannot explain a 516 s difference; the READY
timestamps explain all of it.

### Landing waves: wait distribution vs READY time (git-recomputed)

51 burst row commits on `main` between 2026-12-10T23:00Z and
2026-12-11T00:55Z, chained into waves at a 3-minute gap threshold (script in
Check; `Feed:` commits excluded):

| Wave | First commit (UTC) | Last commit (UTC) | Rows | Span | Mean intra-wave gap |
|---|---|---|---:|---:|---:|
| 1 | 2026-12-10T23:12:05Z | 2026-12-10T23:13:59Z | 7 | 114 s | 19.0 s |
| 2 | 2026-12-10T23:17:23Z | 2026-12-10T23:18:24Z | 2 | 61 s | 61.0 s |
| 3 | 2026-12-10T23:44:39Z | 2026-12-10T23:47:04Z | 21 | 145 s | 7.2 s |
| 4 | 2026-12-11T00:03:33Z | 2026-12-11T00:04:30Z | 5 | 57 s | 14.2 s |
| 5 | 2026-12-11T00:11:39Z | 2026-12-11T00:14:35Z | 14 | 176 s | 13.5 s |
| 6 | 2026-12-11T00:41:31Z | 2026-12-11T00:41:43Z | 2 | 12 s | 12.0 s |

Inter-wave gaps (last commit of one wave to first of the next): 204 s (3m24s),
1575 s (26m15s), 989 s (16m29s), 429 s (7m09s), 1616 s (26m56s). Reading
against READY time:

- A READY posted just after a wave snapshot waits almost the whole gap
  (up to 1616 s observed, 2026-12-11T00:14:35Z to 2026-12-11T00:41:31Z);
  a READY posted just before a wave waits minutes. Wait is therefore a
  decreasing function of READY time inside a gap, and near-constant inside
  a wave (intra-wave gaps of 7-61 s mean). This is the distribution the
  brief asked for: it is wave-quantized, not continuous.
- git48's READY at 2026-12-11T00:28:47Z sits 852 s into the longest gap;
  it waited the remaining 764 s to wave 6. git24's READY at
  2026-12-11T00:37:35Z sits 1380 s into the same gap and waited 248 s.
  Both numbers are the gap remainder, nothing else.
- The other rows "landed 2026-12-11T00:17Z-00:44Z" in the brief are, in
  git-record terms, wave-5 rows (commits 2026-12-11T00:11:39Z-00:14:35Z,
  14 rows) whose LANDED notes plausibly trail the commits by minutes, plus
  the two wave-6 rows above. Their individual READY times are not in this
  clone, so no per-row wait is invented for them; what is proven is that
  any READY posted between 2026-12-11T00:14:35Z and 2026-12-11T00:41:31Z
  faced the same 1616 s gap, and its wait was bounded by where in the gap
  it posted.

### rc125 retries during waits: none possible seat-side (code + timing)

- Door retries happen *before* READY, inside one `run_row` call:
  `burst/supervisor.py:406-422` tries doors in sequence; rc125 (stall cut,
  `:158-160`) marks the door cooling for `HANG_COOL_S=3h` (`:38`, `:421`)
  and moves to the next door. If the agent nevertheless left commits, the
  loop breaks at `:418` and proceeds to test, push, SEEN, READY (`:447-450`).
  Only with zero commits does it post the `no change ... rc 125; doors
  tried:` note and return `'nothing'` (`:436-439`).
- After READY, `run_row` returns and the seat claims its next row
  (`agent_loop`); there is no seat turn running during the wait to retry
  anything. A retry during the wait would require a new turn on the same
  row, which the supervisor only starts for a todo/claimed row it may
  claim (`:36-37`, `:476+`), not for a row whose newest note is its own
  READY.
- Timing confirms it for the anchor case: the rc125 history at
  2026-12-10T22:20:41Z precedes git48's READY (2026-12-11T00:28:47Z) by
  2h08m06s. It belongs to the pre-READY attempt history of that seat, not
  to the 15m12s wait.

### Lease expiry during the wait: landed anyway, no in-tree mechanism

The brief states the lease expired during git48's wait (checker scan,
2026-12-11). In this clone there is no lease to renew: a hub claim has no
TTL (`studies/git31-queue-claim-latency-1210.md:61-62`, 2026-12-10) and the
60-minute horizon in `status.py`/`zombie.py` is reporting-only
(`studies/git30-stale-claim-expiry-handling-1210.md:71-80`, 2026-12-10).
Whatever board-side lease the checker scan observed, the outcome is the
evidence: the row LANDED at 2026-12-11T00:43:59Z after the reported expiry,
with no renewal note in the record. Lease expiry therefore did not block
landing, and no code path in `fleet_waiting.py` or `landing_process.py`
consults claim state when deciding a READY row's verdict.

### Honest negatives

- Board READY/LANDED notes are not in this clone; only the two pairs above
  (brief-supplied, dated 2026-12-11) have both timestamps. All other waits
  are wave-bounded, not measured per row.
- Commit-to-LANDED-note lag (148 s and 149 s) is n=2. It shows the two
  board waits share the same structure (wait-to-commit + ~2.5 min note lag);
  it is not a general constant and is never used here to convert commit
  times into LANDED times for other rows.
- Wave gaps are irregular (204 s to 1616 s), so "wait for the wave" gives
  no predictable minute. It gives a bound and a shape, not a schedule.

## Sources

Reference date for this study: 2026-12-11. Tool/API sources within 60 days;
method sources within 2 years; all rows below are fleet artefacts dated
2026-12-08 to 2026-12-11, in-threshold on either clock.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: git48 READY/LANDED/lease/rc125 timestamps (cycle51 replacements) | 2026-12-11 | row `t_261211005244bafdd1` brief | Tool, within 60d |
| 2 | Sister brief (git24): row `t_261210204728fb3bd1` FIX/READY/LANDED timestamps | 2026-12-11 | row `t_261211005244bafdd1` brief, Allocation | Tool, within 60d |
| 3 | Landing commits wave 5 (14 rows, `3cee3ebb1869` to `3463d26a2245`) | 2026-12-11 | `git log` on base `2804a73cff3a` | Tool, within 60d |
| 4 | Landing commits wave 6: `6cef54a39973` (git48), `147a8891f066` (git24) | 2026-12-11 | `git log` on base `2804a73cff3a` | Tool, within 60d |
| 5 | Landing-process snapshot pass | 2026-12-10 | `superleader/landing_process.py:973-987` (commit `07cb77c`) | Tool, within 60d |
| 6 | Burst door rc125 path and READY return | 2026-12-10 | `burst/supervisor.py:126-169,337-342,406-452` (commit `491f63a`) | Tool, within 60d |
| 7 | Waiting-row reader, 30-minute default threshold | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | Tool, within 60d |
| 8 | Lander queue fairness study (FIFO + snapshot) | 2026-12-10 | `studies/git8-lander-queue-fairness-1210.md` (commit `dfc7e4fc0d88`) | Method, within 2y |
| 9 | Stale-claim expiry handling study (60-min reporting horizon) | 2026-12-10 | `studies/git30-stale-claim-expiry-handling-1210.md:71-80` (commit `3df41a335210`) | Method, within 2y |
| 10 | Queue-claim latency study (no in-tree claim TTL) | 2026-12-10 | `studies/git31-queue-claim-latency-1210.md:61-62` (commit `f706bdc25d013a`) | Method, within 2y |
| 11 | Lander first-try rate study (FIX-after-READY holds) | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` (commit `29687f43a406`) | Method, within 2y |
| 12 | Lander round economics study (latency bucket kept separate) | 2026-12-10 | `studies/lander-round-economics-1210.md` (commit `aeebbb85c919`) | Method, within 2y |

## Findings

1. **The wait is wave-quantized.** Landing commits cluster into waves of
   7-61 s mean intra-wave gaps separated by silent gaps of 204 s to 1616 s
   (2026-12-10T23:12Z to 2026-12-11T00:41Z, 51 row commits). The mechanism
   is in-tree: `process_queue` loads one snapshot and processes it in order
   (`landing_process.py:983-987`), so a READY that misses a snapshot waits
   for the next pass however ready it is.
2. **Wait depends on READY time, not on seat effort.** Same-wave pair:
   READY 528 s apart, waits 516 s apart, commits 12 s apart
   (2026-12-11T00:28:47Z and 2026-12-11T00:37:35Z READYs, wave 6). Later
   READY in a gap = shorter wait, one-for-one. No seat action in the gap
   is needed or visible to explain either wait.
3. **The anchor wait is ordinary.** git48's 912 s board wait
   (2026-12-11T00:28:47Z to 2026-12-11T00:43:59Z) is under the maximum
   observed inter-wave gap (1616 s, 2026-12-11T00:14:35Z to
   2026-12-11T00:41:31Z) and under the fleet's own 30-minute waiting
   threshold in `fleet_waiting.py:78` (by 888 s). Nothing about it called
   for seat intervention.
4. **rc125 retries do not occur during a wait.** rc125 is handled pre-READY
   inside `run_row` (cool the door 3 h, try the next door,
   `burst/supervisor.py:406-422`); after READY the seat moves to its next
   row. The anchor seat's rc125 history at 2026-12-10T22:20:41Z predates
   its READY by 2h08m06s.
5. **Lease expiry did not block landing.** The row landed at
   2026-12-11T00:43:59Z after the checker-scan expiry, and no in-tree code
   consults a claim lease on the READY path (`fleet_waiting.py:78-84`,
   `landing_process.py:973-987`). Renewing a lease during a wait has no
   observed effect to buy.
6. **Re-push cannot shorten a wave wait and can damage the wait.** The
   lander waits on its own pass, not on push arrivals; the READY note
   names a branch and sha (`fleet_waiting.py:86-88` readers; `ready_note`
   parse), so a new sha pushed without a new SEEN+READY makes the branch
   head differ from the sha the lander will land, and a FIX-after-READY
   hold (git48 first-try study, 2026-12-10) is the only legitimate way the
   sha changes mid-wait.

## Ranked recipe (seat rules for the wait; first = do first)

Criteria (each scored 1-5, 5 best): **C1** landing safety (5 = can never
jeopardise a valid READY landing) · **C2** seat cost (5 = free, or the seat
does useful work instead) · **C3** evidence fit (5 = directly observed in
the 2026-12-11 window) · **C4** checkability (5 = a reader can verify the
rule from board notes or git log).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **A. Wait for the wave; the seat is freed at READY.** Post SEEN+READY (branch, sha, CHECK output), end the turn on this row, take the next row. Landings arrive in snapshot waves (gaps 204-1616 s observed); the wait is the lander's clock, not the seat's. | 5 | 5 | 5 | 4 | **19** |
| 2 | B. Read-only recheck only after the fleet threshold. If the wait passes 30 min (`fleet_waiting.py` default), re-read the row: newest note still READY and branch head still the READY sha = keep waiting; a FIX note = the wait is over, work the FIX and answer with a new SEEN+READY (K05). Never write during a pure wait. | 5 | 4 | 4 | 5 | 18 |
| 3 | C. Renew/repair the lease. **Rejected as a wait action:** no in-tree lease mechanism exists to renew (git31 study, 2026-12-10), the anchor row landed after reported expiry (2026-12-11T00:43:59Z), and no verdict path reads lease state. Chase a lease only if the board itself refuses a note. | 3 | 2 | 2 | 2 | 9 |
| 4 | D. Re-push the same sha on a timer. **Rejected:** the lander is waiting for its next pass, not for a push; the sha is already on the branch the READY note names. Pure door burn with no landing effect. | 2 | 1 | 1 | 3 | 7 |
| 5 | E. Push a new sha during the wait without a FIX. **Rejected (harmful):** branch head diverges from the sha in the READY note the lander will land; the only legal mid-wait sha change is answering a FIX with new SEEN+READY. | 1 | 1 | 1 | 2 | 5 |

**Winner: A first, B as its threshold guard — sequence A -> B.** At READY
the seat does nothing further for that row (A). The only scheduled
attention is the read-only recheck once the wait exceeds 30 min, which is
also exactly where `fleet_waiting` starts reporting the row to the lead
(B). C, D and E are rejected for this job: none of them can move a wave,
and E actively breaks the sha contract. Expected effect: zero wasted door
turns during waits, no sha divergence, and waits that are long purely
because a 1616 s gap intervened (as on 2026-12-11T00:14Z-00:41Z) are
correctly left alone instead of being "fixed" by the seat.

### Execution steps (for the follow-up builder row)

1. **Red first:** a test or checklist lint asserting the builder landing
   checklist (`docs/howto/landing.md`) names the wait rules A and B
   (READY frees the seat; read-only recheck at 30 min; no re-push, no
   lease chase during a wait). Watch it fail on the current text.
2. **Wire A+B** into `docs/howto/landing.md` as the post-READY seat rule,
   citing the wave evidence (51 row commits, 2026-12-10T23:12Z to
   2026-12-11T00:41Z; gaps 204-1616 s) and the same-wave pair
   (2026-12-11T00:28:47Z / 2026-12-11T00:37:35Z).
3. **Verify:** the new test green, then `python3 -m pytest -q` green;
   re-measure on the next window by rerunning the wave script in Check —
   A is proven when no seat turn is spent originating from a pure wait
   (no BURST no-change or re-push note whose row's newest note is READY).

## Row handoff note

Prior work reused, not duplicated: git8 queue fairness (FIFO + snapshot,
commit `dfc7e4fc0d88`, 2026-12-10), git48 first-try rate (FIX holds,
commit `29687f43a406`, 2026-12-10), git30 stale-claim horizon (commit
`3df41a335210`, 2026-12-10), git31 no-TTL claim (commit `f706bdc25d013a`,
2026-12-10), lander round economics latency bucket (commit `aeebbb85c919`,
2026-12-10), `landing_process.process_queue`, `burst/supervisor.py` rc125
path, `fleet_waiting.waiting`. The brief-named predecessor git2 fill17
lander-wave-batching is absent on this branch base `2804a73cff3a`
(2026-12-11T01:27:30Z); the wave measurement here is fresh from `git log`,
so nothing is duplicated and nothing is borrowed unverified. Gap closed:
the seat-side wait is wave-quantized (Finding 1-2), rc125 and lease expiry
are pre-/non-wait phenomena (Findings 4-5), and the ranked seat rules are
A (wait for wave, seat freed) then B (read-only recheck at 30 min), with
lease renewal, same-sha re-push and new-sha re-push ranked and rejected.

- **File:** `docs/howto/landing.md` (follow-up builder row), driven by the
  red test in step 1.
- **Check:** `python3 -m pytest -q` — must fail red on current text for
  step 1's test, pass after wiring; wave re-measurement per Check below.

## Check

Brief CHECK (this row):

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-to-landed-wait-1210.md`
— must print >= 5 dated lines (Done-when 1).

Freshness: `python3 tools/study_freshness_check.py
studies/ready-to-landed-wait-1210.md` — exits 0, no STALE line.

Wave recomputation (read-only): list burst row commits on `main` between
2026-12-10T23:00Z and 2026-12-11T00:55Z via
`git log --pretty='%H|%at|%s'`, keep subjects containing `row t_`, convert
epochs to UTC, chain gaps <= 180 s into waves. Expected: 6 waves, 51 rows,
inter-wave gaps 204 s, 1575 s, 989 s, 429 s, 1616 s.

Full suite: `python3 -m pytest -q`.
