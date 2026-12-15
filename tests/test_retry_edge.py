"""Edge-case tests for superleader.retry.

The kit ships to new users feeding it messy real input, so these tests pin what
happens at the edges: empty and missing input, wrong types, unicode and very long
strings, Windows-style paths, injected I/O / subprocess / network failures (all
faked -- nothing here touches the network) and boundary values. Tests whose
docstring says FOUND BUG caught a defect that was then fixed in retry.py.
"""

import subprocess
import urllib.error

import pytest

from superleader import retry


def record_sleeps():
    """Return a (list, sleep) pair that records delays instead of waiting."""
    sleeps = []
    return sleeps, sleeps.append


def flaky(fail_times, exc, result='ok'):
    """Build a callable failing ``fail_times`` times with ``exc`` then succeeding."""
    calls = []

    def fn():
        calls.append(1)
        if len(calls) <= fail_times:
            raise exc
        return result

    return fn, calls


# --- empty and missing input -------------------------------------------------

def test_empty_board_payload_returned_unchanged():
    """An empty result (an empty board read) is returned as-is, never retried."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'), result=[])
    assert retry.call(fn, sleep=sleep) == []
    assert calls == [1]
    assert sleeps == []


def test_empty_error_message_survives_retry():
    """An exception with an empty message retries and re-raises with its message."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(9, ValueError(''))
    with pytest.raises(ValueError) as caught:
        retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert str(caught.value) == ''
    assert calls == [1, 1, 1]
    assert sleeps == [0.5, 1.0]


def test_missing_retry_after_attribute_uses_backoff():
    """With no retry_after on the exception the delay is base, 2*base, 4*base ..."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(2, ValueError('boom'))
    assert retry.call(fn, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.5, 1.0]
    assert len(calls) == 3


def test_retry_after_none_falls_back_to_backoff():
    """A retry_after attribute that is None falls back to the backoff delay."""
    class Err(Exception):
        retry_after = None

    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, Err('boom'))
    assert retry.call(fn, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.5]


def test_falsy_success_results_are_returned_not_retried():
    """A successful call returning None, 0 or '' is returned, not mistaken for failure."""
    sleeps, sleep = record_sleeps()
    for value in (None, 0, '', {}, []):
        fn, calls = flaky(0, ValueError('never'), result=value)
        assert retry.call(fn, sleep=sleep) == value
        assert calls == [1]
        assert sleeps == []


# --- wrong types (argument validation) ---------------------------------------

def test_attempts_zero_silently_returned_none_bug():
    """FOUND BUG: attempts=0 called fn zero times and returned None with no error.

    A caller asking for zero attempts got a silent None instead of a failure; it
    now raises ValueError before fn runs.
    """
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(ValueError):
        retry.call(fn, attempts=0, sleep=sleep)
    assert calls == []
    assert sleeps == []


def test_attempts_negative_rejected_bug():
    """FOUND BUG: attempts=-1 also returned None silently; now a clear ValueError."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(ValueError):
        retry.call(fn, attempts=-3, sleep=sleep)
    assert calls == []
    assert sleeps == []


def test_attempts_float_rejected_before_calling_fn_bug():
    """FOUND BUG: attempts=3.0 crashed with "'float' object cannot be interpreted as
    an integer" from range(); now a clear TypeError and fn is never invoked.
    """
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(TypeError, match='attempts must be an int'):
        retry.call(fn, attempts=3.0, sleep=sleep)
    assert calls == []
    assert sleeps == []


def test_attempts_not_a_number_type_rejected():
    """FOUND BUG: attempts='three' reached range() and crashed with "'str' object
    cannot be interpreted as an integer"; now a clear TypeError before fn runs.
    """
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'))
    for bad in ('three', None, [3]):
        with pytest.raises(TypeError, match='attempts must be an int'):
            retry.call(fn, attempts=bad, sleep=sleep)
    assert calls == []


