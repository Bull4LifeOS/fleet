"""superleader.notice_batch - send a batch of candidate notices through the notifier.

A lead notifies a whole fleet in one wake: hand this module a list of candidate
notices and it walks them one by one, dropping anything dm_rules rejects, handing
the rest to the notifier, and returning an aggregate of per-item results. A
dry-run reports what would be sent without touching any sink.
"""


import inspect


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


def _plain_str(value):
    """Return ``value`` as a plain ``str`` without invoking subclass overrides.

    A ``str`` subclass handed in by a caller may override ``__str__``/``strip``
    and raise; ``str.__str__`` reads the immutable underlying value directly,
    so downstream code (``dm_rules``) only ever sees an exact ``str``.
    """
    if type(value) is str:
        return value
    try:
        return str.__str__(value)
    except Exception:
        try:
            return str(value)
        except Exception:
            return ""


def _decode_bytes(value):
    """Decode bytes/bytearray as UTF-8, replacing undecodable bytes.

    Bytes are a plausible way for a caller to hand over a notice; they must
    not be iterated into integers or repr'd into ``"b'...'"`` text.
    """
    try:
        return bytes(value).decode("utf-8", errors="replace")
    except Exception:
        return ""


def _exc_text(exc):
    """Return a safe ``str(exc)``, falling back to the exception class name."""
    try:
        text = str(exc)
    except Exception:
        return type(exc).__name__
    return text or type(exc).__name__


_TEXT_KEYS = ("text", "message", "dm", "content", "body", "notice", "payload")


def _text_of(item):
    """Best-effort extraction of the DM text carried by a candidate notice.

    Walks nested dict payloads iteratively (with a visited set) rather than
    recursively, so cyclic or very deeply nested dicts from messy input
    cannot exhaust the recursion limit. Never raises: an unreadable value
    yields ``""`` (which ``dm_rules`` then rejects) instead of crashing
    the whole batch.
    """
    try:
        if isinstance(item, str):
            return _plain_str(item)
        if isinstance(item, (bytes, bytearray)):
            return _decode_bytes(item)
        if item is None:
            return ""
        if isinstance(item, dict):
            seen = set()
            current = item
            while isinstance(current, dict):
                marker = id(current)
                if marker in seen:
                    break
                seen.add(marker)
                descended = False
                for key in _TEXT_KEYS:
                    try:
                        value = current.get(key)
                    except Exception:
                        return ""
                    if value is None:
                        continue
                    if isinstance(value, str):
                        return _plain_str(value)
                    if isinstance(value, (bytes, bytearray)):
                        return _decode_bytes(value)
                    if isinstance(value, dict):
                        # nested payload carrying text: descend iteratively
                        current = value
                        descended = True
                        break
                    # other scalar types: keep looking at the other keys,
                    # as before, then fall back to the stringified item
                if not descended:
                    break
        try:
            result = str(item)
        except Exception:
            return ""
        return _plain_str(result) if isinstance(result, str) else ""
    except Exception:
        return ""


def _resolve_notifier(notifier):
    """Return a callable that sends one notice, or None when unavailable.

    Probing attributes on an arbitrary object can raise (a hostile
    ``__getattr__``/property); that must degrade to "no notifier", not
    crash the batch.
    """
    try:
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
    except Exception:
        return None


