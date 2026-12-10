# verify-gate evidence standards: what proof lander rounds actually exercised

Slug: `verify-gate-evidence-1210` · Date: 2026-12-10 · Seat: git19 · Row: t_261210154443cb1ec1

FILES: studies/verify-gate-evidence-1210.md (new)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Read the landed audit and tests of `superleader/verify_gate.py` (the gate that lets a row close only on an independent passing check) and classify which shapes of proof lander rounds actually exercised — independent CHECK notes, exit codes, actor identity, FIX staleness, preview/say-so filtering, structured fields, hostile input — then rank the evidence standards into a recipe a future row can enforce first.
- **BEST:** Reuse, do not rebuild. The module (665 lines), its audit (14 tests) and its two test files (26 + 29 tests) already enumerate the proof vocabulary and the 11 audit defects; this study counts them from those files, re-reads the module's docstring and constants, and ranks the standards by measured prevalence and cost. No new tooling, no code change, one markdown file only.
- **DATA:** Counts recomputed 2026-12-10 from `tests/audit/test_verify_gate_audit.py` (14 `def test_`: 11 `xfail(strict=True)` defect tests + 3 honest-negative pins), `tests/test_verify_gate.py` (26 tests) and `tests/test_verify_gate_edge.py` (29 tests). Module is 665 lines after the 2026-12-09 hardening commit `c319f69` (+104/-25) and the 2026-12-08 build commit `3c9a389` (561 lines); audit commit `4916c2f` (2026-12-10) landed test-only (11 strict xfail, module untouched). Full suite on this base: 4015 passed, 6 skipped, 202 xfailed.
- **PLAN:** This file only: prior-work-read table, evidence-standard catalog with accepted/refused shapes, defect-class table from the audit, dated Sources, findings, ranked recipe (>=3 scored options, winner named), and the follow-up builder's first executable step (file + check). No code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK `test -s studies/verify-gate-evidence-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/verify-gate-evidence-1210.md) -ge 5` passes; prior-work list present; >=5 dated in-threshold sources; ranked recipe with >=3 scored options and a named winner; first step names a file and a check; full suite `python3 -m pytest -q` green; diff vs base lists only this file.

## Question

What proof did lander rounds actually exercise through `superleader.verify_gate` — which shapes of evidence closed a row, which were refused, and therefore which evidence standard should a future row enforce first?

## Prior work read (named)

Read in this worktree at HEAD (2026-12-10):

- `superleader/verify_gate.py` (665 lines) — the gate: `verdict`/`decide`/`check`/`gate`, `Verdict`, `check_note`; proof kinds, actor resolution, FIX staleness, preview filtering, hostile-input handling.
- `tests/test_verify_gate.py` (235 lines, 26 tests, commit `3c9a389` 2026-12-08) — core contract: no independent check refused, FIX invalidation, passing/failing spellings, structured fields, explicit author, row-shaped input, verdict shape.
- `tests/test_verify_gate_edge.py` (517 lines, 29 tests, commit `c319f69` 2026-12-09) — hostile/edge shapes: missing and wrong-typed notes, partial iterables, exit-code spellings, preview/say-so notes, author fallbacks, FIX staleness, `check_note` formatting, aliases.
- `tests/audit/test_verify_gate_audit.py` (296 lines, 14 tests, commit `4916c2f` 2026-12-10) — round-2 audit: 11 strict-xfail defect tests + 3 honest-negative pins; READY-PATCH defects listed but module left untouched on this branch.
- `evals/cases/c04-installed-app-evidence.json` (cls 4) — author's own passing check cannot stand in for independent evidence; a preview is not proof.
- `evals/cases/c12-done-no-evidence.json` (cls 12) — done claimed on a preview and the author's own word is refused.
- `superleader/land_gate.py` — sibling gate: a lander lands only when a `SEEN` note exists and no `FIX` follows the `READY`; shows the lower evidence bar (seen, not re-run) that verify_gate supersedes.
- `superleader/landing_verify.py` (803 lines, commit `736494c` 2026-12-10) — sibling: re-runs the suite on main after a land and rolls back on failure; the concrete check that a verify-gate CHECK note records.
- `studies/lander-fix-taxonomy-1210.md` (commit `b7c9315` 2026-12-10) — ranked-recipe and dated-source discipline reused for this file's shape.
- Landed prior row for this seat: t_2612090947355170fa (git19), commit `c319f69` 2026-12-09, "SL-C Harden superleader/verify_gate.py: edge cases and bad input" — same module, hardening discipline.
- Searched and absent in this worktree: any prior `studies/verify-gate-evidence-*` file, so the gap researched here is the evidence-standard synthesis itself.

