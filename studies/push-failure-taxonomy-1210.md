# Burst push-failure taxonomy: rc patterns, missing stderr, retry paths

Study date: 2026-12-10. Row: t_261210145045bbadc4 (git1). Topic: burst
push-failure taxonomy (rc1 patterns, missing stderr, retry paths).

## Question

When the burst supervisor's `git push` fails, what can be known from the
evidence it records, which failure classes actually exist behind that
evidence, and what is the smallest change that makes each future failure
classifiable and (where safe) retryable without re-running the whole
agent turn?

## Prior work read (named)

- `burst/supervisor.py:121-123` — `sh()` already captures combined
  stdout+stderr and returns `(returncode, output)`. The data exists.
- `burst/supervisor.py:440-446` — the burst push: combined output is
  discarded (`prc, _ = sh(...)`); on failure the board note is only
  `the push of <branch> failed (rc <n>)`, then `return 'error'`. No
  stderr tail, no push-level retry, no rc special-casing.
- `burst/supervisor.py:440-441,442,448` — contrast inside the same
  function: pytest output tail is kept and quoted (160 chars) in SEEN
  and RED notes. The push is the one step whose output is dropped.
- `burst/supervisor.py:503,521` — the only retry today is at row level:
  a row is tried at most twice per FIX (`tries.get(k, 0) < 2`), re-running
  the whole agent turn (agent + commit + tests + push), not a push retry.
- `study/worker.py:56-60` — the study lane's `sh()` raises with
  `(stderr or stdout)[-300:]` on failure.
- `study/worker.py:188-194` — the study lane's push precedent: 4
  attempts, `sleep(5*(i+1))` between, final error carries
  `stderr[-200:]`. Proven in-repo shape, but it retries every class.
- `superleader/landing_apply.py:243-247,248-270` — best in-repo
  pattern for a failing git step: combined output kept in
  `stdout`/`stderr`/`returncode` fields on the decision record.
  That is for merge, not push; the shape is reusable.
- `superleader/landing_apply.py:822-844` — merge-failure handling that
  quotes the combined output and aborts cleanly; the same discipline
  (keep output, classify, do not retry terminal causes) applies to push.
- `tests/test_lander_census.py:19-26,60-66` — recomputed census over
  172 sent-back burst branches (see Board evidence). Its category
  list has no push-failure category at all.
- `tests/test_lander_round_report.py:20-28,44-52` — per-row
  rounds/grounds/verdict reporting exists for board exports; its
  fixtures are synthetic/hand-counted, labelled so.
- `tests/test_study_freshness_check.py:5-9,46-56` — dated-source
  rules for studies (this file's Sources section follows them:
  tool sources <=60 days, method sources <=2 years).
- `skills/superleader/evals/scenarios_hard/06-guard-blocks-push.md:5,13-15`
  — a local pre-push guard can refuse a valid push; the fix is to
  change what the check protects, red-then-green, never bypass it.
- `docs/howto/landing.md:80-95` — SEEN/READY/FIX note protocol the
  push result feeds; a push failure produces none of them, so the
  row reads as unexplained `error`.
- `burst/KIT_PREAMBLE.txt` rules H06 (do what the refusal names;
  push the sha) and S02 (same step failed 3+ times: read the error,
  never retry blindly) — both presuppose the refusal text is visible.

No `studies/` directory existed in this clone at the start of this row,
and no round-1/2 study files (`sl-goal-studies`, `sl-goal-studies2`) or
round-3 study files (`lander-fix-taxonomy`, `ready-proof-quality`) are
present here; the substitutes above are the prior work actually
available. Other worktrees holding studies were read for the
ready-proof-quality and lander-census-refresh topics; neither covers
push failures, so the gap below stands.

## Board evidence

Only tallies actually read are quoted. Board notes themselves are
not in this repo; nothing below is extrapolated from them.

