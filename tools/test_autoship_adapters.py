"""tools/autoship_adapters.py against a REAL temporary git repo (origin + a master clone tracking it) and a fake box, store and
ship_route. The plants are the brief's: an evidence number missing from the read commit, ALREADY LIVE, an unmapped knob; and the
engine-ship traps (a stale row, two live-fan runs of one coin, a prereg not before the send)."""
import json
import os
import pathlib
import subprocess
import sys
import time
import types

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import autoship as A  # noqa: E402
import autoship_adapters as X  # noqa: E402
import ship_evidence_check as E  # noqa: E402

TEMPLATE = "#!/bin/bash\ncd ~/engine_loop/s4\nT=XRP9mT_C\nKNOB='{\"B4L_TP_LEVEL\": \"1:0.8\"}'\necho run\n"
KEEP_LOG = ('t1 DOGE9mT_C lm send try 1: "/home/b/engine_loop/coin_hunt/send_DOGE9mT_C_%d.out"\n'
            't2 DOGE9mT_C lm read 1: {"error": "rows not all back"}\n'
            't3 DOGE9mT_C lm read 2: {"STACK": {"starts": 91, "better": 79, "worse": 12, "sign_p": 0.0, "median": 3302.82, '
            '"base_median": 3046.8, "deaths": 0, "low_worse": 43}, "BASE": {"deaths": 0}}\nt4 DONE\n')
RUNNING_LOG = ('t1 DOGE9mT_C lm send try 1: "/x/send_DOGE9mT_C_%d.out"\nt2 DOGE9mT_C lm read 1: {"error": "rows not all back"}\n')
DROP_LOG = KEEP_LOG.replace('"better": 79, "worse": 12', '"better": 29, "worse": 62')


@pytest.fixture(autouse=True)
def no_ship_log(tmp_path, monkeypatch):
    monkeypatch.setattr(X, 'SHIP_LOG', str(tmp_path / 'no_ship_log.jsonl'))      # the real log would make today's rows stale


def sh(cwd, *a):
    return subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


@pytest.fixture
def repo(tmp_path):
    origin, work = str(tmp_path / 'origin.git'), str(tmp_path / 'work')
    subprocess.run(['git', 'init', '-q', '--bare', origin], check=True)
    subprocess.run(['git', 'clone', '-q', origin, work], check=True, capture_output=True)
    sh(work, 'config', 'user.email', 't@t')
    sh(work, 'config', 'user.name', 't')
    sh(work, 'checkout', '-q', '-b', 'master')
    os.makedirs(os.path.join(work, 'master_builds'))
    os.makedirs(os.path.join(work, 'studies'))
    open(os.path.join(work, X.STUDY), 'w', newline='\n').write('# MATH STUDY\n')
    open(os.path.join(work, X.FRESH_PREREG), 'w', newline='\n').write('# fresh holdout rule\n')
    sh(work, 'add', '-A')
    sh(work, 'commit', '-q', '-m', 'base')
    sh(work, 'push', '-q', '-u', 'origin', 'master')
    return work


class FakeRun:
    """routes git to the real git; ssh, ship_route and gh to canned answers"""

    def __init__(self, fan=None, log='', pgrep='', ship_text='dry: nothing written', mark_text='', mark_rc=0, now=1793978145 + 4000):
        self.fan = fan if fan is not None else {'DOGE9mT_C': (True, True), 'ADA3mW_C': (True, False), 'NEAR26mW_C': (True, True)}
        self.log, self.pgrep, self.ship_text, self.mark_text, self.mark_rc = log, pgrep, ship_text, mark_text, mark_rc
        self.files, self.calls, self.ship_calls, self.mark_calls, self.ran = {}, [], [], [], False
        self.unseen = []                       # what `unseen_read.py read --json` answers, rows[]

    def __call__(self, cmd, inp=None, timeout=300):
        self.calls.append(cmd)
        if cmd[0] == 'git':
            return X.real_run(cmd, inp, timeout)
        if cmd[0] == 'ssh':
            c = cmd[-1]
            if c.startswith('python3 -'):
                tags = eval(inp.split('for tag in ')[1].split(':')[0])
                return 0, ''.join('FAN %s %s %s\n' % (t, self.fan[t][0], self.fan[t][1]) for t in tags if t in self.fan)
            if c.startswith('cat ' + X.TEMPLATE):
                return 0, TEMPLATE
            if c.startswith('cat > ') or c.startswith("tr -d '\\r' > "):     # 11-06: the write drops every CR on the box
                self.files[c.split('/')[-1]] = (inp or '').replace('\r', '') if c.startswith('tr ') else inp
                return 0, ''
            if 'nohup bash' in c:
                return 0, 'started\n'
            if c.startswith('tail -n'):
                return 0, self.log
            if c.startswith('for f in $(pgrep'):
                return 0, self.pgrep
            if c.startswith('test -e'):
                return 0, 'RAN\n' if self.ran else ''
            if 'unseen_read.py send-rows' in c:
                return 0, 'sent\n'
            if 'unseen_read.py read --json' in c:
                return 0, json.dumps({'rows': self.unseen})
        if any(p.endswith('ship_route.py') for p in cmd):
            verb = cmd[cmd.index([p for p in cmd if p.endswith('ship_route.py')][0]) + 1]
            (self.ship_calls if verb == 'ship' else self.mark_calls).append(cmd)
            if verb == 'ship':
                return 0, self.ship_text
            return self.mark_rc, self.mark_text
        return 99, 'unexpected command %s' % cmd[:3]


def fresh(median=(529.06, 547.68), better=22, worse=1, at='2026-11-06T10:52Z', looks=8):
    return {'at': at, 'n': 24, 'median': list(median), 'better': better, 'worse': worse, 'deaths': [0, 0],
            'calendar': {'p': 0.0032}, 'boot_p': 0.0032,
            'n_eff': 8.0, 'looks': looks, 'verdict': 'CONFIRMED', 'prereg': 'studies/FRESH_HOLDOUT_1102_PREREG.md'}


def row(coin='DOGE9mT', knobs=None, **kw):
    r = {'coin': coin, 'candidate': 'auto: ap_%s_TOP_1106' % coin, 'default': 376.9, 'stack': 736.04, 'better': 25, 'worse': 0,
         'boot_p': 0.0002, 'n_eff': 25.0, 'looks': 8, 'knobs': knobs or {'B4L_WT_N1': '598'}, 'fresh': fresh(),
         'unseen': {'pass': True, 'label': 'in-sample fit, not vetoed on 12 unseen days', 'prereg': 'e482abed'}}
    r.update(kw)
    return r