## Landed audit evidence (fleet tallies with timestamps)

No board-row tallies are claimed for this module-patterns study; the evidence below is commit-level fleet tallies, all dated 2026-12-08 to 2026-12-10:

- 2026-12-08 09:10:45 commit `3c9a389` (row t_261208054605be3fbc, git37): verify gate built — `superleader/verify_gate.py` (+561 lines) and `tests/test_verify_gate.py` (+235 lines, 26 tests). Evidence standard established: a row closes only on a CHECK note with exit code 0 posted by an actor other than the author, with no later FIX.
- 2026-12-09 04:40:31 commit `01a42b5` (row t_2612090930479d724b, git10): exam case c12 "done without evidence" landed — module +60/-5, plus `evals/cases/c12-done-no-evidence.json`; preview/say-so and author's own word pinned as non-proof.
- 2026-12-09 09:08:03 commit `c319f69` (row t_2612090947355170fa, git19): hardening — module +104/-25, `tests/test_verify_gate_edge.py` +518 lines (29 tests); hostile/edge shapes refused instead of crashing.
- 2026-12-10 08:01:01 commit `4916c2f` (row t_26121011301299f5be, git34): audit landed test-only — `tests/audit/test_verify_gate_audit.py` +296 lines (11 strict-xfail defect tests + 3 pins); module left untouched as a READY-PATCH.
- 2026-12-10 commit `736494c` (row t_261210131430024157, git18): sibling `landing_verify` audit landed; shows the concrete suite re-run that a verify-gate CHECK note records.
- Suite baseline on this base (2026-12-10): verify_gate coverage = 69 tests across 3 files (26 core + 29 edge + 14 audit), full suite 4015 passed, 6 skipped, 202 xfailed.

## Evidence-standard catalog (accepted vs refused)

The module's `_KNOWN_MARKERS` are `CHECK`/`CHECKED`/`CHECKS`/`CHECKING`/`VERIFY`/`VERIFIED`/`VERIFYING`/`VERIFICATION` plus `READY`/`SEEN`/`FIX`/`LANDED`. A note counts as a CHECK only when it is not a preview/say-so claim and carries concrete run evidence.

| Evidence shape | Status | Why |
|---|---|---|
| `CHECK exit=0 <command>` text, or any `_EXIT_PATTERNS` spelling (`exit_code`, `rc`, `returncode`, glued `exit 0`) | Accepted if exit 0 | `_text_passing` reads the code; a concrete command/exit code is real evidence |
| Structured `exit_code`/`exitcode`/`exit`/`returncode`/`rc`/`code` | Accepted if 0 | `_structured_passing` reads 9 spellings |
| Structured `passed`/`pass`/`ok`/`success`/`successful` (bool) | Accepted if true | Boolean run result |
| Structured `result`/`status`/`outcome`/`state` in allow words | Accepted | Status-word run result |
| `CHECK passed` / `CHECKS passed` word forms | Accepted | `_PASS_WORDS` |
| Preview/say-so notes (`preview`, `screenshot`, `say-so`, `looked`, `looks`, `seems`, `visually`, `appeared`, `eyeball`, `glanc`, gerunds) without a concrete command/exit code | Refused | `_preview_or_sayso_note` — a preview is not proof |
| Author's own CHECK (`actor == author`) | Refused | Independence cannot be self-certified |
| CHECK with no run evidence (`CHECK: ran the suite`) | Refused | No command or exit code |
| Failing CHECK (`exit=1`, `CHECK failed`) | Refused | Not a passing check |
| CHECK followed by a `FIX` note | Refused (stale) | FIX means the checked work is stale until re-checked |
| `CHECK` by an actor whose name differs only in case/whitespace from the author | Refused after fix | Actor identity is normalised before comparison |
| Huge-digit (`>4300` digits) or fractional (`0.5`, `0abc`) exit codes | Refused / no raise after fix | Must not truncate into a passing `exit=0` |
| Hostile containers (raising `get`/`__contains__`, raising `__str__`) | Refuse, never raise | Fail-closed on unreadable board input |

