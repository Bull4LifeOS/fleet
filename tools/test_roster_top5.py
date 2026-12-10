import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import roster_top5 as RT

# 11-06 (engine_helper): rewritten. The old file tested functions roster_top5 no longer has (keyset, model_name, measured,
# candidates, seats_for) and plan() as it returned before; 9 of 11 were red on master. The module's own selftest holds the
# seat-planning plants; these cover the names a seat runs and the plan's shape against the current code.


def test_full_name_and_seat_provider():
    assert RT.full_name('opencode-go', 'beam-free') == 'opencode-go/beam-free'
    assert RT.full_name('opencode', 'beam-free') == 'opencode/beam-free'
    assert RT.full_name('orca', 'deepseek/x') == 'deepseek/x'
    assert RT.seat_provider('opencode-go') == 'opencode' and RT.seat_provider('opencode') == 'opencode'
    assert RT.seat_provider('nous') == 'nous'


def test_word():
    assert RT.word('some-model') == 'somemode'
    assert RT.word('x/---') == 'agent'


def test_plan_is_a_dict_of_seat_lists():
    router = {'models': [{'provider': 'opencode-go', 'model': 'beam-free', 'class': 'go-free', 'limits': {}, 'stealthmark': 45}],
              'routes': {RT.CODE: [{'provider': 'opencode-go', 'model': 'beam-free', 'keys': ['OC1'], 'score': 52}], RT.STRAT: []}}
    out = RT.plan(router, {'pool_out': [], 'paid_accounts': []}, kept=('0',), held={'0': {'OC1'}}, sizing={'keys': []})
    assert set(out) == {'0'} and isinstance(out['0'], list) and out['0'], out
    assert all(s['key'] == 'OC1' and s['provider'] == 'opencode' for s in out['0'])


def test_unlimited_table_skips_a_429_key_and_a_trial():
    lim = {'OC1': {'source': 'documented: OpenCode Go free model, unlimited'},
           'OC2': {'source': 'documented: OpenCode Go free model, unlimited', 'window_429_days': ['2026-11-05']}}
    router = {'models': [{'provider': 'opencode-go', 'model': 'crouton-alpha-free', 'class': 'go-free', 'limits': lim}]}
    assert RT.unlimited_table(router, {}) == {'OC1': [{'provider': 'opencode', 'model': 'opencode-go/crouton-alpha-free'}]}
    assert RT.unlimited_table(router, {'trials': {'opencode-go/crouton-alpha-free': {}}}) == {}


def test_selftest():
    assert RT.selftest() == 0


def test_main_selftest():
    assert RT.main(['--selftest']) == 0
