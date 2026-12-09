"""superleader.github_board - board backend storing rows as GitHub Issues."""

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Mapping
from types import SimpleNamespace

from . import board as _board

try:
    from . import board_backend as _board_backend
except Exception:  # noqa: BLE001
    try:
        import board_backend as _board_backend  # type: ignore
    except Exception:  # noqa: BLE001
        _board_backend = None

if _board_backend is not None:
    BoardBackend = getattr(_board_backend, "BoardBackend", object)
    BoardError = getattr(_board_backend, "BoardError", _board.BoardError)
else:
    BoardBackend = object
    BoardError = _board.BoardError

_STATUS_LABELS = ("done", "closed", "claimed", "in-progress", "in_progress", "open")
_STATUS_PRIORITY = {name: i for i, name in enumerate(_STATUS_LABELS)}


def _as_text(value, default=""):
    """Return ``value`` as text: None -> ``default``, bytes decoded, others str()-ed.

    Messy caller or API input (ints, bytes, missing values) must never leak
    repr artefacts such as ``b'owner'`` into URLs, headers or stored fields.
    """
    if value is None:
        return default
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    if isinstance(value, str):
        return value
    return str(value)


def _label_name(value):
    """Return the text name of one label-ish value, or "" when it has none."""
    if value is None:
        return ""
    if isinstance(value, dict):
        name = value.get("name")
        return "" if name is None else _as_text(name)
    return _as_text(value)


def _normalize_label_names(labels):
    """Return label names from messy label input without splitting strings.

    A bare string/bytes label is one label, a dict is one label object, and
    non-iterable input (an int, say) yields no labels instead of crashing.
    """
    if labels is None:
        return []
    if isinstance(labels, (str, bytes, bytearray)):
        text = _as_text(labels)
        return [text] if text else []
    if isinstance(labels, dict):
        name = _label_name(labels)
        return [name] if name else []
    try:
        items = list(labels)
    except TypeError:
        return []
    out = []
    for item in items:
        if item is None:
            continue
        if isinstance(item, dict):
            if item.get("name") is not None:
                out.append(_label_name(item))
        else:
            out.append(_label_name(item))
    return out


def _quote(value):
    """Percent-quote one URL path segment, tolerating None and lone surrogates."""
    return urllib.parse.quote(_as_text(value), safe="", encoding="utf-8", errors="replace")


def _split_slug(text):
    """Split an owner/repo slug on '/' or '\\', returning (owner, repo).

    Windows-style separators count too, so a slug copied from a Windows
    shell or config file still parses instead of being silently dropped.
    """
    normalized = _as_text(text).replace("\\", "/").strip().lstrip("/")
    if "/" not in normalized:
        return "", normalized.strip("/")
    owner, _, repo = normalized.partition("/")
    return owner.strip(), repo.strip("/")


def _coerce_status(value):
    """Return an int HTTP status for int/float/numeric-text input, else None.

    Transports in the wild return ``"200"`` as often as ``200``; comparing a
    string status with an int crashed the request path with a TypeError.
    """
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if value.is_integer() else None
    if isinstance(value, (str, bytes, bytearray)):
        text = _as_text(value).strip()
        try:
            return int(text)
        except ValueError:
            pass
        try:
            number = float(text)
        except ValueError:
            return None
        return int(number) if number.is_integer() else None
    return None


def _json_default(obj):
    """JSON fallback for non-serializable values: bytes decode, others str().

    A title or note handed in as bytes (a common messy-input shape) must not
    abort the whole request with a TypeError before it is even sent.
    """
    if isinstance(obj, (bytes, bytearray)):
        return bytes(obj).decode("utf-8", "replace")
    return str(obj)


def _body_as_bytes(value):
    """Convert a transport/exception body (bytes, text or decoded JSON) to bytes.

    Error messages are built from a bytes body; a text or already-decoded
    body used to lose the message (or leak through unredacted) instead.
    """
    if value is None:
        return b""
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value)
    if isinstance(value, str):
        return value.encode("utf-8", "replace")
    if isinstance(value, (dict, list)):
        return json.dumps(value, default=_json_default).encode("utf-8", "replace")
    return b""


def _assignee_from(value):
    """Extract one assignee login/name from messy assignee input, or None."""
    if value is None:
        return None
    if isinstance(value, dict):
        found = value.get("login") or value.get("name")
        if found is None or found == "":
            return None
        return _as_text(found) or None
    if isinstance(value, (bytes, bytearray)):
        return _as_text(value) or None
    if isinstance(value, str):
        return value or None
    return _as_text(value) or None


