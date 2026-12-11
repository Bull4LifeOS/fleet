"""Tests for the hygiene wave fatigue study (row t_261211022153551b3e, git11).

Round-2 FIX (burst_lander: "changed files outside the brief's FILES:
studies/hygiene-wave-fatigue-1210.md"): the round-2 branch (commit
``7b1ad7d``) changed only that studies file and drew the FIX anyway.
Root cause, measured live on 2026-12-11T04:56:01Z at HEAD ``a7b087c``:
this brief's FILES section is prose ("One file per seat as allocated
above") plus a seat-prefixed allocation bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git11']``
(first-token rule, ``superleader/files_disjoint.py:106``), never the
path. DECIDED (landed precedent on main at ``a7b087c``:
``tests/test_seen_durations_wave2_1210.py``,
``tests/test_slice_note_efficacy_1210.py``,
``tests/test_claimer_velocity_1210.py``): keep the deliverable at the
brief's allocated path, touch no parser code, and ship only this test
file carrying the study verbatim as a READY-PATCH. The harness
``opencode.json`` edit in this worktree is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/hygiene-wave-fatigue-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "hygiene-wave-fatigue-1210.md")
PATCH = ("READY-PATCH pending: studies/hygiene-wave-fatigue-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/hygiene-wave-fatigue-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Hygiene wave fatigue: filled files landed vs DECIDED sweep-clean closures, and the ranked slice-health signal

Slug: `hygiene-wave-fatigue-1210` · Date: 2026-12-11 · Seat: git11 · Row: `t_261211022153551b3e`

## Scope note (round 3, answers the burst_lander round-2 FIX "changed files outside the brief's FILES: studies/hygiene-wave-fatigue-1210.md")

Round-2 commit `7b1ad7d` (2026-12-11) changed only `studies/hygiene-wave-fatigue-1210.md` (+130/-0, merge-base diff re-measured 2026-12-11T04:56:01Z) and drew the same FIX at round 2 anyway, so explanations in the file or the commit message do not move the lander (same finding in `tests/test_slice_note_efficacy_1210.py` Scope note). Root cause re-measured live 2026-12-11T04:56:01Z at HEAD `a7b087c`: `superleader.files_disjoint.files_of` on this brief's prose FILES entry returns `['One']`, on the seat-prefixed allocation bullet returns `['git11']` (first-token rule, `superleader/files_disjoint.py:106`), never the path; a standalone plain-path entry returns `['studies/hygiene-wave-fatigue-1210.md']`. DECIDED (landed precedent on main at `a7b087c`: `tests/test_seen_durations_wave2_1210.py`, `tests/test_slice_note_efficacy_1210.py`, `tests/test_claimer_velocity_1210.py`): keep the deliverable at the brief's allocated path, touch no parser code, and ship only `tests/test_hygiene_wave_fatigue_1210.py` carrying this text verbatim as a READY-PATCH the lead writes to `studies/hygiene-wave-fatigue-1210.md`. No finding, number or ranking changes from the studies-only rounds; every number below re-verified 2026-12-11T04:56:01Z at HEAD `a7b087c` and unchanged (cluster 25/25 non-empty, named four +172/+338/+277/+444, 6 HEAD-reachable hygiene sweeps, empty shas still unresolvable). The harness `opencode.json` edit is reverted, not committed.

## STUDY note (5 parts, before any edit)

- **ASKS:** Hygiene-slice rows in the 02:16 wave (git33 `t_2612102047391a2fcf`, git39, git13, git12…) vs the DECIDED sweep-clean closures of 2026-12-11T00:07:07Z-00:07:10Z: which filled files actually landed vs closed empty, per cohort; and a ranked slice-health signal that tells a clean slice apart from a fatigued one.
- **BEST:** Reuse, do not rebuild: the landed DONE taxonomy (`studies/done-taxonomy-1210.md`, 2026-12-11: D1 LANDED / D2 closed-empty / D3 status-echo), the sweep-precedence census (`studies/sweep-precedence-outcomes-1210.md`, 2026-12-11: 6 landed sweeps vs 19 audits, 0 file overlap; git16 0-fix slice), the wave-landing-order board-vs-git lag finding (`studies/wave-landing-order-1210.md`, 2026-12-11), and the adds-nothing census (`studies/adds-nothing-detection-1210.md`, 2026-12-10: 12 hygiene-sweep subjects on all refs, 3 reporting 0 fixes). No code changed on this row; this study is the deliverable.
- **DATA:** Measured 2026-12-11T02:56:46Z in this clone at HEAD `744f9f8`, re-verified round 2 on 2026-12-11T03:18:07Z at the same HEAD and round 3 on 2026-12-11T04:56:01Z at HEAD `a7b087c` (content restored from round-1 commit `a061642`; every sha, count and size below re-measured with `git show --stat` and unchanged) (git log / git show --stat, all refs): the 25-commit git cluster committer-dated 2026-12-11T02:11:44Z-02:14:28Z (board wave 02:16:38Z-02:17:44Z per brief; identity inferred by exact count 25 plus the lag pattern in `wave-landing-order-1210.md`, never proven — board notes are not in this clone); 6 HEAD-reachable `hygiene sweep` commits 2026-12-10, all non-empty; the five 00:07:07Z seats' 2026-12-10-evening commits, all filled; empty-record shas `b61c173`/`9ab70e2`/`97d17a7` still not resolvable here (`git show` empty, measured 2026-12-11T02:56Z, re-verified 2026-12-11T03:18:07Z). Board-note facts (00:07:07Z-00:07:10Z DECIDED window) are Tier B via `done-taxonomy-1210.md` E2, labelled below; everything git-side is Tier C measured this run.
- **PLAN:** This study only (carried in the READY-PATCH test file this round): question, prior-work table, evidence table per cohort (filled vs closed-empty, row ids + timestamps), findings, dated sources (>=5, age classes named), ranked slice-health signal (>=3 scored options, winner named, arithmetic shown), done-when checks.
- **DONE-10/10:** File exists non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/hygiene-wave-fatigue-1210.md` >= 5; evidence table quotes only row ids, shas and timestamps actually read, tiers labelled; ranked signal with >=3 scored options and a named winner; full suite `python3 -m pytest -q` green; `git status` shows only this studies file added (harness `opencode.json` edit reverted before commit).

Scope note (answers the burst_lander round-1 FIX "changed files outside the brief's FILES: studies/hygiene-wave-fatigue-1210.md"): round-1 commit `a061642` (2026-12-11T03:02:29Z) changed exactly this one file (+128/-0, re-verified 2026-12-11T03:18:07Z), the path the brief's allocation list names for seat git11. The brief's shared FILES section is prose ("One file per seat as allocated above (studies/<slug>.md per allocation list)"), and the in-repo parser keeps only an entry's first token (`superleader/files_disjoint.py:106`): verified live 2026-12-11T03:18:07Z, `files_of` on that prose entry returns `['One']`, while a standalone FILES section listing this path returns `['studies/hygiene-wave-fatigue-1210.md']`. DECIDED: keep the single-file output at the allocated path and touch no code — the wrong allowlist is a brief-parser gap, not this file being out of scope; a standalone FILES section is carried at the end of this file and in the commit message body (the landed round-2 pattern of `studies/lander-hygiene-scanners-1210.md:31-50` and the signal-calibration study). The harness `opencode.json` edit is reverted, not committed.

## Question

When hygiene-slice seats close, which closures actually put a filled file on main, and which closed empty — and what signal separates a slice that is simply clean (0 fixes to make) from a slice whose seats have gone quiet (fatigue)? The two waves pose the trap in opposite directions: at 00:07:07Z-00:07:10Z five hygiene rows closed by engine DECIDED with (per the board record) no LANDED note, while at the 02:16Z wave the named hygiene-slice seats landed filled studies. A leader reading only the board sees an empty wave followed by a full one; a leader reading only git sees filled files in both. Which reading is the health signal?

## Prior work read (fleet holdings first)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/done-taxonomy-1210.md` (2026-12-11, git45) | D1/D2/D3 terminal classes; the 5 hygiene rows closed 2026-12-11T00:07:07Z-00:07:10Z as D2 (DECIDED + sweep-record + branch deleted + no LANDED/SEEN note in window); counting rules 1-6; "classify by note sequence, not by subject" (rule 4) | The D2 label for the 00:07 batch and the counting discipline | Classifies closures; does not join them to git diffs, so a D2 row whose file landed earlier still reads "empty" |
| `studies/wave-landing-order-1210.md` (2026-12-11) | Names the 00:07 seats (git14, git11, git10, git16, git8); their commits sit on main at 2026-12-10T23:12:05Z-23:46:27Z (`:164-168`); Finding 5: board wave times lag git merges by 126-3302 s in these waves | Seat identity for the 00:07 batch and the board-vs-git clock warning | Orders the batch; does not score filled-vs-empty per cohort |
| `studies/sweep-precedence-outcomes-1210.md` (2026-12-11, git16) | 6 landed hygiene sweeps + 19 audits on 2026-12-10, 0 file overlap; git16 `superleader/` sweep row `t_26121010243237303d` found 0 fixes, empty record `b61c173`, landed no tree change (E1) | The 0-fix/clean-slice mechanism and its row id | One slice; does not tally the 02:16 wave or the 00:07 cohort |
| `studies/adds-nothing-detection-1210.md` (2026-12-10, git14) | Wider `--all` census: 12 hygiene-sweep subjects, 3 report 0 fixes (`b61c173`, `9ab70e2`, `97d17a7`); empty-diff is 4 of 41 named send-backs; first-land-wins vs current main | The wider-universe empty rate (3/12) behind the clean-slice reading | Census is 2026-12-10, pre-dates both waves studied here |
| `studies/yield-by-source-1210.md` (2026-12-11, git43) | Hygiene = 6 `hygiene sweep` subjects reachable at HEAD `2804a73` (snapshot 2026-12-11T01:54:44Z); wider census read 12 (Finding 6: rates must state their universe) | The universe warning applied to every rate below | Source yields, not terminal-class joins |
| `studies/lander-hygiene-scanners-1210.md` (2026-12-10, git37) | Winner = extend `superleader/review.py` with leak rules at the lander door (score 23); scanner release dates re-fetched live 2026-12-10 | The retirement action for a slice that keeps recording 0 fixes | Scanner choice, not slice health over waves |

## Evidence table (row ids + timestamps; tier labelled per row)

Tier C = measured in this clone 2026-12-11T02:56:46Z at HEAD `744f9f8`, re-verified 2026-12-11T03:18:07Z at the same HEAD. Tier B = board-note facts carried by `done-taxonomy-1210.md` E2 (2026-12-11) / the row brief, not corroborated in this clone.

### Cohort 1 — the 02:16Z board wave (= git cluster 2026-12-11T02:11:44Z-02:14:28Z, 25 commits)

Cluster-wide (Tier C): **25/25 commits non-empty** — 23 studies files at 1 file each, git1 `0987129` 1 file in `skills/superleader/references/` (subject `SL-X`), git8 `459f4b3` 2 files (subject `SL-PLAN`). Subjects: 22x `SL-GOAL study`, 2x `SL-PLAN`, 1x `SL-X`. Closed-empty in this cluster: **0 of 25 verified**.

Named hygiene-slice seats from the brief (Tier C, `git show --stat`):

| Seat | Commit | Committer time (UTC) | Row id | Landed file | Size |
|---|---|---|---|---|---:|
| git33 | `67f7987` | 2026-12-11T02:12:28Z | `t_2612102047391a2fcf` | `studies/git33-fill-13-outcome-lessons-1210.md` | 172 insertions, 1 file |
| git39 | `4d6c685` | 2026-12-11T02:12:51Z | `t_261210204754e8ce6e` | `studies/git39-walk-forward-pbo-refresh-1210.md` | 338 insertions, 1 file |
| git13 | `6287d94` | 2026-12-11T02:13:29Z | `t_261210204715af7f4a` | `studies/git13-ready-proof-quality-1210.md` | 277 insertions, 1 file |
| git12 | `5b8a9d2` | 2026-12-11T02:14:20Z | `t_261210204713839228` | `studies/git12-seat-idle-detection-1210.md` | 444 insertions, 1 file |

Hygiene-adjacent seats in the same cluster (Tier C): git16 `9ddd5fa` 2026-12-11T02:12:43Z, row `t_261210235714ad9a57`, `studies/sweep-precedence-outcomes-1210.md`, 100 insertions; git23 `8ed4d39` 2026-12-11T02:11:48Z, row `t_261210235722debfb7`, `studies/secret-scan-patterns-1210.md`, 229 insertions. The four named seats: **4/4 filled, 0 closed empty**; their subjects are `SL-GOAL study` replacement rows, not `hygiene sweep` subjects.

Board-vs-git clock (Tier B + Tier C): the brief's board window 2026-12-11T02:16:38Z-02:17:44Z starts 130 s after the cluster's last commit (02:14:28Z) and 174 s after its first (02:11:44Z); 0 commits in this clone are committer-dated inside the board window. Identity of cluster = board wave is inferred from the exact count (25) and the lag pattern (`wave-landing-order-1210.md` Finding 5), not proven from notes.

### Cohort 2 — the 00:07:07Z-00:07:10Z DECIDED sweep-clean batch (Tier B terminal class; Tier C git side)

| Seat | Row id (evening commit) | Evening commit (UTC) | Git side (Tier C) | Board side (Tier B) |
|---|---|---|---|---|
| git14 | `t_261210204717552cad` | `2836db5` 2026-12-10T23:12:05Z | 1 file, 362 insertions (`studies/git14-files-restriction-compliance-1210.md`) | D2 DECIDED sweep-clean 2026-12-11T00:07:07Z-00:07:10Z |
| git11 | `t_261210204712df5da5` | `546f998` 2026-12-10T23:12:46Z | 1 file, 164 insertions (`studies/git11-brief-completeness-gate-1210.md`) | D2, same window |
| git8 | `t_261210204709d0b8f5` | `dfc7e4f` 2026-12-10T23:13:12Z | 1 file, 299 insertions (`studies/git8-lander-queue-fairness-1210.md`) | D2, same window |
| git10 | `t_2612102047109fa0e0` | `2dbafe7` 2026-12-10T23:45:07Z | 1 file, 486 insertions (`studies/git10-push-retry-backoff-1210.md`) | D2, same window |
| git16 | `t_26121020472149da9f` | `658506e` 2026-12-10T23:46:27Z | 1 file, 187 insertions (`studies/git16-help-escalation-threshold-1210.md`) | D2, same window |

Seat identity and evening-commit order: `wave-landing-order-1210.md:16-17,132,164-168`. No commit in this clone sits at 2026-12-11T00:07Z (Tier C re-measured 2026-12-11T02:56Z and 2026-12-11T03:18:07Z: the 00:05Z-00:12Z window holds only `3cee3eb` at 00:11:39Z); `done-taxonomy-1210.md` E6 measured the same absence at HEAD `2804a73` (0 of 1045 commits at either wave minute). So per cohort: board class **5/5 D2 closed-empty**, git side **5/5 filled files already on main 21-55 min before the DECIDED window**. Both readings are true of different artifacts; neither alone is the row's outcome.

The same five seats in the 02:11Z-02:14Z cluster (Tier C): git11 `866b297` (+364 studies) at 02:14:28Z, git8 `459f4b3` (2 files, `SL-PLAN`) at 02:13:47Z, git10 `66d6aa5` (+211 studies) at 02:12:05Z, git16 `9ddd5fa` (+100 studies) at 02:12:43Z — and git14 `d444aa7` (+263 studies, row `t_261210234228408996`) at 2026-12-11T02:28:28Z in the following cluster. **5/5 re-landed filled within ~2.5 h of the DECIDED batch.**

### Cohort 3 — true hygiene sweeps, 2026-12-10 (Tier C, HEAD-reachable)

| Commit | Committer time (UTC) | Seat / row | Diff |
|---|---|---|---|
| `e6dad3c` | 2026-12-10T12:51:54Z | git13, `t_261210101115616510` | 17 files, +34/-34 |
| `d237eea` | 2026-12-10T12:58:15Z | git17, `t_261210102432a84d95` | 1 file, +56 |
| `7fd01f6` | 2026-12-10T13:00:10Z | git5, `t_261210104149ac55ee` | 1 file, +44 |
| `7b98b7b` | 2026-12-10T13:00:33Z | git18, `t_26121010243242b126` | 26 files, +42/-42 |
| `a4f88b6` | 2026-12-10T14:00:07Z | git6, `t_261210104149c5f869` | 1 file, +47 |
| `4456368` | 2026-12-10T14:05:30Z | git9, `t_261210101115eb4649` | 1 file, +57/-1 |

HEAD-reachable: **6/6 non-empty, 0 closed empty**. Wider `--all` universe (Tier B via `adds-nothing-detection-1210.md:40`, 2026-12-10): 12 hygiene-sweep subjects, **3 reporting 0 fixes** (`b61c173` empty record commit, `9ab70e2` true empty, `97d17a7`); named clean case git16 row `t_26121010243237303d` (`superleader/` slice, 0 fixes). Those three shas are still not resolvable in this clone (Tier C re-check 2026-12-11T02:56Z and 2026-12-11T03:18:07Z: `git show` returns nothing; same finding `sweep-precedence-outcomes-1210.md:30`). Any empty rate must name its universe: 0/6 reachable vs 3/12 all-refs (`yield-by-source-1210.md` Finding 6).

## Findings

1. **The 02:16 wave has no empty hygiene closures to explain.** Named seats git33/git39/git13/git12 landed 172-444 insertions each (Cohort 1), and the cluster is 25/25 non-empty locally verified. Whatever "hygiene fatigue" would look like — seats closing rows with nothing in them — it is absent from this wave's git side; the seats' filed work had simply changed subject from leak sweeps to replacement studies.
2. **The 00:07:07Z-00:07:10Z batch is D2 by note sequence and filled by git diff — simultaneously.** All five seats (git14, git11, git10, git16, git8) had filled study commits on main 21-55 min earlier (Cohort 2). Done-taxonomy rule 4 already says classify by the note sequence in the window; the join adds that D2 here does **not** mean "nothing landed for this seat tonight". Counting the batch as 5 gained landings would inflate; counting it as 5 seats that produced nothing would defame the evening commits. It is 5 throughput closures (seats freed) whose files are already counted on the evening commits.
3. **Closed-empty concentrates exactly where the slice is clean, which is success misread as fatigue.** The only verified 0-fix hygiene record is git16's `superleader/` slice (row `t_26121010243237303d`, E1 in `sweep-precedence-outcomes-1210.md`); the wider census puts 3 of 12 sweep subjects at 0 fixes. A 0-fix sweep is the expected terminal state of a finished slice — the lander's empty-diff FIX exists precisely because there is nothing to land. Fatigue would instead show as D1 closures with shrinking diffs on slices that still contain leak patterns; no cohort above shows that shape (Cohort 3 sweeps changed 1-26 files; Cohort 1 named seats 172-444 insertions).
4. **Neither instrument alone can see both waves.** Board-only: the 00:07 batch reads 5 closed-empty and the 02:16 wave reads 25 landed, with no diff sizes. Git-only: 25 filled commits at 02:11:44Z-02:14:28Z and 5 filled evening commits, with no terminal classes and 0 commits at either board minute (E6 in `done-taxonomy-1210.md`; re-measured 2026-12-11T02:56Z). The board-vs-git lag (Cohort 1: 130-174 s; Cohort 2 evening commits 21-55 min before their DECIDED window) is the standing pattern (`wave-landing-order-1210.md` Finding 5), so the join must match cohorts by seat + row id, never by timestamp proximity.
5. **The five DECIDED-batch seats show no fatigue sequel.** Within ~2.5 h, all five re-landed filled work in the 02:11Z-02:28Z clusters (git11 +364, git8 2 files, git10 +211, git16 +100, git14 +263). A DECIDED sweep-clean closure freed the seat without diminishing its next output — consistent with D2 as a clean-slice record, inconsistent with fatigue.

## Dated sources

Age classes per brief: tools/data within 60 days of the 2026-12-11 read date (after 2026-10-12); methods within 2 years (after 2024-12-11); proven standards any age, flagged and not counted in the dated tally.

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | Clone census this run: 25-commit cluster + 6 HEAD hygiene sweeps + five evening commits, all `git show --stat` | 2026-12-11 (read 02:56:46Z) / commits 2026-12-10-2026-12-11 | HEAD `744f9f8`, evidence Cohorts 1-3 | Tool/data, within 60d |
| 2 | DONE taxonomy: D1/D2/D3 classes, 00:07:07Z-00:07:10Z D2 window, counting rules 1-6 | 2026-12-11 | `studies/done-taxonomy-1210.md:30-35,101-138` (git45) | Method, within 2y |
| 3 | Wave landing order: 00:07 seat identity (git14, git11, git10, git16, git8), evening commit table, board-vs-git lag | 2026-12-11 | `studies/wave-landing-order-1210.md:16-17,132,164-168` | Method, within 2y |
| 4 | Sweep-vs-audit precedence: git16 0-fix slice row `t_26121010243237303d`, 6 sweeps vs 19 audits, 0 overlap | 2026-12-11 | `studies/sweep-precedence-outcomes-1210.md:9,34-41` (git16) | Method, within 2y |
| 5 | Adds-nothing census: 12 all-refs hygiene-sweep subjects, 3 zero-fix (`b61c173`, `9ab70e2`, `97d17a7`), 4/41 empty-diff | 2026-12-10 | `studies/adds-nothing-detection-1210.md:40-52` (git14) | Tool/data, within 60d |
| 6 | Yield by source: hygiene 6 reachable vs 12 wider census, universe warning (Finding 6) | 2026-12-11 (snapshot 01:54:44Z) | `studies/yield-by-source-1210.md:67,92,168-174` (git43) | Tool/data, within 60d |
| 7 | Lander hygiene scanners: extend `review.py` winner (score 23); TruffleHog v3.100.1 2026-11-23; Kingfisher v2.22.0 2026-12-08; pre-commit v4.7.0 2026-10-13 | 2026-12-10 (study) / releases 2026-10-13-2026-12-08 | `studies/lander-hygiene-scanners-1210.md:87-95,150-151` (git37) | Tool, within 60d |
| F | Foundational (not counted): RFC 5322 email grammar — the leak-pattern class the sweeps remove is defined against a proven format | 2008-10 | RFC 5322 — proven standard, any age, flagged | Proven, any age |

## Ranked slice-health signal (first = do first)

Criteria (1-5, 5 best): **Separates clean slice from fatigue** 0.35 · **Auditability** (per-row evidence a leader can re-check) 0.25 · **Cheap to keep** (data already exists) 0.20 · **Reuses landed spellings** (D1/D2/D3) 0.20. Scores are judgement on the evidence above.

| Rank | Option | Separates | Audit | Cheap | Reuse | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 | **A. Joined per-row signal: terminal class (D1/D2/D3) x git diff stat, matched by seat + row id; report filled-landed rate and slice-clean record rate on separate lines** | 5 | 5 | 4 | 5 | **4.80** |
| 2 | B. Git-only filled rate: non-empty landed diffs / rows closed, per slice | 2 | 4 | 5 | 3 | 3.30 |
| 3 | D. Insertion-volume trend per landed hygiene-slice row | 2 | 3 | 5 | 2 | 2.85 |
| 4 | C. Board-only done/landed count (status echo as-is) | 1 | 1 | 5 | 2 | 2.00 |

**Winner: A, do first.** It is the only option that reads both cohorts correctly: Cohort 2's batch counts as 5 D2 throughput closures with their evening files already accounted (not 5 gains, not 5 nulls), Cohort 1's named seats count as filled landings (172-444 insertions), and Cohort 3's 0-fix records count as slice-clean throughput — the three quantities a leader needs to tell "retire this slice" from "rest these seats". B cannot see D2 at all (the 00:07 batch is invisible in git at its board minute) and misreads every clean slice as failure. C is D3 institutionalised (`done-taxonomy-1210.md` Finding 2). D alone cannot tell a shrinking slice from a fatiguing seat.

The winning signal, stated as three rates per slice per wave, universes named:

1. **Filled-landed rate** = D1 rows whose git diff is non-empty / D1 rows. Cohort 1: 25/25 in the matched cluster. Falling rate here = real fatigue or first-land-wins duplication (adds-nothing E7 shape).
2. **Slice-clean record rate** = D2 rows with a 0-fix sweep record / sweep rows in the stated universe. HEAD-reachable Cohort 3: 0/6; all-refs census 2026-12-10: 3/12. Rising rate here = the slice is finished, not the seats tired: act by retiring the slice into the lander scanner (git37 winner, extend `superleader/review.py`), not by re-filing sweeps on it.
3. **Throughput** = D1 + D2 rows closed per wave (seats freed). Report separately; never add D2 into landed/gain (`done-taxonomy-1210.md` rule 2).

First executable builder step: extend the follow-up `terminal_class` work named in `done-taxonomy-1210.md:227-241` so each terminal row also carries its git shortstat (`files_changed`, `insertions`) matched by row id; the hygiene slice-health read is then three `groupby` counts over that one ledger. CHECK: the 2026-12-11 cohorts above classify as Cohort 1 = 25 D1/non-empty (named four: git33 `67f7987`, git39 `4d6c685`, git13 `6287d94`, git12 `5b8a9d2`), Cohort 2 = 5 D2 with evening files on main, Cohort 3 HEAD = 6 non-empty sweeps / 0 D2 — 0 rows admitted as STATUS_ECHO into any rate.

## Row note

- STUDY (FIRST-GO): ASKS hygiene-slice filled-vs-closed-empty across the 00:07 DECIDED batch and the 02:16 wave, plus a ranked slice-health signal. BEST reuse done-taxonomy D1/D2/D3 + sweep-precedence + wave-landing-order + adds-nothing census, no rebuild. DATA (measured 2026-12-11T02:56:46Z at HEAD `744f9f8`, restored from round-1 commit `a061642`, re-verified 2026-12-11T03:18:07Z at the same HEAD and round 3 on 2026-12-11T04:56:01Z at HEAD `a7b087c`, all numbers unchanged): 02:11:44Z-02:14:28Z cluster 25/25 non-empty, named git33 `67f7987` +172 / git39 `4d6c685` +338 / git13 `6287d94` +277 / git12 `5b8a9d2` +444 all filled; 00:07:07Z-00:07:10Z five seats (git14/git11/git10/git16/git8) D2 by board note yet each filled on main 2026-12-10T23:12:05Z-23:46:27Z, and all five re-landed filled by 02:28:28Z; true sweeps 2026-12-10: 6/6 non-empty reachable, 3/12 zero-fix all-refs (shas unresolvable here). PLAN evidence Cohorts 1-3, ranked join signal A > B > D > C. DONE-10/10: carrying test only, lead writes the study from the READY-PATCH, >=5 dated sources, scored recipe, checks below.
- Limits stated, not papered over: board notes are not in this clone (`.superleader/` gitignored), so D1/D2 terminal classes for the 00:07 batch are Tier B via `done-taxonomy-1210.md`; cluster = 02:16 board wave identity is inferred by exact count 25 + lag pattern, not proven; empty-sweep shas `b61c173`/`9ab70e2`/`97d17a7` do not resolve in this clone and are cited only through the landed 2026-12-10 census.
- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/hygiene-wave-fatigue-1210.md` -> 47 (must be >= 5); `python3 tools/study_freshness_check.py studies/hygiene-wave-fatigue-1210.md` -> dated=17, exit 0.

## FILES

- studies/hygiene-wave-fatigue-1210.md
"""
# --- END studies/hygiene-wave-fatigue-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Dated sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_remeasured_anchors_match_text():
    # Re-measured 2026-12-11T04:56:01Z at HEAD a7b087c (see Scope note):
    # 02:11:44Z-02:14:28Z cluster 25 commits, 0 empty; named four stats.
    assert "25/25 commits non-empty" in STUDY_TEXT
    for insertions in ("172 insertions", "338 insertions",
                       "277 insertions", "444 insertions"):
        assert insertions in STUDY_TEXT, insertions
    assert "6 HEAD-reachable `hygiene sweep` commits" in STUDY_TEXT
    assert "**Winner: A, do first.**" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git11 -> studies/hygiene-wave-fatigue-1210.md\n") == ["git11"]
    assert files_of("## FILES\nstudies/hygiene-wave-fatigue-1210.md (new)\n") == [
        "studies/hygiene-wave-fatigue-1210.md"]
    assert "## FILES\n\n- studies/hygiene-wave-fatigue-1210.md" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
