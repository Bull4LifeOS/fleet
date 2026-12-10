#!/usr/bin/env python3
"""handoff_schema.py - which of the five handoff fields a READY note or a brief carries (HANDOFF-SCHEMA, engine 11-28).

The free fleet's credited study (STUDY agent-handoff, row t_2611290332598bf212, quote-judged) says: "adopt a structured
handoff schema with fixed fields for changed files, validation evidence, uncertainty, rollback risk, and verification".
engine's 'handoff' corrections are this class: a READY or a brief that leaves a field out costs the receiver a question or
a wrong turn. This tool is the meter, never a gate. It is a pure checker: it reads, scores and prints, and it writes no
file, no row, no DM and no artifact.

REUSE-CHECKED: brief_gate.py (its HANDOFF lint warns on a brief's INTENT, STATE, OTHER-ROWS, DONE-WHEN and QUOTE, which
are other fields, and it gates and logs a brief, where this only reads), seat_scorecard.py (cost per seat), brief_inline.py
(puts a brief into a row's first note), hlev_card.py and export_best_configs.py (trading cards), merge_feed.py (site's
merge feed). None reads READY notes or these five fields; the READY-line reading itself is reused from engine_autoland.

The five fields, each matched by meaning (a family of words per field, never one fixed label):
  changed_files  the files the change touches: a path with an extension, a diffstat (+12/-3), "changed:", "files:"
  validation     a test or check RESULT with its number: "selftest 51/51", "6 of 6", "3 passed", "0 High 0 Medium"
  uncertainty    what was NOT checked: "Not checked:", "did not test", "untested", "unknown", "caveat", "assumed"
  rollback       how to undo it: "undo=", "revert", "roll back", "back out", "kill switch", "B4L_X=0 turns it off"
  verification   who or what checks it NEXT: "Verify:", "the next doctor report", "will be checked", a METER line

A READY note is read the way ready_post posts it: the note holding the READY line plus the SEEN note before it (the
newest SEEN on the row since the previous READY). The READY line's own branch and sha are not read as words, so a bare
'READY <branch> <sha>' scores 0 whatever its branch is called. A brief is read whole (engine/current/plan/*-brief.md).

    python -X utf8 -B tools/handoff_schema.py --text "<note>"          # the fields one text carries, with the words matched
    python -X utf8 -B tools/handoff_schema.py --file PATH | -           # the same for a file or stdin
    python -X utf8 -B tools/handoff_schema.py --since 2026-11-28T23:00:00Z [--list] [--json] [--all-rows]
        read-only over the hub: every READY note since then (rows updated since then; the phone card-answer rows, whose
        hub reading is READY-TEXT, are skipped unless --all-rows) and every engine brief written since then; prints the
        share of each field present
    python -X utf8 -B tools/handoff_schema.py --template                # the five-line schema to paste under a READY
    python -X utf8 -B tools/handoff_schema.py --selftest
"""
import functools
import json
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
CC_DIR = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
BRIEF_PREFIX = 'engine/current/plan/'
BRIEF_SUFFIX = '-brief.md'

FIELDS = ('changed_files', 'validation', 'uncertainty', 'rollback', 'verification')
LABELS = {'changed_files': 'changed files', 'validation': 'validation evidence', 'uncertainty': 'uncertainty',
          'rollback': 'rollback', 'verification': 'verification'}
TEMPLATE = ('Changed: <the files, e.g. tools/x.py, tools/test_x.py>\n'
            'Evidence: <the check and its numbers, e.g. selftest 12/12, 3 plants red on master, green here>\n'
            'Not checked: <what this did not check, or "nothing left">\n'
            'Undo: <how to undo it, e.g. git revert <sha>; B4L_X=0 turns it off>\n'
            'Verify: <who or what checks it next, e.g. the next doctor report, METER x want<=3>')

I = re.I | re.M
_CODE_EXT = (r'py|md|json|jsonl|ts|tsx|js|mjs|cjs|jsx|html?|css|scss|ya?ml|toml|ini|cfg|ps1|psm1|bat|cmd|sh|txt|kt|kts|'
             r'java|gradle|xml|cs|cpp|cc|c|h|hpp|go|rs|sql|lua|csv|ipynb|dart|swift|vue|svelte')
