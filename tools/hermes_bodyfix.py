"""hermes_bodyfix.py - MALFORMED-SESSION b/c (engine 11-12): the last thing Hermes's request passes through before it
leaves the runner. Two strict gateways (Nous, OpenRouter) answered HTTP 400 on bodies Hermes 0.23.1 builds:
  - "Failed to deserialize the JSON body into the target type: duplicate field `reasoning_content` at line 1 column ..."
  - "request: Value error, Empty content is not allowed for assistant messages"
No Hermes release after 0.23.1 exists (checked 11-12: latest v0.23.1, 11-10), so the kit fixes the body at the transport:
a duplicate JSON key is collapsed (last value wins) and an empty assistant content becomes one space. Everything else in
the body is untouched. The hook is installed by sitecustomize.py in the kit root, which run_room.sh puts on PYTHONPATH, so
it costs Hermes nothing and works for both harnesses.

  python -X utf8 -B tools/hermes_bodyfix.py --selftest     the plants (no network, no key)
"""
import json
import sys


class _Pairs(list):
    """the object_pairs_hook's result: an object with its pairs as written, duplicate keys kept."""


def _pairs(pairs):
    return _Pairs(pairs)


def _rebuild(o):
    if isinstance(o, _Pairs):
        d = {}
        for k, v in o:                     # a duplicate key keeps its LAST value, as every JSON parser does
            d[k] = _rebuild(v)
        return d
    if isinstance(o, list):
        return [_rebuild(x) for x in o]
    return o


def _has_dup(o):
    """True when this parsed object (pairs kept) carried a key twice anywhere inside."""
    if isinstance(o, _Pairs):
        return len(o) != len({k for k, _ in o}) or any(_has_dup(v) for _, v in o)
    if isinstance(o, list):
        return any(_has_dup(x) for x in o)
    return False


def fix_body(raw):
    """the body with duplicate keys collapsed and an empty assistant content given one space; bytes in, bytes out.
    A clean body, a non-JSON body, or one holding no messages comes back byte-identical."""
    if not raw:
        return raw
    try:
        body = json.loads(raw.decode('utf-8'), object_pairs_hook=_pairs)
    except (UnicodeDecodeError, ValueError):
        return raw
    if not isinstance(body, _Pairs):
        return raw
    fixed = _rebuild(body)
    changed = _has_dup(body)
    msgs = fixed.get('messages') if isinstance(fixed, dict) else None
    if isinstance(msgs, list):
        for m in msgs:
            if isinstance(m, dict) and m.get('role') == 'assistant':
                c = m.get('content')
                if c is None or (isinstance(c, str) and not c.strip()):
                    m['content'] = ' '
                    changed = True
    return json.dumps(fixed, ensure_ascii=False, separators=(',', ':')).encode('utf-8') if changed else raw


def should_fix(url, content_type, body):
    """only a chat-completions JSON body is ours; an upload, a GET or another endpoint is not touched."""
    return bool(body) and 'chat/completions' in str(url or '') and 'json' in str(content_type or '').lower()


def fix_request(request):
    """rewrite ONE httpx-style request in place; True when the body changed. Never raises: a body we cannot read goes out
    as Hermes built it."""
    try:
        if not should_fix(getattr(request, 'url', ''), (getattr(request, 'headers', None) or {}).get('content-type'),
                          getattr(request, 'content', b'')):
            return False
        old = request.content
        new = fix_body(old)
        if not new or new == old:
            return False
        request._content = new
        try:
            import httpx
            request.stream = httpx.ByteStream(new)     # what Client.send actually writes
        except Exception:                  # noqa: BLE001 (a runtime without httpx keeps the old stream)
            pass
        try:
            request.headers['content-length'] = str(len(new))
        except Exception:                  # noqa: BLE001 (a missing header never stops the fix)
            pass
        return True
    except Exception:                      # noqa: BLE001 (the gateways' own 400 stays the visible fault)
        return False


def install():
    """patch httpx's send, sync and async, once; a runtime without httpx (the kit's system python) is a no-op."""
    try:
        import httpx
    except ImportError:
        return False
    if getattr(httpx.Client, '_b4l_bodyfix', False):
        return True
    send = httpx.Client.send

    def _send(self, request, *a, **kw):
        fix_request(request)
        return send(self, request, *a, **kw)

    httpx.Client.send = _send
    httpx.Client._b4l_bodyfix = True
    try:
        asend = httpx.AsyncClient.send

        async def _asend(self, request, *a, **kw):
            fix_request(request)
            return await asend(self, request, *a, **kw)

        httpx.AsyncClient.send = _asend
        httpx.AsyncClient._b4l_bodyfix = True
    except AttributeError:
        pass
    return True


def selftest():
    import types
    fails, count = [], [0]

    def t(ok, what):
        count[0] += 1
        if not ok:
            fails.append(what)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what), flush=True)

    dup = (b'{"model":"m","messages":[{"role":"user","content":"hi"},{"role":"assistant","content":"",'
           b'"reasoning_content":"first","reasoning_content":"second"}]}')
    out = fix_body(dup)
    got = json.loads(out.decode('utf-8'))
    t(got['messages'][1].get('reasoning_content') == 'second' and got['messages'][1].get('content') == ' ',
      'a duplicate reasoning_content key is collapsed (last wins) and an empty assistant content gets one space')
    clean = b'{"model":"m","messages":[{"role":"user","content":"hi"}]}'
    spaced = b'{"model": "m", "messages": [{"role": "user", "content": "hi"}]}'
    t(fix_body(clean) == clean and fix_body(spaced) == spaced,
      'a clean body is not rewritten, even when its JSON spacing differs')
    t(fix_body(b'not json') == b'not json' and fix_body(b'') == b'', 'a non-JSON body goes out as it came in')

    def req(url, ctype, body):
        return types.SimpleNamespace(url=url, content=body, _content=body, headers={'content-type': ctype})

    r = req('https://inference-api.nousresearch.com/v1/chat/completions', 'application/json', dup)
    t(fix_request(r) and json.loads(r._content.decode('utf-8'))['messages'][1]['content'] == ' '
      and r.headers.get('content-length') == str(len(r._content)),
      'fix_request rewrites a chat-completions body before it is sent, and keeps content-length in step')
    r2 = req('https://inference-api.nousresearch.com/v1/models', 'application/json', dup)
    t(not fix_request(r2) and r2._content == dup, 'another endpoint is not touched')
    r3 = req('https://x/chat/completions', 'multipart/form-data', dup)
    t(not fix_request(r3) and r3._content == dup, 'a non-JSON upload is not touched')
    print('BODYFIX SELFTEST: %d of %d' % (count[0] - len(fails), count[0]))
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(selftest() if '--selftest' in sys.argv[1:] else install())
