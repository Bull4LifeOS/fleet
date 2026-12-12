# Wave18 proof completion (rest): the 12 landings not checker-named, tabulated 18/18

Slug: `wave18-proof-rest-1210` · Date: 2026-12-12 · Seat: git42 · Row: t_26121200455208fc78

FILES: studies/wave18-proof-rest-1210.md (new, this study only)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Complete the wave18 proof audit. 18 rows landed in the hub window
  2026-12-11T05:27:27Z-05:28:19Z; the checker named git42/git31/git33 in this
  row's brief (the fuller checker-named six in the predecessor carrier also
  include git46/git9/git1). Verify the remaining landings from notes —
  evidence == LANDED, later FIX?, SEEN seconds — and tabulate 18/18.
  Deliverable: this one file — evidence table with row ids + timestamps,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. `tests/test_wave18_proof_sample_1210.py`
  (git42, fill17) already sampled 10/18 and ranked a stratified sample;
  `tests/test_wave25_proof_completion_1210.py` (git37) is the landed
  verify-the-unnamed-rest form (identity replay + tiered tabulation). Reuse
  those verdicts; add only the git identity replay for the 12 rows not
  checker-named, plus the 18/18 tabulation. No new tool, no code changed.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `bdd9f42ca9941f019d472c7411a7e6e1229017ff` (branch
  `burst/t_26121200455208fc78`). All 18 evidence SHAs resolve, are ancestors
  of HEAD, and their subjects name the same seat + row; committer stamps
  -05:00 convert to a git block 2026-12-11T05:22:04Z-05:25:10Z (186 s).
  Hub LANDED seconds, SEEN seconds and FIX notes are brief/carrier-stated
  (tier B): no wave18 note ledger lives in this clone.
- **PLAN:** (1) replay all 18 evidence SHAs in git (resolve, ancestor,
  subject, landed file, committer UTC); (2) join the checker-named six to
  the 12 rest rows with no double-counting; (3) per-row verdict on
  identity / later-FIX / SEEN, never upgrading a tier-B negative;
  (4) ranked recipe, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-proof-rest-1210.md`
  carries >=5 dated lines; 18/18 tabulated with the 12 rest rows carrying
  evidence==LANDED, later-FIX and SEEN columns; `git status` shows only
  this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row and is not committed); full suite
  green with the count on the READY note.

Scope note: this brief allocates exactly this studies path and its
done-when requires only this file added, so the deliverable ships at the
allocated path. (Predecessors on this brief shape drew a burst_lander
"changed files outside the brief's FILES" FIX because `files_of` parses
the prose FILES section to `['One']` — `superleader/files_disjoint.py:103-107`;
recorded here for the lead, no parser code touched.)

## Question

The wave is quoted as "18 landed". Six seats were checker-named PASS; the
other twelve were never proof-named. Three questions decide each rest row:
(a) does the cited evidence SHA resolve to the commit that landed, naming
that seat + row? (b) did a FIX note land after LANDED, with no new READY
answering it (K05, so the landing would not be landable)? (c) is there a
labelled SEEN second, or only a clock/range borrowed from a sibling?

Freeze times, stated once and used everywhere below: git evidence block
2026-12-11T05:22:04Z-05:25:10Z (186 s, measured M); hub LANDED window
2026-12-11T05:27:27Z-05:28:19Z (52 s, brief/carrier tier B); later-FIX
freeze 2026-12-11T05:30:33Z (134 s after the last hub landing, Fill47
checker END); this replay at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`
on 2026-12-12. Date discrepancy flagged, not copied: the proof-sample
carrier dates the hub window 2026-12-10, but the git committer stamps
(e.g. `2026-12-11T00:22:04-05:00` for git42) convert to 2026-12-11 UTC and
the drain18-order carrier uses 2026-12-11 — this study uses 2026-12-11.

Definitions: **PASS-ID, PARTIAL-NOTE** = identity replayed in git (M:
resolve + ancestor of HEAD + seat/row in subject), while FIX/SEEN remain
tier-B negatives. **Tier B** = brief/carrier-stated hub note fields; no
board note text lives in this clone, so a tier-B "none found" is never
upgraded to PASS.

## Evidence table A — the 6 checker-named rows (excluded from the new sample)

Checker-named PASS (git42/git31/git33 + git46/git9/git1), per the
proof-sample carrier (`tests/test_wave18_proof_sample_1210.py:145-146,208`).
Identity re-replayed here 2026-12-12 (M); hub/SEEN/FIX tier B.

