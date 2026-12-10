"""agent_invocation_controller.py - a lightweight classifier between a cheap executor and an expensive reasoner
(AGENT-INVOCATION-CONTROLLER, fact 155, arxiv 2611.32533).

It inspects each task's demands and assigns it to a FREE-MODEL SEAT unless reasoning / planning / recovery is
flagged, in which case only THAT task escalates to the paid lead. The point is cost: most tasks are execution
and never need the expensive reasoner, so the reasoner is invoked only when the demand actually requires it.

Inputs are tolerant: a task may be a plain string, a dict carrying `title`/`description`/`demands`/`flags`, or a
list of demand tokens. Detection combines explicit flags (reasoning/planning/recovery = True) with keyword
scanning of the text, so a task described as "debug the failing check" escalates even without a flag.

Pure stdlib, so a free phone seat runs it with nothing installed. It does NOT touch the existing router: it is a
standalone classifier that a caller (router, dispatcher, human) consults; wiring it into the live router is a
separate row.

  python tools/agent_invocation_controller.py --selftest
  python tools/agent_invocation_controller.py --classify "fix the failing test"
  python tools/agent_invocation_controller.py --classify-file task.json
  python tools/agent_invocation_controller.py --batch tasks.jsonl
"""
import argparse
import json
import os
import re
import sys
import tempfile

# Demand signals. A task escalates to the paid lead if ANY of these is present.
REASONING_KEYWORDS = (
    'reason', 'reasoning', 'analyze', 'analysis', 'analyse', 'derive', 'proof', 'prove', 'decide',
    'decision', 'tradeoff', 'trade-off', 'evaluate', 'assess', 'judge', 'infer', 'synthesize',
    'synthesis', 'explain why', 'root cause',
)
PLANNING_KEYWORDS = (
    'plan', 'planning', 'design', 'architect', 'architecture', 'strategy', 'strategize', 'roadmap',
    'decompose', 'break down', 'orchestrate', 'schedule', 'prioritize', 'prioritise',
)
RECOVERY_KEYWORDS = (
    'recover', 'recovery', 'debug', 'diagnose', 'diagnosis', 'incident', 'outage', 'rollback',
    'root-cause', 'triage', 'rescue', 'fix a failing', 'fix the failing', 'repair', 'hotfix',
    'postmortem', 'post-mortem',
)
# Cheap-execution signals (never escalate on their own).
EXECUTION_KEYWORDS = (
    'implement', 'build', 'code', 'write', 'add', 'create', 'update', 'edit', 'refactor', 'rename',
    'move', 'delete', 'remove', 'run', 'test', 'check', 'verify', 'measure', 'record', 'log',
    'convert', 'export', 'import', 'format', 'lint', 'document', 'docs',
)
ESCALATING_DEMANDS = ('reasoning', 'planning', 'recovery')
ALL_DEMANDS = ('reasoning', 'planning', 'recovery', 'execution', 'review')

# A keyword matches a WHOLE word (with its -s/-es/-ed/-d/-ing forms) or a multiword phrase, never a substring of
# another word: 'approve' is not 'prove', 'designate' is not 'design', 'reasonable' is not 'reason', 'planet' is
# not 'plan' (AUDIT-FIX finding 19, row t_2612081200148d9dd2: the raw substring scan sent cheap execution tasks
# to the PAID lead). 'review'/'audit' is a demand name, so it is matched here rather than inside a keyword tuple.
_WORDS_BY_DEMAND = {
    'reasoning': tuple(k for k in REASONING_KEYWORDS if ' ' not in k and '-' not in k),
    'planning': tuple(k for k in PLANNING_KEYWORDS if ' ' not in k and '-' not in k),
    'recovery': tuple(k for k in RECOVERY_KEYWORDS if ' ' not in k and '-' not in k),
    'execution': tuple(k for k in EXECUTION_KEYWORDS if ' ' not in k and '-' not in k),
    'review': ('review', 'audit'),
}
_PHRASES_BY_DEMAND = {
    'reasoning': tuple(re.compile(r'\b%s\b' % re.escape(k)) for k in REASONING_KEYWORDS if ' ' in k or '-' in k),
    'planning': tuple(re.compile(r'\b%s\b' % re.escape(k)) for k in PLANNING_KEYWORDS if ' ' in k or '-' in k),
    'recovery': tuple(re.compile(r'\b%s\b' % re.escape(k)) for k in RECOVERY_KEYWORDS if ' ' in k or '-' in k),
    'execution': (),
    'review': (),
}
# A compound token splits into its words ('JUDGE-AUDIT' carries the 'judge' signal), so a hyphenated keyword
# itself is matched by its phrase regex above.
_TOKEN_RX = re.compile(r'[a-z0-9]+')


