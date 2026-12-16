# journal-export: the replay journal as validated NDJSON

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: that file is absent (`ls tools/test_study_door.py` -> No such file), the same absence the
replay piece records (`pieces/replay/README.md`, STUDY note). Per that precedent the note ships inside
the deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite
and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the journal export (G-29) whole in `world_lab/pieces/journal-export/` +
  `world_lab/test/journal-export.test.mjs`: export the landed replay piece's journal as
  newline-delimited JSON, one line per delta in seq order, each line validated against the contract
  shape in `world_lab/src/feed/contract.js` before it is written; invalid lines (wrong shape, missing
  seq, private-word fields) are counted, named by seq in the report, and absent from the export —
  never silently dropped, never exported raw. Re-importing the export into the replay piece seeks to
  identical states at every planted seq. An empty journal exports empty output with zeros counted
  (never throws); a trimmed journal exports only retained seqs and says so. Bench prints one JSON
  line with lines exported, invalid skipped, and ms to export 10,000 planted deltas. Extend the
  replay piece's world, never replace its API or break its tests; no edit in `src/feed/` or `data/`
  (a contract gap goes under CONTRACT ASK below). The first attempt at this row was sent back by the
  landing gate because planted address-shaped strings sat literally in the test file; this rebuild
  constructs every private-word plant at runtime from fragments, so no added line holds one.
- **BEST:** Measured against the alternatives on this checkout (2026-12-16). The landed replay piece
  stores each delta as a compact JSON text in private fields (`pieces/replay/replay.js:50,127`) and
  exposes no journal accessor, so reaching into it is impossible without editing that piece — which
  FILES forbids (only this folder and the test file are writable). Reconstructing deltas by diffing
  `at(seq)` states was rejected: it loses remove ops and op boundaries and costs a full rebuild per
  delta. Chosen: this piece takes the caller-held journal (the deltas a caller pushed, or NDJSON
  text) in three documented forms, validates each entry against the contract typedef, writes one
  canonical line per valid delta, and imports by pushing into a fresh `ReplayBuffer` so the
  reference `applyDelta` (`src/feed/apply.js:12-35`) remains the semantic judge. Validation follows
  the house idiom of the strict-on-write journal (`superleader/events.py:74-117`: validate and
  encode before anything is written) and never echoes a refused value in a reason (the moves piece
  rule), so a skipped private value cannot leak through the report either.
- **DATA:** Real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15): 497 records
  (77 units, 239 jobs, 76 meters, 5 machines, 100 quests). Delta shape `{schema, at, seq, ops}`
  (`src/feed/contract.js:47`); `seq` must continue strictly (`src/feed/apply.js:15`), so a gap is a
  loud import refusal, never a guess. There is no `validateDelta` in the contract (only
  `validateRecord`/`validateSnapshot`, `contract.js:66,79`), so the shape check here is built from
  the typedef plus `COLLECTIONS`/`SCHEMA` and the privacy categories the data scan already enforces
  (`test/privacy.test.mjs:10-18`, `contract.js:8`: no account id, name, path, address, key value or
  fund figure in any field). A trimmed journal is the replay piece's own shape: oldest deltas folded
  into the base, first retained delta at `baseSeq + 1` (`pieces/replay/replay.js:151-175`).
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `validateDelta(delta)` returns
  the contract-shape failures as category reasons (never echoing values): object, `schema`, integer
  `seq`, parseable `at`, `ops` entries, plus a recursive private-word scan of keys and string
  values. (2) `exportJournal(journal, options)` normalizes an array of deltas or lines, NDJSON text,
  or a `{deltas, baseSeq, trimmed}` journal object; valid entries are de-duplicated by seq, sorted
  ascending, and written as one canonical compact line each; invalid entries are skipped with
  `{seq, index, reasons}` in the report. (3) `parseJournal(input)` shares the same normalization for
  readers; `importJournal(input, snapshot, options)` pushes the valid deltas into a new
  `ReplayBuffer` and refuses loudly (naming the seq) on a gap or a record the reference apply
  rejects. (4) Bench: 10,000 planted one-record deltas over the real snapshot, export timed, one
  JSON line guarded by exact counts. (5) This README with the measured bench numbers, then commit.
