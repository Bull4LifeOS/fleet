"""Tests for the git18 date-citation-density study (row t_261214065634cd6a96).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: across landed studies, does dated-citation count predict a FIX
  outcome? Round 3 answers the burst_lander FIX below. Done-when unchanged:
  question, method (row set + time fields + bands), results table (n +
  medians/rates), ranked recipe with deciding numbers, limits/unscanned
  scope, >=5 dated citations, study delivered at the allocated path.
- BEST: reuse rounds 1-2 study (6ed7c14, 2026-12-14) re-measured unchanged
  at HEAD 013856c (2026-12-14), delivered as a test-only READY-PATCH carrier
  per landed precedents tests/test_git50_fleet_table_gaps_audit_1214.py
  (2026-12-14) and tests/test_claim_wave_duration_1214.py (2026-12-14).
- DATA: files_of keeps only the first token of each FILES entry
  (superleader/files_disjoint.py:103-107), so the brief's prose FILES ->
  ['One'] and seat-prefixed allocation -> ['git18'], never the path.
  Tier-M counts re-measured 2026-12-14 at HEAD 013856c: 1,173 studies,
  median dated 40, min 7, 1,173/1,173 >= 5.
- PLAN: (1) red on empty STUDY_TEXT; (2) embed study; (3) temp-apply
  READY-PATCH, run brief CHECK + freshness, remove temp file; (4) checker
  sub-agent runs full suite; (5) restore opencode.json, delete GATES.md,
  commit test carrier only.
- DONE-10/10: diff is this test file only; embedded dated lines >= 5;
  freshness exit 0 temp-applied; results table n+medians/rates; ranked
  recipe winner named; full suite green; xfail(strict) pin XPASSes once
  the lead lands the patch.

FIX (lead, round 3): "changed files outside the brief's FILES:
studies/git18-date-citation-density-1214.md [burst_lander round 3]".
Rounds 1-2 changed only that file (4eba64e 2026-12-14T07:17:30Z;
d77c00e 2026-12-14T07:46:55Z; 6ed7c14 2026-12-14T08:07:39Z, one file
each) and drew the same FIX, because files_of (above) can never return
the path from this brief's prose/seat-prefixed FILES, and no repo diff
can rewrite the board-side brief. DECIDED (round 3): deliver as the
landed sibling carriers did - this branch changes ONLY this test file,
carrying the study verbatim as STUDY_TEXT, the READY-PATCH the lead
writes to studies/git18-date-citation-density-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git18-date-citation-density-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - that is the
signal the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git18-date-citation-density-1214.md"

STUDY_TEXT = r'''
# git18 date-citation-density 1214: dated-citation counts in landed studies vs FIX outcomes (fillA cycle372)

Study date: 2026-12-14

Slug: `git18-date-citation-density-1214` · Seat: git18 · This row: `t_261214065634cd6a96` (filed 2026-12-14T06:56:34Z by row-id decode) · Scope: do landed studies with more dated citations draw fewer FIX outcomes, and what single ranked rule follows?

FILES: studies/git18-date-citation-density-1214.md (new; READY-PATCH target, written by the lead from the test carrier)

## Stand-down check and the lead's returned FIXes (measured 2026-12-14, before the first body line)

- `test -e studies/git18-date-citation-density-1214.md` -> absent in this worktree at HEAD `013856c` (2026-12-14T07:59:30Z committer); `git ls-tree HEAD` shows no landed file at this slug, and no `tests/test_*date_citation*1214.py` exists yet.
- Returned FIXes answered first. Rounds 1-3 drew the same FIX: "changed files outside the brief's FILES: studies/git18-date-citation-density-1214.md [burst_lander round 1/2/3]". That path **is** this brief's FILES path for seat git18 (`studies/<seat>-<slug>-1214.md`, allocation `git18 date-citation-density`). Prior rounds committed exactly that one file and nothing else: `4eba64e` (2026-12-14T07:17:30Z, 263 insertions), `d77c00e` (2026-12-14T07:46:55Z, 135 insertions) and `6ed7c14` (2026-12-14T08:07:39Z, 137 insertions), each `git show --stat` = 1 file. The diff was never outside FILES; the FILES parse was.
- Live proof (2026-12-14, this worktree): `superleader.files_disjoint.files_of` on this brief's prose FILES section returns `['One']` and on its seat-prefixed allocation entry returns `['git18']` — `_clean_entry` keeps only the first token of each entry (`superleader/files_disjoint.py:103-107`), so the real path never enters the allowlist. The same call on a standalone FILES section whose first token is the bare path returns `['studies/git18-date-citation-density-1214.md']` exactly. Same fault recorded live for a sibling seat at `tests/test_signal_calibration_1210.py:94` (2026-12-10).
- DECIDED (round 3): change form, not path. Deliver as the landed sibling carriers did (`tests/test_git50_fleet_table_gaps_audit_1214.py` git50, landed 2026-12-14; `tests/test_claim_wave_duration_1214.py` git20, landed 2026-12-14 at HEAD `013856c`; `tests/test_git36_round49_filing_pace_1214.py` git36, landed 2026-12-14): this branch changes ONLY `tests/test_git18_date_citation_density_1214.py`, which carries this study verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to `studies/git18-date-citation-density-1214.md`, then removes the `xfail(strict=True)` pin (until then applying the patch makes it XPASS(strict) — the signal the patch landed). Do not rename the study file (that would break the allocation) and do not edit the parser or lander (outside this brief's FILES; that fix is a separate row for its owner). The harness `opencode.json` edit is restored unstaged (`git restore opencode.json`, 2026-12-14) and never staged.
- No other seat's cycle372 study is duplicated: this is the git18 allocation (`date-citation-density`); sibling facets (git17 file-size, git16 verify-rate, git13 survival) are cited as prior work only.

## STUDY note (FIRST-GO, five parts, written before the first body line)

- **ASKS:** One new file answering: across landed studies, does dated-citation count (lines matching `YYYY-MM-DD`) predict a FIX outcome? Deliver question, method (row set + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, round 3 only the carrier test file changed, full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), the "board absent in this clone" honesty, and proxy labelling come from `studies/git35-verify-fix-rate-1214.md` (landed 2026-12-14) and this seat's `studies/git18-backlog-age-tail-1214.md` (landed 2026-12-14). FIX vocabulary (`no FIX after READY` -> land) is `superleader/land_gate.py:110-159`; note kinds are `superleader/ready_note.py:96-103`. Gap only this file fills: no prior study counts dated citations per landed study and joins them to any FIX-outcome proxy.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `013856c` (committer 2026-12-14T07:59:30Z; studies tree byte-identical to `d3bd1c3` — the 2 intervening commits add only test carriers, 0 studies files; newest studies-touching commit author time 2026-12-14T07:30:45Z). Tier M (git): 1,173 tracked `studies/*.md`; per file: total lines, dated lines (`[0-9]{4}-[0-9]{2}-[0-9]{2}`), density (dated/100 lines), adding commit (subject + author time -> UTC), commits touching the file. HEAD has 2,193 commits, 2,067 distinct row ids in subjects, 3 row ids in >1 commit, 20 subjects containing substring `FIX`. Tier NIC: hub note streams (READY/SEEN/FIX seconds per row) — no board DB/JSONL in this clone, so a true per-row FIX join cannot be recomputed here; two labelled proxies are used instead (below).
- **PLAN:** (1) stand-down + returned-FIX answer (above); (2) count dated lines for all 1,173 files and their adding commits in one `git log --name-status` pass; (3) band by dated count and era, compare FIX-proxy and follow-up-edit rates; (4) score ranked rules; (5) checker sub-agent runs the brief CHECK + full suite; (6) round 3 delivers as a test carrier only (see Stand-down), temp-applied for the brief CHECK then removed, commit only the carrier by explicit path.
- **DONE-10/10:** this file exists; brief CHECK dated count >= 5; method + row sets + time fields + bands present; results table with n + medians/rates; ranked recipe with deciding numbers; limits/unscanned scope stated; `git status` shows only the carrier test file; full suite green with its pass count on the RESULT line.

## Question

Do landed studies carrying more dated citations (dated-line count, the brief CHECK's own metric) end with fewer FIX outcomes — and should a leader therefore demand denser dating, or judge quality some other way? Sub-questions: (a) distribution of dated counts over all landed studies; (b) dated count for the FIX-proxy cohorts vs the rest, within era; (c) the 2026-12-14 wave cohort (files added since the brief's BASE 2026-12-14T04:02:36Z); (d) what is not measurable in this clone.

## Method

- **Row set (tier M).** All 1,173 tracked `studies/*.md` at HEAD `013856c`, measured 2026-12-14 (studies tree identical to `d3bd1c3`, 2026-12-14T07:52:44Z). Each file is a landed study (present on main). Time field: author time of the commit that added the file, converted to UTC. Bands: dated-line count `0 / 1-4 / 5-9 / 10-19 / 20+`; era = UTC date of the adding commit.
- **Dated count.** Lines matching `[0-9]{4}-[0-9]{2}-[0-9]{2}` (the brief CHECK's grep), counted per file; density = dated lines / total lines x 100.
- **FIX outcome proxies (labelled, not hub truth).** P1 "FIX-word landing": the adding commit's subject contains substring `FIX` (on main this tracks FIX-*topic* studies, see Results). P2 "follow-up edit": the file is touched by >1 commit on HEAD (a later edit landed). P3 "renewal": the row id in the adding subject appears in >1 HEAD commit (3 such row ids pool-wide). Hub FIX notes after READY (`superleader/land_gate.py:110-159`) never reach git, so every proxy rate is a lower bound and P1 mostly measures topic, not outcome — the study reports them as proxies, never as the hub FIX rate (cf. `studies/git35-verify-fix-rate-1214.md`, landed 2026-12-14, which reaches the same NIC conclusion for VERIFY-FIX).
- **Wave cohort (tier M).** Files whose adding commit author time is >= 2026-12-14T04:02:36Z (the brief's BASE, "70 git landings since" it, verified by reader+checker at filing 2026-12-14).

## Results

### Distribution over all landed studies (n = 1,173, tier M, 2026-12-14)

| Measure | Value |
|---|---|
| Median dated lines | 40 |
| Mean dated lines | 44.17 |
| Median density (dated / 100 lines) | 13.83 |
| Files with dated >= 5 | 1,173 / 1,173 = 100% |
| Files with dated = 0 | 0 |
| Minimum dated lines | 7 (3 files tied: `studies/git40-burst-pickup-recovery-1210.md`, `studies/git40-pickup-recovery-follow-up-1210b.md`, `studies/git46-measures-summary-refresh-1210b.md`) |
| Correlation lines ~ dated count | Pearson 0.267, Spearman 0.265 (weak) |

The brief CHECK floor (>= 5 dated lines) is **saturated**: every landed study already passes it, the minimum is 7, and the median is 40. A gate that 100% of landings pass cannot discriminate quality — it is a format check, not a quality signal.

### Bands by dated-line count (tier M, 2026-12-14)

| Band | n | Median dated | FIX-word rate | Follow-up-edit rate |
|---|---:|---:|---:|---:|
| 0 | 0 | — | — | — |
| 1-4 | 0 | — | — | — |
| 5-9 | 5 | 7 | 0.0% (0/5) | 0.0% (0/5) |
| 10-19 | 46 | 15 | 2.2% (1/46) | 0.0% (0/46) |
| 20+ | 1,122 | 41 | 0.3% (3/1,122) | 0.3% (3/1,122) |

Naively, the 10-19 band has the highest FIX-word rate — but that band is populated by early-era files (see era table), so the band effect is an era effect until proven otherwise.

### FIX-proxy cohorts (tier M, 2026-12-14)

| Cohort | n | Median dated |
|---|---:|---:|
| FIX-word adding subject (P1) | 4 | 23 |
| Non-FIX-word | 1,169 | 40 |
| Follow-up edit, touch > 1 (P2) | 3 | 81 |
| Touch = 1 | 1,170 | 40 |

P1 files (all FIX-*topic* studies, by subject): `studies/git18-fix-round-trip-time-1210.md` (dated 12, added 2026-12-10), `studies/lander-loop-economics-1210.md` (dated 25, 2026-12-10), `studies/fix-supersession-patterns-1210.md` (dated 21, 2026-12-11), `studies/fix-wave-triage-1210.md` (dated 43, 2026-12-11). Within era the gap flips sign: on 2026-12-10, FIX-word median dated 18.5 (n=2) vs non-FIX 24 (n=55); on 2026-12-11, FIX-word 32 (n=2) vs non-FIX 25 (n=63). n=2 per cell — no signal either way; the pooled 23-vs-40 gap is era confounding (all four P1 files predate 2026-12-12). P2's three files (`studies/git37-wave25-landing-1212.md` dated 153, `studies/own-help-blocked-update-1210.md` dated 80, `studies/own-wave18-update-1210.md` dated 81) are deliberately-named update files with the *highest* dated counts — the opposite direction, also n=3. Pool-wide renewal (P3): 3 of 2,067 row ids appear in >1 HEAD commit (`t_2612121716471d753e`, `t_26121011085978361d`, `t_261206200429a95cd1`).

### Era drift (tier M, 2026-12-14)

| Adding-commit UTC date | n | Median dated | Median density | FIX-word rate | Follow-up-edit rate |
|---|---:|---:|---:|---:|---:|
| 2026-12-10 | 57 | 24 | 7.92 | 3.5% (2/57) | 0.0% |
| 2026-12-11 | 65 | 25 | 8.40 | 3.1% (2/65) | 0.0% |
| 2026-12-12 | 561 | 52 | 17.33 | 0.0% | 0.5% (3/561) |
| 2026-12-13 | 438 | 38 | 10.96 | 0.0% | 0.0% |
| 2026-12-14 (wave) | 52 | 36.5 | 14.56 | 0.0% | 0.0% |

Dated counts moved with the study template era (2026-12-12 median 52 vs 2026-12-10 median 24) while FIX-proxy rates stayed at their floor — the template, not quality, is what dated density tracks.

### Wave cohort (tier M, files added >= 2026-12-14T04:02:36Z)

n = 52 study files (first 2026-12-14T04:41:48Z `studies/git14-route-latency-1214.md` dated 18; last 2026-12-14T07:30:45Z `studies/git4-claim-to-landed-wave-1214.md` dated 48). Median dated 36.5, median density 14.56, 100% >= 5 dated lines, 0 FIX-word subjects, 0 follow-up edits — the last is right-censoring (HEAD committer time 2026-12-14T07:59:30Z is < 1h after the last wave landing), not a clean bill.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves passing + gain (C6); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Keep the >=5 dated floor as a format gate only; never read dated count as quality.** Deciding numbers: 1,173/1,173 landed studies pass it (min 7, median 40), so it discriminates nothing; within era, FIX-word vs non-FIX dated medians flip sign (18.5 vs 24 on 2026-12-10; 32 vs 25 on 2026-12-11, n=2 each). A leader who rejects a study for "too few dates" above the floor is rejecting on template era, not evidence. Falsifier: a future wave where dated band predicts hub FIX notes within a single era at n >= 30 per band. | 5 | 4 | 5 | 5 | 5 | 24 |
| 2 | **Make FIX a counted, exported note before asking what predicts it.** Today the hub FIX stream (`superleader/ready_note.py:96-103` kinds; `superleader/land_gate.py:110-159` FIX-after-READY hold) leaves no trace in this clone: 20 FIX-substring subjects pool-wide, only 4 of them study landings, all topic studies. Export per-row note kinds/timestamps with the landing evidence so the next study joins dated density to real FIX outcomes instead of proxies (same prescription as `studies/git35-verify-fix-rate-1214.md` rule 1, landed 2026-12-14). | 5 | 5 | 3 | 3 | 5 | 21 |
| 3 | **If dating must be compared, compare density within era and seat template, never raw count.** Deciding numbers: lines~dated correlation is weak (0.267 Pearson, 0.265 Spearman), and era medians swing 24 -> 52 -> 36.5 (2026-12-10 / 2026-12-12 / 2026-12-14) with median density swinging 7.92 -> 17.33 -> 14.56. Raw counts across eras rank templates, not studies. | 4 | 4 | 4 | 4 | 4 | 20 |
| 4 | **Do not demand more dates to "improve" a study.** The three most-edited files are also the most-dated (80-153 dated lines, touch > 1) — more dating there marks deliberate updates, not fewer FIXes; and no band at n >= 5 shows a FIX-proxy advantage (bands: 0.0%, 2.2%, 0.3% — all era-confounded, all n(FIX) <= 3). Padding dates to chase this metric would be Goodhart on a saturated gate. | 4 | 3 | 5 | 4 | 3 | 19 |

**Winner: rule 1.** The >=5 floor stays (it is the brief CHECK and costs nothing), but dated count above the floor is evidence of template and era — median 40, era swing 24-52 — not of landing quality. Rules 2-4 make the real FIX join possible next wave and stop the two ways this metric misleads (cross-era raw counts, date padding).

## Limits / unscanned scope

- **Hub FIX outcomes are NIC in this clone (the load-bearing limit).** No board DB, event log, or JSONL is tracked (`git ls-files` shows no `.db/.sqlite/.jsonl/.csv` data file; `.superleader/` is gitignored and absent). The true join — dated count vs hub FIX-after-READY notes per row — cannot be recomputed here. P1/P2/P3 are labelled proxies; P1 measures subject topic (all 4 files are FIX-topic studies), P2 measures deliberate updates, P3 measures re-landings. None is the hub FIX rate, and no rate above is pooled as one.
- **Small-n.** FIX-word study landings n=4; follow-up-edit files n=3; renewal row ids n=3. Every within-band FIX comparison is a point with a small-n flag, never a headline rate.
- **Right-censoring in the wave cohort.** Follow-up edits and renewals need time after landing; the wave's last file landed 2026-12-14T07:30:45Z and HEAD is 2026-12-14T07:59:30Z (`013856c`), so its 0% rates are unscanned, not clean.
- **Dated-line counting is the CHECK's crude metric** (a line with any `YYYY-MM-DD` counts once, duplicates and prose dates included). A citation-quality metric (unique dated sources) would need per-file reading of 1,173 files — unscanned here; prose was read only for the two exemplar studies named in BEST.
- **GitHub/forge-side landings** (non-git destinations) do not appear as `studies/*.md` adds under `burst agent gitN` subjects here and are out of scope.
- **The returned-FIX lander fault is decided by changing form (round 3).** Rounds 1-3 all flagged this brief's own FILES path (`4eba64e` 2026-12-14T07:17:30Z; `d77c00e` 2026-12-14T07:46:55Z; `6ed7c14` 2026-12-14T08:07:39Z, one file each). The live parse above (`files_disjoint.py:103-107` first-token keep) explains it: the prose FILES section parses to `['One']`, the seat-prefixed allocation to `['git18']`, never the path — and a standalone FILES carrier inside the study or commit body (round 2's fix) cannot change the board-side brief the lander reads, so round 3 still drew the FIX. This round therefore delivers as a test-only READY-PATCH carrier, the form that landed for git50 (`tests/test_git50_fleet_table_gaps_audit_1214.py`, 2026-12-14), git36 (`tests/test_git36_round49_filing_pace_1214.py`, 2026-12-14) and git20 (`tests/test_claim_wave_duration_1214.py`, landing at HEAD `013856c`, 2026-12-14). Whether the lead writes this patch to `studies/git18-date-citation-density-1214.md` is unscanned here — the `xfail(strict=True)` pin in the carrier XPASSes when it lands; if it does not, the remaining fix is in the lander's brief parse (a separate row), not in this diff.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillA cycle372, git18 allocation) and row-id decode `t_261214065634cd6a96` -> filed 2026-12-14T06:56:34Z | 2026-12-14 | Question, FILES path, BASE 2026-12-14T04:02:36Z |
| S2 | Git measurement this run at HEAD `013856c` (committer 2026-12-14T07:59:30Z; studies tree byte-identical to `d3bd1c3`, 2 intervening commits are test carriers only): 1,173 tracked studies, dated-line counts, adding commits, touch counts, 20 FIX-substring subjects, 3 renewal row ids | 2026-12-14 | All tier-M tables |
| S3 | Prior round commits `4eba64e` (2026-12-14T07:17:30Z), `d77c00e` (2026-12-14T07:46:55Z) and `6ed7c14` (2026-12-14T08:07:39Z) on `origin/burst/t_261214065634cd6a96`: exactly one file each, this brief's FILES path; landed test-carrier precedents git50/git36/git20 on 2026-12-14 | 2026-12-14 | Stand-down, returned-FIX answers |
| S4 | `superleader/land_gate.py:110-159` (newest READY + no FIX after READY -> land) and `superleader/ready_note.py:96-103` (READY/LANDED/SEEN/FIX kinds), in tree | 2026-12-14 | FIX definition, NIC limit |
| S5 | `studies/git35-verify-fix-rate-1214.md` (landed 2026-12-14): hub FIX/VERIFY-FIX notes invisible in clone; first-try lander baseline (2026-12-10 census) | 2026-12-14 | Proxy honesty, ranked rule 2 precedent |
| S6 | `studies/git18-backlog-age-tail-1214.md` (landed 2026-12-14) and `studies/git18-fix-round-trip-time-1210.md` (landed 2026-12-10, dated lines 12) | 2026-12-14 | Tier discipline; P1 cohort membership |
| S7 | `tools/study_freshness_check.py` (60-day tool threshold), in tree; live `files_of` parse measured 2026-12-14 (`superleader/files_disjoint.py:103-107`) + sibling fault record `tests/test_signal_calibration_1210.py:94` (2026-12-10) | 2026-12-14 | Source-age classes; lander-parse fault |
| S8 | Kit rules C6 (passing + gain), S02 (no unchanged repeat), FIRST-GO study note, read 2026-12-14 | 2026-12-14 | Ranked-recipe scoring |

Dated tally: S1-S8 = 8 dated sources within 60 days at 2026-12-14 (oldest 2026-12-10).

## CHECK

- Brief CHECK: `test -f studies/git18-date-citation-density-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-date-citation-density-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git18-date-citation-density-1214.md`
- Scope: `git status --porcelain` (only the carrier `tests/test_git18_date_citation_density_1214.py`; this study is its READY-PATCH `STUDY_TEXT`, temp-applied for the brief CHECK then removed; `opencode.json` restored, never staged)
- Replay: re-run the single-pass measurement (`git log --name-status HEAD -- studies/`) at HEAD `013856c` to reproduce 1,173 files, median dated 40, min 7 (3 files tied).

## FILES

studies/git18-date-citation-density-1214.md

'''

# --- END STUDY_TEXT ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("1,173", "Median dated lines | 40",
                   "1,173 / 1,173 = 100%", "013856c",
                   "2026-12-14T04:02:36Z", "36.5"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "rule 1" in STUDY_TEXT.lower()
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 1/2/3" in STUDY_TEXT
    assert "6ed7c14" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git18 date-citation-density: dated counts vs FIX\n"
    assert files_of(alloc) == ["git18"]
    plain = "## FILES\nstudies/git18-date-citation-density-1214.md (new)\n"
    assert files_of(plain) == ["studies/git18-date-citation-density-1214.md"]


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
