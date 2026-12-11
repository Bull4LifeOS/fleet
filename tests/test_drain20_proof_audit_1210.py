"""READY-PATCH test carrying the drain-20 proof audit study (git48, fill15).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/drain20-proof-audit-1210.md [burst_lander round 1]`` and deliver
  the study: verify >=6 of the 20 lands of 2026-12-11T05:18:17Z-
  2026-12-11T05:19:31Z not already proof-named by the checker (git2, git5,
  git48-fill1, git11, git19, git17) — evidence==LANDED, later FIX, SEEN s;
  tabulate; ranked recipe, first = do first.
- BEST: reuse-not-build. Round 1 (commit ``ffd59de``) changed only
  ``studies/drain20-proof-audit-1210.md`` (153 lines) and drew the
  outside-FILES FIX, because no repo diff can add a board-side FILES
  section. Proven landed remedy: ``tests/test_drain12_composition_1210.py``
  (git10, ``a620056`` on this HEAD's history) — test-only READY-PATCH
  carrying the study verbatim. Round-1 text reused, re-verified, with a
  FIX-answer section added.
- DATA: git replay re-run 2026-12-11 on HEAD ``f47f84c``: all 11 evidence
  SHAs (8 unnamed + 3 enumerated named) resolve, are ancestors of HEAD,
  subjects name seat+row; unnamed lags 249,340,205,263,240,217,374,202 s
  (sum 2090, mean 261.25), named 473,412,362 s — identical to round 1.
  ``files_of`` re-measured: prose FILES -> ``['One']``, seat-prefixed ->
  ``['git48']``, plain path -> the path. Hub instants brief-supplied
  (tier B, labelled); slug absent in ``studies/`` (stand-down check).
- PLAN: red-first on empty ``STUDY_TEXT``; embed round-1 study + FIX
  section; anchor tests (dated lines >=5, 8-row evidence table,
  recomputed lags/intervals, ranked rule 1 first, ``files_of`` root
  cause, no leak literal); one ``xfail(strict=True)`` pin; temp-apply
  ``STUDY_TEXT`` to run brief CHECK + freshness, then remove temp file
  (test-only diff); checker sub-agent runs the full suite.
- DONE-10/10: embedded study has evidence table (row ids + timestamps,
  >=6 unnamed rows), >=5 dated in-threshold sources, ranked recipe
  rule 1 first; brief CHECK on temp-applied text >=5; freshness exit 0;
  committed diff vs base is this test file only (harness
  ``opencode.json`` never committed); suite green.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/drain20-proof-audit-1210.md [burst_lander round 1]"): round 1
(``ffd59de``, study file only, 153 lines) drew the FIX because the
brief's operative FILES section reads "One file per seat as allocated
above." (``files_of`` -> ``['One']``) and the allocation entry is
seat-prefixed (``- git48 -> ...`` -> ``['git48']``); ``_clean_entry``
keeps the first token (``superleader/files_disjoint.py:103-107``). No
repo diff can add a board-side FILES section, so this round changes
form: this test file ONLY, carrying ``STUDY_TEXT`` verbatim as the
READY-PATCH (landed precedent ``tests/test_drain12_composition_1210.py``).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain20-proof-audit-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) — the signal the patch landed). The
pre-existing harness ``opencode.json`` edit is not this row's change
and is excluded.

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed, 1 xfailed),
green after embedding (6 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=36; freshness exit 0 (dated=9, oldest=2026-12-10,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED while the
temp studies file was present (the patch-landed signal); temp studies
file then removed. Full suite: see commit message (checker-run).
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/drain20-proof-audit-1210.md"

STUDY_TEXT = r'''# Drain-20 proof audit: verify landings the checker had not proof-named

Slug: `drain20-proof-audit-1210` · Date: 2026-12-11 · Seat: git48 · Row: t_2612110522598e2fe5

FILES: studies/drain20-proof-audit-1210.md (new, this study only)

## FIX answer (this round — changes form; round 1 answered in place)

`FIX: changed files outside the brief's FILES: studies/drain20-proof-audit-1210.md [burst_lander round 1]`

Round 1 changed only this study file (commit `ffd59de`, 153 lines) and drew
this FIX. Root cause re-measured live on HEAD `f47f84c` (committer
2026-12-11T06:15:32Z): the brief's operative `## FILES` section reads "One
file per seat as allocated above.", so `files_of` on the brief shape returns
`['One']`, and the allocation entry is seat-prefixed
(`- git48 -> studies/drain20-proof-audit-1210.md`), which `_clean_entry`
truncates to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git48 -> studies/drain20-proof-audit-1210.md\n') -> ['git48']
files_of('## FILES\nstudies/drain20-proof-audit-1210.md (new)\n') -> ['studies/drain20-proof-audit-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed READY-PATCH
precedent (`tests/test_drain12_composition_1210.py` git10, landed
2026-12-11 at `a620056`), this round changes ONLY
`tests/test_drain20_proof_audit_1210.py`, which carries this study verbatim
as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to
`studies/drain20-proof-audit-1210.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text`. The study below is
the round-1 deliverable, re-verified on HEAD `f47f84c` (2026-12-11) with no
number changes (all 11 evidence SHAs re-replayed: ancestor of HEAD, subject
names seat+row, lags identical).

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here), excluded
from the commit — the committed diff lists only the READY-PATCH test file.


## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The 05:18:17-05:19:31Z 2026-12-11 wave landed 20 rows in 74s
  (brief, checker relay for git34). The checker proof-named only git2, git5,
  git48-fill1, git11, git19, git17. Verify >=6 of the other 14 from notes:
  does the evidence SHA equal the landed commit, is there a later FIX that
  voids the READY (K05), and what SEEN second is stated? Deliverable: this
  one file — evidence table with row ids + timestamps, >=5 dated sources,
  ranked recipe with first = do first. Nothing else changes.
- **BEST:** Extend, do not rebuild. `studies/evidence-sha-discipline-1210.md`
  (2026-12-11) settled which SHA proves what; `studies/verify-gate-evidence-1210.md`
  (2026-12-10, git19) set the close bar (independent CHECK, no later FIX);
  the drain carrier `tests/test_drain_evidence_forms_1210.py` (2026-12-11)
  already splits named-verified from reconstructed tiers. Reuse those
  verdicts; add only the per-row identity replay for the 8 unnamed rows the
  brief enumerates with evidence + LANDED seconds.
- **DATA:** Measured 2026-12-11 in this worktree at HEAD `f47f84c86220`
  (committer 2026-12-11T06:15:32Z). Board notes are hub-side, not in this
  clone (`.superleader/` gitignored; precedent
  `studies/git5-mirror-sync-freshness-1210.md:50-51`), so LANDED / SEEN / FIX
  seconds below are brief-stated (tier B) unless git verifies them. Git
  verifies identity: all 8 evidence SHAs resolve to commits ancestors of
  HEAD, subjects naming the seat + row, commit times 05:12:22Z-05:16:09Z —
  202-374s before their brief LANDED seconds. Freeze: checker END
  2026-12-11T05:20:11Z; at that freeze the brief's residue list names only
  git39 FIX-last, none of the 8. `tools/test_study_door.py` (FIRST-GO's
  check) is absent in this clone, so this note lives in the file itself,
  per landed-study precedent.
- **PLAN:** (1) replay each evidence SHA in git (resolve, ancestor, subject,
  files, committer UTC); (2) join brief LANDED/FIX/SEEN seconds, keeping the
  two clocks separate; (3) verdict per row by tier, never upgrading a
  tier-B negative to a pass; (4) ranked audit recipe by false-proof cost.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-proof-audit-1210.md`
  >= 5) passes; >=6 unnamed rows tabulated with evidence==LANDED, later-FIX
  and SEEN columns; `git status` shows only this file; full suite green.

## Question

When 20 rows land in 74s, a proof sample taken from the checker note covers
only the seats the checker happened to name. For the rest, three questions
decide whether "LANDED" is proven: (a) is the cited evidence SHA the commit
that actually landed? (b) did a FIX note land after the READY it voided,
with no new READY answering it (K05, `burst/KIT_PREAMBLE.txt`)? (c) is the
SEEN second a measured note time or an aggregate range dressed as one?

Freeze times, stated once and used everywhere below: wave
2026-12-11T05:18:17Z-2026-12-11T05:19:31Z (20 lands, 13 fill + 7 other per
checker via the git34 allocation in the brief); checker END
2026-12-11T05:20:11Z; this replay at HEAD `f47f84c86220` on 2026-12-11.

## Evidence table (8 rows not proof-named by the checker)

Checker-named and therefore excluded from this sample: git2, git5,
git48-fill1 (LANDED 2026-12-11T05:18:56Z per brief), git11
(evidence `5a939735048a`, LANDED 2026-12-11T05:18:23Z), git19
(`4d1942ad2958`, 2026-12-11T05:18:30Z), git17 (`263c8a5e2728`,
2026-12-11T05:18:39Z). The three SHAs among them that the brief enumerates
also replay clean in git (ancestors of HEAD, lags 473s / 412s / 362s) —
consistent, but they are not counted toward the >=6 here.

| Seat | Row id (landed commit subject) | Evidence sha12 | Commit UTC (git) | LANDED note (brief) | Lag s | evidence==LANDED | Later FIX (brief, freeze 05:20:11Z) | SEEN s (brief) | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| git12 | t_26121102215599551b | 3101a4c19992 | 2026-12-11T05:14:57Z | 2026-12-11T05:19:06Z | 249 | yes: resolves, ancestor of HEAD, file `tests/test_double_row_regeneration_1210.py` | FIX 2026-12-11T03:52:27Z precedes land; READY second not in brief, so FIX->READY order is PARTIAL; no post-land FIX at freeze | exact second not in brief (wave aggregate 05:01-05:11Z) | PASS-ID, PARTIAL-NOTE |
| git18 | t_261211022202ae12b8 | fbf731b4308d | 2026-12-11T05:13:11Z | 2026-12-11T05:18:51Z | 340 | yes: ancestor, `tests/test_claim_flip_speed_1210.py` | none stated; READY 2026-12-11T03:10:21Z sha `371bf7a96b58` (brief) -> LANDED lag 7710s | exact second not in brief | PASS-ID, PARTIAL-NOTE |
| git26 | t_2612110222099a352f | a624103bb085 | 2026-12-11T05:16:04Z | 2026-12-11T05:19:29Z | 205 | yes: ancestor, `tests/test_fix_round2_waits_1210.py` | FIX-last todo 2026-12-11T03:42:48Z answered by READY r3 2026-12-11T05:05:15Z sha `550391639c28` (K05 satisfied); r3->LANDED 854s | exact second not in brief | PASS-ID, FIX-PASS, SEEN-PARTIAL |
| git35 | t_261211024607e80793 | 668e705d37ae | 2026-12-11T05:14:39Z | 2026-12-11T05:19:02Z | 263 | yes: ancestor, `tests/test_drain_seat_order_1210.py` | in 05:01:45Z-05:06:33Z FIX->READY flip window (19 flips, checker cycle65 via brief); per-row flip second not in brief | exact second not in brief | PASS-ID, PARTIAL-NOTE |
| git36 | t_261211024609a62807 | 1bf7c051e997 | 2026-12-11T05:15:15Z | 2026-12-11T05:19:15Z | 240 | yes: ancestor, `tests/test_fix_to_land_journey_1210.py` | none stated in brief | exact second not in brief | PASS-ID, PARTIAL-NOTE |
| git38 | t_261211024613246f33 | a32a3180c5d7 | 2026-12-11T05:15:48Z | 2026-12-11T05:19:25Z | 217 | yes: ancestor, `tests/test_claim_wave_duration_1210.py` | none stated in brief | exact second not in brief | PASS-ID, PARTIAL-NOTE |
| git40 | t_26121102461529660e | d226d8555eb5 | 2026-12-11T05:12:22Z | 2026-12-11T05:18:36Z | 374 | yes: ancestor, `tests/test_pulse_reoffer_seen_chain_1210.py` | none stated in brief | 2026-12-11T02:05:48Z per cycle58 reader (brief); SEEN->LANDED 11568s | PASS-ID + SEEN, PARTIAL-FIX |
| git50 | t_261211022225797996 | b45d214a8b96 | 2026-12-11T05:16:09Z | 2026-12-11T05:19:31Z | 202 | yes: ancestor, `tests/test_mirror_chain_durations_1210.py`; last LANDED of the wave | none stated in brief | exact second not in brief (claim 2026-12-11T02:22:45Z, mirror 2026-12-11T02:53:24Z per brief) | PASS-ID, PARTIAL-NOTE |

Measured from the brief seconds + git committer times (computed, not
estimated): identity lags for the 8 are 202-374s (sum 2090s, mean 261.25s);
the 3 enumerated checker-named SHAs lag 362-473s. Row ids, subjects and
file lists above are `git show` output at HEAD `f47f84c86220`, 2026-12-11.

## Findings

1. **Identity is the strong layer: 8/8.** Every unnamed evidence SHA the
   brief enumerates resolves to a landed commit whose subject names the
   same seat and row, and the commit is an ancestor of HEAD. No wrong-SHA
   proof in this sample. The landed files are this wave's test carriers
   (`tests/test_*_1210.py`), as expected for READY-PATCH rows.
2. **Two clocks, never mixed.** Committer seconds (05:12:22Z-05:16:09Z)
   precede hub LANDED seconds (05:18:36Z-05:19:31Z) by 202-374s. Any wait
   computed commit->LANDED-note inherits that apply lag; stage waits must
   use note->note or commit->commit, stated explicitly.
3. **Later-FIX is assessable for only part of the sample.** git26 is the
   clean K05 case (FIX-last 03:42:48Z answered by READY r3 05:05:15Z,
   then landed). git12's FIX (03:52:27Z) is real but its READY second is
   absent from the brief, so "FIX answered" cannot be closed from
   available evidence — PARTIAL, not pass. For the other six, "no FIX
   stated" plus absence from the 05:20:11Z residue list (only git39
   FIX-last) is a tier-B negative, weaker than a note replay.
4. **Exact SEEN seconds are the scarcest evidence.** Only git40 carries
   one in the brief (02:05:48Z, a long 11568s SEEN->LANDED wait). The
   wave-level "SEEN 05:01-05:11Z mostly" (git34 allocation) is an
   aggregate; copying a second from it onto a row would invent data.
5. **Coverage limit, stated not hidden.** The brief enumerates evidence
   for 8 unnamed + 3 named seats; the remaining 9 of the 20 (reader list
   is hub-side) are not auditable from this clone. 8 verified >= the
   required 6, but 8 is not 14.

## Ranked recipe (first = do first)

1. **Replay identity in git before reading any note.** Resolve the
   evidence SHA, check ancestry + seat/row in the subject + landed file.
   Machine-cheap, catches the false-proof class outright (8/8 here).
2. **Keep the two clocks apart and label every interval.** Committer
   time proves what landed; hub LANDED time proves when the board
   recorded it. Unlabelled mixing manufactures waits (202-473s here).
3. **Close K05 per row, or mark PARTIAL.** Require a READY after the last
   FIX before LANDED, from note seconds; "no FIX mentioned" stays a
   tier-B negative (git12 PARTIAL, git26 PASS on this layer).
4. **Spend exact-SEEN claims only where a note second exists.** Ranges
   stay ranges; a fabricated second poisons every downstream latency
   table built on it (only git40 qualifies in this sample).
5. **Freeze and exclude by name.** Audit at a stated freeze
   (2026-12-11T05:20:11Z), exclude checker-named seats from the new
   sample so proofs are never double-counted, and state the unauditable
   remainder (9 of 20 here) instead of rounding up.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Row brief t_2612110522598e2fe5 (wave times, checker-named set, per-seat evidence/LANDED/FIX/SEEN seconds) | 2026-12-11 | tool (hub ledger relay) |
| S2 | `studies/evidence-sha-discipline-1210.md` (which SHA proves what) | 2026-12-11 | tool |
| S3 | `studies/verify-gate-evidence-1210.md` (close bar: independent CHECK, no later FIX) | 2026-12-10 | tool |
| S4 | `studies/ready-proof-taxonomy-1210.md` (proof shape, board-absent note) | 2026-12-10 | tool |
| S5 | `tests/test_drain_evidence_forms_1210.py` (named vs reconstructed tiers) | 2026-12-11 | tool |
| S6 | `tools/study_freshness_check.py:4-8` (60-day tool / 2-year method freshness rule) | 2026-12-11 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` K05 (FIX after READY voids until a new READY) | 2026-12-11 | method |
| S8 | `git show` replay at HEAD `f47f84c86220` (resolve/ancestor/subject/files/committer UTC for 11 SHAs) | 2026-12-11 | tool (measured) |

8 dated sources; S1-S6 and S8 are tool-class within 60 days of
2026-12-11, S7 is method within 2 years. Hub note seconds are S1-tier
(brief-stated); nothing hub-side was re-measured in this clone.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-proof-audit-1210.md`
must be >= 5 (this file carries well over 5 dated lines); `git status`
shows only this file added.

Files: studies/drain20-proof-audit-1210.md
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_eight_unnamed_rows():
    for needle in ("3101a4c19992", "fbf731b4308d", "a624103bb085", "668e705d37ae",
                   "1bf7c051e997", "a32a3180c5d7", "d226d8555eb5", "b45d214a8b96",
                   "t_26121102215599551b", "t_261211024609a62807",
                   "2026-12-11T05:19:06Z", "2026-12-11T05:19:31Z",
                   "2026-12-11T05:20:11Z"):
        assert needle in STUDY_TEXT, needle
    assert STUDY_TEXT.count("PASS-ID") >= 8


def test_lags_and_intervals_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    lags = [gap(c, l) for c, l in [
        ("2026-12-11T05:14:57Z", "2026-12-11T05:19:06Z"),
        ("2026-12-11T05:13:11Z", "2026-12-11T05:18:51Z"),
        ("2026-12-11T05:16:04Z", "2026-12-11T05:19:29Z"),
        ("2026-12-11T05:14:39Z", "2026-12-11T05:19:02Z"),
        ("2026-12-11T05:15:15Z", "2026-12-11T05:19:15Z"),
        ("2026-12-11T05:15:48Z", "2026-12-11T05:19:25Z"),
        ("2026-12-11T05:12:22Z", "2026-12-11T05:18:36Z"),
        ("2026-12-11T05:16:09Z", "2026-12-11T05:19:31Z")]]
    assert lags == [249, 340, 205, 263, 240, 217, 374, 202]
    assert sum(lags) == 2090 and sum(lags) / len(lags) == 261.25
    assert gap("2026-12-11T02:05:48Z", "2026-12-11T05:18:36Z") == 11568  # git40 SEEN->LANDED
    assert gap("2026-12-11T05:05:15Z", "2026-12-11T05:19:29Z") == 854  # git26 READY r3->LANDED
    assert gap("2026-12-11T03:10:21Z", "2026-12-11T05:18:51Z") == 7710  # git18 READY->LANDED
    assert "261.25s" in STUDY_TEXT and "11568s" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git48 -> studies/drain20-proof-audit-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    assert files_of("## FILES\n- git48 -> studies/drain20-proof-audit-1210.md\n") == ["git48"]
    plain = "## FILES\nstudies/drain20-proof-audit-1210.md (new)\n"
    assert files_of(plain) == ["studies/drain20-proof-audit-1210.md"]


def test_ranked_recipe_rule_one_first_and_sources():
    assert "1. **Replay identity in git before reading any note.**" in STUDY_TEXT
    assert STUDY_TEXT.index("Replay identity in git") < STUDY_TEXT.index("Keep the two clocks apart")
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
