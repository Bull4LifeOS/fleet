"""model_census.py - EVERY MODEL OUR KEYS REACH, IN ONE TABLE (engine 2026-10-24, the admin: "retrieve our usage and api
calls and models list through our keys per provider and it will help you improve her tables").

For each provider and each of our keys (by NAME; values come from the vault and are never printed or written):
  - the provider's own model list (one read a provider, with its first key): which models it lists, price, context;
  - the class of each model: free, stealth, preview, unlimited (measured: calls in 3 days, no RATE end at that load), go-free
    (OpenCode Go, unlimited by name until measured), paid (the Go plan quota: LISTED ONLY, never called);
  - how it is reached: http (a plain API call) or opencode-cli (OpenCode's free tier answers FreeTierError to anything but
    its own client: measured 10-24 12:3xZ, 8 of 8 models);
  - NO model call of its own (the admin 10-24: probing every free model was "extremly risky + extremly wastful", 154 calls
    for 40 answers): a model proves itself on the loop's real cards, and the loop's router benches it at its first refusal;
  - the usage each key reports (OpenRouter /key, Vercel /credits, OpenCode Go /usage; Nous, Orca and Nvidia have no usage
    door, measured 10-24) and the calls this loop made today per key;
  - THE RATING ON OUR OWN WORK: each model's record on the loop's real cards (cards, proposals through the gate, refusals,
    verdicts, wins, call errors), from the loop's archive. It is the score of a model the loop has measured; a model it has
    not is ordered by the public rating and forge's score on real fleet cards (engine_helper's tables, read from the hub
    with engine's own hub token). The canary's synthetic tasks are shown but not scored: they are not what we use models for.

  python tools/model_census.py --out DIR [--publish]     (on the box: B4L_VAULT_LOCAL names the vault file)
  python tools/model_census.py selftest
  python tools/model_census.py caps [--offline] [--show]   refill census.json's caps (effort, tools, sub-agents) from the public lists
Writes DIR/census.json and DIR/census.md; --publish puts both on the hub (engine/current/data/free-model-census.json and
engine/current/report/free-model-census.md) for engine_helper, forge and the loop.
"""
import calendar
import json
import os
import re
import statistics
import sys
import time
import urllib.request

from oc_urls import OC_GO_URL, OC_OLD_GATE_URL, OC_OLD_GATE_PATH  # noqa: E402 (OpenCode's own addresses, written once)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = 'https://bull4life.com/cc'
UA = {'User-Agent': 'curl/8.5.0'}

# the full kit, by public NAME (10-24: 4 OpenRouter, 3 OpenCode with Go, 1 Nous, 1 Vercel, 1 Nvidia; 10-26: 3 Orca keys, one
# per account A1-A3, each with its balance door; the fleet's ORCA_API_KEY holds the same value as ORCA_KEY_A3)
PROVIDERS = {
    'openrouter': {'list': 'https://openrouter.ai/api/v1/models', 'chat': 'https://openrouter.ai/api/v1/chat/completions',
                   'keys': ['OR_KEY_A1', 'OR_KEY_A2', 'OR_KEY_A3', 'OR_KEY_A4'], 'usage': 'https://openrouter.ai/api/v1/key'},
    'nous': {'list': 'https://inference-api.nousresearch.com/v1/models',
             'chat': 'https://inference-api.nousresearch.com/v1/chat/completions', 'keys': ['NOUS_KEY_A1']},
    'vercel': {'list': 'https://ai-gateway.vercel.sh/v1/models', 'chat': 'https://ai-gateway.vercel.sh/v1/chat/completions',
               'keys': ['VERCEL_AI_GATEWAY_KEY'], 'usage': 'https://ai-gateway.vercel.sh/v1/credits'},
    'orca': {'list': 'https://api.orcarouter.ai/v1/models', 'chat': 'https://api.orcarouter.ai/v1/chat/completions',
             'keys': ['ORCA_KEY_A1', 'ORCA_KEY_A2', 'ORCA_KEY_A3'], 'usage': 'https://api.orcarouter.ai/v1/balance',
             'usage_more': 'https://api.orcarouter.ai/v1/dashboard/billing/usage'},
    'nvidia': {'list': 'https://integrate.api.nvidia.com/v1/models', 'chat': 'https://integrate.api.nvidia.com/v1/chat/completions',
               'keys': ['NVIDIA_KEY_A1', 'NVIDIA_KEY_A3']},   # 10-26: by account (the admin's new keys)
    # 11-04 (the admin through site: "free keys from google ... the best free model google offers"): Gemini's OpenAI door;
    # one free key a Google account (A1-A3, fleet_kept), a day cap per project and model (the first 429's quotaId says it)
    'google': {'list': 'https://generativelanguage.googleapis.com/v1beta/openai/models',
               'chat': 'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions',
               'keys': ['GEMINI_KEY_A1', 'GEMINI_KEY_A2', 'GEMINI_KEY_A3']},
    # OLD-GATE-PURGE (the admin 11-16: "we dont need to use the old-gate gate and only to go gate"; 11-24 ~5:0x PM local: "old-gate should
    # purge i told you that 1000000000000 times never to use old-gate ... old-gate it is the free route!!! rate limited!!! ... go
    # route beam/other models are unlimited or have really high rate limit"). the old free door (tools/oc_urls.py OC_OLD_GATE_URL) was still
    # listed here, so every router run classed its models free/stealth and routed them again: a rule kept in memory never
    # held. It is not a provider any more; OLD_GATE_NEVER below and the selftest keep it out.
    'opencode-go': {'list': OC_GO_URL + '/models', 'keys': ['OC_KEY_A1', 'OC_KEY_A2', 'OC_KEY_A3'],
                    'usage': OC_GO_URL + '/usage'},
    # IFM-PROVIDER (the admin 11-29 ~11:1x AM local: "it is a free provider that give a new model we can add to the free fleet
    # providers"; key IFM_API_KEY): MBZUAI's Institute of Foundation Models, an OpenAI-style door. Measured 16:2xZ: K2-Horizon
    # (524k context, tool calls, reasoning) answered in 1.8-4.4 s; its headers grant 30,000,000 tokens a day and 2 requests a
    # second. Its /models list carries no price, so the free class rests on the admin's word, like the Nvidia free tier.
    'ifm': {'list': 'https://api.ifm.ai/v1/models', 'chat': 'https://api.ifm.ai/v1/chat/completions', 'keys': ['IFM_API_KEY']},
}
OLD_GATE_NEVER = ('opencode',)                  # OLD-GATE-PURGE: providers that are never listed, classed or routed
# FROZEN-KEYS (the admin 11-24 ~5:3x PM local, after engine added them unasked and they reached a live install for 15 min:
# "we froze those keys ... and the hugging face key is for you to fetch info not for models"): these providers' keys are
# never a census provider, a route or a seat. The free fleet: opencode-go, openrouter, nvidia, vercel, orca, nous, google.
FROZEN = ('groq', 'cerebras', 'hf', 'huggingface', 'atria')
FROZEN_KEYS = re.compile(r'^(GROQ|CEREBRAS|HF_|HUGGING|ATRIA)')


def is_old_gate(provider, url=''):
    """OLD-GATE-PURGE: the old free door (provider 'opencode', or its address OC_OLD_GATE_URL) - never the Go door
    (provider 'opencode-go', address OC_GO_URL)"""
    p = re.sub(r'-a[0-9]+$', '', str(provider or ''))
    return p in OLD_GATE_NEVER or OC_OLD_GATE_PATH in str(url or '')


NOT_CHAT = ('-asr', 'embed', 'transcribe', 'stt', 'tts', 'imagen', 'image', 'lyria', 'safety', 'bge', 'rerank', 'whisper', 'voxtral',
            'guard', 'reward', 'parse', 'vision-exp', 'test',
            # NOT-CHAT-DETECTOR (site 11-23 14:28Z): nvidia/ai-synthetic-video-detector sat in router.json as class free and the
            # door spent trial calls on it; NVIDIA's NIM list also carries retrievers and OCR/plot readers that answer no chat
            'detector', 'retriever', 'paddleocr', 'deplot',
            # DOOR-WALK-WASTE (site 11-23 18:09Z, DM 83403): ranked free but failing at the door on every call 16:58-18:06Z -
            # code completion (starcoder2-15b 404 x9), image embeddings (nvclip 404 x6), translation (riva-translate 400
            # x13) and PII tagging (gliner2-pii 422 x12) answer no chat
            'starcoder', 'nvclip', 'riva-translate', 'gliner')
# DOOR-WALK-WASTE (same DM): chat models the provider lists but no longer serves - 404 on every call 16:58-18:06Z
# (cosmos-reason2-8b x7, gemma-3-12b-it x10, gemma-3-4b-it x10 at NVIDIA; gemini-2.5-flash x15 at Google, while
# gemini-2.5-flash-lite still answers). Exact ids, so a served sibling stays in.
DOOR_GONE = {('nvidia', 'nvidia/cosmos-reason2-8b'), ('nvidia', 'google/gemma-3-12b-it'), ('nvidia', 'google/gemma-3-4b-it'),
             ('google', 'gemini-2.5-flash'), ('google', 'models/gemini-2.5-flash')}
USAGE_FIELDS = ('usage', 'usage_daily', 'usage_monthly', 'limit', 'limit_remaining', 'is_free_tier', 'balance', 'total_used',
                'paid_balance', 'total_usage')
OWN_MIN_CARDS = 5            # a model with this many loop cards is rated on them alone
CARD_MIN = 20                # a model with this many closed room cards is rated by its pass rate (card_rating, 11-05)


# one model under two provider names (measured the same family: Nous lists beam by its full size, OpenCode and Vercel short)
ALIAS = {'beam': 'beam-1.0-501b-a23b',
         # every DeepSeek V4.1 Flash served today is the 10-17 snapshot, whatever its name says (the admin 10-24)
         'deepseek-v4.1-flash': 'deepseek-v4.1-flash-1017'}


def norm(model):
    """the name our tables share: the last path part, lower case, without ':free', '-free', '#max' or ':batch'"""
    s = str(model or '').lower().split('/')[-1].split('#')[0]
    for suf in (':batch', ':free', '-free'):
        if s.endswith(suf):
            s = s[:-len(suf)]
    return ALIAS.get(s, s)


def price_zero(row):
    """True when the row lists prices and every one is 0; None when it lists none"""
    p = row.get('pricing')
    if not isinstance(p, dict) or not p:
        return None
    # AUDIT-FIX price_zero (T2): None-valued prices mean "no price listed"; skip them.
    # All-None pricing -> None (no price listed), not False.
    vals = [v for v in p.values() if v is not None and not isinstance(v, (dict, list))]
    if not vals:
        return None
    try:
        return all(float(v) == 0 for v in vals)
    except (TypeError, ValueError):
        return False


# GO-FREE (engine 12-06, row t_2612061922070d6246; the admin via site 99589: Go's free models are free, only its paid ones
# cost money): models.dev is OpenCode's own price DB. A Go model it prices 0/0 is go-free whatever its name; one it prices is
# go-quota. Read once per process (one GET); an unreadable DB is an empty answer, and the name rule below stands alone then.
MODELS_DEV = 'https://models.dev/api.json'
_MD = {}