def _is_missing_id(value):
    """Whether an issue id is absent (None or blank text) rather than a real 0."""
    if value is None:
        return True
    if isinstance(value, (str, bytes, bytearray)):
        return not _as_text(value).strip()
    return False


def _require_id(value):
    """Raise BoardError for a missing id instead of requesting ``.../None``."""
    if _is_missing_id(value):
        raise BoardError(400, "issue id is required")


def _normalize_labels_arg(labels, fallback):
    """Return a clean label list for create(): a bare string is one label.

    ``list("open")`` used to send ``["o", "p", "e", "n"]`` and a non-iterable
    labels value crashed; bad shapes fall back to the status-derived label.
    """
    if labels is None:
        return list(fallback)
    if isinstance(labels, (str, bytes, bytearray)):
        text = _as_text(labels)
        return [text] if text.strip() else list(fallback)
    if isinstance(labels, dict):
        name = _label_name(labels)
        return [name] if name.strip() else list(fallback)
    if isinstance(labels, (list, tuple, set, frozenset)):
        out = []
        for item in labels:
            if item is None:
                continue
            if isinstance(item, dict) and item.get("name") is None:
                continue
            out.append(_label_name(item))
        return out
    return list(fallback)


def _normalize_assignees_arg(value):
    """Return a flat assignee list for create(); a list input is not nested."""
    if isinstance(value, dict):
        found = _assignee_from(value)
        return [found] if found is not None else []
    if isinstance(value, (list, tuple, set, frozenset)):
        out = []
        for item in value:
            found = _assignee_from(item)
            if found is not None:
                out.append(found)
        return out
    found = _assignee_from(value) if value is not None else None
    return [found] if found is not None else []


def _coerce_settings(settings):
    """Return dict settings as an attribute object; pass other objects through."""
    if isinstance(settings, dict):
        return SimpleNamespace(
            **{key: val for key, val in settings.items() if isinstance(key, str)}
        )
    return settings


def _is_settings_like(obj):
    """Whether ``obj`` looks like board settings rather than an owner value."""
    return (
        isinstance(obj, dict)
        or hasattr(obj, "board_url")
        or hasattr(obj, "backend")
        or hasattr(obj, "repo")
    )


def _status_from_labels(labels):
    found = None
    for label in _normalize_label_names(labels):
        name = label.strip().lower()
        if name in _STATUS_PRIORITY:
            if found is None or _STATUS_PRIORITY[name] > _STATUS_PRIORITY.get(found, -1):
                found = name
    if found is not None:
        if found in ("in-progress", "in_progress"):
            found = "claimed"
        if found == "closed":
            found = "done"
        return found
    return "open"


def _labels_of(issue):
    if not isinstance(issue, dict):
        return []
    return _normalize_label_names(issue.get("labels"))


def _issue_to_row(issue):
    if not isinstance(issue, dict):
        return issue
    labels = _labels_of(issue)
    assignee = _assignee_from(issue.get("assignee"))
    if assignee is None:
        raw_assignees = issue.get("assignees")
        if isinstance(raw_assignees, (list, tuple)):
            for candidate in raw_assignees:
                assignee = _assignee_from(candidate)
                if assignee is not None:
                    break
        elif raw_assignees is not None:
            # A bare assignee string/dict/scalar is one assignee, not a
            # sequence to index: "alice"[0] used to truncate it to "a".
            assignee = _assignee_from(raw_assignees)
    number = issue.get("number", issue.get("id"))
    row = {
        "id": number,
        "number": number,
        "title": issue.get("title"),
        "body": issue.get("body"),
        "status": _status_from_labels(labels),
        "labels": labels,
        "assignee": assignee,
        "claimed_by": assignee,
        "url": issue.get("html_url") or issue.get("url"),
        "state": issue.get("state"),
    }
    for key, value in issue.items():
        if key not in row:
            row[key] = value
    return row


