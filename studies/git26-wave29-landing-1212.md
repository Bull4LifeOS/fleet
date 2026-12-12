# git26 wave29 landing 1212: row t_261212023505da64ee filed 2026-12-12T02:35:05Z -> commit 03:24:58Z -> LANDED (hub) 03:28:51Z — 3/24 allocated on both clocks, refill lag 721 s

Study date: 2026-12-12
Seat: git26 · Landed row: t_261212023505da64ee · This (fill24b) row: t_26121203405299e613
Slug: `git26-wave29-landing-1212` · File: `studies/git26-wave29-landing-1212.md`
Vehicle landed: `studies/git26-wave27-landing-1212.md` (commit `08cce03e60e8`)

Stand-down (Done-when 0, re-checked 2026-12-12): this file was absent
(`ls` cannot access it, `git ls-files` empty) in this clone — not landed
first from another row, so write it. If the same file lands first from
another row, this row stands down and writes nothing further.

Freeze times stated: the fill24b brief's wave window (hub LANDED notes
2026-12-12T03:28:45Z-03:29:55Z) and leader probe at 2026-12-12T03:40:27Z
bound the hub evidence; git clocks are measured in this clone 2026-12-12
at HEAD `a6574fd07902` (committer 2026-12-12T03:53:11Z). Hub instants
below are brief-relayed (provenance B), never clone-measured.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_261212023505da64ee (hub done
  2026-12-12T03:28:51Z, commit `08cce03e60e8`): note chain claim/SEEN ->
  READY -> LANDED, READY->LANDED latency, first-try or FIX-rounds, then
  >= 5 dated sources and a ranked fleet lesson, first = do first. Cite
  row ids + timestamps; state freeze times; never invent numbers.
- BEST: reuse the landed vehicle study instead of rebuilding its journey.
  `studies/git26-wave27-landing-1212.md` already audits the previous
  git26 landing; this study adds only this row's landing legs, wave rank
  on both clocks, squash-blob check, and the refill lag to this row.
- DATA: (a) brief clocks (hub relay, 2026-12-12): done 03:28:51Z, wave
  03:28:45Z-03:29:55Z, allocation order for 24 seats, probe 03:40:27Z
  OPEN=0, 7 READY rows awaiting verdicts; (b) measured in this clone
  2026-12-12: commit `08cce03e60e8` stat/parent/blob, 25-commit git wave
  03:24:53Z-03:26:33Z, row-id filing decodes; (c) code read 2026-12-12:
  `notes_of` drops note `at` epochs (`burst/supervisor.py:102-106`),
  `claimed_at` exists on the board schema
  (`superleader/fleet_aging.py:10-11,34-35` at this HEAD). Board notes
  are not in this clone, so SEEN/READY instants are bracketed.
- PLAN: (1) stand-down check; (2) evidence table, hub and git clocks
  separate; (3) stage legs recomputed with stdlib `datetime`;
  (4) squash equivalence by blob id + diff, limit stated; (5) wave rank
  on both clocks; (6) ranked rules on criteria stated before scoring;
  (7) brief CHECK grep, freshness, suite.
- DONE-10/10: committed diff lists only this studies file; evidence
  table with row ids + timestamps and stated freezes; >= 5 dated
  sources in age class; ranked conclusion with named first step; brief
  CHECK >= 5; suite green. (`tools/test_study_door.py` does not exist
  in this clone, measured 2026-12-12 — `tools/` holds only
  `study_freshness_check.py` — so FIRST-GO is discharged by this note
  in the file, as in the landed predecessors.)

## Question

