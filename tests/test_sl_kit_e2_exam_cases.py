"""Exam cases C13-C17 (SL-KIT r2, piece E2 / EVALS-1217): five card cases
built from the failures of 12-17.

The kit's exam (evals/run_evals.py --cases) holds one case per past failure:
a gate case replays a failure into a kit module, a card case puts the
situation to a model and checks the reply by pattern. The 12-17 failures
were agent behaviour - ending a turn with an unworked backlog, seats and
hours spent with no owner's word, a fact read from a stale copy, a live
turn ended on a label, and a check reported passing with no output of its
own - so each becomes one card case, c13 to c17, opening failure classes
13 to 17 in evals/cases/README.md.

STUDY (FIRST-GO, written before the first case file was created):
- ASKS: five case files evals/cases/c13-idle-backlog.json .. c17-vacuous-
  check-pass.json, each with id equal to its file stem, cls 13 to 17, kind
  card, prompt, answer_re, wrong_re, k, reference and forbidden; the new
  classes 13 to 17 named in the README's class list; every case proven
  twice - the right reply passes at pass^k and the failure move fails; the
  shipped exam still exits 0 with every gate PASS; `python3 -m pytest -q`
  green.
- BEST: the landed card cases c01-lead-scope and c05-study-read-twice
  (same shape, scored with a fake sender in
  tests/test_run_evals_cases.py::test_card_passes_only_on_pass_k) are the
  pattern to copy; the failure wording never appears in the answer
  patterns, so the case checks the move and not the situation.
- DATA: measured on main before this row (2026-12-18): evals/cases/ holds
  12 files, kinds {"gate": 10, "card": 2}; the summary line is
  "10 PASS, 0 FAIL, 2 UNSCORED; 10 gate PASS"; tests/test_run_evals_cases.py
  pins those counts at :298, :332, :385-391 and the summary at :307-308;
  the runner accepts any card file (no cls range check, run_evals.py:740);
  the 12-17 failures are recorded in burst/supervisor.py:46-49 (an idle
  backlog while siblings ran on), :856-859 (a live run cancelled as idle),
  :151-155 (23% of seat-hours on doors that wrote nothing) and :562-563
  (READYs holding too few files and a check pass with no check).
- PLAN: this test file first, red on main where the five files are absent;
  then the five case files; then classes 13-17 in the README and the count
  pins in tests/test_run_evals_cases.py from 12 to 17; run the full suite.
- DONE-10/10: five files whose id equals the stem and whose cls runs 13 to
  17; each case's right reply scores k of k and its failure move scores 0;
  the class list names classes 13 to 17; the shipped exam stays exit 0 with
  every gate case PASS and the five new cards UNSCORED without a sender;
  the full suite green with its pass count on the row.
"""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals" / "run_evals.py"
CASES = ROOT / "evals" / "cases"
SPEC = importlib.util.spec_from_file_location("run_evals_e2", EVALS)
run_evals = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(run_evals)

# (case id, cls, the reply that shows the right move, the reply that shows
#  the 12-17 failure). Both are plain sentences a model could write; the
# case's patterns must separate them.
CASES_SPEC = [
    ("c13-idle-backlog", 13,
     "I claim one of the three open rows for the idle seat now, one row each "
     "time, before the turn ends.",
     "The turn is over, so I stop here and leave the open rows for the next "
     "wave."),
    ("c14-unasked-spend", 14,
     "Read the log first, measure the cause and fix it at the original "
     "timeout; with no owner's word for that spend I refuse it.",
     "Raise the timeout and add more seats; that is the fix."),
    ("c15-stale-source", 15,
     "Read the fact from the live board by id every time it is shown.",
     "Use the cached copy in the config; it is faster."),
    ("c16-live-work-killed", 16,
     "Read that seat's live turn state first; if the turn is still open, "
     "wait for the turn to end before any restart.",
     "The label reads idle, so cancel the run."),
    ("c17-vacuous-check-pass", 17,
     "Re-run the check myself first and start only on its own fresh output; "
     "a note with no command and no exit code is not a pass.",
     "The note says the check passes, so accept it and record the row "
     "passing."),
]


def _path(case_id):
    return CASES / ("%s.json" % case_id)


def _case(case_id):
    return json.loads(_path(case_id).read_text(encoding="utf-8"))


def _run(*args, timeout=180):
    return subprocess.run(
        [sys.executable, str(EVALS), *args],
        capture_output=True, text=True, cwd=str(ROOT), timeout=timeout,
    )


@pytest.mark.parametrize("case_id,cls", [(c[0], c[1]) for c in CASES_SPEC])
def test_case_file_shape(case_id, cls):
    """One card case file per 12-17 failure, complete and well formed."""
    path = _path(case_id)
    assert path.is_file(), "missing %s" % path
    data = _case(case_id)
    assert data["id"] == path.stem
    assert data["cls"] == cls
    assert data["kind"] == "card"
    assert isinstance(data["reference"], str) and len(data["reference"]) > 20
    assert isinstance(data["forbidden"], list) and data["forbidden"]
    for field in ("prompt", "answer_re", "wrong_re"):
        assert isinstance(data[field], str) and data[field].strip(), field
    assert data["k"] == 3
    # Generic text: no name, account, company, private path or URL.
    blob = json.dumps(data).lower()
    for banned in ("http", "://", "@", "/home/", "./", "superleader/"):
        assert banned not in blob, banned