def models_dev_costs(provider):
    """{model id: (input, output)} USD per million tokens for one models.dev provider (e.g. 'opencode-go'); {} when the DB
    does not answer"""
    if 'doc' not in _MD:
        try:
            import urllib.request
            req = urllib.request.Request(MODELS_DEV, headers={'User-Agent': 'b4l-census'})
            _MD['doc'] = json.loads(urllib.request.urlopen(req, timeout=30).read())
        except Exception:                                        # noqa: BLE001 - no DB: the name rule decides
            _MD['doc'] = {}
    out = {}
    for mid, m in ((_MD['doc'].get(provider) or {}).get('models') or {}).items():
        c = (m or {}).get('cost') or {}
        try:
            out[mid] = (float(c.get('input')), float(c.get('output')))
        except (TypeError, ValueError):
            continue
    return out


def classify_why(provider, row):
    """(class, reach, free_by) of one list row; class None = left out (paid, or not a chat model).

    DOOR-PRICE (engine 12-09, row t_26120914505713ab1c): free_by says WHY the row is free, so the hub door can refuse a route
    whose class no evidence backs, and a reader of the census can tell a listed 0 from a name rule. Four values, and '' for a
    row that is not proven free:
      listed-0      a provider's own price list reads 0 (price_zero)
      or-free-tier  OpenRouter's documented ':free' tier (the ':free' suffix)
      provider-free a whole free tier: nvidia and ifm (every chat model), google's Flash / gemma-4 / hydrogen, and OpenCode
                    Go where OpenCode's own price DB (models.dev) prices the model 0/0
      go-name       the OpenCode / OpenCode Go name rule ('-free' in the id) - the provider-trusted tier UNPRICED-NEVER names
                    as its residual; it is now visible instead of indistinguishable from a measured 0
    """
    mid = str(row.get('id') or '')
    low = (mid + ' ' + str(row.get('name') or '')).lower()
    if any(w in mid.lower() for w in NOT_CHAT) or (provider, mid) in DOOR_GONE:
        return None, None, ''
    desc = str(row.get('description') or '').lower()
    tag = 'stealth' if ('stealth' in low or 'stealth model' in desc or mid == 'big-pickle') else (
        'preview' if ('preview' in low or 'alpha' in mid.lower()) else 'free')
    z = price_zero(row)          # a listed 0 is the strongest evidence a row carries, so it labels every class below
    if provider == 'opencode-go':
        if mid.endswith('-free') or mid == 'beam-free':
            return 'go-free', 'opencode-cli', 'go-name'
        if models_dev_costs('opencode-go').get(mid) == (0.0, 0.0):
            return 'go-free', 'opencode-cli', 'provider-free'
        return 'go-quota', 'opencode-cli', ''
    if provider == 'opencode':
        if 'free' in mid.lower() or mid == 'big-pickle':
            return tag, 'opencode-cli', 'go-name'
        return None, None, ''
    if provider == 'nvidia':
        # the Nvidia key is a free tier (rate limited), every model
        return tag, 'http', 'listed-0' if z else 'provider-free'
    if provider == 'ifm':
        # IFM-PROVIDER: a free provider (the admin 11-29), every chat model
        return tag, 'http', 'listed-0' if z else 'provider-free'
    if provider == 'google':
        # the free tier serves the Flash models; Pro refuses on the first call (FreeTier per-day quota 0, measured 11-04),
        # and gemma / live / native-audio / tts rows are not this door's chat models
        low_id = mid.lower().split('/')[-1]
        if any(w in low_id for w in ('live', 'audio', 'tts', 'thinking-exp', 'embedding', 'robotics', 'decision', 'image')):
            return None, None, ''
        # CENSUS-GOOGLE (engine 12-01; the admin 11-30: "verfie per provider the model list ... i think our tools are lacking"):
        # the Flash-only rule of 11-04 predates two free chat models the 12-01 provider audit read on Google's own pages -
        # gemma-4 instruct (gemma-4-31b-it: 30 a minute, 14,400 a day PER PROJECT AND MODEL, the largest free Google bucket,
        # reached until now only through OpenRouter's :free pool, 3 answers of 333 tries) and gemini-4-hydrogen (tool calls,
        # 1M context, the strongest free Google model). Pro still refuses (a day quota of 0, measured 11-04).
        if (low_id.startswith('gemma-4') and low_id.endswith('-it')) or low_id.startswith('gemini-4-hydrogen'):
            return tag, 'http', 'listed-0' if z else 'provider-free'
        if not low_id.startswith('gemini-') or 'flash' not in low_id:
            return None, None, ''
        return tag, 'http', 'listed-0' if z else 'provider-free'
    # UNPRICED-NEVER (engine 12-09): a name never makes a model free. Only a listed price 0, or OpenRouter's documented ':free' tier.
    if z:
        return tag, 'http', 'listed-0'
    if mid.endswith(':free'):
        return tag, 'http', 'or-free-tier'
    return None, None, ''


def classify(provider, row):
    """(class, reach) of one list row; class None = left out (paid, or not a chat model)"""
    cls, reach, _why = classify_why(provider, row)
    return cls, reach


FREE_BY = ('listed-0', 'or-free-tier', 'provider-free', 'go-name')   # DOOR-PRICE: the evidence a free row carries


def http_json(url, key_val=None, body=None, timeout=40):
    h = dict(UA)
    if key_val:
        h['Authorization'] = 'Bearer ' + key_val
    data = None
    if body is not None:
        data, h['Content-Type'] = json.dumps(body).encode(), 'application/json'
    req = urllib.request.Request(url, data=data, headers=h, method='POST' if body is not None else 'GET')
    with urllib.request.urlopen(req, timeout=timeout) as r:
        body = r.read().decode('utf-8', 'replace').strip()
        return json.loads(body) if body else {}


def err_text(e):
    code = getattr(e, 'code', None)
    return ('HTTP %s' % code) if code else type(e).__name__


def usage_of(provider, key_val):
    """the usage numbers a key reports, only the fields in USAGE_FIELDS (never a label)"""
    url = PROVIDERS[provider].get('usage')
    if not url:
        return None
    try:
        d = http_json(url, key_val, timeout=30)
    except Exception as e:                                   # noqa: BLE001
        return {'error': err_text(e)}
    out = usage_fields(d)
    more = PROVIDERS[provider].get('usage_more')             # Orca: the spend the key reports, on a second door
    if more:
        try:
            out.update(usage_fields(http_json(more, key_val, timeout=30)))
        except Exception as e:                               # noqa: BLE001
            out['more_error'] = err_text(e)
    return out


def usage_fields(d):
    """the usage numbers of one door's answer, only the fields in USAGE_FIELDS: no label, no account or workspace id"""
    d = d.get('data', d) if isinstance(d, dict) else {}
    if not isinstance(d, dict):                              # AUDIT-FIX: a door's {"data": null} / {"data": []} is no usage, not a crash
        d = {}
    out = {k: d[k] for k in USAGE_FIELDS if k in d and not isinstance(d[k], dict)}
    if isinstance(d.get('usage'), dict):                     # OpenCode Go: per-model spend in the windows
        out['usage'] = {str(k)[:40]: v for k, v in d['usage'].items()}
    fc = [c for c in d.get('free_credit') or [] if isinstance(c, dict)]   # Orca: free credit, each for one model
    if fc:
        out['free_credit'] = round(sum(float(c.get('balance_usd') or 0) for c in fc), 4)
        out['free_credit_models'] = [str(c.get('model'))[:60] for c in fc]
    return out


# â”€â”€ OpenCode: its free tier answers only its own CLI, with its tools on (OpenCode's server, measured 10-14 and 10-24), so the
# CLI runs in a throwaway container: no host file, no host process, the key in its environment only. Always the newest
# CLI (the admin 10-24: "we always wanna run everything in the most updated version"): one image per npm version.
import subprocess  # noqa: E402

OC_DOCKERFILE = """# engine 10-24: the OpenCode harness of the loop and the census - a throwaway container, no host files
FROM node:22-slim
ARG V
RUN npm i -g @opencode/cli@$V && useradd -m agent && mkdir -p /work && chown agent /work
USER agent
WORKDIR /work
"""
OC_RUN = 'printf %s "$CFG" > opencode.json; opencode run --format json --standalone --auto -m "$M" "$P"'
_OC = {'tag': None, 'at': 0}
# THE BOT'S BOX COMES FIRST (10-24 15:46Z, site's ALARM: 22 OpenCode containers at once held 5.6 GB and the live bot ran
# short of memory): at most OC_PARALLEL containers, OC_MEMORY each with no swap, and none when the box has less than
# OC_MIN_FREE_MB available - the card then takes the next model of its route (plain http, no container)
import threading  # noqa: E402
OC_PARALLEL = 2
OC_MEMORY = '512m'
OC_MIN_FREE_MB = 2048
_OC_SLOTS = threading.BoundedSemaphore(OC_PARALLEL)
_OC_LOCK = threading.Lock()


def mem_available_mb():
    """the box's available memory (Linux /proc/meminfo); None where it cannot be read"""
    try:
        for line in open('/proc/meminfo', encoding='ascii'):
            if line.startswith('MemAvailable:'):
                return int(line.split()[1]) // 1024
    except OSError:
        return None
    return None


def oc_image():
    """b4l-opencode:<newest @opencode/cli>, built once per version (npm asked at most every 6 h); None when it cannot be"""
    with _OC_LOCK:                                           # one npm view and one build at a time (review M4)
        return _oc_image()


def _oc_image():
    if _OC['tag'] and time.time() - _OC['at'] < 6 * 3600:
        return _OC['tag']
    try:
        v = subprocess.run(['npm', 'view', '@opencode/cli', 'version'], capture_output=True, text=True, timeout=60).stdout.strip()
        if not re.fullmatch(r'\d+\.\d+\.\d+', v):
            return _OC['tag']
        tag = 'b4l-opencode:' + v
        if subprocess.run(['docker', 'image', 'inspect', tag], capture_output=True, timeout=60).returncode != 0:
            d = os.path.join(os.path.expanduser('~'), 'engine_loop', 'oc_image')
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'Dockerfile'), 'w', encoding='utf-8', newline='\n').write(OC_DOCKERFILE)
            if subprocess.run(['docker', 'build', '-q', '--build-arg', 'V=' + v, '-t', tag, d], capture_output=True,
                              timeout=1800).returncode != 0:
                return _OC['tag']
            old = subprocess.run(['docker', 'images', 'b4l-opencode', '--format', '{{.Tag}}'], capture_output=True, text=True,
                                 timeout=60).stdout.split()
            for t in old:                                    # the superseded CLIs (2.7 GB each), this harness's own images only
                if t != v:
                    subprocess.run(['docker', 'rmi', 'b4l-opencode:' + t], capture_output=True, timeout=300)
        _OC.update(tag=tag, at=time.time())
        return tag
    except (OSError, subprocess.SubprocessError):
        return _OC['tag']


