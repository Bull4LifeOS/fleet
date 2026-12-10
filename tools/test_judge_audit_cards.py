"""JUDGE-AUDIT-CARDS (engine_helper2 12-03, row t_261203100339d02756): one phone card per function of the judges' code, a
credited find goes through the REVIEW-REFUTE flow, and only an unrefuted find is noted on ONE standing row. Red on the parent:
tools/judge_audit_cards.py does not exist."""
import hashlib
import inspect
import json
import os
import random
import re
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import judge_audit_cards as J  # noqa: E402
import loop_v2  # noqa: E402
import review_diff_cards as R  # noqa: E402

NOW = 1795200000.0
FILE_A = '''import os


def alpha(accounts, window):
    """fold the accounts into one sample"""
    shared_path = [a.curve for a in accounts]   # every account rides the same market path
    pooled_sample_mean = sum(shared_path) / max(1, len(shared_path))  # treated as independent draws
    return pooled_sample_mean


@decorate
def beta(candidates, bar):
    passed = [c for c in candidates if c.score > bar]  # one fixed bar for every candidate looked at
    return passed


async def gamma(df):
    future_close = df['close'].shift(-1)  # uses the bar after the decision time
    return future_close


class K:
    def method(self):
        return 1


def selftest():
    return 0


def test_x():
    return 0
'''
QUOTE = 'pooled_sample_mean = sum(shared_path) / max(1, len(shared_path))  # treated as independent draws'
PATH = 'tools/bnh_gate.py'


@pytest.fixture(autouse=True)
def _short_fixture_functions(monkeypatch):
    # CARD-SOURCE: the picker skips functions under MIN_FUNC_LINES; these fixtures are tiny on purpose, so the floor is 1 here.
    # test_select_skips_functions_under_the_minimum puts the real floor back.
    monkeypatch.setattr(J, 'MIN_FUNC_LINES', 1)


def test_select_skips_functions_under_the_minimum(monkeypatch):
    monkeypatch.setattr(J, 'MIN_FUNC_LINES', 10)
    long_fn = 'def long_one(x):\n' + ''.join('    # note %d: a long enough function for the picker\n' % i for i in range(10)) + '    return x\n'
    assert [f[0] for f in J.select(PATH, FILE_A + '\n\n' + long_fn)] == ['long_one']


class Spy(R.FakeHub):
    def __init__(self, rows=None):
        super().__init__(rows or [])
        self.payloads = []

    def call(self, path, payload=None, tries=None, timeout=None):
        if path == '/api/v2/tasks':
            self.payloads.append(payload)
        return super().call(path, payload, tries=tries, timeout=timeout)


def finds(mod):
    if not os.path.exists(mod.FINDS):
        return []
    with open(mod.FINDS, encoding='utf-8') as f:
        return [json.loads(x) for x in f if x.strip()]


class World:
    def __init__(self, tmp_path, monkeypatch, texts=None, gate_fix='done'):
        monkeypatch.setattr(J, 'LOG', str(tmp_path / 'judged.jsonl'))
        monkeypatch.setattr(R, 'LOG', str(tmp_path / 'review_judged.jsonl'))     # RDC-TEST-ISOLATE: never the live log
        monkeypatch.setattr(J, 'FINDS', str(tmp_path / 'finds.jsonl'))           # AUDIT-FINDS-OFF-BOARD: never the live ledger
        monkeypatch.setattr(J, 'FINDS_MD', str(tmp_path / 'finds.md'))
        for name in ('STATUS', 'INDEX', 'JOBS'):                                     # PHONE-FILL: never the live files
            monkeypatch.setattr(J, name, str(tmp_path / ('%s.json' % name.lower())), raising=False)
        monkeypatch.setattr(J, 'MIN_FUNC_LINES', 1)    # here too: test_none_check borrows World without this file's autouse fixture
        self.hub = Spy()
        self.st = J.load_state('/nonexistent/none.json')
        self.texts = texts if texts is not None else {PATH: FILE_A}
        if gate_fix:
            self.hub.tasks[J.GATE_FIX_ROW] = {'id': J.GATE_FIX_ROW, 'status': gate_fix, 'evidence': [], 'events': []}

    def post(self, now=NOW, **kw):
        return J.post_pass(self.st, self.hub, self.texts, now, held=J.held_files(self.hub), log=lambda *a: None, **kw)

    def harvest(self, now=NOW):
        return J.harvest(self.st, self.hub, log=lambda *a: None, now=now)

    def card(self, name):
        return next(t for t, c in self.st['cards'].items() if c['name'] == name)

    def answer(self, tid, letter='b', quote=QUOTE, defect='the accounts share one path'):
        self.hub.answer(tid, 'ANSWER: %s - %s\nQUOTE: S1 | %s' % (letter, defect, quote))


# -- what to card -----------------------------------------------------------------------------------------------------------
def test_functions_of_slices_every_top_level_function_with_its_decorator():
    fs = J.functions_of(FILE_A)
    assert [f[0] for f in fs] == ['alpha', 'beta', 'gamma', 'selftest', 'test_x']
    assert fs[1][3].startswith('@decorate\ndef beta(') and fs[1][1] == 11
    assert 'class K' not in ''.join(f[3] for f in fs) and J.functions_of('def broken(:\n') == []


def test_select_drops_selftests_the_excluded_function_and_applies_each_files_rule():
    assert [f[0] for f in J.select(PATH, FILE_A)] == ['alpha', 'beta', 'gamma']
    s2 = 'def overlap_p(a):\n    return a\n\n\ndef fresh_p(a):\n    return a\n'
    assert [f[0] for f in J.select('studies/stage2_ab.py', s2)] == ['fresh_p']
    gcl = 'def gate_ok(a):\n    return a\n\n\ndef other(a):\n    return a  # holdout\n\n\ndef plain(a):\n    return a\n\n\ndef aggregate(a):\n    return a\n'
    assert [f[0] for f in J.select('tools/gpu_coin_loop.py', gcl)] == ['gate_ok', 'other']       # 'aggregate' is not a gate
    ms = 'def run_tag(starts):\n    return starts\n\n\ndef beat_floor(n):\n    return n\n\n\ndef lay(accounts):\n    return accounts\n'
    assert [f[0] for f in J.select('studies/multistart_survival.py', ms)] == ['run_tag', 'lay']


def test_a_long_function_is_cut_at_lines_into_parts_that_fit():
    src = '\n'.join('    value_%04d = compute_the_batch_limit_for_the_request(%04d)  # keeps the whole batch' % (i, i) for i in range(400))
    ps = J.parts_of(src)
    assert len(ps) > 1 and all(sum(len(x) + 2 for x in lines) <= J.PART_MAX for _off, lines in ps)
    assert [x for _off, lines in ps for x in lines] == src.split('\n') and ps[1][0] == len(ps[0][1])
    assert J.parts_of('x' * (J.PART_MAX * 3))[0][1][0] == 'x' * (J.PART_MAX - 2)


