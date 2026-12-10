"""model_router.py - OUR OWN MODEL ROUTER: which free model does which job, kept current by itself (engine 2026-10-24).

The admin 10-24: "you should know what models you should use per provider, what are free and what are stealth/preview with
limit/unlimited per provider ... make our table to be updated automatically ... our own router ... so we could always send
the right agent depending on what he is strong in". It runs on the box every 6 hours (the loop starts it), makes NO model
call, and writes one file the loop routes by, the live page draws and the hub carries for engine_helper and the fleet:

  1. WHAT WE CAN CALL: every provider's model list read with our keys (tools/model_census.py: one list read a provider, the
     usage door of each key), each model classed free / stealth / preview / go-free / go-quota, and how it is reached.
  2. ITS LIMITS, per key: documented ones (OpenRouter ':free' 20 a minute and 1000 a day on a key with credits, 50 without;
     Nvidia 40 a minute; OpenCode Go free models unlimited) and LEARNED ones: the calls a key made to a model on the day it
     first answered 429 (the loop writes limits.json). OpenCode Go quota models are listed, never called.
  3. WHAT IT IS GOOD AT, 0-100 per area, from public benchmarks: reasoning (StealthMark general + its reasoning games, read
     from stealthmodels.com's own data file), coding (SWE-bench Verified, LiveCodeBench, Terminal-Bench), frontend (Vals Vibe
     Code), visual (StealthMark visual), knowledge (GPQA, HLE) - from engine_helper's catalog (copied to the box) and
     StealthMark directly.
  4. WHAT IT DID FOR US, per task kind: its record on the loop's real cards (cards, proposals through the gate, wins).
  5. THE ROUTE per task kind (config, lever, strategy): the benchmark score weighted for that kind orders a model until it
     has OWN_TAKEOVER cards of that kind; from then its own record decides (the admin's choice 10-24). A model no table knows
     sits below every measured one (11-03; it sat at the middle and took seats from stronger models), so it is tried last. The loop takes the first model whose key is not
     resting and not past its limit, and falls back down the list.

  python tools/model_router.py --out DIR [--publish]      (on the box; B4L_LOOP_HOME holds archive.jsonl and limits.json)
  python tools/model_router.py selftest
"""
import calendar
import glob
import json
import math
import os
import re
import statistics
import tempfile
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import state_io  # noqa: E402  (ROUTER-LOCK: replace_retry)
import model_census as C  # noqa: E402  (the lists, classes, usage doors, own record, hub)
import model_scout as MS  # noqa: E402  (MODEL-SCOUT: every key's list, new models, the family join, own PASS, deny)
import day_cap as DC  # noqa: E402  (DAY-CAP-RULE: the one day-cap predicate; OpenRouter's day binds only ':free' ids)
from state_io import replace as _safe_replace

STEALTHMARK = 'https://stealthmodels.com/data/v1/benchmarks-page.json'
OWN_TAKEOVER = 20            # cards of a kind after which a model is ranked on its own record for that kind
# FAILING-OWN (engine 11-18 22:1xZ, the admin: "kimi-k3.1-pro is free? ... you forgot the tools you built"): a model our
# own cards prove weak never sits on its benchmark place. Measured on census.json 18:07Z: moonshotai/kimi-k3.1-pro ranked
# #7 of the free route 'by benchmarks' (58.5) with 28 of our cards, 27 refused and 0 wins - the per-kind takeover needs 20
# cards of ONE kind, so a model that failed across kinds kept its benchmark rank; mimo-v2.6-flash 0 of 133, nemotron-3.5-
# lightning 0 of 161, openrouter/free 2 of 665 likewise. A model with FAIL_MIN_CARDS+ of our cards and a win rate under
# FAIL_RATE goes below every model with any evidence and below the untried ones.
FAIL_MIN_CARDS, FAIL_RATE = 20, 0.01
# what each task kind of the loop needs (weights over the areas; a missing area is left out and the rest renormalized)
KINDS = {
    'config': {'reasoning': 0.6, 'coding': 0.25, 'knowledge': 0.15},   # numeric settings as JSON, from a full history
    'lever': {'reasoning': 0.7, 'knowledge': 0.3},                      # which engine switch to try and why
    'strategy': {'coding': 0.7, 'reasoning': 0.3},                      # a position(bars) Python file
    # engine_helper's room kinds (her answer 62015): the rooms pick by these routes through fleet_queue add
    'research': {'knowledge': 0.5, 'reasoning': 0.5},                   # fetch: reading and judging web pages
    'bug_hunt': {'coding': 0.7, 'reasoning': 0.3},                      # the best debugger
    'review_diff': {'coding': 0.5, 'reasoning': 0.5},                   # the best reviewer of a diff
    'visual': {'visual': 0.8, 'frontend': 0.2},                         # a look: SVG, three.js, a page
    'study': {'reasoning': 0.8, 'knowledge': 0.2},                      # lead_study and mem_study: the strongest reasoner
}
LOOP_KINDS = ('config', 'lever', 'strategy')                            # the loop's own card kinds (its niches' prefixes)
AREAS = ('reasoning', 'coding', 'frontend', 'visual', 'knowledge')


# ── what each model is good at ───────────────────────────────────────────────────────────────────────────────────────


def _open_w(path):
    return open(path, 'w', encoding='utf-8', newline='\n')


def write_out(out, name, body, replace=None, inplace=None):
    """ROUTER-LOCK (forge 12-08 07:00Z, S5 router_build: PermissionError [WinError 5] on router.json.tmp -> router.json):
    on Windows a reader holding router.json open makes os.replace fail; state_io.replace_retry waits ~5 s for it.
    ROUTER-HELD (engine 12-08 07:3xZ, forge S5 again at 07:30Z): a reader can hold it for an hour (an agent_ctl selftest
    held router.json open 65 min), so the rename stays denied; a Python reader opens with write sharing, so the body is
    then written in place and the build stays green. Only a file that also denies the write raises.
    -> 'replaced' or 'in place'"""
    tmp = os.path.join(out, name + '.tmp')
    dst = os.path.join(out, name)
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(body)
    if state_io.replace_retry(tmp, dst, replace=replace):
        return 'replaced'
    try:
        with (inplace or _open_w)(dst) as f:
            f.write(body)
    except OSError as e:
        raise PermissionError('%s is still held open by a reader after the retry, and the write in place failed: %s'
                              % (dst, e))
    finally:
        try:
            os.remove(tmp)
        except OSError:
            pass
    return 'in place'

def stealthmark(data):
    """{norm name: {overall, general, visual, games, stealth}} from stealthmodels.com's benchmarks-page.json"""
    games = {}
    for g in data.get('gameResults') or []:
        s = g.get('cognitiveScore', g.get('score'))
        if isinstance(s, (int, float)):
            games.setdefault(g.get('modelId'), []).append(float(s))
    out = {}
    for m in data.get('models') or []:
        sums = m.get('scoreSummaries') if isinstance(m, dict) else None
        if not isinstance(sums, dict):      # a list/scalar summary table is no summary: reads as empty, never crashes .get
            sums = {}
        # the live table keys 68 of 69 models' summary under ''; a model with only versioned ones reads its selected defaults
        summ = sums.get('') or sums.get('selected-defaults') or {}
        if not isinstance(summ, dict):
            summ = {}
        gs = games.get(m.get('route')) or games.get(m.get('id')) or []
        rec = {'overall': summ.get('score'), 'general': summ.get('general'), 'visual': summ.get('visual'),
               'games': round(statistics.mean(gs), 1) if gs else None,
               'stealth': m.get('identityStatus') == 'stealth' or str(m.get('group', '')).lower().startswith('stealth')}
        for name in {m.get('route'), m.get('revealedName'), m.get('name')} - {None, ''}:
            out.setdefault(C.norm(name), rec)
    return out


SM_KEEP = 'stealthmark_last.json'


def stealthmark_keep(fetch, path, log=print):
    """STEALTHMARK-KEEP (engine_helper 11-27, row t_261127160219e3adfc): the benchmark table, from `fetch()`, saved to `path` when it
    reads; when it does not (the 15:50Z build: 'StealthMark unreadable: TimeoutError', then a 10-minute run) the LAST GOOD copy
    stands. With {} every model has no benchmark area, research/study/config chains collapse to one tie at the 'unknown' floor
    and the first provider alphabetically (google) leads them all - the built router.json of 16:05Z."""
    try:
        sm = stealthmark(fetch())
        if not sm:
            raise ValueError('no models in the table')
    except Exception as e:                                   # noqa: BLE001 (the router still builds on what it has)
        log('[router] StealthMark unreadable: %s' % C.err_text(e))
        sm = None
    if sm:
        try:                                                 # a copy that cannot be written never costs the fresh read
            tmp = '%s.%d.tmp' % (path, os.getpid())
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(sm, f)
            _safe_replace(tmp, path)
        except OSError as e:
            log('[router] StealthMark copy not saved: %s' % C.err_text(e))
        return sm
    try:
        kept = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    if isinstance(kept, dict) and kept:
        try:
            when = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(os.path.getmtime(path)))
        except OSError:                                      # the copy vanished after it was read: it is still read
            when = 'age unknown'
        log('[router] StealthMark: the last good copy stands (%d models, %s)' % (len(kept), when))
        return kept
    return {}


def _mean(xs):
    xs = [float(x) for x in xs if isinstance(x, (int, float))]
    return round(statistics.mean(xs), 1) if xs else None


# AA-JOIN (engine 11-29; the admin ~11:1x AM local: "score isnt everything beacuse an model can be bad at on subgest but really
# good in other subject ... expand our table" with artificialanalysis.ai; key ARTIFICIAL_ANALYSIS_API_KEY by NAME). Its FREE tier
# (/api/v2/language/models/free, 4 pages of 200 read 11-29 16:5xZ) gives each model the Intelligence, Coding and Agentic indexes,
# six subject indexes, the median speed and the token prices; the full list is Pro. The table is fetched at most once a day,
# its last good copy kept (AA_KEEP), and joined to every router model by the slug or the family (model_scout.sm_lookup, never a
# guess between two). Attribution is required by its terms: router.json's sources name it.
AA_URL = 'https://artificialanalysis.ai/api/v2/language/models/free'
AA_KEEP = 'aa_last.json'
AA_REFRESH_S = 24 * 3600
AA_PAGES_MAX = 20
AA_FIELDS = {'intelligence': 'artificial_analysis_intelligence_index', 'coding': 'artificial_analysis_coding_index',
             'agentic': 'artificial_analysis_agentic_index', 'finance': 'artificial_analysis_finance_and_accounting_index',
             'strategy': 'artificial_analysis_strategy_and_ops_index', 'legal': 'artificial_analysis_legal_index',
             'health': 'artificial_analysis_healthcare_and_medical_index', 'engineering': 'artificial_analysis_engineering_index',
             'economics': 'artificial_analysis_economics_index'}


def aa_dash(name):
    """one spelling for a model name (pure): lower case, no vendor, dots, spaces and underscores as dashes (AA's slug
    'glm-5-3-flash' is our 'glm-5.3-flash')"""
    return re.sub(r'[.\s_]+', '-', str(name or '').strip().lower().split('/')[-1]).strip('-')


def aa_index(rows, now=None):
    """{dashed name: {the indexes, tps, ttft, price_in, price_out, slug}} of AA's free rows (pure but for the clock). A
    model released over MODEL_MAX_AGE_DAYS ago is left out (FRESH-ONLY); a row with no index but a measured speed or price
    is still kept (AA-JOIN-2, 12-04), so the table is not empty when the indexes lag; several variants of one base name
    (Reasoning / Non-reasoning / High / Minimal) keep the one AA rates highest"""
    now = time.time() if now is None else now
    out = {}
    for m in rows or []:
        if not released_fresh(m, now):
            continue
        ev = m.get('evaluations') or {}
        rec = {k: ev.get(v) for k, v in AA_FIELDS.items()}
        perf, pr = m.get('performance') or {}, m.get('pricing') or {}
        rec.update(tps=perf.get('median_output_tokens_per_second'), ttft=perf.get('median_time_to_first_token_seconds'),
                   price_in=pr.get('price_1m_input_tokens'), price_out=pr.get('price_1m_output_tokens'), slug=m.get('slug'),
                   released=released_at(m))                 # FRESH-ONLY-2: re-checked when the kept copy is read
        # AA-JOIN-2 (CODEX-VERIFY :158): a row with no index but a measured speed or price still informs the table
        if all(rec[k] is None for k in AA_FIELDS) and all(rec[k] is None for k in ('tps', 'ttft', 'price_in', 'price_out')):
            continue
        base = re.sub(r'\s*\([^)]*\)\s*', '', str(m.get('name') or '')).strip()
        for key in {aa_dash(m.get('slug')), aa_dash(base)} - {''}:
            old = out.get(key)
            if old is None or (rec.get('intelligence') or -1) > (old.get('intelligence') or -1):
                out[key] = rec
    return out


