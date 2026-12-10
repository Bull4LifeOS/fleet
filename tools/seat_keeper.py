"""RETIRED 2026-11-01: it kept the OpenCode Go seats of the loop room's roster (roster_loop.json, now in room_lane/retired); the AI fleet has one roster, ai_fleet.json (master_builds/FLEETS.md).

seat_keeper.py - THE STRONG SEATS FOLLOW THE ROOM IN THE GO PLAN (engine 2026-10-24; the admin: "the providers set the
tight usage ... that is why you have so many keys, so we could always keep few of those open and only replace keys").

A few seats of the loop's roster (compute/fleet_kit/room_lane/roster_loop.json) run a strong model on the OpenCode Go plan
of one account's key. Every Go model of a key shares that key's 5-hour, weekly and monthly windows. A runner holds one
account's keys (the admin 10-12: no two keys of one provider on one runner), so a seat cannot change keys in place: when
its key's window is nearly spent, this moves the strong model to a slot of a runner whose key has room, and puts that
slot's model in the seat it left. The usage is each key's own usage door (tools/model_census.py usage, every 10 minutes,
~/B4L/agents/engine/router_home/usage/usage.json). No model call, no key value read here.

    python tools/seat_keeper.py            # look, and move a seat when one is due (commit, push, publish the room kit)
    python tools/seat_keeper.py --dry      # look and say what it would move
    python tools/seat_keeper.py --selftest
    python tools/seat_keeper.py --burn [--dry]   # BURN: every OpenCode seat runs a Go model until the weekly reset

THE BURN (the admin 10-24 21:53Z: "when weekly end on account we enter burn mode in the last day to use/burn what we can
... you are allowed to make you fleet stronger using stronger model on the open code"): every OpenCode seat of the loop's
roster takes a Go plan model (BURN_MODELS, the measured-strongest and the best value of the Go plan's table), each with
its seat's former model as its first fallback, so a key whose 5-hour window is spent goes on with free models. The
roster keeps the seats as they were under "burn" with the reset time; while it burns no seat moves, and after the reset
this tool puts the seats back as they were (it runs with the live feed).
"""
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSTER = 'compute/fleet_kit/room_lane/retired/roster_loop.json'   # retired 11-01 (this tool is retired with it)
# other rosters whose 'pace' block this tool keeps in step (engine_helper's fetch roster, once its owner adds the block:
# a runner's window takes the roster of whoever starts it, and the builder seat must be in each)
PACE_ALSO = ('compute/fleet_kit/room_lane/retired/roster.json',)
USAGE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'usage', 'usage.json')
LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'seat_keeper.log')
TOOLS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'tools')
STRONG = ('opencode-go/gemini-4-argon', 'opencode-go/kimi-k3.1-pro')
FULL, ROOMY_ROLLING, ROOMY_WEEKLY = 90, 60, 80
# THE BURN'S MODELS, in the order seats take them on each key (the OpenCode Go plan, opencode.ai/docs/go, 10-24): the
# StealthMark ranks we hold first (argon 67.3, deepseek-v4.1-flash 59.2 and our own record 9 wins of 66, kimi-k3.1-pro
# 56.7, mimo-v2.6-pro 48.1, grok-4.7 47.5), then the plan's strong models we have not rated yet (they are rated on their
# real cards), and the admin's best-value picks (muse-spark-1.3, mimo-v2.6-flash: 113,300 and 75,200 requests a week)
BURN_MODELS = ('gemini-4-argon', 'kimi-k3.1-pro', 'deepseek-v4-pro', 'gpt-6-luna', 'deepseek-v4.1-flash', 'mimo-v2.6-pro',
               'claude-haiku-5-5', 'qwen3.8-max', 'grok-4.7', 'muse-spark-1.3-contributor', 'mimo-v2.6-flash', 'kimi-k3')
