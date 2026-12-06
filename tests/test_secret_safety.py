import json
import subprocess
import sys

import pytest

from examples.demo_board import serve
from superleader import board, loop


TOKEN = "tok-SECRET-1234"


def make_board(transport):
    return board.Board("http://example.com", "agent-a", TOKEN, transport=transport)


def test_board_repr_and_str_do_not_contain_token():
    b = make_board(lambda *a, **k: (200, b"{}"))
    assert TOKEN not in repr(b)
    assert TOKEN not in str(b)


def test_boarderror_401_does_not_contain_token():
    def transport(method, url, headers, body_bytes):
        return 401, b'{"error":"unauthorized"}'

    b = make_board(transport)
    with pytest.raises(board.BoardError) as exc:
        b.rows()
    assert TOKEN not in str(exc.value)
    assert TOKEN not in repr(exc.value)


def test_boarderror_500_echoing_authorization_is_masked():
    def transport(method, url, headers, body_bytes):
        return 500, b'{"error":"Authorization: Bearer tok-SECRET-1234"}'

    b = make_board(transport)
    with pytest.raises(board.BoardError) as exc:
        b.rows()
    assert TOKEN not in str(exc.value)
    assert TOKEN not in repr(exc.value)


def test_boarderror_network_does_not_contain_token():
    def transport(method, url, headers, body_bytes):
        raise OSError("connection refused tok-SECRET-1234")

    b = make_board(transport)
    with pytest.raises(board.BoardError) as exc:
        b.rows()
    assert TOKEN not in str(exc.value)
    assert TOKEN not in repr(exc.value)


def test_loop_run_once_error_does_not_contain_token():
    def transport(method, url, headers, body_bytes):
        return 401, b'{"error":"bad tok-SECRET-1234"}'

    b = make_board(transport)
    result = loop.run_once(b, "agent-a")
    assert "error" in result
    assert TOKEN not in result["error"]


def test_cli_subprocess_refused_board_call_no_token():
    server, base = serve(port=0)
    try:
        root = __import__("os").path.dirname(__import__("os").path.dirname(__file__))
        code = (
            "import sys; sys.path.insert(0, %r);\n"
            "from superleader import board;\n"
            "b = board.Board(%r, 'agent-a', 'tok-SECRET-1234');\n"
            "try:\n"
            "    b.rows()\n"
            "except Exception as e:\n"
            "    print(repr(e)); print(repr(b))\n"
        ) % (root, base)
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        combined = r.stdout + r.stderr
        assert TOKEN not in combined
    finally:
        server.shutdown()
        server.server_close()


def test_boarderror_direct_repr_does_not_leak():
    err = board.BoardError(401, "unauthorized")
    assert TOKEN not in repr(err)
    assert TOKEN not in str(err)