def kept_dated(kept):
    """FRESH-ONLY-3: True when every record of a kept copy carries its release time; a copy in the shape from before
    FRESH-ONLY-2 is stale at once, so it is fetched again instead of being dropped at read time for a day"""
    idx = (kept or {}).get('index') or {}
    return all(isinstance(r, dict) and r.get('released') is not None for r in idx.values())


def aa_keep(fetch_page, path, now, log=print):
    """the AA index: the kept copy while under a day old, else every page fetched and kept; the last good copy when a fetch
    fails or reads empty (as STEALTHMARK-KEEP)"""
    try:
        kept = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        kept = None
    if kept and now - float(kept.get('at') or 0) < AA_REFRESH_S and kept_dated(kept):
        return kept.get('index') or {}
    try:
        rows, page = [], 1
        while True:
            d = fetch_page(page) or {}
            if page > 1 and not d.get('data'):
                # AA-JOIN-2 (CODEX-VERIFY :183): a page the last one promised that comes back empty is a fault, never the
                # end - a partial table would replace the last good copy
                raise ValueError('page %d of a promised table came back empty' % page)
            rows += d.get('data') or []
            if not (d.get('pagination') or {}).get('has_more') or page >= AA_PAGES_MAX:
                break
            page += 1
        idx = aa_index(rows, now)
        if not idx:
            raise ValueError('no model with an index')
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'at': now, 'rows': len(rows), 'index': idx, 'attribution': 'https://artificialanalysis.ai/'}, f)
        _safe_replace(tmp, path)
        return idx
    except Exception as e:                                   # noqa: BLE001 (the router builds on the last good copy)
        log('[router] Artificial Analysis unreadable: %s' % C.err_text(e))
        return (kept or {}).get('index') or {}


def aa_join(r, out, now=None, key_reader=None, fetch=None, log=print):
    """AA-JOIN-3 (CODEX-VERIFY :1013 on the landed 230be318): an UNREADABLE key must not cost the kept copy.

    AA-JOIN-2 said 'with no key the kept copy still serves', and that was true only while vault_keys answered None. When V.key()
    RAISES - or vault_keys cannot be imported at all - the exception left main()'s AA try-block before aa_keep was ever called, so a
    router run with an unreadable key dropped every AA field instead of falling back to the last good copy: the fallback exists for
    exactly this hour. The key read is now its own guarded step, and whatever happens to it aa_keep runs; with no key its fetch
    raises the KeyError aa_keep is built to take, and the kept index serves."""
    now = time.time() if now is None else now
    aak = None
    try:
        reader = key_reader
        if reader is None:
            import vault_keys as V
            reader = V.key
        aak = reader('ARTIFICIAL_ANALYSIS_API_KEY')
    except Exception as e:                                   # noqa: BLE001 - the kept copy is the fallback, never a casualty
        log('[router] the AA key could not be read (%s): the kept copy still serves' % C.err_text(e))
    page = fetch if fetch is not None else (
        lambda p: aa_fetch(p, aak) if aak else (_ for _ in ()).throw(KeyError('no AA key here')))
    return apply_aa(r, aa_keep(page, os.path.join(out, AA_KEEP), now), now)


def apply_aa(r, aa, now=None):
    """each router model gains 'aa' (its AA record or None) and 'aa_join' (how it joined); the sources name AA -> r.
    FRESH-ONLY-2: a record past the age limit at this moment is left out, however long its copy was kept"""
    now = time.time() if now is None else now
    aa = {k: v for k, v in (aa or {}).items() if fresh_record(v, now)}
    for m in (r or {}).get('models') or []:
        rec, how = MS.sm_lookup(aa or {}, aa_dash(m.get('name') or m.get('model')))
        m['aa'] = {k: v for k, v in rec.items()} or None
        m['aa_join'] = how
    if isinstance((r or {}).get('sources'), dict):
        r['sources']['artificial_analysis'] = '%s (free tier; data by Artificial Analysis, https://artificialanalysis.ai/)' % AA_URL
    return r


# EPOCH-JOIN (engine 11-29; the admin: "the web is big ... other site that provide ... for free, that why we have the web and
# open source"): Artificial Analysis's free tier leaves Coding and Agentic empty. Epoch AI's open benchmark data
# (epoch.ai/data/benchmark_data.zip, 92 files read 11-29 18:0xZ, newest release 2026-06) gives each model its Epoch
# Capabilities Index and the benchmarks that measure coding (SWE-bench Verified), math (FrontierMath), knowledge (GPQA
# Diamond) and reasoning (ARC-AGI-2). Read in memory once a day, the last good copy kept; joined like AA, never a guess.
EPOCH_URL = 'https://epoch.ai/data/benchmark_data.zip'
EPOCH_KEEP = 'epoch_last.json'
EPOCH_FILES = {    # field: (file in the zip, score column)
    'eci': ('epoch_capabilities_index/eci_scores.csv', 'eci'),
    'swe': ('swe_bench_verified.csv', 'mean_score'),
    'math': ('frontiermath.csv', 'mean_score'),
    'gpqa': ('gpqa_diamond.csv', 'mean_score'),
    'arc2': ('arc_agi_2_external.csv', 'Score'),
}


# FRESH-ONLY (the admin 11-29 ~1 PM local: "models from 6 months ago are called ancient ... anything older than 1 year is
# useless .. i would even say 6 months"): a benchmark row of a model released over MODEL_MAX_AGE_DAYS ago, or with no release
# date, is left out of both outside sources, so a family join never hands a new model an old version's number. Measured on
# Epoch 11-29: within 180 days ECI 56 of 263 rows, GPQA 75 of 344, ARC-AGI-2 164 of 317, SWE-bench 1 of 35, FrontierMath 0.
MODEL_MAX_AGE_DAYS = 180


def released_at(row, keys=('Release date', 'release_date', 'date')):
    """the row's release date as unix time, or None (pure)"""
    import calendar
    for k in keys:
        s = str((row or {}).get(k) or '')[:10]
        try:
            return float(calendar.timegm(time.strptime(s, '%Y-%m-%d')))
        except ValueError:
            continue
    return None


def fresh_at(t, now):
    """FRESH-ONLY-2 (CODEX-VERIFY :245): within MODEL_MAX_AGE_DAYS and not in the future (a date over a day ahead is bad data)"""
    # FRESH-ONLY-3 (CODEX-VERIFY :262): a release date is a UTC day; a day after today's is bad data, with no tolerance
    return t is not None and 0 <= now - t <= MODEL_MAX_AGE_DAYS * 86400


def released_fresh(row, now, keys=('Release date', 'release_date', 'date')):
    """True when the row's model was released within MODEL_MAX_AGE_DAYS of `now` and not in the future (pure); an undated
    row is not fresh"""
    return fresh_at(released_at(row, keys), now)


def fresh_record(rec, now):
    """FRESH-ONLY-2 (CODEX-VERIFY :302): a kept index's record is re-checked at READ time, so a copy kept through failed
    refreshes never holds a model past the limit. FRESH-ONLY-3 (CODEX-VERIFY :275): a record with no release time (a copy
    kept from before FRESH-ONLY-2) has no age to check, so it is left out until a good fetch writes it again"""
    t = rec.get('released') if isinstance(rec, dict) else None
    try:
        return t is not None and fresh_at(float(t), now)
    except (TypeError, ValueError, OverflowError):
        return False


def fresh_view(rec, now):
    """FRESH-SCORE-KEEP (CODEX-VERIFY of FRESH-ONLY-3, :354): the record as of `now`, or None. A record that kept its score
    candidates (`_cands`: per field the (release, score) pairs that can still be the best later) shows, per field, the best score
    whose release is STILL fresh, and its `released` is the oldest release of the scores shown - an expired score is dropped, never
    the record, while a newer one is fresh. Only when no field has a fresh score is it None. A record with no candidates (a copy
    kept before this, or an AA record) is judged whole by fresh_record, as before (pure)"""
    cands = (rec or {}).get('_cands') if isinstance(rec, dict) else None
    if not isinstance(cands, dict) or not cands:
        return rec if fresh_record(rec, now) else None
    out, rels = {}, []
    for field, pairs in cands.items():
        best = None
        for item in pairs if isinstance(pairs, (list, tuple)) else []:
            # a candidate is exactly a [release, score] pair of real numbers (CODEX-VERIFY :328: a dict {0: .., 1: ..} and a triple were
            # read as pairs); a bool is no number, a string is no number
            if not isinstance(item, (list, tuple)) or len(item) != 2 or any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in item):
                continue
            try:
                rel, score = float(item[0]), float(item[1])
            except (TypeError, ValueError, OverflowError):                          # a number too big for a float
                continue
            if not (math.isfinite(rel) and math.isfinite(score)):
                continue
            # the exact scores decide, rounding is only for what is shown (CODEX-VERIFY :326: 90.03 and 90.04 tied at 90.0); an equal
            # score takes the NEWER release, which expires later
            if fresh_at(rel, now) and (best is None or score > best[1] or (score == best[1] and rel > best[0])):
                best = (rel, score)
        if best is not None:
            out[field] = round(best[1], 1)
            rels.append(best[0])
    if not out:
        return None
    out['released'] = min(rels)
    return out


def epoch_names(row):
    """the dashed names a row of an Epoch file is known by (pure): its version, model and display names and the
    model_versions list, each without its run variant ('glm-5.2_max' is glm-5.2)"""
    out = set()
    for k in ('Model version', 'Model', 'Display name'):
        v = str(row.get(k) or '').strip()
        if v:
            out.add(aa_dash(v.split('_')[0]))
    for v in re.split(r'[,;|]', str(row.get('model_versions') or '')):
        v = v.strip().strip('[]\'" ')
        if v:
            out.add(aa_dash(v.split('_')[0]))
    return out - {''}


def epoch_index(zip_bytes, now=None):
    """{dashed name: {eci, swe, math, gpqa, arc2}} from Epoch's zip (pure but for the clock): a fraction score becomes a
    percent, a model's best run per benchmark is kept, a model released over MODEL_MAX_AGE_DAYS ago is left out (FRESH-ONLY)"""
    now = time.time() if now is None else now
    import csv
    import io
    import zipfile
    z = zipfile.ZipFile(io.BytesIO(zip_bytes))
    have = set(z.namelist())
    out, rel_by = {}, {}                                  # rel_by: {name: {field: release of the row whose score is kept}}
    allc = {}                                             # {name: {field: [(release, score)]}} every fresh row, pruned to a staircase below
    exact_best = {}                                       # {name: {field: exact best score}} compared unrounded (fixes finding 1)
    for field, (fname, col) in EPOCH_FILES.items():
        if fname not in have:
            continue
        for row in csv.DictReader(io.TextIOWrapper(z.open(fname), encoding='utf-8', errors='replace')):
            if not released_fresh(row, now):
                continue
            try:
                v = float(str(row.get(col) or '').strip().rstrip('%'))
            except ValueError:
                continue
            if field != 'eci' and v <= 1.0:
                v *= 100.0
            t = released_at(row)
            for n in epoch_names(row):
                allc.setdefault(n, {}).setdefault(field, []).append((t, v))
                rec = out.setdefault(n, {})
                nb = exact_best.setdefault(n, {})
                if rec.get(field) is None or v > nb.get(field, v):
                    rec[field] = round(v, 1)
                    nb[field] = v
                    # FRESH-ONLY-3 (CODEX-VERIFY :319): the record ages with the OLDEST row whose score it keeps, so an old
                    # high score never rides a newer release's date past the limit
                    rel = rel_by.setdefault(n, {})
                    rel[field] = t
                    known = [x for x in rel.values() if x is not None]
                    if known:
                        rec['released'] = min(known)
    for n, fields in allc.items():                        # FRESH-SCORE-KEEP: newest first, keep a score only when it beats every newer one
        stair = {}
        for field, pairs in fields.items():
            best, keep = None, []
            for t, v in sorted(pairs, key=lambda p: (-p[0], -p[1])):
                if best is None or v > best:
                    keep.append([t, v])                           # the exact score: rounding is for display only
                    best = v
            stair[field] = keep
        if n in out:
            out[n]['_cands'] = stair
    return out


