# piece: moves — the move registry (command layer, no execution)

Every move is a real command with a preview and a refusal for the four hard lines
(money, key values, the live bot, a new public post or account) — `world_lab/README.md:7-8`.
This piece registers those moves and renders their exact command lines; it executes nothing.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout
(2026-12-16): `tools/` contains only `study_freshness_check.py`, so the named door test is absent —
the same absence the fires piece records (`world_lab/pieces/fires/README.md:7-11`). Per that precedent
the note ships inside the deliverable (this file) and the operative checks are the row CHECK, the full
`node --test` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the command-layer model (plan section 4, cited at `world_lab/src/feed/contract.js:2`)
  with NO execution: a registry of moves `{id, region, tool, args schema, preview(args) -> text, undo?}`
  seeded with `b4l_run submit/log/cancel`, `cc say/publish`, `route_row`, `ready_post`, `land`,
  `site_jobs --set enabled`, agent `restart/pause/wake`, gpu loop pace, burst on/off, phone
  `pause/resume` (17 moves). A move is refused before its preview on the four hard lines (money or a
  payment, a key value, the live bot or its orders, a new public post or account). Export `moves`,
  `preview(id, args)`, `refusal(id, args)`. Tests for every rule in
  `world_lab/test/moves.test.mjs`, a bench printing one JSON line with the move count and the refusal
  count, and this README. No edit outside the row's FILES; no contract change (CONTRACT ASK below).
- **BEST:** Reuse the contract's frozen `REGION_IDS` (`src/feed/contract.js:13-25`) so a region typo
  is impossible, and mirror sibling conventions (role-named module, one-line bench guard, README
  shape — `pieces/fires/README.md:53-92`, `pieces/replay/bench.mjs:1-8`). Hard-line categories reuse
  the house topic list `superleader/dm_rules.py:125-126` ("payment", "money", "key value", "account",
  "public post", "live bot"), the key-pattern shapes in `superleader/dm_rules.py:16-20` and
  `superleader/notice_redact.py:20-58`, and the privacy deny shapes in
  `world_lab/test/privacy.test.mjs:10-18` (token prefixes, money figure, key names). Pipeline is
  validate-then-render: lookup, hard-line scan (intrinsic flag + key/value scan), args schema, render.
  Preview quoting is a small POSIX single-quote helper (Node stdlib has no quote function); Node v22
  docs (retrieved 2026-12-16; library-usage window = the version we run, `engines >=22` at
  `world_lab/package.json:11-13`) confirm `execFile` spawns without a shell by default, so a future
  executor must use argv arrays — this piece executes nothing either way.
- **DATA:** Real snapshot measured 2026-12-16 at `world_lab/data/snapshot/world.json`
  (`at` 2026-12-15T19:34:26Z): 77 units, 239 jobs, 76 meters, 5 machines, 100 quests. Regions are the
  ten frozen ids R1..R10 (`contract.js:13-24`); snapshot ids used as bench/test args: first quest
  `t_26121503561653aaad`, first R4 unit `altair`, first R5 unit `phone_honor`, first machine `laptop`,
  first job `burn_meter` (R3). Lever syntax measured by repo-wide search 2026-12-16: `b4l_run`,
  `site_jobs`, `route_row`, `cc say/publish`, phone pause/resume and gpu-loop pace have NO CLI in this
  repo (only snapshot prose, e.g. `world.json:611`); real forms found are `superleader wake`
  (`superleader/cli.py:338`), the `burst/BURST_ON` file switch (`burst/supervisor.py:600-622`), board
  notes `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`) and the `superleader/routing.py:75`
  library `route()`. Preview strings therefore render the brief's lever forms exactly as registered
  here, and the real-binary spellings are a CONTRACT ASK. Environment: node v22.23.5.
