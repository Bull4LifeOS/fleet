"""ship.py - put ONE verified config swap on the live bot, in the order and with the checks it needs (engine, 2026-10-01).

Under Master's standing GO (2026-10-01) a verified improvement ships without asking. This is the 2026-10-01 ADA6mT_C
ship as a tool. Every bundle trap it guards against cost a real incident (memory bull4life-bundle-apply-traps):
metrics.score is kept (or auto-pick ranking moves), settings go WHOLE (the live entry's key set exactly), and the
users' list must be re-pinned to the bot's post-apply catalog sha (or the bot's loader fails closed).

    python tools/ship.py build   --vid ada_tight_low_lev_6m_counter --champion <catalog>:<TAG@C> \
                                 --provenance '{"stepR_run": 36800003946, ...}' [--metric k=v ..] --out <pin.json>
    python tools/ship.py publish --pin <pin.json> --go "<Master GO + evidence, one line>" [--dry]
    #  ... bot applies and restarts, then:
    python tools/ship.py repin-users [--dry]
    python tools/ship.py rollback --ship <ship id>          # restore the release + drop the pins that ship added
    python tools/ship.py selftest

publish: pin -> compute/live_picks_pinned.json; download the release best_configs.json and keep it for rollback
(~/.b4l_ship/<id>/before.json); apply_live_pins; CHECK only the pinned entries' settings changed (other entries may
differ only in their 'pinned' stamp) and each changed entry keeps its score; upload; re-download and compare sha256;
commit + push the pin file (the export cycle re-applies pins from the repo, so an unpushed pin is lost within hours);
log studies/out/ship_log.jsonl; write the bot DM draft. Nothing is sent to bot: the DM is a file you send.
repin-users: on the box, sha256 of ~/omnibot_v2/bybit_configs.json -> a copy of user_survivors.json with only
catalog_sha (and an appended note) changed, CHECKED equal otherwise -> ~/handoffs/bot/; then refresh the two local
copies of the live catalog (never committed).
"""
import argparse
import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
PINS = os.path.join(ROOT, 'compute', 'live_picks_pinned.json')
LOG = os.path.join(ROOT, 'studies', 'out', 'ship_log.jsonl')
STORE = os.path.join(os.path.expanduser('~'), '.b4l_ship')
REL_REPO, REL_TAG, REL_ASSET = 'xxxxxxxxx-glitch/xxxxxxxx', 'best-configs', 'best_configs.json'
BOX = 'bull4life@xxxxxxxxxxxxx'
KEY = os.path.join(os.path.expanduser('~'), '.ssh', 'bull4life_vultr')
LIVE_COPIES = [os.path.join(os.path.expanduser('~'), 'bybit_configs_live.json'),
               os.path.join(os.path.expanduser('~'), 'B4L_SpaceBunny', 'workspace', 'bybit_configs_live.json')]
NO_WINDOW = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
# keys the bot's catalog carries that a release entry may lack (bot-owned sizing + the indicator stamp); a pinned
# entry built WHOLE against the live catalog may gain exactly these over the old release entry (2026-10-01 ADA6mT_C)
BOT_OWNED = {'ind_order_usdt', 'indicator_version'}


def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def sha(path_or_bytes):
    b = path_or_bytes if isinstance(path_or_bytes, bytes) else open(path_or_bytes, 'rb').read()
    return hashlib.sha256(b).hexdigest()


def sh(cmd, timeout=300, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, creationflags=NO_WINDOW)
    if check and r.returncode:
        die('%s failed (%d): %s' % (cmd[0], r.returncode, (r.stderr or r.stdout)[-300:]))
    return r


def die(msg):
    print('SHIP FAIL: ' + msg)
    sys.exit(1)


def tags_of(d):
    return d.get('tags', d)


def configs_of(d):
    return d['configs'] if 'configs' in d else d


def catalog_tag(vid):
    """Release key -> the bot's catalog tag. A release entry's tag_id is the release key itself, and
    hunter/apply_diamond.VARIANT_TO_TAG has no ada/near/ena rows, so the naming rule is spelled out here (the inverse
    of tools/catalog_survival.parse_tag): ada_tight_low_lev_6m_counter -> ADA6mT_C, sweep_ena_26m_wide -> ENA26mSWPW."""
    import re
    m = re.match(r'^([a-z]+)_(tight|wide)_low_lev_(\d+)m_counter$', vid)
    if m:
        return '%s%sm%s_C' % (m.group(1).upper(), m.group(3), 'T' if m.group(2) == 'tight' else 'W')
    m = re.match(r'^sweep_([a-z]+)_(\d+)m_(tight|wide)$', vid)
    if m:
        return '%s%smSWP%s' % (m.group(1).upper(), m.group(2), 'W' if m.group(3) == 'wide' else '')
    return None


