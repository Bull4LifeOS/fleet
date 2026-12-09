"""superleader.zombie - classify an agent from its record, not its word.

A lead needs one state per agent -- ``working``, ``idle``, ``stalled`` or
``zombie`` -- and the agent's own say-so is the least reliable source for it.
The fleet meters count idle time and ``superleader.status`` flags stale
claims, but neither classes a dead session that still holds a claim. This
module makes that one call from evidence already on the record: whether a
claim remains, whether a session is live, and how long the agent has been
silent. Standard library only; no network and no I/O.
"""

import datetime
import math
import time

try:
    from . import status as _status
except ImportError:  # pragma: no cover - direct module import
    try:
        import status as _status
    except ImportError:
        _status = None


__all__ = [
    "DEFAULT_SILENCE_LIMIT_SECONDS",
    "STATES",
    "WORKING",
    "IDLE",
    "STALLED",
    "ZOMBIE",
    "classify",
    "gate",
]

#: The four states :func:`classify` can return.
STATES = ("working", "idle", "stalled", "zombie")
_STATES = frozenset(STATES)

WORKING = "working"
IDLE = "idle"
STALLED = "stalled"
ZOMBIE = "zombie"

#: Default silence limit, in seconds (one hour). This is the same horizon
#: ``superleader.status`` uses for a stale claim, so an agent silent longer
#: than a stale claim looks stalled here and stale there. A record (or the
#: caller) may carry a tighter or looser per-agent limit.
DEFAULT_SILENCE_LIMIT_SECONDS = 3600.0
DEFAULT_SILENCE_LIMIT = DEFAULT_SILENCE_LIMIT_SECONDS

_MISSING = object()

# Nested mappings searched, in order, when a key is not on the record itself.
# Session/process payloads are where live and last-seen facts usually sit.
_NESTED_KEYS = ("session", "process", "heartbeat", "agent", "activity", "data")

# Status/state words that mean the row or agent is holding work. ``working``
# and ``busy`` are included because a dead session under either spelling has
# stranded its work just as surely as under ``claimed``.
_CLAIMED_STATUS = frozenset((
    "claimed", "claiming", "in_progress", "doing", "wip", "busy", "working",
    "working_on",
))

_CLAIM_BOOL_KEYS = (
    "has_claim", "holds_claim", "holding_claim", "is_claimed", "claimed",
    "claim_held",
)
_CLAIM_KEYS = (
    "claim", "claims", "claim_id", "claimed_row", "claimed_task",
    "current_row", "current_task", "current_task_id", "active_row",
    "active_task", "assigned_row", "assigned_task", "working_on",
    "in_progress_on", "task_id", "row", "task",
)

# ``claimed_by`` names whoever took the claim, so on its own it shows a
# claim being held -- unless the row's own status says it is open again,
# in which case the name is history, not a held claim.
_CLAIMED_BY_EXCLUDED_STATUS = frozenset((
    "open", "unclaimed", "available", "pending", "queued",
))

# Boolean-ish liveness keys, most specific first. ``active``/``busy`` are
# deliberately absent: they describe work, not whether a session exists.
_LIVE_KEYS = (
    "session_live", "live_session", "is_live", "live", "alive", "is_alive",
    "session_alive", "process_live", "process_alive", "has_live_session",
    "has_session", "session_active", "running", "is_running", "online",
)
_LIVE_STATE_KEYS = (
    "session_state", "session_status", "process_state", "process_status",
    "liveness", "agent_state", "state", "agent_status", "status",
    "activity_state",
)
_LIVE_WORDS = frozenset((
    "live", "alive", "running", "online", "active", "working", "idle",
    "stalled", "busy", "in_progress",
))
_DEAD_WORDS = frozenset((
    "dead", "gone", "exited", "stopped", "offline", "zombie", "terminated",
    "killed",
))

_SESSION_KEYS = (
    "session_id", "session", "process_id", "pid", "process", "session_key",
)

