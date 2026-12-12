# git26 wave186 landing 1212: row t_261212113811076a63 filed 2026-12-12T11:38:11Z -> commit 13:40:43Z -> LANDED (hub) 13:44:11Z — #8/19 in the 19-commit drain, #7/18 allocated on both clocks, commit->note lag 208 s, refill 227 s (191 s after the probe)

Study date: 2026-12-12
Seat: git26 · Landed (audited) row: t_261212113811076a63 · This (fill18) row: t_261212134758802d6c
Slug: `git26-wave186-landing-1212` · File: `studies/git26-wave186-landing-1212.md`
Vehicle landed by the audited row: `studies/git26-wave174-landing-1212.md` (commit `ec65d0a4a6f4ee700e4ffd3bfba92633f7b24a1e`, +386 lines, lander-rewritten)

Stand-down (Done-when 0, re-measured 2026-12-12 this run): `studies/git26-wave186-landing-1212.md`
did not exist before this round (`ls studies/ | grep wave186` = no such file; `git log --all`
grep `wave186` = 0 commits), so no sibling row landed this file first — write it. The
only wave186-named study in any worktree is the sibling `studies/git25-wave186-landing-1212.md`
(uncommitted, never pushed — session ended on a 429), used below only as a cross-check (S9).

Freeze times stated. Hub freezes (this row's fill18 brief, provenance B): the burst_lander
landed 19 git rows in the 2026-12-12T13:43:50Z-13:44:47Z window, zeroing the eighteen allocated
seats (leader probe 2026-12-12T13:44:47Z: OPEN=0 each); scoped landed >=827 (cycle186);
READY rows git20 and git11-plan may still be landing at the freeze; 10 fill16 rows claimed
BURST brief-404 (mirror lag); the git15 row's agent rc125 doors failed 13:43:35Z and stays
claimed/open for the lead (evidence only); HELP-blocked 7 still blocked (git29/git41 seats
below have separate blocked rows, git4 a READY-flipped blocked row). Repo freeze (measured
this run, provenance G): HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`, committer
2026-12-12T10:40:04-05:00 = 15:40:04Z; the 19 wave186 commits are ancestors of HEAD
(`git merge-base --is-ancestor ec65d0a4 HEAD` exit 0). This row filed at 13:47:58Z
(row-id digits `261212134758`, decode per S4) — 11 s after the wave window closed, a post-wave
refill row. All hub instants below are brief-relayed (B), never clone-measured.

Provenance key: **B** = brief-supplied hub clock (no live board read claimed); **G** = measured
in this clone this run (`git show`/`git log`/`git rev-parse`/row-id decode); **D** = stdlib
`datetime` arithmetic on the labelled inputs, recomputed this run; **NIC** = not in clone;
**n/p** = not published in the brief or this clone — never filled from a sibling.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own just-landed row t_261212113811076a63 (hub LANDED note 2026-12-12T13:44:11Z,
  sha `ec65d0a4a6f4`): its note chain claim/SEEN -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency or an honest bracket, first-try or FIX-rounds, brief-404/mirror lag
  if any, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids
  + timestamps; state freeze times; never invent numbers.
- BEST: extend the same seat's wave174 audit (`studies/git26-wave174-landing-1212.md`, landed
  by the very row audited here) instead of rebuilding the method: it proves the two-clock
  method, the row-id decode, the lander-rewritten regime and the ranked-lesson criteria, and
  it is now itself the landed artifact under audit. This study adds only: the wave186 legs,
  the drain composition (four filing cohorts in one 91 s drain), the new lag centre, the
  refill leg of this fill18 row, and the ranked lessons re-checked for adoption.
- DATA: (a) brief clocks (hub relay, 2026-12-12): audited row done 13:44:11Z, wave window
  13:43:50Z-13:44:47Z (19 landed rows, 18 seats zeroed, probe 13:44:47Z OPEN=0, scoped landed
  >=827 cycle186), fill16 brief-404 note (10 seats), git15 rc125 note, READY-landing note,
  HELP-blocked 7 note; (b) measured in this clone 2026-12-12: commit `ec65d0a4a6f4`
  (1 file, +386, parent `c3f1fb6b4c20`, author == committer `B4L Fleet` 13:40:43Z, blob
  `1a1e36797a57d7efbe1c6500ad09c0d9f36899e4` == HEAD blob, ancestor exit 0, row-id grep 1 hit),
  the 19-commit cluster 13:40:06Z-13:41:37Z, row-id filing decodes for all 19 rows, this row
  filed 13:47:58Z; (c) code read 2026-12-12: `notes_of` drops note `at` epochs
  (`burst/supervisor.py:102-106`), `claimed_at` exists on the board schema
  (`superleader/fleet_aging.py:10,34`); board notes are not in this clone, so claim/SEEN/READY
  instants are bracketed, and the lander-rewritten commit carries no agent tip.
- PLAN: (1) stand-down check (file absent -> write); (2) evidence table, hub and git clocks
  kept separate with a tier per cell; (3) wave table over both clocks with lags and work legs
  by filing cohort; (4) stage legs recomputed with stdlib `datetime`; (5) squash equivalence
  by blob id + ancestor + diff, limit stated; (6) findings; (7) ranked lessons on the
  predecessor's stated criteria, each prior winner re-checked for adoption; (8) brief CHECK
  grep, freshness tool and full suite via the checker sub-agent.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is excluded per `studies/git26-wave39-landing-1212.md:69-71`);
  evidence table with row ids + timestamps and stated freezes; >= 5 dated sources in age class;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green. `tools/test_study_door.py`
  does not exist in this clone (measured 2026-12-12 — `tools/` holds `study_freshness_check.py`
  only), so FIRST-GO is discharged by this note in the file, as in the landed predecessors.

## Question

My fill16 row t_261212113811076a63 landed as commit `ec65d0a4a6f4` in the 2026-12-12T13:40-13:44Z
burst wave (filed 11:38:11Z by row-id decode; commit 13:40:43Z; hub LANDED note 13:44:11Z).
What does its note chain prove, was it first-try, where does it sit in the 19 landed rows (and
the 19-commit drain), and what should the fleet do first so the next wave is measured honestly
and the eighteen zeroed seats are refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212113811` parsed YYMMDDHHMMSS | 11:38:11 | G (decode method validated in `studies/git26-wave37-landing-1212.md:76`) |
| E2 | claim/SEEN note instants for this row | n/p | `notes_of` drops event `at` (`burst/supervisor.py:102-106`, read 2026-12-12); board notes not in clone; branch ref `burst/t_261212113811076a63` absent locally |
| E3 | READY note (at/by/sha) for this row | n/p | same as E2; the landed commit is lander-rewritten (E11), so no agent tip carrying a READY timestamp exists |
| E4 | Landed commit `ec65d0a4a6f4ee700e4ffd3bfba92633f7b24a1e`, parent `c3f1fb6b4c20` (git17), 1 file +386 -0: `studies/git26-wave174-landing-1212.md`; author == committer `B4L Fleet`, equal timestamps | 13:40:43 (git `2026-12-12T08:40:43-05:00`) | G (`git show -s ec65d0a4`, measured 2026-12-12) |
| E5 | LANDED note, sha `ec65d0a4a6f4` | 13:44:11 | B (this row's fill18 brief, git26 allocation) — cross-checked against the sibling git25 wave186 table (S9, also B) |
| E6 | Squash check: blob at `ec65d0a4` = `1a1e36797a57d7efbe1c6500ad09c0d9f36899e4` = blob at HEAD; `git diff ec65d0a4..HEAD` on that file = 0 lines; `git merge-base --is-ancestor ec65d0a4 HEAD` exit 0; `git log --all --grep t_261212113811076a63` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No burst branch for this row is in this clone, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E7 | Wave, git clock: 19 commits 13:40:06Z (git2, `f13d8bcef99b`) -> 13:41:37Z (git25, `a963a122f71f`), span 91 s, linear (parent of `ec65d0a4` = `c3f1fb6b4c20` git17 13:40:39Z; child = `875e7ef98adc` git5 13:40:47Z). This row is #8/19 in the full cluster; the unallocated git11-plan commit sits at cluster position #2 (13:40:13Z) | 2026-12-12 | G (`git log --all` window replay, this run) |
| E8 | Wave, hub clock: 18 allocated LANDED notes 13:43:50Z (git2, first flip) -> 13:44:47Z (git25, last flip at probe time), span 57 s; this row (13:44:11Z) is #7/18 allocated; allocated commit order == allocated hub order (18/18, 0 inversions, D). git11's hub LANDED instant is not in the brief's zeroed-seat list (its seat is not zeroed) | 2026-12-12 | B (fill18 brief allocations) + G (E7); ranks derived D |
| E9 | First-try (this row): git record has exactly one commit bearing this row id (E6); the fill18 brief names no FIX for git26 (its FIX-class items are git15's rc125 doors 13:43:35Z and git4's READY-flip — separate rows, S1); the landed file `studies/git26-wave174-landing-1212.md` records one green CHECK pass for this row id: brief grep 36, freshness exit 0 (dated=14, oldest 2026-12-12), suite 5093 passed / 4 skipped / 312 xfailed (S5) | 2026-12-12 | B + G + landed file read. First-try-IN-EVIDENCE: a hub FIX round that never reached git or this brief would be invisible here (E2/E3) |
| E10 | Leader probe OPEN=0 for this seat at 13:44:47Z; this fill18 row filed (digits `261212134758`) at 13:47:58Z. Brief also states scoped landed >=827 (cycle186) and the fill16 brief-404 note (10 seats) | probe 13:44:47; this row filed 13:47:58 | B (probe + open-rows list) + G decode (this row) |
| E11 | Lander-rewritten regime: author == committer `B4L Fleet`, equal timestamps 13:40:43Z (E4); the original agent commit and its SEEN/READY/mirror clocks are not preserved in git, so readiness and claim instants for this row cannot be re-measured from the clone (same as the fill12 wave precedent cited in `studies/git24-fill12first-landing-1212.md:29-36,62-85`) | 2026-12-12 | G (`git show -s`, this run) |
| E12 | Brief-404/mirror lag for this row: no BURST brief-404 is named for the git26 seat by the fill18 brief; the landed file records a readable brief (its STUDY note DATA quotes the brief's clocks, S5). The 10-seat brief-404 count is brief-level (B) and cannot be attributed seat-by-seate from this clone | 2026-12-12 | B + landed file read; not attributed further |

## Wave table — 19 landed rows, both clocks, lags and work legs (computed 2026-12-12)

Commit times git-measured this run (G); LANDED note times brief-relayed (B); filed times row-id
decodes (G); lags and work legs stdlib `datetime` (D). Cohorts are filing-minute clusters.

| # (git) | Seat | Sha (12) | Filed (G) | Commit (G) | LANDED (B) | Lag s (D) | filed->commit s (D) |
|---:|---|---|---|---|---|---:|---:|
| 1 | git2 | f13d8bcef99b | 12:52:47 | 13:40:06 | 13:43:50 | 224 | 2839 |
| 2 | git11 (unallocated, plan) | 2f2cec373129 | 12:02:13 | 13:40:13 | n/p | n/p | 5880 |
| 3 | git23 | b469c96159df | 11:38:06 | 13:40:22 | 13:43:56 | 214 | 7336 |
| 4 | git32 | 207a33eb659a | 11:49:18 | 13:40:28 | 13:43:59 | 211 | 6670 |
| 5 | git41 | 031f743ba88b | 11:49:29 | 13:40:33 | 13:44:02 | 209 | 6664 |
| 6 | git8 | 1147bc77c38f | 11:49:08 | 13:40:36 | 13:44:05 | 209 | 6688 |
| 7 | git17 | c3f1fb6b4c20 | 11:37:58 | 13:40:39 | 13:44:07 | 208 | 7361 |
| **8** | **git26 (this seat)** | **ec65d0a4a6f4** | **11:38:11** | **13:40:43** | **13:44:11** | **208** | **7352** |
| 9 | git5 | 875e7ef98adc | 11:49:04 | 13:40:47 | 13:44:13 | 206 | 6703 |
| 10 | git44 | 344ac1f72453 | 11:49:31 | 13:40:52 | 13:44:17 | 205 | 6681 |
| 11 | git50 | 7a5cb772c373 | 11:49:41 | 13:40:59 | 13:44:19 | 200 | 6678 |
| 12 | git14 | e6c34ab44bf7 | 11:37:55 | 13:41:05 | 13:44:22 | 197 | 7390 |
| 13 | git38 | 2a0621a7e56a | 11:38:16 | 13:41:11 | 13:44:26 | 195 | 7375 |
| 14 | git29 | a46a9a7447cf | 11:49:14 | 13:41:16 | 13:44:30 | 194 | 6722 |
| 15 | git35 | 406be388d2f4 | 11:49:23 | 13:41:20 | 13:44:33 | 193 | 6717 |
| 16 | git47 | 74379697fa16 | 11:49:36 | 13:41:24 | 13:44:37 | 193 | 6708 |
| 17 | git4 | 63ba517d9c18 | 12:52:48 | 13:41:28 | 13:44:42 | 194 | 2920 |
| 18 | git43 | 18299083797e | 12:02:18 | 13:41:33 | 13:44:44 | 191 | 5955 |
| 19 | git25 | a963a122f71f | 11:38:09 | 13:41:37 | 13:44:47 | 190 | 7408 |

Derived wave numbers (D): commit-clock span 91 s (13:40:06Z-13:41:37Z, all 19); hub-note span
57 s (13:43:50Z-13:44:47Z, allocated 18); span ratio 91/57 = 1.60. Allocated lag band 190-224 s,
median 202.5 s, mean 202.3 s (n=18), falling 224 -> 190 s = 34 s over 17 gaps = 2.0 s per gap;
the single +1 s uptick is git4 (193 -> 194 s). Filing cohorts (work legs pooled by filer minute,
D): 11:37-11:38 cohort 7336-7408 s; 11:49 cohort 6664-6722 s; 12:02 cohort 5880-5955 s; 12:52
cohort 2839-2920 s — four cohorts inside one 91 s drain.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> commit (work leg, this row) | **7352** (2h02m32s) | D (E1/E4) |
| commit (git) -> LANDED (hub) | **208** (3m28s) — cross-clock lag, NOT a READY->LANDED point value | D (E4/E5) |
| filed -> LANDED (total) | **7560** (2h06m00s) | D (E1/E5) |
| claim/SEEN-stage leg | n/p | refused (E2) |
| READY -> LANDED | point value unmeasurable (E3); bracket 0-7560 s | D (E1/E5), bracket method per S10 |
| LANDED -> probe (seat visibly zero) | **36** (0m36s) | D (E5/E10) |
| LANDED -> this fill18 row filed (refill) | **227** (3m47s) | D (E5/E10) |
| probe -> this row filed | **191** (3m11s) | D (E10) |

Pre-commit time is 97.2% of filed->LANDED (7352/7560, D). The 208 s git->hub lag is systematic
across the wave, not seat delay (E8: 190-224 s, 0 inversions): the drain preserves burst-commit
order through the hub wave.

## Findings

**F1 — Rank is drain order on both clocks; the denominators differ and are named.**
#8/19 in the full git cluster, #7/18 among allocated rows on both clocks (E7/E8, D): the
unallocated git11-plan commit at cluster position 2 is why the git denominator (19) exceeds
the hub one (18). The drain order is NOT filing order: the newest filers (12:52 cohort) committed
first (git2 at 13:40:06Z) and the oldest filers (11:38 cohort) last (git25 at 13:41:37Z) — the
drain follows READY order, cutting across four filing cohorts (wave table). Quoting "#8" without
the clock and denominator would be ambiguous; here both clocks agree at #7/18 allocated because
git and hub spans compress alike (ratio 1.60, F7).

**F2 — First-try-in-evidence; the retry layers stay separate.** One commit bearing this row id,
no FIX for git26 in the brief, and one green CHECK pass inside the landed file (E9): this row
landed first-try in evidence. The fill18 brief's FIX-class items are different rows — git15's
rc125 door failures at 13:43:35Z (evidence only, stays claimed/open for the lead), git4's
READY-flipped blocked row, and the HELP-blocked 7 (git29/git41 seats hold separate blocked
rows). A hub FIX round that never reached git or the brief would be invisible in this clone
(E2/E3), so "first-try" is stated as first-try-in-evidence, as in every predecessor cut.

**F3 — The binding unknown is still the claim/READY clock — seventh consecutive git26 cut.**
The 7352 s work leg is one unsplit bracket (filed->claim vs claim->commit vs mirror wait, E2),
and READY->LANDED is a 0-7560 s bracket (E3). The board already stores `claimed_at`
(`superleader/fleet_aging.py:10,34`); no export in this clone joins it to landed rows. The
lander-rewritten regime (E11) makes this worse: the original agent commit that would have
carried a READY timestamp is gone, so the row note is the only remaining carrier. Same wall as
the wave27/29/32/35/37/39/174 cuts for this seat (S6).

**F4 — Count the cluster from git, never from the allocation list.** Row-id grep finds exactly
1 hit (E6); the allocation list carries 18 seats while the git cluster carries 19 commits — the
denominators differ here because an unallocated git11-plan commit (12:02:13Z filer) sits at
cluster position 2 and has no hub LANDED instant in the brief's zeroed-seat list (E7/E8). In the
wave174 cut the two counts coincided at 17; in the wave37 cut they were 23 vs 25. The brief's
"19 landed rows" (B) is a checker count over a window and is not the same object as the
19-commit git cluster, but in this wave they coincide.

**F5 — Squash equivalence is half-provable here, and the half matters.** Landed blob == HEAD
blob (same blob id `1a1e36797a57d7efbe1c6500ad09c0d9f36899e4`, diff 0 lines, ancestor exit 0,
E6) proves nothing was lost after landing; the original burst tip cannot be re-checked because
the commit is lander-rewritten (E11). A LANDED note quoting only the squash sha carries no tip
to check against — same finding as the wave37 and wave174 cuts, with the same cause.

**F6 — Refill is probe-batched again — eighth consecutive cut, trigger still unchanged.**
Seat free at 13:44:11Z (E5), probe at 13:44:47Z (36 s later, riding the wave tail), refill row
filed 13:47:58Z (227 s after LANDED, 191 s after the probe, E10). The leg improved 649 s -> 227 s
only because LANDED->probe collapsed 547 s -> 36 s; the filed−probe gap (102 s -> 191 s) still
shows a census-batched filing, not a per-LANDED trigger. No probe instant between LANDED and
13:44:47Z exists in this clone, so any intermediate probe is undecidable here; the 191 s
filed−probe gap is the batching signature at this freeze.

**F7 — The lag band is span compression at a new centre — eighth centre in eight cuts.**
The 91 s git cluster vs the 57 s hub wave (ratio 1.60) stretches the git clock 1.6x the hub
clock, so each later commit sits closer to its note: the band falls 2.0 s per gap (224 -> 190 s,
wave table), median 202.5 s. Centres for this seat's verified cuts: ~180 s (wave27, band
179-182), ~206 s (wave29, 198-214), ~121 s (wave30, cited in wave32), 156.5 s (wave32), 227 s
(wave35), 368 s (wave37), ~150 s (wave174), 202.5 s (wave186) — eight cuts, eight centres (S6).
Any pooled cross-wave latency on the hub-note clock is unsound in centre; within a wave, per-seat
lag measures queue position under compression, not seat speed. Ratios across cuts were ~0.37
(steep band, wave37), ~1.08 (flat, wave174) and 1.60 (falling, this wave) — the band's shape is
the ratio, published or not.

**F8 — The work leg is cohort queue time, not seat effort — and the mirror lag is the price.**
Four filing cohorts (11:37-11:38, 11:49, 12:02, 12:52) carried work legs 7336-7408 s,
6664-6722 s, 5880-5955 s and 2839-2920 s respectively, yet all nineteen rode one 91 s drain
(wave table): filed->commit pools by filing cohort, monotone in filing time. This brief sizes a
study row at 15-60 min (B, S1); the observed leg for the 11:38 cohort is ~2h03m, and the audited
row is a fill16-cycle row (commit subject suffix `[fill16]`) whose wave only drained after the
fill16 brief-404 mirror lag the brief itself reports for 10 seats (B, E12). Pooled filed->commit
would rank the newest filers "fastest seats"; the honest split needs the claim/READY export
(F3), not a new meter on the same bracket.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill18 brief (t_261212134758802d6c): git26 allocation done 13:44:11Z, wave 13:43:50Z-13:44:47Z (19 landed, 18 seats zeroed, probe 13:44:47Z OPEN=0, scoped landed >=827 cycle186), fill16 brief-404 note (10 seats), git15 rc125 13:43:35Z, READY-landing note (git20/git11-plan), HELP-blocked 7 | 2026-12-12 | brief allocations + probe | data, 0d | E5, E8, E9, E10, E12, F8 |
| S2 | Landed commit `ec65d0a4a6f4ee700e4ffd3bfba92633f7b24a1e` (1 file, +386 -0, parent `c3f1fb6b4c20`, author == committer `B4L Fleet` 13:40:43Z, blob `1a1e36797a57d7efbe1c6500ad09c0d9f36899e4`) | 2026-12-12T13:40:43Z | `git show` measured 2026-12-12 | tool/git, 0d | E4, E6, E11 |
| S3 | Wave186 git cluster replay: 19 commits 13:40:06Z-13:41:37Z, linear, ancestors of freeze HEAD `a578f34023ba` (committer 2026-12-12T15:40:04Z) | 2026-12-12 | `git log --all` measured 2026-12-12 | tool/git, 0d | E6, E7, wave table |
| S4 | Row-id filing decode (YYMMDDHHMMSS): this row 13:47:58Z; audited row 11:38:11Z; 18 siblings | 2026-12-12 | method stated in `studies/drain20-order-1210.md:133`, validated for this seat in `studies/git26-wave37-landing-1212.md:76` | method, 2y | E1, E10, wave table |
| S5 | Landed payload `studies/git26-wave174-landing-1212.md` (the audited row's own study): brief CHECK grep 36, freshness exit 0 (dated=14, oldest 2026-12-12), suite 5093 passed / 4 skipped / 312 xfailed; lander-rewritten regime and n/p-clock findings | 2026-12-12 | `studies/git26-wave174-landing-1212.md:371-373,86-96` | tool, 0d | E9, E12, F2, F3, F5 |
| S6 | Predecessor landing studies for this seat: wave27 (refill 413 s), wave29 (721 s), wave32 (156.5 s centre), wave35 (227 s), wave37 (368 s), wave39 (refill 387 s, NIC git side), wave174 (~150 s centre, refill 649 s, ranked criteria) | 2026-12-12 | `studies/git26-wave{27,29,32,35,37,39,174}-landing-1212.md` | tool, 0d | F3, F6, F7 lineage and shapes |
| S7 | Code read: `notes_of` drops event `at` epochs; `claimed_at` on the board row schema | read 2026-12-12 | `burst/supervisor.py:102-106`; `superleader/fleet_aging.py:10,34` | tool/code, 0d | E2, E3, F3, ranked rule 2 |
| S8 | Study dating spec (tool 60d / method 2y, reference date from the Study date line) | read 2026-12-12 | `tools/study_freshness_check.py:4-8,30` | tool, 0d | age classes |
| S9 | Sibling wave186 table (same 19 rows, both clocks, lags 190-224 s, median 202.5 s) in worktree `t_261212134756c3c597` — uncommitted and unpushed (session ended on a 429); cross-check of S1/E8 only | 2026-12-12 | `studies/git25-wave186-landing-1212.md:167-185` (worktree read) | data, 0d (B) | E8 cross-check |
| S10 | Method for READY->LANDED as an honest bracket when note seconds are unpublished | 2026-12-12 | `studies/ready-to-landed-latency-1210.md` (methods-before-numbers gate) | method, 2y | E3, stage table |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-12 reference. Proven math (not counted): duration arithmetic, spans,
ratios, medians — any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as the wave174 cut, S6): recoverable seconds on the next
similar wave first, then measurability of the claim, then comparability across waves. A lesson
this evidence cannot support scores last. Every prior winner is re-checked for adoption.

1. **Refill on the LANDED note, not on the census probe — still not adopted, eighth consecutive
   git26 cut.** This seat's refill row was filed 191 s after the 13:44:47Z probe and 227 s after
   its own LANDED note (E10/F6), as in every predecessor (filed−probe 25 s, 18 s, 33 s, 34 s,
   41 s, 102 s, now 191 s, S6). The leg improved 649 s -> 227 s only because LANDED->probe
   collapsed 547 s -> 36 s. In a wave that flushed 19 rows through a 91 s drain, per-seat refill
   at LANDED bounds idle-seat time by runner pickup, not census cadence — up to ~227 s per seat
   per wave here, of pure idle, and 227 s x 18 seats this wave. Gauge: LANDED -> next-row-filed
   per seat AND filed−probe, published at each freeze; the second number is what proves the
   trigger.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done record, and stamp
   `commit_at` beside `note_at` — seventh consecutive cut.** The fields exist (S7); exporting
   them splits the 7352 s bracket (F3, eighth cut) into work vs wait and prices the fill16
   brief-404 mirror lag the brief reports for 10 seats (S1/E12) — the difference between the
   brief's 15-60 min study estimate and the observed ~2h03m leg (F8). Zero schema cost; highest
   information per cost after rule 1. The lander-rewritten regime (E11) makes this urgent: the
   row note is the only remaining carrier of readiness.
3. **Report filed->commit by filing cohort, never pooled.** This wave's four cohorts (2839 /
   5880-5955 / 6664-6722 / 7336-7408 s) rode one 91 s drain (F8, wave table); a pooled leg
   would rank the newest filers "fastest" and hide the mirror wait that dominates the oldest.
4. **Publish both spans with every lag band: git span, hub span, ratio.** 91 s vs 57 s, ratio
   1.60, band falling 2.0 s/gap (F7) — against ~0.37 (steep, wave37) and ~1.08 (flat, wave174).
   A band quoted without its two spans reads as seat speed; it is queue position. Eight centres
   in eight verified cuts (F7).
5. **Pair every landing by row id + path + blob; count clusters from git, never from the
   allocation list.** Row-id grep is exact (1 hit, E6); here allocation (18 seats) and cluster
   (19 commits) differ by the unallocated git11-plan commit (F4). Landers should emit the added
   path (or blob) in the LANDED note, and under lander-rewritten commits carry the original
   agent commit sha or its patch-id (F5), otherwise squash equivalence stays half-provable.
6. **Verify squashes by blob + ancestor + diff.** Landed blob == HEAD blob, diff 0 lines,
   ancestor exit 0 (E6) is the provable half; a quoted tip sha would make the next audit a diff
   instead of an assumption (F5).
7. **Keep retry layers separate in every summary.** This row first-try-in-evidence (E9); git15's
   rc125 doors, git4's READY-flip and the HELP-blocked 7 are different rows (F2) — conflating
   them misprices both the landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable step: when a LANDED note
posts, file/assign that seat's next row in the same cycle (triggered per-LANDED instead of per
probe); measure LANDED->next-filed (227 s here, 649 s last wave) and filed−probe (191 s here)
at each freeze until both approach runner-pickup time. Rules 2-3 then make the gain provable.
Rules 5-6 close the squash half-proof gap that lander-rewritten commits opened (E11/F5).

