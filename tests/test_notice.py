import json

from superleader import dm_rules, notice


def test_disallowed_returns_none():
    assert notice.build("hello there") is None
    assert notice.build("DONE the work") is None
    assert notice.build("") is None
    assert notice.build("HELP thanks") is None


def test_allowed_has_text_and_content():
    p = notice.build("HELP need a hand")
    assert isinstance(p, dict)
    assert p["text"] == "HELP need a hand"
    assert p["content"] == "HELP need a hand"


def test_json_serializable():
    p = notice.build("FIX the bug")
    assert json.loads(json.dumps(p)) == p


def test_prefix_skipped():
    p = notice.build("lead -> worker: FIX the bug")
    assert p["text"] == "lead -> worker: FIX the bug"


def test_key_refused():
    assert notice.build("HELP token sk-abcdefghijklmnopqrstuvwxyz") is None


def test_alias_names():
    for name in ("payload", "render", "make", "build_payload", "notice"):
        fn = getattr(notice, name)
        assert fn("HELP x") == {"text": "HELP x", "content": "HELP x"}
        assert fn("nope") is None


def test_import():
    import superleader.notice  # noqa
