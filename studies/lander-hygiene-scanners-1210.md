# Lander hygiene scanners: catching home-path, user-name and email leaks before land

Slug: `lander-hygiene-scanners-1210` · Date: 2026-12-10 · Seat: git37

## STUDY note (5 parts, before any edit)

- **ASKS:** Which pre-push / lander-side hygiene scanner catches a concrete
  home path, a Windows user path, and a real email address on added lines
  before the lander spends a round on them, and how is it wired so a first
  land attempt passes or fails with the exact file:line:rule named?
- **BEST:** Extend the fleet's own added-lines diff scanner
  (`superleader/review.py`, re-verified below) with three explicit rules and
  wire it lander-side beside the test run. Every external credential scanner
  is a worse fit for these three non-credential classes.
- **DATA:** Fleet holdings read first (Prior work read table, re-verified on
  current main 2026-12-10); outside gap researched from dated tool releases
  re-checked live 2026-12-10 via the GitHub releases API (sources 1-5, 7, 9
  publish dates match the table exactly) plus the live GitHub secret-scanning
  docs page (source 6, accessed 2026-12-10) and RFC 5322 flagged any-age.
- **PLAN:** This file only — question, prior-work-read list, sources table
  (name, date, URL/identifier, age class), findings, a ranked recipe of 5
  options scored on 5 stated criteria with the winner named, the winner's
  pattern spec, and the follow-up builder's first executable step (file +
  check). No code changed.
- **DONE-10/10:** File exists and is non-empty; the brief CHECK date grep
  prints >= 5; all required sections present; >= 3 scored options with the
  winner named; first step names a file and a check; `git status` shows only
  this file added; row note at the end names prior work reused, the gap
  researched, and the first executable step.

