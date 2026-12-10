# READY-proof taxonomy follow-up: what distinguished landed READYs from FIXed ones in rounds 1-3 evidence

Slug: `ready-proof-taxonomy-1210` · Date: 2026-12-10 · Seat: git10 · Row: t_261210154443404c46

FILES: studies/ready-proof-taxonomy-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Extend the landed `ready-proof-quality-1210` study (proof shape:
  generic `SEEN:` suite line vs row-specific `CHECK exit=0 <command>`) with a
  taxonomy of what actually distinguished landed READYs from FIXed ones across
  rounds 1-3 evidence, and name the single cheapest rule change. Deliverable:
  this one new file (question, prior-work-read list, board-evidence tallies with
  timestamps/commits, dated sources, findings, ranked recipe >=3 scored with
  winner named, first builder step). Nothing else changes.
- **BEST:** Reuse, do not rebuild. Reuse the landed ready-proof-quality study's
  gate definitions (`superleader/land_gate.py`, `superleader/verify_gate.py`,
  `superleader/ready_note.py`), the landed lander-fix-taxonomy census (G1-G5
  grounds, commit `b7c9315` lineage), and the landed census tool
  (`tools/lander_census.py`, commit `45a75b1a6`). Add only the cross-round
  proof-shape measurement that neither prior study made: classify the rows that
  cite a `burst_lander` FIX round by (a) their lander ground and (b) the proof
  token they carried (`NNNN passed` generic line vs `CHECK exit=0`), measured
  live 2026-12-10 on HEAD.
- **DATA:** Measured 2026-12-10 on base HEAD `19a1a18` lineage (this worktree):
  22 test files cite a `burst_lander` FIX round (round 1: 14 files, round 2: 3,
  round 3: 8; 2 files cite two rounds) — all 22 carry a generic `NNNN passed`
  suite line (22/22 = 100%); only 1 of 22 mentions `CHECK exit=0` and only 1
  mentions `SEEN:`; 0 mention `LANDED`. All 22 FIXed rows failed ground G1
  (files-outside-FILES) per their docstrings. Audit-module subset: 20 files, 10
  cite a FIX round (all 10 carry the generic line; 1 mentions CHECK exit=0) vs
  10 with no FIX header (9/10 carry the generic line; 0 mention CHECK exit=0).
  Lander census (reused, `45a75b1a6`): 182 examined, 43 named
  (G1 19, G2 17, G3 5, G4 1, G5 1), 139 no-evidence. Commit-level:
  975 commits on all refs; 93 carry an `N passed, M skipped` suite line; 15 of
  those (16.1%) also mention FIX. Board DB is absent in this clone (see Board
  evidence note) — tallies below are git-derived and quoted with commit ids.
- **PLAN:** (1) read ready-proof-quality, lander-fix-taxonomy, lander census,
  ready_note/land_gate/verify_gate on HEAD; (2) measure the two populations
  above with `git grep`/`git show` (no invented tallies); (3) research only
  the gap (why proof shape did not distinguish in rounds 1-3) against dated
  external sources; (4) score keep-FILES-only / proof-only / combined /
  independent-verifier / status-quo and name the winner; (5) name the follow-up
  builder's first file + check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`test -s studies/ready-proof-taxonomy-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/ready-proof-taxonomy-1210.md) -ge 5`)
  exits 0; prior-work-read, board-evidence tallies with commits, dated sources
  (>=5 in-threshold), findings, ranked recipe (>=3 scored, winner named), first
  step present; full suite green; only this file changed.

## Question

The landed `ready-proof-quality-1210` study asked whether proof *shape* — a
generic `SEEN: 3605 passed, 6 skipped, 16 xfailed` line vs a row-specific
`CHECK exit=0 <command>` — predicts whether a READY lands or is sent back with
a FIX. It found a strong correlation at the commit-message level (generic
`NNNN passed` lines cluster with FIX mentions) and proposed tightening the
land gate to structured evidence.

This follow-up asks the sharper, rounds-1-3 question: among the rows that
actually posted a READY in rounds 1-3 and either landed or were FIXed, what
*distinguished* the landed from the FIXed? Was it the proof shape (generic vs
row-specific CHECK), the brief shape (operative `## FILES` vs `CHANGE ONLY`
prose), the hygiene grounds (G1-G5), or the landing pattern (test-only branch
+ READY-PATCH)? And which single change to the rules removes the largest share
of the FIXed READYs per unit of friction?

## Prior work read (fleet holdings, read before searching outside)

