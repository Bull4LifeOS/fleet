# S03 READY-PATCH docstring pattern: when a doc-line patch clears a tests-red ground

Slug: `s03-readypatch-pattern-1210` · Seat: git49

Study date: 2026-12-10.

## STUDY note (5 parts, before any edit)

- **ASKS:** From the S03 builder round-2 verdict — tests-red ground
  cleared by a docstring checklist line — derive the rule for when a
  doc/reference-line READY-PATCH satisfies the lander, versus when only
  a code fix or embedded extraction does, as a dated ranked recipe in
  this one new file.
- **BEST:** The landed S03 sibling pattern itself, reused not
  reinvented: shape/keyword tests pinning the target reference file,
  `xfail(strict=True)` while the patch is unlanded, XPASS(strict) as
  the landed signal (`tests/audit/test_delegation_briefs_s03.py:13-17,26-30`).
  Rank the three READY-PATCH payloads already in the repo (doc-line,
  code-fix, embedded-tool) by which ground each actually clears.
- **DATA:** S03 record in the test module docstring
  (`tests/audit/test_delegation_briefs_s03.py:18-33`): round 2 marked
  the tests `xfail(strict=True)` as a READY-PATCH; the rule landed
  anyway at commit `1766a51b` (2026-12-10), the three tests
  XPASS(strict)-failed the runner suite (3 failed, 3625 passed), and
  the resolution was de-xfail only — re-applying would duplicate the
  marker and rule 15. Repo tally run 2026-12-10 in this clone: 24
  files under `tests/` contain `READY-PATCH` (1 doc-line resolved,
  11 code-fix, 12 new-tool/doc extraction; method below). Red/green
  replay run 2026-12-10 against `1766a51b^` and `1766a51b`: pre-landing
  fails the 3 S03 checks and passes rules 1-14; landed passes all.
  Local suite on the S03 file re-run 2026-12-10: 4 passed.
  External tool dates re-fetched live 2026-12-10 (Sources).
- **PLAN:** This file only: prior-work-read table, measured tallies
  with timestamps, the S03 mechanism, when a doc-line patch does
  *not* satisfy (counter-cases from the code-fix and embedded-tool
  siblings), dated Sources table (>=5 in-threshold), ranked recipe
  (>=3 scored options, winner named), first executable builder step.
  No code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/s03-readypatch-pattern-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/s03-readypatch-pattern-1210.md)
  -ge 5` passes; prior-work list present; >=5 dated in-threshold
  sources; board/repo tallies carry counts and timestamps; ranked
  recipe with >=3 scored options and a named winner; first step
  names a file and a check; full suite `python3 -m pytest -q` green;
  diff vs base lists only this file.

Scope note: this brief carries a `## FILES` section naming exactly
`studies/s03-readypatch-pattern-1210.md` for git49, so the operative
heading exists. The harness `opencode.json` edit present in this
worktree is reverted before commit, not committed (same handling as
the landed sibling studies).

```
FILES: studies/s03-readypatch-pattern-1210.md (new)
```

## Question

When a builder branch cannot touch the file its failing tests pin —
so the round ships tests as a READY-PATCH for the lead to apply —
which payload clears the lander's tests-red ground: a docstring/
reference-line patch (the S03 shape), a code fix to the named module
(the adapter-audit shape), or verbatim embedded extraction (the
census shape)? And how does the builder tell, before READY, which
one the ground needs?

## Prior work read (fleet holdings, read before searching outside)

