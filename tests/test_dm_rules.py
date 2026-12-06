from superleader import dm_rules


def test_allowed_ask_word_is_ok():
    r = dm_rules.classify("HELP need a hand")
    assert r["ok"] is True
    assert r["kind"] == "HELP"
    assert r["why"] == ""


def test_prefix_is_skipped():
    r = dm_rules.classify("lead -> worker: FIX the bug")
    assert r["ok"] is True
    assert r["kind"] == "FIX"


def test_no_ask_word():
    r = dm_rules.classify("hello there")
    assert r["ok"] is False
    assert r["why"] == "no ask word"
    assert r["kind"] == "hello"


def test_ack_goes_on_row():
    r = dm_rules.classify("HELP thanks")
    assert r["ok"] is False
    assert r["why"] == "an ack goes on the row, not in a DM"


def test_status_goes_on_row():
    r = dm_rules.classify("DONE the work")
    assert r["ok"] is False
    assert r["why"] == "status goes on the row"
    assert r["kind"] == "DONE"


def test_key_hex_refused():
    r = dm_rules.classify("HELP here 0123456789abcdef0123456789abcdef")
    assert r["ok"] is False
    assert r["why"] == "looks like a key: never send one"


def test_key_sk_refused():
    r = dm_rules.classify("HELP token sk-abcdefghijklmnopqrstuvwxyz")
    assert r["ok"] is False
    assert r["why"] == "looks like a key: never send one"


def test_empty_text():
    r = dm_rules.classify("")
    assert r["ok"] is False
    assert r["kind"] is None


def test_ack_boundary_eight_words_not_ack():
    # 8 words total: not "under 8", so not treated as ack
    r = dm_rules.classify("HELP thanks ok noted done landed ready extra")
    # has non-ack word 'extra' anyway; use all ack words but 8 total
    r = dm_rules.classify("HELP thanks ok noted done landed ready thanks")
    assert r["ok"] is True


def test_ack_requires_trailing_ack_words():
    r = dm_rules.classify("HELP please advise")
    assert r["ok"] is True
