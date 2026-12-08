"""Tests for evals/run_evals.py, the runner that scores the skill's scenarios.

Scenario files are written into a temp directory and scored for real: a check
command is run and its exit code decides, so the tests cover all four verdicts
(PASS, FAIL, UNSCORED, and a check that times out) plus the real scenarios the
kit ships, which carry no check and must come out UNSCORED rather than PASS.
Only subprocesses of the current interpreter are started; no network is used.
"""

import importlib.util
import json
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals" / "run_evals.py"
SPEC = importlib.util.spec_from_file_location("run_evals", EVALS)
run_evals = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(run_evals)

# A check command the runner can parse and this interpreter can run.
PASS_CMD = "%s -c \"import sys; sys.exit(0)\"" % shlex.quote(sys.executable)
FAIL_CMD = "%s -c \"import sys; sys.exit(3)\"" % shlex.quote(sys.executable)
NOISY_FAIL_CMD = (
    "%s -c \"import sys; print('boom'); sys.exit(3)\""
    % shlex.quote(sys.executable)
)
SLOW_CMD = "%s -c \"import time; time.sleep(30)\"" % shlex.quote(sys.executable)
MISSING_CMD = "definitely-not-a-real-command-xyz"


def _write_scenario(directory, filename, number, title, check=None,
                    section="Check"):
    """Write one scenario file; *check* is the ``check:`` value (None: none)."""
    lines = ["# Scenario %s: %s" % (number, title), "", "## Setup", "",
             "A situation the lead must act on.", "", "## %s" % section, ""]
    if check is not None:
        lines.append("`check:` %s" % check)
    lines.append("")
    path = Path(directory) / filename
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def _scenario_dir(tmp_path, name="scenarios"):
    path = tmp_path / name
    path.mkdir()
    return path


def _run(*args, cwd=ROOT, timeout=120):
    return subprocess.run(
        [sys.executable, str(EVALS), *args],
        capture_output=True, text=True, cwd=str(cwd), timeout=timeout,
    )


# --- parsing a scenario file -------------------------------------------------


def test_parse_reads_number_name_and_slug(tmp_path):
    path = _write_scenario(tmp_path, "07-same-correction-twice.md", "07",
                           "same correction twice")
    scenario = run_evals.parse_scenario(path)
    assert scenario.number == 7
    assert scenario.name == "same correction twice"
    assert scenario.slug == "07-same-correction-twice"
    assert scenario.path == path
    assert scenario.check is None
    assert scenario.has_check is False
    assert scenario.label == "07 same correction twice"


def test_parse_reads_check_command(tmp_path):
    path = _write_scenario(tmp_path, "01-alpha.md", "01", "alpha",
                           check="/bin/true")
    scenario = run_evals.parse_scenario(path)
    assert scenario.check == "/bin/true"
    assert scenario.has_check is True


def test_parse_strips_backticks_wrapped_command(tmp_path):
    path = _write_scenario(tmp_path, "01-alpha.md", "01", "alpha",
                           check="`/bin/true`")
    assert run_evals.parse_scenario(path).check == "/bin/true"


def test_parse_no_check_line_values_leave_no_check(tmp_path):
    variants = ["`check:`", "`check:` none",
                "`check:` none yet; a judge scores it", "`check:` n/a",
                "`check:` -", "`check:` tbd"]
    for index, line in enumerate(variants, start=1):
        path = tmp_path / ("%02d-x.md" % index)
        path.write_text(
            "# Scenario %02d: x\n\n## Check\n\n%s\n" % (index, line),
            encoding="utf-8")
        scenario = run_evals.parse_scenario(path)
        assert scenario.check is None, line
        assert scenario.has_check is False, line


def test_parse_ignores_check_mention_outside_the_check_section(tmp_path):
    path = tmp_path / "01-alpha.md"
    path.write_text(
        "# Scenario 01: alpha\n\n"
        "## Setup\n\n"
        "The lead reads `check:` /bin/true in a Setup line.\n\n"
        "## Check\n\n"
        "`check:` none yet; scored by reading the row and ledger\n",
        encoding="utf-8")
    assert run_evals.parse_scenario(path).check is None


def test_parse_uses_inline_check_when_no_check_section(tmp_path):
    path = tmp_path / "01-alpha.md"
    path.write_text(
        "# Scenario 01: alpha\n\n"
        "A scenario with no Check section, whose command sits on its own line:\n\n"
        "`check:` /bin/true\n",
        encoding="utf-8")
    assert run_evals.parse_scenario(path).check == "/bin/true"


