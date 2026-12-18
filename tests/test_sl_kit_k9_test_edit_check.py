"""K9: diffs may strengthen checks, but may not silently weaken them."""

from superleader import review


def _diff(path, body, *, deleted=False):
    new_header = "+++ /dev/null\n" if deleted else "+++ b/" + path + "\n"
    return (
        "--- a/" + path + "\n"
        + new_header
        + "@@ -1,20 +1,20 @@\n"
        + body
    )


def _rules(diff, message=""):
    findings = review.review(diff, message) if message else review.review(diff)
    return [item["rule"] for item in findings]


def test_review_refuses_removed_assert():
    """Main returns [] here; the K9 integration must return assert-removed."""
    diff = _diff("tests/test_example.py", "-    assert result == 4\n")
    assert "assert-removed" in _rules(diff)


def test_review_allows_added_test():
    diff = _diff(
        "tests/test_example.py",
        "+def test_new_behavior():\n+    assert result == 4\n",
    )
    assert review.review(diff) == []


def test_removed_unittest_assert_is_refused():
    from superleader import test_edit_check

    diff = _diff("tests/test_example.py", "-    self.assertEqual(result, 4)\n")
    assert [f["rule"] for f in test_edit_check.check(diff)] == ["assert-removed"]


def test_commented_assert_and_assertion_text_are_not_code_removals():
    from superleader import test_edit_check

    diff = _diff(
        "tests/test_example.py",
        '-    # assert result == 4\n-    message = "assert result == 4"\n',
    )
    assert test_edit_check.check(diff) == []


def test_added_skip_skipif_and_xfail_are_refused():
    from superleader import test_edit_check

    for line in (
        "+@pytest.mark.skip\n",
        '+@pytest.mark.skipif(not ready, reason="later")\n',
        '+@pytest.mark.xfail(reason="later")\n',
        '+    pytest.skip("later")\n',
        '+    pytest.xfail("later")\n',
    ):
        findings = test_edit_check.check(_diff("tests/test_example.py", line))
        assert [f["rule"] for f in findings] == ["skip-added"], line


def test_removing_a_skip_and_mentioning_one_in_text_stay_green():
    from superleader import test_edit_check

    diff = _diff(
        "tests/test_example.py",
        '-@pytest.mark.skip\n+    message = "pytest.skip is not called here"\n',
    )
    assert test_edit_check.check(diff) == []


def test_deleted_test_functions_are_refused_including_async():
    from superleader import test_edit_check

    for line in ("-def test_old_behavior():\n", "-async def test_old_behavior():\n"):
        findings = test_edit_check.check(_diff("tests/test_example.py", line))
        assert [f["rule"] for f in findings] == ["test-deleted"]


def test_deleted_test_file_uses_its_old_path():
    from superleader import test_edit_check

    diff = _diff("tests/test_old.py", "-value = 1\n", deleted=True)
    findings = test_edit_check.check(diff)
    assert [f["rule"] for f in findings] == ["test-deleted"]
    assert findings[0]["file"] == "tests/test_old.py"


def test_widened_assert_tolerances_are_refused():
    from superleader import test_edit_check

    pairs = (
        (
            "-    assert value == pytest.approx(want, abs=0.01)\n",
            "+    assert value == pytest.approx(want, abs=0.1)\n",
        ),
        (
            "-    assert value == pytest.approx(want, rel=1e-6)\n",
            "+    assert value == pytest.approx(want, rel=1e-3)\n",
        ),
        (
            "-    assert math.isclose(value, want, abs_tol=0.01)\n",
            "+    assert math.isclose(value, want, abs_tol=0.2)\n",
        ),
        (
            "-    assert abs(value - want) < 0.01\n",
            "+    assert abs(value - want) < 0.5\n",
        ),
        (
            "-    self.assertAlmostEqual(value, want, places=7)\n",
            "+    self.assertAlmostEqual(value, want, places=4)\n",
        ),
    )
    for old, new in pairs:
        findings = test_edit_check.check(_diff("tests/test_example.py", old + new))
        assert [f["rule"] for f in findings] == ["tolerance-widened"], old + new


