"""GATES-LEDGER (engine 12-18, row t_261218023034dc85ca): the unlazy skill's GATES.md ledger never rides a runner's branch.

Measured 02:29Z 12-18: 8 burst/ branches ahead of main carried GATES.md (the unlazy skill writes it in the working directory,
SKILL.md:19), and burst_lander sent each back "changed files outside the brief's FILES: GATES.md" - a whole runner turn lost per row.
"""
import importlib.util
import os
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
GEN = dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@b4l.invalid', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@b4l.invalid')


def supervisor():
    spec = importlib.util.spec_from_file_location('supervisor', ROOT / 'burst' / 'supervisor.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def git(cwd, *args):
    p = subprocess.run(['git', *args], cwd=cwd, env=GEN, capture_output=True, text=True)
    assert p.returncode == 0, (args, p.stdout, p.stderr)
    return p.stdout


def branch_with_ledger(d):
    """a clone whose one agent commit carries the study and the agent's GATES.md (and a gates/ leaf), as the runners pushed them"""
    origin, seed, wt = (os.path.join(d, x) for x in ('origin.git', 'seed', 'wt'))
    git(d, 'init', '-q', '--bare', '-b', 'main', origin)
    git(d, 'clone', '-q', origin, seed)
    open(os.path.join(seed, 'a.txt'), 'w').write('a')
    git(seed, 'checkout', '-q', '-b', 'main')
    git(seed, 'add', '-A')
    git(seed, 'commit', '-q', '-m', 'a')
    git(seed, 'push', '-q', 'origin', 'main')
    git(d, 'clone', '-q', origin, wt)
    os.makedirs(os.path.join(wt, 'docs', 'research'))
    os.makedirs(os.path.join(wt, 'gates'))
    open(os.path.join(wt, 'docs', 'research', 'sl-q2.md'), 'w').write('# the study\n')
    open(os.path.join(wt, 'GATES.md'), 'w').write('- [x] G1 the study is written\n')
    open(os.path.join(wt, 'gates', 'leaf.md'), 'w').write('- [ ] G2\n')
    git(wt, 'add', '-f', '-A')
    git(wt, 'commit', '-q', '-m', 'agent turn')
    return wt


def test_drop_ledger_leaves_only_the_product_on_the_branch_and_the_ledger_on_disk():
    s = supervisor()
    with tempfile.TemporaryDirectory() as d:
        wt = branch_with_ledger(d)
        assert 'GATES.md' in git(wt, 'diff', '--name-only', 'origin/main..HEAD')      # what the lander saw
        gone = s.drop_ledger(wt, GEN)
        assert sorted(gone) == ['GATES.md', 'gates/leaf.md']
        assert git(wt, 'diff', '--name-only', 'origin/main..HEAD').split() == ['docs/research/sl-q2.md']
        assert os.path.isfile(os.path.join(wt, 'GATES.md')) and os.path.isfile(os.path.join(wt, 'gates', 'leaf.md'))
        assert git(wt, 'status', '--porcelain', '--untracked-files=all').strip() == '' or 'GATES.md' not in git(wt, 'diff', '--cached', '--name-only')
        assert s.drop_ledger(wt, GEN) == []                                           # a clean branch: nothing to do, no commit
        assert git(wt, 'rev-list', '--count', 'origin/main..HEAD').strip() == '2'


def test_a_branch_without_a_ledger_is_untouched():
    s = supervisor()
    with tempfile.TemporaryDirectory() as d:
        wt = branch_with_ledger(d)
        git(wt, 'reset', '-q', '--hard', 'origin/main')
        open(os.path.join(wt, 'b.txt'), 'w').write('b')
        git(wt, 'add', 'b.txt')
        git(wt, 'commit', '-q', '-m', 'b')
        head = git(wt, 'rev-parse', 'HEAD')
        assert s.drop_ledger(wt, GEN) == [] and git(wt, 'rev-parse', 'HEAD') == head


def test_the_repo_ignores_the_ledger_so_git_add_never_stages_it():
    text = (ROOT / '.gitignore').read_text(encoding='utf-8').splitlines()
    assert 'GATES.md' in text and 'gates/' in text