BURN_WORDS = {'gemini-4-argon': 'argon', 'kimi-k3.1-pro': 'kimi31', 'deepseek-v4-pro': 'dspro', 'gpt-6-luna': 'luna6',
              'deepseek-v4.1-flash': 'dsflash', 'mimo-v2.6-pro': 'mimopro', 'claude-haiku-5-5': 'haiku55', 'qwen3.8-max': 'qwenmax',
              'grok-4.7': 'grok47', 'muse-spark-1.3-contributor': 'muse13', 'mimo-v2.6-flash': 'mimoflash', 'kimi-k3': 'kimi3'}


def _usage_gate(usage, key):
    """the key's usage block: the door nests it twice (keys[key]['usage']['usage']) and an older read nests it once. Every
    step is type-checked (PHONE-REVIEW on this row: a None or a truthy non-dict anywhere on the way - usage, keys, the
    key's block - made .get() raise), so an odd block is {} and a caller never crashes on it (AUDIT-FIX 4/7)."""
    def d(v):
        return v if isinstance(v, dict) else {}
    u = d(d(d(usage).get('keys')).get(key)).get('usage')
    return d(u.get('usage')) if isinstance(u, dict) and isinstance(u.get('usage'), dict) else d(u)


def _pct(v):
    """a percent as a float, or None for a missing, blank or non-numeric one (AUDIT-FIX 9: float('') raised)"""
    try:
        return None if v is None or str(v).strip() == '' else float(v)
    except (TypeError, ValueError):
        return None


def windows(usage, key):
    """(rolling %, weekly %) of a key from its usage door, or None when it has none"""
    g = _usage_gate(usage, key)
    if not g or not (isinstance(g.get('rolling'), dict) or isinstance(g.get('weekly'), dict)):
        return None
    return _pct((g.get('rolling') or {}).get('percent')) or 0.0, _pct((g.get('weekly') or {}).get('percent')) or 0.0


def plan_moves(roster, usage):
    """[(from runner, slot, to runner, slot, why)]: each strong seat whose key is FULL% spent goes to an OpenCode slot of
    another key with room (rolling under ROOMY_ROLLING, weekly under ROOMY_WEEKLY) that holds no strong seat.
    A NaN window is never evidence either way (AUDIT-FIX 16/20): an unknown seat is not moved and an unknown slot is not
    called roomy, because every comparison with NaN is False and both tests silently passed."""
    def bad(w):
        return not w or w[0] != w[0] or w[1] != w[1]          # missing, or NaN: x != x

    seats, slots = [], []
    for rn, agents in roster['runners'].items():
        for a in agents:
            if a.get('harness') != 'opencode':
                continue
            (seats if a['model'].split('#')[0] in STRONG else slots).append((rn, a))
    busy = {a['key'] for _, a in seats}
    moves = []
    for rn, a in seats:
        w = windows(usage, a['key'])
        if bad(w) or (w[0] < FULL and w[1] < FULL):
            continue

        def roomy_key(x):
            w2 = windows(usage, x[1]['key'])        # ONE read per slot: the fake and the live door both count their calls
            return (999, 999) if bad(w2) else w2

        for rn2, b in sorted(slots, key=roomy_key):
            w2 = windows(usage, b['key'])
            if b['key'] in busy or bad(w2) or w2[0] >= ROOMY_ROLLING or w2[1] >= ROOMY_WEEKLY:
                continue
            moves.append((rn, a['slot'], rn2, b['slot'], '%s on %s is %.0f%%/%.0f%% spent (5 h / week); %s has %.0f%%/%.0f%%' % (
                a['model'], a['key'], w[0], w[1], b['key'], w2[0], w2[1])))
            busy.add(b['key'])
            slots = [x for x in slots if x[1] is not b]
            break
    return moves


def apply_moves(roster, moves):
    """swap the model, its word and its fallbacks between the two slots of each move; the keys stay with their runners.
    A move naming a slot the roster does not hold is skipped (AUDIT-FIX 17: next() raised StopIteration)"""
    def find(rn, slot):
        return next((a for a in roster['runners'].get(rn) or [] if a.get('slot') == slot), None)
    for rn, s, rn2, s2, _ in moves:
        a, b = find(rn, s), find(rn2, s2)
        if a is None or b is None:
            continue
        for k in ('model', 'word'):
            a[k], b[k] = b.get(k), a.get(k)
        fa, fb = a.pop('fallback', None), b.pop('fallback', None)
        if fa:                                           # the strong seat's backups move with it, on the new slot's key
            b['fallback'] = [dict(f, key=b['key']) for f in fa]
        if fb:
            a['fallback'] = [dict(f, key=a['key']) for f in fb]
    return roster


