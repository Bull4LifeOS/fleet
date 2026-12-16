"""CHAIN-FALLBACK (D5, row t_26121523324026e8eb): a cooled strong model hands over to the
next strongest that answers, never to the weakest while stronger models answer.

Pins, with a planted cooled model:
- attempts/walk skip every cooled key of the top model and yield the next model first;
- slow hangs count PER MODEL, not per key: 3 hung keys of one model burn 1 of ATTEMPTS,
  so the walk still reaches the models below (before: 6 per try spent the budget on
  the first two multi-key models);
- a hang (rc 124/125) cools every key of that model on this runner (the stall is
  door-level: 2026-12-12 every Go key hung together), a fast refusal only its own key;
- a missing chain file falls back to the public-score chain headed by the top model,
  never to a single beam-contributor default;
- entries dropped for having no key on this runner are named (keyless), not silent.
"""
import importlib.util
import os
import time

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    'burst_supervisor_chain_fallback', os.path.join(ROOT, 'burst', 'supervisor.py'))
sup = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sup)


@pytest.fixture(autouse=True)
def _cool_clean():
    sup.COOL.clear()
    yield
    sup.COOL.clear()


def _ents():
    return [('p/top', 'p', 'top', ['a', 'b', 'c']),
            ('p/next', 'p', 'next', ['a']),
            ('opencode-go/beam-contributor', 'opencode-go', 'beam-contributor', ['a'])]


def test_planted_cooled_top_hands_to_next_strongest():
    for j in range(3):
        sup.COOL[('p/top', j)] = time.time() + 3600          # the planted cooled model
    order = sup.attempts(_ents(), 0)
    assert order[0][0] == 'p/next' and order[0][3] == 0, order
    assert next(iter(sup.walk_doors(_ents(), 0, [0])))[0] == 'p/next'


def test_slow_hangs_count_per_model_not_per_key():
    ents = [('p/m%d' % n, 'p', 'm%d' % n, ['a', 'b', 'c']) for n in range(4)]
    slow, models, got = [0], set(), []
    for e in sup.walk_doors(ents, 0, slow):
        got.append(e[0])
        sup.count_slow(slow, models, e[0], sup.DOOR_S + 1)   # every try slow-hangs
        sup.COOL[(e[0], e[3])] = time.time() + sup.COOL_S    # the tried key cools (per-key refusal)
    # 12 hung keys over 4 models: the budget is models that hang (4 < ATTEMPTS), so the
    # walk reaches every model - per-try counting stopped it on the 2nd model.
    assert set(got) == {'p/m0', 'p/m1', 'p/m2', 'p/m3'}, got
    assert len(got) == 12 and slow[0] == 4, (got, slow)


def test_hang_cools_every_key_of_the_model():
    sup.cool('p/top', 0, 125, 3)
    assert all(sup.COOL.get(('p/top', j), 0) > time.time() for j in range(3)), sup.COOL
    assert sup.attempts(_ents(), 0)[0][0] == 'p/next'        # next seat goes to the next model at once
    sup.COOL.clear()
    sup.cool('p/top', 0, 1, 3)                               # a fast refusal cools only its own key
    assert sup.COOL.get(('p/top', 0), 0) > time.time() and sup.COOL.get(('p/top', 1), 0) == 0


def test_missing_chain_uses_public_score_fallback_not_beam_alone():
    assert sup.load_chain(os.path.join(ROOT, 'burst', 'no_such_chain_file.json')) == []
    eff = sup.effective_chain([])
    assert eff[0] == 'orca/deepseek/deepseek-v4.1-flash-1214-free', eff
    # 12-16 BURST-STRONGEST (t_261216161801adb1a0): muse left the Go list; the strongest listed free model leads, step-5 after it
    # 12-16 19:5xZ CHAIN-FALLBACK-ALL (t_2612161959388eea18): the floor pair, then every listed free model as a fallback
    assert eff[:2] == ['orca/deepseek/deepseek-v4.1-flash-1214-free', 'nvidia/stepfun-ai/step-5-preview'], eff
    assert eff == ['orca/deepseek/deepseek-v4.1-flash-1214-free', 'nvidia/stepfun-ai/step-5-preview', 'google/gemini-4-hydrogen', 'opencode-go/beam-contributor', 'nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b', 'openrouter/nvidia/nemotron-3.5-super-vl:free', 'google/gemini-3.6-flash', 'nvidia/poolside/laguna-xs-2.1', 'opencode-go/subq-savant-1.4-free'], eff
    assert sup.effective_chain(['x/y']) == ['x/y']           # a real chain is walked verbatim


def test_chain_holds_only_burn_qualifying_models():
    """RUNNER-BURN-MODELS (D4, t_2612160415091d4c95): seats go only to models measured
    >=0.5 child/session since CHECK-PASS (cbeab32), strongest public rating first:
    muse-ember (41) then step-5-preview (29). 12-16 BURST-STRONGEST (t_261216161801adb1a0): muse left the Go list, so
    the strongest listed free model (Orca DeepSeek 1214, AA 41) leads instead; strength won over its child-session
    floor. Under-0.5 models (beam 0.33/0.29,
    hydrogen 0.40/0.00, deepseek 0.43/0.21/0.00, gemini-3.8 0/28 - engine read
    2026-12-16 04:14Z) hold no seat until a check pass spawns at >=0.5.
    12-16 19:5xZ CHAIN-FALLBACK-ALL (t_2612161959388eea18): the two-model chain idled 40 of 50 runners when both cooled
    (gitlead 19:07Z), so the under-0.5 models walk again AFTER the floor pair; gemini-3.8 (0/28 spawns) stays out."""
    chain = sup.load_chain()
    assert chain[:2] == ['orca/deepseek/deepseek-v4.1-flash-1214-free', 'nvidia/stepfun-ai/step-5-preview'], chain
    assert 'google/gemini-3.8-flash' not in chain
    assert set(chain) <= sup.free_models()          # money guard intact
    assert sup.effective_chain([]) == chain          # a missing file walks the same chain


def test_keyless_entries_are_named():
    chain = ['google/gemini-4-hydrogen', 'nvidia/stepfun-ai/step-5-preview']
    allowed = set(chain)
    ents = sup.chain_for(chain, {'GEMINI_1': 'k'}, allowed)
    assert [e[0] for e in ents] == ['google/gemini-4-hydrogen']
    assert sup.keyless(chain, ents, allowed) == ['nvidia/stepfun-ai/step-5-preview']
