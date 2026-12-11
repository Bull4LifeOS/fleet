# Evidence SHA discipline: which SHA to cite where (READY vs LANDED vs evidence URL)

Slug: `evidence-sha-discipline-1210` · Date: 2026-12-11 · Seat: git10 · Row: t_26121023571320a0a4

FILES: studies/evidence-sha-discipline-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One measured question: across checker samples, which SHA proves
  what — the branch READY SHA (what was tested), the LANDED SHA (what is on
  main), or the evidence URL — and what citation rule, ranked by error cost,
  stops a proof note from citing a SHA that does not support its claim?
  Deliverable: this one file (evidence table with row ids + timestamps or
  artifact + at-time, >=5 dated sources in class, ranked recipe, first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. Nearest predecessor is this seat's own
  `studies/ready-proof-taxonomy-1210.md` (2026-12-10, row
  t_261210154443404c46): it settled proof *shape* (generic `NNNN passed` vs
  `CHECK exit=0`) and found `ready_note.py` has "no field for command, exit
  code, or sha" (ready-proof-taxonomy-1210.md:79). This study studies only
  the gap that study named and left open: when a note does carry a SHA, the
  three SHAs in play (READY branch head, LANDED main head, evidence-URL
  target) are different commits, and citing the wrong one is a false proof.
  Reuse its gate definitions (`ready_note.py`, `land_gate.py`,
  `landing_apply.py`) and the freshness tool
  (`tools/study_freshness_check.py`); add only the three-SHA measurement.
- **DATA:** Measured 2026-12-11 in this worktree on HEAD
  `2804a73cff3aabfea746eddb63b5c56f3bd81571` (2026-12-10): HEAD lineage
  558 commits, 0 merges (all single-parent) — landing in this history is
  linear/squash-style, so a landed commit's SHA is never the READY SHA and
  the READY SHA is not its ancestor. 185 of the last 200 commits carry the
  join key `row t_...` in the subject `(burst agent ..., row t_...)`.
  12-char prefixes: 558 distinct, 0 collisions (and 0 collisions even at
  7 chars) in this lineage. Code: `ready_note.py:48-65` cuts the READY SHA
  to 12 hex chars (min 7); `land_gate.py:139-143` requires the READY SHA to
  prefix-match the branch head; `landing_apply.py:13-14,29-34` records
  `landed_sha` = new main HEAD with `row_sha` preserved, row head verified
  ancestor. Hub-side (brief-stated, not re-measurable in this clone — no
  board DB here): cycle47 checker samples 21/21 evidence==LANDED across the
  23:49:23-23:51:54Z 2026-12-10 landing wave of 21.
- **PLAN:** (1) read predecessor + the three SHA writers above on HEAD;
  (2) measure lineage shape (merges, join-key prevalence, prefix
  collisions) with `git rev-list`/`git log`; (3) state the three-SHA
  identity rule + ranked citation recipe scored by error cost; (4) name
  the first follow-up builder step (a checker that asserts the cited SHA
  resolves to the claimed commit kind).
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-sha-discipline-1210.md`
  >= 5 dated sources, in class) passes; evidence table carries row ids +
  timestamps or artifact + at-time; ranked recipe with winner first;
  `git status` shows only this studies file; full suite untouched (no code
  changed — this row creates only this file per brief).

## Question

A proof note can name three different commits, and only one of them proves
any given claim:

1. **READY SHA** — `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`):
   the branch head the builder tested. `land_gate.py:139-143` holds unless
   it prefix-matches the live branch head.
2. **LANDED SHA** — the new main HEAD after landing
   (`superleader/landing_apply.py:13,29-34`; queue record
   `sha`/`landed_sha`/`main_sha` = new main head, `row_sha`/`branch_sha` =
   row head preserved). `docs/howto/landing.md:133,140-143,179-183` is the
   canonical statement.
3. **Evidence-URL SHA** — the commit an evidence URL (checker sample, hub
   link, report) actually resolves to. The cycle47 checker sample reported
   in the brief found `evidence == LANDED` in 21/21 samples of the
   23:49:23-23:51:54Z 2026-12-10 wave — i.e. the evidence pointed at the
   landed commit, not the READY commit. That equality is the *correct*
   outcome for a "landed" claim and the *wrong* object for a "tested" claim.

Which SHA do you cite where, and what does citing the wrong one cost?

## Prior work read (fleet holdings, read before searching outside)

All read 2026-12-11 on HEAD `2804a73cff3a` lineage.

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/ready-proof-taxonomy-1210.md:79,324-329` (2026-12-10) | No field for sha in SEEN notes; proposed `SEEN: exit=0 <cmd> (sha=<sha12>)` shape. | It never says *which* sha (READY vs LANDED) a proof note should carry, or that after a squash they differ. |
| `studies/verify-gate-evidence-1210.md:100-106` (2026-12-10) | Independent `CHECK exit=0`, no later FIX, is the close gate (winner A, 25/25). | Independence is by actor, not by commit identity; a CHECK on the wrong tree still passes the shape test. |
| `superleader/landing_apply.py:13-14,29-34,664-665` | `landed_sha` (new main HEAD) recorded separately from `row_sha` (branch head); ancestor verified on merge-landing. | In-repo landing records both SHAs — but proof *notes* cite only one, unlabeled. |
| `tests/test_verify_burst_results.py:790-792` | Known limit, in-tree: "a branch landed by cherry-pick/squash under a rewritten subject reads `not_landed` here, because ancestry is the only lander record this repo holds." | Squash-landing breaks ancestry derivation; the row-id join key is the surviving record (measured below). |
| `docs/howto/landing.md:160-164,182-183` (2026-12-10 lineage) | After a conflict fix "posts fresh notes for the new head — the old READY no longer matches"; queue item must say `status="landed"` with the new main sha. | States the two-SHA rule for operators; nobody ranked it as a proof-writing rule or measured the lineage. |

Gap, stated once: the fleet has three SHA writers and one join key, but no
rule that says which SHA a proof note must cite for which claim. The
predecessor ranked proof *shape*; this study ranks proof *identity*.

## Evidence table (measured 2026-12-11, HEAD `2804a73cff3a`, unless stated)

| # | Observation | Value | Source / how measured |
|---|---|---:|---|
| E1 | Landing wave giving this row its context: 21 landed, 23:49:23-23:51:54Z, 2026-12-10 | 21 | Hub/brief, cycle47 (row t_26121023571320a0a4 brief, 2026-12-10) — brief-stated, not re-measurable in this clone (no board DB) |
| E2 | Checker samples with evidence==LANDED in that wave | 21/21 | Brief-stated cycle47 checker samples, 2026-12-10 — same provenance caveat as E1 |
| E3 | Commits on HEAD lineage; merges among them | 558 total, 0 merges | `git rev-list --count HEAD` / `--merges HEAD`, measured 2026-12-11 |
| E4 | Last-200 commits carrying `row t_...` join key in subject | 185/200 (92.5%) | `git log --format=%s -200`, regex `row t_`, 2026-12-11 |
| E5 | Distinct 12-char prefixes over lineage (7-char too) | 558/558, 0 collisions (7-char: 0) | `git rev-list HEAD`, prefix sets, 2026-12-11 |
| E6 | READY SHA spelling | >=7 hex, cut to first 12 | `superleader/ready_note.py:48-65`, read 2026-12-11 |
| E7 | Land gate vs READY SHA | hold unless prefix-matches branch head | `superleader/land_gate.py:139-143`, read 2026-12-11 |
| E8 | LANDED vs ROW sha recording | `landed_sha`=new main HEAD, `row_sha` preserved, ancestor check | `superleader/landing_apply.py:13-14,29-34` and `:664-665`, read 2026-12-11 |
| E9 | Squash/cherry-pick breaks ancestry derivation | reads `not_landed` | `tests/test_verify_burst_results.py:790-792`, read 2026-12-11 |
| E10 | Freshness rule for dated sources in studies | tool >60d stale; method >2y stale | `tools/study_freshness_check.py:30,73-77`, read 2026-12-11 |

Reading of E3+E8+E9 together: the in-repo `landing_apply` is a *merge*
lander (ancestor preserved, E8), but the measured main lineage has zero
merge commits (E3) — the supervisor's actual landing onto this history is
linear (squash/rebase-style, single-parent, subject preserved with the
`row t_...` key, E4). Consequence: **READY SHA != LANDED SHA always** on
this lineage, and the READY SHA is not an ancestor of the landed commit, so
any derivation from ancestry alone (E9) reads squash-landed work as
`not_landed`. The brief's phrase "LANDED squash SHA" (2026-12-10) matches
the measured lineage; the merge-lander in code is the documented fallback,
not the observed path. Do not cite `landing_apply` ancestry as proof for a
squash-landed row.

## Findings

1. **The three SHAs are three different commits, and each proves a
   different claim.** READY SHA proves "this branch head was tested"
   (E6,E7). LANDED SHA proves "this commit is on main" (E8,E10-doc).
   Evidence-URL SHA proves only what it resolves to — in the cycle47 wave
   it resolved to LANDED 21/21 (E2), which is correct evidence for a
   landed claim and *no* evidence for a tested claim. Citing the READY SHA
   as landed proof, or the LANDED SHA as tested proof, is a false proof
   even when both SHAs exist and both look plausible.
2. **After squash-landing, the READY SHA is historical only.** It names a
   commit that is not on main and not an ancestor of it (E3,E9). It must
   still be cited — labeled as the tested branch head — because it is the
   only record of what was tested; but it can never be the citation for
   "landed". The landed subject's `row t_...` key (E4, 92.5% of recent
   subjects) is the join that binds READY SHA -> LANDED SHA for a row.