def test_parse_ignores_a_checks_heading_and_a_checks_word(tmp_path):
    path = tmp_path / "01-alpha.md"
    path.write_text(
        "# Scenario 01: alpha\n\n"
        "## Checks\n\n"
        "checks: /bin/true is prose, not the check line\n",
        encoding="utf-8")
    assert run_evals.parse_scenario(path).check is None


def test_parse_name_falls_back_to_the_file_stem(tmp_path):
    path = tmp_path / "unnamed-scenario.md"
    path.write_text("## Setup\n\nNo scenario heading here.\n", encoding="utf-8")
    scenario = run_evals.parse_scenario(path)
    assert scenario.name == "unnamed-scenario"
    assert scenario.number is None
    assert scenario.label == "unnamed-scenario"


# --- discovering scenarios ---------------------------------------------------


def test_discover_sorts_numbered_first_then_by_name(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "09-zulu.md", "09", "zulu")
    _write_scenario(directory, "02-alpha.md", "02", "alpha")
    (directory / "unnumbered.md").write_text(
        "# Scenario: unnumbered\n", encoding="utf-8")
    (directory / "notes.txt").write_text("not a scenario\n", encoding="utf-8")

    scenarios = run_evals.discover_scenarios(directory)
    assert [s.name for s in scenarios] == ["alpha", "zulu", "unnumbered"]


def test_discover_missing_directory_is_empty(tmp_path):
    assert run_evals.discover_scenarios(tmp_path / "nope") == []


def test_default_dir_prefers_evals_scenarios(tmp_path):
    (tmp_path / "evals" / "scenarios").mkdir(parents=True)
    (tmp_path / "skills" / "superleader" / "evals" / "scenarios").mkdir(
        parents=True)
    chosen = run_evals.default_scenarios_dir(tmp_path)
    assert chosen == tmp_path / "evals" / "scenarios"


def test_default_dir_falls_back_to_the_kit_scenarios(tmp_path):
    shipped = tmp_path / "skills" / "superleader" / "evals" / "scenarios"
    shipped.mkdir(parents=True)
    assert run_evals.default_scenarios_dir(tmp_path) == shipped


# --- scoring a scenario ------------------------------------------------------


def test_score_pass_when_the_check_exits_zero(tmp_path):
    scenario = run_evals.parse_scenario(
        _write_scenario(tmp_path, "01-alpha.md", "01", "alpha",
                        check=PASS_CMD))
    result = run_evals.score_scenario(scenario, cwd=tmp_path)
    assert result.status == run_evals.PASS == "PASS"
    assert result.passed is True
    assert result.exit_code == 0
    assert result.seconds >= 0.0
    assert result.evidence is None
    assert result.command == PASS_CMD


def test_score_fail_records_exit_code_and_evidence(tmp_path):
    scenario = run_evals.parse_scenario(
        _write_scenario(tmp_path, "02-beta.md", "02", "beta",
                        check=NOISY_FAIL_CMD))
    result = run_evals.score_scenario(scenario, cwd=tmp_path)
    assert result.status == run_evals.FAIL == "FAIL"
    assert result.exit_code == 3
    assert result.evidence == "boom"
    assert result.passed is False


def test_score_unscored_has_no_exit_code_and_no_seconds(tmp_path):
    scenario = run_evals.parse_scenario(
        _write_scenario(tmp_path, "03-gamma.md", "03", "gamma",
                        check="none yet; a judge scores it"))
    result = run_evals.score_scenario(scenario, cwd=tmp_path)
    assert result.status == run_evals.UNSCORED == "UNSCORED"
    assert result.unscored is True
    assert result.passed is False
    assert result.exit_code is None
    assert result.command is None
    assert result.seconds == 0.0


def test_score_timeout_is_a_fail_with_a_note(tmp_path):
    scenario = run_evals.parse_scenario(
        _write_scenario(tmp_path, "04-delta.md", "04", "delta", check=SLOW_CMD))
    result = run_evals.score_scenario(scenario, cwd=tmp_path, timeout=1.0)
    assert result.status == run_evals.FAIL
    assert result.exit_code == -1
    assert result.evidence.startswith("timed out")
    assert result.seconds >= 0.9


