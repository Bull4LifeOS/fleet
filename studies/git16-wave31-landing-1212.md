# Wave-31 landing at 04:12:54Z: git16 fill15 row — 177 s push-to-land, 9th of 16 allocated in a 57 s wave

Slug: `git16-wave31-landing-1212` · Date: 2026-12-12 · Seat: git16 ·
Subject row: t_261212031626348346 (done 2026-12-12T04:12:54Z, this brief) ·
This row: t_261212041836c3f391 (SL-GOAL fill16, cycle137 replacements)

FILES: studies/git16-wave31-landing-1212.md (new; nothing else changed by this row)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From this row's brief: the burst_lander landed 25 git rows on
  2026-12-12 (2026-12-12T04:12:13Z-04:13:10Z), zeroing sixteen seats (leader
  probe 2026-12-12T04:18:25Z: OPEN=0 each). Audit git16's landed row
  `t_261212031626348346` (done 2026-12-12T04:12:54Z): note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if
  any, then >=5 dated sources + ranked conclusion. One new studies file
  only. Stand-down first (Done-when 0): checked 2026-12-12 in this checkout
  — `studies/git16-wave31-landing-1212.md` absent, slug free, grep for
  `wave31` across the repo = 0 hits before this file.
- **BEST:** Extend, do not rebuild: the direct predecessor on this seat
  (`studies/git16-wave28-landing-1212.md`, 2026-12-12 — the file the subject
  row itself landed), the prior-wave band in
  `studies/git10-wave27-landing-1212.md` (2026-12-12), and the lander proof
  set in `superleader/land_gate.py` (2026-12-09). Add only what none of them
  measures: this wave's 16 allocated push->land lags, git16's 9th-of-16
  position, and whether the ~212 s median band of waves 25/27/28 held.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`, freeze 2026-12-12T04:56:25Z:
  subject commit `194600737ae4` (committer 2026-12-11T23:09:57-05:00 =
  2026-12-12T04:09:57Z) is single-parent (`00167a07e33a`), names git16 + the
  subject row id, adds exactly `studies/git16-wave28-landing-1212.md`
  (271 insertions), is an ancestor of HEAD and of `main`, and its blob is
  identical at HEAD (blob `33cedb95707c` both sides). Hub seconds below are
  tier B (brief-stated); hub note seconds are not in this clone (`.gitignore`
  excludes `.superleader/`). `tools/test_study_door.py` does not exist in
  this checkout (only `tools/study_freshness_check.py`), so per in-tree
  precedent this note ships inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) replay the subject
  commit and grade every chain leg M (git/code) vs B (brief/hub) vs NIC
  (not in clone); (3) recompute all intervals with stdlib datetime and
  label them derived; (4) tabulate the 16 allocated LANDED seconds and
  every allocated push->land lag; (5) >=5 dated sources; (6) ranked
  conclusion, winner first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave31-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps + LANDED sha) and ranked
  conclusion (first = do first) present; freshness tool exit 0; full suite
  green with pass count; `git status --porcelain` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is restored untouched, and is excluded from the commit).

## Question

What does git16's fifth recorded land of the same seat-study lineage
(filed->landed 2297 s, 2322 s, 2399 s, 2943 s, now 3388 s) price that the
first four did not — in particular, is the 177 s between its git commit and
its hub flip the same ~212 s batch-drain artefact waves 25/27/28 measured,
or did the drain cadence itself move in the 04:12:13Z-04:13:10Z wave?

Freeze times, stated once: hub wave 2026-12-12T04:12:13Z-04:13:10Z (57 s,
25 flips brief-stated; 16 enumerated in this brief, tier B); subject git
committer stamp 2026-12-12T04:09:57Z (tier M, converted from -05:00);
leader probe 2026-12-12T04:18:25Z (tier B); this replay at HEAD `f4ea3047`
on 2026-12-12, freeze 2026-12-12T04:56:25Z.

## Evidence boundary (read before the tables)

- **In this clone (tier M):** the landed commit, its subject/parent/tree,
  its ancestry to HEAD and `main`, and blob identity at HEAD — replayed
  2026-12-12.
- **From this brief only (tier B):** every hub second (LANDED flips, the
  04:18:25Z probe, neighbour-row state at freeze). The 9 wave flips not
  allocated to this fill16 cohort are not itemised in the brief and are not
  reconstructed here; positions are stated of the 16 allocated, never of 25.
- **Not in clone (NIC):** subject-row claim/SEEN/mirror, READY at/by, and
  any FIX note seconds. `.gitignore` excludes `.superleader/`, so no board
  DB is readable here. No interior note timestamp is invented anywhere
  below; legs that need one are censored, not estimated. No brief-404 or
  mirror-lag leg is stated in the brief for this row, so none is priced.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed `t_261212031626348346` | 2026-12-12T03:16:26Z (derived from row id, carrier pattern; same derivation as predecessor `studies/git16-wave28-landing-1212.md:113`) | M-derived | Filing clock of the subject row into the free git16 seat | Who claimed it or when (row 2) |
| 2 | Claim / SEEN / mirror note | second not in clone | NIC (rule: M, `superleader/land_gate.py` `decide()`) | Required gate input shape only | That a checker/leader saw the work, or at what second |
| 3 | READY note (`READY <branch> <sha>`) | second/by not in clone; sha corroborated by row 4 | NIC (form: M, `land_gate.py` `decide()`) | Nothing alone in clone | Its own occurrence/second; the landed commit only corroborates that a matching sha existed to land |
| 4 | Landed commit `194600737ae4`, subject names git16 + subject row id, 1 file (`studies/git16-wave28-landing-1212.md`, 271 insertions), single parent `00167a07e33a` | committer 2026-12-12T04:09:57Z | M | Squash equivalence (below); the subject work landed as exactly its allocated file | Any hub note said READY/SEEN — git carries no notes |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T04:12:54Z | B | Wave position (table below); apparent lag vs row 4 is 177 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | No FIX after the newest READY (K05) | no FIX stated for git16 in brief or git; second NIC | B-negative (rule: M, `land_gate.py` `decide()`) | "None stated" only — the brief names HELP-blocked rows for git21/git41 seats separately from their landed rows, not git16 | A per-row first-try PASS: hub FIX seconds are NIC, so first-try is unprovable from this clone |
| 7 | Squash equivalence verdict | replayed 2026-12-12 at HEAD `f4ea3047` | M | Subject names seat+row; 1 file; ancestor of HEAD and `main`; blob at commit == at HEAD (`33cedb95707c`, diff 0 lines); single parent; only commit ever touching its file (`git log --all` on it = `1946007` alone) | The hub LANDED second (row 5) |

Read strictly: rows 4 and 7 are PASS-ID for the subject. Rows 2, 3, 6
(first-try leg) are NIC as occurrences in this clone. Row 5 is the only
landing-second evidence and it is tier B. Any sentence of the form "the
lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this
study does not write one.

## Chain timeline and intervals (derived 2026-12-12, stdlib datetime)

| Leg | Clocks (UTC) | Interval (computed) | Quality |
|---|---|---|---|
| Filed -> push | 2026-12-12T03:16:26Z (derived) -> 04:09:57Z (`1946007`) | **3211 s (53m31s)** | Derived filed; measured commit; contains all interior work |
| Push -> landed | 04:09:57Z -> 04:12:54Z | **177 s (2m57s)** | Measured commit; landed tier B — priced leg, and a **lower bound** on READY->landed (READY precedes push in this workflow, its second is NIC) |
| Filed -> landed | 03:16:26Z -> 04:12:54Z | **3388 s (56m28s)** | Cf. this seat's prior lands: 2297 s, 2322 s, 2399 s, 2943 s (`studies/git16-wave28-landing-1212.md:111`) — +445 s on the most recent prior; filed->push is 94.8% of the total |
| Landed -> probe zero | 04:12:54Z -> 04:18:25Z | **331 s (5m31s) elapsed** | Both tier B; proves zero at probe freeze, **not** a zero duration |
| Probe -> refill filed | 04:18:25Z -> 04:18:36Z (this row id `t_261212041836c3f391`, derived) | **11 s** | Derived refill clock; the probe trigger priced end-to-end (wave25: 17 s, wave28: 17 s, now 11 s; n=3, no law claimed) |
| Wave position | wave open 04:12:13Z <- git16 04:12:54Z -> brief wave close 04:13:10Z | **41 s in; 9th of 16 allocated; 16 s before brief wave close** | Tier B seconds; never "9th of 25" (9 flips unitemised) |

## Wave structure — the 16 allocated LANDED seconds (tier B, 2026-12-12)

| Pos (of 16) | Seat | LANDED (B) | Gap from prev (s) | Git commit (M) | Push->land lag (s) |
|---|---|---|---|---|---|
| 1 | git14 | 2026-12-12T04:12:21Z | — | 04:09:25Z `c791499` | 176 |
| 2 | git20 | 2026-12-12T04:12:30Z | 9 | 04:09:32Z `e846c82` | 178 |
| 3 | git34 | 2026-12-12T04:12:33Z | 3 | 04:09:34Z `15d78e2` | 179 |
| 4 | git48 | 2026-12-12T04:12:37Z | 4 | 04:09:37Z `430e497` | 180 |
| 5 | git33 | 2026-12-12T04:12:39Z | 2 | 04:09:39Z `72e3292` | 180 |
| 6 | git37 | 2026-12-12T04:12:42Z | 3 | 04:09:41Z `86de7de` | 181 |
| 7 | git47 | 2026-12-12T04:12:49Z | 7 | 04:09:44Z `ff037d6` | 185 |
| 8 | git17 | 2026-12-12T04:12:51Z | 2 | 04:09:46Z `00167a0` | 185 |
| 9 | **git16 (subject)** | **2026-12-12T04:12:54Z** | **3** | **04:09:57Z `1946007`** | **177** |
| 10 | git21 | 2026-12-12T04:12:56Z | 2 | 04:09:59Z `78ee311` | 177 |
| 11 | git41 | 2026-12-12T04:12:58Z | 2 | 04:10:01Z `214a91a` | 177 |
| 12 | git19 | 2026-12-12T04:13:01Z | 3 | 04:10:03Z `fc4cd6f` | 178 |
| 13 | git42 | 2026-12-12T04:13:03Z | 2 | 04:10:04Z `e706201` | 179 |
| 14 | git24 | 2026-12-12T04:13:05Z | 2 | 04:10:06Z `0d00abf` | 179 |
| 15 | git36 | 2026-12-12T04:13:08Z | 3 | 04:10:08Z `b7871b5` | 180 |
| 16 | git18 | 2026-12-12T04:13:10Z | 2 | 04:10:09Z `ff871c1` | 181 |

Allocated span 49 s of the brief's 57 s wave; gaps min 2, max 9, mean
3.27 s (derived 2026-12-12). Push->land lags: n=16, min 176, median 179,
mean 179.5, max 185 s — a 9 s band. Git commit order and hub landed order
agree for all 16 (derived) — the queue drained FIFO. Git16's 177 s is 2 s
under the allocated median — queue position, not seat work. The band moved
down from wave28 (201-217 s after the first flip, median 212 s) and wave27
(198-217 s, mean 210.6 s, n=20, `studies/git10-wave27-landing-1212.md` E6):
the drain cadence dropped ~33 s at the median between 03:13Z and 04:12Z on
2026-12-12, while the FIFO shape held.

## Findings

1. **Push->landed is a batch-drain number, and its band moved.** Waves
   25/27/28 clustered at median ~212 s; wave31 allocated median is 179 s
   (band 176-185 s, n=16). Quoting "git16 took 177 s to land after push" as
   seat performance would misread drain cadence as work time — and quoting
   the old 212 s band as a lander constant would now be stale by 33 s.
2. **Filed->landed drifts up again; the priced leg stays small.** 3388 s
   total vs 2297 s, 2322 s, 2399 s, 2943 s on this seat's four earlier
   recorded lands (+445 s on the most recent); filed->push is 3211 s
   (94.8% of the total) while push->landed is 177 s (5.2%).
   READY->LANDED proper is >= 177 s and its exact value is NIC — the
   brief's "READY->LANDED latency" can only be bounded from this clone,
   never printed as 177 s.
3. **First-try vs FIX is censored, not negative-proven.** Exactly one commit
   ever touched the subject file (`git log --all` on it = only `1946007`,
   tier M) and no FIX is stated for git16 in the brief (it notes HELP-blocked
   rows for the git21/git41 seats as separate rows from their landed ones).
   That is a tier-B negative plus a git-visible single-commit history. The
   hub FIX/SEEN seconds needed for a first-try PASS are NIC from clone
   evidence.
4. **Refill trigger is again in seconds; the wait is land->probe.** Probe
   04:18:25Z -> this refill row filed 04:18:36Z (derived) = 11 s, third
   measurement of the same shape (wave25: 17 s vs 654 s elapsed land->probe;
   wave28: 17 s vs 165 s; now 11 s vs 331 s; descriptive only, n=3). Zero
   duration remains `>= 0` and `<= 331 s` plus the unknown interval to the
   flip: elapsed is not duration.
5. **Neighbour state, cited at freeze only (tier B, brief 2026-12-12):**
   36 READY rows still awaited verdicts; HELP-blocked 7 still blocked
   (git21/git41 blocked rows separate from their landed rows); git15
   WORKFLOW-PATCH proof landed 04:01:19Z, its FIX row
   `t_261212021054a428f4` DONE (fleet main `3adb381`), orchestrator resume
   pending engine — evidence only, not touched by this study. None of this
   is re-derived here.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | This row's brief: subject done 04:12:54Z, wave window 04:12:13-04:13:10Z, 16 allocations, probe 04:18:25Z OPEN=0, neighbour state at freeze | 2026-12-12 | row `t_261212041836c3f391` brief (hub, tier B) | tool/data, within 60 d |
| S2 | Predecessor study on this seat (the file the subject row landed): filed->push->landed chain, 2297 s / 2322 s / 2399 s / 2943 s prior totals, censoring discipline | 2026-12-12 | `studies/git16-wave28-landing-1212.md` at `1946007` | tool/data, within 60 d |
| S3 | Measured git replay this round: subject commit `1946007` subject/parent/files/blob/ancestry, and all 16 allocated commit stamps + lag arithmetic | 2026-12-12 | `git show`/`git log` at HEAD `f4ea3047`, freeze 2026-12-12T04:56:25Z | tool/data, within 60 d |
| S4 | Prior-wave band and tier discipline: 198-217 s, mean 210.6 s, n=20, READY stamps unrecoverable | 2026-12-12 | `studies/git10-wave27-landing-1212.md` (E6/E8) | tool/data, within 60 d |
| S5 | READY-to-LANDED latency bounds study: READY-wait threshold and why per-row note pairs are required | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:3` | tool/data, within 60 d |
| S6 | Lander proof set: `decide()` newest-READY / sha-prefix / SEEN-in-window / no-later-FIX legs | 2026-12-09 | `superleader/land_gate.py` `decide()` (engine 12-09 kit) | tool, within 60 d |
| S7 | Lander wave batching study: batch-drain reading of wave landings | 2026-12-11 | `studies/lander-wave-batching-1210.md:3` | tool/data, within 60 d |
| S8 | Freshness rule applied to S1-S7 (tool 60 d / method 2 y, reference = file Date line) | 2026-12-10 | `tools/study_freshness_check.py:4-8` | tool, within 60 d |

