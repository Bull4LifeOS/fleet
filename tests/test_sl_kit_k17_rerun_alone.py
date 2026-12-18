"""K17 RERUN-ALONE: measure failed tests in fresh pytest processes.

RED-FIRST: fleet main has no ``landing_runner.rerun_alone``. The shared-state
case fails there and passes only after the isolated-rerun mechanism exists.
"""

import sys

import pytest

from superleader import landing_runner


def _runner():
    assert hasattr(landing_runner, "rerun_alone"), "K17 rerun_alone must exist"
    return landing_runner


def _result(runner, **overrides):
    fields = dict(
        passed=False, returncode=1, timed_out=False, stdout="", stderr="",
        failing_test=None, failing_tests=[], duration=0.25,
        command=[sys.executable, "-m", "pytest", "-q"], cwd=".",
    )
    fields.update(overrides)
    return runner.TestResult(**fields)


def _quiet_pytest(monkeypatch):
    monkeypatch.setenv("PYTEST_DISABLE_PLUGIN_AUTOLOAD", "1")
    monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)
    monkeypatch.delenv("PYTEST_PLUGINS", raising=False)


def _assert_measurement(outcome, verdict, count):
    assert outcome["verdict"] == verdict
    assert len(outcome["tests"]) == count
    assert outcome["extra_seconds"] == pytest.approx(
        sum(item["seconds"] for item in outcome["tests"]))
    for item in outcome["tests"]:
        assert isinstance(item["passed_alone"], bool)
        assert item["seconds"] >= 0.0


def test_red_first_shared_state_failure_passes_alone(tmp_path, monkeypatch):
    """Running the whole suite must not be treated as running one test alone."""
    runner = _runner()
    runner.reset_counters()
    _quiet_pytest(monkeypatch)
    repo = tmp_path / "shared-state"
    (repo / "tests").mkdir(parents=True)
    (repo / "pytest.ini").write_text("[pytest]\ntestpaths = tests\naddopts =\n")
    (repo / "tests" / "test_shared.py").write_text(
        "dirty = False\n\n"
        "def test_a_pollutes():\n"
        "    global dirty\n"
        "    dirty = True\n\n"
        "def test_b_requires_clean_state():\n"
        "    assert dirty is False\n"
    )
    nodeid = "tests/test_shared.py::test_b_requires_clean_state"

    suite = runner.run_tests(repo, timeout=30)
    assert suite.passed is False
    assert suite.failing_tests == [nodeid]

    outcome = runner.rerun_alone(suite, timeout=30)

    _assert_measurement(outcome, "pass-alone", 1)
    assert outcome["tests"][0]["nodeid"] == nodeid
    assert outcome["tests"][0]["passed_alone"] is True
    assert suite.passed is False, "measurement must not rewrite the suite result"
    assert runner.counters["reruns"] == 1
    assert runner.counters["pass_alone"] == 1
    assert runner.counters["extra_seconds"] == pytest.approx(
        outcome["extra_seconds"])


def test_red_first_always_failing_test_fails_alone(tmp_path, monkeypatch):
    """A deterministic failure must not be mislabeled as flaky."""
    runner = _runner()
    runner.reset_counters()
    _quiet_pytest(monkeypatch)
    repo = tmp_path / "always-fails"
    repo.mkdir()
    (repo / "test_failure.py").write_text("def test_failure():\n    assert False\n")
    nodeid = "test_failure.py::test_failure"

    suite = runner.run_tests(repo, timeout=30)
    assert suite.failing_tests == [nodeid]
    outcome = runner.rerun_alone(suite, timeout=30)

    _assert_measurement(outcome, "fails-alone", 1)
    assert outcome["tests"] == [{
        "nodeid": nodeid,
        "passed_alone": False,
        "seconds": outcome["tests"][0]["seconds"],
    }]
    assert runner.counters["reruns"] == 1
    assert runner.counters["fails_alone"] == 1


def test_each_named_failure_reruns_in_order_with_custom_command(tmp_path, monkeypatch):
    """One early isolated failure must not skip the remaining named tests."""
    runner = _runner()
    runner.reset_counters()
    output = "FAILED tests/test_a.py::test_a\nFAILED tests/test_b.py::test_b\n"
    suite = _result(runner, stdout=output, cwd=str(tmp_path))
    calls = []
    isolated = iter([
        _result(runner, passed=True, returncode=0, duration=0.25),
        _result(runner, passed=False, returncode=1, duration=0.5),
    ])

    def fake_run(worktree=None, *args, timeout=None, command=None, **kwargs):
        calls.append((worktree, timeout, command))
        return next(isolated)

    monkeypatch.setattr(runner, "run_tests", fake_run)
    outcome = runner.rerun_alone(
        suite, worktree=tmp_path, timeout=12, command=["python", "-m", "pytest"], limit=2)

    assert calls == [
        (tmp_path, 12, ["python", "-m", "pytest", "tests/test_a.py::test_a", "-q"]),
        (tmp_path, 12, ["python", "-m", "pytest", "tests/test_b.py::test_b", "-q"]),
    ]
    assert outcome["verdict"] == "fails-alone"
    assert [item["passed_alone"] for item in outcome["tests"]] == [True, False]
    assert [item["seconds"] for item in outcome["tests"]] == [0.25, 0.5]
    assert outcome["extra_seconds"] == 0.75
    assert runner.counters["reruns"] == 2
    assert runner.counters["fails_alone"] == 1


