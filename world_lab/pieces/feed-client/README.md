# piece: feed-client — the live feed client

A snapshot on connect, then deltas, resync on a gap: the client the B4L Suite's world screen uses to drink from
the feed server (`pieces/feed/server.mjs`). Transport is Server-Sent Events over `fetch` — the stream is parsed
here, line by line, so it works in a Tauri WebView (no `EventSource`, which allows no headers and is absent in
some WebViews) and in node 22 alike. Deltas are applied with the engine's own `src/feed/apply.js`; this piece
invents no number between deltas: before the first snapshot the state is `null`, and a delta that does not chain
is never applied, guessed, or patched over — it triggers exactly one resync.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: no such file exists (sibling pieces record the same absence, e.g.
`world_lab/pieces/fires/README.md:7-11`), so no door pass is claimed and the operative checks are the row
CHECK, the full `node --test` suite and `python3 -m pytest -q`.

- **ASKS:** Build the world's feed client as its own piece in `world_lab/pieces/feed-client/`: connect over
  SSE/fetch, receive one snapshot, then apply contract deltas (`{schema, at, seq, ops}`) through
  `src/feed/apply.js`; on a seq gap or a refused delta, ask for a fresh snapshot (exactly one resync per
  episode); when the server dies, reconnect with growing backoff, capped. Tests against a tiny node http
  server started inside the test, a bench printing one JSON line with deltas applied per second on one core,
  and this README. No edit outside the row's FILES; contract changes become CONTRACT ASK below, never an edit
  to `src/feed/` or `data/`.
- **BEST:** Reuse the engine's pieces, never rebuild them. The wire already exists: the feed server sends
  `event: snapshot|delta` frames, `GET /snapshot` with `seq` stamped, a `retry: 1000` line and `: ping`
  heartbeats, and replays `GET /events?since=<seq>` from a ring or answers with a snapshot frame
  (`world_lab/pieces/feed/server.mjs:114-135`, `world_lab/pieces/feed/README.md:12-19` — dated 2026-12-15,
  inside the window). The apply rule is `apply.js`'s: strict successor seq only, refusal is `DeltaError`,
  the input snapshot is never mutated (`world_lab/src/feed/apply.js:12-35`). Conventions come from sibling
  pieces probed 2026-12-16: role-named module not `index.mjs`, one-JSON-line bench with `piece` first and a
  guard that refuses a rate for a wrong workload (`pieces/feed/bench.mjs:44`, `pieces/fires/bench.mjs`),
  `node:test` + `node:assert/strict` tests with the real snapshot at module top (`test/feed.test.mjs:1-11`).
  For the SSE-over-fetch parser itself there is nothing in this repo to copy (no `fetch` stream client exists
  — probed 2026-12-16); the governing spec is the WHATWG Server-Sent Events interpretation algorithm
  (line endings CRLF/LF/CR, one-space strip, multi-line `data`, comment and `retry:` fields, dispatch only
  on a blank line, EOF discards a partial block), applied with `getReader()` + a per-connection
  `TextDecoder` used with `{stream: true}` so a chunk can split anything — a line, a CRLF pair, or a
  multi-byte character — without corrupting the event.
- **DATA:** The real snapshot (cut 2026-12-15T19:34:26Z, measured 2026-12-16): 77 units, 239 jobs, 76 meters,
  5 machines, 100 quests, and no `seq` key on disk, so a disk snapshot is seq 0 and the first legal delta is
  seq 1 (`apply.js:14`, `test/feed.test.mjs:60`). Contract shapes and refusal messages were read in
  `src/feed/contract.js:42-47` and `src/feed/apply.js:13-31`; the server's ring/`?since=` behaviour and its
  heartbeat/retry lines in `pieces/feed/server.mjs:110-131`. Environment measured 2026-12-16: node v22.23.5,
  npm 10.9.9; `npm ci --ignore-scripts` needs the local cache/network and is part of the row CHECK.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `createSseParser()` — a pure, chunk-fed
  WHATWG parser: CR/LF/CRLF lines with a trailing CR deferred until the next chunk proves it is not CRLF,
  comments ignored, exactly one leading space stripped, multi-line `data` joined with `\n` and one trailing
  `\n` removed at dispatch, `id:` checkpointed only at the blank line, `retry:` digits recorded, EOF
  (`flush()`) discards any partial line/block, a leading BOM stripped once. (2) `backoffDelay(attempt, opts)`
  — pure `min(maxMs, baseMs * factor**attempt)` with validated options and optional bounded jitter.
  (3) `createFeedClient(opts)` — the loop: `GET /events` (`?since=<seq>` once a snapshot is held, so a
  reconnect replays what was missed or is answered with a snapshot frame), snapshot frames installed
  wholesale after `validateSnapshot`, delta frames applied only at exactly `seq+1` (a duplicate `seq` is a
  replay and is dropped; `seq` beyond the successor is a gap), `DeltaError` or bad JSON is a refusal; either
  way exactly one resync — abort, `GET /snapshot`, install, reconnect `?since=<new seq>` (if the snapshot
  fetch fails, reconnect with no `since` so the server must answer with a snapshot frame). EOF, network
  errors and retryable HTTP statuses reconnect after `backoffDelay`, reset only on real progress (a snapshot
  installed or a delta applied), honouring a server `retry:`/HTTP `Retry-After` as the base/floor, capped;
  `close()` aborts the fetch, the reader and any backoff sleep, and never reconnects again. (4) Bench: the
  real snapshot plus pre-generated deltas streamed from a tiny in-bench http server, timed client-side from
  `start()` to the last delta applied, refusing to print a rate unless the client's state deep-equals the
  hand-applied state. (5) This README with measured numbers, then the commit.
