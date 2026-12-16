# feed — the world's live feed server

One tiny node http server that transports the scrubbed snapshot to every client: a snapshot on connect, then
sequenced contract Deltas as the snapshot file changes. It is the server the Suite's world screen (and the
`W-world-feed-client` piece) drinks from. It reads **only** `data/snapshot/world.json` — the file
`tools/snapshot.py` already scrubbed — never a private source itself.

## API

| Route | Response |
|---|---|
| `GET /snapshot` | `200 application/json` — the current snapshot, with the current `seq` stamped in. A client applies it, then chains every delta with `seq > snapshot.seq` through `src/feed/apply.js`. |
| `GET /events` | `200 text/event-stream` — a `snapshot` frame when the client is behind the ring (below), else replayed `delta` frames when resuming in-ring, then live `delta` frames as the file changes. |
| `GET /events?since=<seq>` | Replays the deltas with `seq > since` from the retained ring (default 128). If `since` is older than the ring, in the future, or not an integer, the client gets the `snapshot` frame instead — never a silent gap. |
| `Last-Event-ID: <seq>` header | Honoured exactly like `?since` when no `?since` is present (a native `EventSource` reconnect sends it automatically). An explicit `?since` wins when both are present. |
| other paths / methods | `404` / `405`. No auth, no writes. |