def test_the_card_is_a_phone_card_in_lane_free_with_the_fixed_question_and_an_all_added_source(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    assert w.post() == 3 and w.hub.posted == 3
    pay = w.hub.payloads[0]
    assert pay['lane'] == 'free' and pay['fleet'] == 'engine' and pay['difficulty'] == 3 and pay['kind'] == 'research'
    titles = [t['title'] for t in w.hub.tasks.values() if 'JUDGE-AUDIT' in t.get('title', '')]
    assert all(loop_v2.is_phone_card(t) for t in titles), titles
    assert re.fullmatch(r'\[D3\] RSI-CARD RS4\d{5} Branch JUDGE-AUDIT: tools/bnh_gate.py:alpha', titles[0]), titles[0]
    body = next(b for b in w.hub.arts.values() if 'function alpha' in b)
    for letter in ('(a) treat dependent samples', '(b) compare many candidates', '(c) use data', '(d) drop failed runs'):
        assert letter in body
    assert '=== FILE tools/bnh_gate.py function alpha lines 4-8 ===' in body
    assert '\n+    pooled_sample_mean = sum(shared_path)' in body and body.count('\n+') >= 5
    assert '---- SOURCE TEXT S1 (the diff of tools/bnh_gate.py:alpha) ----' in body


def test_a_second_pass_posts_nothing_and_a_changed_function_is_carded_again_alone(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    assert w.post() == 3
    assert w.post() == 0 and w.hub.posted == 3
    w.texts = {PATH: FILE_A.replace('max(1, len(shared_path))', 'max(2, len(shared_path))')}
    assert w.post() == 1 and w.hub.posted == 4
    assert w.st['cards'][w.hub.payloads[-1] and next(reversed(w.st['cards']))]['name'] == 'alpha'


def test_oldest_unaudited_function_first_and_the_per_pass_and_open_caps(tmp_path, monkeypatch):
    body = ''.join('def f%02d(x):\n    return compute_the_batch_limit_for_the_request(x, 1%02d)  # keeps the whole batch\n\n\n' % (i, i)
                   for i in range(J.PER_PASS + 2))                  # PHONE-SUPPLY 12-03: sized from PER_PASS, never a fixed 8
    w = World(tmp_path, monkeypatch, texts={PATH: body})
    assert w.post() == J.PER_PASS and [c['name'] for c in w.st['cards'].values()] == ['f%02d' % i for i in range(J.PER_PASS)]
    w.st['cards'].clear()                                       # the open-cards cap is measured on its own below
    w.texts = {PATH: body.replace('(x, 100)', '(x, 999)')}
    assert w.post(now=NOW + 60) == 3                            # the last two never audited, then the changed f00
    assert [c['name'] for c in w.st['cards'].values()] == ['f%02d' % J.PER_PASS, 'f%02d' % (J.PER_PASS + 1), 'f00']
    w.st['cards'].update({'t_x%d' % i: {'row': 'r'} for i in range(J.OPEN_MAX)})
    w.texts = {PATH: body.replace('(x, 101)', '(x, 998)')}
    assert w.post(now=NOW + 120) == 0                           # a backlog is not flooded onto the board


def test_one_pass_refills_the_buffer_back_up_to_fill_level(tmp_path, monkeypatch):
    # PHONE-SUPPLY-DURABLE (verifier finding on t_2612031155304445ec): refills adding at most PER_PASS cards
    # every 120 s let the buffer drain in ~15 s and leave seats idle ~105 s per cycle. With the buffer
    # drained (0 open) and many unaudited functions, one pass must be able to refill it back up toward
    # FILL_LEVEL/OPEN_MAX so seats keep drawing cards between the 120 s refills.
    body = ''.join(
        'def fill_f%02d(x):\n    return compute_the_batch_limit_for_the_request(x, 1%02d)\n\n\n' % (i, i)
        for i in range(100))
    w = World(tmp_path, monkeypatch, texts={PATH: body})
    w.st['cards'].clear()                                       # drained buffer: nothing open
    made = w.post()                                             # one pass refills
    assert made > 15, made                                      # the per-pass cap no longer binds at 15; a pass refills many cards


def test_gate_fix_holds_stage2_ab_until_its_row_closes(tmp_path, monkeypatch):
    s2 = {'studies/stage2_ab.py': 'def fresh_p(a):\n    return compute_the_batch_limit_for_the_request(a)  # keeps the whole batch\n'}
    for status, held in (('claimed', True), ('todo', True), ('done', False), ('void', False)):
        w = World(tmp_path, monkeypatch, texts=s2, gate_fix=status)
        assert (J.held_files(w.hub) == {'studies/stage2_ab.py'}) is held
        assert w.post() == (0 if held else 1), status
    w = World(tmp_path, monkeypatch, texts=s2, gate_fix=None)    # the hub will not show the row: still held
    assert J.held_files(w.hub) == {'studies/stage2_ab.py'} and w.post() == 0


def test_a_part_that_looks_like_a_secret_an_account_id_or_a_fund_figure_is_never_posted(tmp_path, monkeypatch):
    bad = ["    client_secret = '" + 'abcdef01' * 4 + "'  # the exchange login for the run",          # built here: no key-shaped literal in this file
           "    key = '" + 'sk' + '-' + 'ab12' * 8 + "'  # the paid model key for the run",
           "    account_id = 123456789  # the test account the run reads its fills from",
           "    fund_balance = 250000  # what the fund holds today in the run"]
    for line in bad:
        w = World(tmp_path, monkeypatch, texts={PATH: 'def audit(x):\n%s\n    return x\n' % line})
        assert w.post() == 0 and w.hub.posted == 0, line
        assert [v for v in w.st['seen'].values()][0].startswith('held:'), line
    assert J.leaks('def f(df):\n    return df.shift(1)  # the bar before\n') == ''


def test_no_function_of_the_real_judge_files_holds_a_key_an_account_id_or_a_fund_figure():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    texts = {}
    for path, _rule in J.SOURCES:
        with open(os.path.join(root, path), encoding='utf-8') as f:
            texts[path] = f.read()
    st = J.load_state('/nonexistent/none.json')
    cs = J.candidates(st, texts)
    assert len(cs) > 100 and {c['path'] for c in cs} == {p for p, _r in J.SOURCES}
    assert not [(c['row'], J.leaks(c['src'])) for c in cs if J.leaks(c['src'])]
    assert not [c['row'] for c in cs if (c['path'], c['name']) in J.EXCLUDE]


# -- the answers ------------------------------------------------------------------------------------------------------------------
def test_a_credited_find_goes_to_a_refute_card_first_and_is_noted_only_when_the_refute_does_not_stop_it(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.post()
    tid = w.card('alpha')
    w.answer(tid)
    out = w.harvest()
    assert out['judged'] == 1 and out['credited'] == 1 and w.hub.notes == []
    j = w.st['judged'][tid]
    assert j['refute'] and j['noted'] is False and j['row'] == 'tools/bnh_gate.py:alpha' and finds(J) == []
    assert not [p for p in w.hub.payloads if p['title'] == J.STANDING_TITLE]      # no standing row any more
    assert re.search(r'RS4\d{5} Branch REFUTE: tools/bnh_gate.py:alpha', w.hub.tasks[j['refute']]['title'])
    w.hub.answer(j['refute'], 'ANSWER: STANDS - the claim is real\nQUOTE: S1 | %s' % QUOTE)
    assert w.harvest()['refuted'] == 0
    assert w.hub.notes == [] and [(f['row'], f['tag'], f['defect']) for f in finds(J)] == [('tools/bnh_gate.py:alpha', 'b', 'the accounts share one path')]
    assert finds(J)[0]['quote'] == ' '.join(QUOTE.split()) and finds(J)[0]['refute'] == j['refute']      # the judge squeezes the quote's white space


def test_a_find_with_no_refute_card_is_one_findings_line_no_board_call_and_never_written_twice(tmp_path, monkeypatch):
    """AUDIT-FINDS-OFF-BOARD: the ledger moved off the standing row; no /update on any task"""
    w = World(tmp_path, monkeypatch)
    w.post()
    tid = w.card('alpha')
    w.answer(tid)
    monkeypatch.setattr(J, 'post_refute', lambda *a, **k: '')
    out = w.harvest()
    assert out['credited'] == 1 and w.st['judged'][tid]['noted'] is True
    fs = finds(J)
    assert len(fs) == 1 and set(fs[0]) == {'at', 'row', 'tag', 'defect', 'quote', 'test', 'tpl', 'refute'} and fs[0]['row'] == 'tools/bnh_gate.py:alpha'
    assert w.hub.notes == [] and not w.st['standing']
    w.harvest(now=NOW + 60)
    w.harvest(now=NOW + 120)
    assert len(finds(J)) == 1
    assert J.write_finds_md() == 1 and 'bnh_gate.py:alpha' in open(J.FINDS_MD, encoding='utf-8').read()


def test_a_credited_refutation_stops_the_note(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.post()
    tid = w.card('alpha')
    w.answer(tid)
    w.harvest()
    w.hub.answer(w.st['judged'][tid]['refute'], 'ANSWER: REFUTED - the accounts are folded by day first\nQUOTE: S1 | %s' % QUOTE)
    assert w.harvest()['refuted'] == 1 and w.hub.notes == []


def test_a_refute_card_nobody_answers_never_loses_the_find(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.post()
    tid = w.card('alpha')
    w.answer(tid)
    w.harvest()
    assert w.harvest(now=NOW + 60)['refuted'] == 0 and w.hub.notes == []
    w.harvest(now=NOW + R.REFUTE_WAIT_S + 60)
    fs = finds(J)
    assert w.hub.notes == [] and len(fs) == 1 and fs[0]['row'] == 'tools/bnh_gate.py:alpha' and fs[0]['tag'] == 'b' and fs[0]['refute']


@pytest.mark.parametrize('text', ['ANSWER: NONE', 'ANSWER: b - real\nQUOTE: S1 | this line is not in the function at all, word for word',
                                  'ANSWER: the accounts share one path\nQUOTE: S1 | ' + QUOTE])
def test_none_a_wrong_quote_or_no_letter_earns_nothing(tmp_path, monkeypatch, text):
    w = World(tmp_path, monkeypatch)
    w.post()
    tid = w.card('alpha')
    w.hub.answer(tid, text)
    out = w.harvest()
    assert out['judged'] == 1 and out['credited'] == 0 and w.hub.notes == [] and not w.st['standing']
    assert w.st['judged'][tid]['noted'] is True and w.hub.posted == 3


def test_the_standing_row_is_made_once_and_made_again_only_when_it_is_closed(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    first = J.standing_row(w.st, w.hub, log=lambda *a: None)
    assert first and J.standing_row(w.st, w.hub, log=lambda *a: None) == first
    assert len([p for p in w.hub.payloads if p['title'] == J.STANDING_TITLE]) == 1
    w.hub.tasks[first]['status'] = 'done'
    second = J.standing_row(w.st, w.hub, log=lambda *a: None)
    assert second and second != first and w.st['standing'] == second


# -- the pass -----------------------------------------------------------------------------------------------------------------------
def test_dry_posts_and_saves_nothing_and_a_live_pass_saves_its_state(tmp_path, monkeypatch):
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    w = World(tmp_path, monkeypatch)
    logs = []
    made, _out = J.apply_pass(w.hub, dry=True, log=logs.append, fetch=lambda p: FILE_A if p == PATH else None)
    assert made == 3 and w.hub.posted == 0 and not os.path.exists(J.STATE)
    assert sum(1 for x in logs if x.startswith('DRY ')) == 3 and any('would post 3 card(s)' in x for x in logs)
    made, _out = J.apply_pass(w.hub, log=lambda *a: None, fetch=lambda p: FILE_A if p == PATH else None)
    assert made == 3 and w.hub.posted == 3 and os.path.exists(J.STATE)
    assert J.apply_pass(w.hub, log=lambda *a: None, fetch=lambda p: FILE_A if p == PATH else None)[0] == 0


def test_a_pass_killed_in_its_harvest_keeps_the_cards_it_posted(tmp_path, monkeypatch):
    """FILL-KILL-SAFE (engine 12-08): the job runner stops a silent pass mid-harvest; the cards already posted are saved first"""
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    w = World(tmp_path, monkeypatch)

    def killed(*a, **k):
        raise KeyboardInterrupt('site_jobs stopped the job')
    monkeypatch.setattr(J, 'harvest', killed)
    with pytest.raises(KeyboardInterrupt):
        J.apply_pass(w.hub, log=lambda *a: None, fetch=lambda p: FILE_A if p == PATH else None)
    assert w.hub.posted == 3
    saved = json.load(open(J.STATE, encoding='utf-8'))
    assert len(saved.get('cards') or {}) == 3, saved.get('cards')


def test_a_pass_that_fails_never_raises(tmp_path, monkeypatch):
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    w = World(tmp_path, monkeypatch)
    logs = []

    def boom(p):
        raise RuntimeError('git is gone')
    assert J.apply_pass(w.hub, log=logs.append, fetch=boom) == (0, {}) and any('pass failed (RuntimeError' in x for x in logs)


def test_the_review_job_carries_the_pass_until_the_phone_fill_job_runs_it(tmp_path):
    """PHONE-FILL: review_diff_cards takes ~60-110 s a run (site_jobs history 12-03), too slow for a 120 s fill, so the fill
    is its own job; while that job is ON the review job leaves the pass to it - never two jobs carding the same functions"""
    src = inspect.getsource(R.main)
    assert 'import judge_audit_cards as JAC' in src and 'JAC.apply_pass(h, dry=dry' in src and 'JAC.job_runs_it()' in src
    assert src.index('signal_rule_cards') < src.index('judge_audit_cards')
    jobs = tmp_path / 'jobs.json'

    def put(*js):
        jobs.write_text(json.dumps({'jobs': list(js)}), encoding='utf-8')
    rdc = {'name': 'review_diff_cards', 'enabled': True, 'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/review_diff_cards.py', '--apply']}
    fill = {'name': 'phone_fill', 'enabled': True, 'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/judge_audit_cards.py', '--apply', '--fill', '30']}
    put(rdc)
    assert not J.job_runs_it(str(jobs))
    put(rdc, dict(fill, enabled=False))
    assert not J.job_runs_it(str(jobs))
    put(rdc, fill)
    assert J.job_runs_it(str(jobs))
    assert not J.job_runs_it(str(tmp_path / 'none.json'))


def test_phone_supply_audits_the_whole_decision_path():
    """PHONE-SUPPLY (engine 12-03): 0 of 15 phones worked while LAYERS_OFF held every other card source; the ship path,
    the regime watch, the hunt windows and the sweep reads are decision code and get audit cards too, 15 a pass"""
    import judge_audit_cards as J
    files = {f for f, _ in J.SOURCES}
    rules = dict(J.SOURCES)
    for f in ('tools/autoship.py', 'tools/sweep_round.py', 'tools/hunt_window.py', 'tools/regime_alarm.py',
              'tools/signal_forward.py', 'tools/bnh_live.py', 'tools/recent_hunt.py', 'tools/low_pass_routing.py'):
        assert f in files and rules[f] is None, f          # rule None = every top-level function, not a narrowed set
    assert J.PER_PASS >= 15


# -- PHONE-FILL (engine 12-03, row t_2612031345525a339a) --------------------------------------------------------------------------
QUOTE_B = 'passed = [c for c in candidates if c.score > bar]  # one fixed bar for every candidate looked at'
QUOTE_G = "future_close = df['close'].shift(-1)  # uses the bar after the decision time"
Q = lambda *a: None  # noqa: E731


def _fn_text(prefix, n, lines=5):
    """n top-level functions of `lines` lines each (a file of 5+ is over MIN_FILE_LINES)"""
    out = []
    for i in range(n):
        body = '\n'.join('    v%d = compute_the_batch_limit_for_the_request(x, %d)  # keeps the whole batch' % (k, i * 10 + k)
                         for k in range(lines - 2))
        out.append('def %s%02d(x):\n%s\n    return x\n' % (prefix, i, body))
    return '\n\n'.join(out) + '\n'


def _tree(files):
    return {p: (hashlib.sha1(t.encode('utf-8')).hexdigest(), t) for p, t in files.items()}


def _world_fns(tmp_path, files, tiers):
    tree = _tree(files)
    index = J.index_of(tree, path=str(tmp_path / 'index.json'))
    return tree, J.fn_records(tree, index, tiers)


def _dead(n=20):
    return {'cards': n, 'judged': n, 'credited': 0, 'win': 0, 'refuted': 0, 'fixed': 0, 'landed': 0,
            'tail': [['t_dead%d' % i, 0] for i in range(n)]}


def test_load_bearing_is_the_files_the_enabled_jobs_run_and_the_tools_they_import(tmp_path):
    run = 'import os\nimport helper_mod\nfrom tools import other_dep\n\n\n' + _fn_text('r', 5)
    tree = _tree({'tools/runner.py': run, 'tools/helper_mod.py': _fn_text('h', 5), 'tools/other_dep.py': _fn_text('o', 5),
                  'tools/lonely.py': _fn_text('l', 5)})
    index = J.index_of(tree, path=str(tmp_path / 'index.json'))
    jobs = tmp_path / 'jobs.json'
    jobs.write_text(json.dumps({'jobs': [
        {'name': 'a', 'enabled': True, 'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/runner.py', '--apply']},
        {'name': 'b', 'enabled': False, 'argv': ['{PY}', 'tools/lonely.py']}]}), encoding='utf-8')
    assert J.job_files(str(jobs)) == {'runner'}
    assert J.tiers_of(tree, index, J.job_files(str(jobs))) == {'tools/runner.py': 0, 'tools/helper_mod.py': 0,
                                                               'tools/other_dep.py': 0, 'tools/lonely.py': 1}
    again = J.index_of(tree, path=str(tmp_path / 'index.json'))           # the blob cache answers the second read
    assert again == index and set(json.load(open(str(tmp_path / 'index.json'), encoding='utf-8'))) == {o for o, _t in tree.values()}


def test_the_fill_cards_load_bearing_first_then_the_rest(tmp_path, monkeypatch):
    tiers = {'tools/zz_bearing.py': 0, 'tools/aa_rest.py': 1}
    tree, fns = _world_fns(tmp_path, {'tools/zz_bearing.py': _fn_text('b', 6), 'tools/aa_rest.py': _fn_text('r', 6)}, tiers)
    st = J.load_state('/nonexistent/none.json')
    n0 = 6 * len(J.live_templates(st))
    picks = J.draw(st, J.pools(st, fns, J.live_templates(st)), n0 + 6, random.Random(1), tiers)
    assert len(picks) == n0 + 6
    assert [p['tier'] for p in picks] == [0] * n0 + [1] * 6, [p['tier'] for p in picks]
    monkeypatch.setattr(J, 'MIN_FUNC_LINES', 3)
    small = 'def tiny(x):\n    return x\n\n\n' + _fn_text('s', 5)                     # a 2-line function is never carded
    _t, fns2 = _world_fns(tmp_path, {'tools/s.py': small, 'tools/short.py': 'def a(x):\n    y = 1\n    z = 2\n    return x\n'},
                          {'tools/s.py': 1, 'tools/short.py': 1})
    assert {f['name'] for f in fns2} == {'s%02d' % i for i in range(5)}                  # a file under 20 lines is never read


def test_the_fill_posts_the_level_minus_the_open_cards_and_nothing_when_the_level_is_met(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    tiers = {'tools/zz_bearing.py': 0}
    tree, fns = _world_fns(tmp_path, {'tools/zz_bearing.py': _fn_text('b', 20)}, tiers)
    made, open_n = J.fill_pass(w.st, w.hub, tree, fns, NOW, level=30, count=lambda: 12, log=Q, rng=random.Random(2))
    assert (made, open_n) == (18, 12) and w.hub.posted == 18
    titles = [t['title'] for t in w.hub.tasks.values() if 'JUDGE-AUDIT' in t.get('title', '')]
    assert len(titles) == 18 and all(loop_v2.is_phone_card(t) for t in titles), titles
    assert {c['tpl'] for c in w.st['cards'].values()} == {t['id'] for t in J.live_templates(w.st)}   # every template is tried
    assert all(re.fullmatch(r'\[D3\] RSI-CARD RS4\d{5} Branch JUDGE-AUDIT: tools/zz_bearing.py:b\d\d', t) for t in titles), titles
    for level_open in (30, 41, None):
        assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=30, count=lambda: level_open, log=Q)[0] == 0
    assert w.hub.posted == 18
    assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=30, cap=5, count=lambda: 0, log=Q)[0] == 5     # never more than --max


def test_the_open_count_is_vitals_count_plus_this_sources_cards_the_snapshot_has_not_seen(tmp_path, monkeypatch):
    import board_snapshot as B
    w = World(tmp_path, monkeypatch)
    card = '[D3] RSI-CARD RS4000%02d Branch JUDGE-AUDIT: tools/a.py:f%d'
    rows = [{'status': 'todo', 'title': card % (1, 1)}, {'status': 'todo', 'title': card % (2, 2)},
            {'status': 'todo', 'title': '[D3] FREE-REVIEW t_x'}, {'status': 'todo', 'assignee': 'phone_s23', 'title': card % (3, 3)}]
    w.st['cards'] = {'t_new': {'at': R.now_iso(NOW - 10)}, 't_old': {'at': R.now_iso(NOW - 300)}, 't_done': {'at': R.now_iso(NOW - 5)}}
    w.st['judged'] = {'t_done': {}}
    assert J.open_level(w.st, NOW, rows=rows, stats={'source': 'snapshot', 'at_epoch': NOW - 60}) == 3
    assert J.open_level(w.st, NOW, rows=rows, stats={'source': 'hub'}) == 2
    snap = tmp_path / 'snap.json'
    snap.write_text(json.dumps({'schema': B.SCHEMA, 'at_epoch': NOW - 30, 'rows': [{'status': 'todo', 'lane': 'free', 'title': 'x'}]}),
                    encoding='utf-8')
    stats = {}
    assert len(B.rows(statuses=('todo',), path=str(snap), now=NOW, stats=stats)) == 1
    assert stats == {'source': 'snapshot', 'at_epoch': NOW - 30}


def test_the_widened_source_sees_over_10000_functions_on_the_real_repo(tmp_path):
    import conftest                                     # HOME-FENCE: the test's home is a temp folder; the repo is the real one
    origin = os.path.join(conftest.REAL_HOME, 'B4L', 'git', 'bull4life-engine.git')
    jobs = os.path.join(conftest.REAL_HOME, 'B4L', 'jobs', 'jobs.json')
    if not os.path.isdir(origin):
        pytest.skip('no bare origin on this machine')
    tree = J.read_tree(origin=origin)
    index = J.index_of(tree, path=str(tmp_path / 'index.json'))
    tiers = J.tiers_of(tree, index, J.job_files(jobs))
    fns = J.fn_records(tree, index, tiers)
    assert len(fns) >= 10000, len(fns)
    assert {p for p, _r in J.SOURCES} <= set(tree)
    assert not [p for p in tree if os.path.basename(p).startswith('test_')]
    rules = dict(J.SOURCES)
    assert all(f['last'] - f['first'] + 1 >= J.MIN_FUNC_LINES for f in fns if f['path'] not in rules)
    assert all(tiers[p] == 0 for p in rules)
    if os.path.exists(jobs):
        assert sum(1 for t in tiers.values() if t == 0) >= 50, sum(1 for t in tiers.values() if t == 0)


def test_a_second_fill_never_cards_a_seen_function_again_and_a_changed_one_is_carded_again(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    tiers = {'tools/zz_bearing.py': 0}
    text = _fn_text('b', 5)
    tree, fns = _world_fns(tmp_path, {'tools/zz_bearing.py': text}, tiers)
    n_t = len(J.live_templates(w.st))
    assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=100, count=lambda: 0, log=Q)[0] == 5 * n_t
    assert len(w.st['seen']) == 5 * n_t
    first = set(w.st['seen'])
    assert J.pools(w.st, fns, J.live_templates(w.st)) == {}                              # nothing seen is offered again
    assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=100, count=lambda: 0, log=Q)[0] == 5     # only a new variant's keys
    new = J.live_templates(w.st)[-1]['id']
    assert all(k.endswith('::' + new) for k in set(w.st['seen']) - first) and len(w.st['seen']) == 5 * n_t + 5
    tree2, fns2 = _world_fns(tmp_path, {'tools/zz_bearing.py': text.replace('(x, 0)', '(x, 999)')}, tiers)
    n_live = len(J.live_templates(w.st))
    assert J.fill_pass(w.st, w.hub, tree2, fns2, NOW, level=100, count=lambda: 0, log=Q)[0] == n_live
    assert {c['name'] for c in list(w.st['cards'].values())[-n_live:]} == {'b00'}


def test_a_planted_high_yield_bucket_gains_share_within_three_batches(tmp_path):
    files = {'tools/a_gold.py': _fn_text('g', 40), 'tools/b_dud.py': _fn_text('d', 40), 'tools/c_dud.py': _fn_text('e', 40)}
    tiers = {p: 0 for p in files}
    _tree_, fns = _world_fns(tmp_path, files, tiers)
    st = J.load_state('/nonexistent/none.json')
    J.migrate(st, lambda p: 0)
    rng, shares = random.Random(7), []
    for batch in range(3):
        picks = J.draw(st, J.pools(st, fns, J.live_templates(st)), 30, rng, tiers)
        assert len(picks) == 30
        shares.append(sum(1 for p in picks if p['path'] == 'tools/a_gold.py') / 30.0)
        for i, p in enumerate(picks):
            tid = 't_%d_%d' % (batch, i)
            c = {'path': p['path'], 'name': p['name'], 'tier': p['tier'], 'tpl': p['tpl']}
            st['seen'][p['key']] = tid
            J.record_post(st, c)
            J.record_judged(st, tid, c, p['path'] == 'tools/a_gold.py')
    assert shares[2] > shares[0] and shares[2] >= 0.6, shares


def test_a_dead_template_is_retired_and_replaced_by_a_one_line_variant_of_the_best():
    st = J.load_state('/nonexistent/none.json')
    J.load_templates(st)
    best = dict(J.SEED_TEMPLATES[0])
    st['agg_t'] = {'T0': dict(_dead(), win=6, credited=6, tail=[['t%d' % i, int(i % 3 == 0)] for i in range(20)]),
                   'T3': _dead()}
    before = len(J.live_templates(st))
    J.evolve(st, NOW, log=Q)
    live = J.live_templates(st)
    assert next(t for t in st['templates'] if t['id'] == 'T3')['retired']
    assert 'T3' not in [t['id'] for t in live] and len(live) == before
    new = live[-1]
    assert new['parent'] == 'T0' and new['ask'] == best['ask'] and new['form'] == best['form'] and new['hint']
    c = {'row': 'tools/x.py:f', 'src': '=== FILE tools/x.py function f lines 1-2 ===\n+def f():\n+    return 1\n'}
    a, b = J.card_body(c, J.tpl_of(st, 'T0')).splitlines(), J.card_body(c, new).splitlines()
    assert len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1                  # ONE line changed
    J.evolve(st, NOW, log=Q)
    assert len(J.live_templates(st)) == before                                           # a pass with no death changes nothing


def test_the_fill_never_stops_when_its_buckets_or_templates_die(tmp_path):
    files = {'tools/a_dead.py': _fn_text('a', 5), 'tools/b_dead.py': _fn_text('b', 5)}
    tiers = {'tools/a_dead.py': 0, 'tools/b_dead.py': 1}
    _tr, fns = _world_fns(tmp_path, files, tiers)
    st = J.load_state('/nonexistent/none.json')
    J.load_templates(st)
    st['agg'] = {J.bucket_key(tiers[p], p, t['id']): _dead() for p in files for t in J.live_templates(st)}
    picks = J.draw(st, J.pools(st, fns, J.live_templates(st)), 30, random.Random(4), tiers)
    assert len(picks) == 30                                                              # dead buckets are drawn last, not never
    files['tools/c_live.py'] = _fn_text('c', 5)
    tiers['tools/c_live.py'] = 1
    _tr, fns = _world_fns(tmp_path, files, tiers)
    picks = J.draw(st, J.pools(st, fns, J.live_templates(st)), 10, random.Random(4), tiers)
    assert {p['path'] for p in picks} == {'tools/c_live.py'}                             # a live bucket goes before a dead one
    st['agg_t'] = {t['id']: _dead() for t in st['templates']}
    J.evolve(st, NOW, log=Q)
    assert len(J.live_templates(st)) >= J.TEMPLATES_MIN
    assert len(J.draw(st, J.pools(st, fns, J.live_templates(st)), 30, random.Random(5), tiers)) == 30


def test_the_fill_never_runs_dry_when_every_function_was_carded(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    tiers = {'tools/zz_bearing.py': 0}
    tree, fns = _world_fns(tmp_path, {'tools/zz_bearing.py': _fn_text('b', 5)}, tiers)
    n_t = len(J.live_templates(w.st))
    assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=100, count=lambda: 0, log=Q)[0] == 5 * n_t
    assert J.pools(w.st, fns, J.live_templates(w.st)) == {}                              # every key carded
    assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=100, count=lambda: 0, log=Q)[0] == 5     # a variant refills it
    assert len(J.live_templates(w.st)) == n_t + 1 <= J.TEMPLATES_MAX
    J.fill_pass(w.st, w.hub, tree, fns, NOW, level=100, count=lambda: 0, log=Q)
    assert len(J.live_templates(w.st)) == J.TEMPLATES_MAX                                # the set is full: the worst one leaves
    assert J.fill_pass(w.st, w.hub, tree, fns, NOW, level=100, count=lambda: 0, log=Q)[0] == 5
    assert len(J.live_templates(w.st)) == J.TEMPLATES_MAX


