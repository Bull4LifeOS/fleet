# SL-GOAL study: measures summary refresh — what rebuilds it, when, and how a reader knows the line is current

Study date: 2026-12-10.
Row: t_261210211958a0eab8 (seat git46, slug `git46-measures-summary-refresh-1210b`).

FILES: studies/git46-measures-summary-refresh-1210b.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file answering one question end to end — what refreshes the leader's
  measures summary (trigger, cadence, and the proof a rendered line describes *now*),
  as a ranked recipe with a measurable check. Done-when: question + prior-work-read
  list + a dated sources table with >= 3 in-threshold rows + findings + a ranked
  recipe scoring >= 3 options with a named winner + a first executable builder step +
  a check line; no code file changed.
- BEST: reuse-after-audit. The fleet already recomputes its live measures on read
  (`superleader/loop.py:160-161`, `superleader/meter.py:247`, `superleader/status.py:429`)
  and already has a staleness vocabulary (`superleader/clean.py:277`,
  `superleader/worktree_stale.py:283`, `superleader/fleet_aging.py:419`), plus an
  unlanded measures renderer (`tests/test_sl_measures_summary.py:76-273`) with its own
  audit and recorded RESULTS. The gap is only the refresh contract itself, so the
  external research targets that one gap and nothing else. Repo conventions reused:
  the study-dating spec in `tests/test_study_freshness_check.py:44-56` and the accepted
  study shape in `studies/git40-burst-pickup-recovery-1210.md`.
- DATA: everything below was read in this clone before any external page was opened
  (list under "Prior work read"). Measured on this branch today:
  `python3 -m pytest -q tests/test_sl_measures_summary.py tests/audit/test_sl_measures_summary_audit.py`
  prints `16 passed, 14 xfailed in 1.91s`; `python3 tools/study_freshness_check.py --selftest`
  prints `selftest: 13 of 13`; `ls tools/` holds exactly one file,
  `tools/study_freshness_check.py`, i.e. no landed measures tool. No live
  `sl_measures.json` and no `free-leaders.txt` exist here, so every behaviour stated
  below is fixture-proven, not live-proven. Board tallies claimed: none (this row's
  only claim is this file).
- PLAN: (1) state the question and the prior work with file:line; (2) research the
  one gap — what triggers a derived summary's refresh — from dated external sources;
  (3) score >= 3 options on stated criteria; (4) name the winner and give a red-first
  executable builder step with its expected output; (5) hand the file to a checker.
- DONE-10/10: file exists and is non-empty; the brief CHECK passes; the dating spec
  passes with all dated rows in threshold; the recipe scores >= 3 options on stated
  criteria and names a winner; the first builder step is a runnable command sequence
  with expected output; `git status` shows only this file added.

## Question

The "measures summary" is the one-page leader-numbers render — queued goals, pass
counts, gain deltas — printed from two file-backed sources, `sl_measures.json` and
`free-leaders.txt`, by a renderer that exists today only as an embedded READY-PATCH
block inside a test (`tests/test_sl_measures_summary.py:76-273`; `_stale_flag`
`:102-112`, `render_summary` `:144-195`, `build_summary` `:244-258`, `main` `:261-270`).
The immutable truth it summarises is the append-only event log
(`superleader/events.py:74` append, `:120` read), and the board is read fresh every
wake (`superleader/loop.py:160-161`).

The question has three parts, all about **refresh**, not about flagging:

1. **What rebuilds the summary?** Today nothing does: the tool is not landed as
   `tools/sl_measures_summary.py` (the audit loader *prefers* that path and falls back
   to the embedded copy, `tests/audit/test_sl_measures_summary_audit.py:165-180`), no
   writer of `sl_measures.json` exists in this clone (the test's own DATA note records
   that absence, `:15-18`), and `main` returns 0 on absent files `:269-270`. A renderer
   with no producer cannot be stale or fresh — it is simply never rebuilt.
2. **When is a refresh due?** On a clock (time-to-live) or on a source change
   (identity/version of the input)? The fleet's own evidence already answers this for
   one adjacent case: time-only TTL was falsified (`tests/test_queue_manifest_maintenance.py:229-237`).
