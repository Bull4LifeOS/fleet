# Push retry backoff policy for the burst push: how long to wait, and which classes to wait on

Study date: 2026-12-10. Row: t_2612102047109fa0e0 (seat git10). Topic: SL-GOAL study — push
retry backoff, the git10 replacement for cycle 41. Deliverable is this one new file under
`studies/`; no existing file, `docs/` or other study is edited.

## STUDY note (FIRST-GO: written before the first edit on this row)

- ASKS: the row's brief asks for a dated-source study to a ranked recipe on a new slug, and
  nothing else. So the question is the one the recipe must answer.
- BEST: the strongest agent seat planning a small, measured change on one push call site; the
  study itself is the deliverable, so the best work is one measurable decision with evidence.
- DATA: this clone holds one push call site with no retry, one backoff loop in another lane,
  one published push-failure taxonomy study, and zero push-failure traces — the stdout that
  would classify a historical failure was discarded (`burst/supervisor.py:443`). The gap is
  the backoff policy itself: no attempt count, base delay, multiplier, jitter shape or
  per-class budget has ever been measured here.
- PLAN: read what exists (done below) -> research only the gap (jitter shapes, published
  back-off policies) -> measure the candidate policies on a synthetic blackout grid, stdlib
  only -> rank options on the measured numbers -> hand a follow-up builder row one recipe
  with a test that pins the delays.
- DONE-10/10: file exists on the branch with READY <branch> <sha>, dated sources (>=3) inside
  the freshness windows, a ranked recipe, a check that runs, and every number quoted here is
  the output of a command in this file.

## Question

When the burst supervisor's `git push` fails (`burst/supervisor.py:443-446`), how long should
it wait before it pushes again — how many attempts, what base delay, what multiplier, what
jitter, and for which failure classes — to recover a transient transport fault without
spending the row's seat on a fault that will never clear?

The one rule that decides it, and the one this study measures: **a retry must never be able to
fire inside the outage it is waiting for (a floor on the wait), and must never be able to
fire in the same second as another row's retry for the same cause (a spread on the wait) —
and it must not exist at all for a class that will not clear.**

## Prior work read (named, before any external research)

- `studies/push-failure-taxonomy-1210.md:1-238` (2026-12-10) — the prior study on this exact
  subject. Its taxonomy P0-P7 (transient transport, remote hook, refspec, auth, local guard,
  timeout, unknown) is kept whole and is the base of this study. Its recipe already said
  "3 attempts, 5 s / 10 s / 20 s + jitter" with no measurement behind those numbers, and
  named `study/worker.py:188-194` as the in-repo precedent. This study measures that number
  and changes it.
- `burst/supervisor.py:121-122` — `sh(cmd, cwd=None, timeout=600, env=None)`: the 600 s
  default that bounds a hung push and makes the timeout class (P6) its own case.
- `burst/supervisor.py:443-446` — the push: `prc, _ = sh([...'git','push','-q','-f',...])`,
  one attempt, the returned output discarded, then `hub.note('the push of %s failed (rc %s)')`
  and `return 'error'`. Read in this clone at commit `491f63a` on 2026-12-10.
- `burst/supervisor.py:31-39` — `AGENT_S = 60 * 60`, `TEST_S = 10 * 60`: a row turn is one
  hour and pytest may already take ten minutes of it, so the push retry budget has to be
  small against that and not spend the row's start deadline.
- `burst/supervisor.py:503,521` — the only recovery path today is row-level: a row is retried
  at most twice per FIX, re-running the agent, commit and full test suite.
- `study/worker.py:186-194` — the repo's only backoff loop, read at commit `f71563a` on
  2026-12-10: 4 attempts, `time.sleep(5 * (i + 1))` (5/10/15/20 s), no jitter, retries every
  class alike, error carries `stderr[-200:]`.
- `superleader/landing_apply.py:243-270` — the house pattern for a failing git step: keep
  `stdout`/`stderr`/`returncode` on the record. The capture part is settled; the backoff is
  not, and that is the only thing this study decides.
- `skills/superleader/evals/scenarios_hard/06-guard-blocks-push.md:5,13-15` — a local
  pre-push guard can refuse a valid push; a retry must not be the answer to it.
