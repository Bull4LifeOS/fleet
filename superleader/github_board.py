"""superleader.github_board - board backend storing rows as GitHub Issues."""

import json
import os
import urllib.error
import urllib.parse
import urllib.request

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


def _status_from_labels(labels):
    found = None
    for label in labels or []:
        name = label.lower() if isinstance(label, str) else str(label).lower()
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
    out = []
    for lab in (issue.get("labels") or []):
        if isinstance(lab, dict):
            name = lab.get("name")
        else:
            name = lab
        if name is not None:
            out.append(str(name))
    return out


def _issue_to_row(issue):
    if not isinstance(issue, dict):
        return issue
    labels = _labels_of(issue)
    assignee = None
    a = issue.get("assignee")
    if isinstance(a, dict):
        assignee = a.get("login") or a.get("name")
    elif a is not None:
        assignee = str(a)
    assignees = issue.get("assignees") or []
    if assignee is None and assignees:
        first = assignees[0]
        assignee = first.get("login") if isinstance(first, dict) else str(first)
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
        settings = kwargs.pop("settings", None) or kwargs.pop("config", None)
        environ = kwargs.pop("environ", None)
        positional = list(args)
        if positional and not isinstance(positional[0], str) and not callable(positional[0]):
            obj = positional.pop(0)
            if settings is None and (hasattr(obj, "board_url") or hasattr(obj, "backend") or hasattr(obj, "repo")):
                settings = obj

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
                if isinstance(bu, str) and bu.startswith("http") and "github.com" not in bu:
                    base_url = bu
            if owner is None or repo is None:
                url = getattr(settings, "board_url", None)
                if url:
                    text = str(url).strip()
                    if "github.com" in text:
                        part = text.split("github.com", 1)[-1].strip("/ ")
                        pieces = [p for p in part.split("/") if p]
                        if len(pieces) >= 2:
                            if owner is None:
                                owner = pieces[0]
                            if repo is None:
                                repo = pieces[1]
                    elif "/" in text and not str(text).startswith("http"):
                        pieces = [p for p in str(text).split("/") if p]
                        if len(pieces) >= 2:
                            if owner is None:
                                owner = pieces[0]
                            if repo is None:
                                repo = pieces[1]
                        elif len(pieces) == 1 and repo is None:
                            repo = pieces[0]
            if isinstance(repo, str) and "/" in repo and owner is None:
                o, _, r = repo.partition("/")
                owner = o
                repo = r

        for a in positional:
            if callable(a) and transport is None:
                transport = a
            elif isinstance(a, str):
                if a.startswith("http"):
                    if base_url is None:
                        base_url = a
                elif "/" in a and owner is None and repo is None:
                    o, r = a.split("/", 1)
                    owner = o
                    repo = r
                elif owner is None and repo is None:
                    owner = a
                elif repo is None and owner is not None:
                    repo = a
                elif token is None:
                    token = a
                else:
                    if token is None:
                        token = a
            elif a is not None and not isinstance(a, str):
                if settings is None and (hasattr(a, "board_url") or hasattr(a, "backend") or hasattr(a, "repo")):
                    settings = a
                elif transport is None and callable(a):
                    transport = a

        if full_name and (owner is None or repo is None):
            if isinstance(full_name, str) and "/" in full_name:
                o, r = full_name.split("/", 1)
                if owner is None:
                    owner = o
                if repo is None:
                    repo = r

        if owner is None:
            owner = ""
        if repo is None:
            repo = ""
        if isinstance(repo, str) and "/" in repo and not owner:
            o, r = repo.split("/", 1)
            owner, repo = o, r

        if token is None:
            token = ""
            if environ is not None:
                try:
                    token = environ.get("SUPERLEADER_TOKEN", "") if hasattr(environ, "get") else ""
                except Exception:  # noqa: BLE001
                    token = ""
            if not token:
                token = os.environ.get("SUPERLEADER_TOKEN", "")

        if agent is None:
            agent = ""

        if base_url is None:
            base_url = "https://api.github.com"
        base_url = str(base_url).rstrip("/")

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
            "Authorization": "Bearer " + str(self.token if self.token is not None else ""),
            "Content-Type": "application/json",
            "Accept": "application/vnd.github+json",
        }

    def _api_path(self, suffix):
        return "/repos/%s/%s%s" % (urllib.parse.quote(str(self.owner), safe=""),
                                   urllib.parse.quote(str(self.repo), safe=""),
                                   suffix)

    def _unpack_transport(self, result):
        if isinstance(result, tuple):
            if len(result) >= 3:
                return result[0], (result[1] if result[1] is not None else b""), (result[2] or {})
            if len(result) == 2:
                return result[0], (result[1] if result[1] is not None else b""), {}
            if len(result) == 1:
                return result[0], b"", {}
        status = getattr(result, "status", None)
        body = getattr(result, "body", None)
        headers = getattr(result, "headers", None)
        return status, (body if body is not None else b""), (headers or {})

    def _request(self, method, path, body=None):
        url = self.base_url + path
        body_bytes = None if body is None else json.dumps(body).encode("utf-8")
        headers = self._headers()
        try:
            result = self.transport(method, url, headers, body_bytes)
        except Exception as exc:  # noqa: BLE001
            status = getattr(exc, "status", None)
            message = _board._short_message(status, getattr(exc, "body", None) or b"")
            if self.token and message:
                message = message.replace(str(self.token), "[redacted]")
            err = BoardError(status, message)
            raise err
        status, resp_bytes, resp_headers = self._unpack_transport(result)
        if status is None:
            message = _board._short_message(None, resp_bytes or b"")
            err = BoardError(None, message)
            raise err
        if status >= 400:
            message = _board._short_message(status, resp_bytes or b"")
            if self.token:
                message = message.replace(str(self.token), "[redacted]")
            err = BoardError(status, message)
            raise err
        if not resp_bytes:
            return {}
        try:
            return json.loads(resp_bytes)
        except (ValueError, TypeError):
            try:
                return resp_bytes.decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                return {}

    def rows(self, assignee=None, status=None):
        path = self._api_path("/issues")
        data = self._request("GET", path)
        if isinstance(data, list):
            issues = data
        elif isinstance(data, dict):
            issues = data.get("issues") or data.get("items") or []
        else:
            issues = []
        rows = [_issue_to_row(i) for i in issues if isinstance(i, dict)]
        if assignee is not None:
            rows = [r for r in rows if r.get("assignee") == assignee or r.get("claimed_by") == assignee]
        if status is not None:
            rows = [r for r in rows if r.get("status") == status]
        return rows

    def row(self, id=None):
        number = id
        path = self._api_path("/issues/%s" % urllib.parse.quote(str(number), safe=""))
        data = self._request("GET", path)
        if isinstance(data, dict) and "issue" in data and isinstance(data["issue"], dict):
            data = data["issue"]
        if isinstance(data, dict):
            return _issue_to_row(data)
        return data

    def claim(self, id=None, **kwargs):
        number = id
        path = self._api_path("/issues/%s/labels" % urllib.parse.quote(str(number), safe=""))
        data = self._request("POST", path, {"labels": ["claimed"]})
        if isinstance(data, dict) and ("number" in data or "title" in data or "labels" in data):
            try:
                return _issue_to_row(data)
            except Exception:  # noqa: BLE001
                pass
        return {"id": number, "status": "claimed", "labels": ["claimed"]}

    def note(self, id=None, text=None, **kwargs):
        number = id
        if text is None:
            text = kwargs.get("note", kwargs.get("body", kwargs.get("message")))
        path = self._api_path("/issues/%s/comments" % urllib.parse.quote(str(number), safe=""))
        data = self._request("POST", path, {"body": text})
        return data if isinstance(data, (dict, list)) else {"id": number}

    def create(self, *args, **kwargs):
        title = kwargs.get("title", kwargs.get("name"))
        if title is None and args:
            title = args[0]
        body = kwargs.get("body", kwargs.get("description", kwargs.get("note")))
        status = kwargs.get("status", "open")
        labels = kwargs.get("labels")
        if labels is None:
            labels = [status] if status else ["open"]
        payload = {"title": title, "body": body, "labels": list(labels)}
        assignee = kwargs.get("assignee", kwargs.get("claimed_by"))
        if assignee is not None:
            payload["assignees"] = [assignee]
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