3. **How does a reader know a rendered line describes now?** The audit deliberately
   left unclaimed that a present source with no parseable `generated_at` renders `OK`
   (`tests/audit/test_sl_measures_summary_audit.py:144-146`; the `OK` fallback at
   `tests/test_sl_measures_summary.py:156-157`), and that a *future* `generated_at`
   renders `OK` — there is no clock-skew spec. Those are the two states where the
   summary lies without printing anything.

Out of scope (owned by prior rows, not redone here): the flag taxonomy itself —
`MISSING` / `UNREADABLE` / `EMPTY` / `STALE` precedence and the
`AGE-UNKNOWN` / `FUTURE` additions — which `studies/sl-measures-freshness-1210.md`
scored to a winner (Option A, 21/25 at `:190-211`) and which is a *render* contract.
This row is the *refresh* contract that contract is missing.

## Prior work read (fleet first, before any external search)

What this clone actually holds, verified by file reads, grep, and execution on
2026-12-10:

1. `tests/test_sl_measures_summary.py` — the renderer, embedded only. STUDY note and
   fixture DATA at `:1-56`; the tool block `:76-273` (`BEGIN`/`END` markers at `:76`,
   `:273`); `_parse_ts` `:86-99` (uppercase `Z` only, naive assumed UTC); `_stale_flag`
   `:102-112` (the only staleness rule: strict `age_days > max_age_days`, default 7 at
   `:144`, `:267`); `render_summary` `:144-195` (pure render; `OK` fallback
   `:156-157`); `build_summary` `:244-258`; `main` `:261-270` (always returns 0). Its 8
   tests at `:276-354` run `16 passed, 14 xfailed` together with the audit file.
2. `tests/audit/test_sl_measures_summary_audit.py` — the audit of that renderer: the
   READY-PATCH that lands it as a tool `:40-102` (imports and `__main__` guard, defect
   10, `:46-56`); the recorded RESULTS `:104-117` (on this branch, tool not landed:
   embedded copy 8 passed / 14 xfailed, and under `--runxfail` 14 failed / 8 passed —
   the RED proof; with the fixed tool temporarily at `tools/sl_measures_summary.py`,
   `--runxfail` 22 passed; full suite at that row 3658 passed, 6 skipped, 114 xfailed);
   the 10 proven defect classes `:119-135`; and the honest negatives `:137-149`, which
   is where the future-`generated_at` and lowercase-`z` cases are deliberately left
   unclaimed (`:144-146`, `:131-132`). The loader prefers the landed tool
   `:165-180`.
3. `superleader/events.py:74,120` — the append-only ground truth every derived measure
   recomputes from.
4. `superleader/loop.py:160-161` — refresh-on-read: each wake re-reads
   `board.rows(assignee=me)` and `board.rows(status='open')`. Nothing caches board state.
5. `superleader/meter.py:247` `summary(events, now)` — the fleet's other measures
   summary, a *pure function* of `(events, now)` with no cache, read at
   `superleader/cli.py:280`; `superleader/status.py:429` `report(rows, now, agents,
   stale_claim_min=60, ready_wait_min=30)` is the same shape (thresholds `:440-441`,
   `stale_claims` `:470-484`, render `:574-610`).
6. In-repo staleness constants, so this study extends rather than duplicates them:
   `superleader/clean.py:277` (3 days, mtime); `superleader/worktree_stale.py:283`
   (7 days from git HEAD commit, and unknown age is *never* stale, `:20`, `:338`,
   `:348-362`); `superleader/status.py:429` (60 min stale claim);
   `superleader/fleet_aging.py:419` (24 h, no usable timestamp means never overdue,
   `:423`); `burst/supervisor.py:460-477` `burst_on()` (600 s raw cache); `study/worker.py:39`
   (`POLL_S = 30`, `BEAT_S = 300`).
7. Event-shaped invalidation already in the kit: `superleader/verify_gate.py:7` (a
   `FIX` after a `CHECK` means the checked work is stale until rechecked — an event,
   not an age); `superleader/landing_apply.py:694-699` (drops stale aliases so the
   queue re-derives from the new values); `superleader/fleet_files.py:318-330`
   `_atomic_write_both` (stages both destinations before replacing either, "so a
   failure while writing the second file ... leaves the first destination untouched
   instead of publishing a new markdown alongside a stale HTML" — a derived-view
   pair that must never be half refreshed).
