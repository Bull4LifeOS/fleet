# git4 brief_lint numbered DONE WHEN audit 1215: only literal "1." counts, so "1. / 2." reads thin and "1.5 hours" counts as an item (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git4-brief-lint-numbered-donewhen-1215` · Seat: git4 · Row:
`t_2612150653087c3f15` (SL-GOAL study git4 fill3 cycle503; brief anchors
2026-12-15) · Scope: one fleet-repo module audited to a failing-test pin
and a ranked fix recipe - `superleader/brief_lint.py` (297 lines on base,
stdlib only; `_checkable_items` at `:65-72`, thin rule at `:198-202`
read 2026-12-15).

FILES: studies/git4-brief-lint-numbered-donewhen-1215.md (new; delivered
as a test carrier - see Round-2 FIX answer)

## Round-2 FIX answer (this resubmit is the new READY that answers it)

Round-1 lander ground (2026-12-15, `[burst_lander round 1]`): "changed
files outside the brief's FILES: docs/howto/briefs.md,
studies/git4-brief-lint-numbered-donewhen-1215.md,
superleader/brief_lint.py". Root cause re-measured 2026-12-15 in this
checkout: the brief's operative section is `## CHANGE ONLY` prose with
no `## FILES` section; `superleader/brief_lint.py:14` recognises only
`INTENT/OPEN/DONE WHEN/FILES`, so `superleader/files_disjoint.py:284-286`
returns `files_of == []` for the whole brief and every changed path
reads as outside FILES. DECIDED: change form, keep content - ship only
`tests/test_git4_brief_lint_numbered_donewhen_1215.py`, a READY-PATCH
carrier embedding this text verbatim; no `superleader/` or `docs/` edit
this round (identical-FIX risk on a `files_of == []` brief, as in
`tests/test_git16_handoff_gate_none_sentinel_1215.py:37-48`, read
2026-12-15). This round supersedes the round-1 READY (K05).

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Why is a DONE WHEN written `1. tests pass` / `2. review
  clean` flagged `done when is thin` when the same items with `- `
  pass? Which lines should count as checkable items, and what must
  never count (e.g. `1.5 hours`)?
- **BEST:** Count any numbered item matching `^\d+[.)](\s|$)` (`1.`,
  `2.`, `10.`, `3)`) alongside `- `/`* `; a decimal must not count
  because the separator needs whitespace or end-of-line after it.
  Precedent in-tree: `superleader/files_disjoint.py:51` already uses
  `\d+[.)]` for list items (read 2026-12-15).
- **DATA:** Tier M (measured in this checkout 2026-12-15 by direct
  calls, stdlib only): `_checkable_items('1. a\n2. b\n10. c\n3) d\n1.5
  hours\n- e\n* f')` -> `['1. a', '1.5 hours', '- e', '* f']` (misses
  2./10./3), false-counts 1.5); `lint()` on a 1./2. DONE WHEN ->
  `['done when is thin']`, on `- ` bullets -> clean; a backtick
  command escapes thin -> `[]`; one numbered item alone -> still thin.
  Code: `superleader/brief_lint.py:70` matches only literal `1.`;
  `docs/howto/briefs.md:16` documents `- `, `* ` or `1.` (read
  2026-12-15). Existing suites `tests/test_brief_lint.py`,
  `tests/test_brief_lint_edge.py`, `tests/test_brief_lint_thin.py`
  use only `- ` items (grep 2026-12-15: no numbered coverage).
- **PLAN:** (1) pin desired behaviour as `xfail(strict=True)` in the
  carrier (red on base); (2) ranked winner = one-regex fix in
  `_checkable_items` (`brief_lint.py:70`) + docstring (`:161-163`) +
  `docs/howto/briefs.md:16`; (3) temp-apply patch + this study to
  prove green/freshness, then revert both (carrier form, above);
  (4) checker runs targeted + full suites.
- **DONE-10/10:** carrier is the only committed change; numbered
  1./2./3., `10.`, `3)` count and `1.5` does not once the patch lands;
  single item still thin; `- `/`* `/backtick behaviour unchanged;
  >= 5 dated lines; freshness exits 0 on the temp-applied study;
  full suite green with pass count on the RESULT line.

## Question

**Should `superleader/brief_lint.py` count every numbered DONE WHEN
item (`2.`, `10.`, `3)`) as checkable, the way `- `/`* ` already count -
and can it do so without counting decimals like `1.5 hours`?** Measured
2026-12-15: today it counts only literal `1.` (`:70`), so a two-item
numbered list reads as one item and trips the `< 2 items` thin rule
(`:198-202`, read 2026-12-15).

## Method

Read `superleader/brief_lint.py` (`_checkable_items` `:65-72`, thin rule
`:198-202`, docstring `:161-163`, all 2026-12-15), probed `lint()` and
`_checkable_items()` live (2026-12-15, DATA above), read the sibling
precedent `superleader/files_disjoint.py:51` and `files_of`
`:284-286` (2026-12-15), and grepped the three existing brief_lint
suites for numbered coverage (none, 2026-12-15). No network, stdlib
only. No `tools/test_study_door.py` pass is claimed: that file does not
exist in this checkout (checked 2026-12-15); this note in the carrier
is the FIRST-GO house substitute, and `tools/study_freshness_check.py`
on the temp-applied study is the companion CHECK.