In-threshold count (S1-S8): 8 dated sources, all within 60 days of
2026-12-12. Interval/gap/lag arithmetic (3211 s, 177 s, 3388 s, 331 s,
11 s, 49 s allocated span, 3.27 s mean gap, band 176-185 s, median 179 s,
mean 179.5 s) was recomputed 2026-12-12 with stdlib datetime; proven
arithmetic, labelled derived, not counted. Hub note seconds
(claim/SEEN/READY/FIX) are NIC wherever graded above.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
land->refill or stops a misread queue artefact · **EVID** fits the clocked
evidence above · **COST** cheap to adopt (5 = habit only) · **CHECK**
verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **Refill on the probe that finds zero, in that same pass.** Priced a third time: probe->filed 11 s vs land->probe 331 s elapsed (wave25: 17 s vs 654 s; wave28: 17 s vs 165 s); the wait is detection cadence, not filing. Cohort-wide by construction (16 seats here). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Capture the lander-visible proof at flip time, row-id keyed** (newest READY branch/sha/second, SEEN second, FIX-check, head sha) before the burst branch dies. Without it, rows 2/3/6 above stay NIC for the fifth consecutive land on this seat and first-try can never be proven. | 2 | 5 | 5 | 5 | **17** |
| 3 | **Report push->landed as batch drain: (band, position in enumerated allocated wave), never as per-seat latency — and re-measure the band each wave.** The band moved 212 s -> 179 s median between 03:13Z and 04:12Z on 2026-12-12 with FIFO order holding in both waves; a carried-over constant would misprice every seat. | 3 | 5 | 5 | 4 | **17** |
| 4 | **State READY->LANDED as a bound when READY is NIC** (`>= 177 s` here), and positions as "9th of 16 allocated", never of the full 25. | 1 | 5 | 5 | 4 | **15** |
| 5 | **REJECTED: infer first-try, speed, or causation from lag/position alone.** Lag is drain cadence; FIX absence in clone is a tier-B negative (Finding 3); one seat's five lands cannot carry a fleet law. | 1 | 1 | 2 | 2 | **6** |

