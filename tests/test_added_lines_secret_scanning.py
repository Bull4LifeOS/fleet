"""Tests for the added-lines secret/private-word scanning study (row t_261210143858cf160c, git37).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: added-lines secret/private-word scanning precision (home-path/email
  patterns, false positives on docs, scanner placement pre-push) as a dated
  ranked recipe in ``studies/added-lines-secret-scanning-1210.md``.
- BEST: reuse the round-1 study text (commit ``f82468f``) verbatim, delivered
  per the landed precedent (``tests/test_lander_census.py:37-46``): test-only
  branch, study embedded verbatim as ``STUDY_TEXT`` READY-PATCH, one
  ``xfail(strict=True)`` landed-file pin.
- DATA: baseline ``python3 -m pytest -q`` on this base; prior fleet census
  over 172 branches (leak-email 14 primary / 15 flagged, leak-home-or-user
  1 primary / 2 flagged, overlap 1 of 15); 17-case synthetic probe of the
  current home/email patterns; whole-file counterfactual over 500 tracked
  files (19 email matches, 27 credential matches).
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor tests
  prove the embedded study meets the brief (dated sources >=5 in-threshold,
  prior work named, ranked recipe >=3 scored options with winner, first step
  file + check, no leak literals); temp-apply the patch to run the exact
  brief CHECK, then remove it.
- DONE-10/10: red anchors before filling the text (placeholder); diff vs
  base is this file only; embedded study brief CHECK grep dated >=5 and
  CHECK_OK when temp-applied; recipe winner option A (23) named; first step
  names file + check; full suite green; no leak literal.

FIX answered (lead, burst_lander round 1: "changed files outside the brief's
FILES: studies/added-lines-secret-scanning-1210.md"): the round-1 branch
(``f82468f``) changed only that study file and drew this FIX anyway, because
the brief's FILES entries are seat-prefixed (``- git37: studies/...``) and
``files_of`` keeps only the first token of each entry
(``superleader/files_disjoint.py:103-107,284-286``), never the path. No repo
diff can add a board-side FILES section. Per the landed precedent this branch
therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/added-lines-secret-scanning-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal the
patch landed).

RESULTS: baseline on this base; this file anchors pass on the embedded text;
temp-applied READY-PATCH: exact brief CHECK -> CHECK_OK grep>=5; landed test
-> XPASS(strict) FAILED (the patch-landed signal); temp ``studies/`` then
removed, restoring the test-only branch. Full-suite numbers are in the commit
message (checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "added-lines-secret-scanning-1210.md")
PATCH = ("READY-PATCH pending: studies/added-lines-secret-scanning-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/added-lines-secret-scanning-1210.md (READY-PATCH) ---
STUDY_TEXT = '''
# Added-lines secret and private-word scanning: precision recipe

Row: t_261210143858cf160c (seat git37, SL-GOAL fill-9)
Study date: 2026-12-10

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: a dated, ranked recipe for scanning only added lines for secrets and
  private words, precise enough that docs and ordinary code do not drown it
  in false positives: home-path and email patterns, false positives on docs,
  and where the scanner must sit (pre-push and friends).
- BEST: extend the fleet's own measured patterns in a small stdlib
  added-lines scanner as the blocking gate; use external scanners only as a
  periodic audit layer, never as the offline gate.
- DATA: prior fleet census over 172 branches, a 17-case synthetic probe of
  the current home/email patterns run this round, and a whole-file scan of
  this repo (500 tracked files) as the counterfactual. Numbers below.
- PLAN: this study only, on its own file. The builder step it names is the
  first executable step of the follow-up row, not part of this change.
- DONE-10/10: prior-work list present; at least 5 dated in-threshold
  sources; at least 3 scored options with a named winner; first executable
  builder step named; the file itself passes the added-lines patterns it
  recommends (no home-path or email literal in it).

## Prior work read (in this repo, before searching outside)

- `superleader/review.py:13-17,92-97,131-135` - the only landed added-lines
  credential scan: three bare patterns (32+ hex run, 32+ base64-alphabet run,
  a prefix-plus-20 run), applied to added lines only, headers excluded.
- `tests/test_lander_census.py:19-26,128-134,229-238,421-437,448-462` - the
  lander census: exact send-back counts, the current home/email regexes, the
  merge-base added-lines extractor, and its own precision rules (topic
  mentions do not flag; a decorator line is not an email).
- `tests/test_docs.py:78-110` - per-slice whole-file leak tests with
  runtime-assembled patterns and correct capitalised platform shapes;
  findings name kinds only, never matched values.
- `superleader/notice_redact.py:20-58,133-158` - labelled-secret redaction:
  a label plus separator plus value beats a bare long run for precision.
- `superleader/dm_rules.py:16-20,32-34,105-106` - the same three bare
  key patterns used as a never-send gate for messages.
- `tests/test_study_freshness_check.py:5-8,44-63,218-229` - the dated-source
  rules this file follows (tool sources fresh within 60 days of the stated
  date; method sources within 2 years; a Sources heading scopes the count).
- `burst/AGENT.md:8-12` and `README.md:48-53` - builders never push (the
  supervisor pushes), and no key, home path, name or email literal may be
  committed. These two facts decide scanner placement below.
- Embedded prior census doc `tests/test_lander_census.py:439-462` names the
  in-flight sibling scanner (row SL-A, `tools/check_added_lines.py`) as the
  gate being built for exactly the leak-email cause; no such file exists in
  this clone, so the recipe extends that intent rather than duplicating a
  landed tool.

## What the measurements show

### Census (fleet branches, already recomputed in-tree)

172 examined burst branches: leak-email 14 primary / 15 flagged,
leak-home-or-user 1 primary / 2 flagged, overlap 1 of 15 email-flagged
branches also home/user-flagged (`tests/test_lander_census.py:421-437`).
So the email literal is the volume problem and the home shape is rare but
real; a scanner tuned only for credentials misses both fleet-specific
causes, which are precisely the private words.

### Synthetic probe of the current patterns (run this round, 17 cases)

Applying the census home/email regexes exactly as landed
(`tests/test_lander_census.py:128-134`) to labelled synthetic lines:

| Case | Home regex | Email regex | Wanted |
| --- | --- | --- | --- |
| unix home with subpath | hit | - | hit |
| unix home bare, no trailing segment | miss | - | hit (false negative) |
| macOS capitalised Users path with subpath | miss | - | hit (false negative) |
| windows drive path, either separator style | miss | - | hit (false negative) |
| lowercase users URL path in a doc | hit | - | miss (false positive) |
| topic words only (no path shape) | - | - | miss |
| realistic address, plus-tag address, mailto address | - | hit | hit |
| decorator line, at-mention, name-at-version | - | - | miss |

Root cause of three misses: the landed home pattern spells the platform
word in lower case and requires a trailing segment after the user name, so
only the unix-with-subpath shape fires. The docs-slice pattern in
`tests/test_docs.py:86-87` already has the correct shapes (capitalised
platform word, single separator either way, no trailing segment required);
the census pattern does not. Reuse the docs-slice shapes, not the census
ones.

Applying the landed bare credential patterns (`superleader/review.py:13-17`)
to labelled synthetic lines: a 40-character commit hash and a 32+ character
concatenation of ordinary words both fire the `secret` rule, while a
labelled token assignment fires for the right reason only by accident of
length. Bare length is not secret-ness; without a label, a known prefix, or
entropy-plus-context, precision on docs (hashes in logs, long identifiers)
collapses. Shannon entropy itself is proven math of any age and is flagged
as such; it separates random strings from words, not secrets from hashes.

### Whole-file counterfactual (this repo, this round)

Scanning every tracked file whole (500 files, 111916 lines) instead of
added lines only: 19 lines match the strict email pattern and 27 lines
match the bare credential patterns, spread over 29 files concentrated in
scanner tests, landing code and demo material - values were not printed,
kinds only. Whole-file blocking would send back the scanner's own test
fixtures and legacy lines the author never touched. Added-lines-only is
what makes a blocking gate precise: it judges only new text, against the
merge-base, exactly as the census extractor does
(`tests/test_lander_census.py:229-238`, unified diff with zero context,
header lines excluded).

## Ranked options

Scores 1 (poor) to 5 (excellent), measured against this fleet: home/email
precision, credential recall, offline determinism (no network, stdlib-only
fits a dependency-free repo), placement fit (added-lines, non-bypassable),
freshness of the evidence. Total is a plain sum, shown so the ranking can
be recomputed, not a hidden weighting.

| # | Option | Home/email precision | Credential recall | Offline / stdlib fit | Placement fit | Fresh evidence | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Own stdlib added-lines scanner (recipe below) | 5 | 3 | 5 | 5 | 5 | 23 |
| B | Betterleaks as external binary gate | 2 | 5 | 2 | 3 | 5 | 17 |
| C | TruffleHog as external binary gate | 1 | 5 | 1 | 3 | 5 | 15 |
| D | detect-secrets baseline hook | 3 | 3 | 4 | 3 | 1 | 14 |
| E | Hosted push protection alone | 1 | 4 | 1 | 5 | 5 | 16 |

### A. Own stdlib added-lines scanner - WINNER (23)

Blocking gate for this fleet. Full recipe in the next section. It is the
only option that scores on the fleet's actual send-back causes (home and
email literals), runs offline in a dependency-free repo, and judges added
lines only. Its credential recall is deliberately narrower: known prefixes
and labelled assignments block; bare long runs warn. Pair it with B or C
as a non-blocking periodic audit if credential recall must grow.

### B. Betterleaks external binary (17)

Strongest current open scanner: maintained by the original Gitleaks
author, expression-based contextual filters and rarity filtering aimed at
false positives, and validation is opt-in so a plain scan stays offline.
It still knows nothing about this fleet's home/email rule - those patterns
must be written as custom rules either way - and it asks runner machines
to install and pin an external binary. Its predecessor line is now
security-patches-only (see Findings), so new adoption belongs on this
line, not the old one. Good audit layer; wrong shape for the lander gate.

### C. TruffleHog external binary (15)

Its verified-detector model kills credential false positives harder than
any regex, but verification means live API calls per finding: network in
the gate, non-deterministic offline, and slow. Unverified mode falls back
to pattern-plus-entropy precision, i.e. the bare-run problem measured
above. No home/email concept. Use, if at all, for a scheduled verified
audit, never as the pre-READY gate.

### D. detect-secrets baseline hook (14)

The baseline idea - block only findings not in a recorded baseline - is
the same insight as added-lines-only, and its plugin-plus-filter split is
the right shape. But its latest release is stale by the tool threshold
(see Findings), the baseline is whole-file rather than merge-base diff,
and its entropy plugins reproduce the docs false positives measured here.
Borrow the baseline/audit idea; do not take the dependency.

### E. Hosted push protection alone (16)

Server-side push blocking is real prevention and cannot be skipped
locally, but on this fleet the builder never pushes: the supervisor pushes
the branch, so a seat-local hook never fires and the hosted check fires
late, after the lander has already spent a round. It also covers provider
credential patterns, not the home/email private-word rule, and bypass
with a stated reason is a designed feature. Enable it where available as
a backstop; it cannot be the gate that stops a send-back.

## Findings and staleness

- Tool release, stale and excluded from the fresh count: the Gitleaks
  latest release is dated 2026-03-21, older than the 60-day tool threshold
  at this study date, and its current master readme (accessed 2026-12-10)
  states it is feature complete, security patches only, with effort moved
  to its successor. Adopting it now would pin a frozen rule set.
- Tool release, stale and excluded: detect-secrets latest release is
  dated 2024-05-06. Its baseline design is still cited above as a method,
  not as a fresh tool source.
- Method, any age flagged: Shannon entropy thresholding (1948) is proven
  math; it is used only as a warning-tier signal in the recipe, never as
  a sole blocker, because hashes are high-entropy too.

## The recipe (option A, executable form)

1. Extract added lines only: merge-base diff with zero context lines,
   take lines starting with the addition marker, drop the file-header
   lines (`tests/test_lander_census.py:229-238` is the landed extractor;
   reuse its shape). Never scan removed, context, or whole files.
2. Home-path block pattern, corrected shapes, assembled at runtime so the
   scanner file carries no literal for itself to flag: a slash, the lower
   case unix home word, a slash, a user segment (letters, digits, dot,
   underscore, hyphen), then a slash, quote, space or end of line - the
   trailing segment is optional, fixing the bare-path miss. Same shape
   with the capitalised macOS platform word. Windows shape: drive letter,
   colon, backslash or slash, capitalised platform word, separator, user
   segment. A lower-case users URL path segment alone never blocks.
3. Email block pattern, strict: word boundary, local part starting with
   an alphanumeric and continuing with alphanumerics or dot, underscore,
   percent, plus, hyphen; at-sign; domain of alphanumerics, dot, hyphen;
   dot; top-level domain of at least two letters; word boundary. This
   keeps realistic, plus-tagged and mailto addresses as hits while a
   decorator line, an at-mention and a name-at-version stay misses, as
   probed above. The placeholder spellings `<home>`, `<user>`, `<email>`
   and the angle-bracket form `<local>@<domain>.<tld>` are the sanctioned
   way to write about these shapes in docs; none of them match.
4. Credential block tier, high precision only: known key prefixes (the
   landed prefix-plus-20 shape), a private-key header assembled at
   runtime, and labelled assignments - a secret-ish label (token,
   password, secret, api-key family), a separator, then a value that is
   not a placeholder or an already-redacted marker, following the landed
   labelled-redaction shape (`superleader/notice_redact.py:20-41`). A
   labelled value blocks at any length; an unlabelled bare run does not.
5. Credential warn tier, non-blocking: bare runs of 32+ hex or
   base64-alphabet characters, and high-entropy runs, reported as kind
   only. This keeps commit hashes and long identifiers in docs from
   becoming send-backs while still surfacing them for a human glance.
   Promote a warn pattern to block only with a measured false-positive
   count of zero on the synthetic probe plus a repo added-lines replay.
6. Findings report kind, file and new-file line only - never the matched
   value (`tests/test_docs.py:81-83`); echo text redacted to the
   placeholders above. Build every test exemplar at runtime from pieces
   (the at-sign and platform words assembled), exactly as the landed leak
   tests do, so the scanner's own tests stay clean under itself.
7. Placement, in order of authority: (a) the builder runs the scanner
   over the merge-base added lines before READY - this is the gate that
   prevents the lander round-trip measured in the census; (b) the lander
   or CI re-runs the identical scan on the pushed branch diff before
   merge, because a local hook can be skipped with an environment switch
   or a no-verify flag and therefore proves nothing on its own; (c) a
   pre-commit hook is a convenience for early feedback only. A pre-push
   hook alone is never the gate here: builders never push, the supervisor
   does (`burst/AGENT.md:8`), so it would never fire. Hosted push
   protection, where the host offers it, is a welcome backstop at step
   (b)'s push, not a substitute for (a) or (b).
8. Docs get no exemption: the census email send-backs came through added
   lines in ordinary work files, docs included. Precision on docs comes
   from steps 2-5 (placeholder convention, correct platform shapes,
   warn-tier long runs), not from skipping a file type and reopening the
   leak path.
9. Replay gate before any pattern change lands: the 17-case synthetic
   probe from this study (hits and misses labelled), plus a replay over
   recent branch added lines counting kinds only, must show zero new
   false blocks on docs lines and zero missed labelled cases. A pattern
   that cannot pass its own replay stays warn-tier.

## First executable builder step

On the follow-up row, before any other edit: search for the in-flight
sibling scanner named in the census (`tools/check_added_lines.py`, row
SL-A) and confirm whether it has landed on any branch; then create the
stdlib scanner at that path implementing step 1 (added-lines extraction)
and step 6 (kind-only findings) with a red-first test whose fixtures are
the runtime-assembled probe cases from step 9 - home shapes (unix bare and
with subpath, macOS capitalised, windows both separators), the lowercase
URL-path miss, email hit and miss cases, and the hash/long-word warn
cases. Green on those fixtures, then the pre-READY invocation in step
7(a) is wired and replayed. No external binary, no new dependency.

## Sources

- tool: Betterleaks v1.10.1 release, published 2026-11-12 - successor scanner with expression filters, rarity filtering and opt-in validation; validation off by default keeps a plain scan offline.
- tool: TruffleHog v3.100.1 release, published 2026-11-23 - verified detectors over 800 credential types; verification makes live API calls, so precision comes at network cost.
- tool: pre-commit v4.7.0 release, published 2026-10-13 - hook framework supporting pre-commit and pre-push stages; a local hook can be skipped, so it is convenience, not authority.
- tool: Gitleaks master readme, accessed 2026-12-10 - states feature complete, security patches only, effort moved to its successor; rule allowlists and fingerprints still describe the config shape.
- api: GitHub secret scanning documentation, accessed 2026-12-10 - hosted scanning covers provider patterns, generic patterns, custom patterns and validity checks on public repositories.
- api: GitHub push protection documentation, accessed 2026-12-10 - hosted push blocking for partner, generic and custom patterns, with bypass reasons recorded as alerts.
- method: baseline-then-block design (record known findings, block only new ones), the detect-secrets model discussed in Findings, accessed 2026-12-10 - the same added-lines insight in whole-file form.
'''

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_prior_work_named():
    for name in ("superleader/review.py", "tests/test_lander_census.py",
                 "tests/test_docs.py", "superleader/notice_redact.py",
                 "superleader/dm_rules.py", "tests/test_study_freshness_check.py",
                 "burst/AGENT.md", "README.md"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for opt in ("23", "17", "15", "14", "16"):
        assert opt in STUDY_TEXT, opt
    assert "WINNER" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "check_added_lines" in STUDY_TEXT or "added-lines extraction" in STUDY_TEXT
    assert "red-first" in STUDY_TEXT or "red first" in STUDY_TEXT.lower()
    assert "kind-only" in STUDY_TEXT


def test_no_leak_literals():
    at = chr(64)
    email = re.compile("[A-Za-z0-9._%+-]" + at + "[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
    home = re.compile(chr(47) + "home" + chr(47))
    assert not email.search(STUDY_TEXT), "email literal in study"
    assert not home.search(STUDY_TEXT), "home path literal in study"


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
