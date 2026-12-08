"""Edge-case tests for superleader.review on the messy input a real repo sends.

The kit ships to new users, so a diff reaches review() as a paste, as the bytes
a subprocess or a network call handed back, or not at all: empty, None, a
non-string, unicode, a 200k-character line, a Windows header, a form-feed
mid-line. These tests pin what review() does with each of those, and each one
whose docstring says "found a bug" pinned a crash or a silently missed finding
that is now fixed in superleader/review.py.
"""

import builtins
import socket
import subprocess
import time
import urllib.request

from superleader import review


def _diff(*added):
    return "--- a/sample.py\n+++ b/sample.py\n@@ -0,0 +1 @@\n" + "".join(
        "+" + a + "\n" for a in added
    )


# --- empty and missing input -------------------------------------------------

def test_empty_missing_and_whitespace_input():
    for empty in (None, "", "   \n\n", b"", bytearray()):
        assert review.review(empty) == []
        assert review.ok(empty) is True


def test_only_headers_and_no_hunk_find_nothing():
    # A diff with nothing added in it is clean, however many headers it has.
    assert review.review(
        "diff --git a/x.py b/x.py\n"
        "index 111..222 100644\n"
        "--- a/x.py\n"
        "+++ b/x.py\n"
        "@@ -1,1 +1,1 @@\n"
        "-print(token)\n"
        " kept\n"
    ) == []


# --- wrong types --------------------------------------------------------------

def test_wrong_types_do_not_crash():
    # Non-string input is coerced the way the module always did; the point of
    # this test is that none of it raises.
    for value in (0, 7, -1, 3.5, True, [], {}, (), object()):
        assert review.review(value) == []


def test_bytes_diff_is_reviewed():
    """Found a bug: a bytes diff was str()'d, so no line began with "+".

    str(b"...") prefixes the whole diff with "b'", every header line stopped
    matching, and ok() reported a diff that prints a token as clean. review()
    now decodes bytes and bytearray as UTF-8 with replacement characters,
    which is the form a subprocess or a network call hands a diff back in.
    """
    raw = "--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print(token)\n"
    for payload in (raw.encode("utf-8"), bytearray(raw.encode("utf-8"))):
        res = review.review(payload)
        assert len(res) == 1
        assert res[0]["rule"] == "print-token"
        assert res[0]["file"] == "x.py"
    assert review.ok(raw.encode("utf-8")) is False


def test_bad_utf8_bytes_do_not_crash():
    # Undecodable bytes become replacement characters; they neither raise nor
    # hide the findings on the lines that did decode.
    res = review.review(
        b"--- a/x.py\n+++ b/x.py\n@@ -0,0 +1,2 @@\n+x = \xff\xfe\n+print(token)\n"
    )
    assert [r["rule"] for r in res] == ["print-token"]
    assert res[0]["line"] == 2
    # A finding on the line that did not decode is still reported, with the
    # bad bytes replaced rather than fatal or raw.
    res = review.review(b"--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print(\xff\xfe token)\n")
    assert [r["rule"] for r in res] == ["print-token"]
    assert res[0]["text"].startswith("print(")
    assert "\ufffd" in res[0]["text"] and "\xff" not in res[0]["text"]


# --- line endings ------------------------------------------------------------

def test_crlf_and_cr_only_diffs_find_the_same_things():
    diff = "--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print(token)\n"
    for variant in (diff.replace("\n", "\r\n"), diff.replace("\n", "\r")):
        res = review.review(variant)
        assert len(res) == 1
        assert res[0]["file"] == "x.py"
        assert res[0]["line"] == 1


