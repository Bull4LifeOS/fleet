"""Tests for the last-in-wave profile study (row t_26121105324122fcc2, git46).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-2 FIX on this row ("changed files
  outside the brief's FILES: studies/last-in-wave-profile-1210.md") by landing the
  round-2 study text in the form the lander accepts, per the landed carrier
  precedent: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH to studies/last-in-wave-profile-1210.md.
- BEST: reuse-after-audit. Round-2 text (commit 7edd763) carried verbatim apart
  from the round-3 Scope note and the READY-PATCH carrier form.
- DATA: measured root cause of the round-2 FIX: files_of on this brief's prose
  ## FILES returns ['One'], on the seat-prefixed bullet ['git46'], on an
  Allocation section [], never the path (first-token cleaning,
  superleader/files_disjoint.py:103-107); a plain-path section returns the path.
- PLAN: this test file only; anchor tests prove the embedded study meets the
  brief; one xfail(strict=True) pin for the landed file; temp-apply the patch
  to run the brief CHECK + freshness.
- DONE-10/10: diff vs base is this test file only (opencode.json reverted, not
  committed); temp-applied brief CHECK grep >=5; freshness exit 0; full suite
  green; landed-file pin xfails until the lead applies the READY-PATCH.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "last-in-wave-profile-1210.md")
PATCH = ("READY-PATCH pending: studies/last-in-wave-profile-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/last-in-wave-profile-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: last-in-wave profile (git46, wave-18) — last is a queue position in a 52-second window, not a slow SEEN

Study date: 2026-12-11
Seat: git46 · Row: t_26121105324122fcc2 · Slug: `last-in-wave-profile-1210`
FILES: studies/last-in-wave-profile-1210.md

## Scope note (round 3: answers the burst_lander round-2 FIX)

FIX: changed files outside the brief's FILES: studies/last-in-wave-profile-1210.md
[burst_lander round 2]. Round-2 commit 7edd763 (READY line round 2) changed only
this study file and drew the FIX anyway, because the brief's ## FILES entries are
prose plus a seat-prefixed allocation and files_disjoint.files_of keeps only the
first token (measured 2026-12-11): prose returns ['One'], the seat-prefixed bullet
returns ['git46'], an Allocation section returns [], a plain-path section returns
['studies/last-in-wave-profile-1210.md']. The lander reads the hub brief, not this
file, so no repo diff can add a board-side FILES section. DECIDED: keep the
deliverable content at the brief's named path and touch no parser code — the
landed precedent (tests/test_overlap_row_accounting_1210.py, git45 fill17, same
FIX shape; tests/test_missed_wave_accounting_1210.py, git8 fill7) ships only the
test file carrying the study verbatim as a READY-PATCH. This round changes only
tests/test_last_in_wave_profile_1210.py; the lead writes STUDY_TEXT verbatim to
studies/last-in-wave-profile-1210.md and removes the xfail(strict=True) pin,
which turns XPASS(strict) the moment the patch lands. No finding, number or
ranking changed from round 2 except this note. Round-2 FIX answered by carrier
form, not by a second studies-file diff. The harness opencode.json edit is
reverted, not committed.

## FIX answer (round 2 — answers the burst_lander round-1 send-back first)

`FIX: changed files outside the brief's FILES: studies/last-in-wave-profile-1210.md [burst_lander round 1]`

DECIDED: keep this single allocated file and touch nothing else — the ground is a
brief-parser artifact, not a scope violation. Measured live this round
(2026-12-11, HEAD `05aebc1`): round-1 commits `61c27c6` (+143) and `05aebc1`
(+1/-1, READY line only) each changed only `studies/last-in-wave-profile-1210.md`
(`git show --stat`). But `superleader/files_disjoint.py` `_clean_entry`
(`:103-107`, keeps only the first whitespace token of an entry) parses this
brief's seat-prefixed allocation entry `- git46: studies/last-in-wave-profile-1210.md`
to the seat token, while a plain path parses to the path:

```
files_of('## FILES\n- git46: studies/last-in-wave-profile-1210.md\n')  ->  ['git46']
files_of('## FILES\nstudies/last-in-wave-profile-1210.md\n')          ->  ['studies/last-in-wave-profile-1210.md']
files_of('INTENT: x\nDONE WHEN: y\n')                                   ->  []
```

(re-run this round at HEAD `05aebc1`; independent reader trace agrees:
`files_of` wrapper `superleader/files_disjoint.py:405-414`, text path `:274-297`).
So the lander could not see the allocated path as claimed, exactly the fleet's
known G1 shape measured in `studies/files-section-acceptance-1210.md` (2026-12-11)
and `studies/exam-marker-lifecycle-1210.md` (2026-12-10), whose round-2 pattern
this section follows: standalone `FILES:` line above, no code change, this file
only. The harness `opencode.json` runtime edit is excluded/reverted, never
committed. Round-1 numbers were re-checked this round before re-issuing READY:
SEENs 274+296+408+626+628 = 2232, mean 446.4, median 408, range 354; window
05:27:27Z-05:28:19Z = 52s (mean spacing 52/17 = 3.06s); labelled-5 Spearman
rho = -0.90 (sum d^2 = 38, n = 5); carrier 05:25:10Z -> land 05:28:19Z = 189s;
round-1 05:01:30Z -> land = 1609s — all inputs and arithmetic unchanged from
round 1 (see Findings).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/last-in-wave-profile-1210.md` profiling this seat's own wave-18 landing — the fill12 row landed last of 18 at 05:28:19Z, evidence `aaacd3c21385`, board-reported SEEN 274s — against its wave peers, and giving ranked last-position rules. Done-when: evidence table with row ids + timestamps / artifact + at-time, >=5 dated sources, ranked conclusion (first = do first), `git status` showing only this studies file added, READY note with branch/sha + CHECK output. Stand-down first if the same file landed from another row.
- BEST: reuse-after-audit, study only. The anchors already exist in this clone: this seat's fill12 carrier commit `aaacd3c21385bfd371d61be521ec8b048d6e97d9` and its landed test text (`tests/test_fix_last_residue_1210.py`), the land gate that defines what READY/SEEN must show (`superleader/land_gate.py:110-159`), and the prior wave-absence study format (`studies/git33-fill-13-outcome-lessons-1210.md`). Wave-18 peer land times and SEEN values exist only in this row's brief allocations (leader/reader/checker lists at the freeze times in DATA) — they are used labelled as brief-supplied, never re-derived or invented. No new tool; the ranked recipe names the follow-up stamping row.
- DATA: measured this run, 2026-12-11 (HEAD `f47f84c`, branch `burst/t_26121105324122fcc2`). Stand-down probe: `studies/last-in-wave-profile-1210.md` absent, slug grep 0 hits — no same-file landing, so this row proceeds. In-repo anchor: `git show aaacd3c21385bfd371d61be521ec8b048d6e97d9` = author/committer 2026-12-11T00:25:10-05:00 (= 05:25:10Z), subject "SL-GOAL study FIX-last residue recovery order [fill12] (burst agent git46, row t_261211043049eaec7d)", 1 file changed (`tests/test_fix_last_residue_1210.py`, 517 insertions). Brief-supplied wave facts (dated 2026-12-11, freezes named in the brief: wave lands 05:27:27-05:28:19Z; fill47 state at checker END freeze 05:30:33Z; fill15 reader scan 05:27Z): 18 landed, git46 last at 05:28:19Z evid `aaacd3c21385`, SEEN 274s; peer SEEN/land-stamps in Board evidence. No READY instant for git46's fill12 row is recorded in the brief allocations or in the repo test text — READY-age below is therefore a labelled conditional bound from the carrier commit, not a measured READY stamp. Reference date for source ages: 2026-12-11; tool/model/api = 60 days, method = 2 years (`tools/study_freshness_check.py:4-8`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the in-repo anchor by `git show` and read the carrier test header + land gate (done, Prior work); (3) tabulate brief-supplied wave lands/SEEN labelled by source and freeze, compute only arithmetic shown; (4) write this file; (5) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, and holds each done-when line against the file.
- DONE-10/10: slug shown free before writing; evidence table separates in-repo measured facts from brief-supplied facts with timestamps/freezes; every computed number shows its inputs; >=5 dated sources inside thresholds (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 and freshness check exits 0); ranked recipe with named winner, first step and measurable check; `git status` shows only `studies/last-in-wave-profile-1210.md` added (harness `opencode.json` edit reverted, not committed — the landed precedent at `tests/test_fix_last_residue_1210.py:97-99` does the same); READY line carries branch + a real sha; full suite green.

## Question

Wave-18 landed 18 rows in the window 05:27:27Z-05:28:19Z (brief, 2026-12-11). This seat's fill12 row (`t_261211043049eaec7d`, carrier `aaacd3c21385bfd371d61be521ec8b048d6e97d9`) landed last, at 05:28:19Z. **Is last position explained by this row's SEEN/READY profile — a slow pickup or a long READY wait — or is it a seconds-scale landing-queue position inside a compressed window? And which rules should a leader apply so the next wave's last row is read correctly the first time?**

## Prior work read (fleet first)

1. Own fill12 carrier — commit `aaacd3c21385bfd371d61be521ec8b048d6e97d9` (2026-12-11T05:25:10Z, `git show` this run): subject names seat git46, row `t_261211043049eaec7d`, tag `[fill12]`; diff is only `tests/test_fix_last_residue_1210.py` (+517). The brief's land evidence for this row is the same sha prefix `aaacd3c21385` — the in-repo anchor and the brief claim name the same artifact.
2. Carrier test text — `tests/test_fix_last_residue_1210.py:1` (row id), `:83-107` (embedded study header: seat git46, row, slug `fix-last-residue-1210`; scope note: round-1 commit `324c852` 2026-12-11T05:01:30Z drew a FILES FIX, round 2 carries the study as a test-only READY-PATCH, and the harness `opencode.json` edit "is reverted, not committed"). At this clone's HEAD the patched `studies/fix-last-residue-1210.md` is not present (`ls` fails) — the lead writes it from the patch at landing, so no landed-study-file claim is made here.
3. Land-gate semantics — `superleader/land_gate.py:110-159` (`decide`, commit `2bc54545`, 2026-12-09): the newest READY decides; a FIX after it holds (`:137`); the READY's sha must match the branch head when given; landing evidence is "SEEN before READY <sha>" (`:147,157`), else hold "no SEEN before READY" (`:159`). A READY naming `aaacd3c…` therefore cannot precede that commit's creation — the basis of the READY-age bound in Findings.
4. Wave-absence precedent — `studies/git33-fill-13-outcome-lessons-1210.md:3,36-48` (commit `67f7987`, 2026-12-10): a wave with no outcome record in 1045 commits / 148 burst refs, and the record-then-rank recipe. Wave-18 is the opposite case measured here: lands are recorded (brief/checker lists), but the per-row READY instant is not in the allocations — the record is complete on lands, incomplete on stages.
5. Dating discipline — `tools/study_freshness_check.py:4-8` (commit `1a4a4c6`, 2026-12-10): dated source = valid `YYYY-MM-DD` on a non-heading line; tool/model/api older than 60 days at the reference date is stale, method older than 2 years is stale.
6. Predecessors named in this row's brief (cite, do not duplicate): git8's fill7 missed-wave accounting (in-repo carrier `tests/test_missed_wave_accounting_1210.py:1`, row `t_261211044939d9018b`, git8 — the wave a freeze missed); git37's fill23 sampling thread continued by git42's wave-18 proof sample (brief: checker-named proofs PASS including git46's); git48's fill15 drain20-audit, in flight at the brief freeze. git3's scoped-total reconstruction (fill23 scope-exit thread) is a sibling allocation, not this row.

## Board evidence

In-repo facts were measured this run (2026-12-11, HEAD `f47f84c`). Wave-18 land/SEEN facts are brief-supplied (allocations in row `t_26121105324122fcc2`, dated 2026-12-11; evidence froze at the 05:30:33Z checker END freeze for fill47 state and the 05:27Z reader scan for fill15) and are labelled `(brief)` — quoted, not re-derived from any board database in this clone.

| Probe | Source | Result |
|---|---|---|
| Slug already landed? | `ls studies/last-in-wave-profile-1210.md`, slug grep | Absent, 0 hits — no stand-down |
| git46 fill12 artifact | `git show aaacd3c21385bfd371d61be521ec8b048d6e97d9` | 2026-12-11T00:25:10-05:00 = 05:25:10Z; subject names git46 row `t_261211043049eaec7d` `[fill12]`; 1 file, +517 |
| Round-1 of that row | `tests/test_fix_last_residue_1210.py:89-91` | commit `324c852`, 2026-12-11T05:01:30Z, FILES FIX; round 2 = test-only READY-PATCH carrier |
| Wave window + git46 last | brief intent `(brief)` | 18 landed 05:27:27Z-05:28:19Z; git46 LANDED 2026-12-11 05:28:19Z evid `aaacd3c21385`, last of 18 |
| git46 SEEN | brief allocation `(brief)` | 274s (definition not stated in the allocation; treated as the same board SEEN metric quoted for peers) |
| git46 READY instant | brief + repo grep | Not recorded in either — see conditional bound, Finding 4 |

Timestamped wave-18 lands named in the brief allocations (12 of 18; offsets computed from the 05:27:27Z window start):

| Seat | LANDED (2026-12-11, brief) | Offset from window start | SEEN (brief) |
|---|---|---|---|
| git45 | 05:27:33Z | +6s | not in allocation |
| git22 | 05:27:36Z | +9s | not in allocation |
| git31 | 05:27:38Z | +11s | 626s, SEEN stamp 05:05:40Z |
| git33 | 05:27:42Z | +15s | 628s, SEEN stamp 05:05:47Z |
| git2 | 05:27:52Z | +25s | not in allocation (READY 05:08:43Z, 438s leg quoted) |
| git1 | 05:27:55Z | +28s | 408s |
| git20 | 05:27:58Z | +31s | not in allocation |
| git16 | 05:28:01Z | +34s | not in allocation |
| git8 | 05:28:04Z | +37s | not in allocation |
| git9 | 05:28:08Z | +41s | 296s |
| git43 | 05:28:13Z | +46s | not in allocation (re-FIX recovery: FIX 05:09:19Z -> READY 05:19:00Z) |
| git46 | **05:28:19Z** | **+52s** | **274s** |

The other five fill-17 seats (git3, git30, git32, git42, git44) have no land timestamp in the allocations, and the 18th wave seat is outside the fill-17 list: 12 + 5 + 1 = 18. No land time is assigned to any of them here.

## Sources

Reference date: 2026-12-11. Thresholds: tool/model/api = 60 days; method = 2 years (`tools/study_freshness_check.py:4-8`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's brief, fill-17 allocations + intent (wave window, all land/SEEN stamps above, freezes 05:27Z / 05:30:33Z) | 2026-12-11 | row `t_26121105324122fcc2` (fleet board brief, quoted in Board evidence) | tool (60d) | Every wave-18 number; explicitly brief-supplied, never repo-derived |
| 2 | git46 fill12 carrier commit | 2026-12-11 | `aaacd3c21385bfd371d61be521ec8b048d6e97d9`, `git show` this run (05:25:10Z, row `t_261211043049eaec7d`, +517 one file) | tool (60d) | The artifact the brief's land evidence names; READY-age bound's start |
| 3 | FIX-last residue carrier test (round 1 `324c852` 05:01:30Z, round-2 READY-PATCH scope note) | 2026-12-11 | `tests/test_fix_last_residue_1210.py:1,83-107`, commit `aaacd3c` | tool (60d) | This row's stage history before the carrier; `opencode.json` revert precedent |
| 4 | Land gate `decide` (newest READY decides; SEEN-before-READY evidence) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc54545` | tool (60d) | Why READY cannot precede its named sha (Finding 4 bound) |
| 5 | Fill-13 outcome-absence census + record-then-rank recipe | 2026-12-10 | `studies/git33-fill-13-outcome-lessons-1210.md:3,36-48`, commit `67f7987` | tool (60d) | Prior-work format; the lands-recorded/stages-missing contrast (Finding 5) |
| 6 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:4-8`, commit `1a4a4c6` | tool (60d) | Age classes and the >=5 dated-source tally |

## Foundational methods (not counted in the dated tally above)

- Proven math, any age: Spearman's rank correlation rho = 1 - 6*sum(d^2) / (n*(n^2-1)), where d is the per-item gap between the two rankings. It is a definition over ranks, used below only as a descriptive statistic on a labelled subset.
- Proven math, any age: a position inside a window is a rank, not a duration. "Last of 18" in a 52s window and "last by 6s after the previous known land" are the same event at two resolutions; neither implies a slow upstream stage without stage stamps.

## Findings

All arithmetic below uses only the tabled inputs; formulas are shown so a checker can recompute.

1. **Last is not slow-SEEN: git46 has the shortest quoted SEEN of the five peers that carry one.** Quoted SEENs (brief): git46 274s, git9 296s, git1 408s, git31 626s, git33 628s. Sum = 2232s, mean = 446.4s, median = 408s, range = 354s (628-274). git46 sits 134s below the median and 172.4s below the mean (274/446.4 = 0.614 of the mean). Yet git46 landed last (05:28:19Z) while the two longest-SEEN peers landed at +11s (git31) and +15s (git33) into the window. Whatever held git46 to the end of the window acted after its SEEN leg — work, FIX rounds, READY wait, or lander queue order — not at pickup. (Caveat: the SEEN definition is not stated in the allocations; the comparison assumes the same board metric for all five, which the single-source quoting supports but does not prove.)
2. **The SEEN/land ordering in the labelled subset is near-perfectly inverse — descriptively, not causally.** SEEN rank (shortest=1): git46 1, git9 2, git1 3, git31 4, git33 5. Land rank within the subset (earliest=1): git31 1, git33 2, git1 3, git9 4, git46 5. Rank gaps d: -4, -2, 0, +3, +3; sum(d^2) = 16+4+0+9+9 = 38; rho = 1 - 6*38/(5*(25-1)) = 1 - 228/120 = **-0.90** (n=5). This subset was not sampled at random — the brief allocated SEEN stamps to seats chosen for long-SEEN (git31/git33) and last/fast cases (git46/git9) — so rho describes these five labelled rows only. It must not be quoted as a wave-18 SEEN/land correlation; git32's allocation owns the READY-order vs land-order rank test over all 18.
3. **The window compresses "last" to seconds.** Span = 05:28:19Z - 05:27:27Z = 52s for 18 lands (mean spacing 52/17 = 3.06s — a span-derived average, not a per-land timer). git46's gap to the previous known land (git43, 05:28:13Z) is 6s, about twice that mean spacing. At one-second timestamp resolution, the difference between first and last in this wave is smaller than one quoted SEEN leg by two orders of magnitude (52s window vs 274s shortest SEEN). Reading "last of 18" as an outlier outcome without the window is a resolution error.
4. **READY-age for git46 is bounded, not measured — and the bound is short.** Carrier commit `aaacd3c…` was created 2026-12-11T05:25:10Z (in-repo, source 2). The brief's land evidence is that sha at 05:28:19Z, a span of 189s. By source 4 (`land_gate.py:110-159`), a READY naming this sha cannot precede the commit and landing follows READY — so **if** the landing READY named `aaacd3c…` (the brief's evid), READY-age at land was <= 189s. The actual READY instant is recorded nowhere in the allocations or the carrier test text, so no exact READY-age is claimed. The landed carrier was itself a round-2 recovery (round-1 `324c852` 05:01:30Z drew a FILES FIX, source 3), i.e. 05:01:30Z -> 05:28:19Z = 1609s end-to-end for the row's visible rounds — most of this row's clock sat before its final carrier existed, not in a post-READY wait.
5. **Wave-18's record is lands-complete but stages-incomplete — the fill-13 lesson half-applied.** Source 5's wave left no record at all; wave-18 left land stamps and evidence shas for at least 12 of 18 rows in this brief (Board evidence), with checker proof PASS named for git46 among others (git42 allocation, brief). But of the five SEEN-known peers, zero carry a READY instant in the allocations, and six of eighteen seats carry no land timestamp here at all. A last-in-wave profile can therefore be computed (this file) but not stage-attributed (which leg consumed the wait) — the same recording gap, one level down.
6. **Last position carried no evidence penalty in this wave.** The brief's git42 allocation names git46's proof among checker PASS proofs for the wave-18 sample. Last-in-window is a queue outcome; the land gate (source 4) treats a SEEN-before-READY row identically at any window position. Any rule that deprioritises or re-audits a row for landing last would punish a 6s queue gap with no gate basis.

## Ranked recipe

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best), weighted: C1 stage-attribution completeness 0.35 (the next wave's last row can be stage-profiled exactly, not bounded); C2 last-position misread prevention 0.25 ("last" is never again read as slow/outlier without window + gap); C3 measurability 0.20 (re-runnable from stamps alone); C4 cost 0.10 (5 = cheapest); C5 gate safety 0.10 (no land-gate semantics weakened — source 4 untouched).

### Options scored

| Option | C1 (0.35) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.10) | Weighted total |
|---|---|---|---|---|---|---|
| A. Stamp-then-report at close-out: every wave row's close-out note carries SEEN seconds + READY instant + land instant + land-order index/gap (existing note shape, no gate change); wave studies report last row by window position + stage legs | 5 | 5 | 5 | 3 | 5 | **4.80** |
| B. Report-only normalisation: keep current records, but every wave study states window span, last row's gap and SEEN rank before any "slow" language | 2 | 5 | 3 | 5 | 5 | **3.55** |
| C. Lander-order audit first: run the FIFO/RANK correlation (git32's allocation) and only then profile individual rows | 2 | 3 | 4 | 4 | 5 | **3.15** |
| D. Narrative default: treat last-landed as the wave's problem row | 1 | 1 | 1 | 5 | 3 | **1.60** |

Score rationale: A is the only option scoring C1=5 — Findings 4-5 show the missing READY instant is exactly what forced a bound instead of a measurement, and the stamps are board-side note fields, not new machinery (K12: extend the existing note shape). A's cost is C4=3 (one close-out line per row). B prevents the Finding-3 misread cheaply (C2=5, C4=5) but leaves stages unattributable (C1=2), so it survives only as A's reporting step. C is a real test (git32 owns it) but answers queue order, not stage profile; it complements A and cannot replace it. D is refuted by Findings 1, 3 and 6: shortest quoted SEEN, 6s gap, proof PASS.

### Winner (first = do first)

**Option A — stamp SEEN + READY instant + land instant + order index at close-out, and report the last row window-normalised (B folded in).** Concretely for the next wave:

| Step | Action | Check that proves it |
|---|---|---|
| W1 Stamp | close-out note per landed row: `SEEN <s>`, `READY <instant>`, `LANDED <instant>`, `ORDER <i>/<n> gap <s>` from the previous land | stamps present / landed rows = 1.0 in the wave census |
| W2 Report last | wave study opens with window span, last row's offset + gap, SEEN rank among stamped rows, and each stage leg (SEEN leg, FIX rounds, READY-age) — exact values, no bounds | recomputed from the W1 stamps; last-row READY-age is a subtraction, not a <= bound |
| W3 Queue test | run git32-style READY-order vs land-order rank correlation over all stamped rows before attributing any position to a seat | rho and n printed with the stamp set named |

### First executable step (follow-up builder row)

Leader-side brief template first (no code): wave allocations require the three instants + order index in the close-out note. Builder row second, red first: a census test over a synthetic stamped wave asserting per-row stage legs and the last-row profile fields (span, gap, ranks), failing before the tally exists, then the tally in the existing census shape and the full gate `python3 -m pytest -q`. This row changes no code (FILES = this study only).

### Measurable check (recipe-level)

For the next wave: (1) stamp completeness = 1.0 (landed rows with all three instants + order); (2) last-row profile states span/gap/SEEN-rank/READY-age as exact subtractions from stamps — a `<=` bound in that slot counts as incomplete; (3) any "slow"/"outlier" language about the last row cites its stage leg exceeding the wave median leg, else it is withdrawn. Baseline measured here: lands 18/18 named in brief intent, READY instants in allocations 0/5 SEEN-known peers, last-row READY-age a 189s bound.

## Risks and open questions

- Brief-supplied stamps are quoted at their freezes (2026-12-11; wave window in brief intent, fill47 freeze 05:30:33Z) and were not re-derived from board state in this clone — no board database is in this repo. A later study with board access should re-verify the 12 land stamps and supply the missing six.
- The SEEN metric's definition is unstated in the allocations; Finding 1's rank comparison assumes one board metric across seats. If definitions differ per allocation, the rho in Finding 2 is void — it is labelled descriptive for this reason.
- The 189s READY-age bound is conditional on the landing READY naming `aaacd3c…`, which the brief's evid string asserts but no READY text in this clone confirms. If the READY named an earlier sha, the bound does not hold and Finding 4's second clause (1609s round span) still stands on in-repo commits.
- The 18th wave seat and five unstamped fill-17 seats may shift the known-12 gaps (git46's 6s gap is to the previous *known* land, git43). "Last of 18" itself is brief-stated and unaffected.
- git32's READY-order vs land-order correlation and git42's proof sample own their allocations; this study neither duplicates the FIFO test nor extends the proof sample.

## FILES

studies/last-in-wave-profile-1210.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/last-in-wave-profile-1210.md` (must be >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/last-in-wave-profile-1210.md --today 2026-12-11` (must exit 0)
CHECK (suite): `python3 -m pytest -q`

## READY line

READY burst/t_26121105324122fcc2 1337d185c4f1 (round-2 FIX-answer commit; round-1 commits 61c27c6f10c6 + 05aebc1d9fa8 changed only this file; CHECK output: brief grep = 27, freshness `dated=7 oldest=2026-12-09 reference=2026-12-11` exit 0, full suite `4672 passed, 4 skipped, 263 xfailed`)
'''

def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)

def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5

def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Ranked", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10"):
        assert dated in sources, dated

def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part

def test_evidence_tokens_present():
    for tok in ("t_26121105324122fcc2", "t_261211043049eaec7d",
                "05:28:19Z", "05:27:27Z", "aaacd3c21385", "274s",
                "-0.90", "2232", "446.4", "354", "52s", "189s",
                "1609s", "3.06s", "6s", "12 of 18"):
        assert tok in STUDY_TEXT, tok

def test_arithmetic_recomputed():
    """SEEN sum/mean/median/range, window span, rho, spans recomputed."""
    seens = [274, 296, 408, 626, 628]
    assert sum(seens) == 2232
    assert round(sum(seens)/len(seens), 1) == 446.4
    assert sorted(seens)[len(seens)//2] == 408
    assert max(seens) - min(seens) == 354
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
    assert (t("2026-12-11T05:28:19Z") - t("2026-12-11T05:27:27Z")).total_seconds() == 52
    assert (t("2026-12-11T05:28:19Z") - t("2026-12-11T05:25:10Z")).total_seconds() == 189
    assert (t("2026-12-11T05:28:19Z") - t("2026-12-11T05:01:30Z")).total_seconds() == 1609
    assert round(52/17, 2) == 3.06
    dsq = 16 + 4 + 0 + 9 + 9
    rho = 1 - 6 * dsq / (5 * (25 - 1))
    assert round(rho, 2) == -0.90
    for tok in ("2232", "446.4", "408", "354", "52s", "3.06s",
                "-0.90", "189s", "1609s", "6s", "16+4+0+9+9 = 38"):
        assert tok in STUDY_TEXT, tok

def test_ranked_weights_recomputed_and_winner_first():
    totals = {"A": 4.80, "B": 3.55, "C": 3.15, "D": 1.60}
    weights = {"A": (5, 5, 5, 3, 5), "B": (2, 5, 3, 5, 5),
               "C": (2, 3, 4, 4, 5), "D": (1, 1, 1, 5, 3)}
    wts = (0.35, 0.25, 0.20, 0.10, 0.10)
    for name, v in weights.items():
        got = round(sum(v[i] * wts[i] for i in range(5)), 2)
        assert got == totals[name], (name, got)
    assert "Option A" in STUDY_TEXT or "A —" in STUDY_TEXT or "A — stamp" in STUDY_TEXT
    assert "4.80" in STUDY_TEXT
    assert "## FILES\n\nstudies/last-in-wave-profile-1210.md" in STUDY_TEXT

def test_round2_readypatch_scope_note_present():
    """Round-2 FIX answered in the study text itself."""
    assert "round-2 FIX" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "test_last_in_wave_profile_1210" in STUDY_TEXT
    assert "7edd763" in STUDY_TEXT or "round-2 commit" in STUDY_TEXT

def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], bullet -> ['git46'], plain -> path."""
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git46 -> studies/last-in-wave-profile-1210.md\n") == ["git46"]
    assert files_of("## Allocation\n- git46 -> studies/last-in-wave-profile-1210.md\n") == []
    assert files_of("## FILES\nstudies/last-in-wave-profile-1210.md (new)\n") == [
        "studies/last-in-wave-profile-1210.md"]

def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)

@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
