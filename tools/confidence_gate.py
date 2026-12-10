"""confidence_gate.py - a seat's output is acted on only above the lead's confidence bar (fact 124, arXiv:2611.33394).

"Confidence scores for gated automation of large language models" (Alves & Vermeersch, 24 Nov 2026): an LLM may be
wrong with high confidence, so an agent's work is automated only where a MEASURED confidence says so, and the uncertain
rest is routed to a human. The paper's finding is specific: a confidence score head fitted to the model's hidden state
beats the prompted self-score, the log-probability average and an LLM-as-judge, and prompted scores "can appear well
calibrated yet lack the resolution needed for thresholding". So this gate never reads a seat's own opinion of itself: it
takes ONE number from a head the caller supplies - the score source is pluggable.

Three routes, from two thresholds the lead sets:

    score >= act_at                 act       the output is used as it is
    lead_below <= score < act_at    review    a paid helper reviews it before it is used
    score < lead_below              escalate  the lead decides: the uncertain tail is the lead's

No score (None) is never 'act': an output whose confidence was not measured is reviewed like a low one. A score outside
[0, 1] or a NaN is refused - a broken head must not become a route.

The lead's bar is set from data, not by feel: threshold_for(labelled, target) returns the LOWEST act_at whose acted-on
answers reach `target` accuracy, with the coverage it buys - the paper's "largest fraction of the workload at high
accuracy targets". decide() then runs that bar in production.

    python -X utf8 -B tools/confidence_gate.py --score 0.83
    python -X utf8 -B tools/confidence_gate.py --score 0.83 --thresholds lead.json
    python -X utf8 -B tools/confidence_gate.py --calibrate answers.json --target 0.95

The thresholds file is a JSON object {"act_at": 0.8, "lead_below": 0.5}; the calibrate file is a JSON list of
{"score": 0.9, "correct": true}. Pure stdlib. A gate, not a live edit.
"""
import argparse
import json
import math
import sys

__all__ = ['DEFAULTS', 'ROUTES', 'decide', 'threshold_for', 'thresholds']

DEFAULTS = {'act_at': 0.80, 'lead_below': 0.50}
ROUTES = ('act', 'review', 'escalate')


def _bands(act_at, lead_below):
    """the two thresholds as floats, refused unless 0 <= lead_below <= act_at <= 1"""
    try:
        a, l = float(act_at), float(lead_below)
    except (TypeError, ValueError):
        raise ValueError('a threshold is not a number: %r / %r' % (act_at, lead_below)) from None
    if not (math.isfinite(a) and math.isfinite(l)):
        raise ValueError('a threshold is not finite: %r / %r' % (act_at, lead_below))
    if not (0.0 <= l <= a <= 1.0):
        raise ValueError('thresholds must satisfy 0 <= lead_below <= act_at <= 1: %r / %r' % (lead_below, act_at))
    return a, l


def _score(value):
    """a confidence in [0, 1] as a float; None passes through as the caller's 'no score'"""
    if value is None:
        return None
    try:
        s = float(value)
    except (TypeError, ValueError):
        raise ValueError('the confidence score is not a number: %r' % (value,)) from None
    if not math.isfinite(s):
        raise ValueError('the confidence score is not finite: %r' % (value,))
    if not (0.0 <= s <= 1.0):
        raise ValueError('a confidence is a probability in [0, 1], got %r' % (value,))
    return s


def thresholds(path=None):
    """the lead's two thresholds: DEFAULTS, overridden by a JSON object with act_at and/or lead_below. A missing or
    malformed file, or thresholds out of order, is refused - a typo in the lead's file must not change every route."""
    out = dict(DEFAULTS)
    if path:
        try:
            with open(path, encoding='utf-8') as f:
                doc = json.load(f)
        except (OSError, ValueError) as e:
            raise ValueError('the thresholds file could not be read: %s' % e) from None
        if not isinstance(doc, dict):
            raise ValueError('the thresholds file must hold a JSON object, got %s' % type(doc).__name__)
        for key in DEFAULTS:
            if key in doc:
                out[key] = doc[key]
    _bands(out['act_at'], out['lead_below'])
    return out


