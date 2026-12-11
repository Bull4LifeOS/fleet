# READY proof quality: what a verifiable READY proof contains

Slug: `git13-ready-proof-quality-1210` · Date: 2026-12-11 · Seat: git13 · Row: t_261210204715af7f4a
Study date: 2026-12-11

FILES: studies/git13-ready-proof-quality-1210.md (new)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** What does a *verifiable* READY proof contain — the smallest set of
  named elements such that a lander can check, from the row's notes alone,
  that the claimed work was run, on this tree, after the last FIX, and (to
  close) by someone other than its author? This study is the successor to
  git9's proof-grade study, re-measured after the taxonomy, freshness and
  verify-gate studies landed; it ranks the elements into one recipe with a
  measurable check.
- **BEST:** Reuse, do not rebuild. Every element below already exists
  somewhere in the tree (`ready_note.ready`, `land_gate.decide`,
  `verify_gate.verdict`, the pre-READY files-vs-diff bundle); the gap is
  that no single definition binds them together, and the land gate accepts
  a bare `SEEN:` prefix. No new module is proposed — the follow-up builder
  extends `ready_note`/`land_gate` and the test file the taxonomy study
  already named.
- **DATA:** Measured live 2026-12-11 on HEAD `2804a73`: probes against the
  real modules (table under Board evidence) — a bare `SEEN:` and a generic
  `SEEN: 4203 passed` both land, a `SEEN` carrying a measured sha parses
  that sha as `None`, a `FIX` after READY holds, an author-own CHECK is
  refused and an independent CHECK allowed. Fresh tally: 41 test files cite
  a `burst_lander` FIX round; 29 of 41 (70.7%) carry a generic `NNNN passed`
  line; 2 of 41 (4.9%) mention `CHECK exit=0`. Suite baseline before this
  edit: `4204 passed, 4 skipped, 206 xfailed` (`python3 -m pytest -q`).
  Brief CHECK red before the edit: exit 1 (file absent).
