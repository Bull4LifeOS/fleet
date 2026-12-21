"""RUNNER-ZEN (engine 12-21, row t_2612210215214090ab): OpenCode Zen's free models run on the runner through the CLI's own provider.

Measured 12-21 02:10-02:14Z on Linux with an empty HOME (no auth.json, no key): `opencode run -m opencode/muse-ember-1.1-free` answered
PONG in 3 s on @opencode/cli 2.2.7 (the workflow's pin) and 2.6.4, while the same id by plain HTTP answers 429 FreeUsageLimitError.
burst/supervisor.py dropped every provider outside KEY_PREFIX, so the keyless door never ran. The path under test: SUP_PATH (default the
repo's burst/supervisor.py) - chain_for keeps a CLI door with one empty key, oc_config writes no provider block for it, no HTTP preflight
runs, Zen's own refusal ends the door like any refusal, and the money guard still decides."""
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.environ.get('SUP_PATH') or os.path.join(os.path.dirname(HERE), 'burst', 'supervisor.py')
_spec = importlib.util.spec_from_file_location('supervisor_cli_door_1221', PATH)
sup = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sup)

ZEN = 'opencode/muse-ember-1.1-free'
SPENT = json.dumps({'type': 'error', 'error': {'name': 'UnknownError', 'data': {
    'message': 'Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.'}}})


def test_cli_door_keeps_a_keyless_entry():
    ents = sup.chain_for([ZEN, 'openrouter/stealth/tinsel-alpha'], {}, {ZEN, 'openrouter/stealth/tinsel-alpha'})
    assert ents == [(ZEN, 'opencode', 'muse-ember-1.1-free', [''])]


def test_money_guard_still_decides():
    assert sup.chain_for(['opencode/glm-5.3', ZEN], {}, {ZEN}) == [(ZEN, 'opencode', 'muse-ember-1.1-free', [''])]


def test_config_uses_the_cli_provider():
    cfg, mid = sup.oc_config('opencode', 'muse-ember-1.1-free')
    assert mid == ZEN and cfg['model'] == cfg['small_model'] == ZEN
    assert 'provider' not in cfg                       # no baseURL, no apiKey: the CLI's built-in provider
    assert cfg['permission']['question'] == 'deny'     # headless as every runner door


def test_no_http_preflight():
    assert sup.preflight('opencode', 'muse-ember-1.1-free', '') is True


def test_zen_refusal_is_a_door_refusal():
    assert sup.door_refused(1, SPENT)
    assert sup.door_failed(1, SPENT, 2)
    assert sup.refusal_line(SPENT)


def test_other_doors_unchanged():
    ents = sup.chain_for(['openrouter/stealth/tinsel-alpha'], {'OPENROUTER_1': 'a', 'OPENROUTER_2': 'b'},
                         {'openrouter/stealth/tinsel-alpha'})
    assert ents == [('openrouter/stealth/tinsel-alpha', 'openrouter', 'stealth/tinsel-alpha', ['a', 'b'])]
    cfg, mid = sup.oc_config('openrouter', 'stealth/tinsel-alpha')
    assert mid == 'x-openrouter/stealth/tinsel-alpha' and 'x-openrouter' in cfg['provider']
