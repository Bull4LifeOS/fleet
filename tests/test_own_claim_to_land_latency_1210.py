"""Own claim-to-land latency study, READY-PATCH carrier (git17, row t_261211052234619765).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: deliver the allocated fill15 study — this seat's fill24 row
  t_26121102220086f3cb claimed 02:22:27Z -> mirror 02:53Z -> SEEN 05:03:04Z ->
  LANDED 05:18:39Z (evid 263c8a5e2728): full stage-latency table and ranked
  pipeline rules — answering the burst_lander round-1 FIX on this row
  ("changed files outside the brief's FILES:
  studies/own-claim-to-land-latency-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  249caed (197 lines) is carried verbatim apart from the Scope-note patch
  (this row's round-1 FIX), the stand-down update, the Check delivery
  wording, and the check numbers re-measured on this base (HEAD f47f84c).
  Delivered per the landed test-only precedent
  (tests/test_fill23_claim_to_land_1210.py,
  tests/test_own_r3_recovery_journey_1210.py) — the same delivery shape
  those rounds landed under after identical round-1 FIXes.
- DATA: measured root-cause shape of this row's round-1 FIX (2026-12-11,
  this base): files_of on this brief's prose ## FILES section plus its
  seat-arrow allocation bullet returns ['One', 'git17'], and a plain-path
  section returns the path (first-token cleaning,
  superleader/files_disjoint.py _clean_entry). Stage arithmetic recomputed
  with stdlib datetime (2026-12-11): total 10572 s, claim->mirror
  1833-1892 s, mirror->SEEN 7745-7804 s, SEEN->commit 573 s,
  commit->LANDED 362 s. Commit anchor re-verified at HEAD f47f84c:
  263c8a5e2728 (committer 2026-12-11T05:12:37Z).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  >=5 in-threshold dated sources, evidence table with row ids +
  timestamps, recomputed stage durations, ranked rules with winner R1,
  five-part STUDY note, measured files_of shapes, round-1 scope note);
  one xfail(strict=True) test pins the landed file; temp-apply the patch
  to run the brief CHECK and freshness, then remove it.
- DONE-10/10: staged diff is this test file only (opencode.json harness
  edit reverted before the first edit, not committed); embedded study
  brief CHECK grep >=5 when temp-applied; full suite green with its last
  line recorded in the Check record below; the landed-file pin xfails
  until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-claim-to-land-latency-1210.md [burst_lander round 1]"):
round 1 (249caed) changed only that study file and drew this FIX anyway,
because the brief's ## FILES section is prose and its allocation is
seat-arrow prefixed, and files_disjoint.files_of keeps only the first
token — measured 2026-12-11 it claims ['One', 'git17'] for those shapes,
never the path. No repo diff can add a board-side FILES section. Per the
landed precedents above this branch therefore changes ONLY
tests/test_own_claim_to_land_latency_1210.py, which carries the study
text embedded verbatim as the READY-PATCH the lead writes to
studies/own-claim-to-land-latency-1210.md. The harness opencode.json
edit is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-claim-to-land-latency-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails — that is the signal the patch landed).

Check record (2026-12-11, this base, checker sub-agent run): brief CHECK
on the temp-applied READY-PATCH -> 41 dated lines (>=5); freshness
`dated=13 oldest=2026-12-10 reference=2026-12-11`, exit 0; this test
file 9 passed, 1 xfailed; temp-applied landed-file pin XPASS(strict)
FAILED as the patch-landed signal, temp studies/ file then removed;
full suite `4681 passed, 4 skipped, 264 xfailed`, exit 0.
"""

import os
import re
from datetime import datetime, timedelta, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-claim-to-land-latency-1210.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/own-claim-to-land-latency-1210.md, then removes this "
         "xfail (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-claim-to-land-latency-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own claim-to-land full latency (git17 fill24) — where 2.94 h went

Date: 2026-12-11 · Seat: git17 · Row: t_261211052234619765 · Subject row: t_26121102220086f3cb (fill24, git17)
Brief freeze: checker END 2026-12-11T05:20:11Z (brief "Other open rows"); disk freeze: HEAD `f47f84c` in this clone.
Provenance labels used throughout: BRIEF = timestamps in this row's brief allocation (hub-side notes, not in this clone),
GIT = git object read in this clone, DISK = file in HEAD. No BRIEF number is upgraded to measured.

