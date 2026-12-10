#!/usr/bin/env python3
"""public_target.py - the fleet's runs go only to PUBLIC repositories (ENG-72, the lead's FIX of 2026-10-19 21:07Z).

GitHub Actions minutes are free on a public repository with the standard runners; on a private one they come out of
the account's monthly allowance (a Windows minute counts as two), and in October 2026 private runs drained one account's
allowance. So every tool of ours that starts a fleet, hunter, cluster or chain run asks here first: a target that is not
public (private, internal, or one GitHub will not describe) is refused in ONE sentence and nothing is dispatched.
The visibility is GitHub's own answer (`gh api repos/OWNER/NAME --jq .visibility`, once per process); no token is read
here (gh holds it), and a refusal names the repository without its owner. The app's own runner (tools/app_runner.py, a
person's own repository, private by choice and its cost said before the press) is not a fleet target and does not ask.

    from public_target import require_public     require_public('owner/name') -> None, or SystemExit with the sentence
    python tools/public_target.py OWNER/NAME ...  exit 0 when every one is public, 2 with the sentence for the first that is not
    python tools/public_target.py --selftest      the rule on planted answers (no network)

SUSPENDED-POOL (forge 11-14, on engine's word "an unreadable pool gets no dispatch"): a PUBLIC repository can still be
a pool that must not be dispatched to - xxxxxxxx/xxxxxxxxxxxxxxx answered 403 "Sorry. Your account was suspended" from
2026-11-13T23:55Z. So the same one gate also asks the fleet's own OFF list (compute/fleet_kit/OFF_BY_ORDER.json, through
tools/fleet_off.py): a pool switched off there is refused in one sentence, whoever asks.
"""
import hashlib
import math
import os
import subprocess
import sys

_SEEN = {}

# DISPATCH-LEDGER-2 (engine_helper2 12-07, forge's row t_261207031152ceb488): the dispatch caps (4 dispatches an hour, 80 jobs a day,
# 20 concurrent, 30 runner-hours: tools/fleet_offload.py dispatch_gate) belong to the fleet's own GitHub account and are kept in ONE
# door, fleet_offload's sh(). Every other tool that starts a workflow asks refusal() first, so a repository of that account is
# refused to a caller that does not say it IS that door (gated=True). A person's own repository (app_runner, user_runners) and
# another account's pool are not the caps' business. tools/test_dispatch_doors.py finds every dispatch site in the code and
# pins that each one has this door or says, in a table, whose account it bills.
CAPPED_OWNERS = ('Bull4LifeOS',)


def capped(repo):
    """True when repo belongs to an account whose dispatch caps are kept in fleet_offload (the owner, whatever its case;
    repo = 'owner/name' or a GitHub URL)"""
    r = (repo or '').replace('https://github.com/', '').replace('https://raw.githubusercontent.com/', '')
    return r.split('/')[0].lower() in [o.lower() for o in CAPPED_OWNERS]


def visibility(repo, token=''):
    """GitHub's word for the repository: 'public', 'private', 'internal', or 'unknown' when it will not say.

    token (RUNNER-GATE-TOKEN, engine 12-06): the caller's own token for that repository, handed to gh through its env
    for this one call, never printed or kept. gh's default login was a suspended account that answers 403 for every
    repository, so without it the live public runner repo read 'unknown' and every dispatch to it was refused. A token's
    answer is kept apart from the default login's answer and from every other token's (PT-SEEN-TOKEN-KEY: one memo slot per
    token digest, so the first tokened answer of a process is never served to a later token)."""
    key = repo if not token else '%s\x00%s' % (repo, hashlib.sha256(token.encode('utf-8')).hexdigest()[:16])   # one slot per token, never the value
    if key not in _SEEN:
        kw = {'env': dict(os.environ, GH_TOKEN=token)} if token else {}   # no token: the same call as before, kwarg for kwarg
        try:
            p = subprocess.run(['gh', 'api', 'repos/%s' % repo, '--jq', '.visibility'], capture_output=True, text=True,
                               encoding='utf-8', errors='replace', timeout=60, **kw)
        except (OSError, subprocess.TimeoutExpired):
            return 'unknown'                                  # transient: never memoized, the next call re-asks
        if p.returncode != 0:
            return 'unknown'                                  # transient (403/blip): never memoized
        _SEEN[key] = p.stdout.strip() or 'unknown'
    return _SEEN[key]


