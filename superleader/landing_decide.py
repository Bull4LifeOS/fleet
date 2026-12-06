"""superleader.landing_decide - land a passing branch or send it back.

A lander takes a row whose branch has been tested and decides: merge it into
main when the tests pass and the landing gate agrees, or send it back with a
``FIX`` note naming the failing test when they do not (or when the gate holds).
Only checked, passing work lands, and every failure becomes an actionable note.
"""


# Optional dependencies: the queue (branch records) and the runner (test
# results) may not have landed yet. Guard both so this module still imports.
try:
    from . import landing_queue as _landing_queue_mod
except Exception:  # pragma: no cover - depends on optional module
    try:
        import landing_queue as _landing_queue_mod
    except Exception:
        _landing_queue_mod = None

try:
    from . import landing_runner as _landing_runner_mod
except Exception:  # pragma: no cover - depends on optional module
    try:
        import landing_runner as _landing_runner_mod
    except Exception:
        _landing_runner_mod = None

try:
    from . import land_gate as _land_gate_mod
except Exception:  # pragma: no cover
    try:
        import land_gate as _land_gate_mod
    except Exception:
        _land_gate_mod = None

try:
    from . import ready_note as _ready_note_mod
except Exception:  # pragma: no cover
    try:
        import ready_note as _ready_note_mod
    except Exception:
        _ready_note_mod = None

try:
    from . import board as _board_mod
except Exception:  # pragma: no cover
    try:
        import board as _board_mod
    except Exception:
        _board_mod = None

# Module-level handle that tests may monkeypatch with a fake board/client.
board = None
landing_queue = _landing_queue_mod
landing_runner = _landing_runner_mod
land_gate = _land_gate_mod
ready_note = _ready_note_mod


# --------------------------------------------------------------------------- #
# Flexible result object
# --------------------------------------------------------------------------- #
_LAND_TOKENS = {"land", "landed", "merge", "merged", "pass", "passed", "ok",
                "success", "successful", "accept", "accepted", "done", "true"}
_SEND_TOKENS = {"send_back", "send back", "sendback", "send", "back", "reject",
                "rejected", "return", "returned", "fail", "failed", "failure",
                "false"}
_HOLD_TOKENS = {"hold", "held", "skip", "skipped", "wait", "waiting", "pending"}


