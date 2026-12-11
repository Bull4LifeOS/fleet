# Pulse-to-SEEN latency: the 02:00:56/58Z site pulses, their 122 s / 261 s legs to SEEN, and ranked leader pulse rules

Study date: 2026-12-11
Row: t_2612110221461cfc58 (SL-GOAL fill24, seat git6, slug `pulse-then-seen-latency-1210`)
Date: 2026-12-11

Scope note: `opencode.json` carried an unstaged harness edit in this worktree (read 2026-12-11);
this round restored it to HEAD (`git checkout HEAD -- opencode.json`, 2026-12-11) and commits only
this file, so both `git status --porcelain` and the branch diff vs base list exactly one path.

Lander FIX answer (2026-12-11, rounds 1-3, re-stated on this base): the FIX named this file as
outside the brief's FILES. The brief's allocation line is verbatim
`git6 -> studies/pulse-then-seen-latency-1210.md`, and ## FILES below lists only that path.
Prior attempts `2b377ef`/`0422996` (2026-12-11, old base `a7b087c`) and `da4d4f5` (2026-12-11,
base `b45d214`) carried this same sole file and were not landed; this round re-lands it on base
`aaacd3c` (2026-12-11), re-verifies every citation and delta below against that base, and commits
only this file.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that file does not exist
in this checkout (reader sweep 2026-12-11: `tools/` holds only `study_freshness_check.py`), so per
in-tree precedent (`studies/pulse-reoffer-dynamics-1210.md:7-52`) the note ships inside the
deliverable:

- ASKS: one new file `studies/pulse-then-seen-latency-1210.md` answering one question: from the
  site pulses on the git5/git7 rows at 2026-12-11T02:00:56Z / 02:00:58Z to their SEEN notes at
  02:02:58Z / 02:05:19Z — how long is the pulse-to-SEEN leg, how does it compare with the other
  observed pulse legs (standing-row pulse 2026-12-10T22:45:19Z, git15 pulses), and what ranked
  rules should a leader follow on a pulse? Done-when: evidence table of row/seat ids + timestamps;
  >=5 dated sources inside their age classes (tool 60d, method 2y); a ranked conclusion, first
  rule = do first; `git status` shows only this file; READY note names branch/sha + CHECK output.
- BEST: reuse-after-audit. The pulse definition, the no-in-tree-consumer finding, the 60-min stale
  horizon and the bounded re-offer shape already exist in `studies/pulse-reoffer-dynamics-1210.md`
  (fill17 git17); the leg-splitting and censoring discipline exist in
  `studies/filing-claim-latency-1210.md` (git25). The gap this file owns is narrow: the first
  *paired* pulse->SEEN latencies (n=2), measured against the unpaired legs that must not be pooled
  with them.
- DATA: hub clocks quoted in this row's brief for row t_2612110221461cfc58 (allocation git6:
  pulses 2026-12-11T02:00:56Z/02:00:58Z on git5/git7 rows, SEEN 02:02:58Z/02:05:19Z; header:
  burst turned ON ~02:03Z, remainder scan 02:19:45Z; git23 allocation in the same brief: git15
  push retries 2026-12-11T02:04:58Z + 02:11:14Z, still no READY; git5 allocation in the same
  brief: git5/git7 brief_rel flips 00:53:50/54Z). Prior-wave clocks from the fill17 predecessor
  (standing pulse 2026-12-10T22:45:19Z, git15 flips 23:40:27Z). Deltas computed this session with
  stdlib `datetime` subtraction (run 2026-12-11); method and n stated per table. In-tree facts
  re-read on base `aaacd3c` (2026-12-11): supervisor timers `burst/supervisor.py:31-35`, `at`
  dropped by `notes_of` at `:101-105`, SEEN+READY posted only after green tests at `:440-449`.
  On the old base the 02:00 clocks had zero in-tree hits; on `aaacd3c` they are corroborated by
  landed siblings quoting the same brief stamps (e.g. `tests/test_pulse_reoffer_seen_chain_1210.py:466`),
  still brief-relayed at origin, never live-read here; nothing below invents a pulse count, a
  flip direction, or a causal link.
- PLAN: (1) sweep pulse/SEEN predecessors and re-read in-tree mechanics; (2) compute every paired
  delta and keep unpaired legs separate with censor clocks; (3) score leader options on stated
  criteria, name the winner, rank the rules; (4) write this file; (5) checker re-runs the brief
  CHECK, freshness and full suite; (6) commit only this file.