_CHECK_VERB = r'(?:re-?)?(?:check|verif|watch|monitor|measur|confirm|judg|review|audit|re-?read|re-?run|inspect)\w*'

PATTERNS = {
    'changed_files': [
        re.compile(r'(?<![\w/.:-])(?:[\w.~-]+[/\\])*[\w.-]*[A-Za-z_][\w.-]*\.(?:%s)(?![\w])' % _CODE_EXT, re.I),
        re.compile(r'(?<![\w/])\+\d+\s*/\s*-\d+(?![\w/])'),                                   # a diffstat, +143/-4
        re.compile(r'\b\d+\s+files?\s+(?:changed|touched|edited|added)\b', re.I),
        re.compile(r'^\W*(?:changed(?:[ _-]files)?|files(?:[ _-]changed)?|touched|touches|diff|change only)\s*[:=]', I),
        re.compile(r'^#+\s*(?:changed files|files|change only|changes)\b', I),               # a brief's section
    ],
    # validation has no list here: validation_hit() reads it clause by clause (a check word AND a number)
    # measured on tonight's 123 READY notes (engine 11-28): a bare 'unknown', 'not covered' or 'never exercised' was the
    # code's own words ('an unknown route', '17 not measured' on a page, a removed flag) far more often than a gap left
    # open, so the family is the phrases that say what THIS change did not check
    'uncertainty': [
        re.compile(r'^\W*(?:not[ _-](?:yet[ _-])?(?:checked|tested|verified|done|covered|measured)|unchecked|untested|'
                   r'uncertain(?:ty|ties)?|unknowns?|caveats?|gaps?|risks?|open(?:[ _-]questions?)?|limits?)\s*[:=]', I),
        re.compile(r'(?<!\d )\bnot\s+(?:yet\s+|been\s+|all\s+)*(?:checked|tested|verified|run|measured|confirmed|proven|'
                   r'looked\s+at|reproduced)\b', re.I),
        re.compile(r"\b(?:i|we|did|do|does|could|can|was|were|is|are|have|has|had)(?:n['’]?t|\s+not|\s+never)\s+"
                   r"(?:yet\s+|been\s+|be\s+)?(?:check|test|verif|run|measur|see|confirm|prov|look|reproduc|try|tri)\w*", re.I),
        re.compile(r'\bnot\s+done\b|\bno\s+(?:\w+\s+)?(?:tests?|fixtures?|plants?|checks?)\s+(?:yet\s+)?(?:for|of|covers?)\b', re.I),
        re.compile(r'\b(?:unchecked|untested|unverified|unmeasured|unconfirmed|unproven|uncertain(?:ty|ties)?|unsure|'
                   r'open\s+questions?|caveats?|limitations?|blind\s+spots?|assum(?:ed|ptions?)|not\s+sure|no\s+proof|'
                   r'left\s+open|out\s+of\s+scope|risks?\s+left)\b', re.I),
        re.compile(r'\b(?:still|remains?|is|are)\s+(?:unknown|unclear)\b|\bstill\s+open\b', re.I),   # 'a row is open': no
        re.compile(r'\b(?:tests?|checks?|steps?|runs?)\s+(?:were\s+|was\s+)?skipped\b|\bskipped\s+\d*\s*(?:tests?|checks?|steps?)\b',
                   re.I),
    ],
    'rollback': [
        re.compile(r'\b(?:roll(?:ed|s|ing)?[ _-]?back|rollbacks?|revert(?:s|ed|ing|able)?|undo(?:ne|es|ing)?|'
                   r'back(?:ed|s|ing)?[ _-]out|backout|kill[ _-]?switch|off[ _-]?switch|feature[ _-]?flag)\b', re.I),
        re.compile(r'\bundo\s*[=:]', re.I),
        re.compile(r'\bturns?\s+(?:it\s+|this\s+|that\s+|them\s+)?off\b|\bswitch(?:es)?\s+(?:it\s+|this\s+)?off\b', re.I),
        re.compile(r'\bdisabl(?:e|es|ed|ing)\s+(?:it|this|that|with|by)\b', re.I),
        re.compile(r'\brestor(?:e|es|ed|ing)\s+(?:the\s+)?(?:old|previous|prior|master)\b', re.I),
    ],
    # forward only: a READY's 'CHECK: ... 7 of 7' is the check already run (validation), never who checks it next
    'verification': [
        re.compile(r'^\W*(?:verify|verification|verified[ _-]by|next[ _-]check|check(?:ed)?[ _-]next(?:[ _-]by)?|'
                   r'watch(?:ed)?(?:[ _-]by)?|follow[ _-]?up|done[ _-]when|who[ _-]checks|checks?[ _-]next)\s*[:=]', I),
        re.compile(r'^#+\s*(?:check|checks|done when|verif\w*|follow[ -]?up|watch)\b', I),     # a brief's own section
        re.compile(r'^\W*METER\b:?\s+\S+.*\bwant\b', re.M),            # a FREE-FIX READY's METER line: judge reads it next
        re.compile(r'\bnext\s+(?!time\b)(?:[\w.-]+\s+){0,3}?(?:check|run|pass|reading|report|landing|land|doctor|judge|'
                   r'window|day|hour|round|tick|sweep|cycle|read|sample|review)s?\b', re.I),
        re.compile(r'\b(?:will|would|to\s+be|should|must|shall|then)\s+(?:then\s+|also\s+|again\s+)?(?:be\s+)?%s' % _CHECK_VERB,
                   re.I),
        re.compile(r'\b(?:watch|monitor|re-?check|re-?measure|re-?read)\w*\s+(?:it|this|that|the|for|over|on|at|after)\b', re.I),
        re.compile(r'\b(?:after|once|when)\s+(?:it\s+|this\s+)?lands?\b.{0,60}?\b%s' % _CHECK_VERB, re.I),
    ],
}