def epoch_keep(fetch, path, now, log=print):
    """the Epoch index: the kept copy while under a day old, else fetched and kept; the last good copy on a failure"""
    try:
        kept = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        kept = None
    if kept and now - float(kept.get('at') or 0) < AA_REFRESH_S and kept_dated(kept):
        return kept.get('index') or {}
    try:
        idx = epoch_index(fetch(), now)
        if not idx:
            raise ValueError('no scored model')
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'at': now, 'index': idx, 'source': EPOCH_URL}, f)
        _safe_replace(tmp, path)
        return idx
    except Exception as e:                                   # noqa: BLE001 (the router builds on the last good copy)
        log('[router] Epoch AI unreadable: %s' % C.err_text(e))
        return (kept or {}).get('index') or {}


def apply_epoch(r, idx, now=None):
    """each router model gains 'bench' (its Epoch record or None) and 'bench_join'; the sources name Epoch AI -> r.
    FRESH-ONLY-2: a record past the age limit at this moment is left out, however long its copy was kept"""
    now = time.time() if now is None else now
    idx = {k: w for k, w in ((k, fresh_view(v, now)) for k, v in (idx or {}).items()) if w is not None}   # FRESH-SCORE-KEEP
    for m in (r or {}).get('models') or []:
        rec, how = MS.sm_lookup(idx or {}, aa_dash(m.get('name') or m.get('model')))
        m['bench'] = dict(rec) if isinstance(rec, dict) and rec else None
        m['bench_join'] = how
    if isinstance((r or {}).get('sources'), dict):
        r['sources']['epoch'] = '%s (open data by Epoch AI, https://epoch.ai/data)' % EPOCH_URL
    return r


def epoch_fetch(timeout=90):
    import urllib.request
    try:
        t = float(timeout)
    except (TypeError, ValueError):
        t = 90.0
    if not (t > 0):                                       # 0, negative or NaN: normalize instead of crashing urlopen
        t = 90.0
    req = urllib.request.Request(EPOCH_URL, headers=dict(C.UA))
    with urllib.request.urlopen(req, timeout=t) as f:
        return f.read()


# BURN-SCOUT (engine 11-29; the admin ~11:1x AM local: "you build a plan ... in case of new stealth/premiew/free models that
# are unlimited for short time ... we should enter full burn mode on the free fleet"). STEALTH-BURN (CC fde9efb, 265080a)
# reads router_home/census/burn.json and puts its models first in every seat's and the phones' chain; engine wrote the
# first entry by hand (K2-Horizon). This writes it from the census each build: a model whose class is stealth, preview,
# unlimited or go-free (the short free windows), first seen by the scout within BURN_NEW_DAYS, and passing at least BURN_MIN
# of our 6 code-checked tasks (model_score.py; SCORE-SWEEP scores every free model within hours) burns for BURN_DAYS from its
# first sighting. An entry by hand (no 'auto') is kept as written; an auto entry whose model left the census, lost its class
# or its score, or whose days ran out, leaves. Never-dry stays: a burn route that refuses is passed over.
BURN_JSON = 'burn.json'
BURN_CLASSES = ('stealth', 'preview', 'unlimited', 'go-free')
BURN_NEW_DAYS = 7
BURN_DAYS = 7
BURN_MIN = 5


