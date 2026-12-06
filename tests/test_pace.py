from superleader import pace


def test_left_and_target_basic():
    r = pace.pace(50.0, 10.0, [], stop_pct=97.0, bonus_pct=0.0)
    assert r["left_pct"] == 47.0
    assert r["target_pct_h"] == 4.7
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"


def test_done_when_left_zero():
    r = pace.pace(97.0, 10.0, [])
    assert r["left_pct"] == 0
    assert r["verdict"] == "DONE"


def test_bonus_adds_to_left():
    r = pace.pace(97.0, 5.0, [], bonus_pct=3.0)
    assert r["left_pct"] == 3.0
    assert r["verdict"] != "DONE"


def test_actual_needs_two_readings():
    now = 100000
    hist = [(now - 1000, 10.0)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "NO PACE YET"


def test_actual_needs_twenty_min_apart():
    now = 100000
    hist = [(now - 600, 10.0), (now - 300, 12.0)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] is None


def test_actual_rise_per_hour():
    t0 = 100000
    hist = [(t0, 10.0), (t0 + 3600, 20.0)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] == 10.0


def test_last_two_hours_window():
    t0 = 100000
    # old reading 3h ago ignored, recent pair used
    hist = [(t0 - 3 * 3600, 0.0), (t0 - 1800, 10.0), (t0, 20.0)]
    r = pace.pace(20.0, 5.0, hist)
    # window from t0-7200: includes (t0-1800,10),(t0,20) => 20 pct/h? (10/0.5)=20
    assert r["actual_pct_h"] == 20.0


def test_slow_verdict():
    t0 = 100000
    hist = [(t0, 10.0), (t0 + 3600, 12.0)]  # 2 pct/h
    r = pace.pace(20.0, 5.0, hist)  # left 77, target 15.4, 2 < 0.7*15.4
    assert r["verdict"] == "SLOW"


def test_fast_verdict():
    t0 = 100000
    hist = [(t0, 10.0), (t0 + 3600, 40.0)]  # 30 pct/h
    r = pace.pace(20.0, 5.0, hist)  # target 15.4, 30 > 1.3*15.4
    assert r["verdict"] == "FAST"


def test_on_pace_verdict():
    t0 = 100000
    hist = [(t0, 10.0), (t0 + 3600, 25.0)]  # 15 pct/h
    r = pace.pace(20.0, 5.0, hist)  # target 15.4, within
    assert r["verdict"] == "ON PACE"


def test_reset_fall_starts_new_history():
    t0 = 100000
    # high 80, then fall to 20 (60 drop), then rise
    hist = [(t0, 80.0), (t0 + 3600, 20.0), (t0 + 7200, 25.0)]
    r = pace.pace(20.0, 5.0, hist)
    # after fall, only (t0+7200,25) remains -> no pair -> None
    assert r["actual_pct_h"] is None


def test_reset_fall_excludes_fall_reading():
    t0 = 100000
    # fall reading at t0+3600 should not pair with later reading
    hist = [(t0, 80.0), (t0 + 3600, 20.0), (t0 + 7200, 22.0), (t0 + 10800, 24.0)]
    r = pace.pace(20.0, 5.0, hist)
    # fresh: (t0+7200,22),(t0+10800,24): gap 3600, rise 2/1=2
    assert r["actual_pct_h"] == 2.0


def test_reset_threshold_exactly_50():
    t0 = 100000
    hist = [(t0, 80.0), (t0 + 3600, 30.0)]  # drop 50
    r = pace.pace(20.0, 5.0, hist)
    # fall excluded, only none -> None
    assert r["actual_pct_h"] is None