def test_line_separators_that_are_not_line_endings():
    """Found a bug: splitlines() also splits on \\v \\f \\x1c \\x85 \\u2028.

    A paste carrying one of those in the middle of an added line hid the rest
    of the line from every rule, so "print\\x0c(token)" and a hex secret split
    across a \\x0b were not reported. review() now splits only on \\r\\n, \\r
    and \\n, the three endings a real diff uses.
    """
    diff = "--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print%s(token)\n"
    for sep in ("\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
        res = review.review(diff % sep)
        assert [r["rule"] for r in res] == ["print-token"], sep


# --- Windows paths -----------------------------------------------------------

def test_windows_style_paths():
    """Found a bug: only "a/" and "b/" prefixes were stripped.

    A Windows-style header left the "b\\" prefix on the file name, so a
    finding named "b\\src\\app.py" and a lead agent could not open it.
    """
    res = review.review(
        "diff --git a/src/app.py b/src/app.py\n"
        "+++ b\\src\\app.py\n"
        "@@ -0,0 +1 @@\n"
        "+print(token)\n"
    )
    assert len(res) == 1
    assert res[0]["file"] == "src\\app.py"
    # An absolute Windows path has no prefix to strip and is left alone.
    res = review.review(
        "--- a/C:\\work\\repo\\file.py\n"
        "+++ b/C:\\work\\repo\\file.py\n"
        "@@ -0,0 +1 @@\n"
        "+print(token)\n"
    )
    assert res[0]["file"] == "C:\\work\\repo\\file.py"


def test_tab_suffixed_timestamp_headers():
    """Found a bug: a plain "diff -u" header carries a tab and a timestamp.

    The finding then named "x.py\\t2024-01-01 10:00:00.000000000 +0000", a path
    that matches no file on disk.
    """
    tail = "\t2024-01-01 10:00:00.000000000 +0000\n"
    res = review.review(
        "--- b/x.py" + tail + "+++ b/x.py" + tail + "@@ -0,0 +1 @@\n+print(token)\n"
    )
    assert res[0]["file"] == "x.py"
    assert "\t" not in res[0]["file"]


# --- unicode -----------------------------------------------------------------

def test_unicode_paths_titles_and_token_names():
    diff = (
        'diff --git "a/café/café résumé.py" "b/café/café résumé.py"\n'
        "--- a/café/café résumé.py\n"
        "+++ b/café/café résumé.py\n"
        "@@ -0,0 +1,2 @@\n"
        '+title = "日本語のタイトル 🚀"\n'
        '+print("tökën", secret_key)\n'
    )
    res = review.review(diff)
    assert [r["rule"] for r in res] == ["print-token"]
    assert res[0]["file"] == "café/café résumé.py"
    assert res[0]["line"] == 2
    assert res[0]["text"] == 'print("tökën", secret_key)'
    assert review.review(_diff('title = "日本語のタイトル 🚀"')) == []


# --- very long strings -------------------------------------------------------

def test_very_long_line_does_not_hide_or_hang():
    # One added line of 200k characters, holding a token at the far end and a
    # long base64-ish blob: nothing is missed and no rule takes minutes.
    blob = "QUJDREVG" * 25000  # 200 000 characters, no spaces
    content = 'x = "' + blob + '"\n'
    diff = "--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+" + content
    started = time.monotonic()
    res = review.review(diff)
    assert time.monotonic() - started < 30.0
    assert [r["rule"] for r in res] == ["secret"]
    assert res[0]["text"] == 'x = "' + blob + '"'
    # A long line with no fault in it stays clean, and a 300k-character line of
    # ordinary words is not a false positive either.
    clean = "lorem ipsum dolor sit amet " * 15000
    assert review.review("--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+" + clean + "\n") == []


def test_many_line_diff_keeps_counting_line_numbers():
    # A hunk that runs 20 000 lines: removed lines leave the new-file counter
    # alone, so the line number of an added line is its rank among the added
    # ones and not its rank in the hunk.
    head = "--- a/x.py\n+++ b/x.py\n@@ -1,30000 +1,30000 @@\n"
    body = ["+" + "x = %d" % i if i % 2 else "-x = %d" % i for i in range(20000)]
    body.append("+pdb.set_trace()  # TODO")
    res = review.review(head + "\n".join(body) + "\n")
    assert [r["rule"] for r in res] == ["todo", "debug"]
    assert [r["line"] for r in res] == [10001, 10001]
    assert all(r["file"] == "x.py" for r in res)


# --- boundary values ---------------------------------------------------------

def test_secret_length_boundaries():
    # 32 characters is the shortest a secret may be; 31 is none.
    assert review.review(_diff('h = "' + "a" * 31 + '"')) == []
    res = review.review(_diff('h = "' + "a" * 32 + '"'))
    assert [r["rule"] for r in res] == ["secret"]
    # "sk-" needs 20 more non-space characters after it; a closing quote does
    # not count, so the boundary is checked on an unquoted value.
    assert review.review(_diff("k = sk-" + "a" * 19)) == []
    assert [r["rule"] for r in review.review(_diff("k = sk-" + "a" * 20))] == ["secret"]


def test_hunk_header_boundaries():
    # An empty new file: the counter starts at 0 and nothing is added.
    assert review.review("--- a/x.py\n+++ b/x.py\n@@ -0,0 +0,0 @@\n") == []
    # Counts omitted from a one-line hunk still land on line 1.
    res = review.review("--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n+print(token)\n")
    assert res[0]["line"] == 1
    # The trailing function context real diffs carry does not stop the match.
    res = review.review(
        "--- a/x.py\n+++ b/x.py\n@@ -1,1 +1,2 @@ def run():\n kept\n+print(token)\n"
    )
    assert res[0]["line"] == 2


def test_added_line_before_any_header():
    # A fragment with no file header at all: blank file, line 0, still reported.
    res = review.review("+print(token)\n")
    assert res == [{"file": "", "line": 0, "rule": "print-token", "text": "print(token)"}]


def test_bare_except_boundaries():
    # A typed except is clean, and so is a bare one written in a string.
    assert review.review(_diff("except ValueError:", "    pass")) == []
    assert review.review(_diff('msg = "except: pass"')) == []
    # A bare except with its body on the same line is still bare.
    for body in ("except: pass", "except:pass  # quiet", "    except:  return None"):
        res = review.review(_diff(body))
        assert [r["rule"] for r in res] == ["bare-except"], body


def test_deleted_file_headers_do_not_crash():
    # A deleted file has no added lines and names /dev/null on the +++ side.
    assert review.review(
        "diff --git a/x.py b/x.py\n"
        "deleted file mode 100644\n"
        "index 111..000\n"
        "--- a/x.py\n"
        "+++ /dev/null\n"
        "@@ -1,1 +0,0 @@\n"
        "-print(token)\n"
    ) == []


def test_malformed_quoted_header_does_not_crash():
    # An unbalanced quote sends shlex down its ValueError path; the fallback
    # split still names a file instead of raising.
    res = review.review(
        'diff --git "a/x.py "b/x.py"\n@@ -0,0 +1 @@\n+print(token)\n'
    )
    assert len(res) == 1
    assert res[0]["rule"] == "print-token"
    assert "x.py" in res[0]["file"]


# --- no I/O, subprocess or network call --------------------------------------

def test_no_io_subprocess_or_network_call_is_made(monkeypatch):
    """Injected failure of every I/O surface the module could reach.

    review() reads only the diff text it is handed, so a lead agent can review
    a diff on a machine where the repo is not checked out. This pins that: each
    of open, a subprocess call and a network call is replaced with a stub that
    raises, and review() still finds the same things.
    """
    diff = "--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print(token)\n"

    def boom(*args, **kwargs):
        raise AssertionError("review must not touch this")

    for owner, name in (
        (builtins, "open"),
        (subprocess, "run"),
        (subprocess, "check_output"),
        (subprocess, "check_call"),
        (subprocess, "Popen"),
        (urllib.request, "urlopen"),
        (socket, "socket"),
    ):
        monkeypatch.setattr(owner, name, boom)
    assert [r["rule"] for r in review.review(diff)] == ["print-token"]