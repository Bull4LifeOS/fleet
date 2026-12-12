# Own wave-18 landing, the other 17 rows (git22): fill-created vs SL-next/other composition, counted on two axes

Study date: 2026-12-12
Seat: git22 · Row (this study): t_261212004522a56b25 · Slug: `own-wave18-other-rows-1210`
Subject row (my wave-18 land): t_2612110245541a8597 (fill23 cohort), LANDED 2026-12-11T05:27:36Z

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (1 file in `git diff --stat`, measured 2026-12-12; seat runtime
config, not row work) — DECIDED: this row neither commits nor reverts it,
following the precedent in `tests/test_own_wave18_landing_1210.py:67-75`.
No `GATES.md` is created in the repo, for the same outside-FILES reason;
the gates ledger for this row lives outside the repo. Stand-down checked
first, 2026-12-12: `studies/own-wave18-other-rows-1210.md` absent and
`git log --all -- studies/own-wave18-other-rows-1210.md` returns 0 commits,
so this row writes it; if the same file lands first from another row, this
row writes nothing further and says so. Freeze times are stated with every
count below: hub wave window 2026-12-11T05:27:27Z–05:28:19Z (52 s), fill47
checker freeze 2026-12-11T05:30:33Z, checker-END freeze
2026-12-11T05:48:20Z. Hub/board notes are not in this clone, so every
board-side instant is labelled `brief` and every clone-side instant is
labelled `clone` — never merged. Clone scan: HEAD `bdd9f42`, 2026-12-12.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: my wave-18 landing (2026-12-11T05:27:36Z, fill23 cohort) is one of
  18 lands. This study counts the OTHER rows only: which of the 18 were
  fill-created vs SL-next/other-created, per the checker+reader lists the
  brief cites — recomputed from the landed in-clone carriers, with every
  conflict between those carriers named, and ranked composition rules
  whose first entry is the do-first move. Done-when: evidence table
  (row ids + timestamps, brief vs clone labelled), >= 5 dated sources in
  class, ranked conclusion, brief CHECK >= 5, `git status` showing only
  this one studies file added (plus the pre-existing harness edit).
  Note on the allocation phrase "NON-fill27-counting": wave-18 predates
  fill27 (this row is cycle113, filed 2026-12-12; wave-18 cohorts are
  fill7/fill12/fill23/fill24 plus an SL batch, all 2026-12-11), so none
  of the 18 is a fill27 row by construction — counting any of them
  toward fill27 would be a category error, and this study counts none.
- BEST: reuse-after-audit. The seat-complete 18-row roster already landed
  in-clone (`tests/test_drain18_order_1210.py`, S1) with row ids, row-
  creation instants and git committer times for all 18; the fill17
  allocation view (`tests/test_wave18_nonfill_composition_1210.py`, S2)
  and the feeder view (`tests/test_wave18_feeder_rows_1210.py`, S3) supply
  the channel tags. The only gap this study fills is the composition
  count itself taken from git22's seat (other-17 view, fill-created vs
  SL-created/other), plus an audit of where S1–S4 disagree. No new
  mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled wherever used): hub window
  05:27:27–05:28:19Z, 18 lands; my LANDED 05:27:36Z; the brief-asserted
  aggregate "9 of 18 beyond fill47" with sub-mix "SL-X ×3, SL-PLAN ×1,
  SL-A/C/F, fill12/fill7/…" (S2 `:168-170,272-275`); checker freeze
  05:30:33Z (38 landed / READY git39+git6 / FIX git4+git5 / HELP-blocked 5,
  S2 `:129-131`). (b) measured in this clone 2026-12-12: the 18-row
  roster, creation cohorts and git times in S1 `:259-280,346-355`;
  channel tags in S2 E1/E3 and S3 `:83-99`; checker-named proof sample in
  S4. (c) recomputed this run with `python3` from the stated inputs
  (counts in E2, inputs printed in E1). The checker+reader lists
  themselves are board-side and not in this repo (S2 `:266-268`); no
  seat-level SL-X/SL-PLAN/SL-C/SL-F mapping is published in-clone
  (S2 `:275-277`), so none is invented here.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild the 18-row
  roster from S1 with cohort and channel tags from S2/S3 kept on separate
  axes; (3) recompute fill-created vs SL-created/other counts and the
  other-17 view from my seat; (4) audit carrier disagreements (double
  tags, date, freezes, unnamed accounting) instead of harmonising them;
  (5) rank composition rules on stated criteria; (6) brief CHECK,
  freshness check, full suite via checker sub-agent.
