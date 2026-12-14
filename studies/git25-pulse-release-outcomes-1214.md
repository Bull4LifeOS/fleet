# SL-GOAL study: git25 pulse-release-outcomes - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes (fill4 cycle393)

Slug: `git25-pulse-release-outcomes-1214` · Seat: git25 · Row: t_261214103334806a91 (SL-GOAL fill4, cycle393) ·
Study date: 2026-12-14 · Subject pulses (brief, tier B): git20 2026-12-14T09:11:45Z, git36 2026-12-14T09:11:52Z ·
Cohort: the 2026-12-11 claimed->todo batch (n=5 flips, 2026-12-11T00:40:33Z-00:40:39Z) and the 2026-12-13
todo re-offer pulse (2026-12-13T12:04:16Z, n=4 claims) as the contrasting pre-state.

FILES: studies/git25-pulse-release-outcomes-1214.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, per `studies/git36-pulse-to-landed-lag-1214.md:13-15` precedent), so the
note ships inside the deliverable and no door pass is claimed. No separate GATES.md is kept: done-when 3
allows only this one study file in git status.

- **ASKS:** One study (15-60 min) for seat git25, fill4 cycle393. After AGENT-PULSE
  `claimed`->`todo` releases, what happens next - same-seat reclaim and land, routed
  claim, or still open? Cases: git20 pulse 2026-12-14T09:11:45Z and git36 pulse
  2026-12-14T09:11:52Z (brief) plus cohort. End in a ranked rule with deciding numbers.
  Deliverable: this one file only; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, extend the gap. Predecessors already settled:
  `studies/git36-pulse-to-landed-lag-1214.md` (2026-12-14: git36 pulse->LANDED leg split,
  pulse->SEEN 321 s vs SEEN->LANDED 1011 s of 1332 s; branch 149 s before the pulse, so the
  stamp sits mid-turn, never split an outcome class or looked at git20),
  `studies/pulse-revert-outcomes-1210.md` (2026-12-11, post-scan 2026-12-12: five
  claimed->todo flips in 6 s, seat-matched landed 5/5, row-id-matched 0/5; flip-note winner),
  `studies/git32-pulse-claim-lag-1214.md` (2026-12-14: a pulse on a silent *todo* row ->
  routed claims, median 818.79 min, n=4, 0/4 git-seat claims),
  `studies/claim-lease-lifecycle-1210.md` (2026-12-11: the flip/re-claim pair is the pulse
  mechanically; claim payload carries no TTL/renew), and
  `studies/claim-expiry-todo-flips-1210.md` (2026-12-12: claimed 55 -> 0-git with todo 31;
  totals underdetermine expiry vs landing). Gap owned here: nobody classified the outcome
  (reclaim-and-land / routed / still-open-censored) of a claimed->todo release against the
  landing-opportunity windows, or put today's two pulses 7 s apart side by side.
