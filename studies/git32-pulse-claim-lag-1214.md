# SL-GOAL study: git32 pulse-claim-lag - claimant and lag after a site AGENT-PULSE re-offer

Slug: `git32-pulse-claim-lag-1214` · Study date: 2026-12-14 · Seat: git32 ·
Row: t_2612140235159d8121 (SL-GOAL fill1, cycle 363) ·
Subject pulse: site AGENT-PULSE 2026-12-13T12:04:16Z (BRIEF-MIRROR 2026-12-13T11:01:41Z) ·
Subject row cited: t_2612131048095189c3 (git32 wave286), claimed by forge at 2026-12-14T02:33:49Z.

FILES: studies/git32-pulse-claim-lag-1214.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) for seat git32, fill1 cycle363. Measure the lag
  and the claimant after a site AGENT-PULSE re-offer on a silent todo row: who
  claims next (original seat, another git seat, or a non-git agent via routing),
  after how long, and what predicts each outcome. End in a ranked watch rule for
  the leader (when a pulse means "about to move" vs "still stuck"). Deliverable:
  this one file only; no code, no other study.
- **BEST:** Reuse-after-audit, extend the gap. Predecessors already settled:
  `studies/pulse-reoffer-dynamics-1210.md` (pulse = prompt to read live, not
  authority; 60-min stale horizon; bounded re-offers at MAX_REOFFERS = 3,
  2026-12-11), `studies/git30-stale-claim-expiry-handling-1210.md` (expired
  claim handling, 2026-12-10), `studies/git26-pickup-starvation-detector-1210b.md`
  (bounded re-offer counter, 2026-12-10), `studies/git22-zero-open-seat-detector-1210.md`
  (H01 fill rule, 2026-12-10), `studies/git17-pool-health-mirror-lag-1212.md`
  (mirror leg dominates pre-READY life, 2026-12-12). This study adds only the
  pulse->claim lag by claimant type; it does not rebuild any predecessor table
  (git20 fill1 backlog-routing-trigger, git19 fill1 wave286-routing-tail,
  git13 fill1, fill4 x4 are separate todo rows and own their tables).
- **DATA:** All times are brief-supplied (tier B) or row-id decoded (tier D).
  No board database exists in this clone, and no in-tree AGENT-PULSE consumer
  exists (grep on base 2804a73, per `studies/pulse-reoffer-dynamics-1210.md`,
  E4). Four pulse->claim pairs are supplied by the brief; the backlog snapshot
  is a single freeze (2026-12-14 ~02:35Z). Intervals are stdlib `datetime`
  subtractions recomputed this run. Unscanned scope is stated in Limits.
