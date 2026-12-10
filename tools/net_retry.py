#!/usr/bin/env python3
"""net_retry.py - one question and one retry for every reader that must not turn a network blip into a false state
(NET-BLIP-SWEEP, engine 11-27, row t_26112710294248bfe5).

Tonight the laptop's link was sick (ping 410 ms, TLS handshakes timing out) and readers turned ONE network error into a
verdict: the screen probe painted live screens dark, a hub listing dropped files that "were not on the hub", the study fetch
put 57 sources in `failed` for ever. A network error says nothing about the thing read. The rule for a reader:

    is_network_error(e)      True for a failure of the LINK (URLError, timeout, TLS, reset, DNS, the hub client's Down on
                             transport); False for an HTTP 4xx/5xx answer (the server answered: today's handling stands)
                             and for everything else (a bad body, a missing file, a bug)
    retry_once(fn, ...)      fn(); on a network error wait a moment and call it once more; any other error is raised at once
    CANNOT_TELL              the word a reader records instead of missing / empty / failed / dead

    python -X utf8 -B tools/net_retry.py --selftest
"""
import errno
import http.client
import math
import re
import socket
import ssl
import sys
import time
import urllib.error

CANNOT_TELL = 'cannot tell'
# Windows socket errors and their POSIX twins: timed out, reset, aborted, refused, no route, host/net unreachable, no DNS answer
NET_ERRNOS = frozenset({10060, 10054, 10053, 10061, 10065, 10051, 10050, 11001, 11002, 11004,
                        errno.ETIMEDOUT, errno.ECONNRESET, errno.ECONNABORTED, errno.ECONNREFUSED,
                        errno.EHOSTUNREACH, errno.ENETUNREACH, errno.ENETDOWN})


# urllib's own SYNTAX wording as a URLError string reason: not the link, whatever else a string reason says
# (AUDIT-FIX 5, vega 12-09 - the inverse, link-words-only, reddened every fleet fake that raises URLError('blip'))
_NON_LINK_WORDS = ('unknown url type', 'unknown encoding', 'invalid url', 'unsupported scheme',
                   'unsupported protocol', 'no host given', 'bad url')


def _is_hub_down(e):
    """cc.Hub.call's own Down (cc.py:83, or its Late deadline subclass): the class named Down living in module cc.
    A class merely NAMED Down elsewhere is not the hub client (AUDIT-FIX 6, vega 12-09)."""
    return any(k.__name__ == 'Down' and (k.__module__ == 'cc' or str(k.__module__).endswith('.cc'))
               for k in type(e).__mro__)


def is_network_error(e):
    """True when `e` is a failure of the link itself, so the thing read is UNKNOWN - never missing, empty or dead"""
    if isinstance(e, urllib.error.HTTPError):
        return False                                   # the server answered: a 4xx/5xx keeps its own handling
    if isinstance(e, urllib.error.URLError):
        # AUDIT-FIX 5 (vega 12-09): an exception reason (gaierror, a timeout, a refused socket) is the link;
        # a STRING reason is the link too, unless it is urllib's own syntax wording ('unknown url type'),
        # which no retry can fix and which must never read as cannot-tell
        reason = getattr(e, 'reason', None)
        if isinstance(reason, str):
            text = reason.lower()
            return not any(w in text for w in _NON_LINK_WORDS)
        return True
    if isinstance(e, (socket.timeout, TimeoutError, ssl.SSLError, ConnectionError,
                      http.client.IncompleteRead, http.client.RemoteDisconnected, socket.gaierror)):
        return True
    if _is_hub_down(e):                                # cc.Hub.call: transport (or 5xx) after its own three tries
        # AUDIT-FIX 16 (vega 12-09): a 5xx Down already spent the hub's three tries, so the read is UNKNOWN
        # (retry/raise cannot-tell), never an empty room; a 4xx Down is the server's answer and stands
        m = re.match(r'HTTP (\d{3})\b', str(e))
        return True if m is None else m.group(1)[0] == '5'
    if isinstance(e, OSError):
        return getattr(e, 'errno', None) in NET_ERRNOS or getattr(e, 'winerror', None) in NET_ERRNOS
    return False