- 2026-12-10 (this row's receipt): 1 sent-back note for this row —
  `FIX: changed files outside the brief's FILES:
  studies/push-failure-taxonomy-1210.md [burst_lander round 1]`.
  This is a lander file-scope rejection, not a push failure; it is
  recorded here only so the two failure kinds are not conflated.
- Census snapshot in `tests/test_lander_census.py:22-24,63-65`
  (recomputed there, sum re-verified for this study: 20+4+1+14+2+131
  = 172): 172 examined sent-back branches — files-outside-FILES 20,
  empty-diff 4, leak-home/user 1 (primary), leak-email 14 (primary),
  other-send-back 2, no-send-back-evidence 131. Leak flags independent
  of primary category: home/user 2, email 15, both 1. Push-failure
  category: 0 of 172, because the classifier has no such category —
  push failures are invisible to it, not absent. Leak counts matter:
  15 email-flagged branches (1 of which is also home/user-flagged)
  mean raw command stderr must not be pasted onto a board note
  unredacted.
- Code tallies from this clone (grep, 2026-12-10): 1 burst push call
  site (`burst/supervisor.py:443`), 1 output-discard site (same
  line), 0 push-level retry loops in `burst/`, 1 push-level retry
  precedent in the fleet repo (`study/worker.py:188-194`).
- Gap, stated plainly: no round-by-round (1-6) push-failure counts
  or timestamps exist in any file in this clone. The root cause of
  past rc=1 pushes is unknowable from here — the output that would
  distinguish transport, hook, and auth causes was discarded at
  `burst/supervisor.py:443`. Any taxonomy of historical pushes
  beyond "rc printed, stderr missing" would be invented.

## Findings: the taxonomy

`git push` reports almost everything on stderr and uses rc=1 for
"some refs failed" broadly; rc alone cannot classify. Classes are
therefore defined by stderr signals, which the fix in the recipe
captures first. Retryable means: repeating the identical push can
plausibly succeed unchanged.

| Class | Name | Stderr signal (examples) | Retry identical push? |
|---|---|---|---|
| P0 | success | rc 0 | n/a |
| P1 | transient transport | `Connection refused/reset`, `Could not resolve host`, `timed out`, `early EOF`, `RPC failed; curl` | yes, bounded backoff |
| P2 | remote hook / server rejection | `pre-receive hook declined`, `push protection`, `GH001` large file, `remote: error` | no — fix the cause |
| P3 | refspec / branch rules | `non-fast-forward`, `protected branch`, force-update rejected by rules | no — fix the ref/rules |
| P4 | auth | `Permission denied (publickey)`, `401`/`403`, `Repository not found` (ambiguous: private repo + wrong credential) | no — fix credential, escalate |
| P5 | local pre-push hook/guard | hook path/name printed, guard's own refusal text | no — fix check red-then-green (scenario 06) |
| P6 | timeout / signal kill | subprocess timeout (600 s default via `sh`), negative rc (signal) | once, then stop |
| P7 | unknown rc=1, stderr dropped | `the push of <branch> failed (rc 1)` with no tail — the only class observable today | unknowable |

Findings:

1. P7 is dominant by construction, not by measurement: 100% of
   burst push failures recorded at `burst/supervisor.py:443-446`
   land in P7 because the discriminating output is thrown away
   there, one line after `sh()` returned it (`:121-123`).
2. The current retry path is the most expensive possible one:
   row-level re-try (`:503`, max 2 per FIX) re-runs agent,
   commit, and the full test suite to retry a network operation
   that takes seconds. For P1 that is pure waste; for P2-P5 it
   deterministically fails the same way (rule S02 violation: same
   step, no new evidence, retry anyway).
3. The study lane proves the cheap shape exists in-repo
   (`study/worker.py:188-194`): bounded attempts, stderr tail in
   the error. Its flaw for burst is retrying every class equally —
   hammering a rejecting hook (P2) or bad credential (P4) four
   times teaches nothing and delays the real fix.
4. `-q` on the push (`:443`) suppresses progress output but not
   errors; stderr still carries the refusal text. Keeping `-q`
   and capturing the tail is sufficient — no verbose flag needed.
5. Board-note safety is a real constraint, not polish: the census
   counted 15 email-flagged and 2 home/user-flagged branches among
   172. Push stderr can contain credential-bearing URLs and local
   paths, so the captured tail needs redaction (strip URL
   userinfo, truncate like the pytest tail at `:441,448`) before
   it goes on a board note.
6. Classification must be substring-based and conservative:
   unknown stderr stays P7 (fail fast, note carries the tail for a
   human/lead to classify), never defaults to retry. Retry only
   P1 (and P6 once). This matches the transient-vs-terminal split
   in the method sources below.

## Sources

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| `burst/supervisor.py` (sh, push site, row retry) | 2026-12-10 | commit `491f63a`, lines `:121-123,440-446,503,521` | tool, fresh (<=60 d) |
| `study/worker.py` (sh + push retry precedent) | 2026-12-10 | commit `f71563a`, lines `:56-60,188-194` | tool, fresh (<=60 d) |
| `superleader/landing_apply.py` (kept stdout/stderr/returncode) | 2026-12-10 | commit `f21e043`, lines `:243-270,822-844` | tool, fresh (<=60 d) |
| `tests/test_lander_census.py` (172-branch census) | 2026-12-10 | commit `61e5190`, lines `:19-26,60-66` | tool, fresh (<=60 d) |
| `tests/test_study_freshness_check.py` (dated-source rules) | 2026-12-10 | commit `77a391d`, lines `:5-9,46-56` | tool, fresh (<=60 d) |
| `skills/.../06-guard-blocks-push.md` (pre-push guard) | 2026-12-08 | commit `6951e6a`, lines `:5,13-15` | tool, fresh (<=60 d) |
| Azure Architecture Center, Retry Pattern | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/retry | method, fresh (<=2 y) |
| Azure Architecture Center, Circuit Breaker Pattern | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker | method, fresh (<=2 y) |
| Azure Architecture Center, Throttling Pattern | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling | method, fresh (<=2 y) |
| Handling transient faults (Well-Architected guide) | 2026-08-17 | https://learn.microsoft.com/en-us/azure/well-architected/design-guides/handle-transient-faults | method, fresh (<=2 y) |
| Python 3.15.3 release | 2026-12-08 | https://www.python.org/downloads/release/python-3153/ | tool, fresh (<=60 d) |
| Git source release v2.56.1 | 2026-10-26 | https://git-scm.com/ (identifier v2.56.1) | tool, fresh (<=60 d) |
| `git-push` manual (reference only) | 2026-06-29 | https://git-scm.com/docs/git-push | tool, reference only, outside the 60-day tool window, not counted toward the 5 |

Counted toward the >=5 threshold: 12 sources (9 tool dated 2026-12-10,
2026-12-08 or 2026-10-26, all after 2026-10-11; 4 method dated
2026-11-24 / 2026-08-17, all after 2024-12-10). The `git-push`
manual line is reference-only and is not counted.

What the sources decide here: retry only transient faults, with
exponential backoff + jitter and a finite attempt count; classify
by error signal before retrying; log each attempt and surface the
final failure with its detail; stop and fail fast on non-transient
faults instead of amplifying load on the remote (retry-storm /
throttling guidance); a circuit-breaker posture (stop after repeated
same-class failures) maps to rule S02.

## Ranked recipe

Scored 0-10 per criterion; weighted Diagnosis 30%, Seat-time
saved 30%, Safety (leak/remote load) 20%, Simplicity 20%.

| Option | Diagnosis | Seat-time | Safety | Simplicity | Weighted |
|---|---|---|---|---|---|
| A. Capture + classify + bounded retry in `burst/supervisor.py` (winner) | 9 | 8 | 7 | 6 | 7.7 |
| C. Copy study-lane 4-attempt retry-all (`study/worker.py:188-194`) | 7 | 5 | 6 | 8 | 6.4 |
| B. Capture-only: keep redacted stderr tail in the note, no retry/classify | 8 | 2 | 7 | 9 | 6.2 |
| D. Drop burst push; defer to lander | 3 | 4 | 5 | 2 | 3.5 |

Winner: **A**. It is B's capture plus P1/P6-only bounded retry
(3 attempts, 5 s / 10 s / 20 s + jitter, mirroring the study
lane's spacing), fail-fast with class + redacted tail for
P2-P5/P7. C retries terminal classes (P2 hook refusals, P4 auth)
pointlessly; B leaves the expensive row-level rerun (`:503`)
as the only recovery for plain network blips; D breaks the
SEEN/READY-on-pushed-sha flow (`docs/howto/landing.md:80-95`)
for no measured gain.

Recipe for the builder row (from A):

1. Test-first (TDD): new `tests/test_burst_push_failures.py`
   loading `burst/supervisor.py` by path — the pattern already
   used at `tests/test_kit_preamble_prompt.py:6-11` — with `sh`
   stubbed. Cases: P1 stderr retried then succeeds; P2 stderr
   fails fast with class in the note; P7 unknown fails fast;
   credential-bearing URL in stderr is redacted in the note;
   rc0 path unchanged (READY note as today).
2. In `burst/supervisor.py:443-446`: keep the returned output,
   take a tail (last non-empty line, <=200 chars after redaction,
   like `study/worker.py:59,194`), classify by substring into
   P1-P7, retry {P1, P6} up to 3 attempts with backoff+jitter,
   else one note: `push of <branch> failed (rc <n>, class P<k>):
   <tail>` and `return 'error'` as today.
3. Check: `python3 -m pytest -q tests/test_burst_push_failures.py`
   green, then full `python3 -m pytest -q` green. No new
   dependency, no network in tests (stubbed `sh`).

## Row note

- Prior work reused: `burst/supervisor.py:121-123,440-446,503,521`,
  `study/worker.py:56-60,188-194`,
  `superleader/landing_apply.py:243-270,822-844`,
  `tests/test_lander_census.py:19-26,60-66`,
  `tests/test_study_freshness_check.py:5-9,46-56`, scenario 06.
- Gap researched: historical push root causes are unrecoverable
  (stderr discarded at `burst/supervisor.py:443`; no round 1-6
  push tallies in this clone); the taxonomy above is therefore
  signal-based (P1-P7) from the manual + method sources, with P7
  as the measured present state. First captures under option A
  are what will finally populate real per-class counts.
- First executable builder step: write
  `tests/test_burst_push_failures.py` (load-by-path, stubbed `sh`,
  cases in recipe step 1), watch it fail red, then implement
  recipe step 2 in `burst/supervisor.py:443-446`; check
  `python3 -m pytest -q tests/test_burst_push_failures.py`.
