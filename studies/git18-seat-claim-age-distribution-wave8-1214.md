# SL-GOAL study: git18 seat claim-age distribution wave8 - claims resolve in sweeps; row age bounds claim age, never equals it

Slug: `git18-seat-claim-age-distribution-wave8-1214` · Seat: git18 · This row: `t_261214122044c4784a` (SL-GOAL fill6 cycle397, filed 2026-12-14T12:20:44Z by row-id decode) · Cohort: the wave-8 probe 2026-12-14T12:15:54-12:16:44Z (this row's brief, tier B) reading claimed31 / todo14 / blocked12.

Study date: 2026-12-14.

FILES: studies/git18-seat-claim-age-distribution-wave8-1214.md (new; this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-14): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git18-backlog-age-tail-1214.md:11` and `studies/git21-blocked-seat-recovery-wave6-1214.md:10`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git18-seat-claim-age-distribution-wave8-1214.md` answering one question: at the wave-8 probe (2026-12-14T12:15:54-12:16:44Z, claimed31/todo14/blocked12), what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh/carried split), and what should a lead do per band? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) and `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the wave-6 filed/landed table from `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14); the commit->LANDED bracket from `studies/git46-wave5-seat-latency-1214.md` (2026-12-14); the band-keyed-to-board-constants method and tier vocabulary from `studies/git18-backlog-age-tail-1214.md` (2026-12-14); the NIC proof for claim instants from `burst/supervisor.py:102-106` (read 2026-12-14). Gaps only this file fills: (1) no prior wave-8 file reads the claim-age distribution at a probe - wave8 siblings own cycle-time, recovery, escape-rate, pace and double-landing facets, not the age distribution; (2) the wave-8 emptying cohort (n=8, commits measured this run) gives the first two-wave age comparison (wave-8 vs wave-6 probes); (3) the sweep-locked resolution law (fresh vs carried legs inside one 26 s batch) is quantified here for wave 8 and the unlabeled 11:58Z sweep.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `dab81fe` (committer 2026-12-14T12:22:46Z, tier C, `git log` this run): the 8 wave-8 commits 12:13:12-12:13:38Z with their row ids, and the 13-commit 11:58:01-11:58:48Z sweep. Tier B (this row's brief, 2026-12-14): hub window 12:15:54-12:16:44Z, claimed31/todo14/blocked12, doubles git2,4,10,16,19,21,24,27,40,42, zero-open git1,11,13,14,18,29, blocked12 set git1,2,10,13,14,16,19,21,24,27,40,42, landed >=1723 (8 new since 12:14:06Z). Tier D: row-id decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC) for the 8 cohort rows and this row (filed 12:20:44Z). Tier M: medians, bands, spans and brackets recomputed with stdlib `datetime`/`statistics` this run. Claim instants are NIC: `burst/supervisor.py:102-106` drops note `at`, no board export, no JSONL (`.superleader/` gitignored), so per-row claim ages of the claimed31 are unscanned and every age below is a filed-based bound, never a claim point.
- **PLAN:** (1) freeze the wave-8 cohort (the 8 seats emptied at the probe) and its commits; (2) compute row age at probe (upper bound on claim age) per row; (3) band the ages on the board's own constants and compute medians/rates; (4) repeat for the wave-6 cohort at its 11:17Z probe as the prior-wave comparator; (5) measure the sweep structure (spans, cadence, fresh vs carried legs) and the commit->hub-land bracket; (6) measure the refill lag that sets the age distribution's left edge; (7) rank the lead's per-band rules with deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave8-1214.md) -ge 5` passes with 13 dated sources; results table carries n + medians + rates with row ids and timestamps; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated; claim instants labelled NIC, no invented claim age; `git status` shows only this studies file (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git18-seat-claim-age-distribution-wave8-1214.md` did not exist before this round (checked 2026-12-14 at HEAD `dab81fe`; studies/ holds 1198 files). Prior fills in flight are cited gap-only, not duplicated.

## Question

At the wave-8 probe (2026-12-14T12:15:54-12:16:44Z, this row's brief, tier B) the board reads claimed31 / todo14 / blocked12. **How old are the claims those 31 seats hold, what shape does the claim-age distribution have, and what should a lead do per age band - when per-row claim instants are not readable in this clone?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC)?
- (b) For the cohort that just left the claimed pool at the probe (the 8 wave-8 landings), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does that distribution change wave over wave (wave-8 vs the wave-6 cohort at its 11:17Z probe)?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, three batches 6/4/3, filed->commit as an upper bound on claim->commit, git2 commit 2m39s before its window | Wave-6 comparator, probe definitions, bound discipline |
| `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 per-row filed/landed table (filed 08:24-10:33Z, landed 10:43:21-11:13:07Z); filed->landed is an upper bound on claim latency | Independent cross-check of the 13 wave-6 filed stamps |
| `studies/git46-wave5-seat-latency-1214.md` (2026-12-14) | Wave-5 commit->LANDED bracket 139-181 s | Prior-wave point for the commit->hub-land bracket |
| `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) | Three-leg method; filed->landed must not be misread as recovery speed; row age and resolution speed decouple | The age-vs-stall discipline behind F1/F4 |
| `studies/git18-backlog-age-tail-1214.md` (2026-12-14) | Bands keyed to board constants (IDLE_S), tier discipline, the door-test absence pattern | Band design, provenance, STUDY-note pattern |
| `burst/supervisor.py:32-38` (read 2026-12-14) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` | Band edge at 20 min; claimable vocabulary; no new cap invented |
| `burst/supervisor.py:102-106` (read 2026-12-14) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC, re-read this run |
| `superleader/fleet_waiting.py:24-31,78` (read 2026-12-14) | READY-wait default 30 minutes | The board's own wait constant for band context |
| `superleader/status.py:22-23` (read 2026-12-14) | `_TIME_KEYS` includes `claimed_at` - the vocabulary exists but no row in this clone carries it | Claim-age field defined, absent: unscanned, not assumed zero |
| `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) | blocked12 set = git1,2,10,13,14,16,19,21,24,27,40,42 (HELP seats), study-only | The blocked pool this probe's brief restates |