# validation: the words that name a check, and the scrub that takes away the digits that are no number (an id, a sha,
# a date, a time, a path, a mixed token like K1 or RS600047)
VALID_WORD = re.compile(r'\b(?:self-?tests?|pytest|tests?|checks?|steps?|passe[sd]|pass|fail(?:s|ed|ing)?|green|red|'
                        r'mutants?|plants?|asserts?|assertions?|verified|verifier|measured|reads?|reading|exit|rc|ok|'
                        r'high|medium|low|findings?|cases?|errors?|warnings?|lint|ocr|smoke|proof|counts?|counted|'
                        r'scored?)\b', re.I)
_SCRUB = [
    re.compile(r'https?://\S+'),
    re.compile(r'\b\d{4}-\d\d-\d\d(?:[T ][\d:.]+Z?)?'),                            # a date or a timestamp
    re.compile(r'\b\d{1,2}-\d{1,2}\b(?=\s|$|[,.;:)])'),                             # 11-28
    re.compile(r'\b\d{1,2}:\d[\dx](?::\d\d)?(?:\s*[AP]M|Z)?\b', re.I),             # 03:4xZ, 8:0x PM
    re.compile(r'\S*[A-Za-z_]\S*[/\\]\S+|\S+[/\\]\S*[A-Za-z_]\S*'),                  # a path or a branch (51/51 stays)
    re.compile(r'[\w.-]+\.(?:%s)(?::\d+(?:-\d+)?)?\b' % _CODE_EXT, re.I),          # a file, with its :line
    re.compile(r'\bt_[0-9a-f]{6,}\b', re.I),                                         # a row id
    re.compile(r'\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b', re.I),       # a sha
    re.compile(r'(?<![\w.-])(?=[\w.-]*[A-Za-z])(?=[\w.-]*\d)[\w.]+(?:-[\w.]+)+'),    # a name: JOBS-RED-1128, ROW-WAITS-2
    re.compile(r'\b(?!\d+(?:\.\d+)?(?:ms|s|m|min|h|x|k|kb|mb|gb|st|nd|rd|th)\b)(?=\w*[A-Za-z])(?=\w*\d)\w+\b', re.I),
    re.compile(r'(?<=[:#])\d+'),                                                     # :849, #3
    re.compile(r'^\s*\d+[.)]\s'),                                                    # a list's own number
    re.compile(r'\b(?:step|plant|round|case|part|item|finding|check|phase|wave|criterion|goal|row|line|mutant)\s+#?\d+\b'
               r'(?!\s*(?:of\b|/))', re.I),                                         # an ordinal: plant 4, step 2
]
NUMBER = re.compile(r'\d')
RATIO = re.compile(r'(?<![\d./-])\d+\s*/\s*\d+(?![\d./-])|\b\d+\s+of\s+\d+\b')   # 'harness 54/54', '152 of 217': a result alone
CLAUSE = re.compile(r'\n|;\s|\.\s+(?=[A-Z(])|\s[—–-]\s')
METER_HEAD = re.compile(r'^\W*METER\b')
DM_LEAD = re.compile(r'^\s*\[?[A-Za-z0-9][A-Za-z0-9_.-]*\]?\s*->\s*\[?[A-Za-z0-9][A-Za-z0-9_.-]*\]?\s*:\s*')   # 'a -> b: '