- **DATA:** Tier B (this row's brief, 2026-12-14): git20 pulse 09:11:45Z, git36 pulse
  09:11:52Z; filing probe 2026-12-14T10:33:02Z (claimed20 / todo32 / blocked11; blocked seats
  git2,10,13,14,16,19,21,24,27,40,42; zero-open(excl) git5,25,49,50 - git20 and git36 in
  neither list). Tier M (measured 2026-12-14 this run): `git log HEAD` at `16a877b`
  (committer 2026-12-14T10:28:26Z); git36 squash `6684bfa` 09:30:15Z; squash batches
  09:12:57Z-09:14:13Z (n=11) and 09:30:15Z-09:32:01Z (n=4); git20 squash count after its
  08:04:23Z hub landing = 0 through HEAD. Tier D: filed stamps decoded from row ids.
  NIC (not in clone): git20's pulsed row id, every hub `claimed_at` / reclaim stamp
  (`burst/supervisor.py:102-106` drops note `at`; no board export exists here).
  `09:11:45` grep = 0 hits repo-wide this run. All intervals recomputed with stdlib
  `datetime` this run.
- **PLAN:** (1) stand-down check (slug free, no `pulse-release-outcomes` file/test existed
  at filing, 2026-12-14); (2) outcome table for the two named pulses with censoring at
  HEAD/probe; (3) recompute the 2026-12-11 batch lags and split burst-off wait from
  post-burst-on lag; (4) contrast the 2026-12-13 todo re-offer cohort (different pre-state);
  (5) ranked recipe with deciding numbers; (6) >=5 dated sources; (7) freshness + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pulse-release-outcomes-1214.md` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; question, method (row sets + time fields
  + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a
  named winner, limits/unscanned scope all present; `git status` shows only this file
  added (pre-existing harness `opencode.json` edit never staged); full suite green.

Stand-down: `studies/git25-pulse-release-outcomes-1214.md` did not exist before this round
(verified 2026-12-14), so no earlier study owns this slug. The in-flight git41
landed-batch-evidence-wave5 study is cited as context only, not duplicated (brief).

## Question

Two AGENT-PULSE stamps fired 7 s apart on 2026-12-14: git20 at 09:11:45Z and git36 at
09:11:52Z (brief). Git36's row `t_261214080618b5b3cc` then committed at 09:14:38Z, posted
SEEN at 09:17:13Z and LANDED at 09:34:04Z (`studies/git36-pulse-to-landed-lag-1214.md:4-7`,
2026-12-14). So: **when a pulse releases a claimed row back to todo, does the same seat
reclaim and land it, does another agent take it, or does it sit open - and what clock
decides which outcome a lead should expect?**

## Method

Row sets and time fields (all dates UTC, 2026-12-14 unless stated):

- **Primary set P2** (n=2, the brief's cases + cohort): git20 pulse 09:11:45Z (tier B; row
  id NIC), git36 pulse 09:11:52Z (tier B) on row `t_261214080618b5b3cc` (filed 08:06:18Z,
  tier D). Fields per case: `pulse_at`; `branch_at` (tier M reflog proxy for dispatch,
  git36 09:09:23Z - **not** the board `claimed_at`, which is hub-side and unscanned);
  `commit_at` (tier M builder commit); `seen_at` / `landed_at` (tier B); `squash_at`
  (tier M main commit naming the row). Censoring instant for outcomes not visible in
  git: HEAD `16a877b` 10:28:26Z (tier M), then the brief probe 10:33:02Z (tier B).
- **Cohort C5** (n=5, prior claimed->todo batch): flips 2026-12-11T00:40:33Z-00:40:39Z on
  git8/git12/git38/git39/git40, outcomes from the post-scan in
  `studies/pulse-revert-outcomes-1210.md:140-170` (2026-12-12 scan): seat-matched landing
  commits 02:12:51Z-02:31:00Z. Flip instants inside the 6 s window are unknown per seat,
  so lags use the batch midpoint 00:40:36Z and say so. Burst ON ~02:03:00Z (tier B in the
  same study) splits opportunity wait from work lag.
- **Contrast set T4** (n=4, different pre-state): the 2026-12-13T12:04:16Z pulse on a
  silent *todo* row - not a claimed->todo release - followed by routed claims at median
  818.79 min (`studies/git32-pulse-claim-lag-1214.md:98-108`, 2026-12-14). Used only to
  test whether one pulse rule can cover both pre-states; endpoints differ (claim vs land)
  and are labelled.
- **Outcome classes:** `L-same` landed with a same-seat commit after the pulse;
  `L-other` landed by another seat/routed agent; `R` reclaimed (someone) but no landing
  visible by the censor instant; `U` still open at seat level at the probe with no
  landing visible in git (row-level state NIC); `X` row id not in clone. A class is
  claimed only on a row-id/sha match naming the row (the pulse-revert study's E6 rule,
  `studies/pulse-revert-outcomes-1210.md:162-170`); seat-level evidence is labelled.
- **Opportunity bands:** main-squash batch windows on 2026-12-14 (tier M this run):
  09:12:57Z-09:14:13Z (n=11), 09:30:15Z-09:32:01Z (n=4). A pulse 65-72 s before a batch
  start can still miss it if SEEN posts after the batch closes.
- **Medians** are ordinary medians of the stated n; n=2 medians are midpoints and are
  labelled. Rates on n=2 are counts with a denominator, never fleet rates.
- **Unscanned scope (stated honestly):** hub `claimed_at`/reclaim stamps for both cases;
  git20's pulsed row id and its board state at the probe beyond seat-level
  not-zero-open / not-blocked (tier B); whether git36 re-claimed after the pulse or
  worked unclaimed (both paths exist in code, below); the hub-side meaning of an
  AGENT-PULSE stamp (no in-tree consumer exists,
  `studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11).

