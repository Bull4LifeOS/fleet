"""Tests that build_prompt keeps every prompt field safe to pass as one argv.

``build_prompt`` is the shared path a row's fields and its brief take before
an adapter hands them to a child process as a single argv element. A NUL byte
in that text truncates the argument and a lone surrogate cannot be encoded as
UTF-8, so the child would fail to start -- and each adapter scrubbing its own
argv meant the agent could receive a different prompt than the lead built.
The builder now removes NUL bytes and replaces lone surrogates with the U+FFFD
replacement character once, for the row fields and the brief alike. Ordinary
unicode must come out untouched and the whole prompt must encode as UTF-8.
"""

import pytest

from superleader.agent_prompt import build_prompt


def _result_lines(prompt):
    """Return the lines of ``prompt`` that contain a RESULT marker."""
    return [line for line in prompt.splitlines() if "RESULT:" in line]


def test_nul_bytes_are_removed_from_row_fields():
    row = {"id": "a\x00id", "title": "ti\x00tle", "body": "bo\x00dy"}

    prompt = build_prompt(row)

    assert "\x00" not in prompt
    assert prompt.index("aid") < prompt.index("title") < prompt.index("body")
    assert len(_result_lines(prompt)) == 1


def test_nul_bytes_are_removed_from_a_prompt_alias_body():
    row = {"id": "r1", "title": "T", "prompt": "al\x00ias \x00 body"}

    prompt = build_prompt(row)

    assert "\x00" not in prompt
    assert "alias  body" in prompt
    assert len(_result_lines(prompt)) == 1


def test_lone_surrogates_in_row_fields_are_replaced():
    row = {"id": "r2", "title": "ti\ud800tle", "body": "bo\udfffdy"}

    prompt = build_prompt(row)

    assert "\ud800" not in prompt
    assert "\udfff" not in prompt
    assert "ti\ufffdtle" in prompt
    assert "bo\ufffddy" in prompt
    prompt.encode("utf-8")


def test_nul_and_lone_surrogate_are_scrubbed_from_title_and_brief():
    title = "Ti\x00tle \ud800 end"
    brief = "BRI\x00EF \udfff CHECK"

    prompt = build_prompt({"id": "r3", "title": title}, brief)

    assert "\x00" not in prompt
    assert "\ud800" not in prompt
    assert "\udfff" not in prompt
    assert "Title \ufffd end" in prompt
    assert "BRIEF \ufffd CHECK" in prompt
    prompt.encode("utf-8")


def test_bytes_field_with_nul_and_invalid_bytes_stays_scrubbed():
    # b"\xff" decodes to U+FFFD already; the NUL must still be dropped.
    row = {"id": "r4", "title": b"a\x00b\xff"}

    prompt = build_prompt(row)

    assert "ab\ufffd" in prompt
    assert "\x00" not in prompt
    prompt.encode("utf-8")


def test_nul_only_field_reads_as_missing():
    # A field that scrubs away to nothing carries no text, so it behaves like
    # a blank field rather than leaving an empty part in the prompt. A lone
    # surrogate instead becomes U+FFFD, the visible marker for lost text.
    prompt = build_prompt({"id": "r5", "title": "\x00\x00", "body": "Body"})

    assert prompt.index("r5") < prompt.index("Body")
    assert prompt.split("\n\n").count("") == 0
    with pytest.raises(ValueError):
        build_prompt({"title": "\x00"})
    assert build_prompt({"title": "\ud800"}).split("\n\n")[0] == "\ufffd"


def test_ordinary_unicode_is_unchanged_and_prompt_encodes_as_utf8():
    row = {"id": "r6", "title": "Café — 日本語 \U0001f389 e\u0301", "body": "漢字テスト ✓"}
    brief = "Brief — ünïcode ✓"

    prompt = build_prompt(row, brief)

    assert "Café — 日本語 \U0001f389 e\u0301" in prompt
    assert "漢字テスト ✓" in prompt
    assert "Brief — ünïcode ✓" in prompt
    prompt.encode("utf-8")


def test_single_result_line_stays_last_after_scrubbing():
    row = {"id": "r7", "title": "t\x00\ud800"}
    brief = "b\x00\ud800"

    prompt = build_prompt(row, brief)

    lines = _result_lines(prompt)
    assert len(lines) == 1
    assert prompt.splitlines()[-1] == lines[0]
