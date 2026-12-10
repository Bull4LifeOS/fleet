#!/usr/bin/env python3
"""codex_verify.py - CODEX-VERIFY (row t_261124090425073afb, engine 11-24): a verdict from a verifier that is not the author
on every engine READY, from the ChatGPT Plus plan Codex is logged in with (paid already, its 5 h and weekly limits unused),
logged for model value.

    python -X utf8 -B tools/codex_verify.py <sha> [--row <id>] [--hard] [--dry] [--repo <path>]
    python -X utf8 -B tools/codex_verify.py --selftest

The run, as measured on one diff with 11 known defects (rows GPT-KEY-USE t_26112302192434eda3):
  - the Codex app's BUNDLED cli (the newest OpenAI.Codex_* folder under WindowsApps, found at each run: the npm one on PATH
    refuses current models); B4L_CODEX_EXE names another;
  - the diff goes IN the prompt on stdin (`git show <sha>`): Windows' read-only sandbox cannot start a process, so Codex is
    never asked to run git;
  - `exec -m <model> -c model_reasoning_effort=high -s read-only --ephemeral --skip-git-repo-check -o <out> -`;
  - gpt-6.1-terra for a routine diff (7 of 11 found, 19 s), gpt-6.2-sol with --hard or a row of difficulty 4+ (9 of 11,
    51 s). Never astra (the admin's word only).
The verdict is a note on the row (`CODEX-VERIFY <model> <PASS|FAIL> in <s> s` and the findings) and one line in
~/B4L/agents/engine/records/codex_verify.jsonl ({at, sha, row, model, seconds, verdict, n_findings, optional finding_files}): the model-value
record. It is advisory: a FAIL is a note for engine, never a block, and nothing here waits on the READY or the lander.
Never read: ~/.codex/auth.json. Never sent: any file but the diff and the prompt; a diff carrying key-like text is not sent.

VERIFY-AFTER-LAND (row t_261127110803bd9baf): the lander lands within about a minute, so a FAIL can arrive after the row
is already on master (MAP-C and FLEET-WOW, 11-27). When a FAIL with findings arrives for a row that has landed the sha
the verifier judged, the findings are no longer just advice: the tool publishes them as a brief artifact and files ONE
fix row in the landed row's lane and fleet, titled 'VERIFY-FIX <row title>', parented by the landed row and assigned to
its author (a short claim made for the author, then back to todo). A marker note on the landed row makes it idempotent:
a second FAIL on the same landed sha files nothing. A FAIL on a row that has not landed yet keeps the old behaviour.

VERIFY-RECALL (row t_2612040019425a8523): before the reviewer is called, the row's title asks the fleet's memory twice -
the vault (tools/vault.py recall, the door the MCP's memory_recall uses, asked as the reviewer so the recall log counts
it in vitals memory_use) and the settled ledger (/api/v2/ledger/search) - 3 hits each, both asked AT ONCE under ONE 1.5 s
deadline, and what comes back goes into the prompt under KNOWN TRAPS. A door that raises, refuses or runs late is skipped with one line in the
note: a verdict never waits on memory and never fails because of it (the health gate, 11-15).
"""
import concurrent.futures
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
from pathlib import PurePosixPath

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RECORDS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'codex_verify.jsonl')
MODEL = 'gpt-6.1-terra'          # routine diffs
HARD_MODEL = 'gpt-6.2-sol'       # D4+ or the ship path (never astra: the admin's word only)
HARD_FROM = 4                    # a row of this difficulty or more is hard
DIFF_MAX = 120_000               # characters of diff sent; more is cut and says so
TIMEOUT_S = 900
FIX_PREFIX = 'VERIFY-FIX '       # VERIFY-AFTER-LAND: the fix row a landed FAIL files (title prefix)
FIX_MARK = 'VERIFY-FIX filed'    # the marker note left on the landed row: one fix row per landed sha
FIX_LEASE_S = 60                 # the claim made for the author lives a minute: the assignee moves, no lease is kept
# VERIFY-RECALL (row t_2612040019425a8523): the reviewer never read the fleet's memory. vitals memory_use measured it on
# 12-04 00:19Z: 17 of 19 claiming seats had recalled in 7 d, and never mira (the Codex reviewer behind CODEX-VERIFY, 106
# claims) or site - so every verdict re-judged the row blind. The sweep fee fact (maker 2.13 bp against the sim's flat
# 5 bp) is exactly what a reviewer should hold a sweep study against. Before the reviewer is called, the row's TITLE asks
# two doors: the fleet's vault (tools/vault.py recall, the door the MCP's memory_recall uses, logged as the reviewer so
# memory_use counts it) and the settled ledger (/api/v2/ledger/search), each capped at TRAPS_HITS hits and TRAPS_BUDGET_S
# seconds; what comes back goes into the prompt under KNOWN TRAPS. A lookup that raises or runs late is skipped with one
# line in the note (the health gate, 11-15): a verdict never waits on memory and never fails because of it.
TRAPS_BUDGET_S = 1.5
TRAPS_HITS = 3
TRAPS_AS = 'mira'                # the seat whose recall this is: the reviewer's, not the runner's (memory_use reads names)
TRAPS_MARK = 'KNOWN TRAPS'
TRAPS_BLOCK = 48000              # the whole KNOWN TRAPS block: a hit is shown WHOLE or not at all - never a part of one
TRAPS_HIT_MAX = 46000            # ...a hit larger than this is not shown: it is counted with its size, and the memory has it whole
TRAPS_NOTICE_RESERVE = 1000      # room kept for the omission notice (16 sizes, then a count), so the block passes no budget
TRAPS_NAME_MAX = 16              # ...the notice names this many left-out hits by size, then counts the rest
TRAPS_NAME_ENTRY = 300           # one named hit never passes this
LIVE_MEMORY = True               # a selftest turns it off (it never reads the fleet's live memory, nor appends to its log)
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
# VERIFY-FREE-FALLBACK (engine 12-01, row t_261201123838943c14): from about 06:20 local 12-01 every Codex run answered ERROR in 4-5 s
# ("purchase more credits or try again at Dec 5th, 2026"): the ChatGPT Plus plan's limit was spent, so every landing went in
# unreviewed. When Codex answers a usage or credit limit, the SAME prompt goes once through the strongest free chat model by our
# own measured score (model_score's record, the census's free classes), and the verdict posts in the same format with its model
# named and `fallback: codex out of credits`. Codex stays first, the verdict stays advisory, a diff with key-like text goes to
# neither, a failure of the fallback too stays ERROR. No paid key, no astra: only the census's free / stealth / preview classes.
LIMIT_RX = re.compile(r'(?i)purchase more credits|settings/usage|usage limit|credit limit|out of credits|hit your limit')
FALLBACK_WHY = 'fallback: codex out of credits'
FALLBACK_PICKS = 24              # free doors the chain considers: measured 12-01 19:4xZ, the one awake door sat 20th in score order
FALLBACK_WAVE = 6                # free models asked the real prompt AT ONCE; the first PASS/FAIL is the one verdict (never two)
FALLBACK_PROBE_S = 20            # a door that cannot answer 'PASS' in 20 s is not awake now (21 of 29 answered 429/410/400 in 24 s)
FALLBACK_PROBE_PROMPT = 'Reply with exactly: PASS'
FALLBACK_TIMEOUT_S = 600                                # the SOCKET read limit, not the answer's time: reflection/beam-free answered the real prompt in 286 s and 300 s, and at 300 three doors in a row read-timed-out (12-01 18:3x-19:0xZ), so the limit is 2x the measured answer
FALLBACK_BUDGET_S = 1500         # no new free model is started once this much time went on the fallback (the note is advice, not a gate; 600 + a pause + 600 = one timeout plus its second round must fit)
FALLBACK_MAX_TOKENS = 20000      # measured 12-01 18:1xZ on the real prompt: reflection/beam-free spent 12000 tokens thinking and answered an EMPTY content (finish length); at 20000 it answered PASS in 263 s
FALLBACK_RETRY_S = 8
# FALLBACK-DEAD-1201 (engine 12-01, the 15:38Z and 16:52Z ERRORs): every cause was thrown away - free_call let an
# HTTPError escape with no code, the chain kept only type(e).__name__ ("HTTPError"), and the note cut the joined list at
# 160 chars. The measured causes are a door's capacity ("HTTP 429 free_rate_limited", "HTTP 503 high demand") and one
# model that answers an empty content on the real prompt after ~4 minutes; all of them are transient, so the chain now
# names each cause, retries a capacity/5xx door once, and gives a whole chain of those one more round after a pause.
FALLBACK_RETRY_CODES = (429, 500, 502, 503, 504)   # a free door at capacity or briefly down: one retry, then the next model
FALLBACK_ROUND_PAUSE_S = 30                        # a chain whose every failure was one of those gets one more round after this
FALLBACK_TRANSIENT_RX = re.compile(r'(?i)HTTP (?:429|500|502|503|504)\b|timed out|timeout')   # capacity, a 5xx, or a door that
#   thought longer than the socket allows: measured 12-01 19:0xZ, three doors in a row gave "The read operation timed out" and the
#   first one stopped the second round - a timeout is the same transient wall as a 429, so it gets the same round (never a dead key
#   or an empty answer, which are what a second round cannot fix)
FALLBACK_CAUSE_MAX = 200                           # one model's cause in the note: its HTTP code, reason and body head
FALLBACK_SAID_MAX = 600                            # the note shows EVERY model's cause (was 160: the 16:52Z causes were cut away)
SECRET = re.compile(r'sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|xox[abprs]-[A-Za-z0-9-]{10,}'
                    r'|-----BEGIN [A-Z ]*PRIVATE KEY-----|Bearer\s+[A-Za-z0-9._~+/-]{30,}')
INSTRUCTIONS = ('You are an independent code verifier; you did not write this change. Below is commit %(sha)s (git show). '
                'Find correctness bugs only: wrong logic, a crash path, a wrong verdict for some input, a mismatch with the '
                "commit message's claims. You have everything you need below; run no commands. Answer in at most 12 lines: "
                'line 1 is exactly PASS or FAIL; then each defect as file:line - what breaks - the input that breaks it. '
                'No praise, no style notes.%(task)s')


def version_key(folder):
    """the version of an 'OpenAI.Codex_26.1117.4957.0_x64__<id>' folder name as a tuple of ints (pure)"""
    m = re.search(r'OpenAI\.Codex_([0-9.]+)_', folder)
    return tuple(int(x) for x in m.group(1).split('.')) if m else ()


def appx_codex(run=subprocess.run):
    """the app's codex.exe by its package's install location, or '' (11-24: WindowsApps cannot be listed here, a glob finds
    nothing, and the folder had moved from 26.1117 to 26.1120 since engine's brief; the package knows where it is)"""
    try:
        r = run(['powershell', '-NoProfile', '-NonInteractive', '-Command',
                 "(Get-AppxPackage -Name 'OpenAI.Codex' | Sort-Object Version -Descending | Select-Object -First 1).InstallLocation"],
                capture_output=True, text=True, timeout=60, **NOWIN)
        loc = (r.stdout or '').strip().splitlines()[-1].strip() if r.returncode == 0 and (r.stdout or '').strip() else ''
    except Exception:                                            # noqa: BLE001 - no powershell: no fallback
        return ''
    exe = os.path.join(loc, 'app', 'resources', 'codex.exe') if loc else ''
    return exe if exe and os.path.isfile(exe) else ''


def find_codex(pattern=None, env=None, appx=None):
    """the argv prefix that runs the bundled Codex cli, or None: B4L_CODEX_EXE, else the newest OpenAI.Codex_* folder's
    codex.exe (a glob, then the package's own install location), found at each run and never hard-coded"""
    env = os.environ if env is None else env
    if env.get('B4L_CODEX_EXE'):
        return [env['B4L_CODEX_EXE']]
    pattern = pattern or os.path.join(env.get('ProgramFiles', r'C:\Program Files'), 'WindowsApps', 'OpenAI.Codex_*',
                                      'app', 'resources', 'codex.exe')
    found = sorted((p for p in glob.glob(pattern) if version_key(p)), key=lambda p: version_key(p))
    if found:
        return [found[-1]]
    exe = (appx or appx_codex)()
    return [exe] if exe else None


def secret_hits(text):
    """the key-like strings of a text (as '<first 6 chars>...'), none of them whole (pure)"""
    return sorted({m.group(0)[:6] + '...' for m in SECRET.finditer(text or '')})


def limit_hit(text):
    """True when a Codex answer says the plan's usage or credit limit is spent (pure)"""
    return bool(LIMIT_RX.search(str(text or '')))


OK_FILE = os.path.join(os.path.dirname(RECORDS), 'free_ok.json')   # the free model whose verdict posted last
# FALLBACK-KNOWN-GOOD (measured 12-01 18:1xZ): with the real 4.7k prompt, 29 free doors answered 429/503/529/timeout except
# vercel's reflection/beam-free, which gave PASS in 263 s at max_tokens 20000. It ranks 9th by StealthMark, so a fresh chain
# (no known-good file yet) would never reach it inside the 900-s budget: these named doors lead until a verdict rewrites the file.
FALLBACK_KNOWN_GOOD = ('reflection/beam-free',)


def load_ok(path=None):
    """{'model': ..., 'at': ...} the free model that gave the last verdict, or {} (FALLBACK-KNOWN-GOOD: at 17:5xZ the only
    answering door was reflection/beam-free, ranked 9th by StealthMark, so the chain's 6 tries never reached it; the model
    that just answered goes first)"""
    try:
        return json.load(open(path or OK_FILE, encoding='utf-8')) or {}
    except (OSError, ValueError):
        return {}


def save_ok(model, path=None):
    """remember the free model that answered, so the next landing starts the chain with it"""
    try:
        p = path or OK_FILE
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump({'model': model, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}, f)
    except OSError:
        pass


def free_picks(census=None, rates=None, limit=FALLBACK_PICKS, ok=None, known=FALLBACK_KNOWN_GOOD):
    """[(provider, key NAME, model)] the strongest free chat models first: the census's free / stealth / preview / go-free models
    that hold a key name and a base URL, ranked by model_score's pass rate over its code-checked tasks (more tasks first on a tie,
    then StealthMark, then the census order). A model with no record of ours follows the measured ones, ranked the same way by
    StealthMark and census order: FALLBACK-DEAD-1201 measured the empty score record (model_score.jsonl is absent on this laptop)
    turning the chain into [] and every landing into "no free model could be picked" - a landing with no reviewer is worse than an
    advisory verdict from a model we have not scored yet. Pure given its inputs; None reads the census file and the score record."""
    import model_score as MS
    if census is None:
        try:
            census = json.load(open(MS.CENSUS, encoding='utf-8'))
        except (OSError, ValueError):
            return []
    rates = MS.pass_rates() if rates is None else rates
    rows, tail = [], []
    for i, m in enumerate((census or {}).get('models') or []):
        prov, model = str(m.get('provider') or ''), str(m.get('model') or '')
        if m.get('class') not in MS.SWEEP_CLASSES or not (m.get('keys') or []) or not model:
            continue
        sp, sm = ('opencode', 'opencode-go/' + model) if prov == 'opencode-go' else (re.sub(r'-a\d+$', '', prov), model)
        if sp not in MS.BASES:
            continue
        n, k = rates.get((sp, sm), (0, 0))
        if n >= 1:
            rows.append((-(k / n), -n, -MS._num(m.get('stealthmark')), i, (sp, m['keys'][0], sm)))
        else:
            tail.append((-MS._num(m.get('stealthmark')), i, (sp, m['keys'][0], sm)))
    out, seen = [], set()
    for who in [w for *_rank, w in sorted(rows)] + [w for *_rank, w in sorted(tail)]:
        if (who[0], who[2]) not in seen:
            seen.add((who[0], who[2]))
            out.append(who)
    lead = []                                                              # FALLBACK-KNOWN-GOOD: the model that just
    for m in ([ok] if ok else []) + list(known or ()):                     # answered first, then the named measured doors
        if m and m not in lead:
            lead.append(m)                                                 # a duplicate would rank it 1 with the rest:
    if lead:                                                               # the sort then moves nothing (measured 12-01)
        rank = {m: i for i, m in enumerate(lead)}
        out.sort(key=lambda w: rank.get(w[2], len(rank)))                  # (sorted is stable: the rest keeps its order)
    return out[:limit]


