# SL-RESEARCH r2 Q8 MERGE-QUEUE: fail-fast checks, batch bisect, load-flaky tests green alone

Research cutoff: 2026-12-18. Every source below was published or revised from 2026-10-18 through 2026-12-18, inclusive. Products were not run; no vendor sign-up or paid trial was used.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q8: how current merge queues and agent landers keep a batch fast — fail-fast static checks first, speculative or bisecting batches, and a flaky or load-timed-out test that is green alone — and what they measure. Deliver one document with at least five primary sources in the stated 60-day window, each with a working URL, a page-supported date, a two-line mechanism, and a source-quoted number or an explicit absence; one line per source saying which part of the LANDER-LEAN build row it changes and how (or "nothing new for us"); ending with a three-line "Take first" naming one mechanism and why.
- **BEST:** Prefer recent engineering blogs, release notes, and repo commits with explicit batch mechanics, fail-fast ordering, bisect/retry behavior, and measured queue latency or merge rates over general CI advice. Separate what the queue does to the batch from what CI does to one PR, and quote each measured number from its own source rather than comparing sources.
- **DATA:** The brief fixes the inclusive source window at 2026-10-18 through 2026-12-18 and forbids paid product runs. Sources older than 2026-10-18 count only when a newer source names them as still state of the art, and I say so where that applies. The named landing code (`superleader/landing_queue.py`, `superleader/land_gate.py`, `burst/`) is read only for the per-source implication line; this row edits no code.
- **PLAN:** Search for dated primary sources on merge-queue batching, fail-fast static checks first, speculative/bisecting batches, and isolated flaky-test handling; open each URL and verify its visible date, mechanism, and exact measurement; retain one source per mechanism area; write one design-implication line per source; independently re-check sources and diff; run the full test suite; commit only `docs/research/sl-q8.md`.
- **DONE-10/10:** At least five eligible sources each have a working URL, page-supported date in the window, two-line mechanism, exact quoted measurement or an explicit absence, one-line LANDER-LEAN implication; "Take first" names one mechanism and why in three lines; independent checks re-read the diff and a random source sample; `python3 -m pytest -q` passes; only `docs/research/sl-q8.md` is committed by this row.

## Our baseline for the design mappings

`superleader/land_gate.py:110-159` decides land/hold purely positionally (a READY must exist, no FIX after it, sha prefix match, and a SEEN before it) and records no numbers; `superleader/landing_process.py:647-775` works one row at a time — merge newest main, run the row's suite, then decide — with a per-row fail-fast order and a counts record (landed / send_back / conflict / hold / error / total, `:389-401`) but no timings; `superleader/landing_queue.py:376,480` is strict FIFO with a manual insert as the only reorder; `superleader/landing_runner.py:3-7` runs the suite once, so a flaky or load-timed-out test is an ordinary send_back; `superleader/landing_bisect.py:495-507` already implements `find_bad` (halving, at most `ceil(log2(n)) + 1` checks per `:40-42`) but has no production caller; `superleader/landing_verify.py:16-21` re-runs the suite on main after a land and rolls the merge back when main fails. The open gap is therefore not the algorithm — it is that nothing in the landing path runs a failed check alone, reruns in place, keeps a queue position across a retry, labels a flake, or records seconds.

## Sources

### 1. Trunk — run the skipped jobs before the pull request enters the merge queue (Run Before Queue)

