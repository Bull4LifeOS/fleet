# Runner tests-red triage: telling content-red from runner-red from the note alone

Slug: `tests-red-triage-1210` · Seat: git49 · Row: t_261210234239ab8429

Study date: 2026-12-11.

Age classes (against the study date above): tool sources after
2026-10-12 (60 days); method sources after 2024-12-11 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From the S03 builder round-2 record — a runner suite that
  read `3 failed, 3625 passed` (`tests/audit/test_delegation_briefs_s03.py:21-23`,
  runner record at commit `1766a51b`, 2026-12-10T08:33:13-05:00, row
  `t_2612101312058da0a3`) — derive how a triager tells, from the FIX
  note alone, a *content-red* (the payload really fails an assertion)
  from a *runner-red* (the mark, base, transport or timeout state
  fails while the payload already satisfies the assertions), and rank
  the three routes the note then calls for: READY-PATCH, seat rework,
  and rebase. One new file, no code changed.
- **BEST:** Reuse the landed machinery instead of inventing a
  classifier: `superleader/landing_runner.py:54-96` (what the runner
  can name), `superleader/landing_decide.py:809-815` (what the note
  actually says), `superleader/land_gate.py:110-159` (what a fresh
  READY must still satisfy), the S03 worked example
  (`studies/s03-readypatch-pattern-1210.md:111-153`), and the
  stale-base shapes in `tests/test_reference_conflicts_1210.py:175-193`.
  Research only the gap: a note-alone signal table plus a
  classify-first probe sequence.
- **DATA:** S03 timeline with row ids and commit timestamps (Evidence
  Tally 1); an extractor probe run 2026-12-11 in this worktree at HEAD
  `2804a73` against `extract_failing_test`/`_all_failing_tests`
  (`superleader/landing_runner.py:54-96`) on 6 synthetic note shapes
  (Tally 2); fresh stock counts measured 2026-12-11T01:55:57Z at HEAD
  `2804a73` (Tally 3); the stale-base census at
  `tests/test_reference_conflicts_1210.py:150-193` (measured
  2026-12-10T15:16:59Z); the exam-runner transport probes at
  `studies/git28-exam-runner-operations-1210b.md:85-104` (measured
  2026-12-10 22:35-22:43 UTC at HEAD `e0ac47d`). Board notes are not
  stored in this worktree, so every count below is a repo/commit
  count with its timestamp; nothing is quoted from memory.
- **PLAN:** This file only: prior-work table, measured tallies, a
  note-alone signal table (signal -> likely class -> confirming
  probe -> route), dated Sources (>=5 in-threshold), findings, a
  scored ranked recipe with a named winner and a first executable
  step, and honest negatives. No code, no other file.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/tests-red-triage-1210.md`
  returns >=5 (mechanical floor; the dated-Sources rule is met in the
  Sources table); measured evidence table carries row ids +
  timestamps; >=5 dated in-threshold sources; ranked recipe, first
  item = do this first; full suite `python3 -m pytest -q` green;
  `git status` shows only this file added (harness `opencode.json`
  edit reverted before commit, as in sibling studies).

Scope note: `tools/test_study_door.py` does not exist in this clone
(`tools/` holds only `study_freshness_check.py`, checked 2026-12-11),
so the 5-part STUDY note lives in this file, per the precedent at
`studies/git28-exam-runner-operations-1210b.md:80-83`. This brief
carries a `## FILES` section naming exactly this file for git49.

```
FILES: studies/tests-red-triage-1210.md (new)
```

## Question

When the lander posts a tests-red FIX note, the note is short by
design: one failing nodeid, or the generic words `tests failed`
(`superleader/landing_decide.py:810`; `docs/howto/landing.md:112-114`).
Which tests-red notes mean "change the payload" (content-red), which
mean "the payload already satisfies the assertions; clear the
runner state" (runner-red), and which mean "your base moved; rebase
before anyone judges the payload" (stale-base)? And in what order
should a triager spend the next round: READY-PATCH, seat rework, or
rebase? The terms *runner-red* and *content-red* occur nowhere else
in this repo's `*.py`/`*.md` (grep measured 2026-12-11: no hits);
they are defined operationally in Tally 2.