def burn_entries(models, seen, rates, now, kept=None):
    """the burn list (pure): the hand entries of `kept` as they are, then one auto entry per qualifying census model"""
    hand = [b for b in (kept or {}).get('burn') or [] if isinstance(b, dict) and not b.get('auto')]
    have = {(b.get('provider'), b.get('model')) for b in hand}
    auto = []
    for m in models or []:
        prov, model = str(m.get('provider') or ''), str(m.get('model') or '')
        if m.get('class') not in BURN_CLASSES or (prov, model) in have:
            continue
        first = (seen or {}).get('%s|%s' % (prov, model)) or {}
        t0_raw = first.get('first_seen')
        if t0_raw is None:                                # no first_seen at all: skip; a real 0 (Unix epoch) is valid
            continue
        try:
            t0 = float(t0_raw)
        except (TypeError, ValueError):
            continue
        if first.get('baseline') or now - t0 > BURN_NEW_DAYS * 86400:
            continue
        n, k = (rates or {}).get(score_key(prov, model)) or (0, 0)
        if not n or k < BURN_MIN:
            continue
        until = t0 + BURN_DAYS * 86400
        if until <= now:
            continue
        auto.append({'provider': prov, 'model': model, 'auto': True,
                     'until': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(until)),
                     'why': 'BURN-SCOUT: class %s, first seen %s, model_score %d of %d' % (
                         m.get('class'), time.strftime('%Y-%m-%d', time.gmtime(t0)), k, n)})
        have.add((prov, model))
    return {'burn': hand + auto, 'by': 'model_router BURN-SCOUT (hand entries kept)',
            'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))}


def burn_write(out, models, now, log=print):
    """read the scout's ledger and our scores, write burn.json when it changed -> the doc"""
    try:
        kept = json.load(open(os.path.join(out, BURN_JSON), encoding='utf-8'))
    except (OSError, ValueError):
        kept = {}
    if not isinstance(kept, dict):                        # a JSON scalar (0, null, NaN, huge int) is not an object
        kept = {}
    try:
        seen = json.load(open(os.path.join(out, MS.SEEN), encoding='utf-8'))
    except (OSError, ValueError):
        seen = {}
    try:
        import model_score as MSC
        rates = MSC.pass_rates()
    except Exception:                                        # noqa: BLE001 - CODEX-ANSWER (row t_261129192042e093d4,
        return kept or {'burn': []}                          # finding 2): a raising read is not a lost score - the
                                                             # list stands untouched, nothing is evicted or rewritten
    doc = burn_entries(models, seen, rates, now, kept)
    if [(b.get('provider'), b.get('model'), b.get('until')) for b in doc['burn']] != \
            [(b.get('provider'), b.get('model'), b.get('until')) for b in kept.get('burn') or []]:
        tmp = os.path.join(out, BURN_JSON + '.tmp')
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(doc, f, indent=1)
        _safe_replace(tmp, os.path.join(out, BURN_JSON))
        log('[router] BURN-SCOUT: the burn list is %s' % ', '.join('%s/%s' % (b['provider'], b['model']) for b in doc['burn']))
    return doc


def aa_fetch(page, key, timeout=40):
    import urllib.request
    req = urllib.request.Request('%s?page=%d' % (AA_URL, page), headers=dict(C.UA, **{'x-api-key': key, 'Accept': 'application/json'}))
    with urllib.request.urlopen(req, timeout=timeout) as f:
        return json.loads(f.read().decode('utf-8', 'replace') or '{}')


def areas_from(cat_entry, sm):
    """0-100 per area from one catalog entry (engine_helper's catalog.json) and its StealthMark record"""
    q = (cat_entry or {}).get('quality') or {}
    smq = q.get('stealthmark') or {}
    vals = q.get('vals') or {}
    ll = q.get('llmstats') or {}
    figs = {}
    for src in ('hf_readme', 'vendor_manual'):
        v = q.get(src) or {}
        for k, x in (v.get('figures') or {}).items():
            figs[k] = x
        for k, x in v.items():
            if isinstance(x, dict) and 'value' in x:
                figs[k] = x['value']
    pct = lambda x: None if isinstance(x, float) and math.isnan(x) else (x * 100 if isinstance(x, (int, float)) and x <= 1 else x)   # noqa: E731
    general = smq.get('general') if smq.get('general') is not None else (sm or {}).get('overall')
    return {
        'reasoning': _mean([general, (sm or {}).get('games')]),
        'coding': _mean([vals.get('SWE-bench Verified'), vals.get('LiveCodeBench v6'), vals.get('Terminal-Bench 2.1'),
                         pct(ll.get('swe_bench_verified_score')), figs.get('SWE-bench Verified'),
                         figs.get('LiveCodeBench v6'), figs.get('Terminal-Bench 2.1')]),
        'frontend': _mean([vals.get('Vibe Code')]),
        'visual': _mean([smq.get('visual')]),
        'knowledge': _mean([pct(ll.get('gpqa_score')), pct(ll.get('hle_score'))]),
    }


def kind_score(areas, kind, middle=None):
    """the benchmark score of a model for one task kind, 0-100; an area the model has no figure for counts at the middle
    of the known models (middle[area]), so a model with one high figure never outranks one measured everywhere; None when
    no area it needs is known"""
    w = KINDS[kind]
    known = lambda v: v is not None and not (isinstance(v, float) and math.isnan(v))   # noqa: E731
    if not any(known(areas.get(a)) for a in w):
        return None
    mid = middle or {}
    val = lambda a: areas[a] if known(areas.get(a)) else mid.get(a, 50.0)   # noqa: E731
    return round(sum(val(a) * x for a, x in w.items()) / sum(w.values()), 1)


def own_by_kind(archive):
    """{model: {kind: {cards, through_gate, wins}}} from the loop's archive (the niche prefix is the kind)"""
    out = {}
    if not archive or not os.path.isfile(archive):
        return out
    for line in open(archive, encoding='utf-8'):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        m, t, kind = e.get('model'), e.get('type'), str(e.get('niche') if e.get('niche') is not None else '').split(':')[0]
        if not m or kind not in KINDS or t not in ('card', 'proposal', 'verdict'):
            continue
        x = out.setdefault(C.norm(m), {}).setdefault(kind, {'cards': 0, 'through_gate': 0, 'wins': 0})
        if t == 'card':
            x['cards'] += 1
        elif t == 'proposal':
            x['through_gate'] += 1
        elif e.get('win'):
            x['wins'] += 1
    return out


def _num0(x):
    """float(x) as int, but NaN / missing / unreadable -> 0 (a NaN card or minute must not raise)."""
    try:
        v = float(x)
    except (TypeError, ValueError):
        return 0
    return 0 if math.isnan(v) else int(v)


def add_rooms(own, rooms):
    """the rooms' record (tools/loop2_live.py model_record, written by the live feed as own_rooms.json) added to the
    archive's: {kind: {model: {cards, gate, wins, loop_wins}}} -> own[model][kind] (cards, through_gate, wins)"""
    for kind, ms in (rooms or {}).items():
        if kind not in KINDS:
            continue
        for m, r in (ms or {}).items():
            x = own.setdefault(C.norm(m), {}).setdefault(kind, {'cards': 0, 'through_gate': 0, 'wins': 0})
            # a seat that works and closes nothing is tried too: every 30 minutes of its time counts as one chance
            x['cards'] += max(_num0(r.get('cards')), _num0(r.get('minutes')) // 30)
            # one scale with the archive: a screen that carries information is a proposal through the gate; a win is only
            # a layer whose arm later passed the loop's own screen (a room's "carries" is far easier than beating the trunk)
            x['through_gate'] += int(r.get('wins') or 0)
            x['wins'] += int(r.get('loop_wins') or 0)
    return own


WINDOW_KINDS = ('strategy', 'bug_hunt', 'review_diff')     # the room windows' cards are code work: project, review, fix
LAND_CACHE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'land_cache')


def stint_provider(st):
    """the router's provider of a stint: its model's prefix names the OpenCode route (Go or old gate), else the seat's provider"""
    m = str(st.get('model') or '')
    if m.startswith('opencode-go/'):
        return 'opencode-go'
    if m.startswith('opencode/'):
        return 'opencode'
    return st.get('provider')


def add_windows(own, cache=LAND_CACHE, by_provider=None):
    """11-03 (the admin: "you made a tool to review all our provider and models ... you just dont use or update your own
    tools"): the room windows' record, per stint (land_cache/<run>/score.json: model, answers, passed, minutes), added to the
    code kinds. Before this the router knew only the old loop's archive, so it ranked NVIDIA models that gave 0 answers in
    233 seat-minutes of room work. One scale with the archive: an answer (or 30 seat-minutes) is a card, a PASS is a
    proposal through the gate."""
    for d in (os.listdir(cache) if os.path.isdir(cache) else []):
        try:
            s = json.load(open(os.path.join(cache, d, 'score.json'), encoding='utf-8'))
        except (OSError, ValueError):
            continue
        for a in (s.get('agents') or []) if isinstance(s, dict) else []:
            for st in a.get('stints') or []:
                m = st.get('model')
                if not m:
                    continue
                for kind in WINDOW_KINDS:
                    cards = max(_num0(st.get('answers')), _num0(st.get('minutes')) // 30)
                    for book in (own, (by_provider.setdefault(stint_provider(st), {}) if by_provider is not None else None)):
                        if book is None:
                            continue
                        x = book.setdefault(C.norm(m), {}).setdefault(kind, {'cards': 0, 'through_gate': 0, 'wins': 0})
                        x['cards'] += cards
                        x['through_gate'] += int(st.get('passed') or 0)
    return own


INVENT_INDEX = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'invent', 'index.json')
FAKE = ('refused', 'near-copy')


def add_screen(own, path=None):
    """11-03 (the admin: "20k api calls in 1 hours but i see no improvment"): value, not PASS. The invent screen
    (tools/invent_screen.py) judges each invent PASS again: a wrapper module, a copy or a diff with no engine edit is taken
    back out of the model's proposals through the gate, and a knob that beat the live rules on the fleet A/B is a win
    (own_strength weighs a win 20 proposals). Strategy kind only: invent cards are strategy work."""
    try:
        ix = json.load(open(path or INVENT_INDEX, encoding='utf-8'))
    except (OSError, ValueError):
        return own
    if not isinstance(ix, dict):                          # a JSON scalar / null / list is not an object
        return own
    for e in ix.values():
        m = e.get('model')
        if not m:
            continue
        x = own.setdefault(C.norm(m), {}).setdefault('strategy', {'cards': 0, 'through_gate': 0, 'wins': 0})
        if e.get('state') in FAKE:
            x['through_gate'] = max(0, x['through_gate'] - 1)
        elif e.get('state') == 'beats':
            x['wins'] += 1
    return own


# ── limits ───────────────────────────────────────────────────────────────────────────────────────────────────────────

def limit_of(m, key, keys, learned, tiers=None, used=None):
    """{per_day, per_min, used_today, source} of one model on one key: learned (the first 429 of a day) over documented
    (engine_helper's rate_tiers.json, then the providers' own pages); used_today = the loop's and the rooms' calls"""
    lim = _limit(m, key, keys, learned, tiers or {})
    lim['used_today'] = int((used or {}).get('%s|%s' % (key, C.norm(m['model']))) or 0)
    _lent = (learned or {}).get('%s|%s' % (key, C.norm(m['model'])))
    _lent = _lent if isinstance(_lent, dict) else {}      # a non-dict learned entry is no window record
    w = _lent.get('window_429_days')
    if w:                                                    # 11-03: what the room windows met (add_window_limits)
        lim['window_429_days'] = w
        lim['source'] += '; our windows met its 429 on %d day(s), last %s' % (len(w), w[-1])
    wm = _lent.get('window_429_min')
    if wm:                                                   # DAY-CAP-RULE: a rate rest of minutes, shown, never a day
        lim['window_429_min'] = wm
        lim['source'] += '; a rate 429 of minutes (not a day) on %d day(s), last %s' % (len(wm), wm[-1])
    return lim


def add_window_limits(learned, cache=LAND_CACHE):
    """11-03: the room windows' own 429s (land_cache/<run>/cooling.json, kind RATE) into the learned limits, by the router's
    key|model (an OpenCode Go model without its 'opencode-go/', a old gate one without 'opencode/'): window_429_days = the UTC days
    a window cooled that model on that key. A model that never shows here at our full use is unlimited for us.
    DAY-CAP-RULE (the admin 12-08): only a route a day cap can bind (tools/day_cap.py: on OpenRouter its ':free' ids) gets a
    window_429_days; a 429 on a stealth / priced-0 route without ':free' is a short rate rest and goes to window_429_min,
    which no roster reads as a day."""
    for d in (os.listdir(cache) if os.path.isdir(cache) else []):
        try:
            cool = json.load(open(os.path.join(cache, d, 'cooling.json'), encoding='utf-8'))
            day = time.strftime('%Y-%m-%d', time.gmtime(os.path.getmtime(os.path.join(cache, d, 'cooling.json'))))
        except (OSError, ValueError):
            continue
        for k, v in (cool or {}).items():
            parts = str(k).split('|')
            if len(parts) != 3 or not isinstance(v, dict) or v.get('kind') != 'RATE':
                continue
            _prov, model, key = parts
            field = 'window_429_days' if DC.day_capped(_prov, model) else 'window_429_min'   # DAY-CAP-RULE
            model = model.split('/', 1)[1] if model.startswith(('opencode-go/', 'opencode/')) else model
            e = learned.setdefault('%s|%s' % (key, model), {})
            days = set(e.get(field) or [])
            days.add(day)
            e[field] = sorted(days)
    return learned


def _limit(m, key, keys, learned, tiers):
    lk = (learned or {}).get('%s|%s' % (key, m['model']))
    lk = lk if isinstance(lk, dict) else {}      # a non-dict learned entry carries no cap
    t = tiers.get({'orca': 'orcarouter'}.get(m['provider'], m['provider'])) or {}
    # DAY-CAP-RULE (the admin 12-08, after the fleet lost the stealth model): a learned count is a day cap only on a route a
    # day cap can bind (tools/day_cap.py: on OpenRouter only its ':free' ids). A stealth route (stealth/tinsel-alpha, price
    # 0, no ':free') that met '429 after 50 calls' had per_day 50 here; its 429 is a short rate rest, never a day.
    capped = DC.day_capped(m['provider'], m['model'], m.get('class'))
    cap = lk.get('cap') if capped else None
    if m['provider'] == 'nous':
        return {'per_day': cap, 'per_min': t.get('rpm', 400), 'source': 'documented: Nous %s a minute'
                % t.get('rpm', 400) + ('; learned %s a day' % cap if cap else '')}
    if m['provider'] == 'opencode' and capped and cap is None:
        return {'per_day': None, 'per_min': None, 'source': 'documented: one daily limit per key per free model (number '
                'learned at its first 429)'}
    if m['provider'] == 'opencode-go' and m.get('class') == 'go-free':
        return {'per_day': None, 'per_min': None, 'source': 'documented: OpenCode Go free model, unlimited'}
    if DC.family(m['provider']) == 'openrouter' and capped:
        credits = ((keys.get(key) or {}).get('usage') or {}).get('is_free_tier') is False
        return {'per_day': 1000 if credits else 50, 'per_min': 20,
                'source': 'documented: OpenRouter free model, %s' % ('a key with credits' if credits else 'a key without credits')}
    if m['provider'] == 'nvidia':
        return {'per_day': cap, 'per_min': 40, 'source': 'documented: Nvidia free tier 40 a minute'
                + ('; learned %s a day' % cap if cap else '')}
    if not capped:
        return {'per_day': None, 'per_min': None,
                'source': 'no day cap (stealth / priced 0, not :free): a 429 is a short rate rest, never a day'}
    if cap:
        return {'per_day': cap, 'per_min': None, 'source': 'learned: 429 after %s calls on %s' % (cap, lk.get('day'))}
    return {'per_day': None, 'per_min': None, 'source': 'none seen yet (learned at its first 429)'}


DEAD_DAYS = 7


def dead_now(learned, slot_key):
    d = (learned.get(slot_key) or {}).get('dead')
    if not d:
        return False
    try:
        # a future date is bad data, not a key that stays dead until it arrives: the age has a lower bound too
        return 0 <= time.time() - calendar.timegm(time.strptime(d, '%Y-%m-%d')) < DEAD_DAYS * 86400    # d is a UTC date
    except ValueError:
        return False


# ── the router ───────────────────────────────────────────────────────────────────────────────────────────────────────

def own_of(own, by_provider, provider, n):
    """a model's record: per kind, its own provider's record once that has OWN_TAKEOVER cards (the admin 11-03: the same
    name on two providers is not the same power: Beam on Go, Vercel and Nous each earn their own place), else the shared one"""
    o = dict(own.get(n) or {})
    for kind, v in ((by_provider or {}).get(provider, {}).get(n) or {}).items():
        if v.get('cards', 0) >= OWN_TAKEOVER:
            o[kind] = dict(v, by_provider=provider)
    return o


FREE_CLASSES = ('free', 'unlimited', 'go-free', 'stealth', 'preview')


def failing(rec):
    """FAILING-OWN: True when our own cards prove the model weak - FAIL_MIN_CARDS+ cards over all kinds and a win rate under
    FAIL_RATE (the census's own totals)"""
    tot = rec.get('own_total') or {}
    cards = int(tot.get('cards') or 0)
    return cards >= FAIL_MIN_CARDS and int(tot.get('wins') or 0) < FAIL_RATE * cards


HELPER_Q = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine_helper', 'quality')   # engine_helper's quality folder


# DOOR-ANSWER-SHARE (engine 11-23, site's DM 83459: 19:14-20:15Z NVIDIA answered 50 and timed out 117; muse-glimmer-30b
# 0/24, mistral-large-4-1t 0/17, step-5-preview 2/17 - yet they ranked by PASS, which only counts the answers they gave,
# so the door tried them first on many walks). A model with DOOR_MIN_TRIES or more door tries has every kind score
# multiplied by its answer share ok / (ok + timed_out + errors); rate-limited tries count as neither. The door's counts
# are site's hub data artifact; without it the router ranks as before.
DOOR_REL = 'site/current/data/door-tries.json'
DOOR_MIN_TRIES = 20


def door_tries(call=None):
    """{model key: {ok, timed_out, rate_limited, errors}} from site's door-tries artifact; {} when it is not there"""
    try:
        if call is None:
            cc_dir = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
            if cc_dir not in sys.path:
                sys.path.append(cc_dir)                             # appended: tools stays first (kill test 429_g6)
            import cc
            call = cc.Hub('engine').call
        d = json.loads((call('/api/artifacts/read?rel=' + DOOR_REL) or {}).get('body') or '{}')
        return d.get('models') if isinstance(d.get('models'), dict) else {}
    except Exception:                                               # noqa: BLE001 - no door data: rank as before
        return {}


def apply_door_share(r, door):
    """the router document with each door-tried model's kind scores times its answer share and the routes re-sorted
    (a stable sort, so ties keep the build's order); the model carries 'door' with its counts"""
    if not door:
        return r
    by = {}
    for m in r.get('models') or []:
        t = door.get('%s/%s' % (m.get('provider'), m.get('model'))) or door.get(str(m.get('model')))
        if not isinstance(t, dict):
            continue
        ok, to, er, rl = (int(t.get(k) or 0) for k in ('ok', 'timed_out', 'errors', 'rate_limited'))
        # RATE-RESPECT (engine 12-04, row t_2612041427522a43a5; the admin ~14:2xZ: "why such spam? they will ban us"): a
        # rate-limited try is a try with no answer. Left out, openrouter particle-1:free (1,411 answers, 4,023 refusals in
        # the door's 24 h) kept its full score, stayed first in the phones' walk and drew a 429 on most phone calls
        n = ok + to + er + rl
        if n < DOOR_MIN_TRIES:
            continue
        share = ok / float(n)
        m['door'] = {'ok': ok, 'timed_out': to, 'errors': er, 'rate_limited': rl, 'share': round(share, 2)}
        for ks in (m.get('kind_score') or {}).values():
            if isinstance(ks, dict) and ks.get('score') is not None:
                ks['score'] = round(float(ks['score']) * share, 1)
                ks['by'] = '%s; x %.2f door answer share (%d of %d tries%s)' % (
                    ks.get('by') or '', share, ok, n, ', %d rate-limited' % rl if rl else '')
        by[(m.get('provider'), m.get('model'))] = m
    for kind, routes in (r.get('routes') or {}).items():
        for e in routes:
            m = by.get((e.get('provider'), e.get('model')))
            if m and isinstance((m.get('kind_score') or {}).get(kind), dict):
                e['score'], e['by'] = m['kind_score'][kind]['score'], m['kind_score'][kind]['by']
        routes.sort(key=lambda e: -(e.get('score') if e.get('score') is not None else -1e9))
    return r


# FREE-BAKEOFF (engine_helper 11-23, row t_2611232335161ac1e7; the admin's Yes on review rv_de9eb951033a): tools/free_bakeoff.py
# scores the free chain's models on 10 known-answer phone judge cards (records/bakeoff_<date>.jsonl). free_route_publish
# ranks the chain by these kind scores and seat_model_sync gives each seat its own provider's first route, so: the baked
# models take their own scores (after the door share) in bake-off order, one score per model on every provider (the chain
# reads a model's best over its doors), and the winner's is the best free score + 1. Only a bake-off BAKEOFF_DAYS old or
# newer counts; without one the router ranks as before.
BAKEOFF_GLOB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'records', 'bakeoff_*.jsonl')
BAKEOFF_DAYS = 8
# PROVIDER-TABLES (engine_helper 11-27, row t_261127141337f10c5f): a bake-off ranks models against each other. 11-24's file held
# ONE measured model (gemini-3-flash-preview, 5 of 10 right): 'place 1 of 1' lifted it above every free model (config 38.8,
# research 52.8) over beam-free's 33-card record, and an unknown model sat first in every chain. Fewer than this many measured
# models is no comparison: nothing moves.
BAKEOFF_MIN_MEASURED = 2