## Method

**Row set** (all times UTC, 2026-12-14):

- **W8 emptying cohort (primary, n=8):** exactly the 8 seats the brief names as landing at 12:15:54-12:16:44Z - git1, git3, git7, git11, git13, git14, git18, git29. Each has exactly one wave-8 commit, measured this run at HEAD `dab81fe`: git3 `30f9010` 12:13:12Z, git1 `60f464a` 12:13:23Z, git13 `e1ad3db` 12:13:28Z, git11 `db60ced` 12:13:30Z, git14 `7467154` 12:13:32Z, git18 `f7df01e` 12:13:34Z, git7 `75fbe25` 12:13:36Z, git29 `5cfa091` 12:13:38Z (tier C). This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone.
- **W6 comparator (n=13):** the wave-6 seats git2,5,21,22,23,24,25,26,28,29,30,49,50 at their probe 11:17Z (tier B, `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14); filed stamps cross-checked against `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14). Same shape: a cohort that left the claimed pool at its own probe.
- **The 11:58Z sweep (n=13 commits, 12 seats, git6 twice):** measured this run, 11:58:01-11:58:48Z - the sweep between the wave-6 and wave-8 probes (wave-7 by position; no in-clone brief names it, see L5). Used for sweep structure and the fresh/carried leg split.
- **Refill clock:** this row `t_261214122044c4784a` filed 2026-12-14T12:20:44Z (tier D), 4.00 min after the hub window end; the feed commit `dab81fe` 12:22:46Z (tier C).

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and claim follows filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). Probe instant = the hub window end (12:16:44Z wave-8; 11:17:00Z wave-6); ages at the window start differ by <= 0.77 min and do not move any band. Resolution instant = the commit (tier C); hub-landed instants are tier B and lag commits by 136-212 s (measured below), so age math is done on commits, not hub readings.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-min READY-wait default, `superleader/fleet_waiting.py:24-31`); Band 2: 60-120 min; Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

**Cohort split of the wave-8 eight:** fresh 3 (git11 filed 11:52:56Z; git1 11:34:26Z; git29 11:34:44Z), carried 5 (git13 10:07:30Z; git14 10:07:31Z; git3 09:23:19Z; git7 09:23:33Z; git18 08:53:12Z).

## Results

### Wave-8 cohort: ages at which claims resolved (n=8, probe 12:16:44Z)

| Seat | Row id | Filed (D) | Commit (C) | Filed->commit (min) | Age at probe (min) | Cohort |
|---|---|---|---|---:|---:|---|
| git11 | `t_261214115256a41dd3` | 11:52:56 | 12:13:30 | 20.57 | **23.80** | fresh |
| git29 | `t_2612141134442eb045` | 11:34:44 | 12:13:38 | 38.90 | **42.00** | fresh |
| git1 | `t_261214113426eb9afa` | 11:34:26 | 12:13:23 | 38.95 | **42.30** | fresh |
| git14 | `t_261214100731572bf9` | 10:07:31 | 12:13:32 | 126.02 | **129.22** | carried |
| git13 | `t_2612141007305373a8` | 10:07:30 | 12:13:28 | 125.97 | **129.23** | carried |
| git7 | `t_261214092333cb7725` | 09:23:33 | 12:13:36 | 170.05 | **173.18** | carried |
| git3 | `t_2612140923199bca19` | 09:23:19 | 12:13:12 | 169.88 | **173.42** | carried |
| git18 | `t_261214085312518613` | 08:53:12 | 12:13:34 | 200.37 | **203.53** | carried |