## Prior work read

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `tests/audit/test_delegation_briefs_s03.py:18-33` (builder commit `d2f8a99`, 2026-12-10T09:52:47-05:00, row `t_2612101242549b2ff9`) | The verdict record for the whole class: round-2 tests shipped `xfail(strict=True)` as READY-PATCH; the rule landed anyway at `1766a51b` (2026-12-10T08:33:13-05:00, row `t_2612101312058da0a3`); the GitHub runner then read 3 failed / 3625 passed; resolution was de-xfail only. | Primary worked example of runner-red where the assertions already pass. | Says nothing about how the *next* triager recognises the class from a fresh note. |
| `studies/s03-readypatch-pattern-1210.md:129-187` (measured 2026-12-10) | The three conditions making a doc-line READY-PATCH sufficient, and the counter-cases (behaviour defects, verbatim pins, new files, unspecified patch). | The READY-PATCH branch of the decision procedure (payload spec: target file + marker + shape + checklist line). | Owns patch payloads, not note triage order. |
| `superleader/landing_runner.py:54-96,164,628` (HEAD `2804a73`, read 2026-12-11) | `extract_failing_test` names the first `FAILED <nodeid>` / collection `ERROR`; `passed` only on exit 0 in time; `status` in passed/failed/timeout. | The exact information channel a FIX note can carry — probed in Tally 2. | The extractor cannot distinguish a plain FAILED summary line from an XPASS(strict) one (Tally 2). |
| `superleader/landing_decide.py:809-815`; `docs/howto/landing.md:112-116` | On failure the board note is `FIX: <failing_test>`, else `FIX: tests failed` (e.g. on timeout); the builder then merges newest `main` before re-testing. | Defines every signal a triager actually sees; the merge-newest-main step is probe 0 for stale-base. | The note carries no reason suffix, no timed_out flag, no base sha. |
| `tests/test_reference_conflicts_1210.py:175-193` (census measured 2026-12-10T15:16:59Z) | Five stale-base shapes P1-P5: marker already landed (5 of 5 wave-2 branches), same checklist line edited twice (1 live conflict), same-numbered add/add ordered to rebase (`be2dd15`, 2026-12-10T14:31:40Z, row `t_261210124254e7f4cd`), already-landed pin pivot, strict-xfail wait (the S03 shape). | The rebase branch of the procedure, with its own timestamps. | Reference-file scope; does not cover timeout/collection/generic notes. |
| `studies/git28-exam-runner-operations-1210b.md:20-29,85-104` (probes measured 2026-12-10 22:35-22:43 UTC at HEAD `e0ac47d`) | Analogue in the exam runner: a missing sender, a false sender and a timed-out sender all produce the identical `FAIL 0/3`, so a dead transport is indistinguishable from a wrong answer. | The general law this study applies to landing notes: an operational failure laundered into a graded verdict needs a probe, not a payload change. | Exam-runner scope; the landing runner has its own channel (Tally 2). |
| `studies/xfailed-signal-1210.md:128-137,148-152` (measured 2026-12-10) | The xfailed count tracks unlanded-work stock; raw counts drift (192 decorators vs 212 collected on 2026-12-10) and carry no per-test age or reason. | Why a bare "3 failed" tail must not be read as 3 content defects. | Counts stock; does not classify individual notes. |
| `tools/study_freshness_check.py:4-8,50-62,73-77` | The dated-source discipline this file's Sources table must satisfy (category keyword on the same line as the date; only dates under a Sources heading count). | Source-table format and self-check. | — |

## Evidence tallies

### Tally 1 — the S03 class, end to end (runner-red with passing assertions)

| When (commit timestamp) | Record | Count |
|---|---|---|
| Round 2, commit `d1680628` quoted at `tests/audit/test_delegation_briefs_s03.py:18` (not reachable in this clone, checked 2026-12-11) | Tests shipped `xfail(strict=True)` as READY-PATCH; reference untouched | 3 S03 tests pending |
| 2026-12-10T08:33:13-05:00, commit `1766a51b`, row `t_2612101312058da0a3` | Rule 15 + marker + checklist line land on main | GitHub runner: **3 failed, 3625 passed** — the 3 failures are XPASS(strict): assertions pass, marks bite (`tests/audit/test_delegation_briefs_s03.py:21-23`) |
| 2026-12-10T09:52:47-05:00, commit `d2f8a99`, row `t_2612101242549b2ff9` | Builder de-xfails the 3 tests, test file only; red/green proven against pre/post-landing reference | 3 failed pre-landing -> 4 passed landed (incl. the rules 1-14 anchor) |
| 2026-12-10T09:54:29-05:00, commit `b4adac0`, row `t_261210142212e1df2f` | Wording tweak to rule 15 | Tests still pass — the pin is shape/keyword, not verbatim |

