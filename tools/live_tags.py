#!/usr/bin/env python3
"""live_tags.py - the WaveTrend tags the bot trades live, from its catalog, for the hunts (engine's brief N-COVERAGE, 11-06).

The hunts used to take their tags from a hand list (proof_null.HUNT_COINS, autopilot.OWN_TAGS): 16 of the 47 live tags. The live catalog on
the loop box (~/bybit_configs_live.json, copied from the bot's every 10 minutes) names them all: <ASSET><tf>m<W|T>_C for the five assets
that have candles (xrp, ada, doge, near, ena). Names only are read, never a setting.

  tags()          the live tag names: the box's own catalog copy when this machine has it (the hunts run there), else the laptop's
                  cache of the same names (refresh() writes it from the box over ssh, at most hourly)
  hunt_tags()     {tag: asset} for proof_null.HUNT_COINS
  refresh()       the cache from the box (read only: one ssh, names printed)

    python tools/live_tags.py            print the tags and where they came from
    python tools/live_tags.py --refresh  refresh the cache now
    python tools/live_tags.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import time

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
CATALOG = os.path.expanduser(os.environ.get('B4L_LIVE_CATALOG', '~/bybit_configs_live.json'))     # on the loop box
CACHE = os.path.expanduser('~/B4L/agents/engine/live_tags.json')                                  # on the laptop
ASSETS = ('XRP', 'ADA', 'DOGE', 'NEAR', 'ENA')
TAG_RX = re.compile(r'^(%s)(\d+)m([WT])_C$' % '|'.join(ASSETS))
SWEEP_RX = re.compile(r'^(%s)(\d+)m(SWP|SWPW)$' % '|'.join(ASSETS))     # the bot's sweep tags (no _C): ADA3mSWP / ADA3mSWPW
SWEEP_DEAD = {'XRP180SWP'}                                               # the bot's dead tag (FULL-TABLE: 46 live, +XRP180SWP dead)
MAX_AGE_S = 3600
REMOTE = ("python3 -c \"import json,os;c=json.load(open(os.path.expanduser('~/bybit_configs_live.json')));"
          "print(' '.join(sorted((c.get('tags') or {}).keys())))\"")


def wt_tags(names):
    """the hunt tags among catalog names, sorted: <ASSET><tf>m<W|T>_C of the five assets (the SWP sweep tags are another strategy)"""
    return sorted({n for n in names if isinstance(n, str) and TAG_RX.match(n)})


def sweep_tags(names):
    """the SWEEP tags among catalog names, sorted: <ASSET><tf>mSWP (tight) / SWPW (wide) of the five assets.
    SWEEP-HUNT (11-12): the name-set for the family the COMPUTE lane hunts (store + fleet_offload slugs); wt_tags and
    the box's coin_hunt hunt semantics stay WaveTrend-only by design - a sweep tag never enters COINS or a box round."""
    return sorted({n for n in names if isinstance(n, str) and SWEEP_RX.match(n)} - SWEEP_DEAD)


def all_tags(names):
    """both strategies' live tags: the cache keeps every name, the readers filter by strategy."""
    return sorted(set(wt_tags(names)) | set(sweep_tags(names)))


def read_catalog_names(path=None):
    """every tag name of the catalog file, or None when it is not here or unreadable (never a setting)."""
    try:
        return list(((json.load(open(path or CATALOG, encoding='utf-8')) or {}).get('tags') or {}).keys())
    except (OSError, ValueError, AttributeError):
        return None


def read_cache_names(path=None):
    try:
        d = json.load(open(path or CACHE, encoding='utf-8'))
        return list(d.get('tags') or []), float(d.get('at') or 0)
    except (OSError, ValueError, AttributeError, TypeError):
        return None, 0.0


def sweep_live(catalog=None, cache=None):
    """the live sweep tag names from the NEWER of the catalog copy here and the laptop cache (same rule as tags()), else []."""
    path = catalog or CATALOG
    raw = read_catalog_names(path)
    cached, at = read_cache_names(cache)
    try:
        cat_at = os.path.getmtime(path)
    except OSError:
        cat_at = 0.0
    got = sweep_tags(raw or [])
    if got and (not cached or cat_at >= at):
        return got
    return sweep_tags(cached or []) or got or []


def read_catalog(path=None):
    """the tag names of the catalog file, or None when it is not here or unreadable"""
    try:
        return wt_tags(((json.load(open(path or CATALOG, encoding='utf-8')) or {}).get('tags') or {}).keys())
    except (OSError, ValueError, AttributeError):
        return None


def read_cache(path=None):
    try:
        d = json.load(open(path or CACHE, encoding='utf-8'))
        return wt_tags(d.get('tags') or []), float(d.get('at') or 0)
    except (OSError, ValueError, AttributeError, TypeError):
        return None, 0.0


def tags(catalog=None, cache=None):
    """the live hunt tags from the NEWER of the catalog copy here and the laptop cache, else []. (The laptop holds a catalog copy from
    10-12; on the box the copy is fresh every 10 minutes and there is no cache: the file's own time decides, never the order.)"""
    path = catalog or CATALOG
    got = read_catalog(path)
    cached, at = read_cache(cache)
    try:
        cat_at = os.path.getmtime(path)
    except OSError:
        cat_at = 0.0
    if got and (not cached or cat_at >= at):
        return got
    return cached or got or []


