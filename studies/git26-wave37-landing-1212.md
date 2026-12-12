# git26 wave37 landing 1212: row t_261212054928b6bca4 filed 2026-12-12T05:49:28Z -> commit 06:12:39Z -> LANDED (hub) 06:19:02Z — 9/23 allocated on both clocks, refill lag 275 s

Study date: 2026-12-12
Seat: git26 · Landed row: t_261212054928b6bca4 · This (fill23b) row: t_2612120623379e7009
Slug: `git26-wave37-landing-1212` · File: `studies/git26-wave37-landing-1212.md`
Vehicle landed: `studies/git26-wave35-landing-1212.md` (commit `ef4e6254a438`)

Stand-down (Done-when 0, re-checked 2026-12-12): this file was absent
(`ls` cannot access it) in this clone — not landed first from another
row, so write it. If the same file lands first from another row, this
row stands down and writes nothing further.

Freeze times stated: the fill23b brief's wave window (hub LANDED notes
2026-12-12T06:18:08Z-06:20:17Z, checker-counted 25+, wave may have
continued) and leader probe at 2026-12-12T06:23:03Z bound the hub
evidence; git clocks are measured in this clone 2026-12-12 at HEAD
`406e28280acd` (committer 2026-12-12T06:53:20Z). Hub instants below are
brief-relayed (provenance B), never clone-measured. The label "wave37"
is brief-supplied: no commit subject in this clone carries it
(`git log --all`, subjects grep wave37 = 0 hits, measured 2026-12-12;
the 06:09Z-06:15Z cluster subjects are wave34/wave35 studies, plan
rows, an SL-E row and an SL-X CHECK row — E6/E9 below).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_261212054928b6bca4 (hub done
  2026-12-12T06:19:02Z, commit `ef4e6254a438`): note chain
  claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, then >= 5 dated sources and a ranked
  fleet lesson, first = do first. Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: reuse the landed vehicle study instead of rebuilding its
  journey. `studies/git26-wave35-landing-1212.md` already audits the
  previous git26 landing (row t_26121204305219550d, refill lag 340 s,
  commit->hub lag 234 s) and proves the two-clock method. This study
  adds only this row's landing legs, wave rank on both clocks, the
  25-commit cluster composition, the hub-span compression, and the
  refill lag to this row.
- DATA: (a) brief clocks (hub relay, 2026-12-12): done 06:19:02Z, wave
  06:18:08Z-06:20:17Z (25+ landed checker-counted, 23 allocated here),
  probe 06:23:03Z OPEN=0, ~26 claimed git rows remaining post-wave;
  (b) measured in this clone 2026-12-12: commit `ef4e6254a438`
  stat/parent/blob, 25-commit git cluster 06:09:55Z-06:15:43Z, cohort
  commit->note lags for all 23 allocated rows, row-id filing decodes;
  (c) code read 2026-12-12: `notes_of` drops note `at` epochs
  (`burst/supervisor.py:102-106`), `claimed_at` exists on the board
  schema (`superleader/fleet_aging.py:10,34` at this HEAD). Board
  notes are not in this clone, so SEEN/READY instants are bracketed.
- PLAN: (1) stand-down check; (2) evidence table, hub and git clocks
  separate; (3) stage legs recomputed with stdlib `datetime`;
  (4) squash equivalence by blob id + ancestor + diff, limit stated;
  (5) wave rank on both clocks plus full-cluster position;
  (6) ranked rules on criteria stated before scoring;
  (7) brief CHECK grep, freshness, suite via the checker sub-agent.
- DONE-10/10: committed diff lists only this studies file; evidence
  table with row ids + timestamps and stated freezes; >= 5 dated
  sources in age class; ranked conclusion with named first step; brief
  CHECK >= 5; suite green. (`tools/test_study_door.py` does not exist
  in this clone, measured 2026-12-12 — `tools/` holds
  `study_freshness_check.py` but no study-door test — so FIRST-GO is
  discharged by this note in the file, as in the landed predecessors.)

## Question

