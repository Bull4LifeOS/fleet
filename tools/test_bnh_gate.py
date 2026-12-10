"""BNH-BASELINE's own plants: the gate must VETO an arm that only rode the coin, PASS an arm with a real paired edge,
and REFUSE an arm that carries no series - and it must derive the hold from the candles, not from a number handed to it.

Every fixture here is arithmetic on a made-up close path (a fixture's shape, no invented market number): the real
reading is the run over a coin's own candles, which tools/bnh_gate.py does with --candles-dir.
"""
import io
import os
import sys
from datetime import datetime, timedelta, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bnh_gate as G  # noqa: E402

T0 = datetime(2024, 1, 1, tzinfo=timezone.utc)
STEP = 0.004


def closes_path(tmp_path, days=90, start=100.0, step=STEP):
    """a candle CSV in the real shape (ts,open,high,low,close,volume) whose price rises by `step` a day"""
    p = tmp_path / 'ada_9m_2024-01-01_current.csv'
    with io.open(str(p), 'w', encoding='utf-8', newline='') as f:
        f.write('ts,open,high,low,close,volume\n')
        for i in range(days):
            c = start * (1.0 + step) ** i
            f.write('%s,%s,%s,%s,%s,1.0\n' % ((T0 + timedelta(days=i)).isoformat(), c, c, c, c))
    return str(p)


def arm_log(tmp_path, name, rows):
    p = tmp_path / name
    with io.open(str(p), 'w', encoding='utf-8', newline='') as f:
        f.write('entry_ts,exit_ts,ret\n')
        for (e, x, r) in rows:
            f.write('%s,%s,%r\n' % (e.isoformat(), x.isoformat(), r))
    return str(p)


def hold_returns(closes, n=40):
    """the coin's own hold over 40 consecutive two-day windows - what the gate must reproduce from the file"""
    out = []
    for i in range(n):
        e, x = T0 + timedelta(days=1 + i), T0 + timedelta(days=3 + i)
        p_in, _ = closes.at(e)
        p_out, _ = closes.at(x)
        out.append(p_out / p_in - 1.0)
    return out


def test_an_arm_that_tracks_buy_and_hold_row_for_row_is_vetoed(tmp_path):
    closes = G.load_closes(closes_path(tmp_path))
    hold = hold_returns(closes)
    log = arm_log(tmp_path, 'tracker.csv', [(T0 + timedelta(days=1 + i), T0 + timedelta(days=3 + i), hold[i])
                                            for i in range(len(hold))])
    st = G.gate_arm(log, closes)
    assert st['status'] == 'vetoed'
    assert st['edge'] == 0.0 and st['edge_ci'] == [0.0, 0.0]
    assert st['beats'] is False


def test_an_arm_with_a_constant_positive_edge_over_the_hold_passes(tmp_path):
    closes = G.load_closes(closes_path(tmp_path))
    hold = hold_returns(closes)
    log = arm_log(tmp_path, 'edge.csv', [(T0 + timedelta(days=1 + i), T0 + timedelta(days=3 + i), hold[i] + 0.01)
                                         for i in range(len(hold))])
    st = G.gate_arm(log, closes)
    assert st['status'] == 'passed' and st['beats'] is True
    assert st['edge_ci'][0] > 0.0


def test_an_arm_whose_period_series_is_missing_is_refused_not_passed(tmp_path):
    closes = G.load_closes(closes_path(tmp_path))
    st = G.gate_arm(str(tmp_path / 'no_such_arm.csv'), closes)
    assert st['status'] == 'refused' and st['beats'] is False
    header_only = tmp_path / 'header.csv'
    with io.open(str(header_only), 'w', encoding='utf-8', newline='') as f:
        f.write('entry_ts,exit_ts,ret\n')
    assert G.gate_arm(str(header_only), closes)['status'] == 'refused'


def test_the_hold_is_read_from_the_candles_not_taken_from_the_arm(tmp_path):
    """an arm that reports +30 % a period while the coin FELL 1 % a day: the paired edge is +30 % MINUS a hold of
    about -1.99 % over the same two-day window, i.e. about +31.99 % a period. If the gate had used the arm's own number
    as its baseline the edge would read +30 %, so the staircase is the proof that the candles were read."""
    p = tmp_path / 'doge_3m_2024-01-01_current.csv'
    with io.open(str(p), 'w', encoding='utf-8', newline='') as f:
        f.write('ts,open,high,low,close,volume\n')
        for i in range(90):
            f.write('%s,1,1,1,%r,1.0\n' % ((T0 + timedelta(days=i)).isoformat(), 100.0 * (0.99 ** i)))
    closes = G.load_closes(str(p))
    log = arm_log(tmp_path, 'liar.csv', [(T0 + timedelta(days=1 + i), T0 + timedelta(days=3 + i), 0.30)
                                         for i in range(40)])
    st = G.gate_arm(log, closes)
    hold_two_days = 0.99 ** 2 - 1.0
    assert st['status'] == 'passed' and st['beats'] is True
    assert st['edge'] == pytest.approx(0.30 - hold_two_days, abs=1e-6)


