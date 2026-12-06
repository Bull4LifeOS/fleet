import json
import subprocess
import sys

from superleader import cli, __version__


def test_rank_outputs_ranked_id_value_lines(tmp_path, capsys):
    items = [{'id': 'a', 'score': 10, 'cost': 10}, {'id': 'b', 'score': 4, 'cost': 1}]
    p = tmp_path / "q.json"
    p.write_text(json.dumps(items))
    rc = cli.main(["rank", str(p)])
    out = capsys.readouterr()
    assert rc == 0
    assert out.out == "b 4.0\na 1.0\n"
    assert out.err == ""


def test_lint_problems_exit_one(tmp_path, capsys):
    p = tmp_path / "good.txt"
    p.write_text("INTENT: build the thing now because users need it\nOPEN: x\n")
    # missing parts -> problems
    rc = cli.main(["lint", str(p)])
    out = capsys.readouterr()
    assert rc == 1
    assert "missing:" in out.out


def test_lint_ok_exit_zero(tmp_path, capsys):
    text = (
        "INTENT: build the thing now because users need a working brief lint module today\n"
        "OPEN: SL-KIT-1 is in progress\n"
        "DONE WHEN:\n"
        "- tests pass in tests/test_brief_lint.py\n"
        "- review finds nothing wrong\n"
        "FILES: superleader/brief_lint.py\n"
    )
    p = tmp_path / "good.txt"
    p.write_text(text)
    rc = cli.main(["lint", str(p)])
    out = capsys.readouterr()
    assert rc == 0
    assert out.out == ""


def test_retro_top_three(tmp_path, capsys):
    records = [
        {'rule': 'a', 'minutes_lost': 3, 'ignored': False, 'check': ''},
        {'rule': 'b', 'minutes_lost': 2, 'ignored': False, 'check': ''},
        {'rule': 'c', 'minutes_lost': 1, 'ignored': False, 'check': ''},
        {'rule': 'd', 'minutes_lost': 0, 'ignored': False, 'check': ''},
    ]
    p = tmp_path / "r.json"
    p.write_text(json.dumps(records))
    rc = cli.main(["retro", str(p)])
    out = capsys.readouterr()
    assert rc == 0
    assert out.out == "check 3.0 a\ncheck 2.0 b\ncheck 1.0 c\n"


def test_dm_ok_and_not_ok(capsys):
    rc = cli.main(["dm", "HELP need a hand"])
    out = capsys.readouterr()
    assert rc == 0
    obj = json.loads(out.out.strip())
    assert obj["ok"] is True
    rc2 = cli.main(["dm", "hello there"])
    out2 = capsys.readouterr()
    assert rc2 == 1
    obj2 = json.loads(out2.out.strip())
    assert obj2["ok"] is False


def test_dm_json_one_line(capsys):
    cli.main(["dm", "FIX the bug"])
    out = capsys.readouterr()
    assert out.out.count("\n") == 1


def test_version(capsys):
    rc = cli.main(["--version"])
    out = capsys.readouterr()
    assert rc == 0
    assert out.out.strip() == __version__


def test_unknown_command_exit_two(capsys):
    rc = cli.main(["frobnicate"])
    out = capsys.readouterr()
    assert rc == 2
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1


def test_missing_file_exit_two(capsys, tmp_path):
    rc = cli.main(["rank", str(tmp_path / "nope.json")])
    out = capsys.readouterr()
    assert rc == 2
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1


def test_module_entrypoint(tmp_path):
    items = [{'id': 'x', 'score': 1, 'cost': 1}]
    p = tmp_path / "q.json"
    p.write_text(json.dumps(items))
    r = subprocess.run([sys.executable, "-m", "superleader", "rank", str(p)], capture_output=True, text=True)
    assert r.returncode == 0
    assert r.stdout == "x 1.0\n"