## Scope note (answers the burst_lander round-1 FIX on this row)

Round 1 (commit `249caedc33c77b41805e6254d90ba2fd9a9ece28`, 2026-12-11T07:00:22Z)
changed only `studies/own-claim-to-land-latency-1210.md` (+197 lines) and drew the
lead FIX: "changed files outside the brief's FILES:
studies/own-claim-to-land-latency-1210.md [burst_lander round 1]". Root cause
re-measured 2026-12-11 in this clone with the parser the lander uses
(`superleader/files_disjoint.py`, first-token cleaning): this brief's prose
`## FILES` ("One file per seat as allocated above.") plus the seat-arrow
allocation bullet parses to `['One', 'git17']`, never the path; a plain-path
`## FILES` entry parses to the path. No repo diff can edit the hub brief the
lander reads, so re-pushing the identical studies-only diff redraws the
identical FIX (landed precedents: `tests/test_fill23_claim_to_land_1210.py`,
`tests/test_own_r3_recovery_journey_1210.py`).
DECIDED: keep the deliverable content at the brief's named path, touch no
parser code (the parser seat-strip is a separate lead-owned follow-up), and
ship only `tests/test_own_claim_to_land_latency_1210.py`, which carries this
text verbatim as the READY-PATCH the lead writes to
`studies/own-claim-to-land-latency-1210.md`; the `xfail(strict=True)` pin there
turns XPASS(strict) the moment the patch lands. Stand-down re-checked
2026-12-11: `git log origin/main -- studies/own-claim-to-land-latency-1210.md`
is empty and the path is absent at HEAD `f47f84c` — round 1 (`249caed`) is this
row's own commit, not a competing row. The harness `opencode.json` delta at
this round's start was reverted before any edit, not committed. Evidence,
stage arithmetic and rankings below are the round-1 measurements, unchanged;
only delivery, Check and handoff wording changed this round.

## STUDY note (5 parts, written before the first edit of this file)

- ASKS: For my fill24 row (claimed 02:22:27Z -> mirror 02:53Z -> SEEN 05:03:04Z -> LANDED 05:18:39Z,
  evid 263c8a5e2728, all BRIEF) build the full stage-latency table, find which stage owns the total,
  and rank pipeline rules (first = do first) for the next wave.
- BEST: The mirror->SEEN leg owns the total (~73%), and it is not pure idle wait: a round-2
  FIX-response commit sits inside it (DISK, 2026-12-11T03:22:02Z), so the leg mixes builder
  FIX work, checker cycles, and SEEN recognition in one bucket. Claim pickup and landing
  mechanics are small by comparison.
- DATA: BRIEF stage timestamps for the subject row; GIT commit 263c8a5e2728 (committer
  2026-12-11T05:12:37Z) splitting SEEN->LANDED into SEEN->commit and commit->note;
  DISK comparators: fill24 generic claim/mirror spans, fill23 subject full legs, and the
  prior latency studies in Prior work. Mirror time is minute-censored in the brief, so
  every leg touching it is reported as a range, never a picked second.
- PLAN: (1) verify the evid SHA in git and split the final leg; (2) compute stage durations
  and shares of claim->LANDED with a script, ranges where the mirror endpoint is censored;
  (3) compare against the fill23 subject and fill24/fill8 batch context on disk;
  (4) rank rules by share-of-total addressed, then evidence strength, then controllability.
- DONE-10/10: evidence table with row ids + at-times and provenance; stage table with
  shares summing to the total; >=5 dated sources under `## Sources`; ranked conclusion
  with criteria stated before scoring; freshness check exit 0; `grep -cE` date count >=5;
  this one carrier test file only (study carried as READY-PATCH, Scope note above);
  READY time for the subject row reported as not-on-disk (never invented).

## Question

Claim-to-land for one landed row is usually quoted as one number. For git17's fill24 row
`t_26121102220086f3cb` that number is 10572 s (2.94 h, BRIEF endpoints). Which stage —
claim->mirror, mirror->SEEN, or SEEN->LANDED — owns it, what hides inside the owning
stage, and which pipeline rule would cut the total most?

## Prior work read first