def retry_once(fn, *args, pause=1.5, sleep=time.sleep, **kw):
    """fn(*args, **kw); a network error is tried once more after `pause` s, any other error is raised at once"""
    try:
        return fn(*args, **kw)
    except Exception as e:                             # noqa: BLE001 - classified right here, re-raised unless it is the link
        if not is_network_error(e):
            raise
        sleep(pause)
    return fn(*args, **kw)


# DNS-GUARD (engine 11-28 2 AM local; free_flow's pass watchdog fired 3 times in a row after 'getaddrinfo failed', and site
# 87004 measured agent_calls hanging ~9 min): on the slow link a NAME LOOKUP can hang for minutes, and no urlopen or socket
# timeout bounds it (getaddrinfo runs before the socket exists). Every process that imports this module gets a bounded
# lookup: the real one runs in a helper thread for at most DNS_WAIT_S; a good answer is remembered (in memory and in
# DNS_CACHE on disk, so the next process starts with it); when the link gives no answer in time the last good answer is
# used, and with none a network error (gaierror) is raised at once - a reader treats it as the link (is_network_error), never
# a 15-minute hang. An IP address or localhost never goes through the guard. B4L_DNS_GUARD=0 turns it off.
import json
import os
import threading
from state_io import replace as _safe_replace

DNS_WAIT_S = float(os.environ.get('B4L_DNS_WAIT_S') or 6.0)
DNS_CACHE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'dns_cache.json')
_DNS = {'real': None, 'mem': {}, 'lock': threading.Lock()}


def _plain_host(host):
    """True for an address or a local name: no lookup to guard"""
    if host is None:
        return True
    h = (host.decode('ascii', 'replace') if isinstance(host, bytes) else str(host))
    if h.startswith('[') and h.endswith(']') and len(h) >= 2:
        h = h[1:-1]                       # AUDIT-FIX 1 (vega 12-09): only a surrounding pair is brackets; ']localhost' is no address
    hl = h.lower()
    if hl.endswith('.'):
        hl = hl[:-1]                      # AUDIT-FIX 7/18/19: DNS names are case-insensitive and 'localhost.' is local
    if hl in ('', 'localhost') or hl.endswith('.localhost'):
        return True
    try:
        import ipaddress
        ipaddress.ip_address(h)
        return True
    except ValueError:
        return False


def _unbracket(host):
    """a bracketed literal's bare address - the host getaddrinfo itself wants (AUDIT-FIX 15, vega 12-09)"""
    if isinstance(host, bytes):
        return host[1:-1] if host.startswith(b'[') and host.endswith(b']') and len(host) >= 2 else host
    s = str(host)
    return s[1:-1] if s.startswith('[') and s.endswith(']') and len(s) >= 2 else host


def _key(host, port, family, type_, proto, flags):
    return '%s|%s|%d|%d|%d|%d' % (host, port, int(family), int(type_), int(proto), int(flags))


def _disk(path, key, value=None):
    """read one key from the disk cache, or write one (atomic, best effort: a cache never breaks a lookup)"""
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        d = d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        d = {}
    if value is None:
        got = d.get(key)
        if got is None or not isinstance(got, list):
            return None
        # AUDIT-FIX 2/8/9/11/12/14 (vega 12-09): a cached [] is a hit that round-trips, not a miss
        return [tuple(tuple(x) if isinstance(x, list) else x for x in row) for row in got]
    if d.get(key) != value:
        d[key] = value
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            tmp = '%s.%d.tmp' % (path, os.getpid())
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(d, f)
            _safe_replace(tmp, path)
        except OSError:
            pass
    return None