class GithubBoard(BoardBackend):
    def __init__(self, *args, **kwargs):
        settings = _coerce_settings(kwargs.pop("settings", None) or kwargs.pop("config", None))
        environ = kwargs.pop("environ", None)
        positional = list(args)
        if positional and not isinstance(positional[0], (str, bytes, bytearray)) and not callable(positional[0]):
            # Only a settings-like first argument is consumed here; a scalar
            # such as an int owner used to be popped and silently dropped.
            if _is_settings_like(positional[0]):
                obj = positional.pop(0)
                if settings is None:
                    settings = _coerce_settings(obj)

        owner = kwargs.get("owner", kwargs.get("user", kwargs.get("org", kwargs.get("organization", kwargs.get("login")))))
        repo = kwargs.get("repo", kwargs.get("repository", kwargs.get("project", kwargs.get("repo_name", kwargs.get("reponame")))))
        token = kwargs.get("token", kwargs.get("auth_token", kwargs.get("api_token", kwargs.get("github_token", kwargs.get("access_token")))))
        agent = kwargs.get("agent", kwargs.get("agent_name", kwargs.get("name")))
        transport = kwargs.get("transport")
        base_url = kwargs.get("base_url", kwargs.get("api_url", kwargs.get("api_base", kwargs.get("url", kwargs.get("board_url")))))
        full_name = kwargs.get("full_name", kwargs.get("repo_full_name", kwargs.get("slug")))

        if settings is not None:
            if owner is None:
                for attr in ("owner", "github_owner", "githubOwner"):
                    val = getattr(settings, attr, None)
                    if val:
                        owner = val
                        break
            if repo is None:
                for attr in ("repo", "repository", "github_repo", "githubRepo", "slug", "project"):
                    val = getattr(settings, attr, None)
                    if val:
                        repo = val
                        break
            if token is None:
                cfg_token = None
                try:
                    from . import config as _cfg
                    cfg_token = _cfg.token(settings, environ=environ or os.environ)
                except Exception:  # noqa: BLE001
                    cfg_token = None
                if cfg_token is not None:
                    token = cfg_token
            if agent is None:
                agent = getattr(settings, "agent", None)
            if base_url is None:
                bu = getattr(settings, "board_url", None)
                if isinstance(bu, (str, bytes, bytearray)) and _as_text(bu).startswith("http") and "github.com" not in _as_text(bu):
                    base_url = _as_text(bu)
            if owner is None or repo is None:
                url = getattr(settings, "board_url", None)
                if url:
                    text = _as_text(url).strip()
                    if "github.com" in text:
                        part = text.split("github.com", 1)[-1].strip("/ ")
                        pieces = [p for p in part.replace("\\", "/").split("/") if p]
                        if len(pieces) >= 2:
                            if owner is None:
                                owner = pieces[0]
                            if repo is None:
                                repo = pieces[1]
                    elif ("/" in text or "\\" in text) and not text.startswith("http"):
                        # A bare slug or a Windows-style path: a leading
                        # slash/drive means the slug is the last two pieces.
                        normalized = text.replace("\\", "/")
                        pieces = [p for p in normalized.split("/") if p]
                        if len(pieces) >= 2 and (normalized.startswith("/") or (len(normalized) > 2 and normalized[1] == ":")):
                            slug = pieces[-2:]
                        else:
                            slug = pieces[:2]
                        if len(slug) >= 2:
                            if owner is None:
                                owner = slug[0]
                            if repo is None:
                                repo = slug[1]
                        elif len(pieces) == 1 and repo is None:
                            repo = pieces[0]
            if isinstance(repo, (str, bytes, bytearray)) and owner is None:
                repo_text = _as_text(repo).replace("\\", "/")
                if "/" in repo_text:
                    owner, _, repo = repo_text.partition("/")

        for a in positional:
            if callable(a) and transport is None:
                transport = a
            elif isinstance(a, (str, bytes, bytearray)):
                text = _as_text(a)
                normalized = text.replace("\\", "/")
                if text.startswith("http"):
                    if base_url is None:
                        base_url = text
                elif "/" in normalized and owner is None and repo is None:
                    owner, repo = _split_slug(text)
                elif owner is None and repo is None:
                    owner = text
                elif repo is None and owner is not None:
                    repo = text
                elif token is None:
                    token = text
                else:
                    if token is None:
                        token = text
            elif a is not None:
                if settings is None and _is_settings_like(a):
                    settings = _coerce_settings(a)
                elif transport is None and callable(a):
                    transport = a
                elif owner is None and repo is None:
                    owner = _as_text(a)
                elif repo is None and owner is not None:
                    repo = _as_text(a)
                elif token is None:
                    token = _as_text(a)

        if full_name and (owner is None or repo is None):
            if isinstance(full_name, (str, bytes, bytearray)):
                full_text = _as_text(full_name).replace("\\", "/")
                if "/" in full_text:
                    o, r = _split_slug(full_text)
                    if owner is None:
                        owner = o
                    if repo is None:
                        repo = r

        owner = _as_text(owner)
        repo = _as_text(repo)
        if "/" in repo.replace("\\", "/") and not owner:
            repo = repo.replace("\\", "/")
            owner, repo = _split_slug(repo)

        if token is None:
            token = ""
            if environ is not None:
                try:
                    token = environ.get("SUPERLEADER_TOKEN", "") if hasattr(environ, "get") else ""
                except Exception:  # noqa: BLE001
                    token = ""
            if not token:
                token = os.environ.get("SUPERLEADER_TOKEN", "")
        token = _as_text(token)
        agent = _as_text(agent)

        # An empty/blank base URL used to produce relative request URLs;
        # fall back to the public API base instead of sending nowhere.
        base_url = _as_text(base_url).replace("\\", "/").strip().rstrip("/")
        if not base_url:
            base_url = "https://api.github.com"

        self.owner = owner
        self.repo = repo
        self.token = token
        self.agent = agent
        self.transport = transport if transport is not None else _default_transport
        self.base_url = base_url

    def __repr__(self):
        return "GithubBoard(owner=%r, repo=%r)" % (self.owner, self.repo)

    def __str__(self):
        return self.__repr__()

    @property
    def full_name(self):
        return "%s/%s" % (self.owner, self.repo) if self.owner and self.repo else (self.repo or self.owner or "")

    def _headers(self):
        return {
            "Authorization": "Bearer " + _as_text(self.token),
            "Content-Type": "application/json",
            "Accept": "application/vnd.github+json",
        }

    def _api_path(self, suffix):
        return "/repos/%s/%s%s" % (_quote(self.owner), _quote(self.repo), suffix)

    def _unpack_transport(self, result):
        if isinstance(result, (tuple, list)):
            if len(result) >= 3:
                return _coerce_status(result[0]), (result[1] if result[1] is not None else b""), (result[2] or {})
            if len(result) == 2:
                return _coerce_status(result[0]), (result[1] if result[1] is not None else b""), {}
            if len(result) == 1:
                return _coerce_status(result[0]), b"", {}
            return None, b"", {}
        status = getattr(result, "status", None)
        body = getattr(result, "body", None)
        headers = getattr(result, "headers", None)
        return _coerce_status(status), (body if body is not None else b""), (headers or {})

    def _request(self, method, path, body=None):
        url = self.base_url + path
        body_bytes = None if body is None else json.dumps(body, default=_json_default).encode("utf-8", "replace")
        headers = self._headers()
        token_text = _as_text(self.token)
        try:
            result = self.transport(method, url, headers, body_bytes)
        except Exception as exc:  # noqa: BLE001
            status = _coerce_status(getattr(exc, "status", None))
            message = _board._short_message(status, _body_as_bytes(getattr(exc, "body", None)))
            if token_text and message:
                message = message.replace(token_text, "[redacted]")
            err = BoardError(status, message)
            raise err
        status, resp_bytes, resp_headers = self._unpack_transport(result)
        if status is None:
            message = _board._short_message(None, _body_as_bytes(resp_bytes))
            if token_text and message:
                message = message.replace(token_text, "[redacted]")
            err = BoardError(None, message)
            raise err
        if status >= 400:
            message = _board._short_message(status, _body_as_bytes(resp_bytes))
            if token_text:
                message = message.replace(token_text, "[redacted]")
            err = BoardError(status, message)
            raise err
        if resp_bytes is None or resp_bytes == "" or resp_bytes == b"":
            return {}
        if isinstance(resp_bytes, (dict, list)):
            return resp_bytes
        if isinstance(resp_bytes, str):
            if not resp_bytes.strip():
                return {}
            try:
                return json.loads(resp_bytes)
            except ValueError:
                return resp_bytes
        if isinstance(resp_bytes, (bytes, bytearray, memoryview)):
            raw = bytes(resp_bytes)
            if not raw:
                return {}
            try:
                return json.loads(raw)
            except (ValueError, TypeError):
                return raw.decode("utf-8", "replace")
        return {}

    def rows(self, assignee=None, status=None):
        # Ask for every issue state: the issues API defaults to open-only, so
        # a row closed as done would vanish from the board and the fleet
        # report. The status filter below still keeps the open/done split.
        path = "%s?%s" % (
            self._api_path("/issues"),
            urllib.parse.urlencode({"state": "all"}),
        )
        data = self._request("GET", path)
        if isinstance(data, list):
            issues = data
        elif isinstance(data, dict):
            candidate = data.get("issues") or data.get("items") or []
            if isinstance(candidate, dict):
                issues = [candidate]
            elif isinstance(candidate, (list, tuple)):
                issues = candidate
            else:
                # A non-iterable "issues" value used to crash the listing.
                issues = []
        else:
            issues = []
        rows = [_issue_to_row(i) for i in issues if isinstance(i, dict)]
        if assignee is not None:
            wanted = _as_text(assignee) if isinstance(assignee, (str, bytes, bytearray)) else assignee
            rows = [r for r in rows if r.get("assignee") == wanted or r.get("claimed_by") == wanted]
        if status is not None:
            wanted_status = status
            if isinstance(status, (str, bytes, bytearray)):
                wanted_status = _as_text(status).strip().lower()
                if wanted_status in ("in-progress", "in_progress"):
                    wanted_status = "claimed"
                elif wanted_status == "closed":
                    wanted_status = "done"
            rows = [r for r in rows if r.get("status") == wanted_status]
        return rows

    def row(self, id=None):
        _require_id(id)
        number = id
        path = self._api_path("/issues/%s" % _quote(number))
        data = self._request("GET", path)
        if isinstance(data, dict) and "issue" in data and isinstance(data["issue"], dict):
            data = data["issue"]
        if isinstance(data, dict):
            return _issue_to_row(data)
        return data

    def claim(self, id=None, **kwargs):
        _require_id(id)
        number = id
        path = self._api_path("/issues/%s/labels" % _quote(number))
        data = self._request("POST", path, {"labels": ["claimed"]})
        if isinstance(data, dict) and ("number" in data or "title" in data or "labels" in data):
            try:
                return _issue_to_row(data)
            except Exception:  # noqa: BLE001
                pass
        return {"id": number, "status": "claimed", "labels": ["claimed"]}

    def note(self, id=None, text=None, **kwargs):
        _require_id(id)
        number = id
        if text is None:
            text = kwargs.get("note", kwargs.get("body", kwargs.get("message")))
        path = self._api_path("/issues/%s/comments" % _quote(number))
        data = self._request("POST", path, {"body": text})
        return data if isinstance(data, (dict, list)) else {"id": number}

    def create(self, *args, **kwargs):
        # Build one row dict from any supported shape: a row mapping, a title
        # string (with optional positional assignee/status), or keyword args.
        row = {}
        if args:
            first = args[0]
            if isinstance(first, Mapping):
                row.update(first)
            elif isinstance(first, str):
                row["title"] = first
                if len(args) > 1 and isinstance(args[1], str):
                    row["assignee"] = args[1]
                if len(args) > 2 and args[2] is not None:
                    row.setdefault("status", args[2])
            else:
                raise BoardError(400, "create requires a title (mapping, string, or keyword arguments)")

        row.update(kwargs)

        title = row.get("title", row.get("name"))
        if title is None:
            raise BoardError(400, "create requires a title")

        body = row.get("body", row.get("description", row.get("note")))
        status = row.get("status", "open")
        if status is None:
            status = "open"
        fallback_labels = [_as_text(status)] if _as_text(status) else ["open"]
        if status and not isinstance(status, (str, bytes, bytearray)):
            fallback_labels = [str(status)]
        labels = _normalize_labels_arg(row.get("labels"), fallback_labels)
        payload = {"title": title, "body": body, "labels": labels}
        assignee = row.get("assignee", row.get("claimed_by"))
        if assignee is not None:
            payload["assignees"] = _normalize_assignees_arg(assignee)
        path = self._api_path("/issues")
        data = self._request("POST", path, payload)
        if isinstance(data, dict):
            return _issue_to_row(data)
        return data


GitHubBoard = GithubBoard
GithubBackend = GithubBoard
GitHubBackend = GithubBoard

__all__ = [
    "BoardError",
    "BoardBackend",
    "GithubBoard",
    "GitHubBoard",
    "GithubBackend",
    "GitHubBackend",
    "_issue_to_row",
    "_status_from_labels",
]


def _default_transport(method, url, headers, body_bytes):
    req = urllib.request.Request(url, data=body_bytes, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, resp.read(), getattr(resp, "headers", None) or {}
    except urllib.error.HTTPError as e:
        return e.code, e.read(), getattr(e, "headers", None) or {}