def test_default_rerun_uses_result_worktree_and_pytest_nodeid(tmp_path, monkeypatch):
    """The isolated run belongs in the failed suite's checkout, not the caller's cwd."""
    runner = _runner()
    runner.reset_counters()
    nodeid = "tests/test_default.py::test_default"
    suite = _result(runner, stdout="FAILED %s\n" % nodeid, cwd=str(tmp_path))
    calls = []

    def fake_run(worktree=None, *args, timeout=None, command=None, **kwargs):
        calls.append((worktree, timeout, command))
        return _result(runner, passed=True, returncode=0, duration=0.125)

    monkeypatch.setattr(runner, "run_tests", fake_run)
    outcome = runner.rerun_alone(suite)

    assert calls == [(
        str(tmp_path), None,
        [sys.executable, "-m", "pytest", nodeid, "-q"],
    )]
    _assert_measurement(outcome, "pass-alone", 1)


@pytest.mark.parametrize("suite_kwargs", [
    {},
    {"stdout": "FAILED tests/test_a.py::test_a\n", "timed_out": True},
])
def test_unknown_suite_conditions_do_not_rerun(suite_kwargs, monkeypatch):
    """No named test or a timed-out suite cannot support an isolated verdict."""
    runner = _runner()
    runner.reset_counters()
    suite = _result(runner, **suite_kwargs)

    def forbidden_run(*args, **kwargs):
        raise AssertionError("unknown suites must not be rerun")

    monkeypatch.setattr(runner, "run_tests", forbidden_run)
    outcome = runner.rerun_alone(suite)

    assert outcome == {"verdict": "unknown", "tests": [], "extra_seconds": 0.0}
    assert runner.counters["unknown"] == 1
    assert runner.counters["reruns"] == 0


def test_more_failures_than_limit_is_unknown_without_rerunning(monkeypatch):
    """A broad break must not be reported as a collection of flaky tests."""
    runner = _runner()
    runner.reset_counters()
    suite = _result(
        runner,
        stdout="FAILED tests/test_a.py::test_a\nFAILED tests/test_b.py::test_b\n",
    )
    monkeypatch.setattr(
        runner, "run_tests",
        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("unexpected rerun")),
    )

    outcome = runner.rerun_alone(suite, limit=1)

    assert outcome == {"verdict": "unknown", "tests": [], "extra_seconds": 0.0}
    assert runner.counters["unknown"] == 1
    assert runner.counters["reruns"] == 0


def test_counters_accumulate_extra_seconds_and_reset(monkeypatch):
    """Every isolated run and verdict contributes to the public measurements."""
    runner = _runner()
    runner.reset_counters()
    assert runner.counters == {
        "reruns": 0,
        "pass_alone": 0,
        "fails_alone": 0,
        "unknown": 0,
        "extra_seconds": 0.0,
    }
    suite = _result(runner, stdout="FAILED tests/test_a.py::test_a\n")
    monkeypatch.setattr(
        runner, "run_tests",
        lambda *args, **kwargs: _result(
            runner, passed=True, returncode=0, duration=0.375),
    )

    first = runner.rerun_alone(suite)
    second = runner.rerun_alone(suite)

    assert first["verdict"] == second["verdict"] == "pass-alone"
    assert runner.counters == {
        "reruns": 2,
        "pass_alone": 2,
        "fails_alone": 0,
        "unknown": 0,
        "extra_seconds": 0.75,
    }
    runner.reset_counters()
    assert runner.counters == {
        "reruns": 0,
        "pass_alone": 0,
        "fails_alone": 0,
        "unknown": 0,
        "extra_seconds": 0.0,
    }


def test_docstring_names_research_source_and_counters():
    """The porting reader needs the evidence and measurements at the function."""
    runner = _runner()
    doc = runner.rerun_alone.__doc__ or ""

    assert "docs/research/sl-q8.md" in doc
    assert "2026-11-30" in doc
    assert "re-run just the failed checks" in doc
    for name in ("reruns", "pass_alone", "fails_alone", "unknown", "extra_seconds"):
        assert name in doc
