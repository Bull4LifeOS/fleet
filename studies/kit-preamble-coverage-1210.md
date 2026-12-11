# Kit preamble coverage beyond phone cards: which surfaces actually carry the role card

Row: `t_261210234234ad4834` (git30, SL-GOAL fill8). Slug `kit-preamble-coverage-1210`.
Date of this study: 2026-12-11. Predecessor cited, not duplicated:
`studies/preamble-reach-patterns-1210.md` (row `t_261210113012bc8fc9`, git40, dated
2026-12-10), which proved the burst-seat prepend and ranked the canonical-hash
mechanism. This study covers only the gap that predecessor left open: every
*other* surface that REACH-1 names — runner brief mirrors, hub row notes, phone
review/judge prompts, the shared `superleader` builder, sub-seats, evals — and
whether each actually carries `burst/KIT_PREAMBLE.txt` today, measured at HEAD
`2804a73c` (2026-12-10T20:27:30-05:00, `git log -1` read 2026-12-11).

## STUDY note (FIRST-GO, 5 parts)

- ASKS: Which prompt surfaces beyond the burst seat cards carry the kit preamble
  (role card + lessons), which provably do not, and which cannot be proven from
  this repo? Rank the coverage fixes; first item = do this first.
- BEST: Enumerate builders from code, not from memory: `grep` for every
  `prompt_for`/`build_prompt`/sender definition, then hash-prove the one
  injecting builder against the shipped kit file (predecessor's method,
  `tests/test_preamble_reach.py:11-14`, re-run live 2026-12-11).
- DATA: Live measures 2026-12-11: reach report `50/50 seats hash-matched`
  (generator sha256 `fe48fb08…3061f7`); kit file 5,599 raw bytes / 5,598 stripped
  bytes; `tools/` holds 1 file. File evidence per surface in the table below.
- PLAN: This one study file only (brief FILES). No code change: the fixes are
  ranked recipes for follow-up builder rows, each with its named check.
- DONE-10/10: Evidence table with row ids + timestamps; >=5 dated sources in
  the brief's date classes; gap list with file:line; ranked recipe; CHECK grep
  count printed on the READY note; full pytest suite green.

## Question

REACH-1 (`burst/KIT_PREAMBLE.txt:30`, read 2026-12-11): "Prompt builders put
this kit text in front of every seat, phone and runner prompt for you; never
paste it into a brief or an answer. | check: tools/test_kit_preamble.py".
The predecessor proved the burst phone-card path (`prompt_for`, git1..git50).
Does that proof extend to the surfaces a reader of the brief would assume it
covers — runner brief mirrors, hub row notes, phone review/judge prompts?
This study measures each surface at HEAD and ranks the fixes.

## Measured evidence table (all read live 2026-12-11 unless dated otherwise)

