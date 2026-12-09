"""Tests for evals/run_evals.py case support (runner side).

These exercise the gate/card case runner added to evals/run_evals.py. The kit's
own exam cases live under evals/cases/; this file adds no case files.
"""

import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals" / "run_evals.py"
SPEC = importlib.util.spec_from_file_location("run_evals", EVALS)
run_evals = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(run_evals)


def _run(*args):
    return subprocess.run(
        [sys.executable, str(EVALS), *args],
        capture_output=True, text=True, cwd=str(ROOT), timeout=120)


def _write_case(directory, data, name=None):
    name = name or (str(data.get("id", "case")) + ".json")
    path = Path(directory) / name
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


# --- gate: normalisation and pass/fail -------------------------------------


def test_gate_refuse_and_pass_reason(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "g", "cls": 1, "kind": "gate",
        "module": "superleader.brief_lint", "function": "lint",
        "input": {"args": ["x"]}, "expect": "refuse", "reason": "missing"})
    case = run_evals.parse_case(case_dir / "g.json")
    result = run_evals.score_case(case)
    assert result.status == run_evals.PASS

    _write_case(case_dir, {
        "id": "g2", "cls": 1, "kind": "gate",
        "module": "superleader.brief_lint", "function": "lint",
        "input": {"args": ["x"]}, "expect": "refuse", "reason": "zzzzz"},
        name="g2.json")
    result2 = run_evals.score_case(run_evals.parse_case(case_dir / "g2.json"))
    assert result2.status == run_evals.FAIL


def test_gate_missing_module_function_raising(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    for module, fn in [("superleader.no_such_module_xyz", "f"),
                       ("superleader.verify_gate", "no_such_fn_xyz")]:
        _write_case(case_dir, {
            "id": "m", "cls": 1, "kind": "gate",
            "module": module, "function": fn,
            "input": {"args": [[]]}, "expect": "pass"}, name="m.json")
        r = run_evals.score_case(run_evals.parse_case(case_dir / "m.json"))
        assert r.status == run_evals.FAIL and r.evidence

    import types, sys
    m = types.ModuleType("superleader._boom_test")
    def boom():
        raise ValueError("boom")
    m.f = boom
    sys.modules["superleader._boom_test"] = m
    _write_case(case_dir, {
        "id": "r", "cls": 1, "kind": "gate",
        "module": "superleader._boom_test", "function": "f",
        "input": {"args": []}, "expect": "pass"}, name="r.json")
    r = run_evals.score_case(run_evals.parse_case(case_dir / "r.json"))
    assert r.status == run_evals.FAIL and "boom" in r.evidence


def test_gate_return_shapes(tmp_path):
    import types, sys
    m = types.ModuleType("superleader._shapes_test")
    m.pair = lambda: ("refuse", "because")
    m.lst = lambda: ["problem"]
    m.boolean = lambda: True
    m.string = lambda: "bad"
    sys.modules["superleader._shapes_test"] = m
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    specs = [("pair", "refuse", "because"),
             ("lst", "refuse", "problem"),
             ("boolean", "pass", ""),
             ("string", "refuse", "bad")]
    for fn, expect, reason in specs:
        _write_case(case_dir, {
            "id": fn, "cls": 1, "kind": "gate",
            "module": "superleader._shapes_test", "function": fn,
            "input": {"args": []}, "expect": expect, "reason": reason},
            name=fn + ".json")
        r = run_evals.score_case(run_evals.parse_case(case_dir / (fn + ".json")))
        assert r.status == run_evals.PASS, (fn, r.status, r.evidence)


# --- card: pass^k, wrong_re, no sender, two models -------------------------


def test_card_all_good_pass(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "c", "cls": 2, "kind": "card",
        "prompt": "p", "answer_re": "right", "wrong_re": "wrong", "k": 3})
    case = run_evals.parse_case(case_dir / "c.json")
    res = run_evals.score_case(case, sender=lambda m, p: "right", models=["m1"])
    assert res.status == run_evals.PASS and res.counts["m1"] == 3


