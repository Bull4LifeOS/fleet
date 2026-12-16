# STUDY note (fix row t_261216100137f4743e, before first code edit, 2026-12-16)

The lead returned the row: the GitHub runner's world_lab job
(`npm ci --ignore-scripts && node --test "test/*.test.mjs"`, node 22) is red on two named
tests. This note is written before the first code edit of the fix turn; sources dated
2026-12-16 (today), so no freshness window applies.

- **ASKS:** Make the two named tests green by fixing their cause, with all six DONE-WHEN
  lines still holding and the row CHECK green: `cd world_lab && node --test
  "test/*.test.mjs"` and `node pieces/seat-assigner/bench.mjs`, plus `python3 -m pytest -q`,
  with no edit outside FILES (`world_lab/pieces/seat-assigner/`,
  `world_lab/test/seat-assigner.test.mjs`). The failing names from the return: (1)
  `planted winner: least open claimed+READY load wins among alive seats`, (2) `batch
  suggestion maps every quest, is pure, frozen and never mutates input`.
- **BEST:** Diagnose each failure against the stated rule — least open claimed+READY load
  among alive seats, tie-break by seat id (README.md:3-9, the row brief) — never against
  the test's own words. (1) `planted winner` fails a `deepEqual` of the winner record: the
  piece leaks its internal classification fields (`kind: 'eligible'`, `status: 'eligible'`)
  into the public record the README documents as `{seat, alive, counts, load}`. House style
  strips internal fields from published records (route-planner rebuilds public legs without
  the internal `kind`/`closed`: `pieces/route-planner/route-planner.mjs:407-420`), so the
  fix is in the piece, not the assertion. (2) `batch suggestion` asserts `alpha` as winner
  while its own fixture comments the loads — `beta` claimed 1 + READY 0 = load 1, `alpha`
  0 + 2 = load 2 — so `beta` is the rule's winner and the expectation contradicts the
  stated rule, the passing planted-winner/tie tests and the passing snapshot oracle. The
  test is the wrong side: correct its expectations to assert the rule exactly (never bend
  the piece to a wrong expectation, and never weaken an assert — every corrected line still
  pins the rule, the runner-up, the loads, purity and frozen shape).
- **DATA:** Measured 2026-12-16 in this worktree (node v22.23.5): `node --test
  test/seat-assigner.test.mjs` → 13 tests, 11 pass, 2 fail. Failure 1 at
  `test/seat-assigner.test.mjs:49`: actual winner carries extra `kind`/`status` (source:
  `seat-assigner.mjs:99` → `:136-137` → the published winner/runner_up). Failure 2 at
  `test/seat-assigner.test.mjs:251`: `'beta' !== 'alpha'` (strictEqual), because the fixture
  at `:236-237` makes beta load 1 and alpha load 2 while `:251`, `:262`, `:275` assert
  alpha. The other 11 tests pass, including the exact-tie, all-idle, no-reader,
  empty-quest, single-seat, alias, malformed, snapshot-oracle and bench tests — evidence the
  rule implementation is right and only the public record shape and one fixture's
  expectations are wrong. Snapshot facts (cut 2026-12-15) re-verified: 24 seat-kind units,
  19 eligible, 4 stopped, 1 no-reader probe (`sirius`), winner `atlas`, runner-up
  `gemini_paid`, 100 quests.
- **PLAN:** (1) `seat-assigner.mjs`: publish eligible records as exactly
  `{seat, alive, counts, load}` — keep `kind` internal to the analysis only, as the landed
  siblings do. (2) `world_lab/test/seat-assigner.test.mjs`: correct the batch test's
  winner/runner-up/load expectations to the rule's answer (beta load 1 beats alpha load 2),
  keeping every purity, frozen, mapping and repeat-identity assertion. (3) README: document
  `reasons.ineligible`, replace the stale Bench section with the measured one-JSON line,
  and record the decision. (4) Run the row CHECK (this file's tests, the full world_lab
  suite, the bench), `python3 -m pytest -q`, fill GATES EVIDENCE from fresh output, commit.
- **DONE-10/10:** (1) both named tests green with the cause fixed, not the assertion
  weakened; (2) the full test file passes `# fail 0`; (3) the whole world_lab suite passes
  `# fail 0`; (4) the bench prints exactly one JSON line with `"piece":"seat-assigner"`,
  seats considered, suggestions made, no-reader seats and ms per 1,000 suggestions; (5)
  `python3 -m pytest -q` exit 0 with no edit outside FILES; (6) the public winner/runner-up
  record shape matches the README API exactly (`{seat, alive, counts, load}`); (7) the
  corrected batch test still pins the stated rule (least load wins, id tie-break), the
  runner-up, purity, frozen outputs and no input mutation; (8) README carries the measured
  bench line and the documented `reasons` keys; (9) GATES EVIDENCE lines quote fresh check
  output; (10) work committed on the row branch, sub-agent README re-read of the diff
  against the brief done before done.