- **PLAN:** TDD, tests first, each watched red. (1) Registry shape: frozen `moves` array of 17 entries
  `{id, region, tool, args, schema, preview, undo, hardLine}`; regions validated against `REGION_IDS`
  at load. (2) `refusal(id, args)` -> `null` or `{code, line, reason}` (reason never echoes the
  offending value); hard-line scan runs before schema validation so a plant carrying a key value under
  an extra arg still refuses with the key line, not a schema error. (3) `preview(id, args)` -> the exact
  command line, or `null` when refused (renderer never runs). (4) No-execution proof: child_process
  default export stubbed with a counter in the test (Node 22 ESM namespace properties are
  non-configurable — measured `Cannot redefine property` on `mock.method(cp,'execFile')` — so the
  mutable default export is the stub surface), zero calls, plus a source scan showing the specifier
  never occurs in the piece. (5) Bench: previews of all moves from snapshot ids plus one plant pass,
  guard throws on any mismatch, one JSON line with move/refusal counts and timing.
- **DONE-10/10:** (1) each seeded move previews its exact command line, except `cc.publish`, which
  (2) refuses by design — tests + G1. (2) every hard-line
  plant refused with reason (payment, key value in args, order/bot restart, public post/account) —
  tests + G2. (3) no execution, stub counter zero — test + G3. (4) bench one JSON line
  `{"piece":"moves",...}` with move count and refusal count — G4. (5) full node suite + pytest green,
  no edit outside FILES — G5/G7. Remaining: G6 this note, G8 README numbers + CONTRACT ASK.

## API

`world_lab/pieces/moves/moves.mjs` (pure, no I/O, frozen registry):

```js
import { moves, preview, refusal } from './moves.mjs';

moves            // frozen array of 17 entries, see below
preview(id, args) // -> the exact command line string, or null when refused
refusal(id, args) // -> null when the move may preview, else {code, line, reason}
```

Each entry is `{id, region, tool, args, schema, preview, undo, hardLine}`: `region` is a contract
region id (validated against `REGION_IDS` at load), `args`/`schema` is the same frozen arg schema
(field -> `{type, required, pattern?|values?}` with type `string`, `text`, `enum` or `boolean`),
`preview(args)` is the same gated preview for that move (an entry refuses plants identically, and
the one intrinsically refused move returns null through both doors), `undo` is the id of the inverse
move or null, and `hardLine` is null or a hard-line name.

The gates run in one fixed order inside `preview` and `refusal`: unknown move, hard-line scan
(intrinsic flag, then the read-only bot region, then arg names, then values at any depth), args
schema (missing, extra via `Object.hasOwn`, type/enum/pattern/control), render. Rendering happens
only after every gate passes, with schema-normalized args, so a refused move never produces a
preview. Refusal codes are `unknown_move`, `invalid_args`, `missing_arg`, `extra_arg`,
`invalid_arg`, and `hard_line` with `line` one of `money`, `key_value`, `live_bot`, `public_post`.
The reason is fixed text per line (e.g. `hard line: a key value`) and never quotes the offending
value, so it is safe to show or log.

Hard-line scanning fails closed and matches word families — plurals, gerunds and fused forms refuse
with their singular. Money families (pay/payment/payout, price, charge, purchase, invoice, amount,
wallet, money, billing, dollar/USD figures, a `$<digit>` figure) refuse; key-value shapes refuse
(token prefixes in dash or underscore form, key names, long hex/base64 runs, key-like arg names such
as `api_key` or `token`, and a bare key word or `key=value` pair inside a value — while a compound
id such as the snapshot job `token_split` is not a key value and still previews); `bot`-family and
`order`-family tokens refuse (a seat named `altair` and a unit named `robot-1` preview, the bot unit
and any order arg refuse); `publish` family, a public-post phrase, or account-creation words refuse.
Rephrase rather than argue with the scan: a say-text that must mention one of these words cannot
preview. Two deliberate pins: `ready_post` sha is 7–12 hex (the house form cuts sha to 12,
`superleader/ready_note.py:48-65`), and `site_jobs.set_enabled.enabled` accepts booleans and
`true/false/on/off`, rendering canonical `true`/`false`. Free text is POSIX single-quoted in the
preview (bare when safe, `'\''` escapes otherwise; control characters refuse, so a preview is
always one line). `preview` returns null instead of throwing on refusal — a deliberate deviation
from the HUD/apply throw style, because the brief makes refusal a return value the Suite renders.