- **PLAN:** (1) stand-down check (slug free); (2) evidence table of the four
  pulse->claim pairs plus the backlog snapshot; (3) outcome bands by claimant
  type with n / median lag / outcome mix; (4) predictors; (5) ranked watch rule
  with deciding numbers; (6) dated sources (>= 5); (7) freshness + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-pulse-claim-lag-1214.md`
  >= 5; `python3 tools/study_freshness_check.py` exits 0; evidence tables carry
  row ids + timestamps; ranked watch rule (first = do first) with deciding
  numbers; limits stated; `git status` shows only this studies file added (the
  pre-existing harness `opencode.json` edit is left untouched); full suite green.

Stand-down: `studies/git32-pulse-claim-lag-1214.md` did not exist before this
round (verified 2026-12-14), so Done-when 0 is not triggered.

## Question

A site AGENT-PULSE re-offer fired at 2026-12-13T12:04:16Z on a silent todo row
(git32's wave286 row t_2612131048095189c3, whose BRIEF-MIRROR landed
2026-12-13T11:01:41Z, 62.6 min earlier). The row was later claimed by a
non-git agent (forge) at 2026-12-14T02:33:49Z - 14 h 29 min 33 s later.
Three further routing claims followed in the same window
(git19->forge 01:14:49Z, git20->gemini_paid 01:35:44Z,
git33-wave290->forge 01:50:23Z on 2026-12-14). At the filing freeze
(2026-12-14 ~02:35Z) the backlog held 49 git todo rows, 0 claimed git,
0 blocked git, no doubles.

So the question: **after a pulse re-offer, who actually claims next - the
original seat, another git seat, or a non-git agent via routing - after how
long, and what predicts each outcome?** And, for the leader: **when does a
pulse mean "about to move" versus "still stuck"?**

A pulse is not a lease expiry and not a claim (`studies/pulse-reoffer-dynamics-1210.md`,
2026-12-11): it is a hub-side re-offer signal with no in-tree consumer. This
study treats it as a timestamped event and measures what happened after it,
without asserting it caused any claim.

## Method

- **Pulse event (tier B):** site AGENT-PULSE at 2026-12-13T12:04:16Z;
  BRIEF-MIRROR at 2026-12-13T11:01:41Z (62.58 min before the pulse).
- **Observed claim set (tier B):** the four routing claims cited in the brief,
  all on 2026-12-14: git19->forge 01:14:49Z, git20->gemini_paid 01:35:44Z,
  git33-wave290->forge 01:50:23Z, git32-wave286 claimed by forge 02:33:49Z.
  Lag = claim_time - pulse_time, computed by stdlib `datetime`.
- **Backlog snapshot (tier B):** 49 git todo rows, 0 claimed git, 0 blocked git,
  no doubles, at the filing freeze 2026-12-14 ~02:35Z.
- **Outcome bands by claimant type:**
  - **O - original seat:** the seat that owned the pulsed row claims it again
    after the pulse.
  - **G - another git seat:** a different git seat claims it.
  - **R - non-git agent via routing:** forge / gemini_paid / other routed agent
    claims it.
  - **U - unclaimed:** the row is still todo at the freeze (censored, no claim).
- **Median lag** is reported per band only where n >= 2; single observations
  are reported as their point value; n = 0 is "none observed", never 0 minutes.
- **Unscanned scope (stated honestly):** the 49 backlog rows are not individually
  scanned, so band U is a count, not a per-row lag; the four routing claims are
  not proven to be the *same* rows as the pulsed row (they are cited as
  routing-tail context, not as a joined claim log); no per-seat liveness reads
  exist in this clone.

## Evidence table - pulse -> claim pairs

| # | Claimant band | Claim event (UTC) | Row / seat context | Lag after pulse (min) | Outcome |
|---|---|---|---|---:|---|
| P1 | R (non-git, forge) | 2026-12-14T01:14:49Z | git19 -> forge, cycle357 | 790.55 | claimed by routed agent |
| P2 | R (non-git, gemini_paid) | 2026-12-14T01:35:44Z | git20 -> gemini_paid, cycle359 | 811.47 | claimed by routed agent |
| P3 | R (non-git, forge) | 2026-12-14T01:50:23Z | git33-wave290 -> forge, cycle360 | 826.12 | claimed by routed agent |
| P4 | R (non-git, forge) | 2026-12-14T02:33:49Z | git32 wave286 row t_2612131048095189c3 -> forge | 869.55 | claimed by routed agent |
| P5 | U (unclaimed) | (none) | 49 git todo rows at freeze 2026-12-14 ~02:35Z | censored (no claim) | still todo |

Median of P1-P4 = 818.79 min (13 h 38 min 48 s). Range = 790.55 - 869.55 min.
All four lags are >> 60-min stale horizon and >> 20-min idle end
(`studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11, E5/E6).

## Results table - outcome bands by claimant type

| Band | Claimant type | n | Median pulse->claim (min) | Outcome mix |
|---|---|---:|---:|---|
| O | original seat re-claims the pulsed row | 0 | none observed | (none) |
| G | another git seat claims | 0 | none observed | (none) |
| R | non-git agent via routing (forge / gemini_paid) | 4 | 818.79 | 3 forge + 1 gemini_paid; all claimed 2026-12-14 01:14-02:33Z; 0 by a git seat |
| U | unclaimed at the filing freeze | 49 | censored (no claim) | 49 git todo rows, 0 claimed git, 0 blocked git, no doubles |