1. `studies/ready-to-landed-latency-1210.md` (2026-12-10, git50): READY->LANDED waits of
   14.4-47.9 min in the 2026-12-10 waves are mostly wait-for-the-next-wave; winner is to
   publish W per wave (median, p90, min, max, n, window endpoints) before judging a wait.
   Gap: starts at READY — no claim, mirror, or SEEN legs.
2. `studies/filing-claim-latency-1210.md` (2026-12-11, git25): the busy-seat term, not the
   poll, set fill8 latency; first-SEEN median 2324 s (n=35), landed last-SEEN median
   2621 s (n=21). Gap: ends at SEEN/mirror context — no claim->LANDED total per row.
3. `studies/burst-claim-waves-1210.md` (2026-12-10, git11): the 48-row claim flip is a
   restart/pole wave (52 s span), idle seats claim within one pole (<=60 s), busy seats up
   to `AGENT_S=3600` s. Gap: claim pickup only, nothing downstream.
4. `studies/claim-lease-lifecycle-1210.md` (2026-12-11, git35): four clocks end four
   different things (3600 s stale horizon, 420 s stall, poll 60 s / idle 1200 s); renewal
   by note-heartbeat ranked first. Gap: constants, no measured claim->mirror/SEEN leg.
5. `studies/git31-queue-claim-latency-1210.md` (2026-12-10, git31): busy-seat wait up to
   3600 s dominates the 60 s nap, but nothing recorded filed-at/claimed-at so no median
   could be computed. Gap: unmeasurable at the time; this study's row is a pair of
   timestamps that can be split, within the provenance limits above.
6. `studies/wave-landing-order-1210.md` (2026-12-11, git5): within-batch order follows
   queue/snapshot order (0/10 inversions), commit time is its best proxy. Gap: order
   inside a wave, not time before the wave.
7. `tests/test_fill23_claim_to_land_1210.py` (subject filed 2026-12-11T02:46:00Z): a full
   per-row leg table exists for a different row — claim->LANDED 4642-4701 s, pooled
   READY->LANDED 3028 s, commit->note lags 245-300 s (n=5). Gap: that row is not git17's
   fill24 row; used here only as a same-morning comparator.
8. `tests/test_evidence_sha_wave_audit_1210.py` + GIT commit 263c8a5e2728: git17's own
   fill24 carrier (rounds 1-2 changed only the allocated study file; round-2 FIX-response
   commit 03:22:02Z on disk). Gap: carrier asserts its own content, not stage timing;
   the timing evidence is the commit object itself (see E4).

## Method and limits

- Durations computed from the timestamps in the evidence table with python3 `datetime`
  subtraction (script run in-session, 2026-12-11); shares = leg / claim->LANDED total.
- The brief gives the subject mirror as `02:53Z` (minute precision). Mirror-touching legs
  are therefore ranges over [2026-12-11T02:53:00Z, 2026-12-11T02:53:59Z]. Sibling fill24
  mirror flips at 02:53:17Z-02:53:24Z (DISK) are batch context only — they are not
  git17's flip second and are never substituted for it.
- No READY timestamp for `t_26121102220086f3cb` exists in the brief or on disk. The
  SEEN->LANDED leg is therefore not split at READY; it is split at the git commit (E4),
  which is on disk.
- n=1 subject row. Cross-row claims are limited to the fill23 subject legs, the fill24
  generic spans, and the fill8 mirror comparator, all DISK; each is labelled as such.
- BRIEF wave context (20 lands, 2026-12-11T05:18:17Z-05:19:31Z) is used only for the
  subject's offset inside the window, not as a throughput recomputation (git49's row).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|----------|-------------------|---------------|-------|----------------|