def test_a_test_template_answer_is_credited_only_with_a_pytest_and_t0_still_needs_its_letter():
    v = {'credited': True, 'why': [], 'answer': 'the mean divides by the wrong count', 'quote': QUOTE}
    ok = ('ANSWER: the mean divides by the wrong count\nTEST:\n```python\ndef test_alpha():\n    assert alpha([], 1) == 0\n```\n'
          'QUOTE: S1 | ' + QUOTE)
    v2, tag, test = J.credit(v, J.SEED_TEMPLATES[2], ok)
    assert v2['credited'] and tag == 'T2' and test.startswith('def test_alpha():')
    v3, _t, test3 = J.credit(v, J.SEED_TEMPLATES[2], 'ANSWER: the mean divides by the wrong count\nQUOTE: S1 | ' + QUOTE)
    assert not v3['credited'] and test3 == '' and 'pytest' in v3['why'][0]
    assert not J.credit(v, J.SEED_TEMPLATES[0], 'x')[0]['credited']
    assert J.credit(dict(v, answer='b - one bar'), J.SEED_TEMPLATES[0], 'x')[1] == 'b'
    assert J.credit(v, J.SEED_TEMPLATES[1], 'x')[0]['credited'] and J.credit(v, J.SEED_TEMPLATES[1], 'x')[1] == 'T1'