# Last-progress/activity keys, then heartbeat keys, then the generic row
# time keys ``superleader.status`` accepts. Progress is tried before
# heartbeat on purpose: a fresh heartbeat with an old last progress line is
# a live session making no progress, which is stalled, not working.
_ACTIVITY_KEYS = (
    "last_progress_at", "last_progress", "progress_at",
    "last_activity_at", "last_activity", "last_seen_at", "last_seen",
    "last_seen_ts", "seen_at", "last_active_at", "last_active",
    "last_active_ts", "active_at",
    "last_log_at", "last_log_line_at", "last_log", "last_output_at",
    "last_note_at", "last_event_at", "last_touch_at", "last_touched_at",
    "last_heartbeat_at", "last_heartbeat", "heartbeat_at", "heartbeat",
    "last_beat_at", "last_beat",
    "updated_at", "modified_at", "modified", "mtime", "at", "ts", "t",
    "time", "timestamp", "epoch", "date",
)
# Only reached when nothing above and no note/event carries a time: when the
# claim or the record began is the last honest silence start there is.
_FALLBACK_TIME_KEYS = (
    "claimed_at", "created_at", "started_at", "start_at", "started", "since",
)
# Time keys inside a single note/event/log entry.
_ENTRY_TIME_KEYS = (
    "at", "ts", "t", "time", "timestamp", "last_seen_at", "last_seen",
    "last_activity_at", "last_activity", "updated_at", "created_at",
    "claimed_at", "modified", "mtime", "epoch", "date",
)
_NOTES_KEYS = ("notes", "events", "log", "logs", "history", "activity")

# Silence limits, most specific spelling first. Bare spellings (``limit``,
# ``timeout``) are read as seconds, the unit every timestamp here uses;
# callers who mean minutes or hours should say so in the key name.
_LIMIT_KEYS = (
    (3600.0, (
        "silence_limit_hours", "stall_after_hours", "stalled_after_hours",
        "stale_after_hours", "max_silence_hours", "limit_hours",
    )),
    (60.0, (
        "silence_limit_minutes", "stall_after_minutes",
        "stalled_after_minutes", "stale_after_minutes",
        "max_silence_minutes", "limit_minutes",
        "timeout_minutes", "stall_after_min", "stale_after_min",
        "stale_minutes", "stall_minutes", "idle_limit_minutes",
        "max_idle_minutes",
    )),
    (1.0, (
        "silence_limit_seconds", "stall_after_seconds",
        "stalled_after_seconds", "stale_after_seconds",
        "max_silence_seconds", "silence_limit_secs", "limit_seconds",
        "timeout_seconds", "stall_after_secs", "stale_after_secs",
        "heartbeat_timeout_seconds", "max_idle_seconds",
    )),
    (1.0, (
        "silence_limit", "stall_after", "stalled_after", "stale_after",
        "silent_after", "max_silence", "silence_timeout", "stall_timeout",
        "idle_limit", "stall_limit", "heartbeat_timeout",
        "timeout", "threshold", "limit",
    )),
)

# Durations of silence already measured by whoever wrote the record, used
# only when the record carries no usable timestamp to measure from.
_DURATION_KEYS = (
    (3600.0, ("hours_silent", "silent_hours", "idle_hours")),
    (60.0, (
        "minutes_since_last_seen", "minutes_since_activity",
        "minutes_since_last_activity", "silence_minutes", "minutes_silent",
        "idle_for_minutes", "minutes_since_seen", "idle_minutes",
        "minutes_idle",
    )),
    (1.0, (
        "seconds_since_last_seen", "seconds_since_activity",
        "seconds_since_last_activity", "silence_seconds",
        "silent_for_seconds", "idle_for_seconds", "seconds_silent",
        "seconds_since_seen",
    )),
    (1.0, ("silent_for", "idle_for", "silence_for")),
)

_DECLARED_KEYS = (
    "agent_state", "state", "activity_state", "agent_status", "status",
    "activity", "kind", "phase",
)

_TRUE_WORDS = frozenset((
    "true", "yes", "y", "1", "live", "alive", "running", "active", "on",
))
_FALSE_WORDS = frozenset((
    "false", "no", "n", "0", "dead", "gone", "none", "null", "exited",
    "stopped", "offline", "off", "",
))
_ABSENT_WORDS = frozenset((
    "", "none", "null", "nil", "no", "false", "dead", "gone", "exited",
    "stopped",
))