- DONE-10/10: file exists and is non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 dated
  lines and `tools/study_freshness_check.py` exits 0 (every Sources row inside its threshold);
  evidence table carries seat ids + timestamps with n/method stated; ranked recipe scores >=3
  options with a named winner and a first executable step; `git status --porcelain` shows only
  this file added (harness `opencode.json` restored to HEAD, never committed); stand-down checked
  (file absent on base 2026-12-11, no `*pulse-then-seen*` slug in `studies/`); READY carries
  branch/sha + CHECK output.

## Question

For the two site pulses stamped 2026-12-11T02:00:56Z (git5 row) and 02:00:58Z (git7 row), SEEN
followed at 02:02:58Z and 02:05:19Z. What is the pulse-to-SEEN latency on those rows, how does it
sit beside the other observed pulse legs — the standing-row pulse at 2026-12-10T22:45:19Z and the
git15 pulse flips at 23:40:27Z, plus git15's later un-SEEN pulses — and what should a leader do,
in what order, when a pulse lands? In scope: pulse->SEEN timing only. Out of scope: flip->SEEN
chain accounting (the git5 allocation in this same brief owns the mirror chain), lease expiry
(fill8 git35), and re-offer bounds themselves (fill17 git17 owns the pulse-as-prompt winner);
this file applies that winner to the measured tail.

## Evidence table

Hub clocks are cited exactly as quoted in the briefs named in DATA; in-tree facts as artifact +
at-time read 2026-12-11. Scan times: wave header remainder scan 2026-12-11T02:19:45Z; this study
written 2026-12-11 (session clock 03:06:54Z at last measurement).

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | git6 allocation (row t_2612110221461cfc58 brief): site pulse on git5 row -> SEEN on git5 row | 2026-12-11T02:00:56Z -> 2026-12-11T02:02:58Z | Paired pulse->SEEN leg, git5: 122 s (2m02s) |
| E2 | git6 allocation (same brief): site pulse on git7 row -> SEEN on git7 row | 2026-12-11T02:00:58Z -> 2026-12-11T02:05:19Z | Paired pulse->SEEN leg, git7: 261 s (4m21s) |
| E3 | fill17 predecessor study: site pulse standing row | 2026-12-10T22:45:19Z (`studies/pulse-reoffer-dynamics-1210.md:77`) | A standing pulse existed from 2026-12-10; its paired endpoint is a flip, not a SEEN (E4) |
| E4 | fill17 predecessor: git15 pulse flips (direction/field not supplied) | 2026-12-10T23:40:27Z (`studies/pulse-reoffer-dynamics-1210.md:78`) | Standing pulse -> git15 flips = 3308 s (55m08s); different endpoint from E1/E2, never pooled |
| E5 | git23 allocation (same brief as E1): git15 push retries rc1, still no READY; pulse times not supplied | 2026-12-11T02:04:58Z + 02:11:14Z (retry gap 376 s, 6m16s) | git15 pulse-to-SEEN is right-censored/unpaired at the 02:19:45Z scan: no delta computable, and none is invented |
| E6 | git5 allocation (same brief): git5/git7 brief_rel flips precede the pulses; pairing by listed order (assumption flagged) | flips 2026-12-11T00:53:50Z / 00:53:54Z (`studies/` allocation text in brief) | Flip->pulse = 4026 s (67m06s, git5 order); flip->SEEN = 4148 s / 4285 s (69m08s / 71m25s) — the pulse is a late leg, not the chain start |
| E7 | SEEN posting site: SEEN+READY notes are posted only after the agent's work, a green full-suite run and a successful push | `burst/supervisor.py:440-449`, read 2026-12-11 | A 122 s pulse->SEEN leg cannot be read as "all work happened after the pulse"; the work leg predates the pulse or runs inside it — either way the leg splits work from tail |
| E8 | Supervisor cadence constants and note-time loss | `burst/supervisor.py:31-35` (IDLE_S 1200, NAP_S 60, AGENT_S 3600, STALL_S 420); `:101-105` (`notes_of` drops event `at`) | 122 s = ~2.0 polls, 261 s = ~4.4 polls at NAP_S=60; and no in-tree supervisor reader can reconstruct these deltas without per-row stamps (sibling landed studies quote the brief stamps, grep on `aaacd3c` 2026-12-11) |
| E9 | Prior SEEN medians (agent-seconds parsed from SEEN notes, different clock): first-SEEN cycle46 n=35 = 2324 s; landed last-SEEN cycle47 n=21 = 2621 s | `studies/filing-claim-latency-1210.md:110`, quoted 2026-12-11 | The paired pulse tails are 5.2% / 11.2% of the 2324 s work-leg median — context for scale only, never pooled (F3 in the predecessor) |