def test_a_done_quality_review_answer_files_one_fix_row_per_file_and_a_second_pass_files_nothing(tmp_path, monkeypatch):
    """QUALITY-FIXES (t_261207100750dc1c6d): a done QUALITY-REVIEW answer's High/Medium items that name a file:line
    existing at the reviewed sha go through the SAME file_fixes path - one AUDIT-FIX row for the file, no refute card;
    a line that does not exist is skipped, and a second pass files nothing."""
    import subprocess
    w = World(tmp_path, monkeypatch)
    repo = os.path.dirname(os.path.dirname(os.path.abspath(J.__file__)))
    head = subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    path = 'tools/vitals.py'
    qr = 't_qreview01'
    note = ('BRIEF: post ONE note whose FIRST line is `READY-TEXT <artifact rel>`\n'
            'An ARTIFACT row is done when its READY-TEXT note and its artifact are on it.\n'
            'READY-TEXT qr/current/review/x-q.md\n'
            'QUALITY-REVIEW %s at origin/master %s: 1 High, 1 Medium\n' % (path, head))
    w.hub.arts['qr/current/review/x-q.md'] = ('# review\n'
                                             '- High %s:100 the first defect\n'
                                             '- Medium line 120 the second defect\n'
                                             '- Medium %s:999999 a line the file does not have\n' % (path, path))
    title = '[D2] QUALITY-REVIEW x: an independent review of %s by a free agent' % path
    w.hub.rows.append({'id': qr, 'title': title, 'status': 'done', 'created_by': 'engine',
                       'done_at': '2026-12-07T00:00:00Z', 'created_at': '2026-12-06T00:00:00Z'})
    w.hub.tasks[qr] = {'id': qr, 'title': title, 'status': 'done', 'brief_rel': '', 'evidence': [],
                       'events': [{'data': {'note': note}}]}
    out = J.file_fixes(w.st, w.hub, NOW, log=Q)
    assert out == {'filed': 2, 'known': 0, 'rows': 1}, out
    fix = [p for p in w.hub.payloads if str(p.get('title') or '').startswith('[D2] AUDIT-FIX')]
    assert [p['title'] for p in fix] == ['[D2] AUDIT-FIX %s: 2 findings' % path], [p['title'] for p in fix]
    brief = w.hub.arts[fix[0]['brief_rel']]
    assert 'the first defect' in brief and 'the second defect' in brief and 'FROM: %s' % qr in brief
    assert w.st['qrows'][qr]['n'] == 2 and w.st['qrows'][qr]['skipped'] == 1, w.st['qrows'][qr]
    fix_id = next(iter(w.st['fixrows']))
    assert w.st['fixrows'][fix_id]['finds'][0][0] == qr               # audit_fed reads this id to credit the review row
    assert J.file_fixes(w.st, w.hub, NOW + 60, log=Q)['filed'] == 0    # the answer is parsed once
    assert len([p for p in w.hub.payloads if str(p.get('title') or '').startswith('[D2] AUDIT-FIX')]) == 1


def test_a_split_verdict_count_line_is_not_a_finding_in_either_word_order():
    """VERIFY-FIX (t_2612071135394dd6ab): 'High:1' / 'Medium:2' on their own lines are counts; ':1' and ':2' used to read
    as line refs and file bogus rows at line 1 and line 2. A real item still parses."""
    for text in ('High:1\nMedium:2', 'Medium:2\nHigh:1', 'High: 1\nMedium: 2', '1 High, 2 Medium', '2 Medium, 1 High',
                 'Medium: 2, High: 1'):
        assert J.qr_items(text) == [], text
    real = '- High tools/vitals.py:100 the real defect'
    assert J.qr_items(real) == [real]
    assert J.qr_items('- Medium line 120 the second defect') == ['- Medium line 120 the second defect']
    table = '| 1 | Medium | studies/signature_arm.py:107, :184, :72 | the file logic is untested |'
    assert J.qr_items(table) == [table]                    # the live answers' table shape still parses


def test_a_prose_line_that_begins_with_the_word_high_is_not_an_item():
    """VERIFY-FIX: artifact prose 'High-level summary' used to adopt the next line's ref and file a spurious find; a
    finding header ('## Finding 1 (Medium)') still takes the file:line on its next line (the live fund_stress shape)."""
    assert J.qr_items('High-level summary\nA defect is at tools/vitals.py:100') == []
    assert J.qr_items('Medium-term plans\nA defect is at tools/vitals.py:100') == []
    assert J.qr_items('High risk overall\nA defect is at tools/vitals.py:100') == []
    real = '- **High** tools/vitals.py:100 the defect'
    assert J.qr_items(real) == [real]
    live = '## Finding 1 (Medium) - the tier boundary is untested\n**file:line:** `studies/fund_stress.py:341-345` (`mmr_of`).'
    assert J.qr_items(live) == ['## Finding 1 (Medium) - the tier boundary is untested '
                                '**file:line:** `studies/fund_stress.py:341-345` (`mmr_of`).']


def test_a_failed_artifact_read_is_retried_and_its_find_is_not_lost(tmp_path, monkeypatch):
    """VERIFY-FIX: a done review whose findings live only in its artifact used to be marked parsed when the artifact read
    failed, so its finds were lost for good. Now it is retried; a read that works on the next pass files the find."""
    import subprocess
    w = World(tmp_path, monkeypatch)
    repo = os.path.dirname(os.path.dirname(os.path.abspath(J.__file__)))
    head = subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    path = 'tools/vitals.py'
    qr = 't_qreview02'
    note = ('READY-TEXT qr/current/review/y-q.md\n'
            'QUALITY-REVIEW %s at origin/master %s: 1 High, 1 Medium\n' % (path, head))
    w.hub.arts['qr/current/review/y-q.md'] = '# review\n- High %s:100 the first defect\n' % path
    title = '[D2] QUALITY-REVIEW y: an independent review of %s by a free agent' % path
    w.hub.rows.append({'id': qr, 'title': title, 'status': 'done', 'created_by': 'engine',
                       'done_at': '2026-12-07T00:00:00Z', 'created_at': '2026-12-06T00:00:00Z'})
    w.hub.tasks[qr] = {'id': qr, 'title': title, 'status': 'done', 'brief_rel': '', 'evidence': [],
                       'events': [{'data': {'note': note}}]}
    real_call, state = w.hub.call, {'down': True}

    def flaky(p, payload=None, tries=None, timeout=None):
        if state['down'] and str(p).startswith('/api/artifacts/read?rel=') and 'y-q.md' in str(p):
            raise RuntimeError('HTTP 404 not found')
        return real_call(p, payload, tries=tries, timeout=timeout)

    monkeypatch.setattr(w.hub, 'call', flaky)
    out1 = J.file_fixes(w.st, w.hub, NOW, log=Q)
    assert out1['filed'] == 0, out1                      # the findings are only in the artifact: nothing to file yet
    assert qr not in w.st['qrows'], w.st['qrows']        # NOT marked parsed - a later pass reads it again
    assert w.st['qretry'][qr] == 1, w.st.get('qretry')
    state['down'] = False
    out2 = J.file_fixes(w.st, w.hub, NOW + 60, log=Q)
    assert out2['filed'] == 1, out2
    assert qr in w.st['qrows'] and qr not in w.st['qretry'], (w.st['qrows'], w.st.get('qretry'))


def test_a_done_row_that_only_names_quality_review_is_not_harvested(tmp_path, monkeypatch):
    """QR-REVIEW-ONLY: a meta row whose TITLE names QUALITY-REVIEW (this build row, the yield row) is not a review answer;
    without the guard its notes' file:line references would file a bogus AUDIT-FIX row."""
    import subprocess
    w = World(tmp_path, monkeypatch)
    repo = os.path.dirname(os.path.dirname(os.path.abspath(J.__file__)))
    head = subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    qr = 't_meta01'
    title = 'QUALITY-FIXES: QUALITY-REVIEW findings feed judge_audit_cards file_fixes'
    note = ('READY antares/x %s\nQUALITY-FIXES: the parser, see tools/vitals.py:100\n- High tools/vitals.py:100 the defect\n'
            % head)
    w.hub.rows.append({'id': qr, 'title': title, 'status': 'done', 'created_by': 'engine',
                       'done_at': '2026-12-07T00:00:00Z', 'created_at': '2026-12-06T00:00:00Z'})
    w.hub.tasks[qr] = {'id': qr, 'title': title, 'status': 'done', 'brief_rel': '', 'evidence': [],
                       'events': [{'data': {'note': note}}]}
    out = J.file_fixes(w.st, w.hub, NOW, log=Q)
    assert out == {'filed': 0, 'known': 0, 'rows': 0}, out
    assert w.st['qrows'][qr]['why'] == 'not a review card', w.st['qrows'][qr]


