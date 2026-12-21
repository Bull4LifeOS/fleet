"""Exam case c07: a turn ends idle while open rows exist.

This case replays evals/cases/c07-idle-open-rows.json. Its target module was
superleader.zombie (function gate), which is retired in this row
(tests/retired_modules.txt, row t_261220234200d93487): superleader/zombie.py
and tests/test_zombie.py are removed and the path is recorded. The live
harness's idle gate is not re-wired into burst/supervisor.py by this row
(the lead's FIX keeps burst/supervisor.py and the case JSON at origin/main),
so the case now replays to FAIL with the retired module's name in the
evidence. Re-wiring the gate into the live harness is a follow-up row; this
test pins the retirement so the case is not silently re-scored as passing
against a module that no longer exists. It uses the runner's normalisation.
"""

import importlib.util
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c07-idle-open-rows.json"
RETIRED_PATH = ROOT / "tests" / "retired_modules.txt"
EVALS = ROOT / "evals" / "run_evals.py"

_SPEC = importlib.util.spec_from_file_location("run_evals_c07", EVALS)
run_evals = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(run_evals)


def test_exam_c07_idle_open_rows_retired():
    case = json.loads(CASE_PATH.read_text(encoding="utf-8"))
    assert case["module"] == "zombie"
    assert case["function"] == "gate"

    # The retired module is recorded and really gone.
    retired = {ln.strip() for ln in RETIRED_PATH.read_text(encoding="utf-8").splitlines()
               if ln.strip() and not ln.lstrip().startswith("#")}
    assert "superleader/zombie.py" in retired
    assert not (ROOT / "superleader" / "zombie.py").exists()

    # Replay now fails because the target module is retired.
    decision, reason = run_evals.run_case(case, cwd=ROOT)
    assert decision == "fail", (decision, reason)
    assert "zombie" in reason.lower(), reason

    result = run_evals.score_case(case, cwd=ROOT)
    assert result.status == run_evals.FAIL, result.evidence
    assert result.evidence and "zombie" in result.evidence.lower(), result.evidence
