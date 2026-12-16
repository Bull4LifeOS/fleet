# GATES — inventory-r10 phone-review fix (row t_26121611521893a9b3)

Brief's defect: `export const MISSING_NAME = 'missing-name';` collides with a legitimate record id whose
value is the string `missing-name`, so `nameOf` returns that real id verbatim while an id-less record
reads the same flag: `panelData` emits identical names for a real record and a missing-id record.

## Gates

- [x] G0 STUDY note written before the first code edit (FIRST-GO), covering the defect, the sibling
      precedent, the fix shape and the check plan.
  CHECK: grep -c "STUDY note" world_lab/pieces/inventory-r10/README.md
  EXPECT: 1
  EVIDENCE: README.md:12 "## STUDY note (FIRST-GO, five parts, written before the first code line of this row)" plus the row-fix section added below it (2026-12-16).

- [ ] G1 A node test in world_lab/test/inventory-r10.test.mjs reproduces the defect: RED on the old line.
  CHECK: git stash list; git diff HEAD --stat; node --test world_lab/test/inventory-r10.test.mjs 2>&1 | tail -5
  EXPECT: fail 1
  EVIDENCE: pending

- [ ] G2 The defect is fixed in world_lab/pieces/inventory-r10/inventory-r10.mjs so a record whose real id
      is the literal `missing-name` is distinguishable from a record with no id.
  CHECK: node --test world_lab/test/inventory-r10.test.mjs 2>&1 | tail -5
  EXPECT: fail 0
  EVIDENCE: pending

- [ ] G3 The full world_lab node --test suite is green (the row's own CHECK).
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | tail -8
  EXPECT: fail 0
  EVIDENCE: pending

- [ ] G4 No test outside the row's FILES changed: git status shows only world_lab/pieces/inventory-r10/
      and world_lab/test/inventory-r10.test.mjs.
  CHECK: git status --porcelain | grep -v "^ M opencode.json" | awk '{print $2}'
  EXPECT: world_lab/pieces/inventory-r10/
  EVIDENCE: pending

- [ ] G5 privacy.test.mjs green (no private text in any file I touched).
  CHECK: cd world_lab && node --test test/privacy.test.mjs 2>&1 | tail -4
  EXPECT: pass
  EVIDENCE: pending

- [ ] G6 the repo's python suite is green.
  CHECK: python3 -m pytest -q 2>&1 | tail -3
  EXPECT: passed
  EVIDENCE: pending

- [ ] G7 README says in one line what was fixed.
  CHECK: grep -n "Fixed" world_lab/pieces/inventory-r10/README.md | head -3
  EXPECT: Fixed (phone review
  EVIDENCE: pending

- [ ] G8 bench still prints exactly one JSON line with the measured counts.
  CHECK: cd world_lab && node pieces/inventory-r10/bench.mjs | wc -l
  EXPECT: 1
  EVIDENCE: pending