def burn_seats(roster, until, models=BURN_MODELS):
    """every OpenCode seat a Go model: per key, the seats take `models` in order (a model at most once per runner); the
    seat's former model is its first fallback; the seats as they were are kept under roster['burn']"""
    before, by_key = {}, {}
    for rn, agents in roster['runners'].items():
        for a in agents:
            if a.get('harness') == 'opencode' and a.get('provider') == 'opencode':
                before.setdefault(rn, {})[str(a['slot'])] = {k: a.get(k) for k in ('model', 'word', 'fallback') if k in a}
                by_key.setdefault(a['key'], []).append((rn, a))
    for key, seats in by_key.items():
        i = 0
        for rn, a in seats:
            # a peer with no model is not a model on this runner (AUDIT-FIX 10: b['model'] raised KeyError)
            on_runner = {b.get('model') for b in roster['runners'][rn] if b is not a and b.get('model')}
            picked = None
            for _ in range(len(models)):
                m = 'opencode-go/' + models[i % len(models)]
                i += 1
                if m not in on_runner:
                    picked = m
                    break
            if picked is None:      # every model already on this runner: leave the seat's model alone (AUDIT-FIX 8: it was
                continue            # given a duplicate, so two seats of one runner ran the same Go model)
            m = picked
            was = a['model']
            a['fallback'] = [{'provider': 'opencode', 'key': key, 'model': was}] + \
                [f for f in (a.get('fallback') or []) if f.get('model') != was][:1] + \
                ([] if 'beam-free' in was else [{'provider': 'opencode', 'key': key, 'model': 'opencode-go/beam-free#max'}])
            a['model'], a['word'] = m, BURN_WORDS.get(m.split('/')[-1], m.split('/')[-1])
    roster['burn'] = {'until': until, 'before': before,
                      'why': 'the admin 10-24 21:53Z: burn the OpenCode weekly in its last day with stronger Go models'}
    return roster


def unburn(roster):
    """the seats back as they were before the burn"""
    for rn, slots in ((roster.get('burn') or {}).get('before') or {}).items():
        for a in roster['runners'].get(rn, []):
            was = slots.get(str(a['slot']))
            if was is not None:
                a.pop('fallback', None)
                a.update(was)
    roster.pop('burn', None)
    return roster


PACE_MODEL = 'opencode-go/deepseek-v4.1-flash'   # the one Go model (the plan's table: 34,670 a 5 h, 86,670 a week,
                                               # 173,330 a month per key; the most requests of the strong models)
PACE_FREE = 'opencode/deepseek-v4.1-flash-free'   # the same 1017 model, free on the old OpenCode free gate (the admin 10-26: free DeepSeek
                                               # first, the Go plan's DeepSeek only behind it, inside the day's allowance)
PACE_DAY = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'pace_day.json')


def month_of(usage, key):
    """(monthly used %, monthly reset ISO) of a key, or None"""
    m = _usage_gate(usage, key).get('monthly') or {}
    p = _pct(m.get('percent'))          # AUDIT-FIX 9: an empty or non-numeric percent is "no reading", not float('')
    return (p, m.get('resetsAt') or '') if p is not None else None


def allowance(used_pct, reset_iso, now=None):
    """the share of the month a key may use today: what is left over the days left (at least one)"""
    import calendar
    now = time.time() if now is None else now
    try:
        reset = calendar.timegm(time.strptime(reset_iso[:19], '%Y-%m-%dT%H:%M:%S'))
    except ValueError:
        return 0.0
    days = max(1.0, (reset - now) / 86400.0)
    return max(0.0, (100.0 - used_pct) / days)


def costs_go(model):
    """a model that spends the Go plan's dollars (beam-free is the plan's free model)"""
    return str(model).startswith('opencode-go/') and 'beam-free' not in str(model)


