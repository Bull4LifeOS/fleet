#!/usr/bin/env python3
"""study_fresh: is a study's information as fresh as its subject needs? (row t_261210092143c957c4)

STUDY-QUALITY 12-10 (the admin: stale info is poison; read what we hold first). The admin 12-10 ~09:1xZ: some study
subjects can use 1-2 year old information, others must use the most recent or the information itself acts as poison.
Measured that night: a researcher pass picked GLM-5.2 for the free seats from a ~2026-07 article while our own
agent-table.json and free-model-census.json already held newer, measured models.

The four windows (one per subject class):
    FAST              60 days   AI models and rankings, benchmarks, prices, free tiers and quotas, vendor features, APIs,
                                tool versions, exchange rules
    CURRENT_VERSION   -         library usage: the docs of the version we run (judged by a named version, not a date)
    METHODS           2 years   methods, papers, techniques
    TIMELESS          any age   proven math

Pure functions (no hub, no network):
    classify(text)        -> FAST | CURRENT_VERSION | METHODS | TIMELESS, by subject words (a tie goes to the stricter)
    dates(text)           -> the source dates the text holds: ISO dates, 'Month YYYY', arXiv ids yymm.nnnnn, '(2025)',
                             'et al. 2023'; each with its source (the nearest URL on its line, else the line) and whether
                             it stands under a History heading
    verdict(text, today)  -> {class, window_days, stale: ['<source> <date> (<age> d old)'], history, ok, why}
    header(today)         -> the STUDY RULES block every study feed puts on its cards and briefs
    with_header(text)     -> the text with that block after its title line (once)

    python -X utf8 -B tools/study_fresh.py --file NOTE.md [--today YYYY-MM-DD] [--check]   the verdict JSON (--check: exit 1
                                                                                         when not ok)
    python -X utf8 -B tools/study_fresh.py --text "..." [--today YYYY-MM-DD]
    python -X utf8 -B tools/study_fresh.py --header [--today YYYY-MM-DD]

REUSE-CHECKED: tools/content_door.py (what we built and decided, by name; no source dates), tools/library_index.py (the
paper index; no subject window), ~/.claude-engine/agents/researcher.md (the windows as prose, 12-10 09:16Z; no check). None
judges a source's age against its subject, so this is new; content_door imports nothing from it and it imports nothing.
"""
import calendar
import datetime
import json
import re
import sys

# STUDY-QUALITY 12-10 (the admin: stale info is poison; read what we hold first): the window of each subject class, in days
# (None: no day window - CURRENT_VERSION is judged by the version it names, TIMELESS by nothing)
WINDOWS = {'FAST': 60, 'CURRENT_VERSION': None, 'METHODS': 730, 'TIMELESS': None}
ORDER = ('FAST', 'CURRENT_VERSION', 'METHODS', 'TIMELESS')          # strictest first: a tie between classes goes left