n=8: **median 129.22 min, mean 114.59 min, range 23.80-203.53 min**. Fresh median 42.00 (3/8, 37.5%); carried median 173.18 (5/8, 62.5%).

### Age bands (both waves, ages at each wave's own probe)

| Band | Wave-8 (probe 12:16:44Z) | Wave-6 (probe 11:17:00Z) |
|---|---|---|
| <= 20 min (IDLE_S) | 0/8 | 0/13 |
| 20-60 min | 3/8 - 23.80, 42.00, 42.30 | 5/13 - 43.37-54.58 |
| 60-120 min | **0/8** | **0/13** |
| 120-180 min | 4/8 - 129.22-173.42 | 8/13 - 143.67-172.95 |
| > 180 min | 1/8 - 203.53 | 0/13 |
| median / range | 129.22 / 23.80-203.53 | 143.68 / 43.37-172.95 |

Wave-6 rows and ages at its probe: git2 54.58; git5 43.47, git25 43.43, git49 43.40, git50 43.37; git22 143.78, git23 143.75, git28 143.72, git29 143.68, git30 143.67; git21 153.35; git26 172.92, git24 172.95 (filed stamps cross-checked in-tree, 2026-12-14). Rates: wave-6 fresh share 5/13 (38.5%), carried 8/13 (61.5%), carried median 143.74.

**The shape is wave-invariant and the middle is empty in both waves (0/8, 0/13):** every measured claim resolves either in the fresh band (filed in the immediately preceding fill, 23.8-54.6 min) or in the carried band (129.2-203.5 min). The median moved only 14.46 min (-10.1%) between the wave-6 and wave-8 probes while the band shares held (fresh ~38%, carried ~62%).

### Sweep structure: claims resolve in batches, not individually

| Sweep | Commits (n) | Commit span | Hub window (B) | Probe (B) | Fresh legs (filed->commit) | Carried legs |
|---|---|---:|---|---|---|---|
| wave-6 | 13 (3 batches 6/4/3) | 29 m 46 s | 10:46-11:15Z | 11:17Z | 20.93 (git2) | 111.00-169.07 |
| 11:58Z sweep (wave-7 by position) | 13 (12 seats) | **47 s** | not in brief | - | 23.27-24.18 (8 rows, **55 s spread**) | 154.47-214.53 (5 rows) |
| wave-8 | 8 (1 batch) | **26 s** | 12:15:54-12:16:44Z (50 s) | 12:1x | 20.57-42.30 (3 rows) | 125.97-200.37 (5 rows) |

- Wave-8's 8 commits span 26 s (12:13:12-12:13:38Z); the hub window spans 50 s. All 8 claims - fresh and carried - left the claimed pool inside those 26 s. Mixed cohorts resolve together: 8/8 in one batch.
- The 11:58Z sweep shows the same law tighter: its 8 fresh rows resolved in filed->commit legs of 23.27-24.18 min (spread 0.91 min = 55 s) while its 5 carried rows resolved at 154.47-214.53 min, all inside one 47 s commit span. Resolution age is set by the filing cohort; release is set by the sweep.
- Sweep cadence measured this run: 44.9 min (11:13:07Z -> 11:58:01Z) and 14.4 min (11:58:48Z -> 12:13:12Z); wave-6 probe to wave-8 probe 59.7 min.
- Two wave-8 rows missed one sweep: git1 (filed 11:34:26Z) and git29 (11:34:44Z) resolved at 38.90-38.95 min while the other fill18 rows filed 11:34:28-11:34:49Z resolved at 23.27-24.18 min in the 11:58Z sweep - one 14.4-min sweep later. The cause is unscanned in-clone (FIX/re-READY events are NIC); the effect is a claim resolving one sweep late, not stalled work.

### Commit->hub-land bracket (age math must convert clocks)

