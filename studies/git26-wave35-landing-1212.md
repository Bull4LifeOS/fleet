# git26 wave35 landing 1212: row t_26121204305219550d filed 2026-12-12T04:30:52Z -> commit 05:39:54Z -> LANDED (hub) 05:43:48Z — 8/23 allocated on both clocks, refill lag 340 s

Study date: 2026-12-12
Seat: git26 · Landed row: t_26121204305219550d · This (fill23) row: t_261212054928b6bca4
Slug: `git26-wave35-landing-1212` · File: `studies/git26-wave35-landing-1212.md`
Vehicle landed: `studies/git26-wave32-landing-1212.md` (commit `f2f0a796eb54`)

Stand-down (Done-when 0, re-checked 2026-12-12): this file was absent
(`ls` cannot access it) in this clone — not landed first from another
row, so write it. If the same file lands first from another row, this
row stands down and writes nothing further.

Freeze times stated: the fill23 brief's wave window (hub LANDED notes
2026-12-12T05:43:28Z-05:44:26Z, 25 rows landed) and leader probe at
2026-12-12T05:48:55Z bound the hub evidence; git clocks are measured in
this clone 2026-12-12 at HEAD `7b37e40f2c6d` (committer
2026-12-12T05:52:54Z). Hub instants below are brief-relayed
(provenance B), never clone-measured. The label "wave35" is
brief-supplied: no commit subject in the 05:39Z cluster carries it
(the cluster subjects are wave31/wave32/wave33 studies, a plan row, an
SL-E row and an SL-X CHECK row — measured 2026-12-12, git log below).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_26121204305219550d (hub done
  2026-12-12T05:43:48Z, commit `f2f0a796eb54`): note chain
  claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, then >= 5 dated sources and a ranked
  fleet lesson, first = do first. Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: reuse the landed vehicle study instead of rebuilding its
  journey. `studies/git26-wave32-landing-1212.md` already audits the
  previous git26 landing (row t_26121203405299e613, refill lag 212 s,
  commit->hub lag 157 s) and proves the two-clock method. This study
  adds only this row's landing legs, wave rank on both clocks, the
  25-commit cluster composition, the hub-span compression, and the
  refill lag to this row.
- DATA: (a) brief clocks (hub relay, 2026-12-12): done 05:43:48Z, wave
  05:43:28Z-05:44:26Z (25 landed, 23 allocated here), probe 05:48:55Z
  OPEN=0, ~10 READY rows awaiting verdicts; (b) measured in this clone
  2026-12-12: commit `f2f0a796eb54` stat/parent/blob, 25-commit git
  cluster 05:39:23Z-05:41:18Z, cohort commit->note lags for all 23
  allocated rows, row-id filing decodes; (c) code read 2026-12-12:
  `notes_of` drops note `at` epochs (`burst/supervisor.py:102-106`),
  `claimed_at` exists on the board schema
  (`superleader/fleet_aging.py:9-11,34-35` at this HEAD). Board notes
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
  in this clone, measured 2026-12-12 — `tools/` holds
  `study_freshness_check.py` but no study-door test — so FIRST-GO is
  discharged by this note in the file, as in the landed predecessors.)

## Question

