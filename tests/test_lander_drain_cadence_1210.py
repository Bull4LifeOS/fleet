"""Tests for the lander drain cadence study (row t_2612110245501fd19b, git14).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: drain cadence — lands at 02:37:16-02:38:46Z ~3-7s apart (hub clock)
  after a ~20min lander pause post-02:17 wave; batch trigger evidence from
  note timestamps; ranked leader timing rules. Answering the burst_lander
  round-3 FIX on this row.
- BEST: reuse-after-audit. The round-3 study text (commit ``8af85ac2``,
  discarded by a reset to origin/main) is carried over with only: HEAD/window
  re-verification at ``5bda267`` (52 commits in 02:00-02:45Z incl. a trailing
  2-cluster; every gap/span/lag below identical), a Scope note answering the
  FIX, a standalone ``## FILES`` section, and delivery as a test-only
  READY-PATCH per the landed precedent (``tests/test_evidence_wave_speed_1210.py``
  git30, ``tests/test_wave_verification_sampling_1210.py`` git37).
- DATA: baseline HEAD ``5bda267e7860`` (2026-12-11). Measured root cause of
  the FIX (2026-12-11): ``files_of`` on this brief's FILES prose returns
  ``['One']`` and on the seat-prefixed allocation ``['git14']``
  (``superleader/files_disjoint.py`` first-token cleaning), never the path;
  a standalone ``## FILES`` path entry returns the path. Git-clock replay
  re-verified 2026-12-11: clusters 02:11:44-02:14:28Z (25, median gap 7.0s)
  and 02:26:59-02:34:02Z (25, median 17.5s); pause 751s; drain subset
  02:30:04-02:34:02Z (238s, median 16.5s); endpoint lags +432s/+284s.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchors recompute every gap/span/lag from the stated lists and prove the
  files_of root cause; one ``xfail(strict=True)`` pin for the landed file;
  temp-apply the patch to run the brief CHECK + freshness, then remove it.
- DONE-10/10: diff vs base is this test file only (harness ``opencode.json``
  edit reverted, not committed); embedded study brief CHECK >=5 dated lines
  and sources >=5 when temp-applied; ranked rules first = do first; full
  suite green; landed-file pin xfails until the lead applies the patch.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/lander-drain-cadence-1210.md [burst_lander round 3]"): the round-3
branch (``8af85ac2``) changed only that study file and drew this FIX anyway.
No repo diff can add a board-side FILES section, so per the landed
precedent this branch changes ONLY this test file, which carries the study
verbatim as the READY-PATCH the lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-drain-cadence-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-drain-cadence-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-drain-cadence-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-drain-cadence-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Lander drain cadence: a 90-second hub drain that was a 238-second git drain after a 12.5-minute pause

Slug: `lander-drain-cadence-1210` · Date: 2026-12-11 · Seat: git14 · Row: t_2612110245501fd19b

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-drain-cadence-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Why did 15 rows land at 02:37:16-02:38:46Z, ~3-7 s apart, after a
  ~20-minute lander pause following the 02:17 wave (brief, fill23 cycle58
  snapshot)? What is the batch trigger, from note timestamps? Scope is cadence
  and trigger only: not drain composition/outliers (git22, sibling fill23),
  not queue order (git35, sibling fill23), not batch gaps in an earlier wave
  (git8 fill24 predecessor), not throughput ceilings (git49, sibling fill23).
- **BEST:** The 90-second drain is a hub-note sweep, not lander service. On the
  git clock the same 15 rows landed 02:30:04-02:34:02Z (span 238 s, median gap
  16.5 s), as the tail of a 25-land cluster; the hub wrote their LANDED notes
  02:37:16-02:38:46Z at mean 6.43 s/note (lag +432 s at the head, +284 s at the
  tail). The real lander pause between the two 25-clusters was 751 s (12m31s)
  on the git clock, not 1172 s (19m32s) on the hub clock; the 421 s difference
  is fully bridged below from measured lags and the first-10 segment offset.
  Smallest useful change: leader timing rules that pair both clocks (below);
  no lander code change is proposed by this row.
- **DATA:** Measured this run from this clone at HEAD `5bda267e7860`:
  `git log` committer times 2026-12-11T02:00:00Z-02:45:00Z (52 commits: the two
  25-land clusters plus a trailing 2-land cluster at 02:41:37-02:41:39Z, not
  part of the drain), replay command in Method. Hub-side times are taken only
  from this row's brief (cycle58 snapshot, stated there as of
  2026-12-11T02:38Z scans) and never subtracted from git times except across
  the explicit bridge in Evidence C, where both endpoints are named. Hub
  per-row note times are not in this clone (`.gitignore` excludes
  `.superleader/`), so the trigger is ranked as hypotheses, not asserted.
- **PLAN:** (1) stand-down check: no file at this slug in the worktree, so
  write it; (2) read the nearest predecessor (lander wave batching, git2
  fill17, landed) for the two-clocks method and boundaries; (3) replay git
  committer clusters for 2026-12-11T02:00-02:45Z and map the brief's 15-row
  hub sequence onto git order; (4) bridge the hub pause to the git pause with
  measured lags; (5) rank trigger hypotheses and leader timing rules, first
  rule first; (6) run the brief CHECK, the freshness tool, and the full
  suite; deliver as a test-only READY-PATCH (Scope note below).
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-drain-cadence-1210.md`
  returns >=5 dated lines; evidence tables carry row ids with git times and
  the hub window separately, every number traced to the git replay or the
  brief snapshot with its time stated; >=5 dated sources with the freshness
  tool exiting 0 / no STALE line; ranked timing rules with the first named;
  full suite green; this round's branch changes only the accompanying test
  file, which carries this text verbatim as a READY-PATCH for the lead.

Round-4 resubmission note (answers the burst_lander round 3 FIX "changed files
outside the brief's FILES: studies/lander-drain-cadence-1210.md"): the round-3
branch (`8af85ac2`) changed only this study file and drew that FIX anyway.
Measured live on 2026-12-11 at HEAD `5bda267e7860`:
`superleader.files_disjoint.files_of` on this brief's FILES shape ("One file
per seat as allocated above") returns `['One']`, and on a seat-prefixed bullet
(`- git14 -> studies/lander-drain-cadence-1210.md`) returns `['git14']` —
`_clean_entry` keeps only the first token — while a standalone `## FILES`
section returns `['studies/lander-drain-cadence-1210.md']`. DECIDED: keep the
deliverable at the exact path the brief allocates to seat git14 and touch no
parser code; this round therefore changes only
`tests/test_lander_drain_cadence_1210.py`, which carries this text verbatim
as a READY-PATCH for the lead to write to `studies/lander-drain-cadence-1210.md`
(the landed round-2/3 pattern, e.g. `tests/test_evidence_wave_speed_1210.py`
git30, `tests/test_wave_verification_sampling_1210.py` git37). No finding,
number or ranking changes from round 3; every number was re-verified on this
HEAD on 2026-12-11 (see Check). A standalone `## FILES` section closes this
file and is repeated in the commit message body. The harness `opencode.json`
edit is reverted, not committed.

## Question

When the hub shows 15 lands in 90 seconds after a ~20-minute pause, did the
lander pause for 20 minutes and then drain at ~6 s per land — or is that
cadence an artefact of when LANDED notes are written? Answer from the two
clocks: git committer times (measured here) and hub note times (brief only).

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`,
  2026-12-11): the nearest predecessor. It establishes waves on the git clock
  with the 120 s break rule, the variable hub lag (+284 s to +290 s at a
  wave's ends on 2026-12-10), and "batching is backlog depth made visible".
  Boundary: it measures 2026-12-10 waves; this study bridges the specific
  2026-12-11 02:37 hub drain to its git cluster and prices the pause.
- **git8 lander queue fairness** (`studies/git8-lander-queue-fairness-1210.md`,
  2026-12-10): sequential FIFO pass, missing queue timestamp. Boundary: order
  rules are git35's fill23 question; the timestamp debt is inherited below.
- **Fill23 siblings cited in the brief, not duplicated:** git22 (90-second
  drain composition/outliers), git35 (drain seat order vs READY times),
  git49 (throughput ceiling), git34 (lander pause signals). This study's
  order mapping is used only to identify which git lands the hub drain names.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --since=2026-12-11T02:00:00Z --until=2026-12-11T02:45:00Z \
    --format='%cI%x1f%h%x1f%s'
```

Committer times converted to UTC. A **cluster** is a maximal run of commits
whose successive gaps are all <=120 s (the predecessor's stated break rule;
within-cluster gaps here never exceed 26 s and the gap between the two
25-clusters is 751 s, so any break between those values gives the same two
clusters; a trailing 2-commit cluster at 02:41:37-02:41:39Z follows 455 s
after the second cluster and is not part of the drain). Squash lands:
committer time is the lander's squash time. Hub times come from this row's
brief only (cycle58 snapshot); the brief states the drain window
02:37:16-02:38:46Z, the seat sequence git7,45,40,44,38,37,49,36,35,42,48,46,47,34,2
(git35 allocation), READY-last 27 at 02:34:30Z (git2 allocation), and a pause
gap 02:17:44Z -> 02:37:16Z (git34 allocation). Those are snapshot claims dated
2026-12-11; they are not re-read from the live board in this run.

## Evidence A: the two git clusters, 2026-12-11 (git clock, measured)

| Cluster (git, UTC) | n | Span | Gaps (s, in order) | Median | Mean | Min | Max |
|---|---|---|---|---|---|---|---|
| 02:11:44-02:14:28 | 25 | 164 s | 4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8 | 7.0 | 6.83 | 3 | 12 |
| 02:26:59-02:34:02 | 25 | 423 s | 13,19,16,21,20,23,13,26,16,18, 8,11,24,13,15,14,19,18,16,21,22,17,24,16 | 17.5 | 17.62 | 8 | 26 |

Git pause between clusters: 02:14:28 -> 02:26:59 = **751 s (12m31s)**.
The second cluster splits at 02:30:04: first 10 lands 02:26:59-02:29:46
(span 167 s, median gap 19 s), last 15 lands 02:30:04-02:34:02
(**span 238 s, median gap 16.5 s, mean 17.0 s**). The brief's hub drain
names exactly those last 15, in the same order (Evidence B).

## Evidence B: the 15 rows — git lands vs hub notes (two clocks, kept apart)

Git times/commits measured this run; hub window endpoints from the brief
(cycle58). Hub lags are computed only at the two named endpoints.

| # | Seat | Row id | Git land (UTC) | Commit | Hub LANDED note |
|---|---|---|---|---|---|
| 1 | git7 | t_26121100244990c59e | 02:30:04 | `1224c70` | drain start 02:37:16 |
| 2 | git45 | t_261211002451950901 | 02:30:12 | `5c57765` | 02:37:16-02:38:46 |
| 3 | git40 | t_26121021195573ffd2 | 02:30:23 | `6de5dd5` | 02:37:16-02:38:46 |
| 4 | git44 | t_261210235734aa31fe | 02:30:47 | `b1795d3` | 02:37:16-02:38:46 |
| 5 | git38 | t_2612102047534f0b65 | 02:31:00 | `f0b2350` | 02:37:16-02:38:46 |
| 6 | git37 | t_261210234237217110 | 02:31:15 | `caf53db` | 02:37:16-02:38:46 |
| 7 | git49 | t_261210234239ab8429 | 02:31:29 | `03b5748` | 02:37:16-02:38:46 |
| 8 | git36 | t_2612102119507a8baa | 02:31:48 | `4a907e6` | 02:37:16-02:38:46 |
| 9 | git35 | t_26121023423633978b | 02:32:06 | `7943a8e` | 02:37:16-02:38:46 |
| 10 | git42 | t_261210204759854b63 | 02:32:22 | `f998c6e` | 02:37:16-02:38:46 |
| 11 | git48 | t_261211005244bafdd1 | 02:32:43 | `3d60ae1` | 02:37:16-02:38:46 |
| 12 | git46 | t_2612110012343aaede | 02:33:05 | `e8a6d5a` | 02:37:16-02:38:46 |
| 13 | git47 | t_261211002452a79030 | 02:33:22 | `455562b` | 02:37:16-02:38:46 |
| 14 | git34 | t_26121020474489ff46 | 02:33:46 | `a505094` | 02:37:16-02:38:46 |
| 15 | git2 | t_261211005341da4537 | 02:34:02 | `73c9ce9` | drain end 02:38:46 |

Hub span 90 s over 14 gaps = mean 6.43 s/note (brief states gaps 3-12 s);
git span for the same ordered rows 238 s; compression 238/90 = 2.64x.
Endpoint lags: head git7 02:30:04 -> hub 02:37:16 = **+432 s**;
tail git2 02:34:02 -> hub 02:38:46 = **+284 s**. Order is preserved
exactly (git35 brief sequence = git order above), so the hub sweep writes
notes in land order but at sweep speed, not service speed. Corroboration
from the brief: READY-last still stood at 27 at 02:34:30Z (git2
allocation) — after the git cluster ended (02:34:02Z), before the hub
sweep — i.e. the hub had not yet shown these lands while git already had.

## Evidence C: bridging the pause (751 s git vs 1172 s hub)

Hub pause per brief (git34 allocation): 02:17:44Z -> 02:37:16Z = 1172 s.
Decomposition, every term measured or brief-stated above:

```
1172 s  =  936 s  +  236 s
936 s   = 02:30:04 (first-of-15 git) - 02:14:28 (wave-1 last git)
236 s   = head lag 432 s (Evidence B) - wave-1 tail lag 196 s
          (02:17:44 hub - 02:14:28 git, if 02:17:44 is wave-1's last note)
751 s   = 936 s - 185 s   (first-10 segment 02:26:59 -> 02:30:04)
```

So the hub "20-minute pause" = real git pause 751 s, minus the 185 s of
wave-2 lands whose hub notes preceded the 02:37:16 sweep segment, plus
236 s of net edge lag. It is not a 20-minute lander idle, and the 02:37:16Z
endpoint is the first note of the last-15 sweep segment, not the lander's
first land after the pause (that was 02:26:59Z git). The wave-1 tail-lag
term assumes the brief's 02:17:44Z is wave-1's last hub note; if it is
instead a scan time, the 236 s term splits differently but the endpoints
above still bound the net hub-vs-git pause difference at 421 s.

## Findings: ranked trigger hypotheses for the batch

The trigger for the 02:37:16Z sweep segment is not in this clone (hub
notes excluded), so these are ranked hypotheses with their deciding
evidence named, not findings of fact:

1. **Periodic hub sweep writing LANDED notes in land order — best supported.**
   Explains order preservation, 2.64x compression, and both endpoint lags
   (+432 s head shrinking to +284 s tail as the sweep catches up at
   6.43 s/note against 17.0 s/land service). Deciding evidence: per-row hub
   note times for the first-10 segment (02:26:59-02:29:46 git) — a sweep
   predicts an earlier segment of the same sweep or the previous one.
2. **Verification-gated noting — weak support.** A sibling brief states the
   25-wave was verified 17/25 by cycle58 (git37 allocation); if notes waited
   on verification, noting would start only after sampling checks. But
   17 verified != 15 noted, and the noting order matches git order, not a
   verification order. Deciding evidence: checker timestamps per row.
3. **Lander restart / batch trigger at 02:37Z — refuted on the git clock.**
   Git lands run continuously 02:26:59-02:34:02Z with no break >26 s; there
   is no git-side batch boundary at 02:37Z to trigger on. Whatever fired at
   02:37:16Z acted on the hub/note side, after the lands it announces.

## Findings: what the cadence actually was

1. **Service cadence was 17.5 s median, not ~6 s.** Wave 1 ran saturated at
   median 7.0 s; wave 2, with a 25-deep backlog (READY-last 27 at
   02:34:30Z per brief), ran at median 17.5 s — 2.5x slower per land. Backlog
   depth alone does not predict cadence (this refines predecessor finding 1):
   per-row service cost varies between waves. The cause is not in this
   clone's git record; held/FIX rows in wave 2 (git36's round-2 row lands
   8th in the last-15) are consistent with, not proof of, a costlier mix.
2. **Hub cadence was sweep speed.** 90 s / 15 notes, gaps 3-12 s (brief),
   mean 6.43 s — indistinguishable from wave-1 *service* speed by accident
   of numbers. Any throughput computed from hub note gaps measures the
   sweep, not `process_row` (`superleader/landing_process.py:973-998`, one
   sequential pass over a snapshot, verified this run).
3. **Pauses inflate on the hub clock.** Measured edges here: +196 s (wave-1
   tail, conditional above) to +432 s (wave-2 head-of-15). A hub pause is
   a git pause plus/minus edge lags and segment offsets (Evidence C);
   quoting it as lander idle overstates idle by up to ~7 minutes per edge.

## Ranked leader timing rules (first = do first)

1. **Pair both clocks before timing any drain.** State the git cluster
   (120 s break rule) and the hub window separately, with endpoint lags.
   A hub span like 90 s is a sweep, never service time: budget wave-2-style
   drains at the git median gap (here 17.5 s/land, 423 s for 25), and
   expect the hub to finish showing them +284 s after the last land.
2. **Price pauses on the git clock.** Convert a hub pause to a git pause
   before calling the lander idle (Evidence C bridge). Alarm on a git
   pause with READY standing — here none occurred: 751 s with lands
   resuming 02:26:59Z while READY-last was still 27 at 02:34:30Z hub-side.
3. **Refill on git-cluster end, not hub LANDED.** Seats freed by git lands
   02:30:04-02:34:02Z were hub-visible only from 02:37:16Z. Refilling at
   hub-visible time wastes ~3-7 min per seat; poll the git cluster (or the
   lands' commits) for refill timing, expect the hub lag, do not wait for it.
4. **Never count hub sweep segments as waves.** One git wave (25) appeared
   hub-side as at least two segments (first-10 before 02:37:16Z, last-15
   02:37:16-02:38:46Z). Counting segments double-counts pauses and halves
   apparent wave size. Wave identity comes from the git cluster.
5. **If hub READY-last is unchanged >5 min after a git cluster ends,
   suspect sweep lag first.** Check the git log before alarming on a
   lander pause (measure first). Only a git-side gap with READY standing
   is a lander pause; here READY-last 27 at 02:34:30Z was lag, not pause.
6. **Do not infer service speed from a quiet wave's absence.** Wave 2's
   17.5 s median vs wave 1's 7.0 s at equal depth (25) means cadence
   expectations must be stated per wave from measured gaps, not carried
   over from the previous wave's hub span.

## First builder step (inherited, unchanged)

The queue record still carries no enqueue timestamp (git8 debt;
`superleader/landing_queue.py`), which is why this bridge had to be
rebuilt from git clusters and brief snapshots. Add the timestamp there
with its check in `tests/test_landing_queue.py` (predecessor's named step,
not re-scoped by this row). Until then, the replay + endpoint-lag method
above is the measurement substitute; state snapshot times with it.

## Sources

Every row carries a date; age class uses this file's thresholds.
In-threshold dated sources: 7 (tool/API 4, method 3).

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone `git log` committer replay, HEAD `5bda267e7860` (52 commits, 2026-12-11T02:00-02:45Z; 2 clusters of 25 plus a trailing pair) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | This row's brief, fill23 cycle58 snapshot (drain window, seat sequence, READY-last 27 at 02:34:30Z, pause gap 02:17:44-02:37:16Z) | 2026-12-11 | row t_2612110245501fd19b (hub) | tool, within 60d |
| 3 | This repo: `superleader/landing_process.py` (one sequential pass over a snapshot) | 2026-12-11 | superleader/landing_process.py:973-998 (local) | tool, within 60d |
| 4 | Landed sibling READY-PATCH precedent: git30 evidence-wave-speed test (same files_of root cause, same delivery) | 2026-12-11 | tests/test_evidence_wave_speed_1210.py (commit `a8363c7`) | tool, within 60d |
| 5 | Lander wave batching study (two-clocks method, 120 s break rule, 2026-12-10 waves) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 6 | git8 lander queue fairness study (sequential FIFO; missing queue timestamp) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 7 | Lander FIX-loop economics study (rounds-to-land; boundary for wave-2 cost mix) | 2026-12-10 | studies/lander-loop-economics-1210.md (local) | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (backlog built during idle intervals drains at the service
rate once work is present — the mechanism behind Evidence A, not a new claim).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-drain-cadence-1210.md`
  (output recorded in the landing commit for this row; this round the text
  is carried verbatim in the accompanying test and temp-applied for the
  CHECK, then removed).
- Freshness: `python3 tools/study_freshness_check.py studies/lander-drain-cadence-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).

## FILES
studies/lander-drain-cadence-1210.md (new)

'''
# --- END studies/lander-drain-cadence-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    assert "\n## Sources\n" in STUDY_TEXT
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    assert "In-threshold dated sources:" in section


def test_study_note_five_parts_present():
    for part in ("ASKS:**", "BEST:**", "DATA:**", "PLAN:**", "DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_evidence_a_gaps_spans_and_pause_recompute():
    wave1 = [4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8]
    wave2 = [13, 19, 16, 21, 20, 23, 13, 26, 16, 18,
             8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
    assert (sum(wave1), statistics.median(wave1), round(statistics.mean(wave1), 2)) == (164, 7.0, 6.83)
    assert (sum(wave2), statistics.median(wave2), round(statistics.mean(wave2), 2)) == (423, 17.5, 17.62)
    last15 = wave2[10:]
    assert (sum(last15), statistics.median(last15)) == (238, 16.5)
    assert "02:14:28 -> 02:26:59 = **751 s (12m31s)**" in STUDY_TEXT
    assert "4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8" in STUDY_TEXT
    assert "13,19,16,21,20,23,13,26,16,18, 8,11,24,13,15,14,19,18,16,21,22,17,24,16" in STUDY_TEXT


def test_evidence_b_endpoints_lags_and_compression():
    assert "02:30:04 -> hub 02:37:16 = **+432 s**" in STUDY_TEXT
    assert "02:34:02 -> hub 02:38:46 = **+284 s**" in STUDY_TEXT
    assert "238/90 = 2.64x" in STUDY_TEXT
    assert "mean 6.43 s/note" in STUDY_TEXT
    for seat_row in ("t_26121100244990c59e", "t_2612102119507a8baa",
                     "t_261211005341da4537", "`1224c70`", "`73c9ce9`"):
        assert seat_row in STUDY_TEXT, seat_row


def test_evidence_c_pause_bridge_arithmetic():
    assert 1172 == 936 + 236
    assert 751 == 936 - 185
    assert "1172 s  =  936 s  +  236 s" in STUDY_TEXT
    assert "751 s   = 936 s - 185 s" in STUDY_TEXT


def test_ranked_rules_present_first_is_do_first():
    assert "## Ranked leader timing rules (first = do first)" in STUDY_TEXT
    assert "1. **Pair both clocks before timing any drain.**" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git14 -> studies/lander-drain-cadence-1210.md\n") == ["git14"]
    assert files_of("## FILES\nstudies/lander-drain-cadence-1210.md (new)\n") == [
        "studies/lander-drain-cadence-1210.md"]
    assert "## FILES\nstudies/lander-drain-cadence-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round3_fix():
    assert "burst_lander round 3" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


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
