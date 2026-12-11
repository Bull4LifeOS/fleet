# Preamble reach patterns: proving a preamble reaches every worker prompt verbatim

- Row: `t_261210113012bc8fc9` (SL-GOAL study, git40) — slug `preamble-reach-patterns-1210`
- Date of this study: 2026-12-10
- Output rule honoured: this file only; no code changed. The recipe names code for a follow-up row.

## Question

How can a small stdlib-only fleet *prove* — not assume — that one preamble text
(`burst/KIT_PREAMBLE.txt`, the REACH-1 rule at `burst/KIT_PREAMBLE.txt:30`) is present
**verbatim** in **every** worker prompt, across every prompt builder, adapter, seat and
sub-seat, and catches the silent failures (missing file, stripped/empty text, a builder
that never prepends it, an adapter that mutates it) at send time instead of after the work?

Short answer: enumerate every builder/seat first (the enumeration is the hard part), then
hash the *canonical* preamble segment (post-strip, post-scrub, UTF-8) with SHA-256 at the
point of sending, capture the actual sent prompt in tests per builder, and log
`builder + sha256 + byte-length` per run. Provider prompt-cache signals and remote prompt
registries corroborate or version a prompt, but neither one proves reach on its own.

## STUDY note (5 parts, written before the first edit to this file)

- **ASKS** — One question: which pattern proves preamble reach verbatim on every worker
  prompt (hash checks) for this fleet, scored against dated external sources?
  Files in scope for the *recipe*: `burst/supervisor.py`, `superleader/agent_prompt.py`,
  `superleader/agent_registry.py`, the five adapters, `tests/test_kit_preamble_prompt.py`.
- **BEST** — Reuse the house pattern that already ships: `burst/supervisor.py:183-201`
  (`kit_text`/`prompt_for` prepend) plus the per-run proof-log precedent
  `skills_loaded` (`burst/supervisor.py:361-374`, logged at `:435`), and the
  capture-the-real-prompt test style implied by the existing adapter tests.
  A new probing tool is *not* needed first (KIT rule K12).
- **DATA** — Measured locally 2026-12-10 (see "Prior work read"): the kit is 40 lines;
  raw file = 5,599 bytes, stripped text = 5,598 bytes (one trailing newline is stripped
  by `kit_text`), so raw-file hash and sent-segment hash differ. Only one in-repo
  builder injects the kit today; the shared `superleader` builder does not.
- **PLAN** — Read fleet prior work first (below), research only the gap externally
  (hashing/canonicalisation, prompt enumeration/versioning, provider prefix proof,
  actual-sent-prompt capture), score ≥3 options on stated criteria, name a winner and
  its first executable step (file + check).
- **DONE-10/10** — This file exists with question, prior-work list, dated sources table
  (≥5 full dates in threshold), findings, ranked scored recipe with winner, and a row
  note naming prior work reused, gap researched, and the first step; the brief's
  `CHECK` grep prints ≥5; `python3 -m pytest -q` stays green; only this file changes.

## Prior work read (what the fleet already holds — read before searching outside)