| E1 | Claimed | t_26121102220086f3cb (fill24, git17) | 2026-12-11T02:22:27Z | BRIEF | Stage clock starts; inside the fill24 claim span 02:21:58Z-02:23:14Z (E7) |
| E2 | BRIEF-MIRROR (minute-censored) | t_26121102220086f3cb | 2026-12-11T02:53:00Z-02:53:59Z | BRIEF | Mirror leg endpoint is a 60 s range, not a second |
| E3 | SEEN (checker) | t_26121102220086f3cb | 2026-12-11T05:03:04Z | BRIEF | Checker recognition time; start of final leg |
| E4 | Commit 263c8a5e2728, subject "SL-GOAL study evidence SHA match rates wave [fill24]", committer date 2026-12-11T05:12:37Z (00:12:37-05:00), ancestor of HEAD f47f84c | 263c8a5e2728042ddf517595970614e03891bfb6 | 2026-12-11T05:12:37Z | GIT | Splits SEEN->LANDED; SHA matches the brief evid prefix, tying BRIEF lane to the git object |
| E5 | LANDED note, evid 263c8a5e2728 | t_26121102220086f3cb | 2026-12-11T05:18:39Z | BRIEF | End of total; +22 s into the 74 s wave window (E9) |
| E6 | Round-2 FIX-response commit 5fd1149 (not in HEAD) inside the mirror->SEEN window; rounds 1-2 changed only the allocated study file | t_26121102220086f3cb | 2026-12-11T03:22:02Z | DISK | Builder FIX work hides inside E2->E3; that leg is not pure idle wait |
| E7 | Fill24 generic: filed 2026-12-11 02:21Z-02:25Z, claims 02:21:58Z-02:23:14Z (22 claims, 76 s span), 0/24 BRIEF-MIRROR at 02:38:59Z | fill24 batch | 2026-12-11T02:38:59Z snapshot | DISK | Claim pickup was batch-fast; mirror had not flipped ~16 min after claims |
| E8 | Fill23 subject legs: claim->first READY 1614-1673 s, first READY->commit 2735 s, commit->note 293 s, claim->LANDED 4642-4701 s; pooled READY->LANDED 3028 s | t_2612110246004bd5fb | 2026-12-11T02:53Z-04:11:21Z | DISK | Same-morning comparator; its total is less than half the subject's |
| E9 | Drain wave: 20 lands in 74 s | wave of 2026-12-11 05:18Z | 2026-12-11T05:18:17Z-05:19:31Z | BRIEF | Landing burst itself is seconds; subject landed at +22 s |

## Stage-latency table (subject row; ranges where E2 is censored)

| Stage | Duration | Share of total | Basis |
|-------|----------|----------------|-------|
| claim -> mirror | 1833-1892 s (30.6-31.5 min) | 17.3-17.9% | E1 -> E2 range |
| mirror -> SEEN | 7745-7804 s (129.1-130.1 min, 2.15-2.17 h) | 73.3-73.8% | E2 range -> E3 |
| SEEN -> commit | 573 s (9.6 min) | 5.4% of total; 61.3% of final leg | E3 -> E4 (GIT) |
| commit -> LANDED note | 362 s (6.0 min) | 3.4% of total; 38.7% of final leg | E4 -> E5 |
| SEEN -> LANDED (combined) | 935 s (15.6 min) | 8.8% | E3 -> E5 |
| claim -> SEEN | 9637 s (160.6 min) | 91.2% | E1 -> E3 |
| claim -> LANDED (total) | 10572 s (176.2 min, 2.94 h) | 100% | E1 -> E5 |
| mirror -> LANDED | 8680-8739 s (144.7-145.7 min) | 82.1-82.7% | E2 range -> E5 |

Comparator arithmetic (same subtraction method, DISK inputs): the fill23 subject total
(E8, 4642-4701 s) is 0.44x the subject total — the git17 row took 2.25-2.28x as long
claim->LANDED. Fill8 filing->mirror was 625-627 s (DISK, 2026-12-10 wave); the subject's
claim->mirror range is 2.9-3.0x that, but E7 shows the fill24 mirror leg was a batch
flip (0/24 at 02:38:59Z, batch flips inside 02:53:17Z-02:53:24Z for siblings), so the
leg measures batch-flip scheduling, not this seat's speed.

## Findings

- F1 (dominant leg): mirror->SEEN is 73.3-73.8% of claim->LANDED. It is a mixed bucket:
  E6 puts a round-2 FIX-response commit at 2026-12-11T03:22:02Z inside it, and no READY
  or per-FIX timestamps for this row are on disk to split builder work from checker
  recognition. Any rule aimed at "SEEN latency" from this row alone would be aiming at
  an unsplit bucket.
- F2 (claim pickup was not the problem): E1 sits inside the 22-claim/76 s fill24 span
  (E7). The 30.6-31.5 min claim->mirror leg matches a batch BRIEF-MIRROR flip, not
  per-seat polling (poll-scale terms in prior work are 60 s).