- **PLAN:** (1) read the prior proof studies and named EXISTING tools;
  (2) re-probe the three gates live; (3) state the proof elements as one
  table (element / enforced today / gap); (4) score >= 3 options, name the
  winner and its measurable targets; (5) first builder step with file and
  check. This file only; no code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/git13-ready-proof-quality-1210.md && grep -c "202"
  studies/git13-ready-proof-quality-1210.md` exits 0; >= 3 dated
  in-threshold sources; ranked recipe with >= 3 scored options and a named
  winner; `READY <branch> <sha>` posted by the supervisor at push with the
  pushed tip sha; full suite green; diff vs base lists only this file.

## Question

What must a READY proof contain so that it is *verifiable* — checkable by a
lander or checker who was not the builder, against the branch being judged,
without trusting the builder's word?

Definitions used once:

- **READY proof** — the note bundle a row posts to claim landable work:
  the `SEEN:` evidence note, the `READY <branch> <sha>` note, and any
  `CHECK` notes on the same row.
- **Verifiable** — every element is either re-derivable from the tree
  (`git diff`, head sha) or machine-checkable in the note text (command,
  exit code, measured sha, actor), and a failure names what is missing.
- **READY vs close** — READY is the builder's claim (grade 1 at best: the
  author ran the check); *close* is the independent confirmation
  (`verify_gate`: a CHECK by a different actor). Conflating the two is
  class 4 (wrong evidence); skipping both is class 12 (done, no evidence).

## Prior work read (named)

- **git9 proof grades** (`tests/test_ready_proof_quality_1210.py:149-154`,
  embedded study, commit `79ec4ce` 2026-12-10): grade 0 generic `SEEN:`
  tail only; grade 1 author `CHECK exit=0 <command>`; grade 2 grade 1 plus
  an independent CHECK. Its winner (bot posts the row-specific CHECK)
  scored 23; this study keeps the grades and re-prices them below.
- **READY-proof taxonomy** (`studies/ready-proof-taxonomy-1210.md`,
  commit `c177554` 2026-12-10): in rounds 1-3 proof shape did *not*
  separate landed from FIXed (generic line 22/22 FIXed vs 9/10 no-FIX;
  `CHECK exit=0` in 1 of 32); all 22 FIXed rows were G1
  files-outside-FILES. Proof hardening is a follow-on after the FILES
  shape, sequenced A -> leak rules -> structured `SEEN:`.
- **Verify-gate evidence** (`studies/verify-gate-evidence-1210.md`,
  commit `4a37412` 2026-12-10): independence is the close bar — author-own
  CHECK refused, preview/say-so refused, normalised actor comparison,
  hostile input fail-closed; `verify_gate` covers 69 tests.
- **Result freshness** (`studies/git19-verify-results-refresh-1210b.md`,
  2026-12-10): the kit binds the *ship* (READY sha vs head) but no quoted
  *result* to the tree it measured; its winner A is a measured-sha field
  on result notes, compared with `_prefix_ok`.
- **Landing lessons, cycle 41** (`studies/git49-builders-landing-lessons-1210.md:282,301-307`):
  the row-specific `CHECK exit=0` option weighted 2.50 for *lander
  grounds* — correctly, because it does not fix G1/G2/G3; the pre-READY
  bundle (files-vs-diff + non-empty diffstat + leak scan) won there. This
  study prices the proof stage that git49 explicitly left separate.
- Modules read live this run: `superleader/land_gate.py:43-159`,
  `superleader/ready_note.py:48-130`, `superleader/verify_gate.py:32-34,547`
  (`check_note` at :192-211 per git19), `tools/study_freshness_check.py:1-9,30,73-77`.
- EXISTING tools named in the brief: `search_artifacts` and `memory_recall`
  exist only as names (KIT preamble K12, `burst/KIT_PREAMBLE.txt:24`;
  mentions in studies, no implementation in tree — re-confirmed by grep
  2026-12-11); `do_not_repeat` is real (`superleader/ledger.py:116-142`)
  but returns `[]` here because no fleet ledger ships in this clone
  (measured: missing-ledger call -> `[]`). Substitute used: `git grep`
  over the tree, as prior studies did. `tools/test_study_door.py` (the
  FIRST-GO check named in the preamble) does not exist; the house
  substitute is the 5-part STUDY note above, embedded in the study file.

## Board evidence (measured 2026-12-11, live probes on HEAD 2804a73)

Exact inputs against the real modules, exact outputs:

| # | Probe | Output | Reading |
|---|---|---|---|
| P1 | `land_gate.decide(['SEEN: 4203 passed, 4 skipped','READY burst/x abcdef123456'], head_sha='abcdef1234567890')` | `('land', 'SEEN before READY abcdef123456')` | generic tail line lands (grade 0 suffices today) |
| P2 | `land_gate.decide(['SEEN:','READY burst/x abcdef123456'], head_sha=head)` | `('land', ...)` | a bare `SEEN:` prefix lands; content never read (`land_gate.py:50-51`) |
| P3 | `land_gate.decide(['READY burst/x abcdef123456'], head_sha=head)` | `('hold', 'no SEEN before READY abcdef123456')` | presence + order are enforced |
| P4 | `land_gate.decide([...,'READY ...','FIX: redo'], head_sha=head)` | `('hold', 'FIX after READY')` | FIX invalidates (`land_gate.py:134-137`) |
| P5 | READY sha `1234567890ab` vs head `abcdef...` | `('hold', 'READY names 1234567890ab, the branch head is ...')` | the ship's tree is bound (>= 7 hex prefix, :84-91,140-143) |
| P6 | `ready_note.parse('SEEN: exit=0 pytest -q (sha=abcdef123456)')['sha']` | `None` | a quoted result carries no tree binding (cf. git19 B1) |
| P7 | `verify_gate.verdict([author's own 'CHECK exit=0 pytest -q'], author)` | `refuse` | self-verification cannot close |
| P8 | same CHECK by a different actor | `allow` | independence is the close bar |

Fresh tally (worktree grep, 2026-12-11; file-level proxy, not board notes):
41 test files cite a `burst_lander` FIX round; 29/41 (70.7%) carry a
generic `NNNN passed` line; 2/41 (4.9%) mention `CHECK exit=0`. Compare
taxonomy rounds 1-3 (22 FIXed files, 100% generic, 1/32 `CHECK exit=0`):
the population grew, the shape did not change.

## Findings: the elements of a verifiable READY proof

| # | Element | Enforced today | Gap |
|---|---|---|---|
| E1 | `READY <branch> <sha>`, sha >= 7 hex, prefix-matches head | yes — `ready_note.py:48-65`, `land_gate.py:84-91,140-143` (P5) | none |
| E2 | `SEEN:` before this READY, after the previous READY (or earned by an earlier READY of the same sha with no FIX between) | yes — `land_gate.py:74-81,145-157` (P3) | content of the `SEEN` is never read (P2) |
| E3 | The evidence names the row's own check: a command and `exit=0`, not a whole-suite tail | no at land gate; yes as a *shape* at close gate (`verify_gate.check_note`) | generic grade-0 line lands (P1); 70.7% of FIX-citing files carry only that shape |
| E4 | The quoted result names the tree it measured (measured sha), compared to the head being judged | no — `parse` fills sha only for READY (P6) | a result measured on another tree is indistinguishable from a fresh one (git19 A1-A3) |
| E5 | Changed paths are inside the brief's FILES and the diff is non-empty | pre-READY bundle (git49 winner B), not part of the proof definition | a READY can be perfectly shaped and still be G1/G3 — proof must include the bundle's output, not just its notes |
| E6 | No `FIX` after the READY; a FIX voids earlier evidence until a new READY with new proof | yes — `land_gate.py:134-137`, close gate likewise (P4) | none |
| E7 | To *close* (not to be READY): CHECK by an actor other than the author, identity normalised, no preview/say-so without a concrete command/exit | yes — `verify_gate.py:547` (P7/P8) | none at close; the error is demanding it at READY (blocks legitimate self-checked work) or accepting READY as close |

One sentence answer: **a verifiable READY proof is E1 + E2 with E3's
content (command + `exit=0`), E4's measured sha bound to the head, E5's
bundle output, and E6's no-later-FIX — with E7 kept separate as the close
bar.** Grades restated against the elements: grade 0 = E1+E2 only (today's
landable minimum, P1/P2); grade 1 = +E3/E4/E5 (a builder's verifiable
claim); grade 2 = +E7 (fit to close).

## Sources

Reference date: the study date above. Thresholds per
`tools/study_freshness_check.py:5-6,30,73-77`: tool/model/API within
60 days, method within 2 years. External rows 5-8 are carried from the
taxonomy study's live verification (`studies/ready-proof-taxonomy-1210.md:196-201`,
verified there 2026-12-10); web search was cancelled three times from this
seat on 2026-12-11, so no new external fetch is claimed. In-repo rows are
dated by their last commit on this lineage and re-read or re-run live.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Land gate: prefix-only `SEEN:` test, FIX-after-READY hold, head-sha match (tool) | 2026-12-09 | `superleader/land_gate.py` (commit 2bc5454), `decide` :110-159 | tool (60d) | E1/E2/E6 and the P1-P5 gaps |
| 2 | Ready note vocabulary: sha >= 7 hex, SEEN folding/truncation (tool) | 2026-12-08 | `superleader/ready_note.py` (commit 8d95d45), `ready` :48-65, `seen` :68-81 | tool (60d) | E1/E2 spelling source; P6 |
| 3 | Verify gate: independent CHECK exit 0, preview refusal (tool) | 2026-12-09 | `superleader/verify_gate.py` (commit c319f69), `verdict` :547 | tool (60d) | E7; P7/P8 |
| 4 | Study freshness checker and its thresholds (tool) | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6) | tool (60d) | the age classes judged here |
| 5 | pytest 9.2.0 release: exit-code classification, `--junitxml` machine-readable evidence (tool) | 2026-10-27 | pytest release 9.2.0 (taxonomy source 1) | tool (60d) | E3: exit codes are the machine-readable proof atom |
| 6 | pre-commit v4.7.0 release (tool) | 2026-10-13 | pre-commit release v4.7.0 (taxonomy source 2) | tool (60d) | E5/E7 pattern: checks run identically locally and at the gate |
| 7 | Effective harnesses for long-running agents: premature-done failure; a structured passes field flipped only after careful testing (method) | 2025-11-26 | taxonomy source 3 | method (2y) | E3/E7: done must be a checked field, not a claim |
| 8 | Why Do Multi-Agent LLM Systems Fail? v3: task-verification failure class (method) | 2025-10-26 | arXiv 2503.13657 (taxonomy source 4) | method (2y) | E7: verification failures are a named multi-agent failure class |

