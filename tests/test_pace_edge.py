"""Edge-case tests for superleader.pace with messy real-world input.

pace() is a pure function: it takes no paths and makes no I/O, subprocess
or network calls, so the path and injected-failure tests pin exactly that
(a path-like string is just bad numeric/history input, and a failing
history iterable is the closest thing to a failing file-backed source).
Tests that found a bug say so in their docstring.
"""

import builtins
import math
import socket
import subprocess
from decimal import Decimal
from fractions import Fraction

from superleader import pace


def test_all_none_inputs_pin_existing_missing_handling():
    """Pin existing behaviour: None scalars count as 0, with default stop 97."""
    r = pace.pace(None, None, None)
    assert r["left_pct"] == 97.0
    assert r["target_pct_h"] == float("inf")
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"
    # An explicit stop_pct=None also counted as 0 before hardening.
    r = pace.pace(None, None, None, stop_pct=None, bonus_pct=None)
    assert r["left_pct"] == 0.0
    assert r["target_pct_h"] == 0.0
    assert r["verdict"] == "DONE"


def test_empty_history_variants_give_no_pace_yet():
    """Pin existing behaviour: empty/missing history means no rate yet."""
    for hist in (None, [], (), ""):
        r = pace.pace(20.0, 5.0, hist)
        assert r["actual_pct_h"] is None
        assert r["verdict"] == "NO PACE YET"


def test_wrong_type_scalars_fall_back_instead_of_crashing():
    """Bug found: string/list/object percents and hours raised TypeError."""
    class BadFloat:
        def __float__(self):
            raise RuntimeError("boom")

    for bad in ("café 🎉", [], {}, {"pct": 1}, b"\xff", object(), BadFloat()):
        r = pace.pace(bad, 10.0, [])
        assert r["left_pct"] == 97.0
        assert r["verdict"] == "NO PACE YET"
    r = pace.pace(50.0, "soon", [])
    assert r["left_pct"] == 47.0
    assert r["target_pct_h"] == float("inf")
    r = pace.pace(50.0, 10.0, [], stop_pct="never")
    assert r["left_pct"] == 0.0
    assert r["verdict"] == "DONE"
    r = pace.pace(50.0, 10.0, [], bonus_pct={})
    assert r["left_pct"] == 47.0
    r = pace.pace(50.0, BadFloat(), [])
    assert r["target_pct_h"] == float("inf")


def test_numeric_strings_are_coerced_for_scalars_and_readings():
    """Bug found: "50"/"10" scalars and reading fields raised TypeError."""
    r = pace.pace("50.0", "10", [], stop_pct="97", bonus_pct="3")
    assert r["left_pct"] == 50.0
    assert r["target_pct_h"] == 5.0
    r = pace.pace(20.0, 5.0, [("100000", "10"), ("103600", "20")])
    assert r["actual_pct_h"] == 10.0
    assert r["verdict"] == "SLOW"


def test_wrong_type_history_and_junk_readings_are_skipped():
    """Bug found: history=123 raised TypeError; junk readings must be skipped."""
    for hist in (123, 4.5, object(), {"a": 1}, b"abc\xff"):
        r = pace.pace(20.0, 5.0, hist)
        assert r["actual_pct_h"] is None
        assert r["verdict"] == "NO PACE YET"
    hist = [
        None, 42, "ab", (), (1,), {"ts": 1}, {1, 2}, (None, 10.0),
        (100000, None), (100000, 10.0), (103600, 20.0),
    ]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] == 10.0


def test_decimal_and_fraction_numbers_are_coerced():
    """Bug found: Decimal inputs raised TypeError on float subtraction."""
    hist = [(Decimal("100000"), Decimal("10")), (Decimal("103600"), Decimal("20"))]
    r = pace.pace(Decimal("20"), Decimal("5"), hist)
    assert r["actual_pct_h"] == 10.0
    r = pace.pace(Fraction(50, 1), Fraction(10, 1), [])
    assert r["left_pct"] == 47.0
    assert r["target_pct_h"] == 4.7


def test_nonfinite_scalars_are_treated_as_missing():
    """Bug found: NaN bonus gave left_pct NaN; NaN used/hours gave DONE/ON PACE."""
    nan = float("nan")
    inf = float("inf")
    for bad in (nan, inf, float("-inf")):
        r = pace.pace(bad, 10.0, [])
        assert r["left_pct"] == 97.0
        assert math.isfinite(r["left_pct"])
    for bad in (nan, inf, float("-inf")):
        r = pace.pace(50.0, 10.0, [], bonus_pct=bad)
        assert r["left_pct"] == 47.0
    hist = [(100000, 10.0), (103600, 20.0)]
    for bad in (nan, inf, float("-inf")):
        r = pace.pace(20.0, bad, hist)
        assert r["target_pct_h"] == float("inf")
        assert r["verdict"] == "SLOW"
    # stop_pct fallback matches the pre-existing None -> 0.0 handling.
    r = pace.pace(50.0, 10.0, [], stop_pct=nan)
    assert r["left_pct"] == 0.0
    assert math.isfinite(r["left_pct"])


