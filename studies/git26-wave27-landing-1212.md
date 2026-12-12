# git26 wave27 landing 1212: row t_2612120150300f31aa filed 2026-12-12T01:50:30Z -> commit 02:24:38Z -> LANDED (hub) 02:28:12Z — 11/20 in both clocks, refill lag 413 s again

Study date: 2026-12-12
Seat: git26 · Landed row: t_2612120150300f31aa · This (fill20) row: t_261212023505da64ee
Slug: `git26-wave27-landing-1212` · File: `studies/git26-wave27-landing-1212.md`
Vehicle landed: `studies/git26-r3journey-landing-1212.md` (commit `0a3208707783`)

Stand-down (Done-when 0, re-checked 2026-12-12): this file was absent
(`ls` cannot access it) and the slug had no hits in this clone — not landed
first from another row, so write it. If the same file lands first from
another row, this row stands down and writes nothing further.

Freeze times stated: the fill20 brief's cycle125 freeze and leader probe at
2026-12-12T02:34:33Z bound the hub evidence; git clocks are measured in this
clone 2026-12-12 at HEAD `a6c08562` (committer 2026-12-12T02:53:28Z). Hub
instants below are brief-relayed (provenance B), never clone-measured.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit my own landed row t_2612120150300f31aa (hub done 2026-12-12T02:28:12Z,
  commit `0a3208707783`): note chain claim/SEEN -> READY -> LANDED, READY->LANDED
  latency, first-try or FIX-rounds, then >= 5 dated sources and a ranked fleet
  lesson, first = do first. Cite row ids + timestamps; verify squash equivalence.
- BEST: reuse the landed vehicle study instead of rebuilding its journey.
  `studies/git26-r3journey-landing-1212.md` already carries the subject r3
  mechanism; this study adds only the landing audit of that vehicle's own row:
  measured git legs, wave rank on both clocks, squash-blob check, refill lag.
- DATA: (a) brief clocks (hub relay): done 2026-12-12T02:28:12Z, 25-row wave
  02:27:41Z-02:28:38Z (57 s), probe 02:34:33Z OPEN=0; (b) measured in this clone
  2026-12-12: commit `0a3208707783` stat/parent/blob, 25-commit git wave
  02:24:12Z-02:25:20Z (68 s), row-id filing decode; (c) code read 2026-12-12:
  `notes_of` drops note `at` epochs (`burst/supervisor.py:100-104`),
  `claimed_at` exists on the board schema (`superleader/fleet_aging.py:10,34`).
  Board notes are not in this clone, so SEEN/READY instants are bracketed.
- PLAN: (1) stand-down check; (2) evidence table, hub and git clocks separate;
  (3) stage legs recomputed with stdlib `datetime`; (4) squash equivalence by
  blob id + diff, limit stated; (5) wave rank on both clocks; (6) ranked rules
  on criteria stated before scoring; (7) brief CHECK grep, freshness, suite.
- DONE-10/10: committed diff lists only this studies file; evidence table with
  row ids + timestamps and stated freezes; >= 5 dated sources in age class;
  ranked conclusion with named first step; brief CHECK >= 5; suite green.
  (`tools/test_study_door.py` does not exist in this clone, measured 2026-12-12
  — `tools/` holds only `study_freshness_check.py` — so FIRST-GO is discharged
  by this note in the file, as in the landed predecessors.)

## Question

My fill21 row t_2612120150300f31aa landed as commit `0a3208707783` in the
2026-12-12T02:24-02:28Z burst wave (git clock 02:24:38Z; hub LANDED note
02:28:12Z). What does its stage table prove, was it first-try, where does it
sit in the 25-row wave, and what should the fleet do first so the next wave
is measured honestly and the freed seat is refilled fast?

## Evidence table

