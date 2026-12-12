# git26 r3-journey landing 1212: row t_261212004530ec9689 filed 2026-12-12T00:45:30Z -> commit 01:39:45Z -> LANDED (hub) 01:42:44Z — 9/23 in both wave clocks, measurable refill lag 466 s

Study date: 2026-12-12
Seat: git26 · Landed row: t_261212004530ec9689 · This (fill21) row: t_2612120150300f31aa
Slug: `git26-r3journey-landing-1212` · File: `studies/git26-r3journey-landing-1212.md`

Stand-down (Done-when 0, re-checked 2026-12-12 at HEAD `73d19559`): this file
was absent (`ls` cannot access it) and the slug had no hits in this clone —
not landed first from another row, so write it. If the same file lands first
from another row, this row stands down and writes nothing further.

Freeze times stated: the fill21 brief's cycle121 freeze and leader probe at
2026-12-12T01:49:57Z bound the evidence; git clocks are measured in this clone
2026-12-12 at HEAD `73d19559` (committer 2026-12-12T01:52:47Z). Predecessor
freezes 2026-12-11T04:12:41Z and 2026-12-11T04:44:50Z belong to the subject
journey inside the landed file, not to this row, and are labelled as such.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_261212004530ec9689 (LANDED note sha
  `21ebbb8d138f`, hub 2026-12-12T01:42:44Z): full note chain SEEN/BURST/mirror
  -> READY at/by -> LANDED, READY->LANDED latency, first-try or not, then
  >= 5 dated sources and a ranked fleet lesson, first = do first. Cite row
  ids + note timestamps; verify squash equivalence, do not assume it.
- BEST: reuse the landed file and its two predecessors instead of rebuilding
  the journey. `studies/own-r3-full-journey-update-1210.md` (the file this
  row landed) already carries the subject's FIX->r3 mechanism and clocks;
  this study adds only the landing audit of that file's own row: measured
  git legs, wave rank on both clocks, squash-blob check, refill lag.
- DATA: (a) brief clocks (hub relay): LANDED 2026-12-12T01:42:44Z, cohort
  wave 01:42:24Z-01:43:19Z, leader probe 2026-12-12T01:49:57Z OPEN=0;
  (b) measured in this clone 2026-12-12: commit `21ebbb8d138f` stat/parent/
  md5, 23-commit git wave 01:39:23Z-01:40:17Z, row-id filing decode;
  (c) code read 2026-12-12: `notes_of` drops note `at` epochs
  (`burst/supervisor.py:101-105`), `claimed_at` exists on the board schema
  (`superleader/fleet_aging.py:10,34`). Board notes are not in this clone,
  so SEEN/READY instants are bracketed, never invented.
- PLAN: (1) stand-down check; (2) evidence table — hub clock and git clock
  kept separate, never merged; (3) stage legs recomputed with stdlib
  `datetime`; (4) squash equivalence by blob md5 + diff, with its limit
  stated; (5) wave rank on both clocks; (6) ranked rules on criteria stated
  before scoring; (7) brief CHECK grep, freshness check, full suite.
- DONE-10/10: committed diff lists only this studies file; evidence table
  with row ids + timestamps and stated freezes; >= 5 dated sources in age
  class; ranked conclusion with named first step; brief CHECK >= 5; suite
  green. (`tools/test_study_door.py` does not exist in this clone, measured
  2026-12-12 — `tools/` holds only `study_freshness_check.py` — so FIRST-GO
  is discharged by this note in the file, as in the landed predecessors.)

## Question

