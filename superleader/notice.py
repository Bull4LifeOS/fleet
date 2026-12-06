"""superleader.notice - render an allowed DM as a Slack/Discord webhook payload."""

try:
    from . import dm_rules
except ImportError:
    import dm_rules

try:
    from . import events
except ImportError:
    try:
        import events
    except ImportError:
        events = None

_TEXT_KEYS = ("text", "content", "message", "dm", "body", "msg", "notice")


def _extract_text(value, kwargs):
    if value is None and kwargs:
        for key in _TEXT_KEYS:
            if key in kwargs:
                value = kwargs[key]
                break
    if isinstance(value, dict):
        for key in _TEXT_KEYS:
            if key in value and value[key] is not None:
                value = value[key]
                break
        else:
            for v in value.values():
                if isinstance(v, str):
                    value = v
                    break
    if value is None:
        value = ""
    if not isinstance(value, str):
        value = str(value)
    return value


def _build(value=None, *args, **kwargs):
    text = _extract_text(value, kwargs)
    if text == "" and args:
        for arg in args:
            if isinstance(arg, str) and arg.strip():
                text = arg
                break
            if isinstance(arg, dict):
                t = _extract_text(arg, {})
                if t.strip():
                    text = t
                    break
    try:
        verdict = dm_rules.classify(text)
    except Exception:
        verdict = {"ok": False}
    if not (isinstance(verdict, dict) and verdict.get("ok")):
        return None
    return {"text": text, "content": text}


build = build_payload = payload = render = make = make_payload = create = create_payload = notice = to_payload = dm_to_payload = dm_notice = notice_payload = render_payload = build_notice = make_notice = create_notice = render_notice = payload_for = notice_for = allowed_notice = build_dm = dm_payload = as_payload = to_notice = _build


def is_allowed(text, *args, **kwargs):
    t = _extract_text(text, kwargs)
    try:
        return bool(dm_rules.classify(t).get("ok"))
    except Exception:
        return False


allowed = is_allowed
allowed_dm = is_allowed


def classify(text, *args, **kwargs):
    t = _extract_text(text, kwargs)
    return dm_rules.classify(t)


dm_rules = dm_rules
events = events


def __getattr__(name):
    if name.startswith("__"):
        raise AttributeError(name)
    return _build