- DONE-10/10: this file exists on the branch; evidence table with row
  ids + timestamps and brief/clone labels and freeze times; >= 5 dated
  sources inside their age class (freshness exit 0 at 2026-12-12);
  ranked recipe with the do-first rule named first; committed diff is
  this studies file only (harness `opencode.json` excluded); full suite
  green. (`tools/test_study_door.py` does not exist in this clone —
  `tools/` holds only `study_freshness_check.py`, measured 2026-12-12 —
  so FIRST-GO is discharged by this note in the file, as in S5.)

## Question

My fill23 row landed 4th of 18 in main order, 9 s (derived) into a 52 s
hub window. The brief asserts 9 of the 18 landed beyond fill47. From my
seat: of the other 17 rows, how many were fill-created, how many
SL-next/other-created, and how many carried an SL channel tag — and are
those three numbers the same number? They are not, and the difference is
the finding.

## Prior work read

- `tests/test_drain18_order_1210.py` (S1) — seat-complete roster: exactly
  18 consecutive main lands 2026-12-11T05:22:04Z–05:25:10Z (clone clock),
  hub window 05:27:27Z–05:28:19Z (brief clock), seat set
  {git1,2,3,6,8,9,16,20,22,30,31,32,33,42,43,44,45,46} (`:248-257`);
  creation cohorts fill24 02:22Z, fill23 02:45–02:46Z, SL 03:52Z, fill12
  04:30Z, fill7 04:49Z (`:346-355`).
- `tests/test_wave18_nonfill_composition_1210.py` (S2) — the fill17
  allocation view: 13 timed instants (12 named + unnamed window start),
  7 of 12 named timed carry a non-fill47 cohort or non-SL-GOAL channel
  label, two readings (cohort R1 vs ledger R2) of "beyond fill47", and
  the warning that channel × cohort cross-cut (`:209-214,287-298`).
- `tests/test_wave18_feeder_rows_1210.py` (S3) — feeder view: git1 SL-A
  plus "the git2/git6/git3/git30 SL-X/SL-PLAN siblings" named as the
  non-fill rows (`:83-99`), a single-axis framing S2 warns against.
- `tests/test_wave18_proof_sample_1210.py` (S4) — checker-named six
  (git42/31/33 + git46/9/1) PASS; my row sampled PASS on time-in-window,
  no hash/SEEN in brief (`:125-149` region, evidence table).
- `tests/test_own_wave18_landing_1210.py` (S5) — my own prior study of
  my subject row's journey to the same 05:27:36Z land; this study is
  its complement (the other 17), not a recount of my stages.
- `tests/test_fix_drain_timing_1210.py` (S6) — comparator: the preceding
  05:18:17Z–05:19:31Z wave, 20 lands, "13 fill + 7 SL-next/other per
  checker" (74 s span) — the same checker-list phrasing my allocation
  uses, on a different counting basis (see E4).

## Method

Two axes, never one. **Creation cohort** = filing batch encoded in the
row-creation instant (row-id clock, S1 `:348-350`): fill24 / fill23 /
SL-batch / fill12 / fill7. **Channel** = subject tag published per seat
(SL-A, SL-X, SL-PLAN… in S2/S3). The axes cross-cut: a row created in the
fill23 batch can carry an SL-X channel tag. Three clocks kept separate:
git committer time (clone), hub LANDED note time (brief), and freeze
time. All counts below were recomputed 2026-12-12 with `python3` from
the E1 inputs; derived intervals are labelled derived.