def test_nonfinite_or_complex_readings_are_skipped():
    """Bug found: NaN pct gave actual NaN/ON PACE; complex pct raised TypeError."""
    nan = float("nan")
    inf = float("inf")
    bad_hists = [
        [(nan, 10.0), (103600, 20.0)],
        [(100000, nan), (103600, 20.0)],
        [(100000, 10.0), (inf, 20.0)],
        [(100000, 10.0), (103600, inf)],
        [(100000, "nan"), (103600, 20.0)],
        [(100000, 10.0), (103600, "inf")],
    ]
    for hist in bad_hists:
        r = pace.pace(20.0, 5.0, hist)
        assert r["actual_pct_h"] is None
        assert r["verdict"] == "NO PACE YET"
    hist = [(100000, 10.0 + 2j), (103600, 20.0), (107200, 30.0)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] == 10.0


def test_negative_hours_and_oversized_negative_bonus_are_clamped():
    """Bug found: negative hours gave a negative target; oversized negative
    bonus gave a negative left_pct that was not DONE."""
    hist = [(100000, 10.0), (103600, 20.0)]
    r = pace.pace(20.0, -5.0, [])
    assert r["left_pct"] == 77.0
    assert r["target_pct_h"] == float("inf")
    r = pace.pace(20.0, -5.0, hist)
    assert r["target_pct_h"] == float("inf")
    assert r["verdict"] == "SLOW"
    r = pace.pace(97.0, 10.0, [], bonus_pct=-10.0)
    assert r["left_pct"] == 0.0
    assert r["target_pct_h"] == 0.0
    assert r["verdict"] == "DONE"
    # A small negative bonus still reduces what is left, as before.
    r = pace.pace(90.0, 10.0, [], bonus_pct=-3.0)
    assert r["left_pct"] == 4.0
    assert r["target_pct_h"] == 0.4


def test_boundary_percents_hours_span_and_window():
    """Pin boundary behaviour: 0/97/over percents, zero hours, exact spans."""
    assert pace.TWO_HOURS == 7200
    assert pace.TWENTY_MIN == 1200
    assert pace.pace(0.0, 10.0, [])["left_pct"] == 97.0
    assert pace.pace(97.0, 10.0, [])["verdict"] == "DONE"
    assert pace.pace(150.0, 10.0, [])["left_pct"] == 0.0
    assert pace.pace(150.0, 10.0, [])["verdict"] == "DONE"
    assert pace.pace(50.0, 0, [])["target_pct_h"] == float("inf")
    r = pace.pace(97.0, 0, [])
    assert r["target_pct_h"] == 0.0
    assert r["verdict"] == "DONE"
    assert pace.pace(50.0, 1e-12, [])["target_pct_h"] == 47.0 / 1e-12
    # Span: 1199s is too short, exactly 20 minutes counts.
    assert pace.pace(20.0, 5.0, [(100000, 0.0), (101199, 10.0)])["actual_pct_h"] is None
    assert pace.pace(20.0, 5.0, [(100000, 0.0), (101200, 10.0)])["actual_pct_h"] == 30.0
    # Window: a reading exactly TWO_HOURS before the last still counts.
    r = pace.pace(20.0, 5.0, [(100000 - 7200, 0.0), (100000, 20.0)])
    assert r["actual_pct_h"] == 10.0
    r = pace.pace(20.0, 5.0, [(100000 - 7201, 0.0), (100000, 20.0)])
    assert r["actual_pct_h"] is None


def test_unicode_and_very_long_strings_do_not_crash():
    """Bug found: unicode/non-numeric scalar strings raised TypeError."""
    r = pace.pace("café 🎉 résumé", 10.0, [])
    assert r["left_pct"] == 97.0
    # Unicode decimal digits coerce like ASCII digits.
    r = pace.pace("٥٠", 10.0, [])
    assert r["left_pct"] == 47.0
    # A 10000-digit number overflows float to inf, so it counts as missing.
    r = pace.pace("9" * 10000, 10.0, [])
    assert r["left_pct"] == 97.0
    assert r["verdict"] == "NO PACE YET"
    r = pace.pace(50.0, 10.0, "é" * 100000)
    assert r["actual_pct_h"] is None
    hist = [("é" * 10000, "🎉" * 10000), (100000, 10.0), (103600, 20.0)]
    r = pace.pace(50.0, 10.0, hist)
    assert r["actual_pct_h"] == 10.0