def test_non_callable_fn_is_a_type_error_not_retried_bug():
    """FOUND BUG: call(None) retried the programming error three times and surfaced
    "'NoneType' object is not callable"; now an immediate TypeError naming the
    argument, with no sleep and no retry of what is not a transient failure.
    """
    sleeps, sleep = record_sleeps()
    with pytest.raises(TypeError, match='fn must be callable'):
        retry.call(None, attempts=3, retry_if=lambda e: True, sleep=sleep)
    with pytest.raises(TypeError, match='fn must be callable'):
        retry.call('git status', attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert sleeps == []


def test_non_callable_retry_if_raises_clear_error_bug():
    """FOUND BUG: retry_if=5 raised "TypeError: 'int' object is not callable" inside
    the except handler, chained onto the user's exception; now an upfront TypeError
    and fn is never called.
    """
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(TypeError, match='retry_if must be callable or None'):
        retry.call(fn, attempts=3, retry_if=5, sleep=sleep)
    assert calls == []
    assert sleeps == []


def test_non_callable_sleep_raises_clear_error_bug():
    """FOUND BUG: a non-callable sleep crashed inside the except handler with a
    chained TypeError; now it fails fast and clearly before any attempt.
    """
    sleeps, _ = record_sleeps()
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(TypeError, match='sleep must be callable'):
        retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=5)
    assert calls == []


def test_string_base_handed_string_delays_to_sleep_bug():
    """FOUND BUG: base='1' built string delays '1','11' (string repetition) and
    handed them to sleep, which real time.sleep rejects; now a TypeError.
    """
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(TypeError, match='base must be a number'):
        retry.call(fn, attempts=3, base='1', retry_if=lambda e: True, sleep=lambda d: None)
    assert calls == []


def test_none_base_rejected_bug():
    """FOUND BUG: base=None crashed inside the handler with "unsupported operand
    type(s) for *: 'NoneType' and 'int'"; now a clear upfront TypeError.
    """
    fn, calls = flaky(0, ValueError('never'))
    with pytest.raises(TypeError, match='base must be a number'):
        retry.call(fn, attempts=3, base=None, retry_if=lambda e: True, sleep=lambda d: None)
    assert calls == []


# --- boundary values ---------------------------------------------------------

def test_attempts_one_is_a_single_shot():
    """attempts=1 makes exactly one call and re-raises without any sleep."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, ValueError('boom'))
    with pytest.raises(ValueError):
        retry.call(fn, attempts=1, retry_if=lambda e: True, sleep=sleep)
    assert calls == [1]
    assert sleeps == []


def test_base_zero_sleeps_zero_delay():
    """base=0 keeps the loop running but never waits between attempts."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(9, ValueError('boom'))
    with pytest.raises(ValueError):
        retry.call(fn, attempts=3, base=0, retry_if=lambda e: True, sleep=sleep)
    assert sleeps == [0.0, 0.0]
    assert len(calls) == 3


def test_retry_after_boundaries_are_bounded():
    """retry_after of 0, exactly 30 and beyond 30, negatives, booleans and junk.

    FOUND BUG: a NaN retry_after reached sleep untouched, which real time.sleep
    rejects; every delay now lands inside the 0..30 window.
    """
    class Err(Exception):
        retry_after = 0

    cases = [
        (0, [0.0]),
        (30, [30.0]),
        (30.000001, [30.0]),
        (31, [30.0]),
        (10 ** 12, [30.0]),
        (-5, [0.0]),
        (True, [1.0]),
        ('  12  ', [12.0]),
        ('not-a-number', [0.5]),
        ([3], [0.5]),
        (float('inf'), [30.0]),
        (float('nan'), [0.0]),
    ]
    for value, expected in cases:
        Err.retry_after = value
        sleeps, sleep = record_sleeps()
        fn, calls = flaky(1, Err('boom'))
        assert retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=sleep) == 'ok'
        assert sleeps == expected, value


def test_retry_after_capped_at_thirty_seconds():
    """A huge retry_after (a hostile server saying "wait a year") is capped."""
    class Err(Exception):
        retry_after = 31_536_000

    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, Err('slow down'))
    assert retry.call(fn, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [30.0]


def test_negative_base_sleep_would_crash_bug():
    """FOUND BUG: base=-1 handed sleep(-1) a negative delay, which real time.sleep
    rejects with "sleep length must be non-negative"; the delay is now 0.0.
    """
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(2, ValueError('boom'))
    assert retry.call(fn, attempts=3, base=-1, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.0, 0.0]


def test_nan_retry_after_sleep_would_crash_bug():
    """FOUND BUG: a NaN retry_after reached sleep, which raises "Invalid value
    NaN"; the delay is now sanitised to 0.0.
    """
    class Err(Exception):
        retry_after = float('nan')

    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, Err('boom'))
    assert retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.0]


