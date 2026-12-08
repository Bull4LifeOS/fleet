from superleader import retro, __main__ as cli

LINES = """day1 03:43 AM | idle | fleet sat idle all night
day2 01:00 PM | idle | seats idle again
day2 02:00 PM | broke | landing blocked by a guard
day3 09:00 AM | idle | idle on a weekend
day3 10:00 AM | handoff | pasted raw words
"""

def test_rank_by_count_then_days():
    res = retro.analyse(LINES)
    assert res[0]["class"] == "idle" and res[0]["count"] == 3 and res[0]["days"] == 3
    assert res[1]["class"] == "broke"

def test_report_top_wording():
    out = retro.report(retro.analyse(LINES))
    assert out[0].startswith("TOP idle") and "build a check for this" in out[0]

def test_cli(tmp_path, capsys):
    f = tmp_path / "c.txt"; f.write_text(LINES)
    assert cli.main(["retro", str(f)]) == 0
    assert "build a check for this" in capsys.readouterr().out
    f.write_text("")
    assert cli.main(["retro", str(f)]) == 1