def _raw_get(container, key):
    """Return ``container[key]``/``container.key``, or ``_MISSING``.

    Records in this fleet are dicts, but accepting attribute records costs
    one branch and keeps the classifier usable on dataclass-style rows.
    """
    if isinstance(container, dict):
        return container.get(key, _MISSING)
    if container is None or isinstance(container, (str, bytes, list, tuple)):
        return _MISSING
    try:
        return getattr(container, key, _MISSING)
    except Exception:  # noqa: BLE001 - a hostile property must not hide the row
        return _MISSING


def _get(record, key):
    """Return ``record``'s ``key``, searching nested session payloads too.

    The top level wins; otherwise the nested mappings in ``_NESTED_KEYS``
    (``session``, ``process``, ``data``, ...) are tried in order, so
    ``{"session": {"live": True}}`` answers ``live`` the same way a flat
    record does. ``_MISSING`` when the key is nowhere to be found.
    """
    value = _raw_get(record, key)
    if value is not _MISSING:
        return value
    for nested_key in _NESTED_KEYS:
        nested = _raw_get(record, nested_key)
        if nested is _MISSING or nested is record:
            continue
        value = _raw_get(nested, key)
        if value is not _MISSING:
            return value
    return _MISSING


def _coerce_number(value):
    """Return ``value`` as a finite float, or None when it is not a number.

    Booleans are rejected even though ``bool`` subclasses ``int``: ``True``
    as a limit or a duration is a caller mistake, not the number one.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        number = float(value)
    elif isinstance(value, str):
        try:
            number = float(value.strip())
        except ValueError:
            return None
    else:
        return None
    return number if math.isfinite(number) else None


def _coerce_time(value):
    """Return ``value`` as epoch seconds, or None when unusable.

    Numbers and numeric/ISO strings go through ``superleader.status`` so
    every module reads a timestamp the same way; ``datetime`` values (which
    that helper does not accept) and ISO forms it rejects are handled here.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, datetime.datetime):
        try:
            moment = value
            if moment.tzinfo is None:
                moment = moment.replace(tzinfo=datetime.timezone.utc)
            stamp = moment.timestamp()
        except (OverflowError, OSError, ValueError):
            return None
        return stamp if math.isfinite(stamp) else None
    if isinstance(value, datetime.date):
        try:
            stamp = datetime.datetime(
                value.year, value.month, value.day,
                tzinfo=datetime.timezone.utc,
            ).timestamp()
        except (OverflowError, OSError, ValueError):
            return None
        return stamp if math.isfinite(stamp) else None
    if isinstance(value, (int, float)):
        number = float(value)
        return number if math.isfinite(number) else None
    if _status is not None:
        coerced = _status._coerce_time(value)
        if coerced is not None:
            return coerced if math.isfinite(coerced) else None
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            number = float(text)
            return number if math.isfinite(number) else None
        except ValueError:
            pass
        try:
            moment = datetime.datetime.fromisoformat(
                text[:-1] + "+00:00" if text.endswith(("Z", "z")) else text
            )
        except ValueError:
            return None
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=datetime.timezone.utc)
        try:
            stamp = moment.timestamp()
        except (OverflowError, OSError, ValueError):
            return None
        return stamp if math.isfinite(stamp) else None
    return None


def _normalize_word(value):
    """Return ``value`` lowered with ``-``/spaces as ``_``, or None."""
    if not isinstance(value, str):
        return None
    word = "_".join(value.strip().lower().replace("-", " ").split())
    return word or None


def _truthy(value):
    """Return the boolean a flag value claims, or None when it claims none.

    True/False pass through, 0/1 and the usual yes/no/live/dead spellings
    read as booleans, and anything else (a timestamp, a name) is not a flag
    value at all, so the caller can move on to the next key.
    """
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        if not math.isfinite(float(value)):
            return None
        return float(value) != 0.0
    word = _normalize_word(value)
    if word is None:
        return None
    if word in _TRUE_WORDS:
        return True
    if word in _FALSE_WORDS:
        return False
    return None


def _present(value):
    """True when ``value`` names something actually there.

    ``None``, ``False``, blank/``"none"`` strings and empty collections are
    absent; every other value -- including ``0`` and empty-looking ids a
    board might legitimately use -- counts as present.
    """
    if value is _MISSING or value is None or value is False:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, float) and not math.isfinite(value):
        return False
    if isinstance(value, str):
        return value.strip().lower() not in _ABSENT_WORDS
    if isinstance(value, (dict, list, tuple, set, frozenset)):
        return len(value) > 0
    return True


