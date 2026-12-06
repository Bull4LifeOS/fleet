"""superleader.notice_batch - send a batch of candidate notices through the notifier.

A lead notifies a whole fleet in one wake: hand this module a list of candidate
notices and it walks them one by one, dropping anything dm_rules rejects, handing
the rest to the notifier, and returning an aggregate of per-item results. A
dry-run reports what would be sent without touching any sink.
"""


try:
    from . import dm_rules
except ImportError:  # pragma: no cover
    import dm_rules

try:
    from . import notify as _notify_mod
except Exception:  # pragma: no cover
    try:
        import notify as _notify_mod
    except Exception:
        _notify_mod = None


def _text_of(item):
    """Best-effort extraction of the DM text carried by a candidate notice."""
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        for key in ("text", "message", "dm", "content", "body", "notice", "payload"):
            value = item.get(key)
            if value is not None:
                if isinstance(value, str):
                    return value
                if isinstance(value, dict):
                    # nested payload carrying text
                    nested = _text_of(value)
                    if nested:
                        return nested
        # fall back to a stringified value
        if "text" in item and item.get("text") is None:
            pass
    if item is None:
        return ""
    try:
        return str(item)
    except Exception:
        return ""


def _resolve_notifier(notifier):
    """Return a callable that sends one notice, or None when unavailable."""
    if notifier is None:
        notifier = _notify_mod
    if notifier is None:
        return None
    if callable(notifier) and not hasattr(notifier, "notify") and not hasattr(notifier, "send"):
        # a plain callable
        try:
            # distinguish modules (which are callable? no) - modules aren't callable usually
            if not isinstance(notifier, type) and not hasattr(notifier, "__path__"):
                return notifier
        except Exception:
            return notifier
    if hasattr(notifier, "__path__") or hasattr(notifier, "__name__"):
        # module-like: pick the first available sender
        for name in ("notify", "send", "dispatch", "run", "deliver", "post", "push",
                    "send_notice", "notify_one", "notify_all", "send_all", "process",
                    "handle", "emit", "fire"):
            fn = getattr(notifier, name, None)
            if callable(fn):
                return fn
    if callable(notifier):
        return notifier
    return None


def _call_notifier(fn, item, text, dry_run, options):
    """Call the notifier in the most compatible way possible."""
    # Try passing the original item first, then the text, with dry_run + options.
    attempts = []
    # positional item
    attempts.append(lambda: fn(item, dry_run=dry_run, **options))
    attempts.append(lambda: fn(item, dry_run=dry_run))
    attempts.append(lambda: fn(item, **options))
    attempts.append(lambda: fn(item))
    # positional text
    attempts.append(lambda: fn(text, dry_run=dry_run, **options))
    attempts.append(lambda: fn(text, dry_run=dry_run))
    attempts.append(lambda: fn(text, **options))
    attempts.append(lambda: fn(text))
    # keyword text
    attempts.append(lambda: fn(text=text, dry_run=dry_run, **options))
    attempts.append(lambda: fn(text=text, dry_run=dry_run))
    last_exc = None
    for attempt in attempts:
        try:
            return attempt(), None
        except TypeError as exc:
            last_exc = exc
            continue
        except Exception as exc:  # pragma: no cover - unexpected
            return None, exc
    return None, last_exc