def test_a_period_before_the_first_candle_is_a_refusal_not_a_zero(tmp_path):
    closes = G.load_closes(closes_path(tmp_path))
    log = arm_log(tmp_path, 'early.csv', [(datetime(2023, 1, 1, tzinfo=timezone.utc),
                                           datetime(2023, 1, 2, tzinfo=timezone.utc), 0.01)])
    st = G.gate_arm(log, closes)
    assert st['status'] == 'refused' and 'no candle' in st['why']


def test_too_few_periods_is_refused_whatever_the_edge(tmp_path):
    closes = G.load_closes(closes_path(tmp_path))
    log = arm_log(tmp_path, 'few.csv', [(T0 + timedelta(days=1 + i), T0 + timedelta(days=3 + i), 0.5)
                                        for i in range(G.MIN_PERIODS - 1)])
    st = G.gate_arm(log, closes)
    assert st['status'] == 'refused' and str(G.MIN_PERIODS) in st['why']


def test_a_short_named_arm_log_is_read_by_its_aliases(tmp_path):
    """the columns a bot-layer log uses: open_time/close_time/pnl_pct"""
    closes = G.load_closes(closes_path(tmp_path))
    hold = hold_returns(closes)
    p = tmp_path / 'aliased.csv'
    with io.open(str(p), 'w', encoding='utf-8', newline='') as f:
        f.write('open_time,close_time,pnl_pct\n')
        for i, h in enumerate(hold):
            f.write('%s,%s,%r\n' % ((T0 + timedelta(days=1 + i)).isoformat(),
                                    (T0 + timedelta(days=3 + i)).isoformat(), h + 0.01))
    assert G.read_arm_log(str(p)) and G.gate_arm(str(p), closes)['status'] == 'passed'


def test_the_report_measures_the_share_over_the_arms_that_carried_a_series():
    rows = [{'coin': 'ada', 'status': 'passed', 'edge': 0.02, 'n': 40, 'status_fresh': 'passed', 'edge_fresh': 0.05,
             'n_fresh': 30},
            {'coin': 'ada', 'status': 'passed', 'edge': 0.04, 'n': 40, 'status_fresh': 'vetoed', 'edge_fresh': -0.01,
             'n_fresh': 30},
            {'coin': 'ada', 'status': 'vetoed', 'edge': -0.01, 'n': 40, 'status_fresh': 'vetoed', 'edge_fresh': -0.02,
             'n_fresh': 30},
            {'coin': 'ada', 'status': 'refused', 'edge': None, 'n': 0, 'status_fresh': 'refused', 'edge_fresh': None,
             'n_fresh': 0}]
    rep = G.report(rows, cut='2024-06-01T00:00:00+00:00')
    ada = rep['per_coin']['ada']
    assert (ada['arms'], ada['carried'], ada['passed'], ada['refused']) == (4, 3, 2, 1)
    assert ada['share_passing'] == pytest.approx(2 / 3.0)
    assert ada['median_edge'] == pytest.approx(0.03)
    assert ada['median_edge_carried'] == pytest.approx(0.02)      # -0.01, 0.02, 0.04 -> the bank's own median
    assert (rep['fresh']['carried'], rep['fresh']['passed'], rep['fresh']['periods']) == (3, 1, 90)


def test_a_cut_after_half_the_series_scores_the_fresh_block_on_the_periods_left(tmp_path):
    closes = G.load_closes(closes_path(tmp_path, days=90))
    hold = hold_returns(closes, n=60)                              # 60 one-day periods over a 90-day path
    log = arm_log(tmp_path, 'fresh.csv', [(T0 + timedelta(days=2 + i), T0 + timedelta(days=3 + i), h + 0.01)
                                         for i, h in enumerate(hold)])
    st_whole = G.gate_arm(log, closes)
    cut = G.parse_ts((T0 + timedelta(days=2 + 30)).isoformat())     # 30 of the 60 periods stay fresh
    st = G.gate_arm(log, closes, cut)
    assert st_whole['status'] == 'passed' and st['status'] == 'passed'
    assert st['n'] == 60 and st['n_fresh'] == 30
    assert st['edge_fresh'] == pytest.approx(0.01, abs=0.01)        # the same constant edge, on the fresh slice
    late = G.gate_arm(log, closes, G.parse_ts((T0 + timedelta(days=2 + 55)).isoformat()))
    assert late['status_fresh'] == 'refused'                       # 5 fresh periods: refused, never passed