def boxes(repo, tmp_path, **kw):
    fr = FakeRun(**kw)
    git = X.Git(fr, repo)
    now = [1793978145 + 4000]
    box = X.Box(fr, git, now=lambda: now[0], state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    return fr, git, box, now


# --------------------------------------------------------------------------------------------------------- names, knobs
def test_names():
    assert X.label_to_tag('DOGE9mT') == 'DOGE9mT_C' and X.label_to_tag('ENA') == 'ENA3mW_C' and X.label_to_tag('NEAR26mW') == 'NEAR26mW_C'
    assert X.tag_to_key('ENA3mW_C') == 'ena_wide_low_lev_3m_counter' and X.tag_to_key('DOGE9mT_C') == 'doge_tight_low_lev_9m_counter'
    with pytest.raises(A.Stop):
        X.tag_to_key('bad')


def test_knobs_map_to_the_shipped_values():
    # V21: tp_long x1.1 reproduces the shipped ladder (float noise removed); V20: level 1 of both ladders x0.8
    cur = {'tp_long': [18.9, 29.7, 31.5, 43.92, 59.4], 'tp_short': [8, 14, 18, 22, 26], 'set_mult': 1.0}
    assert X.fields_from_knobs({'B4L_TP_SCALE': 'L:1.1'}, cur) == {'tp_long': ([20.79, 32.67, 34.65, 48.312, 65.34], False)}
    got = X.fields_from_knobs({'B4L_TP_LEVEL': '1:0.8'}, dict(cur, tp_long=[32.5, 1, 2, 3, 4]))
    assert got['tp_long'][0][0] == 26.0 and got['tp_short'][0][0] == 6.4
    assert X.fields_from_knobs({'B4L_WT_N1': '598'}, {'wt_n1': 748}) == {'wt_n1': (598, False)}
    assert X.fields_from_knobs({'B4L_WT_SRC': 'hl2'}, {}) == {'wt_src': ('hl2', True)}          # new to the entry: --add
    assert X.fields_from_knobs({'B4L_CFG_SCALE': json.dumps({'set_mult': 1.15})}, cur) == {'set_mult': (1.15, False)}


def test_an_unmapped_knob_and_a_missing_field_stop_the_chain():
    for knobs, cur in (({'B4L_NOPE': '1'}, {}), ({'B4L_TP_SCALE': 'L:1.1'}, {}), ({'B4L_TP_SCALE': 'Q:1.1'}, {'tp_long': [1]}),
                       ({'B4L_CFG_SCALE': '{"flip_max_equity_frac": 1.1}'}, {'tp_long': [1]})):
        with pytest.raises(A.Stop):
            X.fields_from_knobs(knobs, cur)


# --------------------------------------------------------------------------------------------------------- the log
def test_parse_log():
    assert X.parse_log(RUNNING_LOG % 5)[0] == 'running'
    st, fan, send = X.parse_log(KEEP_LOG % 5)
    assert st == 'keep' and fan['better'] == 79 and fan['starts'] == 91 and send.endswith('_5.out')
    assert X.parse_log(DROP_LOG % 5)[0] == 'drop'                                  # better < worse is a DROP though sign_p is under 0.05
    assert X.parse_log(KEEP_LOG.replace('"deaths": 0, "low_worse"', '"deaths": 3, "low_worse"') % 5)[0] == 'drop'      # STACK deaths > BASE
    assert X.parse_log(KEEP_LOG.replace('"sign_p": 0.0', '"sign_p": 0.2') % 5)[0] == 'drop'
    assert X.parse_log('x no lm send after 12 h\n')[0] == 'error'


# --------------------------------------------------------------------------------------------------------- the box
def test_prereg_commit_comes_before_the_send_and_the_read_commit_passes_the_evidence_check(repo, tmp_path, monkeypatch):
    fr, git, box, now = boxes(repo, tmp_path)
    r = dict(row(), tag='DOGE9mT_C')
    box.prereg_and_start(r)
    s = box.st[A.key_of(r)]
    assert fr.files[s['script']].count('T=DOGE9mT_C') == 1 and "KNOB='{\"B4L_WT_N1\": \"598\"}'" in fr.files[s['script']]
    order = [c[-1] for c in fr.calls if c[0] == 'ssh']
    assert any(c.startswith("tr -d '\\r' > ") for c in order) and any('nohup bash' in c for c in order)
    start = [c for c in order if 'nohup bash' in c][0]
    assert ' && nohup' not in start and '|| exit 1; nohup bash' in start   # 11-07: '&&' kept ssh waiting for the script's end
    assert sh(repo, 'log', '-1', '--format=%s').startswith('MATH_STUDY_V2: pre-register the DOGE9mT_C')
    assert sh(repo, 'rev-parse', '--short=8', 'HEAD') == s['prereg'] == sh(repo, 'rev-parse', '--short=8', 'origin/master')   # pushed
    fr.log = KEEP_LOG % (s['prereg_ct'] + 1500)                                    # the send came after the pre-registration
    # the read commit is 2 s after the prereg: in one second the strict-later check (c) failed 1 run in 3 (11-13)
    monkeypatch.setenv('GIT_COMMITTER_DATE', '@%d +0000' % (s['prereg_ct'] + 2))
    state, nums = box.read(r)
    assert state == 'keep' and nums['prereg'] == s['prereg'] and nums['read'] == s['read'] and nums['better'] == 22
    ev = types.SimpleNamespace(evidence='fresh 529.06->547.68 22/1; live-fan 91 weekly 79/12, 0 deaths (prereg %s, read %s)' % (nums['prereg'], nums['read']),
                               live_med=529.06, cand_med=547.68, better=22, worse=1, p=0.0032, looks=8)
    res = E.check(ev, root=repo)
    assert res.verdict == 'PASS', res.reasons
    # plant: a number missing from the read commit fails the same check
    bad = types.SimpleNamespace(**dict(vars(ev), cand_med=547.69))
    assert E.check(bad, root=repo).verdict == 'FAIL'


def test_a_prereg_not_before_the_send_stops(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    r = dict(row(), tag='DOGE9mT_C')
    box.prereg_and_start(r)
    s = box.st[A.key_of(r)]
    fr.log = KEEP_LOG % (s['prereg_ct'] - 10)
    with pytest.raises(A.Stop, match='not before the send'):
        box.read(r)


def test_running_then_timeout_and_a_drop_marks_the_row_failed(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    json.dump([row()], open(str(tmp_path / 'sb.json'), 'w'))
    r = dict(row(), tag='DOGE9mT_C')
    box.prereg_and_start(r)
    s = box.st[A.key_of(r)]
    fr.log = RUNNING_LOG % (s['prereg_ct'] + 100)
    assert box.read(r) == ('running', None)
    now[0] += 15 * 3600
    assert box.read(r) == ('error', None)
    fr.log = DROP_LOG % (s['prereg_ct'] + 100)
    state, nums = box.read(r)
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert state == 'drop' and sb[0]['failed']['by'] == 'autoship' and 'DROP' in sb[0]['failed']['why']
    assert sb[0]['failed']['why'].count('29') == 1


def test_two_live_fan_runs_of_one_coin_never_overlap(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    r1 = dict(row(), tag='DOGE9mT_C')
    r2 = dict(row(candidate='auto: ap_DOGE9mT_CS_1107'), tag='DOGE9mT_C')
    box.prereg_and_start(r1)
    with pytest.raises(A.Wait):
        box.prereg_and_start(r2)
    fr2, git2, box2, _ = boxes(repo, tmp_path / 'other' if (tmp_path / 'other').mkdir() is None else tmp_path, pgrep='BUSY run_s4xmanual.sh')
    with pytest.raises(A.Wait):
        box2.prereg_and_start(dict(row(), tag='DOGE9mT_C'))                          # a run already on the box (ps)


def test_the_study_commit_needs_master_tracking_origin_and_a_clean_file(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    open(os.path.join(repo, X.STUDY), 'a').write('uncommitted\n')
    with pytest.raises(A.Stop, match='uncommitted'):
        git.append_commit(X.STUDY, 'x', 's')
    sh(repo, 'checkout', '-q', '--', X.STUDY)
    sh(repo, 'checkout', '-q', '-b', 'other')
    with pytest.raises(A.Stop, match='only on master'):
        git.append_commit(X.STUDY, 'x', 's')


def test_stale_tail_heals_and_a_real_edit_still_stops(repo, tmp_path):
    """STALE-TAIL (11-12): the 11-11 race left RESEARCH_SOURCES.md one committed line short; that heals, an own edit never does"""
    fr, git, box, now = boxes(repo, tmp_path)
    git.append_commit(X.STUDY, '- line A', 's1')
    git.append_commit(X.STUDY, '- line B', 's2')
    p = os.path.join(repo, X.STUDY)
    full = open(p, newline='').read()
    open(p, 'w', newline='').write(full[:full.index('- line B')].rstrip('\n') + '\n')     # the old copy written back
    sha = git.append_commit(X.STUDY, '- line C', 's3')
    txt = open(p, newline='').read()
    assert txt.count('- line B') == 1 and txt.rstrip('\n').endswith('- line C') and sha == sh(repo, 'rev-parse', '--short=8', 'HEAD')
    assert sh(repo, 'status', '--porcelain', '--', X.STUDY) == ''
    # plant: a line of someone's own (not in HEAD) is work in progress, so the stop stays and the file is untouched
    open(p, 'a', newline='').write('- my own line\n')
    before = open(p, newline='').read()
    with pytest.raises(A.Stop, match='uncommitted'):
        git.append_commit(X.STUDY, '- line D', 's4')
    assert open(p, newline='').read() == before
    # plant: a cut in the middle of a line is no whole-line tail
    sh(repo, 'checkout', '-q', '--', X.STUDY)
    full = open(p, newline='').read()
    open(p, 'w', newline='').write(full[:-4])
    with pytest.raises(A.Stop, match='uncommitted'):
        git.append_commit(X.STUDY, '- line E', 's5')


def test_one_study_commit_at_a_time_and_a_stale_lock_is_taken(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    gd = sh(repo, 'rev-parse', '--absolute-git-dir')
    lock = os.path.join(gd, 'b4l_write_commit.lock')
    open(lock, 'w').write('1 1')
    head = sh(repo, 'rev-parse', 'HEAD')
    with pytest.raises(A.Wait, match='another study commit'):
        git.append_commit(X.STUDY, '- held', 's')
    assert sh(repo, 'rev-parse', 'HEAD') == head and os.path.exists(lock)            # nothing written, the other's lock kept
    old = time.time() - X.Git.LOCK_STALE_S - 5
    os.utime(lock, (old, old))
    git.append_commit(X.STUDY, '- after a killed pass', 's')
    assert '- after a killed pass' in open(os.path.join(repo, X.STUDY)).read() and not os.path.exists(lock)


def test_a_failed_commit_never_writes_an_old_copy_over_newer_text(repo, tmp_path):
    """the 11-11 undo: the other pass's line was committed with ours, our commit found nothing, and our old copy went back"""
    fr, git, box, now = boxes(repo, tmp_path)
    p = os.path.join(repo, X.STUDY)
    real = git.wr

    def racing(*a):
        if a[0] == 'commit':                                   # the other pass commits the file (with our line) first
            open(p, 'a', newline='').write('- other line\n')
            real('commit', '-q', '-m', 'other', '--', X.STUDY)
        return real(*a)
    git.wr = racing
    with pytest.raises(A.Stop, match='commit failed'):
        git.append_commit(X.STUDY, '- ours', 's')
    txt = open(p, newline='').read()
    assert '- ours' in txt and '- other line' in txt and sh(repo, 'status', '--porcelain', '--', X.STUDY) == ''

    def took_ours(*a):                                         # the other pass's commit took our line and nothing else
        if a[0] == 'commit':
            real('commit', '-q', '-m', 'other', '--', X.STUDY)
        return real(*a)
    git.wr = took_ours
    sha = git.append_commit(X.STUDY, '- ours again', 's')
    assert sha == sh(repo, 'rev-parse', '--short=8', 'HEAD') and '- ours again' in open(p, newline='').read()


# --------------------------------------------------------------------------------------------------------- store, route
def store_with(cur, tmp_path, shipped=None):
    p = str(tmp_path / 'shipped.json')
    json.dump(shipped or {}, open(p, 'w'))
    return X.Store(read_settings=lambda key: dict(cur), shipped=p)


def test_store_plan_and_already_live(tmp_path):
    st = store_with({'wt_n1': 748}, tmp_path)
    plan = st.fields_for(row())
    assert plan['tag'] == 'DOGE9mT_C' and plan['key'] == 'doge_tight_low_lev_9m_counter' and plan['fields'] == {'wt_n1': (598, False)} and plan['before'] == {'wt_n1': 748}
    with pytest.raises(A.Stop, match='ALREADY LIVE'):
        store_with({'wt_n1': 598}, tmp_path).fields_for(row())                       # the store already holds it
    with pytest.raises(A.Stop, match='ALREADY LIVE'):
        store_with({'wt_n1': 748}, tmp_path, {'DOGE9mT': {'knobs': {'B4L_WT_N1': '598'}, 'mark': 'abc'}}).fields_for(row())   # shipped.json holds it
    with pytest.raises(A.Stop, match='unmapped'):
        st.fields_for(row(knobs={'B4L_WHAT': '1'}))


def numbers_for(r, fan=True):
    return X.numbers_of(r, 'aaaaaaaa', 'bbbbbbbb', {'starts': 91, 'better': 79, 'worse': 12, 'stack_deaths': 0, 'low_worse': 43} if fan else None)


def test_report_proof_reads_the_bots_own_report_for_this_entry(repo, tmp_path):
    """QUEUE-CLOSE-REPORT (row t_2611300939039dd74a, engine's brief 11-30): ONE read-only ship_route call carries the
    entry's tag AND its `at`, so the answer is the bot's own line for THIS load - never a knob value, never a settings
    object (the brief: booleans plus at most one reason)."""
    fr, git, box, now = boxes(repo, tmp_path, mark_text='read ok\napplied True\nrefused \n')
    route = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'))
    kind, why, _lines = route.report_proof({'tag': 'DOGE9mT_C', 'at': '2026-11-21T18:58:02Z'})
    assert kind == 'applied' and 'DOGE9mT_C' in why and '2026-11-21T18:58:02Z' in why, (kind, why)
    call = fr.mark_calls[-1]
    assert call[call.index('report-check') + 1:][:4] == ['--tag', 'DOGE9mT_C', '--at', '2026-11-21T18:58:02Z'], call


def test_report_proof_carries_the_bots_own_refusal_reason(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path, mark_text='read ok\napplied False\nrefused bblf_p2 under the live floor\n')
    route = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'))
    kind, why, _lines = route.report_proof({'tag': 'DOGE9mT_C', 'at': '2026-11-21T18:58:02Z'})
    assert kind == 'refused' and why == 'bblf_p2 under the live floor', (kind, why)


def test_report_proof_unreadable_is_a_wait_and_a_broken_answer_is_a_stop(repo, tmp_path):
    """rc 2 is the box or a file nobody could read: a Wait, never a mark and never a refusal. Any other rc is the caller
    itself failing: a Stop, because a second pass does not fix a broken caller."""
    fr, git, box, now = boxes(repo, tmp_path, mark_rc=2, mark_text='ssh: connect to host vultr port 22: Connection timed out')
    route = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'))
    with pytest.raises(A.Wait, match='could not be read for DOGE9mT_C'):
        route.report_proof({'tag': 'DOGE9mT_C', 'at': '2026-11-21T18:58:02Z'})
    fr2, git2, box2, _now = boxes(repo, tmp_path, mark_rc=3, mark_text='Traceback: KeyError')
    route2 = X.Route(fr2, git2, box2, ship_route='ship_route.py', state_path=str(tmp_path / 'box2.json'))
    with pytest.raises(A.Stop, match='answered rc 3'):
        route2.report_proof({'tag': 'DOGE9mT_C', 'at': ''})


def test_report_proof_a_report_that_names_no_line_is_no_proof(repo, tmp_path):
    """a report that was read fine but says nothing about this entry proves nothing: 'no', so the DM stays the second
    door - a report is evidence, never an inference from its shape."""
    fr, git, box, now = boxes(repo, tmp_path, mark_text='read ok\napplied False\nrefused \n')
    route = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'))
    assert route.report_proof({'tag': 'DOGE9mT_C', 'at': '2026-11-21T18:58:02Z'})[:2] == ('no', '')


def test_ship_args_carry_every_number_and_the_own_n_note(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'sh.json'),
                    state_path=str(tmp_path / 'box.json'))
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    ok, text = route.ship(r, plan, numbers_for(r), dry=True)
    a = fr.ship_calls[-1]
    assert ok and '--dry' in a and a[a.index('--tag') + 1] == 'DOGE9mT_C' and a[a.index('--new') + 1] == '598'
    assert a[a.index('--knob') + 1] == 'B4L_WT_N1 598' and a[a.index('--live-med') + 1] == '529.06' and a[a.index('--cand-med') + 1] == '547.68'
    ev = a[a.index('--evidence') + 1]
    assert 'prereg aaaaaaaa' in ev and 'read bbbbbbbb' in ev and 'live-fan 91 weekly 79/12' in ev
    assert 'B4L_WT_OWN_N_TAGS' in a[a.index('--risk') + 1] and 'worst low deeper on 43/91' in a[a.index('--risk') + 1]
    assert a[a.index('--go') + 1].startswith('the admin 22:3xZ 11-05')


def test_already_live_and_a_stop_line_from_the_route_are_a_no_ship(repo, tmp_path):
    for text in ('dry-change: ALREADY LIVE (same sha16)\ndry: nothing written', 'STOP: store and pins disagree on K.F: stop'):
        fr, git, box, now = boxes(repo, tmp_path, ship_text=text)
        route = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'))
        r = row()
        plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
        ok, out = route.ship(r, plan, numbers_for(r), dry=False)
        assert not ok and not route.ships


def test_mark_waits_for_the_box_copy_then_writes_sent_and_shipped(repo, tmp_path, monkeypatch):
    monkeypatch.setenv('B4L_SHIP_DIR', str(tmp_path / 'ship'))          # the mark's freeze reads a temp ship dir (H3b)
    monkeypatch.setenv('B4L_FORWARD_OUT', str(tmp_path / 'out'))
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\nstore commit 1b4cae4f, read back equal\nnext: mark')
    json.dump([row()], open(str(tmp_path / 'sb.json'), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'sh.json'),
                    state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert route.ship(r, plan, numbers_for(r), dry=False)[0] and route.ships[A.key_of(r)]['stores'] == ['1b4cae4f']
    fr.mark_rc, fr.mark_text = 1, 'STOP: the box copy does not hold the ship (wait for world_sync)'
    with pytest.raises(A.Wait):
        route.mark(r, dry=False)
    fr.mark_rc, fr.mark_text = 1, 'STOP: something else'
    with pytest.raises(A.Wait):                                                       # any refusal waits (the mark writes nothing when it refuses) ...
        route.mark(r, dry=False)
    route.ships[A.key_of(r)]['marks'] = X.MARK_TRIES
    with pytest.raises(A.Stop, match='mark stopped'):                                 # ... until the tries are used up
        route.mark(r, dry=False)
    route.ships[A.key_of(r)]['marks'] = 0
    fr.mark_rc, fr.mark_text = 0, 'mark: set live 1b4cae4f'
    route.mark(r, dry=False)
    sb = json.load(open(str(tmp_path / 'sb.json')))
    sh_ = json.load(open(str(tmp_path / 'sh.json')))
    assert 'V27' in sb[0]['sent'] and sh_['DOGE9mT'] == {'knobs': {'B4L_WT_N1': '598'}, 'mark': '1b4cae4f'}
    assert '--store' in fr.mark_calls[-1] and fr.mark_calls[-1][fr.mark_calls[-1].index('--row-candidate') + 1] == r['candidate']


def _spec_world(tmp_path, monkeypatch, route_doc, root=None):
    """the freeze's world; root: the checkout the spec file must sit in to be committed (the mark commits it by path)"""
    monkeypatch.setenv('B4L_SHIP_DIR', str(tmp_path / 'ship'))
    out = pathlib.Path(root or tmp_path) / 'out'
    monkeypatch.setenv('B4L_FORWARD_OUT', str(out))
    monkeypatch.setenv('B4L_VERSIONS_MD', str(tmp_path / 'VERSIONS.md'))
    (tmp_path / 'VERSIONS.md').write_text('', encoding='utf-8')
    d = tmp_path / 'ship' / 'live_change_9'
    d.mkdir(parents=True)
    (d / 'route.json').write_text(json.dumps(route_doc), encoding='utf-8')
    if root:                                                     # the real repo tracks the spec file; a commit needs it clean in HEAD
        f = out / 'ship_forward_specs.json'
        f.parent.mkdir(parents=True, exist_ok=True)
        if not f.exists():
            f.write_text('{}\n', encoding='utf-8')
            rel = str(f.relative_to(pathlib.Path(root))).replace(os.sep, '/')
            _git_line(root, 'add', rel)
            _git_line(root, 'commit', '-q', '-m', 'the spec file before its first freeze')
    return out / 'ship_forward_specs.json'


def _git_line(repo, *a):
    return subprocess.run(['git', '-C', str(repo)] + list(a), capture_output=True, text=True, check=True).stdout.strip()


def test_mark_freezes_the_forward_spec_and_a_second_run_changes_nothing(repo, tmp_path, monkeypatch):
    spec_path = _spec_world(tmp_path, monkeypatch, {'vn': 'V27', 'tag': 'DOGE9mT_C', 'ts': '2026-11-01T00:00Z',
                                                    'knob': {'B4L_WT_N1': '598'},
                                                    'fields': {'wt_n1': {'before': 748, 'after': 598}}})
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\nstore commit 1b4cae4f, read back equal\nnext: mark')
    json.dump([row()], open(str(tmp_path / 'sb.json'), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'),
                    shipped=str(tmp_path / 'sh.json'), state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert route.ship(r, plan, numbers_for(r), dry=False)[0]
    fr.mark_rc, fr.mark_text = 0, 'mark: set live 1b4cae4f'
    line = route.mark(r, dry=False)
    specs = json.load(open(str(spec_path), encoding='utf-8'))
    assert 'V27' in specs and specs['V27']['rule']['min_weeks'] == 4 and specs['V27']['rule']['keep_frac'] == 0.25
    assert 'forward spec V27 frozen' in (line or ''), line
    first = spec_path.read_text(encoding='utf-8')
    assert route.mark(r, dry=False) == 'forward spec V27 already frozen'      # idempotent: a frozen spec is never rewritten
    assert spec_path.read_text(encoding='utf-8') == first


def test_the_mark_commits_the_frozen_spec_on_that_one_path(repo, tmp_path, monkeypatch):
    spec_path = _spec_world(tmp_path, monkeypatch, {'vn': 'V27', 'tag': 'DOGE9mT_C', 'ts': '2026-11-01T00:00Z',
                                                    'knob': {'B4L_WT_N1': '598'},
                                                    'fields': {'wt_n1': {'before': 748, 'after': 598}}}, root=repo)
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\\nstore commit 1b4cae4f, read back equal\\nnext: mark')
    json.dump([row()], open(str(tmp_path / 'sb.json'), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'),
                    shipped=str(tmp_path / 'sh.json'), state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert route.ship(r, plan, numbers_for(r), dry=False)[0]
    fr.mark_rc, fr.mark_text = 0, 'mark: set live 1b4cae4f'
    assert 'forward spec V27 frozen' in (route.mark(r, dry=False) or '')
    rel = str(spec_path.relative_to(repo)).replace(os.sep, '/')
    assert rel == 'out/ship_forward_specs.json'
    assert _git_line(repo, 'log', '-1', '--format=%s') == 'ship_forward: spec V27 frozen at its mark'
    assert _git_line(repo, 'show', '--name-only', '--format=', 'HEAD') == rel, 'that one path, nothing else'
    at = _git_line(repo, 'rev-parse', 'HEAD')
    assert 'forward spec V27 already frozen' in (route.mark(r, dry=False) or '')
    assert _git_line(repo, 'rev-parse', 'HEAD') == at, 'a second mark commits nothing'


def test_a_failed_commit_is_a_line_in_the_mark_never_a_failed_mark(repo, tmp_path, monkeypatch):
    _spec_world(tmp_path, monkeypatch, {'vn': 'V27', 'tag': 'DOGE9mT_C', 'ts': '2026-11-01T00:00Z',
                                        'knob': {'B4L_WT_N1': '598'}, 'fields': {'wt_n1': {'before': 748, 'after': 598}}}, root=repo)
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\\nstore commit 1b4cae4f, read back equal\\nnext: mark')

    def refuse(*a, **k):
        raise X.A.Stop('another study commit runs in this checkout')
    monkeypatch.setattr(git, 'write_commit', refuse)
    json.dump([row()], open(str(tmp_path / 'sb.json'), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'),
                    shipped=str(tmp_path / 'sh.json'), state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert route.ship(r, plan, numbers_for(r), dry=False)[0]
    fr.mark_rc, fr.mark_text = 0, 'mark: set live 1b4cae4f'
    line = route.mark(r, dry=False)
    assert 'NOT frozen: its commit failed' in (line or ''), line                    # the freeze says it did not land
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert 'V27' in sb[0]['sent']                                             # and the mark itself stands


def test_a_failed_freeze_is_a_line_not_a_failed_mark(repo, tmp_path, monkeypatch):
    _spec_world(tmp_path, monkeypatch, {'vn': 'V27', 'tag': 'DOGE9mT_C', 'ts': '2026-11-01T00:00Z',
                                        'knob': {'B4L_WT_N1': '598'}, 'fields': {}})
    import ship_forward as SF
    def boom(*a, **k):
        raise OSError('no specs dir')
    monkeypatch.setattr(SF, 'plan', boom)
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\nstore commit 1b4cae4f, read back equal\nnext: mark')
    json.dump([row()], open(str(tmp_path / 'sb.json'), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'),
                    shipped=str(tmp_path / 'sh.json'), state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert route.ship(r, plan, numbers_for(r), dry=False)[0]
    fr.mark_rc, fr.mark_text = 0, 'mark: set live 1b4cae4f'
    line = route.mark(r, dry=False)
    assert 'NOT frozen' in (line or ''), line
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert 'V27' in sb[0]['sent']                                             # the mark itself stands


# --------------------------------------------------------------------------------------------------------- the whole chain
def walk(rows, repo, tmp_path, fr, cur, passes=8):
    git = X.Git(fr, repo)
    clock = [1793978145 + 4000]
    box = X.Box(fr, git, now=lambda: clock[0], state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'sh.json'),
                    state_path=str(tmp_path / 'box.json'), now=lambda: clock[0])
    store = store_with(cur, tmp_path)
    state, lines = {}, []
    json.dump(rows, open(str(tmp_path / 'sb.json'), 'w'))
    for i in range(passes):
        state, more = X.run_pass(False, rows, state, box, store, route)
        lines += more
        for k in list(box.st):
            if box.st[k].get('state') == 'running' and i >= 1:
                fr.log = (KEEP_LOG if fr.verdict == 'keep' else DROP_LOG) % (box.st[k]['prereg_ct'] + 900)
    return state, lines, box


# ------------------------------------------------------------------------------------- UNSEEN-AUTOSHIP (engine 11-13)
def _unseen_route(repo, tmp_path, unseen_rows):
    """a route on the temp repo, a row the gate has not read yet, and the box answering `unseen_rows`"""
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\\nstore commit 1b4cae4f, read back equal\\nnext: mark')
    fr.unseen = unseen_rows
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'),
                    shipped=str(tmp_path / 'sh.json'), state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    r = row(unseen=None)
    r.pop('unseen', None)                                         # the gate has not read this row
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    json.dump([r], open(str(tmp_path / 'sb.json'), 'w'))
    return fr, route, r, plan


def _sent_rows(fr):
    files = [n for n in fr.files if n.startswith('autoship_unseen_')]
    assert len(files) == 1, files
    return json.loads(fr.files[files[0]])


def test_unseen_sends_the_read_once_and_never_twice(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    nxt, line = route.unseen(r, plan, dry=False)
    assert nxt == 'wait' and 'sent the out-of-time read' in line, line
    assert _sent_rows(fr) == [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'knobs': {'B4L_WT_N1': '598'}}]
    nxt2, line2 = route.unseen(r, plan, dry=False)                # the second pass: waiting, and no second send
    assert nxt2 == 'wait' and 'waiting' in line2, line2
    assert _sent_rows(fr) == [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'knobs': {'B4L_WT_N1': '598'}}]


def test_the_route_records_the_send_so_a_new_process_sends_nothing(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    route.unseen(r, plan, dry=False)
    again = X.Route(fr, route.git, route.box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'),
                    shipped=str(tmp_path / 'sh.json'), state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    nxt, line = again.unseen(r, plan, dry=False)                  # a fresh process reads the send's record: no second send
    assert nxt == 'wait' and 'waiting' in line, line
    assert _sent_rows(fr) == [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'knobs': {'B4L_WT_N1': '598'}}]


def test_a_vetoed_unseen_read_marks_the_row_failed_with_the_numbers(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    route.unseen(r, plan, dry=False)
    fr.unseen = [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'pass': False,
                  'why': 'vetoed: drawdown deeper on 4 of 12 days', 'before': 470.75, 'after': 561.87, 'days': 12,
                  'days_after_better': 8, 'days_after_worse': 4}]
    nxt, line = route.unseen(r, plan, dry=False)
    assert nxt == 'failed' and 'UNSEEN VETO' in line and 'before 470.75 -> after 561.87' in line, line
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert sb[0]['failed']['by'] == 'autoship' and 'UNSEEN' in sb[0]['failed']['why'] and '4 of 12' in sb[0]['failed']['why']
    assert sb[0]['unseen']['pass'] is False and sb[0]['unseen']['prereg'] == 'e482abed' and sb[0]['unseen']['days'] == 12


def test_a_blind_unseen_read_drops_the_row_with_the_reason(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    route.unseen(r, plan, dry=False)
    fr.unseen = [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'pass': False,
                  'why': 'blind: both arms made the same trades to the cent', 'before': 470.75, 'after': 470.75, 'days': 12}]
    nxt, line = route.unseen(r, plan, dry=False)
    assert nxt == 'failed' and 'UNSEEN BLIND' in line, line
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert 'blind' in sb[0]['failed']['why'] and sb[0]['unseen']['pass'] is False


def test_an_arm_that_did_not_run_parks_the_row_too(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    route.unseen(r, plan, dry=False)
    fr.unseen = [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'pass': False,
                  'why': "arm did not run: ['AFTER']", 'days': None}]
    nxt, line = route.unseen(r, plan, dry=False)
    assert nxt == 'leader' and 'arm did not run' in line, line


def test_a_passing_unseen_read_is_written_and_the_ship_note_carries_its_label(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    route.unseen(r, plan, dry=False)
    fr.unseen = [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'pass': True,
                  'label': 'in-sample fit, not vetoed on 12 unseen days', 'before': 470.75, 'after': 561.87, 'days': 12,
                  'days_after_better': 9, 'days_after_worse': 3}]
    nxt, line = route.unseen(r, plan, dry=False)
    assert nxt == 'ship' and 'PASS' in line, line
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert sb[0]['unseen'] == {'pass': True, 'prereg': 'e482abed', 'at': sb[0]['unseen']['at'],
                               'before': 470.75, 'after': 561.87, 'days': 12, 'days_after_better': 9, 'days_after_worse': 3,
                               'label': 'in-sample fit, not vetoed on 12 unseen days'}
    ok, _ = route.ship(r, plan, numbers_for(r), dry=False)
    assert ok
    a = fr.ship_calls[-1]
    assert a[a.index('--note') + 1].endswith('| unseen: in-sample fit, not vetoed on 12 unseen days'), a[a.index('--note') + 1]


def test_a_waiting_unseen_read_does_nothing(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    route.unseen(r, plan, dry=False)
    fr.unseen = [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'waiting': True}]
    nxt, line = route.unseen(r, plan, dry=False)
    assert nxt == 'wait' and 'waiting' in line, line
    sb = json.load(open(str(tmp_path / 'sb.json')))
    assert 'unseen' not in sb[0] and 'failed' not in sb[0] and fr.ship_calls == []


def test_a_sweep_row_sends_the_factor_of_the_store_settings(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    sweep = {'tag': 'DOGE9mT_SWP', 'key': 'doge_sweep', 'knobs': {'n': '2'}, 'fields': {'wt_n1': (1600, False), 'max_adds': (8, False)},
             'before': {'wt_n1': 800, 'max_adds': 4}, 'settings': {'wt_n1': 800, 'max_adds': 4, 'other': 'x'}}
    route.unseen(r, sweep, dry=False)
    assert _sent_rows(fr) == [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_SWP',
                               'scale': {'wt_n1': 2.0, 'max_adds': 2.0}, 'store_now': {'wt_n1': 800, 'max_adds': 4, 'other': 'x'}}]


def test_a_sweep_change_that_is_no_factor_stops_with_a_sentence(repo, tmp_path):
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    bad = {'tag': 'DOGE9mT_SWP', 'key': 'k', 'knobs': {}, 'fields': {'tp_long': ([2, 3], False)},
           'before': {'tp_long': [1, 2]}, 'settings': {'tp_long': [1, 2]}}
    with pytest.raises(A.Stop, match='cannot be sent as a factor'):
        route.unseen(r, bad, dry=False)


def test_a_row_the_old_code_parked_at_the_gate_goes_back_to_read(repo, tmp_path, monkeypatch):
    monkeypatch.setenv('B4L_AUTOSHIP_UNSEEN_GATE', '1')
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    box, store = route.box, store_with({'wt_n1': 748}, tmp_path)
    st = {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': {'stage': 'leader', 'numbers': numbers_for(r),
                                                'why': "UNSEEN gate: no passing out-of-time read for this row (none yet)"}}
    state, lines = A.step([r], st, box, store, route, dry=False)
    assert any('UNPARK' in l and 'UNSEEN' in l for l in lines), lines
    assert state['DOGE9mT|auto: ap_DOGE9mT_TOP_1106']['stage'] == 'unseen_sent', state          # read stage sent the read at once
    assert _sent_rows(fr) == [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'knobs': {'B4L_WT_N1': '598'}}]


def test_a_row_parked_with_a_blind_read_stays_parked(repo, tmp_path, monkeypatch):
    """send-rows never sends a name twice: a blind read cannot become a good one, so it is a person's decision, never a resend"""
    monkeypatch.setenv('B4L_AUTOSHIP_UNSEEN_GATE', '1')
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    box, store = route.box, store_with({'wt_n1': 748}, tmp_path)
    r['unseen'] = {'pass': False, 'why': 'blind: both arms made the same trades to the cent', 'prereg': 'e482abed'}
    st = {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': {'stage': 'leader', 'numbers': numbers_for(r),
                                                'why': 'UNSEEN gate: no passing out-of-time read for this row (blind: ...)'}}
    state, lines = A.step([r], st, box, store, route, dry=False)
    assert any('LEADER' in l for l in lines) and not any('UNPARK' in l for l in lines), lines
    assert state['DOGE9mT|auto: ap_DOGE9mT_TOP_1106']['stage'] == 'leader'
    assert not [n for n in fr.files if n.startswith('autoship_unseen_')], 'nothing was sent again'


def test_the_chain_sends_once_then_ships_on_the_passing_read(repo, tmp_path, monkeypatch):
    monkeypatch.setenv('B4L_AUTOSHIP_UNSEEN_GATE', '1')          # conftest turns the gate off for the whole suite
    """the stage machine: read -> unseen (sent) -> unseen (pass) -> read -> mark -> shipped, one sender, one ship"""
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    box = route.box
    store = store_with({'wt_n1': 748}, tmp_path)
    assert 'unseen' not in r and A.gate_block(r), (r.get('unseen'), A.gate_block(r))
    st = {'stage': 'read', 'numbers': numbers_for(r)}
    st, line = A.advance(r, st, box, store, route, False)
    assert st['stage'] == 'unseen_sent' and 'UNSEEN' in line and 'sent' in line, line
    fr.unseen = [{'name': 'DOGE9mT|auto: ap_DOGE9mT_TOP_1106', 'tag': 'DOGE9mT_C', 'pass': True,
                  'label': 'in-sample fit, not vetoed on 12 unseen days', 'days': 12}]
    st, line = A.advance(r, st, box, store, route, False)
    assert st['stage'] == 'read' and 'PASS' in line and 'the next pass ships' in line, line
    st, line = A.advance(r, st, box, store, route, False)
    assert st['stage'] == 'mark' and 'SHIP' in line, line
    assert len(fr.ship_calls) == 1, 'one ship, not two'


def test_the_chain_fan_on_keep_ship_mark_fan_off_straight_and_a_drop_failed(repo, tmp_path):
    fr = FakeRun(ship_text='V27 ok\nstore commit 1b4cae4f, read back equal', mark_text='mark: set live 1b4cae4f')
    fr.verdict = 'keep'
    ada = row('ADA', {'B4L_WT_N1': '600'}, candidate='auto: ap_ADA_1')
    st, lines, box = walk([row(), ada], repo, tmp_path, fr, {'wt_n1': 748})
    stages = {k: v.get('stage') for k, v in st.items()}
    assert stages == {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': 'shipped', 'ADA|auto: ap_ADA_1': 'shipped'}, (stages, lines)
    assert len(fr.ship_calls) == 2 and len(fr.mark_calls) == 2
    ada_ship = [c for c in fr.ship_calls if 'ADA3mW_C' in c][0]
    assert 'fan off' in ada_ship[ada_ship.index('--evidence') + 1]                    # the fan-off ship has its own read commit
    log = sh(repo, 'log', '--format=%s', 'master')
    assert 'pre-register the DOGE9mT_C' in log and 'DOGE9mT_C' in log and 'fresh pass, fan off' in log
    # the ADA run needed no box run: no run script for it
    assert not any('ADA' in n for n in fr.files)


def test_a_drop_is_failed_and_nothing_ships(repo, tmp_path):
    fr = FakeRun()
    fr.verdict = 'drop'
    st, lines, box = walk([row()], repo, tmp_path, fr, {'wt_n1': 748})
    assert st['DOGE9mT|auto: ap_DOGE9mT_TOP_1106']['stage'] == 'failed' and fr.ship_calls == []
    assert json.load(open(str(tmp_path / 'sb.json')))[0]['failed']['by'] == 'autoship'


def test_plant_already_live_stops_the_row(repo, tmp_path):
    fr = FakeRun(ship_text='dry-change: ALREADY LIVE (same sha16)')
    fr.verdict = 'keep'
    st, lines, box = walk([row()], repo, tmp_path, fr, {'wt_n1': 748})
    assert st['DOGE9mT|auto: ap_DOGE9mT_TOP_1106']['stage'] == 'leader' and any('LEADER' in l and 'ship did not go' in l for l in lines)


def test_plant_an_unmapped_knob_stops_before_any_route_call(repo, tmp_path):
    fr = FakeRun()
    fr.verdict = 'keep'
    st, lines, box = walk([row(knobs={'B4L_NOPE': '1'})], repo, tmp_path, fr, {'wt_n1': 748})
    assert any('LEADER' in l and 'unmapped knob' in l for l in lines) and fr.ship_calls == []


def test_plant_an_evidence_number_missing_from_the_numbers_stops(repo, tmp_path):
    fr = FakeRun()
    fr.verdict = 'keep'
    r = row(fresh=dict(fresh(), calendar={}))
    assert A.eligible(r)                                                               # no calendar p: the row does not even start


def test_a_stale_row_never_starts(tmp_path):
    log = str(tmp_path / 'ship_log.jsonl')
    open(log, 'w').write(json.dumps({'ts': '2026-11-06T16:57Z', 'replaced_pins': ['doge_tight_low_lev_9m_counter'], 'pinned': []}) + '\n')
    assert 'stale' in X.stale_reason(row(), log)                                       # fresh 10:52Z, shipped 16:57Z after it
    assert X.stale_reason(row(fresh=fresh(at='2026-11-06T17:30Z')), log) is None
    assert X.stale_reason(row('XRP9mT'), log) is None                                  # another key
    assert X.stale_reason(row(fresh=fresh(at='')), log)                                # no time: conservative


def test_the_hold_file_stops_the_pass(tmp_path, monkeypatch, capsys):
    h = tmp_path / 'AUTOSHIP_HOLD'
    h.write_text('engine says stop')
    monkeypatch.setattr(X, 'HOLD', str(h))
    assert X.main(['step']) == 0 and 'HOLD' in capsys.readouterr().out


def test_a_crash_after_the_ship_goes_on_to_the_mark_and_never_ships_twice(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\nstore commit 1b4cae4f, read back equal')
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'sh.json'),
                    state_path=str(tmp_path / 'box.json'))
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert route.ship(r, plan, numbers_for(r), dry=False)[0] and len(fr.ship_calls) == 1
    again = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'))        # the next pass: a new process
    ok, text = again.ship(r, plan, numbers_for(r), dry=False)
    assert ok and 'earlier' in text and len(fr.ship_calls) == 1 and 'ALREADY LIVE' not in text


def test_step_saves_the_state_after_each_row(tmp_path):
    saved = []
    box, store, route = A.FakeBox([]), A.FakeStore(), A.FakeRoute()
    rows = [A._row('ADA', '3m'), A._row('SOL', '3m')]
    A.step(rows, {}, box, store, route, dry=False, save=lambda s: saved.append(len(s)))
    assert saved == [1, 2]
    saved.clear()
    A.step(rows, {}, box, store, route, dry=True, save=lambda s: saved.append(len(s)))
    assert saved == []


def test_ship_args_ask_for_a_new_pin_entry_when_the_key_was_never_shipped(repo, tmp_path):
    """11-07: N-COVERAGE wins on keys never shipped stopped on 'store and pins disagree' (no pin entry); such a key gets --pin-new,
    a pinned key does not"""
    fr, git, box, now = boxes(repo, tmp_path)
    pins = tmp_path / 'pins.json'
    json.dump({'configs': {'some_other_key': {'settings': {}}}}, open(str(pins), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', state_path=str(tmp_path / 'box.json'), pins=str(pins))
    r = row()
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    a = route.ship_args(r, plan, numbers_for(r), dry=True)
    assert '--pin-new' in a and a[-1] == '--dry'
    json.dump({'configs': {plan['key']: {'settings': {'wt_n1': 748}}}}, open(str(pins), 'w'))
    assert '--pin-new' not in route.ship_args(r, plan, numbers_for(r), dry=True)


def test_the_store_commit_is_read_from_ship_routes_own_line():
    """11-07: ship_route prints 'change: K.F live_change done, store commit X, pin and ship log written' (not live_change's
    'read back equal' line); V27's store was lost and its row waited at the mark"""
    real = 'change: near_wide_low_lev_26m_counter.wt_n1 live_change done, store commit 24b87981, pin and ship log written'
    assert X.STORE_RX.findall(real) == ['24b87981']
    assert X.STORE_RX.findall('store commit 1b4cae4f, read back equal') == ['1b4cae4f']
    assert X.STORE_RX.findall('dry-change: ALREADY LIVE (same sha16)') == []


def test_1m_key_has_no_tf():
    """1M-KEY (11-09): the store's 1-minute entries have no tf in their key; the others keep <N>m"""
    import autoship_adapters as AA
    assert AA.tag_to_key('ADA1mW_C') == 'ada_wide_low_lev_counter'
    assert AA.tag_to_key('ENA1mT_C') == 'ena_tight_low_lev_counter'
    assert AA.tag_to_key('ADA26mT_C') == 'ada_tight_low_lev_26m_counter'


def test_an_ssh_timeout_at_the_template_waits_and_the_next_pass_starts_it(repo, tmp_path):
    # 11-13 SSH-WAIT: ADA 9m tight sat 4.7 h on the leader after one laptop ssh timeout (rc 99) at `cat run_s4x9l.sh`
    fr, git, box, now = boxes(repo, tmp_path)
    real = fr.__call__
    down = [True]

    def run(cmd, inp=None, timeout=300):
        if down[0] and cmd[0] == 'ssh' and cmd[-1].startswith('cat ' + X.TEMPLATE):
            return 99, 'TimeoutExpired: ssh timed out after 120 seconds'
        return real(cmd, inp, timeout)
    box.run = run
    r = dict(row(), tag='DOGE9mT_C')
    with pytest.raises(A.Wait, match='did not answer'):
        box.prereg_and_start(r)
    s = box.st[A.key_of(r)]
    assert s.get('prereg') and not s.get('written')                     # the prereg is kept; it is never committed twice
    down[0] = False
    box.prereg_and_start(r)
    assert box.st[A.key_of(r)]['written'] and fr.files                  # the next pass fills the template and starts it


def test_a_template_without_its_lines_still_stops(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    real = fr.__call__

    def run(cmd, inp=None, timeout=300):
        if cmd[0] == 'ssh' and cmd[-1].startswith('cat ' + X.TEMPLATE):
            return 0, '#!/bin/bash\necho no T line\n'
        return real(cmd, inp, timeout)
    box.run = run
    with pytest.raises(A.Stop, match='cannot be filled'):
        box.prereg_and_start(dict(row(), tag='DOGE9mT_C'))


def test_an_ssh_timeout_at_the_catalog_waits(repo, tmp_path):
    fr, git, box, now = boxes(repo, tmp_path)
    box.run = lambda cmd, inp=None, timeout=300: (99, 'TimeoutExpired: x') if cmd[0] == 'ssh' else fr(cmd, inp, timeout)
    with pytest.raises(A.Wait, match='did not answer'):
        box.fan_map(['DOGE9mT_C'])


# --------------------------------------------------------------------------------------------------------- W42 (11-15)
# GitHub is off and the bot's server runs the bot only: the store is read as the last ship left it, the fan flag from the
# laptop's copy of the bot's catalog, a GPU hunt's find ships as the fields it changes, and nothing is asked of the box.
def plant_store(tmp_path, entries):
    """the live store as the last ship left it, on this computer: (ship store dir, ship log, pin file)"""
    import live_change as L
    raw = json.dumps({'configs': entries}, indent=1) + '\n'
    store = tmp_path / 'ship'
    (store / 'live_change_0101a').mkdir(parents=True)
    for path in (store / 'live_change_0101a' / 'bc_after.json', tmp_path / 'pins.json'):
        with open(path, 'w', encoding='utf-8', newline='') as f:        # byte for byte: the ship log names this text's hash
            f.write(raw)
    with open(tmp_path / 'ship_log.jsonl', 'w', encoding='utf-8') as f:
        f.write(json.dumps({'ts': '2026-01-01T00:00Z', 'replaced_pins': [],
                            'store': 'r p commit aaaaaaaa, sha16 %s -> %s' % ('0' * 16, L.sha16(raw))}) + '\n')
    return str(store), str(tmp_path / 'ship_log.jsonl'), str(tmp_path / 'pins.json')


def test_w42_names_a_sweep_tag_is_its_own_label_and_has_a_store_key():
    assert X.label_to_tag('XRP6mSWPW') == 'XRP6mSWPW' and X.label_to_tag('XRP26mSWP') == 'XRP26mSWP'
    assert X.tag_to_key('XRP6mSWPW') == 'sweep_xrp_6m_wide' and X.tag_to_key('XRP26mSWP') == 'sweep_xrp_26m_tight'
    assert X.label_to_tag('XRP') == 'XRP3mW_C' and X.tag_to_key('XRP6mT_C') == 'xrp_tight_low_lev_6m_counter'      # as before


def test_w42_a_field_level_knob_is_its_own_fields():
    cur = {'tp_long': [10.0, 20.0], 'wt_n3': 4}
    want = {'tp_long': ([10.0, 25.0], False), 'wt_src': ('ohlc4', True)}
    assert X.fields_from_knobs({'_FIELDS': {'tp_long': [10.0, 25.0], 'wt_src': 'ohlc4'}}, cur) == want
    assert X.fields_from_knobs({'_FIELDS': json.dumps({'tp_long': [10.0, 25.0], 'wt_src': 'ohlc4'})}, cur) == want
    # AUTOSHIP-LF-P (engine row t_261115204455e5bde3, 11-15) AMENDS the 11-12 half of this contract: a bare field
    # name the live entry already holds is now an absolute field value (the GPU hunts write their whole genome as
    # bare knobs; gpu-NEAR9mT_C-09c1117f stood at 'unmapped knob lf_p'). What stays unmapped is a bare name the
    # store entry does NOT hold - autoship still never adds a setting the genome lacks.
    assert X.fields_from_knobs({'tp_long': [10.0, 25.0]}, cur) == {'tp_long': ([10.0, 25.0], False)}
    with pytest.raises(A.Stop):
        X.fields_from_knobs({'tp_top': [10.0, 25.0]}, cur)               # a bare field name NOT in the entry is still unmapped


def test_w42_the_fan_flag_comes_from_the_laptops_catalog_copy(tmp_path, monkeypatch):
    cat = tmp_path / 'catalog.json'
    cat.write_text(json.dumps({'tags': {'XRP6mT_C': {'settings': {'fan_layer': 1, 'fan_top_strength': 0.5}},
                                        'ADA3mW_C': {'settings': {'fan_layer': 1, 'fan_top_strength': 0}},
                                        'XRP6mSWP': {'kind': 'sweep'}}}))
    got = X.fan_map_local(['XRP6mT_C', 'ADA3mW_C', 'XRP6mSWP', 'NOPE_C'], str(cat))
    assert got == {'XRP6mT_C': (True, True), 'ADA3mW_C': (True, False), 'XRP6mSWP': (True, False), 'NOPE_C': (False, False)}
    with pytest.raises(A.Stop, match='h old'):
        X.fan_map_local(['XRP6mT_C'], str(cat), now=time.time() + X.CATALOG_OLD_S + 60)
    with pytest.raises(A.Stop, match='could not be read'):
        X.fan_map_local(['XRP6mT_C'], str(tmp_path / 'none.json'))
    monkeypatch.setattr(X, 'box_off', lambda: True)
    monkeypatch.setattr(X, 'CATALOG_COPY', str(cat))
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    assert box.fan_map(['XRP6mT_C']) == {'XRP6mT_C': (True, True)} and fr.calls == []        # no ssh


def test_w42_nothing_is_asked_of_the_bots_server(tmp_path, monkeypatch):
    monkeypatch.setattr(X, 'box_off', lambda: True)
    fr = FakeRun()
    git = X.Git(fr, str(tmp_path))
    box = X.Box(fr, git, state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    route = X.Route(fr, git, box, scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'shipped.json'),
                    state_path=str(tmp_path / 'box.json'))
    r = dict(row(), tag='DOGE9mT_C', fan=True)
    for call, name in ((lambda: box.ssh('python3 -'), 'python3'),):
        with pytest.raises(A.Stop, match='BOX-OFF') as e:
            call()
        assert name in str(e.value)
    # LIVEFAN-LOCAL (row t_261116035525c30345): the weekly live-fan check is NOT asked of the bot's server any more either.
    # With the box off the pre-registration is committed here and the check runs on this laptop (tools/livefan_local.py),
    # so prereg_and_start must not raise BOX-OFF and read() must answer from the numbers it recorded.
    import livefan_local
    # the real send answers its .out path, whose unix time proves the pre-registration came first (LIVEFAN-LOCAL-EVIDENCE)
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: 'C:/x/send_DOGE9mT_C_1795000000.out')
    monkeypatch.setattr(livefan_local, 'read', lambda path: ('keep', {'better': 60, 'worse': 31, 'sign_p': 0.01}))
    box.git = types.SimpleNamespace(append_commit=lambda rel, text, subject: 'deadbeef', ct=lambda sha: 1234)
    box.prereg_and_start(r)
    fan = box.st[A.key_of(r)]
    assert fan['state'] == 'running' and fan['sent'].endswith('_1795000000.out')    # the pre-registration stands BEFORE the send
    assert fan.get('prereg') == 'deadbeef'
    assert box.read(r)[0] == 'keep'
    assert box.st[A.key_of(r)]['state'] == 'keep'
    # UNSEEN-AUTO part 2 (row t_261116010905911419): the UNSEEN read is NOT asked of the bot's server any more. With the box
    # off the chain runs the same preregistered read on this laptop (tools/unseen_read.py send-local), so unseen() must
    # return a routing answer instead of raising BOX-OFF, and a NO READ (exit 3) only waits.
    route.local_read = lambda cand: (3, 'NO READ: the BEFORE arm made 0 trades in the window: nothing to compare')
    nxt, line = route.unseen(r, {'tag': 'DOGE9mT_C'}, dry=False)
    assert nxt == 'wait' and 'no read on the laptop' in line and '0 trades' in line, line
    assert box.log_missing_for(r) is False
    # AUTOSHIP-DM (engine DM 75952, 11-15): under gh_off a ship is no longer a Stop waiting for a person - it is an ASK,
    # a DM to the bot. A test must never touch the real DM channel, so the say is injected; not one command may reach
    # the box or gh either way.
    sent = []
    monkeypatch.setenv('B4L_RESTART_QUEUE', str(tmp_path / 'daily_restart_queue.json'))   # a test queue never writes the live one
    route2 = X.Route(fr, git, box, scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'shipped.json'),
                     state_path=str(tmp_path / 'box.json'), now=lambda: 1000.0,
                     say=lambda f: (sent.append(open(f, encoding='utf-8').read()), 900)[1])
    nums = {'read': 'abcd1234', 'prereg': 'ef567890', 'live_med': 381.0, 'cand_med': 509.0, 'better': 24, 'worse': 0, 'p': 0.0001, 'looks': 4}
    code, text = route2.ship(r, {'tag': 'DOGE9mT_C', 'key': 'k', 'knobs': {}, 'fields': {'tp_long': (1.5, False)},
                                 'before': {'tp_long': 1.1}}, nums, dry=False)
    # AUTOSHIP-WT-QUEUE (row t_261121180439500245, engine 18:04Z): this plan IS a WaveTrend bundle (a _C tag with
    # fields) - the DM was the dead end the bot itself reported (DM 82120), so the ship now goes to its queue file,
    # and the W42 promise gets STRONGER: not one command reached the box AND not one DM left either.
    assert code is None and 'queued the bot daily restart' in text and sent == [], text
    assert route2.last_queue['tag'] == 'DOGE9mT_C' and route2.last_ask == {}
    doc = json.load(open(tmp_path / 'daily_restart_queue.json', encoding='utf-8'))
    assert len(doc['entries']) == 1 and doc['entries'][0]['key'] == 'k', doc
    assert fr.calls == []                        # not one command reached the box
    # LIVEFAN-LOCAL: the laptop keeps its own run record in that state file now (where='laptop'), which is the point -
    # the numbers read() answers from have to live somewhere autoship already reads.
    assert json.load(open(str(tmp_path / 'box.json'), encoding='utf-8'))[A.key_of(r)]['where'] == 'laptop'
    # the chain: a fan-on row that reaches its live-fan check is NOT parked on BOX-OFF any more - the check runs here
    st, lines = A.step([r], {A.key_of(r): {'stage': 'prereg'}}, box, X.Store(shipped=str(tmp_path / 'shipped.json')), route, dry=False)
    assert fr.calls == [], 'no box command either way'
    assert not (st[A.key_of(r)]['stage'] == 'leader' and 'no laptop route yet' in str(st[A.key_of(r)].get('why') or '')), lines


def test_wt_entry_with_a_new_store_field_is_not_queued_but_reads_leader(tmp_path, monkeypatch):
    """WT-ADDS (the bot's DM 89768; engine's ADD TO SCOPE on row t_2611300939039dd74a): the bot's loader refuses every
    knob its live bundle entry lacks, so an entry that carries 'adds' is a ship that cannot happen - autoship never
    queues it, and the row reads leader with the fields named (the bot takes store-new fields as their own ask).
    adds [] queues as today."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    monkeypatch.setenv('B4L_RESTART_QUEUE', str(tmp_path / 'daily_restart_queue.json'))
    fr = FakeRun()
    git = X.Git(fr, str(tmp_path))
    box = X.Box(fr, git, state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    route = X.Route(fr, git, box, scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'shipped.json'),
                    state_path=str(tmp_path / 'box.json'), now=lambda: 1000.0, say=lambda f: 900)
    nums = {'read': 'abcd1234', 'prereg': 'ef567890', 'live_med': 381.0, 'cand_med': 509.0, 'better': 24, 'worse': 0,
            'p': 0.0001, 'looks': 4}
    r = dict(row(), tag='DOGE9mT_C', fan=True)
    plan = {'tag': 'DOGE9mT_C', 'key': 'doge_tight_low_lev_9m_counter', 'knobs': {},
            'fields': {'tp_long': (1.5, False), 'tp_new': ([1.0, 2.0], True)}, 'before': {'tp_long': 1.1}}
    with pytest.raises(A.Stop, match='needs a bot change first: tp_new') as e:
        route.ship(r, plan, nums, dry=False)
    assert 'tp_long' not in str(e.value), e.value                  # only the field the store lacks is named
    assert not (tmp_path / 'daily_restart_queue.json').exists(), 'an entry the bot would refuse never reaches the queue'
    assert not route.last_queue and fr.calls == [], 'no cursor seed and not one command reached the box'
    code, text = route.ship(r, dict(plan, fields={'tp_long': (1.5, False)}), nums, dry=False)     # adds [] queues today
    assert code is None and 'queued the bot daily restart' in text, text
    doc = json.load(open(tmp_path / 'daily_restart_queue.json', encoding='utf-8'))
    assert len(doc['entries']) == 1 and doc['entries'][0]['adds'] == [] and doc['entries'][0]['knobs']['tp_long'] == 1.5, doc


def test_w42_a_gpu_pass_reaches_the_dry_ship_line_with_no_github_and_no_box(tmp_path, monkeypatch, real_tools):
    """THE PLANT of the row: a CONFIRMED row in the GPU loop's shape (WaveTrend and sweep) goes row -> fan flag -> store
    plan -> ship_route --dry -> live_change --dry and prints the store's before -> after for every field. ship_route
    runs in this process and the REAL tools/live_change.py runs as its child (real_tools: --dry only, and its store, ship
    log and pin file are this test's temp files); ssh and gh are counted and must stay 0."""
    import live_change as L
    import ship_route as SR
    sweep = {'wt_n1': 101, 'wt_n2': 1, 'wt_n3': 1, 'wt_n4': 19, 'sp3_hi': 35.0, 'tp_pct': 0.76, 'max_adds': 35, 'limit_offset_pct': 0.2,
             'cooldown_bars': 32, 'set_off_pct': 1.0, 'ss_off_pct': 9.0, 'set_mult': 2.0, 'ss_mult': 4.0, 'lot_size': 1}
    store, log, pins = plant_store(tmp_path, {
        'xrp_tight_low_lev_6m_counter': {'settings': {'tp_long': [10.0, 20.0], 'wt_n3': 4, 'set_mult': 1.0}},
        'sweep_xrp_6m_tight': {'settings': sweep}})
    cat = tmp_path / 'catalog.json'
    cat.write_text(json.dumps({'tags': {'XRP6mT_C': {'settings': {'fan_layer': 0}}, 'XRP6mSWP': {'kind': 'sweep'},
                                        'XRP26mSWPW': {'kind': 'sweep'}}}))
    versions = tmp_path / 'VERSIONS.md'
    versions.write_text('| # | Coin |\n|---|---|\n| V68 | x |\n')
    before = {p: open(p, 'rb').read() for p in (os.path.join(store, 'live_change_0101a', 'bc_after.json'), log, pins, str(versions))}
    monkeypatch.setenv('B4L_RESTART_QUEUE', str(tmp_path / 'daily_restart_queue.json'))   # AUTOSHIP-BUNDLE-CLOSE: step() reads the queue for its bare sweep entries; this plan never sees a queue another test (or the laptop) holds
    monkeypatch.setattr(X, 'box_off', lambda: True)
    monkeypatch.setattr(X, 'CATALOG_COPY', str(cat))
    for name, val in (('gh_off', lambda: True), ('LOG', log), ('STORE', store), ('PINS', pins)):
        monkeypatch.setattr(L, name, val)
    sr_paths = {'root': str(tmp_path), 'versions': str(versions), 'ship_store': store, 'board': str(tmp_path / 'sb.json'),
                'dm_dir': str(tmp_path / 'dm'), 'gh_off': lambda: True}
    seen = {'ssh': 0, 'gh': 0, 'lc': [], 'out': []}

    def inner(cmd, inp=None, cwd=None):                      # ship_route's runner: the real live_change.py; git says a clean master
        if cmd[0] in ('ssh', 'gh'):
            seen[cmd[0]] += 1
            return 1, '', 'not allowed'
        if any(str(c).endswith('live_change.py') for c in cmd):
            seen['lc'].append(cmd)
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                               env=dict(os.environ, GH_OFF='1', B4L_SHIP_STORE=store, B4L_SHIP_LOG=log, B4L_SHIP_PINS=pins))
            return r.returncode, r.stdout, r.stderr
        if cmd[0] == 'git':
            return 0, ('' if 'status' in cmd else 'origin/master\n' if '@{u}' in cmd else 'master\n'), ''
        return 1, '', 'unexpected %s' % cmd[:4]

    def outer(cmd, inp=None, timeout=300):                   # the adapters' runner: ship_route itself, in this process
        if cmd[0] in ('ssh', 'gh'):
            seen[cmd[0]] += 1
            return 99, 'not allowed'
        route_py = [c for c in cmd if str(c).endswith('ship_route.py')]
        if route_py:
            lines = []
            rc = SR.main(cmd[cmd.index(route_py[0]) + 1:], run=inner, paths=sr_paths, out=lines.append)
            seen['out'] += lines
            return rc, '\n'.join(lines)
        return (0, 'abcd1234\n') if cmd[0] == 'git' else (99, 'unexpected')

    git = X.Git(outer, str(tmp_path))
    box = X.Box(outer, git, state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    store_ad = X.Store(shipped=str(tmp_path / 'shipped.json'))
    route = X.Route(outer, git, box, scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'shipped.json'),
                    state_path=str(tmp_path / 'box.json'), pins=pins)
    wt = row(coin='XRP6mT', candidate='auto: gpu-XRP6mT_C-aaaa1111', kind='wt',
             knobs={'_FIELDS': {'tp_long': [10.0, 25.0], 'wt_n3': 5}})
    sw = row(coin='XRP6mSWP', candidate='auto: gpu-XRP6mSWP-bbbb2222', kind='sweep',
             knobs={'_FIELDS': {'wt_n1': 207, 'tp_pct': 0.9, 'max_adds': 35, 'order_usd_t0': 36.9}})
    gone = row(coin='XRP26mSWPW', candidate='auto: gpu-XRP26mSWPW-cccc3333', kind='sweep', knobs={'_FIELDS': {'tp_pct': 2.7}})
    err, plan = X.explain([wt, sw, gone], {}, store_ad, route, box)
    text = '\n'.join(plan)
    assert err is None and text.count('ship --dry: ok') == 2, text
    assert 'tag XRP6mT_C, key xrp_tight_low_lev_6m_counter, fan-off' in text and 'tag XRP6mSWP, key sweep_xrp_6m_tight' in text, text
    assert 'the store has no entry sweep_xrp_26m_wide' in text and 'ingest' in text, text      # a sweep the store never held: said, not guessed
    out = '\n'.join(seen['out'])
    assert 'dry-change: xrp_tight_low_lev_6m_counter.tp_long [10.0, 20.0] -> [10.0, 25.0]' in out, out
    assert 'dry-change: xrp_tight_low_lev_6m_counter.wt_n3 4 -> 5' in out and 'B4L_WT_OWN_N_TAGS' in out, out
    assert 'dry-change: sweep_xrp_6m_tight.wt_n1 101 -> 207' in out and 'dry-change: sweep_xrp_6m_tight.tp_pct 0.76 -> 0.9' in out, out
    assert 'order_usd_t0' not in out and 'max_adds' not in out, out          # not scored by the read / not changed: never shipped
    assert '| V69 |' in out and out.count('nothing written') >= 2, out        # the row it WOULD write, and that it wrote none
    assert len(seen['lc']) == 4 and all('--dry' in c for c in seen['lc']), seen['lc']
    assert seen['ssh'] == 0 and seen['gh'] == 0, seen
    # the chain itself, at the stage that ships: WOULD ship, with the same dry line
    st, lines = X.run_pass(True, [wt], {A.key_of(wt): {'stage': 'read'}}, box, store_ad, route)
    assert len(lines) == 1 and lines[0].startswith('WOULD ship XRP6mT|auto: gpu-XRP6mT_C-aaaa1111'), lines
    assert st == {A.key_of(wt): {'stage': 'read'}}                             # a dry pass moves no stage
    # and not one byte of the records moved
    assert {p: open(p, 'rb').read() for p in before} == before
    assert os.listdir(store) == ['live_change_0101a'] and not os.path.exists(str(tmp_path / 'dm'))
    assert seen['ssh'] == 0 and seen['gh'] == 0, seen


def test_a_row_parked_on_box_off_for_its_unseen_read_goes_back_to_read(repo, tmp_path, monkeypatch):
    """UNSEEN-ON-LAPTOP (engine 11-16): the UNSEEN read has a laptop route now, so a BOX-OFF park on it is released"""
    monkeypatch.setenv('B4L_AUTOSHIP_UNSEEN_GATE', '1')
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    box, store = route.box, store_with({'wt_n1': 748}, tmp_path)
    st = {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': {'stage': 'leader', 'numbers': numbers_for(r),
                                                'why': X.BOX_OFF % 'the UNSEEN out-of-time read'}}
    state, lines = A.step([r], st, box, store, route, dry=True)
    assert any('UNPARK' in l and 'laptop' in l for l in lines), lines


def test_a_box_off_park_on_the_live_fan_check_goes_back_to_prereg(repo, tmp_path, monkeypatch):
    """LIVEFAN-LOCAL (row t_261116035525c30345): the weekly live-fan check has a laptop route now
    (tools/livefan_local.py; Box.prereg_and_start runs it and Box.read answers from the numbers while box_off), so a
    BOX-OFF park on it is released back to prereg - the opposite of what this test asserted before that route existed."""
    monkeypatch.setenv('B4L_AUTOSHIP_UNSEEN_GATE', '1')
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    box, store = route.box, store_with({'wt_n1': 748}, tmp_path)
    st = {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': {'stage': 'leader', 'numbers': numbers_for(r),
                                                'why': X.BOX_OFF % 'the weekly live-fan check'}}
    state, lines = A.step([r], st, box, store, route, dry=True)
    assert any('UNPARK' in l and 'live-fan' in l for l in lines), lines


def test_a_box_era_live_fan_error_gets_one_local_run(tmp_path, monkeypatch):
    """LIVEFAN-RETRY (row t_26111614152449f3ec): the stored 'error' of NEAR1mW|auto: ap_NEAR1mW_RS615d_11122127 came
    from a BOX run that died with the box era (its real record, autoship_box.json 11-16 14:1xZ, no local mark).
    livefan_local.py runs the same check on this laptop now, so that error is not a person's decision: _livefan_local
    must clear it, mark the record, and run the check ONCE locally - keeping the row's pre-registration."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    import livefan_local
    sends = []
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: sends.append(tag) or 'q77')
    key = 'NEAR1mW|auto: ap_NEAR1mW_RS615d_11122127'
    rec = {'coin': 'NEAR1mW', 'tag': 'NEAR1mW_C', 'script': 'run_s4xasnear1mwc11130628.sh',
           'log': 's4x_asnear1mwc11130628.log', 'state': 'error', 'started': 1794551332.31,
           'prereg': '3d7ba801', 'prereg_ct': 1794562098, 'written': True}
    p = tmp_path / 'box.json'
    p.write_text(json.dumps({key: rec}), encoding='utf-8')
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
    r = row(coin='NEAR1mW', tag='NEAR1mW_C', candidate='auto: ap_NEAR1mW_RS615d_11122127')
    box.prereg_and_start(r)                       # no A.Stop: the error is box-era and gets its one local run
    assert sends == ['NEAR1mW_C'] and fr.calls == [], (sends, fr.calls)
    s = box.st[key]
    assert s['state'] == 'running' and s['sent'] == 'q77' and s['local_retry'] == 1, s
    assert s['prereg'] == '3d7ba801', s           # the old pre-registration stands: no second commit


def test_a_live_fan_error_after_its_local_run_stops_as_before(tmp_path, monkeypatch):
    """LIVEFAN-RETRY, the other face: a local retry (s['local_retry']) that errors again is a real error, and 'keep'
    and 'drop' were never a box-era artifact - all three still raise A.Stop, exactly as before this row."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    import livefan_local
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: 'q77')
    key = 'NEAR1mW|auto: ap_NEAR1mW_RS615d_11122127'
    base = {'coin': 'NEAR1mW', 'tag': 'NEAR1mW_C', 'script': 'x.sh', 'log': 'x.log', 'started': 1794551332.31,
            'prereg': '3d7ba801', 'prereg_ct': 1794562098, 'sent': 'q77'}
    fr = FakeRun()
    r = row(coin='NEAR1mW', tag='NEAR1mW_C', candidate='auto: ap_NEAR1mW_RS615d_11122127')
    for state, extra in (('error', {'local_retry': 1}), ('error', {'local': 1}), ('keep', {}), ('drop', {})):
        p = tmp_path / ('box-%s.json' % state)
        p.write_text(json.dumps({key: dict(base, state=state, **extra)}), encoding='utf-8')
        box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
        with pytest.raises(A.Stop, match='not started again'):
            box.prereg_and_start(r)


def test_a_leader_park_on_the_live_fan_error_goes_back_exactly_once(repo, tmp_path, monkeypatch):
    """LIVEFAN-RETRY, the stage machine (autoship.py): NEAR1mW|auto: ap_NEAR1mW_RS615d_11122127 sits at 'leader'
    with why 'a live-fan run of this row ended (error): it is not started again' and nobody is asked. The row goes
    back to the live-fan stage ONCE; the mark stays on the record, so a row that parks there again is left to the
    leader (its local run already errored too)."""
    monkeypatch.setenv('B4L_AUTOSHIP_UNSEEN_GATE', '1')
    fr, route, r, plan = _unseen_route(repo, tmp_path, [])
    box, store = route.box, store_with({'wt_n1': 748}, tmp_path)
    why = 'a live-fan run of this row ended (error): it is not started again'
    st = {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': {'stage': 'leader', 'numbers': numbers_for(r), 'why': why}}
    state, lines = A.step([r], st, box, store, route, dry=True)
    assert any('UNPARK' in l and 'live-fan' in l for l in lines), lines
    st2 = {'DOGE9mT|auto: ap_DOGE9mT_TOP_1106': {'stage': 'leader', 'numbers': numbers_for(r),
                                                 'why': why, 'fan_local': 1}}
    state2, lines2 = A.step([r], st2, box, store, route, dry=True)
    assert not any('UNPARK' in l for l in lines2), lines2
    assert any('LEADER' in l for l in lines2), lines2


# ------------------------------------------------------- the plants that kill orion's FREE-MUTATE survivors (M5, M7, M9)
def test_log_missing_needs_rc_1_and_the_words():
    """M5: `int(rc or 0) == 1` is the line that separates tail saying the LOG IS NOT THERE (rc 1, "No such file") from
    tail saying anything else (rc 0). Swapped to `== 0` the gate calls a real answer a missing log."""
    assert X.log_missing(1, 'tail: cannot open /home/b/engine_loop/s4/x.log for reading: No such file or directory') is True
    assert X.log_missing(1, 'tail: x.log: No such file or directory') is True
    assert X.log_missing(0, 'tail: x.log: No such file or directory') is False        # rc 0: tail answered
    assert X.log_missing(1, 'lm read 1: {"error": "rows not all back"}') is False     # the file was there
    assert X.log_missing(255, 'ssh: connect to host port 22: Connection timed out') is False


def test_r_keeps_twelve_significant_digits():
    """M7: the store carries numbers rounded to 12 significant digits (`%.12g`); `%.11g` would write a value the store's
    own comparison and the shipped entry no longer agree on."""
    assert X._r(1.234567890123456) == 1.23456789012
    assert X._r(1.234567890123456) != 1.2345678901
    assert X._r(0.000123456789012345) == 0.000123456789012
    assert X._r(3302.8200000001) == 3302.82


def test_same_is_false_when_one_list_element_differs():
    """M9: a live list is equal only when EVERY element is equal (`all`); with `any` one equal element would call a
    changed list the same one and ALREADY LIVE would pass."""
    assert X._same([1.0, 2.0, 3.0], [1.0, 9.0, 3.0]) is False
    assert X._same([1.0, 2.0, 3.0], [1.0, 2.0, 3.0]) is True
    assert X._same(['a', 'b'], ['a', 'c']) is False
    assert X._same([2.0], [2.0, 2.0]) is False                                        # a shorter list is not the same one
    assert X._same([[1.0, 2.0]], [[1.0, 9.0]]) is False                                # nested, element-wise too



def test_a_ship_check_whose_knobs_no_run_applies_stops_before_its_prereg(tmp_path, monkeypatch):
    """SHIP-KERNEL-KNOBS (engine_helper 11-19, row t_261119194041863697, measured): XRP6mW_C's check read BASE == STACK on
    all 91 starts (better 0, worse 0) and was recorded DROP, because its STACK knobs were loose config keys (lf_p, sf_p,
    bblf_*) that NO lane applies: studies/multistart_survival.py:423-427 exports each arm key to os.environ, and the engine
    and the card read config numbers only through B4L_CFG_SCALE. Such a row must stop at the leader with the keys named -
    no pre-registration commit, no send - instead of a 91-start run that compares an arm with itself."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    import livefan_local
    sends, commits = [], []
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: sends.append(tag) or 'q1')
    monkeypatch.setattr(livefan_local, 'live_settings', lambda tag: {})          # ENCODE-KNOBS: keys the tag does not hold
    box.git = types.SimpleNamespace(append_commit=lambda *a: commits.append(a) or 'deadbeef', ct=lambda sha: 1234)
    r = dict(row(coin='DOGE1mT', knobs={'lf_p': 0.13, 'sf_p': 0.13, 'bblf_p': 0.16}), tag='DOGE1mT_C', fan=True)
    with pytest.raises(A.Stop, match='bblf_p, lf_p, sf_p'):
        box.prereg_and_start(r)
    assert sends == [] and commits == [] and A.key_of(r) not in box.st
    ok = dict(row(coin='DOGE1mT'), tag='DOGE1mT_C', fan=True)                    # the env-only control still runs
    box.prereg_and_start(ok)
    assert sends == ['DOGE1mT_C'] and box.st[A.key_of(ok)]['state'] == 'running'


def test_a_hunts_absolute_knobs_are_encoded_and_checked_before_the_prereg(tmp_path, monkeypatch):
    """ENCODE-KNOBS (engine_helper 11-20, row t_26112001594097ad4f; engine DM 81008): a gpu-* candidate whose knobs ARE
    settings of the tag goes on - encoded as the STACK's catalog fields and checked by the send's own field check BEFORE
    the pre-registration; a field the engine does not read (check_fields raises) stops the row, named, with no commit.
    RED on ccf723e6: every loose key stopped the row."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(tmp_path / 'box.json'), scoreboard=str(tmp_path / 'sb.json'))
    import livefan_local
    sends, commits, checked = [], [], []
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: sends.append((tag, dict(knobs))) or 'q1')
    monkeypatch.setattr(livefan_local, 'live_settings', lambda tag: {'lf_p': 0.2, 'sf_p': 0.2, 'tp_long': [5, 9, 12, 14, 20]})
    monkeypatch.setattr(livefan_local, 'check_fields', lambda tag, stack: checked.append((tag, stack)))
    box.git = types.SimpleNamespace(append_commit=lambda *a: commits.append(a) or 'deadbeef', ct=lambda sha: 1234)
    knobs = {'lf_p': 0.13, 'sf_p': 0.13, 'tp_long_1': 6}
    r = dict(row(coin='DOGE1mT', knobs=knobs), tag='DOGE1mT_C', fan=True)
    box.prereg_and_start(r)
    assert checked == [('DOGE1mT_C', {'_FIELDS': {'lf_p': 0.13, 'sf_p': 0.13, 'tp_long': [6, 9, 12, 14, 20]}})]
    assert commits and sends == [('DOGE1mT_C', knobs)] and box.st[A.key_of(r)]['state'] == 'running'

    def refuse(tag, stack):
        raise ValueError("field 'lf_p' of DOGE1mT_C: changing it changes neither the engine's cfg nor its env")
    monkeypatch.setattr(livefan_local, 'check_fields', refuse)
    r2 = dict(row(coin='DOGE9mT', knobs=knobs), tag='DOGE9mT_C', fan=True)
    n = len(commits)
    with pytest.raises(A.Stop, match="field 'lf_p'"):
        box.prereg_and_start(r2)
    assert len(commits) == n and A.key_of(r2) not in box.st


def test_a_full_queue_leaves_no_live_fan_run_claimed_and_sends_next_pass(tmp_path, monkeypatch):
    """AUDIT-M1 (row t_2611201559332cce7f): _livefan_local saved state 'running' right after the PRE-REGISTRATION commit,
    BEFORE any send. When livefan_local.send found the queue full it returned None and the pass ended holding a record
    that claims a run nobody started; the next pass saw 'running' and returned at once (the early return never looked at
    sent), so the check was never sent and the stage answered FAN running for ever. A queue-full pass must record the
    pre-registration and wait, and the next pass must send."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    import livefan_local
    monkeypatch.setattr(livefan_local, 'check_fields', lambda tag, stack: None)
    calls = []
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: calls.append(tag) or None)      # the queue is full
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(tmp_path / 'box.json'),
                scoreboard=str(tmp_path / 'sb.json'))
    box.git = types.SimpleNamespace(append_commit=lambda *a: 'deadbeef', ct=lambda sha: 1234)
    r = row(coin='ENA9mT', tag='ENA9mT_C', candidate='auto: ap_ENA9mT_RS485c_11121357')
    box.prereg_and_start(r)
    s = box.st[A.key_of(r)]
    assert calls == ['ENA9mT_C'] and s.get('sent') is None, (calls, s)
    assert s['state'] != 'running', s                              # nothing was sent: no record of a run may say running
    assert s.get('prereg') == 'deadbeef', s                         # the pre-registration still stands before the send
    calls.clear()
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: calls.append(tag) or 'q9')       # room now
    box.prereg_and_start(r)
    assert calls == ['ENA9mT_C'] and box.st[A.key_of(r)]['sent'] == 'q9', (calls, box.st[A.key_of(r)])
    assert box.st[A.key_of(r)]['state'] == 'running' and box.st[A.key_of(r)]['prereg'] == 'deadbeef'
    calls.clear()
    box.prereg_and_start(r)                                         # a sent check is never sent twice
    assert calls == [], calls


def test_a_box_era_running_record_without_a_laptop_send_is_not_forever_running(tmp_path, monkeypatch):
    """AUDIT-M1's other half, on the REAL shape measured 11-21 16:4xZ in ~/B4L/agents/engine/autoship_box.json:
    ENA9mT|auto: ap_ENA9mT_RS485c_11121357 = state 'running', prereg 70f455df, script + log, sent null, no local mark,
    started 9.1 days ago - and 45 more box-era records hold a log and no sent. While the box is OFF nothing written there
    can ever answer, so read() must say orphan (the stage machine re-sends once, then stops with the reason - FAN-ORPHAN's
    own rule) instead of 'running' for ever, and that one re-send must really run the check on this laptop."""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    import livefan_local
    sends = []
    monkeypatch.setattr(livefan_local, 'check_fields', lambda tag, stack: None)
    monkeypatch.setattr(livefan_local, 'send', lambda tag, knobs: sends.append(tag) or 'q3')
    key = 'ENA9mT|auto: ap_ENA9mT_RS485c_11121357'
    rec = {'coin': 'ENA9mT', 'tag': 'ENA9mT_C', 'script': 'run_s4xasena9mtc11121521.sh',
           'log': 's4x_asena9mtc11121521.log', 'state': 'running', 'started': 1794496870.36,
           'prereg': '70f455df', 'prereg_ct': 1794529381, 'written': True}
    p = tmp_path / 'box.json'
    p.write_text(json.dumps({key: rec}), encoding='utf-8')
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
    r = row(coin='ENA9mT', tag='ENA9mT_C', candidate='auto: ap_ENA9mT_RS485c_11121357')
    state, nums = box.read(r)
    assert state == 'orphan' and 'no record of a run' in nums['why'], (state, nums)     # box-era log: never answers
    box.prereg_and_start(r)                                                             # the one re-send
    assert sends == ['ENA9mT_C'] and box.st[key]['sent'] == 'q3', (sends, box.st[key])
    assert box.st[key].get('local') == 1, box.st[key]           # made HERE: its later 'error' is real, not a box artifact
    assert box.st[key]['prereg'] == '70f455df', box.st[key]     # the old pre-registration stands: no second commit


def test_take_lock_empty_lock_race_only_one_holder_wins(tmp_path, monkeypatch):
    """AUDIT-FIX +1 (take_lock T54): between the O_EXCL creation and the pid write a rival can read the
    still-empty lock as pid None, remove it and create its own; the creator then writes its pid into an
    orphan fd and must NOT also return True. The rival's delayed removal is injected at the creator's close."""
    lock = str(tmp_path / 'autoship.lock')
    rival_pid = 999999
    real_close = os.close
    swapped = []

    def close_with_rival(fd):
        real_close(fd)
        if not swapped:
            swapped.append(True)
            os.remove(lock)                                      # the rival that read the lock empty removes it now (delayed past the creator's write)
            pathlib.Path(lock).write_text('%d rival' % rival_pid, encoding='utf-8')

    monkeypatch.setattr(X.os, 'close', close_with_rival)
    assert X.take_lock(lock) is False                            # the creator lost its file: it does not hold the lock
    assert pathlib.Path(lock).read_text(encoding='utf-8').startswith(str(rival_pid))   # and the rival's lock is untouched


def test_a_tie_drop_recorded_before_ties_void_is_judged_again(tmp_path):
    """MIGRATE-TIE-DROP (AUDIT-M4, row t_261120155935a66fc9): the record measured live in
    ~/B4L/agents/engine/autoship_box.json - XRP|auto: gpu-XRP6mW_C-9db8cd74, a read that tied on all 91 starts
    (better 0 / worse 0 / sign_p 1.0 / keep FAIL) stored as state 'drop', stage 'failed', while the row is still in
    play. A tie is a VOID: the row must be judged again where the knob applies, with the reason on the record."""
    key = 'XRP|auto: gpu-XRP6mW_C-9db8cd74'
    p = tmp_path / 'box.json'
    p.write_text(json.dumps({key: {'coin': 'XRP', 'tag': 'XRP6mW_C', 'state': 'drop', 'local': 1,
                                   'prereg': 'ce19bd4f', 'sent': 'send.out',
                                   'fan': {'better': 0, 'worse': 0, 'sign_p': 1.0, 'deaths': 0, 'starts': 91,
                                           'keep': 'FAIL'}}}), encoding='utf-8')
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
    r = row(coin='XRP', tag='XRP6mW_C', candidate='auto: gpu-XRP6mW_C-9db8cd74')
    state = {key: {'stage': 'failed', 'why': 'the live-fan check reported error'}}
    lines = box.migrate_tie_drops([r], state)
    assert len(lines) == 1 and lines[0].startswith('MIGRATE-TIE-DROP'), lines
    assert state[key] == {'stage': 'prereg', 'tie_migrated': 1}, state[key]
    rec = json.load(open(p, encoding='utf-8'))[key]                   # what the NEXT pass reads is the file
    assert rec.get('voids') == 1 and 'did not reach the scorer' in rec.get('void_why', ''), rec
    assert rec.get('state') is None and rec.get('void_prereg') == 'ce19bd4f', rec
    assert box.migrate_tie_drops([r], {key: dict(state[key])}) == [], 'the step is self-annulling'


def test_a_drop_with_no_recorded_read_is_never_resurrected(tmp_path):
    """The vacuity trap the measurement caught: NEAR1mW|auto: ap_NEAR1mW_RS7907_11121042 is a REAL loss (31 better /
    60 worse, sign_p 0.0031 in its own stage numbers) whose box record holds no 'fan' dict at all. The audit's bare
    rule - state 'drop' and better == worse == 0 - is vacuously true there and would have woken a genuine loser and
    spent a fresh check on it. The signature requires a recorded read with starts."""
    key = 'NEAR1mW|auto: ap_NEAR1mW_RS7907_11121042'
    p = tmp_path / 'box.json'
    p.write_text(json.dumps({key: {'coin': 'NEAR1mW', 'tag': 'NEAR1mW_C', 'log': 's4x_asnear1mwc11121753.log',
                                   'state': 'drop', 'prereg': '1647f496'}}), encoding='utf-8')
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
    r = row(coin='NEAR1mW', tag='NEAR1mW_C', candidate='auto: ap_NEAR1mW_RS7907_11121042')
    state = {key: {'stage': 'failed'}}
    assert box.migrate_tie_drops([r], state) == [], 'a drop with no recorded read is a loss, not a void'
    assert state[key] == {'stage': 'failed'}, state[key]
    assert json.load(open(p, encoding='utf-8'))[key]['state'] == 'drop'


def test_a_tie_the_catalog_no_longer_holds_is_left_alone(tmp_path):
    """a migration must never wake a candidate the catalog already dropped: only rows in play today are touched"""
    key = 'XRP|auto: gpu-XRP6mW_C-9db8cd74'
    p = tmp_path / 'box.json'
    p.write_text(json.dumps({key: {'coin': 'XRP', 'tag': 'XRP6mW_C', 'state': 'drop',
                                   'fan': {'better': 0, 'worse': 0, 'starts': 91, 'keep': 'FAIL'}}}),
                  encoding='utf-8')
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
    state = {key: {'stage': 'failed'}}
    assert box.migrate_tie_drops([], state) == []                     # the row is not in the catalog
    assert state[key] == {'stage': 'failed'} and json.load(open(p, encoding='utf-8'))[key]['state'] == 'drop'


def _unreadable_box(tmp_path, monkeypatch, exc, started=1795026879.0, now=1795026879.0 + 60):
    """one laptop live-fan record whose send file the reader cannot read (AUDIT-M3's shape)"""
    monkeypatch.setattr(X, 'box_off', lambda: True)
    import livefan_local

    def boom(path):
        raise exc

    monkeypatch.setattr(livefan_local, 'read', boom)
    key = 'XRP|auto: gpu-XRP6mW_C-9db8cd74'
    p = tmp_path / 'box.json'
    p.write_text(json.dumps({key: {'coin': 'XRP', 'tag': 'XRP6mW_C', 'state': 'running', 'local': 1,
                                   'sent': 'q7.send.out', 'prereg': 'ce19bd4f', 'started': started}}),
                  encoding='utf-8')
    fr = FakeRun()
    box = X.Box(fr, X.Git(fr, str(tmp_path)), now=lambda: now, state_path=str(p), scoreboard=str(tmp_path / 'sb.json'))
    return box, key, row(coin='XRP', tag='XRP6mW_C', candidate='auto: gpu-XRP6mW_C-9db8cd74')


def test_one_bad_live_fan_send_file_waits_instead_of_stopping_the_pass(tmp_path, monkeypatch):
    """AUDIT-M3 (row t_2611201559345eb2c2): livefan_local.read can raise on ONE bad send file (ImportError, a KeyError
    when an arm's rows are missing, a ValueError on a truncated file). step() catches only Wait/Queued/Drop/Stop, so
    today that file aborts the WHOLE pass every cycle and no row moves - asked rows included. Red on master: the
    ValueError runs out of Box.read; here it is a named WAIT and the stage does not move."""
    import autoship as ASU
    box, key, r = _unreadable_box(tmp_path, monkeypatch, ValueError('Unterminated data: truncated send file'))
    with pytest.raises(A.Wait, match='read failed for now'):
        box.read(r)
    st, lines = ASU.step([r], {key: {'stage': 'fan_started'}}, box, ASU.FakeStore(), ASU.FakeRoute(), dry=False)
    assert st[key]['stage'] == 'fan_started', (st[key], lines)        # the row keeps its run
    assert any(ln.startswith('WAIT') and 'truncated send file' in ln for ln in lines), lines


def test_a_send_file_that_keeps_failing_past_the_bar_becomes_a_named_error(tmp_path, monkeypatch):
    """AUDIT-M3's second half (the bar the laptop branch's comment has promised since 11-17 and never applied): a file
    that fails past LIVE_AFTER_H is an error a person sees, with the fault named - not a silent retry forever."""
    box, key, r = _unreadable_box(tmp_path, monkeypatch, KeyError("'BASE'"),
                                  started=1795000000.0, now=1795000000.0 + X.LIVE_AFTER_H * 3600 + 60)
    state, nums = box.read(r)
    assert state == 'error' and 'never answered' in nums['why'] and 'KeyError' in nums['why'], (state, nums)
    assert box.st[key]['state'] == 'error', box.st[key]               # recorded, so the next pass reports it on


def test_the_reader_own_stop_is_never_swallowed_into_a_wait(tmp_path, monkeypatch):
    """the guard is for a FAULT: a Wait or a Stop the reader raises on purpose stays itself, or a real stop would be
    retried forever as a wait."""
    box, _key, r = _unreadable_box(tmp_path, monkeypatch, A.Stop('the live-fan run ended'))
    with pytest.raises(A.Stop, match='run ended'):
        box.read(r)


def test_a_dm_ship_records_the_four_records_once(repo, tmp_path, monkeypatch):
    """DM-SHIP-RECORDS (row t_261126123125ef9ad1, engine 11-26 06:47Z + 07:08Z): a ship the bot answers 'live' in a DM
    leaves the four records a queue close leaves - the scoreboard's live mark and sent text, the shipped.json entry, the
    ship_log line and the VERSIONS row - and a second pass writes none of them twice. Measured 11-26 on NEAR1mSWPW: the
    row read 'shipped' while all four were missing, and engine wrote them by hand afterwards."""
    monkeypatch.setattr(X, 'SHIP_LOG', os.path.join(repo, 'studies', 'out', 'ship_log.jsonl'))
    os.makedirs(os.path.join(repo, 'studies', 'out'), exist_ok=True)
    open(os.path.join(repo, X.VERSIONS_REL), 'w', newline='\n').write(
        '# VERSIONS\n\n| V76 | DOGE 3m sweep (DOGE3mSWP) | a bundle | 1 | 2 | +1.0% | 24 / 0 | 0.0002 | fresh | LIVE x |\n')
    open(os.path.join(repo, 'studies', 'out', 'ship_log.jsonl'), 'w', newline='\n').write('')
    sh(repo, 'add', '-A')
    sh(repo, 'commit', '-q', '-m', 'versions + ship log')
    sh(repo, 'push', '-q', 'origin', 'master')
    fr = FakeRun()
    git = X.Git(fr, repo)
    sb, shp = str(tmp_path / 'sb.json'), str(tmp_path / 'sh.json')
    r = row()
    json.dump([r], open(sb, 'w'))
    box = X.Box(fr, git, now=lambda: 1793990000, state_path=str(tmp_path / 'box.json'), scoreboard=sb)
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=sb, shipped=shp,
                    state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    assert 'dm:900' in route.record_dm_ship(r, 'DOGE9mT_C', 900, dry=True)      # the dry pass names the mark
    assert not json.load(open(sb))[0].get('live')                              # and writes nothing
    assert not os.path.exists(shp)
    words = route.record_dm_ship(r, 'DOGE9mT_C', 900, dry=False)
    live = json.load(open(sb))[0]
    assert live['live'] == 'dm:900' and 'DM 900' in live['bot'], live
    assert 'dm:900' in live['sent'] and 'the bot answered live in DM 900' in live['sent'], live['sent']
    assert json.load(open(shp))['DOGE9mT']['mark'] == 'dm:900'                  # (b) shipped.json keeps the row's knobs
    assert json.load(open(shp))['DOGE9mT']['knobs'] == r['knobs']
    log = [json.loads(ln) for ln in open(X.SHIP_LOG, encoding='utf-8') if ln.strip()]
    assert len(log) == 1 and log[0]['route'].startswith('bot DM 900 (autoship entry ')  # (c) the ship_log line
    assert log[0]['ship'].endswith('-DOGE9mT_C') and log[0]['store'].startswith('none (DM)'), log[0]
    vers = open(os.path.join(repo, X.VERSIONS_REL), encoding='utf-8').read()
    assert '| V77 |' in vers and 'DM 900' in vers and 'DOGE9mT_C' in vers, vers  # (d) the VERSIONS row, numbered after
    assert 'VERSIONS row V77' in words and 'ship_log line' in words, words
    again = route.record_dm_ship(r, 'DOGE9mT_C', 900, dry=False)               # a retried pass: nothing twice
    assert 'already live dm:900' in again and 'already holds DM 900' in again, again
    assert len([json.loads(ln) for ln in open(X.SHIP_LOG, encoding='utf-8') if ln.strip()]) == 1
    assert open(os.path.join(repo, X.VERSIONS_REL), encoding='utf-8').read().count('| V77 |') == 1
    assert json.load(open(sb))[0]['live'] == 'dm:900'


# ---------------------------------------------------------------------------------- AUDIT-FIX t_26120321471336394c (14 findings)
# Each test names the finding it pins (brief auditfix-197218ddb45571). JSON carries NaN; NaN is truthy, not None and not == itself.
NAN = float('nan')


def _fresh_row(**fresh):
    f = {'median': [1.0, 2.0], 'better': 9, 'worse': 1, 'boot_p': 0.02, 'at': '2026-12-03T06:30:00Z', 'n': 40}
    f.update(fresh)
    return {'coin': 'ENA', 'candidate': 'auto: gpu-ENA9mT_C-0123abcd', 'knobs': {'B4L_TP_LEVEL': '1:0.8'}, 'looks': 5,
            'better': 7, 'worse': 1, 'boot_p': 0.01, 'fresh': f}


def test_f01_tag_words_of_a_missing_tag_is_blank_not_the_word_None():
    assert X.tag_words(None) == ''
    assert X.tag_words('') == ''
    assert X.tag_words('NEAR6mSWP') == 'NEAR 6m sweep (NEAR6mSWP)'
    assert X.tag_words('odd-shape') == 'odd-shape'                        # an unknown shape still stays the tag


def test_f02_REFUTED_a_zero_fresh_looks_is_no_count_and_falls_to_the_rows():
    # REFUTED 2 (and 12): looks is the number of looks the bar divides by (0.05 / looks); a pass has at least one, 0 of the 78 live
    # fresh passes carries a 0 (min 1), and test_kill_autoship_adapters_fold pins 0 -> the row's count (bar_zero_falls_to_row_3,
    # looks_zero_falls_back). The seat's test wants '(5 looks)' absent: that would print the zero as a count.
    entry = {'tag': 'ENA9mT_C', 'fresh': {'looks': 0, 'median': [1.0, 2.0]}, 'knobs': {}}
    ts = '2026-12-03T06:30:00Z'
    assert '(5 looks)' in X.versions_row(1, entry, {'looks': 5}, ts, False)
    entry['fresh']['looks'] = 3
    assert '(3 looks)' in X.versions_row(1, entry, {'looks': 5}, ts, False)
    del entry['fresh']['looks']
    assert '(5 looks)' in X.versions_row(1, entry, {'looks': 5}, ts, False)             # absent: the row's count, as before


def test_f02_a_nan_fresh_looks_is_no_count_in_the_versions_row():
    entry = {'tag': 'ENA9mT_C', 'fresh': {'looks': NAN, 'median': [1.0, 2.0]}, 'knobs': {}}
    out = X.versions_row(1, entry, {'looks': 5}, '2026-12-03T06:30:00Z', False)
    assert '(5 looks)' in out and 'nan' not in out


def test_versions_row_offset_ts_is_converted_to_utc():
    # AUDIT-FIX(t_261206012738a551bf) versions_row (T39): the LIVE cell sliced the wall clock out of
    # ts and labelled it Z, so a ts carrying an offset (+05:00) read 06:30Z for the 01:30Z instant.
    entry = {'tag': 'ENA9mT_C', 'fresh': {'median': [1.0, 2.0]}, 'knobs': {}}
    assert 'LIVE 01:30Z 11-23' in X.versions_row(1, entry, {}, '2025-11-23T06:30:00+05:00', False)
    assert 'LIVE 20:30Z 11-22' in X.versions_row(1, entry, {}, '2025-11-23T01:30:00+05:00', False)   # date rolls back in UTC
    assert 'LIVE 06:30Z 11-23' in X.versions_row(1, entry, {}, '2025-11-23T06:30:00Z', False)
    assert 'LIVE 06:30Z 11-23' in X.versions_row(1, entry, {}, '2025-11-23T06:30', False)


def test_f03_real_run_never_raises(monkeypatch):
    assert X.real_run([])[0] == 99 and X.real_run(None)[0] == 99 and X.real_run(['x\x00y'])[0] == 99

    def posix_empty_argv(*a, **k):
        raise IndexError('list index out of range')              # subprocess.run([]) on POSIX: Popen reads args[0]
    monkeypatch.setattr(X.subprocess, 'run', posix_empty_argv)
    code, out = X.real_run([])
    assert code == 99 and 'IndexError' in out


def test_f04_atomic_json_fsyncs_before_the_rename(tmp_path, monkeypatch):
    events = []
    target = tmp_path / 'data.json'
    monkeypatch.setattr(os, 'fsync', lambda fd: events.append('fsync'), raising=False)
    real_replace = os.replace
    monkeypatch.setattr(os, 'replace', lambda s, d: (events.append('replace'), real_replace(s, d))[1])
    X.atomic_json(str(target), {'a': 1})
    assert events == ['fsync', 'replace']
    assert json.loads(target.read_text(encoding='utf-8')) == {'a': 1}


def test_f05_wt_ship_of_a_nan_tag_is_false_not_a_crash():
    assert X.wt_ship({'tag': NAN, 'fields': {'wt_n1': 5}}) is False
    assert X.wt_ship({'tag': None}) is False and X.wt_ship(None) is False
    assert X.wt_ship({'tag': 'ENA9mT_C', 'fields': {'wt_n1': 5}}) is True


def test_f06_no_coin_names_no_tag_and_the_store_key_stops_loudly():
    assert X.label_to_tag('') == '' and X.label_to_tag(NAN) == ''          # '3mW_C' named a tag with no symbol
    assert X.row_tag({}) == '' and X.row_tag({'coin': ''}) == ''
    assert X.label_to_tag('ENA') == 'ENA3mW_C' and X.label_to_tag('DOGE9mT') == 'DOGE9mT_C' and X.label_to_tag('XRP6mSWPW') == 'XRP6mSWPW'
    with pytest.raises(A.Stop) as e:
        X.tag_to_key('')
    assert 'no coin' in str(e.value)
    assert X.stale_reason({'coin': ''}) is None                              # the caller that expects a Stop still gets its None


def test_f07_row_tag_of_a_nan_row_is_blank_not_an_AttributeError():
    assert X.row_tag(NAN) == '' and X.row_tag(None) == ''
    assert X.row_tag({'coin': 'NEAR', 'candidate': 'auto: gpu-NEAR9mT_C-09c1117f'}) == 'NEAR9mT_C'


@pytest.mark.parametrize('bad', [NAN, float('inf'), None])
def test_f08_f09_a_bad_looks_count_falls_back_to_the_rows_in_both_entries(bad):
    row = _fresh_row(looks=bad)
    pre = X.prereg_entry(row, 'ENA9mT_C', 's.sh', 'l.log', 1796350000)
    assert '5-look bar 0.01' in pre
    rd = X.read_entry(row, 'ENA9mT_C', 'abcd1234', 1796350000, None, None, 1796350000)
    assert 'at 5 looks (bar 0.01)' in rd


def test_f10_a_nan_number_in_the_fan_read_is_an_error_never_a_drop():
    body = '{"BASE": {"deaths": 0}, "STACK": {"starts": 10, "better": 7, "worse": 2, "sign_p": %s, "deaths": 0}}'
    for bad in ('NaN', 'Infinity'):
        state, fan, _ = X.parse_log('t1 lm read 1: ' + body % bad)
        assert state == 'error' and fan['starts'] == 10
    assert X.parse_log('t1 lm read 1: ' + body % '0.01')[0] == 'keep'


def test_f11_lf_fields_treats_a_nan_count_as_missing():
    assert X.lf_fields({'stack_deaths': NAN, 'deaths': 2})['stack_deaths'] == 2
    assert 'stack_deaths' not in X.lf_fields({'deaths': NAN})                 # a NaN is not copied as if valid
    assert X.lf_fields({'stack_deaths': 0, 'deaths': 3})['stack_deaths'] == 0   # a real 0 is kept, never replaced
    assert X.lf_fields({'deaths': 4})['stack_deaths'] == 4 and X.lf_fields(None) is None


def test_f12_REFUTED_zero_looks_stays_missing_and_nan_looks_falls_to_the_rows():
    # REFUTED 12 as written (see test_f02_REFUTED...): a 0 is no count, so with no row count the answer stays None
    assert X.numbers_of({'fresh': {'looks': 0, 'median': [1, 2]}}, None, None, {})['looks'] is None
    assert X.numbers_of({'fresh': {'looks': 0, 'median': [1, 2]}, 'looks': 7}, None, None, {})['looks'] == 7
    assert X.numbers_of({'fresh': {'median': [1, 2]}, 'looks': 7}, None, None, {})['looks'] == 7
    assert X.numbers_of({'fresh': {'looks': NAN, 'median': [1, 2]}, 'looks': 7}, None, None, {})['looks'] == 7


def test_f13_mark_failed_matches_a_nan_coin_row(tmp_path):
    path = str(tmp_path / 'sb.json')
    json.dump([{'coin': NAN, 'candidate': 'c1'}, {'coin': 'ENA', 'candidate': 'c2'}], open(path, 'w'))
    X.mark_failed(path, {'coin': NAN, 'candidate': 'c1'}, 'why')
    rows = json.load(open(path))
    assert rows[0]['failed']['why'] == 'why' and 'failed' not in rows[1]
    with pytest.raises(A.Stop):
        X.mark_failed(path, {'coin': 'ENA', 'candidate': 'nope'}, 'why')       # no match still stops


def test_f14_REFUTED_a_one_item_median_is_the_live_median_only():
    # median is (live, candidate): its last item of a one-item median is the LIVE number, so filling cand_med from it would hand
    # the ship the live median as the candidate's (AUDIT-M2 fills cand_med from the fan's STACK median instead).
    n = X.numbers_of({'fresh': {'median': (42,)}}, None, None, {})
    assert n['live_med'] == 42 and n['cand_med'] is None
    n = X.numbers_of({'fresh': {'median': (42,)}}, None, None, {'median': 77, 'base_median': 40})
    assert n['live_med'] == 42 and n['cand_med'] == 77


def test_f15_a_negative_looks_count_is_no_count_either():
    # PHONE-REVIEW 05:03Z on the landed AUDIT-FIX: _looks says "a finite number above zero" and a negative is truthy
    row = _fresh_row(looks=-3)
    assert '5-look bar 0.01' in X.prereg_entry(row, 'ENA9mT_C', 's.sh', 'l.log', 1796350000)
    assert X.numbers_of({'fresh': {'looks': -3, 'median': [1, 2]}, 'looks': 7}, None, None, {})['looks'] == 7
    assert X.numbers_of({'fresh': {'looks': -3, 'median': [1, 2]}}, None, None, {})['looks'] is None
    assert X.numbers_of({'fresh': {'looks': 4.7, 'median': [1, 2]}, 'looks': 7}, None, None, {})['looks'] == 4.7      # a real count stays


# ------------------------------------------------------------ AUDIT-FIX t_261206012738a551bf (brief auditfix-cc1e5fbd50d4c6)
# The brief's findings that are real defects, each pinned red first. Its NONE findings are refuted on the row, not here.
def test_af07_a_fan_on_keep_with_no_fresh_medians_still_writes_its_read_entry():
    """read_entry: a fan-on row's fresh pass may carry no median (AUDIT-M2 fixed numbers_of for it, one call later).
    read_entry runs FIRST on the KEEP path and did f['median'][0]: IndexError before the read commit, so the row
    never shipped. The fan read's own medians fill it, exactly as numbers_of does."""
    r = {'coin': 'DOGE9mT', 'candidate': 'auto: ap_DOGE9mT_TOP_1106', 'knobs': {'B4L_WT_N1': '598'},
         'fresh': {'better': None, 'worse': None}, 'looks': None}
    fan = {'better': 62, 'worse': 29, 'base_median': 1200.25, 'median': 1234.5, 'stack_deaths': 0}
    out = X.read_entry(r, 'DOGE9mT_C', 'pre8', 123, fan, 'send_1700000000.out', 1793978145)
    assert 'live median 1200.25 -> candidate 1234.5' in out, out
    X.read_entry(r, 'DOGE9mT_C', 'pre8', 123, None, None, 1793978145)       # fan off and no median: no raise either


def test_af15_a_non_json_report_body_is_no_report(monkeypatch):
    """real_replace_report: the hub artifact read can hand back a plain-text error body (or a truncated report
    while the bot republishes it): json.loads raised out of the pass."""
    class Hub:
        def __init__(self, who):
            pass

        def call(self, path):
            return {'body': '<html>502 Bad Gateway</html>'}
    monkeypatch.setitem(sys.modules, 'cc', types.SimpleNamespace(Hub=Hub))
    assert X.real_replace_report() == {}


def test_af16_a_scalar_queue_file_is_no_entries(tmp_path, monkeypatch):
    """replace_queue_entries: a readable queue file holding a scalar (or {"entries": 42}) made the return line
    iterate an int: TypeError out of the pass. No list, no entries."""
    q = tmp_path / 'q.json'
    monkeypatch.setenv('B4L_RESTART_QUEUE', str(q))
    q.write_text('42', encoding='utf-8')
    assert X.replace_queue_entries() == []
    q.write_text('{"entries": 42}', encoding='utf-8')
    assert X.replace_queue_entries() == []
    q.write_text('{"entries": [{"tag": "A"}, 3]}', encoding='utf-8')
    assert X.replace_queue_entries() == [{'tag': 'A'}]
    q.write_text('[{"tag": "B"}]', encoding='utf-8')
    assert X.replace_queue_entries() == [{'tag': 'B'}]


def test_af21_a_str_that_overflows_is_no_number_and_keeps_its_text():
    """_plain: float('1e999') is inf - not a number the store or JSON holds; the knob keeps its text."""
    assert X._plain('1e999') == '1e999'
    assert X._plain('inf') == 'inf' and X._plain('nan') == 'nan'
    assert X._plain('12.5') == 12.5 and X._plain('7') == 7 and X._plain('x') == 'x'
    assert X._plain(3) == 3


def test_af24_a_tp_level_with_no_side_names_both_like_tp_scale():
    """fields_from_knobs: B4L_TP_LEVEL ':1:1.5' has an empty who - the subset check passes (an empty set is a subset
    of any) and the L/S loop matches nothing, so the scale was dropped in silence; B4L_TP_SCALE and the 2-part form
    both read an empty who as LS."""
    out = X.fields_from_knobs({'B4L_TP_LEVEL': ':1:1.5'}, {'tp_long': [10.0, 20.0], 'tp_short': [5.0, 6.0]})
    assert out['tp_long'][0] == [15.0, 20.0] and out['tp_short'][0] == [7.5, 6.0], out


# ------------------------------------------------------------------------------------- AUDIT-FIX t_261204201750929fc4
# The 12 findings of the audit brief: 7 fixed here, 1 already fixed on master (test_f15 above is its guard) and 4
# refuted in the row's notes. Each test below fails on the code before its fix.

def test_auditfix_same_knob_uses_the_relative_tolerance_not_a_1_floor():
    # finding 3: 1e-9 * max(1, |want|) gave 1e-9 for want 0.5 instead of the documented 5e-10
    assert X.same_knob(0.500000001, 0.5) is False
    assert X.same_knob(0.5000000001, 0.5) is True               # inside the relative tolerance
    assert X.same_knob(0.5, 0.5) is True


def test_auditfix_same_knob_zero_and_infinity_do_not_degenerate():
    # AUDIT-FIX(t_261206012738a551bf) T33: pure relative tolerance is 0 at want=0 (a real zero sweep knob rejected
    # have=1e-12) and inf-inf=NaN made identical infinities unequal.
    assert X.same_knob(1e-12, 0.0) is True
    assert X.same_knob(0.0, 0.0) is True
    assert X.same_knob(1e-8, 0.0) is False
    assert X.same_knob(float('inf'), float('inf')) is True
    assert X.same_knob(5.0, float('inf')) is False
    assert X.same_knob(float('nan'), float('nan')) is False


def test_auditfix_says_live_requires_is():
    # finding 4: the second alternative had (?:is\s+)? so a bare '<tag> live' was accepted
    assert X.says_live('DOGE1mT_C is live', 'DOGE1mT_C') is True
    assert X.says_live('DOGE1mT_C live', 'DOGE1mT_C') is False
    assert X.says_live('live: DOGE1mT_C', 'DOGE1mT_C') is True     # the head form stays


def test_auditfix_fields_from_knobs_list_item_of_a_field_added_in_the_same_knobs():
    # finding 5: the list-item branch read only `current`, and it overwrote the needs-add flag with False
    knobs = {X.FIELDS_KEY: '{"tp_long": [1, 2]}', 'tp_long_1': 3}
    assert X.fields_from_knobs(knobs, {}) == {'tp_long': ([3, 2], True)}


def test_auditfix_real_dm_read_empty_page_returns_cursor_one(monkeypatch):
    # finding 6: an unknown cursor could come back as 0; the hub's seq starts at 1
    class FakeHub:
        def __init__(self, name):
            pass

        def call(self, path):
            return {'messages': []}

    fake_cc = types.ModuleType('cc')
    fake_cc.Hub = FakeHub
    monkeypatch.setitem(sys.modules, 'cc', fake_cc)
    assert X.real_dm_read(None) == ([], 1)


def test_auditfix_main_dry_run_sets_no_ruin_gate(monkeypatch):
    # finding 7: main set route.ruin = RG.block even for a dry run, which must not walk the ship path
    seen = {}

    class SpyRoute(X.Route):
        def __setattr__(self, k, v):
            if k == 'ruin' and v is not None:          # Route.__init__ sets ruin=None; the defect is the injected gate
                seen['ruin'] = v
            object.__setattr__(self, k, v)

    monkeypatch.setattr(X, 'Route', SpyRoute)
    assert X.main(['step', '--dry']) == 0
    assert 'ruin' not in seen


def test_auditfix_read_entry_falls_back_from_an_explicit_none_stack_deaths(monkeypatch):
    # finding 9: fan.get('stack_deaths', fan.get('deaths')) ignores the default when the key exists with None
    from datetime import datetime, timezone
    monkeypatch.setattr(X, 'utc', lambda now: datetime(2026, 1, 2, 3, 4, tzinfo=timezone.utc))
    monkeypatch.setattr(X, 'knob_words', lambda knobs: 'K')
    monkeypatch.setattr(X, 'FRESH_PREREG', 'FRESH')
    row = {'coin': 'BTC', 'knobs': {},
           'fresh': {'at': '2026-01-01T12:34:56Z', 'prereg': 'pre', 'median': [1.0, 2.0], 'better': 3, 'worse': 4, 'boot_p': 0.1}}
    fan = {'better': 5, 'starts': 10, 'worse': 2, 'sign_p': 0.3, 'stack_deaths': None, 'deaths': 7, 'base_deaths': 1,
           'base_median': 1.5, 'median': 2.5, 'low_worse': 3}
    assert 'live-fan above: 5 / 2, 7 deaths' in X.read_entry(row, 'TAG', 'pre8', 100, fan, 'send.txt', 0)


def test_auditfix_mark_failed_marks_only_the_requested_fan(tmp_path):
    # finding 11: several runs of one candidate were all marked failed
    path = tmp_path / 'scoreboard.json'
    path.write_text(json.dumps([{'coin': 'BTC', 'candidate': 'cand-1', 'fan': 1},
                                {'coin': 'BTC', 'candidate': 'cand-1', 'fan': 2}]))
    assert X.mark_failed(str(path), {'coin': 'BTC', 'candidate': 'cand-1'}, 'boom', fan=1) is None
    rows = json.loads(path.read_text())
    assert rows[0].get('failed', {}).get('why') == 'boom'
    assert 'failed' not in rows[1]


def test_auditfix_mark_failed_still_marks_the_one_row_of_a_candidate(tmp_path):
    # finding 11: the fan is the tie-breaker of several rows, never a reason to miss the only row
    path = tmp_path / 'scoreboard.json'
    path.write_text(json.dumps([{'coin': 'BTC', 'candidate': 'cand-1'}]))
    assert X.mark_failed(str(path), {'coin': 'BTC', 'candidate': 'cand-1'}, 'boom', fan={'deaths': 2}) is None
    assert json.loads(path.read_text())[0]['failed']['why'] == 'boom'


def test_auditfix_real_step_save_survives_a_lock_removed_as_stale(tmp_path, monkeypatch):
    # AUDIT-FIX +1 real_step (T53): save() utime'd the lock unchecked - a concurrent pass that removed it as
    # stale mid-pass made the save raise FileNotFoundError and crash the pass. The save stands; no crash.
    lock = str(tmp_path / 'autoship.lock')
    saved = []
    monkeypatch.setattr(X.A, 'load_rows', lambda: [])
    monkeypatch.setattr(X.A, 'load_state', lambda: {'__state__': 1})
    monkeypatch.setattr(X.A, 'save_state', lambda st: saved.append(st))
    monkeypatch.setattr(X, 'Git', lambda: object())
    monkeypatch.setattr(X, 'Store', lambda: object())
    monkeypatch.setattr(X, 'Route', lambda git=None, box=None: types.SimpleNamespace())
    monkeypatch.setattr(X, 'Box', lambda git=None: types.SimpleNamespace(migrate_tie_drops=lambda r, s: []))

    def fake_pass(dry, rows, state, box, store, route, save=None):
        os.remove(lock)                     # a concurrent pass took the lock as stale while we worked
        save(state)
        return state, ['pass line']

    monkeypatch.setattr(X, 'run_pass', fake_pass)
    assert X.real_step(lock) == 0
    assert saved == [{'__state__': 1}]


# ------------------------------------------------------------------------------------- SHIP-LABEL (HOLDOUT-DRY-8D, 12-10)
# A GPU row's coin is the bare coin ('NEAR' for every NEAR tag) while shipped.json is keyed by the tag's label ('NEAR' is
# NEAR3mW_C's record, 'NEAR9mT' its own): gpu-NEAR9mT_C-6f2515a6 was DROPPED as 'part of the stack' on NEAR3mW_C's knobs,
# and its ship would have overwritten NEAR3mW_C's record (engine_helper2's read on SHIP-NEXT t_26121005450914e158).
GPU9 = 'auto: gpu-NEAR9mT_C-6f2515a6'


def test_ship_label_is_the_rows_tag_label_not_its_bare_coin():
    assert X.ship_label(row('NEAR', candidate=GPU9)) == 'NEAR9mT'
    assert X.ship_label(row('NEAR', candidate='auto: gpu-NEAR26mT_C-8e80538a')) == 'NEAR26mT'
    assert X.ship_label(row('NEAR', candidate='hand: near')) == 'NEAR'                 # the bare coin is NEAR3mW_C's label
    assert X.ship_label(row('DOGE9mT')) == 'DOGE9mT'
    assert X.ship_label(row('NEAR3mSWP', candidate='auto: gpu-NEAR3mSWP-ccbe63e8')) == 'NEAR3mSWP'
    assert X.ship_label(row('ADA6mSWPW', candidate='sweep_fresh_1111: tp_pct_x1.25')) == 'ADA6mSWPW'
    assert X.ship_label(row('XRP', candidate='auto: loop2-XRP3mW_C-6a49d4fe')) == 'XRP'
    assert X.ship_label({'candidate': 'x'}) == ''                                      # no coin, no tag: no key


def test_a_9mT_row_is_not_dropped_on_near3mw_cs_shipped_entry(tmp_path):
    cur = {'wt_n1': 748, 'wt_n2': 30}
    st = store_with(cur, tmp_path, {'NEAR': {'knobs': {'B4L_WT_N1': '598'}, 'mark': 'q'}})   # NEAR3mW_C's record
    knobs = {'B4L_WT_N1': '598', 'B4L_WT_N2': '40'}
    assert st.knobs_to_apply(row('NEAR', knobs=knobs, candidate=GPU9), dict(cur)) == knobs
    with pytest.raises(A.Drop, match='part of the stack of NEAR '):                    # NEAR3mW_C's own row still reads it
        st.knobs_to_apply(row('NEAR', knobs=knobs, candidate='hand: near'), dict(cur))
    st9 = store_with(cur, tmp_path, {'NEAR9mT': {'knobs': {'B4L_WT_N1': '598'}, 'mark': 'q'}})
    with pytest.raises(A.Drop, match='part of the stack of NEAR9mT '):                 # and the 9mT row reads its own
        st9.knobs_to_apply(row('NEAR', knobs=knobs, candidate=GPU9), dict(cur))


def test_a_9mT_ship_mark_and_queue_mark_leave_near3mw_cs_record_alone(repo, tmp_path, monkeypatch):
    monkeypatch.setenv('B4L_SHIP_DIR', str(tmp_path / 'ship'))
    monkeypatch.setenv('B4L_FORWARD_OUT', str(tmp_path / 'out'))
    fr, git, box, now = boxes(repo, tmp_path, ship_text='V27 ok\nstore commit 1b4cae4f, read back equal\nnext: mark')
    r = row('NEAR', candidate=GPU9)
    json.dump([r], open(str(tmp_path / 'sb.json'), 'w'))
    near = {'knobs': {'B4L_WT_N1': '700'}, 'mark': 'q'}
    json.dump({'NEAR': near}, open(str(tmp_path / 'sh.json'), 'w'))
    route = X.Route(fr, git, box, ship_route='ship_route.py', scoreboard=str(tmp_path / 'sb.json'), shipped=str(tmp_path / 'sh.json'),
                    state_path=str(tmp_path / 'box.json'), now=lambda: 1793990000)
    plan = store_with({'wt_n1': 748}, tmp_path).fields_for(r)
    assert plan['tag'] == 'NEAR9mT_C' and route.ship(r, plan, numbers_for(r), dry=False)[0]
    fr.mark_rc, fr.mark_text = 0, 'mark: set live 1b4cae4f'
    route.mark(r, dry=False)
    sh_ = json.load(open(str(tmp_path / 'sh.json')))
    assert sh_['NEAR'] == near and sh_['NEAR9mT'] == {'knobs': {'B4L_WT_N1': '598'}, 'mark': '1b4cae4f'}
    # the daily-restart queue close writes the same key
    json.dump([r], open(str(tmp_path / 'sb.json'), 'w'))
    json.dump({'NEAR': near}, open(str(tmp_path / 'sh.json'), 'w'))
    got = route._queue_live({'tag': 'NEAR9mT_C', 'at': '2026-12-10T10:00:00Z', 'knobs': {'wt_n1': 598}}, r, False, 'taken', 'held')
    sh_ = json.load(open(str(tmp_path / 'sh.json')))
    assert got[0] == 'shipped' and sh_['NEAR'] == near and sh_['NEAR9mT']['mark'] == 'queue:2026-12-10T10:00:00Z'