_W = r'\b%s\b'
SUBJECT = {
    'FAST': [r'models?', r'llms?', r'leaderboards?', r'rank(?:s|ed|ing|ings)?', r'benchmark(?:s|ed|ing)?', r'swe-?bench',
             r'arena', r'pric(?:e|es|ed|ing)', r'free[- ]tiers?', r'quotas?', r'rate[- ]limits?',
             r'context (?:window|length|size)', r'vendors?', r'providers?', r'apis?', r'endpoints?',
             r'(?:new|newest|latest) (?:release|version|model)s?', r'releas(?:e|ed|es)', r'launch(?:ed|es)?', r'changelogs?',
             r'tool versions?', r'exchange rules?', r'fee (?:schedule|tier)s?', r'fees?', r'stealth', r'openrouter',
             r'subscriptions?'],
    'CURRENT_VERSION': [r'librar(?:y|ies)', r'packages?', r'sdks?', r'docs', r'documentation', r'how to (?:use|call)',
                        r'versions?', r'deprecat\w*', r'pip', r'npm', r'import', r'signatures?', r'polars', r'pandas',
                        r'numpy', r'scipy', r'pytest', r'vectorbt', r'statsmodels', r'three\.?js', r'react', r'svelte',
                        r'kotlin', r'gradle', r'cli flags?'],
    'METHODS': [r'methods?', r'methodolog\w*', r'papers?', r'approach(?:es)?', r'techniques?', r'algorithms?', r'arxiv',
                r'journals?', r'literature', r'surveys?', r'state[- ]of[- ]the[- ]art', r'sota', r'walk[- ]forward',
                r'backtest\w*', r'overfit\w*', r'strateg(?:y|ies)', r'indicators?', r'estimators?', r'experiments?'],
    'TIMELESS': [r'proofs?', r'prov(?:e|ed|en|es|ing)', r'theorems?', r'lemmas?', r'corollar(?:y|ies)', r'axioms?',
                 r'derivations?', r'closed[- ]form', r'inequalit(?:y|ies)', r'q\.?e\.?d', r'mathematic\w*'],
}
SUBJECT_RX = {k: [re.compile(_W % p, re.I) for p in v] for k, v in SUBJECT.items()}
# a named model is the plainest FAST subject there is: it counts twice
MODEL_RX = re.compile(r'\b(?:gpt-?\d[\w.]*|claude[\w.-]*|opus|sonnet|haiku|gemini[\w.-]*|glm-?\d[\w.]*|qwen[\w.-]*|'
                      r'kimi[\w.-]*|deepseek[\w.-]*|llama[\w.-]*|mistral[\w.-]*|grok[\w.-]*|minimax[\w.-]*|'
                      r'nemotron[\w.-]*)', re.I)
VERSION_RX = re.compile(r'\b(?:v|version\s*)\d+(?:\.\d+)+\b|\b\d+\.\d+\.\d+\b|==\s*\d', re.I)

_MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11,
        'dec': 12}
_MONTH = r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|' \
         r'Nov(?:ember)?|Dec(?:ember)?)'
ISO_RX = re.compile(r'(?<![\d.])((?:19|20)\d\d)-(0[1-9]|1[0-2])(?:-(0[1-9]|[12]\d|3[01]))?(?![\d])')
MONTH_RX = re.compile(r'\b' + _MONTH + r'\.?\s+(?:(\d{1,2})(?:st|nd|rd|th)?,?\s+)?((?:19|20)\d\d)\b')
DAY_MONTH_RX = re.compile(r'\b(\d{1,2})\s+' + _MONTH + r'\.?,?\s+((?:19|20)\d\d)\b')
ARXIV_RX = re.compile(r'(?<![\w.])(\d{2})(0[1-9]|1[0-2])\.(\d{4,5})(?:v\d+)?(?![\d])')
YEAR_PAREN_RX = re.compile(r'\((?:[^()\n]{0,60}?[,\s])?((?:19|20)\d\d)[a-z]?\)')
ETAL_RX = re.compile(r'et al\.?,?\s*\(?((?:19|20)\d\d)\b')
URL_RX = re.compile(r'https?://[^\s)\]>"\'<]+')
HIST_RX = re.compile(r'^\s*(?:#{1,6}\s*)?(?:\*\*)?history\b', re.I)
HEAD_RX = re.compile(r'^\s*#{1,6}\s')

HEADER_MARK = 'STUDY RULES (today '


def _day(today=None):
    """today as a date: None (UTC today), 'YYYY-MM-DD', a date or a datetime"""
    if today is None:
        return datetime.datetime.now(datetime.timezone.utc).date()
    if isinstance(today, datetime.datetime):
        return today.date()
    if isinstance(today, datetime.date):
        return today
    return datetime.date.fromisoformat(str(today).strip()[:10])


def scores(text):
    """{class: hits} of the subject words (a named model counts twice)"""
    t = text or ''
    out = {k: sum(len(rx.findall(t)) for rx in rxs) for k, rxs in SUBJECT_RX.items()}
    out['FAST'] += 2 * len(MODEL_RX.findall(t))
    return out


