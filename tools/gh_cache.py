"""CONDITIONAL READS: one ETag cache for the fleet's GitHub readers.

GitHub does not count a conditional request that answers `304 Not Modified` against the REST rate
limit. The fleet's feeds sweep the same repositories every two to five minutes, and most sweeps find
nothing new, so a reader that remembers each URL's ETag and sends `If-None-Match` pays no quota for a
sweep that changes nothing. That is the whole point of this module (the account's 5000 core calls
were spent inside the hour on 2026-11-13 and took the free fleet down with them).

The cache is one JSON file, keyed by URL:

    {"<url>": {"etag": "W/\\"...\\"", "body": <the parsed answer>, "at": <epoch>}}

A `403`/`429` whose words name the rate limit is NEVER cached and never read as "no such repo": it
raises `RateLimited`, whose message names the reset time, so a caller can put that on its page
instead of guessing that the repository is gone.

Only the standard library.

    python -X utf8 -B tools/gh_cache.py selftest      # the checks below, a fake opener, no network
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

HOME = os.path.expanduser('~')
CACHE = os.path.join(HOME, 'B4L', 'cache', 'gh_etag.json')
API = 'https://api.github.com/'
UA = 'b4l-gh-cache'
CALL_LOG = os.path.join(HOME, 'B4L', 'b4l_gh_cache_calls.jsonl')   # one line a read: who asked, what, and whether it cost
_CALLS = {'on': True}      # the selftest turns the log off so it never writes a live file


def caller_of(depth=2):
    """the module:function that asked for a read - 'live_loop_feed:compute_build' - so a count has a name on it"""
    try:
        import inspect
        f = inspect.stack()[depth]
        return '%s:%s' % (os.path.splitext(os.path.basename(f.filename))[0], f.function)
    except Exception:                                   # noqa: BLE001 (a counter never breaks a read)
        return '(unknown)'


def note(caller, url, cached):
    """one JSON line a read: who, the endpoint (path only - never a token), and whether GitHub charged for it.

    GH-COUNT (HUB-READS, engine 11-13): "a call counter inside gh_cache (by caller, cached or not)". A 304 costs
    nothing, so the two numbers that matter are reads and what they cost - that is what this writes."""
    if not _CALLS['on']:
        return
    try:
        import urllib.parse
        u = urllib.parse.urlsplit(url)
        line = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'caller': caller,
                'path': u.path[:120], 'query': u.query[:80], 'cached': bool(cached),
                'charged': 0 if cached else 1}
        with open(CALL_LOG, 'a', encoding='utf-8') as f:
            f.write(json.dumps(line, sort_keys=True) + '\n')
    except Exception:                                   # noqa: BLE001 (the read matters, the count does not)
        pass


def report(path=None, limit=15):
    """[(caller, reads, charged)] biggest first, from the log - the table engine asked for"""
    rows = []
    try:
        with open(path or CALL_LOG, encoding='utf-8') as f:
            for line in f:
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    pass
    except OSError:
        return []
    per = {}
    for r in rows:
        k = r.get('caller') or '(unknown)'
        c, n = per.get(k, (0, 0))
        per[k] = (n + 1, c + int(r.get('charged') or 0))
    return sorted(((k, v[0], v[1]) for k, v in per.items()), key=lambda x: (-x[2], -x[1]))[:limit]



class HttpError(RuntimeError):
    """GitHub answered a status this module does not cache (404, 500, ...): the message keeps the old shape."""

    def __init__(self, code, path, body=''):
        RuntimeError.__init__(self, 'HTTP %s on %s' % (code, (path or '').split('?')[0][:80]))
        self.code, self.path, self.body = code, path, body


class RateLimited(RuntimeError):
    """the account's quota for this resource is spent: say WHEN it comes back, never 'unknown repo'."""

    def __init__(self, reset=None, path='', body=''):
        self.reset = reset
        self.path, self.body = path, body
        RuntimeError.__init__(self, 'rate limited until %s' % utc_text(reset))


def utc_text(epoch):
    if not epoch:
        return 'the next reset'
    return time.strftime('%H:%M:%SZ', time.gmtime(float(epoch)))


