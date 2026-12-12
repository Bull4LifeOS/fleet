# SL-GOAL study: own last-wave update (git46, fill12 landed last of wave-18) — success made the seat zero, and the zero outlived the wave by a brief-stated 69,521 s

Slug: `own-last-wave-update-1210` · Date: 2026-12-12 · Seat: git46 · Row: `t_2612120048533b5001` (fill19, cycle114)

FILES: studies/own-last-wave-update-1210.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first content edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new file `studies/own-last-wave-update-1210.md` updating this seat's last-wave record: the fill12 row LANDED 2026-12-11T05:28:19Z, last of wave-18, and at the 2026-12-12T00:47Z census the seat holds zero open goals again. Done-when: evidence table with row ids + timestamps / artifact + at-time, at least 5 dated sources, a ranked conclusion (first = do first), stated freeze times, `git status` showing only this studies file added, and a READY note with branch/sha + CHECK output. Stand-down first if the same file landed first from another row.
- BEST: reuse-after-audit, study only. The anchors already exist in this clone: this seat's fill12 carrier commit `aaacd3c21385bfd371d61be521ec8b048d6e97d9` (verified by `git show` this run), the direct predecessor profile of this exact landing (`tests/test_last_in_wave_profile_1210.py:37-235`, row `t_26121105324122fcc2`, 2026-12-11), the fill12 cohort table (`tests/test_fill12_cohort_completion_1210.py:126-151`), the scoped-total reconstruction naming git46 among the 17 seats left at zero by wave-18 (`tests/test_scoped_total_reconstruction_1210.py:175,262`), and the census-before-file winner of `studies/seat-reaccumulation-1210.md:103-127` (2026-12-11). No new tool; the ranked recipe names the follow-up filing trigger.
- DATA: measured this run, 2026-12-12, at HEAD `bdd9f42`, branch `burst/t_2612120048533b5001`. Stand-down probe: `studies/own-last-wave-update-1210.md` absent, slug grep 0 hits, `studies/` holds no `own-last-wave*`, `*fill12*` or `*wave18*` file — no same-file landing, so this row proceeds. In-repo anchor: `git show aaacd3c21385bfd371d61be521ec8b048d6e97d9` = committer 2026-12-11T00:25:10-05:00 (= 05:25:10Z), subject names git46 row `t_261211043049eaec7d` `[fill12]`, 1 file +517 (`tests/test_fix_last_residue_1210.py`). Hub LANDED instants and both censuses below are brief-supplied (dated 2026-12-11 and 2026-12-12) and labelled `(brief)` wherever used — no board database is in this clone, so they are quoted, never re-derived or invented. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:4-8`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the carrier commit and read the three predecessor carriers + seat-reaccumulation (done); (3) tabulate the seat timeline separating git-verified, carrier-quoted and brief-supplied facts, computing only shown arithmetic; (4) write this file; (5) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, and holds each done-when line against the file.
- DONE-10/10: slug shown free before writing; evidence/timeline tables separate measured from brief-supplied facts with freeze times named; every computed number shows its inputs; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` shows only `studies/own-last-wave-update-1210.md` added (harness `opencode.json` edit restored, not committed — the landed precedent at `tests/test_fix_last_residue_1210.py:56` and `tests/test_last_in_wave_profile_1210.py:61-62` does the same); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

