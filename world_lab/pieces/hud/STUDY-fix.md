# STUDY note — row t_2612160822172a6211 (SL-X, W-world-fix, hud phone-review fix)

Written before the first code edit of this row (FIRST-GO). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `ls tools/` -> only
`study_freshness_check.py`), the same absence the piece README records, so per that house
precedent the note ships inside the deliverable, here in the piece folder. The operative checks
are the row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the gates on
`GATES.md` (F1-F10); no claim is made that the named door test passes.

- **ASKS:** Fix exactly the defect a phone seat named in the landed hud piece (fleet main
  24505c25b9f6, row t_261215234702929d9e) and nothing else, so the piece stays what the world
  already builds on. The defect: `loadHudComponent` permanently caches a rejected first load —
  `cachedLoad ??=` stores the async IIFE promise and never clears it on compile/write/import
  failure, so every later render in the same process rejects until restart instead of retrying.
  QUOTE: `return { component: mod.default, warnings: compiled.warnings, runes: compiled.runes };`
  (`server.mjs:46`, inside the cached async IIFE at `server.mjs:39-50`). DONE WHEN: a node test
  in `world_lab/test/hud.test.mjs` that fails on the old line and passes on the fix; every other
  test green; the piece README says in one line what was fixed. FILES: `world_lab/pieces/hud/`
  and `world_lab/test/hud.test.mjs` only.

- **BEST:** Root cause is the memo itself, not the load body it quotes: `cachedLoad ??=` (line 39)
  writes once, and the only handler on the attempt is the `finally` at 47-49, which removes the
  temp compiled file and says nothing about the slot. So a throw at any of the three steps that
  can throw — `compileHudSource()`'s `readFileSync` (21-30), `writeFileSync(tmp, ...)` (43) or
  `await import(tmp.href)` (45) — leaves a rejected promise in `cachedLoad` for the life of the
  process. Every caller then re-reads the same rejection: `renderHudRegion` (67) and
  `renderAllHudRegions` (81) await it unconditionally, so every region render of the world
  rejects, and the test (hud.test.mjs:192) and the bench (bench.mjs:37 via
  `renderAllHudRegions`) stop working until the process restarts. Measured live on the unfixed
  piece: hide the component source for a moment, call load twice, restore, and the third load
  still rejects with the first load's ENOENT — and the two failure objects are the SAME object
  (`err1 === err2`), which is the direct proof that no retry happens. The fix is the memo's own
  contract, not a new rule: a promise memo caches a RESULT, and a failure is not a result. The
  repo's own idiom for exactly this is the serialization tail in `pieces/feed/server.mjs:185-189`
  (`tail = run.then(() => {}, () => {})` — a failed load is re-armed for the next one), and
  `pieces/feed-client/feed-client.mjs:598-608` shows the sibling cached-promise shape whose
  stored promise cannot reject by construction. So the one-place fix at the quote's own reading is
  to clear the slot when the attempt rejects, keeping the success path exactly as landed (a
  process-wide singleton: Node caches modules by URL, `server.mjs:33-35`). Considered and
  rejected: a retry loop with a bounded attempt count (a cap the brief did not ask for, and it
  would mask a persistent fault instead of letting the process retry); a `setTimeout` backoff
  (a delay of this row's own, and none of the callers are a loop that needs one); re-throwing
  synchronously (a contract change for `loadHudComponent`, which is `async`-returning today). No
  caller anywhere wants a poisoned cache: the piece's own README (150) says "compiles once
  (cached per process)", which is about the SUCCESS path.

- **DATA:** Measured on this checkout 2026-12-16 (node v22.23.5, npm 10.9.9, `npm ci
  --ignore-scripts` exit 0): the unfixed piece, with `Hud.svelte` momentarily renamed away,
  rejects the first `loadHudComponent()` with `Error ENOENT ... open '.../Hud.svelte'`; the second
  call rejects with the identical object (no retry); `renderHudRegion(snap, 'R1', now)` rejects
  with that same error through the caller; and after the source is restored the load STILL
  rejects (my probe script crashed on that line, exit 1) — the defect, end to end. No existing
  test covers the failure path (grep for compile/corrupt/hidden/recover in hud.test.mjs: no
  matches; the single `loadHudComponent()` call site is hud.test.mjs:192, which only asserts
  warnings / runes / component type), so the fix can break no existing assertion. Baselines
  measured before the edit: `hud.test.mjs` 20/20 pass; the whole `world_lab` node suite
  1126 tests / 1126 pass / 0 fail (exit 0); `python3 -m pytest -q` 6152 passed, 4 skipped, 868
  xfailed (exit 0). Only `world_lab/test/hud.test.mjs` and `bench.mjs` import `server.mjs`; no
  python test, doc or workflow reads `pieces/hud` at all, so this row's blast radius is the hud
  piece plus the node suite.

- **PLAN:** (1) gates F1-F10 on the piece `GATES.md` (this row's ledger). (2) TDD: add the
  reproducing tests to `test/hud.test.mjs` first — a rejected load is not cached (the next load
  retries and renders, no restart), a load that fails twice makes two separate attempts and still
  recovers, a successful load stays a process singleton (the fix must not over-clear), and a
  failed load still reaches its caller through `renderHudRegion` — then run them and watch them
  RED on the unfixed piece. The failure injection is a momentarily renamed `Hud.svelte` restored
  in a `finally` (node:test runs a file's top-level tests sequentially, measured), and each case
  drives a FRESH instance of `server.mjs` (a distinct import URL is a distinct module, measured)
  so its verdict cannot depend on which test loaded the piece first. (3) Fix the memo at
  `server.mjs:39-52`: clear `cachedLoad` when the attempt rejects, rethrowing to that attempt's
  own callers. (4) Rerun the piece file green, then the row CHECK and the python suite. (5)
  README one line under `loadHudComponent`, a Tests/History entry, evidence into `GATES.md`;
  commit only this row's files (never the unrelated pre-existing `opencode.json` modification).

- **DONE-10/10:** (1) the defect reproduces RED on the old line — F1. (2) the new tests pass on
  the fixed piece — F2. (3) the row CHECK green: `npm ci --ignore-scripts` then the full
  `node --test "test/*.test.mjs"` suite — F3. (4) `python3 -m pytest -q` green — F4. (5) the
  piece README carries the one-line fix note — F5. (6) no edit outside this row's FILES — F6.
  (7) committed on the row branch — F7. (8) the caching rule is gated both ways (a failed load
  retries, a successful load is still cached once per process) — F8. (9) the failure still
  reaches the caller, never a silent or stale render — F9. (10) the row's own check commands are
  run as the brief names them, not a parse of them — F10.