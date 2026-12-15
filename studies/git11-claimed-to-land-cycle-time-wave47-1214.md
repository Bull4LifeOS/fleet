# SL-GOAL study: git11 claimed-to-land cycle time wave47 - 5 rows in a 9 s hub pass at 00:01:17-26Z, per-row cycles not measurable in this clone

Slug: `git11-claimed-to-land-cycle-time-wave47-1214` · Seat: git11 · Row: `t_2612150007351f4250` (SL-GOAL fill5 cycle464; allocation git11 claimed-to-land-cycle-time-wave47) · Cycle: wave-47 cohort

Study date: 2026-12-15.

FILES: studies/git11-claimed-to-land-cycle-time-wave47-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: one dated-source study answering, for the wave-47 cohort the brief records as landing git
  2026-12-15T00:01:17-26Z on seats git4, git8, git11, git19, git31 (5 rows, proofs PASS):
  what is each row's claimed->landed cycle, what is the distribution (not one mean), and which
  clock classifies a wave-47 row's cycle without being re-read from scratch at every wave?
  Deliverable is this one new file; no engine/bot code, no other study touched. This seat owns
  claimed->land cycle time for wave-47 (gap-only vs prior fills: wave-35 git5, wave-43 git11,
  wave-46/46b git5/git7 - cited, not duplicated). Sibling facets in this fill are cited as their
  owners': git4 FIX->READY->LANDED, git8 double-landing rework, git19 blocked-seat recovery,
  git31 verdict-cluster timing - none duplicated here.