def test_an_arm_that_loses_to_the_hold_reports_its_negative_edge_not_a_blank(capsys):
    """the row's number lives here: when NOTHING passes, "median passing" is empty and the bank's own median edge
    (over every arm that carried a series) is the number that says how far it sits from buy-and-hold"""
    rows = [{'coin': 'ada', 'status': 'vetoed', 'edge': -0.031},
            {'coin': 'ada', 'status': 'vetoed', 'edge': -0.012},
            {'coin': 'doge', 'status': 'vetoed', 'edge': 0.004}]
    rep = G.report(rows, cut=None)
    assert rep['pooled']['passed'] == 0 and rep['pooled']['median_edge'] is None
    assert rep['pooled']['median_edge_carried'] == pytest.approx(-0.012)
    G.render(rep)
    out = capsys.readouterr().out
    assert 'median all' in out and '-1.20' in out                # -0.012 -> -1.20 pp per period, printed
    assert 'POOLED' in out and '-2.15' in out                    # ada's own two-arm median (-0.0215) too, per coin


def test_main_scores_one_arm_twice_and_a_fresh_veto_is_not_an_exit_zero(tmp_path):
    """end to end through main(): 300 periods that beat the hold for the first 240 and lose after the cut. The whole
    series passes, the fresh block does not - and main() must answer 2, not 0 (RED before EXIT-CODE: the inline
    `worst = 0 if all(r['status'] == 'passed')` answered 0 here, promoting an arm whose fresh block loses).

    300 periods, not 90 (12-03): under SKILL-CI-BLOCK's studentised block interval a 90-period series whose first 60
    beat by 5 % and whose last 30 lose by 2 % reads -5.01 .. +10.34 pp, so no cut could leave a LOSING fresh block
    under a PASSING whole series; 240 periods at 12 % and 60 at -2 % reads +2.4 .. +16.0 pp with a flat -2 % fresh
    block - both readings this plant needs, measured on this fixture at seed 0."""
    closes_p = closes_path(tmp_path, days=305)
    hold = hold_returns(G.load_closes(closes_p), n=300)
    edge = [0.12] * 240 + [-0.02] * 60
    arms = tmp_path / 'arms' / 'ada_9m_wide'
    arms.mkdir(parents=True)
    with io.open(str(arms / 'arm_log.csv'), 'w', encoding='utf-8', newline='') as f:
        f.write('entry_ts,exit_ts,ret\n')
        for i in range(300):
            f.write('%s,%s,%r\n' % ((T0 + timedelta(days=1 + i)).isoformat(),
                                    (T0 + timedelta(days=3 + i)).isoformat(), hold[i] + edge[i]))
    base = ['--arms-dir', str(tmp_path / 'arms'), '--candles-dir', str(tmp_path)]
    assert G.main(base) == 0                                         # the whole series beats the hold: a pass
    cut = (T0 + timedelta(days=242)).isoformat()                     # the last 60 periods stay fresh
    assert G.main(base + ['--cut', cut]) == 2
def test_a_period_past_the_newest_candle_is_refused_not_scored_against_a_stale_close(tmp_path):
    """CODEX-VERIFY on 67bb2aaf: at() answered any moment with the file's newest candle for ever, so a series running
    past the candles was scored against a hold that is flat over the whole missing span - a false pass. RED before
    STALE_BARS: the stale arm below passed with edge +0.05 while its exits are 3+ days past the last candle."""
    closes_p = closes_path(tmp_path, days=95)                     # the file's newest candle is day 94
    closes = G.load_closes(closes_p)

    def arm_rows(exit_ts):
        """30 periods entered inside day 91, each beating the coin's hold over its own interval by exactly 5 %
        (an exit past the file is priced at the newest candle - exactly the stale read the gate must refuse)"""
        out = []
        for i in range(30):
            e = T0 + timedelta(days=91, minutes=30 * i)          # all inside day 91, so before every exit below
            p_in = closes.at(e)[0]
            p_out = closes.pairs[-1][1] if exit_ts > closes.times[-1] else closes.at(exit_ts)[0]
            out.append((e, exit_ts, p_out / p_in - 1.0 + 0.05))
        return out
    ok = G.gate_arm(arm_log(tmp_path, 'live.csv', arm_rows(T0 + timedelta(days=93))), closes)
    edge = G.gate_arm(arm_log(tmp_path, 'edge.csv', arm_rows(T0 + timedelta(days=94))), closes)
    bad = G.gate_arm(arm_log(tmp_path, 'stale.csv', arm_rows(T0 + timedelta(days=97))), closes)
    assert ok['status'] == 'passed' and edge['status'] == 'passed', (ok, edge)    # the last candle itself is a baseline
    assert bad['status'] == 'refused' and 'stale' in str(bad['why']), bad        # 3 days past it is not
    assert G.exit_code([bad]) == 2 and G.exit_code([ok]) == 0