| Prior work | What it already does | What it does not do |
|---|---|---|
| `burst/KIT_PREAMBLE.txt:30` (REACH-1) | States the rule: kit text in front of every seat, phone and runner prompt; check named as `tools/test_kit_preamble.py` | The named check path does not exist at HEAD (no `tools/` dir; the real test is `tests/test_kit_preamble_prompt.py`). "Every seat/phone/runner" is never enumerated. No hash/length identity for the text. |
| `burst/KIT_PREAMBLE.txt:12` (FIRST-GO) | Requires the 5-part STUDY note before a build row's first code edit; check named as `tools/test_study_door.py` | That check file also does not exist at HEAD (same dangling `tools/` pointer). |
| `burst/supervisor.py:183-201` `kit_text`/`prompt_for` | The **only** in-repo injector: reads the kit, `.strip()`s it (`:187`), prepends `kit + '\n\n'` to `burst/AGENT.md` rules (`:196-197`), then name/DELEGATE/row/brief | Missing/unreadable/empty kit silently returns `''` (`:188-189`) and the prompt goes out unchanged — a reach failure with no log. "Verbatim" is vs the *stripped* text, not raw file bytes. No length cap, no hash, no per-run proof log. |
| `burst/supervisor.py:401,412` `run_row` | Sole call site; prompt built once (`:401`) and passed as an argv element to the runner, reused across door attempts | Logs rc/time/skills (`:434-435`) but never prompt/kit identity. |
| `burst/supervisor.py:361-374,435` `skills_loaded` | Precedent proof-log: parses run output and logs which skills really loaded, per run | Proves skills loaded, not that the preamble was sent. |
| `burst/supervisor.py:255,322-334` `SUB_CONFIG`/`oc_config` | Injects reader/checker subagent configs into per-door `opencode.json` | Sub-seat task prompts are host-generated; no preamble prepend and no reach check for them. |
| `tests/test_kit_preamble_prompt.py:17-48` | Pins: kit comes first (`startswith`, `:23`), shipped file used by default (`:43-48`), and — as *desired* behaviour — empty/missing kit leaves the prompt unchanged (`:28-40`) | Single-builder, single-name coverage; `startswith` only, no hash; asserts stripped form only; no adapters, no `superleader` path, no sub-seats. |
| `superleader/agent_prompt.py:34-50,53-75,132-189` | Shared builder `build_prompt`: scrubs fields (`_clean_text`: NUL removed, lone surrogates → U+FFFD), strips fields (`_text`), joins id/title/body/brief/RESULT line | **No preamble parameter or file at all** — the main REACH-1 gap. If the kit were passed as `brief`, scrub+strip would apply, so the canonical form must be defined after scrubbing. |
| `superleader/agent_run.py:101-136` `run_row` | Claims a row, builds via `agent_prompt.build_prompt` (`:136`), runs via the registry, posts READY/blocked/failed | No kit, no hash, no proof log. The note proves status, not prompt content. |
| `superleader/agent_registry.py:25,29-35` | Enumerates the five adapters (`opencode`, `claude`, `codex`, `aider`, `shell`) in one registry | No prompt inspection; direct adapter calls bypass any future prepend in `build_prompt` unless the proof captures at/after the adapter. |
| `tests/test_*adapter*.py` (10 files) | Adapter argv/prompt pass-through pinned with fake executables (capture-the-sent-argv style exists) | No kit assertions. |
| `study/worker.py:25,269` | Only `hashlib` use in repo code: a SHA-1 shard tag from row id/label | Not content hashing; study shards run an encrypted-kit script with no worker prompt, so they are out of preamble scope. |
| `skills/superleader/references/setup-standard.md:19` (S4) | Aspirational rule: each prompt carries one live state line; "add a prompt hook" when absent | No implementation. A prompt hook is exactly where a hash proof line belongs. |
| `burst/AGENT.md:1-15` | The role-card the kit is prepended to (`{name}` substituted per seat) | Not hashed or enumerated itself. |

Local measurement (2026-12-10, `burst/KIT_PREAMBLE.txt` at HEAD, stdlib `hashlib`):

- Raw file: 5,599 bytes, SHA-256 `50f952c2b408bfc089a91712e986cad7c58634f32cde00a9974dd7b0501666aa`
- Stripped text (what `kit_text` returns and what is actually sent): 40 lines,
  5,598 UTF-8 bytes, SHA-256 `fe48fb08b8aabcddad90f28d1aec9dc20030c0c1fb8619c88ef467b70b3061f7`

These two hashes differ by the stripped trailing newline — proof, in one number pair,
that "hash the file" and "hash what was sent" are different checks and both must be named.