Reading: the suite tail `3 failed, 3625 passed` (2026-12-10, row
`t_2612101312058da0a3`) looked like 3 content defects and was none.
The payload was already landed and satisfying every assertion; the
redness lived entirely in the strict marks. The correct round
touched the test file only. Re-applying the payload would have
duplicated marker and rule — guarded today by the `count == 1`
assert at `tests/audit/test_delegation_briefs_s03.py:65`. Re-run in
this worktree 2026-12-11: `python3 -m pytest
tests/audit/test_delegation_briefs_s03.py -q` -> 4 passed.

### Tally 2 — what the note can and cannot say (extractor probe, 2026-12-11)

Measured 2026-12-11 at HEAD `2804a73` by calling
`extract_failing_test` / `_all_failing_tests`
(`superleader/landing_runner.py:54-96`) on synthetic runner output.
This is the whole channel behind `FIX: <failing_test>` /
`FIX: tests failed` (`superleader/landing_decide.py:810`):

| Runner output shape fed to the probe | Extracted nodeid | What the note therefore cannot tell you |
|---|---|---|
| `FAILED tests/test_x.py::test_y - assert ...` + tail | `tests/test_x.py::test_y` | — (plain content-red is fully named) |
| `FAILED tests/audit/test_delegation_briefs_s03.py::test_s03_marker_directly_above_rule_15 - XPASS(strict)` + `3 failed, 3625 passed` | the same S03 nodeid | **XPASS(strict) vs plain FAILED extract identically.** A `FIX: <nodeid>` note alone cannot distinguish assertions-pass-marks-bite from assertions-fail. |
| Tail only: `3 failed, 3625 passed in 70s` | `None` -> note reads `FIX: tests failed` | Even the nodeid is lost when only the tail survives; a 3-failed tail is compatible with every class in this table. |
| Timeout wording, no FAILED line | `None` -> `FIX: tests failed` (matches `docs/howto/landing.md:113-114`) | Timeout (runner-red) and content-red collapse into one generic note. |
| `ERROR collecting tests/test_x.py` + ImportError | `tests/test_x.py` (via the collection pattern, `:67`; `_all_failing_tests` returns `[]`) | A collection error names a file, not a cause: environment/import runner-red and a content import defect extract the same way. |
| Bare `tests failed` | `None` | Nothing: classify by probe, never by rework. |

### Tally 3 — fresh stock counts (measured 2026-12-11T01:55:57Z, HEAD `2804a73`)

| Measure (command) | Count |
|---|---:|
| `grep -rl 'READY-PATCH' tests/` | 46 files |
| `grep -rn 'xfail(strict' tests/ --include='test_*.py'` | 220 lines |
| S03 prior classification of the same stock (`studies/s03-readypatch-pattern-1210.md:96-109`, measured 2026-12-10) | 24 files: 1 doc-line resolved, 11 code-fix, 12 extraction |

The stock roughly doubled between the 2026-12-10 classification and
this 2026-12-11 count (24 -> 46 files, commands above), which is the
xfailed-signal study's intake-wave pattern
(`studies/xfailed-signal-1210.md:104-109`, measured 2026-12-10)
continuing. Every one of those marks is a future XPASS(strict)
runner-red waiting for its patch to land — triage volume, not defect
volume.

### Tally 4 — the other two classes, with their own records