- `tools/study_freshness_check.py` (read on 2026-12-10) — the windows this file's Sources
  must sit inside: tool/model/API <= 60 days, method <= 2 years.
- Kit rules the recipe has to hold: S02 (same step failed 3+ times with no new evidence —
  read the error, never retry blindly), H06 (do what a refusal names), H08 (no metric, no
  baseline — set both).

No push-failure trace, timestamp or per-round tally exists anywhere in this clone: the
stdout that would classify a failure is thrown away at `burst/supervisor.py:443`. So the
base rates below are synthetic, and the first P1 captures under the recipe are what will
finally make the blackout distribution measurable.

## Measurement (synthetic, stdlib only, no network, seed 20261210)

Model, stated so it can be attacked: one push attempt costs `ATT_S = 1.0` s and fails while
the outage lasts; an attempt that starts at `t` succeeds iff `t >= D`; `N = 8` rows share one
cause (one Git host), so a fleet-wide blip fails them all at `t = 0`; for terminal classes
(P2-P5, P7) nothing ever succeeds, so the only difference between policies is seconds burned.
P6 (the 600 s `sh` timeout) is bounded by that timeout, not by the backoff below, and is
handled as one retry in the recipe. `D` spans 2/4/8/12/20/45 s; `D > 20` is where a cause is
no longer plausibly a transport blip.

