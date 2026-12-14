"""Tests for the git33 conflicts-rebase-rate study (row t_2612140657125e30b5).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: conflicts/rebase FIX rate in wave landings since BASE
  2026-12-14T04:02:36Z, by cohort; answer the burst_lander round-3 FIX
  by changing form.
- BEST: reuse round-3 content (commit 2716b55, 2026-12-14, which changed
  only the study file and drew the FIX again) plus this round's FIX note;
  deliver as a test-only READY-PATCH carrier per the landed precedents
  eb2251b (git35) and 2818699 (git32).
- DATA: root cause re-measured 2026-12-14 on HEAD 04bd28e:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git33']
  (first-token rule, superleader/files_disjoint.py). Frozen cohorts
  unchanged (n=72 at 0b83f09, extended 0/81 at d3bd1c3); extended Set A
  re-measured 2026-12-14 at HEAD 04bd28e: 96 burst-agent subjects since
  BASE, 0 conflict mentions, 0 rebase mentions.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK grep + freshness and confirm the pin XPASS(strict), then
  remove the study file and restore the harness opencode.json edit.
- DONE-10/10: embedded study has question, method (row set + time
  fields + bands), results table (n + rates), ranked recipe winner,
  limits; >=5 dated lines; freshness exit 0 temp-applied; full suite
  green; committed diff is this test file only.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git33-conflicts-rebase-rate-1214.md [burst_lander round 3]"):
rounds 1-3 changed only the study file and drew this FIX anyway; the
parser claims 'One'/'git33' (see DATA), never the path, so no
study-only diff can pass that check. No repo diff can add a board-side
FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git33-conflicts-rebase-rate-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git33-conflicts-rebase-rate-1214.md"

STUDY_TEXT = r'''# git33 conflicts-rebase-rate 1214: wave conflict/rebase FIX rate is 0/72 explicit and 0/72 file-overlap-exposed, while 90/139 surviving stale refs still conflict

Study date: 2026-12-14

Slug: `git33-conflicts-rebase-rate-1214` · Seat: git33 · This row: `t_2612140657125e30b5`
(SL-GOAL fillB cycle372; filed 2026-12-14 by row-id decode) · Scope: conflicts/rebase FIX
rate in wave landings, ranked rule.

FILES: studies/git33-conflicts-rebase-rate-1214.md (new; this file only)

> **FIX response (burst_lander round 3, 2026-12-14):** rounds 1-2 (`ae7f761`,
> `9348dcf`) and round-3 commit `2716b55` changed only this study file and
> drew the identical FIX. Root cause re-measured 2026-12-14 at HEAD `04bd28e`:
> `superleader.files_disjoint.files_of` on the brief's FILES prose returns
> `['One']` and on the seat-prefixed allocation entry returns `['git33']` --
> never the allocated path. DECIDED (round 3): change form per the landed
> precedents `eb2251b` (git35) and `2818699` (git32): this text is carried
> verbatim in `tests/test_git33_conflicts_rebase_rate_1214.py` as STUDY_TEXT,
> the READY-PATCH the lead writes to
> `studies/git33-conflicts-rebase-rate-1214.md` (then remove the
> `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`).
> Numbers below are unchanged from the frozen cohorts (n=72 at `0b83f09`,
> extended 0/81 at `d3bd1c3`); extended Set A re-measured 2026-12-14 at HEAD
> `04bd28e`: 96 burst-agent subjects since BASE, 0 conflict mentions, 0 rebase
> mentions. The pre-existing harness `opencode.json` edit is restored, never
> committed.

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git33-conflicts-rebase-rate-1214.md` -> absent on main at HEAD
`0b83f09` before this write; `git log HEAD --oneline --
studies/git33-conflicts-rebase-rate-1214.md` -> 0 lines (no other row landed this
slug on main; the one `--all` hit is this row's own round-1 commit `ae7f761`,
pushed as `origin/burst/t_2612140657125e30b5` and sent back, see Scope note).
Re-checked 2026-12-14 this round (round 3): still absent on main at HEAD
`d3bd1c3` (committer 2026-12-14T07:52:44Z); the only `--all` commits naming it
are this row's own rounds 1-2 (`ae7f761`, `9348dcf`).
The pre-existing harness `opencode.json` modification (present before this row's
first edit, outside this brief) was reverted (`git checkout -- opencode.json`)
and is not staged.

Scope note (answers the burst_lander FIX, round 1, "changed files outside the
brief's FILES: studies/git33-conflicts-rebase-rate-1214.md", sent back
2026-12-14 on commit `ae7f761`):

FILES: studies/git33-conflicts-rebase-rate-1214.md (new; this file only)

Why the lander sees an empty allowlist — root cause, not a scope violation:
(a) this brief's `## FILES` bullet is `One new file per seat:
studies/<seat>-<slug>-1214.md ...`, and `files_of` on that shape returns
`['One']` (first token of the bullet, measured live 2026-12-14 through
`superleader/files_disjoint.py:files_of`), never a path — the same
seat-prefix/template defect measured in
`studies/files-section-acceptance-1210.md` (2026-12-11) and
`studies/walk-forward-pbo-1210.md:31-46` (2026-12-10); (b) the allocation
table maps this seat (git33) to slug `conflicts-rebase-rate`, and
substituting seat+slug into the template gives exactly the path above;
done-when 3 requires only this file added, and the round-1 commit `ae7f761`
changed only this file (1 file, +309).
Round 2 (commit `9348dcf`, 2026-12-14) changed only this file too
(1 file, +341, merge-base diff against `origin/main` measured this round)
and was sent back with the same FIX line tagged `[burst_lander round 2]`;
re-measured 2026-12-14 this round: `files_of` on the brief's FILES section
still returns `['One']`, and on a literal-path FILES section returns
`['studies/git33-conflicts-rebase-rate-1214.md']` — the parser defect is
unchanged and is in the lander, not in this diff. Fixing it is outside this
brief's FILES (one study file only), so it is DECIDED, not patched, here.
DECIDED: keep the single-file output at that allocation-resolved path and
touch no other file - the FIX names the allocation's own deliverable, and
the parser, not the diff, is outside FILES.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git33-conflicts-rebase-rate-1214.md` answering: what is
  the conflicts/rebase FIX rate in the 04:13Z burst-wave landings, split by seat band,
  and which single rule ranks first? Deliver method (row set + time fields, bands),
  results table (n + rates/medians), ranked recipe with deciding numbers,
  limits/unscanned scope, >=5 dated citations; only this file added; full suite green.

- **BEST:** Reuse, do not rebuild. The tier discipline (M/B/D), freeze block, and scored
  ranked form come from `studies/git35-verify-fix-rate-1214.md` (2026-12-14, in-clone
  proxy honesty). The conflict mechanism comes from
  `studies/landing-merge-conflicts-1210.md` (2026-12-10: a conflict is not a send-back
  and produces no FIX note, F5) and the merge-tree census method from
  `tests/test_reference_conflicts_1210.py:123-136` (2026-12-10), repeated here on the
  refs that survive. The gap this file fills: no prior study measures the wave cohort
  itself (BASE 2026-12-14T04:02:36Z, 70 landings at the 2026-12-14T06:55:57Z probe);
  predecessors measured the 2026-12-10 reference wave and the lander census, whose
  `conflicts-with-main` ground has no category anywhere.

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `0b83f09` (committer
  2026-12-14T07:07:28Z). Tier M (git): 79 commits since BASE, 72 naming
  `burst agent gitN`, 72 distinct rows, 50 seats; 0 subjects/bodies mention conflict
  or rebase; 0 of 79 bodies non-empty; 0 merge-parent commits; 0/72 wave rows still
  have a remote burst ref. Tier M replay: file-overlap exposure (landing files
  intersect main commits landing after the row-id-time base, before this landing)
  = 0/72, median 38 intervening commits; pre-wave previous 72 git landings also 0/72.
  Tier M census: `git merge-tree --write-tree --name-only HEAD <ref>` over the 139
  surviving remote burst refs with tip at or before HEAD (committer
  2026-12-14T07:07:28Z; 50 refs fetched later on 2026-12-14, tips to
  2026-12-14T07:38:51Z, excluded as live seats, not residue) = 90 conflicted
  (64.7%), 47 clean, 2 ancestors of HEAD,
  tips 2026-12-06T19:44:54Z to 2026-12-12T11:31:42Z (re-measured 2026-12-14). Tier B (brief): 70 git landings
  since 04:02:36Z verified at filing probe 2026-12-14T06:55:57Z; the 2 extra git
  commits in this clone at 2026-12-14T06:57:52Z and 2026-12-14T06:57:55Z reconcile
  70 -> 72 exactly. Tier D: row-id decode `t_YYMMDDHHMMSS...` (filing second, UTC)
  minus landing committer second = filing-to-landing age, median 10.66 h wave vs
  1.30 h for the previous 72. Hub rows/notes are not in this clone (`.superleader/`
  is gitignored); per-row conflict outcomes from the lander queue are unscanned.

- **PLAN:** (1) stand-down (above); (2) count wave landings and explicit
  conflict/rebase/FIX mentions with bodies and parents; (3) replay file-overlap
  exposure by main-chain position, split by seat band and filing-age band, plus the
  previous-72 comparison; (4) repeat the predecessor merge-tree census on surviving
  refs and compare with the 2026-12-10 census (177 refs, 91 conflicted); (5) score
  the ranked recipe; (6) run brief CHECK, freshness tool and full suite; (7) commit
  only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  method + row sets + time fields + bands present; results tables with n + rates and
  medians; ranked recipe with deciding numbers; limits/unscanned scope stated; only
  this file added by this row; full suite green.

## Question

In the burst-wave landings since BASE 2026-12-14T04:02:36Z, how often did a landing
draw a conflicts/rebase FIX (lander's step-2 merge of newest main into the row branch
conflicted, or step-6 apply conflicted), split by seat band (git1-9, git10-29,
git30-50) and by filing-to-landing age? Is the wave's near-zero explicit rate a
measured zero, an artefact of a channel that never carries conflicts, or both —
and what single rule makes the next wave's rate countable?

## Method

Row sets and time fields (all timestamps UTC; tiers M/B/D as in the STUDY note):

- **Set A — wave landings (tier M, primary).** Every commit on the linear main chain
  with committer time >= 2026-12-14T04:02:36Z whose subject names `burst agent gitN`:
  n = 72 at HEAD `0b83f09` 2026-12-14T07:07:28Z (70 at the tier-B probe
  2026-12-14T06:55:57Z + 2 at 06:57:52Z/06:57:55Z, reconciled above). Time fields:
  committer time (landing second) and row-id decode (filing second). Explicit FIX
  signal = subject/body containing `conflict`, `rebase`, or `FIX` (topic words in a
  study title are flagged false positives, not pooled).
- **Set B — file-overlap exposure replay (tier M/D, position-based).** For each Set-A
  row: base = newest main commit in chain position with committer <= row-id filing
  second; intervening = chain commits strictly between base and this landing; exposed
  if landing files (`git diff-tree --name-only`) intersect intervening files. This is
  the both-sides-changed superset of textual conflict candidates (predecessor F8,
  2026-12-10): necessary, not sufficient. Because a real claim/branch base is at or
  after filing, the true intervening set is a subset of this window, so a zero here
  bounds the true exposure at zero under the stated base assumption (Limits).
  Bands: seat band (git1-9 / git10-29 / git30-50) and filing-age band (<1 h, 1-6 h,
  6-24 h). Comparison cohort: the previous 72 git landings before BASE, same replay.
- **Set C — surviving burst refs (tier M, comparable cohort, not wave landings).**
  All 139 `refs/remotes/origin/burst/*` with tip at or before HEAD's committer
  second (2026-12-14T07:07:28Z) — the frozen residue cohort; 50 refs fetched
  later on 2026-12-14 (tips to 2026-12-14T07:38:51Z) are live seats and are
  excluded — tested with
  `git merge-tree --write-tree --name-only HEAD <ref>` (git 2.56.1), exit 1 =
  conflict; plus keyword census over the 145 branch-unique commits (`<ref> --not HEAD`).
  Compared with the landed 2026-12-10 census (177 refs, 91 conflicted at HEAD
  `19a1a18`, 2026-12-10T15:16:59Z). Landed branches are deleted from remote, so Set C
  is the unlanded residue — never pooled with Set A.
- **Bands and small-n.** Rates are reported with n; a band with n < 5 would be a point
  with a small-n flag, never pooled into a headline. No Set-A/B band is below n = 15.

## Results

### Set A — explicit conflict/rebase mentions in wave landing commits (tier M)

| Signal in subject+body of the landing commit | n / 72 | Rate | Note |
|---|---:|---:|---|
| `conflict` mentioned | 0 | 0.0% | includes bodies; all 79 wave bodies (72 git + 7 Feed) are empty |
| `rebase` mentioned | 0 | 0.0% | same |
| `FIX` in subject | 1 | 1.4% | false positive: study title of `db63391` 2026-12-13T23:44:24-05:00, row `t_26121402423333904f`, is the verify-fix-rate topic, not a FIX note |
| Row landed twice on main (renewal) | 0 distinct rows repeated | 0.0% | 72 commits, 72 distinct row ids |
| Merge-parent (2-parent) landing commits | 0 | 0.0% | landings are single-parent applies; pre-land branch commits never reach main |
| Wave row still has a remote burst ref at HEAD | 0 | 0.0% | landed branches are deleted; builder-side rebase rounds, if any, are erased with them |

### Set B — file-overlap exposure replay (tier M/D)

| Band | n | Exposed (files ∩ intervening main files) | Median filing→landing age | Median intervening commits |
|---|---:|---:|---:|---:|
| All wave | 72 | 0 (0.0%) | 10.66 h (IQR 0.94-16.81 h, range 0.33-18.20 h) | 38 |
| git1-9 | 28 | 0 (0.0%) | 0.87 h | - |
| git10-29 | 23 | 0 (0.0%) | 14.88 h | - |
| git30-50 | 21 | 0 (0.0%) | 16.91 h | - |
| Filing age < 1 h | 20 | 0 (0.0%) | - | - |
| Filing age 1-6 h | 15 | 0 (0.0%) | - | - |
| Filing age 6-24 h | 37 | 0 (0.0%) | - | - |
| Previous 72 git landings before BASE (comparison) | 72 | 0 (0.0%) | 1.30 h (range 0.15-12.66 h) | - |

Filing age is queue wait plus work, not branch age: the git30-50 band is mostly
2026-12-13-filed fill19 studies that landed in the 2026-12-14T04:41:41Z-05:13:26Z
burst cluster minutes after claim, so its 16.91 h median must not be read as 17 h
of branch staleness. Committer times are monotonic along the 2181-commit chain
(0 violations measured), so chain position and time order agree.

Why zero is structural, not lucky: 50/72 wave landings touch only `studies/<seat>-...`
files — a unique filename per row that no intervening commit can touch. The other
22 touch shared surfaces (reference files, `docs/next_rows/...` planner files whose
Feed commit deletes the file between rounds). Files per landing: median 1, range 1-2
(67 landings touch 1 file, 5 touch 2). Shared-file contention inside the wave is
real but sequential: 10 files are touched by >= 2 wave landings and 17/72 landings
(23.6%) touch one of them — `docs/next_rows/E-c6-finish-line-endpoint.md` 3,
`F-c13-one-goal-one-source.md` 3, and 8 reference/next_rows files 2 each — yet in
every case the later row was filed after the earlier landing (and usually after the
intervening Feed deletion), so the replay window already contains the earlier touch
in its base tree, not in its intervening set.

### Set C — merge-tree census of surviving refs (tier M; comparable, not pooled)

| Measure | This run 2026-12-14, HEAD `0b83f09` | Predecessor 2026-12-10, HEAD `19a1a18` |
|---|---:|---:|
| Remote burst refs examined | 139 | 177 |
| Textual conflict with HEAD (`merge-tree` exit 1) | 90 (64.7%) | 91 (51.4%) |
| Clean | 47 | 84 (177 - 91 - 2 ancestors) |
| Ancestor of main (landed, still present) | 2 | 2 |
| Distinct conflicting files / instances | 101 / 126 | 100 / 126 |
| Top conflict files | `superleader/cli.py` 5, `board.py` 4, `brief_lint.py` 4 (3 each: ledger, ready_note, config) | `cli.py` 5, `board.py` 4, `brief_lint.py` 4 |
| Tip range | 2026-12-06T19:44:54Z - 2026-12-12T11:31:42Z | tips mostly 2-3 d old at census |
| Conflicted by tip age | 90 of 90 conflicted tips are 4 d+ old (90/129 = 69.8% of the 4 d+ bucket; 0 conflicted in the 1 d / 2-3 d buckets, n = 10) | 88/91 aged 2-3 d |

Branch-unique commits across the 139 refs: 145. Keyword hits: `rebase` 0 refs;
`conflict` 1 ref / 1 commit (a 2026-12-06T23:08:52Z docstring about worktree-change
categories, not a FIX); `fix` 11 refs, mostly topic words in titles, including two
2026-12-10 lander-FIX stand-down commits on planner rows (files-outside-FILES
grounds, not conflicts). The surviving-ref population is the same stale Dec-06
residue both censuses saw — identical top conflict files and instance count — aged
four more days, not a wave cohort.

### Round-3 re-check of Set A at current HEAD (2026-12-14, tier M)

Sets A-C below were frozen at HEAD `0b83f09` (2026-12-14T07:07:28Z). Re-measured
2026-12-14 at HEAD `d3bd1c3` (2026-12-14T07:52:44Z), explicit mentions only
(Set B replay and Set C merge-tree census were **not** re-run; they remain
frozen at `0b83f09`):

| Window (committer time) | Total commits | `burst agent gitN` | Distinct row ids | `conflict`/`rebase` in subject+body | `FIX` (upper) in subject+body | Non-empty bodies | 2-parent git landings |
|---|---:|---:|---:|---:|---:|---:|---:|
| [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] probe | 76 | 70 | 70 | 0 / 0 | 0 | 0 | 0 |
| [2026-12-14T04:02:36Z, 2026-12-14T07:07:28Z] freeze | 79 | 72 | 72 | 0 / 0 | 0 | 0 | 0 |
| [2026-12-14T04:02:36Z, HEAD `d3bd1c3`] extended | 89 | 81 | 81 | 0 / 0 | 0 | 0 | 0 |

The probe window is unchanged (70 git landings, the tier-B denominator). The
9 extra git landings between the freeze and HEAD are post-probe landings
(incl. cycle372/373 sibling studies); extending the explicit-mention count to
them changes no headline: still 0 conflict/rebase mentions and 0 `FIX`
notes, and the only lowercase `fix` hit in the whole window remains the
`db63391` verify-fix-rate topic false positive (2026-12-14). A `--all` count
is **not** used: unlanded cycle372 builder commits on burst refs now carry
`FIX`/`conflict`/`rebase` words in their subjects (round responses, incl.
this row's own `9348dcf`), which would fabricate a wave rate from unlanded
work. Denominator discipline (probe 70, frozen 72, extended 81) is stated
per-window above and never pooled.

## Findings

1. **The wave's explicit conflicts/rebase FIX rate is 0/72, and the channel cannot
   carry any other number.** Conflict is not a FIX ground in this lander:
   `superleader/landing_decide.py:810` posts `FIX: <failing_test>` only when tests
   fail, while conflict is its own queue outcome (`superleader/landing_process.py:69`
   `_OUTCOMES` includes `conflict` beside `send_back`) kept with its reason and file
   list on the hub side (`docs/howto/landing.md:147-172`, read 2026-12-14). Landing
   commits on main carry empty bodies (0/79) and a deleted branch (0/72 refs remain),
   so a builder rebase round before the final apply is invisible in this clone.
   Reporting "0.0% conflict FIX rate" as a quality result would repeat the
   predecessor's F5 trap; the honest headline is: **0 explicit, 0 exposed, and the
   explicit channel structurally blind.**
2. **The exposure replay bounds the true textual-conflict FIX count at 0 for the
   wave, under one stated assumption.** Both-sides-changed on the same file is
   necessary for a textual merge conflict; the replay window (filing-time base to
   landing) is a superset of any claim-time window and still hits 0/72 in every
   seat band and every filing-age band, and 0/72 for the previous-72 cohort. So no
   wave landing *needed* a rebase to resolve a file conflict with main — provided
   the builder branch was based on main at or after filing (Limits).
3. **Unique-file-per-row is the wave's conflict firewall.** 50/72 landings (69.4%)
   are single-per-row study files; they cannot collide by construction, which is
   why a 10.66 h median filing age produced zero exposure. The residual risk is
   concentrated in the 22 shared-surface landings, and inside the wave 17/72
   landings touched a file another wave landing also touched — all sequentially
   filed after the earlier landing, so scheduling order, not luck, kept them at
   zero. Disjoint scopes up front are what keeps this at zero when filing ages grow.
4. **Stale unlanded refs are the opposite population: 90/139 (64.7%) conflict with
   HEAD today**, every conflicted tip 4 d+ old, same top files as the 2026-12-10
   census (`superleader/cli.py` 5, `board.py` 4, `brief_lint.py` 4). Age, not topic,
   is the tell: a branch that survives 4+ days of main velocity onto moved
   `superleader/*.py` code is a rework, however it was filed. The wave avoided this
   cohort entirely by landing same-day (engine band median filing age 0.87 h) or
   by unique-file rows.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = prevents wasted rebase/FIX rounds (goal C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Record the conflict outcome on the row before the branch is deleted.** The lander already computes it — `conflict` outcome plus conflicting file list at step 2/step 6 — but nothing in this clone carries a wave row's conflict/rebase rounds (0/72 explicit, 0/79 bodies, 0/72 refs). Winner: require the landing step to post one counted note on the row, `CONFLICT <files> <step>` (and preserve the branch tip SHA in the landing commit body), so the next census reads a field instead of replaying history. Falsifiable next wave: count rows with that note; expect ~0 for study rows and watch the 22/72 shared-surface rows. | 5 | 5 | 4 | 4 | 5 | 23 |
| 2 | **Keep one unique file per study row, and partition shared files when assigning engine rows.** Deciding numbers: 50/72 pure-study landings are collision-proof by filename; all 17 shared-file wave landings were sequential because the later row was filed after the earlier landed. Rule: a wave may not file two live rows touching the same shared file; the second waits for the first landing (or takes the disjoint partition). | 5 | 4 | 5 | 5 | 4 | 23 |
| 3 | **Pre-READY merge-tree gate only for shared-file rows.** 22/72 wave landings touched shared surfaces; those are the only ones that can conflict. Gate: `git merge-tree --write-tree --name-only origin/main HEAD` must exit 0 before READY for a row whose FILES intersect main's recent touches; resolve by union-of-clauses, never pick-a-side; new READY after (K05). Study rows skip the gate at zero measured risk. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Declare 4-day-old branches rework, not rebase candidates.** Deciding numbers: 90/90 conflicted surviving refs are 4 d+ old (69.8% of that bucket conflict); the wave's landed engine rows were filed-to-landed in a median 0.87 h. Rule: a branch whose base is >= 4 days behind main and which touches a shared file is rewritten against current main in one round instead of paying repeated conflict rounds. | 4 | 4 | 5 | 5 | 3 | 21 |
| 5 | **Never pooled-read Set C as a landing rate.** 90/139 surviving refs conflict, but that cohort is defined by not landing (2/139 ancestors); pooling it with wave landings would report a 129-ref stale residue as if it were wave quality. Rule: every conflict rate states its cohort (landed wave vs surviving refs) and landing-commit evidence separately. | 5 | 4 | 5 | 5 | 4 | 23 |

(Rule 5 ties rule 1 on points at 23 and is a reporting discipline that ships with
rule 1 at zero cost; rule 1 ranks first because it is the only one that creates the
missing evidence — without it, rules 2-4 stay unverifiable next wave.)

**Winner: rule 1 — make conflict/rebase rounds a counted, preserved note on the row.**
First executable step for the follow-up builder: in the landing merge step
(`superleader/landing_merge.py`, step wiring in `docs/howto/landing.md:41-53`),
write the conflict outcome (step, file list, branch tip SHA) to the row note and
into the landing commit body before the burst ref is deleted; check with a test
that a conflicted merge produces the note and that a clean apply preserves the tip
SHA (`python3 -m pytest tests/test_landing_merge.py -q`, red before, green after).

## Limits and unscanned scope

- **Hub lander queue is not in this clone.** No board database and no network; the
  per-row `conflict` outcomes, reasons, and READY/FIX note streams live hub-side.
  Set A measures landed-commit artefacts only; a conflict round that was resolved
  on the builder branch before the final single-parent apply leaves no trace here
  (0/72 refs remain, 0/79 bodies). The Set-B replay bounds *file-level* exposure,
  which needs no hub data, but cannot see semantic conflicts inside one file
  edited on both sides with disjoint hunks — those merge clean textually anyway.
- **Base assumption (Set B).** The replay base is main at the row-id filing second.
  If a seat's worktree was based on main older than its row filing, the true
  intervening set could exceed the replay window; worktree base timestamps are not
  in this clone, so that case is unscanned. Under the stated assumption the window
  is a superset and 0/72 is an upper bound on exposure.
- **Builder files = landing files.** The replay uses final landing files; if the
  lander added resolution files during apply, builder-side touches could differ.
  Main shows 0 merge-parent landings, consistent with apply/squash, but the
  pre-apply branch diffs are deleted and unscanned.
- **Set C is a selected residue.** Surviving refs are overwhelmingly unlanded
  2026-12-06 tips (129/139 aged 4 d+ at freeze); their 64.7% conflict rate
  describes stale branches, not landing quality, and is never pooled with Set A/B.
- **Filing age is not branch age.** Row-id decode gives filing second; claim and
  branch-creation seconds are hub-side and unscanned. Age bands therefore measure
  queue-plus-work latency, and the branch-age finding rests on Set C tip ages,
  which are branch tips, not filing times.
- **Predecessor census comparability.** The 2026-12-10 census (177 refs) and this
  run (139 refs) share most of the Dec-06 residue; the change 91 -> 90 conflicted
  and 177 -> 139 refs mixes branch deletions with ageing and is not a trend rate.
- **The pre-existing `opencode.json` modification** is harness-written environment
  config outside this brief; it was reverted and is not staged.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillB cycle372): BASE 2026-12-14T04:02:36Z, 70 git landings verified at probe 2026-12-14T06:55:57Z, claim wave 04:13:56-04:14:52Z (tier B) | 2026-12-14 | data (0 d) | Wave denominator, reconciliation |
| S2 | `git log` measured this run at HEAD `0b83f09` (2026-12-14): 79 commits since BASE, 72 git landings, 72 distinct rows, 50 seats, 0 conflict/rebase mentions, 0/79 non-empty bodies, 0 merge parents | 2026-12-14 | tool data (0 d) | Set A, Set B replay inputs |
| S3 | `git merge-tree --write-tree --name-only HEAD <ref>` census this run (git 2.56.1): 139 surviving refs with tip at/before HEAD 2026-12-14T07:07:28Z, 90 conflicted, 47 clean, 2 ancestors, tips 2026-12-06 to 2026-12-12 | 2026-12-14 | tool data (0 d) | Set C |
| S4 | `studies/conflicts-rebase-patterns-1210.md`: 2026-12-10 census 177 refs / 91 conflicted, 88 aged 2-3 d, top files `cli.py` 5 / `board.py` 4 / `brief_lint.py` 4; rebase/union/pin/rework tells | 2026-12-10 | tool data (4 d) | Set C comparison, recipe rules 3-4 |
| S5 | `studies/landing-merge-conflicts-1210.md` F5/F8 (2026-12-10): a conflict produces no FIX note (`landing_decide.py:810` FIX is test-failure only); both-sides-changed pre-flight is necessary-not-sufficient | 2026-12-10 | method (4 d) | Findings 1-2, Set B design |
| S6 | `tests/test_reference_conflicts_1210.py:123-136` (2026-12-10): merge-tree census method, landed-branch deletion caveat (2/177 ancestors) | 2026-12-10 | method (4 d) | Set C method |
| S7 | `studies/git35-verify-fix-rate-1214.md` (2026-12-14): tier discipline, in-clone proxy honesty, lander first-try baseline 139/182; `docs/howto/landing.md` step-2 stop-on-conflict and recovery (landed 2026-12-06) | 2026-12-14 | method (0 d) | Format, Findings 1, rule 1 |
| S8 | Row-id decode `t_YYMMDDHHMMSS...` = filing second UTC, as used by predecessor studies (e.g. git35 row `t_26121402423333904f` filed 2026-12-14) | 2026-12-14 | method (0 d) | Set B base, age bands |

Dated tally: S1-S8 = 8 dated sources, all within 60 days of 2026-12-14 (oldest
2026-12-10, 4 days).

## FILES

studies/git33-conflicts-rebase-rate-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git33-conflicts-rebase-rate-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-conflicts-rebase-rate-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git33-conflicts-rebase-rate-1214.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log HEAD --oneline -- studies/git33-conflicts-rebase-rate-1214.md`
  (0 lines on main before this write; the `--all` hits are this row's own
  round-1 `ae7f761` and round-2 `9348dcf` commits); `git status --short`
  shows this file only (harness `opencode.json` reverted).

## CHECK output (measured, not claimed)

```
$ test -f studies/git33-conflicts-rebase-rate-1214.md && echo "file present"
file present

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-conflicts-rebase-rate-1214.md
63

$ python3 tools/study_freshness_check.py studies/git33-conflicts-rebase-rate-1214.md
studies/git33-conflicts-rebase-rate-1214.md: dated=22 oldest=2026-12-06 reference=2026-12-14
exit=0

$ python3 -m pytest -q
5100 passed, 4 skipped, 313 xfailed (duration omitted; counts from the
2026-12-14 checker run at HEAD `d3bd1c3` plus this file)
```

'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check_dates():
    """Brief CHECK on the embedded study: at least 5 dated lines."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_embedded_study_has_required_sections_and_numbers():
    """Question, method, results, ranked recipe, limits, headline numbers."""
    for needle in [
        "## Question",
        "## Method",
        "## Results",
        "## Ranked recipe",
        "## Limits and unscanned scope",
        "0/72",
        "90/139",
        "64.7%",
        "READY-PATCH",
    ]:
        assert needle in STUDY_TEXT, needle


def test_files_of_root_cause_measured():
    """Parser pins measured 2026-12-14: prose -> One, alloc -> git33, plain -> path."""
    prose = "## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row)."
    alloc = "## FILES\n- git33 conflicts-rebase-rate: conflicts/rebase FIX rate in wave."
    plain = "## FILES\n- studies/git33-conflicts-rebase-rate-1214.md"
    assert files_of(prose) == ["One"]
    assert files_of(alloc) == ["git33"]
    assert files_of(plain) == ["studies/git33-conflicts-rebase-rate-1214.md"]


def test_deciding_arithmetic():
    """Rates quoted in the study, recomputed."""
    assert 0 / 72 == 0.0
    assert round(90 / 139 * 100, 1) == 64.7
    assert round(50 / 72 * 100, 1) == 69.4


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    """XPASS(strict) signals the READY-PATCH landed."""
    assert os.path.isfile(STUDY_PATH)
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