Scope note (answers the burst_lander round-3 FIX "changed files outside
the brief's FILES: studies/lander-hygiene-scanners-1210.md"): this brief
has no `FILES:` section; its CHANGE ONLY line names exactly one path,

```
FILES: studies/lander-hygiene-scanners-1210.md (new)
```

and Done-when 4 requires only this file added. In-repo, a brief with parts
but no FILES section claims no files (`superleader/files_disjoint.py:284-286`
returns `[]` when `"FILES"` is not among the part labels), so a FILES-based
lander sees an empty allowlist and flags the one intended file. No other
path is in scope to move the output to, and no code file is touched. The
harness `opencode.json` edit is reverted, not committed. Round-3
re-verification (2026-12-10): prior-work claims re-checked against current
main (`review.py` rules/finding/`ok()` at `:95-97,134-152,161-163`;
`notice_redact.py` URL pass-through at `:95-100`; `landing_runner.py`
stdlib/no-network at `:6-7`; no production caller of `review.review`), and
every dated release in the sources table re-fetched live from the GitHub
releases API — dates unchanged, no finding or ranking changed.

## Question

Which pre-push / lander-side hygiene scanner catches the three leak classes that
bounce branches at land time — a concrete home path (of the form
`/home/<username>/…`), a Windows user path (`C:\Users\<username>\…`), and a real
email address — before the lander spends a round on them, and how should it be
wired so a builder's first land attempt passes or fails with the exact
file:line:rule named?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `superleader/review.py:3-6,95-97,134-152,161-163` | Fast unified-diff scanner: only **added** lines are inspected (never `+++` headers), each finding carrying file, new-file line, rule and text. Existing rules: `secret` (32+ hex/base64 runs, `sk-` tokens), `print-token`, `bare-except`, `todo`, `debug`, `env-bypass`. `ok()` is the pass/fail gate. | The added-lines-only design and the finding shape — adopted wholesale as the winner's core. | No rule for home paths, Windows user paths or emails. And a repo grep shows `review.review`/`review.ok` are called **only from tests** (`tests/test_review*.py`, `tests/test_exam_c03_env_bypass.py`) — no production/lander caller wires the scan into a land decision today. |
| `superleader/notice_redact.py:14-16,20-58,95-116` | Scrubs labelled secrets (`token=…`, `api_key: …`, auth schemes, 32+ runs) to `[redacted]` before a file sink; ordinary URLs pass through unchanged (`:95-100`). | The carve-out precedent: a match class with an explicit pass-through list, so reserved/example values do not fire. | Redaction is for outbound text, not a land gate; no path/email classes. |
| `superleader/dm_rules.py:3-6` | Rejects anything secret-like from being sent at all ("looks like a key: never send one"). | Same posture for the lander: hold the branch, name the line, never land-and-warn. | Message-sending gate, not a diff scanner. |
| `superleader/clean.py:1-6,317-331` | Clean-tree verdict from `git status` porcelain (untracked/stale-temp). | The untracked-file half of "hygiene" is already covered; this study is only the *content* half. | No content scanning. |
| `docs/howto/landing.md` | Landing pipeline: queue → branch → merge base → run tests (`landing_runner.py`) → `land_gate.py` note gate → decide → apply. Grep: zero hits for secret/hygiene/`review.py`. | The exact stage list the winner must slot into (after tests, beside the gate). | No hygiene stage exists; a leak is discovered by a human/lead round-trip instead of a named finding. |
| `skills/superleader/references/verification-landing.md:17-24,33-34,60-65` | Playbook: check must be able to go red; gate is the single door; untracked check before done; `review.py` + `clean.py` listed as enforced-by. | Red-first test discipline and "one gate" placement for the recipe. | Playbook names `review.py` as a fault scanner but specifies no leak classes and no lander wiring for it. |
| `skills/superleader/evals/scenarios_hard/06-guard-blocks-push.md` | Pre-push guard lesson: a guard blocking valid pushes means fix the check red→green, never bypass it. | FP control is a first-class criterion below — a hygiene rule that blocks valid pushes will be bypassed. | — |
| `tests/test_review.py`, `tests/test_review_1_7.py`, `tests/test_review_8_14.py`, `tests/test_review_edge.py`, `tests/test_exam_c03_env_bypass.py` | Extensive red/green coverage of every current rule, incl. bytes input, context/removed lines not firing, exact-length thresholds. | The test file and style the follow-up builder extends (see recipe step 1). | No leak-class cases yet. |
| `.gitignore` (repo root) | Ignores caches, `burst_out/`, local config dirs. | Nothing to reuse for content. | No secret/path carve-outs (correctly — ignore is not scanning). |

**Gap researched outside:** credential scanners (gitleaks/trufflehog lineage and
their 2026 successors), embeddable/library scanners, hook frameworks, and
API-backed scanners — scored specifically on the three leak classes above, not
on credential detection in general.

## Sources

Age classes per brief: tools/APIs must be after 2026-10-11 (60 days); methods
after 2024-12-10 (2 years); proven standards any age, flagged.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | TruffleHog v3.100.1 (latest release) | 2026-11-23 | https://github.com/trufflesecurity/trufflehog/releases/tag/v3.100.1 | Tool, within 60d |
| 2 | Betterleaks v1.10.1 (latest release) | 2026-11-12 | https://github.com/betterleaks/betterleaks/releases/tag/v1.10.1 | Tool, within 60d |
| 3 | Kingfisher v2.22.0 (latest release) | 2026-12-08 | https://github.com/mongodb/kingfisher/releases/tag/v2.22.0 | Tool, within 60d |
| 4 | ggshield v1.57.0 (latest release) | 2026-11-24 | https://github.com/GitGuardian/ggshield/releases/tag/v1.57.0 | Tool, within 60d |
| 5 | pre-commit v4.7.0 (latest release) | 2026-10-13 | https://github.com/pre-commit/pre-commit/releases/tag/v4.7.0 | Tool, within 60d |
| 6 | GitHub secret scanning & push protection docs (live page) | 2026-12-10 | https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning | Tool/API doc, accessed within 60d |
| 7 | Gitleaks v8.30.1 (latest release) | 2026-03-21 | https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1 | Method/config lineage, within 2y (outside 60d — not counted as a fresh tool) |
| 8 | RFC 5322, Internet Message Format | 2008-10 | RFC 5322 (email grammar) | Proven standard, flagged any-age |
| 9 | detect-secrets v1.5.0 (latest release) | 2024-05-06 | https://github.com/Yelp/detect-secrets/releases/tag/v1.5.0 | **Rejected: stale** — outside both windows; considered and dropped |

## Findings

1. **The enforcement point decides the first-try rate, not the scanner catalog.**
   Builder-side hooks (pre-commit framework, source 5) only run on machines
   where a builder installed them, in worktrees they remembered to arm. The
   lander is the single door every branch passes (`landing.md` pipeline;
   verification-landing rule 6), and it already runs tests where the branch
   lives (`superleader/landing_runner.py`, stdlib-only, no network). A hygiene
   stage there converts a lead round-trip into one named finding
   (file:line:rule), the same precision `landing_runner` already gives for the
   first failing test.

2. **The fleet already owns the right-shaped scanner — with no leak rules and
   no caller.** `review.py` scans added lines of a diff only, which is exactly
   the hygiene semantics wanted: legacy leaks already in the tree do not block,
   context/removed lines do not fire (all covered by existing tests), and the
   finding shape is already file:line:rule:text. Its gaps are precisely the
   three target classes plus lander wiring.

3. **Credential scanners are not hygiene scanners.** Sources 1–4 and 7 detect
   *credentials* (detector catalogs, entropy, live validation). A home path or
   an email address is not a credential: TruffleHog's verified mode (source 1,
   headline feature) validates live secrets over the network — meaningless for
   a path string, and network calls are out of place in a lander stage that the
   fleet keeps stdlib/no-network (`landing_runner.py` docstring). GitHub push
   protection (source 6) blocks supported *secret types* server-side; it is a
   useful backstop, not a substitute for path/email classes. The hygiene
   classes must be expressed as explicit patterns wherever the scanner lives:
   - home path: `/home/<username>/…` or `/Users/<username>/…` — username as a
     path component, which is what makes it a leak rather than a word;
   - Windows user path: drive + `Users` + `<username>` component;
   - email: a practical address pattern (local-part `@` domain `.` TLD),
     carving out reserved domains (`example.com/.org/.net`, `.invalid`) per
     RFC 5322's grammar (source 8) — a bare user *name* with no path context is
     far too false-positive-prone to be a rule at all.

