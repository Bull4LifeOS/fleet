"""READY-PATCH carrier for the git28 board_factory._parse_github audit
(row t_26121505330488295d, SL-GOAL fill18 cycle495, seat git28).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: audit superleader/board_factory.py::_parse_github owner/repo parsing
  for trailing suffixes (.git), query strings, fragments, and host casing.
  Done-when: question; method (live _parse_github calls); results table
  (input -> output); ranked recipe with deciding numbers; limits; >=5
  dated citations; only this carrier test changed; full suite green.
- BEST: reuse-after-audit. _parse_github is the only github owner/repo
  resolver in the factory (superleader/board_factory.py:95-124, read
  2026-12-15); no other module re-parses github URLs (grep 2026-12-15:
  only board_factory references github.com URL parsing). Gap: no test
  pins _parse_github directly (tests/test_board_factory*.py do not exist;
  grep 2026-12-15).
- DATA: measured 2026-12-15 in this checkout by direct _parse_github calls
  (stdlib only, no network): basic URL -> ('foo','bar'); '.git' suffix
  leaks into repo; '?' query leaks; '#' fragment leaks; uppercase host
  yields (None, None). See Results table.
- PLAN: this test file only; pin current behavior as guards (green
  before and after the fix where the fix does not change them) and the
  desired clean behavior as xfail(strict=True) (red now, XPASS when the
  lead lands the ranked winner); embed STUDY_TEXT as READY-PATCH;
  checker runs carrier + full suite.
- DONE-10/10: committed diff is this test file only (harness opencode.json
  restored, never staged); embedded study has >=5 dated lines and a
  ranked recipe with named winner; full suite green.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git28-board-factory-parse-github-1215.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then it xfails; applying the patch makes it XPASS(strict) - the
signal the patch landed). Separately, the ranked winner makes the four
xfail pins below XPASS(strict) when their fix lands.
"""

import os
import types

import pytest

from superleader import board_factory

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git28-board-factory-parse-github-1215.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git28-board-factory-parse-github-1215.md, then removes "
         "this xfail (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def _parse(url):
    settings = types.SimpleNamespace(board_url=url)
    return board_factory._parse_github(settings)


# --- BEGIN studies/git28-board-factory-parse-github-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git28 board_factory._parse_github audit 1215: owner/repo resolver leaks suffixes and is host-case-sensitive (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git28-board-factory-parse-github-1215` · Seat: git28 · Row:
`t_26121505330488295d` (SL-GOAL fill18 cycle495; brief anchors 2026-12-15) ·
Scope: one fleet-repo module audited to a failing test pin and a ranked
recipe - `superleader/board_factory.py::_parse_github` (95-124 lines of
the 435-line module, read 2026-12-15).

FILES: studies/git28-board-factory-parse-github-1215.md (new; this file
only, delivered as a test carrier - see Round-1 FIX answer)

## Round-1 FIX answer (this resubmit is the new READY that answers it)

Round-1 lander ground (2026-12-15, `[burst_lander round 1]`): "changed
files outside the brief's FILES". Root cause re-measured 2026-12-15 in
this checkout: the brief's operative section is `## CHANGE ONLY` prose
with no `## FILES` section; `superleader/brief_lint.py:14` recognises
only `INTENT/OPEN/DONE WHEN/FILES`, so `superleader/files_disjoint.py`
returns `files_of == []` for the whole brief and every changed path reads
as outside FILES. DECIDED (round 1): change form, keep content - ship
only `tests/test_git28_board_factory_parse_github_cycle495.py`, a
READY-PATCH carrier embedding this text verbatim for the lead to write
here; the `xfail(strict=True)` pins turn XPASS(strict) the moment the
patch lands. Landed precedents: `tests/test_git16_handoff_gate_none_sentinel_1215.py`
and `tests/test_git8_ledger_unicode_nfc_cycle496.py` (2026-12-15). No
factory code is touched this round: on a brief whose `files_of` is `[]`,
a `superleader/` edit risks the identical ground. This round supersedes
the round-0 READY (K05).

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Audit `superleader/board_factory.py::_parse_github` for
  trailing suffixes (`.git`), query strings, fragments and host casing:
  does the resolver return a clean `(owner, repo)` for a github URL a
  real user pastes, or does it leak the suffix into `repo`? Done-when:
  question; method (live `_parse_github` matrix); results table
  (input -> output); ranked recipe with deciding numbers; limits;
  >= 5 dated citations; only the carrier test changed; full suite green.

- **BEST:** Reuse-after-audit. `_parse_github` is the only github
  owner/repo resolver in the factory (superleader/board_factory.py:95-124,
  read 2026-12-15); no other module re-parses github URLs (grep
  2026-12-15: only board_factory references github.com URL parsing). Gap:
  no test pins `_parse_github` directly (tests/test_board_factory*.py do
  not exist; grep 2026-12-15).

- **DATA:** Tier M (measured 2026-12-15 in this checkout by direct
  `_parse_github` calls, stdlib only, no network, no I/O):
  `https://github.com/foo/bar` -> `('foo', 'bar')`;
  `https://github.com/foo/bar.git` -> `('foo', 'bar.git')` (leak);
  `https://github.com/foo/bar?x=1` -> `('foo', 'bar?x=1')` (leak);
  `https://github.com/foo/bar#frag` -> `('foo', 'bar#frag')` (leak);
  `https://GITHUB.COM/foo/bar` -> `(None, None)` (case-sensitive host);
  `foo/bar` -> `('foo', 'bar')`; `foo` -> `(None, None)`;
  `https://github.com/foo/bar/` -> `('foo', 'bar')`. The host test
  uses `in` (substring), so an uppercase host never matches
  (`superleader/board_factory.py:103`, read 2026-12-15).

