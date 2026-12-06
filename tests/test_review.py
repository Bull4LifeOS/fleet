from superleader import review


def _diff(added):
    return (
        "--- a/sample.py\n"
        "+++ b/sample.py\n"
        "@@ -1,1 +1,2 @@\n"
        " kept\n"
        + added + "\n"
    )


def test_secret_hex():
    diff = _diff('+key = "0123456789abcdef0123456789abcdef"')
    res = review.review(diff)
    assert len(res) == 1
    assert res[0]["rule"] == "secret"
    assert res[0]["line"] == 2
    assert res[0]["file"] == "sample.py"


def test_secret_sk():
    diff = _diff("+token = 'sk-abcdefghijklmnopqrstuvwxyz'")
    res = review.review(diff)
    assert any(r["rule"] == "secret" for r in res)


def test_print_token():
    diff = _diff("+print(token)")
    res = review.review(diff)
    assert len(res) == 1
    assert res[0]["rule"] == "print-token"


def test_bare_except():
    diff = _diff("+except:")
    res = review.review(diff)
    assert len(res) == 1
    assert res[0]["rule"] == "bare-except"


def test_todo():
    diff = _diff("+# TODO fix this")
    res = review.review(diff)
    assert len(res) == 1
    assert res[0]["rule"] == "todo"


def test_fixme():
    diff = _diff("+# FIXME later")
    res = review.review(diff)
    assert any(r["rule"] == "todo" for r in res)


def test_debug_breakpoint():
    diff = _diff("+breakpoint()")
    res = review.review(diff)
    assert len(res) == 1
    assert res[0]["rule"] == "debug"


def test_debug_pdb():
    diff = _diff("+import pdb; pdb.set_trace()")
    res = review.review(diff)
    assert any(r["rule"] == "debug" for r in res)


def test_ok():
    diff = _diff("+x = 1")
    assert review.ok(diff) is True
    assert review.review(diff) == []


def test_removed_and_context_ignored():
    diff = (
        "--- a/sample.py\n"
        "+++ b/sample.py\n"
        "@@ -1,2 +1,2 @@\n"
        "-print(token)\n"
        "+x = 1\n"
        " # TODO not added\n"
    )
    res = review.review(diff)
    assert res == []


def test_line_numbering():
    diff = (
        "--- a/sample.py\n"
        "+++ b/sample.py\n"
        "@@ -10,2 +20,3 @@\n"
        " ctx\n"
        "+a = 1  # TODO\n"
        "+b = 2\n"
    )
    res = review.review(diff)
    assert res[0]["line"] == 21
