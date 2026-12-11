# HELP-hold release checklist: what mirror/FILES evidence releases a held row

Slug: `help-hold-release-1210` · Study date: 2026-12-11 · Seat: git20 · Row: t_261210235721331a9d (SL-GOAL fill17, cycle47 replacements)

FILES: studies/help-hold-release-1210.md (create only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** For the 18 HELP-blocked rows held after the 2026-12-10 landing wave
  (no seat re-push without mirror-ground evidence, per the fill17 brief):
  what mirror/FILES evidence in the row notes would justify a seat re-push,
  what is the per-row ground summary from the lander notes, and in what ranked
  order should held rows be released? Done when: an evidence table (row ids +
  timestamps, or artifact + at-time), >=5 dated sources in the fleet age
  classes, and a ranked release recipe (first = do first) are in this one
  file; `git status` shows only this file added; the READY note names
  branch/sha + the CHECK output.
- **BEST:** Reuse after audit, research only the gap. Fleet holdings already
  give the pieces: the HELP definition and repair-reset rule
  (`studies/git16-help-escalation-threshold-1210.md:16,20-24`), the FIX->HELP
  authority boundary and the mirror-vs-seat-vs-lander ranking
  (`tests/test_lander_help_escalation.py:143-157,231-236`), the five-kind
  taxonomy (`tests/test_help_blocked_taxonomy_1210.py:81-98`), the per-class
  decision-table shape (`studies/git41-landing-recovery-recipe-1210.md:101-108`),
  the FILES parser defects (`studies/git14-files-restriction-compliance-1210.md:158-162`,
  re-measured live below), and the mirror currency defect
  (`studies/git5-mirror-sync-freshness-1210.md:128-144`). The gap no prior
  study holds: one release checklist that maps a lander ground to the exact
  mirror+FILES evidence that refutes or confirms it, with a ranked release
  order for the held population. No prior file is edited.
- **DATA:** Measured live 2026-12-11T01:55:38Z in this checkout (HEAD
  `2804a73`): `files_of` on a seat-prefixed FILES entry returns `['git20']`
  (never the path), on a plain entry returns the path, and on a brief with no
  operative FILES heading returns `[]`; the phrase `mirror-ground` has 0 hits
  repo-wide; `HELP-blocked` occurs only in the git16 study and the taxonomy
  test; 0 committed `*.log`/`*.jsonl` board exports; 75 files in `studies/`.
  Hub facts below are labelled prompt-supplied (fill17 brief, cycle47) wherever
  they are used, because no board export is committed in this tree
  (`studies/git25-mirror-lag-lessons-1210b.md:106-109`): 18 rows HELP-held,
  21 rows landed 2026-12-10 23:49:23-23:51:54Z, 4 standing READY at the
  2026-12-10 23:52:45Z recount. The 18 held row ids and their individual
  lander grounds are NOT in this checkout and are not invented here; the
  per-row table is the fill-from-hub-notes template the release step populates.
- **PLAN:** (1) read fleet holdings first (evidence in Prior work read);
  (2) re-measure the parser/mirror facts live (done above); (3) write this
  file with evidence table, release classes R1-R5, dated sources, ranked
  recipe; (4) checker runs the brief CHECK, the freshness tool and the full
  suite; (5) hold each DONE-WHEN line against the file and fix gaps.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-hold-release-1210.md`
  >= 5 with the count recorded in Check lines; every dated source in the
  Sources table inside its age class per `tools/study_freshness_check.py`
  (exit 0, no STALE); evidence table carries row ids/timestamps or
  artifact+at-time with prompt-supplied items labelled; ranked recipe with
  named winner and first executable step; commit diff lists this one file
  only; full suite output recorded verbatim.

## Question

A row is **HELP-held** while an open HELP ask stands unrepaired on it
(`studies/git16-help-escalation-threshold-1210.md:16`). The fill17 brief
holds 18 such rows with no seat re-push until mirror-ground evidence appears
in the notes. **Release** means: a seat may be re-pushed onto that row because
the notes now carry evidence that answers the lander's ground. The question:
**for each held row, which lander ground is actually holding it, what exact
mirror and FILES evidence in the notes would justify re-push, and in what
order should the 18 be released?**

Terms that decide the answer:

- **Ground**: the lander note's stated reason (verbatim text + note at-time),
  e.g. files-outside-FILES, a HELP escalation, or a hold verdict. A release
  must answer the ground as written, not a paraphrase.
- **Mirror evidence**: quoted proof of which brief text is current — the hub
  brief artifact identity plus its at-time/version signal, the repo brief
  digest/SHA, and the timestamp of the note that posted the correction. A
  path (`brief_rel`) names a location, not a version
  (`studies/git5-mirror-sync-freshness-1210.md:128-137`), so a path alone is
  not mirror evidence.
- **FILES evidence**: the parsed FILES list from the current brief mirror
  (`files_of` output, quoted) plus the branch diff path list
  (`git diff --name-only`), so subset/outside can be recomputed by a reader.
- **Repair**: a state change on the row that answers the ask — a new tested
  sha, a note carrying check evidence, a landed artifact
  (`studies/git16-help-escalation-threshold-1210.md:21,137`). A re-worded ask
  or a new wake is not a repair.

One-sentence answer: **release in parser-fault, mirror, then repair order
(R1-R3) on quoted digest+diff evidence written on the row; re-route kinds
1-2 (R4) to a brief rewrite or the builder's own step; never release kinds
3-5 (R5) to a seat re-push on mirror/FILES evidence alone.**

## Prior work read (fleet holdings first)

1. `studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142,161` —
   HELP-blocked/repair/needs_lead definitions, the kind-split ladder, and the
   seat-release note (a needs_lead row waits for the lead; it must not hold a
   seat). This study consumes that ladder: release classes R4/R5 are its
   kinds 1-2 and 3-5.
2. `tests/test_lander_help_escalation.py:143-157,195-199,231-236` — rounds
   1-5, the authority boundary ("HELP only when the next action is outside
   the builder's authority or outside the repository"), and the ranked
   mirror-sync (3.55) vs seat-rework (3.10) vs lander-change (4.20) order —
   the direct precedent that mirror evidence outranks blind seat rework.
3. `tests/test_help_blocked_taxonomy_1210.py:81-116,176-189` — five kinds in
   priority order (self-doable, ambiguous brief, capability gap, external
   dependency, repeated failure) and the counted-failure ladder. Kind is read
   from the latest ask; self-doable always wins.
4. `studies/git41-landing-recovery-recipe-1210.md:101-108` — the decision-table
   shape reused here (failure class | measured state | route | check);
   `:28` confirms held/conflicted rows stay queued while green rows land.
5. `studies/git14-files-restriction-compliance-1210.md:40-56,158-162` — FILES
   scope is the most-cited send-back (29 of 41 citing test files; census
   19 of 43 named grounds) and the two parser break paths (no operative
   heading claims `[]`; seat-labelled bullet drops the real path). Re-measured
   live for this row in DATA above and Evidence E5 below.
6. `studies/git5-mirror-sync-freshness-1210.md:60-66,128-144` — the brief
   mirror is fetched per attempt from the hub artifact store; the currency
   key conflates location with version and the validator is dropped at the
   consumer. Hence mirror evidence must be a digest/validator pair, not a rel.
7. `studies/git25-mirror-lag-lessons-1210b.md:51-57,96-109` — the row note
   list is the mirror surface and no board export is committed in-tree; the
   honesty basis for labelling hub facts prompt-supplied.
8. `tools/study_freshness_check.py:30,73-77` — the dating rule this file's
   Sources must pass (tool/API within 60 days, method within 2 years,
   reference date from the Study date line).

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_261210235721331a9d (this row, seat git20, fill17 cycle47) | brief for the 2026-12-10 wave | Allocation: `studies/help-hold-release-1210.md` only; 18 HELP-held rows, no re-push without mirror-ground evidence | prompt-supplied hub brief |
| E2 | 18 HELP-held rows (aggregate; ids not in this checkout) | cycle47, post-wave recount 2026-12-10 23:52:45Z | Count held pending mirror-ground evidence; standing READY population at the same recount is 4 — a separate population, not release evidence for the held 18 | prompt-supplied hub brief |
| E3 | Landing wave (21 rows) | 2026-12-10 23:49:23-23:51:54Z | 21 landed in ~2.5 min (151 s window); context only — landed rows prove nothing about held rows' grounds | prompt-supplied hub brief |
| E4 | Fill8 preceding wave mirrors | 2026-12-10 23:52:51-23:52:53Z | Mirror notes for that wave; not evidence for the held 18 (different rows, already-filed topics) | prompt-supplied hub brief |
| E5 | `files_of` live measurement, this checkout HEAD `2804a73` | 2026-12-11T01:55:38Z | Seat-prefixed entry -> `['git20']`; plain entry -> `['studies/help-hold-release-1210.md']`; no FILES heading -> `[]`. Method: `python3 -c` importing `superleader/files_disjoint.py` | measured artifact, this run |
| E6 | Repo grep, this checkout | 2026-12-11T01:55:38Z | `mirror-ground`: 0 hits; `HELP-blocked`: only `studies/git16-help-escalation-threshold-1210.md` + `tests/test_help_blocked_taxonomy_1210.py`; 0 `*.log`/`*.jsonl`; 75 `studies/*.md` | measured artifact, this run |
| E7 | `tests/test_lander_help_escalation.py:167-171` census tally | study date 2026-12-10 | 182 refs examined, 43 named send-backs: files-outside-FILES 19, leak-email 17, empty-diff 5, leak-home/user 1, other 1 — FILES is the largest single ground a held row can carry | in-tree artifact, 2026-12-10 |
| E8 | `studies/git16-help-escalation-threshold-1210.md:24` | study date 2026-12-10 | needs_lead at 4 counted unrepaired asks or 24 h unrepaired human-only; kinds 1-2 never count | in-tree artifact, 2026-12-10 |

Reading of E2/E3: the wave landed the easy population fast; the held 18 are
what remained. Release order therefore cannot be "same as the wave" — it must
be keyed on each held row's own ground.

## Per-row ground summary (template the release step populates from hub notes)

One row per held row, filled from the hub note list (the mirror surface,
Prior work 7). No cell is filled from memory: ground text is quoted verbatim
with its note at-time, and every evidence cell names the note that carries it.

| Row id | Lander ground (verbatim + note at-time) | Kind (latest ask) | Mirror evidence (digest pair + at-times) | FILES evidence (parsed list + diff subset?) | Release class |
|---|---|---|---|---|---|
| `<hub row id>` | `<quote> @ <note at-time UTC>` | 1-5 per taxonomy | `hub digest=<…> @ <at>` / `repo sha=<…>` / correction note `@ <at>` | `files_of(brief)=[…]` / `diff=[…]` / subset yes-no | R1-R5 |

Release classes, in ranked release order (first = release first):

| Rank | Class | Ground pattern in the lander note | Mirror evidence that justifies release | FILES evidence that justifies release | Verdict |
|---|---|---|---|---|---|
| 1 | R1 parser-false FILES hold | "outside the brief's FILES" where the brief mirror uses a seat-prefixed bullet or lacks an operative FILES heading (E5) | Brief mirror quoted with an operative `## FILES` heading and plain paths (no seat prefix), note at-time after the ground | `files_of(mirror)` returns the real paths and `git diff --name-only` is a subset of it (tests carve-out kept); both lists quoted on the row | Ground refuted by recompute; seat re-push justified now |
| 2 | R2 mirror-divergence hold | Ground cites a brief/FILES text the repo copy does not match | Digest pair quoted: hub artifact version signal (etag/mtime/body digest) + repo brief sha, divergent field named, correction note at-time after the ground (a `brief_rel` alone never qualifies — Prior work 6) | Re-run R1 check against the corrected mirror; lists quoted | Release only after correction note; then R1 rules |
| 3 | R3 answered HELP, repair missing on row | HELP ask answered (DM/lead note) but no repair event on the row since | Answer note at-time + the row note that posts the repair, both quoted | New sha's diff recomputed against current mirror FILES | Release when a repair exists on the row (Prior work 1); an off-row answer alone never releases |
| 4 | R4 kind 1-2 (self-doable / ambiguous brief) | Ask is an everyday step, or traceable to a missing INTENT/DONE-WHEN/FILES/CHECK | For kind 2: rewritten brief mirror with note at-time; for kind 1: none needed | For kind 2: rewritten FILES parses to real paths (E5 plain form) | Kind 1: builder does the step itself, seat freed. Kind 2: lead rewrites brief (S03), then release. Neither counts toward needs_lead |
| 5 | R5 kind 3-5 (capability / external / repeated failure) | Missing tool/permission, human-only topic, or same step failed repeatedly | Mirror/FILES evidence is irrelevant to this ground | Same | Do NOT release to a seat re-push on mirror/FILES evidence. Release only on a quoted row decision: capability supplied, owner swapped by score (C9), person acted, or re-plan/split (S02) |

## Sources

Reference date is the study date at the top of this file. Age classes:
tool/API sources within 60 days; method sources within 2 years.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | method, 2026-12-07: Beyond Error Detection — escalation value decomposes into Repair minus Damage; an unrepaired escalation is net-negative | 2026-12-07 | arXiv:2612.11599 | method (2y) | Repair, not message count, is the release unit (R3) |
| 2 | method, 2026-12-08: MariBench — over-escalation is the dominant triage failure; benign cases escalated as anomalies | 2026-12-08 | arXiv:2612.12986 | method (2y) | Cost of holding/releasing by vibes; verdict must demand evidence |
| 3 | method, 2026-12-05: FieldMedic — risk-tiered escalation in fleet repair; low/medium decided locally, high escalated | 2026-12-05 | arXiv:2612.09227 | method (2y) | Tiered release classes R1-R5 keyed by kind |
| 4 | method, 2026-12-04: Alert-Bench — dismiss-or-escalate triage; revision usually overturns a correct decision | 2026-12-04 | arXiv:2612.08243 | method (2y) | Verdict as a pure function of public row state (checklist inputs) |
| 5 | method, 2026-11-20: Learning When to Ask — healthy per-task ask budgets are tiny (~1-2) | 2026-11-20 | arXiv:2611.27443 | method (2y) | Repeated unrepaired asks are pathological, not normal release traffic |
| 6 | method, 2026-08-14: HTTP Caching — fresh/stale by age; validators (ETag/Last-Modified) keep a copy honest | 2026-08-14 | MDN HTTP Caching, page last modified 2026-08-14 | method (2y) | Mirror evidence = validator/digest pair, not location (R2) |
| 7 | tool, 2026-12-10: HELP escalation threshold study (repair-reset ladder, kind split) | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142` | tool (60d) | Definitions and ladder the classes consume |
| 8 | tool, 2026-12-10: lander HELP escalation study (rounds 1-5, authority boundary, mirror ranking) | 2026-12-10 | `tests/test_lander_help_escalation.py:143-157,231-236` | tool (60d) | Mirror evidence outranks blind seat rework |
| 9 | tool, 2026-12-10: landing recovery recipe (per-class decision table) | 2026-12-10 | `studies/git41-landing-recovery-recipe-1210.md:101-108` | tool (60d) | Table shape for R1-R5 |
| 10 | tool, 2026-12-11: live `files_of` parser measurement on this checkout | 2026-12-11 | `superleader/files_disjoint.py`, run 2026-12-11T01:55:38Z (E5) | tool (60d) | R1 is refutable by recompute today |
| 11 | tool, 2026-12-10: mirror freshness study (location-vs-version currency defect) | 2026-12-10 | `studies/git5-mirror-sync-freshness-1210.md:128-144` | tool (60d) | Why a brief path/rel is not mirror evidence |

## Findings

1. **A hold is evidence-shaped, not count-shaped.** The HELP boundary is
   authority, not rounds (`tests/test_lander_help_escalation.py:155-157`),
   and a repeat is defined by repair, not message count (source 1; Prior
   work 1). So a release checklist keyed on round counts or ask counts
   releases the wrong rows; keyed on "what state change answers this ground"
   it releases exactly the refutable ones first.
2. **The cheapest refutation is R1, because the largest ground is a parser
   fault.** Files-outside-FILES is 19 of 43 named send-backs (E7), and live
   measurement (E5) shows the two parser paths that manufacture it: a
   seat-prefixed bullet parses to the seat token (`['git20']`), and a brief
   with no operative FILES heading parses to `[]` — in both cases every real
   path reads as outside FILES. A held row carrying this ground can be
   released by quoting a plain-form mirror + parsed list + diff subset on
   the row; no seat work is needed at all. R1 first is therefore not taste,
   it is prevalence x cost.
3. **Mirror evidence must be a version signal, not a location.** The
   currency key `(row id, newest FIX, brief_rel)` cannot see an in-place
   brief rewrite, and the validator is dropped at the consumer (Prior work
   6). Source 6 is the general form: identity is not URL identity. Hence R2
   demands a digest pair + named divergent field + correction at-time; a
   note saying "mirror fixed" with no digest is an assertion (exam class 4).
4. **Both errors are measured, so the order must tier by kind.** Releasing a
   kind-5 row back to the same seat step repeats a failed step (S02) and
   burns a seat cycle; holding a kind-1 row for the lead is self-block
   (class 8) and wastes the lead (sources 2, 5: over-escalation is the
   dominant failure, healthy ask budgets are ~1-2). Source 3's tiering is
   the shape: R1-R3 resolvable from row evidence locally, R4 needs one lead
   edit or the builder's own step, R5 needs a decision outside the seat.
5. **The verdict must be a pure function of the row's public notes.**
   Source 4 shows per-wake re-judgement overturns correct verdicts; the
   checklist therefore reads only quoted note text, at-times, digests, the
   parsed FILES list and the diff list — the same inputs in any order give
   the same class (tested in the measurable check below).
6. **The 18 rows cannot be enumerated from this repo, and that bounds the
   claim.** No board export is committed (E6, Prior work 7), so any per-row
   ground table written here would be invented (exam class 4). The honest
   deliverable is the checklist + template + ranked order; the first release
   action is populating the template from hub notes, row by row. Counts
   quoted from the brief (18 held, 21 landed, 4 READY) stay labelled
   prompt-supplied wherever used.

## Proven math (flagged, any age — year-only, not dated sources)

- Geometric tail of a repair ladder: escalating after k unrepaired asks
  false-escalates a recoverable row with probability (1-p)^k for per-ask
  repair probability p (settled probability, any age). This is why R5 rows
  get a decision, not a (k+1)-th ask.
- Cost-sensitive threshold: release when expected cost of a false release
  (one wasted seat cycle + a repeated ground) exceeds expected cost of
  holding a refutable row (lead/seat idle time) — the boundary the ranked
  order approximates with R1 first (cheapest refutation, largest ground).

## Ranked recipe

Criteria (stated before scoring, 1-5 per criterion, 5 best): **C1**
false-release avoided (0.30) · **C2** true-release latency (0.20) · **C3**
seat cycles saved (0.20) · **C4** falsifiability (0.15) · **C5** reuse/cost
(0.15). Weights follow the finish line: passing rows released, no idle loop.

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Evidence-gated ranked checklist R1-R5 (winner) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| B. Release all 18 now, seats re-push blind | 1 | 4 | 1 | 2 | 5 | 2.35 |
| C. Hold all 18 until lead clears each ad hoc (status quo) | 4 | 1 | 3 | 3 | 4 | 3.05 |
| D. Seat-rework all: every seat redoes its row regardless of ground | 2 | 3 | 1 | 3 | 3 | 2.30 |
| E. Auto-release on any new SEEN/READY note on the row | 2 | 4 | 2 | 3 | 4 | 2.85 |

Arithmetic: A = 5x.30+5x.20+4x.20+5x.15+5x.15 = 1.50+1.00+0.80+0.75+0.75 =
4.80. B = 0.30+0.80+0.20+0.30+0.75 = 2.35. C = 1.20+0.20+0.60+0.45+0.60 =
3.05. D = 0.60+0.60+0.20+0.45+0.45 = 2.30. E = 0.60+0.80+0.40+0.45+0.60 = 2.85.

**Winner: Option A — the evidence-gated ranked checklist (R1 first, R5
last).** It wins C1 because R5 never releases on mirror/FILES evidence and
R2 demands a digest pair (Findings 3-4); C2 because R1 rows need no seat
work, only a recompute on the row; C4 because the verdict is a pure function
of quoted row state (Finding 5); C5 because every input already exists
(`files_of`, `git diff --name-only`, the note list). Runners-up: C is the
fallback for rows whose template cells cannot be filled from hub notes —
hold and say why on the row, never guess; E is rejected because a SEEN/READY
note is not a repair (K05/land-gate ordering) and auto-release re-fires
R4/R5 grounds; B and D are rejected by Finding 4 (false-release cost).

### Winner checklist (do in this order, per held row)

1. **Populate the template from hub notes first.** Quote the lander ground
   verbatim with its note at-time, classify the latest ask kind (taxonomy
   priority order), and leave unknown cells explicitly unknown. This step is
   the release gate for the whole population: no re-push before its row's
   cells are filled or marked unknown-with-reason.
2. **R1 check (recompute, cheapest first).** From the current brief mirror,
   quote `files_of(mirror)`; quote `git diff --name-only` for the branch;
   if the diff is a subset and the ground was parser-shaped (seat-prefixed
   or heading-less mirror, E5), post both lists + the verdict on the row and
   release the seat. If an outside path is real, the row is rework (R5),
   not R1.
3. **R2 check (digest pair).** Quote hub version signal + repo sha + the
   divergent field; post or cite the correction note with at-time; re-run
   step 2 against the corrected mirror. A `brief_rel` alone fails this step.
4. **R3 check (repair on the row).** Confirm a repair event (new tested sha,
   quoted check output, or landed artifact) post-dates the HELP at-time and
   sits on the row. Off-row answers do not count.
5. **R4 route.** Kind 1: the builder takes the self-doable step itself; the
   hold ends without lead time. Kind 2: lead rewrites the brief to a
   complete INTENT/DONE-WHEN/FILES/CHECK (S03), posts the new mirror note,
   then step 2.
6. **R5 hold with a named decision.** Write `DECIDED: <choice> - <why>` on
   the row (capability supplied / owner swapped by score / person acted /
   re-plan or split) or keep the hold with the missing decision named. No
   seat re-push on mirror/FILES evidence alone.
7. **Record, don't relay.** Every release verdict is a note on the row
   carrying the quoted inputs (lists, digests, at-times, sha). A DM or a
   verbal "released" releases nothing.

### Measurable check (proves the checklist, for the follow-up builder row)

Synthetic note-bundles, one per class, replayed shuffled:

- R1 bundle (seat-prefixed mirror, diff subset after plain-form reparse) ->
  verdict `release-R1`; R1 negative (diff contains a real outside path) ->
  `hold-R5`.
- R2 bundle (digest pair differs, no correction note) -> `hold`; with
  correction note at-time after the ground -> proceeds to R1 verdict.
- R3 bundle (answer exists, no on-row repair) -> `hold`; with post-HELP
  tested sha quoted -> `release-R3`.
- R4 bundles: self-doable -> `builder-step`; ambiguous -> `brief-rewrite`.
  R5 bundle (human-only topic) -> `hold-human-only` under every evidence
  permutation.
- Rates asserted: false-release on hold bundles = 0; missed-release on
  release bundles = 0; verdict identical under shuffled replay (100%);
  changing the R1 subset rule to "any diff releases" must turn the R1
  negative red (the check cannot be weakened into passing).

## First executable step

Immediate (lead/seat with hub access, this cycle): fill the per-row template
for the 18 held rows from hub notes (checklist step 1), then apply steps 2-6
in rank order. Follow-up builder row: encode the measurable check above as a
synthetic-bundle test next to the land-gate tests (stdlib only, no network),
then wire the checklist verdict into the hold path; CHECK
`python3 -m pytest -q` green with the new tests. This row changes no code:
its deliverable is this checklist.

## Risks and open questions

- **Template cells may stay unknown.** If a held row's hub notes lack a
  ground quote, a digest, or a diff list, the verdict is `hold` with the
  missing cell named (option C per row) — never a guessed release. The
  count of unknown-cell rows after step 1 is the backlog metric to report.
- **The parser defect may be fixed upstream of this study.** E5 is measured
  at HEAD `2804a73` on 2026-12-11; if `files_of` learns seat-prefixed
  bullets, R1 shrinks to heading-less mirrors only. Recompute E5 before
  each release wave; the class definition (refuted-by-recompute) survives
  either way.
- **Mirror validators are dropped in-tree today** (Prior work 6), so R2
  digest pairs must be quoted manually from hub artifacts until the hub
  surface keeps a version signal. That manual quote is the cost of R2 and
  why it ranks below R1.
- **Seat release vs row release.** R4 kind 1 and R5 decisions free the seat
  even when the row stays held (Prior work 1; H01: a blocked row frees its
  seat, not its assignee). The template tracks both verdicts separately.

## FILES

- studies/help-hold-release-1210.md (new; this row's only file)

## Check lines

Recorded on this branch at commit `3a5b84d` (outputs quoted verbatim):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-hold-release-1210.md` -> `26` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/help-hold-release-1210.md` -> `studies/help-hold-release-1210.md: dated=24 oldest=2026-08-14 reference=2026-12-11` (exit 0; no STALE line).
- Commit scope: `git diff --name-only HEAD~1 HEAD` at `3a5b84d` -> `studies/help-hold-release-1210.md` only.
- Full suite: `python3 -m pytest -q` -> `4204 passed, 4 skipped, 206 xfailed, 5 warnings in 178.44s` (exit 0). This row changes no code.

## READY

READY burst/t_261210235721331a9d 3a5b84d

(The sha names the commit carrying this study; the final commit on this
branch adds only these Check lines and this READY line.)