This seat's fill12 row (`t_261211043049eaec7d`) LANDED last of wave-18 at 2026-12-11T05:28:19Z `(brief)`. The fill-19 brief states the seat holds zero open goals at the 2026-12-12T00:47Z census `(brief)`. **What does git46's own timeline from filed (2026-12-11T04:30:49Z) through landed to zero-at-census actually show — which legs are measured, which are brief-stated, and which interval is unobserved in this clone — and which refill rule ranks first so a seat made zero by its own landing is refilled on the landing event rather than at the next bulk census?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified):** the carrier commit `aaacd3c` at 2026-12-11T05:25:10Z naming row `t_261211043049eaec7d` and seat git46; the cohort table row for git46 (filed 2026-12-11T04:30:49Z on the row-id clock, filed-to-commit 3261 s) at `tests/test_fill12_cohort_completion_1210.py:138`; the land-gate semantics at `superleader/land_gate.py:110-159`.
- **Carrier-quoted (in-repo text, artifact not in this clone's refs):** round-1 commit `324c852` at 2026-12-11T05:01:30Z drawing a FILES FIX (`tests/test_fix_last_residue_1210.py:89-91`); `git show 324c852` fails in this worktree this run, so it is cited as quoted, never as verified.
- **Brief-supplied only (no board artefact in this clone; grep for `2026-12-12` and `00:47` over the repo returns 0 hits this run):** the LANDED instant 2026-12-11T05:28:19Z, the wave-18 window 05:27:27Z-05:28:19Z, SEEN 274 s, the 2026-12-11T05:28:19Z freeze leaving 17 seats including git46 at zero (`tests/test_scoped_total_reconstruction_1210.py:175`, labelled brief-stated there too), and the 2026-12-12T00:47Z census with 19 seats at zero including git46 (this row's brief). The 2026-12-11T00:06:42Z census with git46 at 0 is likewise brief-relayed, via `studies/seat-reaccumulation-1210.md:9,36`.

## Seat timeline (git46, this row's predecessors cited, not duplicated)

| # | At-time (UTC) | Event | Source form |
|---|---|---|---|
| T0 | 2026-12-11T00:06:42Z | Earlier zero episode: git46 among 4 seats (git4, git5, git9, git46) at 0 open at that census | `(brief)` via `studies/seat-reaccumulation-1210.md:9,36` |
| T1 | 2026-12-11T04:30:49Z | Fill12 row `t_261211043049eaec7d` filed (cycle63 cohort, row-id clock); 15,847 s after T0 (04:30:49 - 00:06:42, computed this run) | In-repo (cohort table, `tests/test_fill12_cohort_completion_1210.py:138`) |
| T2 | 2026-12-11T05:01:30Z | Round 1 of that row draws a FILES FIX (commit `324c852` quoted by the carrier) | Carrier-quoted (`tests/test_fix_last_residue_1210.py:89-91`) |
| T3 | 2026-12-11T05:25:10Z | Round-2 carrier commit `aaacd3c21385bfd371d61be521ec8b048d6e97d9`, 1 file +517; filed-to-commit = 3261 s | Git-verified this run (`git show`) |
| T4 | 2026-12-11T05:27:27Z-05:28:19Z | Wave-18 lands 18 rows in 52 s; previous known land git43 at 05:28:13Z; **git46 LANDED last at 05:28:19Z, evid `aaacd3c21385`, SEEN 274 s**; commit-to-land = 189 s, filed-to-land = 3450 s = 3261 + 189 | `(brief)` instants labelled in `tests/test_last_in_wave_profile_1210.py:127-146`; arithmetic recomputed this run |
| T5 | 2026-12-11T05:28:19Z (freeze) | Wave-18 leaves 17 seats (git1, git2, git3, git8, git9, git16, git20, git22, git30, git31, git32, git33, git42, git43, git44, git45, **git46**) at zero open | `(brief)`-stated (`tests/test_scoped_total_reconstruction_1210.py:175`) |
| T6 | 2026-12-11T05:28:19Z → 2026-12-12T00:47:00Z | **Unobserved interval in this clone: 69,521 s** (19 h 18 m 41 s, computed this run). No git46 holding, filing or claim for this window is readable here; continuity of zero across it is NOT claimed | Absence measured this run (repo grep, see Evidence boundary) |
| T7 | 2026-12-12T00:47Z | Fill-19 census `(brief)`: 19 seats at zero open, git46 included; this row `t_2612120048533b5001` is the refill study that ends the measured zero for this seat | `(brief)` (this row's allocation) |

Wave-18 peers bracketing T4 (all 2026-12-11, `(brief)`, from `tests/test_last_in_wave_profile_1210.py:131-146`): git16 LANDED 05:28:01Z, git43 LANDED 05:28:13Z (re-FIX recovery), then git46 at 05:28:19Z — a 6 s gap to the previous known land inside a 52 s window (mean spacing 52/17 = 3.06 s, span-derived).

## Prior work read (fleet first, cited not duplicated)

1. Direct predecessor — `tests/test_last_in_wave_profile_1210.py:37,99-103,172-177` (row `t_26121105324122fcc2`, 2026-12-11): profiles this same landing; last is a queue position in a 52 s window, git46's quoted SEEN 274 s is the shortest of the five SEEN-known peers (274/296/408/626/628, sum 2232, mean 446.4), and READY-age is a conditional bound of at most 189 s, not a measurement. This update adds the post-landing zero timeline (T5-T7); it does not re-derive the profile.
2. Fill12 cohort completion — `tests/test_fill12_cohort_completion_1210.py:138,147,175` (2026-12-11): only 3/12 cohort rows had landed at the 2026-12-11T05:28:19Z freeze (git20, git44, git46); git46 filed-to-commit 3261 s. The seat went zero while 9 of its 11 cohort peers were still in flight — cohort completion is not a refill trigger for this seat.
3. Scoped-total reconstruction — `tests/test_scoped_total_reconstruction_1210.py:175,183,262` (2026-12-11): wave-18 bracket 05:27:27Z-05:28:19Z leaving 17 named seats at zero including git46 (T5), and git46's hub-minus-git offset 189 s, the smallest of the 12 joined offsets (range 189-317 s).
4. Seat re-accumulation — `studies/seat-reaccumulation-1210.md:9,36,103-127` (2026-12-11): T0 zero census, and the census-before-file winner (recount wide-vocabulary per-seat counts immediately before filing; file to zero seats first). This update's ranked winner is that rule with the trigger moved to the landing event (below); the rule itself is cited, not re-scored from scratch there.
5. Own fill12 carrier — `tests/test_fix_last_residue_1210.py:83-107` (commit `aaacd3c`, 2026-12-11): T2/T3 round history and the `opencode.json`-reverted precedent this row follows.
6. Land gate — `superleader/land_gate.py:110-159` (commit `2bc54545`, 2026-12-09): newest READY decides; a READY naming `aaacd3c` cannot precede that commit, which is the sole basis of the 189 s conditional bound in Finding 3.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:4-8`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill-19 brief (00:47Z census, 19 seats at zero, git46 allocation at 05:28:19Z) | 2026-12-12 | row `t_2612120048533b5001` `(brief)` | tool (60d) | T7; labelled brief-supplied throughout |
| 2 | git46 fill12 carrier commit | 2026-12-11 | `aaacd3c21385bfd371d61be521ec8b048d6e97d9`, `git show` this run (05:25:10Z, row `t_261211043049eaec7d`, +517 one file) | tool (60d) | T3 anchor; 3261 s and 189 s legs |
| 3 | Last-in-wave profile (direct predecessor) | 2026-12-11 | `tests/test_last_in_wave_profile_1210.py:37,99-103,131-146,172-177` | tool (60d) | T4 window/SEEN/gap; Finding 1 context |
| 4 | Fill12 cohort completion table | 2026-12-11 | `tests/test_fill12_cohort_completion_1210.py:93,138,147,175` | tool (60d) | T1 filed instant; 3/12 at freeze |
| 5 | Scoped-total reconstruction (17 seats at zero at wave-18 freeze) | 2026-12-11 | `tests/test_scoped_total_reconstruction_1210.py:175,183,262` | tool (60d) | T5; 189 s offset |
| 6 | Seat re-accumulation study (00:06:42Z census; census-before-file winner) | 2026-12-11 | `studies/seat-reaccumulation-1210.md:9,36,103-127` | tool (60d) | T0; refill-rule winner cited |
| 7 | FIX-last residue carrier (round-1 history) | 2026-12-11 | `tests/test_fix_last_residue_1210.py:83-107`, commit `aaacd3c` | tool (60d) | T2 (carrier-quoted) |
| 8 | Land gate `decide` | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc54545` | tool (60d) | 189 s conditional bound basis |
| 9 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:4-8`, commit `1a4a4c6` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 9 (rows 1-9). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a zero at two instants proves nothing about the interval between them (Finding 4 is exactly this identity applied negatively).

## Findings

1. **Success, not failure, made this seat zero — twice over.** At freeze T5 (2026-12-11T05:28:19Z) the brief-stated zero list already includes git46 (`tests/test_scoped_total_reconstruction_1210.py:175`): the landing at T4 is the event that zeroes the seat, because a landed row leaves the open count. The predecessor profile (source 3, Finding 6 there) shows the landing carried no evidence penalty — checker proof PASS named for git46 — and its 274 s SEEN was the shortest quoted, its 6 s gap to git43 the smallest resolution the window allows. Reading either zero reading (T5 or T7) as a seat problem inverts the cause: the count fell because the work finished.
2. **Zero is git46's recurrent brief-stated state, not a one-off.** Three brief-stated zero readings on two days: T0 2026-12-11T00:06:42Z, T5 2026-12-11T05:28:19Z, T7 2026-12-12T00:47Z. Between T0 and T1 the seat demonstrably received the fill12 row (filed 2026-12-11T04:30:49Z, in-repo), so at least one zero-to-one refill happened inside 15,847 s in the observed part of the timeline. The T5-to-T7 interval (69,521 s, T6) holds no readable holding in this clone — recurrence at the endpoints is measured; continuity between them is not (Finding 4).
3. **The long leg sat before the carrier existed, not in a post-landing wait.** Filed-to-land = 3450 s decomposes as filed-to-commit 3261 s (94.5%; 3261/3450) + commit-to-land 189 s (5.5%). Round-1-to-land = 1609 s (05:01:30Z to 05:28:19Z, carrier-quoted T2). By source 8, a READY naming `aaacd3c` cannot precede 2026-12-11T05:25:10Z, so post-READY wait at landing was at most 189 s if that READY named the carrier — a labelled conditional bound, as the predecessor states, not a stamp. The refill-relevant clock therefore starts at T4 (the landing, known to the board at landing), not at any later census: T7 is 69,521 s after T4, and a census-triggered refill can only ever see the zero after that interval has already elapsed.
4. **The 69,521 s interval is unobserved here, and that bounds every refill-latency claim.** T6 is computed (2026-12-12T00:47:00Z - 2026-12-11T05:28:19Z = 69,521 s, run this run) from two brief-stated endpoints. This clone holds no git46 row filed, claimed or landed inside T6, so this study claims neither "the seat sat idle 69,521 s" nor "the seat was refilled and landed again inside it" — both would invent holdings. What is decidable without the interval: a refill rule triggered by the landing event (T4) fires strictly earlier than one triggered by the next bulk census (T7 form), because T4 precedes T7 by construction. The ranking below rests on that ordering plus source 6's winner, not on an idle-time number this clone cannot supply.
5. **Cohort state at landing contradicts cohort-triggered refill.** At T5 only 3/12 fill12 rows had landed (source 4); git46 was the last of those three and of the wave. A rule that refills a seat when its cohort completes would have kept git46's refill waiting on 9 peers still in FIX rounds (their carriers landed 657-8100 s after the freeze, source 4 Finding 3) — strictly later than the seat's own landing event, which was known at T4.
6. **Honest negatives.** (a) No READY instant for git46's fill12 row exists in the allocations or the carrier text, so no exact READY-age is claimed. (b) `324c852` (T2) is carrier-quoted only; it does not resolve in this worktree. (c) The T7 census (`2026-12-12`, 19 seats at zero) has no artefact in this clone (grep 0 hits); it is this row's brief-relayed input, labelled `(brief)` at every use. (d) No per-seat holding for git46 between T5 and T7 is readable here (T6).

## Ranked recipe (refill rules after a seat's own landing zeroes it; winner first)

Criteria (each scored 1-5, 5 best): **C1** refill-latency (trigger fires at the earliest knowable zero) x0.35 · **C2** false-zero safety (wide-vocabulary recount before filing, per source 6) x0.25 · **C3** attribution completeness (stamps survive for the next timeline) x0.20 · **C4** cost (5 = cheapest, leader-side practice) x0.10 · **C5** gate safety (no land-gate semantics weakened, source 8 untouched) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Land-triggered census-before-file: on a seat's LANDED event, immediately recount per-seat open counts (wide vocabulary, source 6) and file the next row to a zero-count seat first, stamping SEEN/READY/LANDED/order on close-out** | 5 | 5 | 4 | 3 | 5 | **4.60** |
| 2 | B. Census-before-file at the next bulk wave only (source 6 winner untriggered) | 3 | 5 | 4 | 5 | 5 | **4.10** |
| 3 | C. Stamp-only: record the timeline meticulously, change no filing trigger | 1 | 2 | 5 | 4 | 5 | **2.75** |
| 4 | D. File on the stale census / narrow vocabulary (`status._has_work` alone) | 2 | 1 | 1 | 5 | 3 | **1.95** |

Totals recomputed this run (each row: sum of score x weight; A 1.75+1.25+0.80+0.30+0.50 = 4.60; B 1.05+1.25+0.80+0.50+0.50 = 4.10; C 0.35+0.50+1.00+0.40+0.50 = 2.75; D 0.70+0.25+0.20+0.50+0.30 = 1.95).

### Winner (first = do first)

**Option A — fire the census-before-file recount on the landing event itself.** Finding 3 is the evidence: the landing instant T4 is the earliest moment the zero is knowable, and it precedes the T7-form census by 69,521 s on this seat's own timeline. Source 6 already won the recount rule; this update only moves its trigger from "next wave" to "this landing", which is why B (the untriggered form) ranks second and not first. Cohort-completion triggers are excluded by Finding 5; stamp-only (C) survives inside A as its close-out stamp, per the predecessor profile's Option A (`tests/test_last_in_wave_profile_1210.py:189,198`).

| Step | Action | Check that proves it |
|---|---|---|
| W1 Trigger | lander/leader practice: a LANDED note for a seat at 1-to-0 triggers an immediate wide-vocabulary per-seat recount, before any other filing | recount note timestamp minus LANDED instant recorded per landing; median trigger lag printed at the next census |
| W2 File | file to zero-count seats first (gain-per-cost chooses the row, the count chooses the seat class, source 6) | no seat holds 2 open while a roster seat holds 0, for rows filed after adoption |
| W3 Stamp | close-out note per landed row: SEEN seconds + READY instant + LANDED instant + order index/gap | stamp completeness = 1.0 over landed rows at the next wave census; last-row READY-age becomes a subtraction, not the 189 s bound of Finding 3 |

### Measurable check (recipe-level)

At the first census after adopting A: (1) for every seat zeroed by a landing since adoption, refill lag = filing instant of its next row minus its LANDED instant is recorded (the T6 hole in this timeline becomes impossible by construction); (2) no post-adoption filing lands on a seat already holding an open row while a roster seat holds 0; (3) trigger lag (W1) is printed with its median — if the median trigger lag exceeds the median census interval, A has not in fact replaced B and the ranking is revised by that measurement, not by narrative.

## Risks and open questions

- T5 and T7 are brief-stated censuses (2026-12-11 and 2026-12-12) with no board artefact in this clone; a study with board access should re-verify both zero lists and, decisively, fill T6 — git46's holdings between 2026-12-11T05:28:19Z and 2026-12-12T00:47Z — before any idle-time claim about this seat is made anywhere.
- The 189 s READY-age bound is conditional on the landing READY naming `aaacd3c`, as in the predecessor (source 3, Risks); if it named an earlier sha the bound falls, and Findings 1-2 and 4-5 stand on the remaining legs.
- Sibling fill-19 studies own their seats' timelines (git14/git16/git17/git18/git35/git43 allocations in this same brief, landed in the 05:18Z and 05:43Z waves of 2026-12-11); this file neither duplicates nor re-times them — wave-18 membership here is exactly the source-3 table.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the trigger is to be mechanical.

## FILES

studies/own-last-wave-update-1210.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-last-wave-update-1210.md` (must be at least 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/own-last-wave-update-1210.md --today 2026-12-12` (must exit 0)
CHECK (suite): `python3 -m pytest -q`