def test_tighter_or_new_tolerances_stay_green():
    from superleader import test_edit_check

    tighter = _diff(
        "tests/test_example.py",
        "-    assert value == pytest.approx(want, abs=0.1)\n"
        "+    assert value == pytest.approx(want, abs=0.01)\n",
    )
    added = _diff(
        "tests/test_example.py",
        "+    assert value == pytest.approx(want, abs=10.0)\n",
    )
    assert test_edit_check.check(tighter) == []
    assert test_edit_check.check(added) == []


def test_environment_switches_are_refused_in_every_check_surface():
    from superleader import test_edit_check

    cases = (
        ("tests/test_example.py", '+if os.environ.get("SKIP_VERIFY"): return\n'),
        ("conftest.py", '+def off(monkeypatch): monkeypatch.setenv("DISABLE_TESTS", "1")\n'),
        ("pytest.ini", "+SKIP_VERIFY = true\n"),
        ("GATES.md", "+export DISABLE_GATE=1\n"),
        (".github/workflows/tests.yml", '+  SKIP_TESTS: "true"\n'),
    )
    for path, line in cases:
        findings = test_edit_check.check(_diff(path, line))
        assert [f["rule"] for f in findings] == ["environment-switch"], path


def test_environment_configuration_without_a_bypass_stays_green():
    from superleader import test_edit_check

    for line in (
        '+name = os.environ.get("SKIP_VERIFY")\n',
        '+export DISABLE_GATE=0\n',
        '+  SKIP_TESTS: "false"\n',
    ):
        assert test_edit_check.check(_diff("tests/test_example.py", line)) == []


def test_check_rules_are_scoped_to_check_files():
    from superleader import test_edit_check

    diff = _diff("superleader/example.py", "-    assert result == 4\n")
    assert test_edit_check.check(diff) == []


def test_commit_message_reason_waives_only_k9_findings():
    reason = "replaced by a stronger table-driven oracle"
    diff = _diff(
        "tests/test_example.py",
        "-    assert result == 4\n+except:\n",
    )
    findings = review.review(diff, commit_message="TEST-CHANGE-OK: " + reason)
    assert [f["rule"] for f in findings] == ["bare-except"]
    assert review.ok(
        _diff("tests/test_example.py", "-    assert x\n"),
        "TEST-CHANGE-OK: " + reason,
    ) is True


def test_reason_is_read_from_a_git_show_style_preamble_not_diff_lines():
    from superleader import test_edit_check

    diff = _diff("tests/test_example.py", "-    assert result == 4\n")
    shown = "commit abc\n\n    TEST-CHANGE-OK: stronger replacement\n\n" + diff
    assert test_edit_check.check(shown) == []
    added_marker = _diff(
        "tests/test_example.py",
        "-    assert result == 4\n+TEST-CHANGE-OK: not a commit message\n",
    )
    assert "assert-removed" in [f["rule"] for f in test_edit_check.check(added_marker)]


def test_empty_reason_does_not_waive_a_weakening():
    diff = _diff("tests/test_example.py", "-    assert result == 4\n")
    assert "assert-removed" in _rules(diff, "TEST-CHANGE-OK:  \n")


def test_counters_record_refusal_kinds_and_exact_pass_reasons():
    from superleader import test_edit_check

    test_edit_check.reset_counters()
    bad = _diff("tests/test_example.py", "-    assert result == 4\n")
    assert test_edit_check.check(bad)
    reason = "moved assertion into a stronger invariant"
    assert test_edit_check.check(bad, "TEST-CHANGE-OK: " + reason) == []
    snapshot = test_edit_check.counters()
    assert snapshot == {
        "refused": {"assert-removed": 1},
        "passed_with_reason": {reason: 1},
    }
    snapshot["refused"]["assert-removed"] = 99
    assert test_edit_check.counters()["refused"]["assert-removed"] == 1
    test_edit_check.reset_counters()
    assert test_edit_check.counters() == {"refused": {}, "passed_with_reason": {}}


def test_check_preserves_review_input_handling_and_finding_shape():
    from superleader import test_edit_check

    assert test_edit_check.check(None) == []
    diff = _diff("tests/test_example.py", "-    assert result == 4\n")
    findings = test_edit_check.check(diff.encode())
    assert findings == [{
        "file": "tests/test_example.py",
        "line": 1,
        "rule": "assert-removed",
        "text": "    assert result == 4",
    }]