def classify(text):
    """the subject class of a study text: the class with the most subject words, a tie to the stricter; no subject word
    at all -> METHODS (the 2-year middle)"""
    s = scores(text)
    best = max(ORDER, key=lambda k: (s[k], -ORDER.index(k)))
    return best if s[best] else 'METHODS'


def _source(line, pos, fallback=''):
    """the source a date on this line belongs to: the URL nearest the date, else the fallback, else the line itself"""
    urls = [(abs(m.start() - pos), m.group(0).rstrip('.,;:')) for m in URL_RX.finditer(line)]
    if urls:
        return min(urls)[1]
    if fallback:
        return fallback
    s = re.sub(r'^\s*(?:[-*]\s+|#+\s*)?(?:SOURCE:\s*)?', '', line).strip()
    return s[:100]


def _line_dates(line):
    """[(start, end, date, fallback source)] of one line, overlapping forms dropped (the first in text order wins)"""
    found = []
    for m in ISO_RX.finditer(line):
        d = '%s-%s' % (m.group(1), m.group(2)) + ('-%s' % m.group(3) if m.group(3) else '')
        found.append((m.start(), m.end(), d, ''))
    for m in MONTH_RX.finditer(line):
        mon = _MON[m.group(1)[:3].lower()]
        d = '%s-%02d' % (m.group(3), mon) + ('-%02d' % int(m.group(2)) if m.group(2) else '')
        found.append((m.start(), m.end(), d, ''))
    for m in DAY_MONTH_RX.finditer(line):
        mon = _MON[m.group(2)[:3].lower()]
        found.append((m.start(), m.end(), '%s-%02d-%02d' % (m.group(3), mon, int(m.group(1))), ''))
    for m in ARXIV_RX.finditer(line):
        near = line[max(0, m.start() - 20):m.start()].lower()
        if len(m.group(3)) == 5 or 'arxiv' in near:                   # a 4-digit id only with arXiv named beside it
            found.append((m.start(), m.end(), '20%s-%s' % (m.group(1), m.group(2)),
                          'arXiv:%s%s.%s' % (m.group(1), m.group(2), m.group(3))))
    for m in YEAR_PAREN_RX.finditer(line):
        found.append((m.start(1), m.end(1), m.group(1), ''))
    for m in ETAL_RX.finditer(line):
        found.append((m.start(1), m.end(1), m.group(1), ''))
    found.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    out, last_end = [], -1
    for f in found:
        if f[0] < last_end:
            continue                                                 # inside a date already read (2024 of 'et al. (2024)')
        out.append(f)
        last_end = f[1]
    return out


def dates(text):
    """the source dates in a text, in text order: [{date, source, line, history}]"""
    out, hist = [], False
    for n, line in enumerate((text or '').splitlines(), 1):
        if HIST_RX.match(line):
            hist = True
        elif HEAD_RX.match(line):
            hist = False
        for start, _end, d, fb in _line_dates(line):
            out.append({'date': d, 'source': _source(line, start, fb), 'line': n, 'history': hist})
    return out


def _latest(d):
    """the youngest day a partial date can be: 2026-07 -> 2026-07-31, 2025 -> 2025-12-31"""
    p = [int(x) for x in d.split('-')]
    if len(p) == 3:
        return datetime.date(p[0], p[1], p[2])
    if len(p) == 2:
        return datetime.date(p[0], p[1], calendar.monthrange(p[0], p[1])[1])
    return datetime.date(p[0], 12, 31)