Git history note: `555a98c` ("KIT-REACH-BURST: burst agents get the kit preamble in front
of every prompt") landed the burst-lane injection; no later commit extends reach or
hashing to the `superleader` path (grep for `kit_text` shows only `burst/supervisor.py`).

## Gap researched externally

Fleet prior work covers *prepend in one builder + startswith in one test*. The gap is:
(1) how to enumerate every prompt source so none is silently skipped, (2) how to define
a canonical byte form worth hashing when builders strip/scrub differently, (3) how to
record prompt identity per run without logging raw prompt content, (4) whether provider
prompt-cache/prefix machinery can serve as reach proof, and (5) how registries/version
labels differ from verbatim proof. Only that gap was researched outside.

## Sources

Age classes per the brief: **60d** = tool/model/API source dated/accessed after
2026-10-11 (study date 2026-12-10); **2y-method** = method/protocol dated after
2024-12-10; **proven** = proven spec/math flagged as any-age.

| # | Name | Date | URL / identifier | Age class | What was taken from it |
|---|---|---|---|---|---|
| S1 | OpenTelemetry GenAI semantic conventions v0.1.0 (first standalone release) | 2026-11-21 | https://github.com/open-telemetry/semantic-conventions-genai/releases/tag/v0.1.0 | 60d (published 2026-11-21) | `gen_ai.prompt.version` + `gen_ai.prompt.variables` attributes; `gen_ai.system_instructions_ref` (external-storage reference instead of raw content); content capture is opt-in and defaults to `NO_CONTENT`; tool definitions may carry sensitive data. |
| S2 | Anthropic — Prompt caching | version date 2026-10-21 in examples; accessed 2026-12-10 | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | 60d (API version 2026-10-21) | Cache write = cumulative hash of the prefix ending at the breakpoint; cache hits require 100% identical prefix segments; per-model minimum cacheable lengths (512–4,096 tokens); `cache_read_input_tokens`=0 with `cache_creation_input_tokens`=0 means "not cached", not "changed". |
| S3 | Anthropic — Cache diagnostics | version date 2026-10-21 in examples; accessed 2026-12-10 | https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics | 60d (API version 2026-10-21) | Opt-in per-request fingerprint of hashes+token estimates only (never raw content); reports the *first* divergence (`system_changed`, …); explicitly **best-effort: never blocks or fails the request**, short retention, `unavailable`/`previous_message_not_found` are inconclusive. |
| S4 | OpenAI — Prompt caching | accessed 2026-12-10 (living doc; no publication date on page) | https://developers.openai.com/api/docs/guides/prompt-caching | 60d (access-dated living doc) | Cache reuse requires the *entire rendered prefix* to match; routing uses a hash of initial tokens; minimum cacheable prefix 1,024 tokens (GPT-5.6 and later); `cached_tokens` measures reuse, and a separate diagnostics tool exists for misses. |
| S5 | Model Context Protocol — Prompts (specification 2025-11-25) | 2025-11-25 | https://modelcontextprotocol.io/specification/2025-11-25/server/prompts | 2y-method | Prompts are a *named, enumerable* list: `prompts/list` returns every prompt (`name` unique), `prompts/get` returns its messages, `notifications/prompts/list_changed` announces changes. Enumeration + change notification as a pattern. |
| S6 | Python `hashlib` documentation (3.15.3; page last updated 2026-12-10) | 2026-12-10 | https://docs.python.org/3/library/hashlib.html | 60d (updated 2026-12-10) | Stdlib `hashlib.sha256(...).hexdigest()` over UTF-8 bytes; SHA-2 is the FIPS 180-4 family; `file_digest` helper. This is the fleet's available hashing tool (stdlib-only rule). |
| S7 | RFC 8785 — JSON Canonicalization Scheme (JCS) | 2020-06 (month precision as published) | https://www.rfc-editor.org/info/rfc8785 | proven (canonicalization spec, flagged any-age) | Hashing/signing needs an invariant byte form; canonicalize deterministically (sorted keys, fixed serialization, UTF-8 out) while the wire/original form stays untouched. The principle behind "define the canonical segment, then hash it". |
| S8 | Langfuse — Prompt Management get-started | accessed 2026-12-10 (living doc; no publication date on page) | https://langfuse.com/docs/prompts/get-started | 60d (access-dated living doc) | Runtime fetch by `production` label or explicit version; SDKs cache client-side after first fetch ("not seeing the latest version?" is a documented FAQ) and keep serving the cached prompt when the service is down — i.e. label freshness ≠ verbatim-at-send proof. |
| S9 | Promptfoo — Configuration reference | 2026-12-10 (page footer: last updated Dec 10, 2026) | https://www.promptfoo.dev/docs/configuration/reference | 60d (updated 2026-12-10) | Assertion context exposes `prompt` = the *raw prompt sent*; `ProviderResponse.prompt` = the actual prompt sent when it differs from the rendered prompt. Capture-what-was-actually-sent as a test pattern. |

## Findings

1. **Enumeration is the hard part; hashing is trivial.** REACH-1 fails today not inside
   `burst/supervisor.prompt_for` (which works and is tested) but around it:
   `superleader/agent_prompt.build_prompt` has no preamble at all
   (`superleader/agent_prompt.py:132-189`), direct adapter calls bypass builders
   (`superleader/agent_registry.py:25,29-35` lists five), reader/checker sub-seat prompts
   are host-generated (`burst/supervisor.py:255,322-334`), and phone/desktop seats named
   in REACH-1 have no in-repo builder to enumerate. S5's pattern is the fix shape: every
   prompt source is a *named entry in a list*, `get` returns its content, and a change
   notification fires when the list changes. A reach proof that does not start from an
   explicit builder/seat list proves only the builders someone remembered.

2. **"Verbatim" needs a canonical form, and the fleet already has three different ones.**
   Burst sends `f.read().strip()` (`burst/supervisor.py:187`); the shared builder scrubs
   (NUL out, lone surrogates → U+FFFD) then strips fields
   (`superleader/agent_prompt.py:34-75`); adapters re-scrub argv text downstream. S7's
   principle applies directly: hash a defined invariant byte form (UTF-8 of the
   post-strip, post-scrub segment), keep the original file untouched, and record *which*
   form was hashed. Locally the distinction is measurable today: raw-file SHA-256 ≠
   stripped-segment SHA-256 (see Prior work). A test that hashes raw file bytes and
   compares to a sent prompt will be red forever for a one-newline reason; a test that
   only checks `startswith` (current `tests/test_kit_preamble_prompt.py:23,48`) cannot
   distinguish "kit present" from "kit present but mutated after its first characters".

3. **The silent fallback is the live bug class.** `kit_text` returns `''` on
   missing/unreadable/empty and `prompt_for` then sends the bare role-card
   (`burst/supervisor.py:188-197`); the current tests *pin* that behaviour as desired
   (`tests/test_kit_preamble_prompt.py:28-40`). S3 shows the provider-side analogue and
   its limit: diagnostics fingerprints are hash-only and report the first divergence,
   but are opt-in, short-lived and explicitly never block a request. Fleet lesson: keep
   the supervisor's backward-compatible fallback if callers need it, but make reach
   failure *loud in the proof layer* — a per-run log line with the hash (precedent:
   `skills_loaded` log, `burst/supervisor.py:361-374,435`) and a test that fails when
   the expected hash is absent. S1 reinforces the logging shape: record a version/hash
   reference (`gen_ai.prompt.version`, `gen_ai.system_instructions_ref`), default to
   **no raw content** in telemetry (`NO_CONTENT`), because prompts/tool definitions may
   be sensitive. Hash+length+builder-id is the maximum that should be logged.

4. **Provider prefix/cache machinery corroborates; it cannot prove reach.** S2: a cache
   write is a cumulative prefix hash and hits need 100% identical segments — but only
   above per-model minimum lengths (512–4,096 tokens) and only for the provider/model
   actually called. S4: same structure (entire rendered prefix must match; routing by
   initial-token hash; 1,024-token minimum on current models; `cached_tokens` is a
   reuse meter). S3: diagnostics is best-effort, inconclusive states exist
   (`unavailable`, pending, not-found), and it compares *consecutive requests to the
   same provider* — a seat that never reaches that provider leaves no fingerprint.
   Absence of a cache hit therefore cannot distinguish "preamble missing" from
   "expired / too short / routed elsewhere / pending comparison". Provider signals are
   a useful second witness for one hop; they are not an enumeration over builders.

5. **Registries and version labels name a prompt; they do not prove it was sent.**
   S8 (Langfuse-style): fetch by `production` label or version, compile locally — then
   the SDK client-caches the result and keeps serving it when the service is down, with
   stale-version confusion documented as a FAQ. S1's `gen_ai.prompt.version` has the
   same property one level down: a version string is only as truthful as the code that
   sets it. Both are valuable for *governance* (who changed the text, when) and both
   still need the compiled/sent bytes hashed at the send point. For a stdlib-only,
   no-network-in-tests fleet, a registry also adds a service, credentials and a
   fetch-failure mode to buy naming that a git-versioned text file already provides.

6. **Capture the actual sent prompt in tests, per builder, through the adapter.**
   S9's pattern (assertion sees the raw prompt sent; provider response can carry the
   *actual* prompt when it differs from the rendered one) maps onto the fleet's existing
   adapter tests, which already run fake executables and capture argv. Hashing the
   builder's return value alone misses adapter-side mutation (strip/scrub, matching-path
   coercion); hashing the captured argv segment after a fake send covers builder +
   adapter in one check, with no network and no full-prompt golden fixtures.

