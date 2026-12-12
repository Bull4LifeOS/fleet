# Overlap row landed: `t_26121102462067bbfa` in both fill23 and fill24 sets — the post-landing dedup accounting lesson

Study date: 2026-12-12
Seat: git45 · Row: t_261212004555016386 · Slug: `overlap-row-landed-1210`
Overlap row: `t_26121102462067bbfa` (this seat's earlier row)

Scope note: stand-down check (done-when 0) — no file at this path exists
in this checkout (measured 2026-12-12: `ls` reports absent, `studies/`
lists 122 entries with no `overlap*` slug, and a repo grep for
`overlap-row-landed-1210` returns 0 hits), so nothing is stood down and
nothing is overwritten. This worktree carries a pre-existing unstaged
`opencode.json` harness edit (measured 2026-12-12, 1 line; seat runtime
config, not row work); it is never staged or committed, following the
precedent in `studies/fix-wave-triage-1210.md:6-13`.

Thresholds applied: tool sources dated within 60 days of the study date,
method sources within 2 years; proven math named with its date and not
counted in the dated tally.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/overlap-row-landed-1210.md` answering one
  question: this seat's overlap row `t_26121102462067bbfa` — counted in
  BOTH the fill23 and the fill24 sets — LANDED 2026-12-11T05:27:33Z; what
  is the dedup accounting lesson now that the landing is in-tree, and
  what should a leader do first at the next combined recount? Done-when:
  evidence table with row ids + timestamps and freeze times, >= 5 dated
  sources, ranked conclusion whose first item is do-first; only this one
  studies file added.
- BEST: reuse-after-audit, research only the post-landing gap. The
  accounting study already exists (`tests/test_overlap_row_accounting_1210.py`,
  row `t_261211053219c2ed98`, git45): it bounded the union to {46, 47},
  scored five counting rules, and named union-by-row-id the winner
  (4.80). Dedup by row id is settled in-tree three times
  (`studies/duplicate-race-outcomes-1210.md:141`,
  `studies/board-sync-export-1210.md:162-164`,
  `studies/hub-snapshot-fidelity-1210.md:56-58`). The unresearched gap
  is what the landing itself changes: the row's evidence class, its
  position in the wave-18 window, and the freeze-time split between a
  denominator frozen at 04:44:50Z and a numerator that gained this row
  2563 s later.
- DATA: in-tree, read live 2026-12-12: the dual label on the row
  (`tests/test_fill24_mirror_absence_1210.py:1,102-104`), its landed
  commit `82d9db332b11` (git committer 2026-12-11T00:22:16-05:00 =
  05:22:16Z, verified with `git show -s` this session), the wave-18
  tables in three later carriers
  (`tests/test_scoped_total_reconstruction_1210.py:183,186,247`,
  `tests/test_drain18_order_1210.py:265`,
  `tests/test_wave18_nonfill_composition_1210.py:235`), and the
  predecessor accounting study above. Hub row notes are not in this
  clone (`studies/fix-wave-triage-1210.md:38-40`), so the hub LANDED
  instant 05:27:33Z remains brief-stated in every carrier that quotes
  it — labelled as such, never upgraded by repetition. Derived
  arithmetic is labelled (D) and was recomputed with stdlib datetime
  arithmetic this session. `tools/test_study_door.py` does not exist in
  this clone (measured 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so this note rides in the file per fleet
  precedent and that door is not claimed to pass.
- PLAN: (1) stand-down check above; (2) tabulate the landing evidence
  with clocks named (git committer vs hub) and freeze times stated;
  (3) recompute the union bound, the git→hub join, and the
  post-freeze numerator effect, each labelled (D) or conditional;
  (4) state the findings as accounting lessons, citing — not
  duplicating — the predecessor's scored rules; (5) rank the
  post-landing recount actions with a named do-first; (6) run the
  brief CHECK, the freshness tool, and the full suite via the checker
  sub-agent; (7) commit only this file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overlap-row-landed-1210.md`
  >= 5; >= 5 dated sources in-threshold (freshness exit 0); evidence
  table carries row ids + timestamps with freeze times and provenance
  labels; ranked conclusion with a named do-first item; full suite
  green; `git status` shows only this studies file added by this row
  (the `opencode.json` harness edit stays unstaged, not committed).

## Question

Row `t_26121102462067bbfa` (git45) carries two wave labels — fill23 in
its own carrier title, the fill24 slug for its deliverable — and was
counted in both the fill23 and fill24 sets when the combined
denominator 47 was frozen at 2026-12-11T04:44:50Z. The predecessor
study (`overlap-row-accounting-1210`) treated its LANDED instant as
brief-only evidence, because at that writing no in-tree file named
05:27:33Z. The row has since landed in wave 18 (18 lands,
2026-12-11T05:27:27Z–05:28:19Z), and three later in-tree carriers now
tabulate the landing. What does the landing change about the dedup
accounting, and what is the first rule for the next combined recount
so this row is credited once, in one denominator, at one freeze?

## Prior work read first

1. `tests/test_overlap_row_accounting_1210.py:72-75,117-165,218-260,319-383`
   — the predecessor study (row `t_261211053219c2ed98`, git45): dual
   label proven in-tree, union bounded to {46, 47}, winner rule A
   (union by row id, published with its intersection; weighted 4.80).
   This study cites its scores and does not re-litigate them.
2. `tests/test_fill24_mirror_absence_1210.py:1,102-104` — this row's own
   carrier: "fill24 mirror absence study (row `t_26121102462067bbfa`,
   git45)"; body "Row: `t_26121102462067bbfa` (SL-GOAL fill23, cycle58
   replacements). Slug: `fill24-mirror-absence-1210`." One row id, both
   wave labels, in-tree.