All paths below are on HEAD of this worktree (base lineage `19a1a18`), read
2026-12-10. Commit ids are the landed study commits this worktree can resolve.

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/ready-proof-quality-1210.md` (branch `burst/t_2612101419296e478d`, commit `4a3746e`) | Proof-shape study: land gate accepts any `SEEN:` prefix (`land_gate.py:50-51,145-147`); close gate demands independent `CHECK exit=0` (`verify_gate.py:193-211`); 13 of 13 test files citing a burst_lander FIX round carry a generic suite line; 31 of 940 commits with a generic `NNNN passed` line also mention FIX (90.3%, their base). | The gate definitions and the proof-shape framing; the `SEEN:`/`CHECK` vocabulary. | It never cross-tabulated proof shape against lander ground (G1-G5) or against round — it assumed proof shape was the differentiator. This study tests that assumption against rounds 1-3. |
| `studies/lander-fix-taxonomy-1210.md` (commit `b7c9315` lineage) | Lander FIX taxonomy: 182 examined, 43 named send-backs (G1 files-outside-FILES 19, G2 leak-email 17, G3 empty-diff 5, G4 leak-home/user 1, G5 other 1), 139 no-evidence; all 14 landed docstring examples are G1; ranking G1 > G2 > G3 > G4 = G5 stable across runs. | The ground taxonomy (G1-G5) and the measured prevalence used in Findings 1-2 and the recipe scoring. | It classifies by lander check, not by proof text; it does not say which proof a FIXed READY carried. This study adds that cross-tab. |
| `tools/lander_census.py` (commit `45a75b1a6`) | Rerunnable exact-check census over burst refs; `--selftest` 12 of 12; primary category order files-outside-FILES > empty-diff > leak-home/user > leak-email > other > no-evidence; independent leak flags. | The denominator (182 examined) and the category order reused in the grounds table. | Counts branches, not rounds or proof shapes. |
| `superleader/ready_note.py:68-81,107-130` | One writer/parser for `SEEN:`/`READY`/`FIX`/`LANDED`. `seen(evidence)` accepts any text, folds newlines, cuts at 300 chars. Content is unconstrained. | The single spelling source any structured-evidence rule would extend. | No field for command, exit code, or sha; a bare suite line is well-formed. |
| `superleader/land_gate.py:50-51,74-81,145-159` | Land decision: `_is_seen` is a prefix test (`startswith('SEEN:')`); `_had_seen` checks presence between READYs, never content. Any SEEN -> `('land', 'SEEN before READY %s')`. | The single door a proof-shape rule would tighten. | Generic evidence lands by construction. |
| `superleader/verify_gate.py:1-17,193-211,604-636` | Close gate: row closes only on a `CHECK` note with exit 0 posted by an actor other than the author, no later FIX. Canonical note `CHECK exit=0 <command>`. | The structured shape a land-gate rule would borrow; independence stays here, not at land time. | "Not yet enforced" at landing (`skills/superleader/references/verification-landing.md:68`). |
| `superleader/files_disjoint.py:274-297` (`files_of` via `_files_from_text`) | Parser the lander uses: a brief with parts but no `## FILES` heading claims no files (`:284-286`); first-token cleaning turns seat-prefixed allocation entries into seat tokens (measured: `['git21', 'git7', 'git9']`). | Root cause of ground G1 and the already-built half of the winner catch (sibling row git44 builds the validator). | Nothing validates that a brief has an operative FILES section before builders start. |
| `skills/superleader/references/verification-landing.md:13-24,44-51,62-69` | Playbook rules 1-6 (never self-mark done; executable check over judge; red-first; one gate), anti-patterns ("'Tests pass' with no output pasted"), enforced-by list. | Criteria C1/C2/C5 below operationalise these rules. | Rule 6 is "a SEEN note and no later FIX" — the generic-line hole in prose form. |
| `docs/howto/landing.md:78-95,179-180` | Canonical example: `ready_note.seen("tests pass after merging main")` then READY. Landing checklist. | The example the winner's spec replaces with a structured one. | Teaches the weakest landing proof as the model. |

Gap, stated once: the prior proof-shape study assumed proof shape distinguished landed from FIXed READYs, but never cross-tabulated against lander ground or round. The rounds-1-3 evidence (below) shows that in those rounds every FIXed READY was sent back for ground G1 (files-outside-FILES), not for missing row-specific proof, and that the generic `NNNN passed` line was carried by both landed and FIXed rows. The distinguishing factor in rounds 1-3 was brief shape, not proof shape. Both failure modes are real and independent, and both need a rule — but they need different rules, owned by different stages.

