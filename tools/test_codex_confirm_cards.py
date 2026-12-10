"""CODEX-CONFIRM-CARDS (engine_helper 12-02, row t_2612022225159dc984): one phone card per finding of an unanswered CODEX-VERIFY
FAIL, and one note per credited verdict. Red on the parent: tools/codex_confirm_cards.py does not exist."""
import os
import re
import sys
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codex_answer_rows as CA  # noqa: E402
import codex_confirm_cards as C  # noqa: E402
import loop_v2  # noqa: E402
import review_diff_cards as R  # noqa: E402

NOW = 1795200000.0
SHA = '88db89e503af'
FAIL_AT = R.now_iso(NOW - 3600)
LINES = ['    value_%03d = compute_the_batch_limit_for_the_request(%03d)  # keeps the whole batch' % (i, i) for i in range(1, 121)]
FILE_TEXT = '\n'.join(LINES) + '\n'
QUOTE = LINES[67].strip()
QUOTE_J = ' '.join(QUOTE.split())          # the quote judge keeps a quote with its white space squeezed


def fail_note(findings, at=FAIL_AT):
    return {'at': at, 'by': 'engine', 'note': 'CODEX-VERIFY gpt-6.2-sol FAIL in 58 s · sha ' + SHA + '\n' + '\n'.join(findings)}


FINDINGS = ['tools/x.py:68 - the batch limit is read before it is checked', 'tools/x.py:90 - the empty batch returns everything',
            'tools/y.py:10 - a second file with no guard']


class World:
    def __init__(self, notes=None, tasks=None):
        self.hub = R.FakeHub([])
        self.st = C.load_state('/nonexistent/none.json')
        self.notes = notes if notes is not None else [fail_note(FINDINGS)]
        self.tasks = tasks or []
        self.records = [{'row': 't_land1', 'sha': SHA, 'at': FAIL_AT, 'verdict': 'FAIL'}]
        self.shown = []
        self.mine = {'tools/x.py', 'tools/y.py'}

    def get(self, rid):
        return {'id': rid, 'title': 'FIX x', 'notes': self.notes}

    def show(self, sha, path):
        self.shown.append((sha, path))
        return FILE_TEXT

    def own(self, sha, landed):
        return self.mine

    def post(self, now=NOW, **kw):
        return C.post_pass(self.st, self.hub, self.tasks, self.records, now, get=self.get, show=self.show, own=self.own,
                           log=lambda *a: None, **kw)

    def harvest(self):
        return C.harvest(self.st, self.hub, self.tasks, log=lambda *a: None, now=NOW)


def test_a_fail_with_three_findings_makes_three_cards(tmp_path, monkeypatch):
    w = World()
    assert w.post() == 3 and w.hub.posted == 3 and len(w.st['cards']) == 3
    assert w.shown[0] == (SHA, 'tools/x.py')
    titles = [t['title'] for t in w.hub.tasks.values()]
    assert all(loop_v2.is_phone_card(t) for t in titles), titles
    assert all(re.search(r'RS7\d{5} Branch CODEX-CONFIRM: t_land1 ', t) for t in titles), titles
    body = next(iter(w.hub.arts.values()))
    assert QUOTE in body and 'THE FINDING: tools/x.py:68' in body and '---- SOURCE TEXT S1 (tools/x.py from line 43) ----' in body
    assert 'line 26 of the source below' in body


def test_a_second_pass_posts_nothing_twice():
    w = World()
    assert w.post() == 3
    assert w.post() == 0 and w.hub.posted == 3


def test_an_answered_fail_makes_no_card():
    w = World(notes=[fail_note(FINDINGS), {'at': R.now_iso(NOW - 600), 'by': 'polaris', 'note': 'READY polaris/x ' + 'b' * 40}])
    assert w.post() == 0 and w.hub.posted == 0


def test_a_fail_whose_newest_verdict_is_a_pass_makes_no_card():
    w = World(notes=[fail_note(FINDINGS), {'at': R.now_iso(NOW - 600), 'by': 'engine',
                                           'note': 'CODEX-VERIFY gpt-6.2-sol PASS in 40 s · sha ' + SHA}])
    assert w.post() == 0 and w.hub.posted == 0