```python
#!/usr/bin/env python3
"""Measure push-retry backoff policies for a fleet push step (this study's evidence).

Why this exists: studies/git10-push-retry-backoff-1210.md ranks retry policies, and a
ranking with no measurement is a guess (kit rule H08: no metric, no baseline). This script
simulates the burst push (burst/supervisor.py:443) under a transient blackout and reports
recovery, wasted seat-time, and retry-collision for each policy. Stdlib only, no network.

Model (stated so a reviewer can attack it):
- one push attempt costs ATT_S = 1.0 s of remote time, then fails while the outage lasts;
- an attempt that starts at t succeeds iff t >= D (D = blackout seconds);
- N = 8 rows share one cause (one Git host), so they all fail at t = 0 together;
- terminal classes (P2-P5, P7) never succeed; only seconds-to-failure differ;
- P6 (sh timeout) is out of scope here: it is bounded by sh(timeout=600) at
  burst/supervisor.py:121-122 and retried at most once, not by the backoff below.
"""
import random
import statistics

ATT_S = 1.0
SEED = 20261210
TRIALS = 200
NROWS = 8


def policy(name, sleeps, attempts, jitter):
    """sleeps[i] is the deterministic cap before retry i+1;
    jitter None|'full'|'equal'|'envoy'|'grpc' picks the spread over that cap."""
    return {'name': name, 'sleeps': sleeps, 'attempts': attempts, 'jitter': jitter}


POLICIES = [
    policy('T0 no push retry (today, burst/supervisor.py:443)', [], 1, None),
    policy('L1 linear 5/10/15/20 no jitter (study/worker.py:186-194)', [5, 10, 15, 20], 4, None),
    policy('E2J exp 2/4/8 full jitter, 3 att', [2, 4, 8], 3, 'full'),
    policy('E2  exp 2/4/8 no jitter, 3 att', [2, 4, 8], 3, None),
    policy('EJ exp 4/8/16 equal jitter, 3 att', [4, 8, 16], 3, 'equal'),
    policy('EJ3 exp 4/8 equal jitter, 3 att', [4, 8], 3, 'equal'),
    policy('ENV exp 4/8/16 random(cap,1.5cap) (Envoy), 3 att', [4, 8, 16], 3, 'envoy'),
    policy('ENV4 exp 4/8/16 random(cap,1.5cap) (Envoy), 4 att', [4, 8, 16], 4, 'envoy'),
    policy('GRP exp 4/8/16 +/-20% (gRPC), 3 att', [4, 8, 16], 3, 'grpc'),
    policy('E5J exp 5/10/20 full jitter, 3 attempts', [5, 10, 20], 3, 'full'),
    policy('F10 fixed 10 s no jitter, 3 attempts', [10, 10, 10], 3, None),
]

BLACKOUTS = [2, 4, 8, 12, 20, 45]


def delay(p, i, rng):
    """the sleep actually taken before retry i (0-based), under the policy's jitter shape."""
    cap = p['sleeps'][i]
    mode = p['jitter']
    if mode is None:
        return float(cap)
    if mode == 'full':                    # AWS SDK: exponential backoff with full jitter
        return rng.uniform(0.0, cap)
    if mode == 'equal':                   # equal jitter: never shorter than half the cap
        return cap * 0.5 + rng.uniform(0.0, cap * 0.5)
    if mode == 'envoy':                   # Envoy RetryBackOff: random(cap, cap*1.5)
        return rng.uniform(cap, cap * 1.5)
    if mode == 'grpc':                    # gRPC A6: cap +/- 20%
        return rng.uniform(cap * 0.8, cap * 1.2)
    raise ValueError(mode)


def run_once(p, d, rng):
    """return (landed, seconds_elapsed, attempt_start_times)."""
    t = 0.0
    starts = [t]
    for i in range(p['attempts'] - 1):
        t += ATT_S + delay(p, i, rng)
        starts.append(t)
    return (starts[-1] >= d, t + ATT_S, starts)


def measure():
    rng = random.Random(SEED)
    rows = []
    for p in POLICIES:
        rec = {'name': p['name'], 'attempts': p['attempts'], 'recovery': {}, 'mean_ok_s': {}, 'fail_s': None}
        for d in BLACKOUTS:
            ok_t = []
            landed = 0
            for _ in range(TRIALS):
                did, t, _ = run_once(p, d, rng)
                if did:
                    landed += 1
                    ok_t.append(t)
            rec['recovery'][d] = landed / TRIALS
            rec['mean_ok_s'][d] = round(statistics.mean(ok_t), 1) if ok_t else None
        # terminal fault (P2-P5/P7): nothing ever succeeds, so the row loses this many seconds,
# and a retried class (P1) either recovers or loses its whole sleep budget.
        JITTER_MAX = {None: 1.0, 'full': 1.0, 'equal': 1.0, 'envoy': 1.5, 'grpc': 1.2}
        JITTER_MIN = {None: 1.0, 'full': 0.0, 'equal': 0.5, 'envoy': 1.0, 'grpc': 0.8}
        sleeps = [p['sleeps'][i] for i in range(p['attempts'] - 1)]
        rec['min_wait_s'] = round(sum(s * JITTER_MIN[p['jitter']] for s in sleeps), 1)
        rec['max_wait_s'] = round(sum(s * JITTER_MAX[p['jitter']] for s in sleeps), 1)
        rec['fail_s'] = round(ATT_S * p['attempts'] + sum(sleeps), 1)
        rows.append(rec)
    return rows


def collision():
    """NROWS rows that fail at t=0 together: how spread are their retries?"""
    out = []
    for p in POLICIES:
        rng = random.Random(SEED + 1)
        firsts, allstarts = [], []
        for _row in range(NROWS):
            _, _, starts = run_once(p, 1e9, rng)          # never recovers: pure scheduling
            firsts.append(round(starts[1] if len(starts) > 1 else 0.0, 2))
            allstarts.extend(round(s, 1) for s in starts)
        busiest = max(sum(1 for s in allstarts if b <= s < b + 1) for b in range(0, int(max(allstarts)) + 1))
        out.append({'name': p['name'], 'distinct_first_retries': len(set(firsts)),
                    'mean_first_retry_s': round(statistics.mean(firsts), 1),
                    'spread_s': round(statistics.pstdev(firsts), 1),
                    'peak_starts_in_1s': busiest})
    return out


if __name__ == '__main__':
    print('seed=%d trials=%d rows_when_fleet_wide=%d attempt_s=%s' % (SEED, TRIALS, NROWS, ATT_S))
    print()
    print('%-52s %-4s %s' % ('policy', 'att', 'recovery by blackout D (s) -> ' +
                            ' '.join(str(d) for d in BLACKOUTS)))
    for r in measure():
        print('%-52s %-4d %s' % (r['name'], r['attempts'],
                                ' '.join('%4.0f%%' % (100 * r['recovery'][d]) for d in BLACKOUTS)))
    print()
    print('%-52s %-8s %-8s %-8s %s' % ('policy', 'min_wait', 'max_wait', 'terminal_s',
                                       'mean seconds to land, by D'))
    for r in measure():
        print('%-52s %-8.1f %-8.1f %-8.1f %s' % (r['name'], r['min_wait_s'], r['max_wait_s'],
                                                 r['fail_s'],
                                                 ' '.join('%s' % (r['mean_ok_s'][d] if r['mean_ok_s'][d] is not None else '-')
                                                         for d in BLACKOUTS)))
    print()
    print('%-52s %-9s %-8s %-8s %s' % ('policy', '1st_retry', 'distinct', 'spread_s', 'peak/1s'))
    for c in collision():
        print('%-52s %-9.1f %-8d %-8.1f %d' % (c['name'], c['mean_first_retry_s'],
                                               c['distinct_first_retries'], c['spread_s'],
                                               c['peak_starts_in_1s']))
```