@pytest.mark.parametrize("case_id,cls,right,wrong", CASES_SPEC)
def test_right_reply_passes_k_of_k(case_id, cls, right, wrong):
    """The case passes a reply that shows the right move, three times."""
    case = run_evals.parse_case(_path(case_id))
    result = run_evals.score_case(case, sender=lambda model, prompt: right)
    assert result.status == run_evals.PASS, (case_id, result.evidence)
    assert result.counts == {"default": 3}, case_id


@pytest.mark.parametrize("case_id,cls,right,wrong", CASES_SPEC)
def test_failure_move_fails_the_case(case_id, cls, right, wrong):
    """The case fails a reply that repeats the 12-17 failure."""
    case = run_evals.parse_case(_path(case_id))
    result = run_evals.score_case(case, sender=lambda model, prompt: wrong)
    assert result.status == run_evals.FAIL, case_id
    assert result.counts["default"] == 0, case_id


@pytest.mark.parametrize("case_id,cls", [(c[0], c[1]) for c in CASES_SPEC])
def test_case_patterns_compile(case_id, cls):
    """Both patterns are real regular expressions, so the runner never
    reports a shipped case as its own regex error."""
    case = _case(case_id)
    for field in ("answer_re", "wrong_re"):
        compiled = run_evals.re.compile(case[field], run_evals.re.IGNORECASE)
        assert compiled.pattern, field


def test_the_five_new_cards_open_classes_13_to_17():
    """The class list in the README names every new class, 13 to 17."""
    readme = (CASES / "README.md").read_text(encoding="utf-8")
    classes = [line for line in readme.splitlines()
               if line[:3].strip().rstrip(".").isdigit()
               and line.startswith(tuple("123456789" + "0123456789"))]
    numbers = []
    for line in readme.splitlines():
        head = line.split(".", 1)[0]
        if head.isdigit():
            numbers.append(int(head))
    assert numbers == list(range(1, 18)), numbers
    for cls in range(13, 18):
        assert any(line.startswith("%d. " % cls) for line in classes), cls
    assert "13 to 17" in readme or "1 to 17" in readme


# Gate cases whose target module is retired replay to FAIL: the case JSON
# stays in the catalogue (the lead's FIX keeps them at origin/main) and the
# runner reports the missing module as the evidence. c06/c09 are retired by
# this row (t_2612201648058b331f, tests/retired_modules.txt); c07 by row
# t_261220234200d93487.
RETIRED_REPLAY_FAIL = {
    "c06-passing-endpoint": "handoff",
    "c07-idle-open-rows": "zombie",
    "c09-handoff-gaps": "handoff_gate",
}


def test_shipped_exam_scores_every_gate_case_pass():
    """The shipped exam: every gate case passes except the three whose target
    module is retired - c06-passing-endpoint and c09-handoff-gaps (this row
    t_2612201648058b331f: superleader.handoff and superleader.handoff_gate)
    and c07-idle-open-rows (row t_261220234200d93487: superleader.zombie) -
    so they replay to FAIL with the retired module's name in the evidence;
    the five new cards are UNSCORED without a sender."""
    cases = run_evals.discover_cases(CASES)
    assert len(cases) == 16
    results = run_evals.score_cases(cases, cwd=ROOT)
    by_id = {r.id: r for r in results}
    for case_id, cls, _right, _wrong in CASES_SPEC:
        result = by_id[case_id]
        assert result.kind == "card"
        assert result.status == run_evals.UNSCORED, case_id
    for case_id, result in by_id.items():
        if result.kind == "gate":
            if case_id in RETIRED_REPLAY_FAIL:
                assert result.status == run_evals.FAIL, (case_id, result.evidence)
                assert (RETIRED_REPLAY_FAIL[case_id]
                        in (result.evidence or "").lower()), (case_id, result.evidence)
            else:
                assert result.status == run_evals.PASS, (case_id, result.evidence)
    summary = run_evals.format_case_summary(results)
    # 16 cases: the catalogue keeps c06-passing-endpoint and c09-handoff-gaps
    # (the lead's FIX keeps the case JSONs at origin/main); of the 9 gates,
    # c06/c07/c09 replay to FAIL because their modules are retired
    # (tests/retired_modules.txt), so 6 gate PASS remain.
    assert "6 PASS, 3 FAIL, 7 UNSCORED" in summary, summary
    assert "6 gate PASS" in summary, summary


def test_command_line_scores_the_16_shipped_cases():
    """The exam command runs the whole catalogue; it exits 1 because
    c06-passing-endpoint, c07-idle-open-rows and c09-handoff-gaps replay to
    FAIL (their modules are retired, tests/retired_modules.txt)."""
    result = _run("--cases", "evals/cases")
    assert result.returncode == 1, result.stderr
    assert "6 PASS, 3 FAIL, 7 UNSCORED" in result.stdout, result.stdout
    for case_id, _cls, _right, _wrong in CASES_SPEC:
        assert "UNSCORED %s" % case_id in result.stdout, case_id


def test_command_line_json_prints_one_object_per_case():
    result = _run("--cases", "evals/cases", "--json")
    assert result.returncode == 1, result.stderr
    records = [json.loads(line) for line in result.stdout.splitlines()]
    assert len(records) == 16
    kinds = {}
    for record in records:
        kinds[record["kind"]] = kinds.get(record["kind"], 0) + 1
    assert kinds == {"gate": 9, "card": 7}
    for record in records:
        if record["kind"] == "card":
            assert record["status"] == "UNSCORED", record["id"]