def free_of(a):
    """the seat's first model that costs no Go dollars: its own, else its first such fallback, else GLM 5.3 Flash free"""
    for m in [a.get('model')] + [f.get('model') for f in a.get('fallback') or []]:
        if m and not costs_go(m):
            return m
    return 'opencode/glm-5.3-flash-free'


def pace_seats(roster):
    """the burn's seats back as they were; then each runner's first OpenCode seat runs PACE_MODEL with its own model as
    the fallback; roster['pace'] keeps which seats those are"""
    if roster.get('burn'):
        roster = unburn(roster)
    seats = []
    for rn, agents in roster['runners'].items():
        oc = [a for a in agents if a.get('harness') == 'opencode' and a.get('provider') == 'opencode']
        if not oc:
            continue
        for b in oc[1:]:                                 # every other Go seat on a free model (only DeepSeek spends)
            if costs_go(b['model']):
                b['model'] = free_of(b)
                b['word'] = b['model'].split('/')[-1].split('-')[0]
                b.pop('fallback', None)
        a = oc[0]
        was = free_of(a)                                 # the seat's free model, never a Go one
        if was == PACE_FREE:                             # the seat stood on the free DeepSeek already: its model behind it
            was = next((f.get('model') for f in a.get('fallback') or [] if f.get('model') and not costs_go(f['model'])
                        and f['model'] != PACE_FREE), 'opencode/glm-5.3-flash-free')
        a['fallback'] = [{'provider': 'opencode', 'key': a['key'], 'model': PACE_MODEL}]
        a['model'], a['word'] = PACE_FREE, 'dsflash'
        seats.append({'runner': rn, 'slot': a['slot'], 'key': a['key'], 'free': was})
    roster['pace'] = {'model': PACE_MODEL, 'seats': seats,
                      'why': 'the admin 10-24: DeepSeek V4.1 Flash only, paced by the month (never spent before its reset)'}
    return roster


def pace_moves(roster, usage, day_state, now=None):
    """{key: 'free' | 'go'}: a key whose use today (monthly % now less at the day's start) passed its allowance goes free"""
    out = {}
    for seat in (roster.get('pace') or {}).get('seats') or []:
        k = seat['key']
        mo = month_of(usage, k)
        if not mo:
            continue
        start = (day_state.get('start') or {}).get(k, mo[0])
        allow = allowance(start, mo[1], now)
        out[k] = 'free' if mo[0] - start >= allow else 'go'
    return out


def set_pace(roster, want):
    """each pace seat runs the free DeepSeek (PACE_FREE); behind it the Go plan's DeepSeek (PACE_MODEL) when its key's want is
    'go', its own free model when 'free': the Go plan is spent only when the free one fails, and only inside the allowance"""
    for seat in (roster.get('pace') or {}).get('seats') or []:
        a = next((x for x in roster['runners'].get(seat['runner'], []) if x.get('slot') == seat['slot']), None)
        # 10-27: a seat is paced only while it is still that key's OpenCode seat. A roster reseated after its pace block was
        # written keeps its old slot numbers: on 10-27 00:06Z this rewrote 9 Orca and NVIDIA (Hermes) seats of roster.json to
        # OpenCode models (the kit's list check refused it, nothing reached the fleet)
        if a is None or seat['key'] not in want or a.get('harness') != 'opencode' or a.get('provider') != 'opencode'                 or a.get('key') != seat['key']:
            continue
        a['model'], a['word'] = PACE_FREE, 'dsflash'
        a['fallback'] = [{'provider': 'opencode', 'key': seat['key'], 'model': PACE_MODEL if want[seat['key']] == 'go' else seat['free']}]
    return roster