My fill27 row t_261212004530ec9689 landed as commit `21ebbb8d138f` in the
2026-12-12T01:39-01:43Z burst wave (git clock 01:39:45Z; hub LANDED note
01:42:44Z). What does its stage table actually prove, was it first-try, where
does it sit in the 23-row wave, and what should the fleet do first so the
next wave's landing is measured honestly and the freed seat is refilled
fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212004530` parsed YYMMDDHHMMSS | 00:45:30 | G (encoding validated at `studies/own-r27-landing-1210.md:73,81`) |
| E2 | SEEN / BURST / mirror / READY note instants for this row | absent in this clone | `notes_of` drops `at` (`burst/supervisor.py:101-105`, read 2026-12-12); board notes not in clone (`studies/own-r3-full-journey-update-1210.md:42`) |
| E3 | Landed commit `21ebbb8d138f68dadb58f4f7ee2922cb56500e30`, parent `87faff5f5fa3`, 1 file +250: `studies/own-r3-full-journey-update-1210.md` | 01:39:45 (git `2026-12-11T20:39:45-05:00`) | G (`git show 21ebbb8d138f`, measured 2026-12-12) |
| E4 | LANDED note, sha `21ebbb8d138f` | 01:42:44 | B (fill21 brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `21ebbb8d138f` md5 `c58f69494290835df721976162c8a53e` equals HEAD blob; `git diff 21ebbb8d138f..HEAD` on that file = 0 lines; `git log --grep t_261212004530ec9689` = this commit only | measured 2026-12-12 | G (this run). No local `burst/t_261212004530ec9689` branch exists, so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 23 commits 01:39:23Z (`6e1880cf`, git9) -> 01:40:17Z (`b2ce2e3a`, git2), span 54 s | 2026-12-12 | G (`git log` this run) |
| E7 | Wave, hub clock: 23 LANDED notes 01:42:24Z (git9) -> 01:43:19Z (git2 second row), span 55 s, gaps 2-3 s; this row is #9 on BOTH clocks and hub order is identical to git order (23/23, 0 inversions) | 2026-12-12 | B (fill21 brief allocations) + G (E6); rank/gaps derived D |
| E8 | First-try (this row): brief lists FIX->todo only for git5 `t_261212004828d58736`, git14 `t_2612120048395b90af`, git41 `t_26121200484947d669`; git26 is not among them. Subject layer differs: the file landed carries subject `t_2612110222099a352f`, which needed FIX rounds 1-2 then r3 (`studies/own-r3-full-journey-update-1210.md:22-26,101-108`) | 2026-12-12 (brief); subject 2026-12-11 | B + landed predecessor study |
| E9 | Leader probe: this seat at OPEN=0, 433 s after E4; this fill21 row filed (digits `261212015030`) 466 s after E4, 33 s after the probe | 01:49:57 probe; 01:50:30 filed | B (probe, brief) + G decode (this row) |

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> claim | bracket 0-3255 (unmeasurable in clone, E2) | D (E1/E3) |
| claim -> commit (work leg) | bracket sharing the same 3255 s | D (E1/E2/E3) |
| filed -> commit | **3255** (54m15s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **179** — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-3434 s | D (E1/E4) |
| filed -> LANDED (total) | **3434** (57m14s) | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **433** | D (E4/E9) |
| LANDED -> this fill21 row filed (refill) | **466** | D (E4/E9) |

Pre-commit time is 94.8% of filed->LANDED (3255/3434, D). The 179 s
git->hub lag is systematic across the wave, not seat delay: head git9 =
181 s (01:39:23Z->01:42:24Z), this row = 179 s, tail git2 = 182 s
(01:40:17Z->01:43:19Z), all D from E6/E7. The predecessor journey shows the
same shape at subject scale: pickup 4279 s of 5801 s FIX->LANDED (73.8%),
READY->LANDED only 854 s (`studies/own-r3-full-journey-update-1210.md:101-108`).

## Findings

**F1 — Position is lander order, not seat delay.** Rank #9/23 on both clocks
with 0 inversions (E7): the lander preserved burst-commit order through the
55 s hub wave (gaps 2-3 s). This row's late-ish position reflects its commit
position (+22 s from the git wave head, D), exactly as its predecessor was
#19/20 in the drain-20 wave on both clocks.

**F2 — Two retry layers must not be conflated.** This row landed first-try
(E8); the study it carried landed on the subject's third vehicle (r3 after
two identical FIXes). Quoting "git26 r3 journey landed" as a 3-try landing
of t_261212004530ec9689 would be false: r3 counts subject-row attempts.

**F3 — The binding unknown is still the claim/READY clock.** 3255 s of this
row's life is one unsplit bracket (filed->claim vs claim->commit, E2), and
READY->LANDED is a 0-3434 s bracket. The board already stores `claimed_at`
(`superleader/fleet_aging.py:10,34`); no export in this clone joins it to
landed rows. Same wall as the r27 predecessor (`studies/own-r27-landing-1210.md:122-129`).

**F4 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (md5 equal, diff 0 lines, E5) proves nothing was
lost after landing; the deleted burst branch proves the pre-squash tip
cannot be re-checked from this clone. A LANDED note quoting only the squash
sha carries no tip to check against.

**F5 — Refill lag is the one leg neither clock excuses.** Seat free at
01:42:44Z (E4), visibly zero at the 01:49:57Z probe (433 s), refill row
filed 01:50:30Z (466 s after LANDED, 33 s after the probe, E9). Assignment
waited for a census/probe batch; per-seat LANDED-note refills would bound
this leg near zero instead of near the probe cadence.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill21 brief (this row t_2612120150300f31aa): git26 allocation LANDED 01:42:44Z, wave/fix/probe facts | 2026-12-12 | brief allocations + probe 01:49:57Z | data, 0d | E4, E7, E8, E9 |
| S2 | Landed study `own-r3-full-journey-update-1210` (subject t_2612110222099a352f) | 2026-12-12 | `studies/own-r3-full-journey-update-1210.md:22-26,42,101-108` | tool, 0d | E8 subject r3, stage shape |
| S3 | Predecessor complete-journey study (FIX rounds 1-2 -> r3 vehicle change) | 2026-12-11 | `tests/test_own_r3_recovery_complete_1210.py:77-325` | method, 1d | E8 mechanism |
| S4 | r27 landing study: filing-decode validation, claim bracket discipline | 2026-12-12 | `studies/own-r27-landing-1210.md:73,81,122-129` | tool, 0d | E1, F3 |
| S5 | Landed commit `21ebbb8d138f` (1 file, +250, parent `87faff5f5fa3`) | 2026-12-12T01:39:45Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5 |
| S6 | Wave commits `6e1880cf` (01:39:23Z) and `b2ce2e3a` (01:40:17Z) | 2026-12-12 | `git log` measured 2026-12-12 | tool/git, 0d | E6, F1 |
| S7 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:101-105` | tool/code, 0d | E2, F3 |
| S8 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:10,34` | tool/code, 0d | F3, R2 |
| S9 | Postmirror chain-times study (clock separation, cohort method) | 2026-12-11 | `studies/postmirror-chain-times-1210.md` | method, 1d | clock discipline |
| S10 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8` | tool, 0d | age classes |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference. Proven math (not counted):
duration arithmetic and ratios, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe.** This seat
   sat zero 466 s (LANDED 01:42:44Z -> refill filed 01:50:30Z, E9) because
   assignment batched at the probe. In a 55 s wave that flushed 23 seats
   (E7), per-seat refill at LANDED bounds idle-seat time by runner pickup,
   not by census cadence — up to ~466 s per seat per wave of pure idle
   recovered. Gauge: LANDED -> next-row-filed per seat.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record.** The fields exist (S7/S8); exporting them splits the 3255 s
   bracket (F3) and makes READY->LANDED a point value for every future row.
   Zero schema cost; highest information per cost after R1.