In-threshold count: 8 dated sources (6 tool within 60 days of 2026-12-11,
2 method within 2 years). Proven math below is flagged and not counted.

## Foundational methods (not counted in the dated tally)

- Prefix matching on a hex sha: a short sha identifies a tree exactly when
  it is a prefix of the head and at least 7 chars (`land_gate._prefix_ok`);
  proven by collision resistance of the full sha, reused for E1/E4.
- Cache-key correctness: a stored result may be reused only when its key
  covers every input, else different results are treated as identical
  (git19 source 3). E4 is that rule applied to a quoted test result.
- Exact-once classification (taxonomy/git49): a census count is an upper
  bound under its stated token, never a note-level tally — the honest
  negative kept for the 41/29/2 tally above.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring:
**C1** unfaithful-READY catches (generic, replayed, or stale proof refused) ·
**C2** false-positive safety (5 = a valid, head-bound proof never refused) ·
**C3** build cost (5 = reuse landed modules/tests, no new subsystem) ·
**C4** coverage (land, proof content, close kept distinct) ·
**C5** red-green testability in this tree's pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. One composite definition: grade-1 READY proof = E1+E2+E3(content)+E4+E5+E6, grade 2 adds E7 at close; extend `ready_note.seen` with structured command/exit/measured-sha fields and make `land_gate` read the SEEN content it today only prefix-tests** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Row-specific `CHECK exit=0 <command>` alone (git9 winner, unchanged) | 4 | 4 | 5 | 3 | 5 | **21** |
| 3 | D. Status quo: any `SEEN:` prefix lands | 1 | 5 | 5 | 1 | 5 | **17** |
| 4 | C. Move the close bar to READY: require independent CHECK before landing | 5 | 2 | 3 | 2 | 4 | **16** |

