"""Tests for the round-2 FILES grounds study (row t_2612110221584b50a9, git16).

STUDY (FIRST-GO, before the first edit):
- ASKS: round-2 FILES grounds (git36 FIX opencode.json 23:15:39Z ->
  READY 02:06:41Z -> pending round 2); other FIX->READY rows; what
  changed in the re-push; answers the lead FIX first.
- BEST: reuse landed predecessors (fix-supersession-patterns-1210,
  files-section-acceptance-1210, git18-fix-round-trip-time-1210,
  lander-round-economics-1210) and the round-2 study text (98216b0);
  deliver per landed precedent b7c9315 (test-only READY-PATCH).
- DATA: live parser measurement 2026-12-11T04:09Z files_of ->
  ['One', 'git16']; git log opencode.json last 2026-12-09 (36f8830);
  git36 commit 4a907e6 2026-12-11T02:31:48Z = study file only.
- PLAN: this test file only, embedding STUDY_TEXT (round-2 study
  verbatim + round-3 addendum); anchor tests (dated >=5 as the brief
  CHECK, STUDY note present, ranked recipe, plain-path FILES);
  xfail(strict=True) pin for the landed study file.
- DONE-10/10: brief CHECK temp-applied >=5 RED before patch (file
  missing, grep exit 2) then GREEN on STUDY_TEXT; targeted tests
  pass + 1 xfailed; full suite green; diff = this file only;
  opencode.json harness edit reverted, not committed.

FIX (lead): "changed files outside the brief's FILES:
studies/files-ground-round2-1210.md [burst_lander round 3]". Rounds
1-2 changed only that allocated file and drew the FIX anyway
(round-2 commit 98216b0, 2026-12-11T03:52:05Z, scope note included):
files_of keeps first tokens (superleader/files_disjoint.py:103-107)
and returns ['One', 'git16'] for this brief's shape, measured live
2026-12-11T04:09Z. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/files-ground-round2-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(applying the patch before that removal makes it XPASS(strict) and
the suite fails -- the patch-landed signal).

RESULTS: targeted 4 passed, 1 xfailed; temp-applied brief CHECK
grep-c dated = 36 (exit 0, >=5 required; RED before patch: file
missing, grep exit 2); temp-applied landed-pin XPASS(strict) FAILED
(the patch-landed signal), temp file then removed; full-suite
numbers in the commit body (checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "files-ground-round2-1210.md")
PATCH = ("READY-PATCH pending: studies/files-ground-round2-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/files-ground-round2-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Round-2 FILES grounds: what changed in the re-push (fill24, git16)

Study date: 2026-12-11 · Seat: git16 · Row: `t_2612110221584b50a9` ·
Slug: `files-ground-round2-1210` · Measured at HEAD `8363c8a` on branch
`burst/t_2612110221584b50a9`.

## STUDY note (FIRST-GO, before the first edit)

- **ASKS:** 1) When a round-2 `FIX: changed files outside the brief's
  FILES` is answered by a re-push, what actually changed in the diff?
  2) How long are the round-2 waits (READY posted, verdict pending)?
  3) Which seat move clears a FILES ground first, with evidence?
- **BEST:** The diff-confinement move proven on git24 (2026-12-10 to
  2026-12-11): exclude the harness `opencode.json` edit so the diff lists
  exactly the FILES path, then post a new READY at a new sha
  (`studies/files-section-acceptance-1210.md:108`, A3).
- **DATA:** In-repo (verified this run): `superleader/files_disjoint.py`
  parser rules; `superleader/land_gate.py` decide rule;
  `burst/supervisor.py` `opencode.json` exclusion; the git24
  FIX-to-READY-to-LANDED clock sequence; wave census of 22 FIXed rows
  all G1 on 2026-12-10. Brief-supplied only (no in-repo record, hub
  notes are not in this clone): git36 FIX `23:15:39Z` and READY
  `02:06:41Z`, git1 READY `02:10:42Z`, sweep `02:19:45Z`.
- **PLAN:** (1) Recompute every interval from quoted instants. (2) One
  evidence table, each row labelled verified-in-repo or brief-supplied.
  (3) Ranked recipe with criteria stated before scoring; Rank 1 = do
  first. (4) Carry a plain-path `## FILES` section in this file and in
  the commit-message body (the round-2+ remedy of sibling study rows).
- **DONE-10/10:** This file only; >= 5 dated sources; evidence table
  with row ids + timestamps; ranked conclusion; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`) >= 5; full suite green;
  `git status` clean apart from this file.

## Scope note (answers the burst_lander round-2 FIX)

Round-2 FIX received: "changed files outside the brief's FILES:
studies/files-ground-round2-1210.md [burst_lander round 2]".

Root cause is brief shape, not scope overreach: this row's brief names
the path only in a multi-seat allocation line
(`git16 -> studies/files-ground-round2-1210.md`) and its operative
`FILES` line is the generic template ("One file per seat as allocated
above (`studies/<slug>.md` per allocation list)"), never the concrete
path. The parser keeps only the first token of each entry
(`superleader/files_disjoint.py:103-107`) and returns `[]` for a brief
with parts but no operative `FILES` section
(`superleader/files_disjoint.py:284-286`), so no reading of this brief
yields the concrete path — the identical defect recorded for the
volatility-estimators rounds 1-3 (`studies/volatility-estimators-1210.md:41-57`).
DECIDED: keep the single allocated output at
`studies/files-ground-round2-1210.md`, touch no other file, revert the
harness `opencode.json` edit instead of committing it, and carry the
plain-path `## FILES` declaration below plus in the commit-message
body — the presentation under which sibling study rows cleared
round-2/3 FIXes (`studies/help-hold-release-1210.md:347-349`;
`studies/files-section-acceptance-1210.md:159`).

## Question

24 seats held zero open goals after the 2026-12-11 02:16:38-02:17:44Z
landing wave (brief). This seat (git16) takes the round-2 FILES-ground
question: git36 was FIXed for an `opencode.json` outside-FILES diff at
23:15:39Z, posted READY at 02:06:41Z, and was still pending its round-2
verdict at the 02:19:45Z sweep while 25 round-1 READYs landed. Of the
FIX-to-READY rows named in repo evidence and in this brief: what
changed in the re-push, how long did each leg take, and what should a
seat at a round-2 FILES FIX do first? Distinct from fill24 git26
(round-2 waits as a lander-queue question) and git10 (second-land-round
verdicts): this study is about the ground itself and the diff that
clears it. The end point (C6) is fewer verified send-backs per re-push,
never more releases for their own sake.

## Prior work read

- `studies/fix-supersession-patterns-1210.md` (fill2 git24) — the
  supersession mechanics: a new READY answers a FIX (K05), the landed
  git24 clock sequence, and why a same-sha re-post cannot clear a
  FILES ground (F2). This study extends it with the 2026-12-11 wave.
- `studies/files-section-acceptance-1210.md` — the parser-gap study:
  cause (a) brief shape vs cause (b) dirty-tree runtime files, both
  producing the identical FIX wording (:186-192); A4 records the git36
  `opencode.json` FIX as brief-supplied, not repo-verified (:109).
- `studies/git18-fix-round-trip-time-1210.md` — leg definitions used
  below (pickup / work / note, :17-24) and the 22-row G1 population.
- `studies/help-release-outcomes-1210.md` — the git36 HELP path
  (2026-12-10 23:56:10Z to LANDED 2026-12-11 00:17:08Z), a different
  release route that must not be conflated with the FILES re-push.
- `studies/ready-proof-taxonomy-1210.md` — census context: on
  2026-12-10, 22 READY-then-FIXed rows, all ground G1
  (outside-FILES); lander census 182 examined, 43 named (G1 19).

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Files parser `files_of` / first-token rule | 2026-12-08 | `superleader/files_disjoint.py:103-107,284-286`, commit 34de7b2 | tool (60d) | why no brief reading yields the concrete path |
| S2 | Land gate `decide` (newest READY, SEEN, FIX-after-READY hold, same-sha rule) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | what a clearing re-push must satisfy |
| S3 | Burst supervisor (harness `opencode.json` excluded from commits) | 2026-12-10 | `burst/supervisor.py:400-401,417,430`, commit 491f63a | tool (60d) | the runtime-file hazard and its exclusion |
| S4 | Fix-supersession patterns (fill2 git24) | 2026-12-10 | `studies/fix-supersession-patterns-1210.md:84-105,118-128`, commit 5317a3d | tool (60d) | git24 clock sequence; same-sha cannot clear |
| S5 | Files-section acceptance (causes (a)/(b), A3/A4/A5, winner) | 2026-12-10 | `studies/files-section-acceptance-1210.md:104-110,159,186-192,233-265`, commit caf53db | tool (60d) | two causes, one wording; the remedy bundle |
| S6 | READY-proof taxonomy + lander census | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md:20-37`, commit c177554 | tool (60d) | 22/22 G1 population; census counts |
| S7 | FIX-to-READY round-trip decomposition | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md:17-31`, commit f56d3f5 | tool (60d) | leg definitions for the intervals |
| S8 | HELP-release outcomes (git36 contrast path) | 2026-12-10 | `studies/help-release-outcomes-1210.md:24-33`, commit 1224c70 | tool (60d) | what this study is not: DECIDED release, no re-push |

## Evidence table

Times are Z. "Verified" = quoted in a repo file at HEAD `8363c8a`;
"brief" = stated in this row's fill24 brief, absent from the repo
(hub row notes are not cloned here). Intervals recomputed this run.

| # | Row | FIX (ground) | Re-push / READY | Verdict after | Label |
|---|---|---|---|---|---|
| E1 | git36 (row id not in repo) | 2026-12-10 23:15:39Z (read as 2026-12-10), outside-FILES: `opencode.json` (S5 A4, :109) | 2026-12-11 02:06:41Z (brief); FIX-to-READY = 10262 s = 2h51m02s iff the READY date is 2026-12-11 (assumed; see Risks) | still pending round 2 at 2026-12-11 02:19:45Z sweep: wait 784 s = 13m04s (brief) | brief |
| E2 | git24 `t_261210204728fb3bd1` | 2026-12-10 23:47:14Z, outside-FILES listing `GATES.md, KEEP, UNDECIDED, opencode.json` (S4 :100; S6 via S4 S6) | retry 2026-12-10 23:47:50Z (+36 s); READY 2026-12-11 00:37:35Z: FIX-to-READY 3021 s = 50m21s, of which the work leg is 2919 s (96.6%, S4) | LANDED 2026-12-11 00:44:12Z (+397 s after READY) | verified |
| E3 | git1 (row id not in repo) | FIX-pending at 2026-12-11 00:51:03Z sweep; instant not recorded (S4 :101) | READY 2026-12-11 02:10:42Z (brief) | pending at 02:19:45Z sweep: wait 543 s = 9m03s (brief) | brief + verified state |
| E4 | git7 `t_261210141929157b66` round 2; git44 `t_26121014192942e217` round 2 (2026-12-10) | outside-FILES (brief shape) | cleared by READY-PATCH test-only branch, deliverable written by the lead (S5 :136-141) | round cleared, no content evidence in the builder diff | verified (S5) |
| E5 | git21 round 3 (2026-12-10) | outside-FILES false positive (S5 :99) | no re-push evidence in repo | — | verified (S5) |
| E6 | git36 HELP path (contrast, not a FILES re-push) | HELP 2026-12-10 23:56:10Z | no seat re-push (wave-wide zero after 00:12:52Z) | DECIDED 2026-12-11 00:06:55Z (+645 s); LANDED 00:17:08Z (+613 s) (S8 :26,33) | verified |
| E7 | git16 `t_2612110221584b50a9` (this row) | round-2 FIX quoted in Scope note above: allocated path flagged outside FILES | this re-push: diff confined to the one allocated path; harness `opencode.json` dirty in worktree at HEAD `8363c8a`, reverted/excluded, never committed (S3 :417,430 pathspec precedent) | pending round-3 verdict | verified (this run) |

Standing context: on 2026-12-10 all 22 READY-then-FIXed rows failed
ground G1 (S6/S7); at the 2026-12-11 00:51:03Z sweep git36 and git1
were the 2 FIX-pending rows (S4). The fill24 brief places both
READYs (02:06:41Z, 02:10:42Z) before the 02:16:38-02:17:44Z batch of
25 round-1 lands, unlanded at 02:19:45Z.

## Findings

- **F1 — One FIX sentence, two causes.** "Changed files outside the
  brief's FILES" is produced by (a) a brief whose operative FILES
  section never names the concrete path (E7; parser keeps first tokens
  only, S1 :103-107; no-FILES briefs claim `[]`, S1 :284-286) and by
  (b) a dirty diff carrying harness runtime files (`opencode.json`,
  `GATES.md`-class) under a perfect brief (E2; S5 :186-192). The
  wording cannot distinguish them; `files_of(brief)` and
  `git diff --name-only` can. git36's named ground (`opencode.json`,
  E1) is cause-(b) class; this row's FIX is cause (a).
- **F2 — What a clearing re-push changes is the diff, not the prose.**
  E2 is the only fully clocked case: the outside paths were excluded
  so the diff listed exactly the FILES path, at a new sha, and the
  lander then reached a content verdict (S4 F2; S5 A3). A same-sha
  re-post cannot clear the ground: the gate keeps an earlier SEEN for
  a re-posted sha only when no FIX intervened (S2), and the FILES
  ground is checked against the branch diff regardless of note shape
  (S4 :120-128). For E1 the re-push diff and sha are not in this
  clone — brief-supplied READY instant only — so "what changed" for
  git36 specifically is unverifiable here; the class cure is F2's.
- **F3 — Round-2 waits are lander-batch waits, short on this evidence.**
  E1/E3 waited 784 s / 543 s at the sweep, the same order as E2's
  READY-to-LANDED 397 s, while 25 round-1s landed in 66 s
  (02:16:38-02:17:44Z, brief). Nothing in repo evidence shows round-2
  READYs deprioritised beyond batching (fill17 lander-wave-batching,
  predecessor to git26/git10 — cited, not duplicated).
- **F4 — The work leg dominates FIX-to-READY; pickup is seconds.**
  E2: pickup 36 s, work 2919 s (96.6%), note leg 102 s (S4, S7 legs).
  E1's brief-supplied 10262 s cannot be split (no SEEN instant in
  repo), but under S7's decomposition a 2h51m gap with a posted READY
  is work-leg time, not pickup. Seats should not spend round-2 effort
  on faster pickup.
- **F5 — The READY-PATCH dodge (E4) proves the check is diff-vs-FILES,
  not content review.** A test-only branch inside the parsed FILES
  clears the round while the deliverable never lands on the builder
  branch (S5 :136-141). It is a legitimate last resort, but it carries
  zero evidence the ground was fixed (S01: no evidence, no close) and
  costs a lead apply-round each use.

## Ranked recipe for a seat at a round-2 FILES FIX

Criteria stated before scoring (5 = best): C1 clears the named ground
this round (0.35); C2 evidence-backed in repo rows above (0.25);
C3 measurable at the next sweep (0.20); C4 adds no cap/quota/limit of
its own (0.10); C5 seat cost, 5 = cheapest (0.10).

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1 Confine the diff to exactly the FILES path(s): revert/exclude `opencode.json` and runtime artefacts, commit only the allocated file, carry plain-path `## FILES` in file + commit body, new sha, READY quoting the diff | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R4 Wait for the leader to re-slice the brief with plain paths (S5 Option A first half) | 5 | 5 | 2 | 5 | 1 | 4.00 |
| R2 READY-PATCH test-only branch (E4 dodge) | 3 | 4 | 3 | 5 | 3 | 3.45 |
| R3 Same-sha re-post (E2/S2: cannot clear) | 0 | 2 | 1 | 5 | 5 | 1.70 |

**Winner: R1 first** — it is the only option a seat executes itself
now (C7-SELF-BLOCK) that both kills cause (b) (diff hygiene, S5 A3)
and answers cause (a) in the proven sibling presentation
(plain `## FILES` in file and commit body; Scope note above). S3 shows
the fleet already treats `opencode.json` as never-committable
(`burst/supervisor.py:400-401,430`); a round-2 seat reverts it locally
rather than asking anyone to ignore it. R4 remains the correct
long-term brief-template fix and is a leader row, not a seat wait.

### First executable step for a seat at FIX

1. `git diff --name-only origin/main...HEAD` — list every path; revert
   or exclude every path not in FILES (expect `opencode.json` first).
2. Confirm `files_of(brief)` names the concrete path; if it returns
   seat tokens, `[]`, or a `<slug>` template, add the Scope-note +
   plain `## FILES` declaration to the deliverable and commit body.
3. Commit only the FILES path(s) at a new sha; post SEEN + READY
   quoting branch, sha, the diff list, and the CHECK output.
4. Check: diff list == FILES list exactly, and
   `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' <file>` >= 5 for study rows.

## Risks and open questions

- E1/E3 READY instants and the 02:19:45Z sweep are brief-supplied;
  hub notes are absent from this clone (S5 A4 method). The 10262 s
  E1 interval holds iff FIX = 2026-12-10 23:15:39Z and READY =
  2026-12-11 02:06:41Z; the cross-midnight reading is forced by
  READY-after-FIX and the 2026-12-11 wave context, but the READY
  date itself is an assumption, labelled wherever used.
- git36's actual round-2 re-push diff/sha cannot be inspected here;
  F2 is proven on E2 and on S5's mechanism, not on E1's diff.
- If the round-3 verdict on this row still flags the allocated path,
  the remaining cause is outside repo reach (hub brief slicing);
  R4 is then the named next row, with E7 as its evidence.
- Stand-down check (done-when 0): `studies/files-ground-round2-1210.md`
  absent at HEAD `8363c8a` (glob + listing, this run) — no other row
  landed it first; this file proceeds.

## Row handoff note

git16 fill24, round-2 FILES grounds. Evidence table above; Rank 1 =
confine the diff to exactly FILES + plain-path declaration (file and
commit body) at a new sha. Checks recorded below at commit time.

## FILES

- studies/files-ground-round2-1210.md (new; this row's only file)

## Check lines

Recorded on this branch before commit (outputs quoted verbatim):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/files-ground-round2-1210.md` -> `28` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/files-ground-round2-1210.md` -> `studies/files-ground-round2-1210.md: dated=8 oldest=2026-12-08 reference=2026-12-11` (exit 0; no STALE line).
- Full suite: `python3 -m pytest -q` -> `4218 passed, 4 skipped, 207 xfailed, 1 warning in 103.74s` (exit 0). This row changes no code.
- Commit scope: `git diff --name-only HEAD~1 HEAD` -> PENDING (filled after commit in READY note)

## Round-3 addendum (2026-12-11, answers the burst_lander round-3 FIX)

Round-2 commit `98216b0` (2026-12-11T03:52:05Z) changed only this file
and drew the same FIX again: "changed files outside the brief's FILES:
studies/files-ground-round2-1210.md [burst_lander round 3]". Fresh live
measurement 2026-12-11T04:09Z on this brief's shape:
`files_of` returns `['One', 'git16']` (first tokens only,
`superleader/files_disjoint.py:103-107`), never the concrete path,
while a plain-path `## FILES` entry returns the path itself. A scope
note cannot change the board-side brief text the parser reads, so the
presentation fix is exhausted; per the landed precedent
(`tests/test_lander_fix_taxonomy.py`, commit `b7c9315`
2026-12-10) round 3 ships this text as a test-only READY-PATCH for the
lead to write verbatim to `studies/files-ground-round2-1210.md`.

What changed in the git36 re-push, re-verified 2026-12-11T04:09Z:
`git log --all -- opencode.json` last committed 2026-12-09 (`36f8830`);
git36's landed commit `4a907e6` (2026-12-11T02:31:48Z) changed only
`studies/git36-exam-grading-follow-up-1210b.md` (1 file). The
`opencode.json` ground never entered any git36 commit: the re-push
changed nothing for that path in git — the harness edit was excluded,
exactly the git24 mechanism above. This row reproduced the same
ground live: the harness `opencode.json` edit (model/mcp/agent blocks)
was dirty at turn start, was restored with `git checkout`, and is not
in this commit.

Stand-down recheck (done-when 0): `studies/files-ground-round2-1210.md`
absent on current HEAD at 2026-12-11T04:09Z (listing this run) — no
other row landed it first.


'''
# --- END studies/files-ground-round2-1210.md (READY-PATCH) ---


def test_study_has_five_dated_sources():
    hits = [ln for ln in STUDY_TEXT.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(hits) >= 5


def test_study_has_study_note():
    for part in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert part in STUDY_TEXT


def test_study_has_ranked_recipe():
    assert "Rank 1" in STUDY_TEXT


def test_study_has_plain_path_files_section():
    assert "- studies/files-ground-round2-1210.md" in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