| Class | Record (row + timestamp) | Note shape |
|---|---|---|
| Stale-base / rebase | `tests/test_reference_conflicts_1210.py:191`: `be2dd15` body (2026-12-10T14:31:40Z, row `t_261210124254e7f4cd`) — "round-3 FIX: rebase on origin/main (conflict in that file)"; main `e236f2a` (2026-12-10T08:31:43-05:00) had already added the equivalent rule with the same marker; resolution merged the extra clause into main's rule 14 (1 documented rebase FIX in that census). `be2dd15` is not reachable in this clone (checked 2026-12-11); the in-tree record is the citation. | The FIX names a conflict/rebase, or names a nodeid whose target text already differs on main (P1: 5 of 5 wave-2 branches, census 2026-12-10T15:16:59Z, `:175-189`). |
| Transport runner-red (exam analogue) | `studies/git28-exam-runner-operations-1210b.md:91-104` (measured 2026-12-10 22:35-22:43 UTC at HEAD `e0ac47d`): missing sender, `false` sender (exit 1, empty stdout, `evidence: null`) and `sleep 30 --timeout 1` sender all read `FAIL 0/3`. | Identical verdicts for dead transport and wrong answer — the reason a probe precedes any payload edit. |
| Content-red (contrast) | `tests/audit/test_opencode_adapter_audit.py:25-42,81-88` via `studies/s03-readypatch-pattern-1210.md:162-167` (2026-12-10): 5 importable behaviour defects; `--runxfail` stays red until the named code fixes land. | Plain nodeid + failing assertion on a local rerun; `--runxfail` does not clear it. |

## Note-alone signal table (the triage core)

Read the note, form the hypothesis, then spend exactly one probe
confirming it before any edit. Signals are ordered as they appear in
the note text produced at `superleader/landing_decide.py:810`.

| # | Signal in the note / tail | Likely class | Confirming probe (one command family) | Route |
|---|---|---|---|---|
| S1 | `FIX: <nodeid>` where the test file carries `xfail(strict=True)` / `READY-PATCH` marks, and the tail count equals the marked count (S03: 3 marked, `3 failed, 3625 passed`, 2026-12-10) | Runner-red: XPASS(strict) | Rerun the nodeids plain (`python3 -m pytest <nodeids> -q`): assertions pass, marks bite. `--runxfail` also passes. | READY-PATCH follow-up: de-xfail only. Never re-apply the payload, never weaken an assert (`studies/s03-readypatch-pattern-1210.md:222-229`). |
| S2 | `FIX: <nodeid>`, test calls/imports the module under test, rerun shows a failing assertion | Content-red | `python3 -m pytest <nodeid> -q --runxfail` stays red with the same assertion. | Owned files -> seat rework (red-first test, fix payload). Target outside FILES -> READY-PATCH payload spec (doc-line / code-fix / extraction per S03 conditions). |
| S3 | FIX wording names a conflict, a rebase, an add/add, or the marker/rule already exists on main | Stale-base | `git merge-tree --write-tree --name-only main <branch>` exits non-zero, or grep finds the marker already on main (P1-P3 shapes, census 2026-12-10T15:16:59Z). | Rebase/merge newest main first (`docs/howto/landing.md:112-116`); merge the extra clause into main's rule; if re-adding would duplicate, pin-pivot instead of re-applying. |
| S4 | `FIX: tests failed` with no nodeid (tail-only counts, timeout, or bare generic) | Ambiguous: runner-red suspect | One full-tail rerun capturing the short summary (`-q` plus `FAILED`/`ERROR` lines) and datum `timed_out` from `landing_runner` (`:164,628`). | Do not rework on a generic note. Timeout -> measure the cause on the branch (input growth, contention) before touching any limit. Clean rerun -> fresh SEEN/READY for the current head. |
| S5 | `ERROR collecting <file>` | Ambiguous collection: env/import runner-red vs content import defect | Import/collect that one file locally (`python3 -m pytest <file> -q --collect-only`); compare with main. | Same import error on main -> runner/env, fix environment not payload. Error only on branch -> content-red, route as S2. |
| S6 | Verdict identical across unlike causes (`FAIL 0/3` with `evidence: null`, cf. probes 2026-12-10 22:35-22:43 UTC) | Transport runner-red laundered as content | Rerun the transport itself (sender/runner command) and record its own exit/stderr. | Fix/receipt the transport; never edit the payload to chase a transport verdict. |

