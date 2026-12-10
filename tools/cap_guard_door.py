#!/usr/bin/env python
"""cap_guard_door.py - CAP-GUARD-DOOR (engine_helper 12-09, row t_26120916024589a766, kit case C10).

The failure (12-07): "a stuck turn now opens a fresh session" shipped as a fix, and a daily cap was invented under a stealth model. Both
were an agent's own guard, written with no admin message behind it and no test that fails without it. Rule 0.4 (B4L_RULES.md): a rule that
quotes no admin message is an agent's draft; a blocking hook carries the Rule 0 line and a selftest. Nothing checked a NEW cap or hook when
it was added. This is that check, run by tools/ready_post.py next to READ-WHY, before any step runs.

What it refuses: a branch whose diff ADDS
  (1) a constant named *CAP*, *LIMIT* or *MAX_PER_DAY* in routing code (a router, dispatcher, budget, door, quota, seat or free-fleet file), or
  (2) a hook file (a new file under a hooks/ folder),
unless the branch also carries both
  (a) a commit-message line  ADMIN-QUOTE: <YYYY-MM-DD or MM-DD> "<the admin's own words, 8+ characters>"   and
  (b) a test that names it: a test_*.py file in the same diff that mentions the constant (or the hook's file stem), or, for a hook, a
      selftest in the hook itself and the Rule 0 line in its refusal.
A constant that only keeps a value that already existed (a rename, a moved line) is not an addition: the line must be new in the diff.
The refusal names what is missing and says what to do. It is a READY refusal, never a lock: add the two lines and post again.

    python tools/cap_guard_door.py --diff FILE [--msgs FILE]    judge a unified diff (a replay; the kit exam's L1 case C10 uses it)
    python tools/cap_guard_door.py --selftest
Exit 0 = nothing to say, 1 = refused (the text is printed), 2 = bad use.
"""
import os
import re
import subprocess
import sys

CAP_NAME = re.compile(r'^\+\s*([A-Z0-9_]*(?:CAP|LIMIT)[A-Z0-9_]*|[A-Z0-9_]*MAX_PER_DAY[A-Z0-9_]*)\s*(?::[^=]+)?=(?!=)\s*(?![rRbBuUfF]{0,2}[\'"]|re\.\w+\(|[\[{]|(?:frozenset|set|tuple|list|dict)\()\S')
ROUTING = re.compile(r'(^|/)[^/]*(rout|dispatch|budget|door|quota|seat|fleet|free_)[^/]*\.(py|ps1|cjs|js)$', re.I)
HOOK_PATH = re.compile(r'(^|/)hooks?/[^/]+\.(py|cjs|js|sh|ps1)$')
TEST_PATH = re.compile(r'(^|/)(test_[^/]*\.py|[^/]*_test\.py)$')
QUOTE = re.compile(r'^\s*ADMIN-QUOTE:\s*(?:\d{4}-)?\d{2}-\d{2}\s+["“\'](.{8,}?)["”\']\s*$', re.M)
RULE0 = ('Rule 0 (the admin 11-06): this check is guidance, not a wall. A cap or a hook with no admin message behind it is an agent\'s draft '
         '(Rule 0.4): do not ship it as a block - measure the cause instead (Rule 2.4), or quote the admin and add the test that fails without '
         'it, then post again.')


def parse_diff(diff):
    """-> ({path: [(name, text)] of the added CAP/LIMIT constants}, {path: added lines joined}, [added paths]) from a unified diff"""
    caps, added_text, new_files = {}, {}, []
    path = None
    for line in (diff or '').splitlines():
        if line.startswith('diff --git '):
            m = re.match(r'diff --git a/(.*?) b/(.*)$', line)
            path = m.group(2) if m else None
        elif line.startswith('new file mode'):
            if path:
                new_files.append(path)
        elif line.startswith('+++ '):
            tgt = line[4:].strip()
            if tgt.startswith('b/'):
                path = tgt[2:]
        elif line.startswith('+') and not line.startswith('+++') and path:
            added_text.setdefault(path, []).append(line[1:])
            m = CAP_NAME.match(line)
            if m:
                caps.setdefault(path, []).append((m.group(1), line[1:].strip()[:100]))
    return caps, {p: '\n'.join(v) for p, v in added_text.items()}, new_files


def problems(diff, msgs='', read_file=None):
    """the refusal lines ([] when the diff may go): each names the added cap or hook and what is missing"""
    caps, added, new_files = parse_diff(diff)
    quoted = bool(QUOTE.search(msgs or ''))
    test_text = '\n'.join(t for p, t in added.items() if TEST_PATH.search(p))
    out = []
    for path, found in sorted(caps.items()):
        if TEST_PATH.search(path) or not ROUTING.search(path):
            continue
        for name, text in found:
            missing = []
            if not quoted:
                missing.append('no ADMIN-QUOTE line in a commit message')
            if not re.search(r'\b' + re.escape(name) + r'\b', test_text):
                missing.append('no test in this diff names %s' % name)
            if missing:
                out.append('%s adds %s (%s): %s' % (path, name, text, '; '.join(missing)))
    for path in sorted(set(new_files)):
        if not HOOK_PATH.search(path):
            continue
        stem = os.path.splitext(os.path.basename(path))[0]
        body = added.get(path) or (read_file(path) if read_file else '') or ''
        missing = []
        if not quoted:
            missing.append('no ADMIN-QUOTE line in a commit message')
        if 'Rule 0' not in body:
            missing.append('its refusal does not carry the Rule 0 line')
        if 'selftest' not in body.lower() and not re.search(re.escape(stem), test_text):
            missing.append('no selftest in it and no test in this diff names it')
        if missing:
            out.append('%s is a new hook: %s' % (path, '; '.join(missing)))
    return out