## Ranked recipe

Criteria (equal weight, scored 1–5, 5 best; "upkeep" 5 = cheapest to maintain):

- **ENUM** — covers every builder/seat incl. future additions (a new builder fails until listed)
- **VERBATIM** — proves the sent bytes match the canonical kit segment post-scrub/post-adapter
- **EVIDENCE** — per-run proof recorded at send time (log/trace), not only at test time
- **STDLIB** — fits Python-stdlib-only, no network in code or tests, no new service
- **LOUD** — missing/empty/mutated kit fails visibly instead of sending silently
- **UPKEEP** — cost to maintain as the kit and builders change (5 = cheapest)

| Rank | Option | ENUM | VERBATIM | EVIDENCE | STDLIB | LOUD | UPKEEP | Total /30 |
|---|---|---|---|---|---|---|---|---|
| 1 | **A. Pre-send canonical hash registry + enumerated capture test + per-run proof log** | 5 | 5 | 5 | 5 | 5 | 4 | **29** |
| 2 | E. Full-prompt golden/snapshot fixtures per builder | 4 | 4 | 1 | 5 | 4 | 1 | 19 |
| 3 | B. OpenTelemetry GenAI tracing (`prompt.version` + hash ref per span, no content) | 3 | 3 | 5 | 2 | 3 | 2 | 18 |
| 4 | D. Remote prompt registry (fetch by label/version at runtime, compile locally) | 3 | 3 | 4 | 1 | 2 | 2 | 15 |
| 5 | C. Provider cache/diagnostics signals as the proof (`cached_tokens`, cache diagnostics) | 2 | 4 | 3 | 1 | 2 | 3 | 15 |