def download_release(dst_dir):
    os.makedirs(dst_dir, exist_ok=True)
    p = os.path.join(dst_dir, REL_ASSET)
    if os.path.exists(p):
        os.remove(p)
    sh(['gh', 'release', 'download', REL_TAG, '-R', REL_REPO, '-p', REL_ASSET, '-D', dst_dir])
    return p


# --------------------------------------------------------------------------------------------------- the pure rules
def build_entry(release_entry, champion_settings, live_settings, provenance, metrics_extra, regime=None, known_keys=()):
    """The new release entry: the current entry, with the champion's settings made WHOLE against the live entry's key
    set (a key the champion lacks keeps its live value, e.g. indicator_version), the score kept, the metrics replaced by
    the evidence (the old roe/pf numbers described the OLD settings). A champion key this live entry lacks is added only
    when ANOTHER live entry already carries it (`known_keys`: the bot reads it; 10-02 XRP9mT_C's flip_max_equity_frac,
    39 of 95 live tags carry it; its value there was 0.0 = no cap in engine and live alike, so a no-op); a key no live
    entry carries is refused. An added key's VALUE still needs the engine-vs-live meaning checked before the DM."""
    unknown = sorted(set(champion_settings) - set(live_settings) - set(known_keys))
    if unknown:
        die('champion has keys no live entry carries: %s' % unknown)
    e = copy.deepcopy(release_entry)
    e['settings'] = {k: champion_settings.get(k, live_settings[k]) for k in live_settings}
    for k in sorted(set(champion_settings) - set(live_settings)):
        e['settings'][k] = champion_settings[k]
    score = (release_entry.get('metrics') or {}).get('score')
    if score is None:
        die('the release entry has no metrics.score to keep')
    e['metrics'] = dict(metrics_extra, score=score)
    e['provenance'] = provenance
    if regime is not None:
        e['hunted_regime'] = regime
    e['ts'] = now()
    return e


def check_bundle(before, after, pinned_new):
    """Only the newly pinned entries may change settings; every other entry may differ only in 'pinned'; nothing is
    added or removed; each changed entry keeps its score. Returns a list of problems (empty = OK)."""
    b, a = configs_of(before), configs_of(after)
    bad = []
    # a pinned entry may gain a key only if another release entry already carries it (the bot reads it; build_entry)
    known = set(BOT_OWNED).union(*(set(v.get('settings') or {}) for x, v in b.items() if x not in pinned_new))
    if set(a) != set(b):
        bad.append('entries added/removed: +%s -%s' % (sorted(set(a) - set(b)), sorted(set(b) - set(a))))
    for k in sorted(set(a) & set(b)):
        changed = sorted(x for x in set(a[k]) | set(b[k])
                         if json.dumps(a[k].get(x), sort_keys=True) != json.dumps(b[k].get(x), sort_keys=True))
        if k in pinned_new:
            if (a[k].get('metrics') or {}).get('score') != (b[k].get('metrics') or {}).get('score'):
                bad.append('%s: metrics.score moved' % k)
            sa, sb = set(a[k].get('settings') or {}), set(b[k].get('settings') or {})
            if sb - sa:
                bad.append('%s: settings lost keys %s (settings go whole)' % (k, sorted(sb - sa)))
            if sa - sb - known:
                bad.append('%s: settings gained keys no other entry carries %s' % (k, sorted(sa - sb - known)))
        elif set(changed) - {'pinned'}:
            bad.append('%s: not part of this ship but changed %s' % (k, sorted(set(changed) - {'pinned'})))
    for k in pinned_new:
        if k in a and k in b and a[k].get('settings') == b[k].get('settings'):
            bad.append('%s: pinned but its settings did not change' % k)
    return bad


