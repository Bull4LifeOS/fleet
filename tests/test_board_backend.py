import pytest

from superleader import board, board_backend


def test_exposes_board_error():
    assert board_backend.BoardError is board.BoardError
    assert board_backend.BoardBackend.BoardError is board.BoardError


def test_subclass_is_recognised():
    class Dummy(board_backend.BoardBackend):
        def rows(self, assignee=None, status=None):
            return []

        def row(self, id=None):
            return {}

        def claim(self, id=None):
            return {}

        def note(self, id=None, text=None):
            return {}

        def create(self, *args, **kwargs):
            return {}

    dummy = Dummy()
    assert isinstance(dummy, board_backend.BoardBackend)
    assert isinstance(dummy.rows(), list)
    assert isinstance(dummy.row("x"), dict)
    assert isinstance(dummy.claim("x"), dict)
    assert isinstance(dummy.note("x", "y"), dict)
    assert isinstance(dummy.create(title="t"), dict)


def test_base_methods_raise_not_implemented():
    base = board_backend.BoardBackend()
    with pytest.raises(NotImplementedError):
        base.rows()
    with pytest.raises(NotImplementedError):
        base.row("x")
    with pytest.raises(NotImplementedError):
        base.claim("x")
    with pytest.raises(NotImplementedError):
        base.note("x", "y")
    with pytest.raises(NotImplementedError):
        base.create(title="t")