| id | region | preview form | undo |
|---|---|---|---|
| `b4l_run.submit` | R6 | `b4l_run submit <row>` | `b4l_run.cancel` |
| `b4l_run.log` | R6 | `b4l_run log <run>` | — |
| `b4l_run.cancel` | R6 | `b4l_run cancel <run>` | — |
| `cc.say` | R1 | `cc say <to> <text>` | — |
| `cc.publish` | R1 | (registered, always refused: public post) | — |
| `route_row` | R8 | `route_row <row> <seat>` | — |
| `ready_post` | R8 | `ready_post <row> <branch> <sha>` | — |
| `land` | R8 | `land <row> <branch>` | — |
| `site_jobs.set_enabled` | R3 | `site_jobs --set enabled <job> <true\|false>` | itself, flipped |
| `agent.restart` | R4 | `agent restart <agent>` | — |
| `agent.pause` | R4 | `agent pause <agent>` | — |
| `agent.wake` | R4 | `agent wake <agent>` | — |
| `gpu_loop.pace` | R7 | `gpu_loop pace <machine> <eco\|slow\|normal\|fast>` | — |
| `burst.on` | R6 | `burst on` | `burst.off` |
| `burst.off` | R6 | `burst off` | `burst.on` |
| `phone.pause` | R5 | `phone pause <phone>` | `phone.resume` |
| `phone.resume` | R5 | `phone resume <phone>` | `phone.pause` |