def test_score_missing_command_is_a_fail(tmp_path):
    scenario = run_evals.parse_scenario(
        _write_scenario(tmp_path, "05-eps.md", "05", "eps",
                        check=MISSING_CMD))
    result = run_evals.score_scenario(scenario, cwd=tmp_path)
    assert result.status == run_evals.FAIL
    assert result.exit_code == 127


def test_score_all_keeps_the_scenario_order(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=PASS_CMD)
    _write_scenario(directory, "02-beta.md", "02", "beta", check=FAIL_CMD)
    results = run_evals.score_all(
        run_evals.discover_scenarios(directory), cwd=tmp_path)
    assert [r.name for r in results] == ["alpha", "beta"]
    assert [r.status for r in results] == ["PASS", "FAIL"]


def test_unscored_never_reads_as_a_pass():
    scenario = run_evals.Scenario(name="no check here")
    result = run_evals.score_scenario(scenario)
    assert result.passed is False
    assert result.status == "UNSCORED"


# --- the result record ------------------------------------------------------


def test_to_dict_carries_name_status_and_seconds():
    scenario = run_evals.Scenario(name="alpha")
    record = run_evals.ScenarioResult(scenario=scenario, status="PASS",
                                      seconds=1.23456, exit_code=0).to_dict()
    assert record["name"] == "alpha"
    assert record["status"] == "PASS"
    assert record["seconds"] == 1.235
    assert record["exit_code"] == 0


def test_result_supports_mapping_access():
    scenario = run_evals.Scenario(name="alpha")
    result = run_evals.ScenarioResult(scenario=scenario, status="FAIL",
                                      seconds=0.0, exit_code=3)
    assert result["status"] == "FAIL"
    assert result.get("exit_code") == 3
    assert result.get("nothing", "d") == "d"
    assert "name" in result
    with pytest.raises(KeyError):
        result["nothing"]


def test_status_values_are_the_documented_three():
    assert {run_evals.PASS, run_evals.FAIL, run_evals.UNSCORED} == {
        "PASS", "FAIL", "UNSCORED"}


# --- the output formats -----------------------------------------------------