def _wait_s(wait):
    """the guard's wait bound: a requested wait that is not a positive finite number is no bound at all, so the
    default stands (AUDIT-FIX 3, vega 12-09: NaN/inf/junk used to raise out of Thread.join)"""
    base = DNS_WAIT_S if isinstance(DNS_WAIT_S, (int, float)) and math.isfinite(DNS_WAIT_S) and DNS_WAIT_S > 0 else 6.0
    if wait is None:
        return base
    try:
        w = float(wait)
    except (TypeError, ValueError):
        return base
    return w if math.isfinite(w) and w > 0 else base


def guarded_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0, real=None, wait=None, cache_path=None):  # noqa: A002
    """socket.getaddrinfo with a time limit and the last good answer (see DNS-GUARD)"""
    real = real or _DNS['real'] or socket.getaddrinfo
    if _plain_host(host):
        return real(_unbracket(host), port, family, type, proto, flags)
    wait = _wait_s(wait)
    path = cache_path or DNS_CACHE
    key = _key(host, port, family, type, proto, flags)
    box = {}

    def run():
        try:
            box['ok'] = real(host, port, family, type, proto, flags)
        except Exception as e:                         # noqa: BLE001 - handed back below
            box['err'] = e
    th = threading.Thread(target=run, name='dns-guard', daemon=True)
    th.start()
    th.join(wait)
    if 'ok' in box:
        with _DNS['lock']:
            _DNS['mem'][key] = box['ok']
        _disk(path, key, [[int(a[0]), int(a[1]), int(a[2]), a[3], list(a[4])] for a in box['ok']])
        return box['ok']
    with _DNS['lock']:
        hit = _DNS['mem'].get(key)
    hit = hit or _disk(path, key)
    if hit:
        return hit
    if 'err' in box:
        raise box['err']
    raise socket.gaierror(11002, 'DNS-GUARD: no answer for %s in %.0f s and no earlier answer' % (host, wait))


def install_dns_guard():
    """route socket.getaddrinfo through the guard, once per process; False when turned off"""
    if os.environ.get('B4L_DNS_GUARD', '1') == '0':
        return False
    if _DNS['real'] is None:
        _DNS['real'] = socket.getaddrinfo
        socket.getaddrinfo = lambda host, port, family=0, type=0, proto=0, flags=0: guarded_getaddrinfo(  # noqa: A006
            host, port, family, type, proto, flags)
    return True


install_dns_guard()