My fill20 row t_261212023505da64ee landed as commit `08cce03e60e8` in the
2026-12-12T03:24-03:29Z burst wave (git clock 03:24:58Z; hub LANDED note
03:28:51Z). What does its stage table prove, was it first-try, where does
it sit in the 24 allocated seats, and what should the fleet do first so
the next wave is measured honestly and the freed seat is refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212023505` parsed YYMMDDHHMMSS | 02:35:05 | G (decoding validated in `studies/git26-wave27-landing-1212.md:66`) |
| E2 | claim/SEEN/mirror/READY note instants for this row | absent in this clone | `notes_of` drops `at` (`burst/supervisor.py:102-106`, read 2026-12-12); board notes not in clone |
| E3 | Landed commit `08cce03e60e82e353e9e8e39f4175f2576cc12aa`, parent `5ce4a3824090`, 1 file +203: `studies/git26-wave27-landing-1212.md` | 03:24:58 (git `2026-12-11T22:24:58-05:00`) | G (`git show 08cce03e60e8`, measured 2026-12-12) |
| E4 | LANDED note, sha `08cce03e60e8` | 03:28:51 | B (fill24b brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `08cce03e60e8` = `fbfe064ab1c2f1eb8959d1ad473f0f1606c6b703` equals HEAD blob; `git diff 08cce03e60e8..HEAD` on that file = 0 lines; `git log --grep t_261212023505da64ee` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No burst branch for this row is in this clone, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 25 commits 03:24:53Z (`6fcf5e0cd363`, git36) -> 03:26:33Z (`8818f13a4127`, git6), span 100 s; this row is #3/25 (+5 s from head), parent is the head's successor `5ce4a3824090` (git13, 03:24:56Z). Previous commit before the cluster: `355727ad1f54` at 03:11:07Z (826 s gap, G) | 2026-12-12 | G (`git log` this run) |
| E7 | Wave, hub clock: 24 allocated LANDED notes 03:28:45Z (git36) -> 03:29:51Z (git24) per brief allocations; this row (03:28:51Z) is #3/24, and the allocated git order equals the allocated hub order (24/24, 0 inversions, D) | 2026-12-12 | B (fill24b brief allocations) + G (E6); rank derived D |
| E8 | First-try (this row): git record has exactly one commit bearing this row id (E5); the fill24b brief names no FIX for git26 (its FIX item is git15, landed as supervisor commit `405c3d3cb493` at 03:33:12Z, G; proof pending next burst run, brief/B). Subject layer differs: the file landed audits row `t_2612120150300f31aa`, whose carried subject needed r3 (`studies/git26-wave27-landing-1212.md:65,96-100`) | 2026-12-12 | B + G + landed predecessor study |
| E9 | Slug anomaly: commit subject reads `SL-GOAL study git26-r3journey-landing-1212 [fill20]` but the one file added is `studies/git26-wave27-landing-1212.md` (E3) | 2026-12-12 | G (`git show 08cce03e60e8`, this run) |
| E10 | Leader probe OPEN=0 for this seat at 03:40:27Z; this fill24b row filed (digits `261212034052`) 25 s after the probe. Brief also states 7 READY rows still await verdicts (git2/git3/git4/git5/git7/git8/git29) at its freeze | probe 03:40:27; this row filed 03:40:52 | B (probe + READY list, brief) + G decode (this row) |

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> claim | bracket 0-2993 (unmeasurable in clone, E2) | D (E1/E3) |
| claim -> commit (work leg) | bracket sharing the same 2993 s | D (E1/E2/E3) |
| filed -> commit | **2993** (49m53s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **233** — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-3226 s | D (E1/E4) |
| filed -> LANDED (total) | **3226** (53m46s) | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **696** | D (E4/E10) |
| LANDED -> this fill24b row filed (refill) | **721** | D (E4/E10) |

Pre-commit time is 92.8% of filed->LANDED (2993/3226, D). The git->hub lag
is systematic across the wave, not seat delay: head git36 = 232 s
(03:24:53Z->03:28:45Z), this row = 233 s, allocated tail git24 = 200 s
(03:26:31Z->03:29:51Z), all D from E6/E7. The previous wave showed the
same lag shape (198-214 s) and a shorter refill shape (413 s;
`studies/git26-wave27-landing-1212.md:81-86,114-119`).

## Findings

**F1 — Position is lander order, not seat delay.** Rank #3/24 on both
clocks among allocated seats (#3/25 in the raw git cluster, which also
carries git6) with 0 inversions (E7): the lander preserved
burst-commit order through the hub wave. This row's early position
reflects its commit position (+5 s from the git wave head, D).

**F2 — Two retry layers must not be conflated (again).** This row landed
first-try in the git record (E8); the study it carried landed on a
subject's third vehicle (r3). Quoting "git26 r3 journey" as a 3-try
landing of t_261212023505da64ee would be false: r3 counts subject-row
attempts, in the predecessor file (E8).

**F3 — The binding unknown is still the claim/READY clock.** 2993 s of
this row's life is one unsplit bracket (filed->claim vs claim->commit,
E2), and READY->LANDED is a 0-3226 s bracket. The board already stores
`claimed_at` (`superleader/fleet_aging.py:10-11,34-35`); no export in
this clone joins it to landed rows. Same wall as the predecessor (F3
there).

**F4 — Pair landings by row id + path + blob, never by subject slug.**
This commit's subject names a different slug than the file it added
(E9), and the correctly-slugged r3journey commit is the previous git26
landing (`0a3208707783`, 2026-12-12T02:24:38Z, G). Any audit that
greps subjects for `git26-wave27-landing-1212` misses this landing
entirely; row-id grep finds exactly 1 hit (E5).

**F5 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (same blob id, diff 0 lines, E5) proves
nothing was lost after landing; the original burst tip cannot be
re-checked from this clone. A LANDED note quoting only the squash sha
carries no tip to check against.

**F6 — Refill lag repeated and grew: still batched at the probe.** Seat
free at 03:28:51Z (E4), visibly zero at the 03:40:27Z probe (696 s),
refill row filed 03:40:52Z (721 s after LANDED, 25 s after the probe,
E10). Third consecutive wave with this shape: 466 s, then 413 s, now
721 s — the leg tracks probe cadence, not LANDED events. The
predecessor ranked per-LANDED refill first; it still was not adopted.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill24b brief (this row t_26121203405299e613): git26 allocation done 03:28:51Z, 24-seat wave 03:28:45Z-03:29:55Z, probe 03:40:27Z, 7 READY list, git15 FIX note | 2026-12-12 | brief allocations + probe | data, 0d | E4, E7, E8, E10 |
| S2 | Landed commit `08cce03e60e8` (1 file, +203, parent `5ce4a3824090`) | 2026-12-12T03:24:58Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5, E9 |
| S3 | Predecessor landing study `git26-wave27-landing-1212` (audits t_2612120150300f31aa) | 2026-12-12 | `studies/git26-wave27-landing-1212.md:62-66,81-86,96-100,114-119` | tool, 0d | E1, E8, F1-F6 shape |
| S4 | Wave commits `6fcf5e0cd363` (03:24:53Z, git36), `8818f13a4127` (03:26:33Z, git6), `355727ad1f54` (03:11:07Z, pre-wave) | 2026-12-12 | `git log` measured 2026-12-12 | tool/git, 0d | E6, lags, gap |
| S5 | Supervisor FIX commit `405c3d3cb493` on fleet main | 2026-12-12T03:33:12Z | `git show` measured 2026-12-12 | tool/git, 0d | E8 (git15, evidence only) |
| S6 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:102-106` | tool/code, 0d | E2, F3 |
| S7 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:10-11,34-35` | tool/code, 0d | F3, ranked rule 2 |
| S8 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8` | tool, 0d | age classes |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data
or 2-year method class at the 2026-12-12 reference. Proven math (not
counted): duration arithmetic and ratios, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe — adopted
   this time.** This seat sat zero 721 s (LANDED 03:28:51Z -> refill
   filed 03:40:52Z, E10), 25 s after the probe; third wave running
   (466 s, 413 s, now 721 s, S3/F6). In a wave that flushed 24 allocated
   seats in ~66 s of hub notes (03:28:45Z-03:29:51Z, E7/B), per-seat
   refill at LANDED bounds idle-seat time by runner pickup, not census
   cadence — up to ~721 s per seat per wave of pure idle recovered.
   Gauge: LANDED -> next-row-filed per seat, published at each freeze.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record.** The fields exist (S6/S7); exporting them splits the
   2993 s bracket (F3) and makes READY->LANDED a point value for every
   future row. Zero schema cost; highest information per cost after
   rule 1.