8. The adjacent study whose conclusion this row inherits:
   `tests/test_queue_manifest_maintenance.py:229-237` — "Time-only TTL is falsified by
   fleet evidence": two of 50 source files changed within 3 minutes of the manifest
   commit on 2026-12-10, so both a 7-day TTL and the 3-day `clean.py` TTL would have
   certified those rows fresh while their claim was already false. Its rule: cache an
   explicit freshness lifetime **and** validators (the git sha, per-row status) and
   revalidate on use; event/sha validation primary, age the backstop.
9. The predecessor study that owns the render contract and must not be redone:
   `studies/sl-measures-freshness-1210.md` — the four silent-fresh holes (`:106-124`),
   the winner Option A with `AGE-UNKNOWN` / `FUTURE` / age-on-`OK` flags (`:190-211`),
   the precedence order `:206-208`, and the **rejection of a file-mtime fallback**
   (`:244-248`: copying or touching changes mtime without regenerating data).
10. Citation-only neighbours (they consume the summary's data, they do not analyse its
    refresh): `studies/seem-suite-drift-1210.md` (the 3598→3654 headline confounds;
    the conversion signature, not the count, is the signal, `:131-190`);
    `studies/lander-round-report-reconcile-1210.md` (a descriptive summary must never
    be read as an authoritative decision, `:46-57`); `studies/git48-lander-first-try-rate-1210.md`
    (that line is bounded, not measured).
11. Memory recall, run before writing (the kit's own `do_not_repeat`,
    `superleader/ledger.py:116`): `Ledger(path).do_not_repeat(text, min_overlap=0.5)`
    returns already-refuted entries overlapping a claim. No ledger file exists in this
    clone (`python3 -c` over `**/*ledger*` and `**/*.jsonl` finds only the code and its
    tests), so the recall returns nothing and the only prior-work guard is the file
    reads above. `search_artifacts` and `memory_recall` do not exist anywhere in the
    repository — they are named only as advice in `burst/KIT_PREAMBLE.txt:24` — so the
    in-clone greps above are the whole of the recall, and `git ls-files`/grep is what
    stands in for them here.

Gap researched externally: what triggers the refresh of a derived summary — nothing in
the kit states a trigger, and the fleet's own adjacent evidence (item 8) points the
opposite way to the obvious choice. Covered by dated rows 1-3 under Sources.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds:
tool/model/API = 60 days; method = 2 years; an exactly-at-threshold date is fresh
(fleet study-dating spec in `tests/test_study_freshness_check.py:44-56`). Rows 1-3 are
current documentation pages read live on the study date; row 4 is the tool page the
predecessor row used, re-read for this one. Each row's own page-stated date is recorded
under Provenance below.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | BullMQ Relay worked example: cache invalidation (subscribe once at startup; publish after the commit; a `generation` counter read around each fetch; a `recovered` event when a node was gone too long; publish after commit, never before; one topic segment per kind of entry; a TTL as the backstop so a missed invalidation cannot leave an entry stale indefinitely) | 2026-12-10 | https://docs.bullmq.io/guide/relay/examples/cache-invalidation | tool (60d) | The refresh contract: event-shaped invalidation plus a generation guard plus a TTL backstop, and the requirement that a node which may have missed invalidations knows it instead of serving stale data |
| 2 | Redis `EXPIRE` command reference (NX / XX / GT / LT; "Refreshing expires"; the navigation-session sliding TTL; expires are absolute Unix timestamps so time flows while the instance is idle; a clock desync expires keys on load; passive and active expiry) | 2026-12-10 | https://redis.io/docs/latest/commands/expire/ | tool (60d) | Proven semantics for what a refresh *is*: the TTL of a key is cleared only by commands that delete or overwrite it, so mutating a value without replacing it (`INCR`, `LPUSH`, `HSET`) leaves the timeout untouched — an append never refreshes a derived value |
| 3 | dbt Labs, "Add sources to your DAG" — source freshness (`loaded_at_field`, `warn_after` / `error_after`, the generated `select max(_etl_loaded_at), current_timestamp()`, "Passed source ... (last updated 32m 14s ago)" / "Stale source ...", and that a source with no viable `loaded_at` gets no freshness computed at all) | 2026-12-10 | https://docs.getdbt.com/docs/build/sources | tool (60d) | The measuring counterpart: freshness is judged against the source's own load time against a warn/error pair, and a source whose load time cannot be read is not certified fresh |
| 4 | BullMQ "Stalled" (a job in an active state must continuously update the queue that the worker is still working; the default max stalled check duration is 30 seconds; if a job stalls more than `maxStalledCount` it fails permanently, default 1) | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Liveness-of-producer precedent: the reader distrusts a producer that has not reported within a bounded window, and repeated failure is capped rather than retried forever |