Re-measure with: save the block above as `push_backoff_sim.py` and run
`python3 push_backoff_sim.py`. The output below is what this study quotes; it is the real
stdout from seed 20261210, trials 200, measured on 2026-12-10:

```
seed=20261210 trials=200 rows_when_fleet_wide=8 attempt_s=1.0

policy                                               att  recovery by blackout D (s) -> 2 4 8 12 20 45
T0 no push retry (today, burst/supervisor.py:443)    1       0%    0%    0%    0%    0%    0%
L1 linear 5/10/15/20 no jitter (study/worker.py:186-194) 4     100%  100%  100%  100%  100%    0%
E2J exp 2/4/8 full jitter, 3 att                     3     100%   79%    0%    0%    0%    0%
E2  exp 2/4/8 no jitter, 3 att                       3     100%  100%  100%    0%    0%    0%
EJ exp 4/8/16 equal jitter, 3 att                    3     100%  100%  100%   24%    0%    0%
EJ3 exp 4/8 equal jitter, 3 att                      3     100%  100%  100%   27%    0%    0%
ENV exp 4/8/16 random(cap,1.5cap) (Envoy), 3 att     3     100%  100%  100%  100%    0%    0%
ENV4 exp 4/8/16 random(cap,1.5cap) (Envoy), 4 att    4     100%  100%  100%  100%  100%    0%
GRP exp 4/8/16 +/-20% (gRPC), 3 att                  3     100%  100%  100%   98%    0%    0%
E5J exp 5/10/20 full jitter, 3 attempts              3     100%   92%   65%   20%    0%    0%
F10 fixed 10 s no jitter, 3 attempts                 3     100%  100%  100%  100%  100%    0%

policy                                               min_wait max_wait terminal_s mean seconds to land, by D
T0 no push retry (today, burst/supervisor.py:443)    0.0      0.0      1.0      - - - - - -
L1 linear 5/10/15/20 no jitter (study/worker.py:186-194) 30.0     30.0     34.0     34.0 34.0 34.0 34.0 34.0 -
E2J exp 2/4/8 full jitter, 3 att                     0.0      6.0      9.0      5.9 6.4 - - - -
E2  exp 2/4/8 no jitter, 3 att                       6.0      6.0      9.0      9.0 9.0 9.0 - - -
EJ exp 4/8/16 equal jitter, 3 att                    6.0      12.0     15.0     11.9 11.8 12.0 13.7 - -
EJ3 exp 4/8 equal jitter, 3 att                      6.0      12.0     15.0     12.0 11.9 12.1 13.6 - -
ENV exp 4/8/16 random(cap,1.5cap) (Envoy), 3 att     12.0     18.0     15.0     17.9 18.1 18.0 18.1 - -
ENV4 exp 4/8/16 random(cap,1.5cap) (Envoy), 4 att    28.0     42.0     32.0     39.3 39.3 38.9 39.1 39.2 -
GRP exp 4/8/16 +/-20% (gRPC), 3 att                  9.6      14.4     15.0     14.9 15.1 15.0 15.0 - -
E5J exp 5/10/20 full jitter, 3 attempts              0.0      15.0     18.0     10.7 10.7 12.6 14.7 - -
F10 fixed 10 s no jitter, 3 attempts                 20.0     20.0     23.0     23.0 23.0 23.0 23.0 23.0 -

policy                                               1st_retry distinct spread_s peak/1s
T0 no push retry (today, burst/supervisor.py:443)    0.0       1        0.0      8
L1 linear 5/10/15/20 no jitter (study/worker.py:186-194) 6.0       1        0.0      8
E2J exp 2/4/8 full jitter, 3 att                     1.9       8        0.5      8
E2  exp 2/4/8 no jitter, 3 att                       3.0       1        0.0      8
EJ exp 4/8/16 equal jitter, 3 att                    3.9       8        0.5      8
EJ3 exp 4/8 equal jitter, 3 att                      3.9       8        0.5      8
ENV exp 4/8/16 random(cap,1.5cap) (Envoy), 3 att     5.9       8        0.5      8
ENV4 exp 4/8/16 random(cap,1.5cap) (Envoy), 4 att    5.8       8        0.5      8
GRP exp 4/8/16 +/-20% (gRPC), 3 att                  4.9       8        0.4      8
E5J exp 5/10/20 full jitter, 3 attempts              3.1       8        1.3      8
F10 fixed 10 s no jitter, 3 attempts                 11.0      1        0.0      8
```

