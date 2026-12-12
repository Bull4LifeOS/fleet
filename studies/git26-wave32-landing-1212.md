# git26 wave32 landing 1212: row t_26121203405299e613 filed 2026-12-12T03:40:52Z -> commit 04:24:43Z -> LANDED (hub) 04:27:20Z — 12/22 allocated on both clocks, refill lag 212 s

Study date: 2026-12-12
Seat: git26 · Landed row: t_26121203405299e613 · This (fill22) row: t_26121204305219550d
Slug: `git26-wave32-landing-1212` · File: `studies/git26-wave32-landing-1212.md`
Vehicle landed: `studies/git26-wave29-landing-1212.md` (commit `cad1420e865e`)

Stand-down (Done-when 0, re-checked 2026-12-12): this file was absent
(`ls` cannot access it, `git ls-files` empty) in this clone — not landed
first from another row, so write it. If the same file lands first from
another row, this row stands down and writes nothing further.

Freeze times stated: the fill22 brief's wave window (hub LANDED notes
2026-12-12T04:26:47Z-04:27:41Z, 25 rows landed) and leader probe at
2026-12-12T04:30:34Z bound the hub evidence; git clocks are measured in
this clone 2026-12-12 at HEAD `f4ea304727ec` (committer
2026-12-12T04:53:05Z). Hub instants below are brief-relayed
(provenance B), never clone-measured. The label "wave32" is
brief-supplied: no commit subject in the 04:24Z cluster carries it
(measured 2026-12-12, git log below).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_26121203405299e613 (hub done
  2026-12-12T04:27:20Z, commit `cad1420e865e`): note chain
  claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, then >= 5 dated sources and a ranked
  fleet lesson, first = do first. Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: reuse the landed vehicle study instead of rebuilding its
  journey. `studies/git26-wave29-landing-1212.md` already audits the
  previous git26 landing and the landed wave before it;
  `studies/git29-wave30-landing-1212.md` proves the two-clock method
  on the next cut. This study adds only this row's landing legs, wave
  rank on both clocks, the 25-commit cluster composition, and the
  refill lag to this row.
- DATA: (a) brief clocks (hub relay, 2026-12-12): done 04:27:20Z, wave
  04:26:47Z-04:27:41Z (25 landed, 22 allocated here), probe 04:30:34Z
  OPEN=0, 11 READY rows awaiting verdicts; (b) measured in this clone
  2026-12-12: commit `cad1420e865e` stat/parent/blob, 25-commit git
  cluster 04:24:18Z-04:25:00Z, cohort commit->note lags for all 22
  allocated rows, row-id filing decodes; (c) code read 2026-12-12:
  `notes_of` drops note `at` epochs (`burst/supervisor.py:102-106`),
  `claimed_at` exists on the board schema
  (`superleader/fleet_aging.py:10-11,34-35` at this HEAD). Board notes
  are not in this clone, so SEEN/READY instants are bracketed.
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
  in this clone, measured 2026-12-12 — `tools/` holds only
  `study_freshness_check.py` — so FIRST-GO is discharged by this note
  in the file, as in the landed predecessors.)

## Question

