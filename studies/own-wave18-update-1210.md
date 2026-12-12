# Own wave18 update (git17 fill19): landed 05:18:39Z, seat zero by the 00:47Z census

Date: 2026-12-12 · Seat: git17 · Row (this study): t_2612120048438fb181 · Slug: `own-wave18-update-1210`
Subject row: t_26121102220086f3cb (fill24, git17) · Evid: `263c8a5e2728`
Study date: 2026-12-12

Provenance labels: BRIEF = this row's fill19 brief allocation (hub-side, not in this clone);
GIT = git object read in this clone; DISK = file in HEAD. No BRIEF number is upgraded to measured.
Freeze times: clone HEAD `bdd9f42` measured 2026-12-12 (git17 run); rebase freeze
origin/main `73d1955` measured 2026-12-12 (git14 rebase round, appendix below); census freeze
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
05:43:54Z BRIEF) — a different subject row under one filename. Originally
checked 2026-12-12 (file absent, no git history); since then this git17
version landed first on origin/main (`16ffac0`, in `73d1955`). Resolution on
the git14 rebase round (burst_lander FIX, 2026-12-12): git17's file above
stays intact as the base, and git14's fill7 timeline is appended below as
its update appendix — first landed file wins, no silent overwrite (Done-when
0 as realised by landing order: git17 first, git14 appendix second).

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
  is the only guard; this git17 version landed first (`16ffac0` on
  origin/main `73d1955`, 2026-12-12), so git14's timeline survives as the
  appendix below on its rebase round, not as a competing file.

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
- The git14 row landing this same slug first would have triggered
  Done-when 0 in mirror image: that file would stand down and survive
  only as an update appendix (realised in reverse 2026-12-12: git17
  landed first, git14 appended below).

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

---

## Appendix (git14 fill19 rebase round, 2026-12-12): own wave18 update

Seat: git14 · Row (this study): t_2612120048395b90af · Subject row:
t_261211044942a77b1d (fill7, `wave-0424-composition-1210`). Prior git14
commit `da90282` (2026-12-12, base `bdd9f42`) conflicted add/add with the
git17 file above on origin/main; this appendix is that commit rebased onto
origin/main `73d1955`, git17 base preserved above except the collision-note
updates recording that landing order.

STUDY note (FIRST-GO, git14, written before its first edit):

- ASKS: seat timeline between fill7 LANDED 2026-12-11T05:43:54Z (brief) and
  zero open at the 2026-12-12T00:47Z census (brief); ranked refill rules.
- BEST: reuse-after-audit — landed predecessor
  `tests/test_fill7_cohort_completion_1210.py` already owns the 05:43:54Z
  land (filed->LANDED 3252 s, push->land +165 s); update only the
  post-landing delta (two refills, then the zero gap).
- DATA: brief instants labelled BRIEF above; git instants (push `d4de2fa`
  2026-12-11T05:41:09Z, commits `8c3a3df` 11:45:54Z, `2c83d5f` 12:30:40Z)
  measured in-clone 2026-12-12; filing instants row-id-derived, labelled.
- PLAN: timeline table with source class per row; separate the three
  morning waves; rank refill rules on stated criteria; brief CHECK +
  freshness + full suite.
- DONE-10/10: timeline with row ids + timestamps; >=5 dated sources;
  ranked conclusion (first = do first); only this studies file changed.

### Git14 seat timeline (2026-12-11 to the census)

| # | Instant (UTC) | Row / artifact | Source | Fact |
|---|---------------|----------------|--------|------|
| T3 | git 2026-12-11T04:22:09Z; hub 04:24:30Z | `2c58c5d`, t_2612110245501fd19b (fill23) | clone + brief | LANDED (lag 141 s derived); zeroed the seat — git14 in "7 seats then hold zero OPEN" |
| T4 | 2026-12-11T04:49:42Z (derived) | t_261211044942a77b1d (fill7, subject) filed | row-id derived | 1512 s after T3 hub land — refill #1 |
| T5 | git 2026-12-11T05:41:09Z; hub 05:43:54Z | `d4de2fa`, subject row | clone push + brief | push->land 165 s; filed->LANDED 3252 s (derived); 4th of 7 in 05:43:45Z-05:44:04Z burst; 46 s before 05:44:40Z freeze; NOT wave-18 proper (05:27:27Z-05:28:19Z, closed 935 s earlier, derived) |
| T6 | 2026-12-11T05:49:13Z (derived) | t_2612110549134e10b7 (cycle69) filed | row-id derived | 319 s after T5 land — refill #2 |
| T7 | 2026-12-11T11:45:54Z | `8c3a3df`, t_2612110549134e10b7 | clone | cycle69 commit; filed->commit 21401 s (derived); hub LANDED instant not in clone — unstated |
| T8 | filed 2026-12-11T11:53:30Z (derived); commit 12:30:40Z | `2c83d5f`, t_26121111533069ecc5 (SL-PLAN r20) | clone | filed->commit 2230 s (derived); last git14 commit in-tree at 2026-12-12 scan |
| T9 | 2026-12-12T00:47:00Z | census | brief | git14 zero open (1 of 19); 44180 s after T8, 68586 s after T5 (derived) |

