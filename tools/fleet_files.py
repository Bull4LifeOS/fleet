#!/usr/bin/env python
"""fleet_files.py - the shape of the fleet's files in the Command Center, shared by the runner (room_runner.py, from the
kit) and engine (tools/fleet_queue.py), so both write them the same way (engine, 2026-10-14).

A file the app reads must stay under 400,000 characters (site 10-14: the reader's one-document door gives a page at
most that much of one document). So engine/current/fleet/done-r<N>.md keeps the newest DONE_FULL closed tasks whole
(answer, summary) in "tasks", and every older one as a slim row in "older" (id, title, line, verdict, model, at, run,
agent, room): enough to never queue it again, to count it and to say which slot closed it in which room (FLEET-NAMES,
engine_helper 10-20: a slot's role is read from the rooms it closes in), never the answer's text. And queue-r<N>.md holds
only open tasks.
"""
import json
from datetime import datetime, timezone

DONE_FULL = 60                  # closed tasks kept whole (answer <= 4000 + summary <= 600 characters each)
OLDER_KEPT = 1500               # slim rows kept after them
FULL_FLOOR = 20                 # whole rows kept before any slim row is dropped (the orchestrator reads answers every 10 minutes)
LIMIT = 400000                  # what the app's reader reads of one document
SLIM = ('id', 'title', 'line', 'verdict', 'model', 'at', 'run', 'why', 'end',   # why, end: a SPENT row's reason (room_runner.spent_reason)
        'agent', 'room')                                                        # agent, room: who closed it, in which room (FLEET-NAMES)


def _at_ts(v):
    """an 'at' value as an epoch second for ordering: ISO strings parse (offsets honored, AUDIT-FIX
    t_26121009194418145f F7/F8 - lexical order put 01:00-05:00 after 05:30Z); a bare number is epoch
    seconds; anything unparseable (or missing) is the oldest (-inf)"""
    if isinstance(v, (int, float)):
        return float(v) if v == v and abs(v) != float('inf') else float('-inf')
    if not isinstance(v, str) or not v.strip():
        return float('-inf')
    s = v.strip()
    try:
        dt = datetime.fromisoformat(s[:-1] + '+00:00' if s.endswith(('Z', 'z')) else s)
    except ValueError:
        return float('-inf')
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.timestamp()


def _newest_key(r):
    """(when, id as text): newest first by instant, id text breaking ties (mixed-type ids never compare raw)"""
    return (_at_ts(r.get('at')), str(r.get('id')))


def trim_done(rows, older=()):
    """(tasks, older): the newest DONE_FULL rows whole, the rest slim, newest first; a row is never in both"""
    by = {}
    for r in list(older) + list(rows):                                          # a whole row wins over a slim one
        if isinstance(r, dict) and r.get('id'):
            by[r['id']] = dict(by.get(r['id'], {}), **r)
    ordered = sorted(by.values(), key=_newest_key, reverse=True)
    full = [r for r in ordered if 'answer' in r or 'summary' in r][:DONE_FULL]
    keep = {r['id'] for r in full}
    slim = [{k: r.get(k) for k in SLIM if r.get(k) is not None} for r in ordered if r['id'] not in keep][:OLDER_KEPT]
    return [r for r in ordered if r['id'] in keep], slim   # AUDIT-FIX (t_26121009194418145f F5): whole rows keep the newest-first order, not id order


def done_body(runner, room, at, rows, older=()):
    """the done file's body (b4l.fleet_done/1), cut to what the app's reader reads whole"""
    full, slim = trim_done(rows, older)
    body = {'schema': 'b4l.fleet_done/1', 'runner': str(runner), 'room': room, 'at': at, 'tasks': full, 'older': slim}
    def slim_oldest():
        last = min(body['tasks'], key=_newest_key)   # the oldest whole row, by instant not lexically
        body['tasks'] = [r for r in body['tasks'] if r['id'] != last['id']]
        body['older'] = body['older'] + [{k: last.get(k) for k in SLIM if last.get(k) is not None}]
        # AUDIT-FIX (t_26121009194418145f F6/F9-F18): keep older newest-first after the append - a demoted
        # row is newer than the slim tail, and the tail cuts below must drop the OLDEST slim rows, never
        # the just-demoted ones (they would be re-queued)
        body['older'].sort(key=_newest_key, reverse=True)
    # 11-02: the slim rows are what keeps a closed card from being queued again, so they go LAST. Before, they went first:
    # research answers of up to 14,600 characters filled the document and runner 0's done file kept 1 slim row of 99
    while len(json.dumps(body, ensure_ascii=False)) > LIMIT and (body['tasks'] or body['older']):
        if len(body['tasks']) > FULL_FLOOR:                                     # the oldest whole rows become slim first
            slim_oldest()
        elif len(body['older']) > 100:                                         # then the oldest slim rows go
            body['older'] = body['older'][:-100]
        elif body['tasks']:
            slim_oldest()
        else:
            body['older'] = body['older'][:-1]
    return body


