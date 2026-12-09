"""Edge-case tests for superleader.webhook_retry.send_with_retry.

These pin the module's behaviour on messy real input: empty and missing
values, wrong types, unicode and very long strings, Windows-style paths,
injected transport/sleep failures (always fake, never the network), and
boundary values. Tests that found a bug say so in their docstring.
"""

import json

import pytest

from superleader import webhook_retry as webhook_retry_module
from superleader.webhook_retry import send_with_retry

URL = "http://example.com/hook"
PAYLOAD = {"text": "HELP please advise"}


class FakeTransport:
    """Transport returning queued statuses, or raising queued exceptions."""

    def __init__(self, outcomes):
        self.outcomes = list(outcomes)
        self.calls = []

    def __call__(self, method, url, headers, body_bytes):
        self.calls.append((method, url, headers, body_bytes))
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome, b"", {}


def test_empty_dict_payload_is_sent():
    """An empty payload dict is sent as ``{}`` rather than crashing."""
    transport = FakeTransport([200])
    result = send_with_retry(URL, {}, transport=transport, sleep=lambda d: None)
    assert result["sent"] is True
    assert result["status"] == 200
    assert result["attempts"] == 1
    assert result["payload"] == {}
    assert transport.calls[0][3] == b"{}"


def test_none_payload_is_sent_as_null():
    """A missing (None) payload is rendered as JSON null, not a crash."""
    transport = FakeTransport([200])
    result = send_with_retry(URL, None, transport=transport, sleep=lambda d: None)
    assert result["sent"] is True
    assert result["payload"] is None
    assert transport.calls[0][3] == b"null"


@pytest.mark.parametrize("url", [None, ""])
def test_missing_or_empty_url_is_reported_without_a_transport_call(url):
    """Bug found: a None or empty URL was passed through unchanged for the
    transport to judge, so a send with no sink at all was reported as sent.
    webhook.send now refuses the missing URL, and send_with_retry reports
    that problem in ``error`` without ever calling the transport."""
    transport = FakeTransport([200])
    result = send_with_retry(url, PAYLOAD, transport=transport, sleep=lambda d: None)
    assert result["sent"] is False
    assert result["status"] is None
    assert "webhook_url" in result["error"]
    assert transport.calls == []


def test_windows_style_url_is_refused_before_any_transport_call():
    """Bug found: backslashes in a Windows-style path used as a URL survived
    untouched into the transport, which called it a send. The value names
    neither http nor https, so webhook.send refuses it and the retry reports
    the problem instead of sending."""
    transport = FakeTransport([200])
    result = send_with_retry(r"C:\hooks\receive\hook", PAYLOAD,
                             transport=transport, sleep=lambda d: None)
    assert result["sent"] is False
    assert "webhook_url" in result["error"]
    assert transport.calls == []


def test_unicode_and_very_long_payload_and_url():
    """A ~95k unicode-laced payload and URL round-trip through the transport."""
    long_payload = {"text": "HELP please advise " * 5000}
    url = "http://example.com/h\u00e9llo-\U0001f600/hook/" + "a" * 5000
    transport = FakeTransport([200])
    result = send_with_retry(url, long_payload, transport=transport, sleep=lambda d: None)
    assert result["sent"] is True
    assert result["payload"] == long_payload
    assert transport.calls[0][1] == url
    assert json.loads(transport.calls[0][3]) == long_payload


@pytest.mark.parametrize(
    "payload,rendered",
    [
        ("HELP please advise", "HELP please advise"),
        (b"HELP please advise", "HELP please advise"),
        (123, 123),
    ],
)
def test_wrong_type_payloads_that_render_are_sent(payload, rendered):
    """Non-dict payloads (str, bytes, int) render and send without crashing."""
    transport = FakeTransport([200])
    result = send_with_retry(URL, payload, transport=transport, sleep=lambda d: None)
    assert result["sent"] is True
    assert result["payload"] == rendered


@pytest.mark.parametrize(
    "max_attempts",
    [None, "abc", [], {}, float("nan"), float("inf"), 0, -5, False],
)
def test_wrong_type_or_low_max_attempts_raises_value_error(max_attempts):
    """Unusable or below-one max_attempts raise ValueError before any send."""
    transport = FakeTransport([200])
    sleeps = []
    with pytest.raises(ValueError):
        send_with_retry(
            URL, PAYLOAD, transport=transport, sleep=sleeps.append,
            max_attempts=max_attempts,
        )
    assert transport.calls == []
    assert sleeps == []


def test_max_attempts_with_exploding_int_conversion_raises_value_error():
    """Bug found: an object whose __int__ raises RuntimeError escaped as-is.

    It now surfaces as the documented ValueError for a bad count.
    """
    class BadInt:
        def __int__(self):
            raise RuntimeError("int boom")

    transport = FakeTransport([200])
    with pytest.raises(ValueError):
        send_with_retry(URL, PAYLOAD, transport=transport, max_attempts=BadInt())
    assert transport.calls == []