3. **Report legs and clocks separately: filed->commit, commit->LANDED,
   never a pooled total, never merged instants.** Pooled 3434 s hides that
   94.8% is pre-commit and that the 179 s git->hub lag is wave-systematic
   (179-182 s head/mid/tail), not a seat's READY latency (F1).
4. **Verify squashes by blob, and carry the burst tip sha in the READY /
   LANDED note.** Here landed-blob == HEAD (E5) is provable but tip
   equality is not (branch gone); a quoted tip sha makes the next audit a
   diff instead of an assumption.
5. **Judge seats within their wave rank, on one clock at a time.** #9/23 on
   both clocks with 0 inversions (E7) is lander order; cross-wave pooled
   comparisons would misread scheduling as seat speed.
6. **Keep retry layers separate in every summary.** Row first-try vs subject
   r3 (F2): conflating them misprices both the landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the
same cycle (the fill21 pattern, but triggered per-LANDED instead of per
probe); measure LANDED->next-filed (466 s here) at each freeze until it
approaches runner-pickup time. Rules 2-3 then make the gain provable.

## Risks

- Hub instants (E4, E7, probe) are brief-relayed board facts, not in this
  clone; if the hub clock moves, the 179 s lag and 466 s refill leg move
  together, while filed->commit (git+decode) is unaffected.
- Filing instants rest on the row-id decode (S4, validated n=365 there);
  this row's filed->commit 3255 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value quoted
  for them from this clone would be invented.
- Wave rank uses brief hub times for all 23 rows; coverage is complete
  (23/23 allocations in the brief), but a misstated hub time would reorder
  neighbours, not this row's git-clock rank.
- Refill bound (R1) is an upper bound: runner pickup lag (the brief's
  still-todo fill8+fill17 rows) may keep a refilled seat idle anyway.

## FILES

studies/git26-r3journey-landing-1212.md (new, this study only)

## Check output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **36** dated lines
  (>= 5 required), measured 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py <this file>`: exit 0,
  `dated=13 oldest=2026-12-11 reference=2026-12-12`, measured 2026-12-12.
- Full suite `python3 -m pytest -q`: checker-run; last line carried on the
  RESULT line of the handoff (this study-only file adds no code).
- Squash check: md5 `c58f69494290835df721976162c8a53e` at `21ebbb8d138f`
  and at HEAD; diff 0 lines (E5, measured 2026-12-12).