def verdict(text, today=None):
    """{class, window_days, today, since, stale, history, fresh, ok, why}: a dated source outside its class's window and
    not under History is stale; a FAST study needs at least one dated source inside its window; a CURRENT_VERSION study
    names the version it read; a TIMELESS one is never stale"""
    day = _day(today)
    cls = classify(text)
    win = WINDOWS[cls]
    since = (day - datetime.timedelta(days=win)).isoformat() if win else None
    stale, history, fresh = [], [], 0
    for d in dates(text):
        try:
            age = (day - _latest(d['date'])).days
        except ValueError:                                           # 2026-02-31: no such day, no date
            continue
        line = '%s %s (%d d old)' % (d['source'], d['date'], max(age, 0))
        if d['history']:
            history.append(line)
        elif win is not None and age > win:
            stale.append(line)
        else:
            fresh += 1
    if cls == 'TIMELESS':
        ok, why = True, 'proven math: any age'
    elif cls == 'CURRENT_VERSION':
        ok = bool(VERSION_RX.search(text or ''))
        why = ('the version is named: check its docs are the docs of the version we run' if ok else
               'library usage: name the version we run and read the docs of that version')
    elif stale:
        ok = False
        why = ('%d source(s) outside the %s window (%d d, since %s): use a newer source or move it under History'
               % (len(stale), cls, win, since))
    elif cls == 'FAST' and not fresh:
        ok = False
        why = 'no dated source inside the FAST window (since %s): date every source' % since
    else:
        ok = True
        why = ('%d dated source(s) inside the %s window' % (fresh, cls) if fresh else
               'no dated source: date every source')
    return {'class': cls, 'window_days': win, 'today': day.isoformat(), 'since': since, 'stale': stale,
            'history': history, 'fresh': fresh, 'ok': ok, 'why': why}


def header(today=None):
    """STUDY-QUALITY 12-10 (the admin: stale info is poison; read what we hold first): the block every study feed's card
    or brief carries - today's date, the held-data-first rule, the four windows with their cut-off dates, dating"""
    day = _day(today)
    return ('%s%s; STUDY-QUALITY 12-10, stale info is poison):\n'
            '- First read what we already hold on this subject (the hub data files, search_artifacts, memory_recall) and '
            'research only the gap.\n'
            '- Freshness by subject: FAST (AI models and rankings, benchmarks, prices, free tiers and quotas, vendor features, '
            'APIs, tool versions, exchange rules) - sources from the last 60 days (since %s); library usage - the docs of '
            'the version we run; methods and papers - up to 2 years (since %s); proven math - any age.\n'
            '- Date every source; a deciding source outside its window goes under History.\n'
            % (HEADER_MARK, day.isoformat(), (day - datetime.timedelta(days=60)).isoformat(),
               (day - datetime.timedelta(days=730)).isoformat()))


def with_header(text, today=None):
    """the text with the STUDY RULES block right after its title line (a first line starting with '#'), else on top;
    a text that already carries the block is returned as it is"""
    text = text or ''
    if HEADER_MARK in text:
        return text
    h = header(today)
    if text.startswith('#'):
        first, _nl, rest = text.partition('\n')
        return '%s\n%s\n%s' % (first, h, rest.lstrip('\n'))
    return '%s\n%s' % (h, text)


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='is a study as fresh as its subject needs? (STUDY-QUALITY 12-10)')
    ap.add_argument('--file', help='the study note to judge')
    ap.add_argument('--text', help='the study text to judge')
    ap.add_argument('--today', help='YYYY-MM-DD (default: UTC today)')
    ap.add_argument('--header', action='store_true', help="print the STUDY RULES block for today")
    ap.add_argument('--check', action='store_true', help='exit 1 when the verdict is not ok')
    a = ap.parse_args(argv)
    if a.header:
        sys.stdout.write(header(a.today))
        return 0
    if a.file:
        with open(a.file, encoding='utf-8', errors='replace') as f:
            text = f.read()
    elif a.text is not None:
        text = a.text
    else:
        ap.error('give --file, --text or --header')
    v = verdict(text, a.today)
    print(json.dumps(v, indent=1, ensure_ascii=False))
    return 1 if (a.check and not v['ok']) else 0


if __name__ == '__main__':
    raise SystemExit(main())