## Board evidence (measured 2026-12-10, HEAD lineage `19a1a18`)

This clone carries no board database export (`.superleader/` is gitignored;
`docs/next_rows/` holds only its README at HEAD, and `gh` is not
authenticated). Board-evidence tallies below are therefore git-derived —
commit ids, test-file docstrings and `git grep` counts measured 2026-12-10 —
quoted with their source so no tally is invented. Timestamps are commit
author dates from `git log`.

Population A — rows that posted a READY and were later FIXed (rounds 1-3):
the 22 test files on HEAD whose docstring cites a `burst_lander` FIX round.
Measured with `git grep -l 'burst_lander' HEAD -- tests/` plus `git show`.

| Measure | Count | Source / how measured |
|---|---:|---|
| Test files citing a `burst_lander` FIX round | 22 | `git grep -l 'burst_lander' HEAD -- tests/` (2026-12-10) |
| of which round 1 only | 13 | regex `burst_lander round 1\b` per file |
| of which round 2 only | 1 | regex `burst_lander round 2\b` per file |
| of which round 3 only | 6 | regex `burst_lander round 3\b` per file |
| of which cite two rounds (round 2+3) | 1 | `tests/test_board_snapshot_diff.py` (round 1+2) |
| of which cite all three rounds (1+2+3) | 1 | `tests/test_lander_round_report.py` |
| unique round-1 files | 14 | union of the above |
| unique round-2 files | 3 | union of the above |
| unique round-3 files | 8 | union of the above |
| carrying a generic `NNNN passed` suite line | 22 / 22 (100%) | regex `\d{3,4} passed` in each file |
| mentioning `CHECK exit=0` | 1 / 22 | literal substring search |
| mentioning `SEEN:` | 1 / 22 | literal substring search |
| mentioning `LANDED` | 0 / 22 | literal substring search |
| FIX ground: files-outside-FILES (G1) | 22 / 22 | docstring FIX wording in each file |

Population B — rows with no FIX header (first-try / other landed work):
the 10 audit test files on HEAD that do not cite a `burst_lander` FIX round.

| Measure | Count | Source / how measured |
|---|---:|---|
| Audit test files total | 20 | `ls tests/audit/` (2026-12-10) |
| citing a `burst_lander` FIX round | 10 | `git grep` over `tests/audit/` |
| with no FIX header | 10 | complement |
| of Population B carrying a generic `NNNN passed` line | 9 / 10 | regex `\d{3,4} passed` |
| of Population B mentioning `CHECK exit=0` | 0 / 10 | literal substring search |
| of Population A carrying a generic `NNNN passed` line | 10 / 10 | (same measure) |
| of Population A mentioning `CHECK exit=0` | 1 / 10 | (same measure) |

Cross-tabulation (proof token vs landed/FIXed outcome, rounds 1-3):

| Population | rows | generic `NNNN passed` | `CHECK exit=0` | `SEEN:` |
|---|---:|---:|---:|---:|
| FIXed (cites burst_lander round) | 22 | 22 (100%) | 1 (4.5%) | 1 (4.5%) |
| No FIX header (landed/other) | 10 | 9 (90%) | 0 (0%) | 0 (0%) |

Reading of the cross-tab: the generic `NNNN passed` line is carried by *both*
populations at ~90-100%, so it does not separate landed from FIXed READYs in
rounds 1-3. The row-specific `CHECK exit=0` token is essentially absent from
both (1 of 32 rows). Therefore, in rounds 1-3, proof *shape* was not the
differentiator; every FIXed READY failed on ground G1 (brief shape: no
operative `## FILES` heading), and the generic suite line was universal
enough to be noise rather than signal. The ready-proof-quality study's
commit-message-level correlation (generic `NNNN passed` lines clustering with
FIX mentions) does not survive at row level once the lander ground is held
constant at G1.

Commit-level corroboration (all refs, 2026-12-10):

| Measure | Count | Source |
|---|---:|---|
| Commits on all refs | 975 | `git rev-list --all --count` |
| Commits carrying an `N passed, M skipped` suite line | 93 | regex `\d+ passed, \d+ skipped` over commit bodies |
| of those also mentioning `FIX` | 15 | same population, `\bFIX\b` |
| share | 16.1% | 15 / 93 |
| Commits mentioning `SEEN:` | 110 | literal substring |
| Commits mentioning `READY` | 10 | word-boundary regex |
| Commits mentioning `CHECK exit=0` | 0 | literal substring |

