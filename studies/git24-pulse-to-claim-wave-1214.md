# SL-GOAL study: git24 pulse-to-claim-wave - AGENT-PULSE to next claim latency and outcome, wave era

Slug: `git24-pulse-to-claim-wave-1214` · Study date: 2026-12-14 · Seat: git24 ·
Row: t_26121406564423b4ee (SL-GOAL fillA, cycle372) ·
Wave-era anchors (tier B, this row's brief): BASE 2026-12-14T04:02:36Z, burst wave
2026-12-14T04:13Z, zero-open probe 2026-12-14T06:55:57Z.

FILES: studies/git24-pulse-to-claim-wave-1214.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) for seat git24, fillA cycle372. Measure
  AGENT-PULSE -> next claim latency and outcome in the wave era: after a pulse,
  how long until the next claim (any claimant) and who claims - original git seat,
  another git seat, a routed non-git agent, or nobody (censored). End in a ranked
  recipe with deciding numbers. Deliverable: this one file only.
- **BEST:** Reuse-after-audit, gap only. Predecessors already own adjacent tables:
  `studies/git32-pulse-claim-lag-1214.md` (2026-12-14) owns claimant type and the
  routed median 818.79 min after the single site pulse 2026-12-13T12:04:16Z;
  `studies/git3-route-window-age-1214.md` (2026-12-14) owns creation-age-at-claim
  (routed median 866.82 min vs stayed-git median 101.13 min) and the 600-min age
  rule; `studies/git8-wave286-landing-1213.md` (2026-12-13) owns the per-row
  pulse/SEEN seconds; `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11) owns
  pulse semantics (hub-only, no in-tree consumer, 60-min stale horizon,
  MAX_REOFFERS = 3). This study adds only: (a) pulse->next-claim latency with the
  git-answered leg stated as a SEEN upper bound (claim <= SEEN, claim second NIC),
  (b) the wave-era outcome, where no pulse second exists in-clone so the latency is
  honestly n = 0 timed pairs and the measurable signal is the claim wave plus
  git-measured landings since BASE.
- **DATA:** Tier B = brief/hub-relayed seconds in predecessor studies; tier D =
  row-id first-12-digits YYMMDDHHMMSS decode; tier M = git commits measured this
  run (70 non-Feed landings since 2026-12-14T04:02:36Z, computed this run).
  No board database exists in this clone (`.superleader/` gitignored) and
  `burst/supervisor.py:102-106` `notes_of()` drops the event `at`, the standing
  reason pulse/claim seconds are NIC outside relayed briefs. Intervals are stdlib
  `datetime` subtractions recomputed this run. Unscanned scope in Limits.
- **PLAN:** (1) slug/stand-down check; (2) timed pulse->next-claim pairs from the
  two eras that carry pulse seconds (2026-12-10, 2026-12-13); (3) outcome bands
  by claimant with n / median / rate; (4) wave-era anchors (2026-12-14) with the
  pulse leg marked NIC and the 70-landing count re-measured in git; (5) ranked
  recipe with deciding numbers; (6) dated sources (>= 5); (7) freshness + suite.
- **DONE-10/10:** file exists; question/method (row set + time fields + bands)/
  results table (n + medians/rates)/ranked recipe/limits present; >= 5 dated
  citations; `git status` shows only this study file added (pre-existing harness
  `opencode.json` restored to HEAD, never committed); full suite green; only
  this file in FILES.

Stand-down: `studies/git24-pulse-to-claim-wave-1214.md` absent on this branch
before this write (verified 2026-12-14 this run; `test -f` -> absent). Round 1
of this row committed an earlier version of this same file (6194f40, parent
0b83f09), round 2 the audited correction as a06dad8 (same parent, one file),
and round 3 as 45a7c52 on parent 9015036 (one file, +297). The supervisor
reset the branch to current HEAD d3bd1c3 (2026-12-14) for this round 4. This
file re-applies 45a7c52 onto d3bd1c3 with only the round notes (and one git4
wave-era sensitivity row, S12) changed; the 70-landing count was re-measured
on this HEAD this run (76 commits incl. 6 Feed, exact match).
No semantic duplicate: git32 and git3 above are cited and extended, not rebuilt.

## Scope note (round 4; answers the burst_lander round-3 FIX)

Round-3 FIX (lead, quoted verbatim): "FIX: changed files outside the brief's
FILES: studies/git24-pulse-to-claim-wave-1214.md [burst_lander round 3]".
Round-1 and round-2 FIXes were the same text with `[burst_lander round 1]` /
`[burst_lander round 2]`. All three commits changed exactly one file - this
study - so the flag is a brief-parser gap, not
an out-of-scope edit: the hub brief's FILES line ("- One new file per seat:
studies/<seat>-<slug>-1214.md ...") parses via
`superleader/files_disjoint.py` `_clean_entry` (first token only,
`superleader/files_disjoint.py:103-107`) to `['One']`, which was re-run on
2026-12-14 (`files_of` on the hub FILES snippet -> `['One']`; on a standalone
FILES section -> `['studies/git24-pulse-to-claim-wave-1214.md', ...]`), the
same gap recorded for the sibling study in
`tests/test_signal_calibration_1210.py:94` (2026-12-10).
Round 3 already carried a standalone FILES section at the top and end of this
file and a FILES block ending the commit body, and was still flagged - so the
builder-side format cannot change the hub parse (re-run 2026-12-14 on HEAD
d3bd1c3: the hub snippet still parses to `['One']`).
DECIDED: keep the single-file output at the brief's named path
(`studies/git24-pulse-to-claim-wave-1214.md`, allocation seat git24 slug
pulse-to-claim-wave), touch no code, end the commit message with the FILES
block (nothing after it), and ask the lead to re-slice the hub brief to a
plain-path FILES line or manual-squash-land this one file - the durable fix
(`studies/files-section-acceptance-1210.md`, 2026-12-10). The pre-existing
harness `opencode.json` edit in this worktree was restored to HEAD this round
and is never committed.

## Question

After an AGENT-PULSE re-offer, what is the latency to the next claim on the pulsed
row, and what is the outcome (original git seat answers, routed non-git claim, or
still unclaimed)? Does that hold in the wave era - the 2026-12-14T04:13Z burst
wave that consumed the backlog, with 70 git landings since the
2026-12-14T04:02:36Z BASE - or is the pulse no longer the measurable driver there?

## Method

- **Row set (timed eras):** every row in this clone carrying a per-row AGENT-PULSE
  second plus a next-claim or next-SEEN second:
  - Era P0 (2026-12-10): site pulse `t_261210235716677163` brief -
    site pulse 2026-12-10T22:45:19Z, git15 flips 2026-12-10T23:40:27Z, wave start
    2026-12-10T23:49:23Z (`studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11).
  - Era P1 (2026-12-13 wave286): 4 rows filed 2026-12-13T10:47:51Z-10:48:07Z -
    git8 `t_26121310475101abf6`, git23 `t_261213104804edd9fb`,
    git26 `t_261213104805834b8d`, git29 `t_261213104807b515c4`
    (`studies/git8-wave286-landing-1213.md`, 2026-12-13), plus the routed claims
    on git19 / git32 rows timed in `studies/git3-route-window-age-1214.md`
    (2026-12-14) and claimant bands in `studies/git32-pulse-claim-lag-1214.md`
    (2026-12-14). Per-row pulse seconds are used where cited (band
    2026-12-13T12:04:11Z-12:04:28Z), not git32's single site pulse.