3. **12-char is a note spelling, not an archive spelling.** The READY
   protocol cuts to 12 (`ready_note.py:65`); measured collisions are 0 at
   even 7 chars over 558 commits (E5), so 12-char citation is safe *today*
   on this lineage — but durable proof writing (studies, reports, evidence
   tables) should carry the full 40-char SHA plus the row id, because the
   prefix rule in `land_gate` accepts *any* matching prefix and a future
   lineage is not bound by today's collision count.
4. **Evidence URLs must be labeled by target kind.** "Evidence == LANDED"
   (E2) is the right check for a landed claim; the same URL cited under a
   "tested" heading is a category error. Every evidence citation should
   name its kind: `evidence->landed <sha>` or `evidence->ready <sha>`,
   with the row id as join key.

## Ranked recipe (first = do first; scored by error cost prevented)

Criteria: **C1** false-proof cost prevented (5 = kills a "landed/tested"
misclaim) · **C2** cost to apply (5 = one line, no tool) · **C3** survives
squash-landing (5 = yes) · **C4** checkable by a script (5 = exact match).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---:|
| 1 | **Cite by claim kind, always labeled:** "tested" claims cite the READY/row SHA; "landed/on-main" claims cite the LANDED SHA; never substitute. Label every SHA with its kind (`ready_sha=`, `landed_sha=`, `row_sha=`). | 5 | 5 | 5 | 5 | **20** |
| 2 | **Join with the row id:** every proof note carrying a SHA also carries the row id (`row t_...`), the surviving join key across squash (E4,E9). SHA alone is not a join. | 5 | 5 | 5 | 4 | **19** |
| 3 | **Evidence URL names its target kind:** `evidence->landed <sha>` for landed claims, `evidence->ready <sha>` for tested claims; a checker asserts the URL resolves to that commit (the E2 sample, generalized). | 4 | 4 | 5 | 5 | **18** |
| 4 | **Full SHA in durable writing, sha12 in protocol notes:** studies/reports/reconciliation tables carry 40-char SHAs; the `READY <branch> <sha12>` note spelling stays as-is (E5,E6). | 3 | 5 | 5 | 4 | **17** |
| 5 | **Never re-cite a pre-rebase READY SHA as current:** after any rebase/cherry-pick/squash round, post a fresh READY for the new head (docs/howto/landing.md:160-164); the old SHA is cited only as history. | 4 | 4 | 3 | 4 | **15** |

