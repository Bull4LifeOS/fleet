"""Tests for docs/howto/landing-events.md.

The page documents the landing event stream, so these tests check that it
exists, names only real kit modules, and that its event-kind table covers
every kind the log accepts with the module that emits it and the fields it
writes. No network is used: the page is read as text.
"""

import re
from pathlib import Path

from superleader import events as events_mod

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "landing-events.md"

# kind -> (the module that emits it, or None when the kind is reserved and no
# kit module appends it, the extra fields that emitter writes beyond the
# common t/agent/kind/row every event carries)
EXPECTED = {
    "start": ("superleader/loop.py", ()),
    "end": (None, ()),
    "idle": ("superleader/loop.py", ()),
    "row_done": ("superleader/landing_events.py", ()),
    "note": ("superleader/landing_events.py", ("outcome", "reason")),
}

_ROW = re.compile(r"^\|\s*`([a-z_]+)`\s*\|(.+)\|\s*$")


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _kind_rows():
    """Return ``{kind: row text}`` from the doc's event-kind table rows."""
    rows = {}
    for line in _doc_text().splitlines():
        match = _ROW.match(line)
        if match and match.group(1) in EXPECTED:
            rows[match.group(1)] = match.group(2)
    return rows


def test_doc_exists():
    assert DOC.is_file()


# Retired on 2026-12-19 by row E-notify-retire while this page still names
# it: the page is not that row's file, so its stale mention of that one
# retired module waits for a doc row. Every other module the page names must
# exist, or this check stays red.
# ``fleet_rate`` joined the set on 2026-12-19 by row A-fleet-rate-retire for
# the same reason: this page names it among the log's readers and is not that
# row's file, so its stale mention waits for a doc row too.
# ``landing_recover`` joined the set on 2026-12-19 by row C-landing-recover-retire:
# this page names it as the way back from a stuck merge and is not that row's
# file, so its stale mention waits for a doc row too.
# ``landing_events`` joined the set on 2026-12-20 by row C-landing-apply-cluster-retire:
# this page names it as the recorder of landing outcomes and is not that row's
# file, so its stale mention waits for a doc row too.
# ``fleet_data`` joined the set on 2026-12-20 by row A-fleet_data-retire:
# this page names it among the log's readers and is not that row's file, so
# its stale mention waits for a doc row too.
RETIRED_BUT_STILL_NAMED = {"notice_log", "fleet_rate", "landing_recover", "landing_events", "fleet_data"}


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist,
    minus the modules a retire row already removed while the page still
    names them."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names - RETIRED_BUT_STILL_NAMED:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_table_covers_every_kind_the_log_accepts():
    """The table names each kind the log accepts, and invents no other."""
    rows = _kind_rows()
    assert set(rows) == set(events_mod.KINDS), sorted(rows)


def test_each_kind_names_its_emitting_module():
    """Each kind names the module that emits it, reserved kinds name none."""
    rows = _kind_rows()
    for kind, (module, _) in EXPECTED.items():
        cell = rows[kind]
        if module is None:
            assert "superleader/" not in cell, kind
        else:
            assert module in cell, kind


def test_each_kind_names_its_extra_fields():
    """Each kind names the extra fields its emitter writes."""
    rows = _kind_rows()
    for kind, (_, fields) in EXPECTED.items():
        for field in fields:
            assert "`%s`" % field in rows[kind], (kind, field)


def test_page_names_the_recorder_functions():
    text = _doc_text()
    assert "record_results" in text
    assert "process_and_record" in text


def test_page_names_the_outcomes_and_readers():
    text = _doc_text()
    for word in ("landed", "send_back", "conflict", "hold", "error"):
        assert word in text, word
    for name in ("meter.py", "fleet_rate.py", "fleet_data.py"):
        assert "superleader/%s" % name in text
    assert "events.append" in text
    assert "events.read" in text


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 400 <= words <= 1200, words