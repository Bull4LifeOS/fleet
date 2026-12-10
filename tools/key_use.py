"""key_use.py - every model key the fleet holds, with its calls of the last 24 h, or why it has none (KEY-AUDIT-1208).

REUSE-CHECKED: agent_calls.py counts the calls (the laptop's and the desktop's seats, the phones) under public key NAMES;
the CC's key_registry classes each name; the names map and engine's usage.json list the keys that exist. key_day.py read
two logs that ended 11-14 and 11-23 and printed an empty table: this replaces it. Names only, never a value.

    python -X utf8 -B tools/key_use.py             the table
    python -X utf8 -B tools/key_use.py --publish   and the hub's key-use.json
"""
import json
import os
import sys
import time

HOME = os.path.expanduser('~')
CALLS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_calls.json')
USAGE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'router_home', 'usage', 'usage.json')
NAMES = os.path.join(HOME, '.b4l_key_names_map.json')


def _json(path):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f) or {}
    except (OSError, ValueError):
        return {}


def classify(name):
    try:
        sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
        import key_registry
        return key_registry.classify(name)
    except Exception:                                       # noqa: BLE001 - no registry: the class is not known
        return 'unknown', 'key_registry not read'


def table(calls, usage, names, classify=classify, now=None):
    """one row a key NAME that exists or was called: calls and agents of the calls file, else why none"""
    used, nameless = {}, {}
    now = time.time() if now is None else now
    since = time.strftime('%Y-%m-%dT%H', time.gmtime(max(0, now - 23 * 3600)))
    for r in calls.get('rows') or []:
        if r.get('hour') and str(r['hour']) < since:        # a row kept from an unreachable desktop can be days old
            continue
        k = str(r.get('key') or '')
        if k:
            u = used.setdefault(k, [0, set()])
            u[0] += r.get('requests') or 0
            u[1].add(str(r.get('agent')))
        else:
            p = str(r.get('provider') or '?')
            nameless[p] = nameless.get(p, 0) + (r.get('requests') or 0)
    held = usage.get('keys') or {}
    known = set(held) | {str(r.get('new')) for r in names.get('names') or [] if r.get('new')}
    rows = []
    for k in sorted(known | set(used)):
        cls, note = ('login', 'a subscription login, not a key') if k.startswith('claude-login') else classify(k)
        n, agents = used.get(k, [0, set()])
        why = ''
        if not n:
            why = ('%s: %s' % (cls, note)) if cls not in ('free', 'paid') else 'IDLE: no call in 24 h'
        rows.append({'key': k, 'provider': (held.get(k) or {}).get('provider') or '', 'class': cls, 'calls_24h': n,
                     'agents': sorted(agents), 'why': why})
    return {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'calls_at': calls.get('at'), 'keys': rows,
            'calls_with_no_key_name': nameless}


def day_calls(day=None, path=None):
    """{key NAME: requests} of one UTC day from the call file; '' = a call whose log names no key; the paid logins are left out"""
    day = day or time.strftime('%Y-%m-%d', time.gmtime())
    out = {}
    for r in _json(path or CALLS).get('rows') or []:
        k = str(r.get('key') or '')
        if str(r.get('hour') or '').startswith(day) and not k.startswith('claude-login'):
            out[k] = out.get(k, 0) + (r.get('requests') or 0)
    return out


def lines(t):
    out = ['%-24s %-9s %7d  %s' % (r['key'], r['class'], r['calls_24h'], r['why'] or ', '.join(r['agents'])) for r in t['keys']]
    if t['calls_with_no_key_name']:
        out.append('calls whose log names no key: %s' % ', '.join('%s %d' % kv for kv in sorted(t['calls_with_no_key_name'].items())))
    return out


def main(argv, hub=None):
    t = table(_json(CALLS), _json(USAGE), _json(NAMES))
    print('\n'.join(lines(t)))
    if '--publish' in argv:
        if hub is None:
            sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
            import cc
            hub = cc.Hub('engine_helper')
        hub.call('/api/artifacts', {'slug': 'key-use', 'type': 'data', 'ext': 'json', 'history': False,
                                    'title': 'key use, last 24 h', 'body': json.dumps(t, indent=1)})
        print('published key-use.json')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