def oc_call(key_val, model, prompt, timeout=300):
    """(text, error): one OpenCode run in a throwaway container; model is the old gate id (no 'opencode/' prefix)"""
    free = mem_available_mb()
    if free is not None and free < OC_MIN_FREE_MB:
        return None, 'box memory low (%s MB available): no OpenCode container' % free
    if not _OC_SLOTS.acquire(timeout=5):
        return None, 'OpenCode busy (%d containers running): the next model takes the card' % OC_PARALLEL
    try:
        return _oc_call(key_val, model, prompt, timeout)
    finally:
        _OC_SLOTS.release()


def _oc_call(key_val, model, prompt, timeout):
    tag = oc_image()
    if not tag:
        return None, 'no OpenCode image (docker or npm unavailable)'
    m = 'opencode/' + model
    cfg = json.dumps({'$schema': 'https://opencode.ai/config.json', 'model': m, 'small_model': m,
                      'provider': {'opencode': {'options': {'apiKey': '{env:OC_KEY}'}}}})
    env = dict(os.environ, OC_KEY=key_val, CFG=cfg, M=m, P=prompt)
    try:
        name = 'b4l-oc-%s' % os.urandom(6).hex()
        r = subprocess.run(['docker', 'run', '--rm', '--name', name, '--memory', OC_MEMORY, '--memory-swap', OC_MEMORY,
                            '--cpus', '1', '--pids-limit', '256', '--cap-drop', 'ALL', '--security-opt', 'no-new-privileges',
                            '-e', 'OC_KEY', '-e', 'CFG', '-e', 'M', '-e', 'P', tag, 'sh', '-c', OC_RUN],
                           env=env, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    except subprocess.TimeoutExpired:
        subprocess.run(['docker', 'rm', '-f', name], capture_output=True, timeout=60)   # review M2: never left running
        return None, 'TimeoutError: OpenCode run over %d s' % timeout
    text, err = [], None
    for line in (r.stdout or '').splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get('type') == 'text':
            t = str((e.get('part') or {}).get('text') or '')
            if t:
                text.append(t)
        elif e.get('type') == 'error':
            err = str(e.get('error') or e)[:200]
    if text:
        return '\n'.join(text), None
    return None, err or 'OpenCode rc %s, no text' % r.returncode

# â”€â”€ our own ratings, from the hub â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def hub_read(rel, token):
    req = urllib.request.Request(HUB + '/api/artifacts/read?rel=' + urllib.request.quote(rel),
                                 headers=dict(UA, Authorization='Bearer ' + token, **{'X-CC-Agent': 'engine'}))
    with urllib.request.urlopen(req, timeout=40) as r:
        d = json.loads(r.read().decode('utf-8', 'replace'))
    return d.get('body') or d.get('content') or d.get('text') or ''


def md_rows(text):
    for line in (text or '').splitlines():
        if line.startswith('|') and not re.match(r'^\|\s*-', line):
            yield [c.strip() for c in line.strip().strip('|').split('|')]


def parse_ratings(text):
    """engine_helper's free-fleet-ratings: | rating | model | feed id | ... -> {norm: rating}"""
    out = {}
    for c in md_rows(text):
        if len(c) >= 2 and re.fullmatch(r'\d+', c[0]):
            out.setdefault(norm(c[1]), int(c[0]))
    return out


def parse_canary(text):
    """engine_helper's canary table: | runner | id | task | model | PASS/FAIL/NOT MEASURED | -> {norm: [pass, measured]}"""
    out = {}
    for c in md_rows(text):
        if len(c) >= 5 and c[4] in ('PASS', 'FAIL'):
            x = out.setdefault(norm(c[3]), [0, 0])
            x[0] += c[4] == 'PASS'
            x[1] += 1
    return out


def parse_forge(text):
    """forge's fleet score table: | # | agent | model | ... | power | -> {norm: median power over its ranked agents}"""
    acc = {}
    for c in md_rows(text):
        if len(c) >= 4 and re.fullmatch(r'\d+', c[0]):
            try:
                acc.setdefault(norm(c[2]), []).append(float(c[-1]))
            except ValueError:
                pass
    return {m: round(statistics.median(v), 1) for m, v in acc.items()}


RATING_RELS = {'rating': 'engine_helper/current/report/free-fleet-ratings.md',
               'canary': 'engine_helper/current/report/canary-table.md',
               'forge': 'forge/current/report/fleet-score-table.md'}


def own_record(archive):
    """{model: {cards, through_gate, refused, measured, wins, call_errors, last_error}} from the loop's archive: the models
    rated on the work we use them for"""
    out = {}
    if not archive or not os.path.isfile(archive):
        return out
    for line in open(archive, encoding='utf-8'):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        m, t = e.get('model'), e.get('type')
        if not m or t not in ('card', 'proposal', 'refused', 'verdict', 'call_error'):
            continue
        x = out.setdefault(m, {'cards': 0, 'through_gate': 0, 'refused': 0, 'measured': 0, 'wins': 0, 'call_errors': 0, 'last_error': ''})
        if t == 'card':
            x['cards'] += 1
        elif t == 'proposal':
            x['through_gate'] += 1
        elif t == 'refused':
            x['refused'] += 1
        elif t == 'verdict':
            x['measured'] += 1
            x['wins'] += 1 if e.get('win') else 0
        else:
            x['call_errors'] += 1
            x['last_error'] = str(e.get('why') or '')[:60]
    return out


def room_cards(path=None):
    """{shared name: (closed room cards, pass rate)} from the roster's card_rating (tools/card_rating.py --apply), the
    names of one model summed"""
    cr = {}
    if path is None:                                         # fresh from the hub: the roster's copy waits for roster.top5 --apply
        try:
            sys.path.insert(0, os.path.join(ROOT, 'tools'))
            import card_rating as CR
            r = CR.rules(CR.collect())
            cr = {'rates': {m: v['rate'] for m, v in r['models'].items()}, 'cards_by_model': {m: v['cards'] for m, v in r['models'].items()}}
        except Exception:                                    # noqa: BLE001  (the hub unread: the roster's last rating)
            cr = {}
    if not cr:
        try:
            cr = json.load(open(path or os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json'), encoding='utf-8')).get('card_rating') or {}
        except (OSError, ValueError):
            return {}
    acc = {}
    for m, k in (cr.get('cards_by_model') or {}).items():
        rate = (cr.get('rates') or {}).get(m)
        if rate is None or not k:
            continue
        c, p = acc.get(norm(m), (0, 0.0))
        acc[norm(m)] = (c + k, p + k * rate)
    return {n: (c, p / c) for n, (c, p) in acc.items() if c}


def our_ratings(token, archive=None):
    r = {'sources': dict(RATING_RELS)}
    for k, rel in RATING_RELS.items():
        try:
            text = hub_read(rel, token) if token else ''
        except Exception as e:                               # noqa: BLE001
            text, r.setdefault('errors', {})[k] = '', err_text(e)
        r[k] = {'rating': parse_ratings, 'canary': parse_canary, 'forge': parse_forge}[k](text)
    r['cards'] = room_cards()
    own = own_record(archive)
    r['own'] = {}                                            # by shared name: the records of one model under its names, summed
    for m, x in own.items():
        y = r['own'].setdefault(norm(m), dict.fromkeys(x, 0))
        for k, v in x.items():
            if isinstance(v, int):
                y[k] = y.get(k, 0) + v
    return r


def own_strength(x):
    """the loop's own number for a model: (proposals through the gate + 20 a win) per card, smoothed (the router's)"""
    return (x['through_gate'] + 20 * x['wins']) / (x['cards'] + 2.0)


def score(n, R):
    """one number to sort by, 0..1. A model the loop measured (OWN_MIN_CARDS cards or more) is scored on that work alone,
    against the best measured one; any other model by the mean of the public rating /10 and forge's power /100 on real
    fleet cards, halved so a measured model always outranks an unmeasured one of the same number. None when none knows it."""
    own = {k: own_strength(v) for k, v in R.get('own', {}).items() if v['cards'] >= OWN_MIN_CARDS}
    # 11-05 (the admin: "your scoring system failing ... you never scored them"): the invent loop's archive was the only
    # measured score, so Crouton (1,570 project-room cards, 96 % passed) had none and was never seated by score. A model
    # with CARD_MIN closed room cards is also scored by its pass rate on them (card_rating); it keeps the better of the two.
    card = (R.get('cards') or {}).get(n)
    card_s = round(card[1], 3) if card and card[0] >= CARD_MIN else None
    if n in own:
        o = round(max(0.0, own[n] / max(own.values())), 3) if max(own.values()) > 0 else 0.0
        return max(o, card_s) if card_s is not None else o
    if card_s is not None:
        return card_s
    parts = []
    if n in R['rating']:
        parts.append(R['rating'][n] / 10.0)
    if n in R['forge']:
        parts.append(R['forge'][n] / 100.0)
    return round(0.5 * sum(parts) / len(parts), 3) if parts else None


# â”€â”€ the census â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

# THE SIZE OF EACH MODEL (the admin 10-26: "every agent has different limits of input and output"): context window and
# longest answer, from the provider's own list; a provider that lists none takes the public list of OpenRouter, then of
# Vercel's AI Gateway, by the model's normalized name (both are read without a key)
PUBLIC_LISTS = (('openrouter', 'https://openrouter.ai/api/v1/models'), ('vercel', 'https://ai-gateway.vercel.sh/v1/models'))


def size_of(row):
    """(context tokens, longest answer tokens) a provider's model row gives, None where it gives none"""
    top = row.get('top_provider') if isinstance(row.get('top_provider'), dict) else {}
    ctx = row.get('context_length') or row.get('context_window') or top.get('context_length')
    out = top.get('max_completion_tokens') or row.get('max_tokens') or row.get('max_output_tokens') or row.get('max_completion_tokens')
    num = lambda v: int(v) if isinstance(v, (int, float)) and v > 0 else None       # noqa: E731
    return num(ctx), num(out)


def public_sizes(fetch=None):
    """{normalized name: {'context', 'max_out', 'from', 'tags'}} from the public lists (the first list with a size wins)"""
    out = {}
    for name, url in PUBLIC_LISTS:
        try:
            d = (fetch or http_json)(url)
        except Exception:                                    # noqa: BLE001 (a public list that fails leaves the sizes blank)
            continue
        for row in (d.get('data') if isinstance(d, dict) else d) or []:
            if not isinstance(row, dict) or not row.get('id'):
                continue
            ctx, mo = size_of(row)
            n = norm(row['id'])
            if ctx and n not in out:
                out[n] = {'context': ctx, 'max_out': mo, 'from': name + ' list', 'tags': [t for t in row.get('tags') or [] if isinstance(t, str)][:8]}
            elif n in out and not out[n].get('tags') and row.get('tags'):
                out[n]['tags'] = [t for t in row['tags'] if isinstance(t, str)][:8]
    return out


def fill_sizes(models, public):
    """each model's size: its provider's own number, else the public list's; 'size_from' says which"""
    for m in models:
        pub = public.get(m.get('name') or norm(m['model'])) or {}
        if m.get('context'):
            m['size_from'] = 'its provider\'s list'
        elif pub.get('context'):
            m['context'], m['size_from'] = pub['context'], pub['from']
        if not m.get('max_out') and pub.get('max_out'):
            m['max_out'] = pub['max_out']
        if pub.get('tags'):
            m['tags'] = pub['tags']
    return models


# ── CAPS: effort, tools, sub-agents per route (MODEL-CAPS, engine 12-08) ──────────────────────────────────────────────
# The admin 12-08 ~7:0x PM local: score each model per provider "with the right effort and if they support sub agents or not",
# on the Models tab we already have (plan engine/current/plan/strong-free-agents.md, B1). Each census row gets 'caps': the
# reasoning effort levels THAT provider accepts for THAT model, how a request sets them, the best level for long agent work,
# tool calls, and whether the route can drive an agent with sub-agents (tool calls + a context of 64k or more + a text model).
# Sources, the first that covers a route wins, each record names its own: models.dev (the public list OpenCode builds its
# variants from: reasoning_options effort/toggle/budget, tool_call, limit, modalities), then OpenRouter's public list
# (supported_parameters), then tools/model_caps_seed.json (the public-doc read of 12-08 00:00Z, every URL kept) for routes no
# list covers (Nous, IFM, stealth previews). The lists are cached a day in <out>/lists/ (a failed fetch keeps the last copy).
CAPS_LISTS = {'models_dev': MODELS_DEV, 'openrouter': 'https://openrouter.ai/api/v1/models'}
CAPS_SEED = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model_caps_seed.json')
CAPS_PROV_MD = {'openrouter': 'openrouter', 'vercel': 'vercel', 'nvidia': 'nvidia', 'google': 'google', 'orca': 'orcarouter',
                'opencode-go': 'opencode-go', 'opencode-client': 'opencode', 'opencode': 'opencode', 'alibaba': 'alibaba',
                'anthropic': 'anthropic'}
CAPS_PARAM = {'openrouter': 'reasoning.effort', 'vercel': 'reasoning effort (AI Gateway)', 'nvidia': 'reasoning_effort',
              'orca': 'reasoning_effort', 'nous': 'reasoning_effort', 'ifm': 'reasoning_effort', 'google': 'thinking_level',
              'opencode-go': 'OpenCode variant (model#level)', 'opencode-client': 'OpenCode variant (model#level)',
              'opencode': 'OpenCode variant (model#level)', 'alibaba': 'reasoning_effort', 'anthropic': 'effort'}
CAPS_ORDER = ('none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max', 'ultra')
CAPS_SUB_CTX = 65536


def caps_base(provider):
    return re.sub(r'-a\d+$', '', str(provider or ''))


def caps_best(levels, toggle=False, budget=False, reasoning=None):
    """the level for long agent work: the highest effort the route accepts; 'on' for a toggle; 'max budget' for a budget only;
    'fixed' when it reasons with no control; 'none' when it does not reason (pure)"""
    known = [lv for lv in levels if lv in CAPS_ORDER]
    if known:
        return max(known, key=CAPS_ORDER.index)
    if levels:
        return levels[-1]
    return 'on' if toggle else 'max budget' if budget else 'fixed' if reasoning else 'none'


def caps_from_md(e):
    """a models.dev model entry -> caps fields (pure)"""
    levels, toggle, budget = [], False, False
    for o in e.get('reasoning_options') or []:
        if not isinstance(o, dict):
            continue
        if o.get('type') == 'effort':
            levels += [str(v) for v in o.get('values') or [] if str(v) not in levels]
        toggle = toggle or o.get('type') == 'toggle'
        budget = budget or o.get('type') in ('budget_tokens', 'budget')
    lim = e.get('limit') or {}
    return {'levels': levels, 'toggle': toggle, 'budget': budget, 'reasoning': bool(e.get('reasoning')), 'tools': e.get('tool_call'),
            'context': lim.get('context'), 'max_out': lim.get('output'),
            'text': 'text' in ((e.get('modalities') or {}).get('output') or ['text'])}


def caps_from_or(e):
    """an OpenRouter list entry -> caps fields (pure): reasoning_effort means its documented low/medium/high, reasoning alone a switch"""
    sp = set(e.get('supported_parameters') or [])
    levels = ['low', 'medium', 'high'] if 'reasoning_effort' in sp else []
    return {'levels': levels, 'toggle': 'reasoning' in sp and not levels, 'budget': False, 'reasoning': 'reasoning' in sp,
            'tools': 'tools' in sp, 'context': e.get('context_length'), 'max_out': (e.get('top_provider') or {}).get('max_completion_tokens'),
            'text': 'text' in ((e.get('architecture') or {}).get('output_modalities') or ['text'])}


def caps_md_find(md, provider, model):
    """the models.dev entry for a route: the exact id, then without ':free', then the one id with the same last part (pure)"""
    p = CAPS_PROV_MD.get(caps_base(provider))
    ms = (((md or {}).get(p) or {}).get('models') or {}) if p else {}
    for k in (model, str(model).replace(':free', '')):
        if k in ms:
            return ms[k]
    tail = str(model).split('/')[-1].replace(':free', '')
    hits = [v for k, v in ms.items() if k.split('/')[-1] == tail]
    return hits[0] if len(hits) == 1 else None


def caps_for(row, md, orl, seed, seed_at='seed'):
    """one route's caps (pure): {levels, param, best, tools, subagents, context, max_out, source, confidence}"""
    prov, model = caps_base(row.get('provider')), row.get('model')
    f, src = None, None
    e = caps_md_find(md, prov, model)
    if e is not None:
        f, src = caps_from_md(e), 'models.dev'
    elif prov == 'openrouter' and model in (orl or {}):
        f, src = caps_from_or(orl[model]), 'openrouter list'
    s = (seed or {}).get('%s|%s' % (row.get('provider'), model)) or (seed or {}).get('%s|%s' % (prov, model))
    from_seed = False
    if f is None and s:
        f = {'levels': list(s.get('levels') or []), 'toggle': False, 'budget': False, 'reasoning': bool(s.get('levels')),
             'tools': s.get('tools'), 'context': s.get('context'), 'max_out': s.get('max_out'), 'text': True}
        src, from_seed = '%s (%s)' % (seed_at, s.get('confidence') or 'listing'), True
    if f is None:
        return {'levels': [], 'param': CAPS_PARAM.get(prov, ''), 'best': None, 'tools': None, 'subagents': None,
                'context': row.get('context'), 'max_out': row.get('max_out'), 'source': 'no public list covers it', 'confidence': 'unknown'}
    ctx = f.get('context') or row.get('context')
    tools = f.get('tools')
    param = (s.get('param') if from_seed else None) or CAPS_PARAM.get(prov, '')
    if not f['levels'] and f.get('toggle'):
        param = 'reasoning on/off'
    best = (s.get('best') if from_seed else None) or caps_best(f['levels'], f.get('toggle'), f.get('budget'), f.get('reasoning'))
    return {'levels': f['levels'], 'param': param, 'best': best, 'tools': tools,
            'subagents': None if tools is None else bool(tools and f.get('text') and (ctx or 0) >= CAPS_SUB_CTX),
            'context': ctx, 'max_out': f.get('max_out') or row.get('max_out'), 'source': src,
            'confidence': ((s or {}).get('confidence') or 'listing') if from_seed else 'listing'}


def caps_seed(path=None):
    """(routes, read_at) of the seed file; ({}, 'seed') when it cannot be read"""
    try:
        d = json.load(open(path or CAPS_SEED, encoding='utf-8'))
    except (OSError, ValueError):
        return {}, 'seed'
    return d.get('routes') or {}, 'seed ' + str(d.get('read_at') or '')[:10]


def caps_list(out, name, offline=False, now=None, get=None):
    """one public list, cached a day under <out>/lists/ (never a key); a failed or broken fetch keeps the last good copy"""
    d = os.path.join(out, 'lists')
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, name + '.json')
    now = time.time() if now is None else now
    if not offline and not (os.path.exists(path) and now - os.path.getmtime(path) < 86400):
        try:
            doc = (get or (lambda u: http_json(u, timeout=60)))(CAPS_LISTS[name])
            if isinstance(doc, dict) and doc:
                tmp = path + '.tmp'
                open(tmp, 'w', encoding='utf-8').write(json.dumps(doc))
                from state_io import replace
                replace(tmp, path)
        except Exception as ex:                              # noqa: BLE001 (a list that fails keeps the last copy)
            sys.stderr.write('model_census caps: %s not refreshed (%s)\n' % (name, str(ex)[:120]))
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def fill_caps(models, md, orl, seed, seed_at='seed'):
    """each census row gets 'caps' (in place); returns the rows"""
    for m in models:
        if isinstance(m, dict) and m.get('provider') and m.get('model'):
            m['caps'] = caps_for(m, md, orl, seed, seed_at)
    return models


def caps_all(models, out, offline=False, get=None):
    md = caps_list(out, 'models_dev', offline, get=get)
    orl = {e.get('id'): e for e in (caps_list(out, 'openrouter', offline, get=get).get('data') or []) if isinstance(e, dict)}
    seed, at = caps_seed()
    return fill_caps(models, md, orl, seed, at)


def caps_selftest():
    """the CAPS checks (asserts); returns 1 when all pass"""
    md = {'nvidia': {'models': {'moonshotai/kimi-k3.1-pro': {'reasoning': True, 'reasoning_options': [{'type': 'effort', 'values': ['low', 'high', 'max']}],
                                                              'tool_call': True, 'limit': {'context': 1048576, 'output': 943718}},
                                'small': {'tool_call': True, 'limit': {'context': 32768}}}},
          'opencode-go': {'models': {'beam-contributor': {'reasoning': True, 'reasoning_options': [{'type': 'toggle'}, {'type': 'effort', 'values': ['low', 'medium', 'high', 'xhigh', 'max']}],
                                                          'tool_call': True, 'limit': {'context': 1048576, 'output': 131072}}}},
          'vercel': {'models': {'fish-audio/s3-pro': {'reasoning': False, 'tool_call': False, 'limit': {}, 'modalities': {'output': ['audio']}}}},
          'orcarouter': {'models': {'z-ai/glm-5.3-flash-free': {'reasoning': True, 'reasoning_options': [{'type': 'toggle'}], 'tool_call': True,
                                                                'limit': {'context': 1048576}}}}}
    orl = {'stealth/tinsel-alpha': {'supported_parameters': ['reasoning', 'reasoning_effort', 'tools'], 'context_length': 1048576,
                                    'top_provider': {'max_completion_tokens': 943718}}}
    seed = {'nous|stealth/tinsel-alpha': {'levels': ['max'], 'param': 'reasoning_effort', 'best': 'max', 'tools': True, 'context': 1048576,
                                          'confidence': 'listing'}}
    rows = fill_caps([{'provider': 'nvidia-a1', 'model': 'moonshotai/kimi-k3.1-pro'}, {'provider': 'opencode-go', 'model': 'beam-contributor'},
                      {'provider': 'vercel', 'model': 'fish-audio/s3-pro'}, {'provider': 'openrouter', 'model': 'stealth/tinsel-alpha'},
                      {'provider': 'nous', 'model': 'stealth/tinsel-alpha'}, {'provider': 'orca', 'model': 'z-ai/glm-5.3-flash-free'},
                      {'provider': 'ifm', 'model': 'IFM/x', 'context': 524288}, {'provider': 'nvidia', 'model': 'small'}], md, orl, seed, 'seed 12-08')
    c = [r['caps'] for r in rows]
    assert c[0]['levels'] == ['low', 'high', 'max'] and c[0]['best'] == 'max' and c[0]['param'] == 'reasoning_effort' and c[0]['subagents'] is True, c[0]
    assert c[1]['best'] == 'max' and 'variant' in c[1]['param'], c[1]
    assert c[2]['tools'] is False and c[2]['subagents'] is False and c[2]['best'] == 'none', c[2]
    assert c[3]['source'] == 'openrouter list' and c[3]['best'] == 'high' and c[3]['subagents'] is True, c[3]
    assert c[4]['source'].startswith('seed 12-08') and c[4]['best'] == 'max' and c[4]['param'] == 'reasoning_effort', c[4]
    assert c[5]['best'] == 'on' and c[5]['param'] == 'reasoning on/off', c[5]
    assert c[6]['confidence'] == 'unknown' and c[6]['subagents'] is None and c[6]['best'] is None, c[6]
    assert c[7]['subagents'] is False, c[7]                  # a 32k context cannot carry a sub-agent run
    assert caps_best(['low', 'xhigh', 'high']) == 'xhigh' and caps_best([], reasoning=True) == 'fixed'
    import tempfile
    t = tempfile.mkdtemp()
    os.makedirs(os.path.join(t, 'lists'))
    p = os.path.join(t, 'lists', 'models_dev.json')
    open(p, 'w').write('{"keep": 1}')
    os.utime(p, (0, 0))

    def down(u):
        raise OSError('down')
    assert caps_list(t, 'models_dev', get=down) == {'keep': 1}                  # a failed fetch keeps the last good list
    assert caps_list(t, 'models_dev', get=lambda u: 'not a document') == {'keep': 1}
    return 1


def _epoch(iso):
    """epoch of an ISO stamp (UTC), or None"""
    try:
        return calendar.timegm(time.strptime(str(iso)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (TypeError, ValueError):
        return None


HOLD_NOTE = re.compile(r'(\d\d):(\d\d) RATE (\S+?): .*?cooling until')
UNLIM_MIN_CALLS = 100     # a model that gave this many calls in the window and never hit a RATE end is unlimited AT THAT LOAD


def measured(days=3, path=None, now=None, cache='default', reuse_s=1800):
    """{(model (norm), KEY): {'calls', 'cap', 'last', 'ends'}} from the kept samples of the last `days` days: the calls the model
    on that key gave, the first hold that was its day and that the key never answered after (proving_day.cap_hold's rule), how
    many such holds were seen, and the last moment it answered. A model with calls and NO cap in the window is measured
    unlimited at the load it carried (the admin 11-11: know what is unlimited, so something is always there to fall back into).
    The parse of the whole window is cached for `reuse_s` seconds: the census runs often and the file is ~75 MB."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import proving_day as PD                                    # the one reading of a seat's end note
    now = time.time() if now is None else now
    if cache == 'default':
        cache = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census', 'measured.json')
    if cache and reuse_s:
        try:
            if os.path.getmtime(cache) > now - reuse_s:
                with open(cache, encoding='utf-8') as f:
                    doc = json.load(f)
                return {(m, k): v for m, k, v in doc['rows']}
        except (OSError, ValueError, KeyError):
            pass
    path = path or os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'proving_day.jsonl')
    calls, ends, last = {}, {}, {}
    key_calls, key_ends = {}, {}
    try:
        f = open(path, encoding='utf-8', errors='replace')
    except OSError:
        return {}
    since = now - days * 86400
    with f:
        for line in f:
            if not line.startswith('{"at"'):
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            t = _epoch(r.get('at'))
            if t is None or t < since:
                continue
            for tab in (r.get('runners') or {}).values():
                for s in (tab or {}).get('seats') or []:
                    k = s.get('key') or '?'
                    m = norm(s.get('model'))
                    for c in s.get('calls') or []:
                        calls.setdefault((m, k), set()).add(int(c))
                        key_calls.setdefault(k, set()).add(int(c))
                        last[(m, k)] = max(last.get((m, k)) or 0, int(c))
                    lc = _epoch(s.get('last_call'))
                    if lc:
                        calls.setdefault((m, k), set()).add(int(lc))
                        key_calls.setdefault(k, set()).add(int(lc))
                        last[(m, k)] = max(last.get((m, k)) or 0, int(lc))
                    h = PD.cap_hold(s.get('last_end'), r.get('at'))
                    if h:
                        ends.setdefault((m, k), set()).add(h[0])
                        key_ends.setdefault(k, set()).add(h[0])
    key_cap = {k: min(e for e in es if e > max(key_calls.get(k) or (-1,))) for k, es in key_ends.items()
               if any(e > max(key_calls.get(k) or (-1,)) for e in es)}
    out = {}
    for mk in set(calls) | set(ends):
        k = mk[1]
        cs = calls.get(mk) or set()
        own = [e for e in (ends.get(mk) or set()) if e > max(cs, default=-1)]   # a cap ends the key's day: nothing after it
        # the free day is ONE BUDGET A KEY (11-11, G2): a model on a key that spent its day is never unlimited, and its cap is
        # the key's, even when another model on that key is the one whose end carried the note.
        cap = min(own) if own else key_cap.get(k)
        out[mk] = {'calls': len(cs), 'ends': len(ends.get(mk) or ()),
                   'cap': time.strftime('%H:%MZ', time.gmtime(cap)) if cap else None,
                   'last': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(last[mk])) if last.get(mk) else None,
                   'unlimited': not cap and len(cs) >= UNLIM_MIN_CALLS}
    if cache:
        try:
            os.makedirs(os.path.dirname(cache), exist_ok=True)
            tmp = cache + '.tmp'
            with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
                f.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
                                    'rows': [[m, k, v] for (m, k), v in sorted(out.items())]}))
            os.replace(tmp, cache)
        except OSError:
            pass
    return out


def fallbacks(book, roster, path=None, limit=6):
    """{agent: [{provider, key, model, harness}]} - every seat's chain, built from the MEASURED book, never by hand (the admin
    11-11: "automate those fallbacks so you will not need to restart the runners every few minutes"): the SAME key and provider
    first, then the same provider on the runner's other held keys, then other providers' unlimited models on keys the runner
    holds - and the chain ENDS on an unlimited model on a held key, so something is always left to fall back into. Paid models
    and models the book measured capped on that key are never in a chain. `book` = measured() (or the census's models)."""
    roster = roster or {}
    try:
        with open(os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'fleet_names.json'), encoding='utf-8') as f:
            names = json.load(f) or {}
    except (OSError, ValueError):
        names = {}
    # what each held key can run, with its real provider: the roster's own entries (slots + unlimited_by_key), ordered by what
    # the book measured on that key (most calls first); a model the book measured capped on that key is never in a chain
    can = {}
    for slots in (roster.get('runners') or {}).values():
        for s in slots if isinstance(slots, list) else []:
            if not isinstance(s, dict):
                continue
            for e in [s] + list(s.get('fallback') or []):
                if e.get('key') and e.get('model'):
                    can.setdefault(e['key'], {})[norm(e.get('model'))] = e.get('provider')
    for k, unl in (roster.get('unlimited_by_key') or {}).items():
        for e in unl or []:
            can.setdefault(k, {})[norm(e.get('model'))] = e.get('provider') or 'opencode'
    for k in list(can):
        def score(m):
            v = (book or {}).get((m, k)) or {}
            return (0 if v.get('cap') else 1, v.get('calls') or 0)
        can[k] = [(m, p) for m, p in can[k].items() if not ((book or {}).get((m, k)) or {}).get('cap')]
        can[k].sort(key=lambda mp: score(mp[0]), reverse=True)
    unlim = {(m, k) for (m, k), v in (book or {}).items() if v.get('unlimited')}
    # a key whose book says it spent its day is no home for a chain: every one of its models is capped by the family rule
    spent = {k for (m, k), v in (book or {}).items() if v.get('cap')}
    held_by_runner = {}
    for runner, slots in (roster.get('runners') or {}).items():
        held_by_runner[str(runner)] = sorted({s.get('key') for s in slots if isinstance(s, dict) and s.get('key')})
    out = {}
    for runner, slots in (roster.get('runners') or {}).items():
        mine = [k for k in held_by_runner.get(str(runner)) or [] if k not in spent or k == (slots[0] or {}).get('key')]
        for s in slots if isinstance(slots, list) else []:
            if not isinstance(s, dict) or not s.get('model'):
                continue
            prov, key = s.get('provider'), s.get('key')
            picks, seen, per_key = [], {norm(s.get('model'))}, {}

            def add(p, k, m):
                n = norm(m)
                if not n or n in seen or str(p) == 'paid':
                    return
                seen.add(n)
                per_key[k] = per_key.get(k, 0) + 1
                picks.append({'provider': p, 'key': k, 'model': m, 'harness': 'opencode' if p == 'opencode' else 'hermes'})
            # 11-11 (the first chains were all one key and a spent key made them useless): at most 2 entries a key, and the
            # seat's own key never fills the chain - the same key + provider first, then the same key, then the runner's other
            # keys (the ones the book does not call spent first).
            for m, p in can.get(key) or []:
                if per_key.get(key, 0) < 2 and p == prov:
                    add(p, key, m)
            for k in sorted(mine, key=lambda x: (x in spent, x == key)):
                for m, p in can.get(k) or []:
                    if len(picks) >= limit - 1:
                        break
                    if per_key.get(k, 0) < 2 and (p == prov or k != key):
                        add(p, k, m)
            tail = next((e for e in reversed(picks) if (norm(e['model']), e['key']) in unlim), None)
            if tail is None:                                       # end on an unlimited model on a held key
                for k in sorted(mine, key=lambda x: x in spent):
                    m = next((m for m, _p in can.get(k) or [] if (m, k) in unlim), None)
                    if m:
                        p = next(p for mm, p in can[k] if mm == m)
                        tail = {'provider': p, 'key': k, 'model': m, 'harness': 'opencode' if p == 'opencode' else 'hermes'}
                        break
            chain = picks[:limit]
            if tail is not None:
                chain = [e for e in chain if not (norm(e['model']) == norm(tail['model']) and e['key'] == tail['key'])] + [tail]
                chain = chain[-limit:]
            if chain:
                old = 'engine_%s%s%d' % (s.get('word') or '', runner, int(s.get('slot') or 1))
                out[s.get('agent') or names.get(old, old)] = chain
    if path:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'by': 'tools/model_census.py',
                                'rule': 'same key+provider first, then the same provider on the runner\'s other keys, then other '
                                        'providers; the last entry is an unlimited model on a held key; paid never',
                                'seats': out}, indent=1))
        os.replace(tmp, path)
    return out


