#!/usr/bin/env python3
"""ship_forward.py - a frozen-spec forward A/B of each ship, scored only on bars after the ship (the HLEV forward pattern,
tools/hlev_feed.py and studies/out/hlev_forward.jsonl: a spec frozen once, then judged week by week on new bars).

Every ship is chosen on history (holdout, fresh accounts, live-fan). This asks the one question history cannot answer:
does the change keep its edge on the bars that came AFTER it went live, or does it decay?

It reads the ship records directly, ~/.b4l_ship/live_change_*/route.json (vn, tag, fields {f: {before, after}}, ts), not
the ship ledger, so the two build in parallel. A V shipped as several live_change ids (V24: 1106a, 1106b) is one spec.

    python tools/ship_forward.py plan                   freeze one spec per V into studies/out/ship_forward_specs.json
    python tools/ship_forward.py send --dry [--vn V24] [--end 2026-12-07]
                                                        print the coin_hunt.send call it would make; makes no call
    python tools/ship_forward.py send [--vn V24]        the real send: only on a GitHub runner (B4L_FORWARD_ON_RUNNER=1)
    python tools/ship_forward.py read --from MARKS.json one line per V per new weekly mark to studies/out/ship_forward.jsonl

plan: a spec holds the tag, the BEFORE knobs (field: before), the AFTER knobs (field: after), ship_ts, first_monday (the
  first Monday 00:00Z strictly after ship_ts), the pre-registered rule and the fresh expectation from
  master_builds/VERSIONS.md (the row's live and candidate medians, their log-ratio, accounts better / worse). A spec is
  written once and never rewritten: a later plan only adds the Vs that are new, and leaves the file byte-identical when
  there is none.

send: one account per V opened on its first_monday, both arms on the same bars, its total marked at every Monday after
  (B4L_STAGE2_EXTRA '["--marks", "<mondays>"]', multistart_survival's own block marks). Compute runs on GitHub runners,
  never on vultr or the laptop, so a real send refuses (exit 1) unless B4L_FORWARD_ON_RUNNER=1.
  NOTE: the arms are field-level ({field: value}, as the spec froze them) and multistart_survival applies an arm as env,
  so a send wraps each arm as {'_FIELDS': {field: value}}: studies/stage2_ab.py::catalog_of writes those fields (None =
  the key removed) into a temp copy of the tag's catalog entry, the catalog the run reads, and the live catalog is only
  read (studies/arm_fields.py). Applied: WaveTrend ladder tags (wt_* core keys, tp_* lists of the same length, the fan
  keys). A field the engine does not read is REFUSED before any dispatch (the send then reports FAILED, rc 1): a name the
  tag does not hold and cannot add, and a field whose change leaves both the tag's real build_cfg output and its B4L_WT_*
  core env as they were (stage2_ab.engine_sees). Two arms with equal fields share one run; different fields go as two
  runs (BEFORE and AFTER can land on different pools), so after the send the send file's run refs are read: a FAILED ref,
  or a missing BEFORE or AFTER label, prints FAILED and returns 1 (never SENT for a half-sent pair).
  NOT delivered: the sweep tags (7 of the frozen routes: V60-V66, ADA6mSWPW .. XRP6mSWP). The RUNNER side exists
  (studies/proof_sweep.py --arm-params {tag: {arm: absolute params}} --marks --asset --tf --candle, params built by
  studies/arm_fields.sweep_arms, planted in studies/test_proof_sweep_arms.py), but this controller side does not: the
  send of a sweep V needs the bot's live sweep params as a read-only snapshot, a fleet_offload study dispatch of
  proof_sweep (as tools/proof_xrp3m.py send_sweep does) and a read of its rows' marks into MARKS.json. Until those exist a
  sweep V is reported and skipped (rc 1), nothing is sent.

read: MARKS.json is {vn: [[after_total, before_total], ...]}, one pair per Monday of the spec, in order (what the runner's
  --marks rows reduce to). Each new week appends {vn, tag, weeks, logratios, cum_logratio, better, worse, verdict, at}.
  Simulated ratios only: no total itself, no fund word, no account; every line passes ship_route.forbidden() (imported
  read-only) or nothing is written.

verdict (pure, the rule below): under MIN_WEEKS weeks TOO_EARLY; worse >= better, or the cumulative forward log-ratio
  under KEEP_FRAC x the fresh log-ratio, DECAY; otherwise KEEPING.
"""
import argparse
import contextlib
import datetime as dt
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# PRE-REGISTERED (engine 11-06, before any forward week was read): the decay rule. Never tune these on forward results;
# a change is a new rule with its own date, and the specs already frozen keep the rule they were frozen with.
MIN_WEEKS = 4          # fewer weekly marks than this: too early to call
KEEP_FRAC = 0.25       # the forward edge must keep at least a quarter of the fresh edge (in log-ratio) to be KEEPING