Searched `studies/` and `docs/` in this clone first: there is no
`studies/` directory at HEAD and none of the brief's named prior
slugs (`sl-goal-studies*.md`, `sl-goal-round3.md`, `sl-goal-fill9.md`,
`sl-goal-fill12.md`) exist at HEAD (`git ls-files studies` empty,
`glob **/sl-goal-*.md` no hits). Sibling studies exist on other
branches in `git log --all`; the closest landed shape,
`studies/lander-fix-taxonomy-1210.md` at commit `b263ec3`, was read
via `git show` 2026-12-10 and its table/ranked-recipe form is reused
here. Everything below was read in-tree at HEAD unless noted.

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `tests/audit/test_delegation_briefs_s03.py:1-99` (builder commit `d2f8a99`, 2026-12-10) | The S03 verdict record: 5-part STUDY, round-2 READY-PATCH history, runner XPASS counts, de-xfail-only resolution, and 4 plain tests (marker above rule 15, four parts + before-routing choice, matching Quick-checklist line, rules 1-14 intact). | Primary source for the doc-line pattern and its three clearing conditions. | Round-2 patch text itself (commit `d1680628`, quoted at `:18`) is not reachable in this clone (`git show d1680628` -> unknown revision, checked 2026-12-10); relies on the docstring record plus the landed diff. |
| `skills/superleader/references/delegation-briefs.md:42-44,89` (landed `1766a51b`, 2026-12-10; wording tweak `b4adac0`, 2026-12-10) | The doc-line target: `<!-- exam-case: S03 -->` marker, rule 15 with indented `Why:`, one matching `- [ ] ...?` Quick-checklist line. | The exact patch payload a doc-line READY-PATCH must specify (target file, marker, shape, checklist line). | Nothing states when a doc-line patch is enough vs a code fix — this study. |
| `tests/audit/test_opencode_adapter_audit.py:59-88` (code-fix contrast) | Five module defects proven red-first, shipped as a READY-PATCH of code fixes to `superleader/opencode_adapter.py`, each defect `xfail(strict=True)`; applying the patch temporarily made all 5 XPASS(strict). | The counter-case: behaviour defects cannot be cleared by any doc line. | Covers code payloads only. |
| `tests/test_lander_census.py:37-67,73-377` and `tests/test_sl_measures_summary.py:37-38,76` | New-tool READY-PATCH by verbatim embedded extraction between `BEGIN`/`END ... (READY-PATCH)` markers; tests exercise the embedded copy until the lead extracts it. | The third payload class, for deliverables that are new files, not lines in existing ones. | Heavy: whole tool duplicated inside the test file. |
| `tests/test_study_freshness_check.py:35-73` | Round-3 FIX worked in full + the dated-source discipline (tool/model/API <=60d, method <=2y, Sources heading preferred). | Freshness rule and Sources-table shape for this study. | — |
| `superleader/land_gate.py:110-159` | The lander's note gate: newest READY lands only with SEEN before it, no FIX after it, and sha-prefix match; otherwise `hold` with a named reason. | Shows a READY-PATCH does not bypass the gate: evidence notes and a post-FIX READY are still required. | Says nothing about patch payloads. |
| Sibling study `studies/lander-fix-taxonomy-1210.md` at `b263ec3` (read via `git show`, 2026-12-10) | Census of lander FIX grounds (files-outside-FILES largest) and a ranked hygiene recipe; every landed FIX docstring it lists is the test-only-branch + READY-PATCH shape. | Why test-only READY-PATCH branches exist at all (briefs lacking an operative `FILES:` heading), and the study format. | Counts heads by ground; does not distinguish patch payloads. |

## Evidence tallies (measured 2026-12-10, this clone)

Board notes themselves are not readable from this worktree, so every
tally below is a repo count over files/commits actually read, with
the commit/grep timestamp stated. No tally is quoted from memory.

**Tally 1 — READY-PATCH files at HEAD (2026-12-10):** `grep -rl
READY-PATCH tests/` -> **24 files**, hand-classified by payload:

| Class | Count | Files |
|---|---:|---|
| Doc/reference-line patch, **resolved** (tests now plain, patch landed by another row) | 1 | `tests/audit/test_delegation_briefs_s03.py` |
| Code-fix patch to an existing module (per-defect `xfail(strict=True)`, fixes named in docstring) | 11 | `tests/audit/test_board_audit.py`, `test_board_config_check_audit.py`, `test_board_transfer_audit.py`, `test_brief_audit.py`, `test_config_audit.py`, `test_events_audit.py`, `test_meter_audit.py`, `test_notify_audit.py`, `test_opencode_adapter_audit.py`, `test_verify_gate_audit.py`, `tests/test_validate_next_rows.py` |
| New-tool/doc extraction patch (lead creates the named file) | 12 | 6 verbatim between `BEGIN`/`END ... (READY-PATCH)` markers (`tests/test_dispatch_snapshot_timing.py`, `tests/test_lander_census.py`, `tests/test_lander_fix_taxonomy.py`, `tests/test_lander_round_report.py`, `tests/test_sl_measures_summary.py`, `tests/test_verify_burst_results.py`) + 6 naming a source commit to recreate from (`tests/audit/test_sl_measures_summary_audit.py`, `tests/test_board_snapshot_diff.py`, `tests/test_row_yield_report.py`, `tests/test_slice_overlap_check.py`, `tests/test_study_freshness_check.py`, `tests/test_run_evals_cases.py`) |

