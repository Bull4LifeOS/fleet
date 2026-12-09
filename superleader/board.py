"""superleader.board - minimal client for the task board REST API.

One client, one way for every SuperLeader tool to talk to the board: list rows, read a row, create one, claim it, note on it.
The transport is injectable so tests (and callers) never need the network.
"""
import json
import math
import time
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Mapping

from . import retry


def _as_text(value):
    """Coerce a messy value to text: None -> '', bytes-like decoded, else str()."""
    if value is None:
        return ''
    if isinstance(value, (bytes, bytearray, memoryview)):
        try:
            return bytes(value).decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001 - never let coercion crash a caller
            return ''
    try:
        return str(value)
    except Exception:  # noqa: BLE001
        return ''


def _id_text(value):
    """Coerce an id/filter value to text, decoding bytes instead of 'b\\'...'."""
    if isinstance(value, (bytes, bytearray, memoryview)):
        return _as_text(value)
    try:
        return str(value)
    except Exception:  # noqa: BLE001
        return ''


def _coerce_status(status):
    """Coerce a transport status to int, or None when it is not a number."""
    if status is None:
        return None
    try:
        return int(status)
    except Exception:  # noqa: BLE001 - e.g. '404.0' falls through to float below
        pass
    try:
        return int(float(status))
    except Exception:  # noqa: BLE001 - inf/nan/garbage/list have no status
        return None


def _coerce_retry_after(value):
    """Coerce a Retry-After value to a finite float, or None when unusable."""
    if value is None:
        return None
    try:
        parsed = float(value)
    except Exception:  # noqa: BLE001 - huge ints overflow float()
        return None
    return parsed if math.isfinite(parsed) else None


def _safe_attr(obj, name, default=None):
    """getattr that returns ``default`` even if a property raises."""
    try:
        return getattr(obj, name, default)
    except Exception:  # noqa: BLE001
        return default


def _json_default(obj):
    """JSON fallback for unserializable values: bytes decode, others become str."""
    return _as_text(obj)


class BoardError(Exception):
    """Raised when the board answers with a status of 400 or above.

    Carries the HTTP ``status`` and a short ``message``. Neither ever contains the board token: the client never
    puts the token into a message, and the board's body is reduced to a short, token-free note.
    """

    def __init__(self, status, message):
        message = _as_text(message)
        super().__init__(message)
        self.status = _coerce_status(status)
        self.message = message
        self.retry_after = None

    def __str__(self):
        return self.message

    def __repr__(self):
        return 'BoardError(%r, %r)' % (self.status, self.message)


def _response_parts(resp):
    """Return (status, body_bytes, headers) from a urllib response object."""
    return _safe_attr(resp, 'status'), resp.read(), (_safe_attr(resp, 'headers') or {})


def _default_transport(method, url, headers, body_bytes):
    """Send one request with urllib, 60 s timeout. Return (status, body_bytes, headers)."""
    req = urllib.request.Request(url, data=body_bytes, headers=headers, method=method)
    try:
        resp = urllib.request.urlopen(req, timeout=60)
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:  # noqa: BLE001 - keep the HTTP status even if the body is lost
            body = b''
        return _safe_attr(e, 'code'), (body if body is not None else b''), (_safe_attr(e, 'headers') or {})
    if hasattr(resp, '__enter__'):
        with resp as entered:
            return _response_parts(entered if entered is not None else resp)
    try:
        return _response_parts(resp)
    finally:
        close = _safe_attr(resp, 'close', None)
        if callable(close):
            try:
                close()
            except Exception:  # noqa: BLE001 - closing a fake/real response must not mask the result
                pass


def _short_message(status, body_bytes):
    """A short, token-free message derived from an error response body."""
    text = ''
    obj = None
    if isinstance(body_bytes, dict):
        obj = body_bytes
    elif body_bytes:
        if isinstance(body_bytes, str):
            text = body_bytes.strip()
        elif isinstance(body_bytes, (bytes, bytearray, memoryview)):
            try:
                text = bytes(body_bytes).decode('utf-8', 'replace').strip()
            except Exception:  # noqa: BLE001 - never let decoding hide the status
                text = ''
        else:
            decode = _safe_attr(body_bytes, 'decode', None)
            if callable(decode):
                try:
                    decoded = decode('utf-8', 'replace')
                except Exception:  # noqa: BLE001
                    decoded = ''
                if isinstance(decoded, str):
                    text = decoded.strip()
        if text:
            try:
                obj = json.loads(text)
            except Exception:  # noqa: BLE001 - bad/deeply nested JSON keeps the raw text
                obj = None
    if isinstance(obj, dict):
        for key in ('error', 'message', 'detail', 'msg', 'reason'):
            val = obj.get(key)
            if isinstance(val, str) and val.strip():
                text = val.strip()
                break
    if text:
        text = text.replace('\n', ' ')
        if len(text) > 160:
            text = text[:157] + '...'
    if not text:
        if status is None:
            text = 'network error'
        else:
            coerced = _coerce_status(status)
            text = 'HTTP %d' % coerced if coerced is not None else 'HTTP ' + _as_text(status)
            if len(text) > 160:
                text = text[:157] + '...'
    return text



