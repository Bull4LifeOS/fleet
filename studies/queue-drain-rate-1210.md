# Queue drain rate: 51 claimed to 27 claimed + 25 done in 10m35s — per-minute curve vs earlier waves, and when a leader should refill

Slug: `queue-drain-rate-1210` · Date: 2026-12-11 · Seat: git13 · Row: t_26121102215729bced

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/queue-drain-rate-1210.md (new; this file)

## FIX round 3 — scope note answering burst_lander

Lead FIX (2026-12-11): "changed files outside the brief's FILES:
studies/queue-drain-rate-1210.md [burst_lander round 3]". Verified live
2026-12-11: a parser false positive, not a scope violation.

- Allocation: this row's fill24 brief allocates exactly this file to git13
  (`git13 -> studies/queue-drain-rate-1210.md`). The prior commit `145e3da`
  changed only this file (1 file, 294 insertions; `git show --stat 145e3da`
  re-run 2026-12-11). Study substance below is that commit's, unchanged;
  this note is the only addition this round.
- Why the parser missed it, measured live 2026-12-11 with
  `superleader/files_disjoint.py:405-414` `files_of`: the brief's operative
  `## FILES` prose ("One file per seat as allocated above...") returns
  `['One']` (first token, kept by `_clean_entry` at
  `superleader/files_disjoint.py:103-107`); a seat-prefixed allocation line
  (`git13 -> studies/queue-drain-rate-1210.md`) returns `['git13']`; a
  standalone plain-path section returns
  `['studies/queue-drain-rate-1210.md']`. The brief's `## FILES` line is
  `studies/<slug>.md per allocation list`, which never equals this path.
- This round therefore answers the FIX the only way a builder diff can:
  standalone operative `FILES:` above and at the end of this file, this note
  naming the allocation, and a diff listing only this file. The durable fix
  is lead/board-side (a literal, seat-prefix-free per-seat `## FILES` path)
  or in the parser — both outside this row's one-file allocation, so neither
  is attempted here.
- `opencode.json` (harness-dirtied, uncommitted) was restored with
  `git checkout -- opencode.json` before this edit and is not in the commit;
  `git status` shows only this one studies file added.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Drain rate per minute for the 2026-12-11 02:xx wave: claimed 51 at
  2026-12-11T02:09:10Z -> 27 claimed + 25 done at 2026-12-11T02:19:45Z, with the
  25 lands themselves at 2026-12-11T02:16:38Z-2026-12-11T02:17:44Z; the
  per-minute land-rate curve against earlier waves; ranked leader refill-timing
  rules. Scope is drain/refill timing only. Boundaries not re-done here: fill17
  git2 lander-wave-batching (why batches form), git3 strict-READY rule, git18
  duration-drivers, git43 yield-by-source (a sibling updates it), fill8 git14
  ready-staleness, fill2 git24 fix-supersession (round-2 grounds/waits are
  sibling topics git16/git26, not this row).
- **BEST:** The drain is a step, not a ramp: all 25 reported lands fall in a
  66 s window inside a 635 s scan-to-scan window, so a flat "2.36 lands/min"
  average describes no minute that actually occurred. The leader's refill
  trigger should therefore be the land wave itself (and the zero-open seats it
  creates), never the claimed-stock count reaching zero and never a
  window-average rate. First rule: refill in the same beat the wave lands.