SCHEMA = 'b4l.ship_forward/1'
WEEK = dt.timedelta(days=7)


def ship_dir():
    return os.path.expanduser(os.environ.get('B4L_SHIP_DIR') or '~/.b4l_ship')


def out_dir():
    return os.environ.get('B4L_FORWARD_OUT') or os.path.join(ROOT, 'studies', 'out')


def specs_path():
    return os.path.join(out_dir(), 'ship_forward_specs.json')


def log_path():
    return os.path.join(out_dir(), 'ship_forward.jsonl')


def versions_path():
    return os.environ.get('B4L_VERSIONS_MD') or os.path.join(ROOT, 'master_builds', 'VERSIONS.md')


def _t(s):
    """'2026-11-06T00:47Z', '2026-11-06T00:47:12Z', '2026-12-07' or a date/datetime -> aware UTC datetime.
    Aware datetimes are converted TO UTC (not returned unchanged): '2026-11-06T02:47+02:00' -> 00:47 UTC."""
    if isinstance(s, dt.datetime):
        return s.astimezone(dt.timezone.utc) if s.tzinfo else s.replace(tzinfo=dt.timezone.utc)
    if isinstance(s, dt.date):
        return dt.datetime(s.year, s.month, s.day, tzinfo=dt.timezone.utc)
    txt = str(s).strip().replace('Z', '+00:00')
    for fmt in (None, '%Y-%m-%dT%H:%M%z', '%Y-%m-%d'):
        try:
            t = dt.datetime.fromisoformat(txt) if fmt is None else dt.datetime.strptime(txt, fmt)
            break
        except ValueError:
            t = None
    if t is None:
        raise ValueError('not a time: %r' % (s,))
    return t.astimezone(dt.timezone.utc) if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def first_monday(ship_ts):
    """the first Monday 00:00Z strictly after ship_ts (a ship on a Monday, even at 00:00Z, waits for the next one)"""
    d = _t(ship_ts).astimezone(dt.timezone.utc).date()
    m = d + dt.timedelta(days=7 - d.weekday())
    return dt.datetime(m.year, m.month, m.day, tzinfo=dt.timezone.utc)


def marks(ship_ts, candle_end):
    """the weekly marks: every Monday from first_monday(ship_ts) through candle_end, 7 days apart, as 'YYYY-MM-DD'"""
    m, end, out = first_monday(ship_ts), _t(candle_end), []
    while m <= end:
        out.append(m.strftime('%Y-%m-%d'))
        m += WEEK
    return out


def mark_reached(day, last):
    """FAKE-MARK + FORWARD-CHAIN-FIXES finding 5 (mira 11-26): a Monday mark (00:00 of `day`) is a real reading only when the run's
    bars reach the END of the day before it. `last` is the last bar ('YYYY-MM-DD HH:MM[...]'): it must be at or after Sunday 23:00
    (a 26 m bar opens by 23:34), so a tail at Sunday 00:00 with the rest of Sunday absent no longer passes for Monday 00:00. A
    date-only `last` is compared by date (its hour is not known). No last bar known: True, the caller decides what unknown means.
    (pure)"""
    if not last:
        return True
    try:
        prev = (dt.date.fromisoformat(str(day)[:10]) - dt.timedelta(days=1)).isoformat()
    except ValueError:
        return True
    last = str(last).replace('T', ' ')
    if len(last) < 16:
        return last[:10] >= prev
    return last[:16] >= prev + ' 23:00'


