"""superleader.board_backend - shared base class for board backends.

Board backends (SQLite, GitHub Issues, and any later one) all expose the same
five calls as the hosted :class:`superleader.board.Board`: ``rows``, ``row``,
``claim``, ``note`` and ``create``.  This module holds the single place where
that interface is declared, so backends build on one definition instead of
redefining it, and so tests can assert the common contract.

The hosted client is deliberately left untouched: it is not a subclass of this
base, it just happens to share the same method names.
"""

from superleader import board as _board


# Re-exported so backends and tests can use one name regardless of where the
# error type was defined.
BoardError = _board.BoardError


class BoardBackend:
    """Shared base class for board backends.

    Subclasses implement the five board calls.  The default implementations
    raise :exc:`NotImplementedError` so a half-finished backend fails loudly
    rather than silently returning ``None``.  :class:`BoardError` is exposed as
    an attribute too, for backends that raise it.
    """

    BoardError = BoardError

    def __init__(self, *args, **kwargs):
        """Accept and ignore constructor arguments.

        Different backends need different construction parameters (a database
        path, a transport, credentials).  The base keeps construction flexible
        so subclasses can define their own ``__init__`` without fighting a
        fixed signature here.

        The arguments are forwarded to the next ``__init__`` defined after
        this class in the MRO, when there is one, so a cooperative mixin
        placed after ``BoardBackend`` still receives them.  When there is
        none (the next ``__init__`` is ``object``'s, which takes no
        arguments) they are ignored, as before.
        """
        mro = type(self).__mro__
        if BoardBackend not in mro:
            # Not a real instance (unbound misuse): let ``super()`` raise
            # exactly as it would have before this forwarding existed.
            super().__init__()
            return
        for klass in mro[mro.index(BoardBackend) + 1:]:
            if klass is object:
                break
            if klass.__dict__.get("__init__") is not None:
                # Dispatch through ``super()`` (not the raw function found
                # above) so whatever descriptor defines that ``__init__``
                # binds to this instance in the usual way.
                super().__init__(*args, **kwargs)
                return
        super().__init__()

    def rows(self, assignee=None, status=None):
        """Return the list of rows, optionally filtered by assignee and status."""
        raise NotImplementedError("BoardBackend.rows must be implemented by a subclass")

    def row(self, id=None):
        """Return one row by id as a dict."""
        raise NotImplementedError("BoardBackend.row must be implemented by a subclass")

    def claim(self, id=None):
        """Claim a row for the current agent; return the updated row as a dict."""
        raise NotImplementedError("BoardBackend.claim must be implemented by a subclass")

    def note(self, id=None, text=None):
        """Post a note on a row; return the updated row (or result) as a dict."""
        raise NotImplementedError("BoardBackend.note must be implemented by a subclass")

    def create(self, *args, **kwargs):
        """Create a new row; return it as a dict."""
        raise NotImplementedError("BoardBackend.create must be implemented by a subclass")


# Convenience aliases: later code or tests may refer to the base by any of these
# short names.  They all point at the same class.
BoardBase = BoardBackend
BaseBoard = BoardBackend
Backend = BoardBackend


__all__ = [
    "BoardError",
    "BoardBackend",
    "BoardBase",
    "BaseBoard",
    "Backend",
]
