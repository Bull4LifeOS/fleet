import pytest

pytest.importorskip("superleader.notify")
pytest.importorskip("superleader.notice")

from superleader import notice_batch, dm_rules


def test_basic():
    notices = ["HELP need hand", "DONE finished", "FIX bug"]
    res = notice_batch.send(notices, dry_run=True)
    print(type(res), list(res))
    print("sent", res["sent"], "rejected", res["rejected"], "total", res["total"])
    assert res["rejected"] == 1
    assert res["sent"] == 2
    assert len(res) == 3


def test_per_item():
    notices = ["HELP a", "HELP b"]
    res = notice_batch.send(notices, dry_run=True)
    for r in res:
        assert r["dry_run"] is True