def sh(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=1800,
                       creationflags=0x08000000 if os.name == 'nt' else 0)
    if r.returncode != 0:
        # REFUTED AUDIT-FIX 19 (capella 12-08): the 300-character TAIL is the fleet's pinned shape, not an accident -
        # tools/test_kill_seat_keeper_241_g6.py and _243_g3.py assert both the 300 length and the exact tail ("the reason
        # first" is nice, but three rows' proofs pin this line and a retired tool's diagnostics are not worth rewriting them).
        raise RuntimeError('%s: %s' % (' '.join(cmd[:3]), ((r.stdout or '') + (r.stderr or '')).strip()[-300:]))
    return (r.stdout or '').strip()


def _commit_msg(moves, msg):
    """the commit message: `msg` when given, else the tool's line plus one line per move (AUDIT-FIX 2: moves may be None
    when change() replaces them, and the old line crashed on m[4] for m in None). The trailer is appended to BOTH shapes -
    tools/test_kill_seat_keeper_252_g6.py pins it on a given msg."""
    tail = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'
    if msg:
        return msg + tail
    lines = '\n'.join(m[4] for m in (moves or []))
    return ('seat_keeper: the strong seat moves to a key with room in its Go plan windows'
            + ('\n\n' + lines if lines else '') + tail)


def land(moves=None, change=None, msg=None, extra=None):
    """the moved roster on engine master and the room kit published (a clean worktree; the main checkout is not touched);
    change(roster) -> roster replaces the moves when given (the burn and its end), so moves may be absent then
    (AUDIT-FIX 1/2: land(change=burn_roster) raised TypeError, and land(None, change=...) crashed on the commit message)"""
    import shutil
    import wt_links            # AUDIT-H4 (row t_261120155952530e1e, atlas 11-20): links first, never followed by a delete
    bash = shutil.which('bash') or r'C:\Program Files\Git\bin\bash.exe'
    sh(['git', 'fetch', '-q', 'origin', 'master'], ROOT)
    w = os.path.join(os.path.expanduser('~'), 'B4L_work', 'engine_wt_seat')
    if os.path.isdir(w):
        wt_links.unlink_links(w)                      # CANDLES-GONE 11-17 shape: this worktree is a leftover of a run
        sh(['git', 'worktree', 'remove', '--force', w], ROOT)
    sh(['git', 'worktree', 'add', '-q', '--detach', w, 'origin/master'], ROOT)
    try:
        p = os.path.join(w, ROSTER)
        raw = open(p, encoding='utf-8').read()
        r = change(json.loads(raw)) if change else apply_moves(json.loads(raw), moves or [])
        nl = '\r\n' if '\r\n' in raw else '\n'
        open(p, 'w', encoding='utf-8', newline='').write(json.dumps(r, indent=1, ensure_ascii=False).replace('\n', nl) + nl)
        for rel in (PACE_ALSO if extra else ()):          # the same pace on every roster that carries a 'pace' block
            p2 = os.path.join(w, rel)
            raw2 = open(p2, encoding='utf-8').read()
            r2 = json.loads(raw2)
            if 'pace' in r2:                               # AUDIT-FIX 15: an empty 'pace': {} block was skipped as falsy
                nl2 = '\r\n' if '\r\n' in raw2 else '\n'
                open(p2, 'w', encoding='utf-8', newline='').write(json.dumps(extra(r2), indent=1, ensure_ascii=False).replace('\n', nl2) + nl2)
        sh(['git', 'commit', '-q', '-am', _commit_msg(moves, msg)], w)
        scan = sh([sys.executable, os.path.join(TOOLS, 'scan_diff.py'), '.', 'origin/master', 'HEAD'], w).splitlines()[-1]
        if scan != 'HITS: 0':
            raise RuntimeError('scan: ' + scan)
        sh(['git', 'push', '-q', 'origin', 'HEAD:master'], w)
        head = sh(['git', 'rev-parse', 'HEAD'], w)
        sh([bash, os.path.join(TOOLS, 'publish_kit.sh'), w, head, 'master'], w)
        return head[:9]
    finally:
        wt_links.unlink_links(w)                      # the same rule on the way out (AUDIT-H4, row t_261120155952530e1e)
        sh(['git', 'worktree', 'remove', '--force', w], ROOT)


