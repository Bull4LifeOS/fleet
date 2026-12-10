#!/usr/bin/env python3
"""fleet_off.py - the OFF-BY-ORDER list, read by fleet_census.py and fleet_doctor.py (10-06).

Admin stops hosts and workflows on purpose (a GPU box paid for one day, a research job not on its repo any more).
Until now the census printed those workers STALE and the doctor printed the box FAIL, so an expected stop looked
exactly like a fault and the real faults disappeared into it. The order itself is DATA, next to ROSTER.json:

    compute/fleet_kit/OFF_BY_ORDER.json
    {"<host or workflow file>": {"reason": "<one line>", "since": "<ISO 8601>", "by": "admin",
                                 "workers": ["<worker name>", ...]}}

A key is a host id or a workflow file name and matches by NAME, case-insensitively, as a substring of the object's
own names - which is how a host id inside a goal title (`GPU box (engine_visual01, b4l-gpu-24h)`) is found, and it
covers every worker on that host. A WORKFLOW matches only the workers it lists: a job can be off for three of its six
workers while the others keep running. `workers` is also the only way to reach a worker whose title names neither: the
kernel keeper's title says `GPU box` and a GitHub researcher's says `GitHub`, and no goal title carries a workflow
file, so the census can only see a workflow's stop through this list.

Nothing is hardcoded here and nothing is guessed: no file, an unreadable file or a malformed one is an empty list, and
both tools then print exactly what they printed before (census screen and --json, doctor's every line).

    python tools/fleet_off.py --selftest
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'compute', 'fleet_kit', 'OFF_BY_ORDER.json')


def load(path=PATH):
    """the OFF list as {key: entry}; {} when the file is missing, unreadable or not an object."""
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
    except Exception:
        return {}
    return d if isinstance(d, dict) else {}


def workers_of(entry):
    """the entry's worker list as strings: a list, a scalar string read as one worker, an ABSENT key as [] (nothing to
    narrow by, so the key covers its whole object). A key that is there but holds anything else - a number, a bool,
    null, an object - is malformed and returns None, so a typo in the data can never WIDEN an order."""
    v = entry or {}
    if 'workers' not in v:
        return []
    w = v['workers']
    if isinstance(w, str):
        return [w]
    return [str(x) for x in w] if isinstance(w, list) else None


def match(off, keys=(), worker=None, owner=None):
    """(key, entry) of the OFF record covering this object, else (None, None).

    keys    the object's OWN names (a box's host, a box's name, a goal title, a fleet label). A key of 4 characters or
            more matches as a case-insensitive substring that does not run into a further name character, so a host id
            inside a goal title (`GPU box (engine_visual01, b4l-gpu-24h)`) is found and covers every worker on that
            host, while a key `LAB runner 1` cannot swallow `LAB runner 10`.
    owner   the name of what it belongs to, a workflow file. A key matching it covers the worker only when the entry
            names no workers or names this one - a workflow can be off for three of its six workers, and the workers
            next to it must keep being checked (10-06: a first cut marked the three live ones off as well).
    worker  the worker's own name: an entry may name it directly, for a title that carries neither host nor workflow.
            It is also masked out of `keys` case-insensitively, so a key that names worker A cannot cover A1..A9 by
            riding in their goal titles.
    """
    off = off if isinstance(off, dict) else {}
    ks = [re.sub(re.escape(str(worker)), ' ', str(x), flags=re.I) if worker else str(x) for x in keys if x]

    def key_in(k, xs):
        return len(str(k)) >= 4 and any(re.search(re.escape(str(k)) + r'(?![0-9A-Za-z_-])', str(x), re.I) for x in xs)

    for k, v in off.items():
        if isinstance(v, dict) and key_in(k, ks):
            return k, v
    if owner:
        for k, v in off.items():
            ws = workers_of(v) if isinstance(v, dict) else None
            if ws is not None and key_in(k, (owner,)) and (not ws or str(worker) in ws):
                return k, v
    if worker:
        for k, v in off.items():
            ws = workers_of(v) if isinstance(v, dict) else None
            if ws and str(worker) in ws:
                return k, v
    return None, None


def why(entry):
    """the one line both tools print after `OFF (by order: )`."""
    return (entry or {}).get('reason') or 'stopped on order'


def _selftest():
    off = {'b4l-gpu-24h': {'reason': 'box stopped', 'since': '2026-10-05T16:24Z', 'by': 'admin',
                           'workers': ['engine_kernel01']},
           'enginebunnies.yml': {'reason': 'workflow not active on its repo', 'workers': ['engine_research09']}}
    k, e = match(off, ('GPU box (engine_visual01, b4l-gpu-24h)', 'visual (GPU box)'), 'engine_visual01')
    assert k == 'b4l-gpu-24h' and why(e) == 'box stopped', (k, e)          # a host id inside the goal title
    k, e = match(off, ('GPU box b4l-gpu-24h', '136.80.145.115'))            # doctor's (host, box name)
    assert k == 'b4l-gpu-24h', k
    assert match(off, ('KERNEL (engine_kernel01, GPU box)', 'kernel (GPU box)'), 'engine_kernel01')[0] == 'b4l-gpu-24h'
    assert match(off, ('RESEARCH (engine_research09, GitHub)',), 'engine_research09')[0] == 'enginebunnies.yml'
    assert match(off, ('enginelab.yml',), 'engine_lab01') == (None, None)  # a live worker is never off
    assert match(off, ('b4l-agents', 'gcp b4l-agents'), 'engine_research01') == (None, None)
    assert match(None, ('b4l-gpu-24h',), 'engine_visual01') == (None, None) and match({}, ('x',)) == (None, None)
    assert match({'x': 'not a dict'}, ('x',)) == (None, None) and match({'ab': {}}, ('abz',)) == (None, None)
    assert why({}) == 'stopped on order'
    assert match({'': {'reason': 'r'}}, ('',)) == (None, None) and match({'engine_lab13': {'reason': 'r'}},
           ('LAB (engine_lab130, lab runner 21)',), 'engine_lab130') == (None, None)   # A must not swallow A1..A9
    assert match({'LAB runner 1': {'reason': 'r'}}, ('LAB runner 10',)) == (None, None)  # nor 1 swallow 10
    assert match({'LAB runner 1': {'reason': 'r'}}, ('LAB runner 1',))[0] == 'LAB runner 1'
    assert match({'engine_research09': {'reason': 'r', 'workers': 'engine_research09'}}, (),
                 'engine_research09', 'enginebunnies.yml')[0] == 'engine_research09'    # a scalar workers list
    # a workflow entry covers only the workers it lists: its live neighbours stay checked (10-06)
    assert match(off, ('RESEARCH (engine_research06, GitHub)',), 'engine_research06', 'enginebunnies.yml') == (None, None)
    assert match(off, ('RESEARCH (engine_research09, GitHub)',), 'engine_research09', 'enginebunnies.yml')[0] == 'enginebunnies.yml'
    assert match(off, ('enginebunnies.yml',))[0] == 'enginebunnies.yml'           # the workflow row itself
    assert match(off, (), None, 'enginebunnies.yml') == (None, None)              # ... never an unnamed worker
    assert match({'enginelab.yml': {'reason': 'r'}}, (), 'engine_lab01', 'enginelab.yml')[0] == 'enginelab.yml'
    for junk in (5, 5.5, True, None, {'x': 1}, [1, 2], ''):   # a malformed workers value fails OPEN: no OFF, no raise
        bad_off = {'enginebunnies.yml': {'reason': 'r', 'workers': junk}}
        assert match(bad_off, ('RESEARCH (engine_research06, GitHub)',), 'engine_research06',
                     'enginebunnies.yml') == (None, None), junk
        assert match({'enginebunnies.yml': {'reason': 'r', 'workers': junk}}, ('enginebunnies.yml',))[0] == 'enginebunnies.yml'
    assert match({'engine_lab1': {'reason': 'r'}}, ('LAB (ENGINE_LAB12, lab runner 2)',), 'engine_lab12') == (None, None)
    bad = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'no_such_off_list.json')
    assert load(bad) == {} and load(__file__) == {}                        # missing and malformed are both empty
    assert isinstance(load(), dict)
    for k, v in load().items():                                       # the shipped file, when this copy has one
        assert isinstance(v, dict) and isinstance(v.get('reason', ''), str), k
    print('fleet_off selftest OK')
    return 0


if __name__ == '__main__':
    sys.exit(_selftest() if '--selftest' in sys.argv else 0)