Mechanism anchors (in-tree, read 2026-12-14): the seat loop claims a row only in
`todo`/`open` (`burst/supervisor.py:38` `CLAIM_STATUS`; claim call `:612-613`), so a
`claimed`->`todo` flip is exactly what makes the next loop iteration claim it again -
"that flip/re-claim pair is the pulse, mechanically"
(`studies/claim-lease-lifecycle-1210.md:84-88`, 2026-12-11). A refused claim (403) does
not stop the work either: the seat works rows unclaimed (`burst/supervisor.py:612-621`),
so a commit after a pulse proves work continued, not which claim path carried it.
The one-turn bound is `AGENT_S = 3600` s (`burst/supervisor.py:34`); SEEN then READY post
together after a green pytest (`burst/supervisor.py:537-538`).

## Results

### Primary cases P2: two pulses, 7 s apart, opposite visibility (2026-12-14)

| Case | pulse_at (UTC) | Prior landing-visible stamp | First same-seat motion after pulse | Outcome class | Pulse -> LANDED |
|---|---|---|---|---|---:|
| git36 `t_261214080618b5b3cc` | 09:11:52Z | branch 09:09:23Z (**149 s before** pulse, tier M) | commit 09:14:38Z = **+166 s**; SEEN 09:17:13Z = +321 s | **L-same** (squash `6684bfa` 09:30:15Z + hub LANDED 09:34:04Z name the row) | **1332 s** |
| git20 (row id NIC) | 09:11:45Z | squash 07:59:30Z, hub LANDED 08:04:23Z (-4335 s / -4042 s, tier M/B) | none in git through HEAD 10:28:26Z | **U/X censored**: no landing-visible commit in **4601 s**; seat not zero-open(excl) and not in blocked11 at probe 10:33:02Z (+4877 s, tier B) | censored (>4601 s) |

Counts (n=2): L-same landed **1/2**; L-other **0/2** proven; R proven **0/2** (a reclaim
stamp is NIC for both); U/X censored **1/2** (git20); proven still-`todo` **0/2** - the
clone cannot prove git20's row sat in todo rather than re-claimed-but-unlanded.

Read of the git36 leg against the opportunity windows: the pulse fired 65 s before the
09:12:57Z squash batch opened, but the builder commit landed 25 s *after* that batch
closed (09:14:38Z vs batch end 09:14:13Z, tier M this run) and SEEN posted at +321 s, so
the row waited for the next batch: commit -> squash 937 s, squash -> hub LANDED 229 s
(`studies/git36-pulse-to-landed-lag-1214.md:137-141`, 2026-12-14). Agent leg
(pulse -> SEEN) 321 s = 24.1% of pulse -> LANDED; sweep leg 1011 s = 75.9%. A live-holder
reclaim, if it happened, sits in the window (09:11:52Z, 09:14:38Z] - at most 166 s after
the pulse - or the seat worked unclaimed; the outcome (landing under the same row id)
does not depend on which claim path carried it.

### Cohort C5: the 2026-12-11 batch - the wait was the burst being off

| Leg (midpoint flip 2026-12-11T00:40:36Z) | n | Values (s) | Median / range |
|---|---:|---|---|
| flip -> git landing commit | 5 | 5535 / 5591 / 5624 / 6587 / 6624 | **5624, range 5535-6624** |
| flip -> burst ON ~02:03:00Z (opportunity wait) | 5 | 4944 (same for all; midpoint) | 4944 = **87.9%** of the median flip->land lag |
| burst ON -> git landing commit | 5 | 591 / 647 / 680 / 1643 / 1680 | **680, range 591-1680** |

Outcome counts (post-scan 2026-12-12): seat-matched landed **5/5**; row-id-matched to the
flip note **0/5** (the flip note named seats, not rows) -
`studies/pulse-revert-outcomes-1210.md:162-170`. Today's git36 case is stricter and
faster: row-id-matched landing (squash subject names `t_261214080618b5b3cc`) at +1332 s
with the burst already on, against C5's 5624 s median where 87.9% of the median lag is
waiting for the burst to turn on. In both cohorts the release->land lag reads mostly as
"time to the next landing opportunity", not reclaim speed: the post-opportunity legs are
680 s (C5 median, n=5) and 321 s pulse->SEEN (git36, n=1) - both far under the 3600 s
one-turn bound.

