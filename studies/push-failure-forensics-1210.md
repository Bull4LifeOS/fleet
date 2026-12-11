# Push-failure forensics: rc1 with no stderr, and the rc125 door retries

Study date: 2026-12-11
Row: t_26121023423134d272 (SL-GOAL fill8, seat git22, slug `push-failure-forensics-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/push-failure-forensics-1210.md` answering the allocated
  question end to end: rc1 pushes with no stderr captured (git1/git15 originals,
  retries 2026-12-10 22:20-22:38Z rc125/rc1), door rc125 no-change retries, ranked
  hypotheses for the missing stderr, and the smallest runner-side fix that would
  capture it. Done-when: measured evidence table (row ids + timestamps), >=5 dated
  sources inside their age classes, a ranked recipe whose first item is do-this-first,
  only this one file added, and the per-seat CHECK output recorded.
- BEST: reuse-after-audit, research only the gap. Held in-tree: the P0-P7 taxonomy
  (`studies/push-failure-taxonomy-1210.md`, 2026-12-10), the P0-P9 refresh
  (`studies/git29-push-failure-taxonomy-refresh-1210.md`, 2026-12-10), the backoff
  measurement (`studies/git10-push-retry-backoff-1210.md`, 2026-12-10), the push
  surface in the landing recipe (`studies/git41-landing-recovery-recipe-1210.md:29`),
  both push call sites, and the dating spec (`tools/study_freshness_check.py`).
  Not held, and this study's gap: (a) why the hub notes carry no stderr — which of
  the possible loss points actually loses it; (b) the rc125 retry notes, which the
  taxonomy never separated from push return codes; (c) the smallest capture-only
  fix, ranked on its own (the prior winner A bundles capture with classify+retry).
- DATA: read 2026-12-11 in this checkout: 2 code push sites (`burst/supervisor.py:443`,
  `study/worker.py:189`), 1 output-discard site (`prc, _` at `burst/supervisor.py:443`),
  0 push-level retries in `burst/`, rc125 defined only as an agent-door code
  (`burst/supervisor.py:127-131,159,340-342`). Hub/board notes are not in this repo
  (`studies/push-failure-taxonomy-1210.md:69-70`), so the 2026-12-10 22:20-22:38Z
  retry window and the git1/git15 rc1 originals are cited below as brief-sourced,
  never as repo-counted facts.
- PLAN: (1) read the prior studies and both push sites with file:line; (2) reconstruct
  the runner's control-flow order so rc125 and rc1 notes cannot be conflated;
  (3) rank hypotheses for the missing stderr against that order; (4) write this file;
  (5) checker runs the brief CHECK, the freshness tool and the full suite;
  (6) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; stand-down check passed (no file at this
  slug in this clone on 2026-12-11 before writing); >=5 dated sources inside their
  thresholds verified by `tools/study_freshness_check.py`; evidence table carries row
  ids + timestamps or file:line for every quantitative claim; hypotheses ranked with
  verdicts (proven / plausible / disproven); recipe scores >=3 options with a named
  winner and do-this-first as item 1; `git status` shows only this file added by this
  row; check line carries the brief CHECK with its output; full suite green.

## Question

When a fleet push fails and the hub note says only `(rc 1)` — and when retry notes
in the 2026-12-10 22:20-22:38Z window say `rc125` — where exactly did the stderr
go, which hypotheses for its absence survive the runner's own control flow, and
what is the smallest runner-side change that makes the next failure carry its cause?

Out of scope, already decided by prior studies and cited here, not re-decided:
the failure classes behind a captured stderr (P0-P9, git29 refresh), and how long
a transient class should back off before retry (git10).

## Prior work read (fleet first, before any external research)

1. `studies/push-failure-taxonomy-1210.md` (2026-12-10) — P0-P7 classes defined by
   stderr signal; the finding that the discriminating output is discarded one line
   after `sh()` returned it (`:120-123` there); `-q` suppresses progress, not errors
   (`:135-137` there); the census redaction constraint (`:138-143` there).
2. `studies/git29-push-failure-taxonomy-refresh-1210.md` (2026-12-10) — P2 split
   into P2a/P2b, new P8/P9; the class word is already in git's output and the fleet
   throws it away (`:112-118` there); winner A = capture + classify + bounded retry
   (`:198,209-224` there). This study keeps that class numbering and does not
   re-score it; it ranks only the capture step in isolation.
3. `studies/git10-push-retry-backoff-1210.md` (2026-12-10) — measures attempt count
   and spacing for the retry half of winner A (`:28-36` there). Cited for the
   follow-on step only; backoff numbers are not re-measured here.
4. `studies/git41-landing-recovery-recipe-1210.md:29` (2026-12-10) — independently
   records the same surface: push failure noted as rc only, stderr discarded, so no
   classified retry is possible without capture.
5. `tests/test_lander_fix_taxonomy.py:66-75` — the brief's named nearest predecessor
   `lander-fix-taxonomy` exists in this clone only as an embedded READY-PATCH in
   that test ("not yet landed"), covering lander FIX grounds, not push stderr.
   Cited, not duplicated. Slug check 2026-12-11: `studies/push-failure-forensics-1210.md`
   absent in this clone before this row wrote it (stand-down, done-when 0).
6. Kit rules this forensics is bound by: H03 (read the log and measure the cause
   first), H06 (do what the refusal names — presupposes the refusal text exists),
   S02 (same step failed 3+ times with no new evidence: never retry blindly).

## Measured evidence

### Brief-cited hub window (source: fill8 allocation, 2026-12-10; not in this clone)

| # | Row / seat | Time (UTC, 2026-12-10) | What the brief cites | Repo-verified? |
|---|---|---|---|---|
| B1 | git1 original | before the retry window; exact time not stated in brief or clone | push failed rc1, no stderr captured | no — mechanism corroborated below, event itself not in clone |
| B2 | git15 original | before the retry window; exact time not stated in brief or clone | push failed rc1, no stderr captured | no — as B1 |
| B3 | retries (git1/git15 rows) | 22:20-22:38Z (18 min window) | retries return rc125 and rc1 | no — window cited from brief |
| B4 | door attempts in that window | 2026-12-10 22:20-22:38Z | doors rc125, ending no-change | no — code path that writes such a note verified below |

No counts beyond this window are claimed: board notes are not in this repo
(`studies/push-failure-taxonomy-1210.md:69-70,92-97`; `studies/git29-push-failure-taxonomy-refresh-1210.md:28-30`).

### Code evidence counted in this clone, 2026-12-11

| # | Fact | Evidence |
|---|---|---|
| C1 | `sh()` captures combined stdout+stderr and returns it with the rc | `burst/supervisor.py:121-123` |
| C2 | The burst push is 1 of only 2 code push sites in the fleet clone; the other is the study lane | grep 2026-12-11: `burst/supervisor.py:443`, `study/worker.py:189` |
| C3 | At the burst push site the captured output is discarded (`prc, _`) and the failure note carries rc only | `burst/supervisor.py:443-446` |
| C4 | In the same function, pytest output is kept and quoted (last line, 160 chars) in SEEN/RED notes — push is the one step whose output is dropped | `burst/supervisor.py:440-441,448,451` |
| C5 | The agent's stdout is written to a runner JSONL artifact; the push's output is written nowhere | `burst/supervisor.py:427-429` (agent `out` only); no other writer at `:443` |
| C6 | rc125 is an agent-door code: a turn cut after `stall` seconds with no new output (rc124 = cut at budget) | `burst/supervisor.py:127-131` (docstring), `:159` (`rc = 124 if ... else 125`) |
| C7 | `door_failed` treats rc124/rc125 as the door's fault, cools that door, and the attempt loop tries the next door | `burst/supervisor.py:340-342,418-422` |
| C8 | Control-flow order: no-change note (`agent rc`, doors tried) is written and returned BEFORE pytest and push run; a push is attempted only if there is at least 1 commit ahead | `burst/supervisor.py:436-446` |
| C9 | The only retry today is row-level (max 2 tries per FIX), re-running agent + commit + tests + push — a retry rc is a new attempt, not the same push | `burst/supervisor.py:503,521` |
| C10 | The study lane proves `-q` push stderr is capturable in-repo: same `-q` flag, final error carries `stderr[-200:]` | `study/worker.py:56-60,188-194` |
| C11 | The merge side already keeps `stdout`/`stderr`/`returncode` as separate record fields — the capture shape exists in-repo | `superleader/landing_apply.py:243-246,265-267` |
| C12 | Census constraint on quoting stderr on a board note: 15 email-flagged and 2 home/user-flagged branches among 172 (read 2026-12-10) | `studies/push-failure-taxonomy-1210.md:77-87,138-143` |

Counts, 2026-12-11: 2 code push sites, 1 output-discard site, 1 push site that keeps
a stderr tail (study lane), 0 push-level retry loops in `burst/`, 7 `125` lines in
`burst/supervisor.py` (4 production: `:127-131,159,340,421`; 3 selftest asserts:
`:744,746,780`) — all agent-door, none push.

### The sequencing fact the retry window turns on

From C6-C8, one `run_row` execution can produce at most one of these notes, in order:

1. `no change after <s> s (agent rc 125; doors tried: ...)` — return `'nothing'`
   at `burst/supervisor.py:436-439`. No pytest ran, no push was attempted.
2. `the push of <branch> failed (rc <n>)` — only reached with >= 1 commit ahead,
   after pytest (`:440-446`). Here `<n>` is `git push`'s own rc (C3).
3. SEEN/READY or RED — push succeeded (`:447-452`).

So an `rc125` in a retry note is never a push exit code in this runner: it is the
agent-turn code recorded in the doors-tried list (`:415,437-438`). Reading the
22:20-22:38Z window (B3/B4) as "pushes failing with rc125" conflates note 1 with
note 2; the rc1 failures in that window are note-2 events of later attempts (C9:
each row retry is a fresh turn, which may then reach the push and fail rc1 there).

## Ranked hypotheses for the missing stderr

| Rank | Hypothesis | Verdict | Deciding evidence |
|---|---|---|---|
| H1 | Runner captured the push output, then discarded it at the call site | **proven** (burst-runner push path) | C1+C3: `sh()` returns combined output (`:121-123`), `prc, _` drops it (`:443`), note formats rc only (`:445`). Predicts exactly the B1/B2 note shape. |
| H2 | The rc125 retries are door/stall cuts, not push failures at all | **proven** | C6-C8: rc125 defined at `:159`, `door_failed` at `:340-342`; no-change return precedes any push (`:436-439` before `:443`). Explains B3/B4 without inventing a push rc125 class. |
| H3 | Original git1/git15 pushes were seat-run, and the seat's own note summarised rc only (stderr left in the seat transcript, never reaching the hub note) | plausible, unverifiable in this clone | No seat-push code exists in the clone (C2: only 2 runner push sites). If a seat pushed for itself, H1 does not apply to that event; the transcript, not the repo, holds the answer. Ranked below H1 because H1 needs no extra actor. |
| H4 | `git push -q` suppressed the error text | **disproven** as the cause | C10 counterexample: the study lane pushes with the same `-q` and captures `stderr[-200:]` (`study/worker.py:189-194`). `-q` trims progress output; the refusal text still arrives on stderr and is returned by `sh()` (C1). |
| H5 | `git push` itself printed nothing for these rc1 failures (silent rc1) | weak | git-push reports ref outcomes on stderr and uses rc1 broadly for "some refs failed" (`studies/push-failure-taxonomy-1210.md:101-102`; status-word vocabulary in `studies/git29-push-failure-taxonomy-refresh-1210.md:112-118`). A truly silent push is not impossible, which is why the fix below emits an explicit `no output` token: after capture lands, H5 becomes testable instead of arguable. |
| H6 | The tail existed but was truncated/redacted at the hub-note layer | disproven for the burst path | The push note at `:445` formats no output variable at all — there is nothing downstream to truncate. (The no-change note does truncate its doors-tried list to 400 chars at `:438`, but that is agent rc provenance, not push stderr.) |

Net forensic answer: for any push executed by the burst runner, the missing stderr
is fully explained by H1 (proven, one line) — the data existed and was dropped.
For the rc125 half of the retry window, H2 (proven) applies: those attempts
ended at the door and never reached a push. H3 remains open only for pushes the
runner did not execute, and no code in this clone executes such a push.

## Sources

Reference date: the Study date line above (2026-12-11). Thresholds per
`tools/study_freshness_check.py:4-8,30,73-77`: tool/model/api <= 60 days,
method <= 2 years.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Git v2.56.1 release (push status vocabulary and broad rc1) | 2026-10-26 | https://github.com/git/git/releases/tag/v2.56.1 | tool (46 d) | git-push ref-status words; rc1 cannot classify alone (H5) |
| 2 | Python 3.15.3 release (subprocess capture surface `sh()` relies on) | 2026-12-08 | https://www.python.org/downloads/release/python-3153/ | tool (3 d) | `capture_output` returning stdout/stderr is the current stdlib contract at `burst/supervisor.py:122` (C1) |
| 3 | Azure Architecture Center, Retry Pattern | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/retry | method | Surface the final failure with its detail; retry transient faults only |
| 4 | Handling transient faults (Well-Architected guide) | 2026-08-17 | https://learn.microsoft.com/en-us/azure/well-architected/design-guides/handle-transient-faults | method | Classify by error signal before any retry; fail fast on terminal faults |
| 5 | git-push(1) manual, git 2.56.1 (read 2026-12-10) | 2026-12-10 | https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/git-push.adoc | method | `rejected` / `remote rejected` / `remote failure` definitions behind H5 and the P1-P9 classes |
| 6 | githooks(5) manual, git 2.56.1 (read 2026-12-10) | 2026-12-10 | https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/githooks.adoc | method | Which stage refused (local pre-push vs remote) is in the refusal text H1 drops |
| 7 | In-repo push, discard, door and sequencing sites (read 2026-12-11) | 2026-12-11 | `burst/supervisor.py:121-123,340-342,436-446,503,521`; `study/worker.py:188-194` | tool (today) | C1-C11: the primary measured evidence; H1, H2, H4, H6 verdicts |

Dated tally: 7 counted sources — 3 tool rows dated 2026-10-26 (46 d), 2026-12-08
(3 d) and 2026-12-11 (today), all inside the 60-day tool window; 4 method rows,
the method row dated 2026-08-17 (116 d) and three method rows read 2026-11-24 /
2026-12-10, all inside the 2-year method window.

## Foundational methods (not counted in the dated tally)

- Transient versus terminal is a property of the refusal text, not the return
  code: rc1 is used broadly for "some refs failed", so an rc125 agent-door code
  and a push rc1 are different surfaces that must never share one hypothesis
  (definitional, any age; anchored in sources 1 and 5 above).
- A captured-then-discarded output is indistinguishable from never-produced
  output to any downstream reader; the discriminating test is an explicit
  empty-output token at capture time, not a bigger log after the fact
  (definitional, any age).

## Ranked recipe: the smallest runner-side capture fix

### Criteria (stated before scoring, fit to this row's question)

| Criterion | Weight | What 10 means |
|---|---|---|
| Diagnosis gained | 40% | the next failure note alone names the failing stage/refusal |
| Minimality | 25% | fewest lines changed at the one discard site; no behaviour change |
| Leak / remote safety | 20% | no credential-bearing text on a board note (C12); no new remote load |
| Stability | 15% | retry/READY/SEEN behaviour unchanged until classification lands |

### Options scored

| Option | Diagnosis | Minimality | Safety | Stability | Weighted |
|---|---|---|---|---|---|
| A. Capture-tail at the push site only: keep `sh()` output, quote redacted last line in the existing note (winner) | 9 | 10 | 8 | 10 | 9.2 |
| B. Full prior winner: capture + classify P0-P9 + class-routed bounded retry (`studies/git29-push-failure-taxonomy-refresh-1210.md:198`) | 10 | 4 | 8 | 5 | 7.4 |
| C. Copy the study-lane shape wholescale (4 retries, tail in raised error) into the burst lane | 6 | 6 | 6 | 4 | 5.7 |
| D. Write full push output to the runner JSONL artifact only; hub note unchanged | 6 | 7 | 4 | 9 | 6.3 |
| E. Drop `-q` / push verbosely so more text exists | 1 | 8 | 3 | 9 | 4.4 |

Weighted = 0.40*Diagnosis + 0.25*Minimality + 0.20*Safety + 0.15*Stability.

**Winner: A (9.2) — do this first.** It removes the one proven loss point (H1)
with no retry or classification behaviour change, and it makes H5 testable via
an explicit `no output` token. B is the correct follow-on builder row (already
decided and measured by git29/git10), but it is not the smallest capture fix:
its classification table is dead code until A's tail exists. D hides the
evidence where hub readers cannot act on it first. E adds noise upstream of
the same discard and changes nothing downstream (C10 disproves its premise).

### Recipe (first item = do this first)

1. **Do this first — capture the tail at `burst/supervisor.py:443-446`.** Keep
   the variable `sh()` already returns; on failure quote its last non-empty
   line, redacted and truncated exactly as the pytest tail is treated at
   `:441,448` and the study lane does at `study/worker.py:194`:
   `prc, pout = sh(...)`, then
   `tail = [ln for ln in pout.strip().splitlines() if ln.strip()][-1:] or ['no output']`,
   note `the push of <branch> failed (rc <n>): <tail[0][:200]>`, `return 'error'`
   unchanged. Redact URL userinfo and local paths before quoting (C12).
   ~3 lines at 1 site; no new dependency; rc0 path (`:447-452`) untouched.
2. Reader rule, no code: an `rc125` beside `agent rc` / `doors tried` is a door
   stall-cut (`:159,437`), never a push result; only the `push of ... failed
   (rc <n>)` note carries a push rc. Apply when reading the B3/B4 window and
   any later retry chain.
3. Follow-on builder row (not this study): land prior winner B — classify the
   captured tail into P1-P9 and retry {P1, P6} bounded per git10's spacing —
   with test-first cases: stubbed `sh` returning a refusal tail asserts the
   tail and class in the note; empty output asserts the `no output` token;
   a credential-bearing URL asserts redaction; rc0 READY path unchanged.
   Check for that row: `python3 -m pytest -q tests/test_burst_push_failures.py`
   then the full suite.

### First executable step

Patch `burst/supervisor.py:443-446` per step 1 (test-first with a stubbed `sh`
case asserting the quoted tail, red before the patch, green after); check
`python3 -m pytest -q` green.

## Measurable check

Measured on the push-failure notes themselves (kit rule H08: metric + baseline
set before the fix's next cycle):

- rc-only push-failure note share = push-failure notes with no tail token /
  all push-failure notes. Baseline today: 1.0 by construction (1 of 1 burst
  discard sites, C3, counted 2026-12-11). Target: 0.0 for notes from the
  patched site within 14 days of step 1 landing.
- tail-present rate (quoted tail OR explicit `no output`) >= 0.99 over the
  first 20 push failures after the patch, whichever comes later than 14 days;
  every `no output` case is a confirmed H5 instance and must be counted, not
  dropped.
- rc125-as-push misreads = retry summaries stating a push rc of 125. Baseline:
  the B3/B4 window pattern (brief-cited, 2026-12-10 22:20-22:38Z). Target: 0;
  the reader rule in step 2 is the intervention, this count is its check.
- note length <= 200 chars after redaction on every quoted tail (C12 discipline,
  mirroring `burst/supervisor.py:441`).

How measured without a dashboard: count the note shapes on the board over the
window; the note format in step 1 is the measurement surface.

## Row note

- Prior work reused: `studies/push-failure-taxonomy-1210.md` (classes, discard
  finding, census constraint), `studies/git29-push-failure-taxonomy-refresh-1210.md`
  (P0-P9, winner B here), `studies/git10-push-retry-backoff-1210.md` (retry spacing
  for the follow-on), `studies/git41-landing-recovery-recipe-1210.md:29`,
  `tests/test_lander_fix_taxonomy.py:66-75`.
- Gap researched: the loss point for stderr (H1 proven at `burst/supervisor.py:443`
  vs seat-side H3), the rc125 door/push conflation in the 2026-12-10 22:20-22:38Z
  window (H2 proven from control-flow order `:436-446`), and the capture-only
  minimal fix ranked on its own.
- First executable builder step: step 1 above at `burst/supervisor.py:443-446`.
- Only file changed by this row: this study file.

## Check

Brief CHECK (verbatim from the row), run 2026-12-11 on this branch:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/push-failure-forensics-1210.md`
Output (2026-12-11, recorded after the run): `42` — exit 0; >=5 dated-source
rule carried by the Sources table (7 counted rows), 42 is the mechanical floor.

Freshness, run 2026-12-11:
`python3 tools/study_freshness_check.py studies/push-failure-forensics-1210.md --today 2026-12-11`
Output: `studies/push-failure-forensics-1210.md: dated=19 oldest=2026-08-17 reference=2026-12-11` — exit 0, no STALE lines.

Suite, run 2026-12-11 on this branch: `python3 -m pytest -q` — last line:
`4204 passed, 4 skipped, 206 xfailed` — exit 0.

READY burst/t_26121023423134d272 70c0392bdeb5