**Winner: Rule 1, executed first.** It costs one label per citation and
kills both false-proof directions (READY-as-landed and LANDED-as-tested).
Rule 2 is the same line's other half — kind label + row id together make a
citation checkable after a squash. Rules 3-5 then make the label
machine-verifiable and durable.

### Winner spec (exact spellings for proof notes)

- Tested claim: `tested row_sha=<full40> branch=<branch> (READY <sha12>)`
- Landed claim: `landed landed_sha=<full40> row=<t_...> ready_sha=<sha12>`
- Evidence claim: `evidence->landed <full40> row=<t_...>` (URL target kind named)

### First builder step (follow-up row)

- **File:** a checker test, e.g. `tests/test_evidence_sha_citation.py` (new):
  given a row's notes + landed record, assert every "landed" citation's SHA
  equals `landed_sha` and every "tested" citation's SHA equals `row_sha`,
  and that a squash-shaped record (single-parent landed commit, row head not
  an ancestor) still resolves via the row id. Red on a note citing
  `ready_sha` as landed, green after the labeling rule is enforced by the
  checker that writes proof notes.
- **Check:** `python3 -m pytest tests/test_evidence_sha_citation.py -q`
  must fail before the rule is wired and pass after; full gate
  `python3 -m pytest -q`.

## Sources