def bakeoff_rows(pattern=None, now=None):
    """the newest bake-off's rows, or [] when there is none or it is over BAKEOFF_DAYS old"""
    files = sorted(f for f in glob.glob(pattern or BAKEOFF_GLOB)
                   if re.search(r'bakeoff_\d{4}-\d{2}-\d{2}\.jsonl$', os.path.basename(f)))
    pick = None                                       # newest file whose date actually parses (a stray 2026-13-01 sorts last but is no date)
    for f in reversed(files):
        day = re.search(r'bakeoff_(\d{4}-\d{2}-\d{2})\.jsonl$', os.path.basename(f))
        try:
            stamp = calendar.timegm(time.strptime(day.group(1), '%Y-%m-%d')) if day else None
        except ValueError:
            continue
        if stamp is not None:
            pick, pick_stamp = f, stamp
            break
    if pick is None or (now or time.time()) - pick_stamp > BAKEOFF_DAYS * 86400:
        return []
    rows = []
    try:
        for ln in open(pick, encoding='utf-8'):
            try:
                rows.append(json.loads(ln))
            except ValueError:
                continue
    except OSError:
        return []
    return [x for x in rows if isinstance(x, dict) and x.get('model')]


def bake_norm(model):
    """one name per model across doors and vendors (free_bakeoff.norm): ':free' / '-free', case and the vendor dropped"""
    m = str(model or '').strip().lower()
    for tail in (':free', '-free'):
        if m.endswith(tail):
            m = m[:-len(tail)]
    return m.rsplit('/', 1)[-1]


def is_public(ks):
    """PUBLIC-FIRST: a kind score that stands on a public benchmark (build's 'benchmarks', public_aa's 'public: AA')"""
    return isinstance(ks, dict) and str(ks.get('by') or '').startswith(('benchmarks', 'public'))


AA_FIT_MIN = 5                   # models with both a benchmark score and an AA index before the AA line is drawn


def aa_field(kind):
    """the Artificial Analysis index that stands for a kind: Coding for the code kinds, else Intelligence"""
    return 'coding' if (KINDS.get(kind) or {}).get('coding', 0) >= 0.5 else 'intelligence'


def _line(pairs):
    """least-squares (a, b) of y = a + b x over [(x, y)], or None when the slope is not positive"""
    if not pairs:
        return None
    n = float(len(pairs))
    mx, my = sum(x for x, _ in pairs) / n, sum(y for _, y in pairs) / n
    sxx = sum((x - mx) ** 2 for x, _ in pairs)
    if sxx <= 0:
        return None
    b = sum((x - mx) * (y - my) for x, y in pairs) / sxx
    return (my - b * mx, b) if b > 0 else None


def public_aa(r):
    """PUBLIC-FIRST: a free model with an Artificial Analysis index and no public benchmark score for a kind takes that index
    on the benchmark scale (a least-squares line over the models that have both, AA_FIT_MIN or more), times its door answer
    share (health only demotes); a failing model stays where it is. The routes are re-sorted -> r"""
    mods = [m for m in r.get('models') or [] if isinstance(m, dict) and m.get('class') in FREE_CLASSES]
    moved = {}
    for kind in KINDS:
        f = aa_field(kind)

        def idx(m):
            aa = m.get('aa') if isinstance(m.get('aa'), dict) else {}
            v = aa.get(f) if isinstance(aa.get(f), (int, float)) else aa.get('intelligence')
            return float(v) if isinstance(v, (int, float)) and math.isfinite(v) else None   # NaN is no index: it would poison the line
        pairs = [(idx(m), float(ks['bench'])) for m in mods for ks in [(m.get('kind_score') or {}).get(kind)]
                 if isinstance(ks, dict) and isinstance(ks.get('bench'), (int, float)) and math.isfinite(ks['bench']) and idx(m) is not None]
        line = _line(pairs) if len(pairs) >= AA_FIT_MIN else None
        if not line:
            continue
        a, b = line
        for m in mods:
            ks = (m.get('kind_score') or {}).get(kind)
            if not isinstance(ks, dict) or ks.get('bench') is not None or idx(m) is None or failing(m):
                continue
            _door = m.get('door') if isinstance(m.get('door'), dict) else {}
            _raw = _door.get('share', 1.0)          # share null (JSON) means no measured share: the 1.0 default stands, never float(None)
            share = float(_raw) if isinstance(_raw, (int, float)) and math.isfinite(_raw) else 1.0
            ks['score'] = round((a + b * idx(m)) * share, 1)
            ks['by'] = 'public: AA %s index %g on the benchmark scale (line over %d models)%s' % (
                f, idx(m), len(pairs), '; x %.2f door answer share' % share if m.get('door') else '')
            moved[((m.get('provider'), m.get('model')), kind)] = (ks.get('score'), ks.get('by'))
    for kind, routes in (r.get('routes') or {}).items():
        for e in routes:
            got = moved.get(((e.get('provider'), e.get('model')), kind))   # per kind: a kind this model was not moved for keeps its route
            if got is not None:
                e['score'], e['by'] = got
        routes.sort(key=lambda e: -(e.get('score') if e.get('score') is not None else -1e9))
    return r


def apply_bakeoff(r, rows):
    """the router document with the baked free models' kind scores in bake-off order and the routes re-sorted; each baked
    model carries 'bakeoff' {right, of, median_s, place}"""
    # only a MEASURED model moves (free_bakeoff: it replied to MIN_ANSWERED cards or more): 11-24's first run had five models
    # that only met rate limits, and scoring those 0 of 10 would demote them for capacity, which the door share already reads
    rows = [x for x in rows or [] if x.get('measured', int(x.get('answered') or 0) >= 6)]
    if len({x.get('base') or bake_norm(x.get('model')) for x in rows}) < BAKEOFF_MIN_MEASURED:    # distinct MODELS (CODEX-VERIFY: two rows of one model)
        return r
    order = sorted(rows, key=lambda x: (-int(x.get('right') or 0), x.get('median_s') if x.get('median_s') is not None else 1e9,
                                        str(x.get('base') or '')))
    place = {}
    for x in order:
        place.setdefault(x.get('base') or bake_norm(x.get('model')), (len(place), x))
    free = [m for m in r.get('models') or [] if isinstance(m, dict) and m.get('class') in FREE_CLASSES
            and bake_norm(m.get('model')) in place]
    if not free:                                                    # no baked model in this document: as before
        return r
    for kind in sorted({k for m in free for k in (m.get('kind_score') or {})}):
        best_free = max([float(ks['score']) for m in r.get('models') or [] if isinstance(m, dict) and m.get('class') in FREE_CLASSES
                         for ks in [(m.get('kind_score') or {}).get(kind)] if isinstance(ks, dict) and ks.get('score') is not None]
                        or [0.0])
        # PUBLIC-FIRST: the bake-off (10 of our own cards) is a small judge of our own: it never moves a public score and
        # never lifts a model past the lowest public score of the kind (before it, its #1 went to best_free + 1)
        pub = [float(ks['score']) for m in r.get('models') or [] if isinstance(m, dict) and m.get('class') in FREE_CLASSES
               for ks in [(m.get('kind_score') or {}).get(kind)] if is_public(ks) and ks.get('score') is not None]
        cap = round(min(pub) - 0.1, 1) if pub else None
        own = {}                                                    # base -> this kind's score (the best over its doors)
        for m in free:
            ks = (m.get('kind_score') or {}).get(kind)
            if isinstance(ks, dict) and ks.get('score') is not None and not is_public(ks):
                b = bake_norm(m.get('model'))
                own[b] = max(own.get(b, -1e9), float(ks['score']))
        bases = sorted(own, key=lambda b: place[b][0])
        # LIFT-ONLY (11-24 run 2 on the live router): a swap of the baked models' scores gave beam-free (2nd) particle's
        # 54.6 for its own 67.1, so a model that passed would lose its seats to an untested one (and PROVIDER-GAP could cut
        # it). From the last place up, each is lifted to just above the one after it; no score is ever lowered.
        new, floor = {}, None
        for b in reversed(bases):
            lift = own[b] if floor is None else round(floor + 0.1, 1)
            new[b] = max(own[b], lift if cap is None else min(lift, cap))      # never lowered, never past a public score
            floor = new[b]
        if bases and place[bases[0]][0] == 0 and cap is None:
            new[bases[0]] = max(new[bases[0]], round(best_free + 1, 1))
        for m in free:
            ks = (m.get('kind_score') or {}).get(kind)
            b = bake_norm(m.get('model'))
            if isinstance(ks, dict) and ks.get('score') is not None and b in new:
                p, x = place[b]
                ks['score'] = round(new[b], 1)
                ks['by'] = '%s; bake-off %d of %d right, place %d of %d' % (ks.get('by') or '', int(x.get('right') or 0),
                                                                          int(x.get('of') or 0), p + 1, len(place))
    by = {}
    for m in free:
        p, x = place[bake_norm(m.get('model'))]
        m['bakeoff'] = {'right': x.get('right'), 'of': x.get('of'), 'median_s': x.get('median_s'), 'place': p + 1,
                        'at': x.get('at')}
        by[(m.get('provider'), m.get('model'))] = m
    for kind, routes in (r.get('routes') or {}).items():
        for e in routes:
            m = by.get((e.get('provider'), e.get('model'))) if isinstance(e, dict) else None
            if m and isinstance((m.get('kind_score') or {}).get(kind), dict):
                e['score'], e['by'] = m['kind_score'][kind]['score'], m['kind_score'][kind]['by']
        if all(isinstance(e, dict) for e in routes):
            routes.sort(key=lambda e: -(e.get('score') if e.get('score') is not None else -1e9))
    return r


# MODEL-SCORES (a) (engine 12-04, row t_26120412481890354e; the admin through site ~12:2xZ: "maybe there is a stealth model
# we don't use because our systems never scored them"): measured 13:55Z, 37 of 91 router models had a kind read 'unknown:
# below every measured model (tried last)' - orca deepseek-v4-flash-free among them in all 8 kinds with 9 strategy cards and
# 4 wins, because a model's own cards counted only from OWN_TAKEOVER (20) of one kind. A model with no benchmark now takes
# its strongest piece of OUR evidence short of a takeover: its cards of this kind, our code-checked tasks (model_score.py),
# or its cards of other kinds (at most half). Its place on the kind's scale is its strength's rank among the models with
# the same evidence (floor .. top), and its score moves from the unknown score toward that place by n / (n + OWN_TAKEOVER):
# 9 cards move it 31 %, 6 code tasks 23 %, so one lucky card never jumps it over a measured model (the 11-03 gemma lesson).
# A model with a benchmark or a takeover record is scored as before; a model with no evidence at all is still tried last.
EVIDENCE_CROSS = 0.5     # cards of other kinds count at most half as much as the same number of cards of this kind


def score_key(prov, model):
    """model_score's (provider, model) for a census row: its record names the Go plan 'opencode' and drops -aN suffixes"""
    return ('opencode', 'opencode-go/' + model) if prov == 'opencode-go' else (re.sub(r'-a\d+$', '', prov), model)


def _place_share(x, others):
    """x's place among others, 0..1: the share below it, a tie counting half; 0.5 when there is no other"""
    if not others:
        return 0.5
    return (sum(1 for o in others if o < x) + 0.5 * sum(1 for o in others if o == x)) / len(others)