def decide(score, act_at=DEFAULTS['act_at'], lead_below=DEFAULTS['lead_below']):
    """{'route', 'score', 'act_at', 'lead_below', 'why'} for one output's confidence score. 'act' only at or above
    act_at; a missing score is 'review', never 'act'."""
    a, l = _bands(act_at, lead_below)
    s = _score(score)
    if s is None:
        return {'route': 'review', 'score': None, 'act_at': a, 'lead_below': l,
                'why': 'no confidence score: reviewed, never acted on'}
    if s >= a:
        route, why = 'act', 'confidence %.3f >= act_at %.3f' % (s, a)
    elif s >= l:
        route, why = 'review', 'confidence %.3f in [%.3f, %.3f): a paid helper reviews it' % (s, l, a)
    else:
        route, why = 'escalate', 'confidence %.3f < lead_below %.3f: the lead decides' % (s, l)
    return {'route': route, 'score': s, 'act_at': a, 'lead_below': l, 'why': why}


def threshold_for(labelled, target=0.95):
    """the LOWEST act_at whose acted-on answers reach `target` accuracy, and the coverage it buys.
    `labelled` is [(score, correct)] - the head's answers on a labelled set. act_at is None when no threshold reaches
    the target. Walks the answers from the highest score down and keeps the last cut that still clears the bar, so the
    answer is the widest automation the target allows."""
    pairs = []
    for item in labelled or []:
        try:
            s, ok = item[0], item[1]
        except (TypeError, IndexError):
            raise ValueError('a labelled row is not (score, correct): %r' % (item,)) from None
        pairs.append((_score(s), bool(ok)))
    if not pairs:
        raise ValueError('threshold_for needs at least one labelled answer')
    try:
        t = float(target)
    except (TypeError, ValueError):
        raise ValueError('the target is not a number: %r' % (target,)) from None
    if not (0.0 < t <= 1.0):
        raise ValueError('the target accuracy must be in (0, 1]: %r' % (target,))
    pairs.sort(key=lambda p: p[0], reverse=True)
    n, correct, best = len(pairs), 0, None
    for i, (s, ok) in enumerate(pairs):
        correct += 1 if ok else 0
        seen = i + 1
        if i + 1 < n and pairs[i + 1][0] == s:
            continue                      # cut only where the score changes, so act_at is a real score
        acc = correct / seen
        if acc >= t and (best is None or seen > best[2]):
            best = (s, acc, seen)
    if best is None:
        return {'act_at': None, 'accuracy': None, 'coverage': 0.0, 'n': n, 'target': t}
    s, acc, seen = best
    return {'act_at': s, 'accuracy': acc, 'coverage': seen / n, 'n': n, 'target': t}


def main(argv=None):
    ap = argparse.ArgumentParser(description='confidence gate: act / review / escalate one output by its confidence.')
    ap.add_argument('--score', help='the confidence score in [0, 1] (from the head, never the seat self-report)')
    ap.add_argument('--act-at', type=float, default=None)
    ap.add_argument('--lead-below', type=float, default=None)
    ap.add_argument('--thresholds', help='a JSON file {"act_at": ..., "lead_below": ...}')
    ap.add_argument('--calibrate', help='a JSON list of {"score": ..., "correct": ...} to set act_at from data')
    ap.add_argument('--target', type=float, default=0.95, help='the accuracy target for --calibrate (default 0.95)')
    a = ap.parse_args(argv)
    if bool(a.score is not None) == bool(a.calibrate):
        ap.error('give exactly one of --score or --calibrate')
    try:
        t = thresholds(a.thresholds)
        if a.act_at is not None:
            t['act_at'] = a.act_at
        if a.lead_below is not None:
            t['lead_below'] = a.lead_below
        if a.calibrate:
            with open(a.calibrate, encoding='utf-8') as f:
                doc = json.load(f)
            if not isinstance(doc, list):
                raise ValueError('the calibrate file must hold a JSON list')
            for row in doc:
                if not isinstance(row, dict):
                    raise ValueError('the calibrate file must hold objects, got %s' % type(row).__name__)
            out = threshold_for([(row.get('score'), row.get('correct')) for row in doc], target=a.target)
            print(json.dumps(out, sort_keys=True))
            return 0
        d = decide(a.score, act_at=t['act_at'], lead_below=t['lead_below'])
    except (OSError, ValueError) as e:
        print('confidence_gate: %s' % e)
        return 2
    print('%s %s' % (d['route'].upper(), d['why']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
