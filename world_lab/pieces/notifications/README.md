# piece: notifications — sound-free world-event notices, at most 5 visible, expiry on events only

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.
All sources here are this checkout's own landed code and data, read 2026-12-16 (library usage: the docs of
the version we run are the files themselves); no external research was needed, so nothing sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence the fires, labels and picking
pieces record (`world_lab/pieces/labels/README.md:7-11`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the sound-free notification layer (G-13) as its own piece in
  `world_lab/pieces/notifications/`: world events (fire opened/cleared, quest landed, region changed,
  ask answered) become visual notices only - a stacking notice model with severity and source + age on
  every notice, dedupe of repeats, expiry by age, and a hard cap on visible notices (overflow counted,
  never silently dropped). No sound API, no scheduling: notices appear/expire on events and clock reads
  only. Tests for every DONE-WHEN rule in `world_lab/test/notifications.test.mjs`, a bench printing one
  JSON line, this README, and `GATES.md`. No edit outside the row's FILES; a contract change becomes a
  CONTRACT ASK below, never an edit to `src/feed/`.
- **BEST:** Reuse the landed shapes, never invent parallel ones. Fires come from the engine's own
  `firesFrom` (`world_lab/src/feed/contract.js:102-119`: "a piece may show fires better, never find
  fewer"); source + age rendering reuses the HUD's `sourceOf` and `ageLabel` and its
  `[src <name>, <age> old]` tail (`world_lab/pieces/hud/format.js:15-34,96-116`); the fire set diff
  (new id = opened, vanished id = cleared) is the lifecycle the fires piece already pins
  (`world_lab/pieces/fires/fires.mjs:143-167`, born-new on return). Event kinds spell the lifecycle,
  not a wire frame: the contract has no notice/event kind (`contract.js:30,42-49`), so kinds are
  derived by diffing successive snapshots/fire sets and counted when unknown.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests;
  `firesFrom` yields 24 fires (18 meters = 3 RED + 15 AMBER, 4 stopped units, 2 machines, 0 blocked
  quests). Per-collection sources and read times ride in `snapshot.sources` (units "agent table",
  meters "vitals", machines "machines feed", quests "board (open rows)"; jobs "job table" with an
  empty `at`). No quest-landed timestamp exists (quests are open rows; a landed quest disappears,
  indistinguishable from void), and no ask/answer collection exists - both DECIDED below and asked for
  in the CONTRACT ASK. Environment measured 2026-12-16: node v22.23.5, `npm ci --ignore-scripts` ok.
- **PLAN:** TDD in `world_lab/test/notifications.test.mjs`, one rule at a time. (1) `notifications.mjs`:
  `createNotifications` (notify/notifyMany/list/visible/prune/stats/dismiss/clear) with the cap
  `MAX_NOTICES = 5`, dedupe by kind+subject with refreshed age, overflow dropping lowest severity
  oldest first, expiry pruned on the next event/clock read, unknown kinds counted; `severityOf`;
  `eventsFromFires` and `eventsFromSnapshotDiff` adapters on `firesFrom` + HUD `sourceOf`.
  (2) `bench.mjs`: the real snapshot's 24 fire-opened events, their repeat 1 s later, then synthetic
  events to 10,000 with clock jumps so expiry also fires; guards on every counter path.
  (3) This README with the measured line, then the gates.
- **DONE-10/10:** (1) each known kind produces exactly one notice with source + age; unknown kinds
  counted, never crashed - tests + gate G1. (2) a repeat while visible dedupes with refreshed age -
  tests + gate G2. (3) visible never exceeds the cap of 5; overflow drops lowest severity oldest and
  is counted - tests + gate G3. (4) expired notices leave on the next event/clock read with fake
  time, and the source carries no scheduling or sound call - tests + gate G4. (5) bench prints one
  JSON line with events in, notices shown, deduped, dropped-overflow and ms per 1,000 events -
  gate G5. (6) whole `node --test` suite and `python3 -m pytest -q` pass with no edit outside FILES -
  gates G6/G7/G8.

DECIDED (2026-12-16, this piece): the hard cap is **5 visible notices** and the default lifetime is
**30 s** — a corner stack a seat can read without covering the map; both are stated in code
(`MAX_NOTICES`, `DEFAULT_TTL_MS`), in the bench JSON, and in every test that needs them. DECIDED:
severity ranks success 0 < info 1 < warning 2 < critical 3; a RED fire opening is critical, any other
fire opening warning, fire-cleared and quest-landed success, region-changed and ask-answered info;
an explicit event severity wins. DECIDED: a quest that merely disappears from an open-rows snapshot
is **not** a landing (it may be void) - only a present-in-both transition to `done` is. DECIDED:
`eventsFromSnapshotDiff(null, snap)` treats the null prev as an empty world, so every current fire
opens (the stack at first paint). DECIDED: an event with no id/ref/region/title identity stacks
uniquely rather than deduping against strangers, so no notice is ever silently merged away.

## API

`world_lab/pieces/notifications/notifications.mjs` (pure: no DOM, no sound, no scheduling; the only
imports are the contract's `firesFrom` and the HUD's `ageLabel`/`sourceOf`):

- `MAX_NOTICES` = 5, the hard cap on visible notices. `DEFAULT_TTL_MS` = 30000, the default lifetime.
  `EVENT_KINDS` = `['fire-opened','fire-cleared','quest-landed','region-changed','ask-answered']`.
  `SEVERITY_RANK` = `{success: 0, info: 1, warning: 2, critical: 3}`.
- `createNotifications(options?)` -> the layer. Options: `maxNotices` (honoured below 5, clamped at 5,
  0 shows nothing) and `ttlMs` (positive finite). A bad option throws `TypeError`; bad event data
  never throws. The layer returns:
  - `notify(event, now?)` - one event in; returns the notice copy shown/refreshed, or `null` when the
    kind is unknown (counted) or the notice dropped itself under the cap on arrival (counted).
    Expiry runs first, at this event's clock read. `now` (ISO string, epoch ms or Date) wins over
    the event's own `at`; with neither, the real clock reads. An unknown kind is counted and shows
  nothing even when the event carries an explicit severity.
  - `notifyMany(events, now?)` - a batch at one clock read; returns the batch deltas
    `{events, shown, deduped, droppedOverflow, unknown, expired}` (never cumulative).
  - `list(now?)` / `visible(now?)` - the visible notices, newest born/refreshed first, at one clock
    read (expiry runs at the read). Copies: mutating one never touches the stack.
  - `prune(now?)` - the explicit clock read: drop expired notices, return how many left.
  - `stats(now?)` - `{eventsIn, noticesShown, deduped, droppedOverflow, evicted, expired, unknown,
    visible}`. `noticesShown` counts notices that became visible (a dropped-on-arrival notice was
    never shown); `droppedOverflow` counts every overflow drop, arrival drops and evictions of
    older notices alike (`evicted` is the latter part), so
    `eventsIn = noticesShown + deduped + unknown + droppedOverflow - evicted`. With a time argument
    the read prunes first; without one it reports the stored stack as-is.
  - `dismiss(id, now?)` - remove one visible notice by its `kind:subject` id; returns whether it was
    there. `clear()` - empty the stack (counters stay cumulative), returns how many notices left.
- An event is `{kind (or type), id?, ref?, region?, level?, severity?, source?, sourceName?,
  sourceAt?, at?, ttlMs?, title?|message?}`. Kinds normalise case and `_`/`.`/space separators, so
  `fire_opened` is `fire-opened`. The dedupe identity is kind + subject (`id`, else `ref`, else
  region, else title, else message). A repeat while visible refreshes born/expires, bumps `count`, and keeps the
  higher severity. A per-event `ttlMs` (positive finite) overrides the layer lifetime for that notice.
- Every notice copy is `{id, kind, severity, severityRank, region, ref, title, source, sourceAt,
  bornAt, expiresAt, count, ageMs, age, sourceAge, text}` where `bornAt`/`expiresAt` are epoch ms,
  `ageMs` is the notice age at the read (never negative), `age` is the notice-age HUD label and
  `sourceAge` the source-data-age HUD label, and `text` is the one-line rendering
  `<title>  [src <source>, <sourceAge> old]` (the HUD tail: the age in the tail is how old the
  source data is) - source and age on every notice.
  A notice with no named source reads `source: 'unknown'`, `sourceAt: null`, age `unknown`.
- `severityOf(event)` -> the event's severity by the mapping above (`null` for an unknown kind).
- `eventsFromFires(prevFires, nextFires, snapshot?)` -> opened events for fire ids only in next,
  then cleared events for ids only in prev, each `{kind, id, ref, region, level, why, source, at}`.
  With a snapshot the source is that collection's `snapshot.sources` entry; without one it is the
  fire's own source kind with no time. Non-arrays read as empty.
- `eventsFromSnapshotDiff(prev, next)` -> the world events between two snapshots: fire opened/cleared
  from the `firesFrom` id diff, quest-landed for a quest present in both turning `done`, and
  region-changed for any record present in both whose region differs (`id` is `<collection>:<id>`).
  Every event carries the newer snapshot's source for its collection and its `at`. A null prev reads
  as an empty world; a null next yields no events.

Suite use:

```js
import { createNotifications, eventsFromSnapshotDiff } from './pieces/notifications/notifications.mjs';

const notices = createNotifications(); // cap 5, 30 s lifetime
// on each feed delta, diff the snapshots and stack what changed:
notices.notifyMany(eventsFromSnapshotDiff(prevSnap, nextSnap), nextSnap.at);
// on a UI clock read (a frame, a click - never a schedule of this piece's own):
for (const n of notices.list(now)) renderNotice(n.text, n.severity);
```

Overflow rule, stated once: when a new notice would exceed 5 visible, the lowest-severity notice
drops - oldest first on a tie (success before info before warning before critical; a new notice that
is itself the drop is counted `droppedOverflow` and `notify` returns `null`). Nothing drops silently:
`stats()` and the bench print the count.

## Bench

Measured 2026-12-16 in `world_lab/` with `node pieces/notifications/bench.mjs` (node v22.23.5; the
bench throws before printing unless all 10,000 events ran, exactly 5 notices are visible, and the
dedupe, overflow, expiry and unknown paths all fired):

```json
{"piece":"notifications","events_in":10000,"notices_shown":796,"deduped":3,"dropped_overflow":9963,"expired":20,"unknown":9,"visible":5,"max_notices":5,"ttl_ms":30000,"ms_per_1000_events":15.724,"snapshot_fires":24,"snapshot_at":"2026-12-15T19:34:26Z"}
```

The counts are exact and stable across runs (796 shown, 3 deduped, 9,963 dropped-overflow, 20
expired, 9 unknown - every run measured 2026-12-16); only `ms_per_1000_events` varies run to run
(4.7–18.5 observed 2026-12-16 under varying machine load, guard bound 50). The stream is the real snapshot's 24 fire-opened
events, the same 24 repeated 1 s later, then synthetic events rotating every known kind to 10,000
total, with 31 s clock jumps every 2,000 events so expiry fires inside the stream too. Identity
check: 796 shown − 771 evicted − 20 expired = the 5 visible.

## Tests

`world_lab/test/notifications.test.mjs` (node --test, fake time throughout - explicit epoch ms, no
waiting): each known kind (both fire levels) produces exactly one notice with source + age named;
unknown kinds (including null and non-object events) are counted and never crash; severity mapping;
dedupe with refreshed age/expiry and its boundary; stacking of different subjects/kinds; the cap at
5 including a smaller custom cap, a clamped larger cap and a zero cap; overflow dropping lowest
severity oldest first and a lowest-severity arrival dropping itself; expiry at the exact boundary on
a clock read, on the next event, and via `prune`; a source scan proving no scheduling or sound call;
backwards-clock ages; the real snapshot end to end (24 fire-opened events, 3 criticals survive, 19
dropped-overflow); both adapters; input immutability and copy isolation; dismiss/clear; stats identity.

## Builds on

- `src/feed/contract.js` — `firesFrom` is the fire floor and `snapshot.sources` the source/age truth; read only.
- `pieces/fires/fires.mjs` — the fire lifecycle this layer announces: first-seen ages, a fire gone
  from an update forgotten and reborn new. This piece diffs two fire sets; it never re-derives fires.
- `pieces/hud/format.js` — `ageLabel` and `sourceOf`, and the `[src <name>, <age> old]` tail every
  notice text carries. Source lookups go through collections, never invented per region.
- `pieces/labels` — the hard-cap idiom (a stated maximum honoured below, clamped at the bound) and
  the bench-guard shape.

## CONTRACT ASK

None required to land. Four asks for engine, in order of value:

1. A landed-at on quests (or `done` quests visible to one delta). Today a landed quest simply
   disappears from the open-rows snapshot, indistinguishable from void, so this piece DECIDED only a
   present-in-both transition to `done` counts as quest-landed. A `landed_at` (or a delta carrying
   the done upsert) would make the notice exact instead of inferred.
2. A canonical world-event frame on the feed. Fire opened/cleared, quest landed and region changed
   are derived here by diffing snapshots; an engine event kind per delta would let every seat announce
   the same history without each re-diffing.
3. An ask/answer shape. `ask-answered` is a known kind this layer accepts from a direct `notify()`
   call, but no collection or feed frame carries asks yet, so no adapter can derive it.
4. Sources on the live path (the feed piece's existing ask). Deltas carry no `sources`, so on a live
   feed a notice's source time goes stale between snapshots; `sourceOf` then honestly says the last
   snapshot's source or `unknown`.

History: none. This piece is new on 2026-12-16 (row SL-X W-world-g13, t_26121604464348e473).
Fix t_261216064320a78df9: a finite source time beyond the JS Date range (±8.64e15 ms) now names no time (sourceAt null) instead of throwing RangeError in isoOf().