def _word_forms(kw):
    """The forms of one keyword a whole token may take: itself, -s/-es/-ed/-d/-ing, the silent-e -ing (write ->
    writing, triage -> triaging) and a doubled consonant before -ing/-ed (plan -> planning, planned), so a word
    boundary does not lose what real task text uses."""
    forms = {kw, kw + 's', kw + 'es', kw + 'ed', kw + 'd', kw + 'ing'}
    if kw.endswith('e'):
        forms.add(kw[:-1] + 'ing')
    if len(kw) > 2 and kw[-1] not in 'aeiou':
        forms.add(kw + kw[-1] + 'ing')
        forms.add(kw + kw[-1] + 'ed')
    return forms


_WORD_FORMS_BY_DEMAND = {name: frozenset().union(*[_word_forms(k) for k in kws]) if kws else frozenset()
                         for name, kws in _WORDS_BY_DEMAND.items()}


def _truthy(v):
    """A demand value read tolerantly, the same way at the top level and inside `flags` (AUDIT-FIX finding 20:
    {'reasoning': 1} stayed free while {'flags': {'reasoning': 1}} escalated). A JSON `1`/`true` escalates,
    `0`/`false`/`no`/`off` does not."""
    if isinstance(v, str):
        return v.strip().lower() not in ('', '0', 'false', 'no', 'off', 'none', 'null')
    return bool(v)


def _text_of(task):
    """Coerce a task into a single lowercase string for keyword scanning."""
    if task is None:
        return ''
    if isinstance(task, str):
        return task.lower()
    if isinstance(task, (list, tuple)):
        return ' '.join(_text_of(x) for x in task).lower()
    if isinstance(task, dict):
        parts = []
        for key in ('title', 'name', 'description', 'summary', 'body', 'text', 'task', 'demand',
                    'demands', 'flags', 'tags', 'kind', 'type', 'area'):
            if key in task:
                parts.append(_text_of(task[key]))
        # any other values (strings, lists, dicts, other) under unknown keys are coerced too
        for k, v in task.items():
            if k not in ('title', 'name', 'description', 'summary', 'body', 'text', 'task',
                         'demand', 'demands', 'flags', 'tags', 'kind', 'type', 'area'):
                parts.append(_text_of(v))
        return ' '.join(parts).lower()
    return str(task).lower()


def _flags_of(task):
    """Extract explicit boolean demand flags from a task dict. Missing -> False."""
    flags = {k: False for k in ALL_DEMANDS}
    if isinstance(task, dict):
        f = task.get('flags')
        if isinstance(f, dict):
            for k in ALL_DEMANDS:
                if k in f:
                    flags[k] = _truthy(f[k])
        # top-level demand keys are read exactly as tolerantly as a flag (finding 20)
        for k in ALL_DEMANDS:
            if k in task:
                flags[k] = _truthy(task[k])
        # a 'demands' list of strings -> flags
        demands = task.get('demands')
        if isinstance(demands, (list, tuple)):
            _mark_tokens(flags, demands)
    # a list of demand tokens
    if isinstance(task, (list, tuple)):
        _mark_tokens(flags, task)
    return flags


def _mark_tokens(flags, toks):
    """A list of demand tokens -> flags, with the review/audit alias in BOTH branches (findings 4 and 18)."""
    toks = [str(d).lower() for d in toks]
    for k in ALL_DEMANDS:
        if k in toks:
            flags[k] = True
    if any(d in toks for d in ('review', 'audit')):
        flags['review'] = True


def _scan(text):
    """Keyword scan -> set of demand names present (whole words and phrases only, see the tables above)."""
    toks = set(_TOKEN_RX.findall(text.lower()))
    found = set()
    for name, forms in _WORD_FORMS_BY_DEMAND.items():
        if (forms and not forms.isdisjoint(toks)) or any(p.search(text) for p in _PHRASES_BY_DEMAND[name]):
            found.add(name)
    return found


def classify(task):
    """Classify a task's demands -> seat tier.

    Returns {'tier': 'free'|'paid', 'escalate': bool, 'reasons': [...], 'demands': {name: bool},
            'text': <scanned text>}. Escalate is True iff any of reasoning/planning/recovery is present.
    """
    text = _text_of(task)
    flags = _flags_of(task)
    scanned = _scan(text)
    demands = {d: False for d in ALL_DEMANDS}
    for d in scanned:
        if d in demands:
            demands[d] = True
    for d, v in flags.items():
        if d in demands:
            demands[d] = demands[d] or bool(v)
    # A scanned demand and an explicit flag are OR-ed: a True flag wins even with no keyword in the text, and a
    # False flag never suppresses a scanned demand (the selftest's "explicit False" check pins it).
    escalate_reasons = [d for d in ESCALATING_DEMANDS if demands.get(d)]
    escalate = bool(escalate_reasons)
    tier = 'paid' if escalate else 'free'
    reasons = escalate_reasons if escalate else (['execution'] if demands.get('execution') else ['routine'])
    return {
        'tier': tier,
        'escalate': escalate,
        'reasons': reasons,
        'demands': demands,
        'text': text,
    }


