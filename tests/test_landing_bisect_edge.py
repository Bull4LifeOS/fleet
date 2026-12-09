"""Edge cases and bad input for :mod:`superleader.landing_bisect`.

``find_bad`` drives a batch bisection for a lander, so it must come back
with a clear result on messy input instead of raising: an empty batch, a
check that signals failure by raising ``AssertionError`` (assert style) or
hands back a verdict shape it cannot read, and branch names that are empty
or not strings at all. Each test below pins one of those behaviours with no
git and no network -- the check is always a plain Python callable.
"""

from superleader.landing_bisect import find_bad


def _branches(n):
    """n plain branch names b0..b(n-1), as the lander would list them."""
    return ["b%d" % i for i in range(n)]


def _clean_check(bad, calls=None):
    """A pass-first check: a subset passes when it holds none of *bad*.

    Records each subset into *calls* when given. Membership uses list
    ``in`` (``==``), never hashing, so the check stays correct for a bad
    branch of any type -- the empty string, an int, ``None``, bytes,
    unicode, a very long name, or an unhashable object.
    """
    def check(batch):
        if calls is not None:
            calls.append(list(batch))
        return bad not in batch

    return check


def test_empty_branch_list_returns_empty_without_checking():
    """Every spelling of 'no branches' -- None, an empty list/tuple/set/
    frozenset/iterator -- returns [] and never calls the check (there is
    nothing to bisect, so spending a check would be wasted work)."""
    for branches in (None, [], (), set(), frozenset(), iter([])):
        calls = []
        result = find_bad(branches, _clean_check("z", calls))
        assert result == []
        assert calls == []


def test_bare_empty_string_is_a_one_branch_batch_not_an_empty_batch():
    """A lone branch name -- even the empty string -- is a one-branch
    batch, so the check runs exactly once: [] when that branch is clean,
    [""] when the empty name itself is the bad branch. It must not be
    mistaken for 'no branches'."""
    calls = []
    assert find_bad("", _clean_check("", calls)) == [""]
    assert len(calls) == 1

    calls = []
    assert find_bad("", _clean_check("elsewhere", calls)) == []
    assert len(calls) == 1


def test_assert_style_check_reports_a_failure_instead_of_propagating():
    """A check in assert style signals a failure by raising
    ``AssertionError``; find_bad reads that as 'this subset failed' and
    keeps bisecting to the bad branch instead of letting the error
    escape and crash the lander."""
    def check(batch):
        assert "b2" not in batch

    assert find_bad(_branches(8), check) == ["b2"]

    def ok(batch):
        assert True

    assert find_bad(_branches(6), ok) == []


def test_malformed_verdict_is_handled_as_a_failure_not_a_crash():
    """A check that returns a shape find_bad cannot read as a pass -- a log
    dump that is neither empty nor a verdict -- is treated as the list of
    failures found, so the subset fails and the bad branch is isolated.
    Nothing propagates out of the bisection."""
    def check(batch):
        if "b4" in batch:
            return ["step 1 done", "step 2 done"]
        return []

    assert find_bad(_branches(8), check) == ["b4"]


def test_unrecognised_verdict_objects_come_back_as_a_clear_result():
    """Unusual return values are decoded to a definite list and never
    raise: a truthy-but-unreadable one reads as a pass, a falsy one as a
    failure (bisection then narrows to a single suspect branch)."""
    class _Nothing:
        def __bool__(self):
            return False

    shapes_read_as_pass = [
        lambda batch: object(),               # truthy, unreadable
        lambda batch: None,                    # nothing to report
        lambda batch: {"status": "weird"},     # truthy dict, unknown status
        lambda batch: (("land", "note"),),     # first element is a verdict
    ]
    for check in shapes_read_as_pass:
        result = find_bad(_branches(6), check)
        assert isinstance(result, list)
        assert result == []

    shapes_read_as_fail = [
        lambda batch: _Nothing(),              # falsy, unreadable
        lambda batch: set(),                   # falsy, unreadable
    ]
    for check in shapes_read_as_fail:
        result = find_bad(_branches(6), check)
        assert isinstance(result, list)
        assert len(result) == 1
        assert result[0] in _branches(6)


def test_empty_and_nonstring_branch_names_do_not_crash():
    """A branch whose name is the empty string, an int, ``None``, bytes,
    unicode, a very long string, or an unhashable object is bisected
    normally: find_bad returns exactly that branch (the same object) from
    any position in the batch, without raising."""
    fillers = ["x", "y", "z", "w"]
    long_name = "n" * 5000
    bad_cases = [
        "", 0, 123, None, b"tag", "caf\u00e9", long_name, [1, 2, 3],
    ]
    for bad in bad_cases:
        for position in (0, 2):
            branches = list(fillers)
            branches.insert(position, bad)
            result = find_bad(branches, _clean_check(bad))
            assert result == [bad]
            assert result[0] is bad


def test_batch_of_entirely_nonstring_branches_is_bisected():
    """When every branch is a non-string (ints here) the bisection still
    homes in on the exact bad one -- nothing assumes branch names are
    text."""
    branches = [10, 20, 30, 40, 50, 60, 70]
    assert find_bad(branches, _clean_check(40)) == [40]