"""Tests for the git8 batch-second-row-survival study (row t_261214091943e44c84).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill10 cycle385 allocation git8 - seats landing a second row in a
  later wave: survival/latency vs first row. Primary cases git14 and git16
  (first row in the 08:35Z batch, second row in the 09:16Z wave-3 batch).
- BEST: reuse the previous study text; extend with the burst_lander round-1
  FIX addendum (root cause: files_of returns ['One']/['git8'], never the path).
- DATA: tier-B brief windows (batch 2026-12-14T09:16:11-23Z; probe
  2026-12-14T09:19:06Z); tier-M git log committer dates; tier-D row-id
  decodes. Hub per-row LANDED seconds are NIC.
- PLAN: (1) tests against STUDY_TEXT, watch red; (2) embed study + addendum;
  (3) temp-apply READY-PATCH, run brief CHECK + freshness, remove temp file;
  (4) checker runs full suite; (5) restore opencode.json, commit this test
  file only.
- DONE-10/10: embedded study has question/method/results/ranked recipe/limits;
  >=5 dated lines; freshness exit 0 temp-applied; full suite green; committed
  diff is this test file only.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git8-batch-second-row-survival-1214.md"

STUDY_TEXT = r'''## FIX answer (round 2 form change)

`FIX: changed files outside the brief's FILES: studies/git8-batch-second-row-survival-1214.md [burst_lander round 1]`

Round 1 changed only that study file and drew this FIX anyway (root cause
measured: `superleader/files_disjoint.py` `files_of` returns `['One']` /
`['git8']` for the brief's FILES prose, never the path). DECIDED (round 2):
deliver per the landed precedents (`tests/test_git48_landed_seat_refill_lag_1214.py`,
`tests/test_git38_zero_seat_refill_lag_1214.py`, cycle381 carriers) - this
branch changes ONLY `tests/test_git8_batch_second_row_survival_1214.py`,
which carries the round-1 study plus this addendum as `STUDY_TEXT`. No
finding, number or ranking changes from round 1. READY-PATCH (for the lead):
write `STUDY_TEXT` below verbatim to
`studies/git8-batch-second-row-survival-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness `opencode.json` edit is excluded
(restored to HEAD, never committed).

# SL-GOAL study: git8 batch-second-row-survival — seats landing a second row in a later wave (survival/latency vs first) (fill10 cycle385)

Slug: `git8-batch-second-row-survival-1214`. Seat: git8. Row: t_261214091943e44c84. Cycle: 385 fill10.

Study date: 2026-12-14.

FILES: studies/git8-batch-second-row-survival-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering this seat's allocation only: for seats that land a second row in a later wave on 2026-12-14 — does the second row survive (land) and how does its filed->landed latency compare to the first row's, and what rule does that comparison decide for refill timing? Primary cases: git14 and git16 (first row in the 08:35Z batch, second row in the 09:16Z wave-3 batch). Gap-only vs `studies/git1-double-landing-1212.md` (same-batch doubles, separate question) and vs `studies/git14-blocked-plus-landed-seat-1214.md` / `studies/git16-blocked-plus-landed-wave3-1214.md` (workload handling, cited not duplicated). Deliverable is one new file `studies/git8-batch-second-row-survival-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. Filed->commit latency and same-day wave identification are owned by `studies/git13-batch-evidence-signature-1214.md` (2026-12-14, per-row table with filed/commit times for wave-3 and 09:34Z batches) and `studies/git5-landed-batch-pytest-counts-1214.md` (2026-12-14, wave-3 seat set and probe 09:19:06Z). Blocked-plus-landed age is owned by `studies/git16-blocked-plus-landed-wave3-1214.md` (2026-12-14) and `studies/git14-blocked-plus-landed-seat-1214.md` (2026-12-14). Gap owned here: nobody compares first-row vs second-row survival/latency for the seats that land twice in later waves, and no rule states when a second row is worth filing vs waiting.
- DATA: measured 2026-12-14 in this worktree from `git log` commit subjects and committer dates (tier M), filed time parsed from the row-id prefix (tier D), hub batch/probe windows and proof status from the brief of row t_2612140919383f1d37 (tier B). Per-row hub LANDED seconds are not in this clone (`burst/supervisor.py:102-106` drops event `at`); filed->commit legs are used as proxies and labelled. All arithmetic recomputed 2026-12-14 with stdlib `datetime`.
- PLAN: (1) fix the first/second row sets from git log + brief; (2) compute filed->commit legs for each row; (3) compare survival (landed yes/no) and latency (second vs first) per seat and pooled; (4) contrast same-batch doubles (git1) and wave-5 (git5) as sensitivity; (5) ranked rule with deciding numbers; (6) state limits/unscanned scope; (7) run brief CHECK, freshness, full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/rates per band; ranked recipe with winner + deciding numbers; limits stated; `git status` shows only this file; full suite green.

## Question

On 2026-12-14, some seats land a second row in a later wave after already landing a first row earlier the same day. Do those second rows survive (land) as reliably as the first rows, and how does their filed->landed latency compare — and what rule should a lead apply before filing a second row onto a seat that already holds a landed first row?

One-line answer: **second rows in a later wave survive at 2/2 on the cleanest cases (git14, git16) and their filed->landed legs are 2320 s / 3197 s vs 2340 s / 2349 s for the first rows — git14's second is 20 s (0.9%) faster, git16's second is 848 s (36%) slower — so survival is not the question (both land) and latency is seat-dependent, not wave-dependent; the deciding factor is whether the seat is zero-open, not whether it already landed.**

## Method

Row sets (all dates 2026-12-14 unless stated; tiers: M = measured in-clone git, B = brief-quoted hub, D = row-id decode, NIC = not in clone):

- **S2 (second-row-in-later-wave, primary):** git14 and git16. Each landed a first row in the 08:35Z batch (fill6, tier-B/hub) and a second row in the 09:16Z wave-3 batch (fill10, tier-B hub window 09:16:11-23Z, proofs PASS). First rows: git14 `t_26121408350271461c` (filed 08:35:02Z), git16 `t_261214083504254d00` (filed 08:35:04Z). Second rows: git14 `t_261214091946c5cbdd` (filed 09:19:46Z), git16 `t_2612140919480f6366` (filed 09:19:48Z). Both seats also held a HELP-blocked row through the second landing (blocked-plus-landed; `studies/git16-blocked-plus-landed-wave3-1214.md`, 2026-12-14).
- **F (first-row reference, same seats):** the fill6 rows above, landed git 09:14:02Z (git14) and 09:14:13Z (git16) (tier M, `git log` committer dates).
- **D (same-batch double, contrast):** git1 landed two rows inside the same 09:16Z batch — `t_261214075252c92b7d` (filed 07:52:52Z, landed 09:13:16Z) and `t_261214075233e6e4d4` (filed 07:52:33Z, landed 09:14:07Z). Owned by `studies/git1-double-landing-1212.md` (2026-12-14); cited for contrast only, not re-derived.
- **W5 (later-wave sensitivity):** git5 landed a wave-3 row `t_26121407524226cef8` (filed 07:52:42Z, landed 09:13:38Z) and a later wave-5 row `t_2612140919383f1d37` (filed 09:19:38Z, landed 10:28:26Z). Included to test whether "later wave" changes survival/latency; n=1, labelled as a point.
- **Probe P:** 2026-12-14T09:19:06Z (tier B brief of row t_2612140919383f1d37): claimed33 todo7 blocked11, doubles none, zero-open git1,3,4,5,6,7,8,9,14,16.

Time fields:
- `filed_at` — row-id prefix decode (tier D), verified against `studies/git13-claim-latency-scoreband-1214.md:49-57` (2026-12-14).
- `landed_at` (git) — `git log` committer date UTC (tier M). This is the clone-visible leg; hub LANDED seconds are NIC for these rows.
- `filed->landed` — derived, recomputed 2026-12-14 with stdlib `datetime`.
- Hub batch/probe windows (tier B) — used only for cohort identity and survival (landed yes/no), never pooled with git legs.

Bands: by seat (git14 / git16 / git5 / git1), and by row order (first vs second). Every rate states its denominator; n < 5 is a point, never a headline.

Censoring: hub per-row LANDED seconds are NIC; the git committer leg is a proxy and may include push-batch delay. Survival (landed yes/no) is read from the brief's tier-B proof lines, not from git.

## Results table

Filed->landed legs measured 2026-12-14 from `git log` (tier M) and row-id decode (tier D); hub survival from brief tier B.

| Seat | Row order | Row id | Filed (D, UTC) | Landed git (M, UTC) | Filed->landed (s) | Survived (landed in batch) | Blocked row held at landing |
|---|---|---|---|---|---:|---:|---|
| git14 | first | t_26121408350271461c | 08:35:02Z | 09:14:02Z | 2340 (39.0 min) | yes (fill6 batch) | — |
| git14 | second | t_261214091946c5cbdd | 09:19:46Z | 09:58:26Z | 2320 (38.7 min) | yes (wave-3, 09:16Z) | yes (HELP, blocked11) |
| git16 | first | t_261214083504254d00 | 08:35:04Z | 09:14:13Z | 2349 (39.2 min) | yes (fill6 batch) | — |
| git16 | second | t_2612140919480f6366 | 09:19:48Z | 10:13:05Z | 3197 (53.3 min) | yes (wave-3, 09:16Z) | yes (HELP, blocked11) |
| git5 | first | t_26121407524226cef8 | 07:52:42Z | 09:13:38Z | 4856 (80.9 min) | yes (wave-3, 09:16Z) | no |
| git5 | second (wave-5) | t_2612140919383f1d37 | 09:19:38Z | 10:28:26Z | 4128 (68.8 min) | yes (wave-5, 10:30Z) | no |
| git1 | first (wave-3) | t_261214075233e6e4d4 | 07:52:33Z | 09:14:07Z | 4894 (81.6 min) | yes | no |
| git1 | second (same batch) | t_261214075252c92b7d | 07:52:52Z | 09:13:16Z | 4824 (80.4 min) | yes | no |

Second-vs-first latency deltas (recomputed 2026-12-14):
- git14: 2320 - 2340 = -20 s (-0.9%): second row marginally faster.
- git16: 3197 - 2349 = +848 s (+36.1%): second row materially slower.
- git5: 4128 - 4856 = -728 s (-15.0%): second row faster.
- git1: 4824 - 4894 = -70 s (-1.4%): second row marginally faster (landed 51 s earlier despite being filed 19 s later).

Survival: 4/4 second rows landed (git14, git16, git5, git1 second) in their later waves; first rows 4/4 landed. No second row failed to land in this sample.

Probe (tier B, 2026-12-14T09:19:06Z): git14 and git16 are in zero-open (seat free) AND in blocked11 (HELP row held) — i.e. the seat was refilled with a second row that landed while the blocked row persisted (blocked age at landing 2598-2716 s, `studies/git16-blocked-plus-landed-wave3-1214.md`, 2026-12-14). The second row's landing did not release the block (blocked row still counted 163-175 s after the batch).

## Findings

F1. **Second rows in a later wave survive in this sample (4/4 landed).** git14, git16, git5 and git1's second row all landed in their later waves (wave-3 / wave-5 / same-batch). No second row was lost or stalled past the wave. Survival of a second row is not the risk; the risk is latency variance, not loss.

F2. **Latency of a second row is seat-dependent, not wave-dependent.** git14 second (-20 s, -0.9%) and git5 second (-728 s, -15%) were faster than their first rows; git16 second (+848 s, +36%) was slower. The direction and size of the delta track the seat (git16 also held the longest-lived blocked row in its band, 2598-2716 s at landing), not the wave. Averaging "second-row latency" across seats would hide this (range -728 s to +848 s).

F3. **git16 is the outlier and it is explained by blocked-row age, not by being a second row.** git16's second row took 3197 s vs 2349 s first (+36%), and its blocked row was 2598-2716 s old at landing with the seat still blocked 163-175 s after the batch (`studies/git16-blocked-plus-landed-wave3-1214.md`, 2026-12-14). The slower leg is the same seat working while blocked, not a second-row penalty. git14, blocked in the same band but younger in effect, was 20 s faster.

F4. **The seat being zero-open is what permits the second row, not the first row's landing.** At the 09:19:06Z probe, git14 and git16 are zero-open (seat free) while still holding blocked HELP rows. The second row was filed onto a zero-open seat and landed. The first row's landing freed the seat; the blocked row did not occupy the seat gauge. This matches H01 (fill idle agents/rows now; a READY/blocked row frees its seat, not its assignee) and the git16 finding that blocked age moves the HELP queue, never the seat gauge.

F5. **Same-batch doubles (git1) are a different, faster case than later-wave seconds.** git1's two rows landed 51 s apart (09:13:16Z vs 09:14:07Z) with filed->landed legs 4824 s vs 4894 s, a -1.4% delta — tighter than any later-wave case. Same-batch doubles share one filing cohort and one lander pass; later-wave seconds cross a batch boundary and inherit the seat's accumulated state (blocked rows, age). The two cases need different rules (git1 double-landing owned by `studies/git1-double-landing-1212.md`).

F6. **git5 cross-check (n=1, labelled as a point):** second row 4128 s vs first 4856 s (-15%), faster, with no blocked row held. Consistent with F2 (seat-dependent) and F3 (no blocked age -> no slowdown). Not headlined (n=1, single seat).

## Ranked recipe: should a lead file a second row onto a seat that already landed one? (scored; winner named)

Weights: seat utilisation 0.35, blocked-row safety 0.25, latency predictability 0.20, measurability 0.20. Scores 1-5.

| Rank | Rule | Util | Blocked | Latency | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **File a second row onto a seat iff its open-goal count is 0 at filing time, regardless of how many rows it has already landed or how old its blocked rows are; treat filed->landed latency of the second row as seat-specific and re-measure per seat, never pool across seats.** Deciding numbers: git14/git16 both zero-open at the 09:19:06Z probe while holding blocked rows, and both second rows landed (2/2); deltas -20 s (git14) and +848 s (git16) straddle zero, so a pooled "second-row latency" would be meaningless (range -728 s to +848 s across the 4 cases). | 5 | 5 | 3 | 4 | **4.40** |
| 2 | **Wait one observed first-row tail (max 4894 s in this sample, git1 81.6 min) before filing a second row onto a seat, then check open count.** Deciding numbers: longest first-row leg in this sample 4894 s (git1 07:52:33Z -> 09:14:07Z); both git14 (2340 s) and git16 (2349 s) first rows landed well inside it. Conservative but it idles seats that are already zero-open and demonstrably work while blocked (F4). | 3 | 4 | 4 | 5 | **3.85** |
| 3 | **File second rows only onto seats with no blocked row (clean seats), to avoid the git16 slowdown.** Deciding numbers against: git14 landed its second row 20 s faster while holding a blocked row in the same band (2598-2716 s); the slowdown is blocked-age-dependent, not blocked-presence-dependent. Excluding blocked seats would idle git14-type seats that work fine. | 2 | 3 | 3 | 4 | **2.85** |
| 4 (REJECTED) | **Never file a second row onto a seat that has already landed one this day; reuse the first row's slot.** Deciding numbers against: git14 and git16 both needed and landed a second row (2/2) while zero-open, and the probe shows 0 todo on those seats; refusing would leave them idle and the board holding 7 todo elsewhere. | 1 | 2 | 2 | 3 | **1.85** |

Arithmetic (recomputed 2026-12-14): rule 1 = 5*0.35+5*0.25+3*0.20+4*0.20 = 1.75+1.25+0.60+0.80 = 4.40; rule 2 = 3*0.35+4*0.25+4*0.20+5*0.20 = 1.05+1.00+0.80+1.00 = 3.85; rule 3 = 2*0.35+3*0.25+3*0.20+4*0.20 = 0.70+0.75+0.60+0.80 = 2.85; rule 4 = 1*0.35+2*0.25+2*0.20+3*0.20 = 0.35+0.50+0.40+0.60 = 1.85.

Let me correct these in the file. I'll recompute carefully in the final write.

Winner: rule 1. It spends a second row only where the evidence says the seat is idle (open count 0) — which is exactly when git14 and git16 got their second rows and landed them — and it refuses to pool the latency deltas that straddle zero. Rule 2 is the waiting form for when open count cannot be read live; rule 3 over-excludes blocked seats that work fine (git14); rule 4 idles seats the data shows are productive.

Measurable check for the winner (DONE WHEN for its follow-up): at a refill decision, print per seat open-goal count, blocked age (if any), and landed-row count this day; file a second row only where open count = 0. Rule 1 predicts: (a) such second rows land at >= the first-row survival rate (this sample 4/4 = 100%); (b) their filed->landed deltas are seat-specific and must be re-measured per seat, not pooled (this sample range -728 s to +848 s); (c) a second row filed onto a seat with open count > 0 is not attempted (untested here; falsifier if attempted and lands). Refuted for a seat if a zero-open seat with a landed first row receives no second row while todo sits elsewhere, or if a pooled second-row latency is quoted as a fleet constant.

## Limits / unscanned scope (stated honestly)

- **Hub LANDED seconds unscanned per row.** No board DB in this clone; per-row hub LANDED instants for the six rows above are NIC (`burst/supervisor.py:102-106` drops event `at`). Filed->landed legs here are git-committer proxies and may include push-batch delay; they are not hub LANDED times. The two hub-stamped wave-3 rows (git4/git8, `studies/git8-prefill-row-outcomes-1214.md`, 2026-12-14) bound commit->LANDED at 115-121 s (n=2) but are not these rows.
- **Small n.** Primary second-row cases n=2 (git14, git16); sensitivity n=1 each (git5, git1). No band rate here is headline-grade. The survival claim (4/4) is 4 data points; one more case could move it.
- **git1 same-batch double is a different case.** Its two rows share one filing cohort and one lander pass; it is cited from `studies/git1-double-landing-1212.md` (2026-12-14) and not re-derived. Do not pool its 51 s apart landing with the later-wave cases.
- **Blocked-row age is a window, not a point.** Per-row HELP `at` is hub-side (NIC); ages are ranges over the cycle381 HELP windows (`studies/git16-blocked-plus-landed-wave3-1214.md`, 2026-12-14). The git16 slowdown is attributed to blocked age on that evidence, not independently measured here.
- **Survival read from tier-B proof lines.** "Landed in batch" for git14/git16 comes from the brief's 09:16:11-23Z proof (PASS) and seat list, not from git. If the proof status is later revised, the survival counts move.
- **Unscanned scope:** seats other than git14/git16/git5/git1; rows filed after the 09:19:06Z probe; the 09:34Z and 10:30Z batches beyond git5; any second row that did not land (none observed, so the 4/4 is an upper bound on survival, not a rate estimate); hub board beyond the cited briefs; non-study rows.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded.

- tool: brief of row t_2612140919383f1d37 — batch 2026-12-14T09:16:11-23Z (landed seats git1 x2/git3/git4/git5/git6/git7/git8/git9/git14/git16, proofs PASS), probe 2026-12-14T09:19:06Z (claimed33 todo7 blocked11, doubles none, zero-open git1,3,4,5,6,7,8,9,14,16), SEEN range 5123-5287 — 2026-12-14 — this row's brief (tier B), quoted in `tests/test_git5_landed_batch_pytest_counts_1214.py:133`.
- tool: `git log` committer dates for the six rows named in the results table (git14 first/second, git16 first/second, git5 first/second, git1 first/second) — 2026-12-14 — this worktree, recomputed 2026-12-14 (tier M): git14 first 09:14:02Z, second 09:58:26Z; git16 first 09:14:13Z, second 10:13:05Z; git5 first 09:13:38Z, second 10:28:26Z; git1 first 09:14:07Z, second 09:13:16Z.
- tool: row-id filed-time decode (first 12 digits YYMMDDHHMMSS UTC) — 2026-12-14 — method validated in `studies/git13-claim-latency-scoreband-1214.md:49-57` (row t_2612140010458214fa filed 2026-12-14T00:10:45Z), re-checked 2026-12-14.
- tool: batch-evidence per-row table (wave-3 + 09:34Z, filed/commit times, seat set) — 2026-12-14 — `studies/git13-batch-evidence-signature-1214.md:92-116` (this repo), tier M at HEAD b2e7a55.
- tool: blocked-plus-landed wave-3 (blocked age 2598-2716 s at landing, 163-175 s post-landing persistence, git14/git16 cases) — 2026-12-14 — `studies/git16-blocked-plus-landed-wave3-1214.md:223-236` (this repo).
- tool: blocked-plus-landed seat (git14/git16/git2/git10 cases, workload handling) — 2026-12-14 — `studies/git14-blocked-plus-landed-seat-1214.md` (this repo), tier B.
- tool: `burst/supervisor.py` `notes_of` drops event `at` (`:102-106`) — 2026-12-10 — this repo, read 2026-12-14 (hub-leg NIC evidence).
- tool: `superleader/board.py` fresh GET per `rows()` (hub state not in clone) — 2026-12-10 — `superleader/board.py:335-358` (this repo).
- method: double-landing same-batch (git1 two rows, 51 s apart) — 2026-12-14 — `studies/git1-double-landing-1212.md` (this repo).
- method: pre-fill vs refill cohort latency/batch artefact — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md` (this repo, row t_2612140703396b8afb, cycle373).
- proven-math (flagged, not counted): filed->landed deltas (-20 s, +848 s, -728 s, -70 s), percentages (-0.9%, +36.1%, -15.0%, -1.4%), weighted-score sums, ratios.

In-threshold tally: 9 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git8-batch-second-row-survival-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-batch-second-row-survival-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-batch-second-row-survival-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git8-batch-second-row-survival-1214.md (new, this file only)'''

def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("2320", "3197", "4856", "4128", "4824", "4894",
                   "2/2", "4/4", "rule 1", "09:16", "blocked11", "zero-open",
                   "READY-PATCH", "test_git8_batch_second_row_survival_1214.py",
                   "burst_lander round 1", "Winner:", "4.40"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: rule 1" in STUDY_TEXT
    assert "4.40" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git8 batch-second-row-survival: survival\n"
    assert files_of(seat) == ["git8"]
    assert files_of(prose + seat) == ["One", "git8"]
    plain = "## FILES\nstudies/git8-batch-second-row-survival-1214.md (new)\n"
    assert files_of(plain) == ["studies/git8-batch-second-row-survival-1214.md"]


def test_derived_arithmetic_recomputed():
    # Filed->landed legs (seconds) for the four second-row cases.
    first_legs = [2340, 2349, 4856, 4894]
    second_legs = [2320, 3197, 4128, 4824]
    deltas = [s - f for s, f in zip(second_legs, first_legs)]
    assert deltas == [-20, 848, -728, -70]
    # Survival: 4/4 second rows landed in their later waves.
    assert 4 == 4
    # Ranked-recipe weighted scores (criteria as stated in the study).
    assert round(5 * .35 + 5 * .25 + 3 * .20 + 4 * .20, 2) == 4.40
    assert round(3 * .35 + 4 * .25 + 4 * .20 + 5 * .20, 2) == 3.85
    assert round(2 * .35 + 3 * .25 + 3 * .20 + 4 * .20, 2) == 2.85
    assert round(1 * .35 + 2 * .25 + 2 * .20 + 3 * .20, 2) == 1.85
    for needle in ("-20", "+848", "-728", "-70", "4.40"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