My fill24b row t_26121203405299e613 landed as commit `cad1420e865e` in
the 2026-12-12T04:24-04:27Z burst wave (git clock 04:24:43Z; hub
LANDED note 04:27:20Z). What does its stage table prove, was it
first-try, where does it sit in the 22 allocated seats (and the full
25-commit cluster), and what should the fleet do first so the next
wave is measured honestly and the freed seat is refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212034052` parsed YYMMDDHHMMSS | 03:40:52 | G (decoding validated in `studies/git26-wave29-landing-1212.md:64`) |
| E2 | claim/SEEN/mirror/READY note instants for this row | absent in this clone | `notes_of` drops `at` (`burst/supervisor.py:102-106`, read 2026-12-12); board notes not in clone; searched landed subject study — no 404/mirror-lag note for this row beyond this generic absence |
| E3 | Landed commit `cad1420e865ecb1267abdf764808906efa14a45d`, parent `ab61862c2769`, 1 file +232: `studies/git26-wave29-landing-1212.md` | 04:24:43 (git `2026-12-11T23:24:43-05:00`) | G (`git show cad1420e865e`, measured 2026-12-12) |
| E4 | LANDED note, sha `cad1420e865e` | 04:27:20 | B (fill22 brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `cad1420e865e` = `57f8d27e797f3180e783ceb62089bf3b82fdc2d1` equals HEAD blob; `git diff cad1420e865e..HEAD` on that file = 0 lines; `git merge-base --is-ancestor cad1420e865e HEAD` exit 0; `git log --grep t_26121203405299e613` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No burst branch for this row is in this clone, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 25 commits 04:24:18Z (`eef03fdcb580`, git32) -> 04:25:00Z (`8cf267b4dfc5`, git23), span 42 s; this row is #15/25 in the full cluster (+25 s from head), parent is cluster commit #14 `ab61862c2769` (git9 plan row, 04:24:41Z). Previous commit before the cluster: `3adb38101f92` at 04:14:26Z (592 s gap, G); next commit after: `6600cf9` at 04:39:18Z (858 s gap, G) | 2026-12-12 | G (`git log --reverse 3adb381..8cf267b` = 25 commits, this run) |
| E7 | Wave, hub clock: 22 allocated LANDED notes 04:26:47Z (git32) -> 04:27:41Z (git23) per brief allocations, span 54 s; this row (04:27:20Z) is #12/22, and allocated commit order equals allocated hub order (22/22, 0 inversions, D). The 3 non-allocated cluster commits (E6) have no hub times in the brief allocation list; the brief's "25 landed" window matches the git cluster count exactly (25, G) | 2026-12-12 | B (fill22 brief allocations) + G (E6); rank derived D |
| E8 | First-try (this row): git record has exactly one commit bearing this row id (E5); the fill22 brief names no FIX for git26 (its FIX item is git15 — WORKFLOW-PATCH proof landed, FIX closed on fleet main `3adb38101f92` at 04:14:26Z, G; orchestrator resume pending engine, brief/B; evidence only). Subject layer differs: the file landed audits row `t_261212023505da64ee`, whose carried subject needed r3 (`studies/git26-wave29-landing-1212.md:71,103-107`) | 2026-12-12 | B + G + landed predecessor study |
| E9 | Slug/label check: commit subject reads `SL-GOAL study git26-wave29-landing-1212 [fill24b]` and the one file added is `studies/git26-wave29-landing-1212.md` (E3) — slug matches file here; the "wave32" label exists only in this fill22 brief (freeze note above) | 2026-12-12 | G (`git show cad1420e865e`, this run) |
| E10 | Leader probe OPEN=0 for this seat at 04:30:34Z; this fill22 row filed (digits `261212043052`) at 04:30:52. Brief also states 11 READY rows still await verdicts at its freeze, and Fill16 rows claimed-stuck BURST brief-404 (mirror lag) — not this row: this brief was readable at build start (2026-12-12) | probe 04:30:34; this row filed 04:30:52 | B (probe + READY list + brief-404 note, brief) + G decode (this row) |

## Cohort table (22 allocated rows; computed 2026-12-12)

Commit times are git-measured this run; note times are brief-relayed
(E7). Lag = note − commit. Filed is the row-id decode (E1 method).

| Seat | Commit (git) | Note (brief) | Lag | Filed→commit |
|---|---|---|---|---|
| git32 | 04:24:18Z `eef03fdcb580` | 04:26:47Z | 149 s | 2600 s |
| git28 | 04:24:20Z `8e9677b4184f` | 04:26:49Z | 149 s | 2605 s |
| git45 | 04:24:23Z `54610a3ac622` | 04:26:52Z | 149 s | 4064 s |
| git38 | 04:24:25Z `43a710ae7098` | 04:26:54Z | 149 s | 2596 s |
| git31 | 04:24:27Z `10432f788464` | 04:26:57Z | 150 s | 3637 s |
| git39 | 04:24:28Z `95fc788ee170` | 04:26:59Z | 151 s | 2598 s |
| git13 | 04:24:30Z `dbef623261f5` | 04:27:01Z | 151 s | 2628 s |
| git43 | 04:24:31Z `cf96fd002011` | 04:27:03Z | 152 s | 2597 s |
| git49 | 04:24:33Z `ff3039e403dc` | 04:27:07Z | 154 s | 2596 s |
| git50 | 04:24:35Z `4890b430ebe5` | 04:27:09Z | 154 s | 2596 s |
| git44 | 04:24:38Z `fad9ff4e5aef` | 04:27:14Z | 156 s | 4081 s |
| git26 | 04:24:43Z `cad1420e865e` | 04:27:20Z | 157 s | 2631 s |
| git11 | 04:24:45Z `9b8a6fe7bcc3` | 04:27:22Z | 157 s | 4103 s |
| git40 | 04:24:46Z `90e104939f7c` | 04:27:25Z | 159 s | 2614 s |
| git30 | 04:24:48Z `b08d92ba955b` | 04:27:27Z | 159 s | 2631 s |
| git27 | 04:24:50Z `b9cc0787b66a` | 04:27:29Z | 159 s | 2636 s |
| git46 | 04:24:52Z `e762be171e6b` | 04:27:31Z | 159 s | 2617 s |
| git25 | 04:24:53Z `f1afd6ccb7ca` | 04:27:33Z | 160 s | 2643 s |
| git35 | 04:24:55Z `3a34c2609f4d` | 04:27:35Z | 160 s | 2632 s |
| git29 | 04:24:56Z `3035305c6ebf` | 04:27:37Z | 161 s | 1981 s |
| git12 | 04:24:58Z `e3556857f259` | 04:27:39Z | 161 s | 4114 s |
| git23 | 04:25:00Z `8cf267b4dfc5` | 04:27:41Z | 161 s | 2654 s |

Allocated lag band: 149–161 s, median 156.5 s, mean 155.3 s (n=22, D).
Non-allocated cluster commits interleaved before git26: #11 git8 plan
`f392097` (04:24:37Z), #13 git2 `cf2d564` (04:24:40Z), #14 git9 plan
`ab61862` (04:24:41Z, this row's parent) — all G (E6). No
non-allocated commit falls after git26 in the cluster.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> claim | bracket 0-2631 (unmeasurable in clone, E2) | D (E1/E3) |
| claim -> commit (work leg) | bracket sharing the same 2631 s | D (E1/E2/E3) |
| filed -> commit | **2631** (43m51s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **157** — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-2788 s | D (E1/E4) |
| filed -> LANDED (total) | **2788** (46m28s) | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **194** | D (E4/E10) |
| LANDED -> this fill22 row filed (refill) | **212** | D (E4/E10) |
| probe -> this row filed | **18** | D (E10) |

Pre-commit time is 94.4% of filed->LANDED (2631/2788, D). The git->hub
lag is systematic across the wave, not seat delay: head git32 = 149 s
(04:24:18Z->04:26:47Z), this row = 157 s, allocated tail git23 = 161 s
(04:25:00Z->04:27:41Z), all D from the cohort table. Filed->commit
pools by filing cohort, not by seat speed: fill24b seats filed
03:40:42Z-03:41:19Z sit at 2596-2654 s, fill15 seats filed 03:16Z sit
at 3637-4114 s, and git29 (fill5, filed 03:51:55Z) sits at 1981 s —
all D from the cohort table.

## Findings

**F1 — Position is lander order on both clocks, allocation rank is not
cluster rank.** Rank #12/22 on both clocks among allocated seats with
0 inversions (E7, cohort table): the lander preserved burst-commit
order through the hub wave. In the full 25-commit git cluster this row
is #15/25 (E6) because all 3 non-allocated commits sit before it.
Quoting "#12" without the denominator or "#15" without the clock
would each be true and each misleading.

**F2 — Two retry layers must not be conflated (again).** This row
landed first-try in the git record (E8); the study it carried landed
on a subject's third vehicle (r3). Quoting "git26 r3 journey" as a
3-try landing of t_26121203405299e613 would be false: r3 counts
subject-row attempts, in the predecessor file (E8). Caveat, same as
READY: a hub FIX round that never reached git or this brief would be
invisible in this clone (E2), so "first-try" means first-try-in-
evidence, stated as such.

**F3 — The binding unknown is still the claim/READY clock — third
consecutive git26 cut.** 2631 s of this row's life is one unsplit
bracket (filed->claim vs claim->commit, E2), and READY->LANDED is a
0-2788 s bracket. The board already stores `claimed_at`
(`superleader/fleet_aging.py:10-11,34-35`); no export in this clone
joins it to landed rows. Same wall as the wave27 and wave29 cuts for
this seat.

**F4 — Pair landings by row id + path + blob, and count the cluster
from git, never from the allocation list.** Row-id grep finds exactly
1 hit (E5); subject-slug grep would also work this time (E9) but
failed last wave. The allocation list names 22 seats; the brief says
25 landed; git shows 25 commits 04:24:18Z-04:25:00Z (E6) — the brief
count is the git count, and the 3 extras (git8 plan, git2, git9 plan)
change this row's denominator (22 -> 25) and rank (12 -> 15).

**F5 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (same blob id, diff 0 lines, ancestor exit 0,
E5) proves nothing was lost after landing; the original burst tip
cannot be re-checked from this clone. A LANDED note quoting only the
squash sha carries no tip to check against.

**F6 — Refill leg shrank; the trigger did not change.** Seat free at
04:27:20Z (E4), visibly zero at the 04:30:34Z probe (194 s), refill
row filed 04:30:52Z (212 s after LANDED, 18 s after the probe, E10).
Last wave the same seat: LANDED 03:28:51Z -> probe 03:40:27Z (696 s)
-> refill row filed 03:40:52Z (721 s after LANDED, 25 s after probe;
`studies/git26-wave29-landing-1212.md:73,85-86`). The wave30 cut
shows the same shape (probe 624 s after LANDED, refill filed 17 s
after that probe, derived from row ids in
`studies/git29-wave30-landing-1212.md:149,166`). Filing 18-25 s after
the probe in three consecutive cuts is probe-batched refill, not
per-LANDED refill: the leg tracks probe cadence. The 721 s -> 212 s
improvement is probe timing (696 s -> 194 s LANDED->probe), not an
adopted trigger change — the predecessor ranked per-LANDED refill
first and it is still not in evidence.

**F7 — The note lag moved again: 233 s -> 120-123 s -> 149-161 s.**
This row's commit->hub lag is 157 s inside a 149-161 s allocated band
(median 156.5 s, n=22, cohort table). Previous git26 cut: 233 s inside
200-233 s (`studies/git26-wave29-landing-1212.md:88-93`); wave30 cut:
120-123 s, median 121 s
(`studies/git29-wave30-landing-1212.md:199-214`). Three cuts, three
centres (~212 s, ~121 s, ~156.5 s medians/wave values), so any pooled
READY->LANDED or cross-wave latency on the hub-note clock is unsound
in centre — and pooling filed->commit across filing cohorts is unsound
too (2596-4114 s in one wave, cohort table).

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill22 brief (this row t_26121204305219550d): git26 allocation done 04:27:20Z, 25 landed 04:26:47Z-04:27:41Z, probe 04:30:34Z OPEN=0, 11 READY list, git15 FIX/`3adb381` note, Fill16 brief-404 note | 2026-12-12 | brief allocations + probe | data, 0d | E4, E7, E8, E10 |
| S2 | Landed commit `cad1420e865e` (1 file, +232, parent `ab61862c2769`) | 2026-12-12T04:24:43Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5, E9 |
| S3 | Predecessor landing study `git26-wave29-landing-1212` (audits t_261212023505da64ee; refill 721 s, lag 233 s, r3 subject) | 2026-12-12 | `studies/git26-wave29-landing-1212.md:64,71,73,85-93,103-107` | tool, 0d | E1, E8, F2, F6, F7 shape |
| S4 | Wave30 landing audit `git29-wave30-landing-1212` (lag band 120-123 s, probe refill shape) | 2026-12-12 | `studies/git29-wave30-landing-1212.md:149,199-214` | tool, 0d | F6, F7 |
| S5 | Cluster and cohort commits `eef03fdcb580` (04:24:18Z first), `8cf267b4dfc5` (04:25:00Z last), `3adb38101f92` (04:14:26Z pre-wave, git15 FIX context), `6600cf9` (04:39:18Z next); 25-commit replay `3adb381..8cf267b` | 2026-12-12 | `git log` measured 2026-12-12 | tool/git, 0d | E6, cohort table |
| S6 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:102-106` | tool/code, 0d | E2, F3 |
| S7 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:10-11,34-35` | tool/code, 0d | F3, ranked rule 2 |
| S8 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8,30` | tool, 0d | age classes |
| S9 | Fill19/fill27 landed-rate study clock discipline (git/brief/derived clocks kept apart) | 2026-12-12 | `studies/git29-wave30-landing-1212.md:113-117` citing `studies/fill19-fill27-landed-rate-1212.md` | tool, 0d | method tiers |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data
or 2-year method class at the 2026-12-12 reference. Proven math (not
counted): duration arithmetic and ratios, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe — still
   not adopted.** This seat's refill row was filed 18 s after the
   probe (E10/F6), as in the two previous cuts (25 s, 17 s). The leg
   fell 721 s -> 212 s only because the probe came 194 s after LANDED
   instead of 696 s. In a wave that flushed 22 allocated seats in 54 s
   of hub notes (E7/B), per-seat refill at LANDED bounds idle-seat
   time by runner pickup, not census cadence — up to ~212 s per seat
   per wave here, ~721 s last wave, of pure idle. Gauge:
   LANDED -> next-row-filed per seat AND filed−probe, published at
   each freeze; the second number is what proves the trigger.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record, and stamp `commit_at` beside `note_at`.** The fields exist
   (S6/S7); exporting them splits the 2631 s bracket (F3, third
   consecutive cut) and makes READY->LANDED a point value for every
   future row. Zero schema cost; highest information per cost after
   rule 1.
