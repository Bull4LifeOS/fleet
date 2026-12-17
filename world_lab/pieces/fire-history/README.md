# piece: fire-history curve of size-class evolution for a single fire

A fire's journal events (`opened`/`resized`/`cleared`/`reopened`) translate to a curve of size-class changes over time. Each event maps to a point on the curve with its age at that moment and the corresponding size class (`<1h`, `<6h`, `<24h`, `older`).

## Fixed in this row (t_261217003119950917)

Omitting `options.at` no longer fabricates zero-age `<1h` points: an unpinned curve keeps its events with `ageMs: null` and `sizeClass: null` (undated), never age 0.

## Fixed in this row (t_2612170231282ce36b)

The read-time parsing already skips an explicitly supplied `options.at: null` (leaving `readMs = null`), so `{ at: null }` yields undated points with null `ageMs`/`sizeClass` and never throws or treats null as a supplied time; the line is right as written, no code change needed.

## Size Classes

Based on age at each event time:

| Age | Size Class |
|-----|------------|
| < 1 hour | `<1h` |
| < 6 hours | `<6h` |
| < 24 hours | `<24h` |
| >= 24 hours | `older` |

Edges belong to the older class: exactly 1h is `<6h`, exactly 24h is `older`.

## Sampling

When there are many events, the curve is downsampled to keep at most `maxPoints` points (default 100). The newest point is always retained (named by seq).

## No Reader Yet

A fire with no journal events yields a "no reader yet" curve:

```json
{
  "fireId": "meter:strength_gap",
  "points": [],
  "count": 0,
  "noReader": true
}
```

Never an invented timeline.

## API

### `normalizeJournal(journal)`
Reused from fire-card. Normalizes journal entries (direct `{seq, at, type, fireId}` or replay deltas `{seq, at, ops}` with fires-collection ops) to events sorted by seq.

### `curveForFire(journal, fireId, options?)`

Builds a curve for one fire:

- `journal`: array of journal entries in delta or direct format
- `fireId`: the fire's contract id (e.g., `'meter:strength_gap'`)
- `options`:
  - `at`: pinned read time (ISO string, epoch ms, or Date); omitted or null means undated (`ageMs` and `sizeClass` are null, never age 0)
  - `maxPoints`: max points to retain (default 100)

Returns a frozen curve object:
```json
{
  "fireId": "string",
  "points": [{"seq": number, "at": string, "ageMs": "number|null", "sizeClass": "string|null"}],
  "count": number,
  "noReader": boolean,
  "dropped": number
}
```

### `buildFireCurves(fires, journal, options?)`

Builds curves for all fires:

- `fires`: list of fires with `{id}` (from `firesFrom` or enriched)
- `journal`: journal entries
- `options`: same as `curveForFire`

Returns:
```json
{
  "curves": "Map<string, curve>",
  "eventsRead": number,
  "noReaderCount": number
}
```

## Bench

Measured on real snapshot (77 units, 239 jobs, 76 meters, 5 machines, 100 quests):

```bash
node pieces/fire-history/bench.mjs
```

```json
{"piece":"fire-history","fires_curved":24,"events_read":0,"no_reader_count":24,"ms":0.61}
```

Note: No real fire journal exists on disk, so all 24 fires show `no_reader_count: 24`.

## Tests

All rules verified in `world_lab/test/fire-history.test.mjs`:

- Journal normalization (direct and delta formats)
- Size class boundaries at 1h/6h/24h
- No reader yet case
- Downsampling to maxPoints
- Pure function semantics (same input = same output)
- Immutable/frozen output
- Replay delta fires ops skipping non-fires ops
- Reopened as opened event
- Omitted read time leaves points undated (`ageMs`/`sizeClass` null), never age 0