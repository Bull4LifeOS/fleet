from superleader import status, __main__ as cli

def make(tmp_path, with_ref=True):
    (tmp_path / "references").mkdir()
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "sl.py").write_text("")
    (tmp_path / "SKILL.md").write_text("see references/a.md and references/b.md\n")
    (tmp_path / "references" / "a.md").write_text("x")
    if with_ref:
        (tmp_path / "references" / "b.md").write_text("x")
    return tmp_path

def test_ok(tmp_path):
    r = status.check(make(tmp_path))
    assert r["missing"] == [] and "sl.py" in r["scripts"]

def test_missing(tmp_path):
    r = status.check(make(tmp_path, with_ref=False))
    assert r["missing"] == ["references/b.md"]

def test_cli_exit(tmp_path, capsys):
    d = make(tmp_path, with_ref=False)
    assert cli.main(["status", "--root", str(d)]) == 1
    (d / "references" / "b.md").write_text("x")
    assert cli.main(["status", "--root", str(d)]) == 0
    assert "version" in capsys.readouterr().out