def test_a_survived_find_goes_to_one_fix_row_per_file_and_a_known_one_is_never_filed_again(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.post()
    rid = J.standing_row(w.st, w.hub, log=Q)
    w.hub.tasks[rid]['events'].append({'kind': 'note', 'data': {'note': 'JUDGE-AUDIT: tools/bnh_gate.py:beta (b) one bar QUOTE: %s' % QUOTE_B}})
    assert J.file_fixes(w.st, w.hub, NOW, log=Q) == {'filed': 0, 'known': 0, 'rows': 0}       # seeds the known finds once
    for name, letter, quote in (('alpha', 'a', QUOTE), ('beta', 'b', QUOTE_B), ('gamma', 'c', QUOTE_G)):
        w.answer(w.card(name), letter=letter, quote=quote, defect='the %s defect' % name)
    w.harvest()
    for name, quote in (('alpha', QUOTE), ('beta', QUOTE_B), ('gamma', QUOTE_G)):
        w.hub.answer(w.st['judged'][w.card(name)]['refute'], 'ANSWER: STANDS - the claim is real\nQUOTE: S1 | %s' % quote)
    w.harvest()
    w.st['judged'][w.card('alpha')]['test'] = 'def test_alpha():\n    assert alpha([], 1) == 0'
    out = J.file_fixes(w.st, w.hub, NOW, log=Q)
    assert out == {'filed': 2, 'known': 1, 'rows': 1}, out
    fix = [p for p in w.hub.payloads if p['title'].startswith('[D2] AUDIT-FIX')]
    assert [p['title'] for p in fix] == ['[D2] AUDIT-FIX tools/bnh_gate.py: 2 findings']
    assert fix[0]['lane'] == 'free' and fix[0]['difficulty'] == 2 and fix[0]['kind'] == 'build'
    fid = w.st['judged'][w.card('alpha')]['filed']
    note = next(n for r, n in w.hub.notes if r == fid)
    assert 'alpha (a) the alpha defect' in note and 'gamma (c)' in note and 'QUOTE: ' in note and 'beta' not in note
    brief = w.hub.arts[fix[0]['brief_rel']]
    assert 'def test_alpha():' in brief and 'DONE WHEN' in brief and 'tools/test_bnh_gate.py' in brief
    assert w.st['judged'][w.card('beta')]['filed'].startswith('known')
    assert J.file_fixes(w.st, w.hub, NOW, log=Q)['filed'] == 0                                 # filed once
    w.st['judged']['t_more'] = {'credited': True, 'audit': 'tools/bnh_gate.py:delta', 'noted': True, 'tag': 'd',
                                'defect': 'drops the failed days', 'quote': 'days = [d for d in days if d.ok]  # the failed days leave'}
    assert J.file_fixes(w.st, w.hub, NOW, log=Q) == {'filed': 1, 'known': 0, 'rows': 1}
    assert len([p for p in w.hub.payloads if p['title'].startswith('[D2] AUDIT-FIX')]) == 1      # the open row takes it as a note
    assert any(r == fid and 'delta (d)' in n for r, n in w.hub.notes)
    w.hub.tasks[fid]['status'] = 'done'
    assert J.refresh_fixrows(w.st, w.hub, NOW + 60, log=Q) == 1
    assert J.window(w.st, NOW + 120, 3600)['landed'] == 1
    w.st['judged']['t_last'] = dict(w.st['judged']['t_more'], audit='tools/bnh_gate.py:eps', filed=None,
                                    quote='eps = sum(x for x in xs if x > 0)  # the losers never reach the sum')
    J.file_fixes(w.st, w.hub, NOW + 120, log=Q)
    assert len([p for p in w.hub.payloads if p['title'].startswith('[D2] AUDIT-FIX')]) == 2      # a landed row is never reused


def test_a_finding_already_fixed_on_the_open_fix_rows_ready_branch_is_not_reposted(tmp_path, monkeypatch):
    """AUDIT-REPEAT (t_2612080414352a770f): the audit reads master, so a find whose quoted line the open fix row's
    READY branch has already fixed was re-posted on that row, costing its owner a turn. The filing step asks the
    row's ready branch: gone there -> not posted (known); still there -> posted with the branch line; the branch
    unreadable -> held for the next pass, never posted blind."""
    w = World(tmp_path, monkeypatch)
    w.post()
    J.standing_row(w.st, w.hub, log=Q)
    assert J.file_fixes(w.st, w.hub, NOW, log=Q) == {'filed': 0, 'known': 0, 'rows': 0}       # seeds the known finds once
    base = {'credited': True, 'noted': True, 'tag': 'd', 'defect': 'drops the failed days'}
    w.st['judged']['t_rep1'] = dict(base, audit='tools/zz_rep.py:alpha',
                                    quote='kept = [d for d in shared if d.ok]  # the first defect line')
    assert J.file_fixes(w.st, w.hub, NOW, log=Q) == {'filed': 1, 'known': 0, 'rows': 1}
    fid = w.st['judged']['t_rep1']['filed']
    branch = ('def alpha(shared):\n'
              '    pooled = sum(shared) / max(1, len(shared))  # folded first: fixed on the branch\n'
              '    still = broken_on_branch(shared)   # still broken here\n'
              '    return pooled + still\n')
    monkeypatch.setattr(J, 'fetch_text',
                        lambda path, origin=None, ref=None: branch if ref == 'b' * 40 else None)
    w.hub.tasks[fid]['ready'] = {'ok': True, 'branch': 'lyra/zz_rep', 'sha': 'b' * 40}
    notes_before = list(w.hub.notes)
    w.st['judged']['t_rep2'] = dict(base, audit='tools/zz_rep.py:alpha', tag='T55', defect='the repeat defect',
                                    quote='pooled = sum(shared) / len(shared)  # the master defect line')
    out = J.file_fixes(w.st, w.hub, NOW + 60, log=Q)
    assert out == {'filed': 0, 'known': 1, 'rows': 0}, out                                # fixed on the branch: silent
    assert w.hub.notes == notes_before, w.hub.notes
    assert w.st['judged']['t_rep2']['filed'].startswith('known')
    w.st['judged']['t_rep3'] = dict(base, audit='tools/zz_rep.py:beta', tag='T59', defect='still broken defect',
                                    quote='still = broken_on_branch(shared)  # still broken here')
    out3 = J.file_fixes(w.st, w.hub, NOW + 120, log=Q)
    assert out3 == {'filed': 1, 'known': 0, 'rows': 1}, out3                              # still broken: posted
    note = next(n for r, n in w.hub.notes if r == fid and 'still broken defect' in n)
    assert 'still = broken_on_branch(shared)   # still broken here' in note, note         # the BRANCH line (3 spaces)
    monkeypatch.setattr(J, 'fetch_text', lambda path, origin=None, ref=None: None)        # branch unreadable: hold
    w.st['judged']['t_rep4'] = dict(base, audit='tools/zz_rep.py:gamma', tag='T60', defect='held defect',
                                    quote='held = drop_failed(shared)  # the held defect line')
    notes_before = list(w.hub.notes)
    out4 = J.file_fixes(w.st, w.hub, NOW + 180, log=Q)
    assert out4 == {'filed': 0, 'known': 0, 'rows': 0}, out4
    assert w.hub.notes == notes_before and not w.st['judged']['t_rep4'].get('filed')


def test_each_pass_logs_the_24h_numbers_and_the_yields_and_writes_the_status(tmp_path, monkeypatch):
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    w = World(tmp_path, monkeypatch)
    logs = []
    J.apply_pass(w.hub, log=logs.append, fetch=lambda p: FILE_A if p == PATH else None)
    day = next(x for x in logs if x.startswith('judge_audit_cards 24h:'))
    assert '24h: 3 cards, 0 judged, 0 credited, 0 survived, 0 fix row(s), 0 landed' in day, day
    assert any(x.startswith('judge_audit_cards yield') and 'T0 0/0' in x for x in logs), logs
    d = json.load(open(J.STATUS, encoding='utf-8'))
    assert d['hour']['cards'] == 3 and d['day']['cards'] == 3 and d['at_epoch'] > 0 and 'T0' in d['templates']


def test_a_dry_fill_prints_the_count_the_first_keys_and_the_tier_sizes(tmp_path, monkeypatch):
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    monkeypatch.setattr(J, 'GOAL_MODE', False)             # GOAL-CARDS 12-10: this reads the function-card fill (--functions)
    w = World(tmp_path, monkeypatch)
    tree = _tree({'tools/zz_bearing.py': _fn_text('b', 6), 'tools/aa_rest.py': _fn_text('r', 6)})
    logs = []
    made, _out = J.apply_pass(w.hub, dry=True, log=logs.append, fill=30, cap=30, tree=lambda: tree, count=lambda: 25,
                              jobs={'zz_bearing'}, rng=random.Random(3))
    assert made == 5 and w.hub.posted == 0 and not os.path.exists(J.STATE) and not os.path.exists(J.STATUS)
    s = next(x for x in logs if x.startswith('judge_audit_cards FILL'))
    assert 'would post 5' in s and 'tier 0: 1 file(s), 6 function(s)' in s and 'first keys: tools/zz_bearing.py::b' in s, s


def test_every_templates_card_keeps_the_one_title_shape_a_phone_seat_takes():
    """site's DM 94061 (engine 14:09Z): a seat takes ONLY a 'RSI-CARD RS###### Branch' title - a template, a variant and a part
    all keep judge_audit_cards' own shape, and the phone app's two readers take it"""
    import free_flow
    st = J.load_state('/nonexistent/none.json')
    J.load_templates(st)
    st['agg_t'] = {'T3': _dead()}
    J.evolve(st, NOW, log=Q)                                                            # a variant is born
    assert len(st['templates']) > len(J.SEED_TEMPLATES)
    for t in st['templates']:
        for part, n in ((1, 1), (2, 3)):
            title = J.title_of(41, {'row': 'tools/x.py:f', 'part': part, 'n': n, 'tpl': t['id']})
            assert re.fullmatch(r'\[D3\] RSI-CARD RS400041 Branch JUDGE-AUDIT: tools/x.py:f( part 2/3)?', title), title
            assert loop_v2.is_phone_card(title) and free_flow.phone_takeable({'title': title}), title


def test_the_windows_come_from_the_ledger_so_a_pruned_card_still_counts():
    """KEEP_S: 15 cards a minute would keep ~43,000 cards for two days in a state saved every 120 s; a resolved card leaves after
    KEEP_S and the 24 h line still counts it"""
    st = J.load_state('/nonexistent/none.json')
    J.migrate(st, lambda p: 0)
    old = NOW - 10 * 3600
    for i, credited in enumerate((True, False, True)):
        tid = 't_old%d' % i
        st['cards'][tid] = c = {'path': 'tools/x.py', 'name': 'f%d' % i, 'tier': 0, 'tpl': 'T0', 'at': R.now_iso(old)}
        J.record_post(st, c)
        st['judged'][tid] = {'at': R.now_iso(old + 60), 'credited': credited, 'noted': True, 'refuted': i == 2, 'filed': 'known'}
        J.record_judged(st, tid, c, credited, old + 60)
    J.count_resolved(st)
    before = J.window(st, NOW, 86400)
    assert before == {'cards': 3, 'judged': 3, 'credited': 2, 'survived': 1, 'fix_rows': 0, 'landed': 0}, before
    J.prune(st, NOW)
    assert st['cards'] == {} and st['judged'] == {} and J.window(st, NOW, 86400) == before
    assert J.window(st, NOW, 3600)['cards'] == 0
    J.prune(st, NOW + 3 * 86400)
    assert st['ledger'] == {}


def test_fix_cap_holds_new_rows_at_the_open_cap_and_files_them_when_a_row_closes(tmp_path, monkeypatch):
    """FIX-CAP (engine 12-03): 41 fix rows in 25 min flooded the board; at FIX_OPEN_MAX open rows a find for a new file waits"""
    w = World(tmp_path, monkeypatch)
    w.post()
    J.standing_row(w.st, w.hub, log=Q)
    assert J.file_fixes(w.st, w.hub, NOW, log=Q) == {'filed': 0, 'known': 0, 'rows': 0}       # seeds the known finds once
    monkeypatch.setattr(J, 'FIX_OPEN_MAX', 1)
    base = {'credited': True, 'noted': True, 'tag': 'd', 'defect': 'drops the failed days'}
    w.st['judged']['t_x1'] = dict(base, audit='tools/zz_one.py:f1', quote='a = [d for d in days if d.ok]  # one')
    w.st['judged']['t_x2'] = dict(base, audit='tools/zz_two.py:f2', quote='b = [d for d in days if d.ok]  # two')
    w.st['judged']['t_x3'] = dict(base, audit='tools/zz_two.py:f3', quote='c = [d for d in days if d.ok]  # three')
    logs = []
    assert J.file_fixes(w.st, w.hub, NOW, log=logs.append) == {'filed': 2, 'known': 0, 'rows': 1}
    fix = [p['title'] for p in w.hub.payloads if p['title'].startswith('[D2] AUDIT-FIX')]
    assert fix == ['[D2] AUDIT-FIX tools/zz_two.py: 2 findings'], fix                       # the file with more finds first
    assert not w.st['judged']['t_x1'].get('filed') and any('held 1 finding' in x for x in logs), logs
    assert J.file_fixes(w.st, w.hub, NOW + 60, log=Q)['rows'] == 0                             # still at the cap
    w.hub.tasks[w.st['judged']['t_x2']['filed']]['status'] = 'done'
    J.refresh_fixrows(w.st, w.hub, NOW + 120, log=Q)
    assert J.file_fixes(w.st, w.hub, NOW + 180, log=Q) == {'filed': 1, 'known': 0, 'rows': 1}   # a row closed: the held find files
    assert [p['title'] for p in w.hub.payloads if p['title'].startswith('[D2] AUDIT-FIX')][-1] == '[D2] AUDIT-FIX tools/zz_one.py: 1 findings'


# -- AUDIT-FIX red-first tests (t_261203181713fba6cf): 8 credited findings -----------------


def test_as_text_keeps_a_zero_instead_of_collapsing_it():
    # finding 1: str(text or '') collapses a zero input to ''; _as_text keeps the real text
    assert J._as_text(0) == '0'
    assert J._as_text(0.0) == '0.0'
    assert J._as_text(False) == 'False'
    assert J._as_text(None) == ''
    assert J._as_text('') == ''
    assert J._as_text('keep this') == 'keep this'


def test_functions_of_accepts_a_zero_input_without_collapsing_it():
    assert J.functions_of(0) == []
    assert J.functions_of(0.0) == []
    assert J.functions_of('') == []
    assert J.functions_of(None) == []


def test_parts_of_treats_none_source_as_no_source():
    # finding 2: None source stringified to 'None' -> must be no source -> []
    assert J.parts_of(None) == []
    assert J.parts_of('') == [(0, [''])]   # empty source keeps one empty part
    assert J.parts_of('a\nb\nc') == [(0, ['a', 'b', 'c'])]


def test_render_never_inverts_the_line_range_for_empty_lines():
    # finding 3: empty lines -> end = first - 1 -> inverted 'lines 5-4'; must clamp
    head = J.render('p.py', 'f', 1, 1, 5, [])
    assert 'lines 5-5' in head, head
    head2 = J.render('p.py', 'f', 1, 1, 5, ['a', 'b'])
    assert 'lines 5-6' in head2, head2


def test_select_excludes_a_path_missing_from_sources():
    # finding 4: a path missing from SOURCES yields rule None -> must exclude, not select all
    text = 'def keep_me(x):\n    return x\n\n\ndef drop_me(x):\n    return x\n\n'
    assert J.select('tools/not_in_sources.py', text) == []
    assert [f[0] for f in J.select('tools/bnh_gate.py', FILE_A)] == ['alpha', 'beta', 'gamma']


def test_card_body_treats_nan_ask_and_hint_as_missing():
    # finding 5: NaN ask/hint is truthy -> kept / concatenated; must be treated as missing
    tpl = {'id': 'T0', 'form': 'letter', 'ask': float('nan'), 'hint': float('nan')}
    c = {'row': 'r', 'src': '=== FILE x.py function f lines 1-1 ===\n+def f():\n+    return 1\n'}
    body = J.card_body(c, tpl)
    assert J.QUESTION in body, body
    assert 'nan' not in body.lower(), body


def test_task_id_creates_no_task_when_the_brief_is_missing():
    # finding 6: any truthy rel creates a task; only an existing brief may
    h = R.FakeHub([])
    tid = J._task_id(h, 'a title', 'lyra/current/brief/does-not-exist.md')
    assert tid is None
    assert h.posted == 0


def test_post_card_tier_nan_inf_oversized_falls_back_to_zero(tmp_path, monkeypatch):
    # finding 7: int(c.get('tier') or 0) raises on NaN/inf/oversized -> fall back to 0
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    h = R.FakeHub([])
    st = J.load_state(str(tmp_path / 'state.json'))
    c = {'src': '=== FILE x.py function f lines 1-1 ===\n+def f():\n+    return 1\n', 'key': 'k1', 'row': 'r', 'path': 'x.py', 'name': 'f', 'hash': 'abc123', 'part': 1, 'n': 1, 'tier': float('nan')}
    tid = J.post_card(st, h, c, NOW, dry=False, log=lambda *a: None)
    assert tid is not None
    assert st['cards'][tid]['tier'] == 0


def test_dry_post_pass_does_not_count_a_candidate_that_would_be_held(tmp_path, monkeypatch):
    # finding 8: dry mode counts even when post_card returns False -> count only would-be-posted
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    h = R.FakeHub([])
    st = J.load_state(str(tmp_path / 'state.json'))
    bad_line = "    key = '" + 'sk' + '-' + 'ab12' * 8 + "'  # paid model key"
    texts = {PATH: 'def audit(x):\n%s\n    return x\n' % bad_line}
    made = J.post_pass(st, h, texts, NOW, held=J.held_files(h), dry=True, log=lambda *a: None)
    assert made == 0
    assert h.posted == 0


def test_every_non_letter_card_says_only_a_real_case_counts():
    """JUDGE-REACH (t_26120401582354c7eb): 308 of 484 finds were T3's 'empty, zero, negative, NaN' and ~4 in 5 were refused in the
    standing reads. The sentence rides on the case and test forms, learned variants included; the letter form (the statistical
    faults a-d) has no such question and stays as it was."""
    c = {'row': 'r', 'src': '=== FILE x.py function f lines 1-1 ===\n+def f():\n+    return 1\n'}
    for form in ('case', 'test'):
        for hint in ('', 'Look first at the numbers: a division by zero, NaN, int against float, rounding, a sign.'):
            body = J.card_body(c, {'id': 'T9', 'form': form, 'ask': 'Name one case', 'hint': hint})
            assert J.REAL_ONLY in body and 'answer NONE' in body, (form, body[:600])
            assert body.index(J.REAL_ONLY) < body.index('ANSWER IN THIS FORM') < body.index('---- SOURCE TEXT S1'), form
    letter = J.card_body(c, J.SEED_TEMPLATES[0])
    assert 'REAL CASES ONLY' not in letter, letter[:600]
    one = J.card_body(c, {'id': 'T9', 'form': 'case', 'ask': 'Name one case', 'hint': ''}).splitlines()
    two = J.card_body(c, {'id': 'T8', 'form': 'case', 'ask': 'Name one case', 'hint': 'Look first at time.'}).splitlines()
    assert len(one) == len(two) and sum(1 for a, b in zip(one, two) if a != b) == 1, 'a variant still changes ONE line'


# ---------------- SLOT-ATTR: slot-level credit assignment ----------------

def _judged_state():
    """two templates whose only differing slot is task-strategy; test-write wins, fault-find loses"""
    st = J.load_state('/nonexistent/none.json')
    st['templates'] = [
        {'id': 'T1', 'form': 'test', 'ask': 'Write a pytest that fails on this function today', 'hint': '',
         'parent': '', 'born': '', 'retired': ''},
        {'id': 'T2', 'form': 'test', 'ask': ('Give one concrete input (the argument values) that makes this function '
                                             'return a wrong value, or raise where it should not'), 'hint': '',
         'parent': '', 'born': '', 'retired': ''},
    ]
    st['cards'] = {
        'c1': {'tpl': 'T1'},
        'c2': {'tpl': 'T2'},
    }
    st['judged'] = {'c1': {'credited': True}, 'c2': {'credited': False}}
    return st


def test_decompose_returns_the_four_slots():
    for tpl in (J.SEED_TEMPLATES[0], J.SEED_TEMPLATES[2]):
        slots = J.decompose(tpl)
        assert set(slots) == set(J.SLOTS)
        assert all(slots[s] for s in J.SLOTS)


def test_slot_format_reads_declared_metadata_and_stays_in_slot_values():
    # tool-format-rules must come from the declared slots metadata, never be
    # derived from the hint (the hint 'comparison/edge' words would yield
    # 'compare-edges', which is not in SLOT_VALUES['tool-format-rules'])
    tpl = {'id': 'T9', 'form': 'test', 'ask': 'Write a pytest that fails today',
           'hint': 'Look first at the comparisons and the edges: < against <=.',
           'slots': {'role': 'test-author', 'task-strategy': 'test-write',
                     'tool-format-rules': 'pytest block', 'reflection-control': 'open'}}
    got = J._slot_format(tpl)
    assert got in J.SLOT_VALUES['tool-format-rules'], got
    assert got == 'pytest block'
    # a template without slots metadata still falls back to a valid value
    bare = {'id': 'T8', 'form': 'test', 'ask': 'x', 'hint': 'an edge case'}
    assert J._slot_format(bare) in J.SLOT_VALUES['tool-format-rules']


def test_slot_format_with_a_list_slots_falls_back_without_crashing():
    # CODEX-VERIFY finding 1 (row t_2612040646213e5817): slots as a nonempty list crashed
    # with AttributeError: 'list' object has no attribute 'get'
    tpl = {'form': 'case', 'slots': ['name the line']}
    assert J._slot_format(tpl) == 'name the line'
    tpl = {'ask': 'Name one failing input', 'slots': ['pytest block']}
    assert J._slot_format(tpl) in J.SLOT_VALUES['tool-format-rules']


def test_slot_format_without_form_reads_the_ask_not_a_pytest_default():
    # CODEX-VERIFY finding 2 (row t_2612040646213e5817): no declared format and no form must not
    # be credited as 'pytest block' when the ask asks for a case
    tpl = {'ask': 'Name one failing input', 'hint': ''}
    assert J._slot_format(tpl) == 'name the line'


def test_slot_credit_attributes_each_judged_card_to_all_four_slots():
    st = _judged_state()
    sc = J.slot_credit(st)
    assert set(sc) == set(J.SLOTS)
    assert sc['role']['test-author'] == {'wins': 1, 'judged': 2}
    assert sc['task-strategy']['test-write'] == {'wins': 1, 'judged': 1}
    assert sc['task-strategy']['fault-find'] == {'wins': 0, 'judged': 1}


def test_load_bearing_slot_picks_the_slot_that_splits_the_win_stream():
    st = _judged_state()
    assert J.load_bearing_slot(st) == 'task-strategy'


def test_load_bearing_slot_empty_without_judged_data():
    st = J.load_state('/nonexistent/none.json')
    J.load_templates(st)
    assert J.load_bearing_slot(st) == ''


def test_slot_attribution_load_is_the_leave_one_out_drop():
    st = _judged_state()
    att = J.slot_attribution(st)
    assert att['total'] == 2 and abs(att['overall'] - 0.5) < 1e-9
    ts = att['task-strategy']
    assert ts['load'] > 0
    assert ts['best_value'] == 'test-write' and abs(ts['best_rate'] - 1.0) < 1e-9
    for s in ('role', 'tool-format-rules', 'reflection-control'):
        assert att[s]['load'] == 0.0


def test_variant_moves_the_load_bearing_slot_when_judged_data_exists(tmp_path, monkeypatch):
    st = _judged_state()
    J.load_templates(st)
    st['agg_t'] = {'T1': {'cards': 1, 'judged': 1, 'credited': 1, 'win': 1, 'refuted': 0, 'tail': [['c1', 1]]},
                   'T2': {'cards': 1, 'judged': 1, 'credited': 0, 'win': 0, 'refuted': 0, 'tail': [['c2', 0]]}}
    before = len(J.live_templates(st))
    new = J.variant(st, NOW, log=lambda *a: None)
    assert new['parent'] == 'T1'
    assert new.get('slot') == 'task-strategy'
    old_slots = J.decompose(J.tpl_of(st, 'T1'))
    assert new.get('slot') == 'task-strategy'
    assert new['slots'] == {**old_slots, 'task-strategy': new['slots']['task-strategy']}
    assert new['slots']['task-strategy'] != old_slots['task-strategy']
    assert len(J.live_templates(st)) == before + 1


def test_variant_falls_back_to_one_line_hint_without_judged_data():
    st = J.load_state('/nonexistent/none.json')
    J.load_templates(st)
    best = dict(J.SEED_TEMPLATES[0])
    st['agg_t'] = {'T0': {'cards': 20, 'judged': 20, 'win': 6, 'credited': 6, 'tail': [['t%d' % i, int(i % 3 == 0)] for i in range(20)]},
                   'T3': {'cards': 0, 'judged': 0}}
    new = J.variant(st, NOW, log=lambda *a: None)
    assert new.get('slot') is None
    assert new['ask'] == best['ask'] and new['form'] == best['form'] and new['hint']
    assert new['parent'] == 'T0'


# ---------------- AUDIT-FIX t_261204151249afa8b1: 26 credited findings (11 fixed here, 15 refuted on the row) -----------------

def test_read_card_keeps_the_answer_when_the_brief_artifact_is_gone(tmp_path, monkeypatch):
    # finding 5: the brief read shared the answer's try block, so a gone brief discarded an answer that was read
    w = World(tmp_path, monkeypatch)
    w.post()
    tid = w.card('alpha')
    w.hub.answer(tid, 'ANSWER: b - the accounts share one path\nQUOTE: S1 | %s' % QUOTE)
    real = w.hub.call

    def call(path, payload=None, tries=None, timeout=None):
        if path.startswith('/api/artifacts/read?rel=x/current/jac-'):
            raise RuntimeError('HTTP 404 not found ' + path)        # what the hub raises on a gone artifact
        return real(path, payload, tries=tries, timeout=timeout)

    w.hub.call = call
    got = J.read_card(w.hub, tid)
    assert got[0] == 'ok' and got[2], got                           # the answer survives the gone brief
    assert got[3] == ''


def test_standing_row_is_kept_when_the_hub_answers_without_a_task(tmp_path, monkeypatch):
    # finding 6: {'task': None} for the existing standing row must keep it, never duplicate it
    w = World(tmp_path, monkeypatch)
    rid = J.standing_row(w.st, w.hub, log=Q)
    real = w.hub.call

    def call(path, payload=None, tries=None, timeout=None):
        if path == '/api/v2/tasks/' + rid:
            return {'task': None}                                   # the row exists but the hub shows no task
        return real(path, payload, tries=tries, timeout=timeout)

    w.hub.call = call
    assert J.standing_row(w.st, w.hub, log=Q) == rid
    assert w.st['standing'] == rid
    assert len([p for p in w.hub.payloads if p['title'] == J.STANDING_TITLE]) == 1


def test_job_files_scans_the_b4l_run_line(tmp_path):
    # finding 7: only argv was scanned; the docstring promises the b4l_run line too (module names, as tiers_of reads them)
    jobs = tmp_path / 'jobs.json'
    jobs.write_text(json.dumps({'jobs': [{'enabled': True, 'b4l_run': 'tools/only_b4l.py --apply'}]}), encoding='utf-8')
    assert J.job_files(str(jobs)) == {'only_b4l'}
    assert J.job_files(str(tmp_path / 'none.json')) == set()


def test_fn_records_skips_a_held_function(tmp_path):
    # finding 9: held (path, name) pairs were never honored - only the file-level hold was
    tree = _tree({'tools/aa_held.py': _fn_text('x', 4)})
    index = J.index_of(tree, path=str(tmp_path / 'index.json'))
    tiers = {'tools/aa_held.py': 1}
    fns = J.fn_records(tree, index, tiers)
    assert [f['name'] for f in fns] == ['x%02d' % i for i in range(4)]
    fns2 = J.fn_records(tree, index, tiers, {('tools/aa_held.py', 'x01')})
    assert [f['name'] for f in fns2] == ['x00', 'x02', 'x03']
    assert J.fn_records(tree, index, tiers, {'tools/aa_held.py'}) == []       # the file-level hold keeps working


def test_find_keys_preserves_quote_case():
    # finding 10: the dedup key lowercased the quote, collapsing case-distinct source lines into one key
    assert J.find_keys('p.py', 'fn', 'T', 'Foo Bar') == ['fn|p.py|fn|T', 'q|p.py|Foo Bar']


def test_prune_keeps_a_card_pending_only_its_refute_or_only_its_fix_row():
    # finding 11: 'and' pruned a card waiting on just one of its refute card / fix row
    st = {'judged': {'t1': {'credited': True, 'noted': True, 'audit': True, 'refuted': False, 'filed': True,
                            'at': R.now_iso(NOW - J.KEEP_S - 5)}},
          'cards': {'t1': 'card'}, 'ledger': {}}
    J.prune(st, NOW)
    assert 't1' in st['judged'] and 't1' in st['cards']


def test_yield_line_breaks_ties_by_ascending_key():
    # finding 12: reverse=True ordered tied buckets by DESCENDING key instead of the normal ascending tie-break
    st = J.load_state('/nonexistent/none.json')
    st['agg'] = {'1|b.py|T0': {'win': 3, 'judged': 6}, '0|a.py|T0': {'win': 3, 'judged': 6}}
    line = J.yield_line(st)
    assert 'best 0|a.py|T0 3/6, 1|b.py|T0 3/6' in line, line


def test_post_pass_counts_open_refute_cards_in_the_open_cap(tmp_path, monkeypatch):
    # finding 15: an open refute card is an unjudged phone card too; the OPEN_MAX cap must count it
    monkeypatch.setattr(J, 'OPEN_MAX', 3)
    w = World(tmp_path, monkeypatch)
    assert w.post() == 3
    tid = w.card('alpha')
    w.answer(tid)
    w.harvest()                                                  # alpha judged; its refute card is open
    w.texts = {PATH: FILE_A.replace('max(1, len(shared_path))', 'max(2, len(shared_path))')}
    assert w.post() == 0                                         # 2 unjudged + 1 open refute = OPEN_MAX: nothing more posts


def test_phase_line_sums_the_rounded_phases():
    # finding 20: the total was rounded from the raw sum and could disagree with the displayed phases
    assert J.phase_line([('read', 0.4), ('post', 0.4)]) == 'judge_audit_cards: pass 0 s (read 0, post 0)'
    assert J.phase_line([('read', 0.6), ('post', 0.6)]) == 'judge_audit_cards: pass 2 s (read 1, post 1)'


def test_post_prepare_consumes_no_card_number_when_held_or_dry(tmp_path, monkeypatch):
    # finding 21: st['n'] advanced before the leak/dry checks, burning card numbers on cards that never posted
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    st = J.load_state(str(tmp_path / 'state.json'))
    bad = {'row': 'r', 'src': "=== FILE x.py function f lines 1-1 ===\n+def f():\n+    key = '" + 'sk' + '-' + 'ab12' * 8 + "'\n",
           'key': 'k', 'path': 'x.py', 'name': 'f', 'hash': 'h', 'part': 1, 'n': 1}
    assert J.post_prepare(st, bad, log=Q) == '' and st['n'] == 0, st['n']
    good = {'row': 'r', 'src': '=== FILE x.py function f lines 1-1 ===\n+def f():\n+    return 1\n',
            'key': 'k2', 'path': 'x.py', 'name': 'f', 'hash': 'h', 'part': 1, 'n': 1}
    assert J.post_prepare(st, good, dry=True, log=Q) is True and st['n'] == 0
    job = J.post_prepare(st, good, log=Q)
    assert isinstance(job, dict) and st['n'] == 1 and job['title'] == J.title_of(1, good)


def test_slot_format_names_the_line_for_a_wrong_ask():
    # finding 24: 'wrongly' missed asks like 'Which line is wrong?'
    assert J._slot_format({'ask': 'Which line is wrong?'}) == 'name the line'


def test_pools_sorts_unaudited_first_with_iso_stamps():
    # finding 8, pinned at the REAL shape: post_record writes ISO stamps (R.now_iso), never epochs, so the sort never
    # mixes types and the unaudited ('') functions sort first
    st = {'seen': set(), 'audited': {'a.py::foo': R.now_iso(1735689600)}}
    fns = [{'path': 'a.py', 'name': 'foo', 'parts': 1, 'hash': 'h', 'first': 10},
           {'path': 'a.py', 'name': 'bar', 'parts': 1, 'hash': 'h2', 'first': 5}]
    got = J.pools(st, fns, [{'id': 'T0'}])
    assert [x[3] for x in got['T0']['a.py']] == [J.key_of('a.py', 'bar', 1, 'h2'), J.key_of('a.py', 'foo', 1, 'h')], got

# ---------------- AUDIT-FIX t_2612061121462ae12e: 21 credited findings (4 fixed here, 17 refuted on the row) ----------------
def test_standing_row_recreates_the_row_when_the_hub_says_it_is_gone(tmp_path, monkeypatch):
    # finding 1: an aim_gone exception left `raw` unbound, so the gone row crashed instead of being remade
    import sys
    import types

    class H:
        def call(self, path, payload=None):
            if path == '/api/v2/tasks/old':
                raise ValueError('gone')
            if path == '/api/artifacts':
                return {'rel': 'rel'}
            raise AssertionError(path)

    monkeypatch.setitem(sys.modules, 'lead_mastery', types.SimpleNamespace(aim_gone=lambda e: True))
    monkeypatch.setattr(J, '_task_id', lambda h, title, rel, **kw: 'newid')
    st = {'standing': 'old'}
    assert J.standing_row(st, H(), log=Q) == 'newid'
    assert st['standing'] == 'newid'


def test_file_fixes_files_two_survivors_that_share_a_function_key(tmp_path, monkeypatch):
    # finding 2: the first survivor's 'pending' marker read back as a known row, so the second was never filed
    w = World(tmp_path, monkeypatch)
    w.st['known'] = {}                                   # the known finds are seeded already
    w.st['cards'] = {'c1': {'path': PATH, 'name': 'alpha', 'tpl': 'T0'},
                     'c2': {'path': PATH, 'name': 'alpha', 'tpl': 'T0'}}
    base = {'credited': True, 'audit': PATH + ':alpha', 'noted': True, 'tag': 'b'}
    w.st['judged'] = {'c1': dict(base, quote='one quote', defect='d1'),
                      'c2': dict(base, quote='two quote', defect='d2')}
    assert J.find_keys(PATH, 'alpha', 'b', 'one quote')[0] == J.find_keys(PATH, 'alpha', 'b', 'two quote')[0]
    assert J.file_fixes(w.st, w.hub, NOW, log=Q) == {'filed': 2, 'known': 0, 'rows': 1}


def test_main_reads_max_with_no_value_as_the_default_cap(monkeypatch):
    # finding 7: `--max` with no value raised IndexError; --fill already falls back on a missing value
    got = {}
    monkeypatch.setattr(J, 'apply_pass', lambda h, dry=False, cap=0, fill=None: got.update(cap=cap, dry=dry, fill=fill))
    monkeypatch.setattr(R, 'hub', lambda: None)
    assert J.main(['--apply', '--max']) == 0
    assert got['cap'] == J.PER_PASS
    assert J.main(['--apply', '--max', '5']) == 0
    assert got['cap'] == 5


def test_parse_blob_counts_no_extra_line_for_the_final_newline():
    # finding 15: re.split leaves an empty string after a final newline, so every real file counted one line too many
    assert J.parse_blob('def a():\n    return 1\n')['lines'] == 2
    assert J.parse_blob('')['lines'] == 0


def _survive_all(w):
    """the shape of the test above: three finds survive their refute card, the known ones are seeded first"""
    w.post()
    rid = J.standing_row(w.st, w.hub, log=Q)
    J.file_fixes(w.st, w.hub, NOW, log=Q)                                                       # seeds the known finds once
    for name, letter, quote in (('alpha', 'a', QUOTE), ('gamma', 'c', QUOTE_G)):
        w.answer(w.card(name), letter=letter, quote=quote, defect='the %s defect' % name)
    w.harvest()
    for name, quote in (('alpha', QUOTE), ('gamma', QUOTE_G)):
        w.hub.answer(w.st['judged'][w.card(name)]['refute'], 'ANSWER: STANDS - the claim is real\nQUOTE: S1 | %s' % quote)
    w.harvest()
    return rid


class DiedBeforeSave(Spy):
    """the hub made the fix row and the pass died before it saved its state: the next pass finds the row on the hub only"""
    def call(self, path, payload=None, tries=None, timeout=None):
        out = super().call(path, payload, tries=tries, timeout=timeout)
        if path == '/api/v2/tasks' and payload.get('brief_rel'):
            tid = out['task']['id']
            self.rows.append({'id': tid, 'status': 'todo', 'brief_rel': payload['brief_rel'], 'title': payload['title']})
        return out


def test_a_brief_the_hub_already_holds_in_an_open_row_gets_no_second_row(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.hub = DiedBeforeSave()
    w.hub.tasks[J.GATE_FIX_ROW] = {'id': J.GATE_FIX_ROW, 'status': 'done', 'evidence': [], 'events': []}
    _survive_all(w)
    st0 = json.loads(json.dumps(w.st))                         # the state as it was before the pass that dies
    assert J.file_fixes(w.st, w.hub, NOW, log=Q)['rows'] == 1
    mk = lambda: [p for p in w.hub.payloads if p['title'].startswith('[D2] AUDIT-FIX')]       # noqa: E731
    assert len(mk()) == 1
    w.st = st0                                                  # the save never happened: the local state knows no fix row
    out = J.file_fixes(w.st, w.hub, NOW + 600, log=Q)
    assert out['rows'] == 1 and len(mk()) == 1, (out, len(mk()))           # adopted, not made again
    rid = next(iter(w.st['fixrows']))
    assert rid == next(r['id'] for r in w.hub.rows if r['title'].startswith('[D2] AUDIT-FIX')) and w.st['fixrows'][rid]['file'] == PATH
    w.st = json.loads(json.dumps(st0))
    J.file_fixes(w.st, w.hub, NOW + 1200, log=Q)
    assert len(mk()) == 1                                        # a third pass: still the one create


def test_a_closed_hub_row_with_the_brief_is_not_adopted_and_an_unreadable_hub_does_not_block_filing(tmp_path, monkeypatch):
    rows = [{'id': 't_old', 'status': 'done', 'brief_rel': 'x/current/b.md'}]
    h = Spy(rows)
    assert J.hub_open_row(h, 'x/current/b.md') == '' and J.hub_open_row(h, '') == ''
    h.rows.append({'id': 't_open', 'status': 'todo', 'brief_rel': 'x/current/b.md'})
    assert J.hub_open_row(h, 'x/current/b.md') == 't_open'

    class Down(Spy):
        def call(self, path, payload=None, tries=None, timeout=None):
            if path.startswith('/api/v2/tasks?'):
                raise RuntimeError('hub down')
            return super().call(path, payload, tries=tries, timeout=timeout)
    assert J.hub_open_row(Down(rows), 'x/current/b.md') == ''


class Paged(Spy):
    """the live hub: one page holds only the newest rows, the older ones are reached by the next cursor"""

    def __init__(self, rows, page=2):
        super().__init__(rows)
        self.page, self.lists = page, 0

    def call(self, path, payload=None, tries=None, timeout=None):
        if path.startswith('/api/v2/tasks?'):
            self.lists += 1
            start = int(path.split('after=', 1)[1]) if 'after=' in path else 0
            nxt = start + self.page
            return {'tasks': self.rows[start:nxt], 'next': str(nxt) if nxt < len(self.rows) else ''}
        return super().call(path, payload, tries=tries, timeout=timeout)


# HUB-OPEN-ROW (polaris's review of 94e97b4f, High): the list page holds only the newest ~10 min of the board while the
# pass runs every 900 s - a fix row made one pass earlier must still be found.
def test_hub_open_row_walks_the_list_to_an_older_row():
    rows = [{'id': 't_new%d' % i, 'status': 'todo', 'brief_rel': 'a/current/b.md'} for i in range(5)]
    rows.append({'id': 't_old', 'status': 'todo', 'brief_rel': 'the/one/brief.md'})
    assert J.hub_open_row(Paged(rows), 'the/one/brief.md') == 't_old'


def test_hub_open_row_stops_at_the_page_cap():
    rows = [{'id': 't_%d' % i, 'status': 'todo', 'brief_rel': 'a/current/b.md'} for i in range(40)]
    h = Paged(rows)
    assert J.hub_open_row(h, 'not/there.md') == ''
    assert h.lists == 20                                       # AUDIT-FIX t_2612100809326739e4 finding 7: cap raised 5 -> 50 pages (a page-6 match is found); this 40-row board exhausts at 20 lists, still bounded


def test_hub_open_row_never_adopts_a_blank_brief():
    # polaris's review of 94e97b4f (Medium): the live page carries rows with brief_rel '' - the guard is what stops
    # adopting one of them when the published rel is ''
    assert J.hub_open_row(Spy([{'id': 't_blank', 'status': 'todo', 'brief_rel': ''}]), '') == ''


def test_an_already_judged_none_is_never_filed_as_a_find():
    # JUDGE-NONE (row t_261208094424679eab): 379 credited "NONE - <why>" answers waited to be filed on fix rows
    one = {'credited': True, 'audit': 'tools/x.py:f', 'noted': True}
    st = {'judged': {'a': dict(one, defect='NONE \u2014 no comparison fault is visible'), 'b': dict(one, defect='drops the failed days'),
                     'c': dict(one, defect='None ids make the sort raise KeyError')}}
    assert [tid for tid, _j in J.survivors(st)] == ['b', 'c']


# -- PASS-FAST (engine 12-09): the pass finishes inside the job's 300 s limit ---------------------------------------------------------
def test_a_real_pass_skips_when_another_pass_holds_the_state_lock_and_a_dry_run_never_waits(tmp_path, monkeypatch):
    """measured 12-09: one dry run sat 118 s on the state lock of a live pass; the job's limit is 300 s"""
    import time
    monkeypatch.setattr(J, 'STATE', str(tmp_path / 'state.json'))
    monkeypatch.setattr(J, 'LOCK_WAIT_S', 0.3)
    w = World(tmp_path, monkeypatch)
    with open(J.STATE + '.lock', 'w') as f:
        f.write('%d:other' % os.getppid())                # a live owner, another process: the lock is not broken (LOCK-LEAK:
                                                          # a lock naming THIS process with no live take is its own leftover)
    logs, t0 = [], time.monotonic()
    assert J.apply_pass(w.hub, log=logs.append, fetch=lambda p: FILE_A if p == PATH else None) == (0, {})
    assert time.monotonic() - t0 < 5 and w.hub.posted == 0 and any('this pass skips' in x for x in logs)
    t0 = time.monotonic()
    made, _out = J.apply_pass(w.hub, dry=True, log=lambda *a: None, fetch=lambda p: FILE_A if p == PATH else None)
    assert made == 3 and time.monotonic() - t0 < 5


def test_the_fill_posts_what_is_ready_when_its_deadline_passes(tmp_path, monkeypatch):
    import time
    w = World(tmp_path, monkeypatch)
    tree, fns = _world_fns(tmp_path, {'tools/zz_bearing.py': _fn_text('b', 20)}, {'tools/zz_bearing.py': 0})
    real = J.post_prepare

    def slow(*a, **k):
        time.sleep(0.1)
        return real(*a, **k)
    monkeypatch.setattr(J, 'post_prepare', slow)
    made, _open = J.fill_pass(w.st, w.hub, tree, fns, NOW, level=30, count=lambda: 0, log=Q, deadline=time.monotonic() + 0.35)
    assert 0 < made < 18 and w.hub.posted == made and len(w.st['cards']) == made, (made, w.hub.posted)


# -- PHONE-FILL-WARM (engine_helper 12-09, row t_2612091257489bd8e9): the window counts from the FIRST card, not the pass start ------------
def test_fill_cut_is_the_later_of_the_deadline_and_warm_after_the_first_card_never_past_hard():
    assert J.fill_cut(None, 5.0, 60.0, 100.0) is None                                   # no deadline, no cut
    assert J.fill_cut(60.0, None, 60.0) == 60.0                                         # before the first card: the deadline
    assert J.fill_cut(60.0, 90.0, 60.0) == 150.0                                        # the first card came at 90 s: 60 s more
    assert J.fill_cut(60.0, 10.0, 60.0) == 70.0 and J.fill_cut(60.0, 10.0, 0.0) == 60.0  # warm_s 0 is the old rule
    assert J.fill_cut(60.0, 90.0, 60.0, hard=150.0) == 150.0 and J.fill_cut(60.0, 100.0, 60.0, hard=150.0) == 150.0
    assert J.fill_cut(60.0, 90.0, 60.0, hard=40.0) == 60.0                              # a hard cut never goes before the deadline


def test_a_slow_first_card_does_not_use_up_the_fill_window(tmp_path, monkeypatch):
    """measured 12-09: the first card of a pass built the source index (35-90 s) and the 60 s window was over: 1, 9, 2, 1 cards a pass.
    Here the first card takes longer than the whole deadline; with warm_s the rest still go, without it only that one does."""
    import time
    tree, fns = _world_fns(tmp_path, {'tools/zz_bearing.py': _fn_text('b', 20)}, {'tools/zz_bearing.py': 0})
    real = J.post_prepare

    def run(**kw):
        w = World(tmp_path / ('w%d' % len(kw)), monkeypatch)
        first = []

        def slow_first(*a, **k):
            if not first:
                first.append(1)
                time.sleep(0.4)                              # the one-off index
            return real(*a, **k)
        monkeypatch.setattr(J, 'post_prepare', slow_first)
        made, _o = J.fill_pass(w.st, w.hub, tree, fns, NOW, level=12, count=lambda: 0, log=Q, deadline=time.monotonic() + 0.1, **kw)
        return made
    assert run() == 1                                          # the old rule: the window was over after the first card
    assert run(warm_s=5.0) == 12                               # red before: only 1; now the level is met
    assert run(warm_s=5.0, hard=time.monotonic()) == 1         # but never past the hard cut (the harvest still has to run)


# --- AUDIT-FIX (row t_2612100809326739e4): the seat's findings, red first ---

def test_parse_blob_broken_trailing_newline_line_count():
    """findings 1/11/19: the SyntaxError path counts lines like the success path (no trailing-empty line)"""
    assert J.parse_blob('def broken(:\n    pass\n')['lines'] == 2
    assert J.parse_blob('def f(\n')['lines'] == 1
    assert J.parse_blob('def f():\n    pass\n')['lines'] == 2


def test_credited_find_letter_strip_keeps_word_initial():
    """finding 3: a leading a-d letter of a WORD (Because) is not an answer letter and must survive"""
    c = {'row': 'tools/x.py:f', 'path': 'tools/x.py'}
    v = {'answer': 'Because the counter is never incremented', 'quote': 'x = 1'}
    f = J.credited_find({}, object(), c, v, {'id': 'T0', 'form': 'letter'}, 'T1', '', '', log=lambda *a: None)
    assert f['defect'].startswith('Because')
    v2 = {'answer': 'b) the counter is never incremented', 'quote': 'x = 1'}
    f2 = J.credited_find({}, object(), c, v2, {'id': 'T0', 'form': 'letter'}, 'T1', '', '', log=lambda *a: None)
    assert f2['defect'] == 'the counter is never incremented'


def test_qr_sha_at_forms():
    """finding 6: '@ <sha>' and '@ master <sha>' name the reviewed sha as documented"""
    assert J.qr_sha('@ abcdef1') == 'abcdef1'
    assert J.qr_sha('@ master abcdef1') == 'abcdef1'
    assert J.qr_sha('at origin/master abcdef1') == 'abcdef1'
    assert J.qr_sha('origin/master abcdef1') == 'abcdef1'


class _Pages:
    def __init__(self, pages):
        self.pages = pages
        self.calls = 0

    def call(self, path, payload=None, tries=None, timeout=None):
        self.calls += 1
        rows, nxt = self.pages[min(self.calls - 1, len(self.pages) - 1)]
        return {'tasks': rows, 'next': nxt}


def test_hub_open_row_finds_match_beyond_page_five():
    """finding 7: a match on page 6 is found, not missed for a duplicate filing"""
    filler = [{'id': 'x%d' % i, 'brief_rel': 'other', 'status': 'todo'} for i in range(300)]
    pages = [(filler, 'c%d' % i) for i in range(5)] + [([{'id': 'r6', 'brief_rel': 'rel/x.md', 'status': 'todo'}], '')]
    assert J.hub_open_row(_Pages(pages), 'rel/x.md') == 'r6'


def test_hub_open_row_id_zero_is_found():
    """finding 8: id 0 is a real id, not a missing one"""
    h = _Pages([([{'id': 0, 'brief_rel': 'rel/x.md', 'status': 'todo'}], '')])
    assert J.hub_open_row(h, 'rel/x.md') == '0'


def test_ready_branch_text_unread_row_is_held():
    """finding 10: an unreadable/empty task response is held (None, None), never treated as no-READY"""
    class H:
        def call(self, path, payload=None, **kw):
            return None

    class H2:
        def call(self, path, payload=None, **kw):
            return {}

    assert J.ready_branch_text(H(), 'rid1', 'tools/x.py', log=lambda *a: None) == (None, None)
    assert J.ready_branch_text(H2(), 'rid1', 'tools/x.py', log=lambda *a: None) == (None, None)


def test_qr_source_blank_line_is_none(monkeypatch):
    """finding 16: a blank cited line fails closed (None), never an empty quote"""
    import types
    monkeypatch.setattr(J.subprocess, 'run',
                        lambda *a, **k: types.SimpleNamespace(returncode=0, stdout='one\n\nthree\n'))
    assert J.qr_source('abc1234', 'tools/x.py', 2) is None
    assert J.qr_source('abc1234', 'tools/x.py', 1) == 'one'


def test_quality_finds_empty_answer_not_consumed():
    """finding 5: an answer with no note texts is not marked parsed, so later notes are re-read"""
    class H:
        def call(self, path, payload=None, **kw):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 'r1', 'status': 'done', 'title': '[D2] QUALITY-REVIEW tools/x.py: review'}]}
            return {'task': {'title': '[D2] QUALITY-REVIEW tools/x.py: review', 'events': []}}

    st = {}
    J.quality_finds(st, H(), log=lambda *a: None)
    assert 'r1' not in st.get('qrows', {})