## Evidence

### E1 — The 18-row roster (clone roster S1, brief hub times where stated)

| Pos (main) | Seat | Row id | Created 2026-12-11 (cohort) | Hub LANDED (brief) | Channel tag published |
|---|---|---|---|---|---|
| 1 | git42 | t_261211024617830869 | 02:46:17Z (fill23) | not stated per row | fill23 cohort (S1 `:294`) |
| 2 | git30 | t_261211035246a07b1e | 03:52:46Z (SL batch) | not stated per row | SL-X/SL-PLAN sibling (S3 `:85-86`) |
| 3 | git45 | t_26121102462067bbfa | 02:46:20Z (fill23) | 05:27:33Z | overlap fill23∩fill24 (S2 `:235`) |
| 4 | git22 (own) | t_2612110245541a8597 | 02:45:54Z (fill23) | 05:27:36Z | fill23 cohort (S2 `:236`) |
| 5 | git31 | t_2612110222142f56eb | 02:22:14Z (fill24) | 05:27:38Z | fill24 batch (S1 `:348-349`) |
| 6 | git33 | t_2612110222166a1850 | 02:22:16Z (fill24) | 05:27:42Z | fill24 batch |
| 7 | git32 | t_2612110246035fc617 | 02:46:03Z (fill23) | not stated per row | fill23 cohort (S1 `:294`) |
| 8 | git6 | t_261211035309e5cc7e | 03:53:09Z (SL batch) | not stated per row | SL-PLAN sibling (S1 `:251`) |
| 9 | git3 | t_261211024547bd6711 | 02:45:47Z (fill23) | not stated per row | fill23 cohort (S1 `:294`) AND SL-X/SL-PLAN sibling (S3 `:85`) |
| 10 | git2 | t_2612110245452c6780 | 02:45:45Z (fill23) | 05:27:52Z | fill23 cohort AND "SL-X LANDED" (S2 `:239,283-285`) |
| 11 | git1 | t_26121103524335eef9 | 03:52:43Z (SL batch) | 05:27:55Z | SL-A channel (S2 `:240`) |
| 12 | git20 | t_261211043036b78c08 | 04:30:36Z (fill12) | 05:27:58Z | fill12 cohort (S2 `:241`) |
| 13 | git16 | t_261211044944703753 | 04:49:44Z (fill7) | 05:28:01Z | fill7 cohort (S2 `:242`) |
| 14 | git8 | t_261211044939d9018b | 04:49:39Z (fill7) | 05:28:04Z | fill7 cohort (S2 `:243`) |
| 15 | git9 | t_2612110449412f3649 | 04:49:41Z (fill7) | 05:28:08Z | fill7 by row clock (S1 `:277`) |
| 16 | git43 | t_261211022222e57a69 | 02:22:22Z (fill24) | 05:28:13Z | fill24 batch; re-FIX recovery (S2 `:245`) |
| 17 | git44 | t_261211043047ea501a | 04:30:47Z (fill12) | not stated per row | fill12 cohort (`tests/test_fill12_cohort_completion_1210.py:99,137`) |
| 18 | git46 | t_261211043049eaec7d | 04:30:49Z (fill12) | 05:28:19Z | fill12, last of wave (S2 `:246`) |

Roster source: S1 `:261-280`. Untimed-on-hub rows (pos 1,2,7,8,9,17) are
bounded by the hub window only (S1 `:338-340`); their instants are not
invented here.

### E2 — Composition counts, recomputed 2026-12-12 (inputs = E1)