| # | Event | Instant (2026-12-12, Z) | Provenance |
|---|---|---|---|
| E1 | Landed row filed, row-id digits `261212015030` parsed YYMMDDHHMMSS | 01:50:30 | G (decoding validated in `studies/git26-r3journey-landing-1212.md:63`) |
| E2 | claim/SEEN/mirror/READY note instants for this row | absent in this clone | `notes_of` drops `at` (`burst/supervisor.py:100-104`, read 2026-12-12); board notes not in clone |
| E3 | Landed commit `0a3208707783b743c04c8177bae44e770aaf8b7f`, parent `6a799f78f902`, 1 file +207: `studies/git26-r3journey-landing-1212.md` | 02:24:38 (git `2026-12-11T21:24:38-05:00`) | G (`git show 0a3208707783`, measured 2026-12-12) |
| E4 | LANDED note, sha `0a3208707783` | 02:28:12 | B (fill20 brief, git26 allocation, 2026-12-12) |
| E5 | Squash check: blob at `0a3208707783` = `94a9d3ea2c2a672c12358b0e197c60ccd2557b78` equals HEAD blob; `git diff 0a3208707783..HEAD` on that file = 0 lines; `git log --grep t_2612120150300f31aa` = this commit only (1 hit) | measured 2026-12-12 | G (this run). No `burst/t_2612120150300f31aa` branch exists (`git branch -a` grep empty), so equality against the original burst tip is NOT verifiable here — only landed-blob vs HEAD |
| E6 | Wave, git clock: 25 commits 02:24:12Z (`dc13aadd`, git13) -> 02:25:20Z (`e89b71a9`, git2), span 68 s; this row is #14/25 | 2026-12-12 | G (`git log` this run) |
| E7 | Wave, hub clock: 25 LANDED notes 02:27:41Z (git13) -> 02:28:38Z (git2), span 57 s (brief); among the 20 fill20-allocated seats this row is #11/20, and the allocated git order equals the allocated hub order (20/20, 0 inversions, D) | 2026-12-12 | B (fill20 brief allocations) + G (E6); rank/gaps derived D |
| E8 | First-try (this row): brief lists FIX recovery only for git5 among still-READY rows and no FIX for git26; git record has exactly one commit bearing this row id (E5). Subject layer differs: the file landed carries subject `t_2612110222099a352f`, which needed FIX rounds 1-2 then r3 (`studies/git26-r3journey-landing-1212.md:101-104`) | 2026-12-12 (brief+git); subject 2026-12-11 | B + G + landed predecessor study |
| E9 | Leader probe OPEN=0 for this seat; this fill20 row filed (digits `261212023505`) 32 s after the probe | 02:34:33 probe; 02:35:05 filed | B (probe, brief) + G decode (this row) |

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> claim | bracket 0-2048 (unmeasurable in clone, E2) | D (E1/E3) |
| claim -> commit (work leg) | bracket sharing the same 2048 s | D (E1/E2/E3) |
| filed -> commit | **2048** (34m08s) | D (E1/E3) |
| commit (git) -> LANDED (hub) | **214** — cross-clock lag, NOT a READY->LANDED point value | D (E3/E4) |
| READY -> LANDED | point value unmeasurable (E2); bracket 0-2262 s | D (E1/E4) |
| filed -> LANDED (total) | **2262** (37m42s) | D (E1/E4) |
| LANDED -> probe (seat visibly zero) | **381** | D (E4/E9) |
| LANDED -> this fill20 row filed (refill) | **413** | D (E4/E9) |

Pre-commit time is 90.5% of filed->LANDED (2048/2262, D). The git->hub lag
is systematic across the wave, not seat delay: head git13 = 209 s
(02:24:12Z->02:27:41Z), this row = 214 s, tail git2 = 198 s
(02:25:20Z->02:28:38Z), all D from E6/E7. The previous wave showed the same
shape and the same refill shape: lag 179-182 s, refill 466 s
(`studies/git26-r3journey-landing-1212.md:86-91,118-122`).

## Findings

**F1 — Position is lander order, not seat delay.** Rank #11/20 on both clocks
among allocated seats (#14/25 in the raw git cluster, which also carries 4
plan rows and git1) with 0 inversions (E7): the lander preserved
burst-commit order through the 57 s hub wave. This row's mid-wave position
reflects its commit position (+26 s from the git wave head, D).

**F2 — Two retry layers must not be conflated (again).** This row landed
first-try in the git record (E8); the study it carried landed on the
subject's third vehicle (r3 after two identical FIXes). Quoting "git26 r3
journey" as a 3-try landing of t_2612120150300f31aa would be false: r3
counts subject-row attempts.

**F3 — The binding unknown is still the claim/READY clock.** 2048 s of this
row's life is one unsplit bracket (filed->claim vs claim->commit, E2), and
READY->LANDED is a 0-2262 s bracket. The board already stores `claimed_at`
(`superleader/fleet_aging.py:10,34`); no export in this clone joins it to
landed rows. Same wall as the predecessor study (F3 there).

**F4 — Squash equivalence is half-provable here, and the half matters.**
Landed blob == HEAD blob (same blob id, diff 0 lines, E5) proves nothing was
lost after landing; the deleted burst branch proves the pre-squash tip
cannot be re-checked from this clone. A LANDED note quoting only the squash
sha carries no tip to check against.

