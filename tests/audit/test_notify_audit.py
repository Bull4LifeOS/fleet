"""Audit tests for ``superleader.notify`` (SL-GOAL, git32).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/notify.py`` end to
  end; prove each defect with a test that fails on the unmodified
  module, then fix the module minimally. Files: this new audit file
  plus bug fixes in ``superleader/notify.py`` only.
- BEST: keep the module's own house style - unreadable input degrades
  to no-sink / refused / swallowed dispatch failure, never raises out
  of ``notify()``; each fix mirrors that instead of inventing new
  error shapes (see the existing pins in
  ``tests/test_notify_edge.py`` and ``tests/test_notify_edge_extra.py``).
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3598 passed, 6 skipped. Module path confirmed:
  ``superleader/notify.py`` (643 lines, no ``__main__``/selftest).
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/notify.py``, burst_lander round 1): the brief has no
``FILES:`` heading the house parser can read, so the lander allowed
only this test file. Per that FIX this branch changes this file
only; the module fixes are a READY-PATCH for the lead to apply to
``superleader/notify.py``, each tied to its named xfail(strict) test
below (round 1 proved this patch: red 11 failed / 2 passed_PIN on
the unmodified module, green with the patch):

- explicit sink ignored (``test_explicit_*``,
  ``test_notifier_explicit_file_sink_only_writes_file``): build the
  sink list as ``sink in (None, "webhook") and url is not None`` /
  ``sink in (None, "file") and path is not None`` so an explicit
  sink selects only that sink.
- webhook entry probed payload-first with a no-op transport
  (``test_webhook_entry_point_*``,
  ``test_failing_webhook_entry_point_is_called_once``): call the
  first callable entry point once as ``func(url, payload,
  transport=transport, dry_run=False)`` (payload-first retry only
  on ``TypeError``), never substitute a dummy transport, and run
  the manual transport fallback only when no entry point consumed
  the call - a ``WebhookError`` from the entry point means it
  already reached its transport.
- file entry retried per alias
  (``test_failing_file_entry_point_is_tried_once``): break out of
  the alias loop after the first callable entry point, so one
  entry point gets one attempt (its three calling conventions),
  then the fallback writer.
- non-http(s) URL reaches transport
  (``test_non_http_webhook_url_never_reaches_transport``):
  ``_clean_url`` returns None unless the cleaned value starts with
  ``http://`` or ``https://`` (case-insensitive).
- alias kwargs discarded by explicit None
  (``test_alias_kwargs_survive_explicit_none_primary``): a
  ``_pop_alias`` helper pops every alias name and keeps the first
  non-None value, used for text/payload/url/path/sink/mode/dry_run.
- whitespace-only text ungated (``test_whitespace_only_text_is_
  refused_without_dm_rules``): a ``_is_blank`` helper (never raises)
  refuses blank bodies in both render branches even when
  ``dm_rules`` is unavailable.
- lone surrogate lost by fallback writer
  (``test_fallback_file_writer_tolerates_lone_surrogate_in_payload``):
  the fallback writer dumps with ``ensure_ascii=True`` so a lone
  surrogate escapes as ``\\udXXX`` instead of failing the UTF-8
  write after creating an empty file.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed,
so the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3598 passed, 6 skipped; this file 2 passed, 11 xfailed; full suite
3600 passed, 6 skipped, 11 xfailed. Applying the READY-PATCH
temporarily made all 11 defect tests XPASS(strict) (assertions
pass, markers bite), then the module was restored untouched.

Defect classes probed, each pinned by a test that was RED on the
unmodified module (see the "Bug found" docstrings):
explicit sink selection being ignored when the other target is also
given, the webhook entry point being called with swapped arguments
and a substituted no-op transport (so the real webhook module never
sent and a failing entry point was retried once per alias name), a
non-http(s) webhook URL reaching the transport, alias kwargs being
discarded when the primary name is explicitly None, whitespace-only
text producing an empty payload when dm_rules is unavailable, the
fallback file writer losing a payload that carries a lone surrogate,
and the file entry point being retried once per alias name.

Honest negatives (probed, no defect found): secret-shaped text is
refused before any sink, a positional http(s) string still routes to
the webhook sink, and the existing edge suites
(tests/test_notify_edge.py, tests/test_notify_edge_extra.py) already
pin hostile str/bytes/dict/path-like inputs.
"""

import json
import os
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from superleader import notify


def _spy_transport(calls):
    def transport(method, url, headers, body):
        calls.append((method, url, headers, body))
        return 200, b""

    return transport