def closed_rows(body):
    """every closed task a done file knows, whole or slim: {id: row}"""
    out = {}
    for r in list((body or {}).get('older') or []) + list((body or {}).get('tasks') or []):
        if isinstance(r, dict) and r.get('id'):
            out[r['id']] = r
    return out


def selftest():
    import time
    n = [0, 0]

    def check(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    rows = [{'id': 'T%04d' % i, 'title': 'question %d' % i, 'line': 'A4', 'verdict': 'PASS', 'model': 'm',
             'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(1.79e9 + i * 60)), 'answer': 'ANSWER: x' + 'y' * 3990, 'summary': 's' * 600}
            for i in range(200)]
    body = done_body('0', 'fetch', 'now', rows)
    size = len(json.dumps(body, ensure_ascii=False))
    check(size <= LIMIT, 'a done file of 200 long answers stays under the reader\'s 400,000 characters (%d)' % size)
    check(len(body['tasks']) <= DONE_FULL and body['tasks'][0]['id'] == 'T0199' and 'answer' not in body['older'][0],
          'the newest are kept whole, the older ones slim (no answer text)')
    known = closed_rows(body)
    check(len(known) == 200 and all(('T%04d' % i) in known for i in range(200)), 'every closed task is still known (never queued again)')
    new = dict(rows[0], id='T0200', at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(1.79e9 + 999 * 60)))
    again = done_body('0', 'fetch', 'now', [new, rows[0]], body['older'] + body['tasks'])
    ids_t, ids_o = {r['id'] for r in again['tasks']}, {r['id'] for r in again['older']}
    check(not (ids_t & ids_o) and len(ids_t | ids_o) == 201 and 'T0200' in ids_t and 'T0000' in ids_o,
          'the next write: the new task whole, an old one sent again stays slim, no task in both lists, none lost')
    # 10-17 (engine_helper): a SPENT row's reason survives the slimming (it used to keep no word of why)
    spent = dict(rows[0], id='T0300', verdict='SPENT', answer='', why='claim 1: that sentence is not on that page',
                 end={'rc': 2, 'said': 'Error: temporarily unavailable'})
    sb = done_body('0', 'fetch', 'now', rows[1:] + [spent])
    slim_spent = next((r for r in sb['older'] if r['id'] == 'T0300'), None)
    check(slim_spent is not None and slim_spent.get('why') == spent['why'] and slim_spent.get('end') == spent['end']
          and 'summary' not in slim_spent, 'a slim SPENT row keeps its why and its end (and still no summary): %s' % slim_spent)
    # 10-20 (engine_helper, FLEET-NAMES): a row says which slot closed it in which room, whole or slim
    placed = [dict(r, agent='engine_mimo%02d' % (i % 7), room=('asks' if i % 2 else 'plan_rows')) for i, r in enumerate(rows)]
    pb = done_body('3', 'asks', 'now', placed)
    slim_one = pb['older'][0]
    whole_one = pb['tasks'][0]
    want = {r['id']: (r['agent'], r['room']) for r in placed}
    check((slim_one.get('agent'), slim_one.get('room')) == want[slim_one['id']] and 'answer' not in slim_one
          and (whole_one.get('agent'), whole_one.get('room')) == want[whole_one['id']]
          and all((r.get('agent'), r.get('room')) == want[r['id']] for r in pb['older'] + pb['tasks']),
          'every row, whole or slim, keeps the agent that closed it and its room (%s)' % {k: slim_one.get(k) for k in ('id', 'agent', 'room')})
    # 11-02: research answers of 14,600 characters (runner 0's done file kept 57 whole rows and 1 slim): every id stays known
    big = [dict(r, id='B%04d' % i, answer='A' * 14600) for i, r in enumerate(rows[:60])]
    old = [{'id': 'O%04d' % i, 'verdict': 'PASS', 'at': '2026-10-%02dT00:00:00Z' % (1 + i % 28)} for i in range(300)]
    bb = done_body('0', 'research', 'now', big, old)
    kb = closed_rows(bb)
    check(len(json.dumps(bb, ensure_ascii=False)) <= LIMIT and len(kb) == 360 and len(bb['tasks']) >= FULL_FLOOR,
          '11-02: 60 answers of 14,600 characters and 300 older rows: under the limit, all 360 ids known, %d whole' % len(bb['tasks']))
    print('FLEET FILES SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


# VOID ROWS (opus_boost 54776, 10-16): a closed task whose answer was judged under a known bug is marked VOID by the fleet's
# owner, with one reason line, the bug's fix sha and the time. The row and its answer stay in the record (nothing is
# deleted). A void row never counts as a PASS, is never kept, never enters the memory, and the dedup ignores it, so the
# same question can be asked again under a new id. Every other closed row still blocks a repeat.
VOID_REASON_D4 = 'asked before b48dfaa: d4_cases had no D6/D19 source and the judge took a cite of another file'
VOID_ROWS = [dict(id=i, room='d4_cases', reason=VOID_REASON_D4, fix_sha='b48dfaa', at='2026-10-16T19:40Z')
             for i in ('TC492', 'TC494', 'TC496', 'TC498', 'TC500', 'TC502', 'TC504', 'TC506')]
# attempt 1 (opus_boost 54810): the same 8 questions asked to the plan_rows room (my wrong-room queue); their done rows now
# read room d4_cases, so they blocked the re-ask until voided
VOID_REASON_ATTEMPT1 = 'attempt 1 wrong room: plan_rows, plan-row answers, before b48dfaa'
VOID_ROWS += [dict(id=i, room='d4_cases', reason=VOID_REASON_ATTEMPT1, fix_sha='b48dfaa', at='2026-10-16T19:53Z')
              for i in ('TC472', 'TC474', 'TC476', 'TC478', 'TC480', 'TC482', 'TC484', 'TC486')]


# SPENT rows (opus_boost 55268, 10-17): a SPENT answer is no answer and no model fail; the three SPENT rows of wave 1 are
# voided so the same question is asked again under a new id (VQ606, VQ616, VQ617). Reason and fix sha name the approval.
VOID_REASON_SPENT = 'SPENT, no answer (wave 1, opus_boost 55268): not a model fail; the same question re-asked under a new id'
VOID_ROWS += [dict(id=i, room='fetch', reason=VOID_REASON_SPENT, fix_sha='a547b7e36', at='2026-10-17T01:10Z')
              for i in ('VS006', 'VS016', 'VS017')]

# the rule scan (engine 11-02): SD1401-SD2048 in review_diff all closed SPENT because diff_judge read only .diff files and the
# cards named a numbered listing (.txt); a judge fault, not 653 model fails. Fixed in a4c4c7ce; asked again as RL1401-RL2048.
VOID_REASON_RULES = 'SPENT by a judge fault: diff_judge read only .diff, the rule cards named .txt listings (fixed a4c4c7ce); re-asked as RL'
VOID_ROWS += [dict(id='SD%d' % i, room='review_diff', reason=VOID_REASON_RULES, fix_sha='a4c4c7ce', at='2026-11-02T04:45Z')
              for i in range(1401, 2049)]


def make_void(row_id, room, reason, fix_sha, at):
    """one void entry; a void with no reason (or no fix sha) is refused (ValueError), it never gets in"""
    if not str(reason or '').strip():
        raise ValueError('a void needs a reason line (%r)' % (row_id,))   # AUDIT-FIX (t_26121009194418145f F3): % row_id broke on a tuple id
    if not str(fix_sha or '').strip():
        raise ValueError('a void needs the fix sha (%r)' % (row_id,))
    return dict(id=row_id, room=room, reason=str(reason).strip(), fix_sha=str(fix_sha).strip(), at=str(at if at is not None else ''))


def void_entry(row_id, room=None):
    """the void entry of a closed row, or None. An entry with no reason is not a void (it is refused by make_void)."""
    for v in VOID_ROWS:
        # AUDIT-FIX (t_26121009194418145f F4): reason 0/False is a reason ('0'/'False'), not missing - `or ''` discarded it
        if v.get('id') == row_id and v.get('reason') is not None and str(v.get('reason')).strip() and (room is None or v.get('room') == room):
            return v
    return None


def is_void(row_id, room=None):
    return void_entry(row_id, room) is not None


def counts_as_pass(row, room=None):
    """a closed row counts as a PASS only when its judge said PASS and it is not void (opus_boost 54776)"""
    if not isinstance(row, dict):   # AUDIT-FIX (t_26121009194418145f F1): NaN/-1/huge truthy rows crashed on .get
        return False
    return row.get('verdict') == 'PASS' and not is_void(row.get('id'), room if room is not None else row.get('room'))


if __name__ == '__main__':
    import sys
    sys.exit(selftest())
