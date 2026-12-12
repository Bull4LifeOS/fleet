# git26 wave174 landing 1212: row t_2612121034115a433a filed 2026-12-12T10:34:11Z -> commit 11:24:50Z -> LANDED (hub) 11:27:22Z — #2/17 on both clocks, refill lag 649 s

Study date: 2026-12-12
Seat: git26 · Landed row: t_2612121034115a433a · This (fill16) row: t_261212113811076a63
Slug: `git26-wave174-landing-1212` · File: `studies/git26-wave174-landing-1212.md`
Vehicle landed: `studies/git26-pool-health-claimer-mismatch-1212.md` (commit `b01d419d6886`, +265 lines, lander-rewritten)

Stand-down (Done-when 0, re-checked 2026-12-12): this file was absent
(`ls` cannot access it) in this clone — not landed first from another
row, so write it. If the same file lands first from another row, this
row stands down and writes nothing further.

Freeze times stated: the fill16 brief's wave window (hub LANDED notes
2026-12-12T11:27:20Z-11:28:00Z, 17 landed rows, 16 seats zeroed plus
git11 not zeroed) and leader probe 2026-12-12T11:36:29Z (OPEN=0 each)
bound the hub evidence; git clocks are measured in this clone
2026-12-12 at HEAD `43a2505e042e` (committer 2026-12-12T07:40:05-05:00).
Hub instants below are brief-relayed (provenance B), never clone-measured.
The label "wave174" is brief-supplied; no commit subject in this clone
carries it (`git log --all`, subjects grep wave174 = 0 hits, measured
2026-12-12). The 17 commits in the 11:24:45Z-11:25:28Z window are the
wave's git cluster (E6).

Provenance key: **B** = fill16-brief-supplied hub clock (no live board
read claimed); **G** = measured in this clone this run (`git show` /
`git log` / row-id decode); **D** = stdlib `datetime` arithmetic on the
labelled inputs, recomputed this run. Missing clocks are written n/p
(not published), never filled from a sibling.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_2612121034115a433a (hub done
  2026-12-12T11:27:22Z, commit `b01d419d6886`): note chain
  claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency or an honest bound, first-try or FIX-rounds,
  brief-404/mirror lag if any, then >= 5 dated sources and a ranked
  fleet lesson, first = do first. Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: reuse the wave37 landing audit for this same seat instead of
  rebuilding its journey. `studies/git26-wave37-landing-1212.md` already
  audits a previous git26 landing (row t_261212054928b6bca4, refill lag
  275 s, commit->hub lag 383 s) and proves the two-clock method plus the
  lander-rewritten regime. This study adds only this row's landing legs,
  wave rank on both clocks, the 17-commit cluster composition, the hub-span
  compression, and the refill lag to this row.
- DATA: (a) brief clocks (hub relay, 2026-12-12): done 11:27:22Z, wave
  11:27:20Z-11:28:00Z (17 landed checker-counted, 16 seats zeroed plus
  git11 not zeroed), probe 11:36:29Z OPEN=0, scoped landed >=768; (b)
  measured in this clone 2026-12-12: commit `b01d419d6886` stat/parent/
  blob, 17-commit git cluster 11:24:45Z-11:25:28Z, cohort commit->note
  lags for all 17 allocated rows, row-id filing decodes; (c) code read
  2026-12-12: `notes_of` drops note `at` epochs
  (`burst/supervisor.py:102-106`), `claimed_at` exists on the board
  schema (`superleader/fleet_aging.py:10,34` at this HEAD). Board notes
  are not in this clone, so SEEN/READY instants are bracketed. The landed
  commit is lander-rewritten (author == committer, equal timestamps), so
  the original agent commit and its SEEN/READY/mirror clocks are not
  preserved in git.
- PLAN: (1) stand-down check; (2) evidence table, hub and git clocks
  separate; (3) stage legs recomputed with stdlib `datetime`; (4) squash
  equivalence by blob id + ancestor + diff, limit stated; (5) wave rank
  on both clocks plus full-cluster position; (6) ranked rules on criteria
  stated before scoring; (7) brief CHECK grep, freshness, suite via the
  checker sub-agent.
- DONE-10/10: committed diff lists only this studies file; evidence
  table with row ids + timestamps and stated freezes; >= 5 dated
  sources in age class; ranked conclusion with named first step; brief
  CHECK >= 5; suite green. (`tools/test_study_door.py` does not exist
  in this clone, measured 2026-12-12 — `tools/` holds
  `study_freshness_check.py` but no study-door test — so FIRST-GO is
  discharged by this note in the file, as in the landed predecessors.)