def test_a_fresh_block_veto_holds_the_exit_at_two_even_when_the_whole_series_passed():
    """red before EXIT-CODE: the old one-liner read only the whole-series status, so an arm that passed on the past and
    lost to the hold after the cut would have exited 0 - a promotion the brief's fresh block exists to stop"""
    whole = [{'status': 'passed', 'status_fresh': 'vetoed'}]
    assert G.exit_code(whole, cut='2025-11-02T00:00:00+00:00') == 2
    assert G.exit_code([{'status': 'passed', 'status_fresh': 'passed'}], cut='2025-11-02T00:00:00+00:00') == 0
    assert G.exit_code([{'status': 'passed', 'status_fresh': 'vetoed'}]) == 0      # no cut: the fresh block is not scored
    assert G.exit_code([{'status': 'refused'}]) == 2
    assert G.exit_code([], cut='2025-11-02T00:00:00+00:00') == 3                    # nothing measured is not a pass


# AUDIT-FIX (row t_2612041131333d8e5a), findings 9 and 10: a header the reader strips, or one that starts with a BOM,
# is read like any other (before: load_closes looked a padded name up in rows keyed by the padded original and found no
# row; read_arm_log refused a BOM header as having no columns). Both failed closed; neither could pass a bad arm.
def test_load_closes_reads_a_header_padded_with_spaces(tmp_path):
    p = tmp_path / 'padded.csv'
    p.write_text(' ts , close \n2024-01-01T00:00:00+00:00,2.0\n2024-01-02T00:00:00+00:00,4.0\n', encoding='utf-8')
    closes = G.load_closes(str(p))
    assert closes.pairs == [(T0, 2.0), (T0 + timedelta(days=1), 4.0)]


def test_load_closes_reads_a_header_with_a_bom(tmp_path):
    p = tmp_path / 'bom.csv'
    p.write_bytes(b'\xef\xbb\xbf' + b'ts,close\n2024-01-01T00:00:00+00:00,2.0\n2024-01-02T00:00:00+00:00,4.0\n')
    assert G.load_closes(str(p)).pairs == [(T0, 2.0), (T0 + timedelta(days=1), 4.0)]


def test_read_arm_log_reads_a_header_with_a_bom(tmp_path):
    p = tmp_path / 'bom_arm.csv'
    p.write_bytes(b'\xef\xbb\xbf' + b'entry_ts,exit_ts,ret\n2024-01-01T00:00:00+00:00,2024-01-03T00:00:00+00:00,0.01\n')
    assert G.read_arm_log(str(p)) == [(T0, T0 + timedelta(days=2), 0.01)]


def test_read_arm_log_reads_a_header_padded_with_spaces(tmp_path):
    p = tmp_path / 'padded_arm.csv'
    p.write_text(' entry_ts , exit_ts , ret \n2024-01-01T00:00:00+00:00,2024-01-03T00:00:00+00:00,0.01\n', encoding='utf-8')
    assert G.read_arm_log(str(p)) == [(T0, T0 + timedelta(days=2), 0.01)]


def test_a_bom_free_file_reads_the_same(tmp_path):
    p = tmp_path / 'plain.csv'
    p.write_bytes(b'ts,close\n2024-01-01T00:00:00+00:00,2.0\n')
    assert G.load_closes(str(p)).pairs == [(T0, 2.0)]


# AUDIT-FIX (row t_26120800440750f5a7), 21 findings. Distinct defects:
#  #1 gate_arm refused-with-cut shape, #3/#11/#19 pairs NaN entry, #13/#15/#17 pairs zero exit,
#  #4/#14/#16/#18/#20/#21 main --arms-dir, #5/#12 render NaN, #6/#9 parse_ts epoch scales.
# Refuted: #2 (render alignment re-read, notes below), #7 (header pins above), #8 (the self-assign at main:481
# changes nothing, re-read), #10 (entry==exit refusal restored on PHONE-REVIEW - see its test).