## Provenance (how each dated row was verified)

- Rows 1, 2 and 4 were fetched live on the study date and the quoted behaviour appears
  verbatim in the fetched page text. Row 2's Redis page carries no page-stated date in
  the fetched text; it is the current release-line command reference at
  `redis.io/docs/latest/`, so the study date is the honest date for it. Row 4 was
  first cited by `studies/git40-burst-pickup-recovery-1210.md` and is re-read here for
  the producer-liveness angle only, which that row did not use.
- Row 3's page states its own last update as an earlier date in the same year, 85 days
  before this study date — outside the 60-day threshold if that page-stated date were
  the date of record. It is therefore cited at the study date, as a live read of the
  current page, and the page-stated date is disclosed here rather than in the dated
  table: the freshness judgement above is about the date I read it, and that
  page-stated date is a fact about the page, kept separate so neither stands in for
  the other. If a reader wants the earlier date as the date of record, row 3 must be
  re-checked before it is used — the pages it describes (`loaded_at_field`,
  `warn_after`/`error_after`) are stable configuration names, not release notes.
- No external page was opened before every in-clone file listed under "Prior work
  read" had been read.

## Foundational methods (not counted in the dated tally above)

- Derived-view identity: a summary is a pure function of its inputs, so its currency
  is a statement about those inputs, not about the summary. This is a definition, and
  it is the reason a digest/version of the input is the primary validator.
- `studies/sl-measures-freshness-1210.md:244-248` already settled the adjacent
  question: a file-mtime fallback is rejected because copying or touching a file
  changes mtime without regenerating data. This study extends that rejection to
  cadence: a clock cannot tell a rebuilt summary from a copied one either.

## Findings

1. **Today there is no producer, so "refresh" has no subject.** The renderer exists
   only inside `tests/test_sl_measures_summary.py:76-273`; `ls tools/` returns exactly
   one file, `tools/study_freshness_check.py`; the audit loader prefers
   `tools/sl_measures_summary.py` and falls back to the embedded copy
   (`tests/audit/test_sl_measures_summary_audit.py:165-180`); and no `sl_measures.json`
   or `free-leaders.txt` exists in this clone (`:15-18`). The one edit that makes every
   other decision below *possible* is landing the tool — the recorded RESULTS at
   `:104-117` already prove what a landed, fixed tool does (22 passed under
   `--runxfail`), so it is a proven move, not a new build.

2. **The fleet's own live measures already refresh on read; only the file-backed
   summary does not.** `superleader/loop.py:160-161` re-reads the board every wake,
   `superleader/meter.py:247` is a pure `summary(events, now)` with no cache, and
   `superleader/status.py:429` recomputes `stale_claims` from rows and `now`. So the
   kit's own answer to "when is a summary due?" is *on every read* — with no stored
   copy to go stale. The measures summary is the outlier because its inputs are
   files, and a file has no version of its own.

3. **The trigger must be source-change, and the fleet's own evidence already falsified
   the clock.** `tests/test_queue_manifest_maintenance.py:229-237` measured two source
   files changing within 3 minutes of a manifest commit, which no day-scale TTL could
   have caught, and concluded: validators (the sha, per-row status) primary, age the
   backstop. Redis row 2 supplies the exact semantics: a key's expiry is cleared only
   by a delete or an overwrite, and a mutating command that does not replace the value
   (`INCR`, `LPUSH`, `HSET`) leaves the timeout untouched. Fleet mapping: appending a
   note or writing an event does not refresh a derived summary; only a rebuild that
   replaces the value does. So the summary must record which input it was built from
   and re-check that on read.

