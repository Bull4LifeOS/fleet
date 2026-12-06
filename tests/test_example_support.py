import threading

import examples.support as support


def test_start_and_stop_no_thread_leak():
    before = threading.active_count()
    server, base_url = support.serve()
    assert "127.0.0.1" in base_url
    support.stop(server)
    after = threading.active_count()
    assert after <= before + 1


def test_context_manager():
    with support.demo_board() as (server, base_url):
        assert base_url.startswith("http://127.0.0.1:")


def test_seed_rows():
    with support.serve() as (server, base_url):
        rows = support.seed_rows(base_url, [("t1", "me", 1, 1), ("t2", "me", 2, 1)])
        assert len(rows) == 2
        assert all("id" in r for r in rows)


def test_section_prints(capsys):
    support.section("Hello section")
    out = capsys.readouterr().out
    assert "Hello section" in out


def test_seed_default_rows():
    with support.serve() as (server, base_url):
        rows = support.seed_rows(base_url)
        assert len(rows) == len(support.DEFAULT_ROWS)
