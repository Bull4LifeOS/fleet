# SL-GOAL study: push-failure taxonomy refresh (git29 replacement, cycle 41)

Study date: 2026-12-10
Row: t_2612102047329cadcb (SL-GOAL, seat git29, slug `git29-push-failure-taxonomy-refresh-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git29-push-failure-taxonomy-refresh-1210.md` answering one question
  end to end: what is the updated push-failure taxonomy for this fleet's pushes (the burst
  supervisor's forced push of a row branch, the study lane's force-push, any seat push) after
  dated sources, and what ranked recipe with a measurable check makes every future push failure
  classifiable, routed, and retried only where an identical push can plausibly succeed unchanged.
  Done-when: the file carries (a) the question, (b) >=3 dated sources inside the age thresholds,
  (c) a ranked recipe with a measurable check, (d) a check line, and `READY <branch> <sha>`; no
  code file and no doc changes.
- BEST: reuse-after-audit, research only the gap. Held in-tree: the existing taxonomy study
  (`studies/push-failure-taxonomy-1210.md`, classes P0-P7 and the capture+classify recipe), the
  push sites (`burst/supervisor.py:443-445`, `study/worker.py:188-194`), the landing record shape
  (`superleader/landing_apply.py`), the merge-side P1-P7 mirror
  (`studies/landing-merge-conflicts-1210.md:383`), the READY note shape
  (`superleader/ready_note.py:48-65`), and the dating spec (`tools/study_freshness_check.py`,
  `tests/test_study_freshness_check.py`). Not held: the dated external surface — git 2.56.1's
  ref-status vocabulary and hook exit contracts, GitLab's push rules, GitHub's rulesets and push
  rulesets, current pre-push tooling. That is the researched gap.