def test_card_k_minus_one_shows_two_of_three(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "c", "cls": 2, "kind": "card",
        "prompt": "p", "answer_re": "right", "wrong_re": "wrong", "k": 3})
    case = run_evals.parse_case(case_dir / "c.json")
    calls = {"n": 0}
    def sender(m, p):
        calls["n"] += 1
        return "right" if calls["n"] != 2 else "nope"
    res = run_evals.score_case(case, sender=sender, models=["model-a"])
    assert res.status == run_evals.FAIL
    assert "2/3" in run_evals.format_report([res])


def test_card_wrong_re_bad_even_if_answer_matches(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "c", "cls": 2, "kind": "card",
        "prompt": "p", "answer_re": "right", "wrong_re": "wrong", "k": 3})
    case = run_evals.parse_case(case_dir / "c.json")
    res = run_evals.score_case(case, sender=lambda m, p: "right and wrong",
                               models=["m"])
    assert res.status == run_evals.FAIL and res.counts["m"] == 0


def test_card_no_sender_unscored(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "c", "cls": 2, "kind": "card",
        "prompt": "p", "answer_re": "right", "wrong_re": "wrong", "k": 3})
    case = run_evals.parse_case(case_dir / "c.json")
    res = run_evals.score_case(case, sender=None, models=["m"])
    assert res.status == run_evals.UNSCORED


def test_card_two_models_reported_separately(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "c", "cls": 2, "kind": "card",
        "prompt": "p", "answer_re": "right", "wrong_re": "wrong", "k": 2})
    case = run_evals.parse_case(case_dir / "c.json")
    res = run_evals.score_case(
        case, sender=lambda m, p: "right" if m == "a" else "nope",
        models=["a", "b"])
    assert res.counts["a"] == 2 and res.counts["b"] == 0


# --- malformed case files ---------------------------------------------------


def test_malformed_missing_field_main_returns_2(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {"id": "bad", "cls": 1, "kind": "gate"})
    r = _run("--cases", str(case_dir))
    assert r.returncode == 2 and "bad.json" in r.stderr


def test_malformed_bad_regex_main_returns_2(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "badre", "cls": 1, "kind": "card",
        "prompt": "p", "answer_re": "[", "wrong_re": "x", "k": 2})
    r = _run("--cases", str(case_dir))
    assert r.returncode == 2 and "badre.json" in r.stderr


def test_malformed_unknown_kind_main_returns_2(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {"id": "badkind", "cls": 1, "kind": "nope"})
    r = _run("--cases", str(case_dir))
    assert r.returncode == 2 and "badkind.json" in r.stderr


def test_json_one_object_per_case(tmp_path):
    case_dir = tmp_path / "cases"
    case_dir.mkdir()
    _write_case(case_dir, {
        "id": "g", "cls": 1, "kind": "gate",
        "module": "superleader.brief_lint", "function": "lint",
        "input": {"args": ["x"]}, "expect": "refuse", "reason": "missing"})
    r = _run("--cases", str(case_dir), "--json")
    assert r.returncode == 0
    lines = r.stdout.splitlines()
    assert len(lines) == 1
    obj = json.loads(lines[0])
    assert obj["id"] == "g" and "counts" in obj


def test_old_scenario_flags_and_exit_codes(tmp_path):
    d = tmp_path / "scenarios"
    d.mkdir()
    r = _run("--dir", str(d))
    assert r.returncode == 2  # no scenarios
    # pass/fail unchanged
    pass_cmd = "%s -c \"import sys; sys.exit(0)\"" % __import__("shlex").quote(sys.executable)
    fail_cmd = "%s -c \"import sys; sys.exit(3)\"" % __import__("shlex").quote(sys.executable)
    (d / "01-a.md").write_text("# Scenario 01: a\n\n## Check\n\n`check:` %s\n" % pass_cmd)
    (d / "02-b.md").write_text("# Scenario 02: b\n\n## Check\n\n`check:` %s\n" % fail_cmd)
    r = _run("--dir", str(d), "--cwd", str(tmp_path))
    assert r.returncode == 1
    assert "0 PASS, 1 FAIL, 0 UNSCORED" in r.stdout or "1 PASS, 1 FAIL" in r.stdout