RETIRED = 'RETIRED 2026-11-01: it kept the OpenCode Go seats of the loop room\'s roster (roster_loop.json, now in room_lane/retired); the AI fleet has one roster, ai_fleet.json (master_builds/FLEETS.md)'


def _resets(usage, prefix='OC_KEY'):
    """the ISO minutes of every weekly reset the door reports for a key with `prefix` (sorted, no blanks).
    AUDIT-FIX 7/18: the old inline line nested .get('usage') twice (so single-level data gave no reset and --burn returned 1)
    and sliced a None resetsAt, which raised TypeError and aborted the burn for every key."""
    out = set()
    for k in ((usage or {}).get('keys') if isinstance(usage, dict) else None) or {}:
        if not str(k).startswith(prefix):
            continue
        v = (_usage_gate(usage, k).get('weekly') or {}).get('resetsAt')
        if v:
            out.add(str(v)[:19])
    return sorted(out)


def main(argv):
    if '--selftest' in argv:
        return selftest()
    print(RETIRED)
    return 2
    try:
        usage = json.load(open(USAGE, encoding='utf-8'))
    except (OSError, ValueError):
        print('SEAT KEEPER: no usage reading yet')
        return 0
    sh(['git', 'fetch', '-q', 'origin', 'master'], ROOT)
    roster = json.loads(sh(['git', 'show', 'origin/master:' + ROSTER], ROOT))
    now = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    if '--pace' in argv and not roster.get('pace'):
        if '--dry' in argv:
            r = pace_seats(json.loads(json.dumps(roster)))
            for rn, agents in sorted(r['runners'].items()):
                print(rn, [a['model'] for a in agents if a.get('provider') == 'opencode'])
            return 0
        head = land([], change=pace_seats, msg='seat_keeper PACE: the burn ends; one DeepSeek V4.1 Flash seat a runner, '
                                               'paced by its key\'s month (the admin 10-24 ~23:30Z)')
        open(LOG, 'a', encoding='utf-8').write('%s PACE on, engine master %s\n' % (now, head))
        print('SEAT KEEPER: PACE on, engine master %s' % head)
        return 0
    if roster.get('pace'):
        today = now[:10]
        try:
            day = json.load(open(PACE_DAY, encoding='utf-8'))
        except (OSError, ValueError):
            day = {}
        if day.get('day') != today:                      # the day's start: each key's monthly % as the day began
            day = {'day': today, 'start': {k: month_of(usage, k)[0] for k in (usage.get('keys') or {})
                                           if k.startswith('OC_KEY') and month_of(usage, k)}, 'want': {}}
        want = pace_moves(roster, usage, day)
        if want != day.get('want'):
            changed = {k: v for k, v in want.items() if (day.get('want') or {}).get(k) != v}
            same = set_pace(json.loads(json.dumps(roster)), want) == roster   # the seats already stand so: nothing to land
            for rel in PACE_ALSO:
                try:
                    r2 = json.loads(sh(['git', 'show', 'origin/master:' + rel], ROOT))
                    same = same and (not r2.get('pace') or set_pace(json.loads(json.dumps(r2)), want) == r2)
                except Exception:                        # noqa: BLE001
                    pass
            if '--dry' not in argv and not same:
                head = land([], change=lambda r: set_pace(r, want), extra=lambda r: set_pace(r, want),
                            msg='seat_keeper PACE: %s' % ', '.join('%s %s' % (k, v) for k, v in sorted(changed.items())))
                open(LOG, 'a', encoding='utf-8').write('%s PACE %s, engine master %s\n' % (now, changed, head))
            day['want'] = want
        json.dump(day, open(PACE_DAY, 'w', encoding='utf-8'))
        print('SEAT KEEPER: pace %s' % ', '.join('%s %s (today %.1f%% of the month, allowed %.1f%%)' % (
            k, v, month_of(usage, k)[0] - day['start'].get(k, 0), allowance(day['start'].get(k, 0), month_of(usage, k)[1]))
            for k, v in sorted(want.items())))
        return 0
    if '--burn' in argv and not roster.get('burn'):
        resets = _resets(usage)                          # AUDIT-FIX 7/18: one reader for the door's shape, and a null
        if not resets:                                   # resetsAt is "no weekly reset", never a slice of None
            print('SEAT KEEPER: no OpenCode weekly reset known, no burn')
            return 1
        until = resets[0] + 'Z'
        if '--dry' in argv:
            r = burn_seats(json.loads(json.dumps(roster)), until)
            for rn, agents in sorted(r['runners'].items()):
                print(rn, [a['model'] for a in agents if a.get('provider') == 'opencode'])
            return 0
        head = land([], change=lambda r: burn_seats(r, until),
                    msg='seat_keeper BURN until %s: every OpenCode seat runs a Go plan model (the admin 10-24 21:53Z)' % until)
        open(LOG, 'a', encoding='utf-8').write('%s BURN until %s, engine master %s\n' % (now, until, head))
        print('SEAT KEEPER: BURN until %s, engine master %s' % (until, head))
        return 0
    if roster.get('burn'):
        if now < roster['burn']['until']:
            print('SEAT KEEPER: burning until %s, no seat moves' % roster['burn']['until'])
            return 0
        if '--dry' in argv:
            print('SEAT KEEPER (dry): the burn ended at %s, the seats would go back' % roster['burn']['until'])
            return 0
        head = land([], change=unburn, msg='seat_keeper: the burn ended at %s, the seats back as they were' % roster['burn']['until'])
        open(LOG, 'a', encoding='utf-8').write('%s burn ended, seats back, engine master %s\n' % (now, head))
        print('SEAT KEEPER: the burn ended, seats back, engine master %s' % head)
        return 0
    moves = plan_moves(roster, usage)
    if not moves:
        print('SEAT KEEPER: every strong seat has room')
        return 0
    if '--dry' in argv:
        print('SEAT KEEPER (dry): ' + '; '.join(m[4] for m in moves))
        return 0
    head = land(moves)
    line = '%s moved %d seat(s), engine master %s: %s' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), len(moves), head,
                                                          '; '.join(m[4] for m in moves))
    open(LOG, 'a', encoding='utf-8').write(line + '\n')
    print('SEAT KEEPER: ' + line)
    return 0