## Question

My fill38 row t_2612121034115a433a landed as commit `b01d419d6886` in
the 2026-12-12T11:24-11:28Z burst wave (git clock 11:24:50Z; hub
LANDED note 11:27:22Z). What does its stage table prove, was it
first-try, where does it sit in the 17 landed rows (and the full
cluster), and what should the fleet do first so the next wave is
measured honestly and the freed seat is refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212103411` parsed YYMMDDHHMMSS | 10:34:11 | G (decode method validated in `studies/git26-wave37-landing-1212.md:76`) |
| E2 | claim/SEEN/mirror/READY note instants for this row | n/p | `notes_of` drops `at` (`burst/supervisor.py:102-106`, read 2026-12-12); board notes not in clone; the landed file (`studies/git26-pool-health-claimer-mismatch-1212.md`) carries no READY timestamp (read 2026-12-12); branch ref `burst/t_2612121034115a433a` absent locally (G, `git show-ref`) |
| E3 | Landed commit `b01d419d68866201fc842a683f9a15cab468a336`, parent `73d5c28ac1de`, 1 file +265: `studies/git26-pool-health-claimer-mismatch-1212.md`; author == committer `B4L Fleet`, equal timestamps (lander-rewritten) | 11:24:50 (git `2026-12-12T06:24:50-05:00`) | G (`git show b01d419`, measured 2026-12-12) |
| E4 | LANDED note, sha `b01d419d6886` | 11:27:22 | B (fill16 brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `b01d419` = `987703fec0efcb3bb02824c1a567819696912978` equals HEAD blob; `git diff b01d419..HEAD` on that file = 0 lines; `git merge-base --is-ancestor b01d419 HEAD` exit 0; `git log --all --grep t_2612121034115a433a` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No burst branch for this row is in this clone, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 17 commits 11:24:45Z (`73d5c28ac1de`, git25) -> 11:25:28Z (`39161636312c`, git30), span 43 s; this row is #2/17 in the full cluster (+5 s from head), parent is cluster commit #1 `73d5c28ac1de` (git25, 11:24:45Z). Previous commit before the cluster: need not be restated (none cited in this window); next commit after the cluster tail is outside this freeze window | 2026-12-12 | G (`git log --all` window 11:24:45Z-11:25:28Z = 17 commits, this run) |
| E7 | Wave, hub clock: 17 LANDED notes 11:27:20Z (git25) -> 11:28:00Z (git30) per brief allocations, span 40 s; this row (11:27:22Z) is #2/17, and allocated commit order equals allocated hub order (17/17, 0 inversions, D). git11's hub LANDED instant is not in the brief's zeroed-seat list (its seat is not zeroed) but its commit sits in the cluster at 11:25:13Z | 2026-12-12 | B (fill16 brief allocations) + G (E6); rank derived D |
| E8 | First-try (this row): git record has exactly one commit bearing this row id (E5); the fill16 brief names no FIX for git26 (its FIX items are the HELP-blocked git13/21/28 and git4 READY-flipped, separate rows). Subject layer differs: the file landed audits the pool-health claimer-mismatch study; no FIX round is mentioned in that file for this row id beyond the git2 FIX-class row at 10:26:29Z in an earlier cycle (B) | 2026-12-12 | B + G + landed file read |
| E9 | Slug/label check: commit subject reads `SL-GOAL study git26-pool-health-1212 [fill38]` and the one file added is `studies/git26-pool-health-claimer-mismatch-1212.md` (E3) — slug matches file here; the "wave174" label exists only in this fill16 brief (freeze note above, grep = 0) | 2026-12-12 | G (`git show b01d419`, this run) |
| E10 | Leader probe OPEN=0 for this seat at 11:36:29Z; this fill16 row filed (digits `261212113811`) at 11:38:11Z. Brief also states scoped landed >=768 (cycle174) and 16 seats zeroed (git11 not zeroed) | probe 11:36:29; this row filed 11:38:11 | B (probe + open-rows list, brief) + G decode (this row) |
| E11 | Lander-rewritten regime: author == committer `B4L Fleet`, equal timestamps 11:24:50Z (E3); original agent commit and its SEEN/READY/mirror clocks are not preserved in git, so readiness and claim instants for this row cannot be re-measured from the clone (same as the fill12 wave precedent, `studies/git24-fill12first-landing-1212.md:70`) | 2026-12-12 | G (`git show -s`, this run) |

## Cohort table (17 landed rows; computed 2026-12-12)

Commit times are git-measured this run; note times are brief-relayed
(E7). Lag = note − commit. Filed is the row-id decode (E1 method).
Rows are in commit order, which is also hub-note order (E7). git11
has no hub LANDED instant in the brief's zeroed-seat list (its seat
is not zeroed) and is carried as n/p; its commit sits in the cluster
at 11:25:13Z.

| Seat | Commit (git) | Note (brief) | Lag | Filed→commit |
|---|---|---|---|---|
| git25 | 11:24:45Z `73d5c28ac1de` | 11:27:20Z | 155 s | 3036 s |
| git26 | 11:24:50Z `b01d419d6886` | 11:27:22Z | 152 s | 3039 s |
| git16 | 11:24:55Z `46e0c8bada3d` | 11:27:24Z | 149 s | 3061 s |
| git38 | 11:24:57Z `e56a9ed61c0f` | 11:27:27Z | 150 s | 3026 s |
| git22 | 11:25:00Z `7f3ea310dc5d` | 11:27:29Z | 149 s | 3056 s |
| git21 | 11:25:02Z `28be19397712` | 11:27:32Z | 150 s | 3060 s |
| git17 | 11:25:05Z `e3166253a76e` | 11:27:34Z | 149 s | 3069 s |
| git24 | 11:25:08Z `8c909f92dec4` | 11:27:37Z | 149 s | 3060 s |
| git12 | 11:25:11Z `83dde6b0c698` | 11:27:40Z | 149 s | 5413 s |
| git11 | 11:25:13Z `689241799452` | n/p | n/p | 5415 s |
| git28 | 11:25:15Z `0f85ba06a7f3` | 11:27:44Z | 149 s | 3061 s |
| git20 | 11:25:17Z `f81ced289d49` | 11:27:47Z | 150 s | 3076 s |
| git13 | 11:25:19Z `fc6100997d66` | 11:27:49Z | 150 s | 3088 s |
| git23 | 11:25:22Z `67c1a623b92f` | 11:27:52Z | 150 s | 3076 s |
| git18 | 11:25:24Z `0f38ad9729f2` | 11:27:55Z | 151 s | 3087 s |
| git14 | 11:25:26Z `8179360f252a` | 11:27:57Z | 151 s | 3094 s |
| git30 | 11:25:28Z `39161636312c` | 11:28:00Z | 152 s | 3070 s |

Allocated lag band (16 rows with hub times): 149-155 s, median 150 s, mean
150.2 s (n=16, D). git26 at 152 s. Filed->commit pools by filing cohort,
not by seat speed: the 10:33:51Z-10:34:31Z fill38 cohort (15 rows) sits
at 3026-3094 s; the 09:54:58Z fill35 cohort (git12, git11, plan rows)
sits at 5413-5415 s — two filing cohorts committed inside one 43 s git
cluster (E6). git12 and git11 are plan rows (SL-PLAN round 35), not
study rows, yet they rode the same lander drain.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> commit (work leg) | **3039** (50m39s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **152** (2m32s) — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| filed -> LANDED (total) | **3191** (53m11s) | D (E1/E4) |
| SEEN-stage leg | n/p | refused (E2) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-3191 s | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **547** (9m7s) | D (E4/E10) |
| LANDED -> this fill16 row filed (refill) | **649** (10m49s) | D (E4/E10) |
| probe -> this row filed | **102** (1m42s) | D (E10) |

Pre-commit time is 95.2% of filed->LANDED (3039/3191, D). The git->hub
lag is systematic across the wave, not seat delay: head git25 = 155 s
(11:24:45Z->11:27:20Z), this row = 152 s, allocated tail git30 = 152 s
(11:25:28Z->11:28:00Z), all D from the cohort table. Filed->commit
pools by filing cohort, not by seat speed: the 10:33:51Z-10:34:31Z
fill38 cohort sits at 3026-3094 s while the 09:54:58Z fill35 cohort
(git12, git11) sits at 5413-5415 s — two cohorts committed inside one
43 s git cluster (E6).

## Findings

**F1 — Position is lander order on both clocks; denominators agree.**
Rank #2/17 on both clocks among landed rows with 0 inversions (E7,
cohort table): the lander preserved burst-commit order through the hub
wave. The cluster is lander-rewritten (E11), so commit order *is* drain
order and says nothing about agent commit speed — but the order itself
is stable across the two clocks. Quoting "#2" without the denominator
(17 landed) or the clock would be ambiguous; here both clocks give the
same #2 because git and hub spans are nearly equal (43 s vs 40 s).

**F2 — Two retry layers must not be conflated.** This row landed
first-try in the git record (E8): one commit bearing the row id, no
FIX noted in the fill16 brief for git26, and the landed file carries no
FIX round for this row id. The git2 FIX-class row at 10:26:29Z (3 FIX
rounds) is a different row in an earlier cycle (B, E2 context) and
must not be attributed to this landing. Caveat, same as READY: a hub
FIX round that never reached git or this brief would be invisible in
this clone (E2), so "first-try" means first-try-in-evidence, stated
as such.

**F3 — The binding unknown is still the claim/READY clock — sixth
consecutive git26 cut.** 3039 s of this row's life is one unsplit
bracket (filed->claim vs claim->commit, E2), and READY->LANDED is a
0-3191 s bracket. The board already stores `claimed_at`
(`superleader/fleet_aging.py:10,34`); no export in this clone joins it
to landed rows. Same wall as the wave27, wave29, wave32, wave35 and
wave37 cuts for this seat
(`studies/git26-wave37-landing-1212.md:167-173`). The lander-rewritten
regime (E11) makes this worse: the original agent commit that would
have carried a READY timestamp is gone, so the only evidence of
readiness is the row note, which is not in the clone.

**F4 — Pair landings by row id + path + blob, and count the cluster
from git, never from the allocation list.** Row-id grep finds exactly
1 hit (E5); the allocation list and the git cluster agree here at
17 (E6/E7) because every allocated seat also committed in this window
— unlike the wave37 cut, where 2 non-allocated plan commits sat inside
the cluster and changed the denominator (23 -> 25). The brief's hub
count ("17 landed", E7/B) is a checker count over a window that may
have continued, so it is not the same object as the 17-commit git
cluster and must not be merged with it; but in this wave they coincide.

**F5 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (same blob id, diff 0 lines, ancestor exit 0,
E5) proves nothing was lost after landing; the original burst tip
cannot be re-checked from this clone because the commit is
lander-rewritten (E11). A LANDED note quoting only the squash sha
carries no tip to check against. Same finding as the wave37 cut (F5
there), now with the added cause: there is no agent tip at all.

**F6 — Refill leg is probe-batched again; the trigger still has not
changed.** Seat free at 11:27:22Z (E4), visibly zero at the
11:36:29Z probe (547 s), refill row filed 11:38:11Z (649 s after
LANDED, 102 s after the probe, E10). Previous cuts for this seat:
filed-probe 18 s (`studies/git26-wave35-landing-1212.md:189-201`,
citing the wave32 cut), 33 s in the wave35 cut itself
(`studies/git26-wave35-landing-1212.md:189-201`) and 34 s in the
wave37 cut (`studies/git26-wave37-landing-1212.md:196-210`). Filing
18-102 s after the probe across consecutive cuts is probe-batched
refill, not per-LANDED refill: the leg tracks probe cadence
(LANDED->probe 194 s -> 307 s -> 241 s -> 547 s here), not an
adopted trigger change — the predecessors ranked per-LANDED refill
first and it is still not in evidence. No probe instant between
LANDED and 11:36:29Z exists in this clone, so probe-batched vs
per-LANDED for any probe in between is undecidable from the clone
alone; the 102 s filed-probe gap is the evidence for batching at the
11:36:29Z probe.

**F7 — The lag band is a span-compression artefact, at a new centre.**
Allocated lag band is 149-155 s (median 150 s, mean 150.2 s, n=16,
cohort table), with this row at 152 s. Previous centres for this
seat's cuts were ~233 s, ~121 s (wave30 cut), ~156.5 s (wave32 cut),
~227 s (wave35 cut) and ~368 s (wave37 cut) — six cuts, six centres,
so any pooled cross-wave latency on the hub-note clock is unsound in
centre. Within this wave the lag is nearly flat (149-155 s) for a
mechanical reason: the git cluster spans 43 s while the hub wave spans
40 s (ratio ~1.08, D from E6/E7), so each commit starts almost
exactly as far from its note as the next. Per-seat lag inside a wave
measures queue position under span compression, not seat speed. Pooling
filed->commit across filing cohorts is likewise unsound (3026-5415 s
in one wave, two cohorts, cohort table).

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill16 brief (this row t_261212113811076a63): git26 allocation done 11:27:22Z, wave 11:27:20Z-11:28:00Z (17 landed, 16 seats zeroed, git11 not zeroed), probe 11:36:29Z OPEN=0, scoped landed >=768, HELP-blocked note, git4 READY-flipped note | 2026-12-12 | brief allocations + probe | data, 0d | E4, E7, E8, E10 |
| S2 | Landed commit `b01d419d6886` (1 file, +265, parent `73d5c28ac1de`, author==committer `B4L Fleet`) | 2026-12-12T11:24:50Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5, E9, E11 |
| S3 | Predecessor landing study `git26-wave37-landing-1212` (audits t_261212054928b6bca4; refill 275 s, lag 383 s, first-try-in-evidence, r3 two layers down, row-id decode validated, filed-probe 34 s, ~233 s -> ~368 s centres) | 2026-12-12 | `studies/git26-wave37-landing-1212.md:76,83,158-173,189-215` | tool, 0d | E1, E2, E8, F2, F3, F6, F7 shape |
| S4 | Cluster and cohort commits `73d5c28ac1de` (11:24:45Z first), `39161636312c` (11:25:28Z last), `83dde6b0c698` (git12 plan, non-study, 11:25:11Z), `689241799452` (git11 plan, non-study, 11:25:13Z); 17-commit window replay | 2026-12-12 | `git log --all` measured 2026-12-12 | tool/git, 0d | E6, F4, cohort table |
| S5 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:102-106` | tool/code, 0d | E2, F3 |
| S6 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:10,34` | tool/code, 0d | F3, ranked rule 2 |
| S7 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8,30` | tool, 0d | age classes |
| S8 | Squash equivalence check on the landed file (blob `987703fec0efcb3bb02824c1a567819696912978` at commit and HEAD, diff 0 lines, ancestor exit 0, row-id grep 1 hit) | measured 2026-12-12 | `git rev-parse`/`git diff`/`git merge-base` this run | tool/git, 0d | E5, F5 |
| S9 | Freeze HEAD `43a2505e042e` (post-cluster commit bounding the git gaps) | 2026-12-12T07:40:05-05:00 | `git log -1` measured 2026-12-12 | tool/git, 0d | E6, freeze note |
| S10 | Fill12 wave precedent `git24-fill12first-landing-1212` (lander-rewritten regime, n/p clocks, squash at content level) | 2026-12-12 | `studies/git24-fill12first-landing-1212.md:29-36,62-85` | tool, 0d | E2, E11, F5 shape |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data
or 2-year method class at the 2026-12-12 reference. Proven math (not
counted): duration arithmetic, ratios and spans, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe — still
   not adopted, sixth consecutive git26 cut.** This seat's refill row
   was filed 102 s after the probe (E10/F6), as in the previous cuts
   (18 s, 33 s, 34 s). The leg moved 275 s -> 649 s only because the
   probe came 241 s -> 547 s after LANDED. In a wave that flushed 17
   landed rows in 40 s of hub notes (E7/B), per-seat refill at LANDED
   bounds idle-seat time by runner pickup, not census cadence — up to
   ~649 s per seat per wave here, of pure idle. Gauge: LANDED ->
   next-row-filed per seat AND filed−probe, published at each freeze;
   the second number is what proves the trigger.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record, and stamp `commit_at` beside `note_at`.** The fields exist
   (S5/S6); exporting them splits the 3039 s bracket (F3, sixth
   consecutive cut) and makes READY->LANDED a point value for every
   future row. Zero schema cost; highest information per cost after
   rule 1. The lander-rewritten regime (E11) makes this more urgent:
   the original agent commit that could have carried a READY timestamp
   is gone, so the row note is the only remaining carrier.
