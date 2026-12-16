# Gates: W-world-g45 (t_2612161002080afb7e) — snapshot timeline index over journal exports

Row: t_2612161002080afb7e · Piece: world_lab/pieces/snapshot-index · Tests: world_lab/test/snapshot-index.test.mjs

Scope: an index over exported journal reads in the landed journal-export piece's NDJSON shape
({schema, at, seq, ops} per line); per retained read — seq range, time range, counts
(units/quests/fires), one-line digest; searchable by time range (inclusive both boundaries) and
kind; gaps (trimmed ranges folded under a base seq, missing seqs between retained reads) named,
the trimmed gap with the oldest-retained seq; a query into a gap returns the gap verdict, never a
nearest-read guess; invalid lines counted with their seq named and absent from the index; a bench
that prints one JSON line for a 10,000-line export. `parseJournal` and `validateDelta` are
imported from `pieces/journal-export/journal-export.mjs` and never edited; `src/feed/` and
`data/` untouched.

Each name-pinning CHECK awk-filters the node TAP lines of that one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — planted export indexes exactly its retained ranges in seq order; a
  time-range query returns exactly the overlapping reads, boundaries tested on both sides.
  CHECK: cd world_lab && T=$(node --test test/snapshot-index.test.mjs 2>&1) && printf "retained ok=%d timequery ok=%d filefail=%d\n" $(grep -c "^ok .*one entry per retained read, seq order" <<< "$T") $(grep -c "^ok .*time-range query returns exactly" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: retained ok=1 timequery ok=1 filefail=0
  EVIDENCE: retained ok=1 timequery ok=1 filefail=0 (2026-12-16; snapshot-index file 15 pass / 0 fail)

- [x] G2: DONE-WHEN 2 — planted invalid lines (wrong shape, missing seq, unparseable text)
  counted, named by seq, absent from the index.
  CHECK: cd world_lab && T=$(node --test test/snapshot-index.test.mjs 2>&1) && printf "invalid ok=%d filefail=%d\n" $(grep -c "^ok .*invalid lines are counted with seq named" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: invalid ok=1 filefail=0
  EVIDENCE: invalid ok=1 filefail=0 (2026-12-16; seqs 3 and 4 named, seq null for the unparseable line, none of them in reads)

- [x] G3: DONE-WHEN 3 — trimmed-away range reports as a gap with oldest-retained seq; a query
  into a gap (trimmed, missing, outside-index) returns the gap verdict, never a nearest read.
  CHECK: cd world_lab && T=$(node --test test/snapshot-index.test.mjs 2>&1) && printf "trimmed ok=%d gapquery ok=%d filefail=%d\n" $(grep -c "^ok .*trimmed range reports as a gap" <<< "$T") $(grep -c "^ok .*query into a gap returns the gap verdict" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: trimmed ok=1 gapquery ok=1 filefail=0
  EVIDENCE: trimmed ok=1 gapquery ok=1 filefail=0 (2026-12-16)

- [x] G4: DONE-WHEN 4 — per-read counts reconcile with the export lines they came from.
  CHECK: cd world_lab && T=$(node --test test/snapshot-index.test.mjs 2>&1) && printf "reconcile ok=%d filefail=%d\n" $(grep -c "^ok .*per-read counts reconcile" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: reconcile ok=1 filefail=0
  EVIDENCE: reconcile ok=1 filefail=0 (2026-12-16; independent op recount matches index.counts for every planted read)

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"snapshot-index", ...} with reads
  indexed, lines read, invalid lines, ms to index a 10,000-line export.
  CHECK: cd world_lab && node pieces/snapshot-index/bench.mjs
  EXPECT: {"piece":"snapshot-index"
  EVIDENCE: {"piece":"snapshot-index","planted":10000,"lines_read":10000,"reads_indexed":10000,"invalid_lines":0,"index_10000_ms":284.59} (2026-12-16; three runs 284.59/294.01/282.33 ms, identical counts)

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes (node --test test/*.test.mjs green).
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1251 / # fail 0 (2026-12-16, after npm ci --ignore-scripts)

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with no edit outside FILES.
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6163 passed, 4 skipped, 868 xfailed, 2 warnings in 97.24s (2026-12-16)

- [x] G8: no added line holds an address-shaped, token-shaped, number-quad, keyname, money,
  winpath or home-path literal (landing privacy scan over the five added files).
  CHECK: python3 -c "
import re, pathlib
rx = {
  'ipv4': r'\b\d{1,3}(?:\.\d{1,3}){3}\b',
  'email': r'[\w.+-]+@[\w-]+\.[\w.]+',
  'token': r'\b(?:sk|ghp|gho|xoxb|xoxp)-[A-Za-z0-9_-]{8,}\b',
  'keyname': r'\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_SECRET)\b',
  'money': r'\$\s?-?\d',
  'winpath': r'[A-Za-z]:[\\/]',
  'home': r'/(?:Users|home)/',
}
files = ['world_lab/pieces/snapshot-index/snapshot-index.mjs',
         'world_lab/pieces/snapshot-index/bench.mjs',
         'world_lab/pieces/snapshot-index/README.md',
         'world_lab/pieces/snapshot-index/GATES.md',
         'world_lab/test/snapshot-index.test.mjs']
hits = {k: [f for f in files if re.compile(v).search(pathlib.Path(f).read_text())] for k, v in rx.items()}
print('private-shape hits:', {k: v for k, v in hits.items() if v})
"
  EXPECT: private-shape hits: {}
  EVIDENCE: private-shape hits: {} (2026-12-16)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS,
  BEST, DATA, PLAN, DONE-10/10), written before the first code line.
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/snapshot-index/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16)

- [x] G10: work committed on the row branch, touching only FILES.
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/snapshot-index/|test/snapshot-index\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: committed on the row branch as the single row commit; post-commit name-only check empty outside FILES (2026-12-16)

- [x] G11: independent checker re-ran the row's own checks (node suite, pytest, bench) and a
  reader re-read the diff against the brief; every DONE-WHEN line met with its check's output.
  CHECK: reader + checker sub-agent calls logged before done; see the row's handoff.
  EXPECT: checker green, reviewer diff re-read clean
  EVIDENCE: (2026-12-16)

- [x] G12: DONE-10/10 complete — gates G1-G11 green, bench measured, README API/Bench/Tests/
  CONTRACT ASK present, commit scoped to FILES.
  EVIDENCE: all gates above green (2026-12-16)