### Contrast T4: a pulse on a silent todo row is a different event

| Set | Pre-state at pulse | First motion | n | Median |
|---|---|---|---:|---:|
| T4 (2026-12-13T12:04:16Z) | todo, silent, unclaimed | routed claim by non-git agent | 4 | **818.79 min = 49 127 s** (range 790.55-869.55 min); git-seat claims 0/4 |
| P2 git36 (2026-12-14) | claimed, live turn (branch 149 s old) | same-seat commit | 1 | **166 s** (SEEN at 321 s) |

Same word, opposite pre-state, motion lags 296x apart on the commit/claim endpoint
(49 127 s vs 166 s; endpoints labelled, not pooled). Any rule that reads "pulse" without
the pre-flip status mixes a mid-turn release on a working seat with a re-offer on a row
nobody holds.

### Bands summary

| Band | Leg | n | Median / point | Date |
|---|---|---:|---:|---|
| C5 batch | flip -> landing commit | 5 | 5624 s (5535-6624) | 2026-12-11T00:40:33Z-00:40:39Z flips |
| C5 batch | burst ON -> landing commit | 5 | 680 s (591-1680) | 2026-12-11T02:03:00Z -> 02:12:51Z-02:31:00Z |
| P2 git36 | pulse -> SEEN / LANDED | 1 | 321 s / 1332 s | 2026-12-14T09:11:52Z |
| P2 git20 | pulse -> landing-visible | 1 censored | >4601 s (HEAD), >4877 s (probe) | 2026-12-14T09:11:45Z |
| T4 re-offer | pulse -> claim (routed) | 4 | 49 127 s (47 433-52 173) | 2026-12-13T12:04:16Z |

## Deciding numbers

1. **Pre-state + liveness decides the band, not the pulse.** Live claimed holder (git36):
   commit +166 s, segment done by +321 s, LANDED +1332 s (2026-12-14). Silent todo row:
   routed claim median 49 127 s, 0/4 git-seat claims (2026-12-13 pulse). The pulse stamp
   alone carries neither signal.
2. **The opportunity window owns release->land lag.** C5 median flip->land 5624 s is
   87.9% burst-off wait (4944 s); post-opportunity median is 680 s. Today the commit
   missed the 09:12:57Z-09:14:13Z batch by 25 s and paid 937 s commit->squash into the
   09:30:15Z batch - a 65 s head start on the batch bought nothing because SEEN posted
   321 s after the pulse, 180 s after the batch closed.
3. **One of today's two cases is censored past the one-turn bound.** Git20: no
   landing-visible commit in 4601 s through HEAD 10:28:26Z (3.45x git36's full
   pulse->LANDED 1332 s; > `AGENT_S` 3600 s), yet the seat is neither zero-open(excl) nor
   blocked11 at the 10:33:02Z probe (tier B). "Still open, unlanded in git" is proven at
   seat level; *which* row state (todo vs re-claimed) is not - that distinction needs the
   hub stamps this clone structurally drops (`burst/supervisor.py:102-106`).
4. **Clustered pulses are one sweep, read as a set.** Today: 2 pulses in 7 s. C5: 5 flips
   in 6 s (2026-12-11T00:40:33Z-00:40:39Z). Earlier wave: 48 rows flipped in 52 s
   (2026-12-10T21:37:54Z-21:38:46Z, `studies/claim-lease-lifecycle-1210.md:152`,
   2026-12-11). Coincidence is not a mechanism: read every affected holder live before
   reassigning any of them (pulse-revert rule 5, 2026-12-11).

## Ranked recipe: handling a claimed->todo pulse release (first = do first; winner named)

Weights: no stolen/duplicate work 0.30, knowability at next scan 0.25, speed to land 0.25,
simplicity 0.20. Scores 1-5.

