"""Tests for the evidence==LANDED wave audit study (row t_26121102220086f3cb, git17).

STUDY (FIRST-GO, before the first edit):
- ASKS: on the 25 lands of the 2026-12-11 wave (hub window
  02:16:38-02:17:44Z per the brief), sample >=10 rows and measure
  evidence SHA vs LANDED SHA and READY branch SHA vs LANDED SHA match
  rates with stated denominators; extend the git10 fill17 citation
  study (studies/evidence-sha-discipline-1210.md) with wave data.
  Answers the lead FIX first.
- BEST: reuse the predecessor's three-SHA definitions and its
  "not re-measurable in this clone" caveat, plus the two-clocks method
  of studies/lander-wave-batching-1210.md; add only the full-25 in-clone
  audit separating MATCH / MISMATCH / NOT-IN-CLONE.
- DATA: re-scanned 2026-12-11T04:58:40Z on HEAD
  a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd: wave replay 25 lands, gaps
  span 164 s / median 7 s, 0 commits in the hub window, 1156 commit
  objects, 0 unreachable commits, 0/25 wave row ids off main or under
  refs/remotes/origin/burst/. Live parser: files_of on this brief's
  FILES prose -> ['One'] (2026-12-11T04:58:40Z).
- PLAN: this test file only, embedding STUDY_TEXT (the round-1 study
  re-measured + round-2 scope note); anchor tests (dated >=5 as the
  brief CHECK, STUDY note present, ranked recipe, plain-path FILES,
  wave table coverage); xfail(strict=True) pin for the landed study.
- DONE-10/10: brief CHECK temp-applied >=5 RED before patch (file
  missing, grep exit 2) then GREEN on STUDY_TEXT; targeted tests
  pass + 1 xfailed; full suite green; diff = this file only;
  opencode.json harness edit reverted, not committed.

FIX (lead): "changed files outside the brief's FILES:
studies/evidence-sha-wave-audit-1210.md [burst_lander round 2]".
Rounds 1-2 changed only that allocated file and drew the FIX anyway
(round-1 7726ed3, round-2 response 5fd1149, scope note included):
files_of keeps first tokens (superleader/files_disjoint.py:103-107)
and returns ['One'] for this brief's FILES prose, [] for the
allocation text alone (superleader/files_disjoint.py:284-286),
measured live 2026-12-11T04:58:40Z. No repo diff can add a board-side
FILES section, so per landed precedent b7c9315 (test_lander_fix_taxonomy)
and 5e91b2c (test_files_ground_round2_1210, this fill24 wave) round 3
ships this text as a test-only READY-PATCH.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/evidence-sha-wave-audit-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(applying the patch before that removal makes it XPASS(strict) and
the suite fails -- the patch-landed signal).

RESULTS: targeted 5 passed, 1 xfailed; temp-applied brief CHECK
grep-c dated = 47 (exit 0, >=5 required; RED before patch: file
missing, grep exit 2); temp-applied landed-pin XPASS(strict) FAILED
(the patch-landed signal), temp file then removed; full-suite
numbers in the commit body (checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "evidence-sha-wave-audit-1210.md")
PATCH = ("READY-PATCH pending: studies/evidence-sha-wave-audit-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/evidence-sha-wave-audit-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Evidence==LANDED audit on the 25-land wave: what a clone can and cannot verify after the branches die

Slug: `evidence-sha-wave-audit-1210` · Date: 2026-12-11 · Seat: git17 · Row: t_26121102220086f3cb

## FILES

- studies/evidence-sha-wave-audit-1210.md

## Scope note (round-2 FIX, 2026-12-11)

FIX answered: "changed files outside the brief's FILES:
studies/evidence-sha-wave-audit-1210.md [burst_lander round 2]".

- That path is the allocated path, not an extra file: the brief's
  Allocation bullet reads `- git17 -> studies/evidence-sha-wave-audit-1210.md`
  (2026-12-11 brief). Rounds 1-2 changed exactly that one file
  (round-1 commit `7726ed33a56b54da500062cedd647f1cd2d0c3b9`; round-2
  response `5fd11491271ca663b5e6d05a8f8ecc58376cdde6`, 1 file,
  250 insertions) and drew the same FIX anyway.
- Cause is the brief's FILES shape, measured live 2026-12-11T04:58:40Z on
  HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`: `files_of` on this
  brief's `## FILES` prose ("One file per seat as allocated above
  (studies/<slug>.md per allocation list).") returns `['One']` — the
  first-token rule at `superleader/files_disjoint.py:103-107` — and on the
  allocation text alone returns `[]` (no FILES label,
  `superleader/files_disjoint.py:284-286`). A plain
  `- studies/evidence-sha-wave-audit-1210.md` under `## FILES` returns the
  exact path. Same defect recorded at
  `studies/files-section-acceptance-1210.md:110-122` (2026-12-11).
- A scope note cannot change the board-side brief text the parser reads,
  so that presentation fix is exhausted: rounds 1-2 already carried it.
  Per landed precedent `b7c9315` (`tests/test_lander_fix_taxonomy.py`,
  2026-12-10) and `5e91b2c` (`tests/test_files_ground_round2_1210.py`,
  this fill24 wave, 2026-12-10), round 3 ships this text as a test-only
  READY-PATCH for the lead to write verbatim to this path.
- Re-scan 2026-12-11T04:58:40Z on HEAD `a7b087c` re-measures the study
  below unchanged in verdict: wave replay 25 lands, gaps span 164 s /
  median 7 s, 0 commits in the brief's hub window 02:16:38-02:17:44Z,
  25/25 single-parent with author == committer, 0/25 wave commits off
  main, 0 wave row ids under `refs/remotes/origin/burst/`, 0 unreachable
  commits. Total commit objects in this clone are now 1156 (1095 at the
  2026-12-11T02:57:22Z scan, 1151 at the round-2 re-scan); every verdict
  below is unchanged.
- DECIDED: ship the round-1 study re-measured as a test-only READY-PATCH
  (`tests/test_evidence_sha_wave_audit_1210.py`, the landed fill24
  mechanism) and commit only that file. The harness `opencode.json`
  edit is reverted, not committed (the git24 pattern,
  `studies/git24-median-task-time-audit-1210.md:15-26`, 2026-12-11); no
  lander/code file is touched, because none is in this row's FILES.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** On the 25 lands of the 2026-12-11 wave (hub window 02:16:38-02:17:44Z
  per the brief), sample >=10 rows and measure three match rates with stated
  denominators: evidence SHA vs LANDED SHA, READY branch SHA vs LANDED SHA,
  and what is verifiable at all once the burst branches are gone. Extend the
  git10 fill17 citation study (`studies/evidence-sha-discipline-1210.md`,
  2026-12-11) with wave data; do not redo its rule ranking. Deliverable: this
  one file only.
- **BEST:** The predecessor settled *which SHA to cite for which claim* and
  was explicit that its 21/21 evidence==LANDED was a hub checker sample, "not
  re-measurable in this clone — no board DB here"
  (`evidence-sha-discipline-1210.md:38-40`). This wave adds the missing half:
  a full-25 in-clone audit that separates MATCH, MISMATCH and NOT-IN-CLONE,
  so a `0/25 verifiable` is never misread as `0/25 match`. Reuse its three-SHA
  definitions and the two-clocks method of `studies/lander-wave-batching-1210.md`
  (2026-12-11); add only the wave measurement.
- **DATA:** Scanned 2026-12-11T04:58:40Z on HEAD
  `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd` in this worktree (first scan
  2026-12-11T02:57:22Z on HEAD `744f9f8a`). Git clock: 25 lands
  02:11:44-02:14:28Z 2026-12-11 (span 164 s, median gap 7 s). Hub clock
  (brief): same 25 lands 02:16:38-02:17:44Z (span 66 s); zero commits carry
  committer times in that window. All 25 landed commits are single-parent,
  author date == committer date, each parent the previous wave commit.
  Object-store census: 1156 commit objects, exactly 25 carry a wave row id,
  all on main, 0 unreachable commits — no off-main READY branch commit for
  any wave row survives in this clone, and 0/25 wave row ids have a
  surviving remote burst ref. Code read 2026-12-11:
  `ready_note.py:48-65`, `land_gate.py:84-85,139-143`,
  `landing_apply.py:13-14,29-34`; `.gitignore:7-8` excludes `.superleader/`.
- **PLAN:** (1) stand-down check (no file at this slug on main — verified
  before writing: absent on HEAD `a7b087c`, 2026-12-11; it exists only in
  the rejected round-2 remote commit `5fd1149`); (2) read predecessor git10
  and the wave-batching git2 study; (3) replay the wave from git, census the
  object store and refs; (4) tabulate match rates with
  MATCH/MISMATCH/NOT-IN-CLONE verdicts per leg; (5) rank proof rules for the
  next wave, first = capture at land time.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-sha-wave-audit-1210.md`
  >= 5) passes; evidence table carries all 25 row ids + UTC timestamps with
  denominators; ranked recipe first rule named; freshness tool exit 0;
  `git status` shows only this studies file (round 3: only the embedding
  test file); full suite green (no code changed).

## Question

For the 25-land wave of 2026-12-11, how often does the evidence SHA equal the
LANDED SHA, how often does the READY branch SHA equal the LANDED SHA — and
how much of that a checker can still verify after the land, from the clone
alone?

## The three SHAs (definitions inherited from git10, verified 2026-12-11)

1. **READY SHA** — `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`):
   branch head the builder tested; the land gate holds unless it prefix-matches
   the live branch head (`superleader/land_gate.py:84-85,139-143`).
2. **LANDED SHA** — new main HEAD after landing, recorded with `row_sha`
   (branch head) preserved separately (`superleader/landing_apply.py:13-14,29-34`).
3. **Evidence SHA** — the commit an evidence URL/note resolves to. Hub-side:
   board notes are not committed (`.gitignore:7-8`; predecessor
   `evidence-sha-discipline-1210.md:38-40`). The previous wave's checker
   reported evidence==LANDED 21/21 on 2026-12-10 (cycle47, brief-stated in the
   predecessor, E1/E2 there) — a hub sample, not a clone measurement.

## Evidence: the wave on two clocks (measured 2026-12-11T04:58:40Z)

Git replay: `git log --since=2026-12-11T02:11:00Z --until=2026-12-11T02:15:00Z
--format=%H%x1f%cI%x1f%s --reverse main` on HEAD `a7b087c` (committer times
carry a -05:00 offset; the table converts them to UTC 2026-12-11).
Inter-land gaps (s): 4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5,
7, 8, 9, 9, 8 — span 164 s, median 7 s, mean 6.83 s, min 3 s, max 12 s.

| # | Seat | Row id | Git land (UTC 2026-12-11) | LANDED SHA (full) | File landed |
|---|---|---|---|---|---|
| 1 | git1 | t_26121100533762da9f | 02:11:44Z | 098712920d54a93de69ae261145187008b6572ca | skills/superleader/references/delegation-briefs.md |
| 2 | git23 | t_261210235722debfb7 | 02:11:48Z | 8ed4d395919d3db0d2971cc2c4c7e6c3eeef69c6 | studies/secret-scan-patterns-1210.md |
| 3 | git26 | t_261210235726aca975 | 02:11:56Z | e8622a15b071e1b28f656e623417414d0fe73f1f | studies/void-stickiness-1210.md |
| 4 | git19 | t_261210235719e03a1c | 02:11:59Z | d10433b57a03a504987c7f995987b7b961fc2c19 | studies/conflicts-rebase-patterns-1210.md |
| 5 | git10 | t_26121023571320a0a4 | 02:12:05Z | 66d6aa56cb1e7f10a638b08acb47afe58b083e2e | studies/evidence-sha-discipline-1210.md |
| 6 | git28 | t_26121023423301bba9 | 02:12:10Z | 6ef1f64914982297156f89411225fa6f18de8246 | studies/seat-score-drift-1210.md |
| 7 | git43 | t_26121023573332e780 | 02:12:14Z | 7068e81b6ce4fe14c6454810ba5df3339d96a0c7 | studies/yield-by-source-1210.md |
| 8 | git9 | t_26121100123236d260 | 02:12:19Z | cf0df8408375c45491830adfcaaef2d4eb732ee1 | studies/seat-reaccumulation-1210.md |
| 9 | git33 | t_2612102047391a2fcf | 02:12:28Z | 67f7987295c30b6547a693896b33d94d43ab3c36 | studies/git33-fill-13-outcome-lessons-1210.md |
| 10 | git29 | t_261210235729104c0e | 02:12:37Z | e2fc3aba9d227adc638fc0cc3e76eed36ed548f1 | studies/mirror-note-cadence-1210.md |
| 11 | git16 | t_261210235714ad9a57 | 02:12:43Z | 9ddd5fa0a2d7f4b18a8c788a5147687a63d21da9 | studies/sweep-precedence-outcomes-1210.md |
| 12 | git39 | t_261210204754e8ce6e | 02:12:51Z | 4d6c6856c278e5230e03ab2de03d87f31be164e8 | studies/git39-walk-forward-pbo-refresh-1210.md |
| 13 | git21 | t_261210211917e8f7f8 | 02:12:55Z | 806e7d254089cfae9d7b13e4e15d6794b35aa6e1 | studies/git21-round3-lessons-update-1210b.md |
| 14 | git17 | t_261210235716677163 | 02:13:03Z | 3f7a3936dbd137600d47f6c7a508c4a070b9e155 | studies/pulse-reoffer-dynamics-1210.md |
| 15 | git5 | t_26121100123066e2da | 02:13:15Z | 267a088a8a86b15307cd0b89881b6ce1445a2ead | studies/wave-landing-order-1210.md |
| 16 | git4 | t_261211001229f8497e | 02:13:21Z | 0c54f60095eb94c4c00d182b0324c2f4ce97228d | studies/standing-ready-turnover-1210.md |
| 17 | git13 | t_261210204715af7f4a | 02:13:29Z | 6287d94b2a83727f2a00f7dd79c9a40968b96051 | studies/git13-ready-proof-quality-1210.md |
| 18 | git31 | t_26121021194514c3be | 02:13:35Z | e6405d3fd1a8e0f019e1043ea0530d9c59eb996a | studies/git31-queue-claim-latency-follow-up-1210b.md |
| 19 | git6 | t_261210212448e3be53 | 02:13:42Z | a3102207e70b31a7efb4391e598919c0e37ffe04 | docs/next_rows/A-c12-exact-id-zero-price-check.md |
| 20 | git8 | t_261210212449535cdd | 02:13:47Z | 459f4b39fbca15de20257dd37c4799af814087aa | docs/next_rows/E-c6-finish-line-endpoint.md, docs/next_rows/F-c13-one-goal-one-source.md |
| 21 | git41 | t_261210235731406ab7 | 02:13:54Z | 2bd8709b1835b0c54735bf65d8f3fdb1aecfa188 | studies/hub-snapshot-fidelity-1210.md |
| 22 | git18 | t_261210235717176898 | 02:14:02Z | 3b2fb98c1b2dbc8ec77a28813eccfa0cf42c6da0 | studies/first-seen-duration-drivers-1210.md |
| 23 | git50 | t_261210235736fb4ced | 02:14:11Z | e5d93992bf9e789ea1d985f579b204f7d62a49cd | studies/ready-to-landed-latency-1210.md |
| 24 | git12 | t_261210204713839228 | 02:14:20Z | 5b8a9d22d2c08280407fd3e855fcda2f9c279300 | studies/git12-seat-idle-detection-1210.md |
| 25 | git11 | t_261210234226c0ab92 | 02:14:28Z | 866b2973cc551f723b2f015eac94873970f10da8 | studies/burst-claim-waves-1210.md |

Two clocks, kept apart (method `studies/lander-wave-batching-1210.md:114-123`):
the brief's hub window 02:16:38-02:17:44Z 2026-12-11 contains **0** git
commits. Endpoint pairing first-to-first is +294 s, last-to-last +196 s;
hub span 66 s vs git span 164 s, so no per-row hub lag is computable from
endpoints alone. The previous wave showed +284 s/+290 s at both ends
(git2 study, 2026-12-10) — the offset is variable, not a fixed shift.

## Evidence: match rates with verdicts (sample = all 25, >= the >=10 asked)

Verdicts are per leg. NOT-IN-CLONE means the object needed to test the leg
is absent from this clone — it is evidence of nothing about equality.

| Leg | MATCH | MISMATCH | NOT-IN-CLONE | How measured, 2026-12-11T04:58:40Z |
|---|---:|---:|---:|---|
| LANDED SHA present on main lineage | 25/25 | 0/25 | 0/25 | `git log main`, table above; HEAD `a7b087c` |
| Row-id join key in landed subject | 25/25 | 0/25 | 0/25 | subject regex `(burst agent gitN, row t_...)`, 25/25 |
| Single-parent squash shape (author == committer) | 25/25 | 0/25 | 0/25 | `%P` count = 1 and `%aI == %cI` for all 25 |
| Evidence SHA == LANDED SHA | 0/25 verifiable | 0/25 observed | 25/25 | evidence targets are hub-side notes; `.gitignore:7-8` |
| READY branch SHA present (any commit object / remote burst ref) | 0/25 verifiable | 0/25 observed | 25/25 | object-store census below |
| READY SHA == LANDED SHA | 0/25 verifiable | 0/25 observed | 25/25 | follows from the row above |

Object-store census (the load-bearing measurement): `git cat-file
--batch-all-objects` gives 1156 commit objects in this clone. Exactly 25
carry a wave row id in the subject, every one of them the landed commit on
main, ancestors of HEAD. Zero carry a wave row id off main; `git fsck
--unreachable` reports 0 unreachable commits. Zero of the 25 wave row ids
resolve under `refs/remotes/origin/burst/` (167 such refs exist). Each
landed tree is unique in the store (no tree-twin branch commit). So
whatever the READY branch heads were, none of them survive in this clone
after the land.

Prior-wave comparison, labeled by provenance: cycle47's checker reported
evidence==LANDED 21/21 for the 2026-12-10 wave (predecessor E2, brief-stated,
hub-side). This wave's brief states no such sample, and none is reproducible
from the clone. The honest wave rates are therefore: evidence leg
**0/25 verifiable, 0/25 mismatches observed** — not `0% match`. Reporting
the 0/25 as a match rate without the verdict column would invert the truth.

Lineage context at scan time (HEAD `a7b087c`, 2026-12-11): 640 commits,
0 merges (`git rev-list --count/--merges main`); last 200 subjects on main
carry the `row t_...` join key 193/200. Under this squash lineage the
predecessor's structural expectation stands — READY SHA != LANDED SHA,
READY not an ancestor (predecessor `evidence-sha-discipline-1210.md:107-117`)
— but for this wave that inequality is **expected, not measured per row**:
the READY objects needed to measure it are gone (25/25 NOT-IN-CLONE above).

## Findings

1. **The clone can verify the LANDED leg perfectly and the other two legs
   not at all, after the land.** 25/25 landed commits, join keys and squash
   shapes verified; evidence and READY legs 0/25 verifiable because their
   objects live only in hub notes (`.gitignore:7-8`) and in burst branches
   that no longer exist as refs or objects in this clone.
2. **Auditability is destroyed by the landing itself, predictably.** Branch
   deletion plus squash-landing removes exactly the objects a later
   evidence==LANDED / READY==LANDED audit needs. The 2026-12-10 wave's 21/21
   exists only because a checker sampled it on the hub while the objects
   were alive. Any audit written from the clone alone, days later, can only
   ever return NOT-IN-CLONE for those legs.
3. **The row-id join key is the one comparison that survives.** 25/25 wave
   subjects carry `row t_...`; it binds READY note, LANDED commit and
   evidence URL without needing any of the three SHAs to be equal. This
   confirms the predecessor's Rule 2 with wave data (25/25, vs 185/200
   lineage-wide at its scan).
4. **Two clocks, again.** Hub window 02:16:38-02:17:44Z vs git window
   02:11:44-02:14:28Z on 2026-12-11: 0 commits in the hub window, endpoint
   offsets +294 s/+196 s. A checker that pairs evidence timestamps to git
   commits by wall-clock proximity will mis-pair this wave; pair by row id.

## Ranked proof rules (first = do first; extends git10, does not redo it)

| Rank | Rule | Wave evidence |
|---|---|---|
| 1 | **Capture the three SHAs at land time, into a durable record, before the branch dies:** landed `landed_sha=`, tested `row_sha=`/READY sha12, and the evidence target kind+SHA, all row-id keyed. After deletion the capture is impossible (0/25 recoverable this wave). | Object census: 0/25 READY objects survive |
| 2 | **Run the evidence==LANDED check while the wave is live, and publish n/method/clock with it** (the cycle47 pattern of 2026-12-10, generalized): a hub checker asserting evidence resolves to `landed_sha`, sampled the same hour, states its span on the hub clock. | 21/21 reported 2026-12-10 (brief-stated); this wave 0/25 sampled |
| 3 | **Report MATCH / MISMATCH / NOT-IN-CLONE with denominators; never a bare rate.** `0/25 verifiable` and `0/25 match` are opposite claims and this wave produces only the first. | Rate table above, 2026-12-11 |
| 4 | **Cite by claim kind, always labeled** (`ready_sha=`, `landed_sha=`, `evidence->landed`) — predecessor Rule 1, unchanged; this wave adds that the label must be written at land time, not reconstructed. | Predecessor `:156`; squash shape 25/25 |
| 5 | **Join by row id, pair by row id, never by wall clock.** Hub and git clocks differ by +196 s to +294 s (endpoints) this wave; row-id pairing is exact (25/25). | Two-clock table above |

Winner: Rule 1. It is the only rule that keeps the other three legs
auditable at all; every later rule is commentary on a record that Rule 1
failed to capture.

### First builder step (follow-up row)

- **File:** extend the lander's landed record (the queue item already keeps
  `sha`/`landed_sha`/`main_sha` beside preserved `row_sha`/`branch_sha`,
  `landing_apply.py:32-34,260-263`) so the landed note itself carries
  `evidence->landed <full40> row=<t_...>` captured at land time, with a
  checker test asserting a landed commit's subject row id resolves to that
  record. Red: a wave landed with no evidence leg captured (this wave,
  measured 2026-12-11); green: the record exists per row before branch
  deletion. Check: `python3 -m pytest -q` plus the new test by name.

## Sources

Age classes per brief: tool/data within 60 days of 2026-12-11 (after
2026-10-12); methods within 2 years; proven standards any age, flagged and
not counted. Internal artifacts dated by their last commit on the lineage.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone git replay + object-store census, HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`, scanned 2026-12-11T04:58:40Z | 2026-12-11 | git log / cat-file --batch-all-objects / fsck (local) | tool, within 60d |
| 2 | `superleader/ready_note.py` — READY sha12 spelling | 2026-12-08 | superleader/ready_note.py:48-65 (local) | tool, within 60d |
| 3 | `superleader/land_gate.py` — READY prefix-match gate | 2026-12-09 | superleader/land_gate.py:84-85,139-143 (local) | tool, within 60d |
| 4 | `superleader/landing_apply.py` — landed_sha/row_sha recording | 2026-12-10 | superleader/landing_apply.py:13-14,29-34,260-263 (local) | tool, within 60d |
| 5 | `.gitignore` — `.superleader/` board data excluded from the repo | 2026-12-08 | .gitignore:7-8 (local) | tool, within 60d |
| 6 | git10 study: evidence SHA citation discipline (predecessor; three-SHA definitions, E1/E2 caveat) | 2026-12-10 | studies/evidence-sha-discipline-1210.md (local) | method, within 2y |
| 7 | git2 study: lander wave batching (two-clocks method, prior-wave offsets) | 2026-12-10 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 8 | git16 landed round-3 precedent: test-only READY-PATCH for a round-2 FILES FIX (commit `5e91b2c`) | 2026-12-10 | tests/test_files_ground_round2_1210.py (local) | method, within 2y |

In-threshold count (sources 1-8): 8 dated sources — tool sources 1-5 dated
2026-12-08 to 2026-12-11 and method sources 6-8 dated 2026-12-10.
No proven standard is counted. Cycle47's 21/21 (2026-12-10) is brief-stated hub evidence
via source 6 and is labeled as such wherever used; it is not a measurement of
this study.

CHECK (this row): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-sha-wave-audit-1210.md`
'''
# --- END studies/evidence-sha-wave-audit-1210.md (READY-PATCH) ---


def test_study_has_five_dated_sources():
    hits = [ln for ln in STUDY_TEXT.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(hits) >= 5


def test_study_has_study_note():
    for part in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert part in STUDY_TEXT


def test_study_has_ranked_recipe():
    assert "Winner: Rule 1" in STUDY_TEXT


def test_study_has_plain_path_files_section():
    assert "- studies/evidence-sha-wave-audit-1210.md" in STUDY_TEXT


def test_wave_table_covers_all_25_rows():
    row_ids = re.findall(r"\| \d+ \| git\d+ \| (t_[0-9a-f]+) \|", STUDY_TEXT)
    assert len(row_ids) == 25
    assert len(set(row_ids)) == 25
    endpoints = ("02:11:44Z", "02:14:28Z", "02:16:38-02:17:44Z")
    for token in endpoints:
        assert token in STUDY_TEXT
    landed = re.findall(r"\| \d+ \| git\d+ \| t_[0-9a-f]+ \| [0-9:]+Z \| ([0-9a-f]{40}) \|", STUDY_TEXT)
    assert len(landed) == 25
    assert len(set(landed)) == 25


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