Any class, after its route: push the new sha, post fresh `SEEN:`
evidence for that head, then a new `READY` naming the head —
`superleader/land_gate.py:110-159` still requires SEEN before the
newest READY, no FIX after it, and the sha prefix to match.

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: pytest 9.2.0 release, local runner reports `pytest 9.2.0` (verified 2026-12-11) | 2026-10-27 | https://github.com/pytest-dev/pytest/releases/tag/9.2.0 | Tool, within 60d |
| 2 | tool: pytest skip/xfail handling docs as shipped in 9.2.0 (strict XPASS fails the suite) | 2026-10-27 | https://docs.pytest.org/en/stable/how-to/skipping.html | Tool, within 60d |
| 3 | method: S03 rule landing, commit `1766a51b`, 5 insertions in the reference file | 2026-12-10 | `git show -s --format=%cI 1766a51b` = 2026-12-10T08:33:13-05:00, row `t_2612101312058da0a3` | Method, within 2y |
| 4 | method: S03 builder de-xfail commit `d2f8a99`, test file only | 2026-12-10 | `git show -s --format=%cI d2f8a99` = 2026-12-10T09:52:47-05:00, row `t_2612101242549b2ff9` | Method, within 2y |
| 5 | tool: land gate hardening commit `2bc5454` (SEEN/FIX/sha decide logic) | 2026-12-09 | `git show -s --format=%cI 2bc5454` = 2026-12-09T08:25:52-05:00, row `t_261209094716dbb8ce` | Tool, within 60d |
| 6 | tool: git v2.56.1 merge-tree census tool (local `git --version` verified 2026-12-11) | 2026-10-23 | `git merge-tree --write-tree --name-only main <ref>`; census at `tests/test_reference_conflicts_1210.py:203` | Tool, within 60d |
| 7 | method: landing how-to (merge newest main before re-testing; FIX note shapes) | 2026-12-06 | `git show -s --format=%cI 342b8ff` = 2026-12-06T18:38:23-05:00; `docs/howto/landing.md:112-116` | Method, within 2y |
| 8 | method: exam-runner transport probes (dead sender reads as graded FAIL) | 2026-12-10 | `studies/git28-exam-runner-operations-1210b.md:85-104`, measured 2026-12-10 22:35-22:43 UTC at HEAD `e0ac47d` | Method, within 2y |

In-threshold dated sources: 8 (rows 1-8). Row 6's identifier cell also
carries the census timestamp inside `tests/test_reference_conflicts_1210.py:203`
(2026-12-10); the release date 2026-10-23 is the tool age claim.

## Findings

1. **The note channel structurally cannot separate the classes.**
   `superleader/landing_decide.py:810` posts one nodeid or the words
   `tests failed`, and the extractor behind it
   (`superleader/landing_runner.py:54-96`) names plain FAILED
   lines, XPASS(strict) summary lines and collection errors through
   the same patterns (Tally 2, measured 2026-12-11). So
   `FIX: <nodeid>` is compatible with content-red and with
   runner-red, and `FIX: tests failed` is compatible with timeout,
   tail truncation and content-red. Classification from the note
   alone yields a hypothesis (signal table S1-S6), never a verdict;
   the one-probe confirmation is not optional.
2. **The `3 failed, 3625 passed` shape is the XPASS alarm, not a
   defect count.** In the only fully recorded case (row
   `t_2612101312058da0a3`, runner record 2026-12-10 at commit
   `1766a51b`), all 3 failures were XPASS(strict) and the payload
   was already satisfying every assertion; the entire follow-up was
   de-xfail in the test file (commit `d2f8a99`,
   2026-12-10T09:52:47-05:00, row `t_2612101242549b2ff9`). A small
   failed count against a large passed count, where the failed
   nodeids are exactly the strict-marked ones, is S1 until a plain
   rerun proves otherwise. Treating it as content-red wastes a
   round and risks duplicating the payload (guard:
   `tests/audit/test_delegation_briefs_s03.py:65`).
3. **Stale-base is a third class, not a flavour of content-red.**
   The census measured 2026-12-10T15:16:59Z found 5 of 5 wave-2
   reference branches already had their marker on main, 1 live
   checklist-line conflict and 1 documented rebase FIX
   (`tests/test_reference_conflicts_1210.py:175-193`). Judging the
   payload before merging newest main (`docs/howto/landing.md:112-116`)
   scores add/add duplicates as content defects; the rebase route
   (merge the extra clause into main's rule 14, row
   `t_261210124254e7f4cd`, 2026-12-10T14:31:40Z) is the smallest
   correct round for that class.
