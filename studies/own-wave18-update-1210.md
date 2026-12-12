# Own wave18 update (git17 fill19): landed 05:18:39Z, seat zero by the 00:47Z census

Date: 2026-12-12 · Seat: git17 · Row (this study): t_2612120048438fb181 · Slug: `own-wave18-update-1210`
Subject row: t_26121102220086f3cb (fill24, git17) · Evid: `263c8a5e2728`
Study date: 2026-12-12

Provenance labels: BRIEF = this row's fill19 brief allocation (hub-side, not in this clone);
GIT = git object read in this clone; DISK = file in HEAD. No BRIEF number is upgraded to measured.
Freeze times: clone HEAD `bdd9f42` measured 2026-12-12 (this run); census freeze
2026-12-12T00:47Z (BRIEF only — zero hits for `00:47Z`/`claimed55`/`claimed0`/`todo31`
in this clone, measured 2026-12-12); wave windows below are stated per evidence row.

## Label correction and slug collision (read first)

The fill19 allocation calls this seat's land a "wave18 LANDED 05:18:39Z". In-tree
evidence disagrees with the wave name, not the instant: 05:18:39Z sits inside the
20-land drain of 2026-12-11T05:18:17Z-05:19:31Z (74 s, DISK S2), which precedes
wave-18 proper (2026-12-11T05:27:27Z-05:28:19Z, 18 lands, DISK S3) by 528 s.
This update therefore treats the subject row as a drain-20 land immediately
before wave18, and says so wherever the brief's shorthand is quoted.

The same slug is also allocated in this brief to git14 (fill7 row, LANDED
05:43:54Z BRIEF) — a different subject row under one filename. Stand-down
(Done-when 0) checked 2026-12-12: the file is absent and
`git log --all -- studies/own-wave18-update-1210.md` is empty, so nothing has
landed first; this file covers only the git17 evid `263c8a5e2728` timeline and
does not merge git14's fill7 timeline. If git14's row lands first under the
same slug, the lead keeps the first landed file and this timeline is the
update appendix, not a silent overwrite.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row)

- ASKS: update my own landed timeline — fill24 row LANDED 2026-12-11T05:18:39Z
  (evid `263c8a5e2728`), seat zero by the 2026-12-12T00:47Z census (BRIEF) —
  as an evidence table (row ids + timestamps), a seat timeline table, and a
  ranked refill conclusion (first = do first). Done-when: >=5 dated sources,
  brief CHECK >=5, `git status` shows only this one studies file.
- BEST: reuse-after-audit, update only the new legs. My prior claim-to-land
  study (S1) already owns claim->mirror->SEEN->LANDED and its ranked rules;
  the drain-20 composition (S2) already owns the 05:18 wave; the zero-open
  detector (S4) already owns the seat-zero definition. The only gap this
  update fills is the post-landing leg LANDED -> wave18 -> census-zero, plus
  the wave-label correction above. No finding from S1 is re-derived.
- DATA: (a) GIT commit `263c8a5e2728` (committer 2026-12-11T05:12:37Z,
  subject row t_26121102220086f3cb) read in this clone 2026-12-12; (b) DISK
  stage and wave tables in S1-S3; (c) BRIEF census at 2026-12-12T00:47Z
  (19 seats at zero open, claimed55 -> claimed0-git, todo31) labelled BRIEF
  throughout — it has no in-clone source and is never counted here as
  measured. Intervals recomputed with python3 `datetime` on 2026-12-12.
- PLAN: (1) stand-down + slug-collision check (done above); (2) verify evid
  SHA in git and recompute every interval; (3) timeline table
  claimed -> LANDED -> wave18 start -> census; (4) rank refill rules on
  criteria stated before scoring; (5) brief CHECK, freshness check, full
  suite via checker.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  at-times and provenance; timeline intervals recomputed, not copied;
  >=5 dated sources under `## Sources`; ranked conclusion with winner R1
  first; committed diff is this studies file only (pre-existing harness
  `opencode.json` edit excluded, never staged); suite green with its last
  line in the READY note.

## Question