| # | Surface | Carries kit? | Evidence (file:line / row + timestamp) |
|---|---|---|---|
| 1 | Burst seat prompt via `prompt_for` | **YES, hash-proven** | `burst/supervisor.py:192-201` prepends `kit+'\n\n'` (`:195-197`); sole production call `burst/supervisor.py:401`, sent `:412`. Live re-run 2026-12-11: `50/50 seats hash-matched (generator sha256 fe48fb08b8aabcddad90f28d1aec9dc20030c0c1fb8619c88ef467b70b3061f7)`; `tests/test_kit_preamble_prompt.py` + `tests/test_preamble_reach.py` = `8 passed in 3.43s` (pytest, 2026-12-11). |
| 2 | Runner brief mirror (hub-fetched brief) | **NO by design** | Brief is fetched verbatim (`burst/supervisor.py:95-98` `Hub.brief`, used `:381-382`) and wrapped by row 1. REACH-1 itself forbids pasting kit into a brief (`burst/KIT_PREAMBLE.txt:30`). A brief mirror therefore never carries the kit *inside* the brief text; coverage comes only from the wrapper. |
| 3 | Hub row notes (READY/FIX/HELP/status) | **NO — not a prompt surface** | `Hub.note` (`burst/supervisor.py:89-90`) writes outbound status notes (calls `:386,425,437,445,448,449,451`, read 2026-12-11); no kit prepend at any call site. Correct per K02 (`burst/KIT_PREAMBLE.txt:22`): notes are evidence records, not prompts. Readers must not count a note as preamble coverage. |
| 4 | Named REACH-1 check `tools/test_kit_preamble.py` | **MISSING** | `tools/` contains exactly 1 file, `tools/study_freshness_check.py` (`ls tools/`, 2026-12-11). The path named at `burst/KIT_PREAMBLE.txt:30` does not exist; corroborated by predecessor row `t_261210113012bc8fc9` (2026-12-10, `studies/preamble-reach-patterns-1210.md:49`) and `studies/git44-notify-audit-round-1210.md:73` (read 2026-12-11). In-tree proofs live at `tests/test_kit_preamble_prompt.py` and `tests/test_preamble_reach.py` — and `pytest.ini` collects only `tests/` (`tests/test_preamble_reach.py:9-10`), so even a minted `tools/` test would silently never run. |
| 5 | Shared builder `superleader/agent_prompt.build_prompt` | **NO — main gap** | `superleader/agent_prompt.py:132-189` (read 2026-12-11): assembles id/title/body/brief + RESULT line (`_FINAL_LINE`, `:163-189`); scrubs text (`_clean_text:34-50`) but has **no preamble parameter or file**. Sole runner call `superleader/agent_run.py:136` passes row+brief only. Repo-wide grep 2026-12-11: `preamble\|KIT_PREAMBLE\|kit_text` in `superleader/` = **0 matches**; exactly **1** injecting builder (`prompt_for`) vs **1** non-injecting shared builder (`build_prompt`). |
| 6 | Five registry adapters (opencode/claude/codex/aider/shell) | **PASS-THROUGH only** | `superleader/agent_registry.py:25,29-35` lists the five; `build_command:100-110` / `run:113-127` pass the prompt string through unchanged (read 2026-12-11). Adapters neither add nor strip the kit — so builder coverage (row 5) decides, and a direct adapter call bypasses every builder. |
| 7 | Reader/checker sub-seats | **UNPROVEN in-repo** | Subagents are described at `burst/supervisor.py:247-254`, configured `:255`, via `oc_config:322-334` (read 2026-12-11); their task prompts are host-generated with no kit injection point in this repo (predecessor `t_261210113012bc8fc9`, 2026-12-10, `studies/preamble-reach-patterns-1210.md:110-112`). This study's own reader/checker dispatches on 2026-12-11 carried role text but no kit file prepend was observable in-repo. |
| 8 | Phone/desktop seats (REACH-1's "phone … for you") | **UNPROVEN in-repo** | No phone prompt builder exists in this tree: `phone` grep in `superleader/`, `docs/`, `.github/` = 0 (2026-12-11); only mentions are `burst/KIT_PREAMBLE.txt:30`, a comment `burst/supervisor.py:246`, and a docstring analogy `:480-482`. REACH-1's "for you" delegates to builders outside this repo, so coverage there is an assertion, not a proof. |
| 9 | Phone review / judge prompts | **NO in-repo judge prompt** | `superleader/review.py:92-158` `review(diff_text)` is a diff linter, not an LLM judge prompt; `superleader/landing_decide.py:836,859` aliases `judge=decide` (code decision, no prompt text). The only prompt-sending judge path is evals (row 10). A "phone review" surface, if any, is built outside this repo (row 8). |
| 10 | Evals prompt sender | **NO (verbatim case prompt)** | `evals/run_evals.py:750` reads the case prompt, `:925` sends it, `:1121-1141` `_make_sender` writes `str(prompt)` to stdin verbatim (read 2026-12-11). No kit prepend. Correct for eval validity (cases must measure the case, not the kit) — but it must be *listed as excluded*, not silently assumed covered. |
| 11 | Kit identity (canonical form) | **Two forms, both measured** | Live measure 2026-12-11 (`hashlib` over `burst/KIT_PREAMBLE.txt`): raw = 5,599 bytes, sha256 `50f952c2b408bfc089a91712e986cad7c58634f32cde00a9974dd7b0501666aa`; stripped (`f.read().strip()`, `burst/supervisor.py:187`) = 5,598 bytes, sha256 `fe48fb08…3061f7`. Matches predecessor `t_261210113012bc8fc9` (2026-12-10, `studies/preamble-reach-patterns-1210.md:66-68`) — the shipped kit is unchanged since 2026-12-10. |
| 12 | Silent-drop path | **Live, pinned by tests** | `kit_text` returns `''` on missing/unreadable/empty (`burst/supervisor.py:188-189`); `prompt_for` then sends the bare role card (`:195-197`). `tests/test_kit_preamble_prompt.py:28-40` pins this as intended. Predecessor named the dropping step identically (2026-12-10, `tests/test_preamble_reach.py:50-52`). Reach can therefore fail silently per-run with no log line (row 1 proof is test-time only). |

Context timestamps: this row `t_261210234234ad4834` was filed in the fill8 cycle
after the 2026-12-10 landing wave (22:43-23:34Z, 11 landed; brief of this row,
2026-12-10). `studies/` held 75 files at read time 2026-12-11; slug
`kit-preamble-coverage-1210` did not exist before this file (glob 2026-12-11).

## Gap list (ranked by blast radius)

1. **The named check does not exist** (row 4). REACH-1's own pointer,
   `tools/test_kit_preamble.py`, is dangling, and `tools/` tests are not
   collected by pytest here. Anyone following the kit text runs nothing.
2. **The shared builder has no preamble at all** (row 5). `superleader` is the
   non-burst path; every prompt it builds today lacks the role card + lessons,
   and the five adapters (row 6) faithfully pass the kit-less prompt through.
3. **Silent per-run drop** (row 12). Test-time proof exists for burst seats,
   but a missing/empty kit file at runtime sends bare prompts with no alarm.
4. **Unproven surfaces named by REACH-1** (rows 7-8). Sub-seats and
   phone/desktop builders live outside this repo's code; REACH-1 asserts them
   ("for you") with no enumeration, owner, or check in-tree.
5. **Exclusions are undocumented** (rows 2, 3, 9, 10). Brief mirrors, hub
   notes, evals sender, and the diff-linter "review" correctly carry no kit,
   but nothing in-repo lists them as *excluded*, so a future audit can mistake
   absence for a bug — or presence for coverage.

## Sources

Age classes per the brief, study date 2026-12-11:
- 60d tool sources: dated/accessed after 2026-10-12.
- 2y method sources: dated after 2024-12-11.
- proven sources: proven spec/math flagged any-age. Freshness
mechanics: `tools/study_freshness_check.py:4-6,30,73-77` (60d tool limit,
2y method limit; read 2026-12-11). No `tools/data/benchmarks` directory exists
in this tree (glob 2026-12-11: no `*benchmark*` files), so tool-class sources
are the live kit/test files themselves, read 2026-12-11.

| # | Name | Date | URL / identifier | Age class | What was taken from it |
|---|---|---|---|---|---|
| S1 | `burst/KIT_PREAMBLE.txt` (shipped kit, 40 lines) | read live 2026-12-11; unchanged since predecessor measure 2026-12-10 (row `t_261210113012bc8fc9`) | `burst/KIT_PREAMBLE.txt:30` (REACH-1), `:22` (K02) | 60d (live-read) | REACH-1's exact promise and its dangling check path; K02's note discipline that keeps hub notes out of prompt coverage. |
| S2 | `tests/test_preamble_reach.py` + `tests/test_kit_preamble_prompt.py` | read + run live 2026-12-11 (`8 passed`) | `tests/test_preamble_reach.py:1,18-21,132-137` | 60d (live-read) | The only in-tree reach proofs: 50/50 hash-match over git1..git50, the named dropping step, and the `pytest.ini` collects-`tests/`-only constraint. |
| S3 | OpenTelemetry GenAI semantic conventions v0.1.0 | 2026-11-21 | https://github.com/open-telemetry/semantic-conventions-genai/releases/tag/v0.1.0 | 60d | Record prompt *version/hash reference*, default content capture off (`NO_CONTENT`): the shape for the per-run proof log in fix 3 (hash+length+builder-id, never raw text). Via predecessor S1 (`studies/preamble-reach-patterns-1210.md:94`, 2026-12-10). |
| S4 | Anthropic — Prompt caching / Cache diagnostics | version date 2026-10-21; accessed 2026-12-10 | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | 60d | Prefix-cache identity is byte-exact over the rendered prefix; diagnostics is opt-in and best-effort — provider signals corroborate one hop, they cannot enumerate builders (fixes must be builder-side). Via predecessor (`studies/preamble-reach-patterns-1210.md:95-96`, 2026-12-10). |
| S5 | Model Context Protocol — Prompts specification | 2025-11-25 (method) | https://modelcontextprotocol.io/specification/2025-11-25/server/prompts | 2y-method | Prompts as a *named, enumerable list* (`prompts/list`, `prompts/get`, change notifications): the enumeration pattern for the builder registry in fix 1. Via predecessor (`studies/preamble-reach-patterns-1210.md:98`, 2026-12-10). |
| S6 | Python `hashlib` documentation | 2026-12-10 (page last updated) | https://docs.python.org/3/library/hashlib.html | 60d | Stdlib-only fleet hashing (`sha256(...).hexdigest()` over UTF-8) — the available proof primitive, no new dependency. Via predecessor (`studies/preamble-reach-patterns-1210.md:99`, 2026-12-10). |
| S7 | RFC 8785 — JSON Canonicalization Scheme (JCS) | 2020-06 (month precision as published) | https://www.rfc-editor.org/info/rfc8785 | proven (any-age) | Hash a defined invariant byte form (post-strip/post-scrub UTF-8), keep the original untouched: why row 11 has two hashes and only the stripped one is the send identity. Via predecessor (`studies/preamble-reach-patterns-1210.md:100`, 2026-12-10). |

## Ranked recipe (first item = do this first)

1. **DO THIS FIRST — make REACH-1's check exist where pytest collects it.**
   Either mint the enumerated capture test at `tests/test_kit_preamble_reach.py`
   (extending `tests/test_preamble_reach.py`) listing every builder from the
   table above — `prompt_for`, `build_prompt`, the five adapters via fake
   executables capturing argv, sub-seat configs, evals sender — and repoint
   `burst/KIT_PREAMBLE.txt:30` at the real path; or create
   `tools/test_kit_preamble.py` *and* fix collection. The test must go red on
   today's `superleader` path (row 5) and list phone/sub-seat surfaces as
   `UNPROVEN` with an owner (S5 enumeration pattern), excluded surfaces
   (brief mirrors, hub notes, evals, diff-linter) named as excluded. This
   closes gap 1 and makes gaps 2-5 visible by construction. Owner: SL-A
   (owns `tools/test_kit_preamble.py` per fill8 scope note) or the next
   preamble row; check: `python3 -m pytest tests/test_preamble_reach.py tests/test_kit_preamble_prompt.py -q`
   currently `8 passed` (2026-12-11) — the new enumeration test is the red step.
2. **Give `build_prompt` a preamble parameter + canonical helper.** One helper
   next to `burst/supervisor.kit_text` (or shared): segment = kit after strip
   then the builder's own scrub (`superleader/agent_prompt.py:34-50`), identity
   = sha256 + byte length (S6/S7); `build_prompt(row, brief, preamble=None)`
   prepends under the same guard, `agent_run.py:136` passes it. Capture-through-
   adapter test proves the sent bytes, not just the builder return (predecessor
   finding 6, 2026-12-10). Closes gap 2.
3. **Per-run proof log at send time.** One line per dispatch:
   `preamble builder=<id> sha256=<hex> bytes=<n>` (missing kit logs
   `sha256=missing bytes=0` so the silent drop in row 12 becomes loud; S3's
   no-content logging shape). Precedent: the `skills_loaded` log in
   `burst/supervisor.py` (predecessor, 2026-12-10). Closes gap 3.
4. **Registry-list the unproven surfaces with owners.** Sub-seat prompts
   (row 7) and phone/desktop builders (row 8) enter the enumeration test as
   `UNPROVEN:<owner>` cases; each owner either adds an in-repo builder hook or
   produces the external hash proof. Until then REACH-1's "every seat, phone
   and runner prompt" reads as *burst-proven, rest asserted* — say so in the
   kit line itself when it next changes.
5. **Document the exclusions in one place.** A short "carries no kit, by
   design" list (brief mirrors row 2, hub notes row 3, evals sender row 10,
   `review.py` linter row 9) in the enumeration test's docstring, so future
   audits stop re-litigating correct absences and stop counting notes as
   prompt coverage. Closes gap 5; cheapest item, do with fix 1.

Skipped, deliberately: hashing raw file bytes as the send identity (row 11
shows it can never match a stripped send), provider cache/diagnostics as the
reach proof (single-hop, best-effort — predecessor ranking, 2026-12-10), and
pasting the kit into briefs or notes (REACH-1/K02 forbid it).

## Risks / limits of this study

- Phone/desktop and sub-seat prompt assembly happen outside this repo
  (rows 7-8): "UNPROVEN" means *not decidable from HEAD `2804a73c`*, not
  "broken". A fix row claiming those surfaces must bring builder-side
  evidence (captured prompt hash from the actual sender).
- Counts are HEAD-pinned (2026-12-11): 1 injecting builder, 1 non-injecting,
  5 adapters, `tools/` = 1 file, `studies/` = 75 files. Re-grep before acting.
- The kit text itself is out of scope (SL-A owns it); fix 1's repoint edits
  one check path, nothing else.