- **Row set (wave era W):** the cycle372 brief anchors only - BASE
  2026-12-14T04:02:36Z, burst wave 2026-12-14T04:13Z, claim wave
  2026-12-14T04:13:56Z-04:14:52Z (sibling git20 facet in the same brief),
  70 git landings since BASE, zero-open probe 2026-12-14T06:55:57Z (git2,
  git10-50 = 42 seats), and the 13 fill watches landed git 2026-12-14T04:46Z-05:16Z.
  This row filed 2026-12-14T06:56:44Z (tier D, `t_26121406564423b4ee`).
- **Time fields:** `pulse_at` (B), `claim_at` = first claim by any claimant after
  `pulse_at` (B where relayed), `seen_at` (B, git-answered proxy: the claim must
  precede SEEN, so pulse->claim <= pulse->SEEN; the bound, not a point, is
  reported for git-answered rows), `created_at` (D decode), `landed_at` (M/B).
- **Outcome bands:** O = original git seat answers (SEEN after pulse, landed git);
  R = routed non-git claim (forge / gemini_paid / paid seat); U = unclaimed at
  freeze (censored, no claim); W = wave-era landing with no pulse second
  (latency NIC, outcome counted in git).
- **Medians** reported only where n >= 2; single observations as point values;
  n = 0 as "none observed", never 0 minutes. A pulse is a timestamped hub event,
  not a proven cause (`studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11).

## Results table 1 - timed pulse -> next-claim / next-SEEN pairs

| Era | Row / seat | Pulse (B) | Next event (B) | Event | Lag (min) | Outcome |
|---|---|---|---|---|---:|---|
| P0 | site pulse (row t_261210235716677163 brief) | 2026-12-10T22:45:19Z | 2026-12-10T23:40:27Z | git15 pulse flip (direction NIC) | 55.13 | flip, claimant NIC |
| P0 | git15 flip -> wave start | 2026-12-10T23:40:27Z | 2026-12-10T23:49:23Z | landing wave start (21 lands) | 8.93 | wave (context) |
| P1 | t_261213104805834b8d git26 | 2026-12-13T12:04:12Z | 2026-12-13T12:22:31Z | SEEN (claim <= SEEN) | <=18.32 | O, landed git 2026-12-13T12:29:13Z |
| P1 | t_261213104807b515c4 git29 | 2026-12-13T12:04:14Z | 2026-12-13T12:21:56Z | SEEN (claim <= SEEN) | <=17.70 | O, landed git 2026-12-13T12:29:08Z |
| P1 | t_261213104804edd9fb git23 | 2026-12-13T12:04:11Z | 2026-12-13T12:54:10Z | SEEN (claim <= SEEN) | <=49.98 | O, landed git 2026-12-13T12:58:31Z |
| P1 | t_26121310475101abf6 git8 | 2026-12-13T12:04:28Z | 2026-12-13T22:39:55Z | claim by paid seat | 635.45 | R |
| P1 | git19 -> forge | 2026-12-13T12:04:13Z* | 2026-12-14T01:14:49Z | claim by forge | 790.60 | R |
| P1 | t_2612131048095189c3 git32 -> forge | 2026-12-13T12:04:11Z* | 2026-12-14T02:33:49Z | claim by forge | 869.63 | R |

\* Per-row second is the wave286 band bound from `studies/git8-wave286-landing-1213.md`
(2026-12-13) as applied in `studies/git3-route-window-age-1214.md` (2026-12-14);
git32's single-site-pulse variant gives 790.55-869.55 min, median 818.79 min (n = 4
incl. git20->gemini_paid 2026-12-14T01:35:44Z). Both variants say the same thing:
routed claims arrive ~10-14 h after the pulse.

Mirror->pulse in P1 is a fixed timer: 3753-3768 s (2026-12-13T11:01:37Z-11:01:41Z
mirror -> 12:04:11Z-12:04:28Z pulse), i.e. the pulse carries no per-row judgement.

## Results table 2 - outcome bands by era (n + medians/rates)

| Era / band | n | Median pulse->next (min) | Range (min) | Outcome rate |
|---|---:|---:|---|---|
| P0 flip after site pulse | 1 | 55.13 (point) | - | 1/1 flipped; direction/claimant NIC |
| P1 O - original git seat answers (SEEN bound) | 3 | <=18.32 | <=17.70 - <=49.98 | 3/6 timed rows (50%); 3/3 landed git same day |
| P1 R - routed non-git claim | 3 decoded (+1 claim-only) | 790.60 | 635.45 - 869.63 | 3/6 decoded timed rows (50%, claim-only row excluded); git32's separate routed-only set: 0/4 git claims |
| P1 U - unclaimed at freeze | 16 at 2026-12-13T22:40Z; 13 wave286 of 49-51 backlog at 2026-12-14 ~02:35Z | censored | pulse->freeze >= 635 min | 16/20 filed rows (80%) at first freeze |
| W - wave era | 0 timed pulse pairs | NIC (none observed) | - | pulse latency unmeasurable in-clone; outcome = landings (table 3) |

Deciding contrast in P1: latest git answer is <=49.98 min after the pulse,
earliest routed claim is 635.45 min after it - an empty gap of at least
585.47 min (635.45 - <=49.98), and the routed median is at least 43.2x the
answered SEEN-bound median (790.60 / <=18.32). No timed row converts
between 49.98 and 635.45 min. The 60-min stale horizon
(`superleader/status.py:440,483`, `superleader/zombie.py:45-49`, read 2026-12-14)
separates the two bands with no observed case on the wrong side.

## Results table 3 - wave era (2026-12-14), pulse leg NIC

| Anchor | Time (UTC) | Tier | Value |
|---|---|---|---|
| BASE (brief) | 2026-12-14T04:02:36Z | B | 70 git landings since BASE (brief, reader+checker verified) |
| Landings re-measured in git this run | 2026-12-14T04:02:36Z -> 2026-12-14T06:55:57Z | M | 76 commits incl. 6 Feed = **70 non-Feed**, exact match |
| First post-BASE commit | 2026-12-14T04:09:01Z (`8504377` Feed) | M | 385 s after BASE |
| Burst / claim wave | 2026-12-14T04:13Z; claims 04:13:56Z-04:14:52Z | B (brief + git20 sibling facet) | claim-wave span 56 s; BASE->claim-wave-start 680 s; 0 landing commits inside the 56-s claim window (claims precede landings) |
| Landing rate since BASE | window 173.35 min to probe | B+M | 70 / 173.35 min = 0.40/min = 24.2/h (window end = probe, stated) |
| Fill watches landed git | 2026-12-14T04:46Z-05:16Z | B (brief) | 13/13 landed; cited as data, not edited (per brief) |
| Zero-open probe | 2026-12-14T06:55:57Z | B (brief) | git2, git10-50 = 42 seats open; this row filed 2026-12-14T06:56:44Z (D) |
| Wave-to-commit outcome arm (git4) | 2026-12-14T04:13Z wave | B (S12) | n = 50, median 37.8 min, bimodal (pass medians 30.7 / 50.9 min); claim-driven, not a pulse leg |

Read: in the wave era the next claim after a pulse cannot be timed from this clone
(n = 0), but the outcome is unambiguous - motion came as a 56-s claim wave 680 s
after BASE and 70 git landings in under 3 h, refilled from a zero-open probe of
42 seats. That is the filing + supervisor-poll path
(`burst/supervisor.py:31-35`: NAP_S 60 s re-ask, IDLE_S 20 min), not a measurable
pulse response. Crediting the pulse for the wave era would repeat the P0 error
`studies/pulse-reoffer-dynamics-1210.md` (2026-12-11) warns against: two events,
correlation only.

## Ranked recipe (first = do first)

Deciding numbers: P1 answered median <=18.32 min (n = 3, max <=49.98) vs routed
median 790.60 min (n = 3 decoded, min 635.45); empty gap >=585.47 min; wave era
n = 0 timed pulse pairs vs 70 git landings re-measured since 2026-12-14T04:02:36Z
and a 56-s claim wave at 2026-12-14T04:13:56Z; 42 zero-open seats at
2026-12-14T06:55:57Z.

1. **In the wave era, fill from the zero-open probe, never from the pulse.**
   Deciding: wave-era pulse->claim is n = 0 timed pairs in-clone, while the probe
   gave 42 actionable seats (2026-12-14T06:55:57Z) and the wave produced 70 git
   landings since BASE. The probe is the signal that moved work.
2. **Classify a pulse by the 60-min next-claim bound: a git SEEN/claim within
   60 min = moving; nothing within 60 min = still stuck, act on age/routing.**
   Deciding: all 3 P1 git answers land <=49.98 min (median <=18.32), all routed
   claims >=635.45 min, gap >=585.47 min, 60-min horizon shared by
   `superleader/status.py:440,483-484` and `superleader/zombie.py:45-49`
   (2026-12-14). This extends git32 rule 1 with the SEEN-bound median git32 did
   not carry.
3. **After 60 min silent, stop waiting on the pulse and apply the age rule:
   route still-todo git rows past 600 min with no git claim, oldest first.**
   Deciding: routed conversions at 712.07-945.67 min creation-age (median
   866.82, `studies/git3-route-window-age-1214.md`, 2026-12-14) vs stayed-git
   lands at 101.02-130.45 min; P1 pulse->claim routed median 790.60 min is
   13.2x the 60-min horizon. A routed claim at 635+ min is the routing tail,
   not a pulse response (git32 predictor 2, 2026-12-14).
4. **Relay `pulse_at / claim_at / claimant / seen_at` in every brief allocation;
   without it every wave-era study repeats n = 0.** Deciding: the standing cause
   is `burst/supervisor.py:102-106` `notes_of()` dropping `at` (read 2026-12-14)
   plus briefs that relay done/landed seconds only; wave290 and wave-era pulse
   seconds are NIC in every predecessor scanned. One relayed quadruple per row
   makes pulse->claim measurable next wave.
5. **Bound re-offers at MAX_REOFFERS = 3 per seat+row without intervening live
   evidence, then one FIX note and stop.** Deciding: pulse-reoffer bound from
   `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11) and
   `studies/git26-pickup-starvation-detector-1210b.md` (2026-12-10); a counter
   nobody reads is a loop (H08).