def test_a_fail_older_than_72_hours_makes_no_card():
    w = World()
    w.records[0]['at'] = R.now_iso(NOW - C.WINDOW_S - 60)
    assert w.post() == 0 and w.hub.posted == 0


def test_the_codex_answer_marker_is_no_answer_but_a_closed_answer_row_is():
    marker = {'at': R.now_iso(NOW - 600), 'by': 'engine', 'note': 'CODEX-ANSWER filed t_ans1 for the CODEX-VERIFY FAIL of x. DECIDED: the findings are that row\'s work'}
    w = World(notes=[fail_note(FINDINGS), marker], tasks=[{'id': 't_ans1', 'title': 'CODEX-ANSWER t_land1: x', 'status': 'claimed',
                                                           'created_at': R.now_iso(NOW - 600)}])
    assert w.post() == 3
    w2 = World(notes=[fail_note(FINDINGS), marker], tasks=[{'id': 't_ans1', 'title': 'CODEX-ANSWER t_land1: x', 'status': 'done',
                                                            'created_at': R.now_iso(NOW - 600)}])
    assert w2.post() == 0


def test_a_finding_without_a_file_line_or_on_a_web_file_gets_no_card():
    w = World(notes=[fail_note(['the whole change is risky', 'web/live.html:3 - bad markup', 'tools/x.py:68 - ok'])])
    assert w.post() == 1


def test_a_source_git_cannot_give_is_asked_again_then_left(monkeypatch):
    w = World()
    w.show = lambda sha, path: None
    for _ in range(C.TRIES_MAX):
        assert w.post() == 0
    assert w.hub.posted == 0 and all(str(v).startswith('git could not give') for k, v in w.st['seen'].items() if not k.startswith('F '))


def _answered_world(tmp_path, monkeypatch, text, tasks=None):
    monkeypatch.setattr(C, 'LOG', str(tmp_path / 'judged.jsonl'))
    w = World(tasks=tasks)
    assert w.post() == 3
    first = sorted(w.hub.tasks)[0]
    w.hub.answer(first, text)
    return w, first


def test_a_credited_answer_is_exactly_one_note_on_the_landed_row(tmp_path, monkeypatch):
    w, tid = _answered_world(tmp_path, monkeypatch, 'ANSWER: HOLDS, the limit is read on line 68 before any check\nQUOTE: S1 | ' + QUOTE + '\n')
    out = w.harvest()
    assert out == {'judged': 1, 'credited': 1, 'noted': 1}, out
    assert w.hub.notes == [('t_land1', 'PHONE-CONFIRM HOLDS tools/x.py:68 QUOTE: ' + QUOTE_J)], w.hub.notes
    assert w.harvest() == {'judged': 0, 'credited': 0, 'noted': 0} and len(w.hub.notes) == 1      # a second pass notes nothing twice


def test_the_note_goes_on_the_codex_answer_row_when_one_exists(tmp_path, monkeypatch):
    ans = {'id': 't_ans1', 'title': 'CODEX-ANSWER t_land1: x', 'status': 'claimed', 'created_at': R.now_iso(NOW - 600)}
    w, tid = _answered_world(tmp_path, monkeypatch, 'ANSWER: FALSE, the line only reads the value\nQUOTE: S1 | ' + QUOTE + '\n', tasks=[ans])
    assert w.harvest()['noted'] == 1
    assert w.hub.notes[0][0] == 't_ans1' and w.hub.notes[0][1].startswith('PHONE-CONFIRM FALSE tools/x.py:68 QUOTE: '), w.hub.notes


def test_an_uncredited_none_or_wordless_answer_writes_nothing(tmp_path, monkeypatch):
    for text in ('ANSWER: HOLDS, it is wrong\nQUOTE: S1 | this line is not in the source at all, an invented sentence of words\n',
                 'ANSWER: NONE\n',
                 'ANSWER: the limit is read first\nQUOTE: S1 | ' + QUOTE + '\n'):
        w, tid = _answered_world(tmp_path, monkeypatch, text)
        w.harvest()
        assert w.hub.notes == [], (text, w.hub.notes)
        assert tid in w.st['judged']