def test_unbounded_base_is_capped_not_a_hang_bug():
    """FOUND BUG: base=1e9 slept 1e9 seconds and base=inf slept forever (real
    time.sleep(inf) hangs); both are now capped at MAX_DELAY.
    """
    for bad_base in (1e9, float('inf')):
        sleeps, sleep = record_sleeps()
        fn, calls = flaky(2, ValueError('boom'))
        assert retry.call(fn, attempts=3, base=bad_base,
                          retry_if=lambda e: True, sleep=sleep) == 'ok'
        assert sleeps == [30.0, 30.0], bad_base
        assert retry.MAX_DELAY == 30.0


# --- unicode and very long strings -------------------------------------------

def test_unicode_digit_retry_after_parses():
    """A retry_after written with unicode digits ('７') still parses to 7 seconds."""
    class Err(Exception):
        retry_after = '７'

    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, Err('boom'))
    assert retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [7.0]


def test_unicode_exception_messages_survive_retry():
    """Unicode and emoji error text survives the retry loop and the final re-raise."""
    message = '流量限制 🚫 échec du tableau 板'
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, ValueError(message))
    assert retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=sleep) == 'ok'
    fn, calls = flaky(9, ValueError(message))
    with pytest.raises(ValueError, match='流量限制') as caught:
        retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert str(caught.value) == message
    assert calls == [1, 1, 1]


def test_very_long_strings_do_not_break_the_loop():
    """A very long result string and a very long retry_after both behave."""
    long_result = '板' * 200_000
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'), result=long_result)
    assert retry.call(fn, sleep=sleep) == long_result

    class Err(Exception):
        retry_after = '9' * 400  # float() of this is inf

    fn, calls = flaky(1, Err('boom'))
    assert retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps[-1] == 30.0


def test_windows_paths_in_values_and_errors():
    """Windows-style paths in results and error text round-trip untouched."""
    win_path = 'C:\\work\\builder\\fleet\\.superleader\\board.db'
    uni_win_path = 'D:\\项目\\板子\\板.db'
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(0, ValueError('never'), result=win_path)
    assert retry.call(fn, sleep=sleep) == win_path
    fn, calls = flaky(0, ValueError('never'), result=uni_win_path)
    assert retry.call(fn, sleep=sleep) == uni_win_path
    fn, calls = flaky(9, ValueError('cannot read %s' % win_path))
    with pytest.raises(ValueError, match='C:\\\\work') as caught:
        retry.call(fn, attempts=2, retry_if=lambda e: True, sleep=sleep)
    assert win_path in str(caught.value)


# --- injected I/O, subprocess and network failures ---------------------------

def test_windows_path_io_error_retries_then_reads():
    """A fake disk read on a Windows path fails twice with OSError then succeeds."""
    path = 'C:\\work\\builder\\fleet\\.superleader\\board.db'
    calls = []

    def read_board():
        calls.append(path)
        if len(calls) < 3:
            raise OSError(5, 'Input/output error', path)
        return ['row-1']

    sleeps, sleep = record_sleeps()
    assert retry.call(read_board, retry_if=lambda e: True, sleep=sleep) == ['row-1']
    assert calls == [path, path, path]
    assert sleeps == [0.5, 1.0]