**Winner: Option A, executed as taxonomy step 4 plus git19 step 1-2 —
structured, tree-bound `SEEN:` content at the land gate, independence
unchanged at the close gate.** B loses on C1/C4: a command+exit with no
measured sha is still replayable (P6), and it says nothing about E5. C
loses on C2/C4: it blocks legitimate self-checked READYs and duplexes the
close gate (taxonomy D, same objection) — and, despite catching stale
proof, it totals lowest. D is today's behaviour (P1/P2): safe and free,
but it catches nothing this study prices (C1=1). A's build cost
is one parser field and one content check in landed modules; its red
tests already exist as probes P1/P2/P6 failing the desired shape.

### Winner spec (proof contents, in posting order)

1. Builder runs the row check and the pre-READY bundle; the bundle output
   is the evidence (files-inside-FILES, non-empty diffstat, leak scan
   clean — git49 winner B).
2. `SEEN: exit=0 <command> (sha=<measured head sha12>)` — command named,
   exit code present, measured sha in `ready()`'s own >= 7-hex form.
   A bare or generic `SEEN:` is reported, never assumed sufficient.
3. `READY <branch> <sha12>` via `ready_note.ready`, sha prefix-matching
   the head (E1); `SEEN` sits between the previous READY and this one (E2).
4. Any later `FIX` voids the bundle: new work, new run, new SEEN, new
   READY (E6). No FIX is answered by editing the old proof.