**Winner: rule 1 for the action, rule 2 with it for the proof — do 1 first,
ship 2 in the same pass; 3 and 4 as the reading rules, 5 rejected.**
Rules 2 and 3 tie at 17; 2 ranks above 3 because uncaptured hub seconds are
unrecoverable after the wave, while drain-vs-latency reading can be applied
retrospectively from git stamps alone.

### First executable step (follow-up builder row)

1. **Red first:** a fixture flip-record asserting the lander emits, per row,
   READY (branch/sha/second), SEEN second, FIX-check result, push sha/time
   and hub landed second — and refuses a first-try PASS when any leg is
   absent (Finding 3 censoring). Watch it fail today: no in-tree lander
   record carries hub seconds (`studies/` holds studies, not the reporter).
2. **Wire 1+2:** at each probe freeze, file to every zero seat in that pass;
   stamp the flip record above on the row note at flip time.
3. **Verify:** `python3 -m pytest -q` green; at the next freeze, rule 1 is
   proven when probe->filed stays in seconds, rule 3 when lags print as
   bands re-measured that wave, and rule 2 when push->landed separates
   from READY->landed per row.

## Limits

- Hub note seconds (claim/SEEN/READY/FIX) are NIC in this clone; the
  READY->LANDED leg is bounded (>= 177 s), not priced, and first-try is a
  tier-B negative plus a single-commit git history, not a PASS.
