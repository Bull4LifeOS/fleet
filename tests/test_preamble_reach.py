"""REACH-1: every burst seat's assembled prompt carries the current kit preamble, hash-equal.

STUDY (FIRST-GO, before the first code edit):
- ASKS: prove by hash, per seat git1..git50, that the assembled burst worker
  prompt equals the generator preamble, or name the exact step that drops it.
  The brief's CHECK paths (tools/test_kit_preamble.py,
  tools/test_preamble_reach.py, tools/preamble_reach_report.py) do not exist
  in this tree; the in-tree phone proof is tests/test_kit_preamble_prompt.py
  (untouched here). pytest.ini collects only tests/, so a tools/ test would
  silently never run.
- BEST: reuse the assembly the workflow actually runs --
  burst/supervisor.py kit_text/prompt_for/agent_numbers -- and sha256-compare
  each prompt's preamble prefix against kit_text's own output. Never copy the
  generator text by hand (it changes under SL-A without breaking this proof).
- DATA: PER_RUNNER=10 (burst/supervisor.py:40); agent_numbers runners 1..5 ->
  git1..git50 (burst/supervisor.py:55-57); workflow runner lines
  .github/workflows/superleader_burst.yml:91,148,205,262,319. Live probe
  before edits: kit sha256 fe48fb08b8aabcddad90f28d1aec9dc20030c0c1fb8619c88ef467b70b3061f7,
  50/50 prompts start with kit + blank line. The only dropping step is the
  if-kit guard at burst/supervisor.py:195-197 fed by kit_text (183-189):
  a missing/empty kit file returns '' and the preamble is silently dropped.
- PLAN: this file only. Helpers load the supervisor by path, hash per seat,
  report missing seats with the dropping step, and list the workflow runner
  lines; __main__ prints the per-seat report (the brief's report script,
  folded in so no second file is needed). Tests: all-50 hash match, prefix
  shape, missing-kit naming, workflow coverage.
- DONE-10/10: tests/test_kit_preamble_prompt.py still green and untouched;
  this file green under pytest and as a script printing 50/50 hash-matched
  (or each missing seat + dropping step); full suite green; diff is this
  one file only.

Lander FIX (round 3: changed files outside the brief's FILES were
tools/preamble_reach_report.py and tools/test_preamble_reach.py): this
brief carries no FILES: heading the house parser can read
(superleader/files_disjoint.py:284-286 returns [] without one), and the
tools/ paths are not collected by pytest here. Per the same pattern as the
landed audit rows (e.g. 4916c2f, one test file only), this branch changes
this single tests/ file; the report is its __main__, and adding a workflow
step is printed by the report, not edited in (SL-A owns the workflow).
"""
import hashlib
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SUP = os.path.join(ROOT, 'burst', 'supervisor.py')
WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'superleader_burst.yml')
ROW = {'id': 't_reach_probe', 'title': 'preamble reach probe'}
DROPPING_STEP = ('burst/supervisor.py:195-197 (prompt_for prepends the kit only under its '
                 'if-kit guard; kit_text at burst/supervisor.py:183-189 returns empty for a '
                 'missing/unreadable/empty kit file)')


def load_supervisor():
    """Load burst/supervisor.py by path (burst/ is not a package), as tests/test_kit_preamble_prompt.py does."""
    spec = importlib.util.spec_from_file_location('burst_supervisor_reach', SUP)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sha256(text):
    """sha256 hex of one string; the hash compared per seat."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def generator_text(m=None, kit_path=None):
    """Current preamble, read through the supervisor's own kit_text (never copied by hand)."""
    m = m or load_supervisor()
    return m.kit_text(kit_path or os.path.join(m.HERE, 'KIT_PREAMBLE.txt'))


def seat_names(m):
    """git1..git50 via the supervisor's own runner map (runners 1..5, PER_RUNNER seats each)."""
    return ['git%d' % n for r in range(1, 6) for n in m.agent_numbers(r, m.PER_RUNNER)]