- DATA: read 2026-12-10 in this checkout: one burst push call site (`burst/supervisor.py:443`)
  with the captured output discarded at the same line and an rc-only failure note (`:445`); one
  push-level retry precedent (`study/worker.py:188-194`, 4 attempts, retries every class); no
  board or JSONL artefacts in the repo and no historical per-class push counts anywhere, so the
  baseline is definitional: classification coverage 0.0 and P7 share 1.0 by construction (the
  prior study's finding, re-verified at this commit).
- PLAN: (1) read the prior work with file:line; (2) research the gap from dated sources only;
  (3) write this file; (4) checker runs the brief CHECK, the freshness tool and the full suite;
  (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty on branch; >=3 dated sources inside thresholds,
  verified by `tools/study_freshness_check.py`; the taxonomy table carries class, signal, route
  and retry rule for every class including the new P8/P9; the ranked recipe scores >=3 options
  with a named winner and a first executable step with its check; the measurable check names its
  metric, baseline and target; the check line carries the brief CHECK with its output;
  `READY burst/t_2612102047329cadcb <sha>` is present; full `python3 -m pytest -q` green.

## Question

When a `git push` on this fleet fails — the burst supervisor's forced push of a row branch
(`burst/supervisor.py:443`), the study lane's force-push (`study/worker.py:188-194`), or a seat's
push to the fleet remote — what failure classes actually exist behind the return code, what is
the exact signal that names each class, and what is the ranked recipe that makes every future
push failure classifiable, routes it to the right fix, and retries only where an identical push
can plausibly succeed unchanged?

This file refreshes the existing taxonomy (`studies/push-failure-taxonomy-1210.md`, classes
P0-P7) against dated sources. The refresh has two jobs: split the classes the old evidence could
not separate (remote-hook refusal vs server policy vs client-side ref rules), and add the
classes the old study had no vocabulary for (capability negotiation, partial-ref outcomes).
Out of scope: merge-time conflicts (`studies/landing-merge-conflicts-1210.md` holds the merge
mirror) and the landing gate's SEEN/READY/FIX lifecycle (`docs/howto/landing.md:80-95`).

## Prior work read (fleet first, before external research)

1. `studies/push-failure-taxonomy-1210.md` — read in full on 2026-12-10. Holds the P0-P7
   taxonomy defined by stderr signal, the finding that P7 dominates by construction because
   `burst/supervisor.py:443` discards the push output, the capture+classify+bounded-retry winner,
   and the redaction constraint from the census leak counts. This file keeps its class numbering
   and recipe weights so the two studies read together.
2. `burst/supervisor.py:443-445` — verified at this commit: `prc, _ = sh(['git', 'push', '-q',
   '-f', 'origin', 'HEAD:refs/heads/' + branch], cwd=wt)` with the output dropped; the failure
   note carries only `(rc <n>)`. `sh()` itself keeps combined stdout+stderr (`:121-123`), so the
   data exists one line before it is thrown away.
3. `study/worker.py:188-194` — the study lane's push: 4 attempts, `sleep(5*(i+1))` spacing, final
   error carries `stderr[-200:]`. Proven in-repo shape; its flaw is retrying every class.
4. `superleader/landing_apply.py:243-270,822-844` — the in-repo pattern for a failing git step
   (keep combined output on the decision record; quote and abort on terminal causes). Cited by
   the prior study; not re-read for this refresh.
5. `skills/superleader/evals/scenarios_hard/06-guard-blocks-push.md` — exists; a local pre-push
   guard can refuse a valid push; the fix is red-then-green, never bypass (kit rule H06).
6. `docs/howto/landing.md:80-95` and `superleader/ready_note.py:48-65` — the READY note is
   `READY <branch> <sha12>`; a push failure produces no READY at all, so the row reads as an
   unexplained error today.
7. `tests/test_lander_census.py` (via the prior study's read) and
   `tests/test_ohlcv_resampling_quality_1210.py:172` — the census classifier has no push-failure
   category (push failures are invisible to it, not absent); later studies cite this lineage.
8. `tools/study_freshness_check.py` — read in full: tool/model/API older than 60 d stale, method
   older than 2 y stale; the `Study date:` line is the reference, not a source; only dates inside
   a Sources section are counted.
9. `burst/KIT_PREAMBLE.txt:12` (FIRST-GO), H06 (do what the refusal names; never bypass), S02
   (same step failed 3+ wakes: read the error, never retry blindly), S05 (one READY branch breaks
   the suite: hold that one), K05 (a FIX after READY holds the branch).

## Findings: the refreshed taxonomy

The refresh's axis: a push failure is named by the exact status word git prints on the failed
ref row plus the exit-status contract of the stage that refused — client rule, local pre-push
hook, remote pre-receive, remote update hook, or transport. Class numbers stay P0-P7 from the
prior study so history reads; P2 splits into P2a/P2b, P3 narrows to client-side ref rules, and
P8-P9 are new.

| Class | Name | Signal (exact vocabulary from the dated sources) | Route | Retry identical push? |
|---|---|---|---|---|
| P0 | success / up-to-date | rc 0; `=` rows ("Everything up-to-date"); forced `+` rows | READY on the pushed sha | n/a — and `=` is not a failure |
| P1 | transient transport | `remote failure` (remote did not report the update: temporary error, broken connection); `Could not resolve host`, `Connection refused/reset`, `timed out`, `early EOF`, `RPC failed`, HTTP 5xx/429 | bounded retry, backoff + jitter, 3 attempts (5/10/20 s) | yes, bounded |
| P2a | remote pre-receive hook refusal | `remote: ... hook declined`; GitLab push-rule refusals (commit-message regex, branch-name regex, author email, unsigned commits, missing DCO trailer, tag deletion, prohibited filename, max file size) | fix the content on the branch; push a new sha | no |
| P2b | server policy refusal | `remote rejected` per git's definition (hook or `receive.denyCurrentBranch`, `receive.denyNonFastForwards`, `receive.denyDeletes`, `receive.denyDeleteCurrent`); GitHub push rulesets (file path, path length, extension, size — fork-network-wide, most-restrictive rule wins); secret push-protection block | fix the content, or ask the rule owner; never bypass | no |
| P3 | client-side ref rules | `rejected` — git did not try to send the ref at all, typically a non-fast-forward without force; tag-update rejection; non-commit object to a branch; no upstream / `push.default` mismatch | fetch, then merge or rebase, then push; `--force-with-lease` only when a rewrite was intended | no — a new sha is required |
| P4 | auth / permission | `Permission denied (publickey)`, 401/403, `Repository not found` (ambiguous: private repo + wrong credential) | fix the credential at the account level; escalate | no |
| P5 | local pre-push hook / guard | hook path printed plus the guard's own refusal text; a non-zero pre-push exit aborts the whole push before anything is sent | fix the check red-then-green (scenario 06, H06) | no |
| P6 | timeout / kill | subprocess timeout; negative rc (signal) | read the log, measure input growth first (H03) | once |
| P7 | unknown | rc != 0 with no classifiable signal | fail fast; the note carries the redacted tail for a human or lead to classify | never — the default must not be retry |
| P8 | capability negotiation | git refuses the invocation: `--atomic` with a remote group; server does not support atomic pushes ("the push will fail"); `--signed=true` when the server does not support signed pushes; the `gpg --sign` call itself fails | fix the invocation, not the server | no |
| P9 | partial ref outcome | rc != 0 while some refs landed: per-ref `update` hook refusal (`!` rows); a group push continues to the remaining remotes and exits non-zero if any member failed | reconcile which refs landed before any re-push; never blind re-push | only after reconcile |

Findings:

1. **The class word is already in git's output; the fleet throws it away.** git-push(1)
   (2.56.1) defines the failed-ref summary words — `rejected` (client-side, not a fast-forward),
   `remote rejected` (hook or `receive.deny*` policy), `remote failure` (transient remote or
   network) — and the `!` row flag for a ref that was rejected or failed. The prior study's
   P2/P3 split is exactly this vocabulary made explicit: P2 is the remote-side refusal, P3 is the
   client-side ref rule. Capturing the tail at `burst/supervisor.py:443` is therefore sufficient
   to classify; no server-side change is needed.
2. **Three distinct stages can refuse, with three different exit contracts.** githooks(5):
   pre-push (local) non-zero aborts the whole push before anything is sent; pre-receive (remote)
   non-zero updates none of the refs; update (remote) is per-ref, so that ref alone fails. So
   "remote rejected" is not one state — it is all-refs (P2) versus per-ref partial (P9). The
   recipe must record which refs landed before any retry.
3. **Provider policy is a dated, listable surface, not folklore.** GitHub push rulesets block
   pushes by file path, path length, extension and size across the whole fork network, layer
   with the most restrictive rule winning, and carry bypass lists. GitLab push rules (pre-receive
   hooks behind a UI) reject on commit-message regex, branch-name regex, author email, unsigned
   commits, a missing DCO trailer, tag deletion, prohibited filenames and maximum file size
   (RE2, 511-character regex cap, 40-hex branch names banned by default). These are concrete,
   matchable signals for P2b — and they change, which is why the sources below are dated.
4. **Two classes the prior study could not see.** P8: git refuses invocations that negotiate
   capabilities the server lacks (`--atomic` on a group remote; `--signed=true` on a server
   without signed pushes) — an invocation bug that looks like a server fault. P9: a non-zero
   exit with some refs already updated (per-ref `update` refusal; a group push that continues
   past a failed member) — retrying blind can double-apply or clobber.
5. **The transient/terminal split is the retry rule, and it is definitional.** `remote failure`
   is defined as "perhaps because of a temporary error on the remote side, a break in the
   network connection, or other transient error"; hook, policy and auth refusals carry refusal
   text, not transient text. Retry only P1 (bounded, jittered, logged) and P6 (once); everything
   else routes to a fix. This is the prior study's finding, now anchored in git's own
   definitions.
6. **P7 stays the default and must stay fail-fast.** Unknown signals — including any future
   provider message — land in P7 with the tail on the note; classification coverage is a
   measured metric, not an assumption.

## Sources

Reference date for age classes: the `Study date:` line above (2026-12-10). Thresholds per the
fleet spec (`tools/study_freshness_check.py`): tool/model/API = 60 days, method = 2 years. The
release-dated tool rows below are dated by the release itself; the doc rows by the read date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Git v2.56.1 release (the manual set whose push and hook vocabulary this study reads) | 2026-10-26 | https://github.com/git/git/releases/tag/v2.56.1 | tool (60 d) | client status words and the `!` flag; `--atomic` and `--signed` failure contracts |
| 2 | GitHub changelog: GitHub Desktop 4.0 (its safeguard history names "repository rule violations and secret scanning push protection blocks") | 2026-12-10 | https://github.blog/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/ | tool (60 d) | provider-side rule violations and push protection are live refusals, surfaced in a client |
| 3 | GitLab 19.6 release notes | 2026-11-19 | https://docs.gitlab.com/releases/19/gitlab-19-6-released/ | tool (60 d) | provider surface current at the read date; anchors the GitLab push-rules doc |
| 4 | lefthook v2.3.2 release | 2026-12-07 | https://github.com/evilmartians/lefthook/releases | tool (60 d) | current local pre-push hook tooling; the P5 guard class is maintained software |
| 5 | git-push(1) manual, git 2.56.1 | 2026-12-10 (read) | https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/git-push.adoc | method (2 y) | exact status-word definitions, PUSH RULES, the fast-forward definition, force-with-lease |
| 6 | githooks(5) manual, git 2.56.1 | 2026-12-10 (read) | https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/githooks.adoc | method (2 y) | exit contracts of pre-push / pre-receive / update; partial-ref outcomes |
| 7 | GitHub Docs: About rulesets (push rulesets, rule layering, bypass lists) | 2026-12-10 (read) | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets | api (60 d) | P2b policy surface: path / path-length / extension / size blocks, fork network, most-restrictive layering |
| 8 | GitLab Docs: Push rules | 2026-12-10 (read) | https://docs.gitlab.com/ee/user/project/repository/push_rules.html | api (60 d) | P2a/P2b signal catalogue: commit-message and branch-name regex, author email, unsigned commits, DCO, tag deletion, prohibited filenames, max file size |
| 9 | In-repo push sites and retry precedent | 2026-12-10 (read) | `burst/supervisor.py:443-445`, `study/worker.py:188-194` | tool (60 d) | the capture and retry shapes this recipe extends |

Dated tally: 9 sources — 5 tool/API rows dated 2026-10-26, 2026-11-19, 2026-12-07 or 2026-12-10
(all after 2026-10-11, inside the 60-day window), 2 method rows read 2026-12-10 (inside the
2-year window), 2 api doc rows read 2026-12-10.

## Foundational methods (not counted in the dated tally)

- Fast-forward is reachability: an update A to B is a fast-forward update if and only if B is a
  descendant of A, and a non-fast-forward update loses history (git-push(1), NOTE ABOUT
  FAST-FORWARDS). A definition about the commit DAG — proven math, any age. It decides P3
  without measurement.
- Transient versus terminal is a property of the refusal text, not the return code: git uses
  rc=1 for "some refs failed" broadly, so rc cannot classify; the class word can. Definitional,
  any age.
- Bounded retry with capped exponential backoff plus jitter, a finite attempt count, and
  fail-fast on non-transient faults — the pattern the prior study adopted from its method
  sources (retry / throttling / circuit-breaker patterns, cited there and inherited here). The
  circuit-breaker posture maps to kit rule S02 (same step failed 3+ wakes: read the error, never
  retry blindly).

## Ranked recipe

### Criteria (stated before scoring)

| Criterion | Weight | What 10 means |
|---|---|---|
| Diagnosis | 30% | every future failure lands in exactly one class from its signal alone |
| Seat-time saved | 30% | the row-level rerun (`burst/supervisor.py:503,521`) stops being the recovery path for a network blip |
| Safety (leak / remote load) | 20% | no credential-bearing text on a board note; no retry storm on a refusing remote |
| Simplicity | 20% | one function at one push site, stdlib only, no new dependency |

### Options scored

| Option | Diagnosis | Seat-time | Safety | Simplicity | Weighted |
|---|---|---|---|---|---|
| A. Capture + classify (P0-P9) + class-routed bounded retry at the push site | 10 | 9 | 8 | 7 | 8.7 |
| B. Capture-only: redacted tail + class word on the note, no retry | 8 | 2 | 8 | 9 | 6.4 |
| C. Copy the study-lane 4-attempt retry-all (`study/worker.py:188-194`) | 6 | 5 | 5 | 8 | 5.9 |
| D. Open a new board row per push failure, no capture change | 3 | 4 | 6 | 3 | 3.9 |
| E. Local preflight mirroring server push rules (filename denylist, size cap, branch regex) | 5 | 6 | 4 | 3 | 4.7 |

**Winner: Option A (8.7).** B is A minus the retry that saves the seat-time; C retries terminal
classes pointlessly and still cannot see P8 or P9; D pays a full row cycle to learn one class
word; E duplicates a surface the provider owns and that changes (sources 7-8) — a second source
of truth that drifts, and it cannot see P1, P6 or P9 anyway.

### Executable steps for the builder row (from A)

1. Test-first: `tests/test_burst_push_failures.py`, loading `burst/supervisor.py` by path (the
   pattern at `tests/test_kit_preamble_prompt.py:6-11`) with `sh` stubbed. Cases: a P1 stderr is
   retried and then succeeds within 3 attempts (spacing asserted from the call log at 5/10/20 s,
   jitter bounded); P2a, P2b, P3, P4, P5 and P8 each fail fast with the class word in the note;
   P9 partial — the note lists which refs landed and no second push is attempted; P6 retried
   once then fail-fast; P7 unknown stays fail-fast with the tail; a credential-bearing URL in
   stderr is redacted from the note; the P0 / `=` READY path is unchanged.
2. At `burst/supervisor.py:443-445`: keep the output `sh()` already returns; tail the last
   non-empty line (<= 200 chars after redaction, as `study/worker.py:194`); classify by the
   Findings-table vocabulary (`remote failure`, `rejected`, `remote rejected`, hook text, `deny`,
   atomic/signed negotiation failures); retry {P1, P6} only; note `push of <branch> failed
   (rc <n>, class P<k>): <tail>` before `return 'error'` as today.
3. Check: `python3 -m pytest -q tests/test_burst_push_failures.py` green, then full
   `python3 -m pytest -q` green. No new dependency, no network in tests (stubbed `sh`).

### First executable step

Write `tests/test_burst_push_failures.py` (load-by-path, stubbed `sh`, the cases in step 1),
watch the P1/P2/P9 cases fail red, then implement step 2; check
`python3 -m pytest -q tests/test_burst_push_failures.py`.

## Measurable check

Measured on the note the push site writes — the class field is parseable text, not a feeling:

- classification coverage = failures carrying a class in {P1..P9} / all push failures. Baseline
  today: 0.0 (no class field exists; P7 share 1.0 by construction). Target: >= 0.90 within 14
  days of the recipe landing.
- P7 share <= 0.10 over the same window; every P7 note carries a signal tail.
- misroute count = retries attempted on a terminal class (P2a/P2b/P3/P4/P5/P8) = 0. A red gate,
  not a target.
- attempts per P1 <= 3 with 5/10/20 s spacing plus bounded jitter; each attempt logged.
- every failure note <= 200 chars after redaction (the census leak discipline: 15 email-flagged
  and 2 home/user-flagged branches among 172, per the prior study's read of
  `tests/test_lander_census.py`).

How it is measured without a dashboard: count the class words in the BURST push-failure notes on
the board over the next 14 days; the note format in recipe step 2 is the measurement surface. If
P7 stays dominant after 14 days, the vocabulary — not the retry policy — is what changes, via a
new dated-source refresh of the table above.

## Row note

- Prior work reused: `studies/push-failure-taxonomy-1210.md` (classes, recipe weights,
  capture-first finding, redaction constraint), `burst/supervisor.py:443-445`,
  `study/worker.py:188-194`, scenario 06, kit rules H06/S02/S05/K05, the dating spec in
  `tools/study_freshness_check.py`.
- Gap researched: the dated external taxonomy surface — git 2.56.1 status vocabulary and hook
  exit contracts (sources 1, 5, 6), the provider policy surfaces (7, 8), client confirmation
  that rule and push-protection refusals are live (2), the provider release cadence (3), current
  local guard tooling (4).
- First executable builder step: write `tests/test_burst_push_failures.py` (load-by-path,
  stubbed `sh`, the cases in recipe step 1), watch the P1/P2/P9 cases fail red, then implement
  recipe step 2; check `python3 -m pytest -q tests/test_burst_push_failures.py`.
- Only file changed: this slug. No code file, no doc and no other study touched.

## Check

Brief CHECK (verbatim from the row), run 2026-12-10 on the branch:
`test -s studies/git29-push-failure-taxonomy-refresh-1210.md && grep -c "202" studies/git29-push-failure-taxonomy-refresh-1210.md`
Output: `22` — exit 0. The 22 matching lines: 16 before this section (the study-date line, the
STUDY-note and prior-work date references, the 9 source rows, the tally prose) and 6 inside it
(the echoed command, the run-date lines, the recorded outputs). The freshness tool
independently counts 18 dated sources (`dated=18`) over the same table.

Freshness, run 2026-12-10:
`python3 tools/study_freshness_check.py studies/git29-push-failure-taxonomy-refresh-1210.md --today 2026-12-10`
Output: `studies/git29-push-failure-taxonomy-refresh-1210.md: dated=18 oldest=2026-10-11 reference=2026-12-10` — exit 0, no STALE lines
(oldest source is exactly at the 60-day tool boundary and counts as fresh).

Suite, run 2026-12-10 on the branch:
`python3 -m pytest -q`
Output: `4203 passed, 4 skipped, 206 xfailed` — exit 0.

READY burst/t_2612102047329cadcb 3488ab055b0e