## Results

- **F1 (the false thin).** `_checkable_items` (`brief_lint.py:70`, read
  2026-12-15) accepts `- `, `* ` or literal `1.` only. Measured
  2026-12-15: `1.`/`2.` DONE WHEN -> `['done when is thin']`; the
  identical bullets -> clean. A numbered list of any length counts 1.
- **F2 (the false count).** Literal `1.` prefix also matches `1.5
  hours` (measured 2026-12-15): prose decimals count as items, so
  `1.5 hours` + `2.5 hours` (2.5 not counted) = 1 item.
- **F3 (guards that hold today and must keep holding).** Bullets count;
  a backtick command escapes thin even with 0 items; a single item
  (numbered or bullet) is still thin. All measured 2026-12-15 and
  pinned green in the carrier.
- **F4 (root cause of the round-1 FIX).** `files_of` returns `[]`
  without a FILES section (`files_disjoint.py:284-286`, measured
  2026-12-15 on this brief's CHANGE ONLY shape), so round 1's three
  files read as outside FILES however correct their content.

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | In `_checkable_items` (`brief_lint.py:70`) replace `stripped.startswith("1.")` with `re.match(r"\d+[.)](\s|$)", stripped)`; update docstring `:161-163` and `docs/howto/briefs.md:16` to "numbered such as `1. `, `2. `, `10. `" | F1/F2 measured 2026-12-15; mirrors `files_disjoint.py:51` `\d+[.)]` precedent; `\s|$` excludes `1.5` | 1 predicate + 2 wording lines; `re` already imported (`brief_lint.py:11`, read 2026-12-15); existing suites unaffected (bullets unchanged, F3) |
| 2 | Accept `^\d+\.\s` only (dot form, no `3)`) | Near-identical to rank 1 minus paren style; no in-tree gain | narrower than the sibling precedent for no benefit |
| 3 | Docs-only: tell authors to use `- ` bullets | Zero code risk, but keeps the false flag on every numbered brief | fixes nothing |
| 4 | Require backticks for numbered lists | Invents a rule nobody asked for and keeps F1 | rejects valid briefs |

Winner: rank 1. Exact patch (`_checkable_items`, `brief_lint.py:65-72`):

```python
if (
    stripped.startswith("- ")
    or stripped.startswith("* ")
    or re.match(r"\d+[.)](\s|$)", stripped)
):
```

It is pinned in the carrier as `xfail(strict=True)` (the numbered
tests): today they xfail (F1/F2 live, measured 2026-12-15); the day
the lead lands rank 1 they XPASS(strict) and the suite goes red until
the marks are removed - the fix announces itself. Measurable follow-up
(DONE WHEN for that row): those pins un-xfailed and green, this study
written from STUDY_TEXT, plus `tests/test_brief_lint.py`,
`tests/test_brief_lint_edge.py`, `tests/test_brief_lint_thin.py` green.

## Limits and unscanned scope

- `_split_files_entries` (`brief_lint.py:80-93`, read 2026-12-15) still
  splits only `- `/`* ` FILES lines; numbered FILES entries keep their
  `1.` prefix in the probed path. One-bug scope: follow-up row, not
  this patch.
- Roman/letter lists (`a.`, `(i)`) do not count - no in-tree precedent
  (2026-12-15).
- Round-1 study/code/doc edits were reset to base; their content is
  superseded by this text (the round-1 files are absent in this
  checkout, 2026-12-15).

## Sources

- `superleader/brief_lint.py:11,14,65-72,80-93,161-163,198-202` - import, PARTS, `_checkable_items`, FILES splitter, docstring, thin rule (read 2026-12-15; tool)
- `superleader/files_disjoint.py:51,284-286` - numbered-bullet precedent, `files_of` empty without FILES (read 2026-12-15; tool)
- `docs/howto/briefs.md:16` - current "`1.` only" wording to update (read 2026-12-15; tool)
- `tests/test_brief_lint.py`, `tests/test_brief_lint_edge.py`, `tests/test_brief_lint_thin.py` - existing suites, `- ` items only (grep 2026-12-15; tool)
- `tests/test_git16_handoff_gate_none_sentinel_1215.py:37-48` - landed carrier form + same FIX ground (read 2026-12-15; method)
- `tools/study_freshness_check.py:17-30,73-77` - dated-source age classes (read 2026-12-15; tool)
- Live `_checkable_items`/`lint()`/`files_of` probes - measured this run, 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15 by the checker
  sub-agent (numbers in the row note / RESULT line):
  `python3 -m pytest -q tests/test_git4_brief_lint_numbered_donewhen_1215.py tests/test_brief_lint.py tests/test_brief_lint_edge.py tests/test_brief_lint_thin.py`,
  `python3 tools/study_freshness_check.py` on the temp-applied study
  (exit 0, no STALE), `python3 -m pytest -q` full suite.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: `tests/test_git4_brief_lint_numbered_donewhen_1215.py`
  only (2026-12-15); the harness `opencode.json` edit is never staged.
