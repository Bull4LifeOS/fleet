"""superleader.notice_log - record every outbound notice outcome in the event log.

A refused DM returns ``None`` and leaves no trace at the sink, and a sent one
leaves a trace only in that sink, so a lead auditing what the fleet told people
had to re-read every sink or re-run ``dm_rules`` to learn why a notice never
left. One call per attempt writes a ``notice`` event to the shared log the fleet
views already read, keeping the refusal reason from ``dm_rules``::

    notice_log.record(events_path, "sent", "HELP review row r1", row="r1", agent=me)
    notice_log.record(events_path, "refused", text, reason=verdict["why"], row=row)

Only the standard library is used, and a missing log path writes nothing.
"""

try:
    from . import events as _events_mod
except ImportError:  # pragma: no cover - exercised only without the package
    import events as _events_mod

__all__ = ["record"]

_KIND = "notice"

# events.py keeps the kinds it accepts in a fixed tuple owned by that module,
# which this row does not touch: the notice kind is registered here once at
# import instead. Without it events.append refuses the kind by name.
if _KIND not in _events_mod.KINDS:  # pragma: no branch - idempotent registration
    _events_mod.KINDS = tuple(_events_mod.KINDS) + (_KIND,)


def record(path, status, text, reason=None, row=None, agent=None):
    """Append one ``notice`` event for an outbound notice outcome.

    ``status`` is the outcome word (``"sent"``, or ``"refused"`` with the
    ``dm_rules`` ``why`` in ``reason``) and ``text`` is what the fleet tried
    to tell someone; ``row`` and ``agent`` tie the notice to the work it came
    from. A missing or empty ``path`` writes nothing and returns ``None``: no
    event log configured is not an error. I/O failures propagate from
    :func:`superleader.events.append`, so the caller knows the outcome was
    not recorded.
    """
    if not path:
        return None
    return _events_mod.append(
        path, _KIND, agent, row=row, status=status, text=text, reason=reason
    )