3. `tests/test_scoped_total_reconstruction_1210.py:183,186,247,495` —
   joined git→hub offsets for 12 wave-18 lands: git45 is the largest,
   317 s (05:22:16Z → 05:27:33Z), strictly decreasing to 189 s across
   the wave; E12 names this row as "counted in BOTH fill23 and fill24
   sets, so the 47-union needed dedup".
4. `tests/test_drain18_order_1210.py:265` — wave-18 commit-order table:
   position 3, commit `82d9db332b11` 05:22:16Z, row filed 02:46:20Z,
   hub LANDED 05:27:33Z, lag 317 s.
5. `tests/test_wave18_nonfill_composition_1210.py:235,248` — named-12
   land table: this row is entry 2 (first named land of the wave),
   labelled "overlap: one row in both fill23+fill24 sets"; whole-wave
   span 05:27:27Z→05:28:19Z = 52 s.
6. `studies/fix-wave-triage-1210.md:166` — the row's round-2 commit
   `b470db0` at 2026-12-11T03:26:08Z (outside-FILES parser defect);
   `:38-40` hub/board notes absent from this clone.
7. `tests/test_ready_todo_second_case_1210.py:137-139` (via predecessor)
   — second dual-label case, row `t_26121102454983b521`: house handling
   is record both labels, resolve neither by invention.
8. `studies/duplicate-race-outcomes-1210.md:141`,
   `studies/board-sync-export-1210.md:162-164`,
   `studies/hub-snapshot-fidelity-1210.md:56-58` — the settled unit:
   dedupe by row id, never by slug, title, or deliverable.

## Evidence

Provenance labels: **in-tree** = read in this clone 2026-12-12;
**brief** = stated in row briefs/allocations (hub notes absent from
this clone); (D) = derived this session by executed subtraction.