def refresh(cache=None, run=None, now=None, max_age=MAX_AGE_S):
    """the cache from the box, when it is older than max_age; (tags, 'fresh'|'refreshed'|'ssh failed ...'). A failed read keeps the old cache."""
    path = cache or CACHE
    have, at = read_cache(path)
    now = now or time.time()
    if have and now - at < max_age:
        return have, 'fresh'
    cmd = ['ssh', '-o', 'ConnectTimeout=20', '-o', 'BatchMode=yes', 'vultr', REMOTE]
    if run:
        try:
            rc, out = run(cmd)
        except subprocess.TimeoutExpired:
            return have or [], 'ssh timed out: the last good list stands'
    else:
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60, **NOWIN)
            rc, out = r.returncode, (r.stdout or '')
        except subprocess.TimeoutExpired:                  # HUNT-THROUGHPUT (11-13): one slow ssh never zeroes a step
            return have or [], 'ssh timed out (60 s): the last good list stands'
    got = wt_tags((out or '').split())
    if rc or not got:
        return have or [], 'ssh failed (%s)' % (out or '').strip()[-60:]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'at': now, 'tags': all_tags((out or '').split())}, f)      # every name: WT and SWEEP readers filter
    os.replace(tmp, path)
    return got, 'refreshed'


def hunt_tags(catalog=None, cache=None):
    """{tag: asset (lowercase)} of the live hunt tags"""
    return {t: TAG_RX.match(t).group(1).lower() for t in tags(catalog, cache)}


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--refresh']:
        got, why = refresh(max_age=0)
        print('%s: %d tags' % (why, len(got)))
        return 0
    got = tags()
    print('%d live hunt tags (%s): %s' % (len(got), 'catalog here' if read_catalog() else 'laptop cache', ' '.join(got)))
    sw = sweep_live()
    print('%d live sweep tags: %s' % (len(sw), ' '.join(sw)))
    return 0


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    ok = []

    def t(c, what):
        ok.append(bool(c))
        print('%s %s' % ('ok  ' if c else 'FAIL', what))
    names = ['XRP3mW_C', 'XRP1mT_C', 'DOGE26mW_C', 'ADA3mSWP', 'XRP180SWP', 'SOL3mW_C', 'ENA9mT_C', 'NEAR6mW_C', 'xrp3mW_C', 'XRP3mX_C']
    t(wt_tags(names) == ['DOGE26mW_C', 'ENA9mT_C', 'NEAR6mW_C', 'XRP1mT_C', 'XRP3mW_C'],
      'only <ASSET><tf>m<W|T>_C of the five assets are hunt tags (sweep tags, other assets and bad names are not)')
    t(sweep_tags(names) == ['ADA3mSWP'], 'the sweep tags are <ASSET><tf>mSWP|SWPW of the five assets; XRP180SWP is dead')
    t(all_tags(names) == sorted(set(wt_tags(names)) | {'ADA3mSWP'}), 'all_tags keeps both strategies for the cache')
    cat = os.path.join(d, 'cat.json')
    json.dump({'tags': {n: {'settings': {'secret': 1}} for n in names}}, open(cat, 'w'))
    t(read_catalog(cat) == wt_tags(names) and read_catalog(os.path.join(d, 'none.json')) is None, 'the catalog file gives the names (never a setting); a missing file gives None')
    cache = os.path.join(d, 'cache.json')
    calls = []
    got, why = refresh(cache, lambda c: (calls.append(c) or (0, ' '.join(names))), now=1000.0)
    t(why == 'refreshed' and got == wt_tags(names) and len(calls) == 1, 'refresh reads the box once and writes the cache')
    got, why = refresh(cache, lambda c: (calls.append(c) or (0, '')), now=1000.0 + 600)
    t(why == 'fresh' and len(calls) == 1, 'a cache under an hour old is not read again')
    import subprocess as _sp
    def _boom(c):
        raise _sp.TimeoutExpired(cmd=c, timeout=60)
    got, why = refresh(cache, _boom, now=1000.0 + 7200)
    t(got == wt_tags(names) and 'timed out' in why, 'HUNT-THROUGHPUT: an ssh TIMEOUT is not an exception out of refresh - the last good list stands')
    got, why = refresh(cache, lambda c: (1, 'ssh: timed out'), now=1000.0 + 7200)
    t(why.startswith('ssh failed') and got == wt_tags(names), 'plant: a failed read keeps the old cache')
    t(tags(os.path.join(d, 'none.json'), cache) == wt_tags(names) and tags(os.path.join(d, 'a'), os.path.join(d, 'b')) == [],
      'the cache when there is no catalog copy; nothing when there is neither')
    old_cat, new_cache = os.path.join(d, 'old_cat.json'), os.path.join(d, 'new_cache.json')
    json.dump({'tags': {'XRP3mW_C': {}}}, open(old_cat, 'w'))
    os.utime(old_cat, (1000, 1000))
    json.dump({'at': time.time(), 'tags': ['XRP3mW_C', 'ENA9mT_C']}, open(new_cache, 'w'))
    t(tags(old_cat, new_cache) == ['ENA9mT_C', 'XRP3mW_C'], 'plant: a stale catalog copy (the laptop holds one from 10-12) never beats a newer cache')
    json.dump({'at': 5.0, 'tags': ['XRP3mW_C']}, open(new_cache, 'w'))
    t(tags(cat, new_cache) == wt_tags(names), 'a catalog copy newer than the cache wins (on the box the copy is minutes old)')
    t(sweep_live(cat, new_cache) == ['ADA3mSWP'], 'the sweep reader takes the same newer source (the catalog here)')
    t(hunt_tags(cat, cache)['DOGE26mW_C'] == 'doge' and hunt_tags(cat, cache)['XRP1mT_C'] == 'xrp', 'hunt_tags maps a tag to its asset')
    print('LIVE_TAGS SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