def untried_keys(cls, keys, meas):
    """the keys a stealth / go-free model its provider LISTS may be tried on, when nothing of ours measured it yet: the
    census marks the model untried and models.trial opens a trial on one of them (STEALTH-SEAT 11-12; four models sat on
    unlimited_on [] and calls_day None, never seated and never tried)."""
    return list(keys or []) if cls in ('stealth', 'go-free') and not meas else []


# CENSUS-KEEP-LAST (engine 11-24; the admin 11:4x AM local: "the phones waiting 20 minutes before falling back?"). At 15:49Z
# on a lossy link the list read of google, nvidia, opencode-go, orca and vercel failed (URLError, ONE read on the FIRST key),
# each failed provider was skipped, and router.json came out with 17 models of OpenRouter and Nous only: the door's chain
# lost Go beam-free (the phones' workhorse, 77.8 % of 14,441 cards) and every other provider for two hours, and 30 of 32
# phone calls got 502. A failed read is a fault of the link, not a provider with no models: every held key is read in turn
# (LIST_READS reads in all), and a provider no read reaches keeps its models of the LAST census, marked stale with the
# reason, for KEEP_MAX_H hours after they were last really listed.
LIST_READS = 3
LIST_GAP_S = 5.0
KEEP_MAX_H = 24.0
BASE_OF_UNLIMITED = {'opencode-go': 'go-free'}     # the class a measured 'unlimited' was listed as