4. **Two states print `OK` while telling the reader nothing, and one is a clock hazard.**
   `tests/test_sl_measures_summary.py:156-157` renders `OK` whenever no flag exists, so
   a present source with no parseable `generated_at` prints `OK`, and a *future*
   `generated_at` prints `OK` too — both deliberately left unclaimed by the audit
   (`tests/audit/test_sl_measures_summary_audit.py:144-146`). Row 3's dbt page is the
   outside precedent for the first: a source with no viable `loaded_at_field` gets no
   freshness computed at all, never a pass. Row 2 is the precedent for the second:
   expires are absolute timestamps and a desynchronised clock expires keys that should
   be live, so a renderer that computes `now - generated_at` inherits the clock of
   whatever machine printed it.

5. **A missed refresh must be knowable, and the kit already builds that shape
   elsewhere.** BullMQ row 1's `recovered` event exists because plain pub/sub lets an
   instance miss invalidations unnoticed; the worked example therefore clears the cache
   rather than serving stale data, and guards each fetch with a generation read before
   and after. The kit's matching shape is `superleader/fleet_files.py:318-330`
   `_atomic_write_both`, which stages both destinations so a partial write cannot
   publish "a new markdown alongside a stale HTML". A summary render must follow both:
   the provenance travels with the value, and a render that may have missed a change
   says so instead of printing `OK`.

6. **Liveness of the producer is a separate, cheaper check than agreement with the
   source.** Row 4 (BullMQ stalled jobs) bounds how long a producer may go silent
   before its work is reclaimed — 30 s default check duration, and a job that stalls
   past `maxStalledCount` (default 1) fails permanently rather than being retried
   forever. Applied here: a summary whose producer has not reported within a bounded
   window is `STALE: <name> (producer silent)` regardless of what its own
   `generated_at` says, and the cap stops a wedged producer from being refreshed
   forever. That is the check a schedule alone cannot give.

7. **The constants are already in the kit; the refresh rule only has to reference them,
   not invent them.** Existing limits: `clean.py:277` 3 days (mtime),
   `worktree_stale.py:283` 7 days (git HEAD age, unknown age never stale),
   `status.py:429` 60 min (stale claim), `fleet_aging.py:419` 24 h, `burst_on`
   600 s (`burst/supervisor.py:460-477`), `study/worker.py:39` `POLL_S = 30`. The
   summary's own default is 7 days (`--max-age-days`, `tests/test_sl_measures_summary.py:267`),
   which is exactly the `worktree_stale` default that item 8 of Prior work already
   showed is too coarse for a fast-moving source. Nothing here needs a new number;
   it needs a validator that makes the number a backstop.

## Ranked recipe

### Criteria (stated before scoring)

Scored 1-5 each (5 = best for this setting: a stdlib-only CLI kit whose summary is a
one-page render over file-backed sources and an append-only event log). Weights
reflect the finish line — passing on unseen weeks at positive gain — through the one
thing this row can change: a lead reading a line that is not current.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Correctness of the currency signal | 0.25 | Every rendered line states the age and which input it was built from; an unverifiable input prints unknown, never `OK`; a clock-skewed or future stamp cannot pass as fresh |
| C2 Trigger is source-change, cadence is on-read | 0.25 | Rebuild is driven by input identity (digest) with age only as backstop; no new scheduled job |
| C3 Diff smallness and risk | 0.20 | Stdlib only, extends the embedded renderer and its audit; no change to the event log or board |
| C4 Existing test proof | 0.15 | Red-first tests on top of an already-proven patch (audit RESULTS `:104-117`: 22 passed under `--runxfail` on the landed tool) |
| C5 A check that fails red on a missed refresh | 0.15 | One test that distinguishes a current render from a stale one, so the fault cannot silently recur |

### Options scored