4. **Generic notes are runner-red suspects and must buy one rerun,
   not one rework.** Timeout and tail-only outputs extract no
   nodeid (Tally 2, 2026-12-11), so the note reads `FIX: tests failed`
   (`docs/howto/landing.md:113-114`). The exam-runner analogue —
   three unlike transport failures collapsing to one `FAIL 0/3`
   with `evidence: null` (probes 2026-12-10 22:35-22:43 UTC,
   `studies/git28-exam-runner-operations-1210b.md:91-104`) — is the
   same laundering shape. First money goes to a captured full tail
   and the `timed_out` datum; a timeout's cause (input growth,
   contention) is measured before any limit moves.
5. **READY-PATCH vs seat rework is decided by file ownership, not by
   severity.** Content-red in files the branch owns is seat rework;
   the identical redness in a file outside FILES is a READY-PATCH
   whose payload class (doc-line, code-fix, extraction) follows the
   three S03 conditions (`studies/s03-readypatch-pattern-1210.md:129-187`,
   measured 2026-12-10; stock 46 READY-PATCH files measured
   2026-12-11T01:55:57Z at HEAD `2804a73`). Neither route may weaken
   an assert or re-apply a payload to clear an XPASS(strict) red.
6. **Honest negatives.** (a) Round-2 patch commit `d1680628` and
   rebase-FIX commit `be2dd15` are not reachable in this clone
   (checked 2026-12-11), so both are cited through their in-tree
   records (`tests/audit/test_delegation_briefs_s03.py:18`;
   `tests/test_reference_conflicts_1210.py:191`), not re-read.
   (b) The 3-failed/3625-passed runner figures are the S03
   docstring's record (2026-12-10, row `t_2612101312058da0a3`), not a
   rerun of that historical suite state; the live rerun cited here
   is the S03 file alone, 4 passed on 2026-12-11. (c) Board SEEN/FIX
   notes themselves are not stored in this worktree; note shapes are
   taken from the code that produces them
   (`superleader/landing_decide.py:810`) and probed against the
   extractor, per Tally 2.

## Ranked recipe

**Do this first: classify before editing.** No payload edit, no
re-apply, no limit change on a tests-red note until the signal-table
hypothesis (S1-S6 above) has survived its one confirming probe.
Everything else is conditional on that class.

Scoring criteria (each 1-5, 5 best; scored 2026-12-11 against the
tallies above): **C1** routes to the fix the evidence actually
needs · **C2** false-safety (5 = never hides a content defect,
never duplicates a payload) · **C3** cost-inverse (5 = smallest
round) · **C4** coverage of the note classes S1-S6 · **C5**
red/green signal clarity in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Classify-first probe, then route (signal table S1-S6; probes: plain nodeid rerun, `--runxfail` if marked, merge-tree vs main if base moved, one full-tail rerun if generic/timeout)** | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | B. READY-PATCH route: de-xfail-only for XPASS(strict) (S1); specified payload (file + marker/shape or named code fixes) for owned-by-lead content-red (S2 outside FILES) | 5 | 4 | 5 | 3 | 5 | **22** |
| 3 | C. Seat rework route: red-first test plus payload fix in-branch for content-red in owned files (S2) | 4 | 5 | 2 | 4 | 5 | **20** |
| 4 | D. Rebase route: merge newest main / merge-tree clean first, merge extra clause, pin-pivot if already landed (S3) | 4 | 5 | 4 | 2 | 4 | **19** |
| 5 | E. Blind rework on the note alone, weakened assert, re-applied payload, or a raised timeout without a measured cause | 1 | 1 | 3 | 1 | 1 | **7** |

Winner: **Option A (23/25)**, executed as this decision procedure —
note that B/C/D are conditional branches of A, ranked by cost when
the class is already known, not alternatives to classifying:

0. **Read the note tokens** (`superleader/landing_decide.py:810`):
   nodeid present? strict marks / READY-PATCH words? conflict or
   rebase wording? generic `tests failed`? Map to S1-S6.
1. **S1 (strict marks bite):** plain rerun passes -> de-xfail only
   (B). Record `3 failed pre -> 4 passed`-style red/green against
   the pre-landing target where one exists (S03 shape, Tally 1).
2. **S3 (base moved):** merge-tree / marker-on-main check fires ->
   rebase first (D), then re-run; only after a clean merge is any
   remaining red re-classified from step 0.