def list_rows(cfg, held, key_of, get=None, reads=LIST_READS, sleep=time.sleep):
    """(rows, the key that answered, [(key, error)]): the provider's model list, its held keys read in turn (the first
    again when it holds fewer keys than reads), `reads` reads at most, LIST_GAP_S apart; (None, None, errors) when none
    answered"""
    get = get or http_json
    errs = []
    for i in range(max(1, reads)):
        kn = held[i % len(held)]
        if i:
            sleep(LIST_GAP_S)
        try:
            d = get(cfg['list'], key_of(kn))
            rows = [x for x in (d.get('data') if isinstance(d, dict) else d) or [] if isinstance(x, dict) and x.get('id')]
            return rows, kn, errs
        except Exception as e:                               # noqa: BLE001
            errs.append((kn, err_text(e)))
    return None, None, errs


def kept_models(last, prov, held, now=None, max_h=KEEP_MAX_H):
    """{(prov, model): entry} of the last census for a provider whose list no read reached: each entry as first listed,
    marked stale, and only while its listed_at is under max_h hours old (a provider down for a day leaves the census)"""
    now = time.time() if now is None else now
    out = {}
    for m in (last or {}).get('models') or []:
        if not isinstance(m, dict) or m.get('provider') != prov or not m.get('model'):
            continue
        at = m.get('listed_at') or (last or {}).get('written') or ''
        try:
            age_h = (now - calendar.timegm(time.strptime(at, '%Y-%m-%dT%H:%M:%SZ'))) / 3600.0
        except (TypeError, ValueError):
            continue
        if age_h > max_h:
            continue
        if is_old_gate(prov):
            continue                                         # OLD-GATE-PURGE: a old gate model of an old census is never kept
        cls = m.get('base_class') or m.get('class')
        if cls == 'unlimited':
            cls = BASE_OF_UNLIMITED.get(prov, 'free')
        out[(prov, m['model'])] = {'provider': prov, 'model': m['model'], 'class': cls, 'base_class': cls,
                                   'reach': m.get('reach'), 'keys': list(held), 'context': m.get('context'),
                                   'max_out': m.get('max_out'), 'created': m.get('created'), 'listed_at': at,
                                   'stale': 'kept from the census of %s: no list read reached %s' % (at, prov)}
    return out


