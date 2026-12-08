from superleader import brief_lint, __main__ as cli

GOOD = """# Brief
## Intent
The fleet sits idle at night because nothing feeds the queue; we want every seat busy on gain by morning.
## Other open rows
- row 12 touches the same queue file; row 14 is the page that shows it.
## Done when
- the idle meter reads under 10 percent: `python tools/meter.py --idle` exits 0
## Files
- tools/feed.py, tests/test_feed.py
"""

def test_clean():
    assert brief_lint.lint(GOOD) == []

def test_missing_parts():
    out = brief_lint.lint("# Brief\n## Intent\nDo the thing for the fleet and make it better for everyone now please.\n")
    joined = "\n".join(out)
    assert "other open rows" in joined and "done-when" in joined and "files" in joined

def test_thin_intent():
    bad = GOOD.replace("The fleet sits idle at night because nothing feeds the queue; we want every seat busy on gain by morning.", "fix it")
    assert any("thin intent" in p for p in brief_lint.lint(bad))

def test_quote_block():
    bad = GOOD + "\n> you always do this wrong\n> fix it now\n"
    assert any("quote" in p for p in brief_lint.lint(bad))

def test_done_without_check():
    bad = GOOD.replace("`python tools/meter.py --idle` exits 0", "it works well")
    assert any("runnable check" in p for p in brief_lint.lint(bad))

def test_a_check_on_the_continuation_line_of_a_bullet_counts():
    wrapped = GOOD.replace("- the idle meter reads under 10 percent: `python tools/meter.py --idle` exits 0",
                           "- the idle meter reads under 10 percent at night,\n  checked by `python tools/meter.py --idle` exiting 0")
    assert brief_lint.lint(wrapped) == []
    bare = GOOD.replace("- the idle meter reads under 10 percent: `python tools/meter.py --idle` exits 0",
                        "- the idle meter reads under 10 percent at night,\n  and stays there")
    assert any("runnable check" in p for p in brief_lint.lint(bare))


def test_too_long():
    assert any("too long" in p for p in brief_lint.lint(GOOD + "x\n" * 200))

def test_cli_exit_codes(tmp_path, capsys):
    f = tmp_path / "b.md"; f.write_text(GOOD)
    assert cli.main(["lint", str(f)]) == 0
    f.write_text("hello")
    assert cli.main(["lint", str(f)]) == 1
    assert capsys.readouterr().out.count("\n") >= 3