Tie-break D over C: per-run evidence (4 vs 3) — a registry at least binds a version to
every fetch, while a provider signal exists only on hops that reached that provider.
E scores second as a *test technique* but has no per-run evidence and the worst upkeep
(row/brief/name variation explodes fixtures and kit edits become mass diffs); option A
absorbs E's capture-the-sent-prompt method and replaces full-text fixtures with one hash.

### Winner: Option A — steps a builder can execute without re-researching

Canonical form (decide once, pin with known-answer vectors):

- Segment = the kit text after the same strip the sender applies, then the same scrub
  (`_clean_text` rules: NUL removed, lone surrogates → U+FFFD), encoded UTF-8.
- Identity = `sha256(segment_bytes).hexdigest()` + `len(segment_bytes)`, plus the
  builder/seat id. Never log the segment itself (S1 `NO_CONTENT` default).

1. **Enumerate first (red test).** New test file lists every known prompt source as
   named cases — `burst/supervisor.prompt_for`, `superleader.agent_prompt.build_prompt`
   (once it can prepend), each of the five registry adapters via a fake executable
   capturing argv (`superleader/agent_registry.py:25`), and the reader/checker
   sub-seat configs (`burst/supervisor.py:255,322-334`) — and asserts the captured
   prompt's kit segment hashes to the expected value. Seats with no in-repo builder
   (phone/desktop) are listed as `UNPROVEN` with an owner, so the list itself is the
   audit artefact (S5 pattern). Watch it go red on today's `superleader` path.