| Rank | Rule | Stolen-work safety | Knowability | Speed | Simple | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Classify pre-state + liveness before touching the row.** Read the holder live (branch/commit/SEEN recency): a live claimed holder keeps the row - judge it at SEEN within the 3600 s one-turn bound (`burst/supervisor.py:34`), never reassign on the flip alone. Only a silent/dead holder (no live session/writes past the horizon) goes to release + re-route by score (kit S06). Deciding numbers: git36 live holder committed +166 s and posted SEEN +321 s (2026-12-14); T4 silent todo rows were claimed by routed agents at median 49 127 s with 0/4 git-seat claims (2026-12-13) - the two pre-states need opposite handling. | 5 | 3 | 5 | 4 | **4.30** |
| 2 | **Post one flip note per row naming row id, seat, pre-flip status, pulse time and the live-read verdict; count outcomes only on row-id/sha match, `unknown` explicit.** Deciding numbers: row-id-matched reclaim today 0/2 (hub stamps NIC, `burst/supervisor.py:102-106`); C5 row-id-matched 0/5 vs seat-matched 5/5 (2026-12-11/12); git20 is classifiable only to U/X in this clone. Without the note the next study inherits the same censoring. | 4 | 5 | 3 | 3 | 3.80 |
| 3 | **Judge release->land against opportunity windows, splitting at SEEN.** Report pulse->SEEN (agent leg) vs SEEN->squash (sweep leg); a commit posting just after a batch close predicts ~one sweep interval of extra wait, not agent slowness. Deciding numbers: git36 split 321 s / 1011 s (24.1% / 75.9% of 1332 s) after missing the batch by 25 s; C5 post-opportunity median 680 s vs flip->land median 5624 s (87.9% burst-off). | 3 | 4 | 4 | 4 | 3.70 |
| 4 (REJECTED) | **One pulse clock for every AGENT-PULSE, or auto-reassign the row to another seat on every flip.** Deciding numbers against: one word covers a 166 s same-seat commit (2026-12-14) and a 49 127 s median routed claim (2026-12-13); auto-reassign on a live holder risks two holders on one row (the flip/re-claim pair is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 2 | 5 | 2.30 |

Winner: rule 1. It is the only rule that separates today's two outcomes before spending
anything: git36's live holder should never have been reassigned (its +166 s commit proves
the point), and git20's censored 4601 s is precisely the case rule 1 sends to a live read
of the seat - transcript/writes, mid-turn check - instead of a blind re-route. Rule 2 is
the instrument that makes rule 1 auditable next time; rule 3 keeps the lead from blaming
the agent for sweep-phase wait. Falsifiable check for the winner: on the next
claimed->todo batch, if a live-verdict holder (commit/SEEN within 3600 s before the
pulse) fails to land by the second sweep batch after its SEEN in more cases than silent
holders do, rule 1's live/silent split is wrong and re-rank.

## Limits / unscanned scope

- **L1. n=2 primary, one fully stamped, one censored.** Git36 carries pulse/commit/SEEN/
  squash/LANDED stamps (tiers B/M); git20 carries a pulse stamp and a censoring horizon
  only. Rates on n=2 (`1/2` landed-visible) are descriptive counts of this pair, never
  fleet rates; the C5/T4 cohorts carry the medians.
- **L2. Git20's row id and board state are NIC.** `09:11:45` returns 0 hits in this clone;
  no git20 squash exists after 07:59:30Z through HEAD 10:28:26Z (tier M this run). The
  seat-level still-open reading rests on the tier-B probe lists (not zero-open(excl),
  not blocked11, 2026-12-14T10:33:02Z). Whether the released row sat `todo`, was
  re-claimed unlanded, or was worked unclaimed is unproven and stated as such.
- **L3. Reclaim is inferred, not stamped.** Git36's commit 166 s after the pulse bounds
  any same-seat reclaim to <=166 s *or* the worked-unclaimed path
  (`burst/supervisor.py:612-621`); both land the row identically. Branch creation
  (09:09:23Z, reflog proxy) is not the board `claimed_at`.
- **L4. C5 outcomes are seat-matched, lags midpoint-based.** Per-seat flip seconds inside
  2026-12-11T00:40:33Z-00:40:39Z are unknown; the 5624 s median carries a +/-3 s flip
  window (immaterial) but the 4944 s burst-on split uses the brief's ~02:03:00Z
  burst-ON stamp, labelled tier B (`studies/pulse-revert-outcomes-1210.md:145-170`).
- **L5. T4 contrast endpoints differ.** T4 measures pulse->claim on todo rows; P2 measures
  pulse->commit/SEEN/LANDED on claimed rows. The 296x motion ratio compares first
  visible motion across endpoints and is used only for the pre-state decision, never
  pooled into one rate.