3. **Pair every landing by row id + path + blob; count clusters from
   git, never from the allocation list.** Row-id grep is exact
   (1 hit, E5); the allocation list under-counts the cluster
   (22 vs 25, F4) and mis-states this row's rank (12/22 vs 15/25).
   Landers should emit the added path (or blob) in the LANDED note.
4. **Report legs and clocks separately: filed->commit (by filing
   cohort), commit->LANDED, never a pooled total, never merged
   instants.** Pooled filed->commit spans 1981-4114 s in this one wave
   by cohort (cohort table); the commit->note centre moved
   ~233 s -> ~121 s -> ~156 s across three cuts (F7). Pooling hides
   both.
5. **Verify squashes by blob + ancestor, and carry the burst tip sha
   in the READY / LANDED note.** Here landed-blob == HEAD and
   ancestor exit 0 (E5) are provable but tip equality is not; a quoted
   tip sha makes the next audit a diff instead of an assumption.
6. **Judge seats within their wave rank, on one clock at a time, with
   the denominator named.** #12/22 allocated on both clocks, #15/25 in
   the git cluster (F1) is lander order; cross-wave pooled comparisons
   would misread scheduling and probe timing as seat speed (F6/F7).
7. **Keep retry layers separate in every summary.** Row
   first-try-in-evidence vs subject r3 (F2): conflating them misprices
   both the landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the