def evidence_scores(usable, kind, rates, floor, top, only, unknown=None):
    """{(provider, name): (score, by)} for the models of `only` (no benchmark, no takeover) whose evidence is our own short of a
    takeover (see MODEL-SCORES (a) above), each ranked against every usable model with the same evidence; none: left out"""
    u = floor - 1 if unknown is None else unknown          # PUBLIC-FIRST passes the unknown score of the kind itself
    kind_s, rate_s, tot_s, cand = {}, {}, {}, {}
    for r in usable:
        pk = (r['provider'], r['name'])
        o = r['own'].get(kind) or {}
        if o.get('cards', 0) > 0:
            kind_s.setdefault(pk, C.own_strength(o))
        e = (rates or {}).get(score_key(r['provider'], r['model'])) or (0, 0)
        t, k, door = e[0], e[1], (e[2] if len(e) > 2 else '')
        if t:
            rate_s.setdefault(pk, k / float(t))
        tot = r.get('own_total') or {}
        if tot.get('cards', 0) > 0:
            tot_s.setdefault(pk, C.own_strength(tot))
        cand.setdefault(pk, (r, o, t, k, tot, door))
    out = {}
    for pk, (r, o, t, k, tot, door) in cand.items():
        if pk not in only:
            continue
        n = int(o.get('cards', 0))
        nt = int(tot.get('cards', 0)) - n
        ev = []
        if n > 0:
            ev.append((n / float(n + OWN_TAKEOVER), _place_share(kind_s[pk], [v for q, v in kind_s.items() if q != pk]),
                       'own record (shrunk): %d cards of this kind, %d wins' % (n, int(o.get('wins') or 0))))
        if t:
            ev.append((t / float(t + OWN_TAKEOVER), _place_share(rate_s[pk], [v for q, v in rate_s.items() if q != pk]),
                       'our code tasks (shrunk): %d of %d passed' % (k, t)))
        if nt > 0:
            ev.append((EVIDENCE_CROSS * nt / float(nt + OWN_TAKEOVER),
                       _place_share(tot_s[pk], [v for q, v in tot_s.items() if q != pk]),
                       'own record on other kinds (shrunk): %d cards, %d wins'
                       % (nt, int(tot.get('wins') or 0) - int(o.get('wins') or 0))))
        if ev:
            w, p, by = max(ev, key=lambda e: e[0])
            place = floor + (top - floor) * p
            out[pk] = (round(u + (place - u) * w, 1), by)
        elif door:
            # every try of our code tasks failed at the door: a refusal (400/401/402/403/404) is measured - it goes below
            # the unknowns; a busy door (429, 5xx, a timeout) says nothing of the model and stays level with them
            code = re.search(r'HTTP Error (\d+)', door)
            code = int(code.group(1)) if code else 0
            if code == 429 or code >= 500 or 'imeout' in door or 'timed out' in door.lower():
                out[pk] = (round(u, 1), 'door busy on our code tasks: %s (no answer yet, tried last)' % door)
            else:
                out[pk] = (round(u - 0.5, 1), 'door refused our code tasks: %s (tried after the unknowns)' % door)
    return out


def door_only(record):
    """{(provider, model): (0, 0, why)} for each model of model_score's record that never answered - every row a failed call:
    its commonest reason, the count and the last day - so build says 'door refused' or 'door busy', not 'unknown'"""
    fails, answered, last = {}, set(), {}
    try:
        for line in open(record, encoding='utf-8'):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            k = (r.get('provider'), r.get('model'))
            why = str(r.get('why') or '')
            if why.startswith('call failed'):
                c = fails.setdefault(k, {})
                w = why[len('call failed: '):].replace('HTTPError ', '')
                c[w] = c.get(w, 0) + 1
                last[k] = max(last.get(k, ''), str(r.get('at') or '')[:10])
            else:
                answered.add(k)
    except OSError:
        return {}
    out = {}
    for k, c in fails.items():
        if k in answered:
            continue
        w = max(c, key=c.get)
        out[k] = (0, 0, '%s x%d, last %s' % (w, c[w], last[k]))
    return out


def build(census, catalog, sm, own, learned, tiers=None, used=None, by_provider=None, rates=None):
    """the router document: every callable model with its areas, limits per key and score per kind; the routes"""
    census = census if isinstance(census, dict) else {'models': [], 'keys': {}}   # a failed census (None) builds an empty router, never AttributeError
    cat = (catalog or {}).get('models') or {}
    models = []
    for m in census.get('models') or []:
        n = C.norm(m['model'])
        smr, sm_join = MS.sm_lookup(sm, n)               # MODEL-SCOUT: the family join (qwen4-max <- qwen4-max-preview)
        areas = areas_from(cat.get(n), smr)
        cls = m['class']
        if cls == 'free' and smr.get('stealth'):
            cls = 'stealth'
        rec = {'provider': m['provider'], 'model': m['model'], 'name': n, 'class': cls, 'reach': m['reach'],
               'keys': m['keys'], 'areas': areas, 'stealthmark': smr.get('overall'), 'stealthmark_join': sm_join,
               'context': m.get('context'), 'max_out': m.get('max_out'), 'size_from': m.get('size_from'), 'tags': m.get('tags') or [],
               'forge_power': m.get('forge_power'),
               'limits': {k: limit_of(m, k, census.get('keys') or {}, learned, tiers, used) for k in m['keys']},
               'own': own_of(own, by_provider, m['provider'], n), 'kind_score': {},
               'own_total': m.get('own') or {},           # FAILING-OWN: the census's totals over every kind (cards, wins)
               # a (key, model) that refused a real call (401/403/404) stays out DEAD_DAYS (the loop writes it in limits.json)
               'live_keys': [k for k in m['keys'] if not dead_now(learned, '%s|%s' % (k, m['model']))],
               'dead_keys': [k for k in m['keys'] if dead_now(learned, '%s|%s' % (k, m['model']))]}
        models.append(rec)
    # the middle of each area over the models that have it: an unknown area counts at it
    middle = {a: statistics.median([m['areas'][a] for m in models if m['areas'][a] is not None] or [50.0]) for a in AREAS}
    for rec in models:
        for kind in KINDS:
            o = rec['own'].get(kind) or {}
            rec['kind_score'][kind] = {'bench': kind_score(rec['areas'], kind, middle), 'own_cards': o.get('cards', 0)}
    routes = {}
    for kind in KINDS:
        # the Go plan's free models are routes of their own: unlimited on the plan's limits page (the admin 11-02 23:5xZ,
        # "Beam Free is unlimited"), not twins of the old gate's free models
        usable = [r for r in models if r['class'] in FREE_CLASSES and r['live_keys']]
        known = [r['kind_score'][kind]['bench'] for r in usable if r['kind_score'][kind]['bench'] is not None]
        middle = statistics.median(known) if known else 50.0
        # PUBLIC-FIRST (the admin 12-06 21:37Z via site 99841: "tinsel alpha is one of the strongest if not the strongest from
        # all the free fleet!! but the stupid router sending the tasks to weak agents instead"; the rule from then: free models
        # rank by their PUBLIC score, strongest first, health only demotes, our own small judges never outrank a public score).
        # Before it a model with OWN_TAKEOVER cards of a kind took a benchmark slot by its own record (hy3-free 61.3 'own
        # record, 577 cards' over public scores), and our own evidence was placed inside the public range. Now a public score
        # stands as it is; our own record orders only ties (spread_ties) and the models with no public score, which all sit
        # BELOW the lowest public score of the kind (evidence between floor - 1 and floor - 0.1; unknown at floor - 1 and
        # failing at floor - 2 as before).
        floor = min(known or [middle])
        top = max(known or [middle])
        evid = evidence_scores([r for r in usable if not failing(r)], kind, rates, floor - 0.9, floor - 0.1,
                               {(r['provider'], r['name']) for r in usable if r['kind_score'][kind]['bench'] is None},
                               unknown=floor - 1)
        for r in usable:
            ks = r['kind_score'][kind]
            pk = (r['provider'], r['name'])
            if failing(r):
                tot = r.get('own_total') or {}
                ks.update(score=round(floor - 2, 1), by='own record: failing, %d wins of %d of our cards (tried after every '
                          'other model)' % (int(tot.get('wins') or 0), int(tot.get('cards') or 0)))
            elif ks['bench'] is not None:
                ks.update(score=ks['bench'], by='benchmarks')
            elif pk in evid:                             # MODEL-SCORES (a): our own evidence short of a takeover
                ks.update(score=evid[pk][0], by=evid[pk][1])
            else:
                # 11-03: an unknown model sat at the middle, level with deepseek's own record, so gemma-2b and fuyu-8b
                # outranked real ones (the admin: "should be all the strongest not the weakests"). It goes below every
                # model with any evidence; among the unknowns forge's power on our cards orders them
                ks.update(score=round(floor - 1, 1), by='unknown: below every measured model (tried last)')
        order = sorted(usable, key=lambda r: (-r['kind_score'][kind]['score'], -(r.get('forge_power') or 0), r['provider'], r['model']))
        routes[kind] = [{'provider': r['provider'], 'model': r['model'], 'keys': r['live_keys'], 'score': r['kind_score'][kind]['score'],
                         'by': r['kind_score'][kind]['by']} for r in order]
    return {'schema': 'b4l.model_router/1', 'written': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'by': 'engine (tools/model_router.py)', 'kinds': KINDS, 'own_takeover': OWN_TAKEOVER,
            'keys': census.get('keys'), 'models': models, 'routes': routes,
            'sources': {'stealthmark': STEALTHMARK, 'catalog': 'engine_helper quality/catalog.json (%s)' %
                        ((catalog or {}).get('read_at') or 'not on this machine')}}


# PROVIDER-TABLES-3 #2 TIES (11-27: the top 3 of research / lever / bug_hunt / visual shared one score): an own-record model
# takes the benchmark slot of the model it outranks (see build), so it sat level with a model that has no record at all,
# and the unknowns all sit at one floor. Within a run of equal scores the model with the better own record of that kind
# goes first (strength, then cards: gemma-4-31b with 284 answers before two with none); then each place gets its own
# score, spread over less than the gap to the next lower group, so no model passes one it was level with or below.
def own_tie_key(o):
    o = o if isinstance(o, dict) else {}
    cards = int(o.get('cards') or 0)
    strength = (int(o.get('through_gate') or 0) + 20 * int(o.get('wins') or 0)) / (cards + 2.0) if cards else 0.0
    return (-strength, -cards)


def spread_ties(r):
    """the router document with every run of equal route scores ordered by the models' own record of the kind and given
    distinct scores (the model's kind_score follows); a route without ties is left byte for byte"""
    mods = {(m.get('provider'), m.get('model')): m for m in r.get('models') or [] if isinstance(m, dict)}
    for kind, routes in (r.get('routes') or {}).items():
        i = 0
        while i < len(routes):
            j = i + 1
            while j < len(routes) and routes[j].get('score') == routes[i].get('score'):
                j += 1
            if j - i > 1 and routes[i].get('score') is not None:
                m_of = lambda e: mods.get((e.get('provider'), e.get('model'))) or {}   # noqa: E731
                run = sorted(routes[i:j], key=lambda e: own_tie_key((m_of(e).get('own') or {}).get(kind)))
                top = float(routes[i]['score'])
                below = float(routes[j]['score']) if j < len(routes) and routes[j].get('score') is not None else top - 1.0
                step = min(0.1, (top - below) / len(run))
                # TIES-VERIFY (12-01): a run where every model holds the same own record (most often none at all) was
                # ordered by the build (forge power, provider, model), so its note must not claim a record decided it;
                # a model with no card of the kind never claims '0 cards' either - none of its own decided anything
                keys = [own_tie_key((m_of(e).get('own') or {}).get(kind)) for e in run]
                rule = ('own record decides' if len(set(keys)) > 1
                        else 'equal own records: the build order stands')
                for n, e in enumerate(run):
                    cards = int(((m_of(e).get('own') or {}).get(kind) or {}).get('cards') or 0)
                    e['score'] = round(top - step * n, 3)
                    e['by'] = '%s; tie at %s: %s (%s)' % (e.get('by') or '', top, rule,
                                                          '%d cards' % cards if cards else 'no own cards')
                    ks = (m_of(e).get('kind_score') or {}).get(kind)
                    if isinstance(ks, dict) and ks.get('score') is not None:
                        ks['score'] = e['score']
                routes[i:j] = run
            i = j
    return r


def key_md(r):
    """KEY-MAP (the admin 11-16 02:4xZ: "mark those models with the keys they are on so it will always easy for you to
    manage"): one row per key we hold - its provider, its state, the free models that answer on it (best first by the
    bug_hunt route), and the models a learned 429 has taken off it for now."""
    if not r.get('keys'):
        return []
    rank = {}
    for i, x in enumerate((r.get('routes') or {}).get('bug_hunt') or []):
        rank.setdefault((x['provider'], x['model']), i)
    L = ['## Keys: which free models each key serves', '',
         '| key | provider | state | free models live on it (best first) | off it now (learned 429) |', '|---|---|---|---|---|']
    for key, k in sorted((r.get('keys') or {}).items()):
        k = k if isinstance(k, dict) else {}
        live = sorted([m for m in r.get('models') or [] if m.get('class') in FREE_CLASSES and key in (m.get('live_keys') or [])
                       and m.get('provider') != 'opencode'],   # NO-OLD-GATE (the admin 11-16): the old free gate is no route
                      key=lambda m: (rank.get((m['provider'], m['model']), 10 ** 6), m['model']))
        dead = [m['model'] for m in r.get('models') or [] if key in (m.get('dead_keys') or [])]
        L.append('| %s | %s | %s | %s | %s |' % (key, k.get('provider', ''), k.get('state', ''),
                                                 ('%d: ' % len(live) + ', '.join(m['model'] for m in live[:8]) + (' ...' if len(live) > 8 else '')) if live else 'none',
                                                 ', '.join(dead) or '-'))
    return L + ['']


