#!/usr/bin/env python3
"""answers_judge.py - run the rules the free fleet's answers carry as code (engine, 2026-10-31).

A research answer that includes a python block with `def fire(df):` is judged by tools/event_study.py (AST whitelist, volatility-matched null, holdout) on the
five coins: the verdict goes to the leader ledger the same minute, so a claim is measured without my time. Answers already judged are remembered.

    python tools/answers_judge.py [--coins xrp,ada,doge]       judge every new answer that carries a rule
    python tools/answers_judge.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}      # no console window on the admin's screen (the 10-30 storm rule)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ONE_THREAD = {'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1',
              'NUMBA_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1'}     # fleet_offload LOCAL_THREAD_ENV's set
STATE = os.path.expanduser('~/B4L/agents/engine/answers_judged.json')
LEDGER = os.path.expanduser('~/B4L/agents/engine/OPTIMIZATIONS.jsonl')
RULES = os.path.expanduser('~/B4L/agents/engine/rules')
JUDGED = os.path.expanduser('~/B4L/agents/engine/judged_rules.jsonl')       # every judged rule: the next cards say what already failed (the fleet learns from the judge)
BLOCK = re.compile(r'```(?:python|py)?\s*\n(.*?)```', re.S)


def rules_of(text):
    """the python blocks of an answer that define fire(df)"""
    return [b for b in BLOCK.findall(text or '') if re.search(r'def\s+fire\s*\(\s*df\s*\)', b)]


def one_line(code):
    """the idea of a rule in one line: its comment lines, else its code lines joined, 160 characters"""
    cm = [l.strip().lstrip('#').strip() for l in code.splitlines() if l.strip().startswith('#')]
    body = [l.strip() for l in code.splitlines() if l.strip() and not l.strip().startswith(('#', 'def ', 'import ', 'from '))]
    return (' '.join(cm) or ' ; '.join(body))[:160]


def split_answers(text):
    """{card id: answer text} from `fleet_queue answers --full` (lines start with 'SI000nnn [')"""
    out, cur = {}, None
    for ln in (text or '').splitlines():
        m = re.match(r'(SI\d{6}) \[', ln)
        if m:
            cur = m.group(1)
            out[cur] = ln + '\n'
        elif cur:
            out[cur] += ln + '\n'
    return out


def selftest():
    t = 'SI000060 [-] r3 PASS x: ANSWER\nMETHOD 1\n```python\ndef fire(df):\n    return df.close < 0\n```\nSI000061 [-] r3 PASS y: no code\n```text\nhello\n```\n'
    a = split_answers(t)
    assert set(a) == {'SI000060', 'SI000061'}
    assert len(rules_of(a['SI000060'])) == 1 and rules_of(a['SI000061']) == []
    assert one_line('def fire(df):\n    # deep wick on high volume\n    return df.close > 0') == 'deep wick on high volume'
    assert one_line('def fire(df):\n    return df.close < 0\n') == 'return df.close < 0'
    print('ANSWERS_JUDGE SELFTEST: 3 of 3')
    return 0


def judge_code(code, coins='xrp,ada,doge,near,ena', run=None, timeout=900, side='up'):
    """(verdict, result) for ONE fire(df) rule: the same event_study.py call main() makes, importable by another loop
    (tools/free_flow.py judges a closed free row's answer with this, never with a copy of the call). `side='down'`
    (JUDGE-SIDE, row t_26120304492050f4dc) adds --side down: the rule is a PAUSE hypothesis, passed when the fires'
    mean next-day return is significantly BELOW the null; the default up command is byte-identical to today's."""
    path = os.path.join(tempfile.mkdtemp(), 'rule.py')
    open(path, 'w', encoding='utf-8').write(code)
    cmd = [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'event_study.py'), path, '--coins', coins]
    if str(side or 'up').lower() == 'down':
        cmd += ['--side', 'down']
    # FLOW-JUDGE-TIMEOUT (engine_helper 11-20, row t_261120021552f37a3b): event_study runs every numeric pool on ONE thread
    # (the fleet's set) - at full numpy width the laptop's screens took ~12 of 16 cores (engine 11-19 23:5xZ)
    o = (run or subprocess.run)(cmd, capture_output=True, **NOWIN, text=True, encoding='utf-8',
                                errors='replace', timeout=timeout, env=dict(os.environ, **ONE_THREAD))
    res = (o.stdout or o.stderr).strip()
    # JUDGE-ERROR-IS-VOID (engine 12-03): a rule event_study could not run on enough coins is VOID, never a FAIL
    return ('PASS' if 'RULE PASSES' in res else 'VOID' if 'RULE VOID' in res else 'FAIL'), res


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    coins = argv[argv.index('--coins') + 1] if '--coins' in argv else 'xrp,ada,doge,near,ena'
    done = json.load(open(STATE)) if os.path.exists(STATE) else {}
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'answers', '--full'], capture_output=True, **NOWIN, text=True,
                       encoding='utf-8', errors='replace', timeout=240)
    n = 0
    save_only = '--save-only' in argv                    # X26: keep every rule's code (the judge's temp copy was lost); the engine gate judges them later
    os.makedirs(RULES, exist_ok=True)
    for cid, text in split_answers(r.stdout).items():
        if cid in done and not save_only:
            continue
        rs = rules_of(text)
        done[cid] = len(rs)
        for i, code in enumerate(rs):
            keep = os.path.join(RULES, '%s_%d.py' % (cid, i + 1))
            if not os.path.exists(keep):
                open(keep, 'w', encoding='utf-8').write(code)
            if save_only:
                n += 1
                continue
            path = os.path.join(tempfile.mkdtemp(), 'rule.py')
            open(path, 'w', encoding='utf-8').write(code)
            verdict, res = judge_code(code, coins)
            print('%s rule %d:\n%s' % (cid, i + 1, res[-900:]))
            open(JUDGED, 'a', encoding='utf-8').write(json.dumps({'card': cid, 'verdict': verdict, 'idea': one_line(code), 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')
            row ={'id': 'J%s_%d' % (cid[2:], i + 1), 'ts': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                   'what': '%s rule %d judged by event_study (fit z > 2 and holdout z > 1 on at least 3 coins to pass): %s' % (cid, i + 1, res[-500:].replace('\n', ' | ')), 'status': 'measured'}
            open(LEDGER, 'a', encoding='utf-8').write(json.dumps(row) + '\n')
            n += 1
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(done, open(STATE, 'w'))
    print('judged %d rule(s); %d answers seen' % (n, len(done)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