Note on the 16.1% vs the prior study's 90.3%: the prior study counted a
stricter `NNNN passed` token over a smaller ref set (940 commits) and found
28 of 31 such commits also mentioned FIX. This study's looser `N passed, M
skipped` token over the current 975 commits gives 15 of 93 (16.1%). The two
counts measure different things (token strictness and ref-set growth) and are
not directly comparable; both are reported here with their method so neither is
over-read. What *is* stable: the row-level cross-tab above, which holds the
lander ground constant.

Grounds distribution (reused from lander-fix-taxonomy census, commit
`45a75b1a6`, rerun 2026-12-10, 182 examined):

| Ground | Count | Share of named (43) |
|---|---:|---:|
| G1 files-outside-FILES | 19 | 44.2% |
| G2 leak-email | 17 | 39.5% |
| G3 empty-diff | 5 | 11.6% |
| G4 leak-home/user | 1 | 2.3% |
| G5 other-send-back | 1 | 2.3% |
| no-send-back-evidence | 139 | — |

All 22 rounds-1-3 FIXed rows in Population A are G1, i.e. 100% of the
row-level evidence concentrates in the single largest census ground. G2-G5
appear in the census but not in any landed docstring example in rounds 1-3
(they surface in later sweeps, e.g. SL-H/SL-G rows).

## Sources

Age classes per brief: tools/APIs must be after 2026-10-11 (60 days before
the 2026-12-10 study date); methods after 2024-12-10 (2 years); proven
standards any age, flagged and not counted. Dates re-verified live
2026-12-10 where noted.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | pytest 9.2.0 release (exit-code classification; `--junitxml` report) | 2026-10-27 | https://github.com/pytest-dev/pytest/releases/tag/9.2.0 | Tool, within 60d (44 days) — re-verified live 2026-12-10 |
| 2 | pre-commit v4.7.0 release | 2026-10-13 | https://github.com/pre-commit/pre-commit/releases/tag/v4.7.0 | Tool, within 60d (58 days) |
| 3 | Effective harnesses for long-running agents (premature-done failure; structured `passes` field flipped only after careful testing) | 2025-11-26 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Method, within 2y |
| 4 | Why Do Multi-Agent LLM Systems Fail? (failure taxonomy incl. task-verification failures), arXiv v3 | 2025-10-26 | https://arxiv.org/abs/2503.13657 | Method, within 2y (v1 2025-03-17) |
| 5 | SLSA GitHub generator v2.1.0 (provenance attestation shape) | 2025-02-24 | https://github.com/slsa-framework/slsa-github-generator/releases/tag/v2.1.0 | Method/tool, within 2y, proven pattern flagged |
| 6 | GitHub: About protected branches / required status checks (live docs page) | 2026-12-10 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches | Tool/API doc, accessed within 60d |
| 7 | JUnit XML report format (machine-readable test evidence) | 2026-10-27 | pytest 9.2.0 `--junitxml` (source 1) | Flagged proven format, any age — not counted separately |
| 8 | RFC 5322, Internet Message Format (email grammar; reserved-domain carve-out basis) | 2008-10 | RFC 5322 | Proven standard, flagged any-age (not counted in the >=5) |

In-threshold count (sources 1-6): 6 dated sources dated 2026-10-13 or later
or 2025-02-24 or later within the method window — all six are in threshold.
Sources 7-8 are flagged proven standards and are not counted.

## Findings

1. **In rounds 1-3, proof shape did not distinguish landed from FIXed READYs.**
   Population A (22 FIXed rows) and Population B (10 no-FIX rows) both carry the
   generic `NNNN passed` line at 90-100% (22/22 and 9/10), and `CHECK exit=0`
   is essentially absent from both (1 of 32). The ready-proof-quality study's
   commit-message-level correlation (generic suite lines clustering with FIX
   mentions) does not survive at row level once the lander ground is held
   constant. A generic suite line is therefore not, by itself, evidence that a
   row will be FIXed — and a row-specific CHECK is not, in this evidence, what
   separated the landed ones. The correlation the prior study reported is
   confounded by ground G1: rows that fail G1 tend to quote a suite line in
   their commit message, and rows that fail G1 also get FIXed, but the suite
   line is not the cause.

2. **The distinguishing factor in rounds 1-3 was brief shape (ground G1), not
   proof shape.** All 22 FIXed rows failed files-outside-FILES; the mechanism is
   fully known and in-repo: `files_disjoint.py:284-286` returns `[]` for a
   brief with parts but no `## FILES` heading, and first-token cleaning turns
   this brief's seat-prefixed allocation entries into seat tokens, not paths
   (measured: `files_of` -> `['git21', 'git7', 'git9']`). A READY posted on
   such a brief always lands in G1 regardless of how good its proof is, because
   the lander never sees the changed file. Proof shape is orthogonal to this.