def score(pairs):
    """weekly (after_total, before_total) pairs of one account -> (weekly log-ratios, cumulative, better, worse).
    Both arms open equal, so week i's log-ratio is ln(a_i/b_i) - ln(a_(i-1)/b_(i-1)) and they sum to ln(a_last/b_last)."""
    prev, out = 0.0, []
    for a, b in pairs:
        cur = math.log(float(a) / float(b))
        out.append(cur - prev)
        prev = cur
    return out, prev, sum(1 for x in out if x > 0), sum(1 for x in out if x < 0)


def verdict(marks, fresh_logratio, rule=None):
    """the pre-registered rule on weekly (after_total, before_total) pairs; pure. fresh_logratio None counts as 0.
    FORWARD-CHAIN-FIXES finding 4 (mira 11-26): the first pair is the opening Monday (both arms equal, a zero baseline), so
    `min_weeks` WEEKS have run only at min_weeks + 1 pairs; the fourth pair used to speak after three elapsed weeks while the
    meter's old_enough (first Monday + min_weeks weeks) said Dec 7 for a Nov 9 opening and the verdict came Nov 30. `rule` is
    the spec's own frozen {'min_weeks', 'keep_frac'}; a field it lacks falls back to this module's registered default."""
    rule = rule or {}
    min_weeks = int(MIN_WEEKS if rule.get('min_weeks') is None else rule.get('min_weeks'))
    keep_frac = float(rule['keep_frac']) if rule.get('keep_frac') is not None else KEEP_FRAC
    if len(marks) - 1 < min_weeks:
        return 'TOO_EARLY'
    _, cum, better, worse = score(marks)
    if worse >= better or cum < keep_frac * float(fresh_logratio or 0.0):
        return 'DECAY'
    return 'KEEPING'


# --- the ship records -------------------------------------------------------------------------------------------------

def routes(root=None, bad=None):
    """{vn: {'vn', 'tag', 'fields': {f: {before, after}}, 'ts', 'ships', 'knob'}} from every live_change_*/route.json.
    A V written beside several ship ids (one per field) is merged; its ts is the earliest. A route.json that cannot be read
    is skipped and its ship id appended to `bad` (the caller names it; H3b)."""
    root = root or ship_dir()
    out = {}
    try:
        names = sorted(n for n in os.listdir(root) if n.startswith('live_change_'))
    except OSError:
        names = []
    for n in names:
        try:
            r = json.load(open(os.path.join(root, n, 'route.json'), encoding='utf-8'))
        except (OSError, ValueError):
            if bad is not None:
                bad.append(n)
            continue
        vn, tag, ts = r.get('vn'), r.get('tag'), r.get('ts')
        if not vn or not tag or ts is None or ts == '':     # only a MISSING stamp; a 0 is a value (AUDIT-FIX t_26120318251990ce4b)
            continue
        try:
            stamp = _t(ts)                                  # a stamp _t cannot read is a bad route: named, never a crash
        except ValueError:
            if bad is not None:
                bad.append(n)
            continue
        e = out.setdefault(vn, {'vn': vn, 'tag': tag, 'fields': {}, 'ts': ts, 'ships': [], 'knob': {}})
        if stamp < _t(e['ts']):
            e['ts'] = ts
        for f, v in sorted((r.get('fields') or {}).items()):
            e['fields'][f] = {'before': v.get('before'), 'after': v.get('after')}
            if v.get('ship') and v['ship'] not in e['ships']:
                e['ships'].append(v['ship'])
        if n not in e['ships']:
            e['ships'].append(n)
        e['ships'].sort()
        e['knob'].update(r.get('knob') or {})
    return out