def test_windows_style_path_strings_are_just_bad_input():
    """Bug found: a Windows-style path as used_pct raised TypeError.

    pace() has no path parameters and must not touch the filesystem, so a
    path-like string is simply unparseable numeric/history input.
    """
    r = pace.pace(r"C:\Users\board\pace.json", 10.0, [])
    assert r["left_pct"] == 97.0
    r = pace.pace(50.0, r"D:\hours\left.txt", [])
    assert r["left_pct"] == 47.0
    assert r["target_pct_h"] == float("inf")
    r = pace.pace(50.0, 10.0, r"C:\board\history.json")
    assert r["actual_pct_h"] is None
    hist = [(r"C:\board\a.json", 10.0), (100000, 10.0), (103600, 20.0)]
    r = pace.pace(50.0, 10.0, hist)
    assert r["actual_pct_h"] == 10.0


def test_bool_inputs_are_treated_as_missing():
    """Bug found: True silently acted as 1 percent / 1 hour / a reading."""
    hist = [(100000, True), (103600, 20.0)]
    r = pace.pace(True, True, hist)
    assert r["left_pct"] == 97.0
    assert r["target_pct_h"] == float("inf")
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"
    assert pace.pace(50.0, False, [])["target_pct_h"] == float("inf")
    assert pace.pace(False, 10.0, [])["left_pct"] == 97.0


def test_failing_history_iterable_keeps_partial_readings():
    """Bug found: a generator raising mid-iteration crashed list(history)."""
    def bad_gen():
        yield (100000, 10.0)
        yield (103600, 20.0)
        raise RuntimeError("boom")

    r = pace.pace(20.0, 5.0, bad_gen())
    assert r["actual_pct_h"] == 10.0

    class BadIter:
        def __iter__(self):
            raise RuntimeError("boom")

    r = pace.pace(20.0, 5.0, BadIter())
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"


def test_pace_makes_no_io_subprocess_or_network_calls(monkeypatch):
    """Pin purity: injected failures of open/socket/subprocess never fire.

    Fakes are installed so any I/O, subprocess or network attempt by pace()
    would explode here; no real network or subprocess is involved.
    """
    def boom(*args, **kwargs):
        raise AssertionError("pace must not do I/O")

    monkeypatch.setattr(builtins, "open", boom)
    monkeypatch.setattr(socket, "socket", boom)
    monkeypatch.setattr(subprocess, "Popen", boom)
    monkeypatch.setattr(subprocess, "run", boom)
    r = pace.pace(20.0, 5.0, [(100000, 10.0), (103600, 20.0)])
    assert r["actual_pct_h"] == 10.0
    assert r["verdict"] == "SLOW"


def test_very_long_history_duplicate_and_out_of_order_timestamps():
    """Pin behaviour for long histories and odd timestamp orderings."""
    hist = [(100000 + i * 60, 10.0) for i in range(20000)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] == 0.0
    assert r["verdict"] == "SLOW"
    r = pace.pace(20.0, 5.0, [(100000, 10.0), (100000, 20.0), (103600, 30.0)])
    assert r["actual_pct_h"] == 20.0
    assert r["verdict"] == "ON PACE"
    r = pace.pace(20.0, 5.0, [(103600, 20.0), (100000, 10.0)])
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"


def test_huge_numbers_do_not_crash():
    """Bug found: int inputs too large for float raised OverflowError."""
    r = pace.pace(10**400, 10.0, [])
    assert r["left_pct"] == 97.0
    assert r["verdict"] == "NO PACE YET"
    r = pace.pace(50.0, 10**400, [])
    assert r["target_pct_h"] == float("inf")
    r = pace.pace(20.0, 5.0, [(10**400, 10.0), (10**400 + 3600, 20.0)])
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"
    r = pace.pace(1e308, 1e308, [])
    assert r["left_pct"] == 0.0
    assert r["verdict"] == "DONE"
    r = pace.pace(20.0, 1e-308, [])
    assert r["target_pct_h"] == float("inf")
    assert r["verdict"] == "NO PACE YET"
    r = pace.pace(20.0, 5.0, [(-1e308, 10.0), (1e308, 20.0)])
    assert r["actual_pct_h"] is None