@functools.lru_cache(maxsize=1)
def _ready_rx():
    """the lander's own READY-line reading, so this tool counts a READY exactly when the lander does (imported once:
    an import per note put HERE on sys.path once per note, 1,400 times in one night's run)"""
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import engine_autoland
    return engine_autoland.ready_in_note, engine_autoland.READY_RX


def strip_ready(text):
    """the text with each READY line's 'READY <branch> <sha>' taken off (its branch and sha are no words of the note)"""
    _, rx = _ready_rx()
    out = []
    for ln in str(text or '').split('\n'):
        bare = ln.strip().strip('*`')
        lead = DM_LEAD.match(bare)
        body = bare[lead.end():] if lead else bare
        m = rx.match(body)
        out.append(body[m.end():] if m else ln)
    return '\n'.join(out)


def scrub(clause):
    for rx in _SCRUB:
        clause = rx.sub(' ', clause)
    return clause


def validation_hit(text):
    """the first clause naming a check with its number, or '' (a METER line is the meter's target, read as verification)"""
    for clause in CLAUSE.split(text):
        if not clause.strip() or METER_HEAD.match(clause):
            continue
        s = scrub(clause)
        if (VALID_WORD.search(s) and NUMBER.search(s)) or RATIO.search(s):
            return clause.strip()[:120]
    return ''


def fields(text):
    """{field: the words that matched, or ''} for one note or brief (pure)"""
    body = strip_ready(text)
    out = {}
    for f in FIELDS:
        if f == 'validation':
            out[f] = validation_hit(body)
            continue
        hit = ''
        for rx in PATTERNS[f]:
            m = rx.search(body)
            if m:
                hit = m.group(0).strip()[:120]
                break
        out[f] = hit
    return out


def score(text):
    return sum(1 for v in fields(text).values() if v)


def _note(e):
    return str((e.get('data') or {}).get('note') or '')


def ready_units(events, since=''):
    """[{at, by, text, seen}] for each READY note on one row at or after `since`: the READY note plus the newest SEEN note
    posted after the row's previous READY (ready_post posts SEEN just before READY; one SEEN covers one READY) (pure)"""
    ready_in_note, _ = _ready_rx()
    notes = sorted([e for e in (events or []) if _note(e).strip()], key=lambda e: str(e.get('at') or ''))
    seen, out = None, []
    for e in notes:
        n = _note(e)
        if n.lstrip().upper().startswith('SEEN:') and not ready_in_note(n):
            seen = e
            continue
        if not ready_in_note(n):
            continue
        if str(e.get('at') or '') >= since:
            out.append({'at': str(e.get('at') or ''), 'by': str(e.get('by') or ''),
                        'text': (_note(seen) + '\n' if seen else '') + n, 'seen': seen is not None})
        seen = None
    return out


def table(units):
    """{'n', field: k present, 'all5', 'zero', 'mean'} over [{'fields': {...}}] (pure)"""
    n = len(units)
    t = {'n': n}
    for f in FIELDS:
        t[f] = sum(1 for u in units if u['fields'].get(f))
    t['all5'] = sum(1 for u in units if all(u['fields'].get(f) for f in FIELDS))
    t['zero'] = sum(1 for u in units if not any(u['fields'].get(f) for f in FIELDS))
    t['mean'] = round(sum(sum(1 for f in FIELDS if u['fields'].get(f)) for u in units) / n, 2) if n else 0.0
    return t