def _num(cell):
    m = re.match(r'\s*([-+]?\d+(?:\.\d+)?)', cell or '')
    return float(m.group(1)) if m else None


def fresh_of(vn, text):
    """the VERSIONS.md row of vn -> {'live', 'cand', 'ratio', 'logratio', 'better', 'worse'}; None when there is no row"""
    for ln in text.splitlines():
        cells = [c.strip() for c in ln.split('|')]
        if len(cells) < 8 or cells[1] != vn:
            continue
        live, cand = _num(cells[4]), _num(cells[5])
        bw = re.match(r'\s*(\d+)\s*/\s*(\d+)', cells[7])
        if not live or not cand or not (math.isfinite(live) and math.isfinite(cand)):
            return None                                     # AUDIT-FIX: 0 and a non-finite cell are not a median
        return {'live': live, 'cand': cand, 'ratio': round(cand / live, 6), 'logratio': round(math.log(cand / live), 6),
                'better': int(bw.group(1)) if bw else None, 'worse': int(bw.group(2)) if bw else None}
    return None


def spec_of(route, versions_text, now):
    f = route['fields']
    return {'vn': route['vn'], 'tag': route['tag'], 'ships': route['ships'], 'after_env': route['knob'],
            'BEFORE': {k: f[k]['before'] for k in sorted(f)}, 'AFTER': {k: f[k]['after'] for k in sorted(f)},
            'ship_ts': route['ts'], 'first_monday': first_monday(route['ts']).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'fresh': fresh_of(route['vn'], versions_text),
            'rule': {'min_weeks': MIN_WEEKS, 'keep_frac': KEEP_FRAC, 'registered': 'engine 11-06, before any forward week'},
            'frozen_at': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'schema': SCHEMA}


def load_specs(path=None):
    try:
        return json.load(open(specs_path() if path is None else path, encoding='utf-8'))   # an explicit '' is taken as given
    except (OSError, ValueError):
        return {}


def _vkey(vn):
    m = re.match(r'V(\d+)', vn)
    return (int(m.group(1)) if m else 10 ** 9, vn)


def _specs_text(doc):
    """the spec file's own text: indent=1, insertion order (the frozen files are read by eye and by diff)"""
    return json.dumps(doc, indent=1, sort_keys=False) + '\n'


def _write_specs(path, ordered):
    """the spec file written whole, through a temp name (a reader sees one version or none)"""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)                  # AUDIT-FIX: a destination whose folder is not there yet
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(_specs_text(ordered))
    os.replace(tmp, path)


def _commit_body(ordered):
    """body_of for Git.write_commit: the file as master holds it after the fast-forward, plus the specs just frozen. A spec is
    never rewritten, so a V another pass froze meanwhile is theirs and ours only join it."""
    def body(text):
        try:
            theirs = json.loads(text or '{}')
        except ValueError:
            theirs = {}
        doc = dict(theirs) if isinstance(theirs, dict) else {}
        for vn, spec in ordered.items():
            doc.setdefault(vn, spec)
        return _specs_text({vn: doc[vn] for vn in sorted(doc, key=_vkey)})
    return body


def commit_subject(new):
    """the subject Fable asked for (11-13): one spec by its own V, a batch in one commit"""
    return ('ship_forward: spec %s frozen at its mark' % new[0]) if len(new) == 1 \
        else 'ship_forward: specs %s frozen at their marks' % ', '.join(new)