| # | Evidence (row id / artifact + at-time) | At-time (2026-12-11) | Provenance | What it proves |
|---|---|---|---|---|
| E1 | Row `t_26121102462067bbfa`, git45: labelled fill23, carries slug `fill24-mirror-absence-1210` | carrier text, read 2026-12-12 | in-tree (`tests/test_fill24_mirror_absence_1210.py:1,102-104`) | Dual-set membership is a label fact on one row id, proven in-tree |
| E2 | Same row, round-2 commit `b470db0`, outside-FILES parser defect | 03:26:08Z | in-tree (`studies/fix-wave-triage-1210.md:166`) | The row was live through the FIX wave, before any landing |
| E3 | Freeze: LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47; 16+0+26+5 = 47 (D) | freeze 04:44:50Z | in-tree recomputation (`tests/test_wave_0424_composition_1210.py:234-238`, via predecessor E5) | Denominator 47 and its categories were frozen before this row landed |
| E4 | Landed commit `82d9db332b11`, subject "SL-GOAL study fill24 mirror absence feeder [fill23]" (agent git45, row `t_26121102462067bbfa`) | git committer 00:22:16-05:00 = 05:22:16Z | in-tree (`git show -s`, run 2026-12-12) | The dual tag sits in the landed commit subject itself; the landing now has an in-tree artifact, not only a brief assertion |
| E5 | Same row LANDED in wave 18 (18 lands, 05:27:27Z–05:28:19Z); row filed 02:46:20Z | hub 05:27:33Z | brief-stated in all three carriers (`test_drain18_order_1210.py:265`; `test_scoped_total_reconstruction_1210.py:247`; `test_wave18_nonfill_composition_1210.py:235`) | Hub instant, labelled brief everywhere it appears; the join to E4 is +317 s (D) |
| E6 | Git→hub join for this row is the largest of the 12 joined wave-18 lands; offsets strictly decrease 317 s → 189 s across the wave (spread 128 s, D) | 05:22:16Z → 05:27:33Z | in-tree (`test_scoped_total_reconstruction_1210.py:183,495`) | The +317 s join is inside the wave's own measured range, at its top — consistent, not anomalous |
| E7 | Position in wave: 6 s after the 05:27:27Z window start (D); position 3 by git commit order (`test_drain18_order_1210.py:265`); entry 2 (first named) in the named-12 hub table (`test_wave18_nonfill_composition_1210.py:235`) | 05:27:33Z | in-tree tables + (D) | Rank depends on which clock/table is used; the row is at the head of the wave on every reading |
| E8 | Lifecycle joins (D): filed 02:46:20Z → git commit 05:22:16Z = 9356 s; filed → hub LANDED = 9673 s; round-2 commit 03:26:08Z → hub = 7285 s; freeze 04:44:50Z → hub = 2563 s | 2026-12-11 | (D) from E2/E4/E5 clocks | The landing post-dates the 04:44:50Z freeze by 2563 s: at freeze time this row sat in a non-LANDED category, and its landing belongs to a later numerator |
| E9 | Precedent dual-label row `t_26121102454983b521`: self-labelled fill23 cycle58, a fill12 brief calls it fill24 | read 2026-12-12 | in-tree (`test_ready_todo_second_case_1210.py:137-139`) | Second case; house handling is record-both, resolve-never |
| E10 | No board data in clone: no `.db`/`.sqlite`/`.csv`, `.superleader/` gitignored | measured 2026-12-11 | in-tree (`studies/fix-wave-triage-1210.md:38-40`) | Hub row-id lists for fill23/fill24 are not reconstructable here; set sizes stay labelled, union stays bounded |
| E11 | Predecessor study treated LANDED 05:27:33Z as brief-only (grep over `studies/`+`tests/` = 0 hits at its writing) | writing freeze 04:44:50Z era, read 2026-12-12 | in-tree (`tests/test_overlap_row_accounting_1210.py:143-145,228`) | The evidence class upgraded after landing: brief-only → brief-stated hub instant joined to an in-tree git artifact (E4–E6) — labelled, not silently upgraded |

## The arithmetic, bounded — not resolved

Inclusion-exclusion (proven math, 1840s set identity, not counted as a
dated source): |A ∪ B| = |A| + |B| − |A ∩ B|. The predecessor bounded
the union to {46, 47} (D): V-S (23 + 24 − 1 = 46) or V-U (24 + 24 − 1 =
47). The landing does not resolve which variant holds — the fill23
row-id list is hub-side (E10) — and this study does not pick. What the
landing adds is a numerator fact, stated conditionally:

- At the 04:44:50Z freeze the landed numerator was 16 distinct rows
  (E3). This row landed after the freeze (E8, +2563 s, D), so a recount
  that holds the frozen denominator but takes a post-wave numerator
  must add this row — and every other post-freeze land — to reach its
  numerator. For this row alone (conditional on the other wave-18
  lands, not computed here): 17/47 = 36.2% vs 17/46 = 37.0% (D), against
  the frozen 16/47 = 34.0% / 16/46 = 34.8% (D). One row of denominator
  error is 1/47 = 2.13% (D) of the quoted total at either reading.
- Per-set credit after landing is where the double-count now bites: the
  landed subject carries both tags (E4), so a fill23 landed count plus
  a fill24 landed count both credit this row. The combined landed
  total is the distinct-row count over the union — the frozen 16 was
  computed exactly that way (distinct git commits). Summing per-set
  landed counts re-introduces the +1 the freeze had removed.
- The common FIX-rate conditional from the predecessor is unchanged:
  39/47 = 83.0% (D) on the sum reading vs a distinct-row 38/46 = 82.6%
  (D) if the dual row sits in both sets' FIX tallies — labelled
  conditional there and here; the landing does not settle it.

## Findings

1. **The dual tag survives into the landed artifact itself.** The
   commit subject — "fill24 mirror absence feeder [fill23]" (E4) — is
   the overlap in one line. Any later recount built by scraping commit
   subjects or brief titles per wave will list this row twice unless
   it dedupes by row id. The row id is the only stable key; both
   labels are expected echoes of the filing path (E1, E9), not errors
   to resolve.
2. **A post-freeze landing splits the freeze.** The denominator 47 was
   frozen at 04:44:50Z (E3); this row's landing at 05:27:33Z belongs to
   a later numerator (E8). Quoting a post-wave landed rate against the
   frozen 47 without re-freezing both sides at one instant mixes two
   snapshots — the same unit error as summing the sets, one axis over.
   Every combined rate must carry one freeze instant for its numerator
   and denominator together.
3. **Per-set landed sums double-count the dual row after landing,
   even though the frozen 16 did not.** At freeze time the row had not
   landed, so distinct-commit counting and tag counting agreed. After
   05:27:33Z they diverge by exactly this row (conditional form in the
   arithmetic section). A recount that adds per-wave landed lists
   silently invents one extra landed row — 2.13% (D) of the 47 total.
4. **Landing upgraded the evidence class without changing its
   provenance.** The predecessor correctly labelled 05:27:33Z
   brief-only (E11). Three later carriers now tabulate it in-tree, and
   the git artifact (E4) anchors the join at +317 s (E5, E6) — but the
   hub instant itself is brief-stated in every carrier, because hub
   notes are absent from this clone (E10). Repetition across carriers
   is convergence on one brief source, not three independent hub
   reads; this study keeps the label.
5. **Position-in-wave is clock-relative, like set membership.**
   Position 3 by git commit order, entry 2 by named hub order, +6 s
   into the window (E7) — three true answers to "where did it land"
   from two clocks and two tables. The accounting analogue of E1:
   quote the clock and table with any rank, or the rank is a guess
   dressed as a fact.

## Sources

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | tool: predecessor overlap accounting — dual label, union bound {46,47}, winner rule 4.80 | 2026-12-11 | tool (60d) | Prior work 1; arithmetic bounds cited, not duplicated |
| S2 | tool: fill24 mirror absence carrier — dual label on `t_26121102462067bbfa`, filed 02:46:20Z context | 2026-12-11 | tool (60d) | E1: the overlap case itself |
| S3 | tool: scoped total reconstruction — 317 s max join, E12 both-sets membership | 2026-12-11 | tool (60d) | E5/E6: join table and dedup mechanism |
| S4 | tool: drain-18 order — commit-order position 3, git 05:22:16Z, hub 05:27:33Z | 2026-12-11 | tool (60d) | E5/E7: filing time, commit order, lag |
| S5 | tool: wave-18 nonfill composition — entry 2, "overlap: one row in both fill23+fill24 sets", wave span 52 s | 2026-12-11 | tool (60d) | E5/E7: hub-order position and window |
| S6 | tool: FIX-wave triage — round-2 commit `b470db0` 03:26:08Z; hub notes absent | 2026-12-11 | tool (60d) | E2/E10: pre-landing state, evidence gap |
| S7 | method: duplicate-race outcomes — dedupe by row id, never by deliverable | 2026-12-10 | method (2y) | Findings 1/3: the counting unit |
| S8 | method: board sync/export + hub snapshot fidelity — dedup by source id or the snapshot double-counts | 2026-12-10 | method (2y) | Prior work 8: settled dedup rule, both mechanisms |