def reach_report(m=None, kit_path=None):
    """Per-seat verdicts: does prompt_for's prompt carry the current generator text, hash for hash?

    Returns seats, matched count, missing seat names, the sha256 of each
    matched prompt prefix (empty for missing), the generator sha256, and the
    dropping step that would lose the preamble.
    """
    m = m or load_supervisor()
    kit = generator_text(m, kit_path)
    hashes, missing = {}, []
    for name in seat_names(m):
        prompt = m.prompt_for(name, ROW, 'preamble reach probe', kit_path=kit_path) if kit_path \
            else m.prompt_for(name, ROW, 'preamble reach probe')
        if kit and prompt.startswith(kit + '\n\n'):
            hashes[name] = sha256(prompt[:len(kit)])
        else:
            hashes[name] = ''
            missing.append(name)
    return {'seats': seat_names(m), 'hashes': hashes, 'missing': missing,
            'matched': len(hashes) - len(missing), 'generator_sha256': sha256(kit),
            'dropping_step': DROPPING_STEP}


def workflow_runner_steps(path=WORKFLOW):
    """(line number, runner) for each workflow line that runs the supervisor for one runner."""
    steps = []
    with open(path, encoding='utf-8') as f:
        for ln, line in enumerate(f, 1):
            if 'burst/supervisor.py --runner' in line:
                steps.append((ln, int(line.split('--runner')[1].split()[0])))
    return steps


def main():
    """Print the per-seat report (the brief's report output) and the workflow step that would run it."""
    rep = reach_report()
    for name in rep['seats']:
        if rep['hashes'][name]:
            print('%s HASH-MATCH %s' % (name, rep['hashes'][name]))
        else:
            print('%s MISSING drops at %s' % (name, rep['dropping_step']))
    print('%d/50 seats hash-matched (generator sha256 %s)' % (rep['matched'], rep['generator_sha256']))
    print('workflow steps that assemble the burst prompts:')
    with open(WORKFLOW, encoding='utf-8') as f:
        lines = f.readlines()
    for ln, runner in workflow_runner_steps():
        print('  .github/workflows/superleader_burst.yml:%d: %s' % (ln, lines[ln - 1].strip()))
    print('step that would run this report in superleader_burst.yml (printed only; SL-A owns that file):')
    print('      - name: REACH-1 preamble reach')
    print('        run: python3 tests/test_preamble_reach.py')
    return 0 if rep['matched'] == 50 else 1


def test_all_50_seats_hash_match_the_generator():
    rep = reach_report()
    assert rep['seats'] == ['git%d' % n for n in range(1, 51)]
    assert rep['matched'] == 50
    assert rep['missing'] == []
    assert set(rep['hashes'].values()) == {rep['generator_sha256']}


def test_each_prompt_prefix_is_kit_plus_blank_line():
    m = load_supervisor()
    kit = generator_text(m)
    assert kit
    for name in reach_report(m)['seats']:
        prompt = m.prompt_for(name, ROW, 'the brief')
        assert prompt.startswith(kit + '\n\n'), name
        assert sha256(prompt[:len(kit)]) == sha256(kit), name


def test_missing_kit_file_names_the_dropping_step(tmp_path):
    rep = reach_report(kit_path=str(tmp_path / 'no-kit.txt'))
    assert rep['matched'] == 0
    assert rep['missing'] == rep['seats']
    assert 'burst/supervisor.py' in rep['dropping_step']
    assert 'kit_text' in rep['dropping_step']


def test_workflow_runner_lines_cover_runners_1_to_5():
    steps = workflow_runner_steps()
    assert [n for _ln, n in steps] == [1, 2, 3, 4, 5]
    for ln, _n in steps:
        assert 1 <= ln <= 400


if __name__ == '__main__':
    raise SystemExit(main())