My fill22 row t_26121204305219550d landed as commit `f2f0a796eb54` in
the 2026-12-12T05:39-05:44Z burst wave (git clock 05:39:54Z; hub
LANDED note 05:43:48Z). What does its stage table prove, was it
first-try, where does it sit in the 23 allocated seats (and the full
25-commit cluster), and what should the fleet do first so the next
wave is measured honestly and the freed seat is refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212043052` parsed YYMMDDHHMMSS | 04:30:52 | G (decoding validated in `studies/git26-wave32-landing-1212.md:75`) |
| E2 | claim/SEEN/mirror/READY note instants for this row | absent in this clone | `notes_of` drops `at` (`burst/supervisor.py:102-106`, read 2026-12-12); board notes not in clone; the landed subject study records no 404/mirror-lag note for this row beyond this generic absence (`studies/git26-wave32-landing-1212.md:76,84`) |
| E3 | Landed commit `f2f0a796eb5491aeb62e6576d2d582bde0e1ae12`, parent `126f406253da`, 1 file +320: `studies/git26-wave32-landing-1212.md` | 05:39:54 (git `2026-12-12T00:39:54-05:00`) | G (`git show f2f0a796eb54`, measured 2026-12-12) |
| E4 | LANDED note, sha `f2f0a796eb54` | 05:43:48 | B (fill23 brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `f2f0a796eb54` = `d02b233dc35498169c255241e5d5238c054e5a47` equals HEAD blob; `git diff f2f0a796eb54..HEAD` on that file = 0 lines; `git merge-base --is-ancestor f2f0a796eb54 HEAD` exit 0; `git log --grep t_26121204305219550d` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No burst branch for this row is in this clone, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 25 commits 05:39:23Z (`627154fdc740`, git34) -> 05:41:18Z (`e52887505a18`, git28), span 115 s; this row is #9/25 in the full cluster (+31 s from head), parent is cluster commit #8 `126f406253da` (git39, 05:39:51Z). Previous commit before the cluster: `2ca394d` at 05:28:00Z (683 s gap, G); next commit after: HEAD `7b37e40f2c6d` at 05:52:54Z (696 s gap, G) | 2026-12-12 | G (`git log --reverse 627154f^..e528875` = 25 commits, this run) |
| E7 | Wave, hub clock: 23 allocated LANDED notes 05:43:28Z (git34) -> 05:44:26Z (git28) per brief allocations, span 58 s; this row (05:43:48Z) is #8/23, and allocated commit order equals allocated hub order (23/23, 0 inversions, D). The 2 non-allocated cluster commits (E6) have no hub times in the brief allocation list; the brief's "25 landed" window matches the git cluster count exactly (25, G) | 2026-12-12 | B (fill23 brief allocations) + G (E6); rank derived D |
| E8 | First-try (this row): git record has exactly one commit bearing this row id (E5); the fill23 brief names no FIX for git26 (its FIX item is git15 — FIX closed main `3adb381`, orchestrator resume pending engine, brief/B, evidence only; HELP-blocked git13/28/29 are separate rows). Subject layer differs: the file landed audits row `t_26121203405299e613`, itself first-try in git record (`studies/git26-wave32-landing-1212.md:77-83`); the r3 subject journey sits two layers down (`studies/git26-wave32-landing-1212.md:82`) | 2026-12-12 | B + G + landed predecessor study |
| E9 | Slug/label check: commit subject reads `SL-GOAL study git26-wave32-landing-1212 [fill22]` and the one file added is `studies/git26-wave32-landing-1212.md` (E3) — slug matches file here; the "wave35" label exists only in this fill23 brief (freeze note above) | 2026-12-12 | G (`git show f2f0a796eb54`, this run) |
| E10 | Leader probe OPEN=0 for this seat at 05:48:55Z; this fill23 row filed (digits `261212054928`) at 05:49:28. Brief also states ~10 READY rows still await verdicts at its freeze, and Fill16b rows claimed-stuck BURST brief-404 (mirror lag) — not this row: this brief was readable at build start (2026-12-12) | probe 05:48:55; this row filed 05:49:28 | B (probe + READY list + brief-404 note, brief) + G decode (this row) |

## Cohort table (23 allocated rows; computed 2026-12-12)

Commit times are git-measured this run; note times are brief-relayed
(E7). Lag = note − commit. Filed is the row-id decode (E1 method).

| Seat | Commit (git) | Note (brief) | Lag | Filed→commit |
|---|---|---|---|---|
| git34 | 05:39:23Z `627154fdc740` | 05:43:28Z | 245 s | 4834 s |
| git18 | 05:39:27Z `d090a739ef41` | 05:43:32Z | 245 s | 4848 s |
| git32 | 05:39:36Z `75bc166a8a3b` | 05:43:34Z | 238 s | 4114 s |
| git13 | 05:39:39Z `c4052dd5252f` | 05:43:36Z | 237 s | 4132 s |
| git20 | 05:39:42Z `de7b06468641` | 05:43:39Z | 237 s | 4860 s |
| git35 | 05:39:49Z `61db0babaceb` | 05:43:43Z | 234 s | 4125 s |
| git39 | 05:39:51Z `126f406253da` | 05:43:46Z | 235 s | 4124 s |
| git26 | 05:39:54Z `f2f0a796eb54` | 05:43:48Z | 234 s | 4142 s |
| git24 | 05:39:58Z `4f2a28dd10ea` | 05:43:51Z | 233 s | 4873 s |
| git19 | 05:40:06Z `7f60ab7a9311` | 05:43:56Z | 230 s | 4886 s |
| git31 | 05:40:09Z `572c534e0e3d` | 05:43:58Z | 229 s | 4148 s |
| git12 | 05:40:13Z `164373f1a9aa` | 05:44:00Z | 227 s | 4168 s |
| git40 | 05:40:18Z `dd679f0957ef` | 05:44:03Z | 225 s | 4149 s |
| git3 | 05:40:22Z `8d7799b25314` | 05:44:06Z | 224 s | 2844 s |
| git17 | 05:40:26Z `e84fd845ea5f` | 05:44:08Z | 222 s | 4909 s |
| git27 | 05:40:34Z `55a39e84d167` | 05:44:10Z | 216 s | 4180 s |
| git6 | 05:40:41Z `4f75c7b01818` | 05:44:12Z | 211 s | 2856 s |
| git29 | 05:40:49Z `7c4146401d92` | 05:44:15Z | 206 s | 4192 s |
| git30 | 05:40:54Z `616c8241301d` | 05:44:17Z | 203 s | 4195 s |
| git21 | 05:41:01Z `4bc3a2fbf7d4` | 05:44:19Z | 198 s | 4937 s |
| git22 | 05:41:06Z `0dc8334c3318` | 05:44:21Z | 195 s | 3175 s |
| git23 | 05:41:12Z `3f18963fcc3e` | 05:44:24Z | 192 s | 4223 s |
| git28 | 05:41:18Z `e52887505a18` | 05:44:26Z | 188 s | 4223 s |

Allocated lag band: 188–245 s, median 227 s, mean 221.9 s (n=23, D).
Non-allocated cluster commits: #6 git4 `1ef064a` (05:39:45Z, before
git26) and #11 git9 plan `5cdc6a2` (05:40:02Z, after git26) — all G
(E6). These two explain this row's rank #8/23 allocated vs #9/25 in
the full git cluster.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> claim | bracket 0-4142 (unmeasurable in clone, E2) | D (E1/E3) |
| claim -> commit (work leg) | bracket sharing the same 4142 s | D (E1/E2/E3) |
| filed -> commit | **4142** (1h09m02s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **234** — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-4376 s | D (E1/E4) |
| filed -> LANDED (total) | **4376** (1h12m56s) | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **307** | D (E4/E10) |
| LANDED -> this fill23 row filed (refill) | **340** | D (E4/E10) |
| probe -> this row filed | **33** | D (E10) |

Pre-commit time is 94.7% of filed->LANDED (4142/4376, D). The git->hub
lag is systematic across the wave, not seat delay: head git34 = 245 s
(05:39:23Z->05:43:28Z), this row = 234 s, allocated tail git28 = 188 s
(05:41:18Z->05:44:26Z), all D from the cohort table. Filed->commit
pools by filing cohort, not by seat speed: fill16 seats filed
04:18:37Z-04:18:49Z sit at 4834-4937 s, fill22 seats filed
04:30:45Z-04:31:09Z (incl. this row) sit at 4114-4223 s, and the
04:48-04:53Z filers (git22 3175 s, git3 2844 s, git6 2856 s) sit lower
still — all D from the cohort table.

## Findings

**F1 — Position is lander order on both clocks; denominators differ
by clock.** Rank #8/23 on both clocks among allocated seats with
0 inversions (E7, cohort table): the lander preserved burst-commit
order through the hub wave. In the full 25-commit git cluster this row
is #9/25 (E6) because one non-allocated commit (git4) sits before it
and one (git9 plan) after. Quoting "#8" without the denominator or
"#9" without the clock would each be true and each misleading.

**F2 — Two retry layers must not be conflated (again).** This row
landed first-try in the git record (E8), and so did the row its file
audits. The r3 journey belongs to the subject-of-subject layer
(`studies/git26-wave32-landing-1212.md:82,155-162`). Quoting "git26
r3 journey" as a 3-try landing of t_26121204305219550d would be
false. Caveat, same as READY: a hub FIX round that never reached git
or this brief would be invisible in this clone (E2), so "first-try"
means first-try-in-evidence, stated as such.

**F3 — The binding unknown is still the claim/READY clock — fourth
consecutive git26 cut.** 4142 s of this row's life is one unsplit
bracket (filed->claim vs claim->commit, E2), and READY->LANDED is a
0-4376 s bracket. The board already stores `claimed_at`
(`superleader/fleet_aging.py:9-11,34-35`); no export in this clone
joins it to landed rows. Same wall as the wave27, wave29 and wave32
cuts for this seat.

**F4 — Pair landings by row id + path + blob, and count the cluster
from git, never from the allocation list.** Row-id grep finds exactly
1 hit (E5); subject-slug grep would also work this time (E9) but
failed earlier waves. The allocation list names 23 seats; the brief
says 25 landed; git shows 25 commits 05:39:23Z-05:41:18Z (E6) — the
brief count is the git count, and the 2 extras (git4, git9 plan)
change this row's denominator (23 -> 25) and rank (8 -> 9).

**F5 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (same blob id, diff 0 lines, ancestor exit 0,
E5) proves nothing was lost after landing; the original burst tip
cannot be re-checked from this clone. A LANDED note quoting only the
squash sha carries no tip to check against.

**F6 — Refill leg is probe-batched for the fourth consecutive git26
cut; the trigger still has not changed.** Seat free at 05:43:48Z
(E4), visibly zero at the 05:48:55Z probe (307 s), refill row filed
05:49:28Z (340 s after LANDED, 33 s after the probe, E10). Previous
cuts for this seat: LANDED->filed 721 s with filed-probe 25 s
(`studies/git26-wave32-landing-1212.md:189-199`), then 212 s with
filed-probe 18 s (`studies/git26-wave32-landing-1212.md:187-188`).
Filing 18-33 s
after the probe in three consecutive cuts (25 s, 18 s, 33 s) is
probe-batched refill, not per-LANDED refill: the leg tracks probe
cadence (LANDED->probe 696 s -> 194 s -> 307 s), not an adopted
trigger change — the predecessors ranked per-LANDED refill first and
it is still not in evidence.

**F7 — New this wave: the lag band is a span-compression artefact.**
Allocated lag band is now 188-245 s (median 227 s, mean 221.9 s,
n=23, cohort table), with this row at 234 s. Previous centres for
this seat's cuts were ~233 s (200-233 s band), ~121 s (120-123 s
band, wave30 cut) and ~156.5 s (149-161 s band, wave32 cut) — four
cuts, four centres, so any pooled cross-wave latency on the hub-note
clock is unsound in centre. Within this wave the lag declines
head->tail (245 s git34 -> 188 s git28) for a mechanical reason: the
git cluster spans 115 s while the hub wave spans only 58 s (ratio
~0.50, D from E6/E7), so each later commit starts closer to its note.
Per-seat lag inside a wave measures queue position under span
compression, not seat speed. Pooling filed->commit across filing
cohorts is likewise unsound (2844-4937 s in one wave, cohort table).

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill23 brief (this row t_261212054928b6bca4): git26 allocation done 05:43:48Z, 25 landed 05:43:28Z-05:44:26Z, probe 05:48:55Z OPEN=0, ~10 READY list, git15 FIX note, Fill16b brief-404 note | 2026-12-12 | brief allocations + probe | data, 0d | E4, E7, E8, E10 |
| S2 | Landed commit `f2f0a796eb54` (1 file, +320, parent `126f406253da`) | 2026-12-12T05:39:54Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5, E9 |
| S3 | Predecessor landing study `git26-wave32-landing-1212` (audits t_26121203405299e613; refill 212 s, lag 157 s, first-try-in-evidence, r3 two layers down, row-id decode validated) | 2026-12-12 | `studies/git26-wave32-landing-1212.md:64,71-84,187-199` | tool, 0d | E1, E2, E8, F2, F6, F7 shape |
| S4 | Cluster and cohort commits `627154fdc740` (05:39:23Z first), `e52887505a18` (05:41:18Z last), `1ef064a` (git4, non-allocated, 05:39:45Z), `5cdc6a2` (git9 plan, non-allocated, 05:40:02Z), `2ca394d` (05:28:00Z pre-wave); 25-commit replay `2ca394d..e528875` | 2026-12-12 | `git log` measured 2026-12-12 | tool/git, 0d | E6, F4, cohort table |
| S5 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:102-106` | tool/code, 0d | E2, F3 |
| S6 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:9-11,34-35` | tool/code, 0d | F3, ranked rule 2 |
| S7 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8,30` | tool, 0d | age classes |
| S8 | Squash equivalence check on the landed file (blob `d02b233dc35498169c255241e5d5238c054e5a47` at commit and HEAD, diff 0 lines, ancestor exit 0, row-id grep 1 hit) | measured 2026-12-12 | `git rev-parse`/`git diff`/`git merge-base` this run | tool/git, 0d | E5, F5 |
| S9 | Freeze HEAD `7b37e40f2c6d` (post-cluster commit bounding the git gaps) | 2026-12-12T05:52:54Z | `git log -1` measured 2026-12-12 | tool/git, 0d | E6, freeze note |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data
or 2-year method class at the 2026-12-12 reference. Proven math (not
counted): duration arithmetic, ratios and spans, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe — still
   not adopted, fourth consecutive git26 cut.** This seat's refill row
   was filed 33 s after the probe (E10/F6), as in the previous cuts
   (25 s, 18 s). The leg moved 721 s -> 212 s -> 340 s only because
   the probe came 696 s -> 194 s -> 307 s after LANDED. In a wave that
   flushed 23 allocated seats in 58 s of hub notes (E7/B), per-seat
   refill at LANDED bounds idle-seat time by runner pickup, not census
   cadence — up to ~340 s per seat per wave here, ~721 s two waves
   ago, of pure idle. Gauge: LANDED -> next-row-filed per seat AND
   filed−probe, published at each freeze; the second number is what
   proves the trigger.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record, and stamp `commit_at` beside `note_at`.** The fields exist
   (S5/S6); exporting them splits the 4142 s bracket (F3, fourth
   consecutive cut) and makes READY->LANDED a point value for every
   future row. Zero schema cost; highest information per cost after
   rule 1.