Dated tally: 8 sources (S1–S8), all inside their age classes at the
2026-12-12 reference date. Inclusion-exclusion is proven math above,
named and excluded from this count.

## Ranked conclusion (first = do first)

The counting rules were already scored by the predecessor (winner A,
union by row id published with its intersection, weighted 4.80;
per-set-only fallback D, 4.40; one-primary-tag prevention B, 4.10 —
`tests/test_overlap_row_accounting_1210.py:326-348`). The landing adds
no new rule; it adds the reason the winner must be applied at the
recount, not only at the freeze. Ranked post-landing actions:

1. **DO THIS FIRST — recount combined totals as a distinct-row-id
   union, with the intersection named.** At the next combined recount,
   publish each set's row-id list and their intersection (this row id
   is in it), and quote |A ∪ B| = |A| + |B| − |A ∩ B| with set sizes,
   overlap, and freeze instant on one line (predecessor winner A).
   The landing is exactly when the sum breaks (Finding 3): per-set
   landed lists now both contain `t_26121102462067bbfa`.
2. **Re-freeze numerator and denominator at one instant.** Any landed
   rate quoted after 05:27:33Z must use a numerator and denominator
   frozen together; the 04:44:50Z denominator (47) with a post-wave
   numerator silently mixes snapshots (Finding 2, E8: +2563 s).
3. **Credit the dual row once in combined landed counts; record both
   of its labels.** Per-set credit may show both tags (the commit
   subject does, E4); the combined total counts the row id once
   (Findings 1, 3). Record-both-resolve-neither is the house handling
   (E9).
4. **Fallback when id lists are unavailable:** quote per-set rates
   only and mark any combined total "sum, not union — overlap unknown,
   bound ±overlap" (predecessor option D). Never a bare combined
   number.
5. **Prevention at filing:** one primary wave tag per row; later wave
   briefs cite the row as an alias, so future sets built from briefs
   are disjoint by construction (predecessor option B).

First executable step (no build needed for this row): the leader's
next combined recount names the intersection line — at minimum
`overlap: t_26121102462067bbfa (fill23+fill24), LANDED 2026-12-11T05:27:33Z,
commit 82d9db332b11` — before quoting any fill23+fill24 total. The
predecessor's follow-up test row (`test_overlap_union_accounting_1210.py`,
red-first helper asserting union vs sum) remains the buildable form if
the recount is ever automated.

## Risks and open questions

- V-S vs V-U is still undecidable in this clone (E10): the union bound
  stays {46, 47} (D) and no rate in this study picks a variant. The
  ranked rule is correct under both.
- The hub LANDED instant 05:27:33Z is brief-stated in every in-tree
  carrier (E5, Finding 4). Hub notes, if ever exported into the clone,
  would retire the label; until then the +317 s join (E6) is the
  consistency check, and it passes inside the wave's own range.
- The post-freeze numerator effect (+1 for this row: 17/47, 17/46) is
  conditional arithmetic for this row alone; the full post-wave cohort
  numerator is other rows' recounts (same burst, other slugs) and is
  not computed here — never invent a cohort total from one row.
- Whether further rows sit in both sets is unknowable here; rule 1's
  intersection line exists to answer exactly that at the next freeze.

## FILES

studies/overlap-row-landed-1210.md (new)

## Check line

CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overlap-row-landed-1210.md` (>= 5 required)
CHECK: `python3 tools/study_freshness_check.py studies/overlap-row-landed-1210.md` (exit 0)
CHECK: `python3 -m pytest -q` (full suite green)