Refill latency after a zeroing land: 1512 s -> 319 s -> >44180 s (no refill
after T8 before the census). The 05:18 drain (git17, above), wave-18 proper
05:27:27Z-05:28:19Z and the 05:43 burst are three distinct windows; this
row's 05:43:54Z land sits 935 s after wave-18 proper closed (derived).

### Git14 findings

1. Refilled twice, not continuously zero since 05:43:54Z: two further rows
   landed by commits at 11:45:54Z and 12:30:40Z (T7/T8); jumping from
   05:43:54Z to the census erases 24406 s of seat work (derived).
2. The zero gap is the third refill cycle and is qualitatively different:
   no filing wave followed the last land (T9/T10 scan) — a missing sweep,
   not a slow seat (T8 filed->commit 2230 s was its fastest leg).
3. Zero here came from landing, not lease expiry: every terminal event is
   a land; no git14 expiry flip appears in-tree. Fleet expiry mechanics
   (sibling git2 allocation) explain other seats, not this one.
4. "Wave18" in the slug is the brief's cohort label: quoting this row as a
   wave-18-proper land misplaces it by 935 s (derived, T5 vs S3 below).
5. Deciding instants (census, hub LANDED) are brief-only; clone confirms
   the push/commit side and agrees where both clocks exist (lags 141 s,
   165 s). Brief-labelled facts are never upgraded to measured.

### Git14 ranked refill rules (first = do first)

Criteria before scoring: C1 zero-gap minimised (0.35), C2 evidenced here
(0.25), C3 falsifiable at next census (0.20), C4 reuses existing sweeps, no
new cap (0.10), C5 brief/clone clocks kept separate (0.10).

| Rule | Weighted | Why |
|------|----------|-----|
| A. Landing-sweep refill + census check: the sweep that lands a seat's last row files its replacement in the same sweep; re-read zero seats at any census instant (winner) | **4.90** (5/5/5/4/5) | Matches both fast refills (1512 s, 319 s); names the missing T8->T9 sweep |
| B. Wait for the next cycle's filing wave (status quo) | 2.95 (2/3/3/5/4) | Refuted by the 44180 s gap |
| D. Seat self-refiles / claims any todo to avoid zero | 2.75 (3/2/3/3/3) | No in-tree instance; rows were leader-filed |
| C. Lease-expiry sweep creates the refill | 2.55 (2/1/4/5/3) | Refuted for this seat by Finding 3 (landings, not expiries) |

Winner order: (1) file replacements in the landing sweep that zeroes a
seat; (2) re-read and file zero seats at each census instant; (3) split
landed-zero from expired-zero before acting; (4) quote wave windows beside
row instants. Falsifier: any git14 commit <=2026-12-11T12:30:40Z missing
from T3-T8, or a hub LANDED instant for T7/T8 before 05:43:54Z, refutes
this timeline's ordering.

### Git14 appendix sources

| # | Source | Date | Used for |
|---|--------|------|----------|
| A1 | tests/test_wave_0424_composition_1210.py (fill23 hub LANDED 2026-12-11T04:24:30Z, commit `2c58c5d`) | 2026-12-11 | T3 zeroing land |
| A2 | tests/test_fill7_cohort_completion_1210.py (subject LANDED 2026-12-11T05:43:54Z, 3252 s, 05:44:40Z freeze) | 2026-12-11 | T4/T5 predecessor |
| A3 | tests/test_fastest_seen_to_land_1210.py (wave-18 proper 05:27:27Z-05:28:19Z) | 2026-12-11 | three-wave separation |
| A4 | tests/test_own_claim_to_land_latency_1210.py (git17 05:18:39Z evid `263c8a5e2728`, above) | 2026-12-11 | 05:18 drain distinctness |
| A5 | studies/wave-landing-order-1210.md (git14 commit `2836db5` 2026-12-10T23:12:05Z) | 2026-12-11 | timeline head, two clocks |
| A6 | Fill19 brief allocation + census 2026-12-12T00:47Z (git14 zero, same-slug git17) | 2026-12-12 | T9 census, brief-labelled |
| A7 | git log scan 2026-12-12 (`8c3a3df`, `2c83d5f`, no later git14 commit) | 2026-12-12 | T7/T8 end-state |

Appendix READY (git14): branch `burst/t_2612120048395b90af` rebased on
origin/main `73d1955`; sha and CHECK output on the board note for row
t_2612120048395b90af. This appendix changes no code, queue or provider rule.