def plan(now=None, path=None, dry=False, only=None, git=None):
    """freeze a spec for every V not yet frozen (only= names the Vs a mark freezes); an existing spec is never touched.
    dry: report what would be frozen and write nothing. git (autoship_adapters.Git, or a fake in a test): after the write,
    commit THAT ONE FILE by path through the chain's own study-commit helper - a forward spec is worth only what git proves
    was frozen before the forward bars existed (Fable, 11-13). A failed commit is one sentence on the pass output, never a
    failed freeze and never a failed mark: nothing is written (so the working file never trips the helper own guard) and
    the next pass freezes the same V again from the same route.
    Returns the Vs added (or, dry, the ones that would be)."""
    path = path or specs_path()
    now = now or dt.datetime.now(dt.timezone.utc)
    have = load_specs(path)
    try:
        vtext = open(versions_path(), encoding='utf-8').read()
    except OSError:
        vtext = ''
    bad = []
    rs = routes(bad=bad)
    for n in bad:
        print('ship_forward: route %s is unreadable: its ship is skipped' % n)
    new = [vn for vn in sorted(rs, key=_vkey) if vn not in have and (not only or vn in only)]
    if dry or not new:
        return new
    doc = dict(have)
    for vn in new:
        doc[vn] = spec_of(rs[vn], vtext, now)
    ordered = {vn: doc[vn] for vn in sorted(doc, key=_vkey)}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if git is None:
        _write_specs(path, ordered)
        return new
    rel = os.path.relpath(path, getattr(git, 'root', ROOT)).replace(os.sep, '/')
    if rel.startswith('..'):
        _write_specs(path, ordered)                               # a spec kept outside the checkout is written, not committed
        print('ship_forward: %s is outside the checkout: written, not committed' % path)
        return new
    try:
        # write_commit owns the write (it fast-forwards first and merges what another pass froze meanwhile), then commits
        # THIS one path and pushes; the file must be clean on disk when it is called, which is why plan does not write here
        git.write_commit(rel, _commit_body(ordered), commit_subject(new))
        print('ship_forward: %s committed (%s)' % (rel, commit_subject(new)))
    except Exception as e:                                       # noqa: BLE001 - a commit never fails a freeze
        print('ship_forward: the spec of %s is NOT committed (%s); nothing is written, the next pass freezes it again'
              % (', '.join(new), str(e)[:160]))
    return new


# --- send -------------------------------------------------------------------------------------------------------------

def tf_min(tag):
    """the tag's timeframe in minutes ('NEAR26mW_C' -> 26, 'NEAR26mSWP' -> 26), 0 for a name that carries none. The
    same shape coin_hunt.tf_of reads, taken here without importing the hunter: ship_forward must stay importable in a
    plain dispatch pass (coin_hunt imports proof_null and stage2_ab)."""
    m = re.match(r'^[A-Z]+(\d+)m(?:[TW]_C|SWP[W]?)$', str(tag or ''))
    return int(m.group(1)) if m else 0


def send_start(spec):
    """FORWARD-FIRST-MONDAY (row t_261127083304526464): the day a forward account must OPEN so its own first Monday
    earns a mark. multistart_survival records, for a mark, "the last bar at or before" it; on a grid whose bars are not
    on midnight (1440 % tf != 0 - a 26 m grid's bars sit at hh:48, measured ADA/DOGE/NEAR 26m offset to 23:48) that bar
    is Sunday 23:48, one bar BEFORE an account opened on the Monday, so the mark is never recorded: measured 0 of 878
    26m runs had a mark on their own start date, and all 7 forward versions that can never journal are 26m tags. One
    day earlier puts that bar inside the sim for every grid; a grid whose bars ARE on midnight (1m/3m/6m/9m) keeps its
    Monday untouched, so nothing that journals today moves."""
    fm = _t(spec.get('first_monday') or first_monday(spec['ship_ts'])).date()
    tf = tf_min(spec.get('tag'))
    if tf and 1440 % tf:
        return (fm - dt.timedelta(days=1)).isoformat()
    return fm.isoformat()


def call_of(spec, candle_end):
    """(tag, arms, first, last, extra) of one V's forward send: the account opens on send_start (the first Monday, or a
    day earlier on a grid whose bars are not on midnight) and is marked every Monday from the spec's own first Monday"""
    ms = marks(spec['ship_ts'], candle_end)
    first = spec['first_monday'][:10]
    arms = {'BEFORE': spec['BEFORE'], 'AFTER': spec['AFTER']}
    return spec['tag'], arms, send_start(spec), first, ['--marks', ','.join(ms)]