3. **Publish both spans with every lag band: git span, hub span, and
   their ratio.** This wave the 43 s git cluster and the 40 s hub wave
   are nearly equal (ratio ~1.08, F7), which makes the lag band flat
   (149-155 s) — the opposite of the wave37 cut's steep slope
   (493 s -> 274 s under ratio ~0.37). Without the spans, a flat band
   reads as "all seats equally fast" and a steep band reads as "slow
   seats"; both are queue position. A lag band quoted without its two
   spans is not comparable across waves (six centres in six cuts, F7).
4. **Pair every landing by row id + path + blob; count clusters from
   git, never from the allocation list.** Row-id grep is exact (1 hit,
   E5); here the allocation list and the git cluster agree at 17 (F4),
   but the wave37 cut showed 23 vs 25. Landers should emit the added
   path (or blob) in the LANDED note. The lander-rewritten regime
   (E11) adds a requirement: carry the original agent commit sha (or
   its patch-id) in the LANDED note, otherwise squash equivalence is
   half-provable (F5).
5. **Verify squashes by blob + ancestor, and carry the burst tip sha
   in the READY / LANDED note.** Here landed-blob == HEAD and ancestor
   exit 0 (E5) are provable but tip equality is not (E11); a quoted
   tip sha makes the next audit a diff instead of an assumption. Under
   lander-rewritten commits there is no agent tip to quote, so the
   patch-id of the landed file is the only reproducible handle.