@pytest.mark.parametrize(
    "max_attempts,outcomes,attempts",
    [("3", [503, 503, 200], 3), (2.9, [503, 200], 2)],
)
def test_max_attempts_numeric_string_and_float_are_coerced(
    max_attempts, outcomes, attempts
):
    """Numeric strings/floats coerce via int(), as before (truncating floats)."""
    transport = FakeTransport(outcomes)
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=lambda d: None,
        max_attempts=max_attempts,
    )
    assert result["sent"] is True
    assert result["attempts"] == attempts


def test_huge_max_attempts_first_try_success_returns_immediately():
    """Boundary: an enormous max_attempts does not loop when the send works."""
    transport = FakeTransport([200])
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=lambda d: None,
        max_attempts=10**30,
    )
    assert result["sent"] is True
    assert result["attempts"] == 1


def test_max_attempts_one_boundary_never_retries_or_sleeps():
    """Boundary max_attempts=1: a 503 is final, with no sleep and no retry."""
    transport = FakeTransport([503, 200])
    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=sleeps.append, max_attempts=1
    )
    assert result["sent"] is False
    assert result["status"] == 503
    assert result["attempts"] == 1
    assert "503" in result["error"]
    assert sleeps == []
    assert len(transport.calls) == 1


@pytest.mark.parametrize("status", [199, 200, 399, 400, 499])
def test_non_retryable_status_boundaries_are_not_retried(status):
    """Only 429 and 5xx retry: 199/399 pass, 400/499 fail, all in one attempt."""
    transport = FakeTransport([status, 200])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["status"] == status
    assert result["sent"] is (status < 400)
    assert result["attempts"] == 1
    assert sleeps == []
    assert len(transport.calls) == 1


@pytest.mark.parametrize("status", [429, 500, 599, 600])
def test_retryable_status_boundaries_are_retried(status):
    """429, 500, and anything above (599, 600) retry once then succeed."""
    transport = FakeTransport([status, 200])
    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=sleeps.append, delays=(0,)
    )
    assert result["sent"] is True
    assert result["status"] == 200
    assert result["attempts"] == 2
    assert sleeps == [0.0]


def test_string_status_is_coerced_and_retried():
    """A transport answering the string '503' is coerced and retried."""
    transport = FakeTransport(["503", 200])
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=lambda d: None, delays=(0,)
    )
    assert result["sent"] is True
    assert result["attempts"] == 2


def test_transport_value_error_is_retried_then_reported():
    """Bug found: a transport raising ValueError propagated out immediately.

    Only the dm_rules gate's ValueError propagates; a transport
    ValueError is transient, so it is retried and finally reported in
    ``error`` instead of crashing the caller.
    """
    transport = FakeTransport([ValueError("bad url type"), 200])
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=lambda d: None)
    assert result["sent"] is True
    assert result["attempts"] == 2

    transport = FakeTransport([ValueError("bad url type")] * 2)
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=lambda d: None,
        max_attempts=2, delays=(0,),
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["attempts"] == 2
    assert "bad url type" in result["error"]


@pytest.mark.parametrize("dry_run", [False, True])
def test_disallowed_payload_still_raises_gate_value_error(dry_run):
    """Regression pin: the dm_rules gate still raises, dry run or not."""
    transport = FakeTransport([200])
    with pytest.raises(ValueError, match="dm_rules"):
        send_with_retry(
            URL, {"text": "DONE finished"}, transport=transport,
            dry_run=dry_run, sleep=lambda d: None,
        )
    assert transport.calls == []


def test_failing_sleep_does_not_abort_the_retry():
    """Bug found: a sleep raising OSError crashed the retry loop outright.

    A broken sleeper now just means "no wait": both the status-retry and
    the exception-retry paths carry on to the next attempt.
    """
    def bad_sleep(_delay):
        raise OSError("sleep boom")

    result = send_with_retry(
        URL, PAYLOAD, transport=FakeTransport([503, 200]), sleep=bad_sleep
    )
    assert result["sent"] is True
    assert result["attempts"] == 2

    result = send_with_retry(
        URL, PAYLOAD, transport=FakeTransport([OSError("busy"), 200]),
        sleep=bad_sleep,
    )
    assert result["sent"] is True
    assert result["attempts"] == 2


def test_non_callable_sleep_falls_back_to_real_sleep():
    """Bug found: sleep='nope' raised TypeError mid-retry.

    A non-callable sleep now falls back to time.sleep (delays pinned to
    0 here so the real sleep returns at once) and the send proceeds.
    """
    result = send_with_retry(
        URL, PAYLOAD, transport=FakeTransport([503, 200]), sleep="nope",
        delays=(0,),
    )
    assert result["sent"] is True
    assert result["attempts"] == 2