| Seat | Row id | Evidence sha12 | Git commit UTC (M) | Hub LANDED (B) | SEEN (B) | Later FIX @ freeze (B) | Verdict |
|---|---|---|---|---|---|---|---|
| git42 | t_261211024617830869 | 35a7c6c049ea | 2026-12-11T05:22:04Z | in window, exact n/a | n/a | none reported | checker-named PASS |
| git31 | t_2612110222142f56eb | c69387c647de | 2026-12-11T05:22:29Z | 05:27:38Z | 626s @ 05:05:40Z | none reported | checker-named PASS |
| git33 | t_2612110222166a1850 | 7cddfc8923ef | 2026-12-11T05:23:00Z | 05:27:42Z | 628s @ 05:05:47Z | none reported | checker-named PASS |
| git1 | t_26121103524335eef9 | c3b24d4e65de | 2026-12-11T05:24:15Z | 05:27:55Z | 408s | none reported | checker-named PASS |
| git9 | t_2612110449412f3649 | 2112788faa06 | 2026-12-11T05:24:52Z | 05:28:08Z | 296s | none reported | checker-named PASS |
| git46 | t_261211043049eaec7d | aaacd3c21385 | 2026-12-11T05:25:10Z | 05:28:19Z | 274s | none reported | checker-named PASS |

6/6 resolve, are ancestors of HEAD, subjects name seat + row (measured
2026-12-12). Explicit SEEN seconds here: 274, 296, 408, 626, 628
(median 408 s, mean 446.4 s, recomputed).

## Evidence table B — the 12 rows not checker-named (this study's replay)