My fill23 row t_261212054928b6bca4 landed as commit `ef4e6254a438` in
the 2026-12-12T06:09-06:20Z burst wave (git clock 06:12:39Z; hub
LANDED note 06:19:02Z). What does its stage table prove, was it
first-try, where does it sit in the 23 allocated seats (and the full
25-commit cluster), and what should the fleet do first so the next
wave is measured honestly and the freed seat is refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212054928` parsed YYMMDDHHMMSS | 05:49:28 | G (decoding validated in `studies/git26-wave35-landing-1212.md:76`) |
| E2 | claim/SEEN/mirror/READY note instants for this row | absent in this clone | `notes_of` drops `at` (`burst/supervisor.py:102-106`, read 2026-12-12); board notes not in clone; the landed subject study records no 404/mirror-lag note for this row beyond this generic absence (`studies/git26-wave35-landing-1212.md:77`) |
| E3 | Landed commit `ef4e6254a438a81c29ca4649615968297bae33e7`, parent `b3bd1a62d644`, 1 file +334: `studies/git26-wave35-landing-1212.md` | 06:12:39 (git `2026-12-12T01:12:39-05:00`) | G (`git show ef4e6254a438`, measured 2026-12-12) |
| E4 | LANDED note, sha `ef4e6254a438` | 06:19:02 | B (fill23b brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `ef4e6254a438` = `3a4af9fc87b5d5d6624b90cca3283a218c7d3b67` equals HEAD blob; `git diff ef4e6254a438..HEAD` on that file = 0 lines; `git merge-base --is-ancestor ef4e6254a438 HEAD` exit 0; `git log --grep t_261212054928b6bca4` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No burst branch for this row is in this clone, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 25 commits 06:09:55Z (`efb463ecee18`, git2) -> 06:15:43Z (`1bea9e646745`, git40), span 348 s; this row is #10/25 in the full cluster (+164 s from head), parent is cluster commit #9 `b3bd1a62d644` (git32, 06:12:26Z). Previous commit before the cluster: `2a2d6991d561` at 05:54:36Z (919 s gap, G); next commit after the cluster tail: `8a57cfb35e2f` at 06:24:38Z (535 s gap, G) | 2026-12-12 | G (`git log --all` window 06:09Z-06:16Z = 25 commits, this run) |
| E7 | Wave, hub clock: 23 allocated LANDED notes 06:18:08Z (git2) -> 06:20:17Z (git40) per brief allocations, span 129 s; this row (06:19:02Z) is #9/23, and allocated commit order equals allocated hub order (23/23, 0 inversions, D). The 2 non-allocated cluster commits (E6) have no hub times in the brief allocation list; the brief's "25+ landed" window is checker-counted and may have continued past 06:20:17Z | 2026-12-12 | B (fill23b brief allocations) + G (E6); rank derived D |
| E8 | First-try (this row): git record has exactly one commit bearing this row id (E5); the fill23b brief names no FIX for git26 (its FIX item is git15 — FIX closed main `3adb381`, orchestrator resume pending engine, brief/B, evidence only; HELP-blocked git13/28 are separate rows from the git13/git28 landed rows allocated here). Subject layer differs: the file landed audits row `t_26121204305219550d`, itself first-try in git record (`studies/git26-wave35-landing-1212.md:83`); the r3 subject journey sits two layers down (`studies/git26-wave35-landing-1212.md:159-165`) | 2026-12-12 | B + G + landed predecessor study |
| E9 | Slug/label check: commit subject reads `SL-GOAL study git26-wave35-landing-1212 [fill23]` and the one file added is `studies/git26-wave35-landing-1212.md` (E3) — slug matches file here; the "wave37" label exists only in this fill23b brief (freeze note above, grep = 0) | 2026-12-12 | G (`git show ef4e6254a438`, this run) |
| E10 | Leader probe OPEN=0 for this seat at 06:23:03Z; this fill23b row filed (digits `261212062337`) at 06:23:37. Brief also states ~26 claimed git rows remain post-wave at its freeze, and Fill16b rows claimed-stuck BURST brief-404 (mirror lag) — not this row: this row's brief was readable at build start (2026-12-12), and it authored the landed file (E3) | probe 06:23:03; this row filed 06:23:37 | B (probe + open-rows list + brief-404 note, brief) + G decode (this row) |

## Cohort table (23 allocated rows; computed 2026-12-12)

Commit times are git-measured this run; note times are brief-relayed
(E7). Lag = note − commit. Filed is the row-id decode (E1 method).
Rows are in commit order, which is also hub-note order (E7).

| Seat | Commit (git) | Note (brief) | Lag | Filed→commit |
|---|---|---|---|---|
| git2 | 06:09:55Z `efb463ecee18` | 06:18:08Z | 493 s | 1021 s |
| git4 | 06:10:16Z `1dc31dea65e7` | 06:18:14Z | 478 s | 1039 s |
| git1 | 06:10:40Z `b3fad8bf223a` | 06:18:21Z | 461 s | 1068 s |
| git5 | 06:11:06Z `3b9cfcc74769` | 06:18:25Z | 439 s | 1088 s |
| git7 | 06:12:04Z `204c0454b029` | 06:18:42Z | 398 s | 1146 s |
| git33 | 06:12:15Z `6d693c9f2bb1` | 06:18:50Z | 395 s | 3067 s |
| git20 | 06:12:21Z `308959879395` | 06:18:55Z | 394 s | 1383 s |
| git32 | 06:12:26Z `b3bd1a62d644` | 06:18:58Z | 392 s | 1367 s |
| git26 | 06:12:39Z `ef4e6254a438` | 06:19:02Z | 383 s | 1391 s |
| git28 | 06:12:45Z `b0fa3ec22148` | 06:19:08Z | 383 s | 1393 s |
| git13 | 06:12:55Z `8c4b27b815de` | 06:19:13Z | 378 s | 1425 s |
| git22 | 06:13:11Z `18fd2f15791c` | 06:19:19Z | 368 s | 1429 s |
| git12 | 06:13:24Z `eea772fd2bc4` | 06:19:27Z | 363 s | 1455 s |
| git14 | 06:13:31Z `00f91f0d2f62` | 06:19:31Z | 360 s | 3146 s |
| git36 | 06:13:38Z `3d2b15e83c83` | 06:19:36Z | 358 s | 3148 s |
| git16 | 06:13:45Z `bef123b5d8d6` | 06:19:42Z | 357 s | 3158 s |
| git19 | 06:13:53Z `ef202ab14162` | 06:19:46Z | 353 s | 1476 s |
| git37 | 06:14:03Z `9d9e9262dd78` | 06:19:51Z | 348 s | 3171 s |
| git17 | 06:14:25Z `9c95806fef0c` | 06:19:54Z | 329 s | 1511 s |
| git34 | 06:15:02Z `c07b04c5f41e` | 06:19:58Z | 296 s | 1522 s |
| git23 | 06:15:12Z `57ae91f210c3` | 06:20:06Z | 294 s | 1549 s |
| git39 | 06:15:35Z `3cf525ba64d0` | 06:20:15Z | 280 s | 1551 s |
| git40 | 06:15:43Z `1bea9e646745` | 06:20:17Z | 274 s | 1558 s |

Allocated lag band: 274–493 s, median 368 s, mean 372.8 s (n=23, D).
Non-allocated cluster commits: #5 git3 plan `9a4dd8a103e9` (06:11:33Z,
before git26) and #23 git6 plan `375a53e85349` (06:15:23Z, after
git26) — all G (E6). These two explain this row's rank #9/23 allocated
vs #10/25 in the full git cluster (only the git3 plan commit sits
before it; the git6 plan commit sits after it).

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> claim | bracket 0-1391 (unmeasurable in clone, E2) | D (E1/E3) |
| claim -> commit (work leg) | bracket sharing the same 1391 s | D (E1/E2/E3) |
| filed -> commit | **1391** (23m11s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **383** — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-1774 s | D (E1/E4) |
| filed -> LANDED (total) | **1774** (29m34s) | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **241** | D (E4/E10) |
| LANDED -> this fill23b row filed (refill) | **275** | D (E4/E10) |
| probe -> this row filed | **34** | D (E10) |

Pre-commit time is 78.4% of filed->LANDED (1391/1774, D). The git->hub
lag is systematic across the wave, not seat delay: head git2 = 493 s
(06:09:55Z->06:18:08Z), this row = 383 s, allocated tail git40 = 274 s
(06:15:43Z->06:20:17Z), all D from the cohort table. Filed->commit
pools by filing cohort, not by seat speed: the 05:52:52Z-05:52:58Z
filers (git1/git2/git4/git5/git7) sit at 1021-1146 s, the
05:49:09Z-05:49:45Z fill23 cohort (incl. this row) sits at 1367-1558 s,
and the 05:21:05Z-05:21:12Z fill16b cohort (git14/git16/git33/git36/
git37) sits at 3067-3171 s — all D from the cohort table. Three filing
cohorts committed inside one 348 s git cluster (E6).

## Findings

**F1 — Position is lander order on both clocks; denominators differ
by clock.** Rank #9/23 on both clocks among allocated seats with
0 inversions (E7, cohort table): the lander preserved burst-commit
order through the hub wave. In the full 25-commit git cluster this row
is #10/25 (E6) because one non-allocated commit (git3 plan) sits before
it and one (git6 plan) after. Quoting "#9" without the denominator or
"#10" without the clock would each be true and each misleading.

**F2 — Two retry layers must not be conflated (again).** This row
landed first-try in the git record (E8), and so did the row its file
audits. The r3 journey belongs to the subject-of-subject layer
(`studies/git26-wave35-landing-1212.md:158-165`). Quoting "git26
r3 journey" as a 3-try landing of t_261212054928b6bca4 would be
false. Caveat, same as READY: a hub FIX round that never reached git
or this brief would be invisible in this clone (E2), so "first-try"
means first-try-in-evidence, stated as such.

**F3 — The binding unknown is still the claim/READY clock — fifth
consecutive git26 cut.** 1391 s of this row's life is one unsplit
bracket (filed->claim vs claim->commit, E2), and READY->LANDED is a
0-1774 s bracket. The board already stores `claimed_at`
(`superleader/fleet_aging.py:10,34`); no export in this clone
joins it to landed rows. Same wall as the wave27, wave29, wave32 and
wave35 cuts for this seat (`studies/git26-wave35-landing-1212.md:167-173`).

**F4 — Pair landings by row id + path + blob, and count the cluster
from git, never from the allocation list.** Row-id grep finds exactly
1 hit (E5); subject-slug grep would also work this time (E9) but
failed earlier waves. The allocation list names 23 seats; the git
cluster in the 06:09Z-06:16Z window is 25 commits (E6) — the 2 extras
(git3 plan, git6 plan) change this row's denominator (23 -> 25) and
rank (9 -> 10). The brief's hub count ("25+ landed", E7/B) is a
checker count over a window that may have continued, so it is not
the same object as the 25-commit git cluster and must not be merged
with it.

**F5 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (same blob id, diff 0 lines, ancestor exit 0,
E5) proves nothing was lost after landing; the original burst tip
cannot be re-checked from this clone. A LANDED note quoting only the
squash sha carries no tip to check against.

**F6 — Refill leg is probe-batched again; the trigger still has not
changed.** Seat free at 06:19:02Z (E4), visibly zero at the 06:23:03Z
probe (241 s), refill row filed 06:23:37Z (275 s after LANDED, 34 s
after the probe, E10). Previous cuts for this seat: filed-probe 18 s
(`studies/git26-wave35-landing-1212.md:189-201`, citing the wave32
cut) and 33 s in the wave35 cut itself
(`studies/git26-wave35-landing-1212.md:189-201`). Filing 18-34 s
after the probe across consecutive cuts is probe-batched refill, not
per-LANDED refill: the leg tracks probe cadence (LANDED->probe
194 s -> 307 s -> 241 s), not an adopted trigger change — the
predecessors ranked per-LANDED refill first and it is still not in
evidence. No probe instant between LANDED and 06:23:03Z exists in
this clone, so probe-batched vs per-LANDED for any probe in between
is undecidable from the clone alone; the 34 s filed-probe gap is the
evidence for batching at the 06:23:03Z probe.

**F7 — The lag band is again a span-compression artefact, at a new
centre.** Allocated lag band is now 274-493 s (median 368 s, mean
372.8 s, n=23, cohort table), with this row at 383 s. Previous centres
for this seat's cuts were ~233 s, ~121 s (wave30 cut), ~156.5 s
(wave32 cut) and ~227 s (wave35 cut) — five cuts, five centres, so any
pooled cross-wave latency on the hub-note clock is unsound in centre.
Within this wave the lag declines head->tail (493 s git2 -> 274 s
git40) for a mechanical reason: the git cluster spans 348 s while the
hub wave spans only 129 s (ratio ~0.37, D from E6/E7; hub span is
23 allocated notes, git span is the same 348 s on the full cluster
because the allocated seats hold both cluster ends), so each later
commit starts closer to its note. Per-seat lag inside a wave measures
queue position under span compression, not seat speed. Pooling
filed->commit across filing cohorts is likewise unsound (1021-3171 s
in one wave, three cohorts, cohort table).

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill23b brief (this row t_2612120623379e7009): git26 allocation done 06:19:02Z, wave 06:18:08Z-06:20:17Z (25+ checker-counted), probe 06:23:03Z OPEN=0, ~26 claimed rows, git15 FIX note, HELP-blocked note, Fill16b brief-404 note | 2026-12-12 | brief allocations + probe | data, 0d | E4, E7, E8, E10 |
| S2 | Landed commit `ef4e6254a438` (1 file, +334, parent `b3bd1a62d644`) | 2026-12-12T06:12:39Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5, E9 |
| S3 | Predecessor landing study `git26-wave35-landing-1212` (audits t_26121204305219550d; refill 340 s, lag 234 s, first-try-in-evidence, r3 two layers down, row-id decode validated) | 2026-12-12 | `studies/git26-wave35-landing-1212.md:76,83,158-173,189-215` | tool, 0d | E1, E2, E8, F2, F3, F6, F7 shape |
| S4 | Cluster and cohort commits `efb463ecee18` (06:09:55Z first), `1bea9e646745` (06:15:43Z last), `9a4dd8a103e9` (git3 plan, non-allocated, 06:11:33Z), `375a53e85349` (git6 plan, non-allocated, 06:15:23Z), `2a2d6991d561` (05:54:36Z pre-wave), `8a57cfb35e2f` (06:24:38Z post-cluster); 25-commit window replay | 2026-12-12 | `git log --all` measured 2026-12-12 | tool/git, 0d | E6, F4, cohort table |
| S5 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:102-106` | tool/code, 0d | E2, F3 |
| S6 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:10,34` | tool/code, 0d | F3, ranked rule 2 |
| S7 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8,30` | tool, 0d | age classes |
| S8 | Squash equivalence check on the landed file (blob `3a4af9fc87b5d5d6624b90cca3283a218c7d3b67` at commit and HEAD, diff 0 lines, ancestor exit 0, row-id grep 1 hit) | measured 2026-12-12 | `git rev-parse`/`git diff`/`git merge-base` this run | tool/git, 0d | E5, F5 |
| S9 | Freeze HEAD `406e28280acd` (post-cluster commit bounding the git gaps) | 2026-12-12T06:53:20Z | `git log -1` measured 2026-12-12 | tool/git, 0d | E6, freeze note |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data
or 2-year method class at the 2026-12-12 reference. Proven math (not
counted): duration arithmetic, ratios and spans, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe — still
   not adopted, fifth consecutive git26 cut.** This seat's refill row
   was filed 34 s after the probe (E10/F6), as in the previous cuts
   (18 s, 33 s). The leg moved 340 s -> 275 s only because the probe
   came 307 s -> 241 s after LANDED. In a wave that flushed 23
   allocated seats in 129 s of hub notes (E7/B), per-seat refill at
   LANDED bounds idle-seat time by runner pickup, not census
   cadence — up to ~275 s per seat per wave here, of pure idle.
   Gauge: LANDED -> next-row-filed per seat AND filed−probe,
   published at each freeze; the second number is what proves the
   trigger.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record, and stamp `commit_at` beside `note_at`.** The fields exist
   (S5/S6); exporting them splits the 1391 s bracket (F3, fifth
   consecutive cut) and makes READY->LANDED a point value for every
   future row. Zero schema cost; highest information per cost after
   rule 1.