def classify_many(tasks):
    return [classify(t) for t in (tasks or [])]


def seat_for(tier):
    """Map a tier to the seat that should run it."""
    if tier == 'paid':
        return 'paid-lead'
    return 'free-seat'


def selftest():
    ok = []

    def check(cond, what):
        assert cond, what
        ok.append(what)

    # plain execution task -> free
    r = classify('implement the export script and run the tests')
    check(r['tier'] == 'free' and r['escalate'] is False, 'a plain execution task stays on a free seat')
    # reasoning -> paid
    r = classify('derive the optimal threshold and prove it')
    check(r['tier'] == 'paid' and r['escalate'] is True and 'reasoning' in r['reasons'],
          'a reasoning task escalates to the paid lead')
    # planning -> paid
    r = classify('design the architecture for the new router')
    check(r['tier'] == 'paid' and 'planning' in r['reasons'], 'a planning task escalates')
    # recovery -> paid
    r = classify('debug the failing check and triage the incident')
    check(r['tier'] == 'paid' and 'recovery' in r['reasons'], 'a recovery task escalates')
    # explicit flags override text
    r = classify({'title': 'write the docs', 'flags': {'reasoning': True}})
    check(r['tier'] == 'paid' and 'reasoning' in r['reasons'], 'an explicit reasoning flag escalates even on a cheap task')
    # explicit False must NOT suppress a scanned escalating demand
    r = classify({'title': 'debug the failing check', 'flags': {'recovery': False}})
    check(r['tier'] == 'paid', 'an explicit False flag cannot suppress a scanned escalating demand')
    # review alone stays free
    r = classify('review the diff and audit the tests')
    check(r['tier'] == 'free', 'a review/audit alone stays on a free seat')
    # A19: a keyword inside another word must not escalate, while the whole word still does
    # (finding 19, row t_2612081200148d9dd2)
    check(classify('improve the export and approve it')['tier'] == 'free',
          'a keyword inside another word (improve/approve) does not escalate')
    check(classify('prove the bound')['tier'] == 'paid', 'the whole keyword still escalates')
    # code task via dict demands
    r = classify({'demands': ['code', 'test'], 'title': 'add a column'})
    check(r['tier'] == 'free' and r['demands'].get('execution') is True, 'a code/test demand stays free')
    # classify_many
    out = classify_many(['fix the bug', 'plan the rollout'])
    check(len(out) == 2 and out[0]['tier'] == 'free' and out[1]['tier'] == 'paid',
          'classify_many classifies each task independently')
    # seat_for
    check(seat_for('free') == 'free-seat' and seat_for('paid') == 'paid-lead', 'seat_for maps tiers to seats')
    # empty / None -> free (routine)
    check(classify(None)['tier'] == 'free' and classify('') ['tier'] == 'free', 'empty/None is routine -> free')
    # text_of handles a list of tokens
    check(classify(['implement', 'measure'])['tier'] == 'free', 'a list of tokens is classified')
    print('AGENT INVOCATION CONTROLLER SELFTEST: %d of %d' % (len(ok), len(ok)))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='classify a task demand -> free seat or paid lead (fact 155)')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--classify', default=None, help='task text or JSON to classify')
    ap.add_argument('--classify-file', default='', help='JSON file describing the task')
    ap.add_argument('--batch', default='', help='JSONL file: one task (string or object) per line')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.classify_file:
        try:
            with open(a.classify_file, encoding='utf-8-sig') as f:
                task = json.load(f)
        except (OSError, ValueError) as e:
            # findings 3 and 10-18: a missing or malformed file is a clean error, never a traceback
            print('agent_invocation_controller: cannot read %s: %s' % (a.classify_file, e), file=sys.stderr)
            return 2
        r = classify(task)
        print(json.dumps(r, sort_keys=True) if a.json else '%s  escalate=%s  reasons=%s' % (r['tier'], r['escalate'], r['reasons']))
        return 0
    if a.classify is not None:                     # finding 1: '' is a task, not a missing argument
        try:
            task = json.loads(a.classify)
        except (ValueError, TypeError):
            task = a.classify
        r = classify(task)
        print(json.dumps(r, sort_keys=True) if a.json else '%s  escalate=%s  reasons=%s' % (r['tier'], r['escalate'], r['reasons']))
        return 0
    if a.batch:
        try:
            f = open(a.batch, encoding='utf-8-sig')
        except OSError as e:
            print('agent_invocation_controller: cannot read %s: %s' % (a.batch, e), file=sys.stderr)
            return 2
        with f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    task = json.loads(line)
                except (ValueError, TypeError):
                    task = line
                r = classify(task)
                print(json.dumps(r, sort_keys=True) if a.json else '%s  escalate=%s  reasons=%s' % (r['tier'], r['escalate'], r['reasons']))
        return 0
    print('agent_invocation_controller: choose --selftest, --classify, --classify-file or --batch (see --help)')
    return 2


if __name__ == '__main__':
    sys.exit(main())