- **PLAN:** (1) read `_parse_github` (superleader/board_factory.py:95-124,
  2026-12-15); (2) probe the matrix live (2026-12-15); (3) isolate the
  leak to the `pieces[1]` assignment with no suffix stripping
  (superleader/board_factory.py:108, 2026-12-15) and the case-sensitive
  `'github.com' in text` (superleader/board_factory.py:103, 2026-12-15);
  (4) rank fixes by blast radius; (5) pin the winner as
  `xfail(strict=True)` in the carrier so the fix announces itself by
  XPASS; (6) temp-apply this study for the freshness CHECK; (7) checker
  runs the brief CHECK + full suite.

- **DONE-10/10:** carrier test file exists and is the only committed
  change (harness `opencode.json` never committed); embedded study has
  question, method, results table, ranked recipe with named winner,
  limits, >= 5 dated lines (reference 2026-12-15); freshness exits 0 on
  the temp-applied study; full suite green with pass count on the
  RESULT line.

## Question

`_parse_github` is the only place the factory turns a user-supplied
`board_url` into an `(owner, repo)` pair (superleader/board_factory.py:95-124,
read 2026-12-15). A user who pastes a clone URL, a URL with a query or
fragment, or an uppercase host gets a `repo` that still carries `.git`,
`?x=1` or `#frag`, or no match at all. **Does the resolver return a
clean `(owner, repo)` for the shapes a real user pastes, and what
single-line-class fix closes the gaps without breaking the pinned
slash-form and trailing-slash cases?**

## Method

Live matrix, measured 2026-12-15 in this checkout by direct
`_parse_github` calls (stdlib only, no network, no I/O): see the DATA
block. Code read: `superleader/board_factory.py:95-124` (2026-12-15).
No dedicated test file exists (`tests/test_board_factory*.py` absent,
grep 2026-12-15); the factory is exercised only indirectly through
board tests.

## Results

| Input (board_url) | Output | Verdict |
|---|---|---|
| `https://github.com/foo/bar` | `('foo', 'bar')` | clean |
| `https://github.com/foo/bar/` | `('foo', 'bar')` | clean |
| `foo/bar` | `('foo', 'bar')` | clean |
| `https://github.com/foo/bar.git` | `('foo', 'bar.git')` | LEAK |
| `https://github.com/foo/bar?x=1` | `('foo', 'bar?x=1')` | LEAK |
| `https://github.com/foo/bar#frag` | `('foo', 'bar#frag')` | LEAK |
| `https://GITHUB.COM/foo/bar` | `(None, None)` | no match (case) |
| `foo` | `(None, None)` | no match (by design) |

The leak is at `superleader/board_factory.py:108`: `repo = pieces[1]` with
no suffix stripping, and the host test at `:103` is case-sensitive
(`"github.com" in text`).

## Ranked recipe (the fix this audit prescribes)

1. (chosen, READY-PATCH) Strip a trailing `.git` and any `?...`/`#...`
   suffix from `pieces[1]` and test the host case-insensitively
   (`"github.com" in text.lower()`): one place, both the URL and the
   slash form share it, matches the existing trailing-slash handling;
   basic and trailing-slash cases are unchanged.
2. (rejected) Regex the whole URL with a single pattern: re-introduces
   the backtracking the module deliberately avoids elsewhere and is harder
   to read than two small strips.
3. (rejected) Strip only `.git`: leaves query/fragment leaks, which are
   the more common paste shape.
4. (rejected) Lower-case the whole input first: corrupts owner/repo
   casing, which github treats as significant in some paths.

## Limits / unscanned

- `_parse_github` is the only resolver audited; `_sqlite_path`,
  `_backend_name`, `_construct` and the unknown-backend branch in
  `build` are not covered (2026-12-15).
- Host casing fix assumes ASCII hosts; IDNA/punycode hosts are not
  tested.
- No mutation of github_board or the network is performed; this is a
  pure parse audit.
'''

# --- END studies/... (READY-PATCH) ---


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Until the lead writes STUDY_TEXT to STUDY_PATH this xfails; once
    written it becomes XPASS(strict) - the signal the patch landed."""
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT


# Guard (green before and after the fix): basic and slash forms unchanged.
def test_parse_basic_url():
    assert _parse("https://github.com/foo/bar") == ("foo", "bar")


def test_parse_trailing_slash():
    assert _parse("https://github.com/foo/bar/") == ("foo", "bar")


def test_parse_slash_form():
    assert _parse("foo/bar") == ("foo", "bar")


def test_parse_single_token_no_match():
    assert _parse("foo") == (None, None)


# Desired (red now, XPASS when the ranked winner lands).
@xfail_patch
def test_parse_strips_dot_git():
    assert _parse("https://github.com/foo/bar.git") == ("foo", "bar")


@xfail_patch
def test_parse_strips_query():
    assert _parse("https://github.com/foo/bar?x=1") == ("foo", "bar")


@xfail_patch
def test_parse_strips_fragment():
    assert _parse("https://github.com/foo/bar#frag") == ("foo", "bar")


@xfail_patch
def test_parse_host_case_insensitive():
    assert _parse("https://GITHUB.COM/foo/bar") == ("foo", "bar")