Replayed in git at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff` on
2026-12-12: every evidence SHA resolves, is an ancestor of HEAD, and its
subject names the same seat + row. Landed file is the (single) file of
that commit. Hub LANDED / SEEN / FIX are tier B (brief/carrier).

| Seat | Row id | Evidence sha12 | Git commit UTC (M) | Landed file (M) | Hub LANDED (B) | SEEN (B) | Later FIX @ 2026-12-11T05:30:33Z freeze (B) | Verdict |
|---|---|---|---|---|---|---|---|---|
| git30 | t_261211035246a07b1e | 86ad3417d729 | 2026-12-11T05:22:10Z | `skills/superleader/references/verification-landing.md` | not stated per row | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |
| git45 | t_26121102462067bbfa | 82d9db332b11 | 2026-12-11T05:22:16Z | `tests/test_fill24_mirror_absence_1210.py` | 05:27:33Z | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |
| git22 | t_2612110245541a8597 | d7269a02f7c2 | 2026-12-11T05:22:22Z | `tests/test_ninety_second_drain_1210.py` | 05:27:36Z | n/a (FIX wave pre-land) | none reported (pre-land FIX only) | PASS-ID, PARTIAL-NOTE (sampled-PASS on time) |
| git32 | t_2612110246035fc617 | 80ec263e8a87 | 2026-12-11T05:23:06Z | `tests/test_todo_remainder_1210.py` | not stated per row | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |
| git6 | t_261211035309e5cc7e | 96f58023c54d | 2026-12-11T05:23:18Z | `docs/next_rows/A-c12-zero-price-for-exact-id.md` | not stated per row | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |
| git3 | t_261211024547bd6711 | 5079630224ba | 2026-12-11T05:23:46Z | `tests/test_scope_exit_forensics_1210.py` | not stated per row | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |
| git2 | t_2612110245452c6780 | 15dabf307f82 | 2026-12-11T05:23:51Z | `tests/test_drain_second_wave_1210.py` | 05:27:52Z | n/a — a "438s" leg exists but is NOT labelled SEEN (do not use) | none found post-land (pre-land FIX -> READY 05:08:43Z) | PASS-ID, PARTIAL-NOTE |
| git20 | t_261211043036b78c08 | b611e8fd7d1d | 2026-12-11T05:24:30Z | `tests/test_ready_after_fix_waits_1210.py` | 05:27:58Z | SEEN clock 05:01:12Z -> 1606s SEEN-to-LANDED (derived) | none reported (pre-READY FIX only) | PASS-ID, PARTIAL-NOTE (sampled-PASS on time) |
| git16 | t_261211044944703753 | 3656c7f03914 | 2026-12-11T05:24:35Z | `tests/test_help_expansion_grounds_1210.py` | 05:28:01Z | n/a (none found) | none reported | PASS-ID, PARTIAL-NOTE (sampled-PASS on time) |
| git8 | t_261211044939d9018b | 544c901c76fc | 2026-12-11T05:24:39Z | `tests/test_missed_wave_accounting_1210.py` | 05:28:04Z | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |
| git43 | t_261211022222e57a69 | 2d5da756a510 | 2026-12-11T05:25:00Z | `tests/test_yield_wave_02_1210.py` | 05:28:13Z | n/a (FIX 05:09:19Z -> READY 05:19:00Z, both pre-land) | none reported (pre-land FIX only) | PASS-ID, PARTIAL-NOTE (sampled-PASS on time) |
| git44 | t_261211043047ea501a | 03972a1c5f92 | 2026-12-11T05:25:05Z | `tests/test_drain_proof_rates_1210.py` | not stated per row (in window only) | n/a (none found) | none found (tier-B negative) | PASS-ID, PARTIAL-NOTE |

12/12 identity PASS (evidence == LANDED commit, measured 2026-12-12).
"none found" is a tier-B negative, not a pass: the proof-sample actually
checked later-FIX only for its sampled 10 (git22/git20/git16/git43 among
the rest plus the named six); for the other eight rest rows (git30, git45,
git32, git6, git3, git2-post-land, git8, git44) no later-FIX evidence was
found in the available carriers at the 2026-12-11T05:30:33Z freeze.

## Tabulation 18/18

| Seat | Group | Identity replayed (M) | Exact hub LANDED (B) | Explicit SEEN s (B) | Verdict tier |
|---|---|---|---|---|---|
| git1 | checker-named | yes | yes 05:27:55Z | 408 | verified |
| git2 | rest | yes | yes 05:27:52Z | n/a (438s unlabelled) | PASS-ID, PARTIAL-NOTE |
| git3 | rest | yes | no (window only) | n/a | PASS-ID, PARTIAL-NOTE |
| git6 | rest | yes | no (window only) | n/a | PASS-ID, PARTIAL-NOTE |
| git8 | rest | yes | yes 05:28:04Z | n/a | PASS-ID, PARTIAL-NOTE |
| git9 | checker-named | yes | yes 05:28:08Z | 296 | verified |
| git16 | rest | yes | yes 05:28:01Z | n/a | PASS-ID, PARTIAL-NOTE |
| git20 | rest | yes | yes 05:27:58Z | clock -> 1606 derived | PASS-ID, PARTIAL-NOTE |
| git22 | rest | yes | yes 05:27:36Z | n/a | PASS-ID, PARTIAL-NOTE |
| git30 | rest | yes | no (window only) | n/a | PASS-ID, PARTIAL-NOTE |
| git31 | checker-named | yes | yes 05:27:38Z | 626 | verified |
| git32 | rest | yes | no (window only) | n/a | PASS-ID, PARTIAL-NOTE |
| git33 | checker-named | yes | yes 05:27:42Z | 628 | verified |
| git42 | checker-named | yes | no (window only) | n/a | verified |
| git43 | rest | yes | yes 05:28:13Z | n/a | PASS-ID, PARTIAL-NOTE |
| git44 | rest | yes | no (window only) | n/a | PASS-ID, PARTIAL-NOTE |
| git45 | rest | yes | yes 05:27:33Z | n/a | PASS-ID, PARTIAL-NOTE |
| git46 | checker-named | yes | yes 05:28:19Z | 274 | verified |

Count: 6 checker-named + 12 identity-replayed rest = **18/18** with no
double-counting. Tier split, stated honestly: identity proof 18/18
(100%, measured); independent checker proof 6/18 (33.3%); identity-only
PASS-ID/PARTIAL-NOTE 12/18 (66.7%). Exact hub LANDED second: 12/18
overall (6 named-tier rows carry 5 exact + git42 window-only; rest carry
7/12 exact). Explicit labelled SEEN seconds: 5/18 (27.8%) — all five sit
in the checker-named tier; the rest adds only git20's clock-derived
1606 s and git2's explicitly unlabelled 438 s leg, neither counted as an
explicit SEEN.

## Findings

1. **Identity is complete: 18/18.** Every evidence SHA in both tables
   resolves to a commit that is an ancestor of HEAD
   `bdd9f42ca9941f019d472c7411a7e6e1229017ff` and whose subject names the
   same seat + row (replayed 2026-12-12) — including all 12 rest rows the
   checker never named. No wrong-SHA or missing-evidence proof in wave18.
2. **"18 verified" would overclaim by 12.** Only the six checker-named
   rows carry independent proof; the other 12/18 (66.7%) are identity-only
   until a note replay closes their FIX/SEEN fields. Coverage (18/18
   tabulated) and quality (6/18 independently verified) are different
   numbers and must be quoted separately.
3. **Later-FIX: none found anywhere, proven only for the sampled 10.**
   At the 2026-12-11T05:30:33Z freeze (134 s after the last landing) no
   post-LANDED FIX is reported for any sampled row; for the unsampled
   eight rest rows the correct verdict stays tier-B negative
   (PARTIAL-NOTE), never PASS. Pre-land FIXes (git22, git20, git2, git43)
   are recovered rows, not later FIXes — the check must look strictly
   after LANDED.
4. **SEEN is the thinnest field: 5/18 explicit, 0/12 in the rest tier.**
   The five explicit seconds (274, 296, 408, 626, 628; median 408 s,
   mean 446.4 s) all belong to checker-named rows. git20 contributes a
   SEEN clock (05:01:12Z -> 05:27:58Z = 1606 s derived); git2's 438 s leg
   is explicitly not labelled SEEN and is excluded. Copying a sibling or
   wave-aggregate SEEN onto a rest row would invent data.
5. **Two clocks, and a date trap.** Git commits span 186 s
   (05:22:04Z-05:25:10Z) while hub notes span 52 s
   (05:27:27Z-05:28:19Z); git->hub lags on the 12 stated rows fall
   317 s -> 189 s, so hub notes were a compressed sweep, not land times.
   The -05:00 committer offsets also trap dates: the proof-sample
   carrier's 2026-12-10 window date contradicts the git stamps'
   2026-12-11 UTC — convert offsets before joining any table by date.

## Ranked recipe (first = do first)

1. **Replay identity in git before reading any note.** Resolve the
   evidence SHA, check ancestry + seat/row in the subject + landed file.
   Machine-cheap, catches the false-proof class outright (12/12 rest,
   18/18 wave here, measured 2026-12-12).
2. **Tabulate the whole wave, then split by proof tier.** Quote
   "18/18 identity, 6/18 independently verified, 12/18 identity-only" —
   never a single "verified 18". The rest tier is the audit backlog.
3. **Close K05 per row at a stated freeze, or keep PARTIAL-NOTE.** Require
   the last FIX->READY order from note seconds strictly after LANDED;
   "none found" at a 134 s freeze stays a tier-B negative.
4. **Spend SEEN seconds only where a labelled note second exists.**
   Explicit 274-628 s for five rows; git20's 1606 s stays labelled
   derived-from-clock; git2's unlabelled 438 s stays excluded.
5. **Convert every offset and state every freeze.** -05:00 -> UTC before
   any date join (the 2026-12-10 vs 2026-12-11 trap above), and exclude
   already-verified seats from each new sample by name so proofs are
   never double-counted.

**Winner: rule 1, executed first** — identity replay (this study's
12/12 rest replay) is the only step that turns "18 landed" from a claim
into a tabulated fact; rules 2-5 then stop that fact being over-quoted.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_26121200455208fc78 (git42 allocation, checker-named git42/31/33, reader 18-list, freeze) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `tests/test_wave18_proof_sample_1210.py` (checker-named six :145-146, sampled-10 table, SEEN 274-628) | 2026-12-11 | tool |
| S3 | `tests/test_drain18_order_1210.py` (git block 05:22:04Z-05:25:10Z, hub window, 12 exact LANDED, lags 317->189 s) | 2026-12-11 | tool |
| S4 | `tests/test_wave18_feeder_rows_1210.py` (git20 SEEN clock 05:01:12Z, 1606 s derivation :390) | 2026-12-11 | tool |
| S5 | `tests/test_own_seen626_landing_1210.py` (git2 438 s explicitly unlabelled :93; n=5 SEEN stats) | 2026-12-11 | tool |
| S6 | `tests/test_wave25_proof_completion_1210.py` (verify-the-unnamed-rest form, PASS-ID/PARTIAL-NOTE tiers) | 2026-12-11 | tool |
| S7 | `studies/evidence-sha-discipline-1210.md` (which SHA proves what) | 2026-12-11 | tool |
| S8 | `superleader/files_disjoint.py:103-107` prose-FILES parse (scope note) | 2026-12-08 | tool |
| S9 | git replay at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff` (resolve/ancestor/subject/file/committer UTC for all 18 SHAs) | 2026-12-12 | tool (measured) |

9 dated sources, all within 60 days of 2026-12-12. Hub note seconds are
S1-tier (brief-stated); only git identity (S9) was re-measured in this clone.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-proof-rest-1210.md`
-> `52` (exit 0; >=5 required, measured 2026-12-12). Freshness
`python3 tools/study_freshness_check.py studies/wave18-proof-rest-1210.md`
-> exit 0, no STALE line. `git status` shows only this study file added
by this row (harness `opencode.json` edit pre-existing, not committed).

Files: studies/wave18-proof-rest-1210.md