- **L6. Pulse semantics hub-side.** What an AGENT-PULSE flips, and whether git20/git36
  were flips of claimed rows or re-offers, is defined hub-side; this study takes the
  brief's `claimed`->`todo` release framing as tier B and asserts no causation beyond
  the timestamps. No in-tree AGENT-PULSE consumer exists (2026-12-11 predecessor grep).
- **L7. Probe/clock mixing.** Git-clock stamps (tier M) and hub probe stamps (tier B) are
  kept in separate columns; the 09:08:11Z and 09:35:45Z on-day probes cited by
  predecessors are context only and no flow identity is drawn across them (filings
  between probes are unscanned here).
- Fleet repo only; no engine/bot code, keys or account ids; this study file only.

## Dated sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214103334806a91): git20 pulse 2026-12-14T09:11:45Z, git36 pulse 09:11:52Z; probe 10:33:02Z claimed20/todo32/blocked11, blocked git2,10,13,14,16,19,21,24,27,40,42, zero-open(excl) git5,25,49,50 | 2026-12-14 | tool (60 d) | P2 pulse stamps, censoring probe, seat lists |
| S2 | `studies/git36-pulse-to-landed-lag-1214.md` (git36 branch 09:09:23Z, commit `2db79da` 09:14:38Z, SEEN 09:17:13Z, squash `6684bfa` 09:30:15Z, LANDED 09:34:04Z; split 321 s / 1011 s) | 2026-12-14 | tool (60 d) | Git36 leg stamps, opportunity-miss decomposition |
| S3 | `git log HEAD` measured this run at `16a877b` (10:28:26Z): batches 09:12:57Z-09:14:13Z n=11 and 09:30:15Z-09:32:01Z n=4; git20 squashes = 0 after 07:59:30Z; `09:11:45` grep 0 hits | 2026-12-14 | tool (60 d) | Censor horizon, batch windows, NIC evidence |
| S4 | `studies/pulse-revert-outcomes-1210.md` (C5 flips 2026-12-11T00:40:33Z-00:40:39Z; post-scan seat-matched landed 5/5 at 02:12:51Z-02:31:00Z, row-id-matched 0/5; burst ON ~02:03Z) | 2026-12-11 / scan 2026-12-12 | tool (60 d) | Cohort C5 stamps and match rule |
| S5 | `studies/git32-pulse-claim-lag-1214.md` (pulse 2026-12-13T12:04:16Z; pulse->claim median 818.79 min n=4; git-seat claims 0/4; backlog 49 todo / 0 claimed git at 2026-12-14 ~02:35Z) | 2026-12-14 | tool (60 d) | Contrast set T4, pre-state split |
| S6 | `studies/claim-lease-lifecycle-1210.md` (flip/re-claim pair is the pulse mechanically; 48-row flip wave 2026-12-10T21:37:54Z-21:38:46Z; claim has no TTL/renew) | 2026-12-11 | method (2 y) | Mechanism, clustered-flip band |
| S7 | `studies/claim-expiry-todo-flips-1210.md` (claimed 55 -> 0-git, todo 31 at 2026-12-12T00:47:00Z; totals underdetermine expiry vs landing) | 2026-12-12 | method (2 y) | Why totals alone cannot classify a release |
| S8 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:38` (CLAIM_STATUS), `:94` (claim payload), `:102-106` (notes_of drops `at`), `:537-538` (SEEN then READY), `:612-621` (claim if todo/open, else work unclaimed on 403) | 2026-12-14 | tool (60 d) | Mechanism anchors, why reclaim stamps are NIC |
| S9 | `studies/git25-refill-lag-wave-1214.md` (on-day probes 2026-12-14T08:52:39Z claimed20/todo16/blocked11 and 09:35:45Z claimed44/todo12/blocked11; 09:08:11Z probe brief-only) | 2026-12-14 | tool (60 d) | Probe context, tier discipline (L7) |

In-threshold tally: 9 dated sources, 2026-12-11 to 2026-12-14 (all within 60 days).

## CHECK

`test -f studies/git25-pulse-release-outcomes-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pulse-release-outcomes-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-pulse-release-outcomes-1214.md`
must exit 0 with no STALE line.

Scope: `git status --porcelain` shows only `studies/git25-pulse-release-outcomes-1214.md`
added (pre-existing harness `opencode.json` edit excluded, never committed).

## FILES

- studies/git25-pulse-release-outcomes-1214.md (new, this study only)