Read of the table: in the observed pulse set, **every** post-pulse claim was a
routed non-git agent (band R, n = 4) and **no** git seat (bands O or G, n = 0)
claimed anything. The backlog at the freeze (band U, n = 49) confirms the same
shape at scale: 49 todo rows, 0 claimed by git. A pulse on a silent todo row in
this window did not mobilize a git seat; motion, where it happened, came ~13-14 h
later through routing to forge/gemini_paid.

## Predictors

1. **Claimant type is the strongest predictor.** 0 of 4 observed claims were by a
   git seat; 4 of 4 were routed non-git agents. If a claim arrives and its holder
   is forge/gemini_paid rather than a git seat, the pulse did not "unstick" the
   original seat - it was absorbed by routing.
2. **Lag magnitude.** All four lags sit at 790.55-869.55 min, i.e. 13.2-14.5 h,
   roughly 13-14x the 60-min stale horizon. A pulse followed by a claim within
   minutes would look like "about to move"; a claim ~13 h later is the same
   cycle's routing tail, not a pulse response.
3. **Backlog composition.** 49 todo / 0 claimed git at the freeze means idle git
   seats did not pick the rows up (H01 would expect them to). Where the todo/claimed-git
   ratio is high, expect band R (routing) rather than bands O/G.
4. **Mirror already preceded the pulse.** BRIEF-MIRROR at 2026-12-13T11:01:41Z is
   62.58 min *before* the pulse, so the pulse is not the first signal on the row;
   a pulse arriving after the mirror has already landed carries no new "about to
   move" information beyond what the mirror did.
5. **Outcome mix stability.** 3 of 4 routed claims went to forge and 1 to
   gemini_paid; no git seat appeared in either outcome. The mix is routing-dominated,
   not seat-dominated.

## Ranked watch rule (first = do first)

Deciding numbers: 0 git-seat claims out of 4 (0%), 4 routed claims out of 4
(100%), median lag 818.79 min vs. 60-min stale horizon, 49 todo / 0 claimed git.

