# feed — the world's live feed server

One tiny node http server that transports the scrubbed snapshot to every client: a snapshot on connect, then
sequenced contract Deltas as the snapshot file changes. It is the server the Suite's world screen (and the
`W-world-feed-client` piece) drinks from. It reads **only** `data/snapshot/world.json` — the file
`tools/snapshot.py` already scrubbed — never a private source itself.

## API

| Route | Response |
|---|---|
| `GET /snapshot` | `200 application/json` — the current snapshot, with the current `seq` stamped in. A client applies it, then chains every delta with `seq > snapshot.seq` through `src/feed/apply.js`. |
| `GET /events` | `200 text/event-stream` — first a `snapshot` frame, then live `delta` frames as the file changes. |
| `GET /events?since=<seq>` | Replays the deltas with `seq > since` from the retained ring (default 128). If `since` is older than the ring, in the future, or not an integer, the client gets the `snapshot` frame instead — never a silent gap. |
| other paths / methods | `404` / `405`. No auth, no writes. |

Stream frames follow the SSE wire format (`event:` / `data:` lines, blank-line terminated, plus one `retry: 1000`
line per connection): `event: snapshot` carries the full snapshot JSON, `event: delta` carries one contract Delta
(`{schema, at, seq, ops}`).

## Rules the server keeps

- **Validated before emitted.** A re-read file that fails `validateSnapshot` is refused whole: the last good
  snapshot keeps serving and `seq` does not move. A `parse`/`stat` failure is likewise silent (the poll retries).
- **Seq only ever rises.** It starts at 0 on the first snapshot (so the first delta is seq 1 — `apply.js`'s rule)
  and increments once per emitted delta. Editing the file never resets it; identical content under a newer mtime
  emits nothing.
- **Deltas are exact.** `diffSnapshots` compares each collection by record id: changed records ride as upserts
  (partial fields when nothing vanished — `apply.js` merges them over the existing record), missing records ride
  as removes. Two `apply.js` limits are worked around server-side, never hidden: a merge cannot drop a field, so a
  dropped field rides a remove + full-record upsert pair; and appends cannot reorder, so a collection whose file
  order differs from the natural order is re-emitted remove-all + upsert-all in file order. Applying the stream
  from seq 0 lands deep-equal on the file's state — records, values and order — and the test proves it against
  `apply.js`. (A `sources`-only edit still bumps seq with an `ops: []` delta carrying the new `at`; sources ride
  snapshot frames — see CONTRACT ASK.)
- **Polling.** The file is re-read whenever its mtime, ctime or size moves (stat polled every `pollMs`, default
  250 ms; `emitNow()` forces a check) — an edit that restores the old mtime is still caught. Reads are serialized
  through one promise chain, so the timer and `emitNow()` can never broadcast out of order. Two writes with no
  check between them coalesce into one delta (the intermediate state never existed as a served snapshot).

## Usage

```js
import { createFeedServer } from './pieces/feed/server.mjs';
const feed = await createFeedServer({ snapshotPath: 'world_lab/data/snapshot/world.json' });
// feed.port (ephemeral), feed.seq, feed.emitNow(), feed.close()
```

## Measured (this laptop, 2026-12-15, `node pieces/feed/bench.mjs`)

```json
{"piece":"feed","snapshot_ms":18.97,"edits":200,"deltas_emitted":200,"deltas_per_second":70.49,"elapsed_s":2.837}
```

Snapshot served over loopback in ~19 ms; 200 single-record edits diffed and emitted at ~70 server-side
deltas/s on one core (the loop still copies each pre-written file onto the watched path; the real snapshot is
77 units / 239 jobs / 76 meters / 5 machines / 100 quests, so each diff walks ~500 records).

## Tests

`node --test test/feed.test.mjs` — snapshot contract-validity, SSE-chain == hand-applied `apply.js` state
(counts + ids), seq continuity across edits, stale/future `?since` → snapshot frame, in-ring replay, invalid file
never emitted, and the diff's partial/full-record rules.

## CONTRACT ASK

A delta moves records (`ops`) and carries `at`, but nothing in the Delta shape carries `sources`: a client that
skips a snapshot via the ring never learns a source's new read time. If the world wants source freshness on the
live path, the contract needs an optional `sources` field on Delta (or a `source` frame type). Until then this
server sends the snapshot's `sources` only inside snapshot frames, exactly as the contract stands today.