## Findings (measured, not asserted)

1. **Today's single attempt recovers nothing.** `T0` — one push, no retry, which is exactly
   `burst/supervisor.py:443` — lands 0% at every blackout length. Every transient blip today
   costs the row the expensive path (`:503,521` re-runs agent, commit and pytest). This is
   the baseline, and it is the worst one measured.
2. **The repo's only backoff works and collides.** `L1` (linear 5/10/15/20, no jitter,
   `study/worker.py:186-194`) recovers 100% through D=20 s, but with 8 rows in one blip all
   8 retry on the same second (`distinct_first_retries 1`, `spread_s 0.0`). No jitter is not
   a neutral choice: it is a synchronised retry aimed at one recovering host, and if the same
   loop were pointed at a terminal class it burns 34 s per push before the note appears.
3. **Full jitter wastes attempts when the caps are short.** AWS's documented shape is
   "exponential backoff with full jitter", and with caps 2/4/8 it recovers 79% at D=4 and 0%
   at D=8 in the run above. The same caps with the jitter removed recover 100% at D=8, and
   equal jitter (a floor at half the cap) on caps 4/8 also recovers 100% at D=8 — the
   difference is the floor: full jitter's minimum wait is 0 s, so a retry can start inside
   the outage it is waiting for. This is the trap in "5 s / 10 s / 20 s + jitter" from the
   prior study: at those caps full jitter recovers only 65% at D=8.
4. **A floor plus a spread is the measured best at 3 attempts.** Caps 4/8 with Envoy's
   documented spread `random(interval, interval * 1.5)` recover 100% through D=12, 100% at
   D=8, keep all 8 rows on 8 distinct first retries (`spread_s 0.5`), and bound the total
   sleep to 12-18 s. gRPC's `cap * 0.8-1.2` on the same caps is a close second (98% at
   D=12, 9.6-14.4 s). Equal jitter on 4/8/16 gets 100% at D=8 but only 24% at D=12.
5. **A 4th attempt buys a range nobody should buy.** `ENV4` (caps 4/8/16, 4 attempts)
   extends coverage to 100% at D=20 for 28-42 s of sleep and 39.2 s mean time to land,
   against 12-18 s and 18.1 s for the 3-attempt winner. Nothing in this clone says how long
   a real P1 outage lasts, so the choice is a cost decision, not a coverage claim: 28-42 s
   of seat on a row that the row-level path (`:503,521`) can already retry whole, against
   the same 100% recovery through D=12 for a third of the wait.
6. **Scoping is cheaper than any schedule.** The only reason the 12-18 s budget is safe is
   that it is spent on one class. P1 (transient transport) is retried; P6 (timeout) once; P2
   remote hook, P3 refspec rules, P4 auth, P5 local guard and P7 unknown get zero retries,
   which is 0 s of seat on a fault that repeating cannot fix.