def half_sent(path):
    """why a send file does not hold a complete BEFORE + AFTER pair of run refs, else ''. BEFORE and AFTER with different
    fields are separate runs (separate catalogs, alternating over the pools): stage2_ab.send prints a 'FAILED: ...' ref for a
    dispatch that did not start and still exits 0, and coin_hunt.send returns the path then."""
    if sys.path[0] != HERE:
        sys.path.insert(0, HERE)
    import proof_xrp3m
    runs = proof_xrp3m.runs_of(path)
    failed = sorted(k for k, v in runs.items() if str(v).startswith('FAILED'))
    if failed:
        return 'a dispatch failed for %s' % ', '.join(failed)
    missing = sorted({'BEFORE', 'AFTER'} - {k.split('#')[0] for k in runs})
    if missing:
        return 'no run ref for %s' % ' and '.join(missing)
    return ''


# FORWARD-BARS (engine 11-23 05:5xZ, measured): every forward send of the last week was refused before one bar ran.
# Runs 96795411416-442 (05:23Z) opened their account on 2026-11-09 and marked 11-09/16/23 - on the dated candle release
# 2026-11-08 (stage2_ab.CANDLE_DAY, the newest the laptop holds; its last bar is 11-07), and with stage2_ab's default
# --min-months 12, a floor no account opened last week can meet. Each shard read 'survives 0 of 0 starts' in seconds
# (76 such runs on 11-17 too) and the forward meter never moved. Now a send marks only Mondays the release holds
# (through the day before its stamp), sends nothing - and says why - when no mark is left, and runs with no month floor
# (one account read at its weekly marks, as unseen_read's forward read does with --min-months 0).
# FORWARD-DAILY-RELEASE (engine 11-26, row t_261126163600ebf55a): the forward read trades the newest WHOLE DAILY stamp, not
# stage 2's weekly (Sunday) pin. The weekly pin was 11-22 on 11-26, so release_end was 11-21 and the 11-23 Monday mark was never
# sent: every ship's forward check ran one to two weeks late. Stage 2's own CANDLE_DAY does not change.
_SNAP = {'on': False, 'day': None}


@contextlib.contextmanager
def release_scope():
    """FORWARD-CHAIN-FIXES finding 7 (mira 11-26): one tick read the release three times (the resend check, each send's mark
    cutoff, each send's job pin), and a daily rollover between the reads could record one release and dispatch another. Inside
    this scope the release is read ONCE (on entry) and every release_day()/release_end() answers that snapshot."""
    old = dict(_SNAP)
    _SNAP.update(on=False, day=None)
    day = release_day()
    _SNAP.update(on=True, day=day)
    try:
        yield day
    finally:
        _SNAP.clear()
        _SNAP.update(old)


def release_day(directory=None):
    """the candle day a forward send trades: an operator's (or an inherited research) B4L_STAGE2_CANDLE_DAY, else the newest day
    (any weekday) whose stamps are whole for every coin (stage2_ab.local_candle_day(weekday=None)); None unread. FORWARD-CHAIN-FIXES
    finding 7: the store is read whatever the runner mode - the old non-local branch answered stage2_ab's import-time CANDLE_DAY,
    which a RESEARCH-PIN process holds at its own day (11-22 against the store's 11-26)."""
    if _SNAP['on'] and directory is None:
        return _SNAP['day']
    try:
        sys.path.insert(0, os.path.join(ROOT, 'studies'))
        import stage2_ab as _S
        pin = os.environ.get('B4L_STAGE2_CANDLE_DAY')
        if pin:
            return pin
        return _S.local_candle_day(weekday=None, directory=directory)
    except Exception:                                            # noqa: BLE001 - unread: the caller's own end, as before
        return None