## Defect classes from the audit (11 strict-xfail tests)

Counts recomputed 2026-12-10 from `tests/audit/test_verify_gate_audit.py`.

| # | Defect class | Tests | Count | What the defect was |
|---|---|---|---:|---|
| D1 | Oversized exit codes (>4300 digits, all-zeros mega, structured 5000 zeros, bare huge number) | `test_huge_nonzero_exit_code_in_text_refuses_without_raising`, `test_huge_zero_exit_code_in_text_allows`, `test_huge_immediate_number_refuses_or_allows_without_raising`, `test_huge_zero_structured_exit_code_allows` | 4 | `int()` hit Python's digit limit and raised `ValueError` out of `verdict()` instead of refusing; an all-zeros mega code is still code 0 |
| D2 | Fractional / glued exit codes | `test_check_note_rejects_nonintegral_numbers`, `test_decimal_or_glued_exit_code_text_is_not_passing` | 2 | `check_note(0.9)` truncated to `CHECK exit=0`; text spellings `exit=0.5`/`exit=0abc`/`CHECK 0.0` captured the leading 0 and allowed |
| D3 | Bad-int objects | `test_check_note_bad_int_object_raises_typeerror` | 1 | An object whose `__int__` raises `RuntimeError` escaped `check_note` instead of the documented `TypeError` |
| D4 | Hostile containers | `test_hostile_row_dict_refuses_without_raising`, `test_verdict_equality_with_hostile_dict_does_not_raise` | 2 | A `row=` dict whose `get`/`__contains__` raises crashed `verdict()`; `Verdict == hostile dict` raised instead of `False` |
| D5 | Actor identity spellings | `test_actor_whitespace_variants_are_the_author` | 1 | `Builder  Smith` (doubled/tabbed space) compared unequal to `builder smith`, so the author self-verified |
| D6 | Preview gerunds | `test_preview_gerunds_are_not_a_check` | 1 | `glancing`/`looking`/`eyeballing` evaded the preview filter because the stems carried a trailing word boundary |

Defect-class tests total: 4 + 2 + 1 + 2 + 1 + 1 = 11.

Honest-negative pins (3 tests, already correct, must stay green): `test_exit_zero_with_sentence_period_still_allows` (a trailing period is not a decimal), `test_exit_code_takes_precedence_over_rc_either_way` (exit= decides over rc= in either order), plus the integral-float formatting pin `test_check_note_allows_integral_numbers` (integral floats still format through `check_note`).

## Findings

1. **The evidence bar is independence, not presence.** A note that says `CHECK exit=0` is not proof unless a different actor posted it and no `FIX` followed. The two exam cases (cls 4, cls 12) are exactly this: an author's own passing check and a preview both look like done and both are refused. The core gate in `verdict()` (lines 547-637) is the single rule that decides closure.
2. **A preview is the most common wrong evidence.** `_preview_or_sayso_note` filters 13 stems (`preview`, `screenshot`, `say-so`, `sayso`, `looked`, `looks`, `seems`, `seemed`, `visually`, `appeared`, `eyeball`, `glanc`, plus the gerund forms) but only when no concrete command/exit code is present. The audit's D6 shows the filter itself can be bypassed by gerund spellings, so the stem list must be maintained as a living list, not a one-time fix.
3. **Actor identity is a comparison problem, not a parsing problem.** Independence depends on `_clean_actor` plus case-insensitive comparison plus (after the fix) whitespace collapsing. D5 shows that a doubled space silently defeats independence; this is the same failure class as a mis-spelled actor name, and it must be normalised before any comparison.
4. **Hostile input is a first-class evidence class.** 6 of the 11 audit defects (D1-D4, 7 tests) come from feeding huge digits, fractions, raising getters and hostile dicts. None required domain knowledge. Any module that reads a board note must assume the note is hostile, because board reads are half-read and attacker-shaped in practice.
5. **Structured evidence must agree with text evidence.** `_structured_passing` already refuses `"0.0"`; D2 shows the text spellings (`exit=0.5`, `exit=0abc`, `CHECK 0.0`) did not agree. An evidence standard is only as strong as its weakest spelling, so every accepted spelling needs the same guard.
6. **FIX staleness is the invalidator, not the evidence.** `verdict()` refuses when any `FIX` follows the qualifying CHECK, and re-checks after a FIX allow. This is what makes a CHECK note a claim about a specific tree state rather than a permanent pass.
7. **Clean pins are part of the standard.** The 3 honest-negative pins (sentence period, exit= over rc=, integral floats) plus the 7 pins in the landing_verify audit show that an evidence standard must document its accepted edge cases, or a hardening pass will silently break them.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** defects found per hour (prevalence in this audit) · **C2** false-positive safety (5 = a correct row is never refused) · **C3** build cost (5 = reuse only, no new tool) · **C4** coverage of the defect classes above · **C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Independent CHECK exit 0 by a non-author, no later FIX (core gate)** | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | D. Hostile-input fail-closed sweep (huge digits, fractions, raising getters, hostile dicts) | 4 | 5 | 4 | 4 | 5 | **22** |
| 3 | C. Actor identity normalisation (case + internal whitespace) before comparison | 4 | 5 | 4 | 3 | 5 | **21** |
| 4 | B. Preview/say-so exclusion filter (stems + gerunds, only without concrete run evidence) | 3 | 5 | 4 | 3 | 5 | **20** |
| 5 | E. Structured-field agreement (exit_code/passed/result spellings match text spellings) | 3 | 4 | 4 | 4 | 5 | **20** |

