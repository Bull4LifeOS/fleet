# Gates: W-world-units (one InstancedMesh layer for every unit, updated by deltas)

Scope: `createUnitLayer(THREE, units, positions)` in `world_lab/pieces/units/units.mjs` —
one unit InstancedMesh (plus a ring InstancedMesh at the same indices), delta apply that
registers update ranges only for touched instances, `idAt(instanceId)`, bench and tests.
No edit outside `world_lab/pieces/units/` and `world_lab/test/units.test.mjs`.

- [x] G1: buffers hold one instance per unit with the right color per alive state (DONE WHEN 1)
  CHECK: cd world_lab && node --test test/units.test.mjs
  EXPECT: pass
  EVIDENCE: `# pass 18 / # fail 0` (2026-12-16, final state); colour/buffer tests at test/units.test.mjs synthetic + all 77 snapshot units

- [x] G2: apply() of a 1-unit delta touches only that instance; instanceMatrix/instanceColor (and ring) update ranges name exactly that instance (DONE WHEN 2)
  CHECK: cd world_lab && node --test test/units.test.mjs
  EXPECT: pass
  EVIDENCE: `# pass 18 / # fail 0`; test asserts exact ranges [{start:16,count:16}] / [{start:3,count:3}] and untouched instances byte-identical

- [x] G3: idAt() maps every instance back to its unit id, and returns null outside the live range (DONE WHEN 3)
  CHECK: cd world_lab && node --test test/units.test.mjs
  EXPECT: pass
  EVIDENCE: `# pass 18 / # fail 0`; idAt asserted for every instance (synthetic + 77 snapshot), after append/remove, and null for -1/count/1.5/NaN/string

- [x] G4: `node pieces/units/bench.mjs` prints one JSON line {"piece":"units",...} with ms to apply a 10-unit delta to 1,000 units (DONE WHEN 4)
  CHECK: cd world_lab && node pieces/units/bench.mjs
  EXPECT: "piece":"units"
  EVIDENCE: `{"piece":"units","units":1000,"delta_units":10,"repeats":2000,"ms":0.0141,"total_ms":28.17,"construction_ms":8.66}` (gate-check run, 2026-12-16, exactly one line)

- [x] G5: `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes and `python3 -m pytest -q` passes, no edit outside FILES (DONE WHEN 5)
  CHECK: cd world_lab && node --test "test/*.test.mjs"
  EXPECT: pass
  EVIDENCE: node `# tests 76 / # pass 76 / # fail 0` after `npm ci --ignore-scripts` (2026-12-16); python `6150 passed, 4 skipped, 868 xfailed` (fresh run, final state); git status shows only world_lab/pieces/units/ + world_lab/test/units.test.mjs

- [x] G6: size grows with public rating (rating, else score, else default; clamped), and a ring instance is non-zero iff full_power === false (null is not false)
  CHECK: cd world_lab && node --test test/units.test.mjs
  EXPECT: pass
  EVIDENCE: `# pass 18 / # fail 0`; sizeForUnit pinned (0->0.6, 5->1.0, 10->1.4, clamp, score fallback) and ring scales for false/true/null/absent + ring removal by delta

- [x] G7: delta forms (contract Delta, single Op, array, bare partial unit), mixed-collection filtering, partial merge, append/remove, atomic seq/schema refusal, position forms and fallback, and input purity each have a test
  CHECK: cd world_lab && node --test test/units.test.mjs
  EXPECT: pass
  EVIDENCE: `# pass 18 / # fail 0`; 18 tests cover forms, filtering, merge, append/remove, growth with stable mesh identity, grid-slot reuse, malformed-op atomicity, position forms (Map/object/function/array + delta moves), input purity

- [x] G8: README.md in the piece folder states what it does, its API, its measured bench numbers, the STUDY note, and CONTRACT ASK
  EVIDENCE: README.md sections `## STUDY note`, `## API`, `## Bench (measured 2026-12-16...)` with quoted JSON line, `## Tests`, `## CONTRACT ASK` (4 asks), `## History` — read back after final bench runs
