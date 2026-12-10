"""gain_cards.py - PHONE-GAIN-FEED (t_261208144406cfca17; the admin 12-08: why do the phones get small useless tasks): the
phones read the open GAIN research rows, one claim a card, and each answer goes back on its research row as a note.

REUSE-CHECKED: judge_audit_cards.py (the phone title and _task_id: the card exists only with its brief), lead_mastery.py
(phone_safe, aim_answer_of: a phone's answer), review_diff_cards.py (app_skips: a brief the phone app leaves aside).
card_refill.py, codex_confirm_cards.py and signal_rule_cards.py card our own tools or signals, never a research row.

    python -X utf8 -B tools/gain_cards.py [--apply] [--open N]     without --apply: says what it would post and note

GAIN-GOALS (engine 12-10, row t_2612031345525a339a; the admin 11:1xZ: "why are the free agents' tasks so short and useless"):
one card a study and a branch - BREAK (break the whole study's result with a written counter-case and its run) and ARM
(build one arm end to end) - each carrying the whole study, never one sub-minute card per claim (11:41Z the board held 26
"GAIN ...: <STUDY> claim k/n" cards while the studies sat untouched since 12-08). --claims posts the old claim cards.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

RS_BASE = 300000              # RS3nnnnn: this source's card ids
STATE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine_helper', 'state', 'gain_cards.json')
OPEN_CARDS = 60               # open gain cards at once: 23 phone seats, a card is minutes
SELF_SHARE = 0.10             # THE knob: self-check cards at most this share of the phone cards made in the last hour
DRY_AFTER_S = 900             # no gain card for 15 min = the feed is dry (or down): nothing to protect, so no cap
NO_CAP = 10 ** 6
MIX = os.path.join(os.path.dirname(STATE), 'phone_mix.json')    # [[time, 'gain'|'self', cards]] of the last hour
LIVE = False                  # set by a posting job; a test that calls the posting functions itself is never capped
CLAIM_CHARS = 700
GOAL_MODE = True              # GAIN-GOALS: one goal card per study and branch (--claims: the old one card per claim and ask)
GOAL_D = 6                    # a goal card's true difficulty (the phone seats are rated 7 since 12-10 11:50Z)
GOAL_CHARS = 24000            # the study text a goal card carries (the phone app takes 60,000 characters a brief)
GOAL_NOTE = 4000              # the characters of a goal answer noted on the study's row
GOAL_ASKS = (
    ('BREAK', 'BREAK the whole study. Find the claim whose failure breaks the result the study reports, and write the '
              'counter-case that breaks it: the market period, the coins, the setting or the data flaw (a look-ahead leak, '
              'a fee or funding left out, a pick made on the test weeks) where the result fails, and why. Then write its '
              'run: the exact script or command on our data that shows it, and the number that would refute the study'),
    ('ARM', 'BUILD ONE ARM of the study end to end. Pick the one arm most likely to add gain, and write it whole: the '
            'change as code (the file, the function and the formula), the control, the A/B run as a script or command '
            '(the coins, the weeks, the metric, the pass rule), and the result that would refute the arm'),
)
ASKS = (
    ('MAP', 'name the ONE file and function (or knob) of our engine this claim changes, and write the change as a formula'),
    ('CAUSAL', 'say what is known at the decision time and where this claim could read the future (a leak), with the guard'),
    ('ARM', 'write the A/B test: the arm, the control, the metric, the pass rule, and the result that refutes the claim'),
    ('BREAK', 'give the strongest reason this claim brings NO gain on our data, and the cheapest test that would show it'),
)


def claims(brief, size=CLAIM_CHARS):
    """the research text of a brief (after "## The judge's brief", else all of it) in pieces of whole sentences"""
    text = brief.split("## The judge's brief", 1)[-1]
    parts, cur = [], ''
    for s in re.split(r'(?<=[.;])\s+', ' '.join(text.split())):
        if cur and len(cur) + len(s) + 1 > size:
            parts.append(cur)
            cur = ''
        cur = (cur + ' ' + s).strip()
    return parts + ([cur] if cur else [])


def show(path):
    p = subprocess.run(['git', '-C', os.path.dirname(HERE), 'show', 'origin/master:' + path], capture_output=True, timeout=60)
    return p.stdout.decode('utf-8', 'replace') if p.returncode == 0 else ''


def signatures(brief, read=show, files=3, lines=14):
    """the def lines of the engine files the brief names, so a phone can point at a real function"""
    out = []
    for path in list(dict.fromkeys(re.findall(r'\b((?:studies|tools|compute|engines)/[\w/]+\.py)\b', brief))):
        defs = [ln.strip() for ln in read(path).splitlines() if re.match(r'(def|class) ', ln)][:lines]
        if defs:
            out.append('%s\n%s' % (path, '\n'.join('  ' + d[:110] for d in defs)))
        if len(out) >= files:
            break
    return '\n'.join(out)


def card_text(name, claim, i, n, ask, sigs):
    return ('# GAIN-CARD %s claim %d of %d\n\n'
            'WHY: the goal is more trading gain. Our engine searches indicator and exit settings on futures candles, picks one '
            'per slot and trades it. This is one claim of a study that may pick better.\n\n'
            'THE CLAIM:\n%s\n\n'
            'YOUR ONE JOB: %s.\n\n'
            '%s'
            'ANSWER (plain text, under 250 words): start with the line "GAIN: <one sentence>", then your reasoning, then '
            '"UNSURE: <what you could not check>". Use only the text above; never invent a file or a number.\n'
            % (name, i, n, claim, ask, ('FILES THE STUDY NAMES AND THEIR FUNCTIONS:\n%s\n\n' % sigs) if sigs else ''))


def title(n, name, i, total, key):
    return '[D3] RSI-CARD RS%06d Branch GAIN %s: %s claim %d/%d' % (RS_BASE + n, key, name, i, total)


def goal_study(brief, size=GOAL_CHARS):
    """the study's research text (after "## The judge's brief", else all of it), whole sentences up to size characters, and
    the characters left out (pure)"""
    text = ' '.join(brief.split("## The judge's brief", 1)[-1].split())
    if len(text) <= size:
        return text, 0
    cut = text[:size]
    end = max(cut.rfind('. '), cut.rfind('; '))
    cut = cut[:end + 1] if end > size // 2 else cut
    return cut, len(text) - len(cut)


def goal_text(name, study, left, branch, ask, sigs):
    return ('# GAIN-GOAL %s: %s\n\n'
            'WHY: the goal is more trading gain. Our engine searches indicator and exit settings on futures candles, picks one '
            'per slot and trades it. The study below claims it can pick better. It is given whole: work on the whole study, '
            'never one sentence of it.\n\n'
            'THE STUDY:\n%s%s\n\n'
            '%s'
            'YOUR GOAL (15 to 60 minutes of work: take the time, the study is long): %s.\n\n'
            'Work in these steps and write the result of each:\n'
            'STEP 1. List the claims that carry the study\'s result, numbered, one line each.\n'
            'STEP 2. %s\n'
            'STEP 3. Write the run as code: a script or a command, the files and functions it calls (only those named above '
            'or in the study), the coins and the weeks, and the number it prints.\n'
            'STEP 4. Say what result of that run proves you right and what result proves you wrong.\n\n'
            'ANSWER (plain text): start with the line "GAIN: <one sentence>", then STEP 1 to STEP 4, the run in a code block, '
            'then "UNSURE: <what you could not check>". Never invent a file, a function or a number.\n'
            % (branch, name, study, ('\n(the study goes on for %d more characters)' % left) if left else '',
               ('FILES THE STUDY NAMES AND THEIR FUNCTIONS:\n%s\n\n' % sigs) if sigs else '', ask,
               'Pick the claim whose failure breaks the study\'s result, and write the counter-case: where, when and why it fails.'
               if branch == 'BREAK' else 'Pick the one arm most likely to add gain and write it whole: the change, the control, '
               'the metric and the pass rule.'))


def goal_title(n, name, branch):
    return '[D%d] RSI-CARD RS%06d Branch GAIN %s: %s' % (GOAL_D, RS_BASE + n, branch, name)


def due_goals(st, rows):
    """[(key, row, branch, ask)] not yet carded: every study's BREAK first, then its ARM; the free lane's rows first"""
    out = []
    for i, r in enumerate(rows):
        for b, (bk, ask) in enumerate(GOAL_ASKS):
            key = '%s|GOAL|%s' % (r['id'], bk)
            if key not in st['seen']:
                out.append(((r.get('lane') == 'paid', b, i), (key, r, bk, ask)))
    return [x for _k, x in sorted(out, key=lambda p: p[0])]


def short_name(row_title):
    m = re.match(r'GAIN ([\w-]+)', row_title or '')
    return m.group(1) if m else 'STUDY'


def research_rows(h):
    """the open GAIN rows with a brief, the free lane's first. The paid ones follow: 4 free rows are ~240 cards, which the
    phones answer in under 2 h (measured 12-08: 58 in 25 min), and a claim read early helps its paid builder too"""
    out = []
    for lane in ('free', 'paid'):
        for st in ('todo', 'claimed', 'running'):
            got = (h.call('/api/v2/tasks?lane=%s&status=%s&q=GAIN&limit=100' % (lane, st)) or {}).get('tasks') or []
            out += [dict(t, lane=lane) for t in got if str(t.get('title') or '').startswith('GAIN ') and t.get('brief_rel')]
    return out


def due(st, rows, read_brief):
    """[(key, row, claim number, claims, claim text, ask key, ask, brief)] not yet carded: claim by claim, one ask at a time, so
    every study is mapped before any is argued twice"""
    all_ = []
    for r in rows:
        brief = read_brief(r['brief_rel'])
        parts = claims(brief) if brief else []
        for a, (ak, ask) in enumerate(ASKS):
            for i, part in enumerate(parts, 1):
                key = '%s|%d|%s' % (r['id'], i, ak)
                if key not in st['seen']:
                    all_.append(((r.get('lane') == 'paid', a, i), (key, r, i, len(parts), part, ak, ask, brief)))
    return [x for _k, x in sorted(all_, key=lambda p: p[0])]


def harvest(st, h, apply, log=print):
    """each answered card -> one note on its research row"""
    import lead_mastery as LM
    noted = 0
    for tid, c in list(st['open'].items()):
        try:
            task = (h.call('/api/v2/tasks/' + tid) or {}).get('task') or {}
            if task.get('status') in LM.AIM_OPEN and not task.get('evidence'):
                continue
            ans = (LM.aim_answer_of(task, h) or '').strip()
            if ans and apply and c.get('goal'):
                h.call('/api/v2/tasks/%s/update' % c['row'], {'note': 'PHONE-GAIN %s GOAL (card %s, the whole study):\n%s'
                                                              % (c['goal'], tid, ans[:GOAL_NOTE])})
            elif ans and apply:
                h.call('/api/v2/tasks/%s/update' % c['row'], {'note': 'PHONE-GAIN %s claim %d (card %s):\n%s'
                                                              % (c['ask'], c['claim'], tid, ans[:1800])})
        except Exception as e:                                      # noqa: BLE001 - unread or unnoted: the next pass
            log('gain_cards: %s not noted (%s)' % (tid, type(e).__name__))
            continue
        if apply:
            del st['open'][tid]
        noted += bool(ans)
    return noted


def post(st, h, rows, apply, read_brief, now, cap=OPEN_CARDS, log=print, sig_fn=signatures, posted=lambda: None):
    import judge_audit_cards as J
    import lead_mastery as LM
    import review_diff_cards as R
    made, sigs = 0, {}
    if GOAL_MODE:
        return post_goals(st, h, rows, apply, read_brief, now, cap, log, sig_fn, posted)
    for key, row, i, total, part, ak, ask, brief in due(st, rows, read_brief):
        if len(st['open']) + (0 if apply else made) >= cap:
            break
        name = short_name(row.get('title'))
        if row['id'] not in sigs:
            sigs[row['id']] = sig_fn(brief)
        body = LM.phone_safe(card_text(name, part, i, total, ask, sigs[row['id']]))
        head = title(st['n'] + 1, name, i, total, ak)
        if R.app_skips(body):
            st['seen'][key] = 'the phone app would leave this brief for a laptop'
            continue
        if not apply:
            log('DRY %s (%d chars)' % (head, len(body)))
            made += 1
            continue
        rel = (h.call('/api/artifacts', {'slug': 'gain-%s' % re.sub(r'\W', '', key)[-24:].lower(), 'type': 'brief', 'ext': 'md',
                                         'history': False, 'title': head, 'body': body}) or {}).get('rel')
        tid = J._task_id(h, head, rel)
        if not tid:
            log('gain_cards: the hub made no card for %s' % key)
            break
        st['n'] += 1
        st['seen'][key] = tid
        st['open'][tid] = {'row': row['id'], 'claim': i, 'ask': ak, 'at': R.now_iso(now)}
        made += 1
        posted()                                                  # a killed pass never posts the same claim again
    return made


def post_goals(st, h, rows, apply, read_brief, now, cap=OPEN_CARDS, log=print, sig_fn=signatures, posted=lambda: None):
    """GAIN-GOALS: one card a study and a branch, the whole study on it"""
    import judge_audit_cards as J
    import lead_mastery as LM
    import review_diff_cards as R
    made, briefs = 0, {}
    for key, row, branch, ask in due_goals(st, rows):
        if len(st['open']) + (0 if apply else made) >= cap:
            break
        if row['id'] not in briefs:
            brief = read_brief(row['brief_rel'])
            briefs[row['id']] = (brief, sig_fn(brief) if brief else '')
        brief, sigs = briefs[row['id']]
        study, left = goal_study(brief) if brief else ('', 0)
        if not study.strip():
            st['seen'][key] = 'the brief has no study text'
            continue
        name = short_name(row.get('title'))
        body = LM.phone_safe(goal_text(name, study, left, branch, ask, sigs))
        head = goal_title(st['n'] + 1, name, branch)
        if R.app_skips(body):
            st['seen'][key] = 'the phone app would leave this brief for a laptop'
            continue
        if not apply:
            log('DRY %s (%d chars)' % (head, len(body)))
            made += 1
            continue
        rel = (h.call('/api/artifacts', {'slug': 'gain-goal-%s' % re.sub(r'\W', '', key)[-24:].lower(), 'type': 'brief',
                                         'ext': 'md', 'history': False, 'title': head, 'body': body}) or {}).get('rel')
        tid = J._task_id(h, head, rel)
        if not tid:
            log('gain_cards: the hub made no card for %s' % key)
            break
        st['n'] += 1
        st['seen'][key] = tid
        st['open'][tid] = {'row': row['id'], 'goal': branch, 'ask': branch, 'claim': 0, 'at': R.now_iso(now)}
        made += 1
        posted()
    return made


def made_last_hour(now=None, path=None):
    """[[time, kind, cards]] of the last 60 minutes; an unreadable ledger is empty (then the feed reads dry: no cap)"""
    now = time.time() if now is None else now
    try:
        with open(path or MIX, encoding='utf-8') as f:
            return [e for e in json.load(f) if now - 3600 < e[0] <= now + 60]
    except (OSError, ValueError, TypeError, IndexError):
        return []


def count(kind, n, now=None, path=None):
    """note n phone cards of a kind ('gain' or 'self'); one writer at a time"""
    if not n:
        return
    import card_source as CS
    path = path or MIX
    os.makedirs(os.path.dirname(path), exist_ok=True)
    now = time.time() if now is None else now
    with CS.file_lock(path):
        rows = made_last_hour(now, path) + [[now, kind, int(n)]]
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(rows, f)
        os.replace(path + '.tmp', path)


def totals(now=None, path=None):
    rows = made_last_hour(now, path)
    return tuple(sum(e[2] for e in rows if e[1] == k) for k in ('gain', 'self'))


def self_room(now=None, path=None):
    """how many self-check cards may still be made: they stay at most SELF_SHARE of all phone cards of the last hour,
    while the gain feed is live. A dry feed never holds them: idle phones are worse than a self-check."""
    now = time.time() if now is None else now
    if not any(e[1] == 'gain' and e[0] > now - DRY_AFTER_S for e in made_last_hour(now, path)):
        return NO_CAP
    gain, own = totals(now, path)
    return max(0, int(gain * SELF_SHARE / (1 - SELF_SHARE) + 1e-9) - own)


def capped(run, cap, dry=False):
    """one self-check posting pass held to the room: run(cap) -> cards made, or (cards made, ...); counts them"""
    if dry or not LIVE:
        return run(cap)
    made = run(min(cap, self_room()))
    count('self', made[0] if isinstance(made, tuple) else made)
    return made


def room_for_one():
    """a refute card, asked from inside a harvest: False when it would break the cap (the caller then notes the find at once)"""
    if not LIVE:
        return True
    if self_room() < 1:
        return False
    count('self', 1)
    return True


def load(path):
    try:
        with open(path, encoding='utf-8') as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    return {'n': st.get('n', 0), 'seen': st.get('seen', {}), 'open': st.get('open', {})}


def save(st, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(st, f)
    os.replace(path + '.tmp', path)


def main(argv=None, h=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--open', type=int, default=OPEN_CARDS)
    ap.add_argument('--state', default=STATE)
    ap.add_argument('--mix', default=MIX)
    ap.add_argument('--claims', action='store_true', help='the old cards: one a claim and an ask')
    a = ap.parse_args(argv)
    if a.claims:
        global GOAL_MODE
        GOAL_MODE = False
    if h is None:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        h = cc.Hub('engine_helper')

    def read_brief(rel):
        return str((h.call('/api/artifacts/read?rel=' + rel) or {}).get('body') or '')

    st = load(a.state)
    noted = harvest(st, h, a.apply)
    rows = research_rows(h)
    def posted():
        save(st, a.state)
        count('gain', 1, path=a.mix)

    made = post(st, h, rows, a.apply, read_brief, time.time(), cap=a.open, posted=posted)
    if a.apply:
        save(st, a.state)
    print('gain_cards: %s %d card(s), %d answer(s) noted, %d open, %d research row(s)'
          % ('posted' if a.apply else 'would post', made, noted, len(st['open']), len(rows)))
    print('phone cards in the last hour: gain %d, self-check %d' % totals(path=a.mix))
    return 0


if __name__ == '__main__':
    sys.exit(main())