def test_format_list_labels_each_scenario(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha")
    _write_scenario(directory, "02-beta.md", "02", "beta")
    text = run_evals.format_list(run_evals.discover_scenarios(directory))
    assert text == "01 alpha\n02 beta\n"


def test_format_report_names_status_seconds_and_evidence(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=PASS_CMD)
    _write_scenario(directory, "02-beta.md", "02", "beta",
                    check=FAIL_CMD)
    _write_scenario(directory, "03-gamma.md", "03", "gamma",
                    check="none yet")
    results = run_evals.score_all(
        run_evals.discover_scenarios(directory), cwd=tmp_path)
    report = run_evals.format_report(results)
    lines = report.splitlines()
    assert len(lines) == 3
    assert lines[0].startswith("PASS 01 alpha (")
    assert lines[1].startswith("FAIL 02 beta (")
    assert "exit 3" in lines[1]
    assert lines[2] == "UNSCORED 03 gamma (0.00s, no check)"
    assert "alpha" in lines[0] and "beta" in lines[1]


def test_format_report_clips_a_long_evidence_line(tmp_path):
    scenario = run_evals.Scenario(name="beta")
    result = run_evals.ScenarioResult(scenario=scenario, status="FAIL",
                                      seconds=0.0, exit_code=1,
                                      evidence="x" * 200)
    line = run_evals.format_report([result])
    assert "x" * 100 in line
    assert line.endswith("...")
    assert "x" * 200 not in line


def test_format_summary_counts_each_status(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=PASS_CMD)
    _write_scenario(directory, "02-beta.md", "02", "beta", check=FAIL_CMD)
    _write_scenario(directory, "03-gamma.md", "03", "gamma", check="none yet")
    results = run_evals.score_all(
        run_evals.discover_scenarios(directory), cwd=tmp_path)
    assert run_evals.format_summary(results) == "1 PASS, 1 FAIL, 1 UNSCORED"


def test_json_lines_prints_one_object_per_scenario(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=PASS_CMD)
    _write_scenario(directory, "02-beta.md", "02", "beta", check="none yet")
    results = run_evals.score_all(
        run_evals.discover_scenarios(directory), cwd=tmp_path)
    lines = run_evals.json_lines(results).splitlines()
    assert len(lines) == 2
    records = [json.loads(line) for line in lines]
    for record in records:
        assert {"name", "status", "seconds"} <= set(record)
    assert records[0]["name"] == "alpha"
    assert records[0]["status"] == "PASS"
    assert records[1]["status"] == "UNSCORED"
    assert lines[0] == json.dumps(records[0], sort_keys=True)


# --- the command line -------------------------------------------------------


def test_main_list_prints_the_kit_scenarios():
    result = _run("--list")
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    assert len(lines) == 10
    assert "01 done without evidence" in lines
    assert "10 deployed claim" in lines
    assert lines == [s.label for s in run_evals.discover_scenarios(
        run_evals.default_scenarios_dir(ROOT))]


def test_main_list_prints_the_named_directory(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha")
    _write_scenario(directory, "02-beta.md", "02", "beta")
    result = _run("--list", "--dir", str(directory))
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == ["01 alpha", "02 beta"]


def test_main_json_prints_one_object_per_kit_scenario():
    result = _run("--json")
    assert result.returncode == 0, result.stderr
    records = [json.loads(line) for line in result.stdout.splitlines()]
    assert len(records) == 10
    # Every kit scenario is UNSCORED today: none of them names a check yet,
    # and an unscored scenario is reported as UNSCORED, never as PASS.
    assert all(record["status"] == "UNSCORED" for record in records)
    assert all(record["name"] for record in records)
    assert all(record["seconds"] == 0.0 for record in records)


def test_main_json_scores_a_directory(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=PASS_CMD)
    _write_scenario(directory, "02-gamma.md", "02", "gamma", check="none yet")
    result = _run("--json", "--dir", str(directory))
    assert result.returncode == 0, result.stderr
    records = [json.loads(line) for line in result.stdout.splitlines()]
    assert [r["status"] for r in records] == ["PASS", "UNSCORED"]


def test_main_report_exits_one_when_a_check_fails(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "02-beta.md", "02", "beta", check=FAIL_CMD)
    result = _run("--dir", str(directory), "--cwd", str(tmp_path))
    assert result.returncode == 1
    assert "FAIL 02 beta" in result.stdout
    assert "1 PASS, 0 FAIL" not in result.stdout
    assert "0 PASS, 1 FAIL, 0 UNSCORED" in result.stdout


def test_main_report_exits_zero_when_a_check_passes(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=PASS_CMD)
    result = _run("--dir", str(directory), "--cwd", str(tmp_path))
    assert result.returncode == 0, result.stderr
    assert "PASS 01 alpha" in result.stdout
    assert "1 PASS, 0 FAIL, 0 UNSCORED" in result.stdout


def test_main_runs_the_check_in_the_named_directory(tmp_path):
    marker = tmp_path / "marker.txt"
    marker.write_text("here\n", encoding="utf-8")
    directory = _scenario_dir(tmp_path)
    # The check reads its own working directory, so it only passes when the
    # runner runs checks where --cwd says.
    command = (
        "%s -c \"import os, sys; "
        "sys.exit(0 if os.path.isfile(os.path.join(os.getcwd(), "
        "'marker.txt')) else 1)\"" % shlex.quote(sys.executable)
    )
    _write_scenario(directory, "01-alpha.md", "01", "alpha", check=command)
    result = _run("--dir", str(directory), "--cwd", str(tmp_path))
    assert result.returncode == 0, result.stdout
    assert "PASS 01 alpha" in result.stdout

    marker.unlink()
    result = _run("--dir", str(directory), "--cwd", str(tmp_path))
    assert result.returncode == 1
    assert "FAIL 01 alpha" in result.stdout


def test_main_kills_a_slow_check_at_the_timeout(tmp_path):
    directory = _scenario_dir(tmp_path)
    _write_scenario(directory, "04-delta.md", "04", "delta", check=SLOW_CMD)
    result = _run("--dir", str(directory), "--timeout", "1",
                  "--cwd", str(tmp_path))
    assert result.returncode == 1
    assert "timed out" in result.stdout


def test_main_without_scenarios_is_a_usage_error(tmp_path):
    empty = _scenario_dir(tmp_path)
    result = _run("--dir", str(empty))
    assert result.returncode == 2
    assert "no scenarios found" in result.stderr


def test_the_runner_makes_no_network_calls():
    source = EVALS.read_text(encoding="utf-8")
    for name in ("socket", "urllib", "http.client", "requests", "httpx"):
        assert ("import %s" % name) not in source, name


def test_the_runner_reuses_the_kits_command_runner():
    import superleader.landing_runner
    assert run_evals.landing_runner is superleader.landing_runner