def _pct(k, n):
    return '%3d of %-3d %3.0f %%' % (k, n, 100.0 * k / n) if n else '  - of 0'


def render(tables, since, extra=()):
    names = list(tables)
    lines = ['HANDOFF-SCHEMA since %s (read-only: no row, file or DM written)' % since,
             '%-20s' % 'field' + ''.join('%-24s' % ('%s (n=%d)' % (k, tables[k]['n'])) for k in names)]
    for f in FIELDS:
        lines.append('%-20s' % LABELS[f] + ''.join('%-24s' % _pct(tables[k][f], tables[k]['n']) for k in names))
    lines.append('%-20s' % 'all five' + ''.join('%-24s' % _pct(tables[k]['all5'], tables[k]['n']) for k in names))
    lines.append('%-20s' % 'none of the five' + ''.join('%-24s' % _pct(tables[k]['zero'], tables[k]['n']) for k in names))
    lines.append('%-20s' % 'mean score / 5' + ''.join('%-24s' % ('%.2f' % tables[k]['mean']) for k in names))
    return '\n'.join([ln.rstrip() for ln in lines] + list(extra))


# --- the hub, read-only (GET only: Hub.call with no payload) -------------------------------------------------------

def hub():
    sys.path.insert(0, CC_DIR)
    import cc
    return cc.Hub('engine')


def rows_since(h, since, page=1000, max_pages=60):
    """every board row updated at or after `since`; pages until one whole page is older (the board lists newest first)"""
    q, out, seen_ids = {'limit': page}, [], set()
    for _ in range(max_pages):
        d = h.call('/api/v2/tasks?' + urllib.parse.urlencode(q)) or {}
        ts = d.get('tasks') or []
        for t in ts:
            if str(t.get('updated_at') or '') >= since and t.get('id') not in seen_ids:
                seen_ids.add(t.get('id'))
                out.append(t)
        if not ts or max(str(t.get('updated_at') or '') for t in ts) < since or not d.get('more') or not d.get('next'):
            break
        q['after'] = d['next']
    return out


def card_answer(row):
    """a phone card-answer row: the hub's own READY reading of it is READY-TEXT (a card's answer, never a branch)"""
    ready = row.get('ready')
    return isinstance(ready, dict) and str(ready.get('line') or '').startswith('READY-TEXT')


def read_hub(since, h=None, all_rows=False, log=None):
    """{'ready': [unit], 'briefs': [unit], 'rows_read', 'rows_skipped', 'ready_rows', 'unread': [what]} - every call a
    GET. A row or a brief the hub does not answer is named in 'unread' (and the report), never dropped in silence."""
    h = h or hub()
    rows = rows_since(h, since)
    keep = [r for r in rows if all_rows or not card_answer(r)]
    ready, ready_rows, unread = [], 0, []
    for r in keep:
        try:
            ev = ((h.call('/api/v2/tasks/' + str(r['id'])) or {}).get('task') or {}).get('events') or []
        except Exception as e:                                  # noqa: BLE001 - one unread row is named, never fatal
            unread.append(str(r.get('id')))
            if log:
                log('row %s unread: %s' % (r.get('id'), str(e)[:80]))
            continue
        units = ready_units(ev, since)
        if units:
            ready_rows += 1
        for u in units:
            u.update(row=str(r['id']), fields=fields(u['text']))
            ready.append(u)
    arts = (h.call('/api/artifacts?prefix=' + urllib.parse.quote(BRIEF_PREFIX)) or {}).get('artifacts') or []
    briefs = []
    for a in sorted(arts, key=lambda a: str(a.get('rel') or '')):
        rel = str(a.get('rel') or '')
        if not (rel.startswith(BRIEF_PREFIX) and rel.endswith(BRIEF_SUFFIX) and str(a.get('at') or '') >= since):
            continue
        try:
            body = (h.call('/api/artifacts/read?rel=' + urllib.parse.quote(rel)) or {}).get('body') or ''
        except Exception as e:                                  # noqa: BLE001 - one unread brief is named, never fatal
            unread.append(rel)
            if log:
                log('brief %s unread: %s' % (rel, str(e)[:80]))
            continue
        briefs.append({'rel': rel, 'at': str(a.get('at') or ''), 'by': str(a.get('by') or ''), 'fields': fields(body)})
    return {'ready': ready, 'briefs': briefs, 'rows_read': len(keep) - sum(1 for x in unread if x.startswith('t_')),
            'rows_skipped': len(rows) - len(keep), 'ready_rows': ready_rows, 'unread': unread}