3. **S2 (content assertion red):** `--runxfail` stays red -> owned
   files: seat rework (C), test written red-first in the same
   worktree; target outside FILES: READY-PATCH payload (B) sized by
   the S03 conditions.
4. **S4/S5/S6 (generic, collection, transport):** buy the missing
   datum first — full tail, `timed_out`, collect-only import,
   transport's own exit/stderr — then re-enter at step 0. A timeout
   gets a measured cause before any limit change.
5. **Close every route the same way:** new sha pushed, fresh
   `SEEN:` for that head, new `READY` naming the head
   (`superleader/land_gate.py:110-159`; `docs/howto/landing.md:84-95`).
   E is rejected outright: it is the only option that can convert a
   runner-red into duplicated payload or a hidden content defect.

Expected effect: the S03 class costs one de-xfail round instead of
a payload round; stale-base rows stop scoring duplicate adds as
content defects; generic/timeout notes stop triggering blind
rework. The price is one probe rerun per FIX note, recorded in the
SEEN line so the next reader inherits the class, not just the red.

## First executable builder step

On the next tests-red FIX note (any row), before editing anything:

1. Classify from the note tokens into S1-S6 (table above) and run
   the class's one probe: `python3 -m pytest <named nodeids> -q`
   (add `--runxfail` when strict marks are present), or
   `git merge-tree --write-tree --name-only main <branch>` when the
   wording is conflict/rebase, or a single full-tail rerun when the
   note is the generic `FIX: tests failed`.
2. Post the class in the evidence line itself, e.g.
   `SEEN: class=XPASS(strict) plain-rerun 4 passed, de-xfail only`
   or `SEEN: class=STALE-BASE merge-tree exit=1 <file>, rebasing first`,
   then route B/C/D per the procedure and finish with a fresh
   `SEEN:` + `READY` for the new head sha.
3. Check: the probe command's exit/output is quoted in that SEEN
   line, and `python3 -m pytest -q` is green before READY — the two
   artefacts a lander-side classifier (a follow-up row adding a
   reason suffix to the note at `superleader/landing_decide.py:810`,
   test-first in `tests/test_tests_red_triage.py`) would encode.

## Row note

- Prior work reused: S03 verdict record and READY-PATCH conditions
  (`tests/audit/test_delegation_briefs_s03.py:18-33`;
  `studies/s03-readypatch-pattern-1210.md:129-187`), runner/decide
  channel (`superleader/landing_runner.py:54-96`;
  `superleader/landing_decide.py:809-815`), stale-base census
  (`tests/test_reference_conflicts_1210.py:175-193`), exam-transport
  analogue (`studies/git28-exam-runner-operations-1210b.md:85-104`),
  freshness discipline (`tools/study_freshness_check.py:4-8`).
- Gap researched: no in-tree source ordered READY-PATCH vs seat
  rework vs rebase from the note text; the extractor probe
  (2026-12-11, Tally 2) shows the note alone cannot separate
  XPASS(strict) from plain FAILED or timeout from content-red, so
  the recipe is classify-first with one confirming probe per class.
- First executable builder step: classify + probe + class-tagged
  SEEN line on the next tests-red note (above); check is the quoted
  probe output plus a green `python3 -m pytest -q`.

## Verification

- Brief CHECK (mechanical floor): `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/tests-red-triage-1210.md`
  run 2026-12-11 after writing (checker sub-agent, independent
  rerun): PASS, count well above the >=5 floor — exact final count
  is the grep output on the row's READY note / commit body, since
  this paragraph itself contains dated lines.
- Freshness: `python3 tools/study_freshness_check.py
  studies/tests-red-triage-1210.md` -> exit 0, no STALE line,
  `dated=17 oldest=2026-10-23 reference=2026-12-11` (run 2026-12-11).
- Full suite: `python3 -m pytest -q` -> exit 0, `4204 passed,
  4 skipped, 206 xfailed in 219.08s` (run 2026-12-11, checker
  sub-agent); S03 anchor `tests/audit/test_delegation_briefs_s03.py`
  -> 4 passed.
- Ranked-recipe arithmetic re-summed 2026-12-11: A 23, B 22, C 20,
  D 19, E 7 — all match the table.
- Diff vs base lists only `studies/tests-red-triage-1210.md`
  (harness `opencode.json` edit reverted before commit).