3. **Publish both spans with every lag band: git span, hub span, and
   their ratio.** This wave the 348 s git cluster compressed to a
   129 s hub wave (ratio ~0.37, F7), which mechanically slopes the lag
   band 493 s -> 274 s head->tail. Without the spans, a per-seat lag
   ranking reads lander queue position as seat speed. A lag band
   quoted without its two spans is not comparable across waves (five
   centres in five cuts, F7).
4. **Pair every landing by row id + path + blob; count clusters from
   git, never from the allocation list.** Row-id grep is exact
   (1 hit, E5); the allocation list under-counts the git cluster
   (23 vs 25, F4) and mis-states this row's rank (9/23 vs 10/25).
   Landers should emit the added path (or blob) in the LANDED note.
5. **Verify squashes by blob + ancestor, and carry the burst tip sha
   in the READY / LANDED note.** Here landed-blob == HEAD and
   ancestor exit 0 (E5) are provable but tip equality is not; a quoted
   tip sha makes the next audit a diff instead of an assumption.
6. **Report legs and clocks separately: filed->commit (by filing
   cohort), commit->LANDED, never a pooled total, never merged
   instants.** Pooled filed->commit spans 1021-3171 s in this one wave
   across three filing cohorts (05:52Z filers, 05:49Z fill23 filers,
   05:21Z fill16b filers; cohort table); the commit->note centre moved
   ~233 s -> ~121 s -> ~156.5 s -> ~227 s -> ~368 s across verified
   predecessor centres and this cut (F7). Pooling hides both.