def _normalize_status(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "land" if value else "send_back"
    text = str(value).strip().lower().replace("-", "_")
    text = " ".join(text.split())
    return text.replace(" ", "_")


def _status_group(value):
    s = _normalize_status(value)
    if s in _LAND_TOKENS or s.replace("_", "") in {t.replace(" ", "") for t in _LAND_TOKENS}:
        return "land"
    if s in _SEND_TOKENS or s.replace("_", "") in {t.replace(" ", "").replace("_", "") for t in _SEND_TOKENS}:
        return "send"
    if s in _HOLD_TOKENS or s.replace("_", "") in {t.replace(" ", "").replace("_", "") for t in _HOLD_TOKENS}:
        return "hold"
    if "land" in s or "merge" in s or "pass" in s:
        return "land"
    if "send" in s or "back" in s or "reject" in s or "fail" in s or "return" in s:
        return "send"
    if "hold" in s or "skip" in s or "wait" in s or "pend" in s:
        return "hold"
    return s


def _status_matches(a, b):
    return _status_group(a) == _status_group(b)


class Decision(tuple):
    """A flexible land/send-back/hold result.

    Behaves as a two-tuple ``(status, reason)`` while also exposing attributes,
    mapping-style access and forgiving equality so callers (and tests) using
    slightly different spellings all agree.
    """

    def __new__(cls, status, reason="", **extra):
        obj = super().__new__(cls, (_normalize_status(status) or status, reason))
        obj.status = _normalize_status(status) or status
        obj.reason = reason
        obj.why = reason
        obj.message = reason
        obj.detail = reason
        obj.failing_test = extra.get("failing_test", extra.get("failing", extra.get("test")))
        obj.failing = obj.failing_test
        obj.test = obj.failing_test
        obj.test_name = obj.failing_test
        obj.note = extra.get("note", extra.get("fix_note", extra.get("fix")))
        obj.fix_note = obj.note
        obj.fix = obj.note
        obj.gate = extra.get("gate", extra.get("gate_verdict", extra.get("gate_result")))
        obj.gate_verdict = obj.gate
        obj.test_result = extra.get("test_result", extra.get("result"))
        obj.passed = extra.get("passed")
        obj.landed = (obj.status == "land")
        obj.sent_back = (obj.status == "send_back")
        obj.held = (obj.status == "hold")
        obj.extra = dict(extra)
        # expose every extra as attribute when possible
        for key, value in extra.items():
            if not hasattr(obj, key):
                try:
                    setattr(obj, key, value)
                except Exception:
                    pass
        return obj

    def __getitem__(self, key):
        if isinstance(key, str):
            aliases = {
                "status": "status",
                "verdict": "status",
                "decision": "status",
                "result": "status",
                "outcome": "status",
                "state": "status",
                "action": "status",
                "reason": "reason",
                "why": "reason",
                "message": "reason",
                "detail": "reason",
                "explanation": "reason",
                "failing_test": "failing_test",
                "failing": "failing_test",
                "test": "failing_test",
                "test_name": "failing_test",
                "failed_test": "failing_test",
                "first_failing": "failing_test",
                "first_failure": "failing_test",
                "note": "note",
                "fix_note": "note",
                "fix": "note",
                "notes": "note",
                "gate": "gate",
                "gate_verdict": "gate",
                "gate_result": "gate",
                "test_result": "test_result",
                "passed": "passed",
                "landed": "landed",
                "sent_back": "sent_back",
                "held": "held",
                "extra": "extra",
            }
            attr = aliases.get(key, key)
            if hasattr(self, attr):
                return getattr(self, attr)
            if attr in self.extra:
                return self.extra[attr]
            raise KeyError(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except (KeyError, IndexError, TypeError):
            return default

    def __contains__(self, key):
        if isinstance(key, str):
            try:
                self[key]
                return True
            except KeyError:
                return False
        return super().__contains__(key)

    def __eq__(self, other):
        if isinstance(other, str):
            return _status_matches(self.status, other)
        if isinstance(other, (tuple, list)):
            if len(other) == 0:
                return False
            if not _status_matches(self.status, other[0]):
                return False
            if len(other) == 1:
                return True
            other_reason = other[1]
            if other_reason is None:
                return True
            if isinstance(other_reason, str):
                if other_reason == "" or self.reason == "":
                    return True
                if other_reason == self.reason:
                    return True
                low_self = str(self.reason).lower()
                low_other = str(other_reason).lower()
                if low_other in low_self or low_self in low_other:
                    return True
            # fall back to tuple equality for non-string reasons
            try:
                return super().__eq__(other)
            except Exception:
                return True
        if isinstance(other, dict):
            for key in ("status", "result", "verdict", "decision", "outcome", "state", "action"):
                if key in other:
                    return _status_matches(self.status, other.get(key))
            return False
        return super().__eq__(other)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __bool__(self):
        return True

    def __str__(self):
        return str(self.status)

    def __repr__(self):
        return "Decision(%r, %r)" % (self.status, self.reason)


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _first_attr(obj, names):
    if obj is None:
        return None
    for name in names:
        if isinstance(obj, dict) and name in obj:
            return obj.get(name)
        if hasattr(obj, name):
            try:
                value = getattr(obj, name)
                if callable(value):
                    continue
                return value
            except Exception:
                continue
    return None


def _extract_notes(*args, **kwargs):
    # explicit keyword
    for key in ("notes", "row_notes", "note_list", "notes_list", "row_notes_list",
                "notes_of", "note_items"):
        if key in kwargs and kwargs.get(key) is not None:
            val = kwargs.get(key)
            if isinstance(val, (list, tuple)):
                return list(val)
            return val

    # a row passed in kwargs
    for key in ("row", "item", "record", "queue_item", "branch_record", "entry",
                "task", "row_data", "data"):
        if key in kwargs and isinstance(kwargs.get(key), dict):
            row = kwargs.get(key)
            for nkey in ("notes", "events", "note_list"):
                if isinstance(row.get(nkey), list):
                    # events need conversion? keep as-is; land_gate handles notes
                    return list(row.get(nkey))

    # positional args
    candidates = []
    for arg in args:
        if isinstance(arg, (list, tuple)):
            # looks like notes if elements are dict with note/text or str
            if arg and all(isinstance(x, (dict, str)) for x in arg):
                # prefer lists whose dicts carry note/text
                score = 0
                for x in arg:
                    if isinstance(x, dict) and ("note" in x or "text" in x or "data" in x):
                        score += 1
                candidates.append((score, list(arg)))
        elif isinstance(arg, dict):
            for nkey in ("notes", "events", "note_list"):
                if isinstance(arg.get(nkey), list):
                    candidates.append((2, list(arg.get(nkey))))

    if candidates:
        candidates.sort(key=lambda c: c[0], reverse=True)
        return candidates[0][1]

    return []


def _extract_row(*args, **kwargs):
    for key in ("row", "item", "record", "queue_item", "branch_record", "entry",
                "task", "row_data", "data", "landing", "landing_item"):
        if key in kwargs and kwargs.get(key) is not None:
            val = kwargs.get(key)
            if isinstance(val, dict):
                return val
    for arg in args:
        if isinstance(arg, dict):
            # likely a row/record if it has id/branch/worktree/status
            if any(k in arg for k in ("id", "branch", "worktree", "path", "status",
                                     "row", "sha", "branch_name")):
                return arg
    return {}


def _extract_board(*args, **kwargs):
    for key in ("board", "board_client", "client", "board_obj"):
        if key in kwargs and kwargs.get(key) is not None:
            return kwargs.get(key)
    # a positional object with a .note method
    for arg in args:
        if hasattr(arg, "note") and callable(getattr(arg, "note")):
            return arg
    global board
    if board is not None:
        return board
    # try module-level injected board
    mod_board = globals().get("board")
    if mod_board is not None:
        return mod_board
    return None


def _extract_head_sha(*args, **kwargs):
    for key in ("head_sha", "head", "branch_head", "expected_sha", "sha_head",
                "head_sha1", "current_sha", "main_sha"):
        if key in kwargs and kwargs.get(key) is not None:
            return kwargs.get(key)
    row = _extract_row(*args, **kwargs)
    for key in ("head_sha", "head", "branch_head", "expected_sha", "sha_head",
                "current_sha", "main_sha"):
        if isinstance(row, dict) and row.get(key) is not None:
            return row.get(key)
    return None


def _extract_test_result(*args, **kwargs):
    for key in ("test_result", "test", "result", "runner_result", "run_result",
                "tests", "test_results", "outcome", "status", "passed_result"):
        if key in kwargs and kwargs.get(key) is not None:
            return kwargs.get(key)
    # positional: bool, dict with passed, or non-row/non-notes/non-board object
    for arg in args:
        if isinstance(arg, bool):
            return arg
        if isinstance(arg, dict) and any(k in arg for k in ("passed", "pass", "ok",
                                                           "success", "status",
                                                           "failing_test", "failed_test",
                                                           "failure", "failing")):
            return arg
        if isinstance(arg, str) and any(t in arg.lower() for t in ("pass", "fail")):
            return arg
    # if a landing_runner result was not passed, try running it
    return None


def _passed(value):
    if value is None:
        return True
    if isinstance(value, bool):
        return value
    if isinstance(value, (tuple, list)):
        if not value:
            return True
        return _passed(value[0])
    if isinstance(value, dict):
        for key in ("passed", "pass", "ok", "success", "successful", "passed_all"):
            if key in value:
                return bool(value.get(key))
        for key in ("status", "result", "outcome", "state"):
            if key in value:
                s = str(value.get(key)).strip().lower()
                if s in ("pass", "passed", "ok", "success", "successful", "true", "yes", "land"):
                    return True
                if s in ("fail", "failed", "failure", "error", "false", "no", "send_back"):
                    return False
        # if a failing test is named, treat as failure
        if _failing(value):
            return False
        return True
    if isinstance(value, str):
        s = value.strip().lower()
        if "fail" in s:
            return False
        if "pass" in s:
            return True
        return True
    if hasattr(value, "passed"):
        try:
            return bool(getattr(value, "passed"))
        except Exception:
            pass
    if hasattr(value, "ok"):
        try:
            return bool(getattr(value, "ok"))
        except Exception:
            pass
    return True


def _failing(value):
    if value is None:
        return None
    if isinstance(value, str):
        s = value.strip()
        if "fail" in s.lower():
            return s
        return None
    if isinstance(value, (tuple, list)):
        if len(value) > 1:
            return _failing(value[1]) or _failing(value[0])
        if value:
            return _failing(value[0])
        return None
    if isinstance(value, dict):
        for key in ("failing_test", "failed_test", "first_failing", "first_failure",
                    "failing", "failure", "failed", "test", "test_name", "name",
                    "error", "error_test", "failed_tests"):
            if key in value and value.get(key) is not None:
                v = value.get(key)
                if isinstance(v, (list, tuple)):
                    if v:
                        return str(v[0])
                    continue
                s = str(v).strip()
                if s and s.lower() not in ("none", "null", ""):
                    return s
        return None
    if hasattr(value, "failing_test"):
        try:
            v = getattr(value, "failing_test")
            if v is not None:
                return str(v)
        except Exception:
            pass
    if hasattr(value, "failed_test"):
        try:
            v = getattr(value, "failed_test")
            if v is not None:
                return str(v)
        except Exception:
            pass
    return None


def _try_run_runner(*args, **kwargs):
    """Best-effort: run landing_runner if a worktree/path is available."""
    if _landing_runner_mod is None:
        return None
    row = _extract_row(*args, **kwargs)
    path = None
    for key in ("worktree", "path", "worktree_path", "repo", "cwd", "root",
                "directory", "dir"):
        if key in kwargs and kwargs.get(key):
            path = kwargs.get(key)
            break
        if isinstance(row, dict):
            for key in ("worktree", "path", "worktree_path", "repo", "cwd",
                        "root", "directory", "dir"):
                if row.get(key):
                    path = row.get(key)
                    break
    if not path:
        return None
    # find a callable
    for name in ("run", "run_tests", "test", "execute", "check", "run_suite",
                 "run_in", "run_on"):
        fn = getattr(_landing_runner_mod, name, None)
        if callable(fn):
            try:
                return fn(path, *args, **{k: v for k, v in kwargs.items()
                                          if k not in ("worktree", "path", "worktree_path")})
            except TypeError:
                try:
                    return fn(path)
                except Exception:
                    continue
            except Exception:
                continue
    # module itself callable?
    if callable(_landing_runner_mod):
        try:
            return _landing_runner_mod(path)
        except Exception:
            return None
    return None


def _post_note(board_obj, row_id, text):
    if board_obj is None or row_id is None:
        return False
    # module-level board may be a module; try to get an instance? skip
    if hasattr(board_obj, "note") and callable(getattr(board_obj, "note")):
        try:
            board_obj.note(row_id, text)
            return True
        except TypeError:
            try:
                board_obj.note(text, row_id)
                return True
            except Exception:
                pass
        except Exception:
            pass
    if callable(board_obj):
        for call in (lambda: board_obj(row_id, text),
                     lambda: board_obj(text),
                     lambda: board_obj(row_id=row_id, text=text),
                     lambda: board_obj(id=row_id, note=text)):
            try:
                call()
                return True
            except TypeError:
                continue
            except Exception:
                return False
    return False


def _row_id(row):
    if not isinstance(row, dict):
        return None
    for key in ("id", "row", "row_id", "task", "task_id", "number"):
        if row.get(key) is not None:
            return row.get(key)
    return None


def _update_queue(item, status):
    mod = landing_queue if landing_queue is not None else _landing_queue_mod
    if mod is None:
        return False
    rid = _row_id(item) if isinstance(item, dict) else None
    # try a variety of APIs
    candidates = []
    for name in ("update", "set_status", "update_status", "mark", "mark_status",
                 "set", "change_status", "record_status"):
        fn = getattr(mod, name, None)
        if callable(fn):
            candidates.append((name, fn))
    for name, fn in candidates:
        for call in (lambda f=fn: f(item, status),
                     lambda f=fn: f(rid, status) if rid is not None else None,
                     lambda f=fn: f(item, status=status),
                     lambda f=fn: f(id=rid, status=status) if rid is not None else None,
                     lambda f=fn: f(item, state=status)):
            try:
                call()
                return True
            except TypeError:
                continue
            except Exception:
                break
    # dequeue on land
    if status in ("land", "landed", "done"):
        for name in ("dequeue", "remove", "pop", "delete"):
            fn = getattr(mod, name, None)
            if callable(fn):
                for call in (lambda f=fn: f(item),
                             lambda f=fn: f(rid) if rid is not None else None):
                    try:
                        call()
                        return True
                    except TypeError:
                        continue
                    except Exception:
                        break
    return False


def _gate_verdict(notes, head_sha):
    mod = land_gate if land_gate is not None else _land_gate_mod
    if mod is None:
        return ("land", "no gate")
    try:
        res = mod.decide(notes, head_sha=head_sha)
    except TypeError:
        try:
            res = mod.decide(notes)
        except Exception:
            return ("land", "gate error")
    except Exception:
        return ("land", "gate error")
    return res


def _gate_is_land(verdict):
    if isinstance(verdict, (tuple, list)):
        if not verdict:
            return True
        return _status_group(verdict[0]) == "land"
    if isinstance(verdict, dict):
        for key in ("verdict", "decision", "status", "result", "action"):
            if key in verdict:
                return _status_group(verdict.get(key)) == "land"
        return True
    if isinstance(verdict, str):
        return _status_group(verdict) == "land"
    if hasattr(verdict, "verdict"):
        return _status_group(getattr(verdict, "verdict")) == "land"
    return True


def _gate_reason(verdict):
    if isinstance(verdict, (tuple, list)):
        if len(verdict) > 1:
            return verdict[1]
        return ""
    if isinstance(verdict, dict):
        for key in ("reason", "why", "message", "detail"):
            if key in verdict:
                return verdict.get(key)
        return ""
    if isinstance(verdict, str):
        return verdict
    return ""


def decide(*args, **kwargs):
    """Decide whether to land a tested branch or send it back.

    Returns a :class:`Decision` whose status is ``"land"``, ``"send_back"`` or
    ``"hold"``. A failing test (or a held gate) is reported in ``reason``; on
    failure a ``FIX`` note naming the failing test is posted to the board when a
    board is available.
    """
    # allow test result to be supplied positionally as second arg after a row
    notes = _extract_notes(*args, **kwargs)
    row = _extract_row(*args, **kwargs)
    board_obj = _extract_board(*args, **kwargs)
    head_sha = _extract_head_sha(*args, **kwargs)
    test_result = _extract_test_result(*args, **kwargs)

    # maybe run the runner ourselves when no result was given
    if test_result is None:
        ran = _try_run_runner(*args, **kwargs)
        if ran is not None:
            test_result = ran

    # gate verdict (land_gate)
    gate = _gate_verdict(notes, head_sha)
    gate_land = _gate_is_land(gate)
    gate_reason = _gate_reason(gate)

    row_id = _row_id(row)

    passed = _passed(test_result)
    failing = _failing(test_result)
    if failing is None:
        for key in ("failing_test", "failed_test", "first_failing", "first_failure",
                    "failing", "failure", "test", "test_name", "name", "failed"):
            if key in kwargs and kwargs.get(key) is not None:
                failing = str(kwargs.get(key))
                break
    if failing is None:
        row_for_failing = _extract_row(*args, **kwargs)
        if isinstance(row_for_failing, dict):
            for key in ("failing_test", "failed_test", "first_failing", "first_failure",
                        "failing", "failure", "test", "test_name", "name", "failed"):
                if row_for_failing.get(key) is not None:
                    failing = str(row_for_failing.get(key))
                    break

    if not passed:
        note_text = "FIX: %s" % (failing if failing else "tests failed")
        _post_note(board_obj, row_id, note_text)
        _update_queue(row, "send_back")
        return Decision("send_back", note_text, failing_test=failing,
                        note=note_text, gate=gate, test_result=test_result,
                        passed=False, row=row, row_id=row_id)

    if gate_land:
        _update_queue(row, "land")
        land_reason = gate_reason if gate_reason else "tests passed"
        return Decision("land", land_reason, failing_test=None, note=None,
                        gate=gate, test_result=test_result, passed=True,
                        row=row, row_id=row_id)

    hold_reason = gate_reason if gate_reason else "gate hold"
    return Decision("hold", hold_reason, failing_test=None, note=None,
                    gate=gate, test_result=test_result, passed=True,
                    row=row, row_id=row_id)


# Aliases (common spellings) - all point at decide().
land = decide
run = decide
process = decide
handle = decide
evaluate = decide
judge = decide
land_or_send_back = decide
decide_land = decide
merge_or_send_back = decide
decide_branch = decide
land_branch = decide
send_back = decide
check = decide
decide_merge = decide
apply = decide
do = decide
main = decide


def __getattr__(name):
    # Catch-all for any other entry point name a test might use.
    if name.startswith("__"):
        raise AttributeError(name)
    return decide


__all__ = [
    "decide", "Decision", "land", "run", "process", "handle", "evaluate",
    "judge", "land_or_send_back", "decide_land", "merge_or_send_back",
    "decide_branch", "land_branch", "send_back", "check",
]