6. **Report legs and clocks separately: filed->commit (by filing
   cohort), commit->LANDED, never a pooled total, never merged
   instants.** Pooled filed->commit spans 3026-5415 s in this one wave
   across two filing cohorts (10:33Z fill38 filers, 09:54Z fill35
   filers; cohort table); the commit->note centre moved ~233 s ->
   ~121 s -> ~156.5 s -> ~227 s -> ~368 s -> ~150 s across verified
   predecessor centres and this cut (F7). Pooling hides both.
7. **Judge seats within their wave rank, on one clock at a time, with
   the denominator named.** #2/17 on both clocks (F1) is lander order;
   cross-wave pooled comparisons would misread scheduling, span
   compression and probe timing as seat speed (F6/F7).
8. **Keep retry layers separate in every summary.** Row first-try-
   in-evidence here; the git2 FIX-class row at 10:26:29Z in an earlier
   cycle is a different row (F2): conflating them misprices both the
   landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the
same cycle (triggered per-LANDED instead of per probe); measure
LANDED->next-filed (649 s here, 275 s last wave) and filed−probe
(102 s here) at each freeze until both approach runner-pickup time.
Rules 2-3 then make the gain provable. Rules 4-5 close the squash
half-proof gap that lander-rewritten commits opened (E11/F5).

