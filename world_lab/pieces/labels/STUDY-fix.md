# STUDY note — row t_261216083229646de8 (SL-X, W-world-fix, labels phone-review fix)

Written before the first code edit of this row (FIRST-GO). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `ls tools/test_study_door.py`
-> no such file, the same absence the landed piece records in its README), so per that house
precedent the note ships inside the deliverable, here in the piece folder. The operative checks
are the row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the gates on
`GATES.md` (G13-G19); no claim is made that the named door test passes.

- **ASKS:** Fix exactly the defect a phone seat named in the landed labels piece (fleet main
  610a2287fa53, row t_261216031616cc571d) and nothing else, so the piece stays what the world
  already builds on. The defect: `tierOf` returns a function for `tier:'toString'` instead of a
  tier 0..3 or throwing the bad-tier TypeError, letting an invalid candidate outrank a fire
  candidate. QUOTE: `if (typeof c.tier === 'string' && c.tier in TIERS) return TIERS[c.tier];`
  (`labels.mjs:35`). DONE WHEN: a node test in `world_lab/test/labels.test.mjs` that fails on
  the old line and passes on the fix; every other test green; the piece README says in one line
  what was fixed. FILES: `world_lab/pieces/labels/` and `world_lab/test/labels.test.mjs` only.

- **BEST:** The root cause is the `in` check walking `Object.prototype`: `TIERS` is a frozen
  plain object (`labels.mjs:17`), so `'toString' in TIERS` is true and `TIERS['toString']` is
  `Object.prototype.toString` — a function, not a tier 0..3 — while `Number.isInteger` (`:36`)
  never rejects it because `:35` returns first. What the function does downstream: `tierName:
  TIER_NAMES[tier]` reads `undefined` (`:83`), and the comparator `a.tier - b.tier` (`:165`)
  evaluates NaN, which is falsy, so the tier criterion is silently dropped and the candidate
  ranks by level/score/distance instead — exactly how an invalid label outranks a fire. The
  repo's own idiom for this lookup is `Object.hasOwn(TABLE, key)` (14 sites, e.g.
  `region-scoreboard.mjs:58` "an alive of '__proto__'/'toString' must fall back, not inherit",
  `moves.mjs:173-174` with that comment, `units.mjs:268-269`, `firefx.mjs:81`), and `engines`
  pins node `>=22` (`world_lab/package.json:11-13`), so `Object.hasOwn` (node 16.9+) is the
  one-place fix at the quote's own reading: the inherited name falls through to the integer
  branch and to the bad-tier `TypeError` that `:37` already throws for `'soon'`. This adds no
  new rule — `:37` already declares a string outside the four names bad. No caller anywhere
  wants a function back (tests pin numbers: `labels.test.mjs:38`,
  `label-resolver.test.mjs:55`), and the snapshot path never supplies such a tier
  (`candidatesFrom` assigns only the four literals, `labels.mjs:220,232,245`), so the fix
  changes no real-world ranking. The same silent-mis-rank class exists in `tierOf`'s other
  caller `pieces/label-resolver/label-resolver.mjs:71` (its comparator `:107`), which this
  single fix repairs too; the two sibling `in`-against-a-frozen-table sites outside FILES
  (`notifications.mjs:111`, `snapshot-diff.mjs:263`) are left untouched per the row scope and
  noted in the piece README as a proposal.

- **DATA:** Measured on this checkout 2026-12-16 by reading the piece and its tests: on the old
  line `tierOf({id:'a', tier:'toString'})` returns `Object.prototype.toString` (no throw), and
  `rankLabels` over such a candidate then ranks it ahead of a lower-score fire (the defect);
  no existing test passes an inherited tier name — `labels.test.mjs:58` covers only `'soon'`
  (which already threw), and every `tier:` literal in `world_lab/test` is one of the four names
  or an integer — so the fix breaks no existing assertion. Suite sizes measured on the landed
  piece: `labels.test.mjs` 21 tests, whole `world_lab` suite 386 pass / 0 fail
  (`GATES.md` G6/G7), python baseline 6150 passed / 4 skipped / 868 xfailed (`GATES.md` G8);
  `label-resolver.test.mjs` uses only the four names plus tiers 2/3, so it stays green.
  Environment measured 2026-12-16: node v22.23.5, npm 10.9.9, `npm ci --ignore-scripts` exit 0
  (the row CHECK), no runtime dependency in `world_lab`.

- **PLAN:** (1) gates G13-G19 on the piece `GATES.md` (this row's ledger). (2) TDD: write the
  reproducing node tests first — `tierOf` throws the bad-tier `TypeError` for inherited names
  (`'toString'`, `'constructor'`, `'valueOf'`, `'hasOwnProperty'`, `'__proto__'`) instead of
  returning a function, `rankLabels` refuses such a candidate so it cannot outrank a fire, and
  the four valid names and integer tiers still resolve — then run them and watch them RED on
  the current line. (3) Fix the one quoted line to `Object.hasOwn(TIERS, c.tier)` with the
  house comment naming the inherited keys, and the one-word docstring delta. (4) Rerun the
  piece test file green, then the row CHECK and the python suite. (5) README one line plus a
  Tests and History entry; evidence into `GATES.md`; commit only this row's files (never the
  unrelated pre-existing `opencode.json` modification).

- **DONE-10/10:** (1) the defect reproduces RED on the old line — G13. (2) the new tests pass
  on the fixed piece — G14. (3) the row CHECK green: `npm ci --ignore-scripts` then the full
  `node --test "test/*.test.mjs"` suite — G15. (4) `python3 -m pytest -q` green — G16. (5) the
  piece README carries the one-line fix note — G17. (6) no edit outside this row's FILES — G18.
  (7) committed on the row branch — G19. The original build row's STUDY note (piece README)
  and gates G1-G12 stand unchanged.