def _http_cause(e):
    """one HTTP failure as the note shows it: the code, its reason and the head of its body (FALLBACK-DEAD-1201: the chain
    said only 'HTTPError' while the bodies named free_rate_limited and high demand - the cause was thrown away)"""
    try:
        body = e.read().decode('utf-8', 'replace')
    except Exception:                                     # noqa: BLE001 - the status is still a cause without the body
        body = ''
    return 'HTTP %s %s: %s' % (getattr(e, 'code', '?'), getattr(e, 'reason', ''),
                               ' '.join(body.split())[:FALLBACK_CAUSE_MAX])


def free_call(prov, keyname, model, prompt, timeout=FALLBACK_TIMEOUT_S):
    """one chat call to a free model through the route model_score scores it on (key read by NAME from the vault, never printed)
    -> its answer text. A capacity/5xx door is retried once; a failure carries its HTTP code and body head, an empty answer
    carries its finish_reason, so the chain's note names every model's cause."""
    import urllib.error
    import urllib.request
    import model_score as MS
    import vault_keys as V
    base = MS.BASES[prov]
    key = V.key(V.load_names_map().get(keyname, keyname)) or ''
    head = {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.5.0'}
    if prov == 'opencode' and str(model).startswith('opencode-go/'):
        base, model = MS.P.GO_BASE, model.split('/', 1)[1]
        head['x-opencode-session'] = 'ses_verify%d' % int(time.time())
    # measured 12-01 with the real prompt: beam-free is a reasoning model that spent 2,999 of 3,000 output tokens thinking and answered
    # an empty content (finish_reason length), so the budget is the model's room to think, not the 12 lines asked for
    body = {'model': model, 'max_tokens': FALLBACK_MAX_TOKENS, 'messages': [{'role': 'user', 'content': prompt}]}
    if prov == 'nous':
        body['tags'] = MS.P.NOUS_TAGS
    for attempt in (1, 2):
        req = urllib.request.Request(base + '/chat/completions', json.dumps(body).encode(), head)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                d = json.loads(r.read())
            ch = (d.get('choices') or [{}])[0]
            answer = (ch.get('message') or {}).get('content') or ''
            if not str(answer).strip():
                raise RuntimeError('empty answer (finish %s)' % ch.get('finish_reason'))
            return answer
        except urllib.error.HTTPError as e:
            cause = _http_cause(e)
            if e.code not in FALLBACK_RETRY_CODES or attempt == 2:   # a free door at capacity says "retry shortly": once, after a pause
                raise RuntimeError(cause) from None
            time.sleep(FALLBACK_RETRY_S)


def _under(fn, budget_s):
    """fn()'s value, or (None, why) when it raised or ran past budget_s - a lookup never holds a verdict. The worker is a
    DAEMON thread that is never joined: a ThreadPoolExecutor worker is joined by the interpreter's own exit hook, so one
    lookup stuck in a connect held the whole verify process open after the verdict was already written (codex-verify's
    12:38Z finding on the VERIFY-RECALL landing)."""
    box = {}

    def _run():
        try:
            box['v'] = fn()
        except Exception as e:                                     # noqa: BLE001 - no lookup may fail a verdict
            box['e'] = e
    th = threading.Thread(target=_run, daemon=True)
    th.start()
    th.join(budget_s)
    if th.is_alive():
        return None, 'over %s s' % budget_s
    if 'e' in box:
        e = box['e']
        return None, '%s: %s' % (type(e).__name__, str(e).strip()[:80])
    return box.get('v'), ''


def _cut(text):
    """the hit, whole, as the fleet wrote it: no cap, no fold, no marker. Nine codex-verify reads each found something a
    cut removed - a sentence past the cap (12:38Z), one after a comma, an abbreviation, a semicolon (13:00Z .. 13:5xZ),
    one in a middle between head and tail (14:2xZ) - so nothing inside a hit is cut any more; the BLOCK is what is bounded,
    and a hit that does not fit the block is named rather than trimmed (see _trap_lines)."""
    return str(text or '')


def vault_traps(title, vault_py=None, run=subprocess.run, timeout=TRAPS_BUDGET_S):
    """[the fleet's memory on the title] from tools/vault.py recall --json: the same door the MCP's memory_recall uses,
    asked as the reviewer (--as mira, no --via) so the recall log counts it in memory_use"""
    argv = [sys.executable, '-X', 'utf8', '-B', vault_py or os.path.join(HERE, 'vault.py'), 'recall',
            str(title).strip()[:200], '--k', str(TRAPS_HITS), '--json', '--as', TRAPS_AS]
    r = run(argv, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, **NOWIN)
    out = (r.stdout or '').strip()
    if r.returncode != 0:
        said = (out or (r.stderr or '').strip()).splitlines()
        raise RuntimeError(said[-1][:120] if said else 'vault.py rc %s' % r.returncode)
    rows = json.loads((out.splitlines() or ['[]'])[0] or '[]')
    return ['memory %s: %s' % (str(x.get('path') or '?'), _cut(' '.join(str(y) for y in (x.get('lines') or []))))
            for x in rows][:TRAPS_HITS]


def ledger_traps(title, hub=None):
    """[the settled ledger on the title] from /api/v2/ledger/search: what the fleet already tested, and its verdict"""
    if hub is None:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        hub = cc.Hub('engine')
    d = hub.call('/api/v2/ledger/search?' + urllib.parse.urlencode({'q': str(title).strip()[:200]})) or {}
    rows = d.get('rows') if isinstance(d, dict) else None
    out = []
    for x in (rows or [])[:TRAPS_HITS]:
        if not isinstance(x, dict):
            continue
        said = ' - '.join(str(y).strip() for y in (x.get('idea'), x.get('why')) if str(y or '').strip())
        out.append('ledger %s: %s' % (str(x.get('verdict') or '?'), _cut(said)))
    return out


def known_traps(title, hub=None, traps=None, vault_py=None, budget_s=TRAPS_BUDGET_S, live=None):
    """(the KNOWN TRAPS lines for this row's title, why one door was skipped): both lookups run at once under ONE
    budget_s, so two slow doors cost one cap, not two. `traps` is the test seam - a callable (title) -> lines. `live` None means 'when this process may': a
    selftest sets LIVE_MEMORY False and a plant under pytest calls nothing live either, because a lookup would append to
    the fleet's real recall log (live=True is the plant's explicit door to the real code path)."""
    if traps is not None:
        got, why = _under(lambda: traps(title), budget_s)
        return (list(got or [])[:TRAPS_HITS * 2], 'memory skipped (%s)' % why if why else '')
    if (live is None and (not LIVE_MEMORY or 'PYTEST_CURRENT_TEST' in os.environ)) or live is False:
        return [], ''
    # both doors at once: one slow door used to double the block's cost, because the two ran one after the other each
    # capped at budget_s (codex-verify's 12:38Z finding). The block now costs about ONE budget, and a door still past it
    # is skipped by name.
    doors = [('memory', lambda: vault_traps(title, vault_py=vault_py, timeout=budget_s + 0.2)),
             ('ledger', lambda: ledger_traps(title, hub))]
    box = {}

    def _door(name, fn):
        box[name] = _under(fn, budget_s)
    ths = [threading.Thread(target=_door, args=(name, fn), daemon=True) for name, fn in doors]
    for th in ths:
        th.start()
    for th in ths:
        th.join(budget_s + 0.6)                    # one shared deadline for the block, not one per door
    lines, whys = [], []
    for name, _fn in doors:
        got, why = box.get(name, (None, 'over %s s' % budget_s))
        lines += (got or [])
        if why:
            whys.append('%s skipped (%s)' % (name, why))
    return lines[:TRAPS_HITS * 2], '; '.join(whys)


def _cut_hit(k):
    """one known-trap line for the prompt, whole: a memory line arrives with its path and its hit together, and there is no
    per-hit budget to spend (13:1xZ finding, then 14:0xZ)"""
    return _cut(k)


def _where(hit):
    """the hit's own source, for the notice that counts it: a memory hit arrives as 'path: text', so the reviewer can name
    the trap it did not get and read it whole (codex-verify 15:4xZ, 15:5xZ). The path is taken from the first line however
    long it is - a 200-character path is still a path - and only a line with no 'path: ' at all is called a hit without one"""
    head = str(hit).split('\n', 1)[0]
    pos = head.find(': ')
    if pos > 0:
        return head[:pos].strip() or 'a hit whose path is empty'
    return 'a hit whose first line holds no path'


def _notice(left, reserve, twice=()):
    """the one line that counts the hits left out, inside the reserve, and every left-out hit in it is identifiable and sized:
    its path whole with its size while the room lasts (a path is never shortened - two long paths can share a head and a tail
    and only the middle tells them apart), then its place among ALL the hits, largest first, with its size - 'the 2nd of 5,
    52002 characters' names the same trap tools/vault.py recall lists second, since the notice counts the hits the prompt
    shows too (codex-verify 15:9xZ) - then the sizes as counts, then as ranges widening from 1000 characters, each range
    carrying the places it draws from, said as a span, since a hit the prompt shows can sit between two left out (15:13xZ),
    and at last a stated floor for every
    one of them: no step passes the reserve and no left-out hit is counted without a size and a place (15:5xZ to 15:10xZ)"""
    order = sorted(left, key=lambda p: len(p[2]), reverse=True)
    n = order[0][1] if order else 0
    lead = ' - %d known trap(s) left out of this prompt whole, not in part: ' % len(order)

    def path_name(h):
        hit = h[2]
        return '%s (%d characters)' % (_where(hit), len(hit))

    def place_name(h):
        return 'the %d%s of %d, %d characters' % (h[0], _ordinal(h[0]), h[1], len(h[2]))

    def hist(hits):
        by_size = {}
        for h in hits:
            low, high, seen = by_size.get(len(h[2]), (h[0], h[0], 0))
            by_size[len(h[2])] = (min(low, h[0]), max(high, h[0]), seen + 1)
        out = []
        for size, (low, high, seen) in sorted(by_size.items(), reverse=True):
            if seen == 1:
                out.append('%d characters (drawn from place %d)' % (size, low))
            else:
                out.append('%d characters x %d (drawn from places %d to %d)' % (size, seen, low, high))
        return ', '.join(out)

    def ranges(hits, width):
        buckets = {}
        for h in hits:
            lo = len(h[2]) // width * width
            low, high, seen = buckets.get(lo, (h[0], h[0], 0))
            buckets[lo] = (min(low, h[0]), max(high, h[0]), seen + 1)
        return ', '.join('%d-%d characters x %d (drawn from places %d to %d)' % (lo, lo + width - 1, seen, low, high)
                         for lo, (low, high, seen) in sorted(buckets.items(), reverse=True))

    tail = ('. Each is in the fleet memory, tools/vault.py recall lists the same order largest first - read a trap there '
            'whole before you judge it.')
    shown = [(h[0], h[2]) for h in left]
    # two hits alike read alike, so a path that names more than one of them names none of them: that hit is named by its
    # place, which is unique because the rank counts occurrences (codex-verify 12-04, the round-26 class in the path tier).
    # The likeness is counted against EVERY hit, not only the left-out ones: a twin the prompt already carries whole makes
    # the same name just as ambiguous, and a reviewer told 'this path (this size) is left out' while the block shows that
    # very path whole reads the notice as counting a trap he can see (codex round 31 on 629059af)
    same = set(twice or ())

    def name_of(h):
        nm = path_name(h)
        return place_name(h) if nm in same else nm

    for k in range(len(order), 0, -1):
        rest = order[k:]
        more = '' if not rest else ', and %d more: %s' % (len(rest), ', '.join(place_name(h) for h in rest))
        msg = lead + ', '.join(name_of(h) for h in order[:k]) + more + tail
        if len(msg) <= reserve:
            return msg
    msg = lead + ', '.join(place_name(h) for h in order) + tail
    if len(msg) <= reserve:
        return msg
    msg = lead + 'sizes %s' % hist(order) + tail
    if len(msg) <= reserve:
        return msg
    for width in (1000, 10000, 100000, 1000000):
        msg = lead + 'sizes by range, %s' % ranges(order, width) + tail
        if len(msg) <= reserve:
            return msg
    sizes = [len(h[2]) for h in order]
    places = sorted(h[0] for h in order)
    msg = '%s%d of them drawn from places %d to %d, largest first, each at least %d characters%s' % (
        lead, len(order), places[0], places[-1], min(sizes) // 1000 * 1000, tail)
    return msg if len(msg) <= reserve else ('%s%d hit(s).' % (lead, len(order)))[:reserve]


def _ordinal(i):
    """2 -> nd, 3 -> rd, 11 -> th: the place names in the notice read as a reviewer would say them"""
    if 10 <= i % 100 <= 20:
        return 'th'
    return {1: 'st', 2: 'nd', 3: 'rd'}.get(i % 10, 'th')


def _trap_lines(known, budget=TRAPS_BLOCK, reserve=TRAPS_NOTICE_RESERVE):
    """the prompt's known-trap lines: every line here is a hit WHOLE - no part of a hit is ever shown, because a part invites
    the reviewer to judge a trap by half of it (codex-verify 15:2xZ, after rounds 14 and 15 taught that no rule picks the
    right part of a 100000-character hit). A hit that does not fit - larger than TRAPS_HIT_MAX or past the block's room - is
    not shown and is COUNTED with its size and its place, so the reviewer sees that it exists and which one it is; two
    identical hits keep two places, since the rank counts occurrences and not texts (codex-verify 15:10xZ)."""
    hits = [_cut_hit(k) for k in known]
    rank_of = dict((at, i + 1) for i, at in enumerate(sorted(range(len(hits)), key=lambda at: -len(hits[at]))))
    out, used, left = [], 0, []
    for at, hit in enumerate(hits):
        line = ' - ' + hit
        if len(hit) <= TRAPS_HIT_MAX and used + len(line) + 1 <= budget - reserve:
            out.append(line)
            used += len(line) + 1
        else:
            left.append((rank_of[at], len(hits), hit))
    if left:
        named = {}
        for hit in hits:
            nm = '%s (%d characters)' % (_where(hit), len(hit))
            named[nm] = named.get(nm, 0) + 1
        out.append(_notice(left, reserve, set(nm for nm, n in named.items() if n > 1)))
    return out


def build_prompt(sha, diff, title='', known=()):
    """the verifier's prompt: engine's instructions (tmp/codex/prompt.txt, 11-24), the row's task, the fleet's known
    traps on that subject, then the diff (pure)"""
    cut = ''
    if len(diff) > DIFF_MAX:
        cut = '\n[diff cut at %d of %d characters]' % (DIFF_MAX, len(diff))
        diff = diff[:DIFF_MAX]
    task = (' The row this change serves: %s.' % title.strip()[:200]) if title.strip() else ''
    traps = ''
    if known:
        traps = ('\n\n%s - what the fleet already measured on this subject, from its memory and its settled ledger. Use '
                 'it: a change that walks into a known trap is a defect, and a fix the fleet already tested and refuted '
                 'is no fix.\n%s' % (TRAPS_MARK, '\n'.join(_trap_lines(known))))
    return (INSTRUCTIONS % {'sha': sha, 'task': task}) + traps + '\n\n' + diff + cut + '\n'


def parse(text):
    """(verdict, findings): line 1 PASS or FAIL (else UNCLEAR), and every line after it (the prompt allows 12): an answer that
    does not start with file:line is still the finding (11-24: 'FAIL / commit e406dc1d:1 - no diff supplied' read as 0 findings)"""
    lines = [ln.rstrip() for ln in str(text or '').splitlines() if ln.strip()]
    first = lines[0].strip().strip('`*').upper() if lines else ''
    verdict = first if first in ('PASS', 'FAIL') else 'UNCLEAR'
    return verdict, lines[1:13]


# VERIFY-ADVISORY-WORDS (engine 12-06, site 98958): two seats in 10 min read an ERROR note as a hold and asked for a waiver;
# the lander lands on the tests (engine_autoland VERIFY_MODE), so a verdict other than PASS says so on its second line
ADVISORY_LINE = 'advisory: the lander lands on the tests, nothing to wait for or waive; fix a real finding in a newer READY'


FINDING_FILE_RX = re.compile(r'^\s*(?:[-*]\s+|\d+\.\s+)?(?:\*\*|\*)?(?:(`+)([\w./\\+@~%() =#,;!$&\'`\[\]^-]*\.py)\1:[1-9]\d*(?:_+)?\b|([\w./\\+@~%() =#,;!$&\'`\[\]^-]*\.py)`?(?:_+)?:[1-9]\d*(?:_+)?\b)')
FINDING_MD_LINK_RX = re.compile(r'^\s*(?:[-*]\s+|\d+\.\s+)?(?:\*\*|\*)?\[((?:[^\]]|\](?!\())+)\]\(')
PROSE_FIRST_TOKENS = frozenset('fix go see check run do does the a an wrong this that it is are was were in on at to from with when while use using add remove change update make try note bug error found bad broken'.split())


def finding_file(finding):
    """The repository-relative Python file one verifier finding names, or None."""
    text = str(finding)
    md = FINDING_MD_LINK_RX.match(text)
    retry = ''
    if md:
        dest = ''
        tail = ''
        depth = 1
        i = md.end()
        k = i
        while k < len(text) and text[k] in ' \t':
            k += 1
        angle_to = text.find('>', k) if k < len(text) and text[k] == '<' else -1
        while i < len(text):
            if text[i] == '\\' and i + 1 < len(text):
                i += 2
                continue
            if i <= angle_to:
                i += 1
                continue
            if text[i] in '"\'' and i > md.end() and text[i - 1] in ' \t':
                quote = text[i]
                i += 1
                while i < len(text) and text[i] != quote:
                    if text[i] == '\\' and i + 1 < len(text):
                        i += 1
                    i += 1
                i += 1
                continue
            if text[i] == '(':
                depth += 1
            elif text[i] == ')':
                depth -= 1
                if depth == 0:
                    dest = text[md.end():i]
                    m2 = re.match(r'\s*(:[1-9]\d*)?', text[i + 1:])
                    tail = (m2.group(1) or '') if m2 else ''
                    break
            i += 1
        text = md.group(1) + tail
        dest = dest.replace('\\\\', '\\').replace('\\(', '(').replace('\\)', ')')
        dest = dest.strip()
        ma = re.match(r'^<([^>]*)>(?:\s+(?:"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\([^()]*\)))?$', dest)
        m3 = re.match(r'^(\S+)(?:\s+(?:"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\([^()]*\)))?$', dest)
        if ma:
            dest = ma.group(1)
        elif m3:
            dest = m3.group(1)
        if dest.startswith('<') and dest.endswith('>'):
            dest = dest[1:-1]
        if re.match(r'[A-Za-z][A-Za-z0-9+.-]*://', dest):
            dest = ''
        frag = re.match(r'^(.*(?:\.py|(?i:%2Epy)))#L([1-9]\d*)(?:-L?\d+)?$', dest)
        retry = ('%s:%s' % (urllib.parse.unquote(frag.group(1)), frag.group(2))) if frag else urllib.parse.unquote(dest) + tail
    for cand, explicit in ((retry, True), (text, False)):
        match = cand and FINDING_FILE_RX.match(cand)
        if not match:
            continue
        g = 2 if match[2] else 3
        name = match[g].replace('\\', '/')
        paired = g == 3 and name.startswith('`') and (cand[match.end(g):match.end(g) + 1] == '`' or cand[match.end():match.end() + 1] == '`')
        if paired:
            at = match.end(g) if cand[match.end(g):match.end(g) + 1] == '`' else match.end()
            close_run = len(cand[at:]) - len(cand[at:].lstrip('`'))
            lead_ticks = len(name) - len(name.lstrip('`'))
            name = name[min(close_run, lead_ticks):]
        us_m = re.match(r'`?:[1-9]\d*(_+)', cand[match.end(g):])
        us_pre = re.match(r'_+', cand[match.end(g):])
        us_paired = name.startswith('_') and (us_m is not None or us_pre is not None)
        if us_paired:
            trail = len(us_pre.group(0)) if us_pre else len(us_m.group(1))
            lead = len(name) - len(name.lstrip('_'))
            name = name[min(trail, lead):]
        path = PurePosixPath(name)
        decoded = urllib.parse.unquote(name).replace('\\', '/')
        spaced_ok = (('/' in name and (' ' not in name or name.split(' ', 1)[0].split('/')[0].lower() not in PROSE_FIRST_TOKENS)) or ('/' not in name and (' ' not in name or len(name.split(' ', 1)[0]) == 1 or len(name.rsplit(' ', 1)[-1][:-3]) > len(name.split(' ', 1)[0]))))
        if explicit or paired or us_paired or g == 2:
            spaced_ok = True
        if not path.is_absolute() and '..' not in path.parts and '..' not in decoded.split('/') and not decoded.startswith('/') and not re.match(r'[A-Za-z]:', decoded) and not re.match(r'[A-Za-z]:', name) and spaced_ok:
            return path.as_posix()
    return None


def finding_files(findings):
    """Repository-relative Python files named at the start of verifier findings."""
    return sorted({f for f in (finding_file(finding) for finding in findings) if f})


def note_text(model, verdict, seconds, findings, extra='', sha=''):
    # VERIFY-SHA (engine 11-25, CODEX-VERIFY on a1fc494f): on a row with two branches the lander could credit B's verdict
    # to A; the verdict names the sha it judged, so the lander pairs it with its own READY
    head = 'CODEX-VERIFY %s %s in %d s%s' % (model, verdict, round(seconds), (' · sha %s' % sha[:12]) if sha else '')
    lines = ([ADVISORY_LINE] if str(verdict).upper() != 'PASS' else []) + list(findings or [])
    return head + (extra and ' (%s)' % extra) + ('\n' + '\n'.join(lines) if lines else '')


def record_line(at, sha, row, model, seconds, verdict, n, fallback=False):
    rec = {'at': at, 'sha': sha, 'row': row or '', 'model': model, 'seconds': round(seconds, 1), 'verdict': verdict,
           'n_findings': n}
    if fallback:
        rec['fallback'] = True                                   # VERIFY-FREE-FALLBACK: a free model judged it, Codex was out of credits
    return rec


def append_record(rec, path=None):
    path = path or RECORDS
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, sort_keys=True) + '\n')