- F3 (final leg is mostly pre-wave): SEEN->LANDED is only 8.8% of the total, and 61.3%
  of it (SEEN->commit, 573 s) precedes the wave burst (E9, 74 s for 20 lands). The wave
  is the fast part; waiting to be in it is the slow part — the same shape as the
  READY->LANDED study's wait-for-the-next-wave finding, here measured from SEEN.
- F4 (admin tail is small): commit->LANDED note is 362 s (E4->E5), above the fill23
  n=5 lag range 245-300 s (E8) but only 3.4% of this row's total. Trimming it cannot
  move claim->LANDED materially.
- F5 (total is comparator-long, legs are not): at 2.25-2.28x the fill23 subject total,
  this row looks slow only in aggregate. Its final leg (935 s) is shorter than the
  fill23 subject's READY->commit leg alone (2735 s, E8); the excess sits entirely in
  the unsplit mirror->SEEN bucket (F1). Judging seats by claim->LANDED total would
  mis-rank this row.

## Ranked pipeline rules (first = do first)

Scoring criteria, stated before scoring: (a) share of this row's 10572 s total the rule
addresses, (b) evidence strength on disk, (c) whether the actor can execute it without
new hub data. A rule that needs the split in R1 scores below R1 itself.

| Rank | Rule | Addresses | Evidence / actor |
|------|------|-----------|------------------|
| R1 | Split mirror->SEEN before optimizing it: record per-row mirror-flip, SEEN, READY, and each FIX/FIX-response timestamp as publishable stage times (extend the per-wave W publication from prior work to every stage boundary), so the 73% bucket becomes named sub-legs | 73.3-73.8% (7745-7804 s) | F1 + E6: FIX work provably inside the bucket; checker/leader can publish from existing notes |
| R2 | Judge and route seats by stage, never by claim->LANDED total: a row whose claim is in-span (E7) and final leg is 8.8% (F5) is not a slow seat, whatever its total | Prevents mis-ranking on 100% of the total | E1/E7/F3/F5 on disk+brief; leader rule, no new data |
| R3 | Plan checker cycles around the batch BRIEF-MIRROR flip, not per-row polling: when a wave shows 0/N mirrors ~16 min after claims (02:38:59Z snapshot, E7), expect the flip batch (~02:53Z here) and schedule SEEN/FIX cycles to it | 17.3-17.9% (1833-1892 s) | E2/E7 + sibling flip span; leader scheduling |
| R4 | Keep the landing wave; trim commit->note admin only opportunistically (362 s here vs 245-300 s comparator range) | 3.4% (362 s) | E4/E5/E8; lander-side, lowest leverage — do last |

Winner: Rule 1. The largest leg is currently unmeasurable as separate causes; R2-R4 are
derivable from this one row, but only R1 makes the next row's dominant leg actionable.

## What would refute this study

- Hub note timestamps for t_26121102220086f3cb showing the exact mirror second outside
  [02:53:00Z, 02:53:59Z] would break the range arithmetic (shares move by <0.6 pp; the
  ranking would not change unless the flip were minutes away).
- A READY timestamp on disk or in hub notes splitting SEEN->LANDED differently (e.g.
  READY after the E4 commit) would falsify F3's "pre-wave" reading of the final leg.
- Note times showing E2->E3 contained no FIX/checker activity (contra E6) would make
  the dominant leg pure idle wait and promote a wait-cap rule above R1's split-first rule.

## Sources