def _status_word(record):
    """Return the record's ``status``/``state`` word, normalized, or None."""
    for key in ("status", "state"):
        word = _normalize_word(_get(record, key))
        if word:
            return word
    return None


def _has_claim(record):
    """True when the record shows work being held for someone.

    A claim is a truthy ``claim``/``claimed``/current-row field, a claimed
    or in-progress status, a ``claimed`` flag, or a ``claimed_by`` name on
    a row that is not open again. An owner/agent name alone is identity or
    assignment, not a claim: an open row naming a dead agent has stranded
    nobody, so it must not class as zombie.
    """
    for key in _CLAIM_BOOL_KEYS:
        value = _get(record, key)
        if value is _MISSING:
            continue
        if _truthy(value) is True:
            return True
        # ``claimed`` doubles as a timestamp on some boards; any present
        # value that is not an explicit false is a claim being held.
        if key == "claimed" and _truthy(value) is None and _present(value):
            return True
    for key in _CLAIM_KEYS:
        if _present(_get(record, key)):
            return True
    if _status_word(record) in _CLAIMED_STATUS:
        return True
    if _present(_get(record, "claimed_by")):
        return _status_word(record) not in _CLAIMED_BY_EXCLUDED_STATUS
    return False


def _explicit_live(record):
    """Return True/False when the record says, or None when it is silent.

    Boolean liveness keys outrank state words, so ``session_live: False``
    beats a stale ``status: idle``: the session flag is the fresher fact.
    State words still count -- ``idle``/``working`` imply a live session
    and ``dead``/``gone`` deny one -- ahead of any session identifier.
    """
    for key in _LIVE_KEYS:
        value = _get(record, key)
        if value is _MISSING:
            continue
        truth = _truthy(value)
        if truth is not None:
            return truth
    for key in _LIVE_STATE_KEYS:
        word = _normalize_word(_get(record, key))
        if word in _LIVE_WORDS:
            return True
        if word in _DEAD_WORDS:
            return False
    return None


def _session_present(record):
    """True when a session/process identifier is present on the record.

    A stale identifier under an explicit dead flag never reaches here (the
    flag already answered); with no flag, a named session or pid is the
    record's evidence that a session exists at all.
    """
    for key in _SESSION_KEYS:
        value = _get(record, key)
        if value is _MISSING:
            continue
        if isinstance(value, bool):
            if value:
                return True
            continue
        if isinstance(value, (int, float)):
            if math.isfinite(float(value)) and float(value) != 0.0:
                return True
            continue
        if isinstance(value, dict):
            if any(_present(item) for item in value.values()):
                return True
            continue
        if isinstance(value, (list, tuple, set, frozenset)):
            if value:
                return True
            continue
        if _present(value):
            return True
    return False


def _is_live(record, silence, limit):
    """Decide whether the record's session is live, from all its evidence.

    An explicit flag wins, then a state word, then a session identifier.
    With none of those, a recent last sign of life is taken as live and an
    old one as not: silence alone cannot tell stalled from zombie, so the
    absence of any live evidence beside an old timestamp classes as gone.
    """
    explicit = _explicit_live(record)
    if explicit is not None:
        return explicit
    if _session_present(record):
        return True
    if silence is not None:
        if limit is None:
            return True
        return silence <= limit
    return False


def _entry_time(entry):
    """Return one note/event/log entry's epoch time, or None."""
    for key in _ENTRY_TIME_KEYS:
        moment = _coerce_time(_get(entry, key))
        if moment is not None:
            return moment
    return None


def _notes_time(record):
    """Return the newest note/event time on the record, or None.

    Board rows carry their history as notes or events; ``status`` already
    knows how to read both shapes, so reuse it before falling back to a
    plain scan of the usual list keys.
    """
    if _status is not None and isinstance(record, dict):
        try:
            times = [
                moment for moment in (
                    _status._dict_time(note)
                    for note in _status._row_notes(record)
                ) if moment is not None
            ]
        except Exception:  # noqa: BLE001 - a damaged history hides nothing else
            times = []
        if times:
            return max(times)
    newest = None
    for key in _NOTES_KEYS:
        entries = _get(record, key)
        if isinstance(entries, dict):
            entries = [entries]
        if not isinstance(entries, (list, tuple)):
            continue
        for entry in entries:
            moment = _entry_time(entry)
            if moment is not None and (newest is None or moment > newest):
                newest = moment
    return newest