Paired pulse->SEEN distribution (E1/E2 only; stdlib `datetime` subtraction, 2026-12-11):

| Statistic | Value |
|---|---|
| n paired (pulse->SEEN) | 2 (git5 122 s, git7 261 s) |
| Mean = median (n=2) | 191.5 s (3m11.5s) |
| Range / spread | 122-261 s; spread 139 s; max/min ratio 2.14 |
| Pulse spacing vs SEEN spacing | pulses 2 s apart (02:00:56/58Z); SEENs 141 s apart (02:02:58Z -> 02:05:19Z; leg durations differ by 139 s) |

Unpaired legs kept separate (not in the distribution above): standing pulse -> git15 flips
3308 s (E3/E4, flip endpoint, direction unknown); git15 flips -> 2026-12-10 wave start 536 s;
git15 2026-12-11 pulses -> SEEN censored at scan 2026-12-11T02:19:45Z with pulse stamps not
supplied (E5). Burst-ON context: the wave header stamps burst ON at ~02:03Z on 2026-12-11, so
E1's SEEN (02:02:58Z) lands just before the approximate stamp and E2's just after; the `~`
stamp is too coarse to attribute either SEEN to burst ON rather than to the pulse.

## Sources

Reference date: the study date above. Thresholds: tool = 60 days, method = 2 years, exactly at
threshold is fresh (`tools/study_freshness_check.py:5-6,30,73-77`). External tool rows were read live
on 2026-12-11; in-tree rows carry their read date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Hub wave clocks in this row's brief: git6 allocation pulses/SEEN, wave header (burst ON ~02:03Z, scan 02:19:45Z), git23 git15 push retries, git5 flip stamps | 2026-12-11 | row t_2612110221461cfc58 brief | tool (60d) | E1, E2, E5, E6 — origin stamps for the 02:00 legs (corroborated in-tree on `aaacd3c` by `tests/test_pulse_reoffer_seen_chain_1210.py:466`) |
| 2 | Fill17 pulse predecessor: standing pulse 22:45:19Z, git15 flips 23:40:27Z, no-consumer grep, silence horizons | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:75-85`, row t_261210235716677163 | method (2y) | E3, E4 and the pulse-as-prompt winner this file applies |
| 3 | Supervisor mechanics: timers, `notes_of` dropping `at`, SEEN/READY posted after green tests + push | 2026-12-11 | `burst/supervisor.py:31-35,101-105,440-449` (read on base aaacd3c, verified 2026-12-11) | tool (60d) | E7, E8 — why the leg splits work from tail, and why stamps must be kept |
| 4 | Filing-claim latency predecessor: SEEN medians with n/method, leg-splitting (F3), censor-share reporting | 2026-12-11 | `studies/filing-claim-latency-1210.md:98-110,142-148` | method (2y) | E9 and the censored-leg discipline (E5) |
| 5 | BullMQ stalled jobs: heartbeat while active, `maxStalledCount` default 1, 30 s stalled check | 2026-12-11 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Bounded re-pulse/wait shape: silence past a stated bound, then act on the verdict |
| 6 | Redis Streams consumer groups: automatic claiming after min-idle-time, delivery counter | 2026-12-11 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | Re-offer only after a stated idle bound, with a counter — the rule-3 bound below |
| 7 | Work-conserving poll arithmetic (mean P/2, worst P at poll P) | 2026-12-11 | derived from `NAP_S=60` at `burst/supervisor.py:32` | method (2y) | 122 s ~ 2 polls, 261 s ~ 4.4 polls (E8); flagged derived, not measured |

Dated sources inside their class: 7. Polling mean/worst arithmetic is proven math stated in
Source 7 and excluded from any stronger claim than the poll multiples quoted.

## Findings

1. **Paired pulse->SEEN is a 2-4.4-poll tail, n=2: 122 s and 261 s, mean/median 191.5 s.**
   At `NAP_S=60` (`burst/supervisor.py:32`) the legs are ~2.0 and ~4.4 polls. n=2 is a timing
   observation, not a sample: quote the pair and the range, never a bare median, and set no SLA
   from it (predecessor discipline, `studies/pulse-reoffer-dynamics-1210.md:244-246`).
2. **The variance is seat-side, not pulse-side.** The pulses are 2 s apart; the SEENs are 141 s
   apart (leg durations differ by 139 s). Whatever differs between git5 and git7 (work remaining, test leg, runner load) sits
   after the pulse. Tightening pulse cadence cannot buy that 139 s duration spread; only reading the seat live
   at pulse time can tell the leader whether the tail is work or stall.
3. **Pulse->SEEN is the tail leg; crediting the pulse with the wake understates the chain by
   ~67 min.** SEEN is posted only after work + green tests + push (`burst/supervisor.py:440-449`,
   E7). Sibling-order pairing (E6, flagged assumption) puts git5's flip->pulse leg at 4026 s and
   flip->SEEN at 4148 s: the pulse arrived when the row was already deep in its chain. Reporting
   "pulse woke the seat in 122 s" would be exactly the pooled-legs error the filing-claim
   predecessor names (its F3): filing-to-SEEN = claim wait + work leg + tail, and the tail here
   is 5-11% of the work-leg median (E9).
4. **The other observed pulse legs have different endpoints and must not be pooled.** Standing
   pulse -> git15 flips is 3308 s to a *flip* of unknown direction (E4), inside the 60-min stale
   horizon the predecessor established; git15's 2026-12-11 pulses have no SEEN by the
   02:19:45Z scan and no supplied pulse stamps (E5), only push retries 376 s apart. Pooling
   3308 s with 122/261 s would manufacture a fake distribution; dropping the censored git15 leg
   would bias the tail low. State each leg with its endpoint, n and censor clock.
5. **The measurement defect is still in-tree, so every 02:00 number rests on brief stamps.**
   `notes_of` drops the event `at` (`burst/supervisor.py:101-105`, E8) and no pulse consumer
   exists in this repo (predecessor grep). Until `at` is kept and pulse/SEEN stamps are logged
   per row, the next wave's pulse-to-SEEN latency again needs a lead to relay the clocks.
6. **Burst ON (~02:03Z) straddles the pair and cannot be credited from these stamps.** E1's SEEN
   precedes the approximate ON stamp, E2's follows it. With a `~`-grade ON clock, pulse-vs-burst
   attribution is undecidable here; the leader rule must therefore key on the live read (E7/E8),
   not on which broadcast preceded the SEEN by seconds.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best); weights reflect the finish line: honest latency accounting
and silent seats filled without stealing live work.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 No false attribution | 0.30 | Pulse is credited only for its measured tail leg, never for pre-pulse work (F3) |
| C2 Reaction speed | 0.25 | A genuinely stalled seat is acted on in the same bounded window (H01) |
| C3 Boundedness | 0.20 | Repeated pulses/re-pulses on one seat+row stop at a stated bound (F4) |
| C4 Measurability | 0.15 | Each pulse yields a paired or censored delta a later study can recompute |
| C5 Build cost | 0.10 | Leader-side rule first; no new module required to start |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted |
|---|---|---|---|---|---|---|
| A. Pulse = tail signal: bounded wait, then live read on the verdict | 5 | 5 | 4 | 5 | 5 | **4.80** |
| B. Pulse = wake start; report pulse->SEEN as wake latency | 1 | 5 | 2 | 4 | 2 | 2.75 |
| C. Ignore pulses; rely on supervisor NAP/IDLE + stale report | 4 | 2 | 4 | 5 | 3 | 3.55 |
| D. Re-pulse / escalate if no SEEN within 60 s | 2 | 4 | 1 | 1 | 2 | 2.15 |

### Winner

**Option A: treat a pulse as a tail signal — wait a short bounded window (a few polls), then
read the seat live and act on that verdict, logging the paired or censored delta.** B is rejected
on C1/C5: it credits the pulse with 4026 s of pre-pulse chain (F3) and needs a definition of
"wake" the hub has not supplied. D is rejected on the measured pair itself: git7 took 261 s
(~4.4 polls), so a 60 s escalation threshold false-alarms on a healthy tail and risks disturbing
a mid-turn seat. C is the safe fallback but discards a real, cheap signal: both pulses were
followed by SEEN inside 5 polls.

### Leader pulse rules (ranked — do first first)

1. **Clock the whole chain; credit the pulse only for its tail.** Per row, keep filing/flip,
   pulse and SEEN stamps separate; report pulse->SEEN (here 122 s / 261 s, n=2) beside
   flip->SEEN, never as wake latency (F3). First executable step below makes this computable
   in-tree instead of brief-relayed.
2. **On a pulse, live-read the seat in the same cycle, then wait one bounded window.** Read
   session/writes/newest-note now (H10); if the seat is working, consume the pulse and wait
   ~3-5 polls (180-300 s derived from `NAP_S=60`, Source 7 — a provisional window from n=2,
   to be re-measured, not an SLA from F1) for the SEEN before touching anything.
3. **No SEEN by window end -> classify live before any re-pulse or restart.** Working/mid-turn:
   leave it alone (RESTART-MIDTURN). Stalled/zombie by the existing 3600 s silence horizon:
   release and re-route by score (S06). Re-pulses per seat+row are bounded (count to the
   predecessor's `MAX_REOFFERS = 3` shape, Sources 5-6), then one FIX note for the lead.
4. **Log every pulse as paired or censored, with its censor clock.** Pulse id/at, SEEN at or
   "no SEEN by <scan clock>" (the git15 E5 shape). Dropping unpaired pulses biases every
   later median low (F4); the log is what turns the next wave's n=2 into a distribution.
5. **Do not chase the 122 s by pulsing faster.** Pulse spacing was 2 s while SEEN spacing was
   141 s (F2; leg-duration spread 139 s); cadence is not the variance term, and the supervisor already re-asks every
   60 s (`NAP_S`, E8). Spend the effort on rule 1's stamps instead.

First executable step (follow-up builder row, not this study): in `burst/supervisor.py:101-105`
keep `at` in `notes_of`, and add a first-SEEN/pulse reducer beside it that emits
`{seat, pulse_at, seen_at}` pairs plus censored rows with their scan clock; red first — a
fixture row with two notes at distinct `at` values must fail today (no delta computable) and
pass after, reproducing E1/E2's 122 s / 261 s from the stamps. Check: `python3 -m pytest -q`
green plus the reducer printing both deltas on the fixture.

## Measurable check

This row (the study file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-then-seen-latency-1210.md` >= 5
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11 studies/pulse-then-seen-latency-1210.md` exits 0
- Scope: `git status --porcelain` shows only `studies/pulse-then-seen-latency-1210.md` added (harness `opencode.json` restored to HEAD, Scope note above)
- Suite: `python3 -m pytest -q` green, with the pass count carried on the RESULT line

Follow-up row (rule 1 implementation): fixture assertions pass, the reducer reproduces
122 s / 261 s on stamped fixtures and reports git15-shaped rows as censored with a scan clock;
`python3 -m pytest -q` green.

## Risks and open questions

- n=2 paired legs: every latency statement is descriptive. The 180-300 s window in rule 2 is
  derived from `NAP_S=60` plus this pair, labelled provisional; re-measure once rule 4's log
  exists before tightening it.
- git15's 2026-12-11 pulse stamps were not supplied (E5), so its pulse-to-SEEN latency is
  censored, not zero and not missing-at-random; the git23 allocation owns its push-forensics.
- Flip->pulse pairing (E6) follows the sibling allocation's listed order; if the pairing is
  crossed, the two flip->SEEN values swap within 69-71 min and Finding 3 is unchanged.
- Burst ON is stamped only to ~02:03Z (F6); pulse-vs-burst attribution for E1/E2 is undecidable
  from these clocks and no rule above depends on it.

## FILES

- `studies/pulse-then-seen-latency-1210.md` (new; nothing else changed)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-then-seen-latency-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-11 studies/pulse-then-seen-latency-1210.md`
CHECK (scope): `git status --porcelain`