5. Close stays `verify_gate`'s job: independent, normalised-actor
   `CHECK exit=0`, no preview/say-so substitute (E7).

### Measurable check (targets are numbers, re-runnable as probes)

- Generic-only acceptance at the land gate: **today 1** (P1) and bare
  `SEEN:` **1** (P2) -> target **0** each; structured head-bound `SEEN`
  still lands (false positives **0**).
- Replay acceptance: a result whose measured sha is not the head ->
  refused with both shas named; today the field parses as `None` (P6) ->
  target refusal **100%**, unbound rate **0** after wiring.
- Stale acceptance: FIX after READY holds **100%** (already true, P4 —
  keep pinned); author-own close refused **100%**, independent close
  allowed (P7/P8 — keep pinned).
- Outcome measure: next census/tally rerun — share of FIX-citing files
  carrying a generic-only line falls from 70.7% (29/41) and `CHECK exit=0`
  mentions rise from 4.9% (2/41), compared as shares on a stated ref set,
  never raw counts across ref sets.

### First executable step (follow-up builder row)

- File: `tests/test_ready_proof_shape.py` (new; the file the taxonomy
  study named at its step 4) — red first: a bare `SEEN:` and a generic
  `SEEN: 4203 passed` currently land (P1/P2) and must hold after wiring;
  a structured `SEEN: exit=0 <command> (sha=<head>)` lands; a structured
  `SEEN` naming a foreign sha holds naming both shas; `ready_note.parse`
  returns the measured sha for result notes.
- Then extend `superleader/ready_note.py` (`seen` structured fields,
  `parse` measured-sha for `SEEN:`/`CHECK` notes) and
  `superleader/land_gate.py` (`_is_seen` content requirement), reusing
  `_prefix_ok`; `verify_gate` unchanged. No new module.
- Check: `python3 -m pytest -q tests/test_ready_proof_shape.py` must fail
  before the wiring and pass after; then `python3 -m pytest -q` full
  suite (baseline here: 4204 passed, 4 skipped, 206 xfailed).

## Row note (handoff)

- Branch: `burst/t_261210204715af7f4a`. At push, post `SEEN:` with this
  row's CHECK outputs, then `READY burst/t_261210204715af7f4a <pushed tip
  sha>` (the land gate's required order and sha match,
  `superleader/land_gate.py:110-159`).
- Prior work reused: git9 grades and winner, taxonomy cross-tab and
  sequencing, verify-gate-evidence standards, git19 tree-binding winner,
  git49 pre-READY bundle. Gap measured: the post-taxonomy re-probe
  (P1-P8) and fresh 41/29/2 tally, and the single composite definition
  (E1-E7) with its ranked recipe. Nothing was built; no module edited.
- Only file changed on this branch: `studies/git13-ready-proof-quality-1210.md`
  (plus the untracked local gates file, removed before commit).

## FILES

studies/git13-ready-proof-quality-1210.md (new, this file only)

## Check line

CHECK (brief): `test -s studies/git13-ready-proof-quality-1210.md && grep -c "202" studies/git13-ready-proof-quality-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git13-ready-proof-quality-1210.md` (must exit 0, no STALE line)
CHECK (recipe, this row's own run): probes P1-P8 above re-run green in the
follow-up builder's `tests/test_ready_proof_shape.py`; this row changes no
code, so the full suite must stay at the 4204 passed baseline.