# ------------------------------------------------------------------------------------------------------- commands
def cmd_build(a):
    cat_path, tag = a.champion.rsplit(':', 1)
    champ = tags_of(json.load(open(cat_path, encoding='utf-8')))[tag]
    champ_settings = champ.get('settings', champ)
    tmp = tempfile.mkdtemp()
    rel = json.load(open(download_release(tmp), encoding='utf-8'))
    entry = configs_of(rel).get(a.vid)
    if entry is None:
        die('%s is not in the release: a ship swaps an existing entry' % a.vid)
    live = tags_of(json.load(open(a.live_catalog, encoding='utf-8')))
    tag_id = a.catalog_tag or catalog_tag(a.vid)
    if tag_id not in live:
        die('catalog tag %r (from %s) is not in the live catalog %s: pass --catalog-tag' % (tag_id, a.vid, a.live_catalog))
    live_settings = live[tag_id].get('settings', live[tag_id])
    metrics = {}
    for kv in a.metric:
        k, v = kv.split('=', 1)
        try:
            v = json.loads(v)
        except ValueError:
            pass
        metrics[k] = v
    prov = json.loads(a.provenance)
    prov.setdefault('champion', '%s:%s' % (os.path.basename(cat_path), tag))
    known = set().union(*(set(v.get('settings', v)) for v in live.values()))
    e = build_entry(entry, champ_settings, live_settings, prov, metrics,
                    json.loads(a.hunted_regime) if a.hunted_regime else None, known_keys=known)
    added = sorted(set(e['settings']) - set(live_settings))
    if added:
        print('ADDED keys (carried by other live entries, absent on this one): %s' % added)
    n_changed = sum(e['settings'][k] != live_settings.get(k) for k in e['settings'])
    json.dump({a.vid: e}, open(a.out, 'w', encoding='utf-8'), indent=1)
    print('pin %s (%s): %d settings, %d differ from live, score %s kept -> %s (sha16 %s)' % (
        a.vid, tag_id, len(e['settings']), n_changed, e['metrics']['score'], a.out, sha(a.out)[:16]))


def cmd_publish(a):
    new = json.load(open(a.pin, encoding='utf-8'))
    pins = json.load(open(PINS, encoding='utf-8'))
    clash = sorted(set(new) & set(pins['configs']))
    if clash and not a.replace:
        die('already pinned: %s (pass --replace to swap a pinned config again)' % clash)
    ship_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    store = tempfile.mkdtemp(prefix='ship_dry_') if a.dry else os.path.join(STORE, ship_id)
    before_p = download_release(store)
    before = json.load(open(before_p, encoding='utf-8'))
    before_sha = sha(before_p)
    os.replace(before_p, os.path.join(store, 'before.json'))
    pins_before = copy.deepcopy(pins)
    pins['configs'].update(new)
    pins['ts'] = now()
    pins['go'] = (pins.get('go') or '') + '; %s: %s' % (','.join(sorted(new)), a.go)
    pins['source'] = (pins.get('source') or '') + ' + %s sha256 %s' % (os.path.basename(a.pin), sha(a.pin))
    tmp_pins = os.path.join(store, 'pins_after.json')
    json.dump(pins, open(tmp_pins, 'w', encoding='utf-8'), indent=1)

    import export_best_configs as E                                          # noqa: E402
    after = copy.deepcopy(before)
    E.apply_live_pins(configs_of(after), path=tmp_pins)
    bad = check_bundle(before, after, set(new))
    if bad:
        die('bundle check: ' + ' | '.join(bad))
    out = os.path.join(store, 'up', REL_ASSET)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(after, open(out, 'w', encoding='utf-8'), indent=1)
    new_sha = sha(out)
    print('bundle OK: %d entries, settings changed only on %s; release sha16 %s -> %s' % (
        len(configs_of(after)), sorted(new), before_sha[:16], new_sha[:16]))
    if a.dry:
        print('DRY: nothing uploaded, pins file untouched (bundle at %s)' % out)
        return
    json.dump(pins, open(PINS, 'w', encoding='utf-8'), indent=1)
    sh(['gh', 'release', 'upload', REL_TAG, out, '-R', REL_REPO, '--clobber'], timeout=600)
    got = sha(download_release(os.path.join(store, 'check')))
    if got != new_sha:
        die('re-download sha16 %s != uploaded %s (release state unknown: check it now)' % (got[:16], new_sha[:16]))
    r = sh([sys.executable, os.path.join(ROOT, 'tools', 'engine_ctl.py'), 'push', '-m',
            'ship %s: pin %s (%s); release best_configs sha16 %s -> %s' % (
                ship_id, ','.join(sorted(new)), a.go[:160], before_sha[:16], new_sha[:16]),
            'compute/live_picks_pinned.json'], timeout=300, check=False)
    pushed = (r.stdout or '').strip().splitlines()[-1:] or ['?']
    rec = {'ship': ship_id, 'ts': now(), 'pinned': sorted(new), 'replaced_pins': clash, 'go': a.go,
           'pin_file_sha': sha(a.pin), 'release_before': before_sha, 'release_after': new_sha,
           'store': store, 'push': pushed[0], 'pins_before_ts': pins_before.get('ts')}
    json.dump(pins_before, open(os.path.join(store, 'pins_before.json'), 'w', encoding='utf-8'), indent=1)
    open(LOG, 'a', encoding='utf-8').write(json.dumps(rec) + '\n')
    dm = os.path.join(store, 'dm_bot.txt')
    open(dm, 'w', encoding='utf-8').write(
        'engine -> bot: config swap %s (ship %s). %s\n\n'
        'Release best-configs on %s republished: best_configs.json sha256/16 %s -> %s (re-download verified), %d '
        'entries. Settings changed ONLY on %s; every other entry differs at most in its pinned stamp. metrics.score '
        'kept, settings whole against your catalog key set. Pin pushed: %s.\n\n'
        'Please apply, do the gated restart, and post: the entry running the new settings, open positions kept, '
        'and your new catalog sha256. Then I re-pin the users list (ship.py repin-users).\n' % (
            ','.join(sorted(new)), ship_id, a.go, REL_REPO, before_sha[:16], new_sha[:16], len(configs_of(after)),
            ', '.join(sorted(new)), pushed[0]))
    print('SHIPPED %s: release verified, pin pushed (%s), log %s\n  bot DM draft: %s\n  rollback: python tools/ship.py '
          'rollback --ship %s' % (ship_id, pushed[0], os.path.relpath(LOG, ROOT), dm, ship_id))


