"""Two cooling doors never idle the runners: the chain walks every listed free model after the floor pair (engine 12-16,
row t_2612161959388eea18; gitlead REPORT 19:07Z: 0 working, 40 idle, 10 stalled of 50 on a two-model chain)."""
import importlib.util
import json
import pathlib

BURST = pathlib.Path(__file__).resolve().parents[1] / 'burst'
# RUNNER-STRONG (engine 12-17, t_261217183752ecfdbe): strongest public index first; the old floor pair (Orca 41, step-5 29) left
# nothing between 29 and beam (18) once Orca answered '429' to ten agents starting together.
FLOOR = ['google/gemini-4-hydrogen', 'nvidia/moonshotai/kimi-k3.1-pro', 'orca/deepseek/deepseek-v4.1-flash-1214-free',
         'openrouter/z-ai/glm-5.3:free']
NO_TOOL_CALL = ('google/gemini-3.8-flash', 'google/gemma-4-31b-it', 'openrouter/google/gemma-4-31b-it:free')


def _in_order(chain, seq):
    """CHAIN-TESTS-PROPERTY (engine 12-20): seq appears in chain in this order (a subsequence). The one chooser
    (seat_model_sync --chains, its own tests order by public rating) may put a newer, stronger free model ahead of these:
    12-20 03:21Z gemini-helium (AA 55) led hydrogen (54) and five literal-head pins here kept the runners on the weaker chain.
    RUNNER-CHAIN-MEASURED (engine 12-21): an id burst/model_chain.json lists under walk_last (0 answers in 20+ tries at the runners'
    door) walks after every other model, so it leaves this order check; the money-guard checks still cover it."""
    import json as _json
    import os as _os
    try:
        with open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'burst', 'model_chain.json'),
                  encoding='utf-8') as fh:
            last = set(_json.load(fh).get('walk_last') or [])
    except (OSError, ValueError, AttributeError):
        last = set()
    it = iter(chain)
    return all(m in it for m in seq if m not in last)


def supervisor():
    spec = importlib.util.spec_from_file_location('supervisor', BURST / 'supervisor.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def chain():
    return json.loads((BURST / 'model_chain.json').read_text(encoding='utf-8'))['chain']


def test_the_floor_pair_leads_and_fallbacks_follow():
    c = chain()
    assert _in_order(c, FLOOR), c                       # their public ratings never invert; a stronger model may lead
    assert len(c) >= 5, c


def test_fallbacks_reach_three_doors_beyond_orca_and_nvidia():
    doors = {m.partition('/')[0] for m in chain()[2:]}
    assert {'google', 'opencode-go', 'openrouter'} <= doors, doors


def test_every_fallback_is_on_the_money_guard_and_none_is_a_measured_no_tool_model():
    s = supervisor()
    allowed = s.free_models()
    assert not [m for m in chain() if m not in allowed]
    assert not [m for m in chain() if m in NO_TOOL_CALL]


def test_a_runner_with_only_gemini_keys_still_gets_a_model():
    s = supervisor()
    got = s.chain_for(s.FALLBACK_CHAIN, {'GEMINI_1': 'k'}, s.free_models())
    first_google = [m for m in s.FALLBACK_CHAIN if m.startswith('google/')][0]
    assert got and got[0][0] == first_google and _in_order([g[0] for g in got], ['google/gemini-4-hydrogen']), got