def as_md(r):
    L = ['# Model router (engine, %s)' % r['written'], '',
         'Every free model our keys reach, what it is good at (0-100 per area, public benchmarks), what it did for us, its limits '
         'per key, and the order the loop calls them in for each task kind. No model call was made to build it. A model is '
         'ranked on public benchmarks (an Artificial Analysis index on the same scale where it has no other); our own record '
         'orders only ties and the models with no public score, below every public one (PUBLIC-FIRST, the admin 12-06; the '
         'old takeover after %d cards is gone). Refreshed every 6 h on the box.' % r['own_takeover'], '']
    for kind, route in r['routes'].items():
        L += ['## Route: %s (%s)' % (kind, ', '.join('%s %d%%' % (a, 100 * w) for a, w in r['kinds'][kind].items())), '',
              '| # | score | by | model | provider | keys |', '|---|---|---|---|---|---|']
        for i, x in enumerate(route[:15], 1):
            L.append('| %d | %s | %s | %s | %s | %s |' % (i, x['score'], x['by'], x['model'], x['provider'], ' '.join(x['keys'])))
        L.append('')
    L += ['## Models', '', '| model | provider | class | reasoning | coding | frontend | visual | knowledge | StealthMark | our cards '
          '(config/lever/strategy) | wins | limit (first key) |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for m in sorted(r['models'], key=lambda m: (m['class'] == 'go-quota', m['provider'], m['model'])):
        a = m['areas']
        o = m['own']
        lim = next(iter(m['limits'].values()), {}) if m['limits'] else {}
        L.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            m['model'], m['provider'], m['class'], *(('' if a[x] is None else a[x]) for x in AREAS),
            '' if m['stealthmark'] is None else m['stealthmark'],
            '/'.join(str((o.get(k) or {}).get('cards', 0)) for k in KINDS), sum((o.get(k) or {}).get('wins', 0) for k in KINDS),
            ('%s/day' % lim['per_day'] if lim.get('per_day') else 'no day limit seen') + (', %s/min' % lim['per_min'] if lim.get('per_min') else '')))
    keys = key_md(r)
    if keys:                                   # KEY-MAP: after the models; nothing at all when no key is held
        L += [''] + keys[:-1]
    return '\n'.join(L) + '\n'


def load_json(path):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return None


def used_today(totals, budget_path):
    """{'KEY|norm model': calls today} over both fleets: engine_helper's rooms (call_totals.json, last 24 h) and the loop
    (budget.json slot_calls, today)"""
    out = {}
    for r in (totals or {}).get('per_model') or []:
        k = '%s|%s' % (r.get('key'), C.norm(r.get('model')))
        out[k] = out.get(k, 0) + int(r.get('day') or 0)
    for k, n in ((load_json(budget_path) or {}).get('slot_calls') or {}).items():
        key, _, model = k.partition('|')
        kk = '%s|%s' % (key, C.norm(model))
        out[kk] = out.get(kk, 0) + int(n)
    return out


def loop_home():
    """the loop's own record (archive.jsonl, own_rooms.json, budget.json, limits.json): B4L_LOOP_HOME, else the router's
    home, where the live feed's build points it. 11-19 (model-table-own-cards-dead-zero): a run without the variable read
    no archive and wrote own 0 on every model over the feed's good router.json (38 models with cards on 11-18)"""
    return os.environ.get('B4L_LOOP_HOME') or os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home')


def _code_rates():
    """model_score's pass rates for build (MODEL-SCORES (a)); {} when the record cannot be read - a missing read is no score"""
    try:
        import model_score as MSC
        rates = MSC.pass_rates()
        for k, v in door_only(MSC.RECORD).items():          # a model that never answered: its door's answer, not 'unknown'
            rates.setdefault(k, v)
        return rates
    except Exception:                                        # noqa: BLE001 - the router builds without this one source
        return {}


def main(argv):
    if argv[:1] == ['selftest']:
        return selftest()
    out = argv[argv.index('--out') + 1] if '--out' in argv else '.'
    os.makedirs(out, exist_ok=True)
    home = loop_home()
    sys.path.insert(0, os.path.join(C.ROOT, 'tools'))
    from vault_keys import key
    tok = C.hub_token()
    calls = {}
    try:
        calls = json.load(open(os.path.join(home, 'budget.json'), encoding='utf-8')).get('calls') or {}
    except (OSError, ValueError):
        pass
    R = C.our_ratings(tok, os.path.join(home, 'archive.jsonl') if home else None)
    census = C.census(key, R, loop_calls=calls, last=C.load_last(out))   # CENSUS-KEEP-LAST: a failed list keeps its models
    if not isinstance(census, dict):                        # C.census may return None: the router builds empty, never crashes on .get
        census = {'models': [], 'keys': {}}
    # MODEL-SCOUT runs on a census that lists models (a census with none has nothing to scout, and the router's old path,
    # byte for byte, is what the earlier plants pin)
    scout = isinstance(census, dict) and bool(census.get('models'))
    rank = {}
    if scout:
        for kn, n in MS.every_key(census, key):          # every held key's list, not only the first
            print('[router] %s: %s' % (kn, n if isinstance(n, str) else '%d models listed' % n))
        try:
            rank = json.loads(C.hub_read('site/current/data/model-rank.json', tok) or '{}') if tok else {}
        except Exception as e:                           # noqa: BLE001 (no own PASS this hour: the router builds on what it has)
            print('[router] model-rank unreadable: %s' % C.err_text(e))
    sm = stealthmark_keep(lambda: C.http_json(STEALTHMARK, None, timeout=60), os.path.join(out, SM_KEEP))
    client_models = []                                   # MODEL-SCORES (c): the old free door's models only the OpenCode client serves
    catalog = None
    # MODEL-SCOUT fix (measured 11-19: router.json said 'catalog not on this machine', so every model's coding, frontend and
    # knowledge areas were empty): engine_helper's quality folder moved to ~/B4L/agents/engine_helper/quality on 10-26
    for p in (os.path.join(out, 'catalog.json'), os.path.join(HELPER_Q, 'catalog.json'),
              os.path.join(os.path.expanduser('~'), 'B4L_work', 'engine_helper', 'quality', 'catalog.json')):
        try:
            catalog = json.load(open(p, encoding='utf-8'))
            break
        except (OSError, ValueError):
            continue
    learned = add_window_limits(load_json(os.path.join(home, 'limits.json')) or {})
    helper = HELPER_Q if os.path.isdir(HELPER_Q) else os.path.join(os.path.expanduser('~'), 'B4L_work', 'engine_helper', 'quality')
    tiers = load_json(os.path.join(out, 'rate_tiers.json')) or load_json(os.path.join(helper, 'rate_tiers.json')) or {}
    totals = load_json(os.path.join(out, 'call_totals.json')) or load_json(os.path.join(helper, 'call_totals.json')) or {}
    used = used_today(totals, os.path.join(home, 'budget.json'))
    by_provider = {}
    own = add_screen(add_windows(add_rooms(own_by_kind(os.path.join(home, 'archive.jsonl') if home else None),
                                           load_json(os.path.join(home, 'own_rooms.json')) if home else None), by_provider=by_provider))
    if not scout:
        r = apply_bakeoff(apply_door_share(build(census, catalog, sm, own, learned, tiers, used, by_provider, _code_rates()), door_tries()),
                          bakeoff_rows())                  # FREE-BAKEOFF: the test's order after the door share
        r = spread_ties(r)
        md = as_md(r)
    else:
        own = MS.add_model_rank(own, rank)               # MODEL-SCOUT: our own PASS on today's cards
        deny_path = os.path.join(out, MS.DENY_FILE)
        r = apply_bakeoff(apply_door_share(build(census, catalog, sm, own, learned, tiers, used, by_provider, _code_rates()), door_tries()),
                          bakeoff_rows())                  # FREE-BAKEOFF: the test's order after the door share
        denied = MS.apply_deny(r, rank, {k: v for k, v in MS.load(deny_path, {}).items()
                                         if not str(v).startswith(("the admin's", 'an auto alias'))})
        seen_path = os.path.join(out, MS.SEEN)
        new, seen = MS.new_models(census, MS.load(seen_path, {}))
        if new:
            r['new_models'] = new                        # the live page and the Models tab read it from router.json
        og = MS.old_gate_free()                          # STEALTH-OLDGATE: OpenCode's free door, seen for discovery only
        og_new = []
        if isinstance(og, str):
            print('[router] ' + og)
        else:
            client_models = MS.client_scored(og)         # scored by the CLIENT, listed with that score, never routed (no key)
            og_new, seen = MS.old_gate_new(og, seen)
            if og_new:
                r['stealth_old_gate'] = og_new           # seen only: never a census model or a route
        MS.save(seen_path, seen)
        MS.save(deny_path, denied)
        r = spread_ties(r)
        md = as_md(r)
        MS.save_md(os.path.join(out, 'scout.md'), MS.md_new(new, r.get('models') or []) + MS.md_old_gate(og_new)
                   + MS.md_denied(denied))
    try:                                                 # AA-JOIN: the subject indexes, the speed and the price per model
        # AA-JOIN-3 (CODEX-VERIFY :1013): the key read is guarded INSIDE aa_join, so an unreadable key cannot skip aa_keep's
        # last good copy (reading it here, in the try, is what lost the copy whenever vault_keys raised).
        r = aa_join(r, out, time.time())
    except Exception as e:                               # noqa: BLE001 (no AA this hour: the router still writes)
        print('[router] the AA join was skipped: %s' % C.err_text(e))
    try:                                                 # PUBLIC-FIRST: an AA-only model takes its public score
        r = spread_ties(public_aa(r))
    except Exception as e:                               # noqa: BLE001 (the routes stand as built)
        print('[router] the AA public score was skipped: %s' % C.err_text(e))
    try:                                                 # BURN-SCOUT: a new short-window free model that scores, burned
        burn_write(out, r.get('models') or [], time.time())
    except Exception as e:                               # noqa: BLE001 (the burn list stays as it was)
        print('[router] BURN-SCOUT was skipped: %s' % C.err_text(e))
    try:                                                 # EPOCH-JOIN: coding, math, knowledge and reasoning benchmarks
        r = apply_epoch(r, epoch_keep(epoch_fetch, os.path.join(out, EPOCH_KEEP), time.time()))
    except Exception as e:                               # noqa: BLE001 (no Epoch this hour: the router still writes)
        print('[router] the Epoch join was skipped: %s' % C.err_text(e))
    if client_models:                                    # after every joiner: a client-only model carries none of their fields
        r['models'] = list(r.get('models') or []) + client_models
    for name, body in (('router.json', json.dumps(r, indent=1)), ('router.md', md),
                       ('census.json', json.dumps(census, indent=1)), ('census.md', C.as_md(census))):
        write_out(out, name, body)
    if '--publish' in argv and tok:
        C.publish(census, C.as_md(census), tok)
        for slug, typ, ext, body in (('model-router', 'data', 'json', json.dumps(r, indent=1)), ('model-router', 'report', 'md', md)):
            C.publish_one(slug, typ, ext, body, tok, 'Model router')
    print('MODEL ROUTER: %d models, routes %s, written %s, no model call'
          % (len(r['models']), {k: len(v) for k, v in r['routes'].items()}, r['written']))
    return 0