| Counting basis | Fill | SL / other | Share | n |
|---|---|---|---|---|
| Creation cohort (row-creation clock) | 15 (fill23×6 + fill24×3 + fill12×3 + fill7×3) | 3 (03:52Z SL batch: git30, git6, git1) | fill 15/18 = 83.3% | 18/18 |
| Other-17 view from git22 (own row removed) | 14 | 3 | fill 14/17 = 82.4% | 17/17 |
| Channel tag published in-clone (S3 feeder list + S2 SL-A) | 13 untagged-as-SL | 5 SL-tagged (git1 SL-A; git2, git3, git6, git30 SL-X/SL-PLAN) | SL-tagged 5/18 = 27.8% | 18/18 by seat, tag split within SL-X/SL-PLAN unpublished |
| Brief aggregate "beyond fill47" (checker+reader lists, S2) | 9 in fill47 ledger | 9 beyond (SL-X×3, SL-PLAN×1, SL-A/C/F, fill12/fill7/…) | beyond 9/18 = 50.0% | brief-asserted, not recomputable seat-by-seat (S2 `:272-277`) |

The three SL numbers — 3 created in the SL batch, 5 carrying an SL
channel tag, 9 beyond fill47 — count three different things. Only the
first is recomputable seat-by-seat from in-clone evidence (E1 creation
instants). The channel count (5) double-tags git2 and git3, which are
fill23-created (E1 pos 9–10): 2 of the 5 SL-tagged rows are also
fill-created, so "fill vs SL-next/other" as a single-axis split cannot
be answered with one number — the honest answer is the cross-tab:
fill-created-and-SL-untagged 13, fill-created-and-SL-tagged 2
(git2, git3), SL-created 3 (git1 SL-A-tagged; git6/git30 SL-X/SL-PLAN
siblings, exact split unpublished). 13 + 2 + 3 = 18 (derived).

### E3 — Carrier disagreements (named, not harmonised)

1. **Unnamed accounting.** S2's allocation view accounts 13 timed + 3
   named-untimed + 2 unnamed = 18 (`:265-268`), with the 05:27:27Z
   window-start seat unnamed. S1's git replay names all 18 seats
   (`:263-280`) and states 12 per-row hub times, 6 bounded by the window
   only. Both agree on the 12 named timed instants and the 52 s span;
   they differ on whether the window-start land is a 19th unnamed land
   or the first of S1's untimed six. Unresolvable in-clone.
2. **Wave date.** S4 dates the wave 2026-12-10 (evidence-table header);
   S1/S2/S3 date it 2026-12-11. This study uses 2026-12-11 (majority,
   and the git committer clock in S1) and flags S4's date as the outlier,
   not silently corrected.
3. **Two checker freezes.** 2026-12-11T05:30:33Z (S2: 38 landed / READY
   git39+git6 / FIX git4+git5 / HELP-blocked 5) and 2026-12-11T05:48:20Z
   (S7-context: same 38/4/0/5 shape at checker END). Any movement
   between freezes is clock, not flip rate — counts must carry their
   freeze instant.
4. **Sub-mix phrasings differ.** S2: "SL-X ×3, SL-PLAN ×1, SL-A/C/F…";
   S3 feeder framing names git2/git6/git3/git30 SL-X/SL-PLAN plus git1
   SL-A; neither publishes a seat-level SL-C/SL-F map. The 2-into-5
   overlap (git2, git3) is exactly what a single-axis "non-fill" count
   hides (S2 `:209-214`).

### E4 — Comparator on a stated basis (S6): the 05:18Z wave