def ssh(script, timeout=120):
    return sh(['ssh', '-i', KEY, '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15', BOX, script], timeout=timeout)


REPIN_PY = r'''
import json, sys, hashlib, datetime
cat = open("/home/bull4life/omnibot_v2/bybit_configs.json", "rb").read()
new = hashlib.sha256(cat).hexdigest()
d = json.load(open("/home/bull4life/omnibot_v2/user_survivors.json"))
if d.get("schema") == "b4l-user-survivors-2":
    # per-TAG pins (bot 10-07): a re-ingest never re-pins; a tag whose live settings changed fails closed by design
    print("NOCHANGE v2 per-tag pins")
    sys.exit(0)
old = d.get("catalog_sha")
keep = {k: v for k, v in d.items() if k not in ("catalog_sha", "note")}
d["catalog_sha"] = new
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
d["note"] = (d.get("note") or "") + " | re-pinned %s by engine ship.py (catalog %s -> %s); list content unchanged" % (stamp, str(old)[:16], new[:16])
assert {k: v for k, v in d.items() if k not in ("catalog_sha", "note")} == keep
print("CATALOG", new)
print("OLDPIN", old)
if old == new:
    print("NOCHANGE")
    sys.exit(0)
if sys.argv[1] == "write":
    # the bot's loader reads omnibot_v2/user_survivors.json on every call (bot 10-03 12:16Z: a handoff-only copy left
    # users failing closed); back the live copy up, write it there, keep the handoff copy as the record
    import os, shutil
    live = "/home/bull4life/omnibot_v2/user_survivors.json"
    os.makedirs("/home/bull4life/b4l_backups", exist_ok=True)
    shutil.copy2(live, "/home/bull4life/b4l_backups/user_survivors.json.bak-" + stamp.replace(":", ""))
    for out in ("/home/bull4life/handoffs/bot/user_survivors.json", live):
        json.dump(d, open(out, "w"), indent=1)
        print("WROTE", out, hashlib.sha256(open(out, "rb").read()).hexdigest())
'''