def selftest():
    checks = []

    def t(name, ok):
        checks.append((name, bool(ok)))

    # AUDIT-FIX 6 (vega 12-09): the fake stands in for cc.Down by name AND module - a class merely named
    # Down in this module is no longer the hub client (pinned in test_net_retry.py)
    Down = type('Down', (Exception,), {'__module__': 'cc'})

    http_err = urllib.error.HTTPError('u', 503, 'busy', {}, None)
    # AUDIT-FIX 5 (vega 12-09): the link example is an exception-reason URLError (gaierror), not the string
    # 'x' shorthand this pin used before - the exception form is what a real link failure carries
    t('LINK errors: URLError, timeout, TLS, reset, refused, DNS, a cut read and a Windows 10060 are the link',
      all(is_network_error(x) for x in (urllib.error.URLError(socket.gaierror(11001, 'dns')), socket.timeout('t'), TimeoutError(), ssl.SSLError('h'),
                                         ConnectionResetError(), http.client.RemoteDisconnected('r'), socket.gaierror(11001, 'dns'),
                                         OSError(10060, 'timed out'), http.client.IncompleteRead(b'a'))))
    t('ANSWERS are not the link: an HTTP 4xx/5xx, a bad body, a missing file, a bug',
      not any(is_network_error(x) for x in (http_err, ValueError('bad json'), FileNotFoundError(2, 'no file'), KeyError('k'),
                                             RuntimeError('x'), OSError(13, 'denied'),
                                             urllib.error.URLError('unknown url type'))))
    # AUDIT-FIX 16 (vega 12-09): a 5xx Down already spent cc.Hub's three tries, so it is the link (UNKNOWN);
    # a 4xx Down is the server's answer and stands. (Was: every HTTP Down read as an answer.)
    t('HUB client: Down on transport or a 5xx after its tries is the link, Down on a 4xx is an answer',
      is_network_error(Down('URLError: timed out')) and is_network_error(Down('HTTP 503'))
      and not is_network_error(Down('HTTP 404')))
    t('THE WORD: the value a reader records is exactly "cannot tell"',
      CANNOT_TELL == 'cannot tell')
    both = OSError('try again')
    both.errno, both.winerror = 11004, 11004
    t('DNS 11004 (TRY_AGAIN) is a link error by either spelling', is_network_error(both))
    win = OSError('reset')
    win.errno, win.winerror = None, 10054
    t('a Windows-only winerror (errno not set) is still the link', is_network_error(win))
    calls = []

    def flaky(n):
        calls.append(n)
        if len(calls) <= n:
            raise urllib.error.URLError(socket.timeout('blip'))   # an exception reason: the link (AUDIT-FIX 5)
        return 'ok'
    slept = []
    t('RETRY: one network blip is tried again once and the answer is returned',
      retry_once(flaky, 1, sleep=slept.append) == 'ok' and len(calls) == 2 and slept == [1.5])
    calls.clear()
    try:
        retry_once(flaky, 2, sleep=lambda s: None)
        two = False
    except urllib.error.URLError:
        two = len(calls) == 2
    t('RETRY: two blips in a row raise the second (one retry, no loop)', two)
    n = []

    def bad():
        n.append(1)
        raise ValueError('bad body')
    try:
        retry_once(bad, sleep=lambda s: None)
    except ValueError:
        pass
    t('RETRY: a non-network error is raised at once, never retried', n == [1])
    import tempfile
    cp = os.path.join(tempfile.mkdtemp(prefix='dns_guard_'), 'dns.json')
    ans = [(2, 1, 6, '', ('203.0.113.7', 443))]

    def fast(*a):
        return ans

    def slow(*a):
        time.sleep(3)
        return [(2, 1, 6, '', ('198.51.100.1', 443))]
    got1 = guarded_getaddrinfo('example.test', 443, real=fast, wait=1, cache_path=cp)
    _DNS['mem'].clear()                                # a NEW process: only the disk remembers
    t0 = time.time()
    got2 = guarded_getaddrinfo('example.test', 443, real=slow, wait=0.4, cache_path=cp)
    t1 = time.time() - t0
    t('DNS-GUARD: a lookup that hangs returns the last good answer (from the disk, as a new process would) within its wait',
      got1 == ans and got2 == ans and t1 < 1.5)
    t0 = time.time()
    try:
        guarded_getaddrinfo('never-seen.test', 443, real=slow, wait=0.4, cache_path=cp)
        raised = None
    except socket.gaierror as e:
        raised = e
    t('DNS-GUARD: a hang with no earlier answer is a network error (gaierror) within its wait, never a long hang',
      raised is not None and is_network_error(raised) and time.time() - t0 < 1.5)
    seen = []

    def spy(*a):
        seen.append(a[0])
        return ans
    t('DNS-GUARD: an IP address or localhost goes straight to the real lookup',
      guarded_getaddrinfo('127.0.0.1', 80, real=spy, wait=0.1, cache_path=cp) == ans
      and guarded_getaddrinfo('localhost', 80, real=spy, wait=0.1, cache_path=cp) == ans
      and seen == ['127.0.0.1', 'localhost'] and _plain_host('::1') and not _plain_host('bull4life.com'))
    t('DNS-GUARD: installed in this process (socket.getaddrinfo is the guard; the real one is kept)',
      install_dns_guard() and _DNS['real'] is not None and socket.getaddrinfo is not _DNS['real'])
    for name, ok in checks:
        print('ok  ' if ok else 'FAIL', name)
    bad_ = [nm for nm, ok in checks if not ok]
    print('NET_RETRY SELFTEST: %d of %d' % (len(checks) - len(bad_), len(checks)))
    return 1 if bad_ else 0


if __name__ == '__main__':
    sys.exit(selftest() if '--selftest' in sys.argv else 0)
