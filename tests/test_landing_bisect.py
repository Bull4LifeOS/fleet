import math
from types import SimpleNamespace

import pytest

from superleader import landing_bisect
from superleader.landing_bisect import find_bad


def _bound(n):
    """The promised check budget for one bad branch among n: ceil(log2(n)) + 1."""
    return 0 if n == 0 else math.ceil(math.log2(n)) + 1


def _make_check(bad, calls):
    """A counting check: a subset passes when it holds none of the bad branches."""
    bad = set(bad)

    def check(batch):
        calls.append(list(batch))
        return not bad.intersection(batch)

    return check


def _branches(n):
    return ["b%d" % i for i in range(n)]


def test_no_bad_branch_returns_empty_after_one_check():
    calls = []
    branches = _branches(8)
    assert find_bad(branches, _make_check([], calls)) == []
    assert len(calls) == 1
    assert calls[0] == branches


def test_empty_batch_returns_empty_without_checking():
    calls = []
    assert find_bad([], _make_check(["b0"], calls)) == []
    assert calls == []


def test_one_bad_branch_found_within_log_bound():
    for n in (1, 2, 3, 5, 8, 16, 100):
        branches = _branches(n)
        for bad_index in (0, 1, 2, 4, 7, 15, 99):
            if bad_index >= n:
                continue
            calls = []
            bad = branches[bad_index]
            result = find_bad(branches, _make_check([bad], calls))
            assert result == [bad], (n, bad_index)
            assert len(calls) <= _bound(n), (n, bad_index, len(calls))


def test_bad_branch_at_every_position_of_eight():
    branches = _branches(8)
    for bad in branches:
        calls = []
        assert find_bad(branches, _make_check([bad], calls)) == [bad]
        assert len(calls) <= _bound(8)


def test_single_branch_batch():
    calls = []
    assert find_bad(["only"], _make_check(["only"], calls)) == ["only"]
    assert len(calls) == 1

    calls = []
    assert find_bad(["only"], _make_check([], calls)) == []
    assert len(calls) == 1


def test_check_is_never_called_with_an_empty_subset():
    calls = []
    branches = _branches(9)
    find_bad(branches, _make_check(["b8"], calls))
    assert calls
    assert all(calls)


def test_branches_are_returned_as_the_original_objects():
    branches = [{"branch": "b%d" % i} for i in range(6)]

    def check(batch):
        return all(item["branch"] != "b4" for item in batch)

    result = find_bad(branches, check)
    assert result == [branches[4]]
    assert result[0] is branches[4]


def test_input_is_not_mutated_and_check_gets_a_copy():
    branches = _branches(8)
    snapshot = list(branches)
    calls = []

    def check(batch):
        calls.append(list(batch))
        batch.append("sentinel")
        batch.clear()
        return "b3" not in calls[-1]

    assert find_bad(branches, check) == ["b3"]
    assert branches == snapshot
    assert all("sentinel" not in seen for seen in calls)


def test_accepts_any_iterable_of_branches():
    calls = []
    assert find_bad(("a", "b", "c"), _make_check(["b"], calls)) == ["b"]
    calls = []
    assert find_bad(iter(["a", "b", "c"]), _make_check(["a"], calls)) == ["a"]


def test_repeated_calls_isolate_each_bad_branch():
    """With more than one bad branch, rejecting the one found and
    re-running on the remainder finds the next, and the rest land."""
    branches = _branches(8)
    bad = {"b1", "b6"}
    remaining = list(branches)
    found = []
    for _ in range(len(branches) + 1):
        calls = []
        result = find_bad(remaining, _make_check(bad, calls))
        if not result:
            break
        found.extend(result)
        remaining.remove(result[0])
    assert sorted(found) == sorted(bad)
    assert remaining == [b for b in branches if b not in bad]


def test_is_bad_predicate_is_read_truthy_means_bad():
    calls = []

    def is_bad(batch):
        calls.append(list(batch))
        return "b5" in batch

    assert find_bad(_branches(8), is_bad) == ["b5"]
    assert len(calls) <= _bound(8)