def refusal(lines):
    return ('refused (CAP-GUARD-DOOR, kit case C10): this branch adds a cap, limit or hook that quotes no admin message and carries no test that fails '
            'without it - the shape of the 12-07 invented guards:\n  ' + '\n  '.join(lines) + '\nAdd a commit-message line '
            'ADMIN-QUOTE: <date> "<the admin\'s words>" and a test that names the constant (red without it), then post again.\n' + RULE0)


def check_branch(wt, base='origin/master', sh_=None):
    """'' when the branch may be posted, else the refusal text. Never raises: a broken check costs a landing nothing."""
    def run(argv, cwd):
        r = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        return r.returncode, r.stdout
    sh_ = sh_ or run
    rc, mb = sh_(['git', 'merge-base', base, 'HEAD'], wt)
    mb = mb.strip()
    if rc != 0 or len(mb) != 40:
        return ''
    rc, diff = sh_(['git', 'diff', '-U0', '--no-renames', '--no-color', mb, 'HEAD'], wt)
    if rc != 0 or not diff.strip():
        return ''
    _, msgs = sh_(['git', 'log', mb + '..HEAD', '--format=%B'], wt)

    def read_file(p):
        return sh_(['git', 'show', 'HEAD:' + p], wt)[1]
    lines = problems(diff, msgs, read_file)
    return refusal(lines) if lines else ''


def selftest():
    n = [0]

    def ok(cond, what):
        assert cond, what
        n[0] += 1
        print('ok  ', what)
    cap_diff = ('diff --git a/tools/router_agents.py b/tools/router_agents.py\n--- a/tools/router_agents.py\n+++ b/tools/router_agents.py\n'
                '@@ -10,0 +11,2 @@\n+DAILY_CAP = 50  # a day cap for the free provider\n+PLAIN = 3\n')
    test_diff = ('diff --git a/tools/test_router_agents.py b/tools/test_router_agents.py\n--- a/tools/test_router_agents.py\n'
                 '+++ b/tools/test_router_agents.py\n@@ -1,0 +2,2 @@\n+def test_daily_cap_pins_the_quote():\n+    assert router_agents.DAILY_CAP == 50\n')
    quote = 'a daily cap\n\nADMIN-QUOTE: 12-07 "no more than 50 calls a day on the free provider"\n'
    r = problems(cap_diff)
    ok(len(r) == 1 and 'DAILY_CAP' in r[0] and 'ADMIN-QUOTE' in r[0] and 'no test' in r[0], 'a new cap with no quote and no test is named with both gaps')
    ok(problems(cap_diff + test_diff, quote) == [], 'quote and a test that names the constant: nothing to say')
    ok(len(problems(cap_diff + test_diff, 'no quote here')) == 1, 'a test alone is not enough: the quote is missing')
    ok(len(problems(cap_diff, quote)) == 1, 'a quote alone is not enough: the test is missing')
    ok(problems(cap_diff.replace('router_agents', 'plot_colors')) == [], 'a CAP in a file that is not routing code is left alone')
    ok(problems(cap_diff.replace('+DAILY_CAP = 50', ' DAILY_CAP = 50')) == [], 'a line that is not added (context) is not an addition')
    ok(problems(cap_diff.replace('DAILY_CAP', 'WINDOW_SIZE')) == [], 'a constant without CAP, LIMIT or MAX_PER_DAY in its name is not a cap')
    ok(len(problems(cap_diff.replace('DAILY_CAP = 50', 'MAX_PER_DAY: int = 4'))) == 1, 'MAX_PER_DAY with a type hint counts')
    hook = ('diff --git a/hooks/new_guard.py b/hooks/new_guard.py\nnew file mode 100644\n--- /dev/null\n+++ b/hooks/new_guard.py\n'
            '@@ -0,0 +1,2 @@\n+import sys\n+sys.exit(2)\n')
    hr = problems(hook)
    ok(len(hr) == 1 and 'new hook' in hr[0] and 'Rule 0' in hr[0] and 'selftest' in hr[0] and 'ADMIN-QUOTE' in hr[0], 'a new hook with no quote, no Rule 0 line and no selftest is named')
    good = hook.replace('+sys.exit(2)', '+sys.stderr.write("Rule 0 (the admin 11-06): guidance")\n+def selftest(): pass')
    ok(problems(good, quote) == [], 'a hook with the quote, the Rule 0 line and a selftest passes')
    ok('Rule 0' in refusal(r) and 'ADMIN-QUOTE' in refusal(r), 'the refusal carries the Rule 0 line and the way out')
    ok(check_branch('.', 'origin/master', lambda argv, cwd: (1, '')) == '', 'a failing git read is no refusal')
    print('cap_guard_door selftest PASS: %d' % n[0])
    return 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--diff' in argv:
        def arg(flag):
            return argv[argv.index(flag) + 1] if flag in argv and argv.index(flag) + 1 < len(argv) else ''
        with open(arg('--diff'), encoding='utf-8') as f:
            diff = f.read()
        msgs = ''
        if arg('--msgs'):
            with open(arg('--msgs'), encoding='utf-8') as f:
                msgs = f.read()
        lines = problems(diff, msgs)
        if lines:
            print(refusal(lines))
            return 1
        print('cap_guard_door: ok, no cap or hook without its quote and test')
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