def pool_off(repo):
    """(key, entry) when this repository is a pool switched OFF BY ORDER, else (None, None).

    The switch is the one the fleet already keeps: compute/fleet_kit/OFF_BY_ORDER.json, read through tools/fleet_off.py.
    One file, so a pool that must get no dispatch (a suspended account, a deleted box) is switched off in ONE place."""
    if not repo:
        return (None, None)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import fleet_off
        return fleet_off.match(fleet_off.load(), keys=[repo])
    except Exception:                                    # a missing switch is not a reason to block every dispatch
        return (None, None)


def refusal(repo, vis=None, token='', gated=False):
    """'' when the repository is public and not off by order, else the one sentence that refuses a dispatch to it
    (token: the caller's token for the repository, see visibility; gated: the caller IS fleet_offload's own gate, which keeps
    the dispatch caps of the capped account - any other caller is refused a repository of that account, see CAPPED_OWNERS)"""
    k, e = pool_off(repo)
    if k:
        return ('%s is OFF BY ORDER (%s: %s), so nothing was dispatched.' %
                ((repo or '?').split('/')[-1] or '?', k, (e or {}).get('reason') or 'switched off'))
    if capped(repo) and not gated:
        return ('the dispatch caps of the account that owns %s are kept in fleet_offload only, so nothing was dispatched.'
                % ((repo or '?').split('/')[-1] or '?'))
    if vis is None or vis == '' or vis == 0 or (isinstance(vis, float) and math.isnan(vis)):
        v = visibility(repo, token)   # a missing verdict (None/blank/zero/NaN) is asked, never used as the answer
    else:
        v = vis
    if v == 'public':
        return ''
    return ('the fleet runs only on a public repository (Actions minutes are free there); %s is %s, so nothing was '
            'dispatched.' % ((repo or '?').split('/')[-1] or '?', v or 'unknown'))


def require_public(repo):
    why = refusal(repo)
    if why:
        raise SystemExit(why)


def selftest():
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print('  %s %s' % ('ok  ' if cond else 'FAIL', name))

    check('a public target passes', refusal('someone/fleet', 'public') == '')
    _SEEN.setdefault('someone/fleet', 'unknown')   # the '' verdict falls back to this planted answer
    for v in ('private', 'internal', 'unknown', ''):
        s = refusal('someone/fleet', v)
        check('a %s target is refused in one sentence' % (v or 'blank'), s.startswith('the fleet runs only on a public repository')
              and s.count('.') == 1 and s.endswith('nothing was dispatched.'))
    check('the sentence leaves the owner out', 'someone' not in refusal('someone/fleet', 'private'))
    _SEEN['planted/private-one'] = 'private'                 # a planted answer: require_public must stop on it
    try:
        require_public('planted/private-one')
        check('require_public stops a planted private target', False)
    except SystemExit as e:
        check('require_public stops a planted private target', 'private-one is private' in str(e.code))
    _SEEN['planted/public-one'] = 'public'
    try:
        require_public('planted/public-one')
        check('require_public lets a planted public target through', True)
    except SystemExit:
        check('require_public lets a planted public target through', False)
    print('selftest: %d of %d hold' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ['--selftest']:
        return selftest()
    if not argv:
        print('usage: public_target.py OWNER/NAME ...  (or --selftest)', file=sys.stderr)
        return 2
    for repo in argv:
        why = refusal(repo)
        if why:
            print(why, file=sys.stderr)
            return 2
        print('%s: public' % repo.split('/')[-1])
    return 0


if __name__ == '__main__':
    sys.exit(main())
