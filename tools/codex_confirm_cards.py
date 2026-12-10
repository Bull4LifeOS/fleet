#!/usr/bin/env python3
"""codex_confirm_cards.py - CODEX-CONFIRM-CARDS: ONE phone card per finding of an unanswered CODEX-VERIFY FAIL.

Why (engine 12-02 22:2xZ, row t_2612022225159dc984): the phone seats read GREEN in 22 % of the readings of 7 days because no card
was open, while every CODEX-VERIFY FAIL carries several findings that builders spend paid time on, and some are false (the phone
review claims measured 37 % precision). A finding is a gain-tied question a phone can answer: "does it hold in the code at the
judged sha?", with a verbatim QUOTE the quote judge (lead_mastery.aim_judge) can check. A credited verdict lands as ONE note where
the builder reads it, so the builder starts from checked findings.

    python -X utf8 -B tools/codex_confirm_cards.py --apply [--dry]   one pass: post the new cards, then harvest the answers
    python -X utf8 -B tools/codex_confirm_cards.py --selftest

DECIDED (engine_helper 12-02): a SIBLING of review_diff_cards.py that imports its card posting, state and judge helpers and
codex_answer_rows.py's verifier-note parsers and its answered rule, never a second copy of them; review_diff_cards.main calls
this pass after its own, so the one job that already runs review_diff_cards --apply carries it (no new job, no jobs.json edit).
Its cards are RSI-CARD RS7nnnnn (RS6 is the review cards, RS99/RS1 the study cards): the phone app's own title rule.

WHICH FAIL: the verifier's newest record per row (lead_queue.codex_records) that is a FAIL younger than 72 h, whose row's newest
CODEX-VERIFY note is that FAIL, and that is not answered by codex_answer_rows.answer_after - read WITHOUT this tool's cousin's own
'CODEX-ANSWER filed' marker (that marker means a builder row exists, which is where the verdict is wanted, not an answer) - and
whose CODEX-ANSWER row, when one exists, is not closed. A finding line without a file:line gets no card.
THE CARD: the finding line and the cited file at the judged sha (git show <sha>:<file> in the lander's bare origin, read only),
25 lines either side of the cited line. Answer form: ANSWER: HOLDS or FALSE and why, QUOTE: S1 | one whole source line.
THE NOTE: 'PHONE-CONFIRM <HOLDS|FALSE> <file:line> QUOTE: <line>' on the CODEX-ANSWER row of that FAIL when one exists, else on the
landed row. An uncredited answer, NONE, or an answer that names neither HOLDS nor FALSE writes nothing.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import codex_answer_rows as CA  # noqa: E402
import review_diff_cards as R  # noqa: E402
import card_source as CS  # noqa: E402

HOME = os.path.expanduser('~')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'codex_confirm_cards.json')
LOG = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'codex_confirm_cards_judged.jsonl')
RS_BASE = 700000              # RS7nnnnn: this source's card ids
WINDOW_S = 72 * 3600          # a FAIL this old or older is not carded: it is not younger than the window
AROUND = 25                   # source lines either side of the cited line
PER_PASS = 6                  # new cards a pass at most
OPEN_MAX = 30                 # cards waiting unjudged at most
READ_MAX = 12                 # row reads a pass at most (each is a hub call)
TRIES_MAX = 3                 # a source git could not give is asked again this often, then left
CLOSED = ('done', 'void', 'closed', 'cancelled')
VERDICT_RX = re.compile(r'^\W*(HOLDS|FALSE)\b', re.I)
QUESTION = ('Does this finding hold in the code below? Answer HOLDS or FALSE, then QUOTE one whole line of the source that '
            'shows it')


def rs_id(n):
    return 'RS%06d' % (RS_BASE + int(n))


def title_of(n, row, file, line):
    return '[D3] RSI-CARD %s Branch CODEX-CONFIRM: %s %s:%s' % (rs_id(n), row, os.path.basename(file), line)


def load_state(path=None):
    st = R.load_state(path or STATE)
    st.setdefault('tries', {})
    return st


def findings_of(findings):
    """[(index, finding line, file, line number)] of the finding lines that name a repo file:line (pure); a web/bot file, an
    absolute or parent path and a line that names no file get no card"""
    out = []
    for i, f in enumerate(findings or []):
        m = CA.FILE_LINE_RX.search(str(f))
        if not m:
            continue
        path = m.group(1).replace('\\', '/')
        if path.startswith('/') or '..' in path.split('/') or ':' in path or R.SKIP_RX.search(path):
            continue
        out.append((i, re.sub(r'\s+', ' ', str(f)).strip()[:400], path, int(m.group(2))))
    return out


def git_show(sha, path, origin=None):
    """the file's text at the sha from the lander's bare origin (read only), None when git cannot give it"""
    r = subprocess.run(['git', '--git-dir', R.ORIGIN if origin is None else origin, 'show', '%s:%s' % (sha, path)],
                       capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=60)
    return r.stdout if r.returncode == 0 else None


def at_epoch(txt):
    """the epoch second of a hub stamp, its UTC offset honoured (pure; None when unreadable)"""
    import datetime
    try:
        dt = datetime.datetime.fromisoformat(str(txt).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return (dt if dt.tzinfo else dt.replace(tzinfo=datetime.timezone.utc)).timestamp()


def own_files(sha, landed, origin=None):
    """CONFIRM-CARD-SCOPE (engine_helper 12-02, row t_261202233600e70af9): the files the judged row's OWN commits changed - the
    non-merge commits on the first-parent line of its READY, back to where it left master - as a set, None when git cannot give
    it. The base is the master the lander merged into (<merge>^1) when the row landed this very sha as a merge; else the master side
    of the READY's own merge of master (<sha>^2, the lander's 'merge origin/master into the branch'); else master. A READY that
    is only a merge of master into someone's branch holds no commit of its own: its set is empty, so a FAIL on a lander merge's
    diff (measured 23:02Z: RS700013 on tools/codex_verify.py:707, code the row never touched) makes no card. A fast-forwarded
    plain tip has no base to count from: None (asked again, then left)."""
    def git(*a):
        return subprocess.run(['git', '--git-dir', R.ORIGIN if origin is None else origin] + list(a), capture_output=True,
                              text=True, encoding='utf-8', errors='replace', timeout=60)
    if not str(sha or '').strip():
        return None                                   # no commit judged: no range ('master..' would read as HEAD)
    base = None
    if landed and len(landed) >= 3 and landed[1] and landed[2] and CA.same_sha(landed[1], sha):
        if CA.same_sha(landed[2], sha):
            p2 = git('rev-parse', '--verify', '-q', '%s^2' % sha)
            if p2.returncode != 0:
                return None                                   # a fast-forwarded plain tip: no merge parent to count from
            base = p2.stdout.strip()
        else:
            base = '%s^1' % landed[2]
    if base is None:
        p2 = git('rev-parse', '--verify', '-q', '%s^2' % sha)
        base = p2.stdout.strip() if p2.returncode == 0 else 'master'
    r = git('log', '--first-parent', '--no-merges', '--name-only', '--format=', '%s..%s' % (base, sha))
    if r.returncode != 0:
        return None
    return {ln.strip().replace('\\', '/') for ln in r.stdout.splitlines() if ln.strip()}


def excerpt(text, line, around=AROUND):
    """(first line number, the lines around the cited line) (pure)"""
    lines = str(text or '').splitlines()
    if not lines:
        return 1, ''
    if line > len(lines):
        return len(lines), ''              # a cited line past the end: no line number beyond EOF, no excerpt
    a = max(1, line - around)
    b = min(len(lines), line + around)
    return a, '\n'.join(lines[a - 1:b])


def card_body(finding, file, line, sha, a, src, csha=None, extra=''):
    text = (
        '# CODEX-CONFIRM-CARD (%s:%s)\n\n'
        'WHY: engine leads a fleet of AI agents. A code reviewer wrote the FINDING below about our code. Builders spend hours on '
        'findings, and some are false. You read the code and say whether it holds. Your answer is used only when it quotes a line '
        'of the source: a code judge checks the QUOTE word for word.\n\n'
        'THE FINDING: %s\n\n'
        'THE QUESTION: %s.\n\n'
        'WHERE: the source below is %s as of the judged commit, from its line %d on. The finding cites line %d, which is line %d '
        'of the source below.\n\n'
        'ANSWER IN THIS FORM (plain text, under 150 words):\n'
        'ANSWER: HOLDS or FALSE, then one line saying why\n'
        'QUOTE: S1 | <one whole line copied word for word from the SOURCE below; at least 8 words or 40 characters>\n'
        'RULE: an answer with no QUOTE line, or with a QUOTE that is not word for word in the SOURCE, earns nothing. FALSE is a good '
        'answer when the code does not do what the finding says.\n\n'
        '---- SOURCE TEXT S1 (%s from line %d) ----\n' % (file, line, finding, QUESTION, file, a, line, line - a + 1, file, a) + src)
    text = CS.assemble(text, extra)
    if not any(w in text.lower() for w in R.REPO_WORDS):
        return CS.finalize(text, csha)
    import lead_mastery as LM
    return CS.finalize(LM.phone_safe(text), csha)


def judge(ans, brief):
    """the verdict of one answer against the sources its card carried (S1, S2, S3); SEEN lines are ignored"""
    import lead_mastery as LM
    srcs = CS.sources_plain(brief)
    if not srcs.get('S1', '').strip():
        return {'credited': False, 'why': ['the source the card carried cannot be read'], 'answer': '', 'quote': ''}
    return LM.aim_judge(CS.strip_seen(ans), srcs)


def post_card(st, h, rid, key, fail, finding, file, line, src, a, now, dry=False, log=print):
    """one card for one finding -> the task id, or '' (dry, unpostable or the hub made none)"""
    n = st['n'] + 1
    title = title_of(n, rid, file, line)
    if dry:
        log('DRY %s <- %s (%d chars of source)' % (title, finding[:80], len(src)))
        return ''
    csha, extra = CS.for_source(file, line, src, fail['sha'], CS.room_for(card_body(finding, file, line, fail['sha'], a, src), ''))
    body = card_body(finding, file, line, fail['sha'], a, src, csha=csha, extra=extra)
    if R.app_skips(body):
        st['seen'][key] = 'the phone app would leave this brief for a laptop'
        log('codex_confirm_cards: %s %s:%s: the phone app would leave this brief for a laptop: not posted' % (rid, file, line))
        return ''
    slug = 'ccc-%s-%s' % (str(rid)[-14:], hashlib.sha1(key.encode()).hexdigest()[:8])
    rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': title,
                                     'body': body}) or {}).get('rel')
    tid = ((h.call('/api/v2/tasks', {'title': title, 'fleet': 'engine', 'lane': 'free', 'kind': 'research', 'brief_rel': rel,
                                     'difficulty': 3, 'stale_after_h': 12}, tries=1, timeout=60) or {}).get('task') or {}).get('id') \
        if rel else None
    if tid is None or tid == '':
        log('codex_confirm_cards: the hub made no card for %s %s:%s' % (rid, file, line))
        return ''
    st['n'] = n                                       # only a posted card spends its RSI-CARD number
    st['seen'][key] = tid
    st['cards'][tid] = {'row': rid, 'fail_at': fail['at'], 'sha': fail['sha'], 'file': file, 'line': line,
                        'at': R.now_iso(now), 'title': title}
    log('codex_confirm_cards: posted %s %s' % (tid, title))
    return tid


def fail_records(records, now, window_s=WINDOW_S):
    """{row: its newest verifier record} of the FAIL records younger than the window (pure); a row whose newest record is no FAIL is out"""
    newest = {}
    for r in records or []:
        if not isinstance(r, dict):
            continue
        rid = '' if r.get('row') is None else str(r.get('row'))
        if rid and (rid not in newest or (at_epoch(r.get('at')) or 0) > (at_epoch(newest[rid].get('at')) or 0)):
            newest[rid] = r
    return {rid: r for rid, r in newest.items()
            if str(r.get('verdict') or '').upper() == 'FAIL' and 0 <= now - (at_epoch(r.get('at')) or 0) < window_s}


def answer_row_of(rid, tasks):
    """the open or closed CODEX-ANSWER row of this landed row on the board, {} when none (pure): its title names the row"""
    best = {}
    for t in tasks or []:
        title = CA.TAG_RX.sub('', str((t or {}).get('title') or ''))
        head = CA.PREFIX + str(rid)
        if not title.startswith(head):
            continue
        rest = title[len(head):]
        if rest and rest[0].isalnum():
            continue                       # '1' must not match the row meant for '10': a boundary ends the id
        if not best or (at_epoch(t.get('created_at')) or 0) > (at_epoch(best.get('created_at')) or 0):
            best = t
    return best


def unanswered(notes, n, sha, rid, tasks):
    """'' when the FAIL stands unanswered, else why it is answered (pure): the answered rule of codex_answer_rows, read without the
    marker that only says a CODEX-ANSWER row exists, and a closed CODEX-ANSWER row is an answer"""
    plain = [x for x in notes if not x['note'].lstrip().startswith(CA.MARK)]
    why = CA.answer_after(plain, n['at'], sha, rid, None)
    if why:
        return why
    ar = answer_row_of(rid, tasks)
    fa = at_epoch(n['at'])
    if ar and fa is not None and str(ar.get('status') or '') in CLOSED and (at_epoch(ar.get('created_at')) or 0) > fa:
        return 'its CODEX-ANSWER row %s is %s' % (ar.get('id'), ar.get('status'))
    return ''


def post_pass(st, h, tasks, records, now, cap=PER_PASS, dry=False, get=None, show=git_show, own=own_files, log=print):
    """card each finding of each unanswered FAIL (at most cap new cards, OPEN_MAX unjudged, READ_MAX row reads) -> cards posted"""
    made, reads = 0, 0
    cap = min(cap, OPEN_MAX - R.open_cards(st))
    get = get or (lambda rid: CA.read_task(h, rid))
    fails = fail_records(records, now)
    for rid in sorted(fails, key=lambda i: at_epoch(fails[i].get('at')) or 0, reverse=True):
        if made >= cap or reads >= READ_MAX:
            break
        rec = fails[rid]
        fkey = CA.fail_key(rid, rec)
        if st['seen'].get('F ' + fkey):
            continue
        reads += 1
        try:
            full = get(rid) or {}
        except Exception as e:                                          # noqa: BLE001 - unread is asked again next pass
            log('codex_confirm_cards: %s unread (%s)' % (rid, type(e).__name__))
            continue
        if not isinstance(full, dict) or not full:
            log('codex_confirm_cards: %s unread (empty read)' % rid)    # no record is no verdict: ask again next pass
            continue
        notes = CA.notes_of(full)
        n, v = CA.newest_verdict(notes)
        if not v or v[1] != 'FAIL':
            st['seen']['F ' + fkey] = 'the newest CODEX-VERIFY note is %s' % (v[1] if v else 'missing')
            continue
        _model, _verdict, vsha, findings = v
        fail = {'at': n['at'], 'sha': vsha or str(rec.get('sha') or '')}
        why = unanswered(notes, n, fail['sha'], rid, tasks)
        if why:
            st['seen']['F ' + fkey] = 'answered: ' + why[:120]
            continue
        try:
            mine = own(fail['sha'], CA.landed_of(notes))
        except Exception:                                               # noqa: BLE001 - git trouble is asked again
            mine = None
        if mine is None:
            tk = 'F ' + fkey + ' scope'
            st['tries'][tk] = int(st['tries'].get(tk) or 0) + 1
            if st['tries'][tk] >= TRIES_MAX:
                st['seen']['F ' + fkey] = 'git could not give the row\'s own range of %s' % fail['sha'][:12]
            log('codex_confirm_cards: %s: git gave no own range for %s: next pass' % (rid, fail['sha'][:12]))
            continue
        if not mine:
            st['seen']['F ' + fkey] = 'no card: the judged range holds no non-merge commit of its own (a merge-only READY)'
            log('codex_confirm_cards: %s: no card, the judged %s holds no commit of its own (merge only)' % (rid, fail['sha'][:12]))
            continue
        todo, complete = findings_of(findings), True
        outside = [t for t in todo if t[2] not in mine]
        if outside:
            log('codex_confirm_cards: %s: %d finding(s) outside the row\'s own change, no card: %s'
                % (rid, len(outside), ', '.join(sorted({t[2] for t in outside}))[:160]))
        todo = [t for t in todo if t[2] in mine]
        for idx, finding, file, line in todo:
            key = '%s|%s|%d' % (fkey, fail['sha'][:12], idx)
            if key in st['seen']:
                continue
            if made >= cap:
                complete = False
                break
            try:
                text = show(fail['sha'], file)
            except Exception:                                           # noqa: BLE001 - git trouble is asked again
                text = None
            if text is None:
                st['tries'][key] = int(st['tries'].get(key) or 0) + 1
                if st['tries'][key] >= TRIES_MAX:
                    st['seen'][key] = 'git could not give %s at %s' % (file, fail['sha'][:12])
                else:
                    complete = False
                log('codex_confirm_cards: git gave no %s at %s for %s: next pass' % (file, fail['sha'][:12], rid))
                continue
            a, src = excerpt(text, line)
            if not src.strip():
                st['seen'][key] = 'the cited line is past the end of %s' % file
                continue
            res = post_card(st, h, rid, key, fail, finding, file, line, src, a, now, dry=dry, log=log)
            if dry or res != '':
                made += 1
            else:
                complete = False
        if complete and not dry:
            st['seen']['F ' + fkey] = 'carded %d finding(s)' % len(todo)
    return made


def target_row(c, tasks):
    """where the verdict note goes (pure): the CODEX-ANSWER row of this FAIL when one exists, else the landed row"""
    ar = answer_row_of(c['row'], tasks)
    aid = ar.get('id')
    return str(aid) if aid is not None and aid != '' else c['row']


def harvest(st, h, tasks, log=print, dry=False, now=None):
    """judge each card that has an answer; a credited HOLDS or FALSE is ONE note -> {'judged', 'credited', 'noted'}"""
    import lead_mastery as LM
    out = {'judged': 0, 'credited': 0, 'noted': 0}
    for tid, c in list(st['cards'].items()):
        if tid in st['judged']:
            continue
        try:
            task = (h.call('/api/v2/tasks/' + tid) or {}).get('task') or {}
        except Exception as e:                                          # noqa: BLE001
            if not LM.aim_gone(e):
                log('codex_confirm_cards: %s unread (%s)' % (tid, type(e).__name__))
                continue
            task = {}
        status = str(task.get('status') or '') if task else 'gone'
        if not status or (status in LM.AIM_OPEN and not task.get('evidence')):
            continue
        try:
            ans = LM.aim_answer_of(task, h)
        except Exception as e:                                          # noqa: BLE001
            if not LM.aim_gone(e):
                log('codex_confirm_cards: %s answer unread (%s)' % (tid, type(e).__name__))
                continue
            ans = ''
        if ans:
            try:
                brief = str((h.call('/api/artifacts/read?rel=' + str(task.get('brief_rel') or '')) or {}).get('body') or '')
            except Exception as e:                                      # noqa: BLE001 - the brief is gone: source unreadable,
                log('codex_confirm_cards: %s source unreadable (%s)' % (tid, type(e).__name__))   # asked again next pass
                continue
            v = judge(ans, brief)
        elif status in LM.AIM_OPEN:
            continue                # still open: no final answer yet, never judged as closed-with-none
        else:
            v = {'credited': False, 'why': ['the card closed (%s) with no answer' % status], 'answer': '', 'quote': ''}
        word = VERDICT_RX.match(str(v.get('answer') or ''))
        out['judged'] += 1
        out['credited'] += bool(v['credited'])
        log('codex_confirm_cards: %s %s %s %s:%s%s' % (tid, 'CREDITED' if v['credited'] else 'NOT CREDITED', c['row'], c['file'], c['line'],
                                                    '' if v['credited'] else ' - ' + '; '.join(v['why'][:2])))
        if dry:
            continue
        j = {'at': R.now_iso(now), 'row': c['row'], 'credited': bool(v['credited']), 'why': v['why'][:3]}
        if v['credited'] and word:
            to = target_row(c, tasks)
            note = 'PHONE-CONFIRM %s %s:%s QUOTE: %s' % (word.group(1).upper(), c['file'], c['line'], str(v['quote'])[:400])
            h.call('/api/v2/tasks/%s/update' % to, {'note': note})
            j.update({'verdict': word.group(1).upper(), 'noted_on': to, 'note': note})
            out['noted'] += 1
        st['judged'][tid] = j
        try:
            with open(LOG, 'a', encoding='utf-8') as f:
                f.write(json.dumps(dict(j, card=tid), ensure_ascii=False) + '\n')
        except OSError:
            pass
    return out


def apply_pass(h, dry=False, log=print, cap=None):
    """one pass on the live board and records -> (cards posted, harvest dict); never raises (the caller's own pass goes on).
    A pass that could not run returns (cards posted so far, {'failed': <exc type>}): never a silent (0, {})"""
    made, out = 0, {}
    try:
        import lead_queue as LQ
        tasks, _src = CA.board_copy()
        if tasks is None:
            raise RuntimeError('the board was not read (%s)' % _src)
        st, now = load_state(), time.time()
        made = post_pass(st, h, tasks or [], LQ.codex_records(), now, dry=dry, log=log, **({} if cap is None else {'cap': cap}))
        if not dry:
            R.save_state(st, STATE)      # bank the posted cards before harvest can fail
        out = harvest(st, h, tasks or [], log=log, dry=dry)
        if not dry:
            R.save_state(st, STATE)
        try:                                                            # the summary is not the pass: a log that raises
            log('codex_confirm_cards: %s %d card(s); %d answer(s) judged, %d credited, %d noted'
                % ('would post' if dry else 'posted', made, out.get('judged', 0), out.get('credited', 0), out.get('noted', 0)))
        except Exception:                                               # noqa: BLE001 - never discards the cards or the harvest
            pass
        return made, out
    except Exception as e:                                              # noqa: BLE001 - this pass never stops review_diff_cards
        try:
            log('codex_confirm_cards: pass failed (%s: %s)' % (type(e).__name__, str(e)[:160]))
        except Exception:                                               # noqa: BLE001 - a broken log never breaks the caller's pass
            pass
        return made, {'failed': type(e).__name__}


def selftest():
    import subprocess as sp
    r = sp.run([sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', os.path.join(HERE, 'test_codex_confirm_cards.py')],
               capture_output=True, text=True)
    print(r.stdout[-600:])
    return r.returncode


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--apply' not in argv and '--dry' not in argv:
        print(__doc__)
        return 0
    import gain_cards                                                  # PHONE-GAIN-FEED: self-check cards at most a tenth
    dry = '--dry' in argv
    res = gain_cards.capped(lambda c: apply_pass(R.hub(), dry=dry, cap=c), PER_PASS, dry)
    return 1 if isinstance(res, tuple) and isinstance(res[1], dict) and res[1].get('failed') else 0


if __name__ == '__main__':
    import gain_cards
    gain_cards.LIVE = '--selftest' not in sys.argv                # the live job: self-check cards held to the cap
    sys.exit(main(sys.argv[1:]))