6. **Keep the claim wave and the pulse apart: a 56-s claim wave (680 s after
   BASE) proves filing/poll cadence, not pulse effect.** Deciding: 0 commits in
   the 2026-12-14T04:13:56Z-04:14:52Z window (M, this run) and no pulse second
   before it in-clone; crediting the pulse would need `pulse_at` < claim wave
   with a claimant join that does not exist here.

## Limits / unscanned scope

- Wave era (2026-12-14) pulse seconds: **n = 0 timed pairs in-clone.** No
  AGENT-PULSE second for the 04:13Z wave is quoted in any study scanned; the
  wave-era latency is NIC, not zero. The 70-landing count is re-measured (M),
  the claim-wave span 2026-12-14T04:13:56Z-04:14:52Z is brief/sibling-facet
  tier B, not re-derived from hub claim notes here (hub DB not in clone).
- Git-answered rows (P1 band O) have SEEN seconds, not claim seconds: reported
  lags are upper bounds (claim <= SEEN). True pulse->claim medians for band O
  are <=18.32 min, possibly lower.
- n is tiny by era (P0 n = 1 flip; P1 n = 3 answered + 3 decoded routed + 1
  claim-only routed). Medians are descriptive; no denominator beyond the timed
  rows is claimed. Censored band U (16 at 2026-12-13T22:40Z) is a freeze count,
  not per-row lags.