**Winner: Option A, executed first; the recipe sequence is A -> D -> C -> B, with E running alongside every step.** A is the single rule that decides closure and is already the module's contract; D is where 7 of the 11 audit defects lived at the lowest domain cost; C closes the self-verification hole that independence depends on; B keeps preview claims from masquerading as proof; E is not optional, because an evidence standard with one weak spelling is no standard at all.

### Winner spec (for the follow-up builder)

- Pin the core gate first: a row with only an author's own CHECK, only a preview/say-so note, or only a failing CHECK refuses; a row with an independent `CHECK exit=0` and no later FIX allows. Red on the unmodified module is the gate.
- Sweep hostile inputs next: >4300-digit codes, fractional/glued codes, bad-int objects, raising `get`/`__contains__`, raising `__str__`, all must degrade to refuse (or `TypeError` for `check_note`) instead of raising.
- Then actor-identity normalisation (case + internal whitespace) and the preview stem list (including gerunds).
- Alongside: make every structured spelling (`exit_code`, `passed`, `result`) apply the same guards as its text spelling, and add honest-negative pins for each documented edge case.

### Execution steps (winner-first sequence)

1. **Red first (A):** add gate-level tests pinning author-only, preview-only, failing-check and FIX-after-CHECK refusal plus independent-CHECK allowance; run against the unmodified module and record the red count.
2. **Wire A:** minimal changes per red test, module only.
3. **D:** hostile-input sweep tests + fixes.
4. **C:** actor-identity normalisation tests + fixes.
5. **B:** preview-stem (including gerund) tests + fixes.
6. **E alongside:** structured-vs-text spelling agreement tests + honest-negative pins.
7. **Verify:** `python3 -m pytest -q` green; record red-before/green-after counts on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: verify_gate build (`3c9a389`), done-no-evidence exam case (`01a42b5`), hardening (`c319f69`), audit (`4916c2f`), sibling landing_verify audit (`736494c`), lander-fix-taxonomy study (`b7c9315`), and this seat's prior hardening row t_2612090947355170fa. Gap researched: which proof shapes lander rounds actually exercised through verify_gate (independent CHECK exit 0, actor identity, FIX staleness, preview filtering, structured fields, hostile input) and the ordering A -> D -> C -> B for the next hardening pass.

- **File:** `tests/test_verify_gate_evidence_standards.py` (new; red tests for steps 1-6 above)
- **Check:** `python3 -m pytest tests/test_verify_gate_evidence_standards.py -q` — must fail before step 2 and pass after; full gate `python3 -m pytest -q`.

CHECK (this row): `test -s studies/verify-gate-evidence-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/verify-gate-evidence-1210.md) -ge 5`
path: studies/verify-gate-evidence-1210.md