Of the 12 extraction files, the 6 verbatim ones embed the payload
between `BEGIN`/`END (READY-PATCH)` markers in-file; the other 6 name
a prior commit to recreate from in the docstring (e.g.
`git show d2b3be7:...` at `tests/test_study_freshness_check.py:44-45`).
Doc-line is 1 of 24 — the rarest payload, and the only resolved one.

**Tally 2 — S03 timeline (commit timestamps, read 2026-12-10):**

| When (commit timestamp) | Record | Count |
|---|---|---|
| Round 2 (recorded in docstring `:18-23`; commit not reachable in this clone) | Tests shipped `xfail(strict=True)` as READY-PATCH; reference untouched | 3 S03 tests pending |
| 2026-12-10T08:33:13-05:00, commit `1766a51b`, row `t_2612101312058da0a3` | Rule 15 + marker + checklist line land on main (5 insertions, 1 file) | Runner: 3 XPASS(strict) failures, 3625 passed (docstring `:21-23`) |
| 2026-12-10T09:52:47-05:00, commit `d2f8a99`, row `t_2612101242549b2ff9` | Builder de-xfails the 3 tests, test file only (99 insertions, 1 file); red/green proven against pre/post-landing reference | 3 failed pre-landing -> 4 passed landed (incl. rules 1-14 anchor) |
| 2026-12-10T09:54:29-05:00, commit `b4adac0` | Wording tweak: rule-15 tail and checklist line change verbatim | Tests still pass (re-run 2026-12-10: 4 passed) — semantic pin tolerates rewording |

**Tally 3 — red/green replay (run 2026-12-10):** the three S03
assertions re-run against `1766a51b^:skills/superleader/references/delegation-briefs.md`
fail all 3 (marker count 0, no rule 15, no checklist line) while
rules 1-14 pass; against the `1766a51b` version all pass. The
landed rule-15 wording already differed from the round-2 patch text
(docstring `:24-25`), and copy at HEAD differs again from the
landed version (`b4adac0`) — three wordings, one passing test set:
proof the pin is shape/keyword, not verbatim.

## The S03 mechanism: three conditions that make a doc-line patch sufficient

A doc-line READY-PATCH cleared the tests-red ground in S03 because
all three held. Each is checkable before READY:

1. **The failing tests pin the target document file itself, by
   shape/keywords — not behaviour elsewhere.** The S03 tests read
   `delegation-briefs.md` and assert: marker count exactly 1 and
   directly above a `15. When ... -> ...` item with indented `Why:`
   (`:61-69`), the four parts plus `one pass` / `send the brief
   back` / `before routing` (`:76-82`), and a `- [ ] ...?` checklist
   line carrying the four parts (`:85-99`). Any landing satisfying
   the assertions passes, however worded (Tally 3).
2. **The patch is a line in a file the tests already read.** The
   deliverable is 5 insertions in the pinned file (marker, rule,
   Why, checklist line) — the docstring can name target file, marker
   text, rule shape and checklist shape precisely enough for the
   lead (or another row, as happened) to land it without the tests.
3. **Strict xfail turns landing into a signal, not a silent pass.**
   Pre-landing the suite stays green (xfail); post-landing the
   tests XPASS(strict) and fail the suite until the marks come off
   (the 3-failed/3625-passed runner record). The follow-up builder
   then de-xfails *only* — re-applying the patch would duplicate
   marker and rule 15, which the `count == 1` assert now guards
   (`:29-30,65`).

When all three hold, the READY-PATCH docstring needs exactly four
things: target file, marker line, rule shape (situation -> action +
Why), and the matching checklist line — the S03 STUDY block
(`:5-12`) is the worked template.

## When a doc-line patch does NOT satisfy the ground

- **Behaviour defects (code-fix payload required).** The adapter
  audit's 5 defects are importable behaviour of
  `superleader/opencode_adapter.py` (`:25-42`); no reference-doc
  line changes argv construction, so `--runxfail` stays red until
  the named code fixes land (`:81-88`). Test: if the failing test
  imports/calls the module under test, the payload is code.
- **Verbatim-pinned text.** If a test asserts an exact string from
  the doc (full-line equality), only the exact patch text lands —
  the S03 tolerance argument collapses and every rewording is a
  fresh FIX. The fix is in the test (pin shape/keywords, as
  `:13-17` states), not in the patch. Detect before READY: grep
  the test for `==` against a whole doc line.
- **New-file deliverables (embedded extraction required).** A tool
  that does not exist yet cannot be pinned by lines in an existing
  doc; the census/sl_measures siblings embed the whole tool between
  markers so tests run against a real copy pre-landing
  (`tests/test_lander_census.py:48-58`).