def _load(path=None):
    try:
        with open(path or CACHE, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _save(d, path=None):
    p = path or CACHE
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(d, f, sort_keys=True)
        os.replace(tmp, p)
    except OSError:
        pass


def reset_from(headers=None, body=''):
    """the reset epoch from an answer: `x-ratelimit-reset` first, else the epoch GitHub prints in the message."""
    h = headers or {}
    try:
        for k in ('x-ratelimit-reset', 'X-RateLimit-Reset'):
            if k in h:
                return int(h[k])
    except (TypeError, ValueError):
        pass
    m = re.search(r'(\d{9,11})', str(body or ''))
    return int(m.group(1)) if m else None


def is_rate_limit(code, body='', headers=None):
    """403/429 that is the quota (GitHub sends 403 for both abuse and quota, 429 for secondary limits)."""
    if code not in (403, 429):
        return False
    text = str(body or '').lower()
    if 'rate limit' in text or 'secondary rate' in text or 'abuse detection' in text:
        return True
    h = headers or {}
    return str(h.get('x-ratelimit-remaining', '')) in ('0', 0)


def get(url, token, cache_path=None, timeout=60, user_agent=UA, opener=None, method='GET', response_headers=None):
    """the parsed answer of one GitHub REST read, served from the ETag cache when GitHub says 304.

    Returns the parsed body (a dict or a list). Raises RateLimited on a spent quota and HttpError on
    any other status. `opener` is urllib.request.urlopen unless a test passes its own."""
    who = caller_of(2)
    cache = _load(cache_path)
    hit = cache.get(url) if isinstance(cache.get(url), dict) else {}
    hdrs = {'Authorization': 'Bearer ' + token, 'Accept': 'application/vnd.github+json',
            'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': user_agent}
    if hit.get('etag'):
        hdrs['If-None-Match'] = hit['etag']
    req = urllib.request.Request(url, headers=hdrs, method=method)
    open_it = opener or urllib.request.urlopen
    try:
        with open_it(req, timeout=timeout) as r:
            status = int(getattr(r, 'status', None) or getattr(r, 'code', 200) or 200)   # a stub or a proxy answer may
            raw = r.read().decode('utf-8')                     # not raise its own 404/500, so the status is read here
            rh = getattr(r, 'headers', None) or {}          # a stub answer in a test may carry none
            etag = (rh.get('ETag') or rh.get('etag')) if hasattr(rh, 'get') else None
            if status != 200:                              # an answer with a bad status is never a body (12-02: a 404 stub
                if is_rate_limit(status, raw, rh):          # was read as a good 200 and its sha went into a PUT)
                    raise RateLimited(reset_from(rh, raw), url, raw)
                raise HttpError(status, url, raw)
    except urllib.error.HTTPError as e:
        if e.code == 304 and hit:
            note(who, url, True)
            if response_headers is not None:
                response_headers.update(hit.get('headers') or {})
            return hit.get('body')                      # free: GitHub does not count a 304
        body = ''
        try:
            body = e.read().decode('utf-8', 'replace')
        except Exception:                               # noqa: BLE001 - a body we cannot read is still an answer
            pass
        if is_rate_limit(e.code, body, getattr(e, 'headers', None)):
            raise RateLimited(reset_from(getattr(e, 'headers', None), body), url, body)
        raise HttpError(e.code, url, body)
    body = json.loads(raw) if raw.strip() else None
    note(who, url, False)
    headers_dict = dict(rh) if hasattr(rh, 'items') else {}
    if response_headers is not None:
        response_headers.update(headers_dict)
    if etag:
        cache[url] = {'etag': etag, 'body': body, 'headers': headers_dict, 'at': int(time.time())}
        _save(cache, cache_path)
    return body


def keep(urls, cache_path=None):
    """drop every cached answer whose URL is not in `urls` and return how many went (a caller that reads one URL per
    workflow run, like live_loop_feed's jobs reads, would otherwise grow the cache without end)"""
    d = _load(cache_path)
    want = set(urls)
    gone = [u for u in d if u not in want]
    for u in gone:
        d.pop(u)
    if gone:
        _save(d, cache_path)
    return len(gone)


def selftest():
    import tempfile
    _CALLS["on"] = False                     # a test never pollutes the live count
    ok = [0, 0]
    tmp = os.path.join(tempfile.mkdtemp(prefix='gh_cache_'), 'etag.json')
    seen = []

    class R:
        def __init__(self, code, body='{"a":1}', etag='W/"v1"'):
            self.code, self.body, self.headers = code, body, {'ETag': etag}
        def read(self):
            return self.body.encode('utf-8')
        def __enter__(self):
            return self
        def __exit__(self, *a):
            return False

    def opener(req, timeout=None):
        seen.append((req.full_url, req.headers.get('If-none-match') or req.headers.get('If-None-Match')))
        if len(seen) == 1:
            return R(200)
        raise urllib.error.HTTPError(req.full_url, 304, 'Not Modified', {}, None)

    def expect(name, cond):
        ok[0] += 1
        if cond:
            ok[1] += 1
            print('ok   ' + name)
        else:
            print('FAIL ' + name)

    a = get(API + 'repos/o/r/actions/runs?status=queued', 'tok', cache_path=tmp, opener=opener)
    expect('first read answers the body and stores the ETag', a == {'a': 1} and os.path.isfile(tmp))
    b = get(API + 'repos/o/r/actions/runs?status=queued', 'tok', cache_path=tmp, opener=opener)
    expect('second read sends If-None-Match', seen[1][1] == 'W/"v1"')
    expect('a 304 serves the stored body, so the caller sees the same answer', b == {'a': 1})

    def quota(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, 403, 'Forbidden',
                                     {'x-ratelimit-remaining': '0', 'x-ratelimit-reset': '1794591353'},
                                     __import__('io').BytesIO(b'{"message":"API rate limit exceeded"}'))

    try:
        get(API + 'repos/o/r/actions/runs?status=queued', 'tok', cache_path=tmp, opener=quota)
        expect('a spent quota raises RateLimited', False)
    except RateLimited as e:
        expect('a spent quota raises RateLimited naming the reset', 'until' in str(e) and e.reset == 1794591353)
    expect('a rate-limit answer is not cached as a body', _load(tmp).get(API + 'repos/o/r/actions/runs?status=queued', {}).get('body') == {'a': 1})

    def missing(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, 404, 'Not Found', {}, __import__('io').BytesIO(b'{"message":"Not Found"}'))

    try:
        get(API + 'repos/o/none', 'tok', cache_path=tmp, opener=missing)
        expect('a 404 is an HttpError, not a rate limit', False)
    except HttpError as e:
        expect('a 404 is an HttpError, not a rate limit', e.code == 404 and 'HTTP 404 on' in str(e))

    def stubbed(code):
        """an opener whose answer carries a bad status but does not raise it - a proxy, or a test's own stub"""
        return lambda req, timeout=None: R(code, '{"sha":"stale-sha"}')

    for code in (404, 500):
        try:
            got = get(API + 'repos/o/r/contents/x', 'tok', cache_path=tmp, opener=stubbed(code))
            expect('a stubbed %d raises instead of being read as a body, and is not cached' % code, False)
            print('       (returned %r)' % (got,))
        except HttpError as e:
            expect('a stubbed %d raises HttpError, so a bad-status body is never an answer' % code, e.code == code)
    expect('the stubbed answer is not cached as a body', API + 'repos/o/r/contents/x' not in _load(tmp))

    expect('is_rate_limit reads a 403 with "rate limit" in its words', is_rate_limit(403, '{"message":"API rate limit exceeded for user ID 1"}'))
    expect('is_rate_limit leaves an ordinary 403 (no quota words, remaining > 0) alone',
           not is_rate_limit(403, '{"message":"Resource not accessible"}', {'x-ratelimit-remaining': '42'}))
    expect('reset_from reads the epoch in the message when the header is missing', reset_from({}, 'reset at 1794591353') == 1794591353)
    other = API + 'repos/o/r/actions/runs/7/jobs'
    d = _load(tmp)
    d[other] = {'etag': 'W/"j"', 'body': {'jobs': []}, 'at': 1}
    _save(d, tmp)
    expect('keep drops the answers not read this pass and keeps the rest',
           keep([API + 'repos/o/r/actions/runs?status=queued'], tmp) == 1 and list(_load(tmp)) == [API + 'repos/o/r/actions/runs?status=queued'])
    _CALLS['on'] = True
    print('%d checks, %d failed' % (ok[0], ok[0] - ok[1]))
    return 0 if ok[0] == ok[1] else 1


if __name__ == '__main__':
    if 'selftest' in sys.argv or '--selftest' in sys.argv:
        sys.exit(selftest())
    if '--report' in sys.argv:
        rows = report()
        if not rows:
            print('no reads counted yet (%s)' % CALL_LOG)
        for caller, reads, charged in rows:
            print('  %-46s %5d reads %5d charged' % (caller, reads, charged))
        sys.exit(0)
    print(__doc__)