- **DATA:** Primary numbers are this row's brief aggregates (hub scans at
  2026-12-11T02:09:10Z and 2026-12-11T02:19:45Z; land window
  2026-12-11T02:16:38Z-2026-12-11T02:17:44Z), labelled Tier-B below: they are
  not in this clone (repo grep for `02:09:10`, `02:19:45`, `02:16:38`,
  `02:17:44` returns 0 matches; this clone's wave studies predate the wave).
  Earlier-wave rates are read from predecessor studies named below (git-clock
  waves replayed from `git log`, and hub-clock waves from briefs). All derived
  rates in this file were recomputed this run with a `python3 -c` pass over the
  stated spans/counts; definitions are in Method. One arithmetic flag is kept
  visible: 27 claimed + 25 done = 52 at the second scan, one more than the 51
  claimed at the first scan — waves move counts between scans, so the +1 is
  reported as an unexplained scan-to-scan difference, never reconciled by
  inventing a row (Evidence table, row 2).
- **PLAN:** (1) stand-down check: slug absent from `studies/` and from history,
  so write it; (2) read the nearest predecessors (lander-wave-batching,
  ready-to-landed-latency/wait, help-release-outcomes) for earlier-wave rates
  and the two-clocks warning; (3) recompute every derived rate from spans and
  counts, keeping git and hub clocks in separate rows; (4) state the
  02:09:10Z->02:19:45Z curve as the step it is (elapsed-time points, not a
  fitted ramp); (5) rank refill-timing rules, first rule first; (6) run the
  brief CHECK, the freshness tool and the full suite, and record outputs under
  Check. Fix-round note: the lead sent this row back for changed files outside
  the brief's FILES; `opencode.json` (harness-dirtied, uncommitted) was restored
  with `git checkout --` before this edit, and this round commits only this
  one studies file.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/queue-drain-rate-1210.md`
  returns >=5 dated-source lines; evidence tables carry row ids/artifact names
  with at-times and clock labels, no number without a stated source; ranked
  refill recipe with the first rule named; `git status` shows only this one
  studies file added; READY note on the row carries branch/sha + CHECK output.

## Question

Between the 2026-12-11T02:09:10Z scan (51 claimed) and the 2026-12-11T02:19:45Z
scan (27 claimed, 25 done), at what rate — per minute, and in which minutes —
did the queue actually drain, how does that compare with the earlier
2026-12-10/2026-12-11 waves, and at what moment should a leader file the next
wave so seats never sit idle between lander passes?

## Prior work read

- **fill17 git2 lander-wave-batching** (`studies/lander-wave-batching-1210.md`,
  2026-12-11): the nearest predecessor. Saturated git-clock waves floor at a
  median gap of ~6-6.5 s/land (21-row backlog drains in ~145 s); hub LANDED
  notes lag git by a variable ~2-5 min (its lines 207-214, 268-274). This row
  adds what that study could not have: its window ends 2026-12-11T01:30Z,
  before the 02:16Z wave, so the wave-rate comparison and the
  claimed-stock curve are new here; its saturated-floor numbers are reused,
  not re-measured.
- **READY-to-LANDED latency** (`studies/ready-to-landed-latency-1210.md`,
  2026-12-10): hub-clock bound for the 23:49Z wave, burst rate 8.34 lands/min
  over 151 s for 21 lands (its line 135). Used as the earlier hub-clock
  comparison point.
- **READY-to-LANDED wait** (`studies/ready-to-landed-wait-1210.md`,
  2026-12-11): git-clock wave table incl. wave 5 at 2026-12-11T00:11:39Z
  (n=14, span 176 s, mean gap 13.5 s) and inter-wave gaps 204 s, 1575 s,
  989 s, 429 s, 1616 s (its lines 160-170). Supplies the pass-cadence term:
  time between waves dwarfs time inside a wave.
- **HELP-release outcomes** (`studies/help-release-outcomes-1210.md`,
  2026-12-11): the 00:17 hub wave, 14 lands at 2026-12-11T00:17:08Z-
  2026-12-11T00:17:56Z (span 48 s), with the stated caveat that its mean gap
  is an arithmetic bound, not a measured distribution (its lines 22, 51).
- **Burst claim waves** (`studies/burst-claim-waves-1210.md`, 2026-12-10):
  filing-side timing (claim flips in <=60 s waves when a seat is idle; up to
  the 3600 s lease when busy). Boundary: that study times todo->claimed; this
  row times claimed/READY->done and the refill that follows.

## Method

Two clocks, never mixed in one rate (per lander-wave-batching's delta table):

- **Brief/hub clock (Tier-B this row):** the 02:xx scans and land window are
  aggregates from this row's brief. They are not in this clone, so they are
  quoted with their scan times and never subtracted from git committer times.
- **Git committer clock:** earlier waves replayed by predecessors from
  `git log` committer times on squash lands, where author date equals
  committer date. Rates from those studies are quoted, not re-replayed.

Derived rates (recomputed this run, `python3 -c`, from stated n and span):

- `mean gap = span / (n - 1)` seconds — the only gap statistic a span supports.
- `gaps/min = (n - 1) / span * 60` — preferred rate; counts intervals, not
  endpoints, so a 1-land "wave" is 0/min rather than 60/min.
- `count/min = n / span * 60` — shown only where a source states it (23:49 hub
  wave: 8.34/min) or explicitly labelled derived.
- Window averages over a scan-to-scan interval are labelled as such and never
  presented as a per-minute rate of any actual minute.

Limit, stated once: no per-land timestamps for the 02:16Z wave are in the
brief or the clone, so lands cannot be assigned to the 02:16 vs 02:17 minute
buckets, and no lands before the wave are separable from the 448 s
scan-to-wave-start interval. The curve below is therefore built from elapsed
time and cumulative lands at the stated points — a step function — not from
per-minute buckets.

## Evidence

### The 02:xx wave and the scan-to-scan curve (brief clock, Tier-B)

| # | Evidence | Row id / artifact | At-time (UTC) | What it proves |
|---|---|---|---|---|
| 1 | Scan: 51 claimed | this row's brief (cycle55 statement) | 2026-12-11T02:09:10Z | Stock at window start |
| 2 | Scan: 27 claimed + 25 done | this row's brief | 2026-12-11T02:19:45Z | Stock at window end; 27+25=52, one more than row 1's 51 — scan-to-scan drift, unexplained in the brief, flagged not reconciled |
| 3 | 25 lands in one batch | this row's brief | 2026-12-11T02:16:38Z-2026-12-11T02:17:44Z | Span 66 s; mean gap 66/24 = 2.75 s; 21.8 gaps/min (derived) |
| 4 | Elapsed start-scan -> wave start (derived) | rows 1 and 3 | 2026-12-11T02:09:10Z -> 2026-12-11T02:16:38Z = 448 s (7m28s) | Upper bound on time from a full claimed stock to the lander pass starting; pass cadence, not service rate, fills this interval |
| 5 | Elapsed wave-end -> end-scan (derived) | rows 2 and 3 | 2026-12-11T02:17:44Z -> 2026-12-11T02:19:45Z = 121 s (2m01s) | By the end scan the wave had been landed for ~2 min; refill decisions taken only at scans lag the wave by up to this much |
| 6 | 24 seats hold zero open goals after the wave: git4, 5, 6, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 21, 23, 26, 28, 29, 31, 33, 39, 41, 43, 50 (counted: 24) | this row's brief | after 2026-12-11T02:17:44Z | Refill trigger quantity: zero-open seats, not claimed total (27 still claimed at row 2 while 24 seats are already free) |
| 7 | Window average (derived): 25 lands / 635 s = 2.36 lands/min; net claimed drop 24 / 635 s = 2.27/min | rows 1-3 | 2026-12-11T02:09:10Z-2026-12-11T02:19:45Z | Averages describe no actual minute: the in-wave rate (21.8 gaps/min) is ~9.2x the window average (derived ratio below) |

Cumulative curve at the stated points (step, not ramp):

| t (elapsed from 2026-12-11T02:09:10Z) | Clock time (UTC) | Cumulative lands in wave | Claimed stock |
|---|---|---|---|
| 0 s | 2026-12-11T02:09:10Z | 0 (scan point) | 51 (row 1) |
| 448 s | 2026-12-11T02:16:38Z | wave starts; lands before it not separable (Method limit) | not scanned |
| 514 s | 2026-12-11T02:17:44Z | 25 (row 3) | not scanned |
| 635 s | 2026-12-11T02:19:45Z | 25 done (row 2) | 27 (row 2) |

Reading: the stock drained 24 net rows in the 635 s window = 2.27/min on
average, but 100% of the lands the brief reports sit in the 66 s wave —
10.4% of the window's time. Concentration ratio (derived): in-wave gaps/min
21.8 vs window-average lands/min 2.36 = ~9.2x. Any refill rule keyed to the
2.36/min average would predict the remaining 27 claimed rows need ~11.4 min
more (derived: 27 / 2.36); at the in-wave gap rate they need ~1.2 min of
pass time (derived: 27 / 21.8) once a pass starts. The difference between
those numbers is pass cadence (row 4: 448 s before the pass even started),
which is also the term the earlier inter-wave gaps measure (204-1616 s).

### Earlier waves, same definitions (clocks kept apart)

| Wave | Clock | n | Span (s) | Mean gap (s) | Gaps/min | Count/min | Source |
|---|---|---|---|---|---|---|---|
| 2026-12-11T02:16:38Z | brief/hub (Tier-B) | 25 | 66 | 2.75 (derived) | 21.8 (derived) | 22.7 (derived) | rows 1-3 above |
| 2026-12-11T00:17:08Z | hub LANDED-note | 14 | 48 | 3.69 (bound, source-stated) | 16.25 (derived) | 17.5 (derived) | help-release-outcomes lines 22, 51 |
| 2026-12-11T00:11:39Z | git committer | 14 | 176 | 13.5 (source-stated) | 4.43 (derived) | 4.77 (derived) | ready-to-landed-wait line 166 |
| 2026-12-10T23:49:23Z | hub LANDED-note | 21 | 151 | 7.55 (derived) | 7.95 (derived) | 8.34 (source-stated) | ready-to-landed-latency line 135 |
| 2026-12-10T23:44:39Z | git committer | 21 | 145 | 7.2 (source-stated) | 8.28 (derived) | 8.69 (derived) | lander-wave-batching lines 154-156 |
| 2026-12-10T20:37:11Z | git committer | 22 | 132 | 6.29 (derived) | 9.55 (derived) | 10.0 (derived) | lander-wave-batching line 177 |

Two comparisons survive the clock separation:

1. **In-wave hub-note rates are rising across the night** (7.95 gaps/min at
   23:49Z -> 16.25 at 00:17Z -> 21.8 at 02:16Z, derived), while git-clock
   saturated waves stay in the 8.3-9.6 gaps/min band (23:44Z, 20:37Z) except
   the thin-supply 00:11Z wave (4.43). A hub mean gap of 2.75 s is below every
   measured git-clock saturated wave, consistent with lander-wave-batching's
   finding that hub notes are written in sweeps minutes after the squash:
   the 02:16Z hub window measures note-write burstiness at least as much as
   lander service. Do not budget lander capacity from the 21.8/min figure.
2. **The 02:16Z wave is the largest batch yet reported** (25 lands vs 21-22
   in the earlier saturated waves) at the same order of span. Batch size,
   not per-land speed, is what grew — which is a filing-shape fact (fill
   waves of ~20-25 disjoint studies), useful for the refill rules below.

## Sources

Every row carries a date; age class uses this file's thresholds. In-threshold
dated sources: 8 (tool/API 3, method 5, counting local repo studies as method
precedents). External method rows are inherited from the predecessors cited
and were not re-fetched this run; that is stated, not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief, cycle55 statement (scans 2026-12-11T02:09:10Z and 2026-12-11T02:19:45Z; land window 2026-12-11T02:16:38Z-2026-12-11T02:17:44Z; 24 zero-open seats) | 2026-12-11 | row t_26121102215729bced (hub) | tool, within 60d |
| 2 | fill17 git2 study: lander wave batching (saturated floor ~6-6.5 s median gap; two-clocks delta table; pass-cadence gaps) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 3 | READY-to-LANDED latency study (23:49Z hub wave: 21 lands / 151 s = 8.34 lands/min) | 2026-12-10 | studies/ready-to-landed-latency-1210.md:135 (local) | method, within 2y |
| 4 | READY-to-LANDED wait study (00:11:39Z git wave n=14 span 176 s; inter-wave gaps 204-1616 s) | 2026-12-11 | studies/ready-to-landed-wait-1210.md:160-170 (local) | method, within 2y |
| 5 | HELP-release outcomes study (00:17:08Z hub wave n=14 span 48 s; mean-gap bound caveat) | 2026-12-11 | studies/help-release-outcomes-1210.md:22,51 (local) | method, within 2y |
| 6 | Burst claim waves study (filing-side claim-flip timing; 3600 s lease bound) | 2026-12-10 | studies/burst-claim-waves-1210.md (local) | method, within 2y |
| 7 | This clone's history replay surface (git log committer times; 02:xx wave absent, grep-verified 0 matches this run) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 8 | This repo: `tools/study_freshness_check.py` (dated-source staleness rule: tool/API <=60d, method <=2y) | 2026-12-11 | tools/study_freshness_check.py:30 (local) | tool, within 60d |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (backlog built during idle intervals drains at the service
rate once work is present — the mechanism behind the step-shaped curve);
the endpoint-counting correction above is arithmetic, not a citation.

## Findings, ranked

1. **The drain is pass-quantized; the window average is fiction.** 25 lands in
   66 s inside a 635 s window (rows 1-3, 7): 2.36 lands/min is the average of
   ~7.5 min with (as far as the brief reports) nothing landing and ~1.1 min at
   21.8 gaps/min. Every earlier wave shows the same quantization (inter-wave
   gaps 204-1616 s vs in-wave spans 48-176 s), so this is the normal shape,
   not a 02:xx anomaly.
2. **Pass cadence dominates elapsed drain time.** From a full stock (51
   claimed at 2026-12-11T02:09:10Z) the wave did not start for 448 s (row 4).
   Once started, 25 lands took 66 s of hub-window time. A leader who budgets
   "51 rows at 2.36/min = ~22 min" is budgeting the cadence plus service as
   one blur; the actionable part is the cadence — when the next pass runs —
   because that is what refill timing can influence.
3. **Claimed stock is the wrong refill trigger.** At the end scan, 27 rows
   were still claimed while 24 seats already held zero open goals (rows 2, 6).
   Waiting for claimed to approach zero idles those seats for at least the
   remainder of the pass cycle; the seats freed by the wave, counted by seat,
   are free now regardless of the stock count.
4. **Stock counts drift between scans by at least 1.** 27 + 25 = 52 vs the
   earlier 51 (row 2). Small, but it proves scans are snapshots of a moving
   board: any rate computed from two scans carries that drift, and a refill
   decision must re-scan at decision time rather than reuse a stale count.
5. **Hub in-wave rates overstate lander service and are inflating.**
   21.8 gaps/min (02:16Z) vs git saturated ~8.3-9.6 gaps/min (20:37Z, 23:44Z):
   the hub clock measures note sweeps. Rising hub rates across the night
   (7.95 -> 16.25 -> 21.8) track sweep batching, not a faster lander. Capacity
   expectations belong on the git clock; latency expectations on the hub clock.
6. **Batch depth grew; per-land service did not.** 25 lands (02:16Z) vs 21-22
   in earlier saturated waves, at comparable spans. Depth is set by filing:
   one fill wave of disjoint studies produced the 51 claimed rows scanned at
   2026-12-11T02:09:10Z (row 1), of which one pass landed 25.
   The rest (27 claimed at end scan) is next-pass supply already in hand.

## Ranked recipe for the leader (first = do first)

1. **Refill on the wave, in the same beat.** The moment a land wave is
   observed (a burst of LANDED notes, or the zero-open seat list growing),
   file the replacement wave for the freed seats. Do not wait for claimed
   stock to fall, do not wait for a scan to confirm zero, and do not budget
   from the scan-window average (2.36/min): at the end scan the wave had
   already been landed for 121 s (row 5) while 24 seats sat zero-open.
2. **Size the refill to the freed seats (≈ one pass batch, 20-25 rows).**
   25 freed by the 02:16Z wave, 24 zero-open seats named (row 6); earlier
   saturated batches were 21-22. Filing ~20-25 disjoint rows keeps the next
   pass saturated from its first land instead of starved at 4-5 gaps/min
   (the thin-supply 00:11Z shape).
3. **File early enough to be READY before the next pass, not after it.**
   Passes are separated by 204-1616 s of cadence (earlier waves; 448 s
   scan-to-wave-start here). Seats take minutes-to-tens-of-minutes per study,
   so a refill filed at wave time works during the cadence gap and is
   READY-supply for the following pass; a refill filed when seats are
   noticed idle has already lost that gap.
4. **Trigger on zero-open seats, verified by a fresh scan at decision time.**
   Count seats with no open goal (row 6's list), re-scanned now — counts
   drift between scans (row 2's +1), and claimed stock (27) still counting
   rows whose seats are free is exactly the false signal to ignore.
5. **If claimed stock exceeds roughly two pass batches (~50), hold the
   refill.** At 51 claimed (row 1) the next pass already has ~2x a batch of
   supply; more filing only lengthens the queue behind FIX/round-2 rows
   (sibling topics git16/git26). Resume filing when a wave lands, per rule 1.
6. **Report the curve as both clocks.** State the wave's hub window with its
   scan times (e.g. "25 lands, 2026-12-11T02:16:38Z-02:17:44Z, scans
   02:09:10Z/02:19:45Z") and budget service at the git saturated rate
   (~6-7 s/land) while budgeting leader-visible latency from hub-note
   appearance. Never quote the window average as a per-minute rate.

## First builder step (inherited, now the measurement blocker)

Drain curves reconstructed from two scans will always carry row 2's drift and
row 4's unseparated cadence. The inherited fix from lander-wave-batching
stands: add an enqueue/pass timestamp to the landing queue record in
`superleader/landing_queue.py` (currently no timestamp field), with its check
in `tests/test_landing_queue.py` (assert a queued record carries the timestamp
through enqueue and pop/list). Until that lands, this study's method —
named scan times, both clocks, step curve from stated points — is the
measurement substitute, and every rate must carry its definition.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/queue-drain-rate-1210.md`
  (output recorded in the landing commit for this row; >=5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/queue-drain-rate-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).
- Scope: `git status` shows only `studies/queue-drain-rate-1210.md` added
  (`opencode.json` restored uncommitted per the fix round, PLAN bullet).

FILES: studies/queue-drain-rate-1210.md (new file only)