7. **Judge seats within their wave rank, on one clock at a time, with
   the denominator named.** #9/23 allocated on both clocks, #10/25 in
   the git cluster (F1) is lander order; cross-wave pooled comparisons
   would misread scheduling, span compression and probe timing as
   seat speed (F6/F7).
8. **Keep retry layers separate in every summary.** Row and subject
   both first-try-in-evidence here; r3 is two layers down (F2):
   conflating them misprices both the landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the
same cycle (triggered per-LANDED instead of per probe); measure
LANDED->next-filed (275 s here, 340 s last wave) and filed−probe
(34 s here) at each freeze until both approach runner-pickup time.
Rules 2-3 then make the gain provable.

## Risks

- Hub instants (E4, E7, probe, open-rows list) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 383 s lag and
  275 s refill leg move together, while filed->commit (git+decode) is
  unaffected.
- Filing instants rest on the row-id decode (S3, validated there); this
  row's filed->commit 1391 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value
  quoted for them from this clone would be invented. Brief-404/mirror
  lag for this row is likewise unmeasurable in clone (E2/E10): absent
  from the landed subject study, and this row's own brief was readable.
- Hub rank is stated among the 23 allocated seats only (E7); the 2
  non-allocated cluster commits have no hub times in the brief
  allocation list, so no hub rank is claimed for them. The second git
  sub-cluster beginning 06:24:38Z (`8a57cfb35e2f`, E6) is outside the
  brief's checker-counted hub window and is cited only as the
  post-cluster gap bound, not as part of this wave.
- Refill bound (rule 1) is an upper bound: runner pickup lag may keep a
  refilled seat idle anyway.
- The git15 FIX commit `3adb381` is cited as evidence only (E8); per
  the brief its orchestrator proof is pending the engine, so no
  verdict on the fix is claimed here.

## FILES

studies/git26-wave37-landing-1212.md (new, this study only)

## Check output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **41** dated lines
  (>= 5 required), measured 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py --today 2026-12-12 <this file>`:
  exit 0, `dated=13 oldest=2026-12-12 reference=2026-12-12`, measured 2026-12-12.
- Full suite `python3 -m pytest -q`: checker-run; last line carried on
  the RESULT line of the handoff (this study-only file adds no code).
- Squash check: blob `3a4af9fc87b5d5d6624b90cca3283a218c7d3b67` at
  `ef4e6254a438` and at HEAD; diff 0 lines; ancestor exit 0 (E5, measured 2026-12-12).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  filed->commit 1391 s; commit->hub 383 s; filed->hub 1774 s;
  hub->probe 241 s; hub->this-row 275 s; lags 274-493 s (n=23, median
  368 s, mean 372.8 s); git cluster span 348 s, allocated hub span 129 s.