def test_count_resolved_pending_refute_not_counted():
    """finding 13: a credited find whose refute card has not resolved is not counted as a survivor yet"""
    st = {'judged': {
            't1': {'credited': True, 'noted': True, 'refute': 'r1', 'at': '2026-12-10T00:00:00Z'},
            't2': {'credited': True, 'noted': True, 'refute': 'r2', 'refuted': False, 'at': '2026-12-10T00:00:00Z'}},
          'cards': {'t1': {'path': 'tools/x.py', 'tpl': 'T0'}, 't2': {'path': 'tools/x.py', 'tpl': 'T0'}}}
    J.count_resolved(st)
    assert not st['judged']['t1'].get('counted')
    assert st['judged']['t2'].get('counted') is True


def test_file_fixes_second_survivor_same_keys_is_known():
    """finding 4: the second same-pass survivor on the same keys is known (pending), not filed twice"""
    class H:
        def call(self, path, payload=None, **kw):
            return {}

    j1 = {'credited': True, 'noted': True, 'audit': 'tools/x.py:fn', 'tag': 'T1', 'defect': 'd',
          'quote': 'x = 1', 'test': '', 'tpl': 'T0', 'at': '2026-12-10T00:00:00Z'}
    j2 = dict(j1)
    st = {'judged': {'a1': j1, 'a2': j2}, 'cards': {}, 'known': {}, 'qfinds': []}
    J.file_fixes(st, H(), 1795400000.0, log=lambda *a: None)
    assert str(j2.get('filed') or '').startswith('known:')