def release_end():
    """the last day the candle release a send runs on holds: the day before release_day()'s stamp; None unread"""
    day = release_day()
    try:
        return (_t(day) - dt.timedelta(days=1)).strftime('%Y-%m-%d') if day else None
    except ValueError:
        return None


def send(argv_vn=None, dry=True, candle_end=None, out=print):
    specs = load_specs()
    vns = [argv_vn] if argv_vn else sorted(specs, key=_vkey)
    if argv_vn and argv_vn not in specs:
        out('ship_forward: no frozen spec for %s (run plan first)' % argv_vn)
        return 1
    # engine's word (11-13 06:14Z, DM 71757): the real send runs ON THE LAPTOP, which only DISPATCHES the BEFORE/AFTER runs
    # - the compute stays on the runners, the way coin_hunt sends already work. The old B4L_FORWARD_ON_RUNNER gate and the
    # nested runner hop are gone; the guard against a send that would compute here lives in tools/forward_week.py
    # (local_compute + the CPU/wall spend), so a direct call of this function is a dispatch like any other.
    end = candle_end or dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')
    rel = release_end()
    if rel and rel < end:                                        # FORWARD-BARS: never a mark past the bars the run holds
        end = rel
    rc = 0
    for vn in vns:
        tag, arms, first, last, extra = call_of(specs[vn], end)
        # FORWARD-ONE-MARK (engine 11-23 22:0xZ, vitals empty_shards RED, forward 32 of 140 shards empty): an account
        # opened on its first Monday and marked ONLY on that Monday has a zero-length window - runs 96795447453 /
        # 58248 / 58265 (--starts 2026-11-16 --marks 2026-11-16) each came back 'window under 0.0 months' with no final.
        # A send needs at least one mark AFTER the opening Monday.
        if len([m for m in extra[1].split(',') if m and m > first]) < 1:
            out('ship_forward: %s has no Monday mark after its first (%s) through %s yet%s; nothing to send' % (
                vn, first, end, ' - the candle release ends there: a newer release lets it run' if rel == end else ''))
            continue
        text = 'coin_hunt.send(%r, %r, %r, %r)  with B4L_STAGE2_EXTRA=%s' % (tag, arms, first, last, json.dumps(extra))
        if dry:
            out('ship_forward: DRY %s would call %s; no call made' % (vn, text))
            continue
        if re.search(r'mSWPW?$', tag):
            # SWEEP-FORWARD (engine 11-23): the sweep ship IS delivered - by forward_week, through the sweep card route
            # (tools/sweep_round.py unseen, card only). This entry point scores no sweep: called directly for one it
            # says so and counts rc 1, so a sweep can never be read by two paths at once.
            out('ship_forward: %s is a sweep tag: its forward read goes through the sweep card route in '
                'forward_week.send (tools/sweep_round.py unseen, card only); this call sends nothing' % tag)
            rc = 1
            continue
        sys.path.insert(0, HERE)
        import coin_hunt
        wired = {k: {'_FIELDS': v} for k, v in arms.items()}    # stage2_ab.catalog_of writes the fields into the run's catalog copy
        old = {k: os.environ.get(k) for k in ('B4L_STAGE2_EXTRA', 'B4L_STAGE2_MIN_MONTHS', 'B4L_STAGE2_CANDLE_DAY')}
        os.environ['B4L_STAGE2_EXTRA'] = json.dumps(extra)
        day = release_day()
        if day:                                                  # the run trades the bars its marks name (FORWARD-DAILY-RELEASE)
            os.environ['B4L_STAGE2_CANDLE_DAY'] = day
        os.environ['B4L_STAGE2_MIN_MONTHS'] = '0'                # FORWARD-BARS: one account read at its marks, no month floor
        try:
            ref = coin_hunt.send(tag, wired, first, last)
        finally:
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
        if ref is None:
            out('ship_forward: FAILED %s: the send returned no file (see its out file); nothing was scored' % vn)
            rc = 1
            continue
        bad = half_sent(ref)
        if bad:
            out('ship_forward: FAILED %s: %s (send file %s); the pair is not complete, nothing will be scored' % (vn, bad, ref))
            rc = 1
            continue
        out('ship_forward: SENT %s %s -> %s' % (vn, text, ref))
    return rc