same cycle (triggered per-LANDED instead of per probe); measure
LANDED->next-filed (212 s here, 721 s last wave) and filed−probe
(18 s here) at each freeze until both approach runner-pickup time.
Rules 2-3 then make the gain provable.

## Risks

- Hub instants (E4, E7, probe, READY list) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 157 s lag and
  212 s refill leg move together, while filed->commit (git+decode) is
  unaffected.
- Filing instants rest on the row-id decode (S3, validated there); this
  row's filed->commit 2631 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value
  quoted for them from this clone would be invented. Brief-404/mirror
  lag for this row is likewise unmeasurable in clone (E2/E10): absent
  from the landed subject study, and this row's own brief was readable.
- Hub rank is stated among the 22 allocated seats only (E7); the 3
  non-allocated cluster commits have no hub times in the brief
  allocation list, so no hub rank is claimed for them.
- Refill bound (rule 1) is an upper bound: runner pickup lag may keep a
  refilled seat idle anyway.
- The git15 FIX commit `3adb38101f92` (S5) is cited as evidence only;
  per the brief its orchestrator proof is pending the engine, so no
  verdict on the fix is claimed here.

## FILES

studies/git26-wave32-landing-1212.md (new, this study only)

## Check output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **41** dated lines
  (>= 5 required), measured 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py --today 2026-12-12 <this file>`:
  exit 0, `dated=12 oldest=2026-12-12 reference=2026-12-12`, measured 2026-12-12.
- Full suite `python3 -m pytest -q`: checker-run; last line carried on
  the RESULT line of the handoff (this study-only file adds no code).
- Squash check: blob `57f8d27e797f3180e783ceb62089bf3b82fdc2d1` at
  `cad1420e865e` and at HEAD; diff 0 lines; ancestor exit 0 (E5, measured 2026-12-12).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  filed->commit 2631 s; commit->hub 157 s; filed->hub 2788 s;
  hub->probe 194 s; hub->this-row 212 s; lags 149-161 s (n=22, median
  156.5 s, mean 155.3 s); cluster span 42 s, allocated hub span 54 s.