My fill24 row landed at 2026-12-11T05:18:39Z in the 05:18 drain, 528 s before
wave18 opened, and by the BRIEF census of 2026-12-12T00:47Z my seat held zero
open goals. What does the seat timeline look like after landing, why is
zero-open the expected state rather than a stall, and which refill rule
should run first when a landing empties a seat?

## Prior work read first

1. `tests/test_own_claim_to_land_latency_1210.py` (git17 fill15/fill24,
   2026-12-11) — my own prior study: full stage table (total 10572 s,
   mirror->SEEN 73.3-73.8%), ranked R1 "split mirror->SEEN first". This
   update extends it past LANDED; it does not redo it.
2. `tests/test_drain20_composition_1210.py` (2026-12-11) — the 05:18:17Z-
   05:19:31Z wave of 20 lands in 74 s; my row is land #8 at 05:18:39Z,
   evid `263c8a5e2728` (its E1 table). Gap: ends at landing.
3. `tests/test_own_wave18_landing_1210.py` (git22 fill17, 2026-12-11) —
   wave18 proper: 18 lands 2026-12-11T05:27:27Z-05:28:19Z (52 s). Gap:
   git22's subject row, not git17's; used here only for the window.
4. `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10) — zero-open
   definition: `todo+claimed+running = 0` per seat, computable from board
   rows alone. Gap: detector design, no post-landing timeline.
5. `studies/seat-reaccumulation-1210.md` (2026-12-11) — seats return to
   zero or two open rows as fill waves land and file; census gauges differ
   by freeze time and must be quoted with their freeze.
6. `studies/claim-lease-lifecycle-1210.md` (2026-12-11) — claim expiry
   flips `claimed -> todo` at lease lapse; a landed row leaves the open
   set entirely, which is a different transition from expiry.
7. `studies/ready-to-landed-latency-1210.md` (2026-12-10) — READY waits are
   mostly wait-for-the-next-wave; the wave is seconds, the wait is not.

## Method and limits

- Durations recomputed from the timestamps in the evidence table with
  python3 `datetime` subtraction (run in-session, 2026-12-12).
- The subject mirror time is minute-censored (2026-12-11T02:53:00Z-02:53:59Z,
  BRIEF via S1); legs touching it stay ranges, as in S1.
- The 2026-12-12T00:47Z census (19 seats at zero, claimed0-git, todo31) is
  BRIEF-only: no file in this clone states it (grep measured 2026-12-12).
  It is used to date the "seat zero" endpoint, never to attribute a cause
  (no filing, expiry, or HELP-hold for git17 is stated in the brief).
- n=1 subject row. Wave context (drain-20, wave18) is labelled DISK/BRIEF
  per S2/S3 and is not recomputed as a throughput claim here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|----------|-------------------|---------------|-------|----------------|
| E1 | Claimed | t_26121102220086f3cb (fill24, git17) | 2026-12-11T02:22:27Z | BRIEF (S1) | Stage clock starts |
| E2 | BRIEF-MIRROR (minute-censored) | t_26121102220086f3cb | 2026-12-11T02:53:00Z-02:53:59Z | BRIEF (S1) | Mirror endpoint is a 60 s range |
| E3 | SEEN (checker) | t_26121102220086f3cb | 2026-12-11T05:03:04Z | BRIEF (S1) | Final leg starts |
| E4 | Commit `263c8a5e2728`, committer 2026-12-11T05:12:37Z, ancestor read in this clone 2026-12-12 | 263c8a5e2728042ddf517595970614e03891bfb6 | 2026-12-11T05:12:37Z | GIT | Evid prefix in the brief matches this git object |
| E5 | LANDED note, evid `263c8a5e2728`, land #8 of 20 | t_26121102220086f3cb | 2026-12-11T05:18:39Z | BRIEF + DISK (S2 E1 table) | End of claim->LANDED; +22 s into the drain window |
| E6 | Drain-20 window: 20 lands in 74 s | wave of 2026-12-11 05:18Z | 2026-12-11T05:18:17Z-05:19:31Z | DISK (S2) | The wave this row actually landed in |
| E7 | Wave18 window: 18 lands in 52 s, opened after this row landed | wave of 2026-12-11 05:27Z | 2026-12-11T05:27:27Z-05:28:19Z | DISK (S3) | "Wave18" label in the brief is shorthand; E5 precedes it by 528 s |
| E8 | Census: 19 seats at zero open (git17 included), claimed55 -> claimed0-git, todo31 | fill19 census | 2026-12-12T00:47Z | BRIEF only | Seat-zero endpoint; no in-clone source, cause not stated |
| E9 | Zero-open definition: `todo+claimed+running = 0` | studies/git22-zero-open-seat-detector-1210.md | 2026-12-10 | DISK (S4) | A landed row exits the open set by definition |

## Seat timeline table (subject row t_26121102220086f3cb, seat git17)

| Stage | Instant / duration | Basis |
|-------|--------------------|-------|
| claim -> mirror | 1833-1892 s (17.3-17.9% of total) | E1 -> E2 range (S1, unchanged) |
| mirror -> SEEN | 7745-7804 s (73.3-73.8%) | E2 range -> E3 (S1, unchanged) |
| SEEN -> commit | 573 s | E3 -> E4 (GIT) |
| commit -> LANDED | 362 s | E4 -> E5 |
| claim -> LANDED (total) | 10572 s (2.94 h) | E1 -> E5, recomputed 2026-12-12 |
| LANDED -> wave18 start | 528 s (8.8 min) | E5 -> E7 start, recomputed 2026-12-12 |
| LANDED -> census freeze | 70101 s (19.47 h) | E5 -> E8, recomputed 2026-12-12 |
| Open goals at census | 0 (`todo+claimed+running = 0`) | E8 + E9 |

The first five rows are S1's table carried forward, not re-measured causes;
the last three rows are this update's new legs. Post-landing time
(70101 s) is 6.6x the entire claim->LANDED total (10572 s) — the long part
of this seat's story is after the row landed, in the interval where (per
E8, BRIEF) no refill reached git17 before the census.

## Findings

- F1 (label): the brief's "wave18 LANDED 05:18:39Z" merges two waves. E5/E6
  (DISK, S2) put the row in the 05:18 drain; E7 (DISK, S3) puts wave18 at
  05:27:27Z-05:28:19Z. Quoting the wave name without the evid SHA would
  place this row 528 s late and in the wrong 18-row batch.
- F2 (zero is the post-landing default): by E9's definition a landed row
  leaves the open set, so a seat with no further filing reads zero open at
  the next census. E8 (BRIEF) confirms git17 at zero; nothing in the brief
  states a HELP-hold or expiry for this seat, so zero here is "no refill
  recorded", not a stall and not an expiry flip (S6 distinguishes the two).
- F3 (the gap is post-landing, not in-row): claim->LANDED took 10572 s
  with the known shape from S1 (mirror->SEEN dominates). LANDED -> census
  took 70101 s. Any rule aimed at this seat's latency that starts at claim
  misses 87% of the claimed -> census-visible interval (70101 of 80673 s).
- F4 (slug collision is a filing defect, not a timeline fact): git14 and
  git17 share this slug in one brief for two different subject rows
  (05:43:54Z BRIEF vs evid `263c8a5e2728` GIT). Stand-down (Done-when 0)
  is the only guard; checked 2026-12-12 the file was absent with no git
  history, so this update proceeds for the git17 evid timeline only.

## Ranked refill rules (first = do first)

Criteria, stated before scoring: (a) addresses the 70101 s post-landing
gap, (b) evidenced on disk or in the labelled brief, (c) executable by the
leader/seat without new hub data, (d) adds no cap or quota of its own.

| Rank | Rule | Addresses | Evidence / actor |
|------|------|-----------|------------------|
| R1 | Refill a seat in the same sweep that lands its last open row: when a wave lands a seat to zero open (`todo+claimed+running = 0`, S4), file its next row before the next census, not at the next fill wave | 70101 s post-landing gap (F3) | E5/E8/E9 + kit H01 (a READY/landed row frees its seat); leader, no new data |
| R2 | Quote every wave name with its evid SHA and window: "drain-20 05:18:17Z-05:19:31Z land #8 `263c8a5e2728`", never a bare wave label | Prevents the 528 s / wrong-batch error in F1 | E5/E6/E7 on disk; leader/seat note discipline |
| R3 | Run the stand-down + slug-collision check before writing any update study: file absent, `git log --all -- <path>` empty, one seat per slug | F4 duplicate-slug risk | Measured 2026-12-12 (this file); seat before first edit |
| R4 | Publish per-seat open counts at each landing wave and at each census freeze (two gauges: open vs held/blocked), so "zero" is read at a stated freeze | Makes F2 checkable next time | S4 detector + S5 freeze discipline; leader |
| R5 | Keep S1's R1 (split mirror->SEEN with per-round stage times) for in-row latency; do not re-rank it above R1 here — it cannot address a post-landing gap | In-row 73.3-73.8% leg only | S1; checker/leader publishing |

Winner: Rule 1. The dominant interval in this seat's updated timeline is
after landing (70101 s, F3), and only R1 acts on it; R2-R4 are cheap guards
that keep the next update from inheriting F1/F4, and R5 remains the right
rule for the pre-landing leg S1 already ranked.

## What would refute this study

- A hub note showing git17 received a refill row between 2026-12-11T05:18:39Z
  and 2026-12-12T00:47Z that later expired or was blocked would falsify F2's
  "no refill recorded" reading (E8 would still hold; the cause would differ).
- A git object or note placing evid `263c8a5e2728` inside the
  05:27:27Z-05:28:19Z window would falsify F1 and the E5/E6 placement.
- The git14 row landing this same slug first would trigger Done-when 0:
  this file then stands down and survives only as an update appendix.

## Sources

| # | Source | Date | Age class | Used for |
|---|--------|------|-----------|----------|
| S1 | tests/test_own_claim_to_land_latency_1210.py (git17 prior claim-to-land study, embedded stage table) | 2026-12-11 | tool | E1-E5 stage legs; prior ranked rules |
| S2 | tests/test_drain20_composition_1210.py (05:18 drain-20 land table, land #8 = git17 evid 263c8a5e2728) | 2026-12-11 | tool | E5/E6 wave placement |
| S3 | tests/test_own_wave18_landing_1210.py (git22 wave18 window 05:27:27Z-05:28:19Z) | 2026-12-11 | tool | E7 wave18-proper window |
| S4 | studies/git22-zero-open-seat-detector-1210.md (zero-open definition `todo+claimed+running = 0`) | 2026-12-10 | tool | E9; R1/R4 gauge |
| S5 | studies/seat-reaccumulation-1210.md (per-seat holdings reform at stated census freezes) | 2026-12-11 | tool | R4 freeze discipline |
| S6 | studies/claim-lease-lifecycle-1210.md (expiry flips claimed->todo at lease lapse) | 2026-12-11 | tool | F2 expiry vs landing distinction |
| S7 | studies/ready-to-landed-latency-1210.md (READY waits are wait-for-the-next-wave) | 2026-12-10 | tool | Wave-context shape |
| S8 | Fill19 brief allocation for git17 + census statement (19 seats zero at 2026-12-12T00:47Z, claimed0-git, todo31) | 2026-12-12 | tool | E8 endpoint; BRIEF-labelled throughout |
| S9 | tools/study_freshness_check.py (60 d tool / 2 y method thresholds, Sources-section counting) | 2026-12-11 | tool | Dating gate in Check |

Tally: S1-S9 = 9 dated sources (>=5 required), all dated 2026-12-10 to
2026-12-12, inside the 60-day tool threshold at the 2026-12-12 reference
date. Proven math (interval subtraction) is any-age and not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-wave18-update-1210.md` gives >= 5.
- Dating: `python3 tools/study_freshness_check.py studies/own-wave18-update-1210.md --today 2026-12-12` exits 0.
- Suite: `python3 -m pytest -q` passes in full (no production code changed).

## FILES

- studies/own-wave18-update-1210.md (new; this file only)

## READY line

READY burst/t_2612120048438fb181 — branch above; sha and CHECK output on
the board note for row t_2612120048438fb181.