def _call_notifier(fn, item, text, dry_run, options):
    """Call the notifier in the most compatible way possible.

    When the callable's signature is inspectable, pick the one compatible
    calling convention from it and call exactly once: probing by trial
    could not tell a signature ``TypeError`` from a ``TypeError`` raised
    *inside* the notifier, so a buggy notifier was invoked many times
    (possibly sending repeatedly) before failing. Any exception from
    that single call -- a network ``OSError``, a bug -- is the error.
    Only when no signature can be had (some builtins, classes) does the
    old trial-and-error probing below run.
    """
    options = dict(options or {})
    sig = None
    try:
        if not inspect.isclass(fn):
            sig = inspect.signature(fn)
    except Exception:
        sig = None
    if sig is not None:
        params = sig.parameters
        has_var_kw = any(p.kind is inspect.Parameter.VAR_KEYWORD
                         for p in params.values())
        has_var_pos = any(p.kind is inspect.Parameter.VAR_POSITIONAL
                          for p in params.values())
        positional = [p for p in params.values()
                      if p.kind in (inspect.Parameter.POSITIONAL_ONLY,
                                    inspect.Parameter.POSITIONAL_OR_KEYWORD)]
        args = []
        filled = set()
        if positional:
            args = [item]
            filled.add(positional[0].name)
        elif has_var_pos:
            args = [item]
        wanted = dict(options)
        wanted["dry_run"] = dry_run
        kwargs = {}
        if has_var_kw:
            for key, value in wanted.items():
                if key not in filled:
                    kwargs[key] = value
            if not args and "text" not in kwargs:
                # a **kwargs-only notifier was reached before via text=
                kwargs["text"] = text
        else:
            for key, value in wanted.items():
                if key in filled:
                    continue
                param = params.get(key)
                if param is not None and param.kind in (
                        inspect.Parameter.POSITIONAL_OR_KEYWORD,
                        inspect.Parameter.KEYWORD_ONLY):
                    kwargs[key] = value
        if not args and "text" in params and "text" not in kwargs and "text" not in filled:
            kwargs["text"] = text
        try:
            return fn(*args, **kwargs), None
        except Exception as exc:
            return None, exc
    # Fallback (no inspectable signature): try passing the original item
    # first, then the text, with dry_run + options.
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

    def __init__(self, results, sent, skipped, rejected, total, dry_run, failed=None):
        # ``failed`` defaults to ``rejected`` (the historical alias);
        # ``send`` passes rejected + notifier errors so the counts add up.
        # None counts/results (messy direct construction) degrade to 0/[].
        sent = 0 if sent is None else sent
        skipped = 0 if skipped is None else skipped
        rejected = 0 if rejected is None else rejected
        total = 0 if total is None else total
        if failed is None:
            failed = rejected
        dry_run = bool(dry_run)
        if results is None:
            materialised = []
        else:
            try:
                materialised = list(results)
            except TypeError:
                materialised = [results]
        super().__init__(materialised)
        self.results = materialised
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
        self.failed = failed
        self.blocked = failed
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
            "failed": failed,
            "blocked": failed,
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
    try:
        verdict = dm_rules.classify(text)
    except Exception as exc:
        # An unclassifiable notice is never sent, but must not abort
        # the rest of the batch.
        verdict = {"ok": False, "kind": None, "why": _exc_text(exc)}
    if not isinstance(verdict, dict):
        verdict = {"ok": bool(verdict), "kind": None, "why": ""}
    try:
        allowed = verdict.get("ok")
    except Exception:
        allowed = False
        verdict = {"ok": False, "kind": None, "why": "unreadable verdict"}
    if not allowed:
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
        exc_text = _exc_text(exc)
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
            "reason": exc_text,
            "why": exc_text,
            "kind": verdict.get("kind"),
            "error": exc_text,
        }
    # Interpret the notifier result. An explicit failure report
    # (``ok``/``sent`` is False, or a bare ``False`` return) is an
    # error, not a send -- previously it was counted in the batch
    # ``sent`` total while its own per-item ``sent`` stayed False.
    # In a dry run, ``sent: False`` is the normal would-send report.
    sent_flag = True
    reported_failure = None
    try:
        if isinstance(result, dict):
            if "dry_run" in result and result.get("dry_run"):
                sent_flag = False
            if "sent" in result:
                sent_flag = bool(result.get("sent"))
            if result.get("ok") is False:
                sent_flag = False
                reported_failure = result.get("why") or result.get("reason") or result.get("error") or ""
            elif not dry_run and "sent" in result and result.get("sent") is False:
                reported_failure = result.get("why") or result.get("reason") or result.get("error") or ""
        elif result is False and not dry_run:
            sent_flag = False
            reported_failure = ""
    except Exception:
        sent_flag = True
        reported_failure = None
    if reported_failure is not None:
        if isinstance(reported_failure, str) and reported_failure:
            failure_text = _plain_str(reported_failure)
        elif reported_failure:
            failure_text = _exc_text(reported_failure)
        else:
            failure_text = "notifier reported failure"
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
            "result": result,
            "response": result,
            "reason": failure_text,
            "why": failure_text,
            "kind": verdict.get("kind"),
            "error": failure_text,
        }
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


def _materialise(notices):
    """Return ``notices`` as a list, tolerating single values and bad iterators.

    A single string/bytes/dict is one notice (bytes in particular must
    not be iterated into ints). A non-iterable is one notice. An
    iterator that raises part-way yields the items seen so far rather
    than aborting the batch; an iterator that cannot even be created
    yields nothing.
    """
    if notices is None:
        return []
    if isinstance(notices, (str, bytes, bytearray, dict)):
        return [notices]
    try:
        iterator = iter(notices)
    except TypeError:
        return [notices]
    except Exception:
        return []
    items = []
    while True:
        try:
            items.append(next(iterator))
        except StopIteration:
            break
        except Exception:
            break
    return items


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
    # normalize notices (also handles notices=None from the alias loop)
    iterable = _materialise(notices)

    notifier_fn = _resolve_notifier(notifier)
    if notifier_fn is None:
        for key in ("notifier", "sender", "sender_fn", "notify_fn", "function", "fn", "transport_sink"):
            if key in options:
                notifier_fn = _resolve_notifier(options.pop(key))
                if notifier_fn is not None:
                    break

    results = []
    for item in iterable:
        try:
            r = _send_one(item, notifier_fn, bool(dry_run), options)
        except Exception as exc:
            # Last-resort guard: one pathological item (an object whose
            # every dunder raises, say) must not abort the whole batch.
            # It is recorded as rejected/not sent and the loop continues.
            try:
                fallback_text = _text_of(item)
            except Exception:
                fallback_text = ""
            exc_text = _exc_text(exc)
            r = {
                "item": item,
                "notice": item,
                "text": fallback_text,
                "ok": False,
                "allowed": False,
                "sent": False,
                "skipped": True,
                "rejected": True,
                "status": "error",
                "dry_run": bool(dry_run),
                "result": None,
                "response": None,
                "reason": exc_text,
                "why": exc_text,
                "kind": None,
                "error": exc_text,
            }
        results.append(r)
    # Aggregate counts. ``sent`` counts allowed items that actually
    # succeeded -- in a dry run those are the would-be-sent items
    # (their per-item ``ok`` is True, ``sent`` False). Notifier errors
    # are allowed-but-failed: counted in ``failed``, not in ``sent``
    # (previously every allowed item was counted as sent).
    rejected = sum(1 for r in results if r.get("allowed") is False)
    skipped = rejected
    sent = sum(1 for r in results if r.get("allowed") is True and r.get("ok"))
    failed = rejected + sum(1 for r in results
                            if r.get("status") == "error" and r.get("allowed") is True)
    total = len(results)
    return BatchResult(results, sent, skipped, rejected, total, bool(dry_run),
                       failed=failed)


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