@pytest.mark.parametrize(
    "delays",
    [
        None, (), "0.5", b"x", -1, -2.5, float("nan"), float("inf"), True,
        [None], ["x"], [True], {"a": 1}, object(),
    ],
)
def test_bad_delay_values_sleep_zero_instead_of_crashing(delays):
    """Bug found: bad delays reached time.sleep raw (negative/NaN raise).

    Every unusable delay value now becomes a 0.0-second wait.
    """
    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=FakeTransport([503, 503, 200]),
        sleep=sleeps.append, delays=delays,
    )
    assert result["sent"] is True
    assert result["attempts"] == 3
    assert sleeps == [0.0, 0.0]


def test_raising_delay_iterable_sleeps_zero():
    """Bug found: a delays generator raising mid-iteration escaped.

    The unusable delay sequence now degrades to zero-length waits.
    """
    def bad_delays():
        yield 0.25
        raise RuntimeError("iter boom")

    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=FakeTransport([503, 200]),
        sleep=sleeps.append, delays=bad_delays(), max_attempts=2,
    )
    assert result["sent"] is True
    assert result["attempts"] == 2
    assert sleeps == [0.0]


def test_dry_run_circular_payload_returns_error_result():
    """Bug found: dry-run with a circular payload raised RecursionError.

    A dry run now reports the failure in the result dict (one attempt,
    no transport call, no sleep) like the normal path does.
    """
    circ = {"text": "HELP please advise"}
    circ["self"] = circ
    transport = FakeTransport([200])
    sleeps = []
    result = send_with_retry(
        URL, circ, transport=transport, dry_run=True, sleep=sleeps.append
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["attempts"] == 1
    assert result["payload"] is circ
    assert "recursion" in result["error"]
    assert transport.calls == []
    assert sleeps == []


def test_circular_payload_returns_error_result_not_raise():
    """Normal path pin: circular payloads exhaust attempts into ``error``."""
    circ = {"text": "HELP please advise"}
    circ["self"] = circ
    transport = FakeTransport([200, 200])
    sleeps = []
    result = send_with_retry(
        URL, circ, transport=transport, sleep=sleeps.append,
        max_attempts=2, delays=(0,),
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["attempts"] == 2
    assert result["payload"] is circ
    assert result["error"] != ""
    assert sleeps == [0.0]
    # Rendering fails before the transport is ever reached.
    assert transport.calls == []


def test_non_callable_transport_reports_error_without_raising():
    """A non-callable transport is a reported failure, never a crash."""
    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=123, sleep=sleeps.append,
        max_attempts=2, delays=(0,),
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["attempts"] == 2
    assert "not callable" in result["error"]
    assert sleeps == [0.0]


def test_empty_exception_message_is_reported_as_repr():
    """Boundary: an exception with empty text reports its repr in error."""
    transport = FakeTransport([OSError(), OSError()])
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=lambda d: None,
        max_attempts=2, delays=(0,),
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["error"] == "OSError()"


def test_exploding_send_result_properties_do_not_crash(monkeypatch):
    """Bug found: result properties raising RuntimeError escaped _field.

    A send result whose attributes explode now degrades to the same
    status-less fallback as a plain None result.
    """
    class ExplodingResult:
        @property
        def status(self):
            raise RuntimeError("status boom")

        @property
        def sent(self):
            raise RuntimeError("sent boom")

        @property
        def payload(self):
            raise RuntimeError("payload boom")

    monkeypatch.setattr(
        webhook_retry_module.webhook, "send", lambda *a, **k: ExplodingResult()
    )
    result = send_with_retry(URL, PAYLOAD, sleep=lambda d: None)
    assert result["status"] is None
    assert result["attempts"] == 1
    assert result["payload"] == PAYLOAD
    assert result["error"] == ""


def test_exploding_status_and_sent_values_do_not_crash(monkeypatch):
    """Bug found: status __int__ / sent __bool__ raising RuntimeError escaped.

    An unconvertible status becomes None, and an unbool-able ``sent``
    falls back to deriving sent-ness from the status.
    """
    class BadInt:
        def __int__(self):
            raise RuntimeError("int boom")

    class BadBool:
        def __bool__(self):
            raise RuntimeError("bool boom")

    class Result:
        def __init__(self, status, sent):
            self.status = status
            self.sent = sent
            self.payload = PAYLOAD

    results = [Result(BadInt(), True), Result(503, BadBool()), Result(503, BadBool())]
    monkeypatch.setattr(
        webhook_retry_module.webhook, "send",
        lambda *a, **k: results.pop(0),
    )
    result = send_with_retry(URL, PAYLOAD, sleep=lambda d: None)
    assert result["status"] is None
    assert result["sent"] is True
    assert result["attempts"] == 1

    result = send_with_retry(
        URL, PAYLOAD, sleep=lambda d: None, max_attempts=2, delays=(0,)
    )
    assert result["status"] == 503
    assert result["sent"] is False
    assert result["attempts"] == 2