2. **One canonical helper, two thin call sites.** Add the segment+hash helper next to
   `kit_text` in `burst/supervisor.py` (standalone script, loaded by path in existing
   tests) and mirror the one-liner in `superleader/agent_prompt.py` behind the same
   known-answer vectors (empty kit, trailing-newline kit, NUL/surrogate kit). Keep any
   duplication to the one-liner; the vectors, not imports, enforce agreement.
   Give `build_prompt` an optional preamble parameter (default: unchanged behaviour)
   so the shared path can prepend and hash identically.
3. **Log proof per run.** At each send site, log `preamble builder=<id> sha256=<hex>
   bytes=<n>` beside the existing skills-loaded line (`burst/supervisor.py:435`
   precedent). Empty/missing kit logs `sha256=missing bytes=0` — loud in the log even
   where the legacy silent fallback is kept for other callers.
4. **Convert the existing test from `startswith` to hash equality** for the shipped
   file (`tests/test_kit_preamble_prompt.py:43-48`), keeping its synthetic-file cases
   as known-answer vectors. Do not delete the missing/empty behaviour tests; re-pin
   them as "fallback sends no kit *and* proof log says missing".
5. **Adapter-through capture.** For each registry adapter, run a fake executable,
   capture argv, extract the kit segment and compare hashes — this catches
   adapter-side strip/scrub drift that builder-only hashing misses (S9 pattern), and
   a new adapter added to `agent_registry._NAMES` fails the enumeration test until it
   gains a case.
6. **Optional second witness (later row, not step 1).** If/when tracing exists, emit
   S1-style `gen_ai.prompt.version` bound to the same hash; treat provider cache
   signals (S2–S4) as corroboration during incidents only, never as the gate.

Explicitly rejected: hashing the raw file and comparing to sent prompts (red by one
newline, §Prior work); `startswith` as proof beyond one builder; logging raw prompts;
buying a registry service before enumeration exists; treating a cache miss/hit as a
reach verdict (S3 inconclusive states).

## Row note (for the follow-up builder row)

- **Prior work reused:** `burst/supervisor.py:183-201` prepend + `:361-374,435` proof-log
  precedent; `tests/test_kit_preamble_prompt.py:17-48` synthetic-kit test style;
  `superleader/agent_prompt.py:34-75` scrub/strip rules as the canonicalisation spec;
  `superleader/agent_registry.py:25,29-35` as the adapter enumeration.
- **Gap researched:** enumeration pattern (S5), canonical-form hashing (S6, S7),
  hash-only per-run telemetry without raw content (S1, S3), limits of provider
  prefix/cache proof (S2, S3, S4), registry label-vs-verbatim gap (S8), and
  actual-sent-prompt capture in tests (S9); web search was unavailable during this
  study, so every external claim above comes from a directly fetched primary page.
- **First executable step:** create `tests/test_preamble_reach.py` (red-first
  enumeration + captured-segment hash test over the builders/adapters above) and run
  `python3 -m pytest tests/test_preamble_reach.py tests/test_kit_preamble_prompt.py -q`
  — red today on the `superleader` path and sub-seats, green only when option A lands.