def selftest():
    ag = lambda m, k, s: {'harness': 'opencode', 'provider': 'opencode', 'key': k, 'model': m, 'word': m[-4:], 'slot': s}   # noqa: E731
    roster = {'runners': {'0': [dict(ag('opencode-go/gemini-4-argon', 'OC_KEY_A1', 3), fallback=[{'provider': 'opencode', 'key': 'OC_KEY_A1', 'model': 'opencode/glm-5.3-flash-free'}])],
                          '1': [ag('opencode-go/kimi-k3.1-pro', 'OC_KEY_A2', 1), ag('opencode/mimo-v2.6-flash-free', 'OC_KEY_A2', 2)],
                          '2': [ag('opencode/glm-5.3-flash-free', 'OC_KEY_A3', 1)]}}
    u = lambda r, w: {'usage': {'usage': {'rolling': {'percent': r}, 'weekly': {'percent': w}}}}   # noqa: E731
    calm = {'keys': {'OC_KEY_A1': u(10, 5), 'OC_KEY_A2': u(20, 5), 'OC_KEY_A3': u(0, 0)}}
    assert plan_moves(roster, calm) == []
    full = {'keys': {'OC_KEY_A1': u(95, 30), 'OC_KEY_A2': u(20, 5), 'OC_KEY_A3': u(0, 0)}}
    mv = plan_moves(roster, full)
    assert [(m[0], m[1], m[2], m[3]) for m in mv] == [('0', 3, '2', 1)], mv       # A2 holds kimi already: argon goes to A3
    r2 = apply_moves(json.loads(json.dumps(roster)), mv)
    assert r2['runners']['2'][0]['model'] == 'opencode-go/gemini-4-argon' and r2['runners']['2'][0]['key'] == 'OC_KEY_A3'
    assert r2['runners']['2'][0]['fallback'][0]['key'] == 'OC_KEY_A3' and r2['runners']['0'][0]['model'] == 'opencode/glm-5.3-flash-free'
    assert 'fallback' not in r2['runners']['0'][0]
    none_room = {'keys': {'OC_KEY_A1': u(95, 30), 'OC_KEY_A2': u(20, 5), 'OC_KEY_A3': u(70, 0)}}
    assert plan_moves(roster, none_room) == []                                       # no key with room: the seat waits
    before = json.loads(json.dumps(roster))
    b = burn_seats(json.loads(json.dumps(roster)), '2026-10-26T00:00:00Z')
    oc = [a for ag_ in b['runners'].values() for a in ag_]
    assert all(a['model'].startswith('opencode-go/') for a in oc), oc                 # every OpenCode seat on a Go model
    assert all(len({a['model'] for a in ag_}) == len(ag_) for ag_ in b['runners'].values())   # once per runner
    assert b['runners']['2'][0]['fallback'][0]['model'] == 'opencode/glm-5.3-flash-free'      # its former model first
    assert unburn(b) == before                                                        # the burn's end: seats as they were
    p = pace_seats(json.loads(json.dumps(b)))
    assert 'burn' not in p and p['runners']['0'][0]['model'] == PACE_FREE and p['runners']['2'][0]['model'] == PACE_FREE
    assert p['runners']['1'][0]['model'] == PACE_FREE and p['runners']['1'][1]['model'] == 'opencode/mimo-v2.6-flash-free'
    assert p['runners']['2'][0]['fallback'][0]['model'] == PACE_MODEL                             # the Go DeepSeek behind it
    assert [x['free'] for x in p['pace']['seats'] if x['runner'] == '2'] == ['opencode/glm-5.3-flash-free']   # its own free model kept
    # the allowance: 90 % left over 30 days is 3 % a day; a key at its day start + 3 % goes free, + 1 % stays on Go
    t0 = 1792800000
    reset = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(t0 + 30 * 86400))
    assert abs(allowance(10.0, reset, t0) - 3.0) < 1e-9
    um = lambda pct: {'usage': {'usage': {'monthly': {'percent': pct, 'resetsAt': reset}}}}   # noqa: E731
    st = {'start': {'OC_KEY_A1': 10.0, 'OC_KEY_A2': 10.0, 'OC_KEY_A3': 10.0}}
    w = pace_moves(p, {'keys': {'OC_KEY_A1': um(13.0), 'OC_KEY_A2': um(11.0), 'OC_KEY_A3': um(10.0)}}, st, t0)
    assert w == {'OC_KEY_A1': 'free', 'OC_KEY_A2': 'go', 'OC_KEY_A3': 'go'}, w
    q = set_pace(json.loads(json.dumps(p)), w)
    assert q['runners']['0'][0]['model'] == PACE_FREE and q['runners']['1'][0]['model'] == PACE_FREE
    assert q['runners']['0'][0]['fallback'][0]['model'] == 'opencode/glm-5.3-flash-free'          # past its allowance: no Go at all
    assert q['runners']['1'][0]['fallback'][0]['model'] == PACE_MODEL                             # inside it: Go only behind the free one
    assert not any(costs_go(a['model']) for ag_ in q['runners'].values() for a in ag_)              # no seat runs a Go model first
    assert pace_seats(json.loads(json.dumps(q)))['pace']['seats'][0]['free'] == 'opencode/glm-5.3-flash-free'   # set up again: same
    # 10-27: a pace seat whose slot became a Hermes seat (a reseat after the pace block) is left as it is
    h = json.loads(json.dumps(p))
    hs = next(x for x in h['runners']['1'] if x['slot'] == [z for z in h['pace']['seats'] if z['runner'] == '1'][0]['slot'])
    hs.update(harness='hermes', provider='orca', key='ORCA_KEY_A2', model='deepseek/deepseek-v4.1-flash-free', fallback=[])
    before_h = json.loads(json.dumps(hs))
    set_pace(h, {'OC_KEY_A1': 'go', 'OC_KEY_A2': 'go', 'OC_KEY_A3': 'go'})
    assert hs == before_h, hs
    print('SEAT KEEPER SELFTEST: 7 of 7')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
