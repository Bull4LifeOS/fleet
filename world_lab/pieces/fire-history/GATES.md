# Gates for fire-history piece

## Gate G1: normalizeJournal
The journal normalization extracts fire events from both direct entries and replay-delta fires ops.
Verified by fire-card test: `normalizeJournal reads direct entries and replay-delta fires ops, sorted by seq`

## Gate G2: size class boundaries
Size class is age-based: `<1h`, `<6h`, `<24h`, `older` with edges at exactly 1h/6h/24ms.
Verified by test: `size class boundaries at 1h/6h/24h edges`

## Gate G3: no reader yet case
A fire with no journal events returns a no-reader curve (`noReader: true`, empty points), never an invented timeline.
Verified by tests: `curveForFire returns noReader curve for missing journal events`, `curveForFire returns noReader curve for null/undefined journal`

## Gate G4: downsampling keeps max 100 points per fire
When events exceed maxPoints, oldest are dropped, newest retained.
Verified by test: `curveForFire downsamples to maxPoints`

## Gate G5: pure function semantics
Same input journal and read time produces same curve, never mutates inputs.
Verified by tests: `curves are pure: same input = same output`, `curves are frozen and immutable`

## Gate G6: bench.mjs prints correct stats
The benchmark prints one JSON line with piece, fires curried, events read, no-reader count, ms.
```bash
node pieces/fire-history/bench.mjs
# {"piece":"fire-history","fires_curved":24,"events_read":0,"no_reader_count":24,"ms":...}
```

## Gate G7: npm ci passes
```bash
npm ci --ignore-scripts && node --test "test/*.test.mjs"
```

## Gate G8: pytest passes
```bash
python3 -m pytest -q
```