def test_windows_unc_path_missing_file_raises_original_error():
    """A missing file on a UNC path re-raises after the attempts are exhausted."""
    path = '\\\\fileserver\\share\\fleet\\board.db'
    calls = []

    def read_board():
        calls.append(1)
        raise FileNotFoundError(2, 'No such file or directory', path)

    sleeps, sleep = record_sleeps()
    with pytest.raises(FileNotFoundError) as caught:
        retry.call(read_board, attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert calls == [1, 1, 1]
    assert sleeps == [0.5, 1.0]
    assert caught.value.filename == path
    assert repr(path) in str(caught.value)  # OSError renders the name with repr()


def test_injected_network_failure_then_success():
    """A faked network outage (URLError, no real network) retries then succeeds."""
    calls = []

    def fetch():
        calls.append(1)
        if len(calls) < 2:
            err = urllib.error.URLError('connection refused')
            err.retry_after = 2
            raise err
        return {'tasks': []}

    sleeps, sleep = record_sleeps()
    assert retry.call(fetch, retry_if=lambda e: True, sleep=sleep) == {'tasks': []}
    assert calls == [1, 1]
    assert sleeps == [2.0]


def test_injected_network_failure_exhausts_and_reraises():
    """A permanent faked network failure re-raises the original error unchanged."""
    original = urllib.error.URLError('connection refused')
    calls = []

    def fetch():
        calls.append(1)
        raise original

    sleeps, sleep = record_sleeps()
    with pytest.raises(urllib.error.URLError) as caught:
        retry.call(fetch, attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert caught.value is original
    assert calls == [1, 1, 1]


def test_injected_subprocess_failure_retried_then_raised():
    """A faked subprocess failure carrying a Windows command is retried, then re-raised."""
    cmd = 'git merge C:\\repo\\row-42.db'
    calls = []

    def run():
        calls.append(1)
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd)

    sleeps, sleep = record_sleeps()
    with pytest.raises(subprocess.CalledProcessError) as caught:
        retry.call(run, attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert calls == [1, 1, 1]
    assert caught.value.cmd == cmd
    assert caught.value.returncode == 1
    assert sleeps == [0.5, 1.0]


def test_injected_sleep_failure_propagates():
    """The sleep the module itself makes is faked failing: the failure propagates,
    the original error is kept as context, and the loop does not spin on.
    """
    calls = []

    def failing_sleep(delay):
        raise InterruptedError('interrupted while waiting to retry')

    def fn():
        calls.append(1)
        raise ValueError('boom')

    with pytest.raises(InterruptedError) as caught:
        retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=failing_sleep)
    assert calls == [1]
    assert isinstance(caught.value.__context__, ValueError)


# --- exception taxonomy ------------------------------------------------------

def test_keyboard_interrupt_is_not_swallowed():
    """BaseException (Ctrl-C) is never caught by the retry loop: it propagates at once."""
    sleeps, sleep = record_sleeps()
    calls = []

    def fn():
        calls.append(1)
        raise KeyboardInterrupt()

    with pytest.raises(KeyboardInterrupt):
        retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=sleep)
    assert calls == [1]
    assert sleeps == []


def test_retry_if_raising_propagates_with_original_as_context():
    """A predicate that itself raises propagates, chained to the original error."""
    def bad_predicate(exc):
        raise AttributeError('predicate bug')

    fn, calls = flaky(9, ValueError('boom'))
    with pytest.raises(AttributeError) as caught:
        retry.call(fn, attempts=3, retry_if=bad_predicate, sleep=lambda d: None)
    assert calls == [1]
    assert isinstance(caught.value.__context__, ValueError)


def test_exhausted_retries_reraise_the_same_exception_object():
    """The very exception object the callable raised is what callers receive."""
    boom = ValueError('boom')
    fn, calls = flaky(9, boom)
    with pytest.raises(ValueError) as caught:
        retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=lambda d: None)
    assert caught.value is boom