@pytest.mark.xfail(strict=True, reason="audit defect: explicit sink=file still dispatched to webhook")
def test_explicit_file_sink_does_not_send_webhook():
    """Bug found: sink="file" with a webhook_url still dispatched to
    the webhook; an explicit sink must select only that sink."""
    calls = []
    result = notify.notify(
        "HELP please review the stuck row",
        sink="file",
        webhook_url="http://example.com/hook",
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert result["text"] == "HELP please review the stuck row"
    assert calls == []


@pytest.mark.xfail(strict=True, reason="audit defect: explicit sink=webhook still wrote file")
def test_explicit_webhook_sink_does_not_write_file(tmp_path):
    """Bug found: sink="webhook" with a path still wrote the file."""
    target = tmp_path / "out.json"
    result = notify.notify(
        "HELP please review the stuck row",
        sink="webhook",
        path=str(target),
    )
    assert result is not None
    assert result["text"] == "HELP please review the stuck row"
    assert not target.exists()


@pytest.mark.xfail(strict=True, reason="audit defect: Notifier sink=file still webhooked")
def test_notifier_explicit_file_sink_only_writes_file(tmp_path):
    """Bug found: Notifier(sink="file", ...) webhooked as well because
    the sink was ignored whenever a URL was also present."""
    calls = []
    target = tmp_path / "out.json"
    notifier = notify.Notifier(
        sink="file",
        path=str(target),
        webhook_url="http://example.com/hook",
        transport=_spy_transport(calls),
    )
    result = notifier.notify("HELP please review the stuck row")
    assert result is not None
    assert target.exists()
    assert calls == []


@pytest.mark.xfail(strict=True, reason="audit defect: webhook entry probed payload-first, swapped args")
def test_webhook_entry_point_receives_url_then_payload():
    """Bug found: the webhook entry point was probed as
    func(payload, url), the reverse of webhook.send(url, payload),
    so the real module always refused the call (the URL string was
    gated as payload text) and only the manual fallback ever sent."""
    seen = []

    def recorder(*args, **kwargs):
        seen.append((args, kwargs))
        return "sent-by-entry-point"

    calls = []
    spy = _spy_transport(calls)
    old = notify._webhook_mod
    notify._webhook_mod = SimpleNamespace(send=recorder)
    try:
        result = notify.notify(
            "HELP please review the stuck row",
            webhook_url="http://example.com/hook",
            transport=spy,
        )
    finally:
        notify._webhook_mod = old
    assert result == "sent-by-entry-point"
    assert len(seen) == 1
    args, kwargs = seen[0]
    assert args[0] == "http://example.com/hook"
    assert isinstance(args[1], dict)
    assert args[1]["text"] == "HELP please review the stuck row"
    assert kwargs["transport"] is spy


@pytest.mark.xfail(strict=True, reason="audit defect: no-op transport substituted for caller's None")
def test_webhook_entry_point_receives_none_transport_by_default():
    """Bug found: with no transport argument, notify substituted a
    no-op lambda before calling the webhook entry point, so the
    webhook module's own default transport could never send."""
    seen = []

    def recorder(*args, **kwargs):
        seen.append((args, kwargs))
        raise OSError("stop after recording")

    old = notify._webhook_mod
    notify._webhook_mod = SimpleNamespace(send=recorder)
    try:
        result = notify.notify(
            "HELP please review the stuck row",
            webhook_url="http://example.com/hook",
        )
    finally:
        notify._webhook_mod = old
    assert result is not None
    assert len(seen) == 1
    assert seen[0][1]["transport"] is None


@pytest.mark.xfail(strict=True, reason="audit defect: failing webhook entry retried once per alias")
def test_failing_webhook_entry_point_is_called_once():
    """Bug found: a failing webhook entry point was invoked once per
    alias name (send/post/deliver/dispatch/run all being the same
    function in the real module), multiplying transport attempts
    before the manual fallback ran."""
    calls = []

    def raiser(*args, **kwargs):
        calls.append(args[0])
        raise OSError("entry point down")

    fake = SimpleNamespace(send=raiser, post=raiser, deliver=raiser,
                           dispatch=raiser, run=raiser)
    old = notify._webhook_mod
    notify._webhook_mod = fake
    try:
        spy_calls = []
        result = notify.notify(
            "HELP please review the stuck row",
            webhook_url="http://example.com/hook",
            transport=_spy_transport(spy_calls),
        )
    finally:
        notify._webhook_mod = old
    assert result is not None
    assert result["text"] == "HELP please review the stuck row"
    assert len(calls) == 1
    # The manual fallback still delivers through the caller's transport.
    assert len(spy_calls) == 1
    assert spy_calls[0][1] == "http://example.com/hook"


@pytest.mark.xfail(strict=True, reason="audit defect: failing file entry retried once per alias name")
def test_failing_file_entry_point_is_tried_once(tmp_path):
    """Bug found: a failing file entry point was retried under every
    alias name (15 attempts for one write) before the fallback
    writer ran; one entry point deserves one attempt."""
    calls = []

    def raiser(*args, **kwargs):
        calls.append(1)
        raise OSError("file entry point down")

    fake = SimpleNamespace(write=raiser, save=raiser, write_notice=raiser,
                           append=raiser, dump=raiser)
    old = notify._notice_file_mod
    notify._notice_file_mod = fake
    try:
        target = tmp_path / "out.json"
        result = notify.notify(
            "HELP please review the stuck row", path=str(target))
    finally:
        notify._notice_file_mod = old
    assert result is not None
    assert result["text"] == "HELP please review the stuck row"
    # One entry point, up to its three calling conventions, then fallback.
    assert len(calls) <= 3
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written["text"] == "HELP please review the stuck row"


@pytest.mark.xfail(strict=True, reason="audit defect: non-http(s) URL handed to transport")
def test_non_http_webhook_url_never_reaches_transport():
    """Bug found: webhook_url="not a url" (and an ftp:// URL) was
    handed to the transport as if it were a webhook address; only
    http(s) URLs can name a webhook sink."""
    for bad_url in ("not a url", "ftp://example.com/hook", "example.com/hook"):
        calls = []
        result = notify.notify(
            "HELP please review the stuck row",
            webhook_url=bad_url,
            transport=_spy_transport(calls),
        )
        assert result is not None
        assert result["text"] == "HELP please review the stuck row"
        assert calls == []


@pytest.mark.xfail(strict=True, reason="audit defect: explicit None primary discards alias kwargs")
def test_alias_kwargs_survive_explicit_none_primary():
    """Bug found: text=None discarded the dm= alias (and likewise
    url=None discarded webhook_url=, path=None discarded file=), so
    an explicit None silently erased a usable alias value."""
    result = notify.notify(text=None, dm="HELP please review", dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please review"

    calls = []
    result = notify.notify(
        "HELP please review",
        url=None,
        webhook_url="http://example.com/hook",
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert [call[1] for call in calls] == ["http://example.com/hook"]


@pytest.mark.xfail(strict=True, reason="audit defect: whitespace-only text ungated without dm_rules")
def test_whitespace_only_text_is_refused_without_dm_rules(monkeypatch):
    """Bug found: with dm_rules unavailable, whitespace-only text
    returned an empty {"text": "", "content": ""} payload (and a
    whitespace text with a payload returned the payload ungated)
    instead of being refused like every other empty message."""
    monkeypatch.setattr(notify, "_dm_rules", None)
    assert notify.notify("   ", dry_run=True) is None
    assert notify.notify("   ", payload={"x": 1}, dry_run=True) is None


@pytest.mark.xfail(strict=True, reason="audit defect: fallback writer loses lone-surrogate payload")
def test_fallback_file_writer_tolerates_lone_surrogate_in_payload(
    tmp_path, monkeypatch
):
    """Bug found: with the notice_file module unavailable, a payload
    value carrying a lone surrogate made the fallback writer create
    an empty file and fail the write (swallowed by the caller), so
    the notice was lost. The written line must round-trip."""
    monkeypatch.setattr(notify, "_notice_file_mod", None)
    target = tmp_path / "out.json"
    result = notify.notify(
        "HELP please review the stuck row",
        payload={"note": "bad \ud800"},
        path=str(target),
    )
    assert result is not None
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written["text"] == "HELP please review the stuck row"
    assert written["note"] == "bad \ud800"


def test_secret_shaped_text_is_refused_before_any_sink(tmp_path):
    """Negative pin: a key-shaped run in the text is refused by the
    gate and reaches neither sink."""
    calls = []
    target = tmp_path / "out.json"
    secret_text = "HELP please use sk-" + "a" * 24
    result = notify.notify(
        secret_text,
        webhook_url="http://example.com/hook",
        path=str(target),
        transport=_spy_transport(calls),
    )
    assert result is None
    assert calls == []
    assert not target.exists()


def test_positional_http_url_still_routes_to_webhook():
    """Negative pin: a positional http(s) string after the text is
    still recognised as the webhook URL."""
    calls = []
    result = notify.notify(
        "HELP please review the stuck row",
        "http://example.com/hook",
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert [call[1] for call in calls] == ["http://example.com/hook"]