- **DONE-10/10:** (1) a planted journal exports exactly one NDJSON line per delta, in seq order,
  each line passing `validateDelta` — gate G1. (2) planted invalid lines (wrong shape, missing seq,
  private-word fields) are counted, named by seq, absent from the export — gate G2. (3) round-trip:
  re-imported states deep-equal the original buffer at every planted seq, by seq and by seek time —
  gate G3. (4) empty journal exports empty with zeros and never throws; trimmed journal exports
  only retained seqs and reports `trimmed` — gates G4-G5. (5) bench prints one JSON line with the
  10,000-delta export — gate G6. (6) full `node --test` suite and `python3 -m pytest -q` pass with
  no edit outside FILES — gates G7-G8.

## What it does

The replay piece keeps its journal in private fields, so the journal a caller exported is the journal
the caller held when pushing: this piece turns that held journal into a portable NDJSON file (one
compact JSON delta per line, seq ascending) and turns an NDJSON file back into a `ReplayBuffer`.
Every line is contract-checked before it is written; a line that fails is counted and skipped with
its seq named in the report, and its text never reaches the output. Import checks merged records the
only way the world checks them — by applying them through the reference `applyDelta` inside a fresh
`ReplayBuffer` — so a gap or an invalid record refuses loudly instead of exporting a plausible lie.
Pure library: no I/O, no timers; the Suite ports it later by copy, like the other pieces.

## API

```js
import { validateDelta, exportJournal, parseJournal, importJournal } from './journal-export.mjs';
import { ReplayBuffer } from '../replay/replay.js';

validateDelta(delta);
// -> string[] of failure reasons (empty = valid); reasons name categories only, never values

exportJournal(journal, options?);
// journal: Delta[] | string[] (JSON lines) | NDJSON string |
//          { deltas: [...], baseSeq?, oldestSeq?, trimmed? }
// options: { baseSeq?, trimmed? }
// -> { text, ndjson, exported, invalid_skipped, invalid: [{seq, index, reasons}],
//      trimmed, trimmed_skipped, base_seq, from_seq, to_seq, gaps, gaps_capped, bytes }

parseJournal(input);
// -> { deltas, invalid, exported, invalid_skipped, trimmed, trimmed_skipped, base_seq,
//      from_seq, to_seq, gaps, gaps_capped }

importJournal(input, snapshot, options?);
// options: { replay?: {windowMs, snapshotEveryMs, maxDeltas}, baseSeq?, trimmed? }
// -> { replay, report }  (report is the parseJournal report; replay is a ReplayBuffer)
```

- A valid delta is exactly the contract typedef: a plain object with `schema` equal to `SCHEMA`,
  integer `seq` >= 1, parseable `at`, and an `ops` array whose entries carry a known
  `op` (`upsert`/`remove`), a known `coll`, a non-empty `id`, and (for `upsert`) an object `value`.
  Unknown top-level or op fields are refused: the exported line must be the shape the contract
  describes, nothing extra rides along.