def cmd_repin(a):
    r = ssh("mkdir -p ~/handoffs/bot && python3 -c '%s' %s" % (REPIN_PY.replace("'", "'\"'\"'"), 'dry' if a.dry else 'write'))
    out = dict(ln.split(' ', 1) for ln in r.stdout.strip().splitlines() if ' ' in ln)
    print('box catalog sha16 %s, users list pin %s' % (out.get('CATALOG', '?')[:16], str(out.get('OLDPIN', '?'))[:16]))
    if 'NOCHANGE' in r.stdout:
        print('users list already pinned to the live catalog: nothing to do')
    elif a.dry:
        print('DRY: would write ~/omnibot_v2/user_survivors.json (+ handoff copy, live backed up) with catalog_sha %s' % out.get('CATALOG', '?')[:16])
    else:
        for ln in r.stdout.splitlines():
            if ln.startswith('WROTE '):
                print('wrote', ln[6:])
    if a.dry:
        return
    tmp = os.path.join(tempfile.mkdtemp(), 'bybit_configs.json')
    sh(['scp', '-i', KEY, '-o', 'BatchMode=yes', '-q', BOX + ':omnibot_v2/bybit_configs.json', tmp])
    if sha(tmp) != out.get('CATALOG'):
        die('the catalog changed between the re-pin and the copy: run repin-users again')
    for p in LIVE_COPIES:
        if os.path.isdir(os.path.dirname(p)):
            open(p, 'wb').write(open(tmp, 'rb').read())
            print('local live catalog refreshed: %s (sha16 %s)' % (p, sha(p)[:16]))


def cmd_rollback(a):
    recs = [json.loads(ln) for ln in open(LOG, encoding='utf-8') if ln.strip()]
    rec = [r for r in recs if r['ship'] == a.ship]
    if not rec:
        die('no ship %s in %s' % (a.ship, LOG))
    rec = rec[-1]
    before = os.path.join(rec['store'], 'before.json')
    if sha(before) != rec['release_before']:
        die('the saved pre-ship release does not match its recorded sha')
    pins = json.load(open(PINS, encoding='utf-8'))
    old = json.load(open(os.path.join(rec['store'], 'pins_before.json'), encoding='utf-8'))
    for k in rec['pinned']:
        if k in old['configs']:
            pins['configs'][k] = old['configs'][k]                 # a replaced pin goes back to its old config
        else:
            pins['configs'].pop(k, None)
    pins['ts'] = now()
    pins['go'] = (pins.get('go') or '') + '; ROLLBACK of ship %s (%s): %s' % (a.ship, ','.join(rec['pinned']), a.reason)
    tmp = os.path.join(rec['store'], 'rollback', REL_ASSET)
    os.makedirs(os.path.dirname(tmp), exist_ok=True)
    open(tmp, 'wb').write(open(before, 'rb').read())
    print('rollback %s: release -> sha16 %s, pins %s' % (a.ship, rec['release_before'][:16], rec['pinned']))
    if a.dry:
        print('DRY: nothing uploaded, pins file untouched')
        return
    json.dump(pins, open(PINS, 'w', encoding='utf-8'), indent=1)
    sh(['gh', 'release', 'upload', REL_TAG, tmp, '-R', REL_REPO, '--clobber'], timeout=600)
    got = sha(download_release(os.path.join(rec['store'], 'rollback_check')))
    if got != rec['release_before']:
        die('re-download sha16 %s != the pre-ship release %s' % (got[:16], rec['release_before'][:16]))
    sh([sys.executable, os.path.join(ROOT, 'tools', 'engine_ctl.py'), 'push', '-m',
        'ROLLBACK ship %s (%s): %s' % (a.ship, ','.join(rec['pinned']), a.reason[:160]),
        'compute/live_picks_pinned.json'], timeout=300, check=False)
    open(LOG, 'a', encoding='utf-8').write(json.dumps({'rollback_of': a.ship, 'ts': now(), 'reason': a.reason,
                                                       'release_now': rec['release_before']}) + '\n')
    print('ROLLED BACK %s: release verified at the pre-ship sha; tell bot to re-apply, then repin-users' % a.ship)