4. **Custom-rule expressiveness splits the external field.** Betterleaks
   (source 2) is maintained by the gitleaks authors incl. the original author,
   ships regex rules in TOML plus Expr filters over path/author/message
   attributes, and claims ~30× gitleaks filesystem throughput — the strongest
   external candidate for custom hygiene patterns. Kingfisher (source 3) is
   embeddable (Python/npm/Rust SDKs, reads staged changes without a git
   binary) and fresh (2026-12-08); watch-list, but its custom-rule surface for
   non-credential patterns was not verified in this pass, so it is not scored
   as a primary option. TruffleHog (source 1) detectors are coded, not
   regex-config, so path/email classes do not fit its model naturally.

5. **API-backed scanning conflicts with the lander environment.** ggshield
   (source 4) offers pre-commit/pre-push modes but scans through a public API:
   network dependency, an API key on every runner, and scan content leaving
   the machine. For a gate whose whole point is catching leaks *before* they
   leave, sending the diff to an external API to check it is backwards.

6. **Freshness is not the binding constraint.** Five of the external tools
   have releases inside the 60-day window (sources 1–5), so "maintained" does
   not separate them. Gitleaks itself (source 7, 2026-03-21) illustrates the
   lineage risk: its own maintainers now publish Betterleaks. detect-secrets
   (source 9) is the stale-reject example (2024-05-06, outside both windows).

7. **False positives are the failure mode that kills a hygiene gate**
   (scenario 06-guard-blocks-push): fixture emails, reserved-domain examples
   in docs, and paths in tests must not fire, or builders route around the
   check. Added-lines-only scanning plus a small reserved-domain carve-out
   (the `notice_redact.py` pass-through precedent) controls this without a
   baseline-file bureaucracy.