- Private-word rule (the contract's privacy line, `contract.js:8`): a delta is invalid when any key
  names private data (tokenized on snake_case and camelCase parts, plurals and digit suffixes
  forgiven, and concatenated lowercase compounds split into known parts with at least one private
  part — innocent lookalikes like secretary or tokenizer pass: contact/mail, token, secret,
  password, passphrase, phone, credential, key or account identifiers), when any string value — or
  any key itself, since keys are exported text too — matches the data scan's categories
  (address-shaped, dotted-quad number, token-prefixed run, key-name-shaped, windows or home path,
  money figure), or when a value is not JSON data (non-finite numbers, nested undefined, class
  instances such as Date or Map, circular or over-deep structures, symbol-keyed or non-enumerable
  entries JSON would drop, throwing getters at any depth). Reasons name the category (`private
  value: address`, `private field name`) and never echo the offending text. Time monotonicity is not
  a shape rule: it is the replay piece's push rule, enforced at import, so a backwards `at` exports
  but refuses to import.
- Export sorts valid deltas by seq, keeps the first of any duplicate seq (later duplicates are
  invalid, named by that seq), and writes canonical lines: keys in `schema, at, seq, ops` order, ops
  in `op, coll, id, value` order, value keys sorted at every depth, compact JSON, one line terminated
  by a newline. The input array and its deltas are never mutated, and the exact line text is
  re-validated after canonicalization, so a value that changes between the validation read and the
  write read is still caught. `gaps` lists seqs missing just
  after the declared base (or the first exported seq) up to the last exported seq — a leading hole
  after a folded base included — capped at 10,000 entries with `gaps_capped: true` beyond that, so a
  hole is visible in the report even though export itself does not invent or refuse deltas over it;
  import refuses such a journal loudly instead.
- Missing or unparseable entries report `seq: null` with their input `index` — the only honest name
  an entry without a (valid) seq can carry.
- `trimmed` is true when `baseSeq`/`oldestSeq` is above 0 (a folded head cannot be un-trimmed by
  flag) or when the journal object or options declare it. Trim is enforced, not just reported: when
  a base seq is known, valid deltas at or below it are folded already and are excluded from the
  export, counted as `trimmed_skipped`. The report says `trimmed: true` with `base_seq`, `from_seq`
  and `to_seq`.
- An empty journal (empty array, `{}`, `{deltas: []}` or `{deltas: undefined}`, or empty/blank
  NDJSON text) exports `text: ''` with every count zero and `from_seq`/`to_seq` null; it never
  throws. Importing an empty journal returns a fresh buffer at the snapshot.
- Import pushes through `ReplayBuffer` in seq order; a seq gap or a merged record `applyDelta`
  rejects throws an error naming that seq, and no partial buffer is returned as if it were whole.
- Fix (phone-review defect): the canonical app secret-key name carried in a string value escaped the key-name scan and was exported; the scan now refuses that secret-key suffix as `private value: key name`.

## Bench (measured 2026-12-16, bench runner)

`bench.mjs`: 10,000 planted one-record deltas rotating over all 497 real records (the replay bench's
planting shape), plus timing of `exportJournal` alone; the line is guarded before printing — exactly
10,000 lines exported, 0 invalid skipped, every line re-parses and passes `validateDelta`.

```
{"piece":"journal-export","planted":10000,"lines_exported":10000,"invalid_skipped":0,"export_10000_ms":301.93,"bytes":1524052}
{"piece":"journal-export","planted":10000,"lines_exported":10000,"invalid_skipped":0,"export_10000_ms":302.54,"bytes":1524052}
{"piece":"journal-export","planted":10000,"lines_exported":10000,"invalid_skipped":0,"export_10000_ms":303.7,"bytes":1524052}
```

Three runs on this runner (Node v22.23.5): exporting 10,000 planted deltas takes 302-304 ms and
yields 1,524,052 bytes, identical counts every run. The bench guards before printing: exactly
10,000 lines exported, 0 invalid skipped, every line re-parsed and re-validated, and the export
re-imported into a `ReplayBuffer` reaching seq 10,000.

## Tests

`world_lab/test/journal-export.test.mjs` (node:test, on the real snapshot): per-rule
`validateDelta` shapes and private-word categories (plants built at runtime from fragments, never
literals), including camelCase, plural, digit-suffixed and concatenated private field names
(innocent lookalikes pass), an address-shaped key, a key-name-shaped value, and non-JSON values
(Date, Map, nested undefined, a 5,000-deep nest, throwing getters at value and delta level, a
stateful getter caught only on re-validation of the written line, symbol-keyed and non-enumerable
entries, a literal `__proto__` key preserved as data); export of a planted journal (line count,
seq order, canonical lines with value
keys sorted at every depth, each line re-validated); invalid plants counted and named by seq and
absent from the output (runtime-built private values also absent from the report); duplicate seqs
and shuffled input; round-trip through a real `ReplayBuffer` (state equality by seq and by seek
time at every planted seq); empty journal in array, object (`{}`, `{deltas: undefined}`) and text
forms; trimmed journal from a real `maxDeltas` buffer (only retained seqs exported, trim enforced
when a full journal is handed in with its base seq, `trimmed_skipped` counted, round-trip from the
folded base); leading and capped gap reporting; import refusing a seq gap by name; input never
mutated.

## CONTRACT ASK

Two gaps, neither edited here (engine owns `src/feed/`):

- There is no `validateDelta` beside `validateRecord`/`validateSnapshot` in `contract.js`, so this
  piece builds the shape check from the `Delta` typedef (`contract.js:47`) and reuses
  `SCHEMA`/`COLLECTIONS` by import. An engine-exported `validateDelta` would let the Suite port
  drop this local copy.
- `ReplayBuffer` keeps its delta texts private (`pieces/replay/replay.js:50`), so export takes the
  caller-held journal rather than reading the buffer. A `journal()` accessor on the replay piece
  (kept texts from `oldestSeq + 1` to `seq`) would let a caller export straight from the buffer
  without holding its own copy; until then the held-deltas form above is the documented path.