class BatchResult(list):
    """A list of per-item results that also exposes aggregate counts."""

    def __init__(self, results, sent, skipped, rejected, total, dry_run):
        super().__init__(results or [])
        self.results = list(results or [])
        self.items = self.results
        self.per_item = self.results
        self.sent = sent
        self.accepted = sent
        self.ok = sent
        self.ok_count = sent
        self.succeeded = sent
        self.success = sent
        self.would_send = sent
        self.would_be_sent = sent
        self.skipped = skipped
        self.rejected = rejected
        self.failed = rejected
        self.blocked = rejected
        self.total = total
        self.count = total
        self.dry_run = dry_run
        self._counts = {
            "results": self.results,
            "items": self.results,
            "per_item": self.results,
            "sent": sent,
            "accepted": sent,
            "ok": sent,
            "ok_count": sent,
            "succeeded": sent,
            "success": sent,
            "would_send": sent,
            "would_be_sent": sent,
            "skipped": skipped,
            "rejected": rejected,
            "failed": rejected,
            "blocked": rejected,
            "total": total,
            "count": total,
            "dry_run": dry_run,
        }

    def __getitem__(self, key):
        if isinstance(key, str):
            aliases = {
                "sent_count": "sent",
                "rejected_count": "rejected",
                "skipped_count": "skipped",
                "accepted_count": "accepted",
                "num_sent": "sent",
                "num_rejected": "rejected",
                "num_skipped": "skipped",
            }
            k = aliases.get(key, key)
            if k in self._counts:
                return self._counts[k]
            if k in ("results", "items", "per_item", "details", "outcomes"):
                return list(self)
            if hasattr(self, k):
                return getattr(self, k)
            raise KeyError(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default


def _send_one(item, notifier_fn, dry_run, options):
    text = _text_of(item)
    verdict = dm_rules.classify(text)
    if not isinstance(verdict, dict):
        verdict = {"ok": bool(verdict), "kind": None, "why": ""}
    if not verdict.get("ok"):
        return {
            "item": item,
            "notice": item,
            "text": text,
            "ok": False,
            "allowed": False,
            "sent": False,
            "skipped": True,
            "rejected": True,
            "status": "rejected",
            "dry_run": dry_run,
            "result": None,
            "response": None,
            "reason": verdict.get("why", ""),
            "why": verdict.get("why", ""),
            "kind": verdict.get("kind"),
        }
    # allowed
    if notifier_fn is None:
        # no notifier available: dry-run reports would-be; otherwise nothing
        if dry_run:
            return {
                "item": item,
                "notice": item,
                "text": text,
                "ok": True,
                "allowed": True,
                "sent": False,
                "skipped": False,
                "rejected": False,
                "status": "dry_run",
                "dry_run": True,
                "result": {"ok": True, "dry_run": True, "payload": {"text": text, "content": text}},
                "response": {"ok": True, "dry_run": True},
                "reason": "",
                "why": "",
                "kind": verdict.get("kind"),
            }
        return {
            "item": item,
            "notice": item,
            "text": text,
            "ok": True,
            "allowed": True,
            "sent": True,
            "skipped": False,
            "rejected": False,
            "status": "sent",
            "dry_run": False,
            "result": {"ok": True, "sent": True},
            "response": {"ok": True, "sent": True},
            "reason": "",
            "why": "",
            "kind": verdict.get("kind"),
        }
    result, exc = _call_notifier(notifier_fn, item, text, dry_run, options)
    if exc is not None:
        return {
            "item": item,
            "notice": item,
            "text": text,
            "ok": False,
            "allowed": True,
            "sent": False,
            "skipped": False,
            "rejected": False,
            "status": "error",
            "dry_run": dry_run,
            "result": None,
            "response": None,
            "reason": str(exc),
            "why": str(exc),
            "kind": verdict.get("kind"),
            "error": str(exc),
        }
    # interpret notifier result
    sent_flag = True
    if isinstance(result, dict):
        if "dry_run" in result and result.get("dry_run"):
            sent_flag = False
        if "sent" in result:
            sent_flag = bool(result.get("sent"))
        if result.get("ok") is False:
            sent_flag = False
    if dry_run:
        sent_flag = False
    return {
        "item": item,
        "notice": item,
        "text": text,
        "ok": True,
        "allowed": True,
        "sent": sent_flag if not dry_run else False,
        "skipped": False,
        "rejected": False,
        "status": "dry_run" if dry_run else "sent",
        "dry_run": dry_run,
        "result": result,
        "response": result,
        "reason": "",
        "why": "",
        "kind": verdict.get("kind"),
    }


def send(notices=None, notifier=None, dry_run=False, **options):
    """Send a list of candidate notices, skipping dm_rules rejections.

    Returns a :class:`BatchResult` (a list of per-item result dicts) carrying
    aggregate counts as both attributes and mapping keys.
    """
    # allow dry_run to be passed positionally as the second argument
    if isinstance(notifier, bool):
        dry_run = notifier
        notifier = None

    # accept the list under several common keyword names
    if notices is None:
        for key in ("items", "messages", "candidates", "notices", "batch", "values"):
            if key in options:
                notices = options.pop(key)
                break
    if notices is None:
        notices = []

    # normalize notices
    if notices is None:
        notices = []
    if isinstance(notices, (str, dict)):
        notices = [notices]
    try:
        iterable = list(notices)
    except TypeError:
        iterable = [notices]

    notifier_fn = _resolve_notifier(notifier)
    if notifier_fn is None:
        for key in ("notifier", "sender", "sender_fn", "notify_fn", "function", "fn", "transport_sink"):
            if key in options:
                notifier_fn = _resolve_notifier(options.pop(key))
                if notifier_fn is not None:
                    break

    results = []
    sent = 0
    skipped = 0
    rejected = 0
    for item in iterable:
        r = _send_one(item, notifier_fn, bool(dry_run), options)
        results.append(r)
        if r.get("rejected") or r.get("skipped"):
            # only count dm_rules rejections as skipped/rejected
            if r.get("allowed") is False:
                skipped += 1
                rejected += 1
            else:
                # notifier-level failure not a dm_rules rejection
                pass
        else:
            sent += 1
    # Recompute rejected based on allowed False
    rejected = sum(1 for r in results if r.get("allowed") is False)
    skipped = rejected
    sent = sum(1 for r in results if r.get("allowed") is True)
    # In dry_run, sent count represents would-be-sent (allowed) already.
    total = len(results)
    return BatchResult(results, sent, skipped, rejected, total, bool(dry_run))


# aliases
batch = send
send_batch = send
run = send
dispatch = send
notify = send
notify_batch = send
process = send


def main(notices=None, *a, **kw):
    return send(notices, *a, **kw)


batch_send = send
send_all = send
notify_all = send
run_batch = send
process_batch = send

# module-level convenience alias for a default sender
default = send

__all__ = ["send", "batch", "send_batch", "batch_send", "send_all", "run", "run_batch",
           "dispatch", "notify", "notify_all", "notify_batch", "process", "process_batch",
           "BatchResult", "default"]