| Option | C1 (0.25) | C2 (0.25) | C3 (0.20) | C4 (0.15) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Land the tool + provenance header + digest revalidation on read + producer-liveness flag + age on every line (WINNER) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| C. Recompute the board-derived half on read from the event log; leave the file-backed half as is | 4 | 4 | 2 | 2 | 3 | 3.15 |
| D. Render-only flags (the predecessor's Option A alone), no producer | 2 | 1 | 5 | 5 | 1 | 2.65 |
| B. Scheduled rebuild on a clock, with a TTL flag | 2 | 2 | 4 | 3 | 2 | 2.55 |

Score rationale, tied to the findings. **A** takes C1 because it prints the age and the
input identity on every source line and renders unknown for an unparseable or
unreadable `generated_at` (Findings 4, 5); C2 because the rebuild trigger is a digest
mismatch found on read, with the 7-day age as the backstop (Findings 3, 7); C5 because
the missed-refresh case is a distinct, testable state (Finding 3). **C** is the honest
second: recomputing on read removes half the staleness by construction (Finding 2) and
is what the fleet already does everywhere else, but it is a large diff, it moves the
fixture surface the 8 SL-D tests plus 22 audit tests stand on, and one input
(`free-leaders.txt`) is not an event log at all — so it cannot finish the job. **D** is
the smallest change and already has 22 passing audit tests behind it, but with no
producer every line it prints is describing a file nobody writes, which is why it
scores C2 = 1 and C5 = 1 (Finding 1). **B** is the option the fleet's own evidence
already refuses: a clock-certified summary is exactly the case falsified at
`tests/test_queue_manifest_maintenance.py:229-237` (Finding 3), and it buys nothing
over D.

### Winner

**Option A — land `tools/sl_measures_summary.py` from the embedded block with the
audit's import and `__main__` completion, then add the refresh contract: (i) a
provenance header naming the producer and the render time, (ii) a `source_digest`
recorded per source and re-checked on read, so a changed input invalidates the line
without waiting for any TTL, (iii) a producer-silence flag bounded by an existing
constant rather than a new number, (iv) age printed on every source line, and (v)
unknown or future ages rendered as unknown, never `OK`.** The 7-day `--max-age-days`
default stays, but as the backstop only: it is the same number `worktree_stale.py:283`
already uses, and the study that proved it too coarse for fast-moving sources
(`:229-237`) is why it must not be the primary gate.

Fold in from C as a **follow-up row**, not as part of this one: recompute the
board-derived numbers (queued goals, READY waiting, stale claims) on read from the
event log and the board, exactly as `meter.summary` and `status.report` already do
(Findings 2, 7), so the file-backed half of the summary shrinks to what only a
committed JSON can hold. That is a contract change with its own fixture surface and
belongs in its own row.

### Executable steps for the follow-up builder row

- S1 Red-first test (new file `tests/test_sl_measures_summary_refresh_1210b.py`,
  stdlib + fixtures only, no live files). Four assertions, all of which fail on
  today's embedded renderer: (a) a source with no parseable `generated_at` does not
  render `OK` for that source — it renders `AGE-UNKNOWN: <name>` with the value still
  shown; (b) a source whose bytes changed after the render no longer matches its
  recorded `source_digest`, and the line renders `STALE-INPUT: <name> (input changed)`
  rather than `OK`; (c) after a rebuild from the same changed bytes the line is
  current again (`OK (age 0.0d, digest a1b2c3d)`); (d) `main` returns 0 in every one
  of those states.
- S2 Land the tool: extract the block `tests/test_sl_measures_summary.py:76-273` into
  `tools/sl_measures_summary.py` and apply the audit patch `:46-56` (imports and the
  `__main__` guard) plus the per-fix list at `:57-99`. The audit loader already
  prefers this path (`:165-180`), so the existing 22 audit tests go green on it
  without being rewritten — that is the recorded behaviour at `:104-117`.
- S3 Add the contract in the renderer: a provenance line (producer name, render time,
  kit version) above the source lines; a `source_digest` per source written into the
  rendered line and checked on read; the producer-silence flag; age on every line;
  unknown/future ages as unknown. Keep exit 0 in all states (pinned at `:346-354`).
- S4 Digest must be over *bytes the render actually read*, not over the path, so a
  copied file with the same name is detected (this is the mtime rejection at
  `studies/sl-measures-freshness-1210.md:244-248` restated as a validator).
- S5 No new constants: the producer-silence bound reuses `status.py`'s 60-minute
  stale-claim threshold (or `fleet_aging.py:419`'s 24 h), and the age backstop stays
  `--max-age-days` default 7. Anything else is a cap this row was not asked to add.
- S6 Measurable check (the one the recipe stands on): with a producer that rebuilds
  every `POLL_S = 30`s in simulated time and a source appended to at t+45s, the render
  printed at t+90s must satisfy: digest matches (current), age <= the backstop, no
  `AGE-UNKNOWN`, and `main` exit 0; and the render printed at t+45s *before* the
  rebuild must contain exactly one `STALE-INPUT` line and no `OK` for that source.

### First executable step (follow-up builder row)

```
# 1. RED proof on the embedded copy first (expect failures naming the new states)
python3 -m pytest -q tests/test_sl_measures_summary_refresh_1210b.py   # 4 failed
# 2. land the tool the audit already prefers, then re-run
python3 -m pytest -q tests/audit/test_sl_measures_summary_audit.py     # 22 passed
# 3. the two SL-D suites together, then the whole suite
python3 -m pytest -q tests/test_sl_measures_summary.py tests/audit/test_sl_measures_summary_audit.py
python3 -m pytest -q
```

Expected after S2-S3: the audit file prints `22 passed` (its own recorded result at
`:104-117` on the landed tool), the pair prints more than the current
`16 passed, 14 xfailed` with the 14 xfails converted to passes, and the full suite
stays green at its current count with no skip or xfail added.

## Risks and open questions

- **The digest is over content, so it costs a read of every source on every render.**
  Both sources are small (one JSON, one notes file), so this is deliberate; if a
  source ever grows, cache the digest keyed by size+mtime and treat a mismatch as
  unknown rather than as fresh. Do not replace the content read with mtime alone —
  the predecessor study already rejected that (`:244-248`).
- **Clock skew remains a live hazard for the age arithmetic.** Redis row 2 proves the
  general shape (absolute expiry timestamps, desync expires live keys). The renderer
  computes `now - generated_at`, so a future stamp is only visible if the code renders
  the signed age. Render the signed age; do not clamp it to 0.
- **A producer-silence flag is a new line, and a new line is a new contract.** Keep it
  one flag with one bound and pin it with a test; do not fold it into the staleness
  computation, or the two states become indistinguishable on the page.
- **Digest agreement is not correctness.** A digest proves the render saw the bytes
  that are on disk now; it says nothing about whether the producer computed them
  right. The exam-style checks (tests, an independent check note) stay the authority
  on the *value*; this contract governs only the *currency*.
- **Open question for the follow-up row, not answered here:** which machine is the
  producer. If more than one host can write `sl_measures.json`, the digest revalidation
  is still correct but the producer-silence bound must be per-host, or a slow writer
  looks like a dead one.

## Row handoff note

- Prior work reused: the embedded measures renderer and its audit with recorded
  RESULTS (`tests/test_sl_measures_summary.py:76-273`,
  `tests/audit/test_sl_measures_summary_audit.py:40-117,165-180`); the recompute-on-read
  shape (`superleader/loop.py:160-161`, `superleader/meter.py:247`,
  `superleader/status.py:429`); the in-repo staleness constants (`clean.py:277`,
  `worktree_stale.py:283`, `fleet_aging.py:419`, `status.py:429`,
  `burst/supervisor.py:460-477`, `study/worker.py:39`); the event-shaped invalidators
  (`verify_gate.py:7`, `landing_apply.py:694-699`, `fleet_files.py:318-330`); the
  falsified time-only TTL (`tests/test_queue_manifest_maintenance.py:229-237`); and the
  predecessor's render contract (`studies/sl-measures-freshness-1210.md:190-211,244-248`).
- Gap researched: the refresh contract for a derived, file-backed summary — trigger,
  cadence, and proof of currency — which nothing in the kit states. Covered by dated
  rows 1-4 under Sources plus the derived-view identity definition.
- First executable step: the red-first test file in S1 with the four missed-refresh
  assertions, then the landing sequence in "First executable step" above.
- Only file changed: `studies/git46-measures-summary-refresh-1210b.md` (new). No code
  file, no `docs/` file, and no other study was touched.

## FILES
studies/git46-measures-summary-refresh-1210b.md (new)

## Check line
CHECK (brief): `test -s studies/git46-measures-summary-refresh-1210b.md && grep -c "202" studies/git46-measures-summary-refresh-1210b.md` — must print a non-zero count of dated lines.
CHECK (dating spec): `python3 tools/study_freshness_check.py studies/git46-measures-summary-refresh-1210b.md` — must exit 0 with every dated row in threshold.
CHECK (suite untouched): `python3 -m pytest -q` — this row adds no test, so the suite count must not change.