3. **The two failure modes are independent and need different rules.** Ground
   G1 (brief shape, 19/43 named, 44%) is owned by the brief stage and the
   pre-READY diff check; proof shape (generic vs `CHECK exit=0`) is owned by
   the land gate and the close gate. Conflating them — as the ready-proof-quality
   study's single "structured SEEN" recipe risked doing — would have spent the
   proof-shape fix on the G1 problem, where it cannot help (a structured SEEN
   on a G1 brief still names files the parser cannot see). The evidence here
   separates them: fix G1 first (it is 100% of rounds 1-3 FIXes), then harden
   proof shape for the residual rows.

4. **The generic suite line is still a real weakness, just not the one rounds
   1-3 exercised.** The land gate accepts any `SEEN:` prefix
   (`land_gate.py:50-51`), and the close gate already demands an independent
   `CHECK exit=0` (`verify_gate.py:193-211`). The weakness is real (a bare
   `SEEN: 3605 passed` says nothing about which command, exit code, or sha),
   but no rounds-1-3 row was FIXed for it. It will bite once G1 stops
   dominating — i.e. after the FILES gate lands. This is the sequencing
   implication: proof-shape hardening is a follow-on, not the first move.

5. **The rounds-1-3 evidence is G1-saturated by construction.** Every landed
   docstring example (14 files: round 1 x6 audit + 1 round 2 + 7 round 3, per
   the lander-fix-taxonomy study) is G1, and Population A's 22 files are all
   G1. G2-G5 (leaks, empty-diff) appear in the census (17 + 5 + 1 + 1) but not
   in any rounds-1-3 landed example; they surface in later sweeps (SL-G/SL-H
   rows). So a taxonomy built only on rounds 1-3 would over-weight G1 and
   under-weight G2 (39.5% of named). Any recipe ordered by rounds-1-3
   prevalence alone would be wrong; the census prevalence (G1 44%, G2 40%) must
   be used for ordering, with rounds 1-3 evidence used only to establish that
   G1 is the *first* thing to fix.

6. **Honest negatives.** (a) Board notes (READY/FIX/LANDED/SEEN/CHECK with
   timestamps) are not readable in this clone, so the "landed vs FIXed" split
   here is proxied by landed test files vs files citing a `burst_lander` FIX
   round — a file-level proxy, not a note-level count. The 22-vs-10 split is
   therefore a lower bound on the true population and is not a note tally;
   it must not be cited as one. (b) The commit-level 16.1% (15/93) is not
   comparable to the prior study's 90.3% (28/31) because the token and the ref
   set differ; both are reported with method. (c) No rounds-1-3 row carried a
   row-specific `CHECK exit=0`, so this study cannot measure whether proof shape
   would have saved any of them — it can only say it was not exercised. (d) The
   139 no-evidence bucket is mostly landed work outside the evidence window, not
   proof of clean first tries.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** FIX rounds prevented (prevalence-weighted from the census, not from
rounds 1-3 alone) · **C2** false-positive safety (5 = a valid push is never
blocked) · **C3** build cost (5 = reuse only, no new tool/binary) · **C4**
grounds covered · **C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. FILES-shape gate first: brief-shape validation (operative `## FILES`, concrete paths, no placeholders) + pre-READY `files_of(brief)` vs diff check** | 5 | 4 | 5 | 3 | 5 | **22** |
| 2 | C. Combined pre-READY hygiene gate (A + non-empty diffstat + leak rules B) as one checklist | 5 | 4 | 3 | 5 | 4 | 21 |
| 3 | B. Structured `SEEN:` (command + exit code + sha) at the land gate | 3 | 4 | 4 | 2 | 4 | 17 |
| 4 | E. Status quo (generic `SEEN:` line) | 1 | 5 | 5 | 1 | 5 | 17 |
| 5 | D. Move the close gate (`verify_gate`, independent `CHECK exit=0`) to land time | 2 | 5 | 3 | 2 | 3 | 15 |

