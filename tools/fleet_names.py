"""fleet_names.py - the ONE map of engine's fleet worker names (admin 10-04: "give your agents new name, correct name,
not this mass of names").

A worker's name says its ROLE, numbered within the role (two digits, three past 99):

  engine_labNN        lab runner R, slot i (0-5)  ->  NN = 6R + i + 1        (was engine_spacebunny 21+8R+i)
  engine_researchNN   01-05 = the GCP CPU box b4l-agents                     (was engine_cpu01-05)
                      06-11 = the GitHub research job                       (was engine_spacebunny13-18)
  engine_visualNN     01-03 = the GPU box b4l-gpu-24h                        (was engine_spacebunny133-135)

The switch: compute/fleet_kit/ROSTER.json "worker_names" is "old" or "new". Tools that MAKE names (goals, waves, the
doctor's roster) follow it; tools that READ names (lab_dispatch, census, doctor) accept both, so in-flight jobs with
the old names finish their rows. The workflows follow the repo variable B4L_NEW_NAMES (1 = new); the boxes follow
their unit names. Flip all three only after the hub admits the new names (site, command_center/server.py).

  python tools/fleet_names.py            the full map, old -> new
  python tools/fleet_names.py --selftest
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSTER = os.path.join(ROOT, 'compute', 'fleet_kit', 'ROSTER.json')

LAB_FIRST, LAB_STRIDE, LAB_SLOTS = 21, 8, 6           # old lab numbering: runner R hosts 21+8R .. 21+8R+7
RUNNER_A_OLD = range(13, 19)                          # engine_spacebunny13-18 -> engine_research06-11
GPU_OLD = range(133, 136)                             # engine_spacebunny133-135 -> engine_visual01-03
CPU_N = 5                                             # engine_cpu01-05 -> engine_research01-05
OLD_LAB_RUNNERS = 14                                  # lab runners 0-13 had old names; 14+ exist only as engine_labNN

NEW_RE = re.compile(r'^engine_(lab|research|visual|kernel)(\d{2,3})$')
OLD_RE = re.compile(r'^(?:engine_space)?bunny(\d+)$|^engine_cpu(\d+)$')
WORKER_RE = re.compile(NEW_RE.pattern + '|' + OLD_RE.pattern)   # every name a fleet tool must accept during the switch


_MODE = []


def mode():
    """'old' or 'new': which names the tools that make names should make (read once per process)"""
    if not _MODE:
        try:
            _MODE.append(json.load(open(ROSTER, encoding='utf-8')).get('worker_names', 'old'))
        except (OSError, ValueError):
            _MODE.append('old')
    return _MODE[0]


def fmt(role, n):
    return 'engine_%s%02d' % (role, n)


def lab_name(r, i, names=None):
    """the worker in slot i (0-5) of lab runner r"""
    if (names or mode()) == 'new':
        return fmt('lab', LAB_SLOTS * r + i + 1)
    return 'engine_spacebunny%d' % (LAB_FIRST + LAB_STRIDE * r + i)


def lab_runner(name):
    """(runner, slot) of a lab worker, either name form; None when it is not a lab worker"""
    m = NEW_RE.match(name or '')
    if m:
        if m.group(1) != 'lab':
            return None
        k = int(m.group(2)) - 1
        return k // LAB_SLOTS, k % LAB_SLOTS
    m = OLD_RE.match(name or '')
    if m and m.group(1):
        n = int(m.group(1))
        if n >= LAB_FIRST and n not in GPU_OLD:
            return (n - LAB_FIRST) // LAB_STRIDE, (n - LAB_FIRST) % LAB_STRIDE
    return None


def new_name(old):
    """the role name for an old name (a new name maps to itself); None when unknown"""
    if NEW_RE.match(old or ''):
        return old
    m = OLD_RE.match(old or '')
    if not m:
        return None
    if m.group(2):
        k = int(m.group(2))
        return fmt('research', k) if 1 <= k <= CPU_N else None
    n = int(m.group(1))
    if n in RUNNER_A_OLD:
        return fmt('research', CPU_N + 1 + n - RUNNER_A_OLD.start)
    if n in GPU_OLD:
        return fmt('visual', 1 + n - GPU_OLD.start)
    rs = lab_runner(old)
    if rs and rs[1] < LAB_SLOTS:
        return fmt('lab', LAB_SLOTS * rs[0] + rs[1] + 1)
    return None                                       # benched slots 6-7 have no new name: they never ran work


def old_name(new):
    """the old name for a role name (an old name maps to itself)"""
    if OLD_RE.match(new or ''):
        return new
    m = NEW_RE.match(new or '')
    if not m:
        return None
    role, k = m.group(1), int(m.group(2))
    if role == 'lab':
        if k > OLD_LAB_RUNNERS * LAB_SLOTS:            # runners 14+ came after the rename: no old name (14 would be 133)
            return None
        return 'engine_spacebunny%d' % (LAB_FIRST + LAB_STRIDE * ((k - 1) // LAB_SLOTS) + (k - 1) % LAB_SLOTS)
    if role == 'visual':
        return 'engine_spacebunny%d' % (GPU_OLD.start + k - 1) if k <= len(GPU_OLD) else None
    if k <= CPU_N:
        return 'engine_cpu%02d' % k
    j = k - CPU_N - 1
    return 'engine_spacebunny%d' % (RUNNER_A_OLD.start + j) if j < len(RUNNER_A_OLD) else None


def same(a, b):
    """True when two names are the same worker (old or new form)"""
    return a == b or (new_name(a) is not None and new_name(a) == new_name(b))


def full_map(lab_runners=range(14)):
    out = {'engine_cpu%02d' % k: fmt('research', k) for k in range(1, CPU_N + 1)}
    out.update({'engine_spacebunny%d' % n: new_name('engine_spacebunny%d' % n) for n in RUNNER_A_OLD})
    out.update({'engine_spacebunny%d' % n: new_name('engine_spacebunny%d' % n) for n in GPU_OLD})
    for r in lab_runners:
        for i in range(LAB_SLOTS):
            o = 'engine_spacebunny%d' % (LAB_FIRST + LAB_STRIDE * r + i)
            out[o] = new_name(o)
    return out


def selftest():
    ok = True

    def chk(cond, what):
        nonlocal ok
        ok &= bool(cond)
        print('%-60s %s' % (what, 'PASS' if cond else 'FAIL'))

    chk(new_name('engine_spacebunny21') == 'engine_lab01' and new_name('engine_spacebunny26') == 'engine_lab06',
        'lab runner 0 slots 0-5 -> engine_lab01-06')
    chk(new_name('engine_spacebunny29') == 'engine_lab07' and new_name('engine_spacebunny130') == 'engine_lab84',
        'runner 1 slot 0 -> lab07; runner 13 slot 5 -> lab84')
    chk(new_name('engine_spacebunny27') is None and new_name('engine_spacebunny28') is None, 'benched slots 6-7 have no new name')
    chk(new_name('engine_cpu03') == 'engine_research03' and new_name('engine_spacebunny13') == 'engine_research06'
        and new_name('engine_spacebunny18') == 'engine_research11', 'cpu01-05 -> research01-05; GitHub research job -> research06-11')
    chk(new_name('engine_spacebunny133') == 'engine_visual01' and new_name('engine_spacebunny135') == 'engine_visual03',
        'GPU box 133-135 -> visual01-03')
    m = full_map()
    chk(len(set(m.values())) == len(m) == 5 + 6 + 3 + 84, 'map is one-to-one over %d workers' % len(m))
    chk(all(old_name(v) == k for k, v in m.items()), 'old_name inverts new_name on the whole map')
    chk(lab_runner('engine_lab07') == (1, 0) and lab_runner('engine_spacebunny37') == (2, 0)
        and lab_runner('engine_spacebunny134') is None and lab_runner('engine_research06') is None, 'lab_runner reads both forms')
    chk(lab_name(13, 5, 'new') == 'engine_lab84' and lab_name(13, 5, 'old') == 'engine_spacebunny130', 'lab_name both modes')
    chk(all(WORKER_RE.match(x) for x in list(m) + list(m.values())) and not WORKER_RE.match('site_cpu01')
        and not WORKER_RE.match('engine_lab1') and WORKER_RE.match('engine_lab100'), 'WORKER_RE: both forms, 2-3 digits')
    chk(same('engine_cpu02', 'engine_research02') and not same('engine_cpu02', 'engine_research03'), 'same()')
    print('fleet_names selftest %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    print('mode: %s' % mode())
    for k, v in full_map().items():
        print('%-22s -> %s' % (k, v))