Execution: none. The module imports only the contract's region list; the test stubs the
`child_process` default export with a counter (Node 22 ESM namespace properties are
non-configurable — measured `Cannot redefine property` when patching `node:child_process` as a
namespace, so the mutable default export is the stub surface), exercises every move, and asserts
zero calls; a source scan of the two `.mjs` sources proves the specifier and the launcher names
never occur in the code (this README names them only to document the proof).

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/moves/bench.mjs`)

```
{"piece":"moves","moves":17,"refusals":6,"previews":3200,"reps":200,"ms":112.32,"ms_per_preview":0.0351}
```

One pass previews each of the 16 renderable moves (`cc.publish` is refused by design) with args
taken from the real snapshot (first quest row, an R4 seat, an R5 phone, the first machine, an R3
site job), 200 reps = 3200 previews at ~0.04 ms each, plus a 6-plant pass (payment, key value,
bot restart, order, publish, new account) refused 6/6. The bench guard throws rather than print
if a clean preview is refused, a plant slips through, or the counts drift.

## Tests

`world_lab/test/moves.test.mjs` (node:test, real snapshot at module top): registry shape and frozen
entries, exact preview for every seeded move, the publish refusal, all four hard-line plant classes
with reasons (and no echoed values), hard-line-before-schema precedence including nested plants,
unknown/bad args (incl. `__proto__`/`constructor` extra args), no-arg and boolean-ish forms, shell
quoting, undo pairing, preview/refusal agreement with non-mutating frozen args, the stubbed
zero-call execution proof, and the source scan.

## CONTRACT ASK

1. Add the move shapes to `src/feed/contract.js`: a `Move` typedef (`id, region, tool, args, undo,
   hardLine`) and the refusal return (`{code, line, reason}` / null) this piece pins in its README.
   The Suite port should share the contract's shape, not this piece's spelling. Engine decides.
2. Confirm the real command spellings. Measured 2026-12-16: no `b4l_run`, `site_jobs`, `route_row`,
   `cc say/publish`, agent restart/pause, gpu-loop pace-setting or phone pause/resume CLI exists in
   this repo (snapshot prose only, e.g. `world.json:611`); real forms found are `superleader wake`
   (`superleader/cli.py:338`), the `burst/BURST_ON` file (`burst/supervisor.py:600-622`), board
   notes `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`) and the `route()` library
   (`superleader/routing.py:75`). Previews here render the brief's lever forms exactly as
   registered; engine should confirm or correct each binary/flag spelling so previews match the
   live tooling an executor will call.
3. The world README promises every move an audit line (`world_lab/README.md:7-8`). This piece's
   preview — the exact command line, or the refusal reason — is the audit-suitable text; a
   contract-level `audit(id, args)` line belongs with the future executor, which must also run
   argv arrays (no shell), per the Node v22 docs cited in BEST.
4. Region R2 (the bot, read only) refuses every preview in this piece. No seeded lever targets R2;
   if engine wants a read-only bot status move later, the contract should say which R2 moves may
   preview. Engine decides.

## STUDY note (fix row t_26121607323567694d, before first code edit, 2026-12-16)

- **ASKS**: Fix only the named defect — fused key labels in `cc.say` text preview: `apikey abc123`
  and `keyvalue abc123` render although `keyLine` expressly treats those fused labels as key names
  for `key_value`. Reproduce RED with a node test in `world_lab/test/moves.test.mjs`, fix it, keep
  every other test green, and say in one line in this README what was fixed. Nothing outside
  `world_lab/pieces/moves/` and `world_lab/test/moves.test.mjs` changes.
- **BEST**: Mirror `keyLine`'s fused-label checks (`moves.mjs:72`: `/api[_.\-]?key/` and
  `tokens.includes('keyvalue')`) inside `valueLine`, the only gate on free-text values
  (`moves.mjs:216`), rather than importing journal-export's compound splitter (it would break the
  pinned `token_split` near-miss, `moves.mjs:83-85`). Do not transplant `tokens.some(keyToken)`
  onto values: the existing whitespace-word stem check already covers that intent without the
  `token_split` false positive.
- **DATA**: `tokensOf` splits on camelCase and non-alphanumerics only (`moves.mjs:47-52`), so
  `apikey` stays one token and `keyvalue` stays one token — no adjacent `api`/`key` or `key`/`value`
  pair for `hasPair` (`moves.mjs:89`). `valueLine` also requires `[:=]` after the api-key label
  (`moves.mjs:88`), so a space-separated value slips through, and `abc123` matches no
  `KEY_VALUE_PATTERNS` entry (`moves.mjs:34-39`). Existing coverage pins fused labels only as arg
  names (`moves.test.mjs:213`); the value-side key cases (`moves.test.mjs:202-208`) have no fused
  form, and the `token_split` near-miss (`moves.test.mjs:219-224`) must keep previewing.
- **PLAN**: Add a test after the dedicated key-value test (`moves.test.mjs:135`): both texts give
  `preview === null` and `refusal` `{code: 'hard_line', line: 'key_value'}` with no echoed value.
  Watch it RED on the current piece. Minimal fix in `valueLine`: drop the `\s*[:=]` qualifier from
  the api-key regex and add `tokens.includes('keyvalue')`, reusing the computed `tokens`.
  Then GREEN on `moves.test.mjs`, the full node suite and `python3 -m pytest -q`.
- **DONE-10/10**: the new test is RED on the old line and GREEN on the fix; every other test in
  `node --test "test/*.test.mjs"` and `python3 -m pytest -q` stays green; `token_split` still
  previews; this README's History carries the one-line fix; no file outside the brief's FILES is
  edited.

## History

- Fixed fused key labels in `cc.say` text preview: `apikey abc123` and `keyvalue abc123` now refuse
  as `key_value` instead of rendering, mirroring `keyLine`'s arg-name fused-label checks.
