"""superleader.webhook_retry - retry transient webhook failures.

One busy minute at the receiving end should not lose a lead's ask, so
:func:`send_with_retry` re-sends through :func:`superleader.webhook.send`
(keeping the ``dm_rules`` gate on every attempt) when the receiving end
answers 429 or 5xx, or when the transport raises. Other statuses are not
retried: a 400 will not fix itself.
"""

import math
import time

try:
    from . import webhook
except ImportError:  # pragma: no cover - import fallback
    import webhook

__all__ = ["send_with_retry"]

_MISSING = object()
_UNSET = object()


def _field(result, name, default=None):
    """Read ``name`` from a send result (attribute first, then dict key)."""
    try:
        value = getattr(result, name, _MISSING)
    except Exception:  # noqa: BLE001 - a result property may explode
        value = _MISSING
    if value is not _MISSING:
        return value
    if isinstance(result, dict):
        return dict.get(result, name, default)
    return default


def _normalize_delays(delays):
    """Return ``delays`` as a tuple, accepting a lone number or None."""
    if delays is None:
        return ()
    if isinstance(delays, bool):
        return (delays,)
    if isinstance(delays, (int, float)):
        return (delays,)
    if isinstance(delays, (str, bytes)):
        return ()
    try:
        return tuple(delays)
    except Exception:  # noqa: BLE001 - not iterable, or iteration failed
        return (delays,)


def _clean_delay(value):
    """Return ``value`` as a usable delay: a finite number >= 0, else 0.0.

    ``time.sleep`` raises on negative, NaN and infinite lengths, and on
    non-numbers, so a messy ``delays`` argument must never reach it raw.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return 0.0
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return 0.0
    return number if math.isfinite(number) and number >= 0 else 0.0


def _delay_for(delay_values, retry_index):
    """Delay before retry ``retry_index`` (0-based), reusing the last one."""
    if not delay_values:
        return 0.0
    return _clean_delay(delay_values[min(retry_index, len(delay_values) - 1)])


def _rendered_fallback(payload):
    """Best-effort rendered payload when every attempt raised."""
    render = getattr(webhook, "_render_payload", None)
    if callable(render):
        try:
            return render(payload)
        except Exception:  # noqa: BLE001 - fall back to the given payload
            return payload
    return payload


def _is_gate_error(exc):
    """True when ``exc`` is the dm_rules gate rejecting the payload.

    Only that ``ValueError`` (raised by ``webhook.send`` before any
    transport call) propagates; a transport raising ``ValueError`` is a
    transient failure like any other exception and must be retried and
    reported, per the "transport exceptions never propagate" contract.
    """
    return isinstance(exc, ValueError) and str(exc).startswith("dm_rules:")


def _safe_sleep(do_sleep, delay):
    """Sleep between attempts; a failing sleeper must not lose the send."""
    try:
        do_sleep(delay)
    except Exception:  # noqa: BLE001 - retrying matters more than waiting
        pass


def send_with_retry(url, payload, transport=None, dry_run=False, max_attempts=3,
                    delays=(0.25, 0.5), sleep=time.sleep):
    """Send ``payload`` to ``url``, retrying transient failures.

    Each attempt delegates to :func:`superleader.webhook.send`, so the
    ``dm_rules`` gate still applies and a disallowed payload raises
    ``ValueError`` before any transport call. Only status 429, status
    500 or above, and transport exceptions are retried, sleeping
    ``delays[retry index]`` between attempts and reusing the last delay
    when attempts outnumber delays.

    Return ``{"sent": bool, "status": int or None, "attempts": int,
    "payload": rendered payload, "error": str}``. Transport exceptions
    never propagate: after ``max_attempts`` tries their text is reported
    in ``error`` with ``status`` None. A dry run makes exactly one
    attempt, calls no transport and never sleeps.
    """
    try:
        limit = int(max_attempts)
    except Exception:  # noqa: BLE001 - any unconvertible value is a bad count
        raise ValueError("max_attempts must be at least 1") from None
    if limit < 1:
        raise ValueError("max_attempts must be at least 1")

    delay_values = _normalize_delays(delays)
    do_sleep = sleep if callable(sleep) else time.sleep
    rendered_cache = _UNSET

    def rendered_or_fallback(result_payload):
        nonlocal rendered_cache
        if result_payload is not None:
            return result_payload
        if rendered_cache is _UNSET:
            rendered_cache = _rendered_fallback(payload)
        return rendered_cache

    if dry_run:
        try:
            result = webhook.send(url, payload, transport=transport, dry_run=True)
        except Exception as exc:  # noqa: BLE001 - reported in the result
            if _is_gate_error(exc):
                # The dm_rules gate rejects disallowed payloads; that
                # is not a transient failure and still propagates.
                raise
            return {
                "sent": False,
                "status": None,
                "attempts": 1,
                "payload": rendered_or_fallback(None),
                "error": str(exc) or repr(exc),
            }
        return {
            "sent": False,
            "status": None,
            "attempts": 1,
            "payload": rendered_or_fallback(_field(result, "payload", None)),
            "error": "",
        }

    for attempt in range(1, limit + 1):
        try:
            result = webhook.send(url, payload, transport=transport, dry_run=False)
        except Exception as exc:  # noqa: BLE001 - reported in the result
            if _is_gate_error(exc):
                raise
            if attempt >= limit:
                return {
                    "sent": False,
                    "status": None,
                    "attempts": attempt,
                    "payload": rendered_or_fallback(None),
                    "error": str(exc) or repr(exc),
                }
            _safe_sleep(do_sleep, _delay_for(delay_values, attempt - 1))
            continue

        status = _field(result, "status", None)
        if status is not None:
            try:
                status = int(status)
            except Exception:  # noqa: BLE001 - an unusable status is no status
                status = None

        sent_field = _field(result, "sent", None)
        if sent_field is None:
            sent = True if status is None else status < 400
        else:
            try:
                sent = bool(sent_field)
            except Exception:  # noqa: BLE001 - fall back to the status
                sent = True if status is None else status < 400

        retryable = status == 429 or (status is not None and status >= 500)
        if retryable and attempt < limit:
            _safe_sleep(do_sleep, _delay_for(delay_values, attempt - 1))
            continue

        if retryable:
            sent = False
        error = ""
        if not sent and status is not None:
            error = "webhook responded with status %s" % (status,)
        return {
            "sent": sent,
            "status": status,
            "attempts": attempt,
            "payload": rendered_or_fallback(_field(result, "payload", None)),
            "error": error,
        }

    # Unreachable: the loop returns on its last attempt. Kept for safety.
    return {
        "sent": False,
        "status": None,
        "attempts": limit,
        "payload": rendered_or_fallback(None),
        "error": "",
    }
