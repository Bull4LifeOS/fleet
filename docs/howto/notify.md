# How to tell people

Tell people only when an agent needs an answer. A status update belongs on the
board row, not in someone's inbox, so the tell-people path sends asks and drops
everything else. Three modules carry it:

- `superleader/notify.py` - the notifier. It gates a message, renders it as a
  payload, and writes it to a webhook or a file sink.
- `superleader/dm_rules.py` - the gate. It decides whether a message is an ask
  worth sending and names the reason when it is not.
- `superleader/notice_file.py` - the file sink. It appends one JSON line per
  notice and reads the notices back, with no network access.

`superleader/notice.py` and `superleader/webhook.py` are the rendering and
transport helpers that `notify` uses when they are available.

## What the gate allows

`dm_rules.classify(text)` looks at the first word of a message, after an
optional `<agent> -> <agent>:` prefix, and returns a verdict:

```python
from superleader import dm_rules

dm_rules.classify("HELP please review the stuck row")
# {"ok": True, "kind": "HELP", "why": ""}
dm_rules.classify("DONE the row is finished")
# {"ok": False, "kind": "DONE", "why": "status goes on the row"}
```

An ask word such as `HELP`, `ANSWER`, `FIX`, `MERGE`, `ALARM` or `STOP` passes
unless the message is a bare acknowledgement or looks like a key. `DONE`,
`READY` and `LANDED` are status words and are always refused, with the reason
`status goes on the row`. A message with no ask word is refused as `no ask word`
and is never sent.

## Send an ask to a file sink

The file sink is the offline path: no webhook is needed, and the notices stay in
a file you can tail or parse line by line.

```python
from pathlib import Path

from superleader import notice_file, notify

notice_path = Path("notices.jsonl")
sent = notify.notify("HELP please review the stuck row", path=notice_path)
if sent is None:
    print("refused; nothing was written")

# One JSON object per line; read them back as parsed objects.
for notice in notice_file.read_notices(notice_path):
    print(notice)
```

`notify.notify` runs the message through `dm_rules` first, so a refused status
returns `None` and leaves the file untouched. An allowed ask is written by
`notice_file.write`, which creates the parent folder and appends one newline-
terminated line. Pass `mode="text"` for a compact single-line text record
instead of JSON. To read the raw lines, use `notice_file.read(path)`.

The notifier also has a constructor form when the sink is fixed once:

```python
from superleader.notify import Notifier

notifier = Notifier(path=notice_path)
notifier.notify("HELP please review the stuck row")
```

## Send an ask to a webhook

Point the notifier at a webhook URL instead of a path. The payload is sent only
when the gate allows it.

```python
payload = notify.notify(
    "HELP please review the stuck row",
    webhook_url="https://example.invalid/hook",
)
```

Use a dry run to see exactly what would be sent without contacting anything.
`dry_run=True` returns the same payload and performs no side effects, so it is
safe in tests and in a walkthrough:

```python
payload = notify.notify(
    "HELP please review the stuck row",
    webhook_url="https://example.invalid/hook",
    dry_run=True,
)
print(payload)
```

When a refusal is the interesting part, call `dm_rules.classify` as well and
print `verdict["why"]`; the notifier returns `None` for a refusal but does not
carry the reason.

## Run the walkthrough

`examples/howto_notify.py` runs the whole path offline: it writes one allowed
`HELP` ask to a temporary file sink, shows a `DONE` status being refused with
its `dm_rules` reason, then renders the ask as a dry-run webhook payload against
a loopback URL string. Nothing is contacted and the temporary file is removed
on exit.

```bash
python3 -m examples.howto_notify
```

## Checklist

- Use `HELP` (or another ask word) as the first word; put `DONE` on the row.
- Pick `path=` for an offline file sink or `webhook_url=` for a webhook.
- Check that `notify.notify` did not return `None` before assuming it was sent.
- Use `dry_run=True` whenever you want the payload without the side effect.