def report(got, since, listing=False):
    tables = {'READY notes': table(got['ready']), 'briefs': table(got['briefs'])}
    with_seen = [u for u in got['ready'] if u.get('seen')]
    bare = [u for u in got['ready'] if not u.get('seen')]
    extra = ['READY notes on %d rows (%d rows read, %d phone card-answer rows skipped); mean score %.2f with a SEEN note '
             '(n=%d), %.2f without (n=%d)'
             % (got['ready_rows'], got['rows_read'], got['rows_skipped'], table(with_seen)['mean'], len(with_seen),
                table(bare)['mean'], len(bare))]
    if got.get('unread'):
        extra.append('UNREAD (the hub did not answer, not in the table): %d - %s'
                     % (len(got['unread']), ', '.join(got['unread'][:8])))
    if listing:
        for u in got['ready']:
            miss = [LABELS[f] for f in FIELDS if not u['fields'].get(f)]
            extra.append('  %d/5 %s %s %s missing: %s' % (5 - len(miss), u['at'][:16], u['row'], u['by'],
                                                          ', '.join(miss) or 'none'))
        for b in got['briefs']:
            miss = [LABELS[f] for f in FIELDS if not b['fields'].get(f)]
            extra.append('  %d/5 %s missing: %s' % (5 - len(miss), b['rel'], ', '.join(miss) or 'none'))
    return tables, render(tables, since, extra)


def show(text):
    got = fields(text)
    lines = ['%d/5' % sum(1 for v in got.values() if v)]
    for f in FIELDS:
        lines.append('  %-20s %s' % (LABELS[f], ('yes: %r' % got[f]) if got[f] else 'MISSING'))
    return '\n'.join(lines)


def selftest():
    full = ('READY engine/x 1234567abcdef0\nChanged: tools/x.py\nEvidence: selftest 12/12\nNot checked: the phone path\n'
            'undo= git revert 1234567\nVerify: the next doctor report')
    assert score(full) == 5, fields(full)
    assert score('READY engine/x 1234567abcdef0') == 0
    assert score('READY engine/revert-undo-verify-tests.py 89abcdef0123') == 0
    assert fields('Not checked: x')['uncertainty'] and fields('undo=x')['rollback']
    assert not fields('selftest green')['validation'] and fields('selftest 51/51')['validation']
    assert not fields('does not change any live file')['uncertainty']
    u = ready_units([{'at': 'a1', 'by': 'engine', 'data': {'note': 'SEEN: 6 of 6'}},
                     {'at': 'a2', 'by': 'engine', 'data': {'note': 'READY e/x 1234567abc'}},
                     {'at': 'a3', 'by': 'engine', 'data': {'note': 'READY e/x 2234567abc'}}])
    assert [x['seen'] for x in u] == [True, False] and 'SEEN: 6 of 6' in u[0]['text']
    print('handoff_schema selftest: 8 checks ok')
    return 0


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--text')
    ap.add_argument('--file')
    ap.add_argument('--since')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--all-rows', action='store_true')
    ap.add_argument('--template', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.template:
        print(TEMPLATE)
        return 0
    if a.text is not None or a.file:
        if a.text is not None:
            text = a.text
        elif a.file == '-':
            text = sys.stdin.read()
        else:
            with open(a.file, encoding='utf-8') as fh:
                text = fh.read()
        if a.json:
            print(json.dumps({'score': score(text), 'fields': fields(text)}, ensure_ascii=False))
        else:
            print(show(text))
        return 0
    if a.since:
        got = read_hub(a.since, all_rows=a.all_rows, log=lambda s: print(s, file=sys.stderr))
        tables, text = report(got, a.since, listing=a.list)
        if a.json:
            print(json.dumps({'since': a.since, 'tables': tables, 'ready_rows': got['ready_rows'],
                              'rows_read': got['rows_read'], 'rows_skipped': got['rows_skipped'],
                              'unread': got['unread']}, ensure_ascii=False))
        else:
            print(text)
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