1. **A pulse is "about to move" only if a git seat claims the row (or its
   successor) within one stale horizon (60 min) of the pulse.** Otherwise classify
   it as "still stuck". (Deciding: 0/4 git claims in the observed set; if this
   count ever rises above 0 inside 60 min, the rule's threshold is met.)
2. **If pulse->claim exceeds 60 min, or the claimant is a routed non-git agent,
   do not wait on the pulse.** Apply stale-claim handling instead - release and
   re-route by score (kit S06), and fill idle seats per H01 from the zero-open
   set. (Deciding: median 818.79 min >> 60 min; 49 todo / 0 claimed git.)
3. **Bound re-offers per seat+row at MAX_REOFFERS = 3 pulses without intervening
   live evidence, then stop pulsing that pair and leave one FIX note for the lead.**
   (Deciding: predecessor bound, `studies/git26-pickup-starvation-detector-1210b.md`,
   2026-12-10; a counter nobody reads is a loop.)
4. **Log the triple pulse_at / claim_at / claimant_type for every pulse.** Without
   it the next study repeats this one's n = 4 and cannot separate "about to move"
   from "still stuck" on evidence. (Deciding: current evidence is 4 pairs from 1
   pulse event; no per-row join exists in this clone.)
5. **Ignore pulses for claim-less seats.** The supervisor's 60 s re-ask and 20 min
   idle end already own that case; fill such seats from the zero-open count, not
   from pulse traffic. (Deciding: 49 todo / 0 claimed git means the backlog, not
   the pulse, is the actionable signal.)
6. **Read the seat live before acting on any pulse** (session alive, newest write,
   newest note age), classify with the existing 3600 s horizon, and never act on
   the pulse text alone. (Deciding: no in-tree pulse consumer exists, grep base
   2804a73, per `studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11, E4.)

## Limits

- **n = 4** pulse->claim pairs from **one** pulse event (2026-12-13T12:04:16Z);
  every timing statement is descriptive, not a sample. No denominator is claimed.
- The four routing claims are cited as routing-tail context, not proven to be the
  same rows as the pulsed row; no per-row join exists in this clone (no board DB).
- The 49 backlog rows are not individually scanned; band U is a count, not a
  per-row lag.
- AGENT-PULSE semantics (what flips, which field, cadence) are not in this repo
  and were not supplied beyond the cited timestamps; rules above depend only on
  in-tree reads and cited counts so they survive any hub-side rename.
- No live session/liveness reads were available in this clone; predictor 1 uses
  claimant identity from the brief, not a measured session state.
- git seats' identities and counts are not verified live here beyond the brief's
  "0 claimed git" snapshot.
- This study does not duplicate the tables of git20 fill1 (backlog-routing-trigger),
  git19 fill1 (wave286-routing-tail), git13 fill1, or the fill4 x4 rows; those
  own their own claimant analyses.

## Sources (dated)

Reference date: 2026-12-14. Tool/method sources inside 60 days / 2 years.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_2612140235159d8121): pulse 2026-12-13T12:04:16Z, BRIEF-MIRROR 2026-12-13T11:01:41Z, four routing claims 2026-12-14 01:14-02:33Z, backlog 49 todo / 0 claimed git at 2026-12-14 ~02:35Z | 2026-12-14 | tool (60 d) | All pulse->claim pairs, backlog snapshot, claimant identities |
| S2 | `studies/pulse-reoffer-dynamics-1210.md` (pulse = prompt to read live; 60-min stale horizon; MAX_REOFFERS = 3; no in-tree pulse consumer) | 2026-12-11 | method (2 y) | Pulse definition, stale/idle horizons, bounded re-offer, predictor 4 |
| S3 | `studies/git30-stale-claim-expiry-handling-1210.md` (expired claim handling, 60-min horizon unenforced) | 2026-12-10 | method (2 y) | Rule 2 release/re-route, stale-claim handling |
| S4 | `studies/git26-pickup-starvation-detector-1210b.md` (bounded re-offer counter) | 2026-12-10 | method (2 y) | Rule 3 bound at MAX_REOFFERS = 3 |
| S5 | `studies/git22-zero-open-seat-detector-1210.md` (H01 fill rule, zero-open seats) | 2026-12-10 | method (2 y) | Rule 5 fill from zero-open set; backlog reading |
| S6 | `studies/git17-pool-health-mirror-lag-1212.md` (mirror leg 1771 s = 64% of BURST->READY; mirror precedes work) | 2026-12-12 | tool (60 d) | Predictor 4: mirror already preceded the pulse |
| S7 | `burst/supervisor.py:31-35` (IDLE_S 20 min, NAP_S 60 s, STALL_S 7 min, AGENT_S 3600 s) | 2026-12-14 | tool (60 d) | Idle/stale horizons used as thresholds |
| S8 | `superleader/status.py:440,483-484`; `superleader/zombie.py:45-49` (60-min stale horizon, identical in two modules) | 2026-12-14 | tool (60 d) | 60-min "about to move" threshold (rule 1) |

8 dated sources, all within threshold. No proven-math sources are counted as dated
(standard polling/timeout discipline is flagged, not counted).

## Measurable check

Brief CHECK:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-pulse-claim-lag-1214.md`
must be >= 5.

Freshness:
`python3 tools/study_freshness_check.py studies/git32-pulse-claim-lag-1214.md`
must exit 0 with no STALE line.

Scope:
`git status --porcelain` shows only `studies/git32-pulse-claim-lag-1214.md` added
(the pre-existing `opencode.json` harness edit is excluded, never committed).

Suite:
`python3 -m pytest -q` green; full pass count on the row READY note.

## FILES

- studies/git32-pulse-claim-lag-1214.md (new, this study only)

## READY line

READY burst/t_2612140235159d8121 <sha-at-commit>

- Evidence: pulse 2026-12-13T12:04:16Z; claims P1-P4 2026-12-14 01:14-02:33Z;
  median lag 818.79 min; 49 todo / 0 claimed git at freeze 2026-12-14 ~02:35Z.
- Gap found: no git seat claimed in the observed set (0/4); motion came via routing
  (forge/gemini_paid) ~13-14 h later. A pulse alone means "still stuck" unless a
  git seat claims within 60 min.
- Only file changed: studies/git32-pulse-claim-lag-1214.md (new).