def _git(args, repo, run=subprocess.run):
    r = run(['git'] + args, cwd=repo or ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120,
            **NOWIN)
    return r.stdout if r.returncode == 0 else ''


def resolve_sha(sha, repo=None, run=subprocess.run):
    """the commit id behind a ref: a verdict is EVIDENCE on a commit, never on a label. A seat ran
    `codex_verify.py HEAD --row <row>` 37 times on one row, so every record said sha 'HEAD'; fail_signal keys a verify
    fail by the file its commit touched and resolved that label against whatever the LIVE checkout held at that moment
    (29 events were blamed on tools/vitals_reds_live.py between 17:37Z and 21:50Z, and the same code at 23:0xZ answered
    tools/test_sweep_parity_live.py). A real commit id is returned untouched, and a ref git cannot resolve is kept as it
    came, so a fixture without a repo still behaves as before."""
    s = str(sha or '').strip()
    if re.fullmatch(r'[0-9a-fA-F]{7,40}', s):
        return s
    return (_git(['rev-parse', '--verify', s], repo, run) or '').strip() or s


def git_show(sha, repo=None, run=subprocess.run, base='origin/master'):
    """the commit as a verifier must read it. A plain commit is `git show`. A MERGE commit (ready_post merges origin/master
    into the branch before its READY, so most READY shas are merges) shows nothing under `git show` - the first verdicts of
    11-24 read 'no code diff was supplied' - so its diff is the net change against its master-side parent: the branch's work.

    MERGE-SIDE (t_2611251443443a39e3, the review of f993920a): the master side is the parent already in `base` when only
    one is. When BOTH are (a sha that has landed) the graph alone does not say which side came from master, and reading
    `parents[-1]` as master made a LANDER merge (the lander merges the branch ON master: parents = [master, branch]) show
    master's incoming work as the commit's net change - or an EMPTY diff when master had not moved, which is the failure
    this function exists to fix. So the merge's own subject decides, because git writes which side was merged in:
    "Merge branch 'master' into x" / "Merge remote-tracking branch 'origin/master'" came FROM master, so the master side
    is the merged-in parent (the last one); "Merge branch 'work'" made on master came from the branch, so the master side
    is the first parent. A subject naming neither side (a hand-written message) is not guessed at: both boundaries are
    shown, labelled.

    BRANCH-DIFF (PROBLEM codex-verify, row t_261128234359b35527): a PLAIN commit whose parent is not in `base` is the tip of
    a branch of several commits, and `git show` of it is the tip alone. PLANT-GATE (81aa8805) and DONE-GATE-LAND (1dfabe1f)
    ended on a docs/build/lander.md entry after a merge of master, so Codex read the 12-line doc and never the +349 lines of
    engine_autoland.py behind it (29 READYs of 11-24..11-28 were such tips). Its diff is the branch's net change against
    its fork point on `base` - what the lander lands - with the branch's commit subjects. A parent already in `base` (a
    one-commit branch, or a tip that has landed) is still `git show`. A branch whose net change is EMPTY (a file added in
    one commit and deleted in the next: CODEX-VERIFY on e42e1c15, row t_261129014035eab80b) lands nothing, so it is an
    empty diff - SKIPPED by the caller, as two identical merge trees are - never the tip alone, a change that never lands.
    Empty is git's own answer (`diff --quiet` exit 0); a net diff that FAILS still shows the tip."""
    parents = _git(['rev-list', '--parents', '-n', '1', sha], repo, run).split()[1:]
    if len(parents) < 2:
        fork = ''
        if parents and run(['git', 'merge-base', '--is-ancestor', parents[0], base], cwd=repo or ROOT,
                           capture_output=True, **NOWIN).returncode != 0:
            fork = _git(['merge-base', sha, base], repo, run).strip()
        if fork and fork != sha and fork != parents[0]:
            body = _git(['diff', '--no-color', fork, sha], repo, run)
            if body:
                head = _git(['show', '--no-patch', '--no-color', sha], repo, run)
                subjects = _git(['log', '--no-color', '--format=%h %s', '%s..%s' % (fork, sha)], repo, run).strip()
                return '%s\n(the tip of a branch: the diff below is its net change against its fork point %s on %s, what ' \
                       'the lander lands, not this commit alone; the branch\'s commits:\n%s)\n\n%s' % (
                           head, fork[:8], base, subjects, body)
            if run(['git', 'diff', '--quiet', fork, sha], cwd=repo or ROOT, capture_output=True,
                   **NOWIN).returncode == 0:                  # the branch lands nothing: nothing to verify, said by the caller
                return ''
        return _git(['show', '--no-color', sha], repo, run)
    side = [p for p in parents if run(['git', 'merge-base', '--is-ancestor', p, base], cwd=repo or ROOT, capture_output=True,
                                       **NOWIN).returncode == 0]
    head = _git(['show', '--no-patch', '--no-color', sha], repo, run)
    against = side[0] if len(side) == 1 else None
    graph_side = False
    if against is None and len(side) == 2:
        # MERGE-FIRST-PARENT (engine 12-05, row t_2612051048596c5696; site 97274): the LANDER merges a branch on a detached
        # master with `merge --no-ff <sha>`, subject "Merge commit '<branch sha>' into HEAD" (parents = [master, branch]).
        # Once landed, both parents are in `base`, and CODEX-OWN-DIFF below read the named sha (the BRANCH) as the master side:
        # d63db17b (the router row) was reviewed on master's incoming work and drew 3 findings on studies/wt_p2_ties_read.py,
        # filed as a VERIFY-FIX on the wrong row. The graph separates the two "into HEAD" forms: a merged-in MASTER sha sits
        # on `base`'s first-parent chain; a merged-in branch sha never does. Only that one form, decided both ways, is read here.
        subj0 = _git(['show', '-s', '--format=%s', sha], repo, run) or ''
        m0 = re.search(r"Merge commit '([0-9a-fA-F]{7,40})' into HEAD\b", subj0)
        if m0 and parents[-1].lower().startswith(m0.group(1).lower()):
            fp = set(_git(['rev-list', '--first-parent', '-n', '50000', base], repo, run).split())
            if parents[0] in fp and parents[-1] not in fp:
                against = parents[0]
                graph_side = True
    if against is None:                                       # both parents in `base` (landed) or neither: the subject decides
        # git writes the merge's own sentence: "Merge branch 'X' into Y" names the merged-in side X and the branch Y it was
        # made on; on master it drops the "into" entirely. So the MASTER side is the FIRST parent when the merge was made on
        # master (X != master), and the merged-in one (the state doesn't matter: git puts the merged-in commit last) when
        # master was merged in. A hand-written subject that names neither side is not guessed at.
        subj = _git(['show', '-s', '--format=%s', sha], repo, run) or ''
        m = re.search(r"Merge (?:remote-tracking )?branch '([^']+)'(?: into (\S+))?", subj)
        is_master = lambda s: str(s or '').split('/')[-1] == 'master'        # noqa: E731 - one comparison, one name
        if m and is_master(m.group(1)) and not is_master(m.group(2)):
            against = parents[-1]                             # master was merged INTO the branch: master side = merged-in
        elif m and is_master(m.group(2) or 'master') and not is_master(m.group(1)):
            against = parents[0]                              # the branch was merged into master: master side = first parent
        if against is None:
            # CODEX-OWN-DIFF (row t_261202205422c8eb56, measured on cd6037682480): ready_post merges master in with
            # `git merge <sha>`, whose subject is "Merge commit '<sha>' into <branch>" - a form the rule above does not
            # know, so both boundaries were shown and the review read master's incoming work as the branch's change
            # (3 misrouted findings on 12-02: bnh_live's READY drew findings on james_stein_sharpe.py, lead_mastery.py
            # and fe_watch.py, all from master). The named sha is the merged-in commit and git writes it LAST; when it is
            # the last parent and that parent is in `base`, the last parent is the master side. A "Merge commit" whose
            # sha is not the last parent is still not guessed.
            m_sha = re.search(r"Merge commit '([0-9a-fA-F]{7,40})' into \S+", subj)
            if m_sha and parents[-1].lower().startswith(m_sha.group(1).lower()) and parents[-1] in side:
                against = parents[-1]
    if against is not None:
        body = _git(['diff', '--no-color', against, sha], repo, run)
        if body:
            return '%s\n(a merge commit: the diff below is its net change against its master-side parent %s)\n\n%s' % (
                head, against[:8], body)
        if graph_side:     # MERGE-FIRST-PARENT: the graph named the master side, so empty means the branch landed nothing new
            return ''      # (d63db17b: its work was already on master); the other side is master's incoming work, never shown
        other = [(p, _git(['diff', '--no-color', p, sha], repo, run)) for p in parents if p != against]
        other = [(p, b) for p, b in other if b]
        if not other:                                         # two identical trees: nothing to verify, said by the caller
            return ''
        return '%s\n(a merge commit: empty against its master-side parent %s, so the change shown is the one against its ' \
               'other parent %s)\n\n%s' % (head, against[:8], other[0][0][:8], other[0][1])
    bodies = [(p, _git(['diff', '--no-color', p, sha], repo, run)) for p in parents]
    bodies = [(p, b) for p, b in bodies if b]
    if not bodies:
        return ''
    if len(bodies) == 1:
        return '%s\n(a merge commit: the diff below is its net change against its parent %s)\n\n%s' % (
            head, bodies[0][0][:8], bodies[0][1])
    return '%s\n(a merge commit: BOTH parents are on %s and its subject names neither side, so which boundary is this ' \
           'commit\'s own work is not in the graph; both are shown below, labelled - the commit message decides)\n\n%s' % (
        head, base, '\n\n'.join('(against parent %s)\n%s' % (p[:8], b) for p, b in bodies))