Stream frames follow the SSE wire format (`id:` / `event:` / `data:` lines, blank-line terminated, plus one
`retry: 1000` line per connection): every snapshot/delta frame carries `id: <seq>` (the snapshot's seq for a `snapshot` frame,
the delta's seq for a `delta` frame) — that is what a native `EventSource` sends back as `Last-Event-ID`.
`event: snapshot` carries the full snapshot JSON, `event: delta` carries one contract Delta
(`{schema, at, seq, ops}`).

## Rules the server keeps

- **Validated before emitted.** A re-read file that fails `validateSnapshot` is refused whole: the last good
  snapshot keeps serving and `seq` does not move. A `parse`/`stat` failure is likewise silent (the poll retries).
- **Seq only ever rises.** It starts at 0 on the first snapshot (so the first delta is seq 1 — `apply.js`'s rule)
  and increments once per emitted delta. Editing the file never resets it; identical content under a newer mtime
  emits nothing.
- **Deltas are exact.** `diffSnapshots` compares each collection by record id: changed records ride as upserts
  (partial fields when nothing vanished — `apply.js` merges them over the existing record), missing records ride
  as removes. Two `apply.js` limits are worked around server-side, never hidden, both by re-emitting the whole
  collection remove-all + upsert-all in file order: appends cannot reorder, so a collection whose file order
  differs from the natural order is re-emitted whole; and a merge cannot drop a vanished field — a
  remove + full-record upsert for that record alone would append it to the end and reorder the collection
  (unless it already was last), so any dropped field gets the same whole-collection re-emit. Applying the stream
  from seq 0 lands deep-equal on the file's state — records, values and order — and the test proves it against
  `apply.js`, dropped field on a non-last record included. (A `sources`-only edit still bumps seq with an
  `ops: []` delta carrying the new `at`; sources ride snapshot frames — see CONTRACT ASK.)
- **Polling.** The file is re-read whenever its mtime, ctime or size moves (stat polled every `pollMs`, default
  250 ms; `emitNow()` forces a check) — an edit that restores the old mtime is still caught. Reads are serialized
  through one promise chain, so the timer and `emitNow()` can never broadcast out of order. Two writes with no
  check between them coalesce into one delta (the intermediate state never existed as a served snapshot).
- **Slow readers cannot stall the feed.** Each client is registered (with its cleanup) before its first frame is
  written, and headers are flushed immediately. Writes honour backpressure per client: when a socket stops
  draining, frames queue in order for that client only and flush on drain; past a 1 MiB queued cap the client is
  dropped and reconnects resuming by `Last-Event-ID`/`?since`/snapshot. Other clients are never waited on.

## Usage

```js
import { createFeedServer } from './pieces/feed/server.mjs';
const feed = await createFeedServer({ snapshotPath: 'world_lab/data/snapshot/world.json' });
// feed.port (ephemeral), feed.seq, feed.emitNow(), feed.close()
```

## Measured (shared runner, 2026-12-16, `node pieces/feed/bench.mjs`)

```json
{"piece":"feed","snapshot_ms":6.18,"edits":200,"deltas_emitted":200,"deltas_per_second":42.16,"elapsed_s":4.743}
```

One run of several that day: the median-of-5 snapshot serve ranged 2.6–12.5 ms and the edit loop 26–77
deltas/s — a shared, loaded runner moves the second number a lot, so treat it as "tens of whole-snapshot
diff+emits per second on one core", not a constant. The loop copies each pre-written file onto the watched path
before `emitNow()`, so that copy + re-read/parse is inside the rate; the real snapshot is 77 units / 239 jobs /
76 meters / 5 machines / 100 quests, so each diff walks ~500 records. A quiet laptop measured the same loop at
~70 deltas/s on 2026-12-15 (previous run of this bench).

## Tests

`node --test test/feed.test.mjs` — snapshot contract-validity, SSE-chain == hand-applied `apply.js` state
(records, values, order — counts and ids included), seq continuity across edits, stale/future/junk
`?since` and `Last-Event-ID` → snapshot frame, in-ring replay by both, `id:` frame seqs, invalid file never
emitted, the diff's partial/whole-collection rules (dropped field on a non-last record included), and the
frame sink's queue-on-backpressure/flush-on-drain/drop-past-cap behaviour.

## Study notes for this row

- **ASKS:** one live feed for the world — scrubbed snapshot on connect (`GET /snapshot`), then sequenced deltas
  over SSE (`GET /events`), exact through `src/feed/apply.js`; edits to the already-scrubbed file only continue
  the seq; a stale resume gets a fresh snapshot, never a gap. DONE WHEN 1–6 in the row brief.
- **BEST:** stdlib-only Node (the lab pins node ≥22, zero runtime deps in `world_lab/package.json`); stat polling
  the path (survives atomic replace, unlike a file watch on the inode), settled by reading+validating before any
  seq moves; SSE conventions per MDN/Node docs (2026-09-03 / retrieved 2026-12-16): comment heartbeats, `id:` +
  `Last-Event-ID` resume, `flushHeaders()`, drain/backpressure, destroy a stuck reader and let it resume.
- **DATA:** the piece already existed from an earlier row (snapshot/diff/poll/ring) and passed its 10 tests; the
  gaps found by audit + the contract's merge/append semantics: no `id:`/`Last-Event-ID`, cleanup registered after
  the first writes, no backpressure bound, and a dropped field on a non-last record reordering the collection
  through `apply.js` (remove+upsert appends) — the old test only dropped a field on a single-record collection.
- **PLAN:** failing tests first for the dropped-field order bug and the missing `id:`/`Last-Event-ID`; fix the
  diff (whole-collection re-emit on any dropped field) and the connect path (register-before-write, flush,
  `?since` else `Last-Event-ID`); add a per-client frame sink (queue on backpressure, cap, drop) with its own
  unit test proven red by mutation; median-of-5 bench snapshot serve; re-measure and record here.
- **DONE-10/10:** every DONE WHEN line has a test or a bench line in the checks above; full node suite + pytest
  run before landing (see the row's check); no files outside `pieces/feed/` + `test/feed.test.mjs` changed.

## CONTRACT ASK

A delta moves records (`ops`) and carries `at`, but nothing in the Delta shape carries `sources`: a client that
skips a snapshot via the ring never learns a source's new read time. If the world wants source freshness on the
live path, the contract needs an optional `sources` field on Delta (or a `source` frame type). Until then this
server sends the snapshot's `sources` only inside snapshot frames, exactly as the contract stands today.