# --- read -------------------------------------------------------------------------------------------------------------

def _forbidden():
    sys.path.insert(0, HERE)
    import ship_route                     # read-only: only its forbidden() is used
    return ship_route.forbidden


def logged_weeks(path=None):
    have = {}
    try:
        for ln in open(path or log_path(), encoding='utf-8'):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            have[r.get('vn')] = max(have.get(r.get('vn'), 0), int(r.get('weeks') or 0))
    except OSError:
        pass
    return have


def read_lines(specs, got, have, now, forbidden):
    """the new lines: one per V per weekly mark past what the log already has"""
    lines = []
    for vn in sorted(got, key=_vkey):
        spec = specs.get(vn)
        if not spec:
            continue
        pairs = got[vn]
        dates = marks(spec['ship_ts'], _t(spec['first_monday']) + WEEK * max(0, len(pairs) - 1))
        fresh = (spec.get('fresh') or {}).get('logratio')
        for k in range(have.get(vn, 0) + 1, len(pairs) + 1):
            lr, cum, better, worse = score(pairs[:k])
            row = {'vn': vn, 'tag': spec['tag'], 'weeks': k, 'logratios': [round(x, 6) for x in lr],
                   'cum_logratio': round(cum, 6), 'better': better, 'worse': worse,
                   'fresh_logratio': fresh, 'verdict': verdict(pairs[:k], fresh, spec.get('rule')), 'at': dates[k - 1],
                   'read_at': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'units': 'simulated log-ratios, AFTER over BEFORE'}
            text = json.dumps(row, sort_keys=True)
            bad = forbidden(text)
            if bad:
                raise ValueError('a line for %s week %d fails forbidden(): %s' % (vn, k, bad))
            lines.append(text)
    return lines


def read(src, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    got = json.load(open(src, encoding='utf-8'))
    lines = read_lines(load_specs(), got, logged_weeks(), now, _forbidden())
    if lines:
        os.makedirs(out_dir(), exist_ok=True)
        with open(log_path(), 'a', encoding='utf-8', newline='\n') as fh:
            fh.write('\n'.join(lines) + '\n')
    return lines


def _git():
    """the chain's own study-commit helper, imported here so this file stays usable without the adapters"""
    import autoship_adapters as A
    return A.Git()


def main(argv=None):
    ap = argparse.ArgumentParser(prog='ship_forward.py')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('plan')
    p.add_argument('--dry', action='store_true')
    s = sub.add_parser('send')
    s.add_argument('--dry', action='store_true')
    s.add_argument('--vn')
    s.add_argument('--end', help='candle end date (default today, UTC)')
    r = sub.add_parser('read')
    r.add_argument('--from', dest='src', required=True)
    a = ap.parse_args(argv)
    if a.cmd == 'plan':
        before = len(load_specs())
        new = plan(dry=a.dry, git=None if a.dry else _git())
        after = len(load_specs())
        print('ship_forward: %s%s (specs before %d, after %d)' % (
            'would freeze ' if a.dry else 'froze ', ', '.join(new) if new else 'nothing new (every V already has its spec)',
            before, after))
        return 0
    if a.cmd == 'send':
        return send(a.vn, dry=a.dry, candle_end=a.end)
    lines = read(a.src)
    for ln in lines:
        d = json.loads(ln)
        print('ship_forward: %s week %d (%s): %d better / %d worse, cum %+.4f -> %s'
              % (d['vn'], d['weeks'], d['at'], d['better'], d['worse'], d['cum_logratio'], d['verdict']))
    if not lines:
        print('ship_forward: no new mark')
    return 0


if __name__ == '__main__':
    sys.exit(main())