def _simple_closes():
    return G.Closes([(T0, 100.0), (T0 + timedelta(days=1), 110.0), (T0 + timedelta(days=2), 121.0)])


def test_gate_arm_refused_with_cut_carries_the_fresh_keys(tmp_path):
    st = G.gate_arm(str(tmp_path / 'nope.csv'), _simple_closes(), cut=T0)
    assert st['status'] == 'refused'
    assert st['edge_fresh'] is None and st['beats_fresh'] is False


class _FakeCloses(object):
    """closes.at(when) answers from a dict keyed by the moment - the pairs() seam"""

    def __init__(self, by_when):
        self.by_when = by_when

    def at(self, when):
        return self.by_when[when], when


def test_pairs_rejects_a_non_finite_entry_close():
    t1 = T0 + timedelta(days=1)
    closes = _FakeCloses({T0: float('nan'), t1: 100.0})
    with pytest.raises(G.InputError):
        G.pairs([(T0, t1, 0.01)], closes)


def test_pairs_rejects_a_zero_or_non_finite_exit_close():
    t1 = T0 + timedelta(days=1)
    with pytest.raises(G.InputError):
        G.pairs([(T0, t1, 0.01)], _FakeCloses({T0: 100.0, t1: 0.0}))
    with pytest.raises(G.InputError):
        G.pairs([(T0, t1, 0.01)], _FakeCloses({T0: 100.0, t1: float('inf')}))


def test_pairs_normal_control():
    t1 = T0 + timedelta(days=1)
    arm, hold = G.pairs([(T0, t1, 0.05)], _FakeCloses({T0: 100.0, t1: 110.0}))
    assert arm == [0.05] and hold == [pytest.approx(0.1)]


def test_main_missing_arms_dir_is_a_clean_refusal(tmp_path):
    assert G.main(['--arms-dir', str(tmp_path / 'nope'), '--candles-dir', str(tmp_path)]) == 3
    a_file = tmp_path / 'afile'
    a_file.write_text('x', encoding='utf-8')
    assert G.main(['--arms-dir', str(a_file), '--candles-dir', str(tmp_path)]) == 3


def test_render_nan_fields_show_a_dash_not_nan():
    rep = {
        'per_coin': {},
        'pooled': {
            'arms': 2, 'carried': 2, 'passed': 0,
            'share_passing': float('nan'), 'median_edge_carried': float('nan'),
            'periods': 2, 'median_edge': float('nan'), 'refused': 0,
        },
        'fresh': None,
    }
    out = io.StringIO()
    G.render(rep, out)
    assert 'nan' not in out.getvalue().lower()


def test_parse_ts_epoch_scales_seconds_millis_nanos_and_small_epochs():
    assert G.parse_ts('1700000000').timestamp() == pytest.approx(1700000000.0)       # seconds (pin)
    assert G.parse_ts('1700000000000').timestamp() == pytest.approx(1700000000.0)    # milliseconds (pin)
    assert abs(G.parse_ts('100000000').timestamp() - 1e8) < 1e-6                    # at the old 1e8 gate (#9)
    ns = G.parse_ts('1234567890123456789')                                          # nanoseconds (#6)
    assert ns.year == 2009 and abs(ns.timestamp() - 1234567890.123) < 0.01
    with pytest.raises(G.InputError):                                               # out of range, not a crash
        G.parse_ts('9999999999999999')


def test_read_arm_log_refuses_an_entry_not_before_its_exit(tmp_path):
    # Finding 10 reversed on PHONE-REVIEW (row t_26120800440750f5a7): entry==exit is scored against a zero
    # hold if allowed - the module's invariant is refusal, never a zero (header: 'A period whose timestamps
    # have no candle at or before them is a refusal, never a zero')
    p = tmp_path / 'zero.csv'
    p.write_text('entry_ts,exit_ts,ret\n%s,%s,0.01\n'
                 % (T0.isoformat(), T0.isoformat()), encoding='utf-8')
    with pytest.raises(G.InputError):
        G.read_arm_log(str(p))
    inv = tmp_path / 'inv.csv'
    inv.write_text('entry_ts,exit_ts,ret\n%s,%s,0.01\n'
                   % ((T0 + timedelta(days=1)).isoformat(), T0.isoformat()), encoding='utf-8')
    with pytest.raises(G.InputError):
        G.read_arm_log(str(inv))