def _is_retryable(exc):
    """Whether a BoardError from a read should be retried."""
    return isinstance(exc, BoardError) and (getattr(exc, 'status', None) in (429, 502, 503, 504)
            or getattr(exc, 'status', None) is None)

class Board:
    """Client for the task board REST API.

    ``transport(method, url, headers, body_bytes) -> (status, body_bytes)`` may be injected; otherwise requests go out
    through urllib with a 60 s timeout. The token is kept private: it is never part of ``__repr__`` or ``__str__``.
    """

    def __init__(self, base_url, agent, token, transport=None):
        self.base_url = _as_text(base_url).strip().rstrip('/\\')
        self.agent = agent
        self.token = token
        self.transport = transport if transport is not None else _default_transport

    def __repr__(self):
        return 'Board(base_url=%r, agent=%r)' % (self.base_url, _as_text(self.agent))

    def __str__(self):
        return self.__repr__()

    def _headers(self):
        return {
            'Authorization': 'Bearer ' + _as_text(self.token),
            'X-CC-Agent': _as_text(self.agent),
            'Content-Type': 'application/json',
        }

    def _redact(self, message):
        """Remove the token (in its text form) from a message, if present."""
        token = _as_text(self.token)
        if token and message:
            return message.replace(token, '[redacted]')
        return message

    def _unpack_transport(self, result):
        """Normalise a transport result into (status, body_bytes, headers)."""
        if isinstance(result, (tuple, list)):
            if len(result) >= 3:
                return _coerce_status(result[0]), (result[1] if result[1] is not None else b''), (result[2] or {})
            if len(result) == 2:
                return _coerce_status(result[0]), (result[1] if result[1] is not None else b''), {}
            if len(result) == 1:
                return _coerce_status(result[0]), b'', {}
        # Allow transports that return an object with attributes.
        status = _coerce_status(_safe_attr(result, 'status'))
        body = _safe_attr(result, 'body')
        headers = _safe_attr(result, 'headers')
        return status, (body if body is not None else b''), (headers or {})

    def _parse_retry_after(self, headers, body_bytes):
        value = None
        if headers is not None:
            try:
                if hasattr(headers, 'get') and not hasattr(headers, 'items'):
                    for key in ('Retry-After', 'retry-after', 'retry_after', 'retryAfter'):
                        v = headers.get(key)
                        if v is not None:
                            value = v
                            break
                elif hasattr(headers, 'items'):
                    for key, val in headers.items():
                        if str(key).lower() in ('retry-after', 'retry_after'):
                            value = val
                            break
                elif isinstance(headers, (list, tuple)):
                    for item in headers:
                        if isinstance(item, (list, tuple)) and len(item) >= 2 and str(item[0]).lower() in ('retry-after', 'retry_after'):
                            value = item[1]
                            break
                else:
                    # last resort: attribute access
                    for attr in ('Retry-After', 'retry_after', 'retry-after'):
                        v = _safe_attr(headers, attr)
                        if v is not None:
                            value = v
                            break
            except Exception:  # noqa: BLE001
                pass
            if value is None and hasattr(headers, 'get'):
                try:
                    for key in ('Retry-After', 'retry-after', 'retry_after', 'retryAfter'):
                        v = headers.get(key)
                        if v is not None:
                            value = v
                            break
                except Exception:  # noqa: BLE001
                    pass
        if value is None and body_bytes:
            if isinstance(body_bytes, dict):
                obj = body_bytes
            else:
                try:
                    obj = json.loads(body_bytes)
                except Exception:  # noqa: BLE001 - bad/deeply nested JSON has no retry delay
                    obj = None
            if isinstance(obj, dict):
                for key in ('retry_after', 'retry-after', 'Retry-After', 'retryAfter'):
                    if key in obj:
                        value = obj[key]
                        break
        return _coerce_retry_after(value)

    def _request(self, method, path, body=None):
        url = _as_text(self.base_url) + path
        if body is None:
            body_bytes = None
        else:
            try:
                body_bytes = json.dumps(body, default=_json_default).encode('utf-8')
            except Exception:  # noqa: BLE001 - e.g. a circular note cannot be sent
                raise BoardError(None, 'invalid request body')
        headers = self._headers()
        try:
            result = self.transport(method, url, headers, body_bytes)
        except Exception as exc:  # noqa: BLE001 - network/transport failure
            status = _coerce_status(_safe_attr(exc, 'status'))
            exc_body = _safe_attr(exc, 'body') or b''
            message = self._redact(_short_message(status, exc_body))
            err = BoardError(status, message)
            ra = _coerce_retry_after(_safe_attr(exc, 'retry_after'))
            if ra is None:
                ra = self._parse_retry_after(_safe_attr(exc, 'headers'), exc_body)
            if ra is not None:
                err.retry_after = ra
            raise err
        status, resp_bytes, resp_headers = self._unpack_transport(result)
        if status is None:
            message = self._redact(_short_message(None, resp_bytes or b''))
            err = BoardError(None, message)
            ra = self._parse_retry_after(resp_headers, resp_bytes or b'')
            if ra is not None:
                err.retry_after = ra
            raise err
        if status >= 400:
            message = self._redact(_short_message(status, resp_bytes or b''))
            err = BoardError(status, message)
            if status == 429:
                ra = self._parse_retry_after(resp_headers, resp_bytes or b'')
                if ra is not None:
                    err.retry_after = ra
            raise err
        if isinstance(resp_bytes, (dict, list)):
            return resp_bytes
        if not resp_bytes:
            return {}
        try:
            return json.loads(resp_bytes)
        except Exception:  # noqa: BLE001 - bad/deeply nested JSON is an empty result, not a crash
            return {}

    def rows(self, assignee=None, status=None):
        """GET the task list, filtering only by the given assignee/status."""
        params = {}
        if assignee is not None:
            params['assignee'] = _id_text(assignee)
        if status is not None:
            params['status'] = _id_text(status)
        # preserve a stable, documented order: assignee then status
        ordered = []
        if 'assignee' in params:
            ordered.append(('assignee', params['assignee']))
        if 'status' in params:
            ordered.append(('status', params['status']))
        query = urllib.parse.urlencode(ordered)
        path = '/api/v2/tasks'
        if query:
            path = path + '?' + query
        data = retry.call(lambda: self._request('GET', path),
                         retry_if=lambda exc: _is_retryable(exc),
                         sleep=time.sleep)
        if isinstance(data, list):
            return data
        tasks = data.get('tasks') if isinstance(data, dict) else None
        return tasks if tasks is not None else []

    def row(self, id):
        """GET one task by id; return its 'task' or the JSON itself."""
        quoted = urllib.parse.quote(_id_text(id), safe='')
        data = retry.call(lambda: self._request('GET', '/api/v2/tasks/%s' % quoted),
                         retry_if=lambda exc: _is_retryable(exc),
                         sleep=time.sleep)
        if isinstance(data, dict) and 'task' in data:
            return data['task']
        return data

    def claim(self, id):
        """Claim a task for this agent."""
        quoted = urllib.parse.quote(_id_text(id), safe='')
        return self._request('POST', '/api/v2/tasks/%s/claim' % quoted,
                             {'agent': self.agent, 'by': self.agent})

    def create(self, *args, **kwargs):
        """POST a new task; return its 'task' or the JSON itself.

        Accepts a mapping, a title string (with optional positional assignee,
        score and cost), or keyword arguments, matching the owned backends.
        """
        row = {}
        if args:
            first = args[0]
            if isinstance(first, Mapping):
                row.update(first)
            elif isinstance(first, str):
                row['title'] = first
                for key, value in zip(('assignee', 'score', 'cost'), args[1:]):
                    row.setdefault(key, value)
            else:
                raise BoardError(400, 'create requires a title (mapping, string, or keyword arguments)')

        row.update(kwargs)

        title = row.get('title')
        if title is None or title == '':
            raise BoardError(400, 'create requires a title')

        payload = {
            'title': title,
            'assignee': row.get('assignee'),
            'score': row.get('score', 0),
            'cost': row.get('cost', 0),
        }
        data = self._request('POST', '/api/v2/tasks', payload)
        if isinstance(data, dict) and 'task' in data:
            return data['task']
        return data

    def note(self, id, text):
        """Post a note on a task."""
        quoted = urllib.parse.quote(_id_text(id), safe='')
        return self._request('POST', '/api/v2/tasks/%s/update' % quoted,
                             {'by': self.agent, 'note': text})