- **Unspecified patch.** A docstring that says "add the rule" with
  no file/marker/shape forces the lead to guess, and any guess that
  misses an assertion XPASSes nothing — the ground stays red with
  no signal distinguishing patch-wrong from patch-absent. The
  marker+shape+checklist quadruple is the minimum viable spec.
- **Gate still applies.** A doc-line patch changes nothing about
  the note gate: SEEN before the newest READY, no FIX after it,
  sha-prefix match (`superleader/land_gate.py:110-159`). Round-2
  S03 still needed the de-xfail round to land clean.

## Sources

Age classes per brief: tools/models/APIs after 2026-10-11 (60 days
before the 2026-12-10 study date); methods after 2024-12-10 (2
years); proven standards any age, flagged. External releases
re-fetched live 2026-12-10 via the GitHub releases API; the local
runner reports `pytest 9.2.0`, matching source 1.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | tool: pytest 9.2.0 release (`published_at` via GitHub API, fetched 2026-12-10) | 2026-10-27 | https://github.com/pytest-dev/pytest/releases/tag/9.2.0 | Tool, within 60d |
| 2 | tool: pytest skip/xfail handling docs as shipped in 9.2.0 (`xfail(strict=True)` makes XPASS fail the suite) | 2026-10-27 | https://docs.pytest.org/en/stable/how-to/skipping.html | Tool, within 60d |
| 3 | tool: pre-commit v4.7.0 release (`published_at` via GitHub API, fetched 2026-12-10) | 2026-10-13 | https://github.com/pre-commit/pre-commit/releases/tag/v4.7.0 | Tool, within 60d |
| 4 | method: S03 rule landing, commit `1766a51b` (reference file, 5 insertions) | 2026-12-10 | `git show 1766a51b:skills/superleader/references/delegation-briefs.md` | Method, within 2y |
| 5 | method: S03 builder de-xfail commit `d2f8a99` (test file verdict record) | 2026-12-10 | `git show d2f8a99:tests/audit/test_delegation_briefs_s03.py` | Method, within 2y |
| 6 | method: study freshness discipline test, latest commit `77a391d` | 2026-12-10 | `tests/test_study_freshness_check.py:5-8,47-56` | Method, within 2y |
| 7 | method: lander census READY-PATCH test, commit `61e5190` | 2026-12-10 | `tests/test_lander_census.py:37-67` | Method, within 2y |
| 8 | tool: land gate hardening commit `2bc5454` (SEEN/FIX/sha decide logic) | 2026-12-09 | `superleader/land_gate.py:110-159` | Tool, within 60d |

## Findings

1. **The doc-line pattern is rare (1 of 24) because its conditions
   are narrow, not because it is weak.** Tally 1: only S03's ground
   was a missing line in the very file the tests pin. Code defects
   (11 files) and new tools/docs (12 files) dominate READY-PATCH
   traffic; applying the S03 recipe there fails by construction (see
   counter-cases).
2. **Semantic pinning is what made three wordings pass one test
   set.** Round-2 patch text, landed text (`1766a51b`), and current
   text (`b4adac0` tweak, 2026-12-10T09:54:29-05:00) all satisfy the
   same assertions (Tally 3). The docstring's BEST line states the
   principle (`:13-17`): a reference rule is pinned by shape/
   keyword, never by verbatim text copied into the test.
3. **XPASS(strict) is the landing signal; de-xfail is the whole
   follow-up.** The runner record (3 failed, 3625 passed) was the
   patch-landed alarm, and the correct response was removing marks
   in the test file only (`:26-30`). Re-applying the doc patch
   would duplicate marker and rule — guarded today by the
   `count == 1` assert (`:65`). Builders must never "fix" an
   XPASS(strict) suite failure by weakening the assert or
   re-applying the payload.
4. **The FILES ground decides whether a READY-PATCH exists at
   all.** Sibling FIX records show test-only branches arise when
   the brief lacks an operative `FILES:` heading
   (`tests/test_study_freshness_check.py:37-42`;
   `tests/audit/test_opencode_adapter_audit.py:59-66`). If the
   brief's FILES already names the target doc, step 0 of the
   recipe is to land the line directly with plain tests — no
   xfail, no patch. READY-PATCH is the fallback for branches
   barred from the target file, whatever the bar.