## Risks

- Hub instants (E5, E8, probe, open-rows list) are brief-relayed board facts, not in this clone;
  if the hub clock moves, the 208 s lag and the 227 s refill leg move together, while
  filed->commit (git + decode) is unaffected.
- Filing instants rest on the row-id decode (S4, validated for this seat in S6); every
  filed->commit and refill leg inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value quoted for them from this
  clone would be invented. Brief-404/mirror lag for THIS row is unmeasurable in clone (E12);
  the 10-seat count is brief-level (B) and is not attributed seat-by-seat.
- Hub rank is stated among the 18 allocated rows only (E8); git11 has no hub LANDED instant in
  the brief's zeroed-seat list, so no hub rank is claimed for it and none is interpolated.
- The git25 sibling table (S9) is an uncommitted worktree file that may not survive; it is used
  only as a cross-check of S1, and nothing here rests on it alone.
- Refill bound (rule 1) is an upper bound: runner pickup lag may keep a refilled seat idle
  anyway.
- The lander-rewritten regime (E11) means the original agent commit and its SEEN/READY/mirror
  clocks are not recoverable from this clone; any future hub export that publishes them
  supersedes the n/p cells, not the G cells.
- The pre-existing harness edit to `opencode.json` (present at freeze, model/provider config,
  untouched by this row) is excluded from the commit per `studies/git26-wave39-landing-1212.md:69-71`;
  `git status --porcelain` after this row's commit shows that file only, plus nothing of mine.