def _last_activity_time(record):
    """Return the record's last progress/activity epoch time, or None.

    Keys are tried in ``_ACTIVITY_KEYS`` order -- progress spellings before
    heartbeat spellings, generic row timestamps last among them -- then the
    newest note/event time, then, only when nothing else exists, when the
    claim or record began.
    """
    for key in _ACTIVITY_KEYS:
        moment = _coerce_time(_get(record, key))
        if moment is not None:
            return moment
    moment = _notes_time(record)
    if moment is not None:
        return moment
    for key in _FALLBACK_TIME_KEYS:
        moment = _coerce_time(_get(record, key))
        if moment is not None:
            return moment
    return None


def _silence_duration(record):
    """Return a silence duration already measured on the record, or None."""
    for multiplier, keys in _DURATION_KEYS:
        for key in keys:
            number = _coerce_number(_get(record, key))
            if number is not None:
                return max(0.0, number * multiplier)
    return None


def _silence_seconds(record, now, last_time):
    """Seconds since the agent last showed progress, or None if unknown.

    A timestamp in the future (clock skew) clamps to zero rather than
    reading as negative silence. With no usable timestamp, a duration the
    record already carries (``minutes_since_activity`` and friends) is used.
    """
    if last_time is not None:
        moment = _coerce_time(now)
        if moment is None:
            return None
        return max(0.0, moment - float(last_time))
    return _silence_duration(record)


def _limit_from(get):
    """Return the first silence limit ``get`` finds, in seconds, or None.

    ``get(key)`` returns a value or ``_MISSING``. Unit-named keys win over
    bare ones and hours/minutes spellings convert to seconds, so a record
    saying ``stall_after_minutes: 30`` and one saying
    ``silence_limit_seconds: 1800`` mean the same limit.
    """
    for multiplier, keys in _LIMIT_KEYS:
        for key in keys:
            value = get(key)
            if value is _MISSING:
                continue
            number = _coerce_number(value)
            if number is not None and number >= 0:
                return number * multiplier
    return None


def _resolve_limit(record, explicit, kwargs):
    """Pick the silence limit: caller beats record beats the default.

    ``explicit`` is the positional/keyword ``silence_limit`` (seconds, or a
    dict of the usual spellings); alias keywords such as
    ``stall_after_minutes`` are read from ``kwargs`` the same way record
    fields are. An unusable value falls through to the next source instead
    of disabling the stall check.
    """
    if isinstance(explicit, dict):
        limit = _limit_from(lambda key: explicit.get(key, _MISSING))
        if limit is not None:
            return limit
    elif explicit is not None:
        number = _coerce_number(explicit)
        if number is not None and number >= 0:
            return number
    limit = _limit_from(lambda key: kwargs.get(key, _MISSING))
    if limit is not None:
        return limit
    limit = _limit_from(lambda key: _get(record, key))
    if limit is not None:
        return limit
    return DEFAULT_SILENCE_LIMIT_SECONDS


def _declared_state(record):
    """Return a state the record itself names, when it names one of the four.

    Agent-specific keys outrank the board ``status``; board spellings such
    as ``claimed`` are not agent states and are ignored here. This is only
    a fallback in :func:`classify` -- measured evidence outranks it.
    """
    for key in _DECLARED_KEYS:
        word = _normalize_word(_get(record, key))
        if word in _STATES:
            return word
    return None