Wave-8, measured this run: window start 12:15:54Z minus last commit 12:13:38Z = **136 s** minimum; window end 12:16:44Z minus first commit 12:13:12Z = **212 s** maximum, so commit->hub-land is in [136, 212] s for wave 8. Prior-wave points: wave-5 139-181 s (`studies/git46-wave5-seat-latency-1214.md`, 2026-12-14); wave-6 git2 159 s (`studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). Three waves put the hub lag at roughly 2-3.5 min.

### The age distribution's left edge is the refill lag, not zero

The probe's zero-open seats (git1,11,13,14,18,29 - 6 of the 8 emptied; git3 and git7 already held refill claims at the probe) were refilled within minutes: this row filed 12:20:44Z, 4.00 min after the hub window end and 7.17 min after git18's commit. Same-clock comparators from wave 6: git2's fresh row filed 9.13 min after its previous landing, git5 5.10 min, git25 5.20 min. So a claimed pool at a probe always holds claims of age ~4-9 min at the left edge and carried claims at the right; the youngest claim at the wave-8 probe was minutes old, not zero-age.

## Findings

**F1. Claim age at a probe is bracketed, not readable: [refill lag, resolved carried bound].** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), and a claim follows its row's filing, so row age is an upper bound on claim age. The measured brackets: youngest claims ~4-9 min old (refill lag), oldest resolvable claim age 203.53 min (wave-8) / 172.95 min (wave-6). The claimed31's per-row ages inside that bracket are unscanned; any point claim age would be invented (exam class 4).

**F2. The distribution is bimodal with an empty middle, in both waves.** Bands 60-120 min hold 0/8 (wave-8) and 0/13 (wave-6). A claim either resolves in the fresh band (filed in the immediately preceding fill) or is carried for 2-3.4 h; nothing resolves in between. A lead waiting for a "middle-aged" claim to resolve is waiting for an event this fleet does not produce.

**F3. Resolution is sweep-locked, so age does not predict stall.** Wave-8 resolved 8 claims - ages 23.80-203.53 min - inside one 26 s commit batch; the 11:58Z sweep resolved 13 (ages 23.27-214.53 min filed->commit) inside 47 s. A 203-min-old claim is not a stalled claim: it lands with its sweep. The oldest carried bound observed to resolve was 214.53 min (git17, 11:58Z sweep).

**F4. The age is the filing cohort's, not the seat's.** git18's seat resolved a 203.53-min row while git11's seat resolved a 23.80-min row in the same 26 s batch; the same wave held seats at 42.00 and 173.18 min. Claim age separates cohorts (fresh 37.5-38.5% share in both waves), not seats - the wave-6 reading that pace is a property of the row's fill round holds for age.

**F5. Sweep cadence is the only clock a lead can act on.** Measured cadence between sweeps: 14.4 and 44.9 min this run; probe-to-probe 59.7 min. Rows that miss a sweep (git1, git29) resolve exactly one sweep later. So the actionable signal is a missed sweep, not an age threshold: no measured claim, however old, was still unresolved after its cohort's next sweep.

**F6. The hub clock lags the commit clock by ~2-3.5 min, every wave.** [136, 212] s (wave-8, this run) vs 139-181 s (wave-5) vs 159 s (wave-6 git2). At 20-min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work actually committed.

## Ranked recipe: reading the claimed pool at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (>= 120 min) first; reap a claim only after its cohort misses a sweep, never on an age threshold.** Wait one sweep interval (observed 14.4-44.9 min) past the cohort's observed leg before acting. | Carried band 5/8 wave-8, 8/13 wave-6; empty-middle 0/8, 0/13; every carried claim up to 203.53 min resolved inside its sweep's 26 s batch; sweep cadence 14.4-44.9 min; the oldest carried bound to resolve was 214.53 min. |
| 2 | **Convert hub readings to commit instants before any age math, using the commit->hub bracket [136, 212] s; never quote a hub-landed time as the row's resolution instant.** | Wave-8 [136, 212] s measured this run; wave-5 139-181 s; wave-6 git2 159 s. |
| 3 | **Read the probe mix as three pools with different rules:** claimed -> age-band chase (rule 1); todo -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked12 -> HELP escape, study only, censored from the age distribution. | Probe claimed31 / todo14 / blocked12 (tier B, 2026-12-14); blocked12 set named by the brief and `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14). |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** | 10 doubled seats at probe: git2,4,10,16,19,21,24,27,40,42 (tier B); git6 held two rows inside the 11:58Z sweep itself (tier C). |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed31 age distribution, from filed ages alone.** | Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it). A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** | IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at 23.80-203.53 min inside their sweeps. A fixed cap would reap rows mid-flight and would be a new cap - exam class 11. |

