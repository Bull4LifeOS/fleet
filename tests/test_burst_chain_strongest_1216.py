"""The runners' chain holds listed models, strongest first (row t_261216161801adb1a0)."""
import importlib.util
import json
import pathlib

BURST = pathlib.Path(__file__).resolve().parents[1] / 'burst'
NEW = 'orca/deepseek/deepseek-v4.1-flash-1214-free'
GONE = ('opencode-go/muse-ember-1.1-free', 'orca/deepseek/deepseek-v4.1-flash-free')


def supervisor():
    spec = importlib.util.spec_from_file_location('supervisor', BURST / 'supervisor.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_chain_leads_with_the_strongest_listed_model_and_holds_no_gone_id():
    chain = json.loads((BURST / 'model_chain.json').read_text(encoding='utf-8'))['chain']
    assert chain[0] == NEW and not [m for m in chain if m in GONE]
    assert supervisor().FALLBACK_CHAIN == chain


def test_every_chain_model_is_on_the_money_guard_and_gets_an_orca_key():
    s = supervisor()
    allowed = s.free_models()
    assert not [m for m in s.FALLBACK_CHAIN if m not in allowed]
    first = s.chain_for(s.FALLBACK_CHAIN, {'ORCA_1': 'k', 'NVIDIA_1': 'k'}, allowed)[0]
    assert 'deepseek-v4.1-flash-1214-free' in str(first), first