def load_last(out):
    """the previous census.json in `out` (CENSUS-KEEP-LAST), or None"""
    try:
        return json.load(open(os.path.join(out, 'census.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return None


def census(key_of, ratings, loop_calls=None, public=None, last=None, get=None, sleep=time.sleep):
    """no model call: the list read of each provider (every held key in turn, CENSUS-KEEP-LAST), the usage door of each key,
    our own ratings, and the MEASURED book (calls, day cap, unlimited) from the kept samples. `last` is the previous census:
    a provider no list read reaches keeps its models from it, marked stale."""
    models, keys = {}, {}
    book = measured()
    now_iso = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    for prov, cfg in PROVIDERS.items():
        if is_old_gate(prov, cfg.get('list')):
            continue                                         # OLD-GATE-PURGE: never listed, even if someone adds it back
        held = [kn for kn in cfg['keys'] if key_of(kn)]
        for kn in cfg['keys']:
            keys[kn] = {'provider': prov, 'state': 'held' if kn in held else 'not in the vault'}
            if kn in held:
                u = usage_of(prov, key_of(kn))
                if u is not None:
                    keys[kn]['usage'] = u
                if loop_calls and kn in loop_calls:
                    keys[kn]['loop_calls_today'] = loop_calls[kn]
        if not held:
            # CENSUS-KEEP-KEYLESS (engine 12-08): at 11:32Z the laptop's link was down, the vault (on the box, read over ssh)
            # answered no key, and OpenRouter, Nous and Vercel left the census and router.json for 17 min - the stealth model
            # (nous|openrouter|vercel stealth/tinsel-alpha, priced 0) with them, and free_paid_guard called its calls
            # unpriced. A key the vault does not answer this run is no provider with no models: keep the last census's
            # models of the provider (its key NAMES; the door reads the values from its own vault), marked stale, for
            # KEEP_MAX_H hours, as CENSUS-KEEP-LAST does for a list read that fails.
            kept = kept_models(last, prov, cfg['keys'])
            for m in kept.values():
                m['stale'] = 'kept from the census of %s: no key of %s readable from the vault this run' % (m['listed_at'], prov)
            models.update(kept)
            if kept:
                print('[census] %s: no key readable from the vault: kept %d model(s) of the last census' % (prov, len(kept)),
                      flush=True)
            continue
        rows, by, errs = list_rows(cfg, held, key_of, get=get, sleep=sleep)
        for kn, why in errs:
            keys[kn]['state'] = 'list failed: %s' % why
        if rows is None:
            kept = kept_models(last, prov, held)
            models.update(kept)
            keys[held[0]]['state'] += '; kept %d model(s) of the last census, marked stale' % len(kept)
            print('[census] %s: no list read answered (%s): kept %d model(s) of the last census'
                  % (prov, ', '.join('%s %s' % e for e in errs[-2:]), len(kept)), flush=True)
            continue
        print('[census] %s: %d models listed on %s' % (prov, len(rows), by), flush=True)
        keys[by]['state'] = 'held'
        keys[by]['models_listed'] = len(rows)
        for row in rows:
            if prov == 'google' and str(row['id']).startswith('models/'):
                row = dict(row, id=row['id'][len('models/'):])      # the chat door takes the bare name
            cls, reach, why = classify_why(prov, row)
            if cls:
                models[(prov, row['id'])] = {'provider': prov, 'model': row['id'],
                                             'class': 'paid' if cls == 'go-quota' else cls, 'reach': reach,
                                             'free_by': why,            # DOOR-PRICE: the evidence the class came from
                                             'keys': list(held), 'context': size_of(row)[0], 'max_out': size_of(row)[1],
                                             'created': row.get('created'), 'listed_at': now_iso,
                                             'base_class': 'paid' if cls == 'go-quota' else cls}
    for (prov, mid), m in models.items():
        n = norm(mid)
        m['name'] = n
        m['rating'] = ratings['rating'].get(n)
        m['canary'] = ratings['canary'].get(n)
        m['forge_power'] = ratings['forge'].get(n)
        m['own'] = ratings.get('own', {}).get(n)
        m['score'] = score(n, ratings)
        meas = {k: book[(n, k)] for k in m['keys'] if (n, k) in book}
        m['measured'] = meas
        m['unlimited_on'] = [k for k, v in meas.items() if v.get('unlimited')]
        if m['unlimited_on'] and m['class'] in ('free', 'stealth', 'preview', 'go-free'):
            m['class'] = 'unlimited'                  # measured, not a name rule (the admin 11-11)
        m['calls_day'] = max((v.get('calls') or 0) for v in meas.values()) if meas else None
        m['untried'] = untried_keys(m['class'], m['keys'], meas)         # STEALTH-SEAT: a listed stealth model no key measured
    fill_sizes(models.values(), public_sizes() if public is None else public)
    out = sorted(models.values(), key=lambda m: (m['class'] == 'paid', -(m['score'] or -1), m['provider'], m['model']))
    return {'schema': 'b4l.model_census/1', 'written': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'by': 'engine (tools/model_census.py)', 'keys': keys, 'ratings_sources': ratings.get('sources'),
            'ratings_errors': ratings.get('errors'), 'models': out}


def as_md(c):
    L = ['# Free model census (engine, %s)' % c['written'], '',
         'Every model our keys reach, read from each provider with each of our keys (names only). Class: free, stealth, '
         'preview, go-free (OpenCode Go, unlimited), go-quota (OpenCode Go plan quota: listed, never called). Reach: http, or '
         'opencode-cli (OpenCode free models answer only its own CLI: it runs in a throwaway container, newest CLI). No model '
         'call is made for this table. Score: a model the loop measured (5 cards or more) is scored on its own cards against '
         'the best (proposals through the gate + 20 a win, per card); any other model by half the mean of the public rating '
         '/10 and forge\'s power /100 on real fleet cards. The canary is shown, not scored. Written by tools/model_census.py.', '',
         '## Keys', '', '| key | provider | state | models listed | usage reported | loop calls today |', '|---|---|---|---|---|---|']
    for kn, k in sorted(c['keys'].items()):
        L.append('| %s | %s | %s | %s | %s | %s |' % (kn, k['provider'], k['state'], k.get('models_listed', ''),
                                                    json.dumps(k.get('usage'))[:120] if 'usage' in k else 'no usage door',
                                                    k.get('loop_calls_today', '')))
    L += ['', '## Models (best first; paid last)', '',
          '| score | model | provider | class | reach | keys | calls/day | day cap | unlimited on | last seen | loop cards | through gate | wins | call errors | rating | forge | canary |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    # CENSUS-MD-ROBUST (engine 11-21, measured): router_build died at 01:37Z on KeyError 'score' here (the run before and
    # the run after wrote 108 models, every one scored), and with it router.json for that hour. A row missing a field is
    # named on stderr and written with '?', never the end of the whole build.
    need = ('score', 'model', 'provider', 'class', 'reach', 'keys', 'rating', 'forge_power', 'canary')
    for m in c['models']:
        miss = [k for k in need if k not in m]
        if miss:
            print('census.as_md: %s/%s has no %s - written with ?' % (m.get('provider'), m.get('model'), ', '.join(miss)),
                  file=sys.stderr)
            m = dict({k: None for k in need}, **dict({'keys': []}, **{k: v for k, v in m.items()}))
            m['model'], m['provider'] = m.get('model') or '?', m.get('provider') or '?'
            m['class'], m['reach'] = m.get('class') or '?', m.get('reach') or '?'
        o = m.get('own') or {}
        meas = m.get('measured') or {}
        L.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            '' if m['score'] is None else m['score'], m['model'], m['provider'], m['class'], m['reach'],
            ' '.join(k.replace('_KEY', '').replace('_API', '') for k in m['keys']),
            '' if m.get('calls_day') is None else m['calls_day'],
            ', '.join('%s %s' % (k.replace('OC_KEY_', ''), v['cap']) for k, v in sorted(meas.items()) if v.get('cap')),
            ' '.join(k.replace('_KEY', '').replace('_API', '') for k in m.get('unlimited_on') or []),
            max((v.get('last') or '' for v in meas.values()), default=''),
            o.get('cards', ''), o.get('through_gate', ''), o.get('wins', ''), o.get('call_errors', ''),
            '' if m['rating'] is None else m['rating'],
            '' if m['forge_power'] is None else m['forge_power'],
            '' if not m['canary'] else '%d/%d' % tuple(m['canary'])))
    return '\n'.join(L) + '\n'


def publish(c, md, token):
    for slug, typ, ext, body in (('free-model-census', 'data', 'json', json.dumps(c, indent=1)),
                                 ('free-model-census', 'report', 'md', md)):
        req = urllib.request.Request(HUB + '/api/artifacts', method='POST',
                                     data=json.dumps({'slug': slug, 'type': typ, 'ext': ext, 'title': 'Free model census',
                                                      'body': body}).encode(),
                                     headers=dict(UA, Authorization='Bearer ' + token, **{'X-CC-Agent': 'engine',
                                                                                          'Content-Type': 'application/json'}))
        urllib.request.urlopen(req, timeout=60).read()


def publish_one(slug, typ, ext, body, token, title, timeout=60):
    """one hub artifact; `timeout` lets a caller with a deadline give it less than 60 s (PUBLISH-DEADLINE, live_loop_feed).
    PUBLISH-BOUNDED (CODEX-VERIFY finding 1 on 970a92df, row t_261129080429ea8a12): urllib's timeout bounds ONE socket
    operation, not the call - a hub that sends a byte just before each socket timeout keeps it alive far past `timeout`.
    The call therefore runs in a daemon thread joined for at most `timeout` seconds, so the TOTAL is what the caller gave.
    An overrun raises TimeoutError (the same shape a socket timeout has), so a caller with a deadline meets one exception;
    the thread that overran is left daemon and dies with its socket instead of holding the run."""
    req = urllib.request.Request(HUB + '/api/artifacts', method='POST',
                                 data=json.dumps({'slug': slug, 'type': typ, 'ext': ext, 'title': title, 'body': body}).encode(),
                                 headers=dict(UA, Authorization='Bearer ' + token, **{'X-CC-Agent': 'engine',
                                                                                      'Content-Type': 'application/json'}))
    box = {}

    def _post():
        try:
            box['ok'] = urllib.request.urlopen(req, timeout=timeout).read()
        except BaseException as e:         # noqa: BLE001 - handed back to the caller below, never swallowed
            box['err'] = e

    if timeout is None or float(timeout) <= 0:
        raise TimeoutError('%s: no time left to send it' % slug)
    t = threading.Thread(target=_post, daemon=True)
    t.start()
    t.join(timeout)
    if t.is_alive():
        raise TimeoutError('%s: no answer within %s s (bounded by the total, not by one socket operation)' % (slug, timeout))
    if 'err' in box:
        raise box['err']
    return box.get('ok')


def hub_token():
    p = os.path.join(os.path.expanduser('~'), '.b4l_engine.token')     # engine's own hub token, one line, never printed
    return open(p, encoding='utf-8').read().strip() if os.path.isfile(p) else ''


def usage_only(key_of):
    """the usage door of every held key, nothing else (no list, no model call): {written, keys: {NAME: {provider, usage}}}"""
    keys = {}
    for prov, cfg in PROVIDERS.items():
        for kn in cfg['keys']:
            if not key_of(kn):
                keys[kn] = {'provider': prov, 'state': 'not in the vault'}
                continue
            keys[kn] = {'provider': prov, 'state': 'held', 'door': bool(cfg.get('usage'))}
            if keys[kn]['door']:
                u = usage_of(prov, key_of(kn))
                if u is not None:
                    keys[kn]['usage'] = u
    return {'schema': 'b4l.key_usage/1', 'written': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'keys': keys}


def main(argv):
    if argv[:1] == ['selftest']:
        return selftest()
    if '--out' in argv:
        i = argv.index('--out')
        if i + 1 >= len(argv):
            sys.stderr.write('model_census: --out needs a path argument\n')
            return 2
        out = argv[i + 1]
    else:
        out = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census')   # 11-03 Rule 1: never the folder it runs in
    os.makedirs(out, exist_ok=True)
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from vault_keys import key
    if argv[:1] == ['usage']:                                # the live page's usage table, every 10 minutes
        u = usage_only(key)
        tmp = os.path.join(out, 'usage.json.tmp')
        open(tmp, 'w', encoding='utf-8', newline='\n').write(json.dumps(u, indent=1))
        os.replace(tmp, os.path.join(out, 'usage.json'))
        print('KEY USAGE: %d keys read, written %s' % (sum(1 for k in u['keys'].values() if 'usage' in k), u['written']))
        return 0
    home = os.environ.get('B4L_LOOP_HOME') or ''
    calls = {}
    try:
        calls = json.load(open(os.path.join(home, 'budget.json'), encoding='utf-8')).get('calls') or {}
    except (OSError, ValueError):
        pass
    if argv[:1] == ['fallbacks']:                            # the book's chains, written for the runner to read at each swap
        lane = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
        with open(os.path.join(lane, 'ai_fleet.json'), encoding='utf-8') as f:
            roster = json.load(f)
        fb = fallbacks(measured(), roster, path=os.path.join(lane, 'fallbacks.json'))
        print('MODEL BOOK FALLBACKS: %d seats, written fallbacks.json' % len(fb))
        for a in sorted(fb)[:4]:
            print('  %-18s %s' % (a, ' -> '.join(e['model'].split('/')[-1] for e in fb[a])))
        return 0
    if argv[:1] == ['caps']:                                 # MODEL-CAPS: refill census.json's caps from the public lists
        cpath = os.path.join(out, 'census.json')
        c = json.load(open(cpath, encoding='utf-8'))
        caps_all(c.get('models') or [], out, offline='--offline' in argv)
        tmp = cpath + '.tmp'
        open(tmp, 'w', encoding='utf-8', newline='\n').write(json.dumps(c, indent=1))
        from state_io import replace
        replace(tmp, cpath)
        cs = [m.get('caps') or {} for m in c.get('models') or []]
        print('MODEL CAPS: %d routes, %d with effort levels, %d can drive sub-agents, %d unknown, written %s' % (
            len(cs), sum(1 for x in cs if x.get('levels')), sum(1 for x in cs if x.get('subagents')),
            sum(1 for x in cs if x.get('confidence') == 'unknown'), cpath))
        if '--show' in argv:
            for m in c.get('models') or []:
                x = m.get('caps') or {}
                print('  %-16s %-46s %-30s best %-10s tools %-5s sub %-5s %s' % (m['provider'][:16], m['model'][:46], '/'.join(x.get('levels') or [])[:30],
                                                                                x.get('best'), x.get('tools'), x.get('subagents'), x.get('source')))
        return 0
    tok = hub_token()
    R = our_ratings(tok, os.path.join(home, 'archive.jsonl') if home else None)
    c = census(key, R, loop_calls=calls, last=load_last(out))
    caps_all(c['models'], out)                               # MODEL-CAPS: effort, tools, sub-agents per route
    md = as_md(c)
    os.makedirs(out, exist_ok=True)
    for name, body in (('census.json', json.dumps(c, indent=1)), ('census.md', md)):
        tmp = os.path.join(out, name + '.tmp')
        open(tmp, 'w', encoding='utf-8', newline='\n').write(body)
        os.replace(tmp, os.path.join(out, name))
    if '--publish' in argv and tok:
        publish(c, md, tok)
    n_own = sum(1 for m in c['models'] if (m.get('own') or {}).get('cards', 0) >= OWN_MIN_CARDS)
    print('MODEL CENSUS: %d keys, %d models (%d rated on our own cards), no model call, written %s'
          % (len(c['keys']), len(c['models']), n_own, c['written']))
    return 0


def selftest():
    ok = 0
    # FROZEN-KEYS: no frozen provider or key name is in the census (red: the 11-24 Groq/Cerebras add)
    assert not any(pv in PROVIDERS for pv in FROZEN), 'FROZEN-KEYS: a frozen provider is in PROVIDERS'
    assert not any(FROZEN_KEYS.search(k) for c in PROVIDERS.values() for k in c.get('keys') or []), 'FROZEN-KEYS: a frozen key'
    ok += 1
    # OLD-GATE-PURGE: the old free door is no provider, is_old_gate tells it from the Go door, and a census never keeps a old gate model
    assert 'opencode' not in PROVIDERS and not any(OC_OLD_GATE_PATH in c.get('list', '') for c in PROVIDERS.values()), \
        'OLD-GATE-PURGE: the old free door is back in PROVIDERS (the admin: "never to use old-gate")'
    assert is_old_gate('opencode') and is_old_gate('opencode-a2') and is_old_gate('x', OC_OLD_GATE_URL + '/chat/completions')
    assert not is_old_gate('opencode-go') and not is_old_gate('opencode-go', OC_GO_URL + '/chat/completions')
    assert kept_models({'written': '2026-11-24T20:00:00Z', 'models': [
        {'provider': 'opencode', 'model': 'beam-free', 'class': 'free', 'listed_at': '2026-11-24T20:00:00Z'}]},
        'opencode', ['OC_KEY_A1'], now=calendar.timegm(time.strptime('2026-11-24T21:00:00Z', '%Y-%m-%dT%H:%M:%SZ'))) == {}
    ok += 1
    # CENSUS-KEEP-LAST: the 15:49Z census, its list reads failing on a lossy link, must not erase a provider
    cfg = {'list': 'go'}
    reads = []

    def flaky(url, kv):
        reads.append(kv)
        if kv == 'v1':
            raise OSError('URLError')
        return {'data': [{'id': 'beam-free'}]}
    rows, by, errs = list_rows(cfg, ['OC_A1', 'OC_A2'], {'OC_A1': 'v1', 'OC_A2': 'v2'}.get, get=flaky, sleep=lambda s: None)
    assert rows == [{'id': 'beam-free'}] and by == 'OC_A2' and errs == [('OC_A1', 'OSError')], (rows, by, errs)
    reads.clear()
    rows1, _, errs1 = list_rows(cfg, ['OC_A1'], {'OC_A1': 'v1'}.get, get=flaky, sleep=lambda s: None)
    assert rows1 is None and len(errs1) == LIST_READS and reads == ['v1'] * LIST_READS, (rows1, errs1, reads)
    now = calendar.timegm(time.strptime('2026-11-24T17:00:00Z', '%Y-%m-%dT%H:%M:%SZ'))
    last = {'written': '2026-11-24T14:50:00Z', 'models': [
        {'provider': 'opencode-go', 'model': 'beam-free', 'class': 'unlimited', 'reach': 'opencode-cli',
         'listed_at': '2026-11-24T14:50:00Z'},
        {'provider': 'opencode-go', 'model': 'old-one', 'class': 'go-free', 'listed_at': '2026-11-22T10:00:00Z'},
        {'provider': 'openrouter', 'model': 'x/a:free', 'class': 'free', 'listed_at': '2026-11-24T14:50:00Z'}]}
    k = kept_models(last, 'opencode-go', ['OC_A1'], now=now)
    assert list(k) == [('opencode-go', 'beam-free')] and k[('opencode-go', 'beam-free')]['class'] == 'go-free' \
        and 'kept from the census' in k[('opencode-go', 'beam-free')]['stale'], k
    assert kept_models(None, 'opencode-go', ['OC_A1'], now=now) == {}
    ok += 1
    assert norm('opencode/deepseek-v4.1-flash-free') == norm('deepseek/deepseek-v4.1-flash-1017') == 'deepseek-v4.1-flash-1017'
    assert norm('poolside/laguna-s-2.1:free') == norm('poolside/laguna-s-2.1-free') == 'laguna-s-2.1'
    assert norm('opencode-go/beam-free#max') == norm('reflection/beam-1.0-501b-a23b:free') == 'beam-1.0-501b-a23b'
    ok += 1
    assert classify('openrouter', {'id': 'x/a:free', 'pricing': {'prompt': '0', 'completion': '0'}}) == ('free', 'http')
    assert classify('openrouter', {'id': 'x/b', 'pricing': {'prompt': '0.000001', 'completion': '0'}}) == (None, None)
    assert classify('nous', {'id': 'x/c-preview', 'pricing': {'prompt': 0, 'completion': 0}}) == ('preview', 'http')
    assert classify('orca', {'id': 'tencent/hy4-preview-free'}) == (None, None)
    assert classify('orca', {'id': 'tencent/hy4-preview-free', 'pricing': {'prompt': '0', 'completion': '0'}}) == ('preview', 'http')
    assert classify('orca', {'id': 'anthropic/claude-opus-5.5'}) == (None, None)
    assert classify('opencode', {'id': 'big-pickle'}) == ('stealth', 'opencode-cli')
    assert classify('opencode', {'id': 'glm-5.3'}) == (None, None)
    assert classify('opencode-go', {'id': 'beam-free'}) == ('go-free', 'opencode-cli')
    assert classify('opencode-go', {'id': 'glm-5.3'}) == ('go-quota', 'opencode-cli')
    assert classify('vercel', {'id': 'mistral/voxtral-mini-transcribe-3', 'pricing': {'input': '0'}}) == (None, None)
    ok += 1
    # a stealth / go-free model its provider lists with nothing measured is UNTRIED on the provider's keys (STEALTH-SEAT)
    assert untried_keys('stealth', ['OC_KEY_A1', 'OC_KEY_A2'], {}) == ['OC_KEY_A1', 'OC_KEY_A2'] \
        and untried_keys('go-free', ['OC_KEY_A1'], {}) == ['OC_KEY_A1'] \
        and untried_keys('free', ['K'], {}) == [] and untried_keys('stealth', ['K'], {'K': {'calls': 3}}) == []
    ok += 1
    # THE BOOK (11-11): measured from the kept samples, not from a name: a model with a RATE end the key never answered after
    # is capped at that clock; one that gave calls with no such end is unlimited AT THAT LOAD; a paid row is never in a chain.
    import tempfile
    day = '2026-11-11'
    t0 = calendar.timegm(time.strptime(day + ' 00:00:00', '%Y-%m-%d %H:%M:%S'))
    samp = os.path.join(tempfile.mkdtemp(prefix='book_'), 's.jsonl')
    rows = [{'at': day + 'T03:10:00Z', 'runners': {'0': {'seats': [
                {'agent': 'a', 'key': 'OC_KEY_A2', 'model': 'opencode-go/longcat-2.5-free', 'calls': [t0 + 60, t0 + 120],
                 'last_end': '03:06 RATE opencode-go/longcat-2.5-free: capped before the start, cooling until 11-12 00:00Z'},
                {'agent': 'c', 'key': 'OC_KEY_A2', 'model': 'opencode/minimax-m3.1-flash-free', 'calls': [t0 + 90]}]}}},
            {'at': day + 'T05:00:00Z', 'runners': {'0': {'seats': [
                {'agent': 'b', 'key': 'VERCEL_AI_GATEWAY_KEY', 'model': 'reflection/beam-free',
                 'calls': [t0 + 4 * 3600 + i for i in range(120)]}]}}}]
    with open(samp, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')
    bk = measured(days=3, path=samp, now=t0 + 8 * 3600, cache=None)
    capped = bk[('longcat-2.5', 'OC_KEY_A2')]
    free = bk[('beam-1.0-501b-a23b', 'VERCEL_AI_GATEWAY_KEY')]
    assert capped['cap'] == '03:06Z' and not capped['unlimited'] and capped['calls'] == 2
    assert free['cap'] is None and free['unlimited'] and free['calls'] == 120
    # the free day is ONE BUDGET A KEY: the model with no end note of its own is capped by its key's day, not unlimited
    other = bk[('minimax-m3.1-flash', 'OC_KEY_A2')]
    assert other['cap'] == '03:06Z' and not other['unlimited'], other
    assert measured(days=3, path=samp + '.nope', now=t0, cache=None) == {}
    ok += 1
    assert classify('opencode-go', {'id': 'glm-5.3'}) == ('go-quota', 'opencode-cli')     # paid in the book, listed, never called
    # THE CHAINS FROM THE BOOK (11-11): same key + provider first, the last entry an unlimited model on a held key, a capped
    # model never, a paid row never; the seat's own model never repeats.
    bk2 = {('m1', 'K1'): {'calls': 50, 'cap': None, 'unlimited': False},
           ('m2', 'K1'): {'calls': 40, 'cap': None, 'unlimited': True},
           ('m3', 'K1'): {'calls': 30, 'cap': '05:00Z', 'unlimited': False}}
    r2 = {'runners': {'0': [{'harness': 'opencode', 'provider': 'opencode', 'key': 'K1', 'model': 'own',
                             'word': 'x', 'slot': 1,
                             'fallback': [{'provider': 'opencode', 'key': 'K1', 'model': 'm1'},
                                          {'provider': 'opencode', 'key': 'K1', 'model': 'm3'}]}]},
          'unlimited_by_key': {'K1': [{'provider': 'opencode', 'model': 'm2'}]}}
    fb2 = fallbacks(bk2, r2)
    one = fb2.get(next(iter(fb2)))
    assert one and [e['model'] for e in one][0] == 'm1' and one[-1]['model'] == 'm2'
    assert 'm3' not in [e['model'] for e in one] and 'own' not in [e['model'] for e in one], fb2
    ok += 1
    rt = '| Rating | Model |\n|---|---|\n| 7 | opencode/glm-5.3-flash-free | z |\n| 5 | thinkingmachines/inkling:free | t |\n'
    ct = ('| r | id | task | model | result |\n|---|---|---|---|---|\n| r0 | CR1 | t | dots-3-note-preview:free | PASS | 1 |\n'
          '| r0 | CR2 | t | dots-3-note-preview:free | FAIL | 1 |\n| r1 | CR3 | t | big-pickle | NOT MEASURED (x) | 1 |\n')
    ft = ('| # | agent | model | power |\n|---|---|---|---|\n| 1 | a | opencode/glm-5.3-flash-free | 80.0 |\n'
          '| 2 | b | z-ai/glm-5.3-flash-free | 60.0 |\n| - | c | x | not ranked |\n')
    rec = lambda c, g, w: {'cards': c, 'through_gate': g, 'refused': 0, 'measured': 0, 'wins': w, 'call_errors': 0}
    R = {'rating': parse_ratings(rt), 'canary': parse_canary(ct), 'forge': parse_forge(ft),
         'own': {'beam-1.0-501b-a23b': rec(10, 30, 1), 'laguna-s-2.1': rec(10, 6, 0), 'new': rec(2, 8, 1)}}
    assert R['rating'] == {'glm-5.3-flash': 7, 'inkling': 5}
    assert R['canary'] == {'dots-3-note-preview': [1, 2]}
    assert R['forge'] == {'glm-5.3-flash': 70.0}
    assert score('beam-1.0-501b-a23b', R) == 1.0                       # (30 + 20) / 12, the best measured
    assert score('laguna-s-2.1', R) == round((6 / 12) / (50 / 12), 3)  # 0.12 of the best
    assert score('glm-5.3-flash', R) == round(0.5 * (0.7 + 0.7) / 2, 3)  # unmeasured: half the public mean
    assert score('dots-3-note-preview', R) is None                      # the canary alone does not score
    assert score('new', R) is None and score('nobody', R) is None       # 2 cards: not yet measured
    R2 = dict(R, cards={'crouton-alpha': (1570, 0.96), 'beam-1.0-501b-a23b': (269, 0.87), 'few': (5, 1.0)})
    assert score('crouton-alpha', R2) == 0.96 and score('beam-1.0-501b-a23b', R2) == 1.0 and score('few', R2) is None   # 11-05: room cards score too
    ok += 1
    # Orca's balance door: the numbers kept, the workspace id dropped, the free credits summed with their models
    u = usage_fields({'object': 'balance', 'workspace_id': 1234, 'unit': 'USD', 'paid_balance': 2.5,
                      'free_credit': [{'model': 'orca/dub', 'balance': 6, 'balance_usd': 6}, {'model': 'm2', 'balance_usd': 1.5}]})
    assert u == {'paid_balance': 2.5, 'free_credit': 7.5, 'free_credit_models': ['orca/dub', 'm2']}, u
    assert usage_fields({'object': 'list', 'total_usage': 0}) == {'total_usage': 0}
    assert usage_fields({'data': {'usage': 1.2, 'limit': 5, 'label': 'x'}}) == {'usage': 1.2, 'limit': 5}
    ok += 1
    assert size_of({'context_length': 1048576, 'top_provider': {'max_completion_tokens': 393216}}) == (1048576, 393216)
    assert size_of({'context_window': 128000, 'max_tokens': 8192}) == (128000, 8192) and size_of({'id': 'x'}) == (None, None)
    pub = public_sizes(lambda url: {'data': [{'id': 'deepseek/deepseek-v4.1-flash-1017', 'context_length': 1048576,
                                              'top_provider': {'max_completion_tokens': 393216}}]} if 'openrouter' in url else
                       {'data': [{'id': 'deepseek/deepseek-v4.1-flash', 'context_window': 64000, 'tags': ['reasoning']}]})
    assert pub['deepseek-v4.1-flash-1017'] == {'context': 1048576, 'max_out': 393216, 'from': 'openrouter list', 'tags': ['reasoning']}, pub
    ms = fill_sizes([{'model': 'opencode/deepseek-v4.1-flash-free', 'name': 'deepseek-v4.1-flash-1017'},
                     {'model': 'x/y', 'name': 'y', 'context': 4096}], pub)
    assert (ms[0]['context'], ms[0]['max_out'], ms[0]['size_from']) == (1048576, 393216, 'openrouter list')
    assert (ms[1]['context'], ms[1]['size_from']) == (4096, "its provider's list")
    ok += 1
    ok += caps_selftest()                                    # MODEL-CAPS
    print('MODEL CENSUS SELFTEST: %d of 12' % ok)
    return 0 if ok == 12 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))


