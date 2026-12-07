"""superleader.webhook_retry - retry transient webhook failures.

One busy minute at the receiving end should not lose a lead's ask, so
:func:`send_with_retry` re-sends through :func:`superleader.webhook.send`
(keeping the ``dm_rules`` gate on every attempt) when the receiving end
answers 429 or 5xx, or when the transport raises. Other statuses are not
retried: a 400 will not fix itself.
"""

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
    value = getattr(result, name, _MISSING)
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
    except TypeError:
        return (delays,)


def _delay_for(delay_values, retry_index):
    """Delay before retry ``retry_index`` (0-based), reusing the last one."""
    if not delay_values:
        return 0.0
    return delay_values[min(retry_index, len(delay_values) - 1)]


def _rendered_fallback(payload):
    """Best-effort rendered payload when every attempt raised."""
    render = getattr(webhook, "_render_payload", None)
    if callable(render):
        try:
            return render(payload)
        except Exception:  # noqa: BLE001 - fall back to the given payload
            return payload
    return payload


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
    except (TypeError, ValueError, OverflowError):
        raise ValueError("max_attempts must be at least 1") from None
    if limit < 1:
        raise ValueError("max_attempts must be at least 1")

    delay_values = _normalize_delays(delays)
    do_sleep = time.sleep if sleep is None else sleep
    rendered_cache = _UNSET

    def rendered_or_fallback(result_payload):
        nonlocal rendered_cache
        if result_payload is not None:
            return result_payload
        if rendered_cache is _UNSET:
            rendered_cache = _rendered_fallback(payload)
        return rendered_cache

    if dry_run:
        result = webhook.send(url, payload, transport=transport, dry_run=True)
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
        except ValueError:
            # The dm_rules gate (via webhook.send) rejects disallowed
            # payloads with ValueError; that is not a transient failure.
            raise
        except Exception as exc:  # noqa: BLE001 - reported in the result
            if attempt >= limit:
                return {
                    "sent": False,
                    "status": None,
                    "attempts": attempt,
                    "payload": rendered_or_fallback(None),
                    "error": str(exc) or repr(exc),
                }
            do_sleep(_delay_for(delay_values, attempt - 1))
            continue

        status = _field(result, "status", None)
        if status is not None:
            try:
                status = int(status)
            except (TypeError, ValueError, OverflowError):
                status = None

        sent_field = _field(result, "sent", None)
        if sent_field is None:
            sent = True if status is None else status < 400
        else:
            sent = bool(sent_field)

        retryable = status == 429 or (status is not None and status >= 500)
        if retryable and attempt < limit:
            do_sleep(_delay_for(delay_values, attempt - 1))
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