**Winner: Option A, executed first; the recipe sequence is A -> B (leak rules,
per the hygiene study) -> structured `SEEN:` (this study's proof-side
follow-on) -> non-empty diffstat.** A prevents the largest single ground (G1,
19/43 = 44%) at the lowest cost: the parser already exists
(`files_disjoint.files_of`), a `## FILES` validator is already being built by
sibling row git44, and the check is pure set comparison — red today on every
`CHANGE ONLY`-only brief in the taxonomy. This is the same winner the
lander-fix-taxonomy study reached, re-confirmed here by the rounds-1-3 evidence
(100% of FIXed rows are G1). B follows (G2, 17 flagged branches, 40% of
named; rules already specified in the hygiene study). Structured `SEEN:` (rank
3) is the proof-side follow-on: it does not help G1 rows (a structured SEEN on
a G1 brief still names files the parser cannot see), but it closes the
residual generic-evidence hole once G1 stops dominating, and it is cheap
(reuse `ready_note.seen`'s single spelling source). D is rejected: moving the
independence check to land time would block legitimate self-verified work and
duplexes the close gate's job without adding a new catch. E is the null option
and is what produced all 43 named grounds.

Expected effect if A+B+structured-SEEN land: 41 of 43 named grounds (95%)
become pre-READY catches instead of lander rounds; G5 (1) stays observable-only
until it repeats; the generic-evidence hole closes for the residual rows.

### Winner catch spec (for the follow-up builder)

- Brief gate: an operative `## FILES` heading whose entries are concrete paths
  (no placeholder tokens); a brief without one fails validation *before*
  assignment, not after a branch is built. (Owner: brief template / git44's
  validator.)
- Pre-READY gate: `files_of(brief)` (normalised paths) compared with
  `git diff --name-only origin/main...HEAD`; any changed path outside FILES is
  reported by name — the same precision the lander uses today, moved one round
  earlier.
- Proof-shape follow-on (this study's contribution): extend `ready_note.seen`
  with optional structured fields — `command`, `exit_code`, `sha` — and have
  the land gate require at least `exit_code` present (defaulting to the current
  permissive behaviour for one release so in-flight rows are not stranded).
  Shape: `SEEN: exit=0 <command> (sha=<sha12>)`. The close gate's
  independence rule (`verify_gate`) is unchanged.
- Then: non-empty diffstat line in the READY checklist (G3, 12% of named).
- Re-measure: rerun the census after the next wave; A is proven when
  files-outside-FILES stops being the top ground (compare rankings, not raw
  counts, across ref sets — Finding 4's caveat).

### Execution steps (winner-first sequence)

1. **Red first (A, already in flight via git44):** a test that a `CHANGE
   ONLY`-only brief (no `## FILES` heading) yields `files_of(...) == []` and
   fails brief-shape validation, while the same brief with an operative
   `## FILES` section passes and its diff paths compare clean. Watch it fail on
   current wiring.
2. **Wire A** into the brief template / landing checklist
   (`docs/howto/landing.md`): no operative FILES section, no builder
   assignment; pre-READY diff-vs-FILES comparison by name.
3. **B:** red tests for the three leak rules, implement in
   `superleader/review.py`, wire lander-side (hygiene study, steps 1-4 there).
4. **Proof-shape (this study's step):** red tests for the structured `SEEN:`
   fields in `tests/test_ready_proof_shape.py`, implement in
   `ready_note.seen` and `land_gate._is_seen`, keep the close gate's
   independence rule unchanged.
5. **C:** add the non-empty-diffstat pre-READY line beside A.
6. **Verify:** named test files green in sequence, then
   `python3 -m pytest -q` green; census rerun recorded on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: ready-proof-quality study (proof-shape framing and gate
definitions), lander-fix-taxonomy study (G1-G5 taxonomy and prevalence),
lander census tool (denominator and category order), `ready_note.seen`,
`land_gate._is_seen`, `files_disjoint.files_of`, landed round 1-3 docstring
examples. Gap researched: the cross-tabulation of proof token against lander
ground and round that neither prior study made, plus the sequencing implication
(proof-shape hardening is a follow-on, not the first move) and the honest
negatives above.

- **File:** `tests/test_ready_proof_shape.py` (new; red tests for step 4
  above: a `SEEN:` without `exit=` is still accepted today but flagged; a
  `SEEN: exit=0 <command>` parses into command + exit code + optional sha;
  `land_gate.decide` lands on a structured SEEN and holds on a bare
  `SEEN: 3605 passed` once the new rule is wired).
- **Check:** `python3 -m pytest tests/test_ready_proof_shape.py -q` — must fail
  before step 4 and pass after; full gate `python3 -m pytest -q`.
"""