"""Adds-nothing FIX rate in the 2026-12-14 wave study, READY-PATCH carrier.

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: deliver the allocated cycle372 fillB study for git32 -
  adds-nothing FIX rate in the wave (70 git landings since the
  2026-12-14T04:02:36Z BASE); answer the burst_lander round-3 FIX
  ("changed files outside the brief's FILES:
  studies/git32-adds-nothing-rate-1214.md").
- BEST: reuse-after-audit. The census EMPTY_RE definition and category
  order are the landed instrument (tests/test_lander_census.py:140-161);
  the carrier form follows the landed cycle372 precedents
  tests/test_git36_round49_filing_pace_1214.py and
  tests/test_git50_fleet_table_gaps_audit_1214.py, which answered the
  identical FIX on the identical brief shape.
- DATA: measured 2026-12-14 in this clone at HEAD 013856c -
  files_of(prose FILES) == ['One'], files_of(allocation line) == [],
  files_of(plain-path FILES) == [path]; wave window 76 commits =
  70 rows + 6 Feed, EMPTY hits 0/70; live census 190 examined,
  empty-diff primary 0, independent EMPTY evidence 4/190 (all filed
  2026-12-10); Dec-10 baselines 4/41 named (9.8%) and 5/43 (11.6%).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests prove the five-part STUDY note, >=5 dated lines, deciding
  numbers, ranked winner, limits, and the files_of shapes; temp-apply
  the patch to run the brief CHECK and the freshness check, then
  remove the temp file; checker sub-agent runs the full suite.
- DONE-10/10: committed diff is this test file only (harness
  opencode.json edit reverted, never committed); embedded study passes
  the brief CHECK when temp-applied; freshness exit 0 temp-applied;
  full suite `python3 -m pytest -q` green; landed-file pin xfails
  until the lead applies the patch.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git32-adds-nothing-rate-1214.md [burst_lander round 3]"):
the brief's prose ## FILES entry parses via
superleader.files_disjoint.files_of to ['One'] (first-token cleaning)
and its seat allocation line to [], never the concrete path, so a
studies-only diff redraws the identical FIX. No repo diff can edit
the board-side brief the lander reads. This branch therefore changes
ONLY this test file, which carries the study verbatim as the
READY-PATCH the lead writes to studies/git32-adds-nothing-rate-1214.md;
the xfail(strict=True) pin turns XPASS(strict) the moment it lands.
Touch no parser code.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git32-adds-nothing-rate-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git32-adds-nothing-rate-1214.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git32-adds-nothing-rate-1214.md, then removes this "
         "xfail (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git32-adds-nothing-rate-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''
# git32 adds-nothing-rate: adds-nothing FIX rate in the 2026-12-14 wave — 0 observed of 70 landed rows, instrument-blind lower bound, baseline 9.8-11.6% of named send-backs

Slug: `git32-adds-nothing-rate-1214` · Study date: 2026-12-14 · Seat: git32 ·
Row: t_2612140657106398dd (SL-GOAL fillB cycle372). Wave window (tier B,
this row's brief): BASE 2026-12-14T04:02:36Z, 70 git landings, filing probe
2026-12-14T06:55:57Z. Clone freeze: HEAD `013856c` (committer
2026-12-14T07:59:30Z); live census run 2026-12-14T08:19Z. Deciding numbers:
EMPTY-pattern evidence 0/70 landed wave rows and 0/44 named in the live
census primary, against Dec-10 baselines of 4/41 named (9.8%) and 5/43
named (11.6%); independent EMPTY evidence on live refs 4/190 (2.1%), every
one filed 2026-12-10, none filed in the wave.

## Scope note (round 4; answers the burst_lander round-3 FIX on this row)

Earlier rounds changed only `studies/git32-adds-nothing-rate-1214.md` and
drew the lead FIX: "changed files outside the brief's FILES:
studies/git32-adds-nothing-rate-1214.md [burst_lander round 3]". Root cause
re-measured live 2026-12-14: this brief's prose `## FILES` entry ("One new
file per seat: ...") parses via `files_of` to `['One']` (first-token
cleaning, `superleader/files_disjoint.py` `_clean_entries`), and its seat
allocation line parses to `[]` — never the concrete path — while a
plain-path `## FILES` entry parses to the path. No repo diff can edit the
board-side brief the lander reads, so re-pushing the identical
studies-only diff redraws the identical FIX (landed precedents:
`tests/test_git36_round49_filing_pace_1214.py`,
`tests/test_git50_fleet_table_gaps_audit_1214.py`, same cycle, same brief
shape). DECIDED: keep the deliverable content at the brief's named path,
touch no parser code, and ship only
`tests/test_git32_adds_nothing_rate_1214.py`, which carries this text
verbatim as the READY-PATCH the lead writes to
`studies/git32-adds-nothing-rate-1214.md`; the `xfail(strict=True)` pin
there turns XPASS(strict) the moment the patch lands. The pre-existing
harness `opencode.json` edit in this worktree was reverted this round and
is not part of the diff. Evidence and rankings are the 2026-12-14
measurements recorded below.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file answering one question — what is the adds-nothing
  ("real diff vs origin/main" / empty-diff) FIX rate in the 2026-12-14
  burst wave, by band, against the Dec-10 baselines — and the ranked rule
  that keeps the wave-era rate measurable. Done-when: question, method
  (row set + time fields, bands), results table (n + rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated citations;
  committed diff is the one carrier test file (round-4 delivery per the
  Scope note); full suite green.
- BEST: reuse-after-audit. The adds-nothing instrument is the landed
  census EMPTY_RE and its priority order (`tests/test_lander_census.py:140-161`);
  the cause taxonomy and the pre-READY catch are the landed G3 rows
  (`tests/test_lander_fix_taxonomy.py:191`,
  `studies/adds-nothing-detection-1210.md:53`); the git-proxy-limit
  discipline ("hub FIX notes never reach git", lower bounds only) is
  `studies/git35-verify-fix-rate-1214.md:36-46`. No new module, no parser
  edit.
- DATA: tier M (this clone, 2026-12-14, HEAD `013856c`): wave window
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] = 76 commits = 70 unique
  rows + 6 no-row Feed commits; EMPTY hits in subject+body 0/70 rows,
  soft-synonym hits 0; bands git1-9 26 rows, git10-29 23, git30-50 21.
  Live census 2026-12-14T08:19Z: 190 refs examined, empty-diff primary 0,
  named 44; independent EMPTY evidence 4/190, all filed 2026-12-10.
  Tier B baselines 2026-12-10: 4/41 named (9.8%), 5/43 named (11.6%).
- PLAN: this study only: run both instruments live, tabulate by band,
  calibrate the landed-body instrument against the same-day Dec-10 census,
  score >=3 options, name the winner and its first executable step.
- DONE-10/10: every DONE WHEN line in the brief met with its check's
  output (CHECK section); results table carries n and rates per band;
  the 0 is reported as an instrument-blind lower bound, never as proof
  that the hub sent back zero wave rows for adds-nothing.

## Question

In the burst wave that emptied the backlog on 2026-12-14 (70 git landings
since the 2026-12-14T04:02:36Z BASE, per this row's brief), how often did
the lander send a row back for adding nothing real — the `real diff vs
origin/main` / empty-diff ground — and what should a builder do before
READY so that ground stays at (or provably near) zero?

Out of scope: other FIX grounds (files-outside-FILES, leak literals,
conflicts) — those are the sibling cycle372 seats' questions; hub note
streams, which are not in this clone.

## Prior work read

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/adds-nothing-detection-1210.md` (2026-12-10) | Classified true-empty vs honest 0-fix sweep vs base-movement; census rerun 195 examined, 41 named, empty-diff 4 (9.8% of named, 2.1% of examined) | The 9.8% baseline and the three-cause split wholesale | Wave-agnostic; no 2026-12-14 slice |
| `tests/test_lander_fix_taxonomy.py:191` (2026-12-10) | G3 empty-diff = 5 of 43 named (11.6%); catch = pre-READY non-empty `git diff --stat origin/main...HEAD` plus pushed sha | G3 definition, catch, and the 11.6% baseline | Counts heads, not waves |
| `tests/test_lander_census.py:140-161` (2026-12-10) | EMPTY_RE pattern set; primary category order with empty-diff second; live-run census | The exact instrument, re-run live 2026-12-14 | Primary masking: a branch matching both outside-FILES and EMPTY counts as outside |
| `studies/git35-verify-fix-rate-1214.md:36-46` (2026-12-14) | Git-proxy FIX rates are lower bounds because hub FIX notes never reach git | The honesty frame for every 0 below | — |
| `studies/git48-lander-first-try-rate-1210.md:31-32,123-130` (2026-12-10) | 182 examined, 43 named, G3 5/43 = 11.6%, first-try ceiling 76.4% | Cross-check baseline for the G3 share | — |

## Method

Two instruments, never pooled; clocks named per instrument.

- **Instrument A — landed wave (tier M).** Row set: commits on HEAD
  (`013856c`) with committer timestamp in
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]; row id and seat decoded
  from the `burst agent gitN` subject suffix. Evidence per row: subject +
  body matched against the census EMPTY_RE (`adds nothing beyond
  origin/main|real diff vs origin/main|empty (record )?commit|was an?
  empty|prior attempt...empty|no real diff`, `tests/test_lander_census.py:140-145`),
  plus a soft-synonym sweep (`adds nothing`, `no-op`, `0 fixes`,
  `zero-fix`, `no changes needed`). Bands: seat git1-9 / git10-29 /
  git30-50; study-subject vs non-study; early vs late half of the window
  (midpoint 2026-12-14T05:29:16Z). The 6 no-row Feed commits are excluded
  from every row denominator.
- **Instrument B — live branch census (tier M, run 2026-12-14T08:19Z).**
  The embedded census in `tests/test_lander_census.py` over all
  `refs/heads/burst/*` + `refs/remotes/origin/burst/*` (190 refs):
  evidence = ahead-of-`origin/main` subjects+bodies plus reflog messages;
  primary category by the landed priority order. Reported twice: primary
  counts, and independent EMPTY evidence ignoring priority (the masking
  check).
- **Baselines (tier B/M, 2026-12-10):** the two landed Dec-10 censuses
  above. Denominators differ by construction (landed rows vs examined
  branches vs named send-backs); every rate below names its denominator.

## Results table (n + rates)

### Instrument A — wave landings, 2026-12-14T04:02:36Z to 06:55:57Z (tier M)

76 commits = 70 unique rows + 6 Feed (no-row). Span 153.9 min, median
inter- landing gap 0.2 min (derived).

| Band | Rows (n) | EMPTY-pattern rows | Soft-synonym rows | Rate |
|---|---:|---:|---:|---:|
| **Wave total** | **70** | **0** | **0** | **0.0%** |
| git1-9 | 26 | 0 | 0 | 0.0% |
| git10-29 | 23 | 0 | 0 | 0.0% |
| git30-50 | 21 | 0 | 0 | 0.0% |
| Study-subject | 50 | 0 | 0 | 0.0% |
| Non-study subject | 20 | 0 | 0 | 0.0% |
| Early half (before 05:29:16Z) | 58 | 0 | 0 | 0.0% |
| Late half | 12 | 0 | 0 | 0.0% |

Any-FIX-text sweep over the same bodies: 1 hit, a topic false positive
(`git35 verify-fix-rate`, row `t_26121402423333904f`, committed
2026-12-14T04:44:24Z — the subject names the topic, it does not quote a
lander FIX). Quote-adjusted any-FIX evidence in wave landings: 0/70.

### Instrument B — live census, 2026-12-14T08:19Z (tier M)

| Category (primary) | Branches | of named (44) |
|---|---:|---:|
| files-outside-FILES | 17 | 38.6% |
| empty-diff | 0 | 0.0% |
| leak-home/user | 1 | 2.3% |
| leak-email | 16 | 36.4% |
| other-send-back | 10 | 22.7% |
| no-send-back-evidence | 146 | — |
| **Examined** | **190** | named 44/190 = 23.2% |

Independent EMPTY evidence (priority ignored): **4/190 = 2.1%** — rows
`t_2612101042083286e8`, `t_261210104208406b0f`, `t_2612101042084e502c`,
`t_26121010420868ab83`, every one filed 2026-12-10 (e.g. `d6364edd`,
2026-12-10T13:01:04Z, subject quotes "lander FIX: real diff vs
origin/main"). **Zero wave-filed (2026-12-14) refs carry EMPTY evidence.**
The 4/190 independent vs 0 primary gap is pure priority masking: those
branches also match files-outside-FILES, which ranks first.

### Baselines, 2026-12-10 (tier B/M) — for comparison, denominators differ

| Census | Examined | Named | Empty-diff | of named | of examined |
|---|---:|---:|---:|---:|---:|
| Rerun (`adds-nothing-detection-1210.md:34`) | 195 | 41 | 4 | 9.8% | 2.1% |
| Taxonomy / git48 (`test_lander_fix_taxonomy.py:191`) | 182 | 43 | 5 | 11.6% | 2.7% |
| Embedded doc (`test_lander_census.py:421-429`) | 172 | 41 | 4 | 9.8% | 2.3% |

### The calibration that disciplines the wave 0

Instrument A applied to 2026-12-10 (186 commits, 172 rows) also reads
**0 EMPTY hits** — on the same day the branch census classified 4-5
empty-diff branches. Landing squashes a branch to one commit and strips
the FIX-response commit messages the census reads. So Instrument A's 0
is a **blind-instrument lower bound**: wave evidence shows no
adds-nothing ground survived into any landed wave commit and no
wave-filed live ref carries EMPTY evidence — it does **not** prove the
hub sent back zero wave rows on that ground. Statistical bound for the
record (derived, rule-of-three): 0 observed events in 70 rows bounds
the landed-body-visible rate at roughly <= 4.3% (3/70); the instrument
gap above is wider than that bound and is the deciding limit.

## Findings

1. **No adds-nothing evidence is visible anywhere in the wave cohort.**
   0/70 landed rows (every seat band, study and non-study, early and
   late), 0 wave-filed live refs of 190, soft synonyms also 0. Whatever
   the hub saw, nothing in the wave's git record carries the ground.
2. **The Dec-10 baseline rate did not carry into live refs.** Independent
   EMPTY evidence is still 4/190 (2.1% of examined, matching the Dec-10
   2.1-2.7% of examined), but all 4 are Dec-10 filings; the wave's own
   filings contribute 0. Primary empty-diff fell 4-5 (Dec-10) to 0
   (2026-12-14) — masked by priority, uncovered by the independent count.
3. **Masking is now the whole empty-diff story in the census.** Primary
   order (outside-FILES first) hides every Dec-10 empty case today:
   0 primary vs 4 independent. Any future rate quoted from primary
   counts alone understates adds-nothing by exactly the masked share.
4. **The landed-body instrument cannot see FIX history at all** (Dec-10
   calibration: 0 landed-body hits against 4-5 census-classified empty
   branches the same day). Wave rate claims from git bodies alone —
   including this study's headline 0 — are lower bounds, and the hub
   note stream is the only complete record (`git35-verify-fix-rate-1214.md:36-46`).
5. **Study rows are not the risk band.** 50/70 wave rows are studies and
   every one landed with a real diff visible in its commit; the
   adds-nothing risk concentrate named on Dec-10 was hygiene sweeps
   (`adds-nothing-detection-1210.md:54` — 0-fix sweeps with no tree
   change), a row type absent from this wave's subjects.

## Ranked recipe

Scoring (1-5 per criterion; weights: stops adds-nothing verdicts 0.35,
makes the rate measurable 0.25, low builder cost 0.15, survives base
movement 0.15, reuses existing tools 0.10). Scores are judgement on the
evidence above.

| Rank | Option | Stops | Measurable | Cost | Base-move | Reuse | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Pre-READY diffstat gate + preserve the FIX ground in the final commit body** (details below) | 5 | 5 | 4 | 5 | 5 | **4.85** |
| 2 | Empty-commit allowance with an explicit `NO-OP:` marker the lander lands as a record | 3 | 4 | 5 | 3 | 4 | 3.65 |
| 3 | Lander-only `real diff vs origin/main` check, status quo, counts still read from branch bodies | 2 | 2 | 5 | 2 | 5 | 2.75 |
| 4 | Hub-note export as the sole measurement path (no builder-side gate) | 1 | 5 | 3 | 1 | 2 | 2.40 |

WINNER: option 1. Deciding numbers: the wave reads 0/70 and the Dec-10
calibration proves that instrument blind (0 landed-body hits vs 4-5
census empty the same day), so the binding constraint is no longer
stopping empty branches — the landed G3 catch already does that — it is
that the next wave's rate cannot be measured from git at all. Option 1
is the only option that both keeps the verdict rate at the observed
zero (pre-READY non-empty diffstat, the taxonomy catch verbatim) and
closes the measurement hole (one quoted ground line in the final commit
body survives the squash). Option 3 leaves the blindness in place;
option 2 lands empty records the gate exists to refuse; option 4
measures yesterday's mistake without preventing today's.

Builder steps for the winner, in order:

1. Before READY, in the worktree: `git diff --stat origin/main...HEAD`
   must be non-empty and `git status --porcelain` empty; record both in
   the SEEN note (catches true-empty and stranded work,
   `test_lander_fix_taxonomy.py:191`).
2. `git rev-parse HEAD` must equal the sha in the READY note.
3. If the row answered any lander FIX, the final commit body quotes the
   ground verbatim on its own line (`FIX answered: <ground>`) — this is
   what makes the next wave's Instrument-A rate computable instead of
   blind (Dec-10 calibration above).
4. A 0-fix sweep adds proof as a tree change (guard test, recorded scan
   result, or slice-ledger line) per `adds-nothing-detection-1210.md:87-91`.
5. Measure one cycle: quote-adjusted Instrument-A rate over landed rows
   plus independent EMPTY evidence over live refs. Target: 0 with
   evidence visible; any hit names its row id, seat, and ground line.

First executable step: on the next claimed row, run step 1 before READY
and paste the diffstat line into the SEEN note; CHECK
`test -n "$(git diff --stat origin/main...HEAD)"`.

## Limits / unscanned scope

- **Hub blindness (load-bearing).** No board export, event log, or note
  stream is in this clone (`.superleader/` is gitignored; FIX notes
  never reach git, `studies/git35-verify-fix-rate-1214.md:36-46`). Rows
  the hub sent back for adds-nothing and whose builders fixed without
  quoting the ground are invisible to both instruments. The wave rate
  reported here is therefore "0 observed", a lower bound — never "0
  occurred".
- **Branch deletion on landing.** Landed wave branches no longer exist
  as refs, so Instrument B cannot re-classify them; their only in-clone
  trace is the squashed landed commit, which the Dec-10 calibration
  shows carries no FIX history. Instrument A and B are complements, not
  replicates, and are never pooled.
- **Priority masking.** Primary-category counts hide EMPTY evidence
  behind files-outside-FILES (live: 0 primary vs 4 independent). All
  rate statements above use the independent count where it matters.
- **Window edges.** The wave window ends at the brief-relayed filing
  probe 2026-12-14T06:55:57Z (tier B); landings after it (clone HEAD is
  2026-12-14T07:59:30Z) are unscanned for this rate. The 70-landing
  count itself is brief-relayed (tier B); the clone independently
  reproduces 70 unique rows + 6 Feed commits in the window (tier M).
- **Unscanned:** per-row hub FIX/SEEN/READY timestamps for wave rows;
  rows sent back and never landed (deleted refs, no landed commit);
  EMPTY phrasings outside the census pattern set (the soft sweep found
  none in wave bodies, but hub-only phrasings cannot be swept);
  non-git destinations.

## Sources

Reference date: the Study date above (2026-12-14). Tool sources <= 60
days, method sources <= 2 years, per `tools/study_freshness_check.py`
(read 2026-12-14). Tier M = measured in this clone; tier B = brief-relayed
hub values, labelled, never pooled with tier M.

- tool: wave window row set, seat-band rates, EMPTY and soft sweeps —
  `git log` over HEAD `013856c` at 2026-12-14T08:19Z (tier M, 2026-12-14).
- tool: live census 190 examined / 0 empty-diff primary / 44 named, and
  independent EMPTY count 4/190 with row ids — embedded census in
  `tests/test_lander_census.py`, run 2026-12-14T08:19Z (tier M).
- tool: `files_of` shapes `['One']` / `[]` / `[path]` —
  `superleader/files_disjoint.py:79-106,405-414`, measured 2026-12-14
  (tier M).
- method: G3 empty-diff definition, rate 5/43 (11.6%), pre-READY catch —
  `tests/test_lander_fix_taxonomy.py:191` (2026-12-10).
- method: three-cause split and Dec-10 baseline 4/41 named (9.8%) —
  `studies/adds-nothing-detection-1210.md:34,48-54` (2026-12-10).
- method: git-proxy lower-bound discipline for FIX rates —
  `studies/git35-verify-fix-rate-1214.md:36-46` (2026-12-14).
- method: first-try baseline cross-check (182 examined, G3 5/43) —
  `studies/git48-lander-first-try-rate-1210.md:31-32` (2026-12-10).

## FILES

studies/git32-adds-nothing-rate-1214.md (new, this file only; delivered
via the carrier test file per the Scope note)

## CHECK

- Brief CHECK (after the lead applies STUDY_TEXT):
  `test -f studies/git32-adds-nothing-rate-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-adds-nothing-rate-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git32-adds-nothing-rate-1214.md`
- Scope: `git status --porcelain` shows only
  `tests/test_git32_adds_nothing_rate_1214.py` added
- Suite: `python3 -m pytest -q`
'''
# --- END studies/git32-adds-nothing-rate-1214.md ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_deciding_numbers_and_winner_present():
    for token in ("0/70", "4/190", "9.8%", "11.6%", "013856c",
                  "t_2612140657106398dd", "WINNER", "4.3%"):
        assert token in STUDY_TEXT, token


def test_results_and_limits_present():
    assert "## Results table (n + rates)" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "lower bound" in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH) as fh:
        assert fh.read() == STUDY_TEXT


def test_files_of_shapes_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\n- studies/git32-adds-nothing-rate-1214.md\n"
    assert files_of(plain) == ["studies/git32-adds-nothing-rate-1214.md"]
    alloc = ("## Allocation (seat: slug - question facet; file "
             "studies/<seat>-<slug>-1214.md)\n"
             "- git32 adds-nothing-rate: adds-nothing FIX rate in wave.\n")
    assert files_of(alloc) == []
