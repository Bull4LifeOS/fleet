"""superleader.board - minimal client for the task board REST API.

One client, one way for every SuperLeader tool to talk to the board: list rows, read a row, claim it, note on it.
The transport is injectable so tests (and callers) never need the network.
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from . import retry


class BoardError(Exception):
    """Raised when the board answers with a status of 400 or above.

    Carries the HTTP ``status`` and a short ``message``. Neither ever contains the board token: the client never
    puts the token into a message, and the board's body is reduced to a short, token-free note.
    """

    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message
        self.retry_after = None

    def __str__(self):
        return self.message

    def __repr__(self):
        return 'BoardError(%r, %r)' % (self.status, self.message)


def _default_transport(method, url, headers, body_bytes):
    """Send one request with urllib, 60 s timeout. Return (status, body_bytes, headers)."""
    req = urllib.request.Request(url, data=body_bytes, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, resp.read(), getattr(resp, 'headers', None) or {}
    except urllib.error.HTTPError as e:
        return e.code, e.read(), getattr(e, 'headers', None) or {}


def _short_message(status, body_bytes):
    """A short, token-free message derived from an error response body."""
    text = ''
    if body_bytes:
        try:
            text = body_bytes.decode('utf-8', 'replace').strip()
        except Exception:  # noqa: BLE001 - never let decoding hide the status
            text = ''
    if text:
        try:
            obj = json.loads(text)
        except (ValueError, TypeError):
            obj = None
        if isinstance(obj, dict):
            for key in ('error', 'message', 'detail', 'msg', 'reason'):
                val = obj.get(key)
                if isinstance(val, str) and val.strip():
                    text = val.strip()
                    break
        text = text.replace('\n', ' ')
        if len(text) > 160:
            text = text[:157] + '...'
    if not text:
        if status is None:
            text = 'network error'
        else:
            text = 'HTTP %d' % status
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
        self.base_url = (base_url or '').rstrip('/')
        self.agent = agent
        self.token = token
        self.transport = transport if transport is not None else _default_transport

    def __repr__(self):
        return 'Board(base_url=%r, agent=%r)' % (self.base_url, self.agent)

    def __str__(self):
        return self.__repr__()

    def _headers(self):
        token = self.token if self.token is not None else ''
        agent = self.agent if self.agent is not None else ''
        return {
            'Authorization': 'Bearer ' + str(token),
            'X-CC-Agent': agent,
            'Content-Type': 'application/json',
        }

    def _unpack_transport(self, result):
        """Normalise a transport result into (status, body_bytes, headers)."""
        if isinstance(result, tuple):
            if len(result) >= 3:
                return result[0], (result[1] if result[1] is not None else b''), (result[2] or {})
            if len(result) == 2:
                return result[0], (result[1] if result[1] is not None else b''), {}
            if len(result) == 1:
                return result[0], b'', {}
        # Allow transports that return an object with attributes.
        status = getattr(result, 'status', None)
        body = getattr(result, 'body', None)
        headers = getattr(result, 'headers', None)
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
                        v = getattr(headers, attr, None)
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
            try:
                obj = json.loads(body_bytes)
            except (ValueError, TypeError):
                obj = None
            if isinstance(obj, dict):
                for key in ('retry_after', 'retry-after', 'Retry-After', 'retryAfter'):
                    if key in obj:
                        value = obj[key]
                        break
        if value is None:
            return None
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    def _request(self, method, path, body=None):
        url = self.base_url + path
        body_bytes = None if body is None else json.dumps(body).encode('utf-8')
        headers = self._headers()
        try:
            result = self.transport(method, url, headers, body_bytes)
        except Exception as exc:  # noqa: BLE001 - network/transport failure
            status = getattr(exc, 'status', None)
            if status is None:
                status = None
            message = _short_message(status, getattr(exc, 'body', None) or b'')
            if self.token and message:
                message = message.replace(self.token, '[redacted]')
            err = BoardError(status, message)
            ra = getattr(exc, 'retry_after', None)
            if ra is None:
                ra = self._parse_retry_after(getattr(exc, 'headers', None), getattr(exc, 'body', None) or b'')
            if ra is not None:
                err.retry_after = ra
            raise err
        status, resp_bytes, resp_headers = self._unpack_transport(result)
        if status is None:
            message = _short_message(None, resp_bytes or b'')
            if self.token and message:
                message = message.replace(self.token, '[redacted]')
            err = BoardError(None, message)
            ra = self._parse_retry_after(resp_headers, resp_bytes or b'')
            if ra is not None:
                err.retry_after = ra
            raise err
        if status >= 400:
            message = _short_message(status, resp_bytes or b'')
            if self.token:
                message = message.replace(self.token, '[redacted]')
            err = BoardError(status, message)
            if status == 429:
                ra = self._parse_retry_after(resp_headers, resp_bytes or b'')
                if ra is not None:
                    err.retry_after = ra
            raise err
        if not resp_bytes:
            return {}
        try:
            return json.loads(resp_bytes)
        except (ValueError, TypeError):
            return {}

    def rows(self, assignee=None, status=None):
        """GET the task list, filtering only by the given assignee/status."""
        params = {}
        if assignee is not None:
            params['assignee'] = assignee
        if status is not None:
            params['status'] = status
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
        tasks = data.get('tasks') if isinstance(data, dict) else None
        return tasks if tasks is not None else []

    def row(self, id):
        """GET one task by id; return its 'task' or the JSON itself."""
        quoted = urllib.parse.quote(str(id), safe='')
        data = retry.call(lambda: self._request('GET', '/api/v2/tasks/%s' % quoted),
                         retry_if=lambda exc: _is_retryable(exc),
                         sleep=time.sleep)
        if isinstance(data, dict) and 'task' in data:
            return data['task']
        return data

    def claim(self, id):
        """Claim a task for this agent."""
        quoted = urllib.parse.quote(str(id), safe='')
        return self._request('POST', '/api/v2/tasks/%s/claim' % quoted,
                             {'agent': self.agent, 'by': self.agent})

    def note(self, id, text):
        """Post a note on a task."""
        quoted = urllib.parse.quote(str(id), safe='')
        return self._request('POST', '/api/v2/tasks/%s/update' % quoted,
                             {'by': self.agent, 'note': text})