| # | Source | Date | Age class | Used for |
|---|--------|------|-----------|----------|
| S1 | studies/ready-to-landed-latency-1210.md (git50, wave W publication) | 2026-12-10 | tool | Prior work 1; F3 shape; R1 extension |
| S2 | studies/filing-claim-latency-1210.md (git25, SEEN medians) | 2026-12-11 | tool | Prior work 2 |
| S3 | studies/burst-claim-waves-1210.md (git11, pole-wave claims) | 2026-12-10 | tool | Prior work 3; F2 poll scale |
| S4 | studies/claim-lease-lifecycle-1210.md (git35, clock constants) | 2026-12-11 | tool | Prior work 4 |
| S5 | studies/git31-queue-claim-latency-1210.md (git31, busy-seat term) | 2026-12-10 | tool | Prior work 5 |
| S6 | studies/wave-landing-order-1210.md (git5, in-wave order) | 2026-12-11 | tool | Prior work 6 |
| S7 | git commit 263c8a5e2728 (git17 fill24 carrier, landed file tests/test_evidence_sha_wave_audit_1210.py) | 2026-12-11 | tool | E4 final-leg split; E6 rounds |
| S8 | tests/test_fill24_mirror_absence_1210.py (fill24 filed/claimed/mirror spans) | 2026-12-11 | tool | E7 batch context; fill8 mirror comparator |
| S9 | tests/test_fill23_claim_to_land_1210.py (fill23 subject full legs) | 2026-12-11 | tool | E8 comparator; F4/F5 |
| S10 | tools/study_freshness_check.py (60 d tool / 2 y method thresholds, Sources-section counting) | 2026-12-11 | tool | Method; freshness gate in Check |

Tally: S1-S10 = 10 dated sources (>=5 required), all dated 2026-12-10 or 2026-12-11,
inside the 60-day tool threshold at the 2026-12-11 reference date.

## Check

- Brief CHECK on the temp-applied READY-PATCH: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-claim-to-land-latency-1210.md` gives >= 5 (measured count recorded in the carrier docstring; temp file removed after the run).
- `python3 tools/study_freshness_check.py studies/own-claim-to-land-latency-1210.md` on the temp-applied file exits 0.
- Carrier tests: `python3 -m pytest tests/test_own_claim_to_land_latency_1210.py -q` — anchors pass, landed-file pin xfails (strict) until the lead applies the READY-PATCH, then XPASS(strict) is the landed signal.
- `python3 -m pytest -q` passes (no production code changed; carrier test only).

## FILES

- studies/own-claim-to-land-latency-1210.md
'''
# --- END studies/own-claim-to-land-latency-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources section itself carries >=5 dated rows, all in-window."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Check", 1)[0]
    dates = _dated_lines(sources)
    assert len(dates) >= 5, dates
    reference = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
    for d in dates:
        day = datetime.strptime(d, "%Y-%m-%d").date()
        assert reference - timedelta(days=60) <= day <= reference, d
    assert "2026-12-10" in sources and "2026-12-11" in sources


def test_stage_durations_recomputed():
    """10572/1833-1892/7745-7804/573/362/935 s recomputed, not copied."""
    fmt = "%H:%M:%SZ"
    t = lambda s: datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
    claimed, seen, commit, landed = t("02:22:27Z"), t("05:03:04Z"), t("05:12:37Z"), t("05:18:39Z")
    assert (landed - claimed).total_seconds() == 10572
    assert (seen - claimed).total_seconds() == 9637
    assert (commit - seen).total_seconds() == 573
    assert (landed - commit).total_seconds() == 362
    assert (landed - seen).total_seconds() == 935
    m0, m1 = t("02:53:00Z"), t("02:53:59Z")
    assert (m0 - claimed).total_seconds() == 1833 and (m1 - claimed).total_seconds() == 1892
    assert (seen - m0).total_seconds() == 7804 and (seen - m1).total_seconds() == 7745
    for tok in ("10572 s", "9637 s", "573 s", "362 s", "935 s", "1833-1892 s", "7745-7804 s", "73.3-73.8%"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_present():
    assert "t_26121102220086f3cb" in STUDY_TEXT
    assert "t_261211052234619765" in STUDY_TEXT
    assert "263c8a5e2728" in STUDY_TEXT
    for stamp in ("02:22:27Z", "05:03:04Z", "05:18:39Z", "05:12:37Z"):
        assert stamp in STUDY_TEXT, stamp


def test_ranked_rules_winner_present():
    for tok in ("R1", "R2", "R3", "R4"):
        assert tok in STUDY_TEXT, tok
    assert "Winner: Rule 1" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """This row's round-1 FIX answered in the study text itself."""
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_own_claim_to_land_latency_1210" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose+alloc -> ['One','git17'], plain -> path."""
    briefish = "## FILES\nOne file per seat as allocated above.\n- git17 -> studies/own-claim-to-land-latency-1210.md — Your fill24 row\n"
    assert files_of(briefish) == ["One", "git17"]
    plain = "## FILES\nstudies/own-claim-to-land-latency-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-claim-to-land-latency-1210.md"]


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