def test_file_fixes_known_qfind_leaves_queue():
    """finding 17: a known duplicate qfind leaves st['qfinds'] instead of re-hitting every pass"""
    class H:
        def call(self, path, payload=None, **kw):
            return {}

    f = {'tid': 'r9', 'path': 'tools/x.py', 'name': 'L3', 'tag': 'QR', 'defect': 'd', 'quote': 'x = 1',
         'row': 'r9', 'bucket': ('qr', 'tools/x.py', 'Q0'), 'tpl': 'Q0', 'qr': True}
    known = {k: 'rid9' for k in J.find_keys(f['path'], f['name'], f['tag'], f['quote'])}
    st = {'judged': {}, 'cards': {}, 'known': known, 'qfinds': [f]}
    J.file_fixes(st, H(), 1795400000.0, log=lambda *a: None)
    assert st['qfinds'] == [] and f.get('filed') == 'rid9'


def test_card_body_nan_form_falls_back_to_letter():
    """finding 15: a NaN form (empty spreadsheet cell) reads as the letter form, never a FORMS KeyError"""
    c = {'row': 'tools/x.py:f', 'path': 'tools/x.py', 'src': 'SRC TEXT', 'part': 1, 'n': 1, 'name': 'f', 'hash': 'abc'}
    text = J.card_body(c, tpl={'id': 'T9', 'form': float('nan'), 'ask': 'Q?'})
    assert 'THE QUESTION' in text


