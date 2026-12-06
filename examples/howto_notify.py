"""examples.howto_notify - tell people without sending status noise.

A new user runs ``python -m examples.howto_notify`` and sees the whole
tell-people path in one offline command. ``superleader.notify`` gates each
candidate message through ``superleader.dm_rules``: an allowed ``HELP`` ask
is written by the file sink (``superleader.notice_file``, reached through
the notifier) as one JSON line in a temporary directory, while a ``DONE``
status is rejected and never written. Finally the same ask is rendered as
a webhook payload in dry-run mode against a loopback URL string, so the
payload is shown but nothing is contacted.

Only the standard library (and the landed kit modules) is used. No network
access happens: the file sink stays inside a temporary directory that is
removed on exit, and the webhook call is a dry run.
"""

import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import dm_rules, notify

HELP_ASK = "HELP please review the stuck row"
DONE_STATUS = "DONE the row is finished"
# Loopback URL string shown only so a dry run has somewhere to aim. A dry
# run performs no side effects, so this address is never contacted.
WEBHOOK_URL = "http://127.0.0.1:9/webhook"


def main():
    """Walk one allowed ask and one refused status; return 0 on success."""
    print("Tell people: asks are sent, status stays on the row")
    print()

    with tempfile.TemporaryDirectory() as tmp:
        notice_path = Path(tmp) / "notices.jsonl"

        # 1. An allowed HELP ask goes through the notifier to the file sink.
        #    Reading the file back proves what a person would actually see.
        print("1. An allowed ask goes to the file sink.")
        print("   ask: %s" % HELP_ASK)
        sent = notify.notify(HELP_ASK, path=str(notice_path))
        if sent is None:
            raise RuntimeError("the HELP ask was unexpectedly refused: %s" % HELP_ASK)
        written_lines = notice_path.read_text(encoding="utf-8").splitlines()
        if len(written_lines) != 1:
            raise RuntimeError(
                "expected one JSON line in the file sink, found %d" % len(written_lines)
            )
        print("Written JSON line:")
        print(written_lines[0])
        print()

        # 2. A DONE status is refused by dm_rules before anything is sent,
        #    so the file sink must still hold only the ask above. The
        #    notifier returns None for a refusal; dm_rules names the reason.
        print("2. A status update is refused before it is sent.")
        print("   status: %s" % DONE_STATUS)
        verdict = dm_rules.classify(DONE_STATUS)
        refused = notify.notify(DONE_STATUS, path=str(notice_path))
        if refused is not None or verdict.get("ok"):
            raise RuntimeError("the DONE status was unexpectedly accepted")
        reason = verdict.get("why") or "no ask word"
        print("DONE status was rejected and not sent; dm_rules reason: %s" % reason)
        lines_after = notice_path.read_text(encoding="utf-8").splitlines()
        print(
            "File sink still holds %d line(s); nothing new was written."
            % len(lines_after)
        )
        print()

        # 3. The same ask rendered for a webhook, as a dry run. The loopback
        #    URL is only a string here: dry_run=True returns the payload the
        #    notifier would send and performs no side effects at all.
        print(
            "3. Dry-run webhook payload for %s (dry-run only; nothing is contacted):"
            % WEBHOOK_URL
        )
        dry_payload = notify.notify(
            HELP_ASK, webhook_url=WEBHOOK_URL, dry_run=True
        )
        if dry_payload is None:
            raise RuntimeError("the dry run returned no payload for the HELP ask")
        print(json.dumps(dry_payload))

    print()
    print("Only asks go to people; status stays on the row, and a dry run sends nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