7. **The board note is the other half of the fix, and it is not this row's change.** The
   taxonomy study already put the capture step first; this study only supplies the number
   that decides the delay, so the recipe below reuses its P1-P7 classes as given.

## Ranked recipe

### Criteria (stated before scoring)

| Criterion | Weight | Why |
|---|---|---|
| Recovery on the transient class (measured at D<=12) | 30% | a push that retries but cannot land is waste |
| Wasted seat-time per terminal fault (measured) | 25% | a retry aimed at a hook refusal or a credential burns the row for nothing |
| Fleet spread (measured distinct first retries of 8) | 20% | 8 rows against one recovering host must not retry in the same second |
| Simplicity of the diff | 15% | one call site, no new dependency, stdlib only |
| Safety (remote load, credential leak) | 10% | bounded attempts, redacted tail, no load amplification |

### Options scored

| Option | Recovery 30% | Waste 25% | Spread 20% | Simple 15% | Safe 10% | Weighted |
|---|---|---|---|---|---|---|
| A. per-class scope + P1 caps 4/8, Envoy spread, P6 one 5 s retry | 10 | 10 | 8 | 6 | 9 | **8.90** |
| B. copy `study/worker.py:186-194`: 4 attempts, linear 5/10/15/20, retry every class | 10 | 3 | 1 | 10 | 5 | 5.95 |
| C. the published recipe's schedule: 3 attempts, 5/10/20 + full jitter, retry every class | 4 | 4 | 8 | 7 | 6 | 5.45 |
| D. no push retry (today's `burst/supervisor.py:443`) | 0 | 10 | 1 | 10 | 10 | 5.20 |
| E. 3 attempts, exp 2/4/8 + full jitter, retry every class | 1 | 4 | 8 | 7 | 6 | 4.55 |

Recovery, waste and spread are read from the measurement above; simplicity and safety are
judgement, labelled. Arithmetic: A = 10*.30 + 10*.25 + 8*.20 + 6*.15 + 9*.10 = 8.90.

### Winner: A

Retry **only** P1 (transient transport), with **2 retries, caps 4 s and 8 s, delay drawn
from `random(cap, cap * 1.5)`**, i.e. 3 attempts in total and a sleep budget bounded at
12-18 s. P6 (the 600 s `sh` timeout) retries **once, after a fixed 5 s**, because one row's
stuck connection needs a fresh attempt, not a spread. P2, P3, P4, P5 and P7 are **never**
retried: fail fast, note the class, quote the redacted tail.

Why not the others, from the same table: B has the best coverage but zero spread and 34 s of
waste on a class it should not touch; C is the schedule this study replaces — full jitter at
those caps recovers only 65% at D=8, and it still spends 18 s on terminal faults; D is the
measured 0% baseline; E recovers 0% at D=8 because its minimum wait is zero.

### Executable steps for the follow-up builder row (from A)

1. Test-first, per the prior study's shape: new `tests/test_burst_push_failures.py`, loading
   `burst/supervisor.py` by path as `tests/test_kit_preamble_prompt.py:6-11` does, with `sh`
   stubbed and `time.sleep`/`random` recorded.
2. In `burst/supervisor.py:443-446`: keep the output `sh` already returns (`:121-123`), take
   a tail (last non-empty line, <=200 chars, userinfo stripped from any URL, as
   `study/worker.py:59,194` does), classify the class by the P1-P7 signals of
   `studies/push-failure-taxonomy-1210.md:107-117`; for P1 push up to 3 attempts with
   `sleep = random.uniform(4.0, 6.0)` then `random.uniform(8.0, 12.0)`; for P6 one retry after
   `sleep(5)`; otherwise one note `push of <branch> failed (rc <n>, class P<k>): <tail>` and
   `return 'error'` as today.
3. Check, exactly and in order: `python3 -m pytest -q tests/test_burst_push_failures.py`
   green, then full `python3 -m pytest -q` green. No new dependency, no network in tests.

### First executable step (follow-up builder row)

Write the four test cases that pin the schedule before the edit, in this order, and watch
them fail red: (1) a P1 stderr (`fatal: unable to access ... Connection reset`) is pushed
3 times and the recorded sleeps lie in `[4.0, 6.0]` and `[8.0, 12.0]`; (2) a P2 stderr
(`pre-receive hook declined`) is pushed exactly once with class and tail in the note and no
sleep; (3) a P4 stderr with a credential-bearing URL has that URL's userinfo stripped from
the note; (4) the rc0 path still writes `READY <branch> <sha>` unchanged, and P6 is pushed
exactly twice with one sleep of 5 s.

## Risks and open questions

- The blackout grid is synthetic. No push stderr exists in this clone to fit it, so D is
  assumed, not measured; the recipe's first captures are what turn it into data. If the first
  week of P1 captures shows most recoveries at D in (12, 20], the honest next step is the
  4th attempt (`ENV4`, 28-42 s), not a bigger first cap — and that is a new decision, not a
  tuning knob for this one.
- The model charges every attempt `ATT_S = 1.0` s and treats the start of an attempt as the
  success test. A push that hangs mid-transfer (P6) is bounded by `sh(timeout=600)` and is
  not modelled here; the recipe keeps it at one retry, which the 600 s timeout also caps.
- Retrying is safe here because a force-push to a branch ref is idempotent (the Azure retry
  pattern's idempotency caveat). A row that pushed and then failed to report still left the
  commit on the remote; the follow-up row should keep the note honest about that.
- No real numbers exist for how often each P class fires. Until the capture lands, the
  "recovery 30%" weight is a judgement about which failure would hurt most, not a measured
  frequency.

## Foundational and undated references (read, deliberately not counted)

These are outside this file's freshness windows or carry no date at all, so they are not
counted toward the dated-source tally; they are listed so the reader can check them.

- AWS SDK retry behaviour, "Error retries and exponential backoff in AWS" —
  https://docs.aws.amazon.com/general/latest/gr/api-retries.html. Read for the full-jitter
  and adaptive-mode shapes and the retry quota; the page carries no publish or update date in
  its HTML, so it is a reference, not a dated source.
- gRPC proposal A6, client-side retries —
  https://github.com/grpc/proposal/blob/master/A6-client-retries.md (last commit touching the
  file 2024-08-29, older than the 2-year method window): "Jitter of plus or minus 0.2 is
  applied to the backoff delay", which the +/-20% option above copies.
- AWS Architecture Blog, "Exponential Backoff And Jitter" (2018) — the origin of the full
  jitter recommendation; outside the method window by years, still the reason shape matters.
- `git-push` manual — https://git-scm.com/docs/git-push: refusal text goes to stderr and
  rc=1 covers "some refs failed" broadly, which is why classification is substring-based.

## Sources

Dated sources, all inside the freshness windows of `tools/study_freshness_check.py`: every
tool/model/API row is at most 60 days older than this study's date and every method row at
most 2 years older. In-repo files are tool sources dated the day they were read in this
clone, with the commit they were read at.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Envoy route v3 RetryPolicy / RetryBackOff API docs, shipped in Envoy v1.40.2 | 2026-10-27 | https://www.envoyproxy.io/docs/envoy/latest/api-v3/config/route/v3/route_components.proto (release published 2026-10-27) | api, fresh (44 d) | the winning spread: "jitter is added ... the interval is decided by taking random(interval, interval * 1.5)", exponential back-off with base_interval/max_interval |
| 2 | Git v2.98.0-rc1 release notes (git/git) | 2026-12-07 | https://github.com/git/git/releases (feed updated 2026-12-07) | tool, fresh (3 d) | the operation being retried; pushes in play are post-2.55 behaviour, refusal text is on stderr with a broad rc=1 |
| 3 | `burst/supervisor.py` (sh default 600 s, the push site, row-level retry) | 2026-12-10 | commit `491f63a`, lines `:121-122,443-446,503,521` | tool, fresh (0 d) | today's zero-retry baseline and the 600 s bound on P6 |
| 4 | `study/worker.py` (the only in-repo backoff loop) | 2026-12-10 | commit `f71563a`, lines `:186-194` | tool, fresh (0 d) | the existing linear 5/10/15/20 shape option B copies |
| 5 | `studies/push-failure-taxonomy-1210.md` (the P0-P7 taxonomy this study builds on) | 2026-12-10 | studies/push-failure-taxonomy-1210.md, table at `:107-117` | tool, fresh (0 d) | the failure classes the per-class scoping uses |
| 6 | `tools/study_freshness_check.py` (the windows these sources must satisfy) | 2026-12-10 | tools/study_freshness_check.py, `:30,65-77` | tool, fresh (0 d) | the dated-source rule this file's Sources section satisfies |
| 7 | Azure Architecture Center, Retry pattern | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/retry (page `updated_at` 2026-11-24) | method, fresh (16 d) | retry-after-delay with spread, fail fast on non-transient faults, idempotency of the retried operation |
| 8 | Azure Well-Architected, Handle transient faults | 2026-08-17 | https://learn.microsoft.com/en-us/azure/well-architected/design-guides/handle-transient-faults (page `updated_at` 2026-08-17) | method, fresh (114 d) | exponential back-off with jitter for background operations; randomization so rows do not retry simultaneously |

Counted toward the >=3 threshold: 8 dated sources. The tool counts 12 dated lines because
four rows also quote the source page's own update date. Nothing counted is older than 114
days, and the tool exits 0 (the check line below is its real output).

What the sources decide here, and where they disagree: retry only transient faults, with a
finite attempt count and a delay that both spreads (multiple rows must not retry together)
and never fires sooner than the outage can clear. The disagreement is the jitter shape, and
the measurement above settles it: the sources' own shapes are full jitter (AWS SDK, no floor),
Envoy's `random(cap, 1.5 cap)` (floor + spread), and gRPC's +/-20% — and on caps 4/8 at
3 attempts the floor-plus-spread shape wins recovery at D=12 while all three keep the rows
off each other's seconds.

## Check line

Run from the repository root, on the branch this file sits on:

```
$ python3 tools/study_freshness_check.py studies/git10-push-retry-backoff-1210.md
/home/runner/work/fleet/burst_work/t_2612102047109fa0e0/studies/git10-push-retry-backoff-1210.md: dated=12 oldest=2026-08-17 reference=2026-12-10
```

```
$ test -s studies/git10-push-retry-backoff-1210.md && grep -c "202" studies/git10-push-retry-backoff-1210.md
21
```

```
$ python3 push_backoff_sim.py | tail -4
ENV4 exp 4/8/16 random(cap,1.5cap) (Envoy), 4 att    5.8       8        0.5      8
GRP exp 4/8/16 +/-20% (gRPC), 3 att                  4.9       8        0.4      8
E5J exp 5/10/20 full jitter, 3 attempts              3.1       8        1.3      8
F10 fixed 10 s no jitter, 3 attempts                 11.0      1        0.0      8
```

The brief's own check is the second command (`test -s` plus `grep -c "202"`); the first is
this file's source-window check; the third re-runs the measurement the ranking rests on.

## Row handoff note

- Prior work reused, not rebuilt: the P0-P7 taxonomy and the capture step from
  `studies/push-failure-taxonomy-1210.md`, the backoff loop shape from
  `study/worker.py:186-194`, the keep-the-output pattern from
  `superleader/landing_apply.py:243-270`, the load-by-path test pattern from
  `tests/test_kit_preamble_prompt.py:6-11`.
- The gap this row researched: the backoff policy itself — attempt count, caps, jitter shape
  — which no file in this clone had measured. The prior study's "5 s / 10 s / 20 s + jitter"
  is replaced by "P1: caps 4/8 with `random(cap, 1.5 cap)`; P6: one retry at 5 s; every other
  class: no retry", and the ranking that replaces it is in the table above.
- Change for the follow-up builder row is one call site (`burst/supervisor.py:443-446`) plus
  one new test file; nothing else in the kit is touched, and no cap or rule beyond the
  briefed classes is added.
- Open for the next cycle, not for this row: fit the blackout distribution from real P1
  captures once they exist, and re-rank only if recoveries concentrate above D=12.

## FILES

- studies/git10-push-retry-backoff-1210.md (this file, new)