3. **Publish both spans with every lag band: git span, hub span, and
   their ratio.** This wave the 115 s git cluster compressed to a
   58 s hub wave (ratio ~0.50, F7), which mechanically slopes the lag
   band 245 s -> 188 s head->tail. Without the spans, a per-seat lag
   ranking reads lander queue position as seat speed. A lag band
   quoted without its two spans is not comparable across waves (four
   centres in four cuts, F7).
4. **Pair every landing by row id + path + blob; count clusters from
   git, never from the allocation list.** Row-id grep is exact
   (1 hit, E5); the allocation list under-counts the cluster
   (23 vs 25, F4) and mis-states this row's rank (8/23 vs 9/25).
   Landers should emit the added path (or blob) in the LANDED note.
5. **Verify squashes by blob + ancestor, and carry the burst tip sha
   in the READY / LANDED note.** Here landed-blob == HEAD and
   ancestor exit 0 (E5) are provable but tip equality is not; a quoted
   tip sha makes the next audit a diff instead of an assumption.
6. **Report legs and clocks separately: filed->commit (by filing
   cohort), commit->LANDED, never a pooled total, never merged
   instants.** Pooled filed->commit spans 2844-4937 s in this one wave
   by cohort (cohort table); the commit->note centre moved
   ~233 s -> ~121 s -> ~156.5 s -> ~227 s across four cuts (F7).
   Pooling hides both.
