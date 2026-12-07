"""Tests for superleader.webhook_retry.send_with_retry.

Every transport is fake (no network) and every sleep is a recording
fake, so the suite never really waits.
"""

import pytest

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


def test_retries_503_twice_then_succeeds():
    transport = FakeTransport([503, 503, 200])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["sent"] is True
    assert result["status"] == 200
    assert result["attempts"] == 3
    assert result["payload"] == PAYLOAD
    assert result["error"] == ""
    assert sleeps == [0.25, 0.5]
    assert len(transport.calls) == 3


def test_400_response_is_not_retried():
    transport = FakeTransport([400, 200])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["sent"] is False
    assert result["status"] == 400
    assert result["attempts"] == 1
    assert sleeps == []
    assert len(transport.calls) == 1


def test_transport_oserror_twice_then_succeeds():
    transport = FakeTransport([OSError("busy"), OSError("busy again"), 200])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["sent"] is True
    assert result["status"] == 200
    assert result["attempts"] == 3
    assert sleeps == [0.25, 0.5]
    assert len(transport.calls) == 3


def test_transport_always_raises_reports_error_without_raising():
    transport = FakeTransport([OSError("network down")] * 4)
    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, sleep=sleeps.append, max_attempts=4
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["attempts"] == 4
    assert result["payload"] == PAYLOAD
    assert "network down" in result["error"]
    # Two configured delays, then the last one is reused.
    assert sleeps == [0.25, 0.5, 0.5]
    assert len(transport.calls) == 4


def test_dry_run_never_calls_transport_or_sleep():
    transport = FakeTransport([200])
    sleeps = []
    result = send_with_retry(
        URL, PAYLOAD, transport=transport, dry_run=True, sleep=sleeps.append
    )
    assert result["sent"] is False
    assert result["status"] is None
    assert result["attempts"] == 1
    assert result["payload"] == PAYLOAD
    assert result["error"] == ""
    assert transport.calls == []
    assert sleeps == []


def test_disallowed_payload_raises_value_error_with_no_transport_calls():
    transport = FakeTransport([200])
    sleeps = []
    with pytest.raises(ValueError):
        send_with_retry(
            URL, {"text": "DONE finished"}, transport=transport, sleep=sleeps.append
        )
    assert transport.calls == []
    assert sleeps == []


@pytest.mark.parametrize("max_attempts", [0, -1])
def test_max_attempts_below_one_raises_value_error(max_attempts):
    transport = FakeTransport([200])
    sleeps = []
    with pytest.raises(ValueError):
        send_with_retry(
            URL,
            PAYLOAD,
            transport=transport,
            sleep=sleeps.append,
            max_attempts=max_attempts,
        )
    assert transport.calls == []
    assert sleeps == []


def test_reuses_last_delay_when_attempts_outnumber_delays():
    transport = FakeTransport([503, 503, 503, 200])
    sleeps = []
    result = send_with_retry(
        URL,
        PAYLOAD,
        transport=transport,
        sleep=sleeps.append,
        max_attempts=4,
        delays=(0.25, 0.5),
    )
    assert result["sent"] is True
    assert result["attempts"] == 4
    assert sleeps == [0.25, 0.5, 0.5]


def test_429_is_retried():
    transport = FakeTransport([429, 200])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["sent"] is True
    assert result["status"] == 200
    assert result["attempts"] == 2
    assert sleeps == [0.25]


def test_exhausted_503_reports_last_status():
    transport = FakeTransport([503, 503, 503])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["sent"] is False
    assert result["status"] == 503
    assert result["attempts"] == 3
    assert sleeps == [0.25, 0.5]


def test_first_try_success_does_not_sleep():
    transport = FakeTransport([204])
    sleeps = []
    result = send_with_retry(URL, PAYLOAD, transport=transport, sleep=sleeps.append)
    assert result["sent"] is True
    assert result["status"] == 204
    assert result["attempts"] == 1
    assert sleeps == []
