# Secret-scan trigger patterns: which added lines actually bounce at land time

Slug: `secret-scan-patterns-1210` · Date: 2026-12-11 · Seat: git23 · Row: `t_261210235722debfb7`

## STUDY note (5 parts, before any edit)

- **ASKS:** Which concrete trigger patterns in added lines cause the
  secret/email/home-path FIX class at land time, where do the current
  patterns miss or false-fire, and what ranked pre-push grep rules should a
  seat run before READY so the lander never spends a round on it?
- **BEST:** Run the seat's own added-lines grep before READY with the
  corrected pattern shapes below — strict email first (the volume ground),
  then home-path shapes from `tests/test_docs.py:86-87` (not the census
  shapes, which miss 3 of 4 home forms), then labelled-secret block rules,
  with bare long runs as warn-only. No external binary.
- **DATA:** Fleet censuses measured 2026-12-10 (172 examined: leak-email 14
  primary / 15 flagged, leak-home-or-user 1 / 2; rerun 182 examined:
  leak-email 17, leak-home/user 1, 0 both); the pattern-precision probe
  embedded in `tests/test_added_lines_secret_scanning.py` (commit
  `20a1ef4`, row `t_261210143858cf160c`, 2026-12-10); this study's own
  re-probe run 2026-12-11 in this clone (method and counts in Findings).
  External release dates are the predecessor studies' dates re-verified
  live 2026-12-10, cited in Sources.
- **PLAN:** This file only — question, prior-work-read list, evidence
  table (artifact + at-time, never invented numbers), dated Sources table
  (>= 5 in-threshold), trigger-pattern findings, a ranked grep recipe for
  seats (first rule = do first), and the follow-up builder's first
  executable step (file + check). No code changed.
- **DONE-10/10:** File exists and is non-empty; the brief CHECK date grep
  prints >= 5; required sections present; ranked recipe with the first
  rule named; first step names a file and a check; `git status` shows
  only this file added.

Stand-down check (Done-when 0): `studies/secret-scan-patterns-1210.md`
did not exist in this clone at study start (checked 2026-12-11); no other
landed file holds this slug.

## Question