5. **Honest negatives.** (a) The round-2 patch commit `d1680628`
   and planner-brief sha `f83e3e89` quoted in the S03 docstring
   (`:7-9,18`) are not reachable in this clone (checked
   2026-12-10), so the original patch wording was not re-read;
   the study relies on the docstring record plus the landed diff.
   (b) Board READY/FIX notes were not read (no board access in
   this worktree); all counts are repo tallies with commit
   timestamps, and the runner figures (3 failed, 3625 passed) are
   the docstring's record, not a re-run of that suite. (c) The
   brief's prior study slugs are absent at HEAD (searched
   2026-12-10); only the `b263ec3` sibling study was read, via
   `git show` on another branch.

## Ranked recipe

Criteria (each scored 1-5, 5 best): **C1** clears the tests-red
ground it claims to clear · **C2** false-safety (5 = never silently
passes wrong work, never duplicates on re-apply) · **C3** build
cost (5 = reuse only, smallest payload) · **C4** grounds covered ·
**C5** red/green signal clarity (xfail/XPASS behaviour in the
existing pytest suite, source 2).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Doc-line READY-PATCH: shape/keyword tests on the target doc, `xfail(strict=True)`, docstring specifies file + marker + rule shape + checklist line; on XPASS(strict) de-xfail only** | 5 | 4 | 5 | 3 | 5 | **22** |
| 2 | B. Code-fix READY-PATCH: per-defect `xfail(strict=True)` tests calling the real module, docstring names each code change (adapter-audit shape) | 4 | 4 | 3 | 5 | 5 | 21 |
| 3 | C. Embedded extraction: whole tool/doc between `BEGIN`/`END (READY-PATCH)` markers in the test file (census shape) | 4 | 3 | 2 | 4 | 4 | 17 |
| 4 | D. External hook gate (e.g. pre-commit v4.7.0, source 3) running the shape tests lander-side | 2 | 3 | 2 | 3 | 3 | 13 |

**Winner for the S03 ground: Option A (22/25), executed as a
decision procedure, not a universal default:**

0. **Step 0 — may this branch touch the target file?** If the
   brief's `FILES:` names it, land the doc line directly with
   plain shape tests (no xfail, no patch). READY-PATCH forms
   below are only for branches barred from the target.
1. **Does the failing test import/call code, or read the target
   doc?** Calls code -> **B** (doc lines cannot change behaviour;
   `--runxfail` is the proof). Reads the doc -> **A**, provided
   the test pins shape/keywords; if it pins verbatim text, fix
   the test to shape/keyword pinning first (red on a reworded
   fixture, green on the landed wording), then A.
2. **Is the deliverable a new file?** -> **C** (embed verbatim
   between markers, or name the source commit in the docstring to
   recreate from — both sub-shapes occur in Tally 1).
3. **D is rejected as a payload**: an external hook binary changes
   when tests run, not what the lander accepts; it adds a pinned
   dependency (source 3) to solve a problem the test file already
   solves with strict xfail (source 2).

Expected effect on the S03 class of ground: the tests-red FIX
round disappears — red is proven locally with `--runxfail` against
the pre-patch doc, landing is proven by XPASS(strict) with no
builder round needed beyond de-xfail, and rewordings of the doc
line (Tally 2, `b4adac0`) never re-open the ground.

## First executable builder step

On the next builder row whose tests pin a reference doc and whose
branch may not touch that doc (the S03 shape), before any edit
write the STUDY block into the new test file
`tests/audit/test_<case>.py` following
`tests/audit/test_delegation_briefs_s03.py:5-33`, then:

1. Write the shape/keyword tests (marker count/position, rule
   keywords, checklist line) marked
   `@pytest.mark.xfail(strict=True, reason="READY-PATCH: <marker> line in <target file>")`;
   confirm red: `python3 -m pytest tests/audit/test_<case>.py -q --runxfail` fails on the pre-patch doc.
2. Temporarily apply the doc line (marker + rule + Why + checklist
   line) to the target doc; confirm the signal:
   `python3 -m pytest tests/audit/test_<case>.py -q` shows
   XPASS(strict) failures (assertions pass, marks bite); restore
   the doc untouched and confirm the plain run is green via xfail.
3. Ship test-only with the four-part patch spec in the docstring
   (target file, marker, rule shape, checklist line) plus SEEN
   before READY per `superleader/land_gate.py:110-159`. When the
   patch lands, the next round de-xfails only — never re-apply,
   never weaken an assert to clear XPASS(strict).

Baseline check that the shape still holds at HEAD:
`python3 -m pytest tests/audit/test_delegation_briefs_s03.py -q`
(4 passed, re-run 2026-12-10).