- The 9 wave flips outside the 16 allocations are unitemised in the brief;
  all positions/gaps/lags cover the 16 allocated rows only.
- Neighbour-row state (36 READY awaiting verdicts, 7 HELP-blocked, git15
  WORKFLOW-PATCH/FIX rows) is brief-relayed at the 04:18:25Z freeze, not
  re-derived.
- One wave, one seat in focus: band boundaries are descriptive of
  2026-12-12, not a lander specification.

## CHECK

```bash
test -s studies/git16-wave31-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave31-landing-1212.md
python3 tools/study_freshness_check.py studies/git16-wave31-landing-1212.md
git status --porcelain
python3 -m pytest -q
```

prints the dated-line count (>= 5 required; the Sources table alone carries
8 dated rows), freshness exits 0 with no STALE line, status shows only this
file added by this row, and the suite passes with its count on the READY note.

## Row handoff note

- **Prior work reused:** predecessor study of the subject row itself
  (filed->push->landed chain, 2297 s / 2322 s / 2399 s / 2943 s prior totals,
  censoring), git10 wave27 study (band + tier grading), ready-to-landed
  latency study (READY-wait context), lander wave-batching study,
  `land_gate.decide()` proof set, freshness tool rules. Gap researched:
  this wave's 16-row push->land band and git16's 9th-of-16, 177 s position
  in the 04:12:13Z-04:13:10Z drain, and the band's move from ~212 s.
- **Files:** `studies/git16-wave31-landing-1212.md` (new, this file only).
  No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.