7. **Judge seats within their wave rank, on one clock at a time, with
   the denominator named.** #8/23 allocated on both clocks, #9/25 in
   the git cluster (F1) is lander order; cross-wave pooled comparisons
   would misread scheduling, span compression and probe timing as
   seat speed (F6/F7).
8. **Keep retry layers separate in every summary.** Row and subject
   both first-try-in-evidence here; r3 is two layers down (F2):
   conflating them misprices both the landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the
same cycle (triggered per-LANDED instead of per probe); measure
LANDED->next-filed (340 s here, 212 s last wave) and filed−probe
(33 s here) at each freeze until both approach runner-pickup time.
Rules 2-3 then make the gain provable.

## Risks

- Hub instants (E4, E7, probe, READY list) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 234 s lag and
  340 s refill leg move together, while filed->commit (git+decode) is
  unaffected.
- Filing instants rest on the row-id decode (S3, validated there); this
  row's filed->commit 4142 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value
  quoted for them from this clone would be invented. Brief-404/mirror
  lag for this row is likewise unmeasurable in clone (E2/E10): absent
  from the landed subject study, and this row's own brief was readable.
- Hub rank is stated among the 23 allocated seats only (E7); the 2
  non-allocated cluster commits have no hub times in the brief
  allocation list, so no hub rank is claimed for them.
- Refill bound (rule 1) is an upper bound: runner pickup lag may keep a
  refilled seat idle anyway.
- The git15 FIX commit `3adb381` is cited as evidence only (E8); per
  the brief its orchestrator proof is pending the engine, so no
  verdict on the fix is claimed here.

## FILES

studies/git26-wave35-landing-1212.md (new, this study only)

## Check output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **41** dated lines
  (>= 5 required), measured 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py --today 2026-12-12 <this file>`:
  exit 0, `dated=13 oldest=2026-12-12 reference=2026-12-12`, measured 2026-12-12.
- Full suite `python3 -m pytest -q`: checker-run; last line carried on
  the RESULT line of the handoff (this study-only file adds no code).
- Squash check: blob `d02b233dc35498169c255241e5d5238c054e5a47` at
  `f2f0a796eb54` and at HEAD; diff 0 lines; ancestor exit 0 (E5, measured 2026-12-12).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  filed->commit 4142 s; commit->hub 234 s; filed->hub 4376 s;
  hub->probe 307 s; hub->this-row 340 s; lags 188-245 s (n=23, median
  227 s, mean 221.9 s); git cluster span 115 s, allocated hub span 58 s.