## FILES

studies/git26-wave186-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave186-landing-1212.md`
  (floor >= 5 for Done-when 1; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave186-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added.

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only, no new dates.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave186-landing-1212.md` -> 36, exit 0 (>=5 dated lines satisfied; re-measured on the final file after the READY-note sha line was recorded — that line carries one more date).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave186-landing-1212.md` -> exit 0, no STALE line (dated=15, oldest=2026-12-12, reference=2026-12-12).
- Full suite: `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 76.33s (0:01:16), exit 0.
- `git status --porcelain` pre-commit: ` M opencode.json` (harness config edit present at freeze,
  excluded per the wave39 precedent) and `?? studies/git26-wave186-landing-1212.md`; only the
  studies file is staged and committed by this row.

## READY

READY: branch `burst/t_261212134758802d6c`; tip sha on the row note (supervisor pushes; the
lander rewrites it on landing, E11). One new file: `studies/git26-wave186-landing-1212.md`.
This file was added in commit `d90438d54dd02f6d9a3584b3c3747f65c0b62c7f` (measured 2026-12-12
after that commit; the branch tip at READY is quoted on the row note at push). The brief CHECK,
freshness tool and full-suite outputs are pasted in the CHECK output section above and go on
the row note with the READY, per Done-when 3.

## FILES

studies/git26-wave186-landing-1212.md (new — this file only)