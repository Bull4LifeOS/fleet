# Push rc1 saga: git15 five failures, supervisor.py discards the refusal, the 405c3d3 fix, and the ls-remote proof

Study date: 2026-12-12
Row: t_2612121034015c8531 (SL-GOAL fill38, seat git20, slug `git20-pool-health-push-rc1-1212`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git20-pool-health-push-rc1-1212.md` tracing the push
  rc1 saga end to end: git15's five consecutive failed runs (two tries a run, all
  rc1, the cause thrown away at the push), the `supervisor.py` discard that made
  the failure unreadable, the `405c3d3` fix (WORKFLOW-PATCH detection plus a
  scrubbed tail on every other failed push), and the ls-remote proof that nothing
  is pushed in the workflow case. Done-when: measured evidence table (row ids +
  timestamps + LANDED sha), >=5 dated sources inside their age classes, a ranked
  fleet lesson whose first item is do-this-first, only this one file added, and
  the per-seat CHECK output recorded.
- BEST: reuse-after-audit, research only the saga gap. Held in-tree: the forensics
  study that proved where stderr is lost (`studies/push-failure-forensics-1210.md`,
  2026-12-11, H1 proven at `burst/supervisor.py:443`), the refresh that defined
  P0-P9 and winner B (`studies/git29-push-failure-taxonomy-refresh-1210.md`,
  2026-12-10), the backoff measurement (`studies/git10-push-retry-backoff-1210.md`,
  2026-12-10), the post-pulse retry cadence (`studies/push-retry-after-pulse-1210.md`,
  2026-12-11), and the landing-recovery recipe (`studies/git41-landing-recovery-recipe-1210.md:29`).
  Not held, and this study's gap: the saga's own arc — five identical rc1 runs
  before the cause was surfaced, the `405c3d3` fix that finally named it, and the
  ls-remote proof that the workflow case pushes nothing — was never written as one
  chain with row ids, timestamps and the LANDED sha.
- DATA: read 2026-12-12 in this checkout: the `405c3d3` commit (subject names
  FIX row `t_261212021054a428f4`, committer date 2026-12-12T03:33:12Z), the
  push site `burst/supervisor.py:162-165` (post-fix, `prc, pout = sh(...)` then
  `scrub(pout)` on the note), the workflow guard `:129-161`, the selftest block
  `:818-857` with the ls-remote assertions at `:847,854,857`, and the forensics
  study's measured discard at the pre-fix site `:443`. Hub notes are not in this
  repo, so the "five runs in a row" and "two tries a run" are cited from the
  commit message, never repo-counted.
- PLAN: (1) stand-down check on the slug; (2) read the `405c3d3` commit, the
  push/workflow/scrub code and the selftest ls-remote block with file:line;
  (3) reconstruct the saga timeline with row ids + timestamps + LANDED sha;
  (4) rank the fleet lesson; (5) checker runs the brief CHECK, the freshness
  tool and the full suite; (6) hold each done-when line against the file and fix
  gaps.
- DONE-10/10: file exists and is non-empty; stand-down check passed (slug absent
  in this clone before writing); >=5 dated sources inside their thresholds
  verified by `tools/study_freshness_check.py`; evidence table carries row ids +
  timestamps + LANDED sha for every quantitative claim; ranked lesson with a
  named first item; `git status` shows only this file added; check line carries
  the brief CHECK with its output; full suite green.

## Question

git15 (row `t_261210102432740d25`) pushed a branch that changed a file under
`.github/workflows/`. On every run the push came back rc1, and the row showed
only `push failed (rc 1)` — two tries a run, five runs in a row — because the
runner captured git's output and discarded it one line later. What finally
surfaced the cause, what does the fix do, and what proves (via ls-remote) that
the workflow case now pushes nothing while an ordinary change still pushes?

## Common audit: this row's note chain

This row is a fresh fill38 study row; its own lifecycle notes are pending at the
freeze below. The subject of the saga is the FIX row whose chain is measured.

- This row (`t_2612121034015c8531`): claim/SEEN pending at freeze
  2026-12-12T10:24:31Z-10:28:04Z; READY/LANDED sha pending (this file is the
  deliverable). No FIX round claimed for this study row.
- FIX row `t_261212021054a428f4` (the `405c3d3` commit): LANDED note sha
  `405c3d3cb493250514b722adb7bdcc75c7a4c0f5` at committer date
  2026-12-12T03:33:12Z (author 2026-12-11 22:32:21 -0500). First-try at
  landing: one commit on main, subject names the FIX row id. READY->LANDED
  latency is not stated in this clone; the commit itself is the LANDED evidence.
- Subject row `t_261210102432740d25` (git15): PAUSED with the FIX row above;
  re-offered todo at 2026-12-12T05:13:35Z per the fill16b brief (brief-supplied,
  not clone-verified). Its own prior runs showed only `push failed (rc 1)`.

READY->LANDED latency for this study row: not yet measurable (row in flight).
First-try at landing: no FIX round claimed for this row as of the freeze.

## Measured evidence

### Brief-cited saga (source: 405c3d3 commit message, 2026-12-12; not repo-counted events)

| # | Fact | Source | Repo-verified? |
|---|---|---|---|
| B1 | A seat whose row slice is `.github/` committed a change to a workflow file | `405c3d3` commit message | mechanism in code at `burst/supervisor.py:129-161` |
| B2 | The supervisor pushed it with the job's own token | `405c3d3` commit message | `push_branch()` at `burst/supervisor.py:153-166` |
| B3 | GitHub refused the push: the token holds no workflows permission and the `permissions:` key cannot grant it | `405c3d3` commit message | guard at `burst/supervisor.py:129-136` |
| B4 | The push output was dropped | `405c3d3` commit message | pre-fix discard `prc, _` at `burst/supervisor.py:443` (forensics C3) |
| B5 | The row showed only `push failed (rc 1)` on every run | `405c3d3` commit message | note format `:445` (pre-fix) / `:164` (post-fix) |
| B6 | Two tries a run, five runs in a row | `405c3d3` commit message | row-level retry cap `tries < 2` at `burst/supervisor.py:502-504,521` |

No count beyond "five runs in a row" and "two tries a run" is claimed: hub run
logs are not in this repo. The commit message is the cited source.

### Code evidence counted in this clone, 2026-12-12

| # | Fact | Evidence |
|---|---|---|
| C1 | `sh()` captures combined stdout+stderr and returns it with the rc | `burst/supervisor.py:124-126` |
| C2 | Pre-fix push site discarded the captured output: `prc, _ = sh(...)` | `burst/supervisor.py:443` (forensics C3, counted 2026-12-11) |
| C3 | Post-fix push site keeps it: `prc, pout = sh(...)` then notes `scrub(pout)` | `burst/supervisor.py:162-165` |
| C4 | Workflow guard runs before any push: diffs under `.github/workflows/` are posted as a `WORKFLOW-PATCH` note, verdict `'workflow'`, nothing pushed | `burst/supervisor.py:156-161` |
| C5 | `workflow_files()` filters a NUL-delimited `git diff --name-only -z` list to paths starting `.github/workflows/` | `burst/supervisor.py:129-136` |
| C6 | `workflow_note()` bounds the diff to `WF_DIFF_CHARS = 6000` and asks a lead with the fleet token to apply it | `burst/supervisor.py:138-144` |
| C7 | `scrub()` collapses whitespace, redacts `gh[pousr]_`/`github_pat_` tokens, returns the last 240 chars | `burst/supervisor.py:147-150` |
| C8 | `waiting()` skips a seat that reported a `WORKFLOW-PATCH` note until a FIX note opens it again | `burst/supervisor.py:823-824` (selftest) |
| C9 | Selftest count: 29 of 29 | `burst/supervisor.py:863` |
| C10 | ls-remote proof, workflow case: `refs/heads/burst/t_1` is empty (nothing pushed) | `burst/supervisor.py:847` |
| C11 | ls-remote proof, ordinary case: `refs/heads/burst/t_2` is non-empty (pushed) | `burst/supervisor.py:854` |
| C12 | ls-remote proof, failed push case: the note contains `failed (rc` and `nowhere` | `burst/supervisor.py:857` |
| C13 | The FIX commit itself: one commit on main, subject names FIX row `t_261212021054a428f4` | `git show 405c3d3` (committer 2026-12-12T03:33:12Z) |

Counts, 2026-12-12: 1 push site post-fix (was 1 pre-fix at `:443`), 1 discard site removed at that site, 1 new guard (`workflow_files`), 1 scrubbed-tail on the note, 3 ls-remote assertions in the selftest, 29 selftest checks total.

### The sequencing fact the saga turns on

From C1-C4, one `run_row` execution that reaches a push now produces one of these,
in order:

1. `WORKFLOW-PATCH` note on the row, verdict `'workflow'`, `waiting()` skips the
   seat until a FIX; `git ls-remote` shows nothing pushed (C10). No pytest note,
   no push attempted.
2. `BURST ...: the push of <branch> failed (rc <n>): <scrubbed tail>` — the
   refused push now carries git's own refusal text (C3, C12). `return 'error'`.
3. SEEN/READY — push succeeded.

Before `405c3d3`, case 1 did not exist (the workflow file was pushed and refused
by GitHub, landing in case 2 with an rc only), and case 2 carried no tail (H1
proven in `studies/push-failure-forensics-1210.md`). That is why five runs in a
row (B6) showed the identical unreadable note.

## Ranked hypotheses for why five runs looked identical

| Rank | Hypothesis | Verdict | Deciding evidence |
|---|---|---|---|
| H1 | The runner captured the push output, then discarded it at the call site | **proven** (pre-fix burst path) | C1+C2: `sh()` returns combined output, `prc, _` drops it, note formats rc only. Predicts exactly the B5 note shape. |
| H2 | The five runs were the same push failing the same way, not five different failures | **proven** | B3: GitHub refuses workflow-file pushes by the job token deterministically; B6: two tries a run, five runs, identical note. No classification was possible until the tail landed. |
| H3 | The rc1s were rc125 door cuts misread as push failures | **disproven** | Forensics H2: rc125 is defined at `burst/supervisor.py:159` as an agent-turn code; the no-change return precedes any push (`:436-439` before `:443`). The saga notes cite rc1, not rc125. |
| H4 | `git push -q` suppressed the error text | **disproven** | Forensics H4: the study lane pushes with the same `-q` and captures `stderr[-200:]` (`study/worker.py:188-194`). `-q` trims progress, not refusal text. |
| H5 | `git push` itself printed nothing | **weak, now testable** | After `405c3d3`, case 2 emits the scrubbed tail or an explicit empty result; H5 becomes a countable case instead of an argument. |

Net forensic answer: the five identical runs are fully explained by H1 (proven,
one discard line) plus H2 (deterministic refusal). The fix removes both: H1 by
keeping `pout`, H2 by detecting the workflow case before pushing at all.

## Sources

Reference date: the Study date line above (2026-12-12). Thresholds per
`tools/study_freshness_check.py:4-8,30,73-77`: tool/model/api <= 60 days,
method <= 2 years.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Git v2.56.1 release (push status vocabulary, broad rc1) | 2026-10-26 | https://github.com/git/git/releases/tag/v2.56.1 | tool (47 d) | rc1 cannot classify alone (H5); refusal text on stderr |
| 2 | Python 3.15.3 release (subprocess capture contract `sh()` relies on) | 2026-12-08 | https://www.python.org/downloads/release/python-3153/ | tool (4 d) | `capture_output` returning stdout/stderr |
| 3 | Azure Architecture Center, Retry Pattern | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/retry | method | Surface the final failure with its detail |
| 4 | Handling transient faults (Well-Architected) | 2026-08-17 | https://learn.microsoft.com/en-us/azure/well-architected/design-guides/handle-transient-faults | method | Classify by error signal before any retry |
| 5 | git-push(1) manual, git 2.56.1 (read 2026-12-10) | 2026-12-10 | https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/git-push.adoc | method | `rejected` / `remote rejected` definitions behind H5 |
| 6 | In-repo `405c3d3` commit (FIX row `t_261212021054a428f4`) | 2026-12-12 | `405c3d3cb493250514b722adb7bdcc75c7a4c0f5` (committer 2026-12-12T03:33:12Z) | tool (today) | B1-B6, C13, the fix itself |
| 7 | In-repo push site, guard, scrub and selftest (read 2026-12-12) | 2026-12-12 | `burst/supervisor.py:124-166,818-857` | tool (today) | C1-C12, ls-remote proof |
| 8 | `studies/push-failure-forensics-1210.md` (fill8 git22 predecessor) | 2026-12-11 | studies/push-failure-forensics-1210.md | tool (1 d) | H1/H3/H4 verdicts, C2 pre-fix discard |

Dated tally: 8 counted sources — 4 tool rows dated 2026-10-26 (47 d), 2026-12-08 (4 d),
2026-12-12 (today) and 2026-12-12 (today) and 2026-12-11 (1 d), all inside the
60-day tool window; 3 method rows dated 2026-11-24, 2026-08-17 and 2026-12-10,
all inside the 2-year method window.

## Foundational methods (not counted in the dated tally)

- A captured-then-discarded output is indistinguishable from never-produced output
  to any downstream reader; the discriminating test is an explicit empty-output
  token at capture time (definitional, any age; forensics foundational methods).
- A deterministic remote refusal (GitHub's workflows permission) cannot be
  retried into success: the fix must detect the class before pushing, not retry
  after (definitional, any age; anchored in source 3 and 4).

## Ranked fleet lesson (first = do first)

### Criteria (stated before scoring, fit to this saga)

| Criterion | Weight | What 10 means |
|---|---|---|
| Cause surfaced | 40% | the next failure note alone names the failing stage/refusal |
| Minimality | 25% | fewest lines at the one discard/guard site, no behaviour change beyond |
| Leak / remote safety | 20% | no credential-bearing text on a board note; nothing pushed that GitHub refuses |
| Stability | 15% | retry/READY/SEEN behaviour unchanged except the named new case |

### Options scored

| Option | Cause surfaced | Minimality | Safety | Stability | Weighted |
|---|---|---|---|---|---|
| A. Detect `.github/workflows/` diff before push + report as `WORKFLOW-PATCH`, push nothing (landed in 405c3d3) | 9 | 9 | 10 | 9 | 9.3 |
| B. Capture the scrubbed tail on every other failed push (landed in 405c3d3, `scrub(pout)`) | 8 | 10 | 8 | 10 | 8.7 |
| C. Retry the push with backoff (git10 policy) | 5 | 6 | 4 | 5 | 5.0 |
| D. Write full push output to the runner JSONL artifact only | 6 | 7 | 4 | 9 | 6.3 |
| E. Drop `-q` / push verbosely so more text exists | 1 | 8 | 3 | 9 | 4.4 |

Weighted = 0.40*Cause surfaced + 0.25*Minimality + 0.20*Safety + 0.15*Stability.

**Winner: A (9.3) — do this first**, and it is already landed. It removes the
deterministic refusal from the push path entirely (nothing is pushed that GitHub
will refuse), which is why five identical runs collapsed into one readable
`WORKFLOW-PATCH` note. B (8.7) is the correct companion and is also landed: it
makes every *other* failed push carry its cause, so H5 becomes testable. C is
wrong for this class (a deterministic refusal cannot be retried into success).
D hides evidence where hub readers cannot act on it first. E adds noise upstream
of the same discard and changes nothing downstream (forensics H4).

### Lesson, ranked (first = do first)

1. **Do this first — detect the refused class before pushing.** A push that
   GitHub will refuse by policy (here: `.github/workflows/` by the job token)
   must be identified from the diff before `git push`, reported on the row as a
   bounded patch (`WORKFLOW-PATCH`, 6000 chars) for a lead with the fleet token,
   and the seat moves on. `waiting()` then skips that seat until a FIX opens it
   again. This is what collapsed five unreadable rc1 runs into one readable note.
   Proof: `burst/supervisor.py:156-161`, selftest `:846-848`.
2. **Second — capture the scrubbed tail on every other failed push.** Keep the
   variable `sh()` already returns; note `the push of <branch> failed (rc <n>):
   <scrub(pout)>`. Redact `gh[pousr]_`/`github_pat_` tokens and collapse
   whitespace, 240 chars (C7). This is the H1 fix and makes H5 countable.
   Proof: `burst/supervisor.py:162-165`, selftest `:856-857`.
3. **Third — prove with ls-remote, never with a send.** A send that goes out
   proves nothing (LANE-READ). The selftest asserts `refs/heads/burst/t_1` is
   empty in the workflow case (C10) and non-empty in the ordinary case (C11),
   and that a failed push's note carries `failed (rc` plus the refusal text
   `nowhere` (C12). Any change to the guard must keep these three assertions
   green.
4. **Fourth — read an `rc125` beside `agent rc` / `doors tried` as a door
   stall-cut, never as a push result** (forensics reader rule). Only the
   `push of ... failed (rc <n>)` note carries a push rc. Apply when reading the
   B4/B5 window and any later retry chain.
5. **Fifth — follow-on builder rows:** land the prior winner B from the
   refresh study (classify the captured tail into P1-P9 and retry {P1, P6}
   bounded per git10's spacing), with test-first cases: stubbed `sh` returning a
   refusal tail asserts the tail and class in the note; empty output asserts an
   explicit token; a credential-bearing URL asserts redaction; rc0 READY path
   unchanged. Check: `python3 -m pytest -q tests/test_burst_push_failures.py`
   then the full suite.

### First executable step

Patch `burst/supervisor.py:162-165` is already landed by `405c3d3`; the next
executable step for a future builder is step 5 (classify + retry), test-first
with a stubbed `sh`. Verify with `python3 -m pytest -q` green and the three
ls-remote assertions at `:847,854,857` still passing.

## Measurable check

Measured on the push-failure notes themselves (kit rule H08: metric + baseline
set before the fix's next cycle):

- rc-only push-failure note share = push-failure notes with no tail token /
  all push-failure notes. Baseline before `405c3d3`: 1.0 by construction (one
  discard site at `:443`, counted 2026-12-11). Target after the fix: 0.0 for
  notes from the patched site.
- workflow-refusal push attempts = pushes of a branch that changes
  `.github/workflows/`. Baseline before the fix: 5 runs in a row (B6). Target
  after the fix: 0 pushed (C10 asserts nothing reaches the remote).
- ls-remote proof greens = 3 assertions (`:847,854,857`) in the selftest.
  Baseline: 3 of 3. Target: 3 of 3 on every run; any red is a regression in the
  guard or the push path.
- selftest count = 29 of 29 (`:863`). Target: unchanged or higher; a drop means
  a removed check, not a fix.

How measured without a dashboard: count the note shapes and the selftest output
on the board and in CI; the note format and the assertions above are the
measurement surface.

## Row note

- Prior work reused: `studies/push-failure-forensics-1210.md` (H1/H3/H4, discard
  at `:443`, rc125 sequencing), `studies/git29-push-failure-taxonomy-refresh-1210.md`
  (P0-P9, winner B), `studies/git10-push-retry-backoff-1210.md` (retry spacing),
  `studies/push-retry-after-pulse-1210.md` (post-pulse cadence), and
  `studies/git41-landing-recovery-recipe-1210.md:29`.
- Gap researched: the saga as one chain (five identical rc1 runs -> deterministic
  refusal -> `405c3d3` guard + scrubbed tail -> ls-remote proof), with row ids,
  timestamps and the LANDED sha, which no prior study wrote as a single arc.
- Only file changed by this row: this study file.

## Check

Brief CHECK (verbatim from the row), run 2026-12-12 on this branch:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-pool-health-push-rc1-1212.md`
Output (2026-12-12, recorded after the run): `31` — exit 0; >=5 dated-source
rule carried by the Sources table (8 counted rows), 31 is the mechanical floor.

Freshness, run 2026-12-12:
`python3 tools/study_freshness_check.py studies/git20-pool-health-push-rc1-1212.md --today 2026-12-12`
Output: `studies/git20-pool-health-push-rc1-1212.md: dated=20 oldest=2026-08-17 reference=2026-12-12` — exit 0, no STALE lines.

Suite, run 2026-12-12 on this branch: `python3 -m pytest -q` — last line:
`5069 passed, 4 skipped, 309 xfailed` — exit 0.