- **URL:** https://docs.trunk.io/changelog/2026-11-20-dynamic-ci-run-before-queue.md
- **Date:** 2026-11-20 (the changelog index at https://docs.trunk.io/changelog lists this entry under "November 20, 2026").
- **Mechanism:** A readiness gate runs before the batch takes a PR: the PR is held "Not Ready", the jobs that Dynamic CI skipped are started on the PR's head commit, and the PR is admitted to the queue once they have started.  \
  This turns the fail-fast static checks into a pre-queue step, so a PR whose checks fail has never taken a batch slot: "Dynamic CI can now run skipped jobs on the head commit before a pull request enters the merge queue, so fewer pull requests get evicted."
- **Measured:** **No measured result reported** on the entry page for eviction or batch size; the only stated scope is "Run Before Queue is in beta."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** Add a pre-enqueue readiness state to `landing_process.py` that runs the cheap static checks on a row's tip before it is enqueued, so a row that cannot pass them never occupies a FIFO slot (`landing_queue.py:376`) or evicts a batch, while `land_gate.py` keeps its READY/FIX/SEEN decision unchanged.

### 2. Trunk — re-run just the failed checks and keep the pull request's place in the queue

- **URL:** https://docs.trunk.io/changelog/2026-11-30-merge-queue-rerun-failed-checks.md
- **Date:** 2026-11-30 (the changelog index at https://docs.trunk.io/changelog lists this entry under "November 30, 2026").
- **Mechanism:** The queue itself handles one PR's failed job without restarting the batch: jobs known to be flaky are named, and when they fail the queue re-runs only those jobs — automatically or by hand — in place.  \
  The PR keeps its position: "Flaky job? Trunk can now re-run just the failed jobs and keep the pull request's place in the queue," and automatic re-runs apply "even for the first pull request in the queue, which otherwise fails at once."
- **Measured:** **No measured result reported** for retries or queue position on the entry page; the entries on the index page for the same dates carry no numbers either.
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** In `landing_runner.py` / `landing_process.py`, on a failed suite rerun only the failed test or step once, in place, keeping the row's queue position; a failure that passes on rerun is marked flaky and the row continues, and the counts at `landing_process.py:389-401` gain flaky-retry fields instead of another send_back.

### 3. Trunk — Dynamic CI schedules only the jobs a push needs, with the merge queue as the safety net

- **URL:** https://trunk.io/blog/introducing-dynamic-ci
- **Date:** 2026-12-09 (the post header shows "December 9, 2026").
- **Mechanism:** A planner job analyzes what changed, what already ran on the PR, and what those jobs caught in the past, then decides what runs now; only the failed job reruns on the next push, and everything skips once a job has passed and nothing relevant changed.  \
  The merge queue guarantees that "all required jobs are executed before anything merges into main", and a false skip feeds back into the planner; the worked example is that "On commit b, only the failed `playwright-tests` reruns."
- **Measured:** "Cut your CI bill by up to 80%"; one customer is "on track to save over $300,000 a year in compute costs by skipping CI jobs they didn't need to run" and the author's own team is "saving over $70,000 a year"; the motivation is "customers with only 7 engineers generating the CI volume that would historically have been driven by 100."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** In `landing_process.py`, run only the checks a row's diff can affect (the check files it touched) and keep the full suite as the guaranteed pre-merge step, so a comment-only re-push does not rerun the whole suite; a skipped check that would have failed becomes a board note, not a silent hole.

### 4. arXiv:2612.14604 — a merged fix is confirmed by later runs, not by one pass

- **URL:** https://arxiv.org/abs/2612.14604
- **Date:** 2026-12-09 (v1; the abstract page shows "Submitted on 9 Dec 2026").
- **Mechanism:** A production system diagnoses each failing end-to-end test, opens a PR only for confident diagnoses, and confirms a merged fix by a statistical rule that requires the test to pass enough later runs without its original error.  \
  The rule is the anti-flake mechanism: one pass after a fix is treated as weak evidence for an intermittent test, and only repeated clean runs confirm the repair.
- **Measured:** "The rule confirmed 154 fixes, 18 failed again, and 48 still need more runs." out of merged PRs addressing "220 distinct failures"; "For the fixes whose test ran at least 100 more times, the original error returned within these runs for 3.0%."; "The median share of runs that the test did not pass fell from 5.8% before the merge to 1.6% after."; "Diagnosis cost 3.30 USD per run, and repair 20.96 USD per merged pull request."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** Extend `landing_verify.py:16-21` (the post-land rerun already in place) into the confirmation rule: a flaky-suspect row closes only after N clean reruns, so a single green run can never release it; record pass-alone rate per test, which turns send_back into a measurement.

### 5. Buildkite — show the agent which failed tests are known flakes, and scope the retry

- **URL:** https://buildkite.com/resources/changelog/451-helping-agents-get-from-red-to-green/
- **Date:** 2026-12-14 (the changelog entry header shows "December 14, 2026").
- **Mechanism:** Failure summaries group failed tests under their job, drop tests that already passed on retry, and attach each remaining test's flaky-test labels and execution counts, so an agent can tell a new real failure from a known flake before retrying.  \
  Retrying is then scoped to the failed job: "With the new `retries` toolset, an agent gets the tools and scopes it needs to inspect a failed job and retry it," instead of full build write access.
- **Measured:** **No measured result reported** for flake labeling or scoped retries on the entry; the page's only numeral is a product version — "These CLI changes are in v3.74.0."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** Have `landing_process.py` carry per-test flaky labels and execution counts out of the rerun in source 2, so the FIX note names a real failure with its counts and the rerun stays scoped to the failing job rather than the whole suite.

### 6. arXiv:2611.06950 — spend the CI budget on the riskiest commits first

- **URL:** https://arxiv.org/abs/2611.06950
- **Date:** 2026-11-03 (v1; the abstract page shows "Submitted on 3 Nov 2026").
- **Mechanism:** Each commit is scored for risk from git history and code-graph features before heavy tests or AI review run, so the fixed budget goes to the riskiest commits first and low-risk commits skip the expensive suite.  \
  A static call-graph selector carries the same idea to test level: "A static call-graph selector runs about 8% of a test suite while including a test written for the fix in 85% of 67 fix commits."
- **Measured:** "On 155 open-source projects in 11 languages, a single cross-language model trained on other projects ranks commits so that heavy testing of the riskiest 20% covers 49-64% of bug-introducing commits depending on the language, against 20% for random selection and 40-55% for testing the biggest change first."; "In 20 Java projects the gain at a 20% budget is 15.1 points (64.6% vs 49.5%, 95% interval +11.6 to +18.4), and the model wins in 19 of the 20 projects."; the authors state "no CI minutes were measured."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** Order the batch's checks by risk in `landing_process.py` — recent failure history of the files a row touched first, full suite only for high-risk rows — since the selection buys coverage, not just speed, but treat the measured gain as bug-coverage gain, not minutes.

### 7. arXiv:2612.17523 — decide whether to scan, not which rules

- **URL:** https://arxiv.org/abs/2612.17523
- **Date:** 2026-12-10 (v1; the abstract page shows "Submitted on 10 Dec 2026").
- **Mechanism:** A cost study of selecting static-analysis rules per change on CI-sized hardware, separating the fixed cost of a scan that selection cannot remove from what a skipped check would have caught.  \
  The conclusion is that selection pays when it decides whether to run a tool at all: "Selection pays off when it decides whether to scan, not which rules to execute," and the selector should sit off the commit path — "missed the warnings of 66 to 92 of these 350 commits and saved 74 to 101 seconds per commit, with no model call at commit time."
- **Measured:** "The median duration for a full scan was 1.8 minutes per commit, with 47.5% of that time representing a fixed cost that rule selection cannot eliminate."; "reduce scan time by 49.7% through rule selection, but by 87.1% by deciding whether to run each tool at all."; per-rule LLM selection did worse than whole-tool decisions ("205 versus 125 of 350 commits with warnings").
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** When the batch skips checks (source 3), decide at check-family granularity by measured fixed cost and keep the decision off every commit's critical path; a per-test selector on our fleet's suite would cost more than it saves at our sizes.

### 8. arXiv:2611.00667 — the longest builds hold most of CI time and are predictable

- **URL:** https://arxiv.org/abs/2611.00667
- **Date:** 2026-10-31 (v1; the abstract page shows "Submitted on 31 Oct 2026").
- **Mechanism:** A measurement study of GitHub Actions builds that separates the long tail of builds, which consumes most CI time, and shows that build history plus workflow structure predict it before execution.  \
  This is the metrics answer for the row: latency lives in the upper tail, and the tail is estimable from the same features a lander already sees.
- **Measured:** "We study 269,930 GitHub Actions builds from 107 open-source ML projects."; "The top 18% longest builds account for 80.30% of total build time and fail in 39.09% of cases."; "the best model (XGBoost) reaches an F1-score of 0.775, compared with 0.682 for the baseline, and an AUC-ROC of 0.955."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** Make the LANDER-LEAN measurement set the tail: per-step seconds (already written by `land_tests/run_steps.py`), plus the existing counts at `landing_process.py:389-401`, so batch speed is judged by the slowest rows and the failure-heavy ones, not the average.

### 9. GitLab 19.7 — steer agents to the merge train, and cache one clone across a wide batch

- **URL:** https://docs.gitlab.com/releases/19/gitlab-19-7-released/
- **Date:** 2026-12-17 (the page opens "On December 17, 2026, GitLab 19.7 was released with the following features.").
- **Mechanism:** Two batch mechanisms in one release: the MCP `accept_merge_request` tool "suggests the merge train instead of an immediate merge when an auto-merge strategy fails on a project with merge trains", pushing agent merges into the serialized train; and a caching proxy fetches each new commit once and serves local-disk clones to every job in a wide pipeline.  \
  The clone cache is the batch-setup analog: "Up to 1,024 jobs cloned the same new commit at once, with no failures."
- **Measured:** "Cached clones took about 97% less time: about two seconds instead of 72."; "Clone and fetch traffic dropped by up to 95% for our design partners."
- **Consequence for `LANDER-LEAN t_2612180123036e1f55`:** For a multi-row batch in `landing_process.py`, share one merge base and one environment across rows (serialize the risky ones) instead of rebuilding the merge from main per row, and route agent-initiated merges at the queue rather than a direct merge of main.

Batch bisection is the one area with no new in-window source: the same changelog index carries "Merge Queue: Skip Redundant Bisection Tests" under October 6, 2026 and "Independent Concurrency for Batch Bisection" under January 7, 2026, both outside the window, so neither is counted as a source here, and no arXiv or blog post in the window adds to batch bisection. Our own `landing_bisect.py` therefore stands unwired against the newest public work; the implication for LANDER-LEAN is to finish wiring the bisect we already have (its `find_bad` halving, at most `ceil(log2(n)) + 1` checks per `landing_bisect.py:40-42`) rather than import a new algorithm.

## Take first

**In-place rerun of a failed check, keeping the row's queue position** — when a row's suite fails, rerun the failing test or step alone first: land if it passes alone with the rest unchanged, send_back only if it fails alone.  \
It is the newest mechanism with dated shipping evidence in this window (the queue re-runs failed jobs "without resubmitting it or losing its place in the queue", 2026-11-30) and it converts our dominant waste — a flaky or load-timed-out test waking a human for a re-push — into one recorded run.  \
It adds no new rule to the gate, because a test that fails alone still sends the row back, and every rerun is counted (pass-alone rate, extra seconds) so the next two mechanisms — pre-queue fail-fast readiness, then wiring the existing `landing_bisect.py` — are built on our own numbers.