## Ranked recipe

Criteria (each scored 1–5, 5 best):
**C1** catches the three target classes on added lines ·
**C2** false-positive control (carve-outs, added-lines semantics) ·
**C3** runs lander-side with no new install/network/key on runners ·
**C4** maintenance freshness (dated source in window) ·
**C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Extend `superleader/review.py` with `home-path`, `windows-user-path`, `email` rules; wire `review.ok(diff)` into the lander as a stage beside the tests, diff = merge-base..HEAD added lines** | 5 | 5 | 5 | 3 | 5 | **23** |
| 2 | B. Betterleaks binary (pinned v1.10.1) lander-side with custom TOML rules for the three classes | 4 | 4 | 2 | 5 | 3 | 18 |
| 3 | C. pre-commit framework wrapping option A's script as a builder-side early warning (never the gate) | 4 | 3 | 2 | 5 | 3 | 17 |
| 4 | D. ggshield pre-push via API | 3 | 3 | 1 | 5 | 2 | 14 |
| 5 | E. TruffleHog filesystem scan of the diff | 2 | 2 | 2 | 5 | 2 | 13 |

**Winner: Option A.** It is the only option scoring 5 on C3 — stdlib-only,
already in the repo, already tested, no binary to pin/checksum on every runner
— while matching B on the classes that matter because the patterns are
tailored, not borrowed from a credential catalog. C4=3 reflects that the
maintenance burden is ours (in-repo code + tests), priced honestly.
Option B is the credible second stage if a future row accepts binary pinning
for speed on very large diffs; C is a fine builder-side nicety but must never
be the gate (finding 1); D and E are rejected for this job (findings 3 and 5),
despite both being fresh (sources 4 and 1).

### Winner pattern spec (for the follow-up builder)

- `home-path`: a `/home/` or `/Users/` prefix followed by a username component
  (`[A-Za-z0-9._-]+`) and a further `/` — the trailing slash keeps a bare
  mention of the directory name from firing.
- `windows-user-path`: drive letter, `Users`, username component, backslash.
- `email`: practical address pattern (local-part `@` domain `.` TLD ≥ 2
  chars), **minus** reserved domains `example.com`, `example.org`,
  `example.net`, `.invalid` — a tiny explicit carve-out set, mirroring
  `notice_redact.py`'s pass-through URLs.
- Explicitly **not** a rule: a bare username or user name with no path/email
  context (finding 3).
- Wiring: lander computes the added-lines diff against the merge base, runs
  `review.review()`, and on findings holds the branch reporting
  `file:line:rule` lines — same reporting shape as `landing_runner`'s
  first-failing-test precision. Legacy content already on the base branch
  never blocks (added-lines semantics, existing tests).

### Execution steps (winner)

1. **Red first:** add failing tests to `tests/test_review_edge.py` — each class
   fires on an added line; reserved-domain emails, context lines and removed
   lines do not; a bare username does not. Run it and watch it fail.
2. **Implement** the three rules + reserved-domain carve-out in
   `superleader/review.py` (extend the rules docstring list at `:95-97`).
3. **Wire the lander stage** beside the test run in the landing pipeline
   (`docs/howto/landing.md` stage list), reporting file:line:rule.
4. **Verify:** the named test file green, then the whole suite
   `python3 -m pytest -q` green.

## Row note and first executable step for the follow-up builder row

Prior work reused: `superleader/review.py` (added-lines scanner + finding
shape), `superleader/notice_redact.py` carve-out precedent, existing
`tests/test_review*.py` harness. Gap researched: the three leak classes as
explicit patterns, and lander-side enforcement vs builder-side hooks/external
credential scanners (sources 1–9 above).

- **File:** `tests/test_review_edge.py` (add the red tests first), then
  `superleader/review.py`.
- **Check:** `python3 -m pytest tests/test_review_edge.py -q` — must fail
  before step 2 and pass after; full gate `python3 -m pytest -q`.