def selftest():
    ok = 0
    data = {'models': [{'id': 'ox', 'route': 'z-ai/glm-5.3-flash', 'name': 'Ox Alpha', 'identityStatus': 'revealed',
                        'scoreSummaries': {'': {'score': 48.9}}},
                       {'id': 'gc', 'route': 'stealth/glyph-cluster', 'name': 'Glyph Cluster', 'identityStatus': 'stealth',
                        'scoreSummaries': {'': {'score': 30.0}}}],
            'gameResults': [{'modelId': 'z-ai/glm-5.3-flash', 'cognitiveScore': 49.0}, {'modelId': 'z-ai/glm-5.3-flash', 'score': 4.0}]}
    sm = stealthmark(data)
    assert sm['glm-5.3-flash']['games'] == 26.5 and sm['glm-5.3-flash']['overall'] == 48.9 and sm['glyph-cluster']['stealth']
    ok += 1
    cat = {'quality': {'stealthmark': {'general': 42.3, 'visual': 59.7},
                       'vals': {'SWE-bench Verified': 92.0, 'Vibe Code': 30.76, 'Terminal-Bench 2.1': 62.92, 'LiveCodeBench v6': 80.51},
                       'llmstats': {'hle_score': 0.553}}}
    a = areas_from(cat, sm['glm-5.3-flash'])
    assert a == {'reasoning': 34.4, 'coding': 78.5, 'frontend': 30.8, 'visual': 59.7, 'knowledge': 55.3}, a
    assert kind_score(a, 'strategy') == round(0.7 * 78.5 + 0.3 * 34.4, 1)
    assert kind_score({x: None for x in AREAS}, 'config') is None
    only_k = dict({x: None for x in AREAS}, knowledge=95.0)                 # one high figure, the rest unknown
    assert kind_score(only_k, 'lever', {'reasoning': 40.0}) == round(0.7 * 40.0 + 0.3 * 95.0, 1)
    ok += 1
    census = {'keys': {'OR_KEY_A1': {'usage': {'is_free_tier': False}}, 'OR_KEY_A2': {'usage': {'is_free_tier': True}}},
              'models': [
                  {'provider': 'openrouter', 'model': 'z-ai/glm-5.3-flash:free', 'class': 'free', 'reach': 'http', 'keys': ['OR_KEY_A1', 'OR_KEY_A2']},
                  {'provider': 'orca', 'model': 'beam-x-free', 'class': 'free', 'reach': 'http', 'keys': ['ORCA_KEY_A1']},
                  {'provider': 'orca', 'model': 'mystery-free', 'class': 'free', 'reach': 'http', 'keys': ['ORCA_KEY_A1']},
                  {'provider': 'opencode-go', 'model': 'glm-5.3', 'class': 'go-quota', 'reach': 'opencode-cli', 'keys': ['OC_KEY_A1']},
                  # 11-16: a model the loop MEASURED unlimited (model_census sets class 'unlimited') is the best kind to
                  # route; it used to fall out of every route by a class name the filter did not list
                  {'provider': 'nous', 'model': 'meituan/longcat-2.5:free', 'class': 'unlimited', 'reach': 'http', 'keys': ['NOUS_KEY_A1']}]}
    catalog = {'models': {'glm-5.3-flash': cat, 'beam-x': {'quality': {'stealthmark': {'general': 30.0}}},
                          'longcat-2.5': cat}}
    own = {'beam-x': {'config': {'cards': 25, 'through_gate': 60, 'wins': 5}}, 'glm-5.3-flash': {'config': {'cards': 3, 'through_gate': 1, 'wins': 0}}}
    today = time.strftime('%Y-%m-%d', time.gmtime())
    r = build(census, catalog, sm, own, {'ORCA_KEY_A1|mystery-free': {'cap': 77, 'day': '2026-10-24'},
                                         'OR_KEY_A2|z-ai/glm-5.3-flash:free': {'dead': today}})
    cfg = r['routes']['config']
    beam = next(x for x in cfg if x['model'] == 'beam-x-free')
    beam_m = next(m for m in r['models'] if m['name'] == 'beam-x')
    # PUBLIC-FIRST (the admin 12-06): 25 own cards of the kind no longer take over; its public benchmark score stands
    assert beam['by'].startswith('benchmarks') and beam['score'] == beam_m['kind_score']['config']['bench'] == 45.9, beam
    glm_route = next(x for x in cfg if x['model'] == 'z-ai/glm-5.3-flash:free')
    assert glm_route['keys'] == ['OR_KEY_A1']                                # the dead key is out, the live one stays
    _md = as_md(r)                                                           # KEY-MAP: key names in the routes, one row per key
    assert '| OR_KEY_A1 |' in _md and 'OR_KEY_A2' in _md.split('## Keys')[1], _md[-800:]
    assert ' OR_KEY_A1 |' in _md.split('## Keys')[0]                         # a route row names its keys, not a count
    assert all(x['model'] != 'glm-5.3' for x in cfg)                                              # a quota model never routed
    assert any(x['model'] == 'meituan/longcat-2.5:free' for x in cfg), cfg                        # a measured-unlimited model IS routed
    glm = next(m for m in r['models'] if m['name'] == 'glm-5.3-flash')
    assert glm['limits']['OR_KEY_A1']['per_day'] == 1000 and glm['limits']['OR_KEY_A2']['per_day'] == 50
    mys = next(m for m in r['models'] if m['name'] == 'mystery')
    assert mys['limits']['ORCA_KEY_A1']['per_day'] == 77 and mys['kind_score']['config']['by'].startswith('unknown')
    assert cfg[-1]['model'] == mys['model'] and all(x['score'] > cfg[-1]['score'] for x in cfg[:-1]), cfg  # an unknown goes last
    ok += 1
    # one model name on two providers keeps two records once each has its own cards (the admin 11-03)
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, 'run1'))
        st = [{'provider': 'opencode', 'model': 'opencode-go/beam-free', 'answers': 30, 'passed': 25, 'minutes': 60},
              {'provider': 'vercel', 'model': 'reflection/beam-free', 'answers': 30, 'passed': 3, 'minutes': 60},
              {'provider': 'nous', 'model': 'reflection/beam-free', 'answers': 2, 'passed': 2, 'minutes': 5}]
        json.dump({'agents': [{'stints': st}]}, open(os.path.join(d, 'run1', 'score.json'), 'w'))
        bp = {}
        merged = add_windows({}, d, bp)
        json.dump({'1': {'model': 'opencode-go/beam-free', 'state': 'refused'}, '2': {'model': 'opencode-go/beam-free', 'state': 'beats'}},
                  open(os.path.join(d, 'ix.json'), 'w'))
        sc = add_screen({C.norm('beam-free'): {'strategy': {'cards': 10, 'through_gate': 4, 'wins': 0}}}, os.path.join(d, 'ix.json'))
        assert sc[C.norm('beam-free')]['strategy'] == {'cards': 10, 'through_gate': 3, 'wins': 1}, sc
        go, vc, ns = (own_of(merged, bp, p, C.norm('beam-free'))['strategy'] for p in ('opencode-go', 'vercel', 'nous'))
        assert merged[C.norm('beam-free')]['strategy']['cards'] == 62 and go['through_gate'] == 25 and vc['through_gate'] == 3, (go, vc)
        assert ns['cards'] == 62 and 'by_provider' not in ns            # under the takeover count: the shared record
    ok += 1
    # PLANTS (row t_26111706421850a342, polaris): the survivors of opencode3's FREE-MUTATE run of this file
    # (10 mutants, 5 survived; opencode3/current/mutate/tools-model-router.md). Each plant is the mutant's
    # counter-example with a hand-written input and its expected value, never computed the way the code computes it.
    # M07 (:263, the orca tier name) has NO plant: its mutant is EQUIVALENT - t is read only under provider 'nous',
    # where the mapping answers m['provider'] anyway (measured: 2100 _limit calls and a whole build() identical).
    assert areas_from({'quality': {'llmstats': {'swe_bench_verified_score': 1}}}, None)['coding'] == 100.0, \
        'PLANT M02: a figure of exactly 1.0 is scaled x100'
    ok += 1
    with tempfile.TemporaryDirectory() as _d6:                                  # M06: a 4-part cooling key is refused
        os.makedirs(os.path.join(_d6, 'run1'))
        with open(os.path.join(_d6, 'run1', 'cooling.json'), 'w') as _f6:
            json.dump({'orca|beam-free|K|extra': {'kind': 'RATE'}}, _f6)
        try:
            _got6 = add_window_limits({}, cache=_d6)
        except ValueError:                         # a 4-part key is refused, never unpacked into 3 names and crashed on
            _got6 = 'crash: the key was accepted'
        assert _got6 == {}, 'PLANT M06: a 4-part cooling key learns no limit'
    ok += 1
    _dead, _real_time = '2026-01-11', time.time                                # M09: the exact 7-day edge
    try:
        _base = calendar.timegm(time.strptime(_dead, '%Y-%m-%d'))
        time.time = lambda: _base + DEAD_DAYS * 86400
        assert dead_now({'K|m': {'dead': _dead}}, 'K|m') is False, 'PLANT M09: exactly 7 days old is not dead'
    finally:
        time.time = _real_time
    ok += 1
    _take = {'config': {'cards': OWN_TAKEOVER, 'wins': 1}}                      # M10: exactly OWN_TAKEOVER takes over
    assert own_of({}, {'nous': {'take': _take}}, 'nous', 'take') == \
        {'config': {'cards': OWN_TAKEOVER, 'wins': 1, 'by_provider': 'nous'}}, 'PLANT M10: exactly OWN_TAKEOVER cards take over'
    ok += 1
    # PUBLIC-FIRST plants (the admin 12-06 21:37Z: free models by their PUBLIC score, health only demotes, our own small
    # judges never outrank a public score). P1: 100 of 100 own wins and no public score sits below every public score.
    r1 = build(census, catalog, sm, {'mystery': {'config': {'cards': 100, 'through_gate': 100, 'wins': 100}}}, {})
    c1 = r1['routes']['config']
    pubs = [x['score'] for x in c1 if str(x['by']).startswith('benchmarks')]
    m1 = next(x for x in c1 if x['model'] == 'mystery-free')
    assert pubs and m1['score'] < min(pubs) and not str(m1['by']).startswith('benchmarks'), ('PLANT P1: own record over public', c1)
    # P2: the bake-off moves no public score and lifts a model with none no higher than the lowest public score - 0.1
    def _ks(score, by):
        return {k: {'score': score, 'bench': score if by == 'benchmarks' else None, 'by': by} for k in KINDS}
    r2 = {'models': [{'provider': 'p', 'model': 'pub-a', 'class': 'free', 'kind_score': _ks(50.0, 'benchmarks')},
                     {'provider': 'p', 'model': 'own-b', 'class': 'free', 'kind_score': _ks(40.0, 'own record (shrunk): 9 cards')},
                     {'provider': 'p', 'model': 'pub-c', 'class': 'free', 'kind_score': _ks(45.0, 'benchmarks')}],
          'routes': {k: [{'provider': 'p', 'model': n, 'score': v} for n, v in (('pub-a', 50.0), ('pub-c', 45.0), ('own-b', 40.0))]
                     for k in KINDS}}
    rows2 = [{'model': n, 'right': rt, 'of': 10, 'answered': 10, 'median_s': 5} for n, rt in (('own-b', 10), ('pub-a', 2), ('pub-c', 1))]
    r2 = apply_bakeoff(r2, rows2)
    got2 = {m['model']: m['kind_score']['config']['score'] for m in r2['models']}
    assert got2['pub-a'] == 50.0 and got2['pub-c'] == 45.0 and got2['own-b'] <= 44.9, ('PLANT P2: bake-off over public', got2)
    # P3: an AA-only model takes its AA index on the benchmark scale (five models on the line bench = 10 + AA: AA 50 -> 60.0);
    # a failing model with an AA index stays where it is
    pts = [(20.0, 'm1'), (30.0, 'm2'), (40.0, 'm3'), (45.0, 'm4'), (55.0, 'm5')]
    r3 = {'models': [dict(provider='p', model=n, name=n, class_='x', aa={'intelligence': x, 'coding': x}, kind_score=_ks(10.0 + x, 'benchmarks'))
                     for x, n in pts]
          + [dict(provider='p', model='aa-only', name='aa-only', aa={'intelligence': 50.0, 'coding': 50.0}, kind_score=_ks(1.0, 'unknown: below')),
             dict(provider='p', model='aa-fail', name='aa-fail', aa={'intelligence': 90.0, 'coding': 90.0}, kind_score=_ks(0.5, 'own record: failing'),
                  own_total={'cards': 10 ** 6, 'wins': 0})],
          'routes': {k: [{'provider': 'p', 'model': 'aa-fail', 'score': 0.5}, {'provider': 'p', 'model': 'aa-only', 'score': 1.0}] for k in KINDS}}
    for m in r3['models']:
        m['class'] = 'free'
        m.pop('class_', None)
    r3 = public_aa(r3)
    got3 = {m['model']: m['kind_score']['strategy']['score'] for m in r3['models']}
    assert got3['aa-only'] == 60.0 and got3['aa-fail'] == 0.5, ('PLANT P3: AA public score', got3)
    assert [e['model'] for e in r3['routes']['strategy']] == ['aa-only', 'aa-fail'], r3['routes']['strategy']
    assert str(next(m for m in r3['models'] if m['model'] == 'aa-only')['kind_score']['study']['by']).startswith('public: AA intelligence')
    ok += 1
    print('MODEL ROUTER SELFTEST: %d of 9' % ok)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