def row_task(row, hub=None):
    """the whole row (the raw task, with its events) or {}: a fault here never stops a verdict"""
    if not row:
        return {}
    try:
        if hub is None:
            sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
            import cc
            hub = cc.Hub('engine')
        d = hub.call('/api/v2/tasks/%s' % row) or {}
        t = d.get('task') if isinstance(d, dict) and isinstance(d.get('task'), dict) else d
        return t if isinstance(t, dict) and t.get('id') else {}
    except Exception:                                            # noqa: BLE001 - the board is advisory here
        return {}


def row_facts(row, hub=None):
    """(title, difficulty) of a row from the board; ('', 0) when it cannot be read - a fault here never stops a verdict"""
    t = row_task(row, hub)
    try:
        return str(t.get('title') or ''), int(t.get('difficulty') or 0)
    except (TypeError, ValueError):
        return str(t.get('title') or ''), 0


def row_notes(task):
    """a row's own timeline, oldest first: every event that carries a note, as {at, by, kind, note}"""
    out = []
    for e in (task.get('events') or []):
        d = e.get('data') if isinstance(e.get('data'), dict) else {}
        note = str(d.get('note') or '').strip()
        if note:
            out.append({'at': e.get('at'), 'by': e.get('by'), 'kind': e.get('kind'), 'note': note})
    return out


def landed_row(task, sha):
    """True when this row landed the sha the verifier judged: the lander's own 'LANDED <branch> <sha> as <master sha>'
    event names it, or the row is done with no LANDED event at all (AUTO-CLOSE closed it on that landing). A row whose
    LANDED event names a DIFFERENT sha does not count, so a superseded READY never files for work that never landed."""
    if not sha:
        return False
    short = sha[:12]
    landed = [n['note'] for n in row_notes(task) if n['note'].startswith('LANDED ')]
    if any(sha in n or short in n for n in landed):
        return True
    return not landed and str(task.get('status') or '') == 'done'


def fix_filed(task, sha):
    """True when a fix row was already filed for this landed sha (the marker note this tool leaves on the landed row)"""
    return any(FIX_MARK in n['note'] and sha in n['note'] for n in row_notes(task))


def fix_brief(row, sha, model, findings, task):
    """the fix row's brief: the verifier's findings on the landed row and the sha they were judged on (pure)"""
    title = str(task.get('title') or row)
    lines = ['# VERIFY-FIX: %s' % title, '',
             'The independent verifier (CODEX-VERIFY, %s) failed row %s at sha %s.' % (model, row, sha), '',
             'The row had already landed when the verdict arrived (VERIFY-AFTER-LAND), so these findings are still real '
             'work on master; this row is the fix.', '']
    lines += ['%d. %s' % (i, f) for i, f in enumerate(findings, 1)] or ['(the verifier gave no finding line)']
    lines += ['', 'Filed automatically by tools/codex_verify.py from the verdict note on %s.' % row]
    return '\n'.join(lines) + '\n'


def file_fix(row, sha, findings, task, hub=None, model=MODEL, log=print):
    """VERIFY-AFTER-LAND: a FAIL with findings on a row that already landed files its fix row once per sha - same lane and
    fleet, title 'VERIFY-FIX <row title>', parent = the landed row, the findings as the brief, and the row's author as the
    assignee (a claim made for the author, then back to todo, as fleet_queue's reseat does). Never raises: the verdict is
    already on the row and a fault here must not lose it. -> the fix row id, or '' when nothing was filed"""
    try:
        if not row or not sha or not findings:
            return ''
        task = task or row_task(row, hub)
        if not task or not landed_row(task, sha) or fix_filed(task, sha):
            return ''
        if hub is None:
            sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
            import cc
            hub = cc.Hub('engine')
        title = str(task.get('title') or row).strip()
        slug = re.sub(r'[^a-z0-9]+', '-', ('verify-fix-%s-%s' % (row, sha[:12])).lower()).strip('-')
        rel = ''
        try:
            r = hub.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'title': (FIX_PREFIX + title)[:120],
                                            'body': fix_brief(row, sha, model, findings, task), 'ext': 'md'})
            rel = str((r or {}).get('rel') or '')
        except Exception:                                        # noqa: BLE001 - no brief, no row: the brief is the detail
            rel = ''
        if not rel:
            return ''
        body = {'title': (FIX_PREFIX + title)[:120], 'fleet': str(task.get('fleet') or 'engine'),
                'lane': str(task.get('lane') or 'engine'), 'kind': 'build', 'brief_rel': rel,
                'parent': row, 'client_key': 'verify-fix-%s' % sha}
        try:
            difficulty = int(task.get('difficulty') or 0)
        except (TypeError, ValueError):
            difficulty = 0
        if difficulty:
            body['difficulty'] = difficulty
        try:
            r = hub.call('/api/v2/tasks', body, tries=1, timeout=60)
        except Exception:                                        # noqa: BLE001 - SPLIT-MERGE refuses a child of a done row
            body.pop('parent', None)                             # (the brief and the marker still tie it to the row)
            try:
                r = hub.call('/api/v2/tasks', body, tries=1, timeout=60)
            except Exception:                                    # noqa: BLE001 - the verdict stands; engine sees the note
                return ''
        rid = str((r or {}).get('id') or ((r or {}).get('task') or {}).get('id') or '')
        if not rid:
            return ''
        author = str(task.get('assignee') or '').strip()
        tail = ' (the landed row has no author)'
        if author:
            try:                                                 # the hub has no assign action: a claim made for the
                hub.call('/api/v2/tasks/%s/claim' % rid,        # author moves the assignee, then todo releases the lease
                         {'by': author, 'lease_s': FIX_LEASE_S}, tries=1)
                tail = ' Assigned to its author %s.' % author
            except Exception:                                    # noqa: BLE001 - the row is still filed and open
                tail = ' Its author is %s (the claim for them was refused).' % author
        try:
            hub.call('/api/v2/tasks/%s/update' % rid, {'status': 'todo', 'note':
                     'VERIFY-FIX filed automatically from the landed row %s, sha %s: the findings are the brief %s.%s'
                     % (row, sha[:12], rel, tail)}, tries=1)
        except Exception:                                        # noqa: BLE001 - the row exists; the marker still names it
            pass
        try:
            hub.call('/api/v2/tasks/%s/update' % row, {'note': '%s %s for this row\'s sha %s (one fix row per landed sha)'
                                                         % (FIX_MARK, rid, sha)}, tries=1)
        except Exception:                                        # noqa: BLE001 - a lost marker may file a second row later
            pass
        log('VERIFY-FIX %s: filed %s for the landed row %s' % (sha[:8], rid, row))
        return rid
    except Exception:                                            # noqa: BLE001 - filing never loses a delivered verdict
        return ''


def post_note(row, text, hub=None):
    try:
        if hub is None:
            sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
            import cc
            hub = cc.Hub('engine')
        hub.call('/api/v2/tasks/%s/update' % row, {'note': text})
        return True
    except Exception:                                            # noqa: BLE001 - the record file still has the line
        return False


def free_probe(picks, timeout=FALLBACK_PROBE_S, call=None):
    """[(provider, key NAME, model)] of the doors that answer a tiny prompt NOW, in the picks' own order.

    FALLBACK-AWAKE (measured 12-01 19:4xZ on this laptop): 21 of 29 free doors answered 429/410/400 in under 24 s while 8
    answered 'PASS' in 1-9 s, and the score order put only dead/hanging doors in the chain's first 6 - the budget was spent
    before the awake door (rank ~20) was ever asked. One 20-s tiny prompt per door tells the real prompt where to go."""
    import threading
    call = call or free_call
    live, lock = {}, threading.Lock()

    def ask(i, door):
        try:
            call(door[0], door[1], door[2], FALLBACK_PROBE_PROMPT, timeout=timeout)
            awake = True
        except Exception:                                    # noqa: BLE001 - a door that cannot answer PASS is not awake
            awake = False
        with lock:
            live[i] = awake

    threads = [threading.Thread(target=ask, args=(i, d), daemon=True) for i, d in enumerate(picks)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout + 10)                                 # a door past its own socket limit is not awake, and never holds the run
    return [d for i, d in enumerate(picks) if live.get(i)]


def ask_wave(who, prompt, free_fn=None):
    """([(model, answer, seconds, cause)] in COMPLETION order, (model, answer, seconds) of the verdict or None).

    FALLBACK-WAVE (measured 12-01 19:4xZ): a free door that hangs costs the whole socket limit, so four doors in a row
    timed out at 300-600 s and the queue never reached the door that answered in 84 s. The doors are free and independent,
    so a wave is asked at once and the FIRST PASS/FAIL ends the wait - one verdict, never two. Daemon threads: a door still
    thinking when the verdict arrives never holds the process."""
    import queue
    import threading
    q = queue.Queue()
    call = free_fn or free_call

    def ask(door):
        prov, keyname, fm = door
        t0 = time.time()
        try:
            q.put((fm, call(prov, keyname, fm, prompt), time.time() - t0, ''))
        except Exception as e:                               # noqa: BLE001 - one dead door is a cause, never a crash
            q.put((fm, None, time.time() - t0, str(e) or type(e).__name__))

    for door in who:
        threading.Thread(target=ask, args=(door,), daemon=True).start()
    done, win = [], None
    for _ in range(len(who)):
        fm, answer, seconds, cause = q.get()
        if answer is not None and not str(answer).strip():    # a reasoning model that overruns: no verdict, a cause
            answer, cause = None, 'empty answer'
        done.append((fm, answer, seconds, cause))
        if answer is not None and parse(answer)[0] in ('PASS', 'FAIL'):
            win = (fm, answer, seconds)
            break
    return done, win


def fallback(sha, title, diff, codex_s, end, picks=None, free_fn=None, log=print, budget_s=FALLBACK_BUDGET_S, probe_fn=None,
             known=()):
    """VERIFY-FREE-FALLBACK: Codex is out of credits - the SAME prompt through the strongest free models; the first PASS/FAIL
    gives the one verdict (posted as `CODEX-VERIFY <free model> <verdict> in <s> s (fallback: codex out of credits)`).
    A tiny probe finds the doors awake now, each wave asks FALLBACK_WAVE of them at once (first verdict wins), every model's
    cause is kept in the note (FALLBACK-DEAD-1201), and a chain whose every failure was a capacity/5xx/timeout door gets one
    more round after FALLBACK_ROUND_PAUSE_S. No free model answering stays ERROR, as before. -> end(...)'s (text, record)"""
    try:
        who = list(picks) if picks is not None else free_picks(ok=load_ok().get('model'))
    except Exception as e:                                       # noqa: BLE001 - an unreadable census is no fallback, said
        return end('ERROR', 'codex out of credits and no free model could be picked (%s)' % type(e).__name__, codex_s)
    prompt = build_prompt(sha, diff, title, known)
    said = []
    t_start = time.time()
    if (picks is None and free_fn is None) or probe_fn is not None:
        probe = probe_fn or free_probe
        awake = [d for d in probe(who) if d in who]
        log('free probe: %d of %d doors awake' % (len(awake), len(who)))
        if awake:
            who = awake                                          # a door that just refused a tiny prompt is not asked the real one
    retry_all = True
    for rnd in (1, 2):
        if rnd == 2:
            if not retry_all or time.time() - t_start > budget_s:
                break
            time.sleep(FALLBACK_ROUND_PAUSE_S)
            said = []                                            # the second round's causes are the ones to show
            retry_all = True
        for i in range(0, len(who), FALLBACK_WAVE):
            if time.time() - t_start > budget_s:
                said.append('budget spent')
                break
            done, win = ask_wave(who[i:i + FALLBACK_WAVE], prompt, free_fn)
            for fm, answer, _secs, cause in done:
                if cause:
                    said.append('%s %s' % (fm, cause[:FALLBACK_CAUSE_MAX]))
                    if not FALLBACK_TRANSIENT_RX.search(cause):
                        retry_all = False                        # a dead key/model or an empty answer is no capacity blip
                elif answer is not None and parse(answer)[0] == 'UNCLEAR':
                    # measured 12-01: a reasoning model answered its own thinking ("Wait, no, it's ...") with the budget spent; that is no
                    # verdict, so the next model is asked - a free model's guess at PASS or FAIL never reaches the row
                    said.append('%s unclear' % fm)
            if win:
                fm, answer, seconds = win
                verdict, findings = parse(answer)
                log('CODEX-VERIFY %s %s %s: %d finding(s) in %d s (fallback)' % (sha[:8], fm, verdict, len(findings), round(seconds)))
                if picks is None and free_fn is None:            # FALLBACK-KNOWN-GOOD: only the production chain remembers (a test seam never writes it)
                    save_ok(fm)
                return end(verdict, FALLBACK_WHY, seconds, findings, by=fm)
        if said and said[-1] == 'budget spent':
            break
    return end('ERROR', 'codex out of credits and the free fallback gave no answer (%s)'
               % ('; '.join(said)[:FALLBACK_SAID_MAX] or 'no free model with a score'), codex_s)


def purge(path):
    """remove a folder that holds a READ-ONLY file (the Codex CLI's git objects are read-only, and on Windows a
    read-only file cannot be unlinked, so rmtree leaves the whole folder behind). tools/sweep.py's remove() clears the
    read-only bit and retries; a cleanup fault is caught at the call site, so it never takes the verdict with it.
    CODEX-PURGE-FIX (capella review 254fe168): a folder that SURVIVES both the sweeper and the rmtree fallback RAISES
    - the call site logs it - instead of returning False quietly and leaving the leftover in %TEMP% unsaid."""
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import sweep
        sweep.remove(path)
    except Exception:                                    # noqa: BLE001 - a sweeper fault is not fatal: the
        pass                                             # fallback below still gets its try
    shutil.rmtree(path, ignore_errors=True)
    if os.path.exists(path):
        raise RuntimeError('purge could not remove %s: the folder survived the sweeper and the fallback' % path)
    return True