**F5 — Refill lag repeated: batched at the probe, not at LANDED.** Seat free
at 02:28:12Z (E4), visibly zero at the 02:34:33Z probe (381 s), refill row
filed 02:35:05Z (413 s after LANDED, 32 s after the probe, E9). This is the
second consecutive wave with the same shape (466 s last wave). The
predecessor study ranked per-LANDED refill first; wave27 shows it was not
adopted, so the idle leg simply repeated one probe cadence later.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill20 brief (this row t_261212023505da64ee): git26 allocation done 02:28:12Z, 25-row/57 s wave, probe 02:34:33Z, READY/FIX lists | 2026-12-12 | brief allocations + probe | data, 0d | E4, E7, E8, E9 |
| S2 | Landed commit `0a3208707783` (1 file, +207, parent `6a799f78f902`) | 2026-12-12T02:24:38Z | `git show` measured 2026-12-12 | tool/git, 0d | E3, E5 |
| S3 | Predecessor landing study `git26-r3journey-landing-1212` (audits subject t_2612110222099a352f) | 2026-12-12 | `studies/git26-r3journey-landing-1212.md:63,86-91,101-104,118-122` | tool, 0d | E1, E8, F1-F5 shape |
| S4 | Wave commits `dc13aadd` (02:24:12Z, git13) and `e89b71a9` (02:25:20Z, git2) | 2026-12-12 | `git log` measured 2026-12-12 | tool/git, 0d | E6, lags |
| S5 | `notes_of` drops event `at` epochs | read 2026-12-12 | `burst/supervisor.py:100-104` | tool/code, 0d | E2, F3 |
| S6 | Board row time keys incl. `claimed_at` | read 2026-12-12 | `superleader/fleet_aging.py:10,34` | tool/code, 0d | F3, ranked rule 2 |
| S7 | Study dating spec (tool 60d / method 2y) | read 2026-12-12 | `tools/study_freshness_check.py:4-8` | tool, 0d | age classes |
| S8 | Subject r3 study `own-r3-full-journey-update-1210` (FIX rounds 1-2 -> r3) | 2026-12-12 | via S3 `:101-104` | tool, 0d | E8 layer separation |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference. Proven math (not counted):
duration arithmetic and ratios, any age.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar
wave first, then measurability of the claim, then comparability across
waves. A lesson this evidence cannot support scores last.

1. **Refill on the LANDED note, not on the next census/probe — adopted this
   time.** This seat sat zero 413 s (LANDED 02:28:12Z -> refill filed
   02:35:05Z, E9), 32 s after the probe, exactly as last wave's 466 s.
   In a 57 s wave that flushed 25 seats (E7), per-seat refill at LANDED
   bounds idle-seat time by runner pickup, not census cadence — up to
   ~413 s per seat per wave of pure idle recovered, twice now unrecovered.
   Gauge: LANDED -> next-row-filed per seat, published at each freeze.
2. **Export `claimed_at` and note `at` epochs beside every LANDED/done
   record.** The fields exist (S5/S6); exporting them splits the 2048 s
   bracket (F3) and makes READY->LANDED a point value for every future row.
   Zero schema cost; highest information per cost after rule 1.
3. **Report legs and clocks separately: filed->commit, commit->LANDED,
   never a pooled total, never merged instants.** Pooled 2262 s hides that
   90.5% is pre-commit and that the 214 s git->hub lag is wave-systematic
   (198-214 s head/mid/tail), not a seat's READY latency (F1).
4. **Verify squashes by blob, and carry the burst tip sha in the READY /
   LANDED note.** Here landed-blob == HEAD (E5) is provable but tip
   equality is not (branch gone); a quoted tip sha makes the next audit a
   diff instead of an assumption.
5. **Judge seats within their wave rank, on one clock at a time.** #11/20 on
   both clocks with 0 inversions (E7) is lander order; cross-wave pooled
   comparisons would misread scheduling as seat speed.
6. **Keep retry layers separate in every summary.** Row first-try vs subject
   r3 (F2): conflating them misprices both the landing and the recovery.

**Winner: rule 1 first — refill at the LANDED note.** First executable
step: when a LANDED note posts, file/assign that seat's next row in the same
cycle (triggered per-LANDED instead of per probe); measure LANDED->next-filed
(413 s here, 466 s last wave) at each freeze until it approaches
runner-pickup time. Rules 2-3 then make the gain provable.

## Risks

- Hub instants (E4, E7, probe) are brief-relayed board facts, not in this
  clone; if the hub clock moves, the 214 s lag and 413 s refill leg move
  together, while filed->commit (git+decode) is unaffected.
- Filing instants rest on the row-id decode (S3, validated there); this
  row's filed->commit 2048 s inherits that proxy status.
- READY->LANDED and claim legs are brackets (F3) — any point value quoted
  for them from this clone would be invented.
- Wave rank uses brief hub times for the 20 allocated seats plus the brief's
  25-row span; the 5 non-allocated git commits (4 plan rows, git1) have no
  hub times in the brief, so hub rank is stated among allocated seats only.
- Refill bound (rule 1) is an upper bound: runner pickup lag (the brief's
  still-todo fill24 rows) may keep a refilled seat idle anyway.

## FILES

studies/git26-wave27-landing-1212.md (new, this study only)

## Check output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **32** dated lines
  (>= 5 required), measured 2026-12-12.
- Freshness `python3 tools/study_freshness_check.py <this file>`: exit 0,
  `dated=11 oldest=2026-12-12 reference=2026-12-12`, measured 2026-12-12.
- Full suite `python3 -m pytest -q`: checker-run; last line carried on the
  RESULT line of the handoff (this study-only file adds no code).
- Squash check: blob `94a9d3ea2c2a672c12358b0e197c60ccd2557b78` at
  `0a3208707783` and at HEAD; diff 0 lines (E5, measured 2026-12-12).