def test_a_finding_in_a_file_the_row_did_not_change_posts_nothing():
    w = World()
    w.mine = {'tools/x.py'}                       # tools/y.py (finding 3) is nobody's change in this row
    assert w.post() == 2 and w.hub.posted == 2
    assert all('tools/y.py' not in b for b in w.hub.arts.values())
    w.mine = set()
    assert w.post() == 0 and w.hub.posted == 2    # the FAIL was carded once; a changed range does not re-open it


def test_a_merge_only_ready_posts_nothing():
    w = World()
    w.mine = set()                                # the range holds only merge commits
    assert w.post() == 0 and w.hub.posted == 0 and w.shown == []
    assert w.post() == 0 and w.hub.posted == 0    # and it is not asked again
    assert any('merge-only' in str(v) for v in w.st['seen'].values()), w.st['seen']


def test_an_own_range_git_cannot_give_is_asked_again_then_left():
    w = World()
    w.own = lambda sha, landed: None
    for _ in range(C.TRIES_MAX):
        assert w.post() == 0
    assert w.hub.posted == 0 and any(str(v).startswith("git could not give the row's own range") for v in w.st['seen'].values())


def _git(cwd, *a):
    import subprocess
    return subprocess.run(['git', '-C', str(cwd)] + list(a), capture_output=True, text=True, check=True).stdout.strip()