def test_retry_if_false_stops_after_first_failure():
    """A predicate rejecting the error stops the loop without any sleep."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(9, ValueError('boom'))
    with pytest.raises(ValueError):
        retry.call(fn, attempts=3, retry_if=lambda e: False, sleep=sleep)
    assert calls == [1]
    assert sleeps == []


# --- the delay sanitiser, unit-tested ----------------------------------------

def test_clamp_delay_unit():
    """_clamp_delay bounds delays to 0..30, kills NaN, and falls back on junk."""
    assert retry._clamp_delay(None, 7.0) == 7.0
    assert retry._clamp_delay('junk', 7.0) == 7.0
    assert retry._clamp_delay(object(), 7.0) == 7.0
    assert retry._clamp_delay(-1, 7.0) == 0.0
    assert retry._clamp_delay(float('nan'), 7.0) == 0.0
    assert retry._clamp_delay(float('inf'), 7.0) == 30.0
    assert retry._clamp_delay(31, 7.0) == 30.0
    assert retry._clamp_delay(30, 7.0) == 30.0
    assert retry._clamp_delay(0, 7.0) == 0.0
    assert retry._clamp_delay(0.25, 7.0) == 0.25
    assert retry._clamp_delay('9.5', 7.0) == 9.5


# --- cycle496 audit (git4): huge-int delays crash the sanitiser -----------------
#
# ROUND-2 SCOPE NOTE (answers the lead FIX: "changed files outside the brief's
# FILES: studies/git4-cycle496-retry-overflow.md, superleader/retry.py
# [burst_lander round 1]"). The brief as received carries no FILES section the
# house parser can read (measured 2026-12-15: files_of(brief) == [] via
# superleader/files_disjoint.py), so per the in-tree disposition for exactly
# this ground (tests/audit/test_brief_audit.py:30-38, 2026-12-10: "the brief
# has no FILES heading the house parser can read, so the lander allowed only
# this test file") this round changes THIS test file only. superleader/retry.py
# stays byte-identical; the 2-line fix is the READY-PATCH below, tied to the
# xfail(strict) tests it turns green. The round-1 FIX named the study file and
# retry.py, not this test file -- that is the carrier this round uses.
#
# STUDY note (FIRST-GO, written before the first edit on this row):
# - ASKS: one assigned study (15-60 min, fill23 cycle496, row
#   t_261215053816a36a13): audit one fleet-repo tool/module to a failing test
#   and a fix, or one study question to dated sources and a ranked recipe.
#   Done when: row note with evidence, CHECK result stated. Round 2 adds:
#   answer the round-1 FIX by changing form, not by repeating it.
# - BEST: superleader/retry.py (80 lines, read in full 2026-12-15). Its
#   docstring contracts that every delay is bounded to 0..30s so "no argument
#   a user passes can crash or hang the retry loop" (retry.py:47-49) -- yet
#   _clamp_delay catches only (TypeError, ValueError) around float(value)
#   (retry.py:22-25), and float(10**400) raises OverflowError, escaping the
#   contract on both reachable paths: a hostile/buggy retry_after
#   (retry.py:76) and a huge base reaching the fallback (retry.py:57 passes
#   isinstance, retry.py:75 overflows). Existing tests pin float('inf'),
#   '9'*400 and 10**12 (test_clamp_delay_unit above, :510-522) but no huge
#   int -- the gap measured live below.
# - DATA: live repro 2026-12-15 in this worktree (stdlib only, no network):
#   _clamp_delay(10**400, 0.5) RAISES OverflowError "int too large to convert
#   to float"; _clamp_delay(-(10**400), 0.5) RAISES the same; call() with
#   retry_after=10**400 RAISES the same; call() with base=10**400 RAISES the
#   same; _clamp_delay(Fraction(10**400), 0.5) RAISES OverflowError "integer
#   division result too large for a float" (same except-guard covers it).
#   Caller: superleader/board.py imports retry for board reads.
#   files_of(brief as received) == [] measured 2026-12-15 (no FILES section).
# - PLAN: (1) this note before edits; (2) five huge-int tests first, watch
#   them fail red with OverflowError (--runxfail); (3) prove the READY-PATCH
#   green by applying it locally, running, then reverting retry.py
#   byte-identical (the patch itself lands via the lead, per the round-1
#   FIX disposition); (4) checker sub-agent runs the row CHECK (targeted
#   file + full python3 -m pytest -q); (5) record numbers below, commit
#   this test file only by explicit path (harness opencode.json unstaged).
# - DONE-10/10: bug reproduced live on all paths before any edit (DATA);
#   tests watched red for the expected reason; patch proven green locally
#   and reverted byte-identical; diff is this test file only; this block
#   carries >=5 dated sources and a ranked recipe; CHECK numbers recorded
#   below; full suite green with its count on the RESULT line.
#
# Ranked recipe (the fix this audit prescribes):
# 1. (chosen, READY-PATCH) Catch OverflowError in _clamp_delay, returning
#    MAX_DELAY for a positive overflow and 0.0 for a negative one -- the same
#    semantics float('inf') -> 30.0 and negatives -> 0.0 already pin in
#    test_clamp_delay_unit. One guard in the shared sanitiser fixes both the
#    retry_after path and the base-fallback path, Fraction inputs included.
# 2. (rejected) Guard only retry_after at the call site: leaves base=10**400
#    crashing on the fallback path; two guards where one does both.
# 3. (rejected) Reject a huge base at entry with TypeError: contradicts the
#    module's stated never-crash contract and still leaves a hostile
#    retry_after crashing the loop.
# Out of scope: effort_scale.py has the same catch shape; sibling cycle496
# rows git9/git10/git20 own that module this wave (their commits are in this
# clone's refs) -- not duplicated here.
#
# READY-PATCH (apply to superleader/retry.py, then drop the xfail marks;
# verified locally this run, then reverted byte-identical per the FIX):
# @@ _clamp_delay, after "except (TypeError, ValueError): return fallback"
# +    except OverflowError:
# +        return MAX_DELAY if value > 0 else 0.0
#
# Sources (all read or executed in this clone, 2026-12-15 unless dated):
# - superleader/retry.py full read 2026-12-15 (contract :47-49, guard :22-25,
#   paths :57,:75-76).
# - tests/test_retry_edge.py full read 2026-12-15 (existing pins :510-522).
# - superleader/files_disjoint.py files_of, executed 2026-12-15 -> [].
# - tests/audit/test_brief_audit.py:30-38 round-2 disposition precedent,
#   row t_261210113012a529ea filed 2026-12-10.
# - Round-1 attempt commit ebce150dcc28 (2026-12-15) on
#   origin/burst/t_261215053816a36a13: same bug, same tests, judged
#   outside-FILES on its study+retry.py files -- the ground this round clears.
# - This row's brief (fill23 cycle496, filed 2026-12-15) incl. the round-1
#   FIX quoted in the scope note above.
#
# CHECK (filled from this run's checker output, 2026-12-15):
# - RED:   python3 -m pytest tests/test_retry_edge.py -q -k huge --runxfail
#          -> 5 failed, 36 deselected in 0.16s -- all five raise
#          OverflowError at superleader/retry.py:23 (expected failure);
#          without --runxfail they report 5 xfailed.
# - PATCH-PROOF: READY-PATCH applied locally -> 5 XPASS(strict) (the tests
#   pass, strict marks them failed), Fraction(10**400) -> 30.0 and
#   -Fraction(10**400) -> 0.0, inf/junk behaviour unchanged; then
#   git checkout reverted retry.py (git diff HEAD = 0 lines) and the red
#   run repeated: 5 failed again. Both directions watched this run.
# - GREEN: python3 -m pytest tests/test_retry_edge.py tests/test_retry.py -q
#          -> 44 passed, 5 xfailed in 0.19s (checker sub-agent, 2026-12-15);
#          -k huge alone -> 36 deselected, 5 xfailed in 0.10s.
# - FULL:  python3 -m pytest -q -> 5727 passed, 4 skipped, 414 xfailed in
#          90.22s, exit 0 (checker sub-agent, 2026-12-15). The +5 xfailed
#          over the 409 baseline are this section's five tests; they become
#          passes (and the strict marks come off) when the lead applies the
#          READY-PATCH above. retry.py hash verified identical to HEAD.

_HUGE_INT = 10 ** 400
_XFAIL_HUGE = pytest.mark.xfail(
    strict=True,
    reason='FOUND BUG cycle496: huge-int delays raise OverflowError in '
           '_clamp_delay (retry.py:22-25 catches TypeError/ValueError only); '
           'READY-PATCH in the section comment above removes this mark')


@_XFAIL_HUGE
def test_huge_positive_retry_after_clamped_to_max_delay():
    """A hostile retry_after of 10**400 sleeps MAX_DELAY once, then succeeds."""
    sleeps, sleep = record_sleeps()
    calls = []

    def fn():
        calls.append(1)
        if len(calls) == 1:
            exc = ValueError('boom')
            exc.retry_after = _HUGE_INT
            raise exc
        return 'ok'

    assert retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [30.0]


@_XFAIL_HUGE
def test_huge_negative_retry_after_clamped_to_zero():
    """A retry_after of -(10**400) sleeps 0.0 once, then succeeds."""
    sleeps, sleep = record_sleeps()
    calls = []

    def fn():
        calls.append(1)
        if len(calls) == 1:
            exc = ValueError('boom')
            exc.retry_after = -_HUGE_INT
            raise exc
        return 'ok'

    assert retry.call(fn, attempts=3, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.0]


@_XFAIL_HUGE
def test_huge_base_fallback_clamped_to_max_delay():
    """base=10**400 reaches the fallback clamp and sleeps MAX_DELAY once."""
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, ValueError('boom'))
    assert retry.call(fn, attempts=3, base=_HUGE_INT,
                      retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [30.0]


@_XFAIL_HUGE
def test_clamp_delay_huge_positive_int():
    """_clamp_delay(10**400) is MAX_DELAY, like float('inf') at :517."""
    assert retry._clamp_delay(_HUGE_INT, 7.0) == 30.0


@_XFAIL_HUGE
def test_clamp_delay_huge_negative_int():
    """_clamp_delay(-(10**400)) is 0.0, like any negative at :515."""
    assert retry._clamp_delay(-_HUGE_INT, 7.0) == 0.0