The preceding wave (2026-12-11T05:18:17Z–05:19:31Z, 74 s) is reported
per checker as 20 lands = 13 fill + 7 SL-next/other (S6 `:135,171-172`),
i.e. 65.0% fill on the checker-list basis. Wave-18 on the creation
basis is 83.3% fill (15/18, E2) and on the channel-tag basis 72.2%
untagged-as-SL (13/18, E2) — neither is the checker-list basis, so
"wave-18 was more fill than the 05:18 wave" is not a claim this data
supports. Comparators are valid only when the counting basis matches.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Drain-18 order carrier (git32): 18-row roster, creation cohorts, git/hub clocks | 2026-12-11 | `tests/test_drain18_order_1210.py:248-280,338-355` | tool (60d) | E1 roster; cohort clocks; untimed bounds |
| S2 | Wave-18 nonfill composition carrier (git30): beyond-fill47 aggregate, two readings | 2026-12-11 | `tests/test_wave18_nonfill_composition_1210.py:168-170,209-222,265-298` | tool (60d) | E2 brief aggregate; E3.1/E3.4 |
| S3 | Wave-18 feeder-rows carrier (git1): SL-A/SL-X/SL-PLAN sibling tags | 2026-12-11 | `tests/test_wave18_feeder_rows_1210.py:83-99,132-144` | tool (60d) | E1 channel tags; E2 channel count |
| S4 | Wave-18 proof-sample carrier (git42): checker-named six PASS | 2026-12-11 | `tests/test_wave18_proof_sample_1210.py` evidence table (git22 PASS, time-in-window) | tool (60d) | own-row proof status; E3.2 date outlier |
| S5 | Own wave-18 landing carrier (git22, predecessor): my subject row's journey | 2026-12-11 | `tests/test_own_wave18_landing_1210.py:61-80,116-160` | tool (60d) | subject-row identity; scope-note precedent |
| S6 | Fix-drain timing carrier: 05:18Z wave 13 fill + 7 SL-next/other per checker | 2026-12-11 | `tests/test_fix_drain_timing_1210.py:90,135,171-172` | tool (60d) | E4 comparator basis |
| S7 | Fill12 burst carrier: checker-END freeze 2026-12-11T05:48:20Z | 2026-12-11 | `tests/test_fill12_burst_19s_1210.py:85,132,165` | tool (60d) | E3.3 second freeze |
| S8 | This row's brief (fill27 allocation for git22 + wave window) | 2026-12-12 | row t_261212004522a56b25 allocation: LANDED 05:27:36Z, 18 lands 05:27:27–05:28:19Z | tool (60d) | own-land instant (labelled brief throughout) |

Eight dated sources, all 2026-12-11/2026-12-12, inside the 60-day tool
class at the 2026-12-12 reference date. Wave-18 hub timestamps are
brief-supplied evidence (labelled in E1), not counted as in-tree sources.

## Findings

1. **On the only seat-recomputable basis, wave-18 was 15 fill-created /
   3 SL-created (83.3% / 16.7%) — and from my seat, 14 of the other 17
   were fill-created.** The 03:52Z SL batch (git30 pos 2, git6 pos 8,
   git1 pos 11) is the entire creation-side "other" (E2). My own row is
   fill-created (fill23) yet beyond-fill47 — "beyond fill47" (9/18) is a
   ledger statement about the fill47 cycle, not a fill-vs-SL statement,
   and must never be quoted as the SL share.
2. **Channel tags contradict creation cohorts for 2 of 18 rows.**
   git2 and git3 are fill23-created (02:45Z batch) and SL-X/SL-PLAN-
   tagged (S3). Any single-axis "fill vs SL-next/other" headline silently
   assigns these two to one side and hides the other — the cross-tab
   (13 / 2 / 3, E2) is the smallest honest form.
3. **The checker+reader lists decide the published sub-mixes and are not
   in the repo.** SL-C/SL-F seats, the SL-X vs SL-PLAN split among
   git2/git3/git6/git30, and the unnamed window-start land (E3.1) cannot
   be recomputed in-clone (S2 `:266-268,275-277`). Counts that depend on
   them are brief-asserted and must be labelled as such.