def test_fill_pass_dry_held_part_does_not_consume_want(monkeypatch):
    """finding 18: in a dry pass a held part is skipped and replaced by a spare, not counted as made"""
    calls = []

    def fake_post(st_, h_, c_, now_, dry=False, log=print):
        calls.append(1)
        return '' if len(calls) == 1 else 'tid%d' % len(calls)

    monkeypatch.setattr(J, 'post_card', fake_post)
    monkeypatch.setattr(J, 'card_of', lambda *a, **k: {})
    monkeypatch.setattr(J, 'pools', lambda *a, **k: {'T0': {'tools/x.py': [('', 1, 1, 'k', 0)]}})
    monkeypatch.setattr(J, 'draw', lambda *a, **k: iter([{'fi': 0, 'part': 1, 'tpl': {'id': 'T0'}, 'key': 'k'}] * 6))
    made, _open = J.fill_pass({}, object(), {}, [{'path': 'tools/x.py', 'tier': 0, 'name': 'f', 'first': 1, 'hash': 'h', 'parts': 1}],
                              NOW, level=3, dry=True, log=lambda *a: None, count=lambda: 0)
    assert made == 3 and len(calls) == 4


def test_main_max_without_value_uses_default_cap(monkeypatch):
    """finding 12: --max with a missing/non-numeric value falls back like --fill, never ValueError"""
    import types
    caps = []
    monkeypatch.setitem(sys.modules, 'gain_cards',
                        types.SimpleNamespace(capped=lambda fn, cap, dry: caps.append(cap)))
    assert J.main(['--apply', '--max', '--dry']) == 0
    assert caps == [J.PER_PASS]
