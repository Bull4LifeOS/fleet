# STUDY note (fix row t_261216093234693916, before the first code edit, 2026-12-16)

PHONE-REVIEW row. The kit preamble names `tools/test_study_door.py` as this note's
check; measured in this checkout on 2026-12-16: that path does not exist
(`tools/` holds only `study_freshness_check.py`), the same absence the landed
siblings record. Per their precedent the note ships inside the row's FILES as a
file of its own, which also keeps the README's five-part count unchanged.

- **ASKS:** Fix only the phone-review defect and nothing else, so the piece stays
  what the world already builds on. The defect: the new state/status fallback
  treats only `undefined` as absent, so a JSON `null` blocks the fallback — a
  dated unit with `alive: null` and `state: "working"` (or no `alive`,
  `state: null`, `status: "working"`) yields `raw = null`, then `bucket = null`,
  so `expected[bucket] += 1` writes `expected.null = NaN` instead of counting
  the seat as alive: it disappears from every real bucket and corrupts the
  bench's independent re-derivation. QUOTE:
  `const raw = u.alive !== undefined ? u.alive : u.state !== undefined ? u.state : u.status;`
  (`pieces/seat-health/bench.mjs:37`). Reproduce with a node test in
  `world_lab/test/seat-health.test.mjs` that is RED on the current piece and
  GREEN after the fix; the piece README records what was fixed in one line;
  every other piece, `src/feed/`, `data/` and every existing test stays exactly
  as it is.
- **BEST:** One rule, one correction: a state field that is JSON `null` carries
  no state and the next field decides, exactly like an absent one. The same
  idiom sits in the piece's resolver (`seat-health.mjs:71-76` `rawStateOf`:
  `!== undefined` skips absent only), and the bench runs `seatHealth(snap)` at
  `bench.mjs:19` before its re-derivation, so a bench-only fix is unreachable for
  dated seats: the module itself throws `unknown state null` first — the bench
  line and the module line are one rule and move together. DECIDED: fix
  `rawStateOf` and the bench oracle line to skip absent-or-null, and keep the
  bench an independent oracle (no export of `rawStateOf`, mirroring the previous
  fix row's decision at `README.md:280-281`). The timestamp chain is NOT touched:
  a null first-present timestamp still reads `undated`, no fall-through — that is
  its documented, tested rule (`README.md:111-115`, `test:170`). The refusal of
  a dated seat whose every state field is null/missing stays (a null-skip must
  not become a guess).
- **DATA:** Measured 2026-12-16 on the current tree. The quoted line is
  `bench.mjs:37`; `expected` is the four-bucket partition re-derived off the
  planted snapshot (`bench.mjs:29,39`) and `kindCounts` its seat-kind subset
  (`:33,46-49`), both compared against the module's report at `:65-77`, so a
  `null` bucket key would corrupt the guard that exists to check the module
  (`expected.null = NaN` is invisible to the four-key `sum()` at `:58`). The cut
  snapshot carries the bug latent, not live: all 77 units carry a string
  `alive` (working 17 / waiting 56 / stopped 4), zero `state`/`status` keys and
  zero null `alive` values in `data/snapshot/world.json` — the defect is
  reachable only through delta / `{seats}` / bare-array inputs (and Suite-port
  feed consumers), never through the pinned snapshot. `contract.js:27,56`
  validates `alive` into `['working','waiting','stopped']`, so a null is not
  contract-producible either — but the piece's published contract accepts the
  `state`/`status` fallback and hand-built/delta records, where a null is
  possible.
- **PLAN:** TDD. (1) Add one test to `world_lab/test/seat-health.test.mjs`
  named `a JSON null state field falls through to the next state in the bench
  oracle` (it avoids the name patterns `GATES.md` G1-G8/G15 grep for), asserting
  directly that `seatHealth` counts `alive: null` + `state: 'working'` as alive,
  `state: null` + `status: 'working'` as alive, `alive: null` + `status:
  'waiting'` as waiting (RED today: the module throws `unknown state null`);
  that a dated seat whose every state field is null/missing is still refused; and
  that the timestamp chain keeps `updated_at: null` -> `undated`. It then spawns
  the bench through the sibling temp-mirror pattern (copy `bench.mjs`,
  `seat-health.mjs`, `src/feed/contract.js`, plant a snapshot with the null
  cases) asserting exit 0, one JSON line and the counts (RED today: exit 1).
  (2) Fix `rawStateOf` (`seat-health.mjs:71-76`) and the bench oracle line
  (`bench.mjs:37`) to skip absent-or-null with comments naming the rule.
  (3) Update the README: state-resolution rule, Tests count/case, one History
  line. (4) Append the G16 fix ledger to `GATES.md` with CHECK/EXPECT/EVIDENCE.
  (5) Run the row CHECK, the full node suite, `python3 -m pytest -q`; a checker
  and a reader re-read the diff against this brief.
- **DONE-10/10:** the new test fails on the old lines and passes on the fix
  (revert re-checked RED); a still-null-everywhere dated seat is refused, not
  guessed; the timestamp chain's null -> `undated` rule is unchanged (existing
  test stays green); the real-snapshot bench prints one JSON line with unchanged
  counts (77, 17/56/4/0, seat-kinds 24); the full
  `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q` pass; the
  README carries the one-line fix under History; no file outside
  `pieces/seat-health/` and `world_lab/test/seat-health.test.mjs` is edited.

# STUDY note (fix row t_2612161940557618f1, before the first code edit, 2026-12-16)

- **ASKS:** Fix only the timestamp-chain half of the null-means-absent principle: a JSON `null` first-present timestamp must not block the later field or collection fallback, while an unparseable first-present timestamp still reads `undated`; every other piece, `src/feed/`, `data/` and existing test stays as it is.
- **BEST:** Mirror the state-field fix (`seat-health.mjs` `rawStateOf` and `bench.mjs` raw-state loop) in the adjacent timestamp chain: skip `undefined` *and* `null` before treating a field as present, so a null carries no timestamp and the next field decides; keep unparseable (non-null) values terminal so a garbage first field is never rescued by a later one.
- **DATA:** Measured 2026-12-16 on the current tree. The cut snapshot has no per-seat timestamp, so all 77 units inherit `sources.units.at` (2026-12-15T19:31:27Z); the defect is reachable through delta / `{seats}` / bare-array inputs and hand-built records where a null timestamp field is possible. `parseSeatTime(null)` already returns `null`, so only the presence test (`!== undefined`) needed widening.
- **PLAN:** TDD. Add two node tests (`a JSON null first-present timestamp falls through to the next timestamp field`, `bench counts a seat whose first-present timestamp is JSON null`) that are RED on the old lines and GREEN on the fix; widen the presence test in `normalizeSeat` and the bench oracle loop; update the README timestamp decision and History; leave `GATES.md` untouched.
- **DONE-10/10:** both new tests fail on the old lines and pass on the fix (revert re-checked RED); a null-only timestamp falls back to the collection time, an unparseable first-present timestamp stays `undated`; the real-snapshot bench is unchanged (77, 17/56/4/0, seat-kinds 24); full node suite 1171 pass / 0 fail; `python3 -m pytest -q` 6163 passed.