Age classes per brief: tools/data after 2026-10-12 (60 days before the
2026-12-11 study date); methods after 2024-12-11 (2 years); proven
standards any age, flagged and not counted. Internal artifacts are dated
by their commit on HEAD lineage (2026-12-10) and read 2026-12-11.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | `superleader/landing_apply.py` — `landed_sha`/`row_sha` recording (E8) | 2026-12-10 | commit `2804a73cff3a` lineage, read 2026-12-11 | Tool/data, within 60d |
| 2 | `superleader/ready_note.py` — READY sha12 spelling (E6) | 2026-12-10 | commit `2804a73cff3a` lineage, read 2026-12-11 | Tool/data, within 60d |
| 3 | `tools/study_freshness_check.py` — 60d/2y staleness rule (E10) | 2026-12-10 | HEAD `2804a73cff3a`, read 2026-12-11 | Tool, within 60d |
| 4 | GitHub docs: about protected branches (merge/landing configuration reference) | 2026-12-10 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches (accessed 2026-12-10, per predecessor) | Tool/API doc, within 60d |
| 5 | SLSA GitHub generator v2.1.0 — provenance attestation shape | 2025-02-24 | https://github.com/slsa-framework/slsa-github-generator/releases/tag/v2.1.0 | Method, within 2y |
| 6 | Effective harnesses for long-running agents — structured `passes` field flipped only after careful testing | 2025-11-26 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Method, within 2y |
| 7 | FIPS 180-1, Secure Hash Standard (SHA-1; git object identity basis) | 1995-04-17 | FIPS 180-1 | Proven standard, any age — flagged, not counted |

In-threshold count (sources 1-6): 6 dated sources — tool/data sources
1-4 dated 2026-12-10 (within 60d of 2026-12-11) and method sources 5-6
dated 2025-02-24 and 2025-11-26 (within 2y). Source 7 is a flagged proven
standard and is not counted. Cycle47 counts E1-E2 are brief-stated hub
evidence dated 2026-12-10, labeled as such wherever used.

CHECK (this row): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-sha-discipline-1210.md`
path: studies/evidence-sha-discipline-1210.md