- BEST: reuse-after-audit. Claim-at-NIC debt and the filed/claimed/note clock split are owned by
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and
  `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14); filing->claim censoring by
  `studies/filing-claim-latency-1210.md` (2026-12-11); the measurable-cohort form (filed->commit
  distribution + filing-age bands + commit->LANDED bracket) by
  `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (2026-12-14, n=3, median 125.4 min);
  the censored form (tier-B window only, per-row NIC, no fabricated median) by this seat's
  `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (2026-12-14) and the wave-46b
  predecessor `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md` (2026-12-14, commit
  8d02a13, not an ancestor of this HEAD). Gap owned here: wave-47's own filed->commit distribution
  and its own widest empty interval - which this clone cannot price (see DATA).
- DATA: measured 2026-12-15 in this worktree, stdlib `datetime` only, no network.
  `git log --all --date=iso-strict` (3,045 commits, committer times converted to UTC) returns
  **0 commits dated inside 2026-12-15T00:01:17Z-00:01:26Z**, and `git fsck --unreachable` returns
  no dangling objects. Nearest commits: 2026-12-14T23:59:20Z `f8e693e` (git32 wave-46
  fix-to-landed study) 117 s before the window start, and 2026-12-15T00:05:57Z `4abee43`
  (kit for 0 slug(s)) 271 s after the window end - a 397 s quiet span containing the whole
  wave-47 hub window. So per-row commit instants are NIC, subject row ids are not in the brief or
  clone (filing stamps NIC for the 5 subject rows), and claim instants are hub-side NIC
  (`burst/supervisor.py:102-106` `notes_of` keeps only `{by, note}` and drops the event `at`).
  What is measurable: the tier-B hub window 00:01:17-00:01:26Z (9.0 s, 5 rows, proofs PASS) and
  the probe state from this row's brief; each wave-47 seat's last in-clone commit 143-158 s
  before the window start (tier C, subject-matched, context only); this row's own filing stamp
  2026-12-15T00:07:35Z (tier D decode of `t_2612150007351f4250`, 369 s after the window end).
- PLAN: (1) freeze the wave-47 cohort from the brief (5 seats, hub window, probe, scoped count);
  (2) verify the landing commits are absent from this clone (`git log --all` over the window +
  `git fsck --unreachable`); (3) decode this row's filing stamp; (4) build the results tables
  (pass n/rate, probe rates, clock-measurability table, seat-context table) and state why per-row
  claimed->landed cycles/medians are not computable and must not be fabricated; (5) ranked recipe
  with deciding numbers; (6) limits/unscanned scope; (7) checker runs the brief CHECK, the
  freshness tool and the full suite; (8) commit only this file by explicit path.
- DONE-10/10: file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets +
  time fields + bands) / results table (n + medians/rates, medians explicitly NIC with the reason) /
  ranked recipe with deciding numbers / limits + unscanned scope all present; `git status` shows
  only this study file (the pre-existing harness `opencode.json` edit was restored before the first
  edit and is never staged); full suite green with pass count on the RESULT line.
  Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path
  does not exist in this clone (measured 2026-12-15: `tools/` holds only
  `study_freshness_check.py`), so per in-tree precedent this embedded STUDY note plus the brief
  CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

The brief records 5 rows landed git at 2026-12-15T00:01:17Z-00:01:26Z on seats git4, git8, git11,
git19, git31 (proofs PASS), emptying those seats and triggering this fill5 cycle464 refill.
**What were those 5 rows' claimed->LANDED cycles - what is the distribution, not one mean - and
which clock classifies a wave-47 row's cycle without being re-read from scratch at every wave,
given that claim instants, subject row ids and per-row commit instants are not in this clone?**

Claim-to-LANDED must not be conflated with filed-to-LANDED or with the landing-pass window: hub
claim instants are NIC here, so even where filed stamps exist filed->commit is only an upper bound
on claim->commit (the wave-35 discipline, `studies/git5-claimed-to-land-cycle-time-wave35-1214.md:21`,
2026-12-14). For wave-47 no filed stamp is decodable for any subject row, so not even that bound
exists; the study must say so rather than borrow wave-35's constants.

## Method

Row sets and time fields (all times UTC; bands fixed before results, 2026-12-15):

- **Wave-47 cohort (primary, n=5 rows / 5 seats, tier B):** the 5 landings the brief lists at hub
  2026-12-15T00:01:17Z-00:01:26Z, seats git4, git8, git11, git19, git31, proofs PASS. One row per
  seat. Per-row hub times and subject row ids are not in the brief, so per-row decode and per-row
  hub ordering are unavailable.
- **Probe state at filing (tier B, brief):** claimed22 / todo25 / blocked15; doubles (git1,2,3,9,10,
  13,14,16,21,24,27,34,40,42); zero-open git4,8,11,19,31; blocked15 rows / 14 seats cited (git1,2,9,
  10,13,14,16,19,21,24,27,34,40,42 HELP originals - cite, do not edit). Note the brief lists git19
  both as a zero-open cohort seat and in the blocked-seat list; the clone cannot resolve that
  overlap (no board export), so both are quoted as brief-stated and no per-seat state is inferred.
- **Scoped landed (tier B, brief):** >=1897 (5 new since 2026-12-14T23:48:41Z, quoted as briefed).
- **Per-row commit times (tier M/C):** NIC. `git log --all` (3,045 commits) over the window returns
  0; `git fsck --unreachable` returns nothing. Nearest: 2026-12-14T23:59:20Z `f8e693e` before,
  2026-12-15T00:05:57Z `4abee43` after (397 s quiet span).
- **Seat-context set (tier C, context only):** each wave-47 seat's last in-clone commit before the
  window start, matched on the seat name in the commit subject - context only, never a claim or
  filing point for the subject rows.
- **Comparison cohorts (quoted, never pooled):** wave-35 (n=3, filed->commit 39.9/125.4/485.6 min,
  median 125.4, `studies/git5-claimed-to-land-cycle-time-wave35-1214.md`, 2026-12-14); wave-43
  (n=15 seats briefed, NO DATA in-clone, `studies/git11-claimed-to-land-cycle-time-wave43-1214.md`,
  2026-12-14); wave-46b (n=11, 25.0 s hub window, per-row NIC,
  `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md`, 2026-12-14). Wave-47 contributes
  nothing to them because its per-row clocks are NIC.
- **Freeze point (tier C):** HEAD `67b8b52` at 2026-12-15T00:08:21Z (`2026-12-14T19:08:21-05:00`,
  a Feed commit), after the window.

Time fields (never conflated, all UTC):

- **Tier B (brief/hub relayed):** aggregate hub window 2026-12-15T00:01:17Z-00:01:26Z (9.0 s span),
  n=5, proofs PASS; probe counts; scoped landed >=1897. Quoted, never recomputed.
- **Tier D (decoded):** row-id filing time, chars 3-14 (`rid[2:14]`) as YYMMDDHHMMSS UTC. Subject
  row ids are not in the brief or clone, so no subject filed time is decodable. This row
  `t_2612150007351f4250` decodes to 2026-12-15T00:07:35Z - 369 s after the window end, a
  post-wave-47 refill, excluded from the n=5 cohort.
- **Tier NIC:** per-row hub LANDED seconds, per-row commit instants (0 in window), per-row claimed
  instants (`burst/supervisor.py:102-106` drops event `at`), subject filed stamps, true
  READY->LANDED. Not imputed anywhere.

Bands, fixed before results (2026-12-15): landing batch = the 9.0 s hub window, judged against the
120 s maximal-run cluster break owned by `studies/lander-wave-batching-1210.md` (2026-12-11);
filing-age bands (<1 h / 1-4 h / >4 h before the wave, the wave-35 banding shape) are defined but
apply to zero wave-47 rows because filed stamps are NIC - a band with no assignable row is reported
as such, never filled by borrowing; probe bands are the brief's claimed/todo/blocked counts.

Derived fields (computed only where inputs exist): window rate = n / span; seconds per row =
span / n (window arithmetic, not a per-row gap). Median/p25/p75/min/max of claimed->landed,
filed->commit and inter-landing gaps are NIC for wave-47 (0 of 5 rows computable).

## Results

### Wave-47 landing pass (tier B; n=5 rows / 5 seats)

| # | Quantity | Value | Basis |
|---|---|---|---|
| 1 | Rows landed | 5 | brief of row `t_2612150007351f4250` (2026-12-15) |
| 2 | Seats | git4, git8, git11, git19, git31 | brief (2026-12-15) |
| 3 | Hub window | 2026-12-15T00:01:17Z-00:01:26Z | brief (2026-12-15) |
| 4 | Window span | 9.0 s | derived (window edges) |
| 5 | Window rate | 0.556 rows/s | derived (5 / 9.0) |
| 6 | Window seconds per row | 1.8 s | derived (9.0 / 5; window arithmetic, not a gap) |
| 7 | Proofs | PASS | brief (2026-12-15) |
| 8 | Scoped landed | >=1897 | brief (2026-12-15) |
| 9 | New since 2026-12-14T23:48:41Z | 5 | brief (2026-12-15) |

### Probe state at filing (tier B, brief 2026-12-15)

| claimed | todo | blocked | total | blocked rate | claimed rate |
|---:|---:|---:|---:|---:|---:|
| 22 | 25 | 15 | 62 | 24.2% | 35.5% |

Zero-open seats: git4, git8, git11, git19, git31 (5 of 5 cohort seats, 100%). Blocked15 rows /
14 seats cited as briefed (git1,2,9,10,13,14,16,19,21,24,27,34,40,42); doubles cited as briefed
(git1,2,3,9,10,13,14,16,21,24,27,34,40,42). Neither list is edited or re-derived here.

### Claimed->landed cycle: not measurable in this clone (n=0 computable of 5)

| Clock | Available? | Consequence for wave-47 |
|---|---|---|
| Claim instant | NIC (`burst/supervisor.py:102-106`, read 2026-12-15) | claimed_at hub-side; `notes_of` drops `at` |
| Filed stamp | NIC | subject row ids not in brief or clone |
| Landed commit | NIC (0 in window, measured 2026-12-15) | each commit unlocated; hub window only |
| Hub LANDED window | tier B (2026-12-15) | 00:01:17-00:01:26Z, 9.0 s, cohort-level only |

No per-row claimed->landed cycle, and no median/p25/p75/min/max of any per-row cycle, is reported
for wave-47: all three clocks are NIC, so any such number would be fabricated (done without the
check's own output). The computable-row rate is 0/5 = 0%. The only cycle-level bound on the record
is the landing batch itself: all 5 commits lie inside the 9.0 s hub union window (tier B), so
commit->LANDED per row is bounded by that 9.0 s union and cannot be pointed. Filing-age band
membership: 0 of 5 assignable (filed NIC) - the bands are defined above and left empty honestly,
whereas wave-35 could assign all 3 of its rows (39.9 / 125.4 / 485.6 min,
`studies/git5-claimed-to-land-cycle-time-wave35-1214.md:53-55`, 2026-12-14) because its commits and
row ids were in-clone.

### Git clock around the wave-47 window (tier C, measured 2026-12-15; all refs)

| Window | Nearest commit before | Nearest commit after | Quiet span |
|---|---|---|---:|
| 2026-12-15T00:01:17Z-00:01:26Z | 2026-12-14T23:59:20Z `f8e693e` (git32 wave-46 study), 117 s before start | 2026-12-15T00:05:57Z `4abee43` (kit for 0 slug(s)), 271 s after end | 397 s |

No commit dated inside the window is reachable in this clone (3,045 commits searched;
`git fsck --unreachable` empty, measured 2026-12-15). The hub clock reports 5 landings the git
clock does not carry here, so committer order cannot proxy landed order for this batch. Freeze
point: HEAD `67b8b52` at 2026-12-15T00:08:21Z.

### Seat context: last in-clone commit before the window (tier C; context only)

| Seat | Last in-clone commit | Time (UTC) | Gap to window start 00:01:17Z |
|---|---|---|---:|
| git31 | `7ba9043` verdict-cluster-timing-wave46b | 2026-12-14T23:58:54Z | 143 s |
| git4 | `965de41` fix-to-landed-wave43 | 2026-12-14T23:58:51Z | 146 s |
| git8 | `a52699a` SL-PLAN round 54 (areas C D) | 2026-12-14T23:58:47Z | 150 s |
| git11 | `4da38c0` claimed-to-land-cycle-time-wave43 | 2026-12-14T23:58:42Z | 155 s |
| git19 | `f1bca8c` blocked-seat-recovery-wave32 | 2026-12-14T23:58:39Z | 158 s |

Context only: these are each seat's previous landed study/plan commit, not the wave-47 subject
rows. Their 143-158 s gaps to the window start sit inside the 397 s quiet span and say nothing
about subject claim times.

## Findings

F1. **Wave-47 is one 9.0 s hub burst of n=5, with per-row structure NIC.** Five landings in a
9.0 s window (00:01:17-00:01:26Z, tier B) is below the 120 s cluster break
(`studies/lander-wave-batching-1210.md`, 2026-12-11), so at the cluster rule wave-47 infers as a
single cluster of n=5 spanning 9.0 s - an inference from the aggregate window, not a per-row
measurement. Median gap, max gap and per-row cycles are NIC (0/5 computable).

F2. **Hub and git clocks diverge completely at wave-47.** The brief's hub window falls inside a
397 s quiet span on the git clock (nearest commits 23:59:20Z before, 00:05:57Z after; 0 of 3,045
commits in-window, measured 2026-12-15). Same divergence class as wave-46b (11 rows, 25.0 s hub
window, git clock quiet, `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md`, 2026-12-14) -
wave-47 is smaller (n=5 vs n=11) and tighter (9.0 s vs 25.0 s) but equally unreadable per-row here.

F3. **No wave-47 filing-age band can be assigned, so wave-35's deciding constants cannot be
tested on this cohort.** Wave-35 separated 39.9 / 125.4 / 485.6 min by filing age with empty gaps
of 85.5 and 360.2 min (`studies/git5-claimed-to-land-cycle-time-wave35-1214.md:69`, 2026-12-14).
Wave-47 has no decodable filed stamp for any subject row, so those constants are neither confirmed
nor refuted by wave-47 - carrying them over as wave-47 facts would fabricate the test.

F4. **n=5 limits even a future per-row read.** With per-row times, 5 rows yield 4 gaps; one gap
moves any median by 25%. The cluster conclusion (one burst, span 9.0 s < 120 s) is firm from the
aggregate window; anything finer needs the exported clocks, not a bigger claim.

F5. **This row is a post-wave-47 refill, not a cohort member.** Row `t_2612150007351f4250` decodes
to 2026-12-15T00:07:35Z (tier D), 369 s after the window end and 98 s after the nearest
post-window commit (00:05:57Z). It files after the seats were emptied, consistent with the fill
that created it; excluded from n=5.

## Ranked recipe: claimed->land cycle rule for wave-47-class batches (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Quote n + hub span only and label every per-row cycle NIC; re-measure only when per-row clocks exist in-clone.** The deciding numbers: 5 landings in 9.0 s (00:01:17-00:01:26Z, tier B, 2026-12-15), 0/5 rows computable, git clock quiet 397 s across the window (23:59:20Z->00:05:57Z, 0 of 3,045 commits in-window). | 9.0 s < 120 s cluster break; 0% computable; 397 s quiet span. |
| 2 | **Never split a sub-120 s hub window into sub-batches or infer per-row landing order without per-row seconds.** A 9.0 s window fits any permutation of 5 rows; the >5 s/>30 s/>120 s cuts cannot be applied with no per-row times. | 5 rows, 4 gaps unmeasurable; window-rate 0.556 rows/s is window arithmetic, not a gap statistic. |
| 3 | **Export the hub clocks (`notes_of` preserving event `at`, per-row LANDED seconds, subject row ids) so the next wave prices claim->landed directly instead of bounding it by filing.** Existing debt: `burst/supervisor.py:102-106` (read 2026-12-15) drops `at`; `NAP_S=60` at `burst/supervisor.py:33` bounds idle claim lag, not the missing stamps. | Wave-35 got a filed->commit read only because commits + row ids were in-clone (2026-12-14); wave-46b and wave-47 got neither. |
| 4 (REJECTED) | **Publish a wave-47 median/p25/max claimed->landed cycle.** Refuted: claim, filed and commit clocks are all NIC; 0/5 computable - any median would be invented. | 0 of 5 rows have any per-row clock (measured 2026-12-15). |
| 5 (REJECTED) | **Carry wave-35's filing-age constants (39.9/125.4/485.6 min, gaps 85.5/360.2 min) onto wave-47 as its classification.** Refuted: no wave-47 filed stamp exists to test them; wave-35 itself warns its constants are per-cohort (2026-12-14). | 0 of 5 rows assignable to a filing-age band. |

Winner: rule 1. It is the only rule matching wave-47's evidence (one 9.0 s tier-B burst, n=5) and
its absence (0% per-row computable). Rules 2-3 are its reporting and instrumentation companions.

Measurable check for the winner's follow-up: when wave-47 commit objects land in-clone or hub
per-row seconds are exported, recompute filed->commit per row, assign the filing-age bands defined
above, and re-check the single-cluster conclusion (1 cluster, span <=9.0 s) and any median against
a fresh measurement. Until then, quote n + span only and never a cycle statistic.

## Limits / unscanned scope

- **Per-row hub LANDED seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only
  `{by, note}` and drops the event `at` (read 2026-12-15); no board export is in this clone (the
  board DB is gitignored: `.gitignore:8` `.superleader/`, read 2026-12-15). Per-row hub order,
  gaps and spans are unscanned.
- **Wave-47 commit times are NIC.** No commit dated 2026-12-15T00:01:17Z-00:01:26Z exists among
  3,045 commits in `git log --all`, and `git fsck --unreachable` is empty (measured 2026-12-15).
  Committer order cannot proxy landed order here.
- **Subject filed stamps are NIC.** Subject row ids are not in the brief or clone; tier-D filed
  times are not computable for the 5 subject rows. Only this refill row's stamp (00:07:35Z) is
  decodable, and it is not a cohort member.
- **True claimed->landed is NIC.** Claim instants are hub-side; filed->commit (wave-35's upper
  bound) is unavailable here because both ends are NIC for subject rows.
- **Brief-state overlaps unresolved in-clone.** git19 appears both in the zero-open cohort list
  and the blocked-seat list as briefed (2026-12-15); quoted as stated, no per-seat state inferred.
- **n=5, single wave, single date (2026-12-15).** Any future per-row median would rest on 4 gaps;
  the cluster conclusion rests on the aggregate window only.
- **Window arithmetic only.** 0.556 rows/s and 1.8 s/row are window-level divisions of
  the tier-B span; they are not per-row gaps, cycles or rates of work.
- **External lander unscanned.** The burst lander/queue implementation behind the hub window is
  not in this repo; citations describe the in-repo clocks only.
- **Sibling facets cited, not duplicated.** git4 (FIX->LANDED), git8 (double-landing), git19
  (blocked-seat recovery) and git31 (verdict-cluster) own those reads for this fill; this file
  measures only the claimed->land cycle facet.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit
  was restored before the first edit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-15;
method sources within 2 years. Proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150007351f4250` (SL-GOAL fill5 cycle464, allocation git11 claimed-to-land-cycle-time-wave47): 5 landings git at 2026-12-15T00:01:17Z-00:01:26Z, seats git4,8,11,19,31, proofs PASS; probe claimed22/todo25/blocked15; scoped landed >=1897 (5 new since 2026-12-14T23:48:41Z) | 2026-12-15 | tool (board relay) | Cohort definition, hub window, probe, scoped count |
| S2 | `git log --all --date=iso-strict` (3,045 commits) + `git fsck --unreachable` (empty), measured 2026-12-15: 0 commits dated 00:01:17-00:01:26Z; nearest 2026-12-14T23:59:20Z `f8e693e` before, 2026-12-15T00:05:57Z `4abee43` after (397 s quiet span) | 2026-12-15 | tool (git) | Git clock quiet across wave-47 window; per-row commits NIC |
| S3 | HEAD `67b8b52` at 2026-12-15T00:08:21Z (Feed commit), measured 2026-12-15 | 2026-12-15 | tool (git) | Freeze point after the wave-47 window |
| S4 | `burst/supervisor.py:33` (`NAP_S=60`) and `:102-106` (`notes_of` returns `{by, note}`, drops event `at`), read 2026-12-15; `.gitignore:8` (`.superleader/` never committed), read 2026-12-15 | 2026-12-15 | tool (code) | NIC marking of claim/hub seconds; no board DB in clone |
| S5 | `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md` (wave-46b predecessor on this facet: n=11, 25.0 s hub window, per-row cycles NIC, git clock quiet; read via commit 8d02a13, 2026-12-14) | 2026-12-14 | method | Censored-cohort form; same-facet comparator |
| S6 | `studies/git31-verdict-cluster-timing-wave46b-1214.md` (wave-46b hub window 23:31:55-23:32:20Z, git clock quiet ~231 s, per-row NIC) | 2026-12-14 | method | Hub/git divergence pattern; cluster discipline |
| S7 | `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (wave-35 measurable cohort: filed->commit 39.9/125.4/485.6 min, median 125.4, filing-age bands, commit->LANDED bracket 129-137 s) | 2026-12-14 | method | Measurable-cohort contrast; banding shape |
| S8 | `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (this seat's wave-43 NO DATA study: briefed cohort absent in-clone, honest unscanned scope) | 2026-12-14 | method | Same-seat NO DATA precedent |
| S9 | `tools/study_freshness_check.py` (dated-source age classes; `tools/` holds only this file, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline; FIRST-GO substitute check |

In-threshold tally: 9 dated source rows (S1-S4, S9 at 2026-12-15; S5-S8 at 2026-12-14), all within
the 60-day tool/data class and 2-year method class at reference date 2026-12-15. Proven math flagged
and excluded from the count: 9.0 s span, 5/9.0 = 0.556 rows/s, 9.0/5 = 1.8 s window-per-row,
117 s / 271 s / 397 s window-edge and quiet-span distances, 369 s and 98 s refill-row distances,
143-158 s seat-context gaps, 15/62 = 24.2% and 22/62 = 35.5% probe rates, 0/5 = 0% computable.

## CHECK

Brief CHECK: `test -f studies/git11-claimed-to-land-cycle-time-wave47-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-claimed-to-land-cycle-time-wave47-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git11-claimed-to-land-cycle-time-wave47-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git11-claimed-to-land-cycle-time-wave47-1214.md`
added (the pre-existing harness `opencode.json` edit was restored before the first edit and is
never staged).

## FILES

studies/git11-claimed-to-land-cycle-time-wave47-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