4. **No wave-18 row is a fill27 row.** The cohorts are fill7/12/23/24
   (filed 2026-12-11 02:22Z–04:49Z) plus the 03:52Z SL batch; fill27 is
   the 2026-12-12 cycle. "Non-fill27 counting" is therefore satisfied by
   construction for all 18 — the live risk is not misclassification but
   double-counting these lands inside fill27 successor ledgers.

## Ranked composition-counting rules (criteria stated before scoring)

Criteria: C1 recomputable seat-by-seat from the published roster (0.35);
C2 evidenced on wave-18 rows in-clone (0.25); C3 keeps clocks/freezes
attached to the count (0.20); C4 measurable at the next freeze (0.10);
C5 adds no cap/quota of its own (0.10). 5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Publish the wave roster as creation-cohort × channel cross-tab keyed by row id at freeze (E1 form); quote composition from the cross-tab, never a single axis — git2/git3 (fill-created, SL-tagged) are the standing counterexample | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R2. Name the basis in every composition sentence: creation cohort, channel tag, or ledger-at-freeze ("beyond fill47" ≠ SL share: 3 vs 5 vs 9 of 18, E2) | 5 | 5 | 5 | 4 | 5 | **4.80** |
| R3. Carry the freeze instant + clock with every count (hub 05:27:27–05:28:19Z window; checker 05:30:33Z vs checker-END 05:48:20Z; git committer span 186 s ≠ hub span 52 s) | 4 | 5 | 5 | 5 | 5 | **4.65** |
| R4. Dedup by row id before counting cohorts (git45 in fill23∩fill24; git2/git3 in cohort and channel lists) — union counts key on row id, once | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R5. Untimed/unnamed lands stay window-bounded, never pointed (6 of 18 hub-untimed in S1; window-start seat unnamed in S2) — a roster cell left blank beats a guessed instant | 4 | 4 | 5 | 3 | 5 | **4.20** |
| R6. Compare waves only on a matched counting basis (05:18Z checker-list 13/20 vs wave-18 creation 15/18 is not a trend; E4) | 4 | 4 | 4 | 3 | 5 | **4.00** |

R1 and R2 tie at 4.80 on the stated weights; **Winner: R1 first.** on the
tie-break that R1 is the executable artefact (one table at freeze, E1
form) from which R2's basis sentences are read off, whereas R2 alone is
a labelling discipline with nothing to label. First executable step:
attach the E1 cross-tab (row id, seat, creation cohort, channel tag,
hub LANDED or "window-bounded", evid) to the next wave-freeze note.

## Risks and open questions

- The checker+reader lists themselves are board-side (not in this clone,
  S2 `:266-268`); the SL-C/SL-F seat mapping, the SL-X/SL-PLAN split
  among git2/git3/git6/git30, and the window-start seat (E3.1) stay
  unresolved here — flagged, not invented.
- S4 dates wave-18 2026-12-10 against S1/S2/S3's 2026-12-11 (E3.2). If
  S4's date were the hub date, the clone git times in E1 would sit a day
  after their lands; the study follows the git-clock majority and flags
  the outlier for the lead to settle from board notes.
- My own SEEN duration / evid hash for the 05:27:36Z land are not stated
  in the brief or clone (S4: sampled PASS on time-in-window only); none
  is borrowed from sibling rows.
- The 15/3 creation split inherits S1's row-creation clock; if a seat's
  row was re-filed under a new id mid-wave, its cohort follows the new
  id — no such case is visible in E1, but the clock assumption is stated.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-wave18-other-rows-1210.md` (must be >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/own-wave18-other-rows-1210.md --today 2026-12-12` (must exit 0)
- Suite: `python3 -m pytest -q` (must pass in full)
- Scope: `git status --short` shows only `studies/own-wave18-other-rows-1210.md` added (harness `opencode.json` edit excluded, gates kept outside repo)

## FILES

- studies/own-wave18-other-rows-1210.md (new)

## READY line

READY burst/t_261212004522a56b25 — branch above; sha and CHECK output on
the board note for this row (t_261212004522a56b25).