- **DONE-10/10:** (1) 100 streamed deltas land deep-equal on the hand-applied state — test + gate G1.
  (2) A dropped delta triggers exactly one resync and lands correct — test + gate G2; a refused (invalid)
  delta resyncs the same way — test + gate G4. (3) A dying server is reconnected with growing, capped
  backoff delays — test + gate G3. (4) `node pieces/feed-client/bench.mjs` prints one JSON line with
  deltas-per-second on one core — gate G6. (5) `npm ci --ignore-scripts && node --test "test/*.test.mjs"`
  and `python3 -m pytest -q` pass with no edit outside FILES — gates G7–G9. Remaining gates: G5 the whole
  piece test file, G10/G11 this README, G12 the commit.

## API

`world_lab/pieces/feed-client/feed-client.mjs`:

- `createFeedClient(options)` -> a client. Options: `baseUrl` (origin, e.g. `http://127.0.0.1:8080`) or
  `eventsUrl` (both/neither is a `TypeError`); `snapshotUrl` (derived from `baseUrl` + `snapshotPath`,
  default `/snapshot`; with `eventsUrl` there is no snapshot endpoint unless `snapshotUrl` is given, and a
  resync then reconnects with no `since`); `eventsPath` (default `/events`); `fetchImpl` (default: global
  `fetch`); `backoffBaseMs` (1000), `backoffMaxMs` (30000), `backoffFactor` (2), `jitterRatio` (0),
  `randomImpl` (must return numbers in [0, 1]; a bad sample is reported and the unjittered curve is used);
  `sleepImpl(ms, signal)` (default: an abortable timer); callbacks `onState(state, {kind, seq})`,
  `onSnapshot(snapshot)`, `onDelta(delta, state)`, `onResync({seq, reason})` where `reason.kind` is one of
  `gap | refused | no-state | bad-snapshot`, `onReconnect({attempt, delayMs, reason})` where `reason` is
  `eof | error | resync-failed`, `onError(error, {reason})`, `onEvent(event)` for every dispatched SSE event.
  A callback that throws is reported via `onError` with reason `callback` and never stops the stream; a
  callback that calls `close()` stops the current event batch at once.
  - `.start()` — begin connecting (idempotent; throws after `close()`).
  - `.close()` -> a promise for the loop's end; aborts the in-flight fetch/read/sleep and never reconnects.
  - `.getState()` -> the current snapshot (with `seq`), or `null` before the first snapshot. Treat it as
    read-only: each applied delta returns a new snapshot object (apply.js copies only touched collections).
  - `.ready` -> a promise resolving with the first installed snapshot; rejects if the client stops (close
    or terminal 204) before that.
  - `.waitForSeq(seq, timeoutMs = 10000)` -> a promise for the state once `state.seq >= seq` (already-held
    states resolve immediately); rejects on timeout, on close, or after a terminal 204.
  - `.done` -> a promise resolving when the connection loop ends (close or terminal 204); `.seq` -> the held
    seq, or `null` before the first snapshot.
  - `.stats` -> live counters `{connections, snapshots, snapshotFetches, deltasApplied, duplicatesDropped,
    resyncs, reconnects}`. `connections` counts every `GET /events`; `reconnects` counts only
    backoff-scheduled reconnects; `resyncs` counts gap/refusal episodes (one per episode, never per delta).
  - `.closed` -> whether `close()` has been called.
- `createSseParser({maxBufferChars = 1048576} = {})` -> `{push(text) -> events[], flush() -> events[],
  reset(), retryMs, lastEventId}`; an event is `{event, data, id}`. Pure string logic (the byte decoding
  lives in the client), exported so a port can test the parser without a server.
- `backoffDelay(attempt, {baseMs, maxMs, factor, jitterRatio, randomImpl} = {})` -> the capped delay for a
  0-based attempt; exported for tests and for a Suite-side scheduler that wants the same curve.
- `parseRetryAfterMs(value, nowMs = Date.now())` -> milliseconds for an HTTP `Retry-After` value (delta
  seconds or an HTTP date), or `null` when absent/unparseable.

Rules the client keeps:

- **No state before a snapshot, no invented deltas.** A delta arriving before any snapshot, a gap
  (`seq > held+1`), bad JSON, or a delta `apply.js` refuses all take the same path: the delta is not
  applied, the held state is left untouched, and exactly one resync runs — `GET /snapshot`, install it, then
  reconnect with `?since=<its seq>`. If that fetch fails or no snapshot URL is configured, the reconnect
  carries no `since` — and keeps carrying none across retries until a snapshot actually lands — so a
  conforming server must answer with a snapshot frame instead of a replay.
- **Duplicates are replays, not gaps.** A delta with `seq <= held` (a ring replay overlapping the reconnect)
  is dropped and counted, never re-applied and never a resync.
- **Snapshots are installed wholesale** after `validateSnapshot` (and an integer `seq >= 0` when present);
  an invalid snapshot frame is refused like a refused delta. The installed snapshot's `seq` (default 0)
  becomes the baseline the next delta must chain from.
- **Backoff grows on failure, resets on progress.** The attempt counter resets only when a snapshot arrives
  at a higher seq or a delta is applied — a server that answers headers and dies instantly, or a resync whose
  fresh snapshot is the very seq already held, cannot pin the client at the base delay or spin it hot.
  A server `retry:` field sets the base until replaced; an HTTP `Retry-After` floors the next delay; both
  are capped by `backoffMaxMs`. A `204` stops the client for good (EventSource parity).
- **One decoder and one parser per connection**, the decoder always `{stream: true}` except the final flush,
  so chunks may split a line, a CRLF pair, or a multi-byte character anywhere.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/feed-client/bench.mjs`)

```
{"piece":"feed-client","deltas":30000,"deltas_per_second":69430.81,"elapsed_s":0.432,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the real snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests): tens of thousands of
single-record meter deltas per second applied on one core — idle-machine runs measured 60.7k/s and up (the
quoted line is one such run; a later gates run measured 108790.72/s), and 25.5k–35.2k/s while the full
test suites were loading the same machine. The clock runs from `client.start()` to the last delta applied — SSE parse, JSON, and `apply.js`
included, with the loopback server in the same process (single-threaded, so server and client share the
core). The bench refuses to print a rate unless the client's collections and seq deep-equal the
hand-applied state's and no resync fired. For scale: the feed server emits these deltas at ~70/s (its poll-bound bench) — the
client applies them roughly a thousandfold faster than the server can produce them, so apply cost is never
the bottleneck on the live path.

## Tests

`node --test test/feed-client.test.mjs` — every rule above has a test against a tiny node http server started
inside the test file (plus the pure parser/backoff units, and one end-to-end run against the real feed
server piece): 100 deltas == hand-applied, a dropped delta's single resync, a refused delta's resync, a
no-progress resync backing off instead of spinning, duplicate replay dropped, EOF and HTTP-error
reconnects, a dying server's growing capped backoff, `close()` during backoff, live deltas from the real
feed server landing on the served file, and byte-at-a-time chunk splits (inside a UTF-8 character, a CRLF
pair, and a line) landing identical events.

## CONTRACT ASK

1. `Snapshot.seq` is load-bearing for every client (the baseline a delta chains from) yet sits outside the
   `Snapshot` typedef and its validator (`src/feed/contract.js:43-44,79-94`); it exists only as a server
   stamp (`pieces/feed/server.mjs:85,92`) and an `apply.js` convention (`apply.js:9,14`). Formalize
   `seq?: number` on Snapshot so clients need not guess whether a missing/garbage `seq` means 0 or invalid.
   Until then this client treats a missing `seq` as 0 and a non-integer/negative `seq` as an invalid snapshot.
2. `DeltaError` carries no machine-readable code (`src/feed/apply.js:6`); a client cannot tell a seq gap from
   a schema/invalid-record refusal except by parsing the refusal message — this client pre-checks the seq
   itself and treats every `DeltaError` alike, but a `code` (`seq`/`schema`/`invalid`/`unknown`) would let
   the Suite surface *why* a resync happened. Engine decides.
3. A delta carries `at` but no `sources` (already filed by the feed piece,
   `pieces/feed/README.md:65-70`): a client that resyncs via the ring never learns a source's new read time.
   This client inherits the limit — source freshness updates only on snapshot frames/fetches.
4. The wire names (`event: snapshot|delta`, `/snapshot`, `/events?since=`) live only in the feed server piece,
   not in `contract.js` (which says merely "a snapshot on connect, then deltas", `contract.js:45`). Promoting
   them to the contract would stop client/server drift; this client follows the server as built and documents
   the drift here rather than editing `src/feed/`.
5. Server restart resets `seq` to 0 within a new process (`pieces/feed/server.mjs:70`): a client holding
   seq 100 sees the new server's seq-1 delta as a duplicate replay and drops it, until a snapshot frame
   (sent because `since` is in the future) replaces its state wholesale — which this client does on any
   snapshot frame. An epoch/boot id on snapshot and delta frames would make the reset explicit instead of
   inferred; engine decides.