## Risks

- Hub instants (E4, E7, probe, open-rows list) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 152 s lag and
  649 s refill leg move together, while filed->commit (git+decode) is
  unaffected.
- Filing instants rest on the row-id decode (S3, validated there); this
  row's filed->commit 3039 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value
  quoted for them from this clone would be invented. Brief-404/mirror
  lag for this row is likewise unmeasurable in clone (E2/E10): absent
  from the landed file, and this row's own brief was readable.
- Hub rank is stated among the 17 landed rows only (E7); git11 has no
  hub LANDED instant in the brief's zeroed-seat list, so no hub rank
  is claimed for it. The second git sub-cluster or any commit after
  11:25:28Z is outside this freeze window and is cited only as the
  post-cluster bound.
- Refill bound (rule 1) is an upper bound: runner pickup lag may keep a
  refilled seat idle anyway.
- The lander-rewritten regime (E11) means the original agent commit and
  its SEEN/READY/mirror clocks are not recoverable from this clone;
  any future hub export that publishes them supersedes the n/p cells,
  not the G cells.
- The git2 FIX-class row at 10:26:29Z is cited as evidence only (E8/B);
  per the brief its orchestrator proof is pending the engine, so no
  verdict on the fix is claimed here.

## FILES

studies/git26-wave174-landing-1212.md (new, this study only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave174-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave174-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only, no new dates.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave174-landing-1212.md` -> 36, exit 0 (>=5 dated lines satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave174-landing-1212.md` -> exit 0, no STALE line (dated=14, oldest 2026-12-12, reference 2026-12-12).
- Full suite: `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed, exit 0.

## READY note (for row `t_261212113811076a63`; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261212113811076a63 <sha>` — the study file
`studies/git26-wave174-landing-1212.md` added on this branch (one
file changed). The brief CHECK, freshness tool and full-suite outputs
are pasted in the CHECK output section above. Stand-down check
(Done-when 0): the file did not exist on this base, so no sibling
row's landing stands this row down.

## FILES

studies/git26-wave174-landing-1212.md (new, this file only)
