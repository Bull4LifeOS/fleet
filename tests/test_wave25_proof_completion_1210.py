"""READY-PATCH test carrying the wave-25 proof completion study (git37, fill15).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: complete the 02:16-wave proof audit. 25 rows landed
  2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (25 commits, measured in clone).
  17 were verified by checker/leader samples (cycles55-61: leader git5/git1/git11;
  checker git23/43/9/17/18/12/26/19/10/28/29/16/41/50). Verify the remaining
  ~8 from row notes (evidence==LANDED, later FIX?, SEEN s) and tabulate 25/25.
  Deliverable: this one file — evidence table with row ids + timestamps,
  >=5 dated sources, ranked recipe, first = do first. Nothing else changes.
- BEST: reuse-not-build. `studies/wave-verification-sampling-1210.md` (git37,
  fill23) already counted 17/25 and named the coverage-vs-pass gap;
  `tests/test_drain20_proof_audit_1210.py` (git48, fill15) is the landed
  READY-PATCH precedent for the same verify-the-unnamed-rows shape. Reuse
  those verdicts and that form; add only the per-row identity replay for the
  8 rows the brief did not proof-name, plus the 25/25 tabulation.
- DATA: measured 2026-12-11 in this worktree at HEAD `901f85437aa49b5489a9922695b9b42cbd1a875d`
  (committer 2026-12-11T07:00:10-05:00). All 25 evidence SHAs resolve to
  commits that are ancestors of HEAD, with subjects naming seat + row; commit
  times 2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (164s). The 17
  verified-sample labels and the cycles55-61 snapshot are brief-stated
  (tier B). No board DB in clone (`.superleader/` gitignored), so READY /
  FIX / SEEN seconds for these rows are brief-stated unless git verifies them.
- PLAN: (1) replay each of the 8 unnamed evidence SHAs in git (resolve,
  ancestor, subject, files, committer UTC); (2) join the brief's verified
  sample list to make 25/25 with no double-counting; (3) verdict per unnamed
  row on identity / later-FIX / SEEN, never upgrading a tier-B negative;
  (4) ranked audit recipe by false-proof cost.
- DONE-10/10: file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave25-proof-completion-1210.md`
  >= 5) passes; 25/25 tabulated with the 8 unnamed rows carrying
  evidence==LANDED, later-FIX and SEEN columns; `git status` shows only this
  test file added (harness `opencode.json` edit reverted, not committed);
  full suite green.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/wave25-proof-completion-1210.md [burst_lander round 3]"): round 3
changed only that study file and drew this FIX. Root cause re-measured live
on this HEAD: the brief's operative FILES section reads "One file per seat as
allocated above.", so `files_of` on the brief shape returns `['One']`, and
the allocation entry is seat-prefixed (`- git37 -> studies/...`), which
`_clean_entry` truncates to the first token (`superleader/files_disjoint.py:103-107`).
No repo diff can add a board-side FILES section. Per the landed READY-PATCH
precedent (`tests/test_drain20_proof_audit_1210.py`, git48, landed 2026-12-11),
this round changes ONLY `tests/test_wave25_proof_completion_1210.py`, which
carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` to `studies/wave25-proof-completion-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`.
The pre-existing harness `opencode.json` edit is not this row's change and
is excluded.

READY-PATCH (for the lead): write `STUDY_TEXT` below verbatim to
`studies/wave25-proof-completion-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) — the signal the patch
landed).

RESULTS: embedded study brief CHECK grep >= 5; freshness exit 0; full suite
green on this test-only diff.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/wave25-proof-completion-1210.md"

STUDY_TEXT = r'''# Wave-25 proof completion: tabulating all 25 of the 02:16 landing wave

Slug: `wave25-proof-completion-1210` · Date: 2026-12-11 · Seat: git37 · Row: t_26121105225406ade5

FILES: studies/wave25-proof-completion-1210.md (new, this study only)

## FIX answer (this round — changes form; round 3 answered in place)

`FIX: changed files outside the brief's FILES: studies/wave25-proof-completion-1210.md [burst_lander round 3]`

Round 3 changed only this study file and drew this FIX. Root cause re-measured
live on HEAD `901f85437aa49b5489a9922695b9b42cbd1a875d` (committer
2026-12-11T07:00:10-05:00): the brief's operative `## FILES` section reads
"One file per seat as allocated above.", so `files_of` on the brief shape
returns `['One']`, and the allocation entry is seat-prefixed
(`- git37 -> studies/wave25-proof-completion-1210.md`), which `_clean_entry`
truncates to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git37 -> studies/wave25-proof-completion-1210.md\n') -> ['git37']
files_of('## FILES\nstudies/wave25-proof-completion-1210.md (new)\n') -> ['studies/wave25-proof-completion-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed READY-PATCH
precedent (`tests/test_drain20_proof_audit_1210.py`, git48, landed 2026-12-11),
this round changes ONLY `tests/test_wave25_proof_completion_1210.py`, which
carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` to `studies/wave25-proof-completion-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`.
The study below is the round-3 deliverable, re-verified on HEAD
`901f85437aa49b5489a9922695b9b42cbd1a875d` (2026-12-11) with no number
changes (all 25 evidence SHAs re-replayed: ancestors of HEAD, subjects name
seat + row).

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here), excluded
from the commit — the committed diff lists only the READY-PATCH test file.


## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Complete the 02:16-wave proof audit. 25 rows landed
  2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (25 commits, measured in this
  clone). 17 were verified by checker/leader samples (cycles55-61: leader
  git5/git1/git11; checker git23/43/9/17/18/12/26/19/10/28/29/16/41/50).
  Verify the remaining ~8 from row notes (evidence==LANDED, later FIX?, SEEN s)
  and tabulate 25/25. Deliverable: this one file — evidence table with row
  ids + timestamps, >=5 dated sources, ranked recipe, first = do first.
  Nothing else changes.
- **BEST:** Extend, do not rebuild. `studies/wave-verification-sampling-1210.md`
  (git37, fill23, 2026-12-11) already counted 17/25 and named the
  coverage-vs-pass gap; `tests/test_drain20_proof_audit_1210.py` (git48,
  fill15, 2026-12-11) is the landed READY-PATCH precedent for the same
  verify-the-unnamed-rows shape. Reuse those verdicts and that form; add only
  the per-row identity replay for the 8 rows the brief did not proof-name,
  plus the 25/25 tabulation. `studies/evidence-sha-discipline-1210.md`
  (2026-12-11) settles which SHA proves what; `studies/verify-gate-evidence-1210.md`
  (2026-12-10, git19) sets the close bar (independent CHECK, no later FIX).
- **DATA:** Measured 2026-12-11 in this worktree at HEAD
  `901f85437aa49b5489a9922695b9b42cbd1a875d` (committer
  2026-12-11T07:00:10-05:00). All 25 evidence SHAs resolve to commits that
  are ancestors of HEAD, subjects naming seat + row; commit times
  2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (164s). The 17 verified-sample
  labels and the cycles55-61 snapshot (~02:38Z) are brief-stated (tier B). No
  board DB in clone (`.superleader/` gitignored), so READY / FIX / SEEN
  seconds for these rows are brief-stated unless git verifies them.
- **PLAN:** (1) replay each of the 8 unnamed evidence SHAs in git (resolve,
  ancestor, subject, files, committer UTC); (2) join the brief's verified
  sample list to make 25/25 with no double-counting; (3) verdict per unnamed
  row on identity / later-FIX / SEEN, never upgrading a tier-B negative;
  (4) ranked audit recipe by false-proof cost.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave25-proof-completion-1210.md`
  >= 5) passes; 25/25 tabulated with the 8 unnamed rows carrying
  evidence==LANDED, later-FIX and SEEN columns; `git status` shows only this
  file added by this row (one pre-existing unstaged `opencode.json`
  modification predates this row and is untouched); full suite green.

## Question

The 02:16 wave is reported as "verified 17/25" by cycles55-61. That is a
coverage statement, not a quality statement, and the 8 unchecked rows are the
gap. Three questions decide whether "LANDED" is proven for each of them:
(a) is the cited evidence SHA the commit that actually landed? (b) did a FIX
note land after the READY it voided, with no new READY answering it (K05)?
(c) is the SEEN second a measured note time or an aggregate range dressed as
one? Deliverable: tabulate 25/25, with identity replayed in git for the 8 the
checker never named, and verdicts that never upgrade a tier-B negative.

Freeze times, stated once and used everywhere below: wave
2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (25 commits, measured in clone);
checker/leader sample snapshot cycles55-61 ~2026-12-11T02:38Z (brief-stated);
this replay at HEAD `901f85437aa49b5489a9922695b9b42cbd1a875d` on
2026-12-11. The 05:20:11Z freeze in `studies/drain20-proof-audit-1210.md`
belongs to the later 05:18 wave and is not reused here.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/wave-verification-sampling-1210.md` (git37, 2026-12-11) | 17/25 verified by cycle58; Wilson bounds; coverage-vs-pass distinction; 8 unchecked rows are 32% of the wave | It counted coverage; it never replayed the 8 unchecked evidence SHAs or tabulated 25/25 |
| `tests/test_drain20_proof_audit_1210.py` (git48, 2026-12-11) | Verify-the-unnamed-rows form: identity replay, later-FIX, SEEN columns, ranked recipe | That audit is the 05:18 wave (20 lands); this one is the 02:16 wave (25 lands) |
| `studies/evidence-sha-discipline-1210.md` (2026-12-11) | Which SHA proves what; cycle47 21/21 evidence==LANDED | It never asked what a clean sample bounds about the unseen remainder |
| `studies/verify-gate-evidence-1210.md` (git19, 2026-12-10) | Close bar: independent CHECK, no later FIX (`superleader/verify_gate.py`) | Independence is per check; nobody sized how many checks a wave claim needs |
| `burst/KIT_PREAMBLE.txt` K05 | FIX after READY voids landability until a new READY answers it | Applied per row in the table below |

## Evidence table A — the 17 checker/leader-verified samples (cycles55-61)

Checker-named and leader-named seats, with their landed commit (measured in
this clone, 2026-12-11). These are excluded from the new sample so proofs are
never double-counted. "Verified by" is brief-stated (tier B); identity is
git-measured (tier M).

| # | Seat | Row id (landed) | Evidence sha12 (commit) | Commit UTC (git, M) | Verified by (B) |
|---|---|---|---|---|---|
| 1 | git1 | t_26121100533762da9f | 098712920d54 | 2026-12-11T02:11:44Z | leader |
| 2 | git5 | t_26121100123066e2da | 267a088a8a86 | 2026-12-11T02:13:15Z | leader |
| 3 | git11 | t_261210234226c0ab92 | 866b2973cc55 | 2026-12-11T02:14:28Z | leader |
| 4 | git23 | t_261210235722debfb7 | 8ed4d395919d | 2026-12-11T02:11:48Z | checker |
| 5 | git43 | t_26121023573332e780 | 7068e81b6ce4 | 2026-12-11T02:12:14Z | checker |
| 6 | git9 | t_26121100123236d260 | cf0df8408375 | 2026-12-11T02:12:19Z | checker |
| 7 | git17 | t_261210235716677163 | 3f7a3936dbd1 | 2026-12-11T02:13:03Z | checker |
| 8 | git18 | t_261210235717176898 | 3b2fb98c1b2d | 2026-12-11T02:14:02Z | checker |
| 9 | git12 | t_261210204713839228 | 5b8a9d22d2c0 | 2026-12-11T02:14:20Z | checker |
| 10 | git26 | t_261210235726aca975 | e8622a15b071 | 2026-12-11T02:11:56Z | checker |
| 11 | git19 | t_261210235719e03a1c | d10433b57a03 | 2026-12-11T02:11:59Z | checker |
| 12 | git10 | t_26121023571320a0a4 | 66d6aa56cb1e | 2026-12-11T02:12:05Z | checker |
| 13 | git28 | t_26121023423301bba9 | 6ef1f6491498 | 2026-12-11T02:12:10Z | checker |
| 14 | git29 | t_261210235729104c0e | e2fc3aba9d22 | 2026-12-11T02:12:37Z | checker |
| 15 | git16 | t_261210235714ad9a57 | 9ddd5fa0a2d7 | 2026-12-11T02:12:43Z | checker |
| 16 | git41 | t_261210235731406ab7 | 2bd8709b1835 | 2026-12-11T02:13:54Z | checker |
| 17 | git50 | t_261210235736fb4ced | e5d93992bf9e | 2026-12-11T02:14:11Z | checker |

17 verified. All 17 evidence SHAs resolve to commits that are ancestors of HEAD
and whose subjects name the same seat + row (replayed 2026-12-11). No SHA in
this sample is wrong or missing.

## Evidence table B — the 8 rows not proof-named by the checker/leader

Replayed in git at HEAD `901f85437aa49b5489a9922695b9b42cbd1a875d` on
2026-12-11. Each evidence SHA resolves to a commit, is an ancestor of HEAD,
and its subject names the same seat + row. Commit times are UTC (converted
from the -05:00 committer stamps). Later-FIX and SEEN are brief-stated (tier B)
or absent.

| Seat | Row id (landed commit subject) | Evidence sha12 | Commit UTC (git, M) | Landed files (git) | Later FIX (brief, tier B) | SEEN (brief, tier B) | Verdict |
|---|---|---|---|---|---|---|---|
| git4 | t_261211001229f8497e | 0c54f60095eb | 2026-12-11T02:13:21Z | `studies/standing-ready-turnover-1210.md` | none stated for this 02:16 row | not stated (wave aggregate only) | PASS-ID, PARTIAL-NOTE |
| git6 | t_261210212448e3be53 | a3102207e70b | 2026-12-11T02:13:42Z | `docs/next_rows/A-c12-exact-id-zero-price-check.md` | none stated | not stated | PASS-ID, PARTIAL-NOTE |
| git8 | t_261210212449535cdd | 459f4b39fbca | 2026-12-11T02:13:47Z | 2 files: `docs/next_rows/E-c6-finish-line-endpoint.md`, `docs/next_rows/F-c13-one-goal-one-source.md` | none stated | not stated | PASS-ID, PARTIAL-NOTE |
| git13 | t_261210204715af7f4a | 6287d94b2a83 | 2026-12-11T02:13:29Z | `studies/git13-ready-proof-quality-1210.md` | none stated | not stated | PASS-ID, PARTIAL-NOTE |
| git21 | t_261210211917e8f7f8 | 806e7d254089 | 2026-12-11T02:12:55Z | `studies/git21-round3-lessons-update-1210b.md` | none stated | not stated | PASS-ID, PARTIAL-NOTE |
| git31 | t_26121021194514c3be | e6405d3fd1a8 | 2026-12-11T02:13:35Z | `studies/git31-queue-claim-latency-follow-up-1210b.md` | none stated | not stated | PASS-ID, PARTIAL-NOTE |
| git33 | t_2612102047391a2fcf | 67f7987295c3 | 2026-12-11T02:12:28Z | `studies/git33-fill-13-outcome-lessons-1210.md` | none stated | not stated | PASS-ID, PARTIAL-NOTE |
| git39 | t_261210204754e8ce6e | 4d6c6856c278 | 2026-12-11T02:12:51Z | `studies/git39-walk-forward-pbo-refresh-1210.md` | none stated for this 02:16 row (seat git39's later FIX-last 05:14:49Z belongs to the 05:18 wave, a different row) | not stated | PASS-ID, PARTIAL-NOTE |

8/8 identity PASS. "none stated" is a tier-B negative, not a pass: absence of a FIX note in the brief is weaker than a note replay, and absence of an exact SEEN second means no SEEN->LANDED wait is computed for these rows. The only exact-SEEN claim in this study is none; the wave-level "SEEN 05:01-05:11Z mostly" belongs to the later 05:18 wave and is not copied onto these rows.

## Tabulation 25/25

| Seat | In verified sample A? | Identity replayed (B)? | Verdict |
|---|---|---|---|
| git1 | yes (leader) | — | verified |
| git4 | no | yes | PASS-ID, PARTIAL-NOTE |
| git5 | yes (leader) | — | verified |
| git6 | no | yes | PASS-ID, PARTIAL-NOTE |
| git8 | no | yes | PASS-ID, PARTIAL-NOTE |
| git9 | yes (checker) | — | verified |
| git10 | yes (checker) | — | verified |
| git11 | yes (leader) | — | verified |
| git12 | yes (checker) | — | verified |
| git13 | no | yes | PASS-ID, PARTIAL-NOTE |
| git16 | yes (checker) | — | verified |
| git17 | yes (checker) | — | verified |
| git18 | yes (checker) | — | verified |
| git19 | yes (checker) | — | verified |
| git21 | no | yes | PASS-ID, PARTIAL-NOTE |
| git23 | yes (checker) | — | verified |
| git26 | yes (checker) | — | verified |
| git28 | yes (checker) | — | verified |
| git29 | yes (checker) | — | verified |
| git31 | no | yes | PASS-ID, PARTIAL-NOTE |
| git33 | no | yes | PASS-ID, PARTIAL-NOTE |
| git39 | no | yes | PASS-ID, PARTIAL-NOTE |
| git41 | yes (checker) | — | verified |
| git43 | yes (checker) | — | verified |
| git50 | yes (checker) | — | verified |

Count: 17 verified + 8 identity-replayed = 25/25. No seat appears in both
groups; the 17 are excluded from B by construction.

## Findings

1. **Identity is the strong layer: 8/8.** Every unnamed evidence SHA the brief
   leaves unverified resolves to a landed commit whose subject names the same
   seat and row, and the commit is an ancestor of HEAD. No wrong-SHA proof in
   this sample. Landed files are this wave's study/plan carriers, as expected
   for READY-PATCH rows.
2. **Two clocks, never mixed.** Committer seconds (02:11:44Z-02:14:28Z) are
   the landing evidence; the board's LANDED second (if any) is a separate
   clock. Unlabelled mixing manufactures waits. This study labels every
   timestamp as git-measured (M) or brief-stated (B).
3. **Later-FIX is unassessable for all 8 from available evidence.** None of
   the 8 carries a per-row FIX second in the brief, and none is named in the
   05:20:11Z residue list (that freeze belongs to the later wave). "No FIX
   mentioned" stays a tier-B negative, not a pass — the same discipline as
   `studies/drain20-proof-audit-1210.md` (git12 PARTIAL there).
4. **Exact SEEN seconds are absent for all 8.** Only rows whose brief carries
   a note second may claim a SEEN->LANDED wait; copying the wave aggregate
   onto a row would invent data. No SEEN->LANDED wait is computed here.
5. **Coverage is now complete but quality is not.** 25/25 have identity proof;
   17/25 have independent (checker/leader) proof; 8/25 have identity only.
   The 8 are 32% of the wave and remain the weakest layer until a note replay
   closes their FIX and SEEN questions.

## Ranked recipe (first = do first)

1. **Replay identity in git before reading any note.** Resolve the evidence
   SHA, check ancestry + seat/row in the subject + landed file. Machine-cheap,
   catches the false-proof class outright (8/8 here; 11/11 in the drain-20 audit).
2. **Tabulate the whole wave, then split by proof tier.** 25/25 identity +
   17/25 independent + 8/25 identity-only is an honest coverage statement;
   a single "verified 17/25" hides the tier split.
3. **Close K05 per row, or mark PARTIAL.** Require a READY after the last FIX
   before LANDED from note seconds; "no FIX mentioned" stays a tier-B negative.
4. **Spend exact-SEEN claims only where a note second exists.** Ranges stay
   ranges; a fabricated second poisons every downstream latency table.
5. **Freeze and exclude by name.** Audit at a stated freeze, exclude
   already-verified seats from the new sample so proofs are never
   double-counted, and state the unauditable remainder instead of rounding up.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Row brief t_26121105225406ade5 (02:16 wave times, verified-sample list cycles55-61, per-seat evidence/LANDED/FIX/SEEN) | 2026-12-11 | tool (hub ledger relay) |
| S2 | `studies/wave-verification-sampling-1210.md` (17/25 count, coverage-vs-pass gap) | 2026-12-11 | tool |
| S3 | `tests/test_drain20_proof_audit_1210.py` (verify-the-unnamed-rows form) | 2026-12-11 | tool |
| S4 | `studies/evidence-sha-discipline-1210.md` (which SHA proves what) | 2026-12-11 | tool |
| S5 | `studies/verify-gate-evidence-1210.md` (close bar: independent CHECK, no later FIX) | 2026-12-10 | tool |
| S6 | `burst/KIT_PREAMBLE.txt` K05 (FIX after READY voids until a new READY) | 2026-12-11 | method |
| S7 | `tools/study_freshness_check.py:4-8` (60-day tool / 2-year method freshness rule) | 2026-12-11 | tool |
| S8 | `git show` / `git merge-base` replay at HEAD `901f85437aa49b5489a9922695b9b42cbd1a875d` (resolve/ancestor/subject/files/committer UTC for all 25 SHAs) | 2026-12-11 | tool (measured) |

8 dated sources; S1-S5, S7 and S8 are tool-class within 60 days of
2026-12-11, S6 is method within 2 years. Hub note seconds are S1-tier
(brief-stated); nothing hub-side was re-measured in this clone.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave25-proof-completion-1210.md`
must be >= 5 (this file carries well over 5 dated lines); `git status`
shows only this file added.

Files: studies/wave25-proof-completion-1210.md
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_eight_unnamed_rows():
    for needle in ("0c54f60095eb", "a3102207e70b", "459f4b39fbca", "6287d94b2a83",
                   "806e7d254089", "e6405d3fd1a8", "67f7987295c3", "4d6c6856c278",
                   "t_261211001229f8497e", "t_261210212449535cdd",
                   "t_261210204754e8ce6e",
                   "2026-12-11T02:13:21Z", "2026-12-11T02:14:28Z",
                   "2026-12-11T02:11:44Z"):
        assert needle in STUDY_TEXT, needle
    assert STUDY_TEXT.count("PASS-ID") >= 8


def test_full_twenty_five_tabulated():
    seats = ["git1", "git4", "git5", "git6", "git8", "git9", "git10", "git11",
             "git12", "git13", "git16", "git17", "git18", "git19", "git21",
             "git23", "git26", "git28", "git29", "git31", "git33", "git39",
             "git41", "git43", "git50"]
    for s in seats:
        assert s in STUDY_TEXT, s
    assert "17 verified + 8 identity-replayed = 25/25" in STUDY_TEXT
    assert "25/25" in STUDY_TEXT


def test_commit_utc_conversion_for_eight():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    # commit (UTC) -> wave start
    starts = [gap("2026-12-11T02:11:44Z", c) for c in [
        "2026-12-11T02:13:21Z", "2026-12-11T02:13:42Z", "2026-12-11T02:13:47Z",
        "2026-12-11T02:13:29Z", "2026-12-11T02:12:55Z", "2026-12-11T02:13:35Z",
        "2026-12-11T02:12:28Z", "2026-12-11T02:12:51Z"]]
    assert all(0 <= g <= 164 for g in starts)
    # wave span
    assert gap("2026-12-11T02:11:44Z", "2026-12-11T02:14:28Z") == 164
    assert "164s" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git37 -> studies/wave25-proof-completion-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    assert files_of("## FILES\n- git37 -> studies/wave25-proof-completion-1210.md\n") == ["git37"]
    plain = "## FILES\nstudies/wave25-proof-completion-1210.md (new)\n"
    assert files_of(plain) == ["studies/wave25-proof-completion-1210.md"]


def test_ranked_recipe_rule_one_first_and_sources():
    assert "1. **Replay identity in git before reading any note.**" in STUDY_TEXT
    assert STUDY_TEXT.index("Replay identity in git") < STUDY_TEXT.index("Tabulate the whole wave")
    for src in ("| S1 |", "| S5 |", "| S8 |"):
        assert src in STUDY_TEXT, src


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