def test_own_files_reads_the_non_merge_commits_of_the_range(tmp_path):
    repo = tmp_path / 'r.git'
    _git(tmp_path, 'init', '-q', '-b', 'master', str(repo))
    for k, v in (('user.email', 'a@b.c'), ('user.name', 'x')):
        _git(repo, 'config', k, v)
    (repo / 'base.py').write_text('1\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'base')
    _git(repo, 'checkout', '-qb', 'work')
    (repo / 'mine.py').write_text('2\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'own commit')
    _git(repo, 'checkout', '-q', 'master')
    (repo / 'other.py').write_text('3\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'someone else on master')
    _git(repo, 'checkout', '-q', 'work')
    _git(repo, 'merge', '-q', '--no-edit', 'master')              # the lander's merge of master into the branch
    sha = _git(repo, 'rev-parse', 'HEAD')
    assert C.own_files(sha, None, origin=str(repo / '.git')) == {'mine.py'}     # other.py came from master, not from the row
    _git(repo, 'checkout', '-qb', 'only-merge', 'master')
    _git(repo, 'checkout', '-q', 'master')
    (repo / 'more.py').write_text('4\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'master moves again')
    _git(repo, 'checkout', '-q', 'only-merge')
    _git(repo, 'merge', '-q', '--no-edit', 'master')
    assert C.own_files(_git(repo, 'rev-parse', 'HEAD'), None, origin=str(repo / '.git')) == set()   # merge-only READY


def test_a_foreign_commit_merged_into_the_branch_is_not_the_rows_own(tmp_path):
    """measured 12-02 23:02Z: altair's READY 57428aeb was a merge of master into a699ec6a, itself a merge of another row's commit"""
    repo = tmp_path / 'r2.git'
    _git(tmp_path, 'init', '-q', '-b', 'master', str(repo))
    for k, v in (('user.email', 'a@b.c'), ('user.name', 'x')):
        _git(repo, 'config', k, v)
    (repo / 'base.py').write_text('1\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'base')
    _git(repo, 'checkout', '-qb', 'foreign')
    (repo / 'foreign.py').write_text('f\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'someone else, not landed yet')
    _git(repo, 'checkout', '-qb', 'altair', 'master')
    _git(repo, 'merge', '-q', '--no-ff', '--no-edit', 'foreign')             # the lander's merge of the foreign commit into the branch
    _git(repo, 'checkout', '-q', 'master')
    (repo / 'm.py').write_text('m\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'master moves')
    _git(repo, 'checkout', '-q', 'altair')
    _git(repo, 'merge', '-q', '--no-edit', 'master')              # the READY: a pure merge, no commit of its own
    sha = _git(repo, 'rev-parse', 'HEAD')
    git_dir = str(repo / '.git')
    assert C.own_files(sha, None, origin=git_dir) == set()
    assert C.own_files(sha, ('altair', sha, sha), origin=git_dir) == set()      # fast-forward landed: the same answer


# -- AUDIT-FIX 12-03 (row t_261203203410e2dc75): the seat's findings, each one test ----------------
def test_findings_of_rejects_a_parent_segment():
    assert C.findings_of(['a/../b.py:10']) == []
    assert C.findings_of(['tools/x.py:10']) == [(0, 'tools/x.py:10', 'tools/x.py', 10)]


def test_the_whole_card_is_scrubbed_so_a_phone_still_takes_it():
    """REFUTED 3: the repo-word scan covers the whole card on purpose (review_diff_cards.py:246-249) - the phone app reads
    the whole brief, so a commit-like word plus a repo word in the FINDING also makes it leave the card for a laptop"""
    body = C.card_body('the selftest at deadbeef1234 is wrong', 'file.py', 5, 'sha', 2, 'src line\n')
    assert 'deadbeef1234' not in body and 'selftest' in body, body
    assert not R.app_skips(body)


def test_git_show_preserves_empty_content():
    from unittest.mock import patch
    import subprocess
    with patch('codex_confirm_cards.subprocess.run') as run:
        run.return_value = subprocess.CompletedProcess(args=[], returncode=0, stdout='', stderr='')
        assert C.git_show('abc123', 'empty.txt') == ''
    with patch('codex_confirm_cards.subprocess.run') as run:
        run.return_value = subprocess.CompletedProcess(args=[], returncode=128, stdout='', stderr='missing')
        assert C.git_show('abc123', 'gone.txt') is None


def test_a_card_whose_task_id_is_zero_is_posted_once_and_counts():
    w = World()
    real = w.hub.call

    def call(path, payload=None, tries=None, timeout=None):
        if path == '/api/v2/tasks':
            w.hub.posted += 1
            return {'task': {'id': 0}}                      # a falsy but valid id
        return real(path, payload, tries, timeout)

    w.hub.call = call
    assert w.post(cap=2) == 2 and w.hub.posted == 2
    assert w.post() == 1 and w.hub.posted == 3              # the two id-0 cards are remembered, not re-posted
    assert 0 in w.st['cards'] and w.st['cards'][0]['row'] == 't_land1'


def test_at_epoch_reads_an_offset_and_a_bare_stamp_as_utc():
    assert C.at_epoch('2026-12-03T10:00:00-05:00') == C.at_epoch('2026-12-03T15:00:00Z')
    assert C.at_epoch('2026-12-03T10:00:00') == C.at_epoch('2026-12-03T10:00:00Z')
    assert C.at_epoch('') is None


def test_fail_records_keeps_a_row_whose_id_is_zero():
    recs = [{'row': 0, 'sha': SHA, 'at': FAIL_AT, 'verdict': 'FAIL'}]
    assert list(C.fail_records(recs, NOW)) == ['0']


def test_fail_records_reads_stamps_by_real_time_across_offsets():
    recs = [{'row': 't_a', 'at': '2026-12-03T10:00:00-05:00', 'verdict': 'PASS'},       # 15:00Z, the newest
            {'row': 't_a', 'at': '2026-12-03T14:00:00Z', 'verdict': 'FAIL'}]            # 14:00Z
    assert C.fail_records(recs, R.epoch('2026-12-03T16:00:00Z')) == {}                  # the newest is no FAIL


def test_answer_row_of_equal_timestamp_keeps_the_first():
    rid = '7'
    tasks = [{'title': CA.PREFIX + rid + ' first', 'created_at': '2020-01-01T00:00:00Z'},
             {'title': CA.PREFIX + rid + ' second', 'created_at': '2020-01-01T00:00:00Z'}]
    assert C.answer_row_of(rid, tasks) is tasks[0]


def test_post_pass_cards_the_newest_fail_by_real_time(monkeypatch):
    order = []
    monkeypatch.setattr(C, 'post_card', lambda st, h, rid, key, fail, finding, file, line, src, a, now,
                        dry=False, log=print: order.append(rid) or 'card')
    notes = {'t_old': [fail_note(['tools/x.py:1 - a finding line'], at='2026-12-03T14:00:00Z')],
             't_new': [fail_note(['tools/x.py:1 - a finding line'], at='2026-12-03T10:00:00-05:00')]}
    recs = [{'row': 't_old', 'sha': SHA, 'at': '2026-12-03T14:00:00Z', 'verdict': 'FAIL'},
            {'row': 't_new', 'sha': SHA, 'at': '2026-12-03T10:00:00-05:00', 'verdict': 'FAIL'}]
    st = C.load_state('/nonexistent/none.json')
    C.post_pass(st, R.FakeHub([]), [], recs, R.epoch('2026-12-03T16:00:00Z'), cap=1,
                get=lambda rid: {'id': rid, 'title': 'x', 'notes': notes[rid]},
                show=lambda sha, path: 'a\n', own=lambda sha, landed: {'tools/x.py'}, log=lambda *a: None)
    assert order == ['t_new'], order                # 10:00-05:00 is 15:00Z, newer than 14:00Z


def test_target_row_uses_an_existing_answer_row_even_if_older_than_the_fail_note(monkeypatch):
    monkeypatch.setattr(C, 'answer_row_of',
                        lambda row, tasks: {'id': 'answer-1', 'created_at': '2026-01-01T00:00:00Z'})
    assert C.target_row({'row': 'fail-1', 'fail_at': '2026-12-03T00:00:00Z'}, ['anything']) == 'answer-1'
    monkeypatch.setattr(C, 'answer_row_of', lambda row, tasks: {})
    assert C.target_row({'row': 'fail-1', 'fail_at': '2026-12-03T00:00:00Z'}, []) == 'fail-1'
    monkeypatch.setattr(C, 'answer_row_of', lambda row, tasks: {'id': '', 'created_at': '2026-12-03T00:00:00Z'})
    assert C.target_row({'row': 'fail-1', 'fail_at': '2026-12-03T00:00:00Z'}, []) == 'fail-1'


# -- AUDIT-FIX 12-05 (row t_2612050138272edc6b): the seat's findings, one test each ------------------
def test_git_show_honors_a_callers_empty_origin():
    """1: an origin the caller passed is the repo read, never silently the lander's (`origin or R.ORIGIN`)"""
    from unittest.mock import patch
    import subprocess
    seen = []

    def run(argv, **kw):
        seen.append(argv)
        return subprocess.CompletedProcess(args=argv, returncode=128, stdout='', stderr='not a repository')

    with patch('codex_confirm_cards.subprocess.run', side_effect=run):
        assert C.git_show('abc1234', 'x.py', origin='') is None
    assert seen[0][2] == '', seen[0]


def test_answer_row_of_orders_stamps_by_real_time():
    """2: 10:00-05:00 is 15:00Z, newer than 14:00Z, whatever the two strings say"""
    rid = '7'
    older = {'id': 'a', 'title': CA.PREFIX + rid + ' 14:00Z', 'created_at': '2026-12-03T14:00:00Z'}
    newer = {'id': 'b', 'title': CA.PREFIX + rid + ' 15:00Z', 'created_at': '2026-12-03T10:00:00-05:00'}
    assert C.answer_row_of(rid, [newer, older])['id'] == 'b'
    assert C.answer_row_of(rid, [older, newer])['id'] == 'b'


def test_target_row_keeps_a_zero_id_as_a_real_id():
    """REFUTED 3: a task id of 0 is a valid id by this file's own landed rule (post_card's card-id-0 test above), so
    target_row returning "0" is that rule applied, not a present id swapped for the fallback"""
    assert C.target_row({'row': 'fail-1'}, [{'id': 0, 'title': CA.PREFIX + 'fail-1 x'}]) == '0'


def test_a_failing_log_does_not_discard_a_finished_pass(monkeypatch):
    """4: the summary log is not part of the pass - a log that raises must not turn a real harvest into (0, {})"""
    fake = types.ModuleType('lead_queue')
    fake.codex_records = lambda: []
    monkeypatch.setitem(sys.modules, 'lead_queue', fake)
    monkeypatch.setattr(C.CA, 'board_copy', lambda: ([], None))
    monkeypatch.setattr(C.R, 'save_state', lambda st, p: None)
    monkeypatch.setattr(C, 'post_pass', lambda st, h, t, rec, now, dry=False, log=print: 0)
    good = {'judged': 0, 'credited': 0, 'noted': 0}
    monkeypatch.setattr(C, 'harvest', lambda st, h, t, log=print, dry=False: dict(good))

    def boom(*a, **k):
        raise RuntimeError('log down')

    made, out = C.apply_pass({}, dry=True, log=boom)
    assert made == 0
    assert out == good


def test_post_card_accepts_an_integer_row_id():
    """5: a real integer row id (rid=42) is not a TypeError: the slug says ccc-42-<hash>"""
    st = C.load_state('/nonexistent/none.json')
    hub = R.FakeHub([])
    tid = C.post_card(st, hub, 42, 'k|abcdef123456|0', {'at': FAIL_AT, 'sha': SHA}, 'tools/x.py:5 - a finding',
                      'tools/x.py', 5, 'a line\n', 1, NOW, log=lambda *a: None)
    assert tid == 't_card1' and any('ccc-42-' in rel for rel in hub.arts), hub.arts


def test_fail_records_excludes_a_fail_at_exactly_the_window():
    """6: "younger than the window" is strict - an age of exactly window_s is outside"""
    at = '2026-12-03T10:00:00Z'
    t0 = C.at_epoch(at)
    records = [{'row': 'r1', 'verdict': 'FAIL', 'at': at}]
    assert C.fail_records(records, t0 + 10, window_s=10) == {}
    assert list(C.fail_records(records, t0 + 9, window_s=10)) == ['r1']


def test_own_files_ignores_the_commits_master_gained_later(tmp_path):
    """REFUTED 7: the 'master' base is git's own set difference (A..B = B ^A), so a LATER master state can never
    enter the range - measured on a repo whose master moved after the branch was cut"""
    repo = tmp_path / 'r7.git'
    _git(tmp_path, 'init', '-q', '-b', 'master', str(repo))
    for k, v in (('user.email', 'a@b.c'), ('user.name', 'x')):
        _git(repo, 'config', k, v)
    (repo / 'base.py').write_text('1\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'base')
    cut = _git(repo, 'rev-parse', 'HEAD')
    _git(repo, 'checkout', '-qb', 'work')
    (repo / 'mine.py').write_text('2\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'own commit')
    sha = _git(repo, 'rev-parse', 'HEAD')
    _git(repo, 'checkout', '-q', 'master')
    (repo / 'later.py').write_text('3\n')                   # master gains a commit after the row's branch was cut
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'someone else, later')
    git_dir = str(repo / '.git')
    from_cut = {ln.strip() for ln in _git(repo, 'log', '--first-parent', '--no-merges', '--name-only', '--format=',
                                          '%s..%s' % (cut, sha)).splitlines() if ln.strip()}
    assert from_cut == {'mine.py'}
    assert C.own_files(sha, None, origin=git_dir) == {'mine.py'}       # later.py never enters, whatever master holds


def test_fail_records_excludes_a_fail_stamped_after_now():
    """9: a negative age is not "younger than the window" (the record is asked again on a later pass)"""
    at = '2026-12-03T10:00:00Z'
    t0 = C.at_epoch(at)
    records = [{'row': 'R1', 'verdict': 'FAIL', 'at': at}]
    assert C.fail_records(records, t0 - 100, window_s=100) == {}
    assert list(C.fail_records(records, t0 + 1, window_s=100)) == ['R1']


def test_own_files_treats_a_short_landed_tuple_as_absent():
    """13: landed can be a non-empty sequence with fewer than 3 items: missing info, not an IndexError"""
    sha = 'deadbeef' * 5
    assert C.own_files(sha, ('x',)) == C.own_files(sha, None)


def test_harvest_returning_nothing_does_not_zero_the_cards_posted(monkeypatch):
    """14: a real pass posts cards (made>0) and harvest returns {} (its own fallback) - the summary must not KeyError
    the whole pass into (0, {})"""
    fake = types.ModuleType('lead_queue')
    fake.codex_records = lambda: []
    monkeypatch.setitem(sys.modules, 'lead_queue', fake)
    monkeypatch.setattr(C.CA, 'board_copy', lambda: ([], None))
    monkeypatch.setattr(C.R, 'save_state', lambda st, p: None)
    monkeypatch.setattr(C, 'post_pass', lambda st, h, t, rec, now, dry=False, log=print: 2)
    monkeypatch.setattr(C, 'harvest', lambda st, h, t, log=print, dry=False: {})
    logs = []
    made, out = C.apply_pass({}, log=logs.append)
    assert made == 2 and out == {}
    assert any('posted 2 card(s)' in x for x in logs), logs


def test_unanswered_reads_the_answer_rows_stamp_by_real_time():
    """EXTRA (same shape, widened once from the AST): a closed CODEX-ANSWER row created 15:00Z answers a 14:00Z FAIL"""
    notes = [fail_note(['tools/x.py:68 - f'], at='2026-12-03T14:00:00Z')]
    n, v = CA.newest_verdict(notes)
    assert v and v[1] == 'FAIL'
    tasks = [{'id': 't_ans1', 'title': CA.PREFIX + 't_land1: x', 'status': 'done',
              'created_at': '2026-12-03T10:00:00-05:00'}]
    assert C.unanswered(notes, n, SHA, 't_land1', tasks)
    tasks[0]['created_at'] = '2026-12-03T09:00:00-05:00'          # 14:00Z: not after the FAIL
    assert C.unanswered(notes, n, SHA, 't_land1', tasks) == ''


# ---- AUDIT-FIX row t_2612100315118f9fb5 (21 findings; #2 and #3 refuted on the row) ----
def test_auditfix_answer_row_of_needs_a_boundary_after_the_rid():
    tasks = [{'id': 'x10', 'title': CA.PREFIX + '10 answer', 'created_at': '2026-01-01T00:00:00Z'}]
    assert C.answer_row_of('1', tasks) == {}
    assert C.answer_row_of('10', tasks)['id'] == 'x10'


def test_auditfix_unanswered_unreadable_fail_stamp_never_counts_the_row():
    n = {'at': ''}
    tasks = [{'id': 'a1', 'title': CA.PREFIX + 't_r: x', 'status': 'done',
              'created_at': '2026-01-01T00:00:00Z'}]
    assert C.unanswered([], n, SHA, 't_r', tasks) == ''


def test_auditfix_excerpt_past_the_end_never_numbers_beyond_eof():
    a, src = C.excerpt('l1\nl2\nl3', 999)
    assert a <= 3 and src == ''


def test_auditfix_own_files_empty_sha_is_none_not_head(tmp_path):
    repo = tmp_path / 'r15.git'
    _git(tmp_path, 'init', '-q', '-b', 'master', str(repo))
    for k, v in (('user.email', 'a@b.c'), ('user.name', 'x')):
        _git(repo, 'config', k, v)
    (repo / 'a.py').write_text('1\n')
    _git(repo, 'add', '.')
    _git(repo, 'commit', '-qm', 'base')
    assert C.own_files('', None, origin=str(repo / '.git')) is None


def test_auditfix_post_card_unposted_never_burns_its_number(monkeypatch):
    st = C.load_state('/nonexistent/none.json')
    hub = R.FakeHub([])
    fail = {'at': FAIL_AT, 'sha': SHA}
    assert C.post_card(st, hub, 't_r', 'k|1|0', fail, 'f', 'tools/x.py', 5, 'src\n', 1, NOW, dry=True,
                       log=lambda *a: None) == ''
    assert st['n'] == 0
    monkeypatch.setattr(C.R, 'app_skips', lambda body: True)
    assert C.post_card(st, hub, 't_r', 'k|1|0', fail, 'f', 'tools/x.py', 5, 'src\n', 1, NOW,
                       log=lambda *a: None) == ''
    assert st['n'] == 0
    monkeypatch.setattr(C.R, 'app_skips', lambda body: False)
    monkeypatch.setattr(hub, 'call', lambda path, payload=None, **kw: {} if path == '/api/artifacts' else None)
    assert C.post_card(st, hub, 't_r', 'k|1|0', fail, 'f', 'tools/x.py', 5, 'src\n', 1, NOW,
                       log=lambda *a: None) == ''
    assert st['n'] == 0


def test_auditfix_post_pass_empty_task_read_is_asked_again_not_seen():
    w = World()
    real_get = w.get
    w.get = lambda rid: {}
    assert w.post() == 0 and w.st['seen'] == {}
    w.get = real_get
    assert w.post() == 3


def test_auditfix_post_pass_failed_post_is_not_complete(monkeypatch):
    w = World()
    monkeypatch.setattr(C, 'post_card', lambda *a, **k: '')
    assert w.post() == 0
    assert not any(str(v).startswith('carded') for v in w.st['seen'].values()), w.st['seen']


def _gone_brief_hub(w):
    orig = w.hub.call

    def call(path, payload=None, **kw):
        if str(path).startswith('/api/artifacts/read?rel='):
            raise RuntimeError('HTTP 404 artifact gone')
        return orig(path, payload, **kw)
    return call


def test_auditfix_harvest_gone_brief_after_answer_is_not_judged(tmp_path, monkeypatch):
    w, tid = _answered_world(tmp_path, monkeypatch,
                             'ANSWER: HOLDS, the limit is read on line 68 before any check\nQUOTE: S1 | ' + QUOTE + '\n')
    w.hub.call = _gone_brief_hub(w)
    out = w.harvest()
    assert tid not in w.st['judged'] and out['judged'] == 0, (out, w.st['judged'])


def test_auditfix_harvest_open_card_without_answer_is_not_judged(tmp_path, monkeypatch):
    monkeypatch.setattr(C, 'LOG', str(tmp_path / 'judged.jsonl'))
    w = World()
    assert w.post() == 3
    first = sorted(w.hub.tasks)[0]
    w.hub.tasks[first]['evidence'] = [{'type': 'artifact', 'ref': 'x/current/a.md'}]   # answered later, not yet
    out = w.harvest()
    assert out['judged'] == 0 and first not in w.st['judged'], (out, w.st['judged'])


def test_auditfix_apply_pass_without_a_board_posts_nothing(monkeypatch):
    fake = types.ModuleType('lead_queue')
    fake.codex_records = lambda: []
    monkeypatch.setitem(sys.modules, 'lead_queue', fake)
    monkeypatch.setattr(C.CA, 'board_copy', lambda: (None, 'the board was not read'))
    monkeypatch.setattr(C, 'post_pass', lambda *a, **k: (_ for _ in ()).throw(AssertionError('posted on no board')))
    monkeypatch.setattr(C.R, 'save_state', lambda st, p: None)
    made, out = C.apply_pass({}, log=lambda *a: None)
    assert out.get('failed'), out


def test_auditfix_apply_pass_banks_the_state_before_harvest(monkeypatch):
    fake = types.ModuleType('lead_queue')
    fake.codex_records = lambda: []
    monkeypatch.setitem(sys.modules, 'lead_queue', fake)
    monkeypatch.setattr(C.CA, 'board_copy', lambda: ([], None))
    saved = []
    monkeypatch.setattr(C.R, 'save_state', lambda st, p: saved.append(1))
    monkeypatch.setattr(C, 'post_pass', lambda st, h, t, rec, now, dry=False, log=print: 2)

    def boom(*a, **k):
        raise RuntimeError('hub down')
    monkeypatch.setattr(C, 'harvest', boom)
    made, out = C.apply_pass({}, log=lambda *a: None)
    assert saved, 'the cards posted before harvest must be banked'
    assert out.get('failed'), out


def test_auditfix_main_propagates_a_failed_pass(monkeypatch):
    gc = types.ModuleType('gain_cards')
    gc.LIVE = False
    gc.capped = lambda run, cap, dry=False: (0, {'failed': 'RuntimeError'})
    monkeypatch.setitem(sys.modules, 'gain_cards', gc)
    monkeypatch.setattr(C.R, 'hub', lambda: {})
    assert C.main(['--apply']) == 1
