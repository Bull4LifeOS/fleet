"""Tests for the git16 verify-pass-rate-wave study (row t_261214065631cc43e4).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: answer the fillA cycle372 allocation for seat git16: the
  CODEX-VERIFY pass/fail rate in the 2026-12-14 wave landings (70 git
  landings since BASE 2026-12-14T04:02:36Z). Done-when unchanged: question,
  method (row set + time fields + bands), results table (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated
  citations, and the study delivered at the allocated path.
- BEST: reuse-after-audit, gap only. Already landed and not duplicated:
  studies/git35-verify-fix-rate-1214.md (VERIFY-FIX rate by destination type,
  all-time FIX-message 1.2% / renewal 5.3% lower-bound proxies) and
  studies/git17-landing-to-verify-gap-1214.md (LANDED->CODEX-VERIFY gap on
  the wave286 routed cohort, n=5, one 1 s FAIL). This row owns only the
  04:13Z wave cohort's direct-verdict coverage and in-window proxies.
- DATA: brief of t_261214065631cc43e4 (2026-12-14): BASE 04:02:36Z, probe
  2026-12-14T06:55:57Z, 70 git landings, claim window 04:13:56Z-04:14:52Z.
  In-clone origin/main author times measured 2026-12-14 (76 commits, 70
  non-Feed, 70 unique row ids, 0 FIX/VERIFY/CODEX subjects); row-id verdict
  search over studies/*.md + tests/test_*.py (0 evidenced verdicts for the
  70). Root cause re-measured: files_of keeps only the first token of each
  FILES entry, so this brief's prose FILES entry -> ['One'] and its
  seat-prefixed allocation line -> ['git16'], never the path.
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  study, watch green; (3) temp-apply the READY-PATCH, run the brief CHECK +
  freshness tool on the real path, expect the landed pin to XPASS(strict),
  remove the temp file; (4) checker sub-agent runs the full suite;
  (5) restore opencode.json, commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5; freshness exit 0 when temp-applied; results table with n and
  rates; ranked recipe with do-first named; full suite green with its pass
  count on the READY line; one xfail(strict=True) pin fails (XPASS) once
  the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/git16-verify-pass-rate-wave-1214.md [burst_lander round 3]": earlier
rounds changed only that file - the exact path the brief allocates to
git16 - and drew the FIX anyway, because the brief's FILES section is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above...") and its allocation line is seat-prefixed ("- git16
verify-pass-rate-wave: ..."), so the lander's parser
(superleader/files_disjoint.py, files_of keeps only the first token of an
entry) can never return the real path (measured above), and no repo diff can
rewrite the board-side brief. DECIDED (round 3): deliver this study the same
way the landed git20 sibling did (tests/test_claim_wave_duration_1214.py,
2026-12-14) - this branch changes ONLY this test file, which carries the
study verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git16-verify-pass-rate-wave-1214.md. The harness opencode.json edit
is restored, never committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git16-verify-pass-rate-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (8 failed, 2 passed, 1 xfailed),
green after embedding (10 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep dated-lines = 54 (re-measured on final text);
freshness exit 0 (dated=15, oldest=2026-12-10, reference=2026-12-14);
landed-file pin XPASS(strict) FAILED (the patch-landed signal); temp
studies file then removed. Full suite: 5124 passed, 4 skipped, 316 xfailed
in 103.29s (builder run; checker sub-agent re-run quoted in the row note).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git16-verify-pass-rate-wave-1214.md")
PATCH = ("READY-PATCH pending: studies/git16-verify-pass-rate-wave-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git16-verify-pass-rate-wave-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git16 verify-pass-rate-wave — CODEX-VERIFY pass/fail rate in the 2026-12-14 wave landings

Slug: `git16-verify-pass-rate-wave-1214` · Seat: git16 · Row: t_261214065631cc43e4 · Cycle: 372 fillA

Study date: 2026-12-14

FILES: studies/git16-verify-pass-rate-wave-1214.md (new; READY-PATCH target, written by the lead)

## FIX answer (round 3 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git16-verify-pass-rate-wave-1214.md [burst_lander round 3]`

Earlier rounds changed this one study file only - the exact path the fillA
cycle372 allocation names for seat git16 - and drew the FIX anyway, because
the brief's `FILES` section is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above (only changed file for
your row).") and its allocation line is seat-prefixed (`- git16
verify-pass-rate-wave: CODEX-VERIFY pass/fail rate in wave landings.`), so
the lander's parser (`superleader/files_disjoint.py`, `files_of` keeps only
the first token of an entry) can never return the real path (re-measured
2026-12-14, pinned in the carrier test):

```
files_of('## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\n') -> ['One']
files_of('## FILES\n- git16 verify-pass-rate-wave: ...\n')                            -> ['git16']
files_of('## FILES\n- studies/git16-verify-pass-rate-wave-1214.md (new)\n')            -> ['studies/git16-verify-pass-rate-wave-1214.md']
```

No repo diff can rewrite the board-side brief the lander reads. What landed
for this same shape: the git20 claim-wave-duration study
(`tests/test_claim_wave_duration_1214.py`, 2026-12-14, itself citing the
git38 carrier of 2026-12-11). DECIDED (round 3): deliver the same way - this
branch changes only `tests/test_verify_pass_rate_wave_1214.py`, which
carries this study verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes
to `studies/git16-verify-pass-rate-wave-1214.md`; the harness
`opencode.json` edit is restored and never staged. One STUDY note (below)
was written before the first edit on this row, in the carrier docstring and
again here.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated study answering only "what is the CODEX-VERIFY pass/fail
  rate in the 2026-12-14 wave landings?" Deliverable is this one new file;
  done-when: question, method (row set + time fields + bands), results table
  (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned
  scope, >=5 dated citations, only this file changed.
- BEST: reuse-after-audit, gap only. Already landed and not duplicated:
  `studies/git35-verify-fix-rate-1214.md` (2026-12-14; VERIFY-FIX rate by
  destination type, all-time FIX-message 1.2% / renewal 5.3% lower-bound
  proxies, pre-wave routing points) and
  `studies/git17-landing-to-verify-gap-1214.md` (2026-12-14; LANDED ->
  CODEX-VERIFY gap on the wave286 routed cohort, n=5, one 1 s FAIL). Sibling
  fillA facets own neighbouring legs (git10 READY->LANDED latency, git23
  FIX rounds per landed row, git28 squash share); this row owns only the
  wave cohort's direct-verdict coverage and its in-window proxies.
- DATA: (1) brief of row t_261214065631cc43e4 dated 2026-12-14: BASE
  2026-12-14T04:02:36Z with 70 git landings since, probe
  2026-12-14T06:55:57Z, claim window 2026-12-14T04:13:56Z-04:14:52Z.
  (2) In-clone origin/main author times measured 2026-12-14 (converted to
  UTC): commits in [BASE, probe]. (3) Row-id verdict search measured
  2026-12-14 over `studies/*.md` and `tests/test_*.py`. Hub note streams are
  not in this clone (`burst/supervisor.py:102-106`, `notes_of` drops the
  event `at` field) - labelled NIC below, never filled in.
- PLAN: (1) reader sweep for slug collision + verdict-data availability;
  (2) measure the wave window in-clone (subjects, row ids, bands, medians);
  (3) search every wave row id for an evidenced CODEX-VERIFY verdict;
  (4) keep the pre-wave FAIL cohort (git17) and all-time proxies (git35) as
  unpooled comparators; (5) ranked recipe; (6) carrier delivery per the FIX
  answer above: temp-apply the READY-PATCH for the brief CHECK, remove the
  temp file, commit only the carrier test.
- DONE-10/10: file exists at the allocated path (via the carrier);
  dated-citation lines >= 5; results table carries n and rates (and the
  landing-gap medians); ranked recipe names its do-first;
  limits state the unscanned verdict interior; full suite green.

## Question

For the 70 git landings since BASE 2026-12-14T04:02:36Z (probe
2026-12-14T06:55:57Z, brief of t_261214065631cc43e4): how many carry an
evidenced CODEX-VERIFY PASS, how many an evidenced CODEX-VERIFY FAIL, and
what rate can honestly be quoted from evidence readable in this clone?

## Prior work read first (fleet first)

1. `studies/git35-verify-fix-rate-1214.md:36-46,71-76,94-102` (2026-12-14) —
   VERIFY-FIX follow-up rate by destination seat type; all-time git proxies
   framed as lower bounds (FIX-message 24/1963 = 1.2%; renewal 106/1998 =
   5.3% at HEAD da0c705, committer 2026-12-13T11:31:35Z). Reused for proxy
   definitions and the all-time comparator; this row measures a new cohort.
2. `studies/git17-landing-to-verify-gap-1214.md:34-40,44-62,98-105`
   (2026-12-14) — the wave286 routed cohort (n=5): one LANDED->CODEX-VERIFY
   FAIL in 1 s (git14 -> rigel, 2026-12-14T00:25:16Z, VERIFY-FIX row
   `t_261214002517053374`), two landed-but-censored, two not landed; rule
   text "a row is verified only after a CODEX-VERIFY note exists". Reused
   as the pre-wave comparator and the censoring discipline; not re-decided.
3. `studies/git4-claim-to-landed-wave-1214.md:39-46,50-65,98-106`
   (2026-12-14) — wave cohort reconstruction: seat-first n=50, pass 1
   04:41:41Z-04:44:50Z (n=25), pass 2 from 04:56:47Z (n=25), and the n=2
   anchor that the hub LANDED note follows the commit by 115-121 s.
4. `tests/test_claim_wave_duration_1214.py:256-265,459-462` (2026-12-14) —
   the same window reconciled (n=76 commits, 70 non-Feed, 0 in the claim
   window) and the `files_of` first-token pin quoted in the FIX answer.
5. `burst/supervisor.py:90-106` — hub notes are HTTP-only in this clone and
   `notes_of` drops the event `at` field (:104-105), so per-row verdict
   timestamps cannot be recovered from the clone. Read 2026-12-14.

**Gap, stated once:** no landed study measures how many of this wave's 70
landings carry a CODEX-VERIFY verdict readable in-clone, nor the in-window
proxy counts by landing band. This study therefore answers coverage
exactly, the direct pass rate only as NOT ESTIMABLE, and bounds the proxy
event instead of inventing verdicts.

## Method

Row set A (the wave landings, measured in-clone 2026-12-14): origin/main
non-Feed commits with author time (UTC) in [2026-12-14T04:02:36Z BASE,
2026-12-14T06:55:57Z probe], per the brief of t_261214065631cc43e4. Time
fields: commit author time as the LANDED proxy (the hub LANDED note follows
the commit by 115-121 s on the n=2 anchor, `studies/git4-claim-to-landed-wave-1214.md:41-46`);
row id and seat from the commit subject. This set reconciles exactly with
the brief's 70 (n=76 total, 70 non-Feed, 6 Feed;
`tests/test_claim_wave_duration_1214.py:256`).

Row set B (seat-first sub-cohort, git4 reconstruction): the first
in-window commit per seat, n=50, split at the 717 s seat-first gap
(2026-12-14T04:44:50Z -> 2026-12-14T04:56:47Z, D) into pass 1
(04:41:41Z-04:44:50Z) and pass 2 (04:56:47Z-05:13:19Z).

Row set C (pre-wave comparators, never pooled into A): the git17 wave286
routed cohort (n=5, snapshot ~2026-12-14T00:52Z), the git35 routed points
(n=7, 2026-12-14 ~02:33Z-02:42Z), the git35 all-time proxies at
2026-12-13 HEAD da0c705, and the git48 lander first-try census
(2026-12-10; a READY-stage send-back rate, a different event from
post-land verify).

Verdict evidence (set A): a row counts evidenced only if its own row id
carries a CODEX-VERIFY PASS/FAIL statement readable in `studies/*.md` or
`tests/test_*.py` (searched 2026-12-14). No verdict found = censored
(unknown), never pass, never fail. Proxy events (lower bounds only, per
`studies/git35-verify-fix-rate-1214.md:71-76,99-102`): subject contains
`FIX` (word), `VERIFY`, or `CODEX`; renewal proxy = the same row id in
more than one in-window commit. Bands: pass 1 / pass 2 / rest-clock, and
10-minute UTC clock bands over set A. Bands with n<5 are reported as
points with a small-n flag, never pooled into a headline. Derived
arithmetic is labelled (D); tiers M (git-measured), B (brief-relayed),
NIC (not in clone) follow the sibling studies.

## Results

### A. Direct CODEX-VERIFY verdicts for the wave (set A, n=70)

| Verdict evidenced in-clone | n | Rate |
|---|---:|---:|
| CODEX-VERIFY PASS | 0 evidenced | — |
| CODEX-VERIFY FAIL | 0 evidenced | — |
| Censored (no verdict readable in-clone) | 70 | 70/70 censored |

The direct pass rate is **NOT ESTIMABLE**: 0 evidenced PASS and 0 evidenced
FAIL over 70 landings is 0/0 on the evidenced subset, with 100% censoring
in-clone - not a 0% pass rate and not a 100% pass rate. Repo-wide mention
counts collapse the same way: `CODEX-VERIFY PASS` occurs once in
`studies/` + `tests/` (rule text, `studies/git17-landing-to-verify-gap-1214.md:100`)
and `CODEX-VERIFY FAIL` occurs 14 times, every one tracing to the single
pre-wave event git14 -> rigel at 2026-12-14T00:25:16Z (set C). Two of the
70 wave row ids appear on a line that also contains a verify/fix word;
neither line states a verdict for its own row (the git35 slug line for
row `t_26121402423333904f`, and `studies/git19-wave286-routing-tail-1214.md:14`,
whose FAIL clause is about git14 -> rigel, not about
`t_2612140010458214fa`).

### B. In-window proxies by band (set A/B, measured 2026-12-14)

| Band | n | FIX subject | VERIFY/CODEX subject | Dup row id | Evidenced verdicts |
|---|---:|---:|---:|---:|---:|
| All wave landings | 70 | 0 | 0 | 0 | 0 |
| Seat-first pass 1 (04:41:41Z-04:44:50Z) | 25 | 0 | 0 | 0 | 0 |
| Seat-first pass 2 (04:56:47Z-05:13:19Z) | 25 | 0 | 0 | 0 | 0 |
| Rest-clock (all-70 outside the pass clock windows) | 15 | 0 | 0 | 0 | 0 |

Subject classes reconcile: 70 non-Feed = 50 SL-GOAL study + 10 SL-PLAN +
10 other SL-* (n=76 with the 6 Feed). Row ids: 70 extracted, 70 unique row ids,
0 duplicated in-window. The one case-insensitive `fix` substring hit is the
git35 study's own slug text `verify-fix-rate` (commit 2026-12-14T04:44:24Z) -
a topic label, not a FIX verdict; the word-bounded count above excludes it.
10-minute UTC clock bands (all-70): 04:40: 25; 04:50: 6; 05:00: 19;
05:10: 8; 05:50: 6; 06:10: 3; 06:20: 2; 06:40: 1 - proxy count 0 in every
band (bands 06:10/06:20/06:40 are n<5, small-n points only). Landing-cadence
context (not verify latency): all-70 inter-commit gaps n=69, median 10.0 s,
mean 105.4 s, 61/69 (88.4%) <= 60 s; seat-first gaps n=49, median 10.0 s,
mean 38.7 s; pass-1 gaps median 7.5 s, mean 7.88 s.

Bounds on the proxy event (D, proven math): with 0 proxy events observed,
the exact 95% Clopper-Pearson upper bound is 5.13% at n=70 (0/70), 7.11%
at n=50 (seat-first), and 13.72% at n=25 (per pass). These bound only the
proxy event (a FIX/VERIFY/CODEX subject or an in-window duplicate row id);
they are **not** bounds on the true CODEX-VERIFY fail rate, whose proxy
sensitivity is unknown. Consistency check (D): at the git35 all-time
FIX-message proxy rate 1.2%, the expected count in 70 is 0.84 and
P(0 events) = 0.430 - 0 observed events is unremarkable. At the 5.3%
renewal rate P(0) would be 0.022, but renewal is a different event
(a VERIFY-FIX follow-up normally lands under a new row id, as set C row R2
shows), so no contradiction is claimed.

### C. Pre-wave comparators (set C, never pooled into set A)

| Cohort (date) | n | Evidenced outcome | Reading |
|---|---:|---|---|
| git17 wave286 routed, snapshot 2026-12-14T00:52Z | 5 | 1 landed+verified FAIL (CODEX-VERIFY FAIL 00:25:16Z, 1 s after LANDED; VERIFY-FIX `t_261214002517053374`); 2 landed+censored (>=2496 s, >=532 s no note); 2 not landed | FAIL among evidenced verdicts 1/1; among landed 1/3 - small-n, pre-wave, non-git destinations |
| git35 routed points, 2026-12-14 ~02:33Z | 7 | 1 explicit VERIFY-FIX tag (git32 -> forge, landed non-git 2026-12-14T02:38:30Z) | 1/7 tagged; the other 6 unscanned, not clean |
| git35 all-time git proxies, HEAD 2026-12-13 | 1963 / 1998 | FIX-message 24/1963 = 1.2%; renewal 106/1998 = 5.3% | Lower bounds on hub-visible follow-up; different denominators, not pooled |
| git48 lander census, 2026-12-10 | 182 | first-try 139/182 = 76.4% | READY-stage send-backs (G1-G5), a different event from post-land verify |

## Findings

F1. **The wave's direct pass rate is undefined in-clone (measured
2026-12-14).** 0 evidenced PASS, 0 evidenced FAIL, 70/70 censored: any
percentage pass rate quoted for this wave today would be invented. The
honest headline is coverage (0/70 evidenced), not a rate.

F2. **The wave produced no in-clone verify-fix signal in any band
(measured 2026-12-14).** 0/70 FIX-word subjects, 0/70 VERIFY/CODEX
subjects, 0 duplicated row ids - in pass 1, pass 2, the rest-clock band
and every 10-minute band. That is consistent with the all-time 1.2%
FIX-message proxy (expected 0.84 events, P(0) = 0.430, D) and bounds the
proxy event at <= 5.13% (95%, D). It does not certify a 0% true fail rate:
the proxy misses hub-only FIX notes by construction
(`studies/git35-verify-fix-rate-1214.md:99-102`).

F3. **A wave FAIL, had one occurred the set-C way, would most likely have
left a trace this search would see - and left none.** Set C's only
evidenced FAIL posted 1 s after LANDED and spawned a VERIFY-FIX row
(`t_261214002517053374`). In-window, no subject carries FIX/VERIFY/CODEX
and no row id repeats. This is evidence about traces, stated as such; it
cannot promote to "70/70 passed" because a PASS note is exactly the
evidence class that is NIC here.

F4. **LANDED is not verified, wave-wide.** Set C landed 3 rows by its
snapshot and 2 of the 3 had no CODEX-VERIFY note (>=2496 s, >=532 s;
`studies/git17-landing-to-verify-gap-1214.md:46-50`). Set A extends that
censoring to 70/70 in-clone. Counting this wave's landings as verified
work would overstate verified work by the full cohort.

F5. **Counting strings is not counting verdicts.** Repo-wide,
`CODEX-VERIFY FAIL` has 14 mentions for 1 event and `CODEX-VERIFY PASS`
has 1 mention for 0 events (rule text); a case-insensitive subject grep
adds 1 false FIX hit from a study slug. Any future wave tally must key on
(row id, verdict) pairs read from row notes, not on mention counts.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen weeks);
**M** = measurable next wave; **D** = decidable from records today;
**C** = cost (5 = smallest); **N** = not an unchanged repeat. Max 25.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **DO THIS FIRST - report this wave as censored, with the proxy bound attached.** Quote exactly: "0/70 evidenced PASS, 0/70 evidenced FAIL, 70/70 censored in-clone; in-window proxies 0/70 (95% upper bound 5.13% on the proxy event, D); true pass rate NOT ESTIMABLE until the row notes are read." Deciding numbers: 0 evidenced verdicts, 0.430 consistency at the 1.2% all-time proxy. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Post a counted CODEX-VERIFY PASS/FAIL note on every landed row at land time** (carried from `studies/git35-verify-fix-rate-1214.md:146` rule 1 and `studies/git17-landing-to-verify-gap-1214.md:88` option A). Deciding numbers: set-C FAIL latency 1 s (the note already exists at land time when it fires); set-A coverage 0/70 today is the gap this closes. | 5 | 5 | 4 | 3 | 5 | **22** |
| 3 | **On FAIL expect a VERIFY-FIX row; on silence report unverified with elapsed censoring** (carried from git17: probes at 9 min and 42 min, the set-C censoring bounds). Deciding numbers: FAIL->VERIFY-FIX 1/1 in set C; PASS-by-silence would mislabel 2/3 of set-C lands. | 4 | 4 | 5 | 4 | 3 | **20** |
| 4 (REJECTED) | **Infer "100% pass" from clean subjects / no FIX commit.** Deciding numbers against: 0 evidenced verdicts (0/0, not 70/70); 1 slug false-positive under case-insensitive grep; proxy sensitivity < 1 by construction. | 1 | 2 | 2 | 5 | 1 | **11** |

Winner: rule 1 - it is the only statement about this wave's verify outcome
that the surviving evidence supports verbatim, and it costs nothing. Rule 2
is how the refusal gets retired on the next wave; until it lands, rule 3
gates every closure call and rule 4 stays rejected.

## Limits / unscanned scope

- Per-row CODEX-VERIFY notes for the 70 wave rows are hub-side only:
  `notes_of` drops the event `at` field (`burst/supervisor.py:102-106`)
  and no board export exists in this clone. The verdict search covered
  `studies/*.md` and `tests/test_*.py` only; a verdict quoted in any other
  artefact is unscanned here.
- Set A uses author times as the LANDED proxy; hub LANDED notes lag the
  commit by 115-121 s on the n=2 anchor (outside the cohort), so
  LANDED-anchored latencies carry that offset. Verdict coverage is
  unaffected (it keys on row ids, not times).
- The window ends at the brief probe 2026-12-14T06:55:57Z. Landings after
  the probe (including this cycle's own fill rows, filed from
  2026-12-14T06:56:31Z) are outside the cohort; a wave-row VERIFY-FIX
  filed after the probe would not appear as an in-window duplicate.
- In-window duplicate row id is a weak renewal proxy: a follow-up under a
  new row id (the set-C pattern) is invisible to it, and a hub FIX note
  with no second commit is invisible to every proxy here. The 5.13% bound
  therefore covers only the proxy event, as stated.
- Set-C comparators are small-n (n=5, n=7) and routed to non-git
  destinations pre-wave; they are never pooled into the wave denominator.
  Seat-score bands are unscanned (git22's facet); non-git lanes are
  unscanned. Only the brief's 70 git landings in [BASE, probe] are in
  scope.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Brief of row t_261214065631cc43e4 (fillA cycle372): BASE 2026-12-14T04:02:36Z, 70 git landings since BASE, claim window 2026-12-14T04:13:56Z to 2026-12-14T04:14:52Z, probe 2026-12-14T06:55:57Z | 2026-12-14 | Window, cohort frame |
| S2 | `git log origin/main` author times measured this run 2026-12-14: n=76 commits in [BASE, probe] = 70 non-Feed + 6 Feed; 0 FIX/VERIFY/CODEX subjects; 70 unique row ids; bands and gap medians in Results B | 2026-12-14 | Sets A/B, proxies |
| S3 | `studies/git35-verify-fix-rate-1214.md:36-46,71-76,94-102,104-119` - destination-split VERIFY-FIX rate, all-time proxies 1.2% / 5.3%, routed Set B n=7 | 2026-12-14 | Proxy definitions, set-C comparators |
| S4 | `studies/git17-landing-to-verify-gap-1214.md:34-40,44-62,98-105` - wave286 routed cohort n=5, 1 s FAIL at 2026-12-14T00:25:16Z, VERIFY-FIX `t_261214002517053374`, censoring bounds | 2026-12-14 | Set-C comparator, censoring rule |
| S5 | `studies/git4-claim-to-landed-wave-1214.md:39-46,50-65,98-106` - seat-first n=50, pass windows, LANDED-note lag anchor 115-121 s (n=2) | 2026-12-14 | Set-B bands, LANDED proxy |
| S6 | `tests/test_claim_wave_duration_1214.py:256-265,459-462` - window reconciliation 76 = 70 non-Feed + 6 Feed; `files_of` first-token pin | 2026-12-14 | Frame check, FIX answer |
| S7 | `studies/git48-lander-first-try-rate-1210.md:3` (census numbers via S3 Set C) - 182 examined, 139 first-try = 76.4% | 2026-12-10 | Baseline comparator (different event) |

In-threshold tally: S1-S7 = 7 dated rows, 2026-12-10 to 2026-12-14.
Proven math flagged and excluded: Clopper-Pearson upper bounds, rule of
three, binomial P(0) at 1.2% / 5.3%, span subtraction (717 s).

## CHECK

Brief CHECK: `test -f studies/git16-verify-pass-rate-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-verify-pass-rate-wave-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-verify-pass-rate-wave-1214.md --today 2026-12-14` (expect exit 0).

## FILES

- studies/git16-verify-pass-rate-wave-1214.md (new)

## Check lines

Recorded after the checks run on this branch; outputs quoted in the READY note.

- Brief CHECK (temp-applied READY-PATCH, then removed): `test -f studies/git16-verify-pass-rate-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-verify-pass-rate-wave-1214.md) -ge 5` -> grep dated-lines = 54 (exit 0; >= 5 required).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/git16-verify-pass-rate-wave-1214.md --today 2026-12-14` -> dated=15 oldest=2026-12-10 reference=2026-12-14 (exit 0).
- Full suite: `python3 -m pytest -q` -> 5124 passed, 4 skipped, 316 xfailed in 103.29s.

## READY

READY (round 3, answers the burst_lander round-3 FIX quoted in the FIX
answer section above). This branch changes only
`tests/test_verify_pass_rate_wave_1214.py`, which carries this study
verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/git16-verify-pass-rate-wave-1214.md` (deliverable path per the
brief allocation for seat git16; the studies path itself drew the
FILES-parser false positive in round 3, measured there). CHECK: grep
dated-lines = 54 (>=5); freshness dated=15 oldest=2026-12-10 reference=2026-12-14 exit 0;
python3 -m pytest -q -> 5124 passed, 4 skipped, 316 xfailed in 103.29s. Sha in the row note for this commit;
branch pushed by the supervisor.
'''
# --- END studies/git16-verify-pass-rate-wave-1214.md (READY-PATCH) ---


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## CHECK", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_row_and_timestamps():
    for needle in ("t_261214065631cc43e4", "2026-12-14T04:02:36Z",
                   "2026-12-14T04:13:56Z", "2026-12-14T04:14:52Z",
                   "2026-12-14T06:55:57Z"):
        assert needle in STUDY_TEXT, needle


def test_rate_bound_arithmetic_recomputed():
    def cp95_upper(n):
        return round((1 - 0.025 ** (1 / n)) * 100, 2)

    assert cp95_upper(70) == 5.13
    assert cp95_upper(50) == 7.11
    assert cp95_upper(25) == 13.72
    assert round(0.988 ** 70, 3) == 0.430
    assert round(70 * 0.012, 2) == 0.84
    gap = (_ts("2026-12-14T04:56:47Z") - _ts("2026-12-14T04:44:50Z")).total_seconds()
    assert gap == 717
    for needle in ("5.13%", "7.11%", "13.72%", "0.430", "0.84", "717 s"):
        assert needle in STUDY_TEXT, needle


def test_wave_proxy_numbers_in_study():
    for needle in ("0/70", "70/70 censored", "70 unique row ids",
                   "median 10.0 s", "88.4%", "n=76", "70 non-Feed"):
        assert needle in STUDY_TEXT, needle


def test_direct_verdict_numbers_in_study():
    for needle in ("0 evidenced", "NOT ESTIMABLE",
                   "CODEX-VERIFY FAIL 00:25:16Z", "t_261214002517053374"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_do_first_named():
    assert "DO THIS FIRST" in STUDY_TEXT
    assert "censored" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git16 verify-pass-rate-wave: CODEX-VERIFY pass/fail rate in wave landings.\n") == ["git16"]
    assert files_of("## FILES\n- studies/git16-verify-pass-rate-wave-1214.md (new)\n") == [
        "studies/git16-verify-pass-rate-wave-1214.md"]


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