def test_no_bad_branch_with_is_bad_predicate_costs_one_check():
    calls = []

    def batch_fails(batch):
        calls.append(list(batch))
        return False

    assert find_bad(_branches(8), batch_fails) == []
    assert len(calls) == 1


def test_dict_result_is_understood():
    def check(batch):
        return {"passed": "b2" not in batch}

    assert find_bad(_branches(6), check) == ["b2"]


def test_status_string_result_is_understood():
    def check(batch):
        return "pass" if "b0" not in batch else "fail"

    assert find_bad(_branches(6), check) == ["b0"]


def test_result_object_with_passed_attribute_is_understood():
    def check(batch):
        return SimpleNamespace(passed="b7" not in batch)

    assert find_bad(_branches(8), check) == ["b7"]


def test_tuple_result_is_understood_by_its_first_element():
    def check(batch):
        if "b1" in batch:
            return ("hold", "batch failed")
        return ("land", "batch passed")

    assert find_bad(_branches(6), check) == ["b1"]


def test_assert_style_check_is_understood():
    def check(batch):
        assert "b2" not in batch

    assert find_bad(_branches(6), check) == ["b2"]
    assert find_bad(_branches(6), lambda batch: None) == []


def test_broken_check_errors_propagate():
    def check(batch):
        raise RuntimeError("checker unavailable")

    with pytest.raises(RuntimeError):
        find_bad(_branches(3), check)


def test_non_callable_check_raises_type_error():
    with pytest.raises(TypeError):
        find_bad(_branches(3), "not callable")
    with pytest.raises(TypeError):
        find_bad(_branches(3), None)


def test_module_exposes_find_bad():
    assert landing_bisect.find_bad is find_bad


def test_lambda_truthy_means_bad_is_read_by_its_body():
    # A plain lambda has no telling name, but its body does: "in" is
    # truthy-means-bad, "not in" is truthy-means-passed.
    assert find_bad(_branches(8), lambda batch: "b2" in batch) == ["b2"]
    assert find_bad(_branches(8), lambda batch: "b2" not in batch) == ["b2"]


def test_plain_check_returning_bad_in_batch_is_read_bad_first():
    bad = "b5"
    calls = []

    def check(batch):
        calls.append(list(batch))
        return bad in batch

    assert find_bad(_branches(8), check) == ["b5"]
    assert len(calls) <= _bound(8)


def test_bad_first_check_with_no_bad_branch_costs_one_check():
    bad = "not a branch"
    calls = []

    def check(batch):
        calls.append(list(batch))
        return bad in batch

    assert find_bad(_branches(6), check) == []
    assert len(calls) == 1


def test_callable_class_named_for_bad_is_read_bad_first():
    class BadChecker:
        def __init__(self, bad):
            self.bad = bad
            self.calls = 0

        def __call__(self, batch):
            self.calls += 1
            return self.bad in batch

    checker = BadChecker("b6")
    assert find_bad(_branches(8), checker) == ["b6"]
    assert checker.calls <= _bound(8)


def test_returncode_int_result_is_understood():
    def check(batch):
        return 1 if "b1" in batch else 0

    assert find_bad(_branches(6), check) == ["b1"]
    assert find_bad(_branches(6), lambda batch: 0) == []


def test_dict_returncode_result_is_understood():
    def check(batch):
        return {"returncode": 1 if "b3" in batch else 0}

    assert find_bad(_branches(6), check) == ["b3"]


def test_result_object_returncode_is_understood():
    def check(batch):
        return SimpleNamespace(returncode=0 if "b0" not in batch else 1)

    assert find_bad(_branches(6), check) == ["b0"]


def test_list_of_bad_branches_result_is_understood():
    def check(batch):
        return [branch for branch in batch if branch == "b4"]

    assert find_bad(_branches(8), check) == ["b4"]
    assert find_bad(_branches(8), lambda batch: []) == []


def test_single_string_branch_is_a_one_branch_batch():
    calls = []
    assert find_bad("only", _make_check(["only"], calls)) == ["only"]
    assert len(calls) == 1
