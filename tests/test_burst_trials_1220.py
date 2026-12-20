"""MODEL-TRIALS-REVIVE (engine 12-20, row t_26122019521485ab10): a seat named in burst/trials.json walks its untried model first.

No new model got real runner work for 36 days: every agent walked one shared chain whose unrated entries sat behind weaker rated ones.
The trial reorders only entries the money guard and the runner's keys already kept; it never adds a model.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'burst'))
import supervisor  # noqa: E402

E = [('google/a', 'google', 'a', ['k']), ('vercel/stealth/s', 'vercel', 'stealth/s', ['k']), ('nvidia/n', 'nvidia', 'n', ['k'])]


def test_trial_model_walks_first_then_the_chain():
    got = supervisor.trial_first(E, 'vercel/stealth/s')
    assert [e[0] for e in got] == ['vercel/stealth/s', 'google/a', 'nvidia/n']


def test_no_trial_or_unkept_model_changes_nothing():
    assert supervisor.trial_first(E, None) is E
    assert supervisor.trial_first(E, '') is E
    assert supervisor.trial_first(E, 'openrouter/paid/x') is E      # not free-listed or not keyed here: never added


def test_load_trials_reads_seats_and_survives_a_bad_file(tmp_path):
    p = tmp_path / 'trials.json'
    p.write_text(json.dumps({'why': 'w', 'seats': {'git1': 'vercel/stealth/s', 'git11': 7}}), encoding='utf-8')
    assert supervisor.load_trials(str(p)) == {'git1': 'vercel/stealth/s'}
    p.write_text('not json', encoding='utf-8')
    assert supervisor.load_trials(str(p)) == {}
    assert supervisor.load_trials(str(tmp_path / 'missing.json')) == {}


def test_every_trial_model_is_on_the_money_guard():
    trials = supervisor.load_trials()
    allowed = supervisor.free_models()
    assert all(m in allowed for m in trials.values()), trials