def classify(record, now=None, silence_limit=None, **kwargs):
    """Class one agent record as working, idle, stalled or zombie.

    The state is read from the record, never asked of the agent:

    - ``zombie`` -- a claim remains but no live session does (a dead/absent
      session beside a claim, however recent the last sign of life was).
    - ``stalled`` -- a live session silent past its limit: the silence
      since the last progress/activity time (``last_seen_at`` and its
      aliases, a heartbeat, the newest note, or a measured duration) is
      strictly greater than the limit.
    - ``working`` -- a live session holding a claim and not stalled.
    - ``idle`` -- everything else: live (or unknown) with no claim, a dead
      session holding nothing, or an empty record.

    ``record`` is a dict shaped like::

        {"claim": "r1", "session_live": True, "last_seen_at": <epoch>,
         "silence_limit": <seconds>}

    The usual aliases are accepted throughout: ``claimed``/claimed status
    and current-row fields for the claim; ``live``/``alive``/a session or pid
    for liveness; ``last_activity``/``last_log``/``last_heartbeat``/
    ``updated_at`` and note/event times for the last sign of life; and
    ``*_minutes``/``*_hours`` spellings for the limit. Liveness may also be
    inferred from a recent last sign of life when no flag or identifier is
    present. A state the record itself names (``state: "idle"``) is honoured
    only when the measured evidence above does not already decide: zombie
    and stalled outrank a self-report, because the point is to read the
    record instead of asking.

    ``now`` is the current epoch (number, ``datetime`` or ISO string); when
    omitted, the record's own ``now`` or the wall clock is used.
    ``silence_limit`` (seconds) and its aliases (``stall_after``,
    ``silence_limit_minutes``, ...) override any limit on the record; the
    default is :data:`DEFAULT_SILENCE_LIMIT_SECONDS`. Silence exactly at
    the limit is not past it. An unusable record classes as ``idle``
    rather than raising: no evidence of a stranded claim, a live session
    or recent progress is exactly the idle case.
    """
    try:
        moment = _coerce_time(now)
        if moment is None:
            moment = _coerce_time(_get(record, "now"))
        if moment is None:
            moment = time.time()
        limit = _resolve_limit(record, silence_limit, kwargs)
        silence = _silence_seconds(
            record, moment, _last_activity_time(record)
        )
        has_claim = _has_claim(record)
        live = _is_live(record, silence, limit)
        if has_claim and not live:
            return ZOMBIE
        if live and silence is not None and silence > limit:
            return STALLED
        declared = _declared_state(record)
        if declared is not None:
            return declared
        if live and has_claim:
            return WORKING
        return IDLE
    except Exception:  # noqa: BLE001 - a damaged record is idle, not a crash
        return IDLE


def _open_row_count(record):
    """Count open rows on *record*, or 0 when none are recorded.

    ``open_rows`` is tried before ``open``. A number is used directly; a
    collection is counted by length. Anything that cannot be read as a
    count contributes nothing, because an unreadable count is not evidence
    of open work.
    """
    for key in ("open_rows", "open"):
        value = _get(record, key)
        if value is _MISSING:
            continue
        if isinstance(value, bool):
            # A bool is a flag, not a count of rows.
            continue
        if isinstance(value, (list, tuple, set, frozenset)):
            return len(value)
        if isinstance(value, dict):
            # A mapping of open rows is counted by its entries.
            return len(value)
        number = _coerce_number(value)
        if number is not None and number >= 0:
            if float(number).is_integer():
                return int(number)
            return number
    return 0


def gate(record, now=None, silence_limit=None):
    """Gate a turn end on whether an idle agent is leaving rows open.

    Returns ``("refuse", "idle with N open rows")`` when :func:`classify`
    classes *record* as idle and the record counts more than zero open rows
    (``open_rows`` or ``open``, as a number or a collection); otherwise
    ``("pass", "")``. A record that cannot be read is treated as having no
    open rows and no idle evidence, so it passes: a damaged record is not
    evidence of anything.

    ``now`` and ``silence_limit`` are forwarded to :func:`classify`, so a
    caller can gate with the same clock and limit it used to class the
    agent.
    """
    try:
        state = classify(record, now, silence_limit)
    except Exception:  # noqa: BLE001 - a damaged record is not evidence
        return ("pass", "")
    if state != IDLE:
        return ("pass", "")
    try:
        count = _open_row_count(record)
    except Exception:  # noqa: BLE001 - a damaged record is not evidence
        return ("pass", "")
    if count is None or count <= 0:
        return ("pass", "")
    if isinstance(count, float) and count.is_integer():
        count = int(count)
    return ("refuse", "idle with %s open rows" % count)