def resolve_sha(sha, repo=None, run=subprocess.run):
    """HEAD-KEY (engine 12-07): a NAME ('HEAD', a branch) -> the full commit id it points at now, at the moment of the review,
    so the record and the note name the judged commit; fail_signal keyed 46 'HEAD' records to whatever was checked out
    later. A commit id, or a name git cannot resolve, comes back unchanged (a test seam's fake id stays a fake id)."""
    s = str(sha or '')
    if not s or re.match(r'^[0-9a-fA-F]{40}$', s):
        return s
    try:
        r = run(['git'] + (['-C', repo] if repo else []) + ['rev-parse', '--verify', '--quiet', s + '^{commit}'],
                capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return s
    out = (r.stdout or '').strip()
    return out if r.returncode == 0 and re.match(r'^[0-9a-f]{40}$', out) else s


def verify(sha, row='', hard=False, repo=None, codex=None, diff_fn=None, hub=None, records=None, run=subprocess.run,
           now=None, timeout=TIMEOUT_S, log=print, picks=None, free_fn=None, probe_fn=None, traps=None):
    """one verdict -> (the note text, the record line). A diff with key-like text is not sent; an empty diff and a timeout
    end as a recorded SKIPPED / TIMEOUT line, never an exception. A missing Codex cli and a usage/credit limit both send the
    same prompt through the free chain (`picks` / `free_fn` are the test seams) and the verdict names the model that gave it."""
    sha = resolve_sha(sha, repo)          # SYMBOLIC-SHA: the diff, the note and the record all name the commit
    now = now or (lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    sha = resolve_sha(sha, repo)                                 # HEAD-KEY: the record names the commit judged, never 'HEAD'
    title, difficulty = row_facts(row, hub)
    model = HARD_MODEL if (hard or difficulty >= HARD_FROM) else MODEL
    diff = diff_fn(sha) if diff_fn else git_show(sha, repo)
    trap_lines, traps_why = known_traps(title, hub, traps) if (title and diff.strip()) else ([], '')

    def end(verdict, why, seconds=0.0, findings=(), by=None):
        free = by is not None                                    # VERIFY-FREE-FALLBACK: a free model judged it
        by = by or model
        extra = '; '.join(x for x in (why, traps_why) if x)       # VERIFY-RECALL: a skipped door is said, not hidden
        text = note_text(by, verdict, seconds, list(findings), extra, sha=sha)
        rec = record_line(now(), sha, row, by, seconds, verdict, len(findings), fallback=free)
        if verdict == 'FAIL' and (files := finding_files(findings)):
            rec['finding_files'] = files
            rec['n_localized'] = sum(1 for f in findings if finding_file(f))
            counts = {}
            for f in findings:
                one = finding_file(f)
                if one:
                    counts[one] = counts.get(one, 0) + 1
            rec['finding_file_counts'] = counts
        elif verdict == 'FAIL':
            rec['n_localized'] = 0
        append_record(rec, records)
        if row:
            post_note(row, text, hub)
            if verdict == 'FAIL' and findings:
                # VERIFY-AFTER-LAND: the lander lands within about a minute, so re-read the row now - a FAIL on a row
                # that already landed this sha becomes one fix row (the verdict note above still stands as before)
                file_fix(row, sha, list(findings), row_task(row, hub), hub, model=by, log=log)
        return text, rec
    if not diff.strip():
        return end('SKIPPED', 'no diff for %s' % sha[:8])
    hits = secret_hits(diff)
    if hits:
        return end('SKIPPED', 'the diff carries key-like text (%s): not sent' % ', '.join(hits[:3]))
    cmd = codex if codex is not None else find_codex()
    if not cmd:
        # FALLBACK-DEAD-1201: a missing Codex cli is no verdict either - 12-01 this laptop found none and every landing went
        # SKIPPED, unreviewed, with the free chain never asked. The same prompt goes through the free chain; failing that, ERROR.
        return fallback(sha, title, diff, 0.0, end, picks, free_fn, log, probe_fn=probe_fn, known=trap_lines)
    out_dir = tempfile.mkdtemp(prefix='codex_verify_')
    out = os.path.join(out_dir, 'verdict.txt')
    argv = cmd + ['exec', '-m', model, '-c', 'model_reasoning_effort=high', '-s', 'read-only', '--ephemeral',
                  '--skip-git-repo-check', '-o', out, '-']
    t0 = time.time()
    try:
        # CODEX-TEMP (site 12-02): the Codex CLI leaves two empty folders in its TEMP each run: 2,124 .tmpXXXXXX stood in %TEMP% by
        # 12-02 (1,428 made within 20 s of a run here). It gets this run's own folder, which goes below.
        p = run(argv, input=build_prompt(sha, diff, title, trap_lines), capture_output=True, text=True, encoding='utf-8', errors='replace',
                timeout=timeout, env=dict(os.environ, TEMP=out_dir, TMP=out_dir, TMPDIR=out_dir), **NOWIN)
        seconds = time.time() - t0
        text = open(out, encoding='utf-8', errors='replace').read() if os.path.isfile(out) else (p.stdout or '')
        if p.returncode != 0 and not text.strip():
            if limit_hit('%s %s' % (p.stderr, p.stdout)):
                return fallback(sha, title, diff, seconds, end, picks, free_fn, log, probe_fn=probe_fn, known=trap_lines)
            return end('ERROR', 'codex exit %s: %s' % (p.returncode, (p.stderr or '').strip()[-120:]), seconds)
    except subprocess.TimeoutExpired:
        return end('TIMEOUT', 'over %d s' % timeout, time.time() - t0)
    finally:
        try:
            purge(out_dir)
        except Exception as e:                        # noqa: BLE001 - a cleanup fault is not a verdict fault: the
            try:                                      # finally must never take the verdict down with it, but the
                log('CODEX-VERIFY cleanup fault on %s: %s' % (out_dir, e))   # fault is never silent either
            except Exception:
                pass
    verdict, findings = parse(text)
    log('CODEX-VERIFY %s %s %s: %d finding(s) in %d s' % (sha[:8], model, verdict, len(findings), round(seconds)))
    return end(verdict, '', seconds, findings)


def selftest():
    """TEMPDIR-RESTORED (engine 12-03): the plants run in one temp room (ONE-ROOM), and the caller's tempfile.tempdir is put
    back after them - test_codex_verify calls this in-process, and the room stayed every later test's temp dir.
    VERIFY-RECALL: the fleet's live memory is off for their run, restored after it (a plant's explicit live=True is the
    only door to the real vault, and it gets a fake one)."""
    global LIVE_MEMORY
    saved, saved_live = tempfile.tempdir, LIVE_MEMORY
    LIVE_MEMORY = False
    try:
        return _selftest()
    finally:
        tempfile.tempdir, LIVE_MEMORY = saved, saved_live


def _selftest():
    # ONE-ROOM (site 12-02): every temp folder of this run lands in one that goes with it, its git repos too (read-only objects: rmtree left them)
    import atexit, sweep as _sw
    tempfile.tempdir = tempfile.mkdtemp(prefix='cv_selftest_')
    atexit.register(_sw.remove, tempfile.tempdir)
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    d = tempfile.mkdtemp(prefix='cv_self_')
    _ok_file0 = globals()['OK_FILE']                         # TEST-POLLUTION: a fallback plant must not write the real known-good file
    globals()['OK_FILE'] = os.path.join(d, 'records', 'free_ok.json')
    fake = os.path.join(d, 'fake_codex.py')
    with open(fake, 'w', encoding='utf-8') as f:      # a fake codex: reads stdin, writes the -o file: FAIL and 2 findings
        f.write("import sys\na = sys.argv\nsys.stdin.read()\nopen(a[a.index('-o') + 1], 'w').write("
                "'FAIL\\ntools/x.py:12 - crashes - input []\\ntools/y.py:3 - wrong verdict - input 0\\n')\n"
                "open(a[a.index('-o') + 1] + '.args', 'w').write(' '.join(a))\n")
    rec_path = os.path.join(d, 'records', 'codex_verify.jsonl')
    notes = []

    class Hub:
        def call(self, path, payload=None):
            if payload:
                notes.append((path, payload['note']))
                return {'ok': True}
            return {'task': {'id': 't_r', 'title': '[D3] THE ROW: does a thing', 'difficulty': 3}}
    cmd = [sys.executable, fake]
    # CODEX-TEMP: a Codex that leaves a folder in its TEMP leaves nothing in ours. Red before: it stayed, one a run
    fake_tmp, room = os.path.join(d, 'fake_tmp.py'), os.path.join(d, 'room.txt')
    with open(fake_tmp, 'w', encoding='utf-8') as f:
        f.write("import sys, tempfile\na = sys.argv\nsys.stdin.read()\nopen(%r, 'w').write(tempfile.mkdtemp(prefix='.tmp'))\n"
                "open(a[a.index('-o') + 1], 'w').write('PASS\\n')\n" % room)
    _, r_tmp = verify('9' * 40, '', codex=[sys.executable, fake_tmp], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path, log=lambda m: None)
    _made = open(room, encoding='utf-8').read()
    t(r_tmp['verdict'] == 'PASS' and _made and not os.path.exists(_made), 'CODEX-TEMP: what the Codex CLI leaves in its TEMP goes with the run (%s)' % os.path.basename(_made))
    os.remove(rec_path)
    text, rec = verify('a' * 40, 't_r', codex=cmd, diff_fn=lambda s: 'diff --git a/x b/x\n+x = 1\n', hub=Hub(), records=rec_path,
                       now=lambda: '2026-11-24T00:00:00Z', log=lambda m: None)
    lines = [json.loads(ln) for ln in open(rec_path, encoding='utf-8')]
    t(text.startswith('CODEX-VERIFY gpt-6.1-terra FAIL in ') and 'tools/x.py:12' in text and 'tools/y.py:3' in text
      and notes and notes[0][0] == '/api/v2/tasks/t_r/update' and notes[0][1] == text,
      'a fake codex printing FAIL + 2 lines: the note names the model, the verdict, the seconds and both findings')
    t(len(lines) == 1 and lines[0]['verdict'] == 'FAIL' and lines[0]['n_findings'] == 2 and lines[0]['sha'] == 'a' * 40
      and lines[0]['row'] == 't_r' and lines[0]['model'] == 'gpt-6.1-terra' and set(lines[0]) == {'at', 'sha', 'row', 'model',
      'seconds', 'verdict', 'n_findings', 'finding_files', 'n_localized', 'finding_file_counts'} and lines[0]['finding_files'] == ['tools/x.py', 'tools/y.py']
      and lines[0]['n_localized'] == 2 and lines[0]['finding_file_counts'] == {'tools/x.py': 1, 'tools/y.py': 1},
      'one jsonl line carrying the review identity, verdict, finding count and finding files')

    # VERIFY-AFTER-LAND (row t_261127110803bd9baf): the lander lands within a minute, so a FAIL on a row that has already
    # landed its sha must become one fix row, assigned to the author - and nothing on a PASS, an open row or a second FAIL.
    class Board:
        """a fake board: one landed (or open) row with its events; records creates, claims and notes"""

        def __init__(self, status='done', landed='', assignee='atlas', refuse_parent=False):
            self.task = {'id': 't_land', 'title': '[D3] LANDED ROW: one thing', 'difficulty': 2, 'fleet': 'engine',
                         'lane': 'engine', 'assignee': assignee, 'status': status,
                         'events': ([{'at': '2026-11-27T00:00:00Z', 'by': 'engine', 'kind': 'status',
                                      'data': {'note': 'LANDED polaris/t_land %s as %s' % (landed, 'f' * 12)}}]
                                    if landed else [])}
            self.refuse_parent = refuse_parent
            self.created, self.claims, self.notes = [], [], []

        def call(self, path, payload=None, **kw):
            if payload is None:
                return {'task': json.loads(json.dumps(self.task))}
            if path == '/api/v2/tasks':
                if self.refuse_parent and payload.get('parent'):
                    raise ValueError('HTTP 409 the parent is not open')
                self.created.append(payload)
                return {'ok': True, 'task': {'id': 't_fix'}}
            if path.endswith('/claim'):
                self.claims.append(payload)
                return {'ok': True}
            if path.endswith('/update'):
                self.notes.append((path, payload))
                if payload.get('note'):
                    self.task['events'].append({'by': 'engine', 'kind': 'note', 'data': {'note': payload['note']}})
                return {'ok': True}
            if path == '/api/artifacts':
                return {'ok': True, 'rel': 'engine/current/brief/verify-fix-t-land-x.md'}
            return {'ok': True}

    fake_pass = os.path.join(d, 'fake_pass.py')
    with open(fake_pass, 'w', encoding='utf-8') as f:
        f.write("import sys\na = sys.argv\nsys.stdin.read()\nopen(a[a.index('-o') + 1], 'w').write('PASS\\n')\n")
    b1 = Board(landed='e' * 40)
    verify('e' * 40, 't_land', codex=cmd, diff_fn=lambda s: '+x\n', hub=b1, records=os.path.join(d, 'rec_fix.jsonl'),
           log=lambda m: None)
    t(len(b1.created) == 1 and b1.created[0]['parent'] == 't_land' and b1.created[0]['lane'] == 'engine'
      and b1.created[0]['title'] == 'VERIFY-FIX [D3] LANDED ROW: one thing' and b1.created[0]['brief_rel'].endswith('.md')
      and b1.claims and b1.claims[0]['by'] == 'atlas'
      and any(p.endswith('/t_land/update') and 'VERIFY-FIX filed t_fix' in q.get('note', '') for p, q in b1.notes),
      'VERIFY-AFTER-LAND: a FAIL on a landed row files ONE fix row (same lane, parent, VERIFY-FIX title, findings brief) '
      'and marks the landed row')
    verify('e' * 40, 't_land', codex=cmd, diff_fn=lambda s: '+x\n', hub=b1, records=os.path.join(d, 'rec_fix.jsonl'),
           log=lambda m: None)
    t(len(b1.created) == 1, 'VERIFY-AFTER-LAND: a second FAIL on the same landed sha files nothing (the marker holds)')
    b2 = Board(landed='f' * 40)
    verify('f' * 40, 't_land', codex=[sys.executable, fake_pass], diff_fn=lambda s: '+x\n', hub=b2,
           records=os.path.join(d, 'rec_fix.jsonl'), log=lambda m: None)
    t(b2.created == [], 'VERIFY-AFTER-LAND: a PASS on a landed row files no row')
    b3 = Board(status='running')
    verify('1' * 40, 't_land', codex=cmd, diff_fn=lambda s: '+x\n', hub=b3, records=os.path.join(d, 'rec_fix.jsonl'),
           log=lambda m: None)
    t(b3.created == [], 'VERIFY-AFTER-LAND: a FAIL on a row that has not landed files no row (the old behaviour)')
    b4 = Board(landed='2' * 40, refuse_parent=True)
    verify('2' * 40, 't_land', codex=cmd, diff_fn=lambda s: '+x\n', hub=b4, records=os.path.join(d, 'rec_fix.jsonl'),
           log=lambda m: None)
    t(len(b4.created) == 1 and 'parent' not in b4.created[0],
      'VERIFY-AFTER-LAND: a hub that refuses a child of a closed row still gets the fix row, without the parent')
    b5 = Board(landed='3' * 40)
    verify('4' * 40, 't_land', codex=cmd, diff_fn=lambda s: '+x\n', hub=b5, records=os.path.join(d, 'rec_fix.jsonl'),
           log=lambda m: None)
    t(b5.created == [], 'VERIFY-AFTER-LAND: a row whose LANDED event names a different sha files no row for a '
                        'superseded READY')

    class Hard(Hub):
        def call(self, path, payload=None):
            return {'task': {'id': 't_r', 'title': 't', 'difficulty': 5}} if not payload else Hub.call(self, path, payload)
    _, r2 = verify('b' * 40, 't_r', codex=cmd, diff_fn=lambda s: '+x\n', hub=Hard(), records=rec_path, log=lambda m: None)
    _, r3 = verify('c' * 40, '', hard=True, codex=cmd, diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path, log=lambda m: None)
    t(r2['model'] == 'gpt-6.2-sol' and r3['model'] == 'gpt-6.2-sol' and rec['model'] == 'gpt-6.1-terra',
      'a row of difficulty 4+ or --hard takes gpt-6.2-sol, a routine one gpt-6.1-terra; never astra')
    seen = []

    def spy(argv, **kw):
        seen.append((argv, kw.get('input')))
        return subprocess.CompletedProcess(argv, 0, '', '')
    open(os.path.join(d, 'verdict.txt'), 'w').close()
    verify('d' * 40, '', codex=['codex'], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path, run=spy, log=lambda m: None)
    a = seen[0][0]
    t(a[:2] == ['codex', 'exec'] and a[a.index('-m') + 1] == 'gpt-6.1-terra' and 'model_reasoning_effort=high' in a
      and a[a.index('-s') + 1] == 'read-only' and '--ephemeral' in a and '--skip-git-repo-check' in a and a[-1] == '-'
      and 'astra' not in ' '.join(a), "the argv is the measured one: exec -m <model> -c effort=high -s read-only --ephemeral "
      "--skip-git-repo-check -o <out> -, the prompt on stdin")
    p = build_prompt('e' * 40, 'DIFF-BODY\n', '[D3] ROW')
    t('independent code verifier' in p and 'line 1 is exactly PASS or FAIL' in p and 'DIFF-BODY' in p and '[D3] ROW' in p
      and p.index('DIFF-BODY') > p.index('line 1 is exactly'), "the prompt: engine's instructions, the row's title, then the diff")
    # VERIFY-RECALL (row t_2612040019425a8523): before the reviewer is called, the row's title asks the fleet's vault
    # (tools/vault.py recall, as the reviewer, 3 hits) and its settled ledger; the answers go into the prompt under
    # KNOWN TRAPS, and a door that raises or runs late is skipped with one line in the note.
    fake_vault = os.path.join(d, 'fake_vault.py')
    with open(fake_vault, 'w', encoding='utf-8') as f:
        f.write("import json, sys\n"
                "a = sys.argv\n"
                "assert a[a.index('--as') + 1] == 'mira', a\n"
                "assert '--via' not in a, a\n"
                "assert a[a.index('--k') + 1] == '3', a\n"
                "assert a[1] == 'recall' and 'SWEEP' in a[2], a\n"
                "print(json.dumps([{'path': 'systems/sweep-fee.md', 'score': 4.2,\n"
                "                   'lines': ['the maker fee is 2.13 bp; the sim charges a flat 5']},\n"
                "                  {'path': 'lessons/lander.md', 'score': 3.1, 'lines': ['a retry needs no lock']}]))\n")

    class Ledger(Hub):
        def call(self, path, payload=None):
            if path.startswith('/api/v2/ledger/search'):
                assert 'q=' in path and 'SWEEP' in path, path
                return {'rows': [{'idea': 'retry the load on a timeout', 'verdict': 'refuted',
                                  'why': 'exit 124 is LAND-FIT s cut'}]}
            return Hub.call(self, path, payload)

    lines, why = known_traps('[D3] SWEEP STUDY: the fee', Ledger(), vault_py=fake_vault, live=True, budget_s=30)
    t(why == '' and any('systems/sweep-fee.md' in x and '2.13 bp' in x for x in lines)
      and any(x.startswith('ledger refuted') and 'LAND-FIT' in x for x in lines) and len(lines) <= 2 * TRAPS_HITS,
      'VERIFY-RECALL: the row title asks the vault (as mira, 3 hits, no --via: the recall log counts the reviewer) and '
      'the settled ledger; both answers land in one list of at most 2x3 lines')
    prompt = build_prompt('a' * 40, 'DIFF-BODY\n', '[D3] SWEEP STUDY: the fee', lines)
    t(TRAPS_MARK in prompt and prompt.index('2.13 bp') < prompt.index('DIFF-BODY')
      and prompt.index('line 1 is exactly PASS or FAIL') < prompt.index(TRAPS_MARK),
      'KNOWN TRAPS sits after the instructions, before the diff, and names the memory it came from')
    bad_vault = os.path.join(d, 'bad_vault.py')
    with open(bad_vault, 'w', encoding='utf-8') as f:
        f.write("import sys\nprint('recall: the vault is not there - no answer is better than a guess')\nsys.exit(4)\n")
    class Quiet(Hub):
        def call(self, path, payload=None):
            return {'rows': []} if path.startswith('/api/v2/ledger/search') else Hub.call(self, path, payload)
    # PLANT-BUDGET (antares 12-04, the lander's FIX on row t_2612040837535fdf6b): the plants that run a REAL vault child
    # - the fake hits above, this refusing one, and the long note below - pin what the door SAYS, not the budget cut (the
    # plant after this one pins the cut on the traps seam). A real Python start on a loaded laptop can pass the default
    # 1.5 s, and a cut child answers 'TimeoutExpired' instead of the vault's own words: measured here, a vault taking 3 s
    # fails these plants at the default budget and passes at 30 s. That was the `assert 1 == 0` the lander saw in
    # tools/test_tempdir_restored.py (test-only, so the plant's FAIL line never reached the FIX). A test budget a real
    # child start fits in keeps each plant about the door it names; the reviewer's own lookups keep the 1.5 s cap.
    lines, why = known_traps('t', Quiet(), vault_py=bad_vault, live=True, budget_s=30)
    t(lines == [] and why.startswith('memory skipped (') and 'no answer is better than a guess' in why,
      'VERIFY-RECALL: a vault that refuses is skipped by name, never raised at the verdict')
    lines, why = known_traps('t', None, traps=lambda title: (time.sleep(3), ['too late'])[1], budget_s=0.2)
    t(lines == [] and 'over 0.2 s' in why, 'VERIFY-RECALL: a lookup past its budget is cut, named, and never waited on')
    # VERIFY-TRAPS-CONCURRENT (row t_261204124839ae0a34): the three findings codex-verify made on the VERIFY-RECALL
    # landing at 12:38Z - two slow doors cost two caps, a timed-out worker held the process, and a hard 240 cut could drop
    # the sentence that decides a trap.
    _sv, _sl = vault_traps, ledger_traps

    # SELF-CALIBRATING (engine's FIX 12-04 16:5xZ and 12-07 17:0xZ, row t_261204124839ae0a34): the claim is "the two doors run
    # AT ONCE, not door after door", so the plant reads the SAME box's one-door cost first and compares against it. An absolute
    # bound cannot carry that claim on a shared laptop: engine measured 1.14 s for a 0.35 s pair (a 3.3x stretch) and `< 0.62`
    # went red on a box where the two doors HAD run at once. A ratio stretches with the box, so it holds.
    _DOOR = 0.5

    def _slow_v(*_a, **_k):
        time.sleep(_DOOR)
        return ['memory planted: the fee is 2.13 bp']

    def _slow_l(*_a, **_k):
        time.sleep(_DOOR)
        return ['ledger refuted: the sim charges a flat 5 bp']

    globals()['vault_traps'], globals()['ledger_traps'] = _slow_v, (lambda *_a, **_k: [])
    try:
        _t0 = time.time()
        _one, _why_one = known_traps('[D3] SWEEP', None, budget_s=20, live=True)
        _single = time.time() - _t0
    finally:
        globals()['vault_traps'], globals()['ledger_traps'] = _sv, _sl
    globals()['vault_traps'], globals()['ledger_traps'] = _slow_v, _slow_l
    try:
        _t0 = time.time()
        lines, why = known_traps('[D3] SWEEP', None, budget_s=20, live=True)
        _el = time.time() - _t0
    finally:
        globals()['vault_traps'], globals()['ledger_traps'] = _sv, _sl
    t(why == '' and len(_one) == 1 and len(lines) == 2 and _el < 1.6 * _single
      and lines[0].startswith('memory') and lines[1].startswith('ledger'),
      'VERIFY-TRAPS-CONCURRENT: the two doors run AT ONCE under one deadline - both doors cost %.2f s here, under 1.6x the '
      '%.2f s this box spends on ONE, where a door-after-door walk would cost twice it' % (_el, _single))
    hung = os.path.join(d, 'hung_child.py')
    with open(hung, 'w', encoding='utf-8') as f:
        f.write("import sys, time\nsys.path.insert(0, %r)\nimport codex_verify as CV\n"
                "CV.vault_traps = lambda *a, **k: (time.sleep(30), ['too late'])[1]\n"
                "CV.ledger_traps = lambda *a, **k: ['ledger planted: a retry needs no lock']\n"
                "lines, why = CV.known_traps('t', None, budget_s=0.3, live=True)\n"
                "print(lines, why)\n" % HERE)
    _t0 = time.time()
    try:
        _rc = subprocess.run([sys.executable, '-X', 'utf8', '-B', hung], capture_output=True, text=True, timeout=20,   # 20 s: the door's own 30 s still catches a held process, a slow box does not
                             **NOWIN)
        _out, _code, _el = _rc.stdout, _rc.returncode, time.time() - _t0
    except subprocess.TimeoutExpired as _e:
        _out, _code, _el = str(_e.stdout or ''), -1, time.time() - _t0
    # the truth here is 'the child came back at all': the door sleeps 30 s and the run is killed at 20 s, so a process
    # joined to it exits with rc -1 and no note. The old extra `_el < 5.0` was WALL CLOCK on a shared laptop: engine's run
    # 12-07 17:0xZ on a loaded box took 6.3 s for the same green behaviour and the plant went red for it (FIX on
    # t_261204124839ae0a34), while it is 2-3 s here.
    t(_code == 0 and 'ledger planted' in _out and 'memory skipped (over 0.3 s)' in _out,
      'VERIFY-TRAPS-CONCURRENT: a door that never returns does not hold the process - the note prints and the child '
      'exits at %.1f s, well inside the 20 s kill that a ThreadPoolExecutor worker joined at interpreter exit would hit' % _el)
    _big = ('a' * 20000) + ' VERDICT: refuted.'
    t(_cut(_big) == _big,
      'VERIFY-TRAPS-CONCURRENT: a 20020-character hit arrives WHOLE and unmarked - no cap, no fold, no gap (codex-verify '
      '12:38Z through 14:2xZ)')
    _deep = ('m' * 6500) + ' VERDICT: refuted. ' + ('n' * 2480)
    t('VERDICT: refuted' in build_prompt('deadbee', 'diff\n', 'ROW', ['memory x.md: ' + _deep]),
      'VERIFY-TRAPS-CONCURRENT: a verdict at character 6500 of a 9000-character hit reaches the prompt - the middle of a hit '
      'is never cut (codex-verify 14:2xZ)')
    _nl = 'a\nVERDICT: refuted.'
    t(_cut(_nl) == _nl,
      'VERIFY-TRAPS-CONCURRENT: a hit keeps its own newlines - the reader gets the note as the fleet wrote it, never '
      'folded onto one line')
    # and a memory line reaches the prompt whole, path and hit together: there is no per-hit budget left for a long path
    # to spend (cf706822's 13:40Z finding, then the 14:0xZ reading of the same line).
    _line = 'memory %s.md: %s' % ('d' * 190, ('p' * 330) + ' VERDICT: refuted - exit 124 is LAND-FIT s cut. ' + ('q' * 250))
    _pp = build_prompt('deadbee', 'diff --git a/x b/x\n+1\n', 'ROW', [_line])
    t('VERDICT: refuted' in _pp and len(_cut_hit(_line)) == len(_line),
      'VERIFY-TRAPS-CONCURRENT: a 190-character memory path plus a 620-character trap whose verdict sits at its end reaches the reviewer whole - the '
      'prompt cuts the hit alone, never the path plus the hit')
    # and no punctuation decides anything any more: an earlier cut read a comma and an abbreviation's period as the end of
    # the line and lost the verdict that followed them.
    _huge = ['memory systems/x.md: ' + ('z' * 100000)] * 6
    _hp = build_prompt('deadbee', 'diff --git a/x b/x\n+1\n', 'ROW', _huge)
    t(len(_hp) < TRAPS_BLOCK + 5000 and '6 known trap(s) left out of this prompt whole' in _hp
      and ('z' * 1000) not in _hp,
      'VERIFY-TRAPS-CONCURRENT: six 100k hits make a BOUNDED prompt and not one character of them is shown - a hit is whole or absent, '
      'counted with its size (codex-verify 14:1xZ, 14:2xZ, 15:3xZ)')


    _short = 'the maker fee is 2.13 bp - under the cap, kept whole'
    t(_cut(_short) == _short, 'VERIFY-TRAPS-CONCURRENT: a short trap is kept whole, with nothing added')
    _big2 = ('B' * 45996) + ' VERDICT: refuted.'
    _fill = ['memory f%d.md: ' % i + ('f' * 4980) for i in range(9)]
    _small = ['memory s%d.md: ' % i + ('m' * 260) for i in range(8)]
    _lines2 = _trap_lines(['memory a.md: ' + _big2] + _fill + _small)
    _blk2 = '\n'.join(_lines2)
    _shown2 = [l for l in _lines2 if 'left out of this prompt' not in l]
    t(len(_blk2) <= TRAPS_BLOCK and len(_lines2[-1]) <= TRAPS_NOTICE_RESERVE
      and 'known trap(s) left out of this prompt whole' in _lines2[-1]
      and all(len(l) <= 1 + TRAPS_HIT_MAX for l in _shown2)
      and not any(('B' * 100) in l for l in _shown2),
      'VERIFY-TRAPS-CONCURRENT: a full block plus a big hit and eight omitted small ones keeps the block, notice included, inside '
      'TRAPS_BLOCK, and every line shown is one hit whole (codex-verify 14:8xZ, 15:3xZ)')


    _shape = ('x' * 5000) + ' DECIDING: the fee is below the floor. ' + ('y' * 50000)
    _shp = '\n'.join(_trap_lines(['memory shape.md: ' + _shape, 'memory ok.md: the fee is 2.13 bp']))
    t(('y' * 200) not in _shp and ('x' * 200) not in _shp and 'the fee is 2.13 bp' in _shp
      and 'memory shape.md (%d characters)' % (len(_shape) + len('memory shape.md: ')) in _shp
      and 'tools/vault.py recall' in _shp,
      'VERIFY-TRAPS-CONCURRENT: a hit too big for the prompt is counted by its PATH and its size and NOT shown in part - the '
      'reviewer can name it and read it whole, and no head, ending or chosen sentence invites a judgement of half a trap '
      '(codex-verify 15:2xZ, 15:3xZ, 15:4xZ)')
    _shown = _trap_lines(['memory big.md: ' + ('z' * 40000), ('q' * 2000) + ': ' + ('y' * 20000)])
    t(len(_shown) == 2 and 'the 2nd of 2' in _shown[-1] and '22002 characters' in _shown[-1],
      'VERIFY-TRAPS-CONCURRENT: a hit left out while a BIGGER one is shown is named by its place among ALL hits, the same '
      'order tools/vault.py recall lists - not by a place among the left-out ones, which would point a reviewer at the '
      'wrong trap (codex-verify 15:9xZ)')
    _mid = _trap_lines([('p' * 2000) + ': ' + ('a' * 47000), 'memory b.md: the fee is 2.13 bp',
                        ('r' * 2000) + ': ' + ('c' * 47001)])
    _mn = _mid[-1]
    t(len(_mid) == 2 and '2 known trap(s)' in _mn and 'the 1st of 3' in _mn and 'the 2nd of 3' in _mn
      and 'the 3rd of 3' not in _mn and 'the fee is 2.13 bp' in _mid[0],
      'VERIFY-TRAPS-CONCURRENT: a shown hit between two left out keeps its own place - the two left out are the 1st and the '
      '2nd of 3, never the 3rd, so a summary cannot claim a place the prompt already carries whole (codex-verify 15:13xZ)')
    _long = [('%s%02d' % ('p' * 1998, i)) + ': ' + ('z' * 50000) for i in range(16)]
    _ln = '\n'.join(_trap_lines(_long))
    _nt = _ln.split('\n')[-1]
    t(len(_ln) <= TRAPS_BLOCK and len(_nt) <= TRAPS_NOTICE_RESERVE and 'the 1st of 16' in _nt and '52002 characters' in _nt
      and 'ppp' not in _nt,
      'VERIFY-TRAPS-CONCURRENT: sixteen hits with 2000-character paths - the notice stays inside its reserve, gives each one '
      'by its place and its size, and never shortens a path to fit (codex-verify 15:6xZ, 15:7xZ, 15:8xZ)')
    _one = '\n'.join(_trap_lines([('q' * 2000) + ': ' + ('z' * 50000)]))
    t('the 1st of 1' in _one and '52002 characters' in _one and 'qqq' not in _one
      and len(_one.split('\n')[-1]) <= TRAPS_NOTICE_RESERVE,
      'VERIFY-TRAPS-CONCURRENT: one hit with a 2000-character path - it keeps an identifier a reviewer can act on (its place '
      'and its size) and its path is not cut in half, since a cut path may hide the middle that tells two traps apart '
      '(codex-verify 15:7xZ, 15:8xZ)')
    _mid = [('h' * 100) + ('A' * 150) + ('t' * 100) + ': memory .md: ' + ('z' * 50000),
            ('h' * 100) + ('B' * 150) + ('t' * 100) + ': memory .md: ' + ('y' * 50000)]
    _mn = '\n'.join(_trap_lines(_mid)).split('\n')[-1]
    t(('A' * 150) in _mn and ('B' * 150) in _mn and '...' not in _mn and len(_mn) <= TRAPS_NOTICE_RESERVE,
      'VERIFY-TRAPS-CONCURRENT: two paths alike in head and tail and different in the middle - both appear WHOLE, so the '
      'reviewer can tell them apart (codex-verify 15:7xZ)')
    _twice = 'memory same.md: ' + ('z' * 52000)
    _tt = '\n'.join(_trap_lines([_twice, _twice])).split('\n')[-1]
    t('the 1st of 2' in _tt and 'the 2nd of 2' in _tt and len(_tt) <= TRAPS_NOTICE_RESERVE,
      'VERIFY-TRAPS-CONCURRENT: two hits alike to the character - the notice keeps two places, since a path that names both of them '
      'names neither (codex-verify 12-04, the path tier of round 30; the identical-hit plant above only reached the place tier)')
    _twin = 'memory twin.md: ' + ('v' * 30000)
    _twl = _trap_lines([_twin, _twin])
    _twj = '\n'.join(_twl)
    t((' - ' + _twin) in _twj and 'the 2nd of 2' in _twl[-1] and len(_twl[-1]) <= TRAPS_NOTICE_RESERVE,
      'VERIFY-TRAPS-CONCURRENT: one of two identical hits is shown whole and the other is left out - the left-out twin keeps its own '
      'place, since a path the block already carries whole cannot also name the trap that is missing (codex round 31 on 629059af)')
    _many = [('memory m%03d.md: ' % i) + ('q' * (46001 + i)) for i in range(200)]
    _m2 = '\n'.join(_trap_lines(_many))
    _n2 = _m2.split('\n')[-1]
    t(len(_m2) <= TRAPS_BLOCK and len(_n2) <= TRAPS_NOTICE_RESERVE and '200 known trap(s)' in _n2
      and '46000-46999 characters x 200' in _n2,
      'VERIFY-TRAPS-CONCURRENT: two hundred hits of two hundred different sizes - the notice stays inside its reserve and '
      'states a size for every one of them as a range with its count, never a bare count (codex-verify 15:8xZ)')
    _over = ('B' * 48000) + ' VERDICT: refuted.'
    _mixed = _trap_lines(['memory a.md: ' + _over, 'memory b.md: ' + ('S' * 100)])
    _mblk = '\n'.join(_mixed)
    t(_mblk.count('S' * 100) == 1 and ('%d' % (len(_over) + len('memory a.md: '))) in _mblk
      and ('%d' % (100 + len('memory b.md: '))) not in _mblk and ('B' * 100) not in _mblk,
      'VERIFY-TRAPS-CONCURRENT: an oversized hit followed by a short one - the short one is shown whole and the notice names the hit that '
      'was really left out, by its own size (codex-verify 14:6xZ)')
    _lp = 'banks/free/engine_helper/2026-12-04-abcdef12.md'
    _dec = ' VERDICT: refuted - exit 124 is LAND-FIT, so the ladder stop is the cause'
    _fill = ('The fee is 2.13 bp and the row said 19 more; the spread gate was off. ' * 8)[:400 - len(_dec)]
    _longpath = 'memory %s: %s%s' % (_lp, _fill, _dec)
    _lp_prompt = build_prompt('e' * 40, 'D\n', 'ROW', [_longpath])
    t(len(_longpath) == 456 and _longpath in _lp_prompt and _dec.strip() in _lp_prompt,
      'VERIFY-TRAPS-CONCURRENT: a hit on a 47-character memory-bank path is 456 characters and the reviewer prompt carries it '
      'WHOLE with the sentence that decides it - the prompt re-cut at 450 characters that lost that sentence at 8e61809b is gone, '
      'and any re-cut of the hit would drop it again (review free-current-review-verify-traps-concurrent-the-8e61809b, Medium 1)')
    _hang = lambda *a, **k: (time.sleep(3), ['never'])[1]
    _hg, _hw = _under(_hang, 0.05)
    _v0, _l0 = vault_traps, ledger_traps
    globals()['vault_traps'] = _hang
    globals()['ledger_traps'] = _hang
    try:
        _hl, _hs = known_traps('SOME ROW', live=True, budget_s=0.1)
    finally:
        globals()['vault_traps'] = _v0
        globals()['ledger_traps'] = _l0
    t(_hg is None and _hw == 'over 0.05 s' and _hl == [] and 'memory skipped (over 0.1 s)' in _hs
      and 'ledger skipped (over 0.1 s)' in _hs,
      'VERIFY-TRAPS-CONCURRENT: a door still out at the shared deadline is named "over 0.1 s" and hands the block no line - an '
      'empty reason would read as a memory that answered nothing (review free-current-review-verify-traps-concurrent-the-'
      '8e61809b, mutant 4)')


    long_vault = os.path.join(d, 'long_vault.py')
    with open(long_vault, 'w', encoding='utf-8') as f:
        f.write("import json, sys\n"
                "print(json.dumps([{'path': 'systems/sweep-fee.md', 'lines': [%r]}]))\n" % _big)
    _vl = vault_traps('SWEEP', vault_py=long_vault, timeout=30)
    t(_vl and 'VERDICT: refuted' in _vl[0],
      'VERIFY-TRAPS-CONCURRENT: the vault reader keeps a 6000-character note whole - no cap stands between it and the '
      'reviewer')
    t('VERDICT: refuted' in build_prompt('a' * 40, 'D\n', 'ROW', _vl),
      'VERIFY-TRAPS-CONCURRENT: the reviewer prompt carries that sentence too')
    cap = os.path.join(d, 'prompt_seen.txt')
    fake_trap = os.path.join(d, 'fake_trap.py')
    with open(fake_trap, 'w', encoding='utf-8') as f:
        f.write("import sys\na = sys.argv\nopen(%r, 'w', encoding='utf-8').write(sys.stdin.read())\n"
                "open(a[a.index('-o') + 1], 'w').write('PASS\\n')\n" % cap)
    got, rr = verify('4' * 40, 't_r', codex=[sys.executable, fake_trap], diff_fn=lambda s: '+x\n', hub=Hub(),
                     records=rec_path, log=lambda m: None, traps=lambda title: ['memory systems/x.md: a planted trap'])
    body = open(cap, encoding='utf-8').read()
    t(rr['verdict'] == 'PASS' and TRAPS_MARK in body and 'a planted trap' in body
      and 'The row this change serves' in body,
      'a plant row whose title matches a planted memory shows it under KNOWN TRAPS in the reviewer prompt')
    txt, rr = verify('5' * 40, 't_r', codex=cmd, diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                     log=lambda m: None, traps=lambda title: (_ for _ in ()).throw(RuntimeError('the vault is down')))
    t(rr['verdict'] == 'FAIL' and 'memory skipped (RuntimeError: the vault is down)' in txt,
      'VERIFY-RECALL health gate: a recall that raises still verifies, and the note says the memory was skipped')
    seen.clear()
    txt, rr = verify('f' * 40, '', codex=['codex'], diff_fn=lambda s: '+KEY = "sk-' + 'a1B2c3D4' * 4 + '"\n', hub=Hub(),
                     records=rec_path, run=spy, log=lambda m: None)
    t(not seen and rr['verdict'] == 'SKIPPED' and 'not sent' in txt and 'sk-' + 'a1B2c3D4' * 4 not in txt,
      'a diff carrying key-like text is not sent, and the note never repeats it')
    _, r4 = verify('1' * 40, '', codex=[], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path, log=lambda m: None,
                   picks=[('orca', 'K1', 'm-a-free')], free_fn=lambda *a: 'PASS\n')
    t(r4['verdict'] == 'PASS' and r4.get('fallback') is True,
      'no Codex cli: the free chain answers (FALLBACK-DEAD-1201: this laptop found none and every landing went SKIPPED)')
    _, r5 = verify('2' * 40, '', codex=['codex'], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path, log=lambda m: None,
                   run=lambda argv, **kw: (_ for _ in ()).throw(subprocess.TimeoutExpired(argv, 1)))
    t(r5['verdict'] == 'TIMEOUT', 'a Codex run past its time is a recorded TIMEOUT')
    big = build_prompt('3' * 40, 'x' * (DIFF_MAX + 500))
    t('[diff cut at %d of %d characters]' % (DIFF_MAX, DIFF_MAX + 500) in big and len(big) < DIFF_MAX + 1500,
      'a diff over the cap is cut and says so')
    t(parse('PASS\n') == ('PASS', []) and parse('FAIL\na.py:3 - x - y\nno path here\n')[1] == ['a.py:3 - x - y', 'no path here']
      and parse('**FAIL**\n')[0] == 'FAIL' and parse('looks fine')[0] == 'UNCLEAR'
      and parse('FAIL\ncommit abc:1 - no diff supplied\n') == ('FAIL', ['commit abc:1 - no diff supplied']),
      'the verdict is line 1; every later line is a finding (an answer that does not start file:line is not 0 findings)')
    import shutil
    g = tempfile.mkdtemp(prefix='cv_git_')

    def git(*a):
        return subprocess.run(['git', '-C', g] + list(a), capture_output=True, text=True, encoding='utf-8', **NOWIN).stdout
    git('init', '-q', '-b', 'master')
    for k, v in (('user.name', 't'), ('user.email', 't@t')):
        git('config', k, v)
    open(os.path.join(g, 'a.txt'), 'w').write('base\n')
    git('add', '-A')
    git('commit', '-q', '-m', 'base')
    git('checkout', '-q', '-b', 'work')
    open(os.path.join(g, 'work.txt'), 'w').write('THE BRANCH WORK\n')
    git('add', '-A')
    git('commit', '-q', '-m', 'branch work')
    git('checkout', '-q', 'master')
    open(os.path.join(g, 'other.txt'), 'w').write('MASTER MOVED\n')
    git('add', '-A')
    git('commit', '-q', '-m', 'master moves')
    git('checkout', '-q', 'work')
    git('merge', '-q', '--no-edit', 'master')
    shown = git_show(git('rev-parse', 'HEAD').strip(), g, base='master')
    t('THE BRANCH WORK' in shown and 'MASTER MOVED' not in shown and 'a merge commit' in shown,
      "a MERGE commit (what ready_post posts) is verified on its net change against its master-side parent: the branch work, "
      "not master's (11-24: git show of a merge was empty and Codex said no diff was supplied)")
    head = git('rev-parse', 'HEAD').strip()
    landed = git_show(head, g, base=head)                       # base holds both parents, as after a land
    t('THE BRANCH WORK' in landed and 'MASTER MOVED' not in landed,
      'a merge that has already landed is read the same way: the last parent is master')
    # CODEX-OWN-DIFF (row t_261202205422c8eb56): ready_post merges master in with `git merge <sha>`, so a READY's merge
    # subject is "Merge commit '<sha>' into <branch>" - a form the subject rule did not know (measured on cd6037682480,
    # 3 misrouted findings 12-02). Both parents are in base and the review must still see the BRANCH work only.
    # Its own repo: this plant must not move the shared fixture the plants below read.
    own_dir = tempfile.mkdtemp(prefix='cv_own_')

    def ogit(*a):
        return subprocess.run(['git', '-C', own_dir] + list(a), capture_output=True, text=True, encoding='utf-8', **NOWIN).stdout
    ogit('init', '-q', '-b', 'master')
    for k, v in (('user.name', 't'), ('user.email', 't@t')):
        ogit('config', k, v)
    open(os.path.join(own_dir, 'a.txt'), 'w').write('base\n')
    ogit('add', '-A')
    ogit('commit', '-q', '-m', 'base')
    ogit('checkout', '-q', '-b', 'work')
    open(os.path.join(own_dir, 'work.txt'), 'w').write('THE BRANCH WORK\n')
    ogit('add', '-A')
    ogit('commit', '-q', '-m', 'branch work')
    ogit('checkout', '-q', 'master')
    open(os.path.join(own_dir, 'incoming.txt'), 'w').write('MASTER INCOMING\n')
    ogit('add', '-A')
    ogit('commit', '-q', '-m', 'master moves')
    inc = ogit('rev-parse', 'HEAD').strip()
    ogit('checkout', '-q', 'work')
    ogit('merge', '-q', '--no-edit', inc, '-m', "Merge commit '%s' into forge/x" % inc)
    own_sha = ogit('rev-parse', 'HEAD').strip()
    ogit('checkout', '-q', 'master')
    ogit('merge', '-q', '--no-edit', 'work')                    # master now holds BOTH parents, as after a land
    own = git_show(own_sha, own_dir, base='master')
    t('THE BRANCH WORK' in own and 'MASTER INCOMING' not in own,
      "CODEX-OWN-DIFF: a 'Merge commit <sha> into x' whose sha is the last parent in base is read on that parent, so the "
      "review sees the READY's own change and not master's incoming work (cd6037682480)")
    plain = git_show(git('rev-parse', 'work~1').strip(), g, base='master')
    t('THE BRANCH WORK' in plain and 'a merge commit' not in plain, 'a plain commit is still git show')
    open(os.path.join(g, 'doc.md'), 'w').write('THE DOC ENTRY\n')
    git('add', '-A')
    git('commit', '-q', '-m', 'the doc entry')
    tipd = git_show(git('rev-parse', 'HEAD').strip(), g, base='master')
    t('THE BRANCH WORK' in tipd and 'THE DOC ENTRY' in tipd and 'MASTER MOVED' not in tipd and 'fork point' in tipd,
      'BRANCH-DIFF: a plain tip on a branch of several commits (a doc entry after a merge of master) is verified on the '
      "branch's net change, not the tip alone (PLANT-GATE 81aa8805: Codex read 12 doc lines, not +349 of the lander)")
    shutil.rmtree(g, ignore_errors=True)
    # MERGE-SIDE: the lander merges the branch ON master (parents = [master, branch]), the opposite shape from ready_post's.
    # Landing that merge put both parents in base, and reading parents[-1] as master gave master's incoming work instead of
    # the branch's - or an empty diff when master had not moved. The merge subject names the merged-in side; that decides.
    g2 = tempfile.mkdtemp(prefix='cv_git_lander_')

    def git2(*a):
        return subprocess.run(['git', '-C', g2] + list(a), capture_output=True, text=True, encoding='utf-8', **NOWIN).stdout
    git2('init', '-q', '-b', 'master')
    for k, v in (('user.name', 't'), ('user.email', 't@t')):
        git2('config', k, v)
    open(os.path.join(g2, 'a.txt'), 'w').write('base\n')
    git2('add', '-A')
    git2('commit', '-q', '-m', 'base')
    git2('checkout', '-q', '-b', 'work')
    open(os.path.join(g2, 'work.txt'), 'w').write('THE BRANCH WORK\n')
    git2('add', '-A')
    git2('commit', '-q', '-m', 'branch work')
    git2('checkout', '-q', 'master')
    git2('merge', '-q', '--no-ff', '--no-edit', 'work')          # lander merge 1: master had NOT moved
    m1 = git2('rev-parse', 'HEAD').strip()
    shown1 = git_show(m1, g2, base='master')
    t('THE BRANCH WORK' in shown1 and 'a merge commit' in shown1,
      'a LANDER merge (master merges the branch) with master unmoved is the BRANCH work, never an empty diff')
    open(os.path.join(g2, 'other.txt'), 'w').write('MASTER MOVED\n')
    git2('add', '-A')
    git2('commit', '-q', '-m', 'master moves')
    git2('checkout', '-q', 'work')
    open(os.path.join(g2, 'work2.txt'), 'w').write('THE SECOND BRANCH WORK\n')
    git2('add', '-A')
    git2('commit', '-q', '-m', 'branch work 2')
    git2('checkout', '-q', 'master')
    git2('merge', '-q', '--no-ff', '--no-edit', 'work')          # lander merge 2: master HAD moved
    m2 = git2('rev-parse', 'HEAD').strip()
    shown2 = git_show(m2, g2, base='master')
    t('THE SECOND BRANCH WORK' in shown2 and 'MASTER MOVED' not in shown2,
      "a LANDER merge whose master moved is read as the BRANCH work, not master's incoming work")
    git2('checkout', '-q', 'work')
    open(os.path.join(g2, 'work3.txt'), 'w').write('THE THIRD BRANCH WORK\n')
    git2('add', '-A')
    git2('commit', '-q', '-m', 'branch work 3')
    git2('checkout', '-q', 'master')
    open(os.path.join(g2, 'other3.txt'), 'w').write('MASTER MOVED THIRD\n')
    git2('add', '-A')
    git2('commit', '-q', '-m', 'master moves third')
    git2('checkout', '-q', 'work')
    git2('merge', '-q', '--no-edit', '-m', 'hand written message', 'master')   # a subject that names no side
    m3 = git2('rev-parse', 'HEAD').strip()
    hand = git_show(m3, g2, base=m3)                            # both parents in base, as after a land
    t('BOTH parents' in hand and 'THE THIRD BRANCH WORK' in hand and 'MASTER MOVED THIRD' in hand,
      'a merge whose subject names neither side is not guessed at: both boundaries are shown, labelled')
    shutil.rmtree(g2, ignore_errors=True)
    t(find_codex(os.path.join(d, 'nothing', '*.exe'), env={}, appx=lambda: '') is None
      and find_codex(env={'B4L_CODEX_EXE': 'C:/x/codex.exe'}) == ['C:/x/codex.exe'], 'find_codex: none found is None; an env path wins')
    for v in ('26.1117.4957.0', '26.1200.1.0', '26.999.9.9'):
        os.makedirs(os.path.join(d, 'WA', 'OpenAI.Codex_%s_x64__abc' % v, 'app', 'resources'))
        open(os.path.join(d, 'WA', 'OpenAI.Codex_%s_x64__abc' % v, 'app', 'resources', 'codex.exe'), 'w').close()
    t('26.1200.1.0' in find_codex(os.path.join(d, 'WA', 'OpenAI.Codex_*', 'app', 'resources', 'codex.exe'), env={})[0],
      'find_codex takes the newest app folder by version (26.1200 over 26.1117 and 26.999), never a hard-coded one')
    t(find_codex(os.path.join(d, 'nothing', '*.exe'), env={}, appx=lambda: 'C:/pkg/app/resources/codex.exe') == ['C:/pkg/app/resources/codex.exe']
      and appx_codex(run=lambda *a, **k: (_ for _ in ()).throw(OSError('no powershell'))) == '',
      'a WindowsApps folder that cannot be listed: the package install location finds the cli (11-24: glob found none)')
    # FALLBACK-DEAD-1201 (row t_261201170628d78b8a): the free chain carries every landing while Codex is out of credits; on
    # 12-01 it died with its causes thrown away (0 picks on a missing score record, "HTTPError" with no code, a 160-char cut).
    cen = {'models': [{'provider': 'orca', 'model': 'm-a-free', 'class': 'free', 'keys': ['K1'], 'stealthmark': 10},
                      {'provider': 'orca', 'model': 'm-b-free', 'class': 'free', 'keys': ['K1'], 'stealthmark': 90},
                      {'provider': 'orca', 'model': 'm-c-free', 'class': 'free', 'keys': ['K1'], 'stealthmark': 50}]}
    pk = free_picks(census=cen, rates={}, limit=3)
    pk_measured = free_picks(census=cen, rates={('orca', 'm-c-free'): (4, 4)}, limit=3)
    t(len(pk) == 3 and [x[2] for x in pk] == ['m-b-free', 'm-c-free', 'm-a-free'] and pk_measured[0][2] == 'm-c-free',
      'FALLBACK-DEAD-1201: an empty score record no longer empties the chain (the census models follow the measured ones, '
      'StealthMark first)')
    fake_limit = os.path.join(d, 'fake_limit.py')
    with open(fake_limit, 'w', encoding='utf-8') as f:
        f.write("import sys\nsys.stdin.read()\nsys.stderr.write('purchase more credits or try again at Dec 5th, 2026\\n')\n"
                "sys.exit(1)\n")
    hits = []

    def free_http(prov, key, model, prompt):
        hits.append(model)
        if model == 'm-a-free':
            raise RuntimeError('m-a-free HTTP 429 Too Many Requests: {"error":{"code":"free_rate_limited"}}')
        return 'PASS\n'
    txt, rec = verify('6' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                      picks=[('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free')], free_fn=free_http, log=lambda m: None)
    t(rec['verdict'] == 'PASS' and rec['model'] == 'm-b-free' and rec.get('fallback') is True
      and sorted(hits) == ['m-a-free', 'm-b-free'],
      'FALLBACK-DEAD-1201: an HTTP 429 from the first free model is visible (code + body) and the chain moves on to the next')
    paused = []

    def free_round(prov, key, model, prompt):
        paused.append(model)
        if model == 'm-a-free' or paused.count('m-b-free') == 1:   # a: dead always; b: a capacity door once, then it answers
            raise RuntimeError('%s HTTP 503 Service Unavailable: high demand' % model)
        return 'FAIL\nx.py:1 - boom - input 0\n'
    _pause0 = globals()['FALLBACK_ROUND_PAUSE_S']
    try:
        globals()['FALLBACK_ROUND_PAUSE_S'] = 0
        t2, r2 = verify('5' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                        picks=[('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free')], free_fn=free_round, log=lambda m: None)
        def free_dead(prov, key, model, prompt):
            raise RuntimeError('%s HTTP 503 Service Unavailable: high demand' % model)
        t3, r3 = verify('4' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                        picks=[('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free')], free_fn=free_dead, log=lambda m: None)
    finally:
        globals()['FALLBACK_ROUND_PAUSE_S'] = _pause0
    t(r2['verdict'] == 'FAIL' and r2['model'] == 'm-b-free' and 'm-b-free' in paused,
      'FALLBACK-DEAD-1201: a chain whose every failure was a capacity/5xx door gets a second round, and its verdict posts')
    t(r3['verdict'] == 'ERROR' and t3.count('HTTP 503') == 2 and 'high demand' in t3,
      "FALLBACK-DEAD-1201: a dead chain names EVERY model's HTTP code and body head in the note (was: 'HTTPError', cut at 160)")
    slow = []

    def free_slow(prov, key, model, prompt):
        slow.append(model)
        if model == 'm-a-free' or slow.count('m-b-free') == 1:    # a: timed out always; b: timed out once, then it answers
            raise RuntimeError('The read operation timed out')
        return 'PASS\n'

    def free_to_dead(prov, key, model, prompt):
        raise RuntimeError('The read operation timed out')
    try:
        globals()['FALLBACK_ROUND_PAUSE_S'] = 0
        t4, r4 = verify('3' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                        picks=[('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free')], free_fn=free_slow, log=lambda m: None)
        t5, r5 = verify('2' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                        picks=[('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free')], free_fn=free_to_dead, log=lambda m: None)
    finally:
        globals()['FALLBACK_ROUND_PAUSE_S'] = _pause0
    t(r4['verdict'] == 'PASS' and r4['model'] == 'm-b-free',
      'FALLBACK-DEAD-1201: a read timeout is a transient door too, so the chain gets its second round and its verdict posts '
      '(12-01 19:0xZ: three doors read-timed-out and the first one ended the chain)')
    t(r5['verdict'] == 'ERROR' and 'm-a-free The read operation timed out' in t5
      and 'm-b-free The read operation timed out' in t5,
      'FALLBACK-DEAD-1201: a timed-out door names itself and its cause in the note (the 15:38Z/16:52Z note said only HTTPError)')
    # FALLBACK-AWAKE / FALLBACK-WAVE (row t_261201170628d78b8a, measured 12-01 19:4xZ): 21 of 29 free doors answered 429/410/400
    # in under 24 s and the score order put only dead doors in the chain's first 6, while four hanging doors spent the whole
    # budget. A tiny probe picks the doors awake now; a wave asks FALLBACK_WAVE of them at once and the first PASS/FAIL wins.
    probe_seen = []

    def probe_call(prov, key, model, prompt, timeout=None):
        probe_seen.append((model, prompt, timeout))
        if model == 'm-b-free':
            raise RuntimeError('the door answered 429')
        return 'PASS'
    live = free_probe([('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free'), ('orca', 'K1', 'm-c-free')], call=probe_call)
    t([x[2] for x in live] == ['m-a-free', 'm-c-free'] and len(probe_seen) == 3
      and all(x[1] == FALLBACK_PROBE_PROMPT and x[2] == FALLBACK_PROBE_S for x in probe_seen),
      'FALLBACK-AWAKE: one tiny prompt per door says which doors are awake now (a dead door is dropped, the order is kept)')
    asked2 = []

    def free_after_probe(prov, key, model, prompt):
        asked2.append(model)
        return 'PASS\n'
    verify('7' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
           picks=[('orca', 'K1', 'm-a-free'), ('orca', 'K1', 'm-b-free')], free_fn=free_after_probe,
           probe_fn=lambda p: [p[1]], log=lambda m: None)
    t(asked2 == ['m-b-free'],
      'FALLBACK-AWAKE: the real prompt goes only to the doors the probe found awake (the dead door is never asked it)')

    def free_wave(prov, key, model, prompt):
        if model == 'm-slow-free':
            time.sleep(5)                                        # a hanging door, as measured at 19:4xZ
            return 'PASS\n'
        return 'FAIL\nx.py:1 - boom - input 0\n'
    t0 = time.time()
    wtext, wrec = verify('8' * 40, '', codex=[sys.executable, fake_limit], diff_fn=lambda s: '+x\n', hub=Hub(), records=rec_path,
                         picks=[('orca', 'K1', 'm-slow-free'), ('orca', 'K1', 'm-fast-free')], free_fn=free_wave,
                         probe_fn=lambda p: p, log=lambda m: None)
    wsec = time.time() - t0
    t(wrec['verdict'] == 'FAIL' and wrec['model'] == 'm-fast-free' and wsec < 4,
      'FALLBACK-WAVE: the first PASS/FAIL ends the wait - a door still thinking is never waited for (5-s door, verdict in %.1f s)'
      % wsec)
    t(FALLBACK_BUDGET_S >= 2 * FALLBACK_TIMEOUT_S + FALLBACK_ROUND_PAUSE_S,
      'FALLBACK-DEAD-1201: the budget fits one socket timeout plus its second round (%d >= 2x%d + %d)'
      % (FALLBACK_BUDGET_S, FALLBACK_TIMEOUT_S, FALLBACK_ROUND_PAUSE_S))
    pk_ok = free_picks(census=cen, rates={}, limit=3, ok='m-a-free', known=())
    pk_known = free_picks(census=cen, rates={}, limit=3, known=('m-c-free',))
    pk_same = free_picks(census=cen, rates={}, limit=3, ok='m-c-free', known=('m-c-free',))   # the production case after a verdict
    okp = os.path.join(d, 'free_ok.json')
    save_ok('m-b-free', path=okp)
    t(pk_ok[0][2] == 'm-a-free' and pk_known[0][2] == 'm-c-free' and pk_same[0][2] == 'm-c-free'
      and load_ok(okp).get('model') == 'm-b-free',
      'FALLBACK-KNOWN-GOOD: the last verdict leads, then the named measured door (reflection/beam-free), a duplicate in both '
      'leads too, and the file round-trips')
    # SYMBOLIC-SHA (forge 12-06, row t_2612062219443c5b9c): a verdict asked for on HEAD must be RECORDED on the commit.
    # Measured: 37 records on row t_261206010408a26a48 said sha 'HEAD', and the consumer resolved that label against the
    # live checkout - 29 verify fails were blamed on tools/vitals_reds_live.py (17:37..21:50Z), then on
    # tools/test_sweep_parity_live.py at 23:0xZ. No file is named by a label, so none may be blamed for one.
    class _R:
        returncode = 0
        stdout = 'f' * 40 + '\n'
        stderr = ''
    hit = []
    t(resolve_sha('HEAD', run=lambda *a, **k: hit.append(a) or _R()) == 'f' * 40,
      'SYMBOLIC-SHA: a label resolves to the commit id git answers for it')
    asked = []
    hexsha = '0123456789abcdef0123456789abcdef01234567'
    t(resolve_sha(hexsha, run=lambda *a, **k: asked.append(a) or _R()) == hexsha and not asked,
      'SYMBOLIC-SHA: a real commit id is never re-resolved')
    symrec = os.path.join(d, 'records', 'cv_sym.jsonl')
    _symtext, symr = verify('HEAD', row='', codex=[sys.executable, '-X', 'utf8', '-B', fake], records=symrec,
                            diff_fn=lambda s: 'diff --git a/tools/x.py b/tools/x.py\n+1\n', hub=Hub(),
                            log=lambda m: None)
    t(len(str(symr.get('sha'))) == 40,
      'SYMBOLIC-SHA: a verdict given on HEAD is recorded on the commit, not on the label')
    globals()['OK_FILE'] = _ok_file0
    print('CODEX VERIFY SELFTEST: %d of %d' % (ok, n))
    import shutil
    shutil.rmtree(d, ignore_errors=True)
    return 0 if ok == n else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    a = [x for x in argv if not x.startswith('--')]
    opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv and len(argv) > argv.index(k) + 1 else d   # noqa: E731
    if not a:
        print(__doc__)
        return 2
    sha, row, repo = a[0], opt('--row', ''), opt('--repo')
    if '--dry' in argv:
        title, difficulty = row_facts(row)
        model = HARD_MODEL if ('--hard' in argv or difficulty >= HARD_FROM) else MODEL
        diff = git_show(sha, repo)
        print('dry: %s, %d chars of diff, key-like text: %s, codex: %s' % (model, len(diff), secret_hits(diff) or 'none',
                                                                         find_codex() or 'NOT FOUND'))
        return 0
    text, rec = verify(sha, row, hard='--hard' in argv, repo=repo)
    print(text)
    return 0                                                # advisory: a FAIL is a note, never a block


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