When the lander bounces a branch for a secret/email/home-path FIX, which
exact added-line shapes fired it, which shapes do the fleet's current
patterns miss or false-fire on, and which pre-READY grep rules — in what
order — stop the next round cheapest?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/lander-hygiene-scanners-1210.md` (slug `lander-hygiene-scanners-1210`, seat git37, 2026-12-10) — **nearest predecessor; cite, do not reuse the slug** | Ranked the scanner options and picked extending `superleader/review.py` lander-side (23/25). Defines the three leak classes and a winner pattern spec. | Its verdict, its freshness discipline, and its dated sources (re-cited below). | Its home-path spec requires a further `/` after the user name (`:192-194`) — the precision probe below proves that shape misses bare and capitalised paths. It names the classes but never catalogues hit/miss trigger shapes per pattern. |
| `tests/test_added_lines_secret_scanning.py` (landed 2026-12-10, commit `20a1ef4`, row `t_261210143858cf160c`) | Embeds the added-lines secret-scanning study as a READY-PATCH (test-only delivery, one `xfail(strict=True)` pin; the `studies/` file itself is not on main in this clone). Contains the 17-case synthetic probe, the whole-file counterfactual, and the executable recipe. | The probe design and labelled cases — re-run this round (Findings) instead of copied on trust. | Pattern precision only; it does not rank seat-side grep rules by measured FIX prevalence. |
| `tests/test_lander_fix_taxonomy.py` (census rerun 2026-12-10 twice byte-identical, 182 examined, 43 named) | Counts the FIX grounds: files-outside-FILES 19, leak-email 17, empty-diff 5, leak-home/user 1, other 1; flags email=17, home/user=1, both=0. | The prevalence order that ranks the grep recipe below (email before home). | Counts grounds, not trigger shapes inside a ground. |
| `tests/test_lander_census.py:128-134,229-238,421-437` | The landed census home/email regexes and the merge-base zero-context added-lines extractor; runtime-assembled fixtures. | The extractor shape (reuse verbatim) and the email regex (probed exact). | Its home regex is the false-fire/miss shape measured below. |
| `tests/test_docs.py:78-110` | Docs-slice leak detector with the correct capitalised platform shapes, single separator either way, no trailing segment required; runtime-assembled exemplars; findings name kinds only. | The corrected home shapes — adopted wholesale in the recipe. | Docs-slice scope only; not wired as a seat pre-READY rule. |
| `superleader/review.py:13-17,95-97,123-152,161-163` | The only landed production added-lines scan: `secret` rule = 32+ hex run, 32+ base64-alphabet run, known-prefix-plus-20 run, added lines only. Documented rules carry no home/email class. | The credential patterns to tier (block vs warn) below. | Bare-run blocking false-fires on hashes and long words (measured below); no home/email rules; called only from tests. |
| `superleader/notice_redact.py:20-58,133` | Labelled-secret redaction: secret-ish label plus separator plus value blocks at any length. | The labelled-assignment block tier shape. | Redaction for outbound text, not a land gate. |
| `superleader/dm_rules.py:16,32,105` | Message gate with the same three bare key patterns; refusal wording "looks like a key: never send one". | Same posture: hold the branch, name the kind, never echo the value. | Message gate, not a diff scanner. |
| `studies/git29-push-failure-taxonomy-refresh-1210.md` (2026-12-10) | Server push-protection refusal (secret push-protection block) classed P2b: fix content, never bypass, no identical retry. | Why the seat grep must run before push: the hosted check fires late and only covers credential types. | Push failures, not pattern shapes. |

**Gap researched here:** the per-shape trigger catalogue — for each pattern
class, which concrete added-line shapes hit, which miss (false negatives),
and which false-fire (false positives) — measured on labelled synthetic
cases plus the fleet censuses, then ordered into seat grep rules by
prevalence. The hygiene study settled *where* the scanner lives; this
study settles *what each pattern must match*.

## Evidence table (artifact + at-time; kinds only, never matched values)

| # | Artifact | At-time | What it shows |
|---|---|---|---|
| E1 | Census embedded in `tests/test_added_lines_secret_scanning.py:118-120` (`tests/test_lander_census.py:421-437`) | measured 2026-12-10, 172 examined | leak-email 14 primary / 15 flagged; leak-home-or-user 1 primary / 2 flagged; overlap 1 of 15 |
| E2 | Census rerun in `tests/test_lander_fix_taxonomy.py:89-92`, twice byte-identical | 2026-12-10, 182 examined, 43 named | leak-email 17 (40% of named), leak-home/user 1, both=0; ranking stable across the 193-ref original run (14/15 email, 1/2 home) |
| E3 | 17-case synthetic probe, `tests/test_added_lines_secret_scanning.py:125-156` | run 2026-12-10 | census home pattern: 1 hit, 3 misses, 1 false positive; bare credential patterns fire on a 40-char hash and on a 32+ word concatenation |
| E4 | This study's re-probe (this clone, `HOME_RE`/`EMAIL_RE` shapes from `tests/test_lander_census.py:128-134` vs docs shapes from `tests/test_docs.py:86-87`, labelled synthetic lines) | run 2026-12-11 | home: census 1 hit / 3 miss / 1 false-fire on 7 cases; docs shapes correct on all 7. email strict pattern: 3 hits / 3 misses, all as wanted, on 6 cases. bare 32+ patterns fire on the hash (both run patterns) and the word concatenation (base64 pattern) |
| E5 | Whole-file counterfactual, `tests/test_added_lines_secret_scanning.py:158-169` | measured 2026-12-10, 500 files / 111916 lines | whole-tree scan: 19 email matches, 27 credential matches over 29 files, concentrated in scanner tests/landing code/demo material — whole-file blocking would bounce the scanner's own fixtures |
| E6 | Landed scan semantics, `superleader/review.py:123-152` | on main 2026-12-10 (`2804a73`) | added lines only, file headers skipped, finding = file:line:rule:text; rules docstring carries no home/email class |

## Sources

Age classes per brief: tools/APIs after 2026-10-12 (60 days before the
2026-12-11 study date); methods after 2024-12-11 (2 years); proven
standards any age, flagged. Release dates are as re-verified live
2026-12-10 in the predecessor studies (hygiene-scanners sources 1-9;
taxonomy sources 4-7 re-fetched the same day).

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Betterleaks v1.10.1 (latest release) | 2026-11-12 | https://github.com/betterleaks/betterleaks/releases/tag/v1.10.1 | Tool, within 60d |
| 2 | TruffleHog v3.100.1 (latest release) | 2026-11-23 | https://github.com/trufflesecurity/trufflehog/releases/tag/v3.100.1 | Tool, within 60d |
| 3 | Kingfisher v2.22.0 (latest release) | 2026-12-08 | https://github.com/mongodb/kingfisher/releases/tag/v2.22.0 | Tool, within 60d |
| 4 | ggshield v1.57.0 (latest release) | 2026-11-24 | https://github.com/GitGuardian/ggshield/releases/tag/v1.57.0 | Tool, within 60d |
| 5 | pre-commit v4.7.0 (latest release) | 2026-10-13 | https://github.com/pre-commit/pre-commit/releases/tag/v4.7.0 | Tool, within 60d |
| 6 | GitHub secret scanning and push protection docs (live page) | 2026-12-10 | https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning | Tool/API doc, accessed within 60d |
| 7 | Gitleaks v8.30.1 (latest release) | 2026-03-21 | https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1 | Method lineage, within 2y (outside 60d — not counted fresh) |
| 8 | RFC 5322, Internet Message Format (email grammar; reserved-domain basis) | 2008-10 | RFC 5322 | Proven standard, flagged any-age |
| 9 | Shannon entropy thresholding ("A Mathematical Theory of Communication") | 1948 | proven math, flagged in the embedded study (`tests/test_added_lines_secret_scanning.py:245-247`) | Proven math, any age — warn-tier signal only, never a sole blocker |

## Findings

1. **Email is the volume trigger; home-path is rare but the pattern is
   wrong.** Census-now (E2): 17 email-flagged branches against 1
   home/user-flagged, 0 both. A seat grep ordered by prevalence therefore
   checks email first. But the shipped home pattern misses most home
   shapes (Finding 2), so the rare class is also the least covered — the
   two facts point to opposite fixes: run email first, *fix* home first.

2. **The census home pattern fires on exactly 1 of 4 real home shapes and
   false-fires on URLs (E3, reproduced E4).** Labelled probe, census
   pattern vs wanted:

   | Added-line shape | Census pattern | Docs-slice shapes (`tests/test_docs.py:86-87`) | Wanted |
   |---|---|---|---|
   | unix home word + user segment + subpath | hit | hit | hit |
   | unix home word + user segment, bare (no trailing segment) | **miss** | hit | hit |
   | capitalised macOS platform word + user segment + subpath | **miss** | hit | hit |
   | windows drive path, either separator style | **miss** | hit | hit |
   | lowercase users URL path segment in a doc | **false-fire** | miss | miss |
   | topic words only, no path shape | miss | miss | miss |

   Root cause (E3): the census pattern spells the platform word in lower
   case and requires a trailing segment after the user name. The
   hygiene study's winner spec (`:192-194`) carries the same
   trailing-slash requirement, so adopting it verbatim would ship the
   bare-path miss. The correct shapes already exist in-repo
   (`tests/test_docs.py:86-87`): capitalised platform word, either
   separator, no trailing segment required. Reuse those, not the census
   shapes — this is the one pattern change this study asks for.

3. **The strict email pattern is already exact on the probe (E4).**
   Word-boundary, local part starting alphanumeric and continuing with
   alphanumerics or dot/underscore/percent/plus/hyphen, domain, dot, TLD
   of at least two letters: realistic, plus-tagged and mailto forms hit;
   a decorator line, an at-mention and a name-at-version miss — all as
   wanted (3/3 hits, 3/3 misses). No pattern change needed; the FIX
   driver is seats committing realistic addresses as literals instead of
   runtime-assembled fixtures (taxonomy ground G2). Placeholder
   spellings in angle brackets (written here in words: local-part,
   at-sign, domain, dot, tld, each inside brackets) never match and are
   the sanctioned way to write *about* the shape.

4. **Bare long runs are not secrets — tier them, do not block on them
   (E3, E4).** The landed `secret` patterns (`superleader/review.py:13-17`)
   fire on a 40-character commit hash (hex and base64 patterns) and on a
   32+ concatenation of ordinary words (base64 pattern). Bare length is
   not secret-ness. Block tier = known key prefixes, a runtime-assembled
   private-key header, and labelled assignments (label, separator, value;
   the `superleader/notice_redact.py:20-41` shape) — a labelled value
   blocks at any length. Bare 32+ hex/base64 runs and high-entropy runs
   stay warn-tier, kind only; promote a warn pattern to block only after
   a measured zero false-block count on the probe plus a branch replay.

5. **Scope is the precision mechanism, not an optional tightening (E5,
   E6).** Added-lines-only against the merge base, zero context, file
   headers dropped (`tests/test_lander_census.py:229-238` extractor
   shape): legacy leaks already in the tree, removed lines and context
   lines never fire. The whole-file counterfactual (E5) shows the
   alternative: 19 email and 27 credential matches over 29 files of
   scanner tests, landing code and demo material — a whole-file gate
   bounces the scanner's own fixtures. Docs get no exemption; precision
   on docs comes from Findings 2-4 (correct shapes, placeholders,
   warn-tier runs), not from skipping a file type.

6. **Findings must name kind, file and line — never the matched value**
   (`tests/test_docs.py:81-83` precedent). Test exemplars are assembled
   at runtime from pieces (at-sign and platform words joined), so a
   scanner's own tests stay clean under itself. A FIX that echoes the
   secret repeats the leak in the board note.

7. **Placement is decided by who pushes.** Builders never push; the
   supervisor does, so a seat-local pre-push hook alone never fires as
   the gate (embedded study step 7). The seat-side gate that prevents
   the lander round-trip is a pre-READY grep over the merge-base added
   lines; the lander re-runs the identical scan on the pushed diff
   before merge; hosted push protection (source 6) is a backstop, not
   the gate, and its bypass path makes it non-authoritative anyway.

## Ranked recipe: pre-push grep rules for seats (first = do first)

Ordered by measured FIX prevalence (E2) discounted by pattern readiness
(Finding 1). Criteria: **C1** rounds prevented (prevalence-weighted) ·
**C2** false-positive safety · **C3** seat cost (5 = one grep, no install)
· **C4** pattern readiness today (5 = probed exact in-repo).

| Rank | Rule (run on merge-base added lines only, before READY) | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Email grep, strict pattern** (word boundary; alnum-start local part; domain; dot; TLD >= 2 letters), minus reserved domains (example families, `.invalid`) per RFC 5322 (source 8). Realistic/plus-tag/mailto forms block; write placeholders in angle brackets instead of literals. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Home-path grep, corrected shapes** — unix home word and capitalised macOS platform word, each followed by a user segment then slash/quote/space/end (trailing segment optional); windows drive + capitalised platform word + user segment, either separator. Lowercase users URL segments never block. Shapes from `tests/test_docs.py:86-87`, not the census pattern (Finding 2). | 3 | 4 | 5 | 4 | 16 |
| 3 | **Labelled-secret grep, block tier** — secret-ish label + separator + non-placeholder value (notice_redact shape), known key prefixes, runtime-assembled private-key header. Blocks at any length; findings name kind/file/line only. | 3 | 5 | 4 | 4 | 16 |
| 4 | **Bare-run grep, warn tier only** — 32+ hex/base64 runs and high-entropy runs reported as kind only, never a send-back. A 40-char hash fires this by design; that is a glance, not a block (Finding 4). | 2 | 5 | 5 | 5 | 17* |
| 5 | **Scope and assembly discipline** — zero-context merge-base diff, added lines only, headers dropped; every test exemplar assembled at runtime from pieces; docs scanned like code (no exemption). | 4 | 5 | 4 | 5 | 18* |

\* Rules 4-5 score on safety/readiness, not prevention; they are ranked
below the blocking rules because they prevent no round by themselves —
they keep rules 1-3 from false-firing. Execution order is 1 -> 2 -> 3
with 5 as the frame for all three and 4 as the non-blocking shadow.

**Excluded alternatives (scored in the predecessor studies, not
re-litigated):** census home shapes as-is (Finding 2: 3 misses + 1
false-fire — re-probe before any reuse); bare-run blocking (Finding 4);
whole-file scanning (E5); external credential binaries as the seat gate
(Betterleaks/TruffleHog sources 1-2 know no home/email class and ask
runners to pin a binary — hygiene study options B/E); hosted push
protection alone (Finding 7).

### Replay gate (no pattern change lands without it)

Assign hits/misses on the labelled probe in Findings 2-4 (home 7 cases,
email 6 cases, credential 3 cases), plus kinds-only replay over recent
branch added lines. A pattern ships only at zero false blocks on docs
lines and zero missed labelled cases; anything else stays warn-tier.
Re-run the census after any change: the email/home counts (E1/E2 method)
are the regression measure.

## Row note and first executable step for the follow-up builder row

Prior work reused: hygiene-scanners verdict and sources (nearest
predecessor, slug cited above), taxonomy prevalence counts, the landed
corpus probe in `tests/test_added_lines_secret_scanning.py`, the docs-slice
home shapes in `tests/test_docs.py:86-87`, the census extractor in
`tests/test_lander_census.py:229-238`. Gap researched: the per-shape
trigger catalogue (hit/miss/false-fire per pattern) and its ordering
into ranked seat grep rules, re-probed this round (E4).

- **File:** `superleader/review.py` (add `home-path`, `windows-user-path`,
  `email` rules with the Finding 2-3 shapes; tier the bare `secret` runs
  to warn) — red tests first in `tests/test_review_edge.py` with
  runtime-assembled probe cases.
- **Check:** `python3 -m pytest tests/test_review_edge.py tests/test_docs.py tests/test_lander_census.py -q`
  — must fail before the edit and pass after; full gate
  `python3 -m pytest -q`.