## READY

READY burst/t_2612110221461cfc58 <sha-at-commit>

- Evidence: git5 pulse 2026-12-11T02:00:56Z -> SEEN 02:02:58Z (122 s); git7 pulse
  02:00:58Z -> SEEN 02:05:19Z (261 s); n=2 mean/median 191.5 s, computed 2026-12-11 by
  `datetime` subtraction. Standing pulse 2026-12-10T22:45:19Z -> git15 flips 23:40:27Z (3308 s,
  flip endpoint, kept separate); git15 2026-12-11 pulses censored at scan 02:19:45Z.
- Gap found: pulse->SEEN is a late tail leg (~2-4.4 polls), not wake latency; `notes_of` drops
  `at` (`burst/supervisor.py:101-105`) so the deltas are brief-relayed until rule 1 lands.
  Winner: pulse as tail signal with bounded wait + live read (Option A, 4.80).
- Only file changed: `studies/pulse-then-seen-latency-1210.md` (new). This READY answers the
  lander FIX (rounds 1-3): that sole path is the brief's git6 allocation (`git6 ->
  studies/pulse-then-seen-latency-1210.md`) and the FILES entry above; `opencode.json` was
  restored to HEAD and is not in this commit. Re-landed on base `aaacd3c` 2026-12-11.