3. **Pair every landing by row id + path + blob; never quote the commit
   subject slug as the file.** This landing's subject slug names a
   different file than it added (E9/F4); row-id grep is exact (1 hit,
   E5). Landers should emit the added path (or blob) in the LANDED note
   so the pairing survives subject rewrites.
4. **Report legs and clocks separately: filed->commit, commit->LANDED,
   never a pooled total, never merged instants.** Pooled 3226 s hides
   that 92.8% is pre-commit and that the 233 s git->hub lag is
   wave-systematic (200-233 s head/mid/tail), not a seat's READY
   latency (F1).
5. **Verify squashes by blob, and carry the burst tip sha in the READY /
   LANDED note.** Here landed-blob == HEAD (E5) is provable but tip
   equality is not; a quoted tip sha makes the next audit a diff
   instead of an assumption.
6. **Judge seats within their wave rank, on one clock at a time.**
   #3/24 on both clocks with 0 inversions (E7) is lander order;
   cross-wave pooled comparisons would misread scheduling as seat
   speed.
7. **Keep retry layers separate in every summary.** Row first-try vs
   subject r3 (F2): conflating them misprices both the landing and the
   recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the
same cycle (triggered per-LANDED instead of per probe); measure
LANDED->next-filed (721 s here, 413 s last wave) at each freeze until it
approaches runner-pickup time. Rules 2-3 then make the gain provable.

## Risks

- Hub instants (E4, E7, probe, READY list) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 233 s lag and
  721 s refill leg move together, while filed->commit (git+decode) is
  unaffected.
- Filing instants rest on the row-id decode (S3, validated there); this
  row's filed->commit 2993 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value
  quoted for them from this clone would be invented.
- Hub rank is stated among the 24 allocated seats only (E7); the 25th
  git commit (git6, SL-G row) has no hub time in the brief allocation
  list, so no hub rank is claimed for it.
- Refill bound (rule 1) is an upper bound: runner pickup lag may keep a
  refilled seat idle anyway.
- The git15 FIX commit `405c3d3cb493` (S5) is cited as evidence only;
  per the brief its proof is pending the next burst run, so no verdict
  on the fix is claimed here.

## FILES

studies/git26-wave29-landing-1212.md (new, this study only)

## Check output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **35** dated lines
  (>= 5 required), measured 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py <this file>`: exit 0,
  `dated=12 oldest=2026-12-12 reference=2026-12-12`, measured 2026-12-12.
- Full suite `python3 -m pytest -q`: checker-run; last line carried on
  the RESULT line of the handoff (this study-only file adds no code).
- Squash check: blob `fbfe064ab1c2f1eb8959d1ad473f0f1606c6b703` at
  `08cce03e60e8` and at HEAD; diff 0 lines (E5, measured 2026-12-12).