**Falsifier.** The winner is refuted if, at the next probe with >= 8 emptied seats, (a) any band in 60-120 min holds a resolved claim, or (b) a carried claim (bound >= 120 min) sits unresolved after its cohort's next sweep plus one sweep interval. Rescore before the next wave; do not re-word the prediction to fit.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` gitignored). Every age in this file is probe-minus-filed - an upper bound on claim age. The claimed31's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 203-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. Clock tiers.** Hub window and probe counts are tier B (this row's brief); commits are tier C measured this run at HEAD `dab81fe` (2026-12-14T12:22:46Z); filed instants are tier D row-id decodes. Ages at the window start vs end differ by <= 0.77 min and move no band.
- **L3. n=8 and n=13, one day, two probes.** Medians, shares and brackets describe these cohorts; they are not fleet rates. The wave-invariance claim rests on two waves only.
- **L4. The probe mix does not close arithmetically.** claimed31 + todo14 + blocked12 = 57 rows, but 50 seats with 6 zero-open and 10 doubled give 44 + 10 = 54 row slots; at least 3 rows are unaccounted (some seats likely hold 3+ rows, or blocked seats hold two). The seat roster at probe is unscanned.
- **L5. The 11:58Z sweep is wave-7 by position, not by name.** No in-clone brief labels it; its cadence role (between the wave-6 and wave-8 probes) is inference from commit times, tier C.
- **L6. The missed-sweep cause for git1/git29 is unscanned.** FIX/re-READY events are NIC; "one sweep late" is the measured effect, the cause is unknown.
- **L7. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed, or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L8. Not duplicated.** Wave-6 pace (`studies/git29-seat-wave6-pace-1214.md`), refill claim latency (`studies/git2-refill-claim-latency-wave6-1214.md`), wave-5 latency (`studies/git46-wave5-seat-latency-1214.md`) and double-landing rework (`studies/git1-double-landing-wave3-rework-1214.md`) are cited gap-only. This file's gap is the claim-age distribution at a probe and the three-pool band rule; the wave-8 siblings' facets (cycle time, blocked-seat recovery, HELP-escape rate, seat pace, double-landing rework) are their own rows, not re-measured here.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill6 cycle397, row `t_261214122044c4784a`) | 2026-12-14 | tier B | Probe window 12:15:54-12:16:44Z, claimed31/todo14/blocked12, doubles, zero-open list, blocked12 set, landed >=1723 (8 new since 12:14:06Z) |
| S2 | `git log` measured this run at HEAD `dab81fe` (12:22:46Z) | 2026-12-14 | tier C: `30f9010`, `60f464a`, `e1ad3db`, `db60ced`, `7467154`, `f7df01e`, `75fbe25`, `5cfa091`; 11:58Z sweep 13 commits; `52c652f` 12:07:54Z | All wave-8 and 11:58Z commit instants, batch spans, sweep cadence |
| S3 | Row-id decode (first 12 digits, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | Filed instants for the 8 cohort rows; this row filed 12:20:44Z |
| S4 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, 2m39s commit->window-start |
| S5 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Independent wave-6 filed stamps (08:24-10:33Z) and landed instants |
| S6 | `studies/git46-wave5-seat-latency-1214.md` | 2026-12-14 | in tree | Commit->LANDED bracket 139-181 s |
| S7 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, LIST_STATUS, CLAIM_STATUS |
| S8 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S9 | `superleader/fleet_waiting.py:24-31,78` | 2026-12-14 | in tree (read this run) | 30-min READY-wait default |
| S10 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at`; defined, absent in clone |
| S11 | `studies/git21-blocked-seat-recovery-wave6-1214.md` | 2026-12-14 | in tree | blocked12 set git1,2,10,13,14,16,19,21,24,27,40,42 (HELP, study only) |
| S12 | `studies/git18-backlog-age-tail-1214.md` | 2026-12-14 | in tree | Band-keyed-to-constants method; STUDY-note door-test absence pattern |
| S13 | `studies/git1-double-landing-wave3-rework-1214.md` | 2026-12-14 | in tree | Three-leg method; filed->landed must not be read as speed |

In-threshold tally: 13 dated sources, all 2026-12-14 (tool rows within 60 days).

## Check lines

- Brief CHECK: `test -f studies/git18-seat-claim-age-distribution-wave8-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave8-1214.md) -ge 5` -> expected exit 0 (13 dated source rows plus inline dates).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave8-1214.md` -> expected exit 0 (no STALE line; every source dated 2026-12-14).
- Full suite: `python3 -m pytest -q` -> recorded by the checker sub-agent below.
- Scope: `git status --porcelain` shows only `studies/git18-seat-claim-age-distribution-wave8-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never staged or committed).

## READY

READY burst/t_261214122044c4784a <sha to be filled by the lander after the content commit>

(CHECK outputs recorded by the checker run; full suite pass count pasted on the RESULT line.)