def cmd_selftest(_a):
    rel = {'configs': {
        'a_vid': {'tag_id': 'A', 'settings': {'x': 1, 'y': 2, 'ind_order_usdt': 0.5}, 'metrics': {'score': 9.0, 'roe': 3}},
        'b_vid': {'tag_id': 'B', 'settings': {'x': 5}, 'metrics': {'score': 4.0}}}}
    live_a = {'x': 1, 'y': 2, 'ind_order_usdt': 0.5, 'indicator_version': 'fan-1.0.1'}
    champ = {'x': 7, 'y': 8}
    e = build_entry(rel['configs']['a_vid'], champ, live_a, {'p': 1}, {'lift': 1.36})
    cases = []
    cases.append(('whole settings, live keys kept', e['settings'] == {'x': 7, 'y': 8, 'ind_order_usdt': 0.5,
                                                                      'indicator_version': 'fan-1.0.1'}))
    cases.append(('score kept, old roe dropped', e['metrics'] == {'lift': 1.36, 'score': 9.0}))
    good = copy.deepcopy(rel)
    good['configs']['a_vid'] = dict(e, pinned={'go': 'g'})
    good['configs']['b_vid']['pinned'] = {'go': 'g'}
    cases.append(('known-good bundle passes', check_bundle(rel, good, {'a_vid'}) == []))
    b1 = copy.deepcopy(good)
    b1['configs']['b_vid']['settings'] = {'x': 6}
    cases.append(('another entry changed -> refused', bool(check_bundle(rel, b1, {'a_vid'}))))
    b2 = copy.deepcopy(good)
    b2['configs']['a_vid']['metrics'] = {'score': 99.0}
    cases.append(('score moved -> refused', bool(check_bundle(rel, b2, {'a_vid'}))))
    b3 = copy.deepcopy(good)
    del b3['configs']['b_vid']
    cases.append(('entry removed -> refused', bool(check_bundle(rel, b3, {'a_vid'}))))
    cases.append(('no-op pin -> refused', bool(check_bundle(rel, rel, {'a_vid'}))))
    b4 = copy.deepcopy(good)
    b4['configs']['a_vid']['settings']['zz'] = 1
    cases.append(('gained key nobody carries -> refused', bool(check_bundle(rel, b4, {'a_vid'}))))
    b5 = copy.deepcopy(good)
    b5['configs']['a_vid']['settings']['x'] = 9          # 'x' is carried by b_vid: a known key, value change only
    rel5 = copy.deepcopy(rel)
    rel5['configs']['a_vid']['settings'].pop('x')
    cases.append(('gained key another entry carries -> ok', check_bundle(rel5, b5, {'a_vid'}) == []))
    cases.append(('names: WT + sweep + unknown', (catalog_tag('ada_tight_low_lev_6m_counter'), catalog_tag(
        'xrp_wide_low_lev_3m_counter'), catalog_tag('sweep_ena_26m_wide'), catalog_tag('sweep_xrp_26m_tight'),
        catalog_tag('btc_tight_low_lev_1m')) == ('ADA6mT_C', 'XRP3mW_C', 'ENA26mSWPW', 'XRP26mSWP', None)))
    try:
        build_entry(rel['configs']['a_vid'], {'x': 1, 'zz': 3}, live_a, {}, {})
        cases.append(('unknown champion key -> refused', False))
    except SystemExit:
        cases.append(('unknown champion key -> refused', True))
    e2 = build_entry(rel['configs']['a_vid'], {'x': 1, 'cap': 0.5}, live_a, {}, {}, known_keys={'cap', 'x'})
    cases.append(('key another live entry carries -> added', e2['settings'].get('cap') == 0.5 and e2['settings']['y'] == 2))
    bad = 0
    for name, ok in cases:
        print('  %-36s %s' % (name, 'ok' if ok else 'BROKEN'))
        bad += not ok
    print('SELFTEST', 'OK' if not bad else 'BROKEN (%d)' % bad)
    sys.exit(2 if bad else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build')
    b.add_argument('--vid', required=True, help='the release key, e.g. ada_tight_low_lev_6m_counter')
    b.add_argument('--champion', required=True, help='<catalog json>:<TAG> holding the champion settings')
    b.add_argument('--live-catalog', default=LIVE_COPIES[0], help='the bot catalog copy (key set + live-only values)')
    b.add_argument('--catalog-tag', default='', help='override the release-key -> catalog-tag naming rule')
    b.add_argument('--provenance', required=True, help='JSON object: runs, preregs, verdict')
    b.add_argument('--hunted-regime', default='', help='JSON object (optional)')
    b.add_argument('--metric', action='append', default=[], help='k=v evidence metric (repeatable)')
    b.add_argument('--out', required=True)
    p = sub.add_parser('publish')
    p.add_argument('--pin', required=True)
    p.add_argument('--go', required=True, help='who said GO and on what evidence, one line')
    p.add_argument('--replace', action='store_true')
    p.add_argument('--dry', action='store_true')
    r = sub.add_parser('repin-users')
    r.add_argument('--dry', action='store_true')
    rb = sub.add_parser('rollback')
    rb.add_argument('--ship', required=True)
    rb.add_argument('--reason', required=True)
    rb.add_argument('--dry', action='store_true')
    sub.add_parser('selftest')
    a = ap.parse_args()
    {'build': cmd_build, 'publish': cmd_publish, 'repin-users': cmd_repin, 'rollback': cmd_rollback,
     'selftest': cmd_selftest}[a.cmd](a)


if __name__ == '__main__':
    main()