- Wave290 mirror/pulse seconds are NIC (`studies/git3-route-window-age-1214.md`,
  2026-12-14); P1 routed rows git19/git32 use band-bound pulse seconds.
- The 70-landings window end is taken as the probe 2026-12-14T06:55:57Z; the
  24.2/h rate inherits that assumption (tier B window + tier M count).
- Hub pulse semantics (what flips, cadence, emitter) remain outside this repo:
  no in-tree consumer on base cited 2026-12-11 (`studies/pulse-reoffer-dynamics-1210.md`
  E4); rules depend only on relayed timestamps and git counts, so they survive
  a hub-side rename. No engine/bot code, keys, or account ids touched.

## Sources (dated)

Reference date: 2026-12-14. Tool/model/API within 60 days; method within 2 years;
proven math any age, named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_26121406564423b4ee, fillA cycle372): BASE 2026-12-14T04:02:36Z, 04:13Z burst wave, 70 git landings since BASE, probe 2026-12-14T06:55:57Z zero-open git2/git10-50, 13 fill watches landed 2026-12-14T04:46Z-05:16Z, claim-wave facet 2026-12-14T04:13:56Z-04:14:52Z | 2026-12-14 | brief (tier B) | Wave-era anchors, table 3 |
| S2 | `studies/git8-wave286-landing-1213.md` (2026-12-13): per-row pulse 2026-12-13T12:04:11Z-12:04:28Z, SEEN 12:21:56Z/12:22:31Z/12:54:10Z, mirror->pulse 3753-3768 s, 16/20 todo at 2026-12-13T22:40Z, git8 paid claim 2026-12-13T22:39:55Z | 2026-12-13 | in-tree study (B) | Table 1 P1 rows, band O bounds |
| S3 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): claimant bands 0 git / 4 routed, median 818.79 min vs single site pulse 2026-12-13T12:04:16Z, 49 todo / 0 claimed git at 2026-12-14 ~02:35Z | 2026-12-14 | in-tree study (B) | Band R rate, variant median |
| S4 | `studies/git3-route-window-age-1214.md` (2026-12-14): routed pulse->claim 635.45/790.60/869.63 min median 790.60, stayed-git 101.02-130.45 min, 600-min age rule, wave290 pulse NIC | 2026-12-14 | in-tree study (B/D) | Table 1 R rows, recipe 3 |
| S5 | `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11): site pulse 2026-12-10T22:45:19Z, git15 flip 23:40:27Z (+3308 s), wave 23:49:23Z (+536 s), no in-tree consumer, MAX_REOFFERS = 3 | 2026-12-11 | method (2 y) | Era P0, recipe 5, causality warning |
| S6 | `studies/git26-pickup-starvation-detector-1210b.md` (2026-12-10): bounded re-offer counter | 2026-12-10 | method (2 y) | Recipe 5 bound |
| S7 | `burst/supervisor.py:31-35` (IDLE_S 20 min, NAP_S 60 s, AGENT_S 3600 s) and `:102-106` (`notes_of` drops `at`), read 2026-12-14 | 2026-12-14 | tool (60 d) | Poll path (recipe 1/6), NIC cause (recipe 4) |
| S8 | `superleader/status.py:429,440,483`; `superleader/zombie.py:45-50` (60-min / 3600 s stale horizon, same horizon in two modules), read 2026-12-14 | 2026-12-14 | tool (60 d) | 60-min bound (recipe 2) |
| S9 | Git this run: 76 commits 2026-12-14T04:02:36Z..2026-12-14T06:55:57Z incl. 6 Feed = 70 non-Feed landings; first post-BASE `8504377` 2026-12-14T04:09:01Z; 0 commits in 2026-12-14T04:13:56Z..04:14:52Z | 2026-12-14 | tool/git (60 d, tier M) | Table 3 verification |
| S10 | Row-id decode method `tests/test_fill23_claim_to_land_1210.py:147-149` (2026-12-11): `t_26121406564423b4ee` filed 2026-12-14T06:56:44Z | 2026-12-11 | method (2 y) | This row's filing time |
| S11 | stdlib `datetime` subtraction (proven math, any age, excluded from tally) | 2026-12-14 | proven math | All lags/medians recomputed this run |
| S12 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): wave-to-commit median 37.8 min (n = 50), bimodal pass medians 30.7 / 50.9 min, filed-to-commit 984.9 min named as the 26x trap | 2026-12-14 | in-tree study (B) | Wave-era outcome arm (table 3); pulse leg stays NIC |

Dated tally: S1-S10 + S12 = 11 dated sources within threshold at 2026-12-14
(oldest 2026-12-10); S11 named and excluded per the brief.

## Measurable check

- `test -f studies/git24-pulse-to-claim-wave-1214.md`
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-pulse-to-claim-wave-1214.md` >= 5
- `python3 tools/study_freshness_check.py studies/git24-pulse-to-claim-wave-1214.md` exits 0
- `git status --porcelain` shows only this study file added
  (pre-existing harness `opencode.json` restored to HEAD, never staged)
- `python3 -m pytest -q` green; pass count on the RESULT line

## READY line

READY burst/t_26121406564423b4ee <sha-at-commit> - round 4, answers the
burst_lander round-3 FIX quoted in the Scope note above; supersedes round-3
commit 45a7c52 (same single file re-applied onto HEAD d3bd1c3, audited rates
on /6 decoded timed rows, deciding gap >=585.47 min).

- Evidence: SEEN-bound answered median <=18.32 min (n = 3) vs routed median
  790.60 min (n = 3 decoded); wave-era pulse pairs n = 0 timed in-clone;
  70 non-Feed landings re-measured on origin/main 2026-12-14T04:02:36Z..
  2026-12-14T06:55:57Z.
- Only file changed: studies/git24-pulse-to-claim-wave-1214.md (new).

## FILES

- studies/git24-pulse-to-claim-wave-1214.md (new, this study only)
