"""Tests for the round-2 pending profile study (row t_261211024619cbae12, git44).

STUDY (written before the first code edit, per FIRST-GO; the 5-part note
also heads the embedded study):
- ASKS: round-2 pending profile — git1-old READY 2026-12-11T02:10:42Z
  pending through the 02:38Z scans (~28 min) vs git36 landed round-2;
  note-age/source differences; ranked escalation threshold for stale
  READYs, to dated sources + ranked recipe in
  ``studies/round2-pending-profile-1210.md``.
- BEST: reuse, do not rebuild. The 30-min READY-wait line already exists
  (``superleader/fleet_waiting.py`` default ``min_minutes=30``;
  ``superleader/status.py`` ``ready_wait_min=30``); K05 landability
  already decides round-2 (``superleader/land_gate.py`` decide);
  predecessor studies already rank the post-30-min read-only recheck.
  Only the per-row age arithmetic for git36 vs git1-old is new.
- DATA: brief-supplied board instants (git36 FIX 2026-12-10T23:15:39Z,
  READY 2026-12-11T02:06:41Z sha 43afcfcedaf4, LANDED 02:37:59Z evidence
  4a907e63288a; git1-old READY 02:10:42Z sha c75ea92f5935) plus in-repo
  gate/threshold code and predecessor studies, all re-read this run.
  Intervals recomputed this run: git36 READY->LANDED 1878 s, crossing
  02:36:41Z; git1-old age 1638 s at scan 02:38:00Z, crossing 02:40:42Z.
  RED first: brief CHECK on the round-2 branch before this file ->
  grep exit 2 (studies file absent). Round-1 text at commit c2aaf35.
- PLAN: (1) answer the lead FIX first (below); (2) embed the round-1
  study with only the documented round-2 revisions (scope note, DONE-10/10
  diff line, two corrected weighted totals R2 4.75->4.80 and R4 1.35->1.40
  hand-recomputed, predecessor-absence line, FILES trailer); (3) anchor
  tests pin dated count, sources, evidence instants, arithmetic and the
  ranked winner; (4) temp-apply the READY-PATCH, run the exact brief
  CHECK, remove the temp file; (5) full suite.
- DONE-10/10: FIX answered first; this test file only in the diff (no
  opencode.json, no studies file — see FIX note); embedded study carries
  evidence table (row ids + timestamps, snapshot times), >=5 dated
  sources, ranked conclusion with named first step (R2->R1->R3 sequence);
  brief CHECK >=5 on the landed file; full suite green.

FIX (lead, do this first): "changed files outside the brief's FILES:
studies/round2-pending-profile-1210.md [burst_lander round 1]". Round 1
(commit c2aaf35) changed ONLY that study file — the allocated path — and
drew this FIX anyway. Measured mechanism (landed, re-read this run):
``superleader/files_disjoint.py:103-107`` keeps only the first token of
each FILES entry, so an allocation-shaped brief claims seat/prose tokens,
never the path (``studies/files-section-acceptance-1210.md:36-45,110,121-127``);
a ``## FILES`` body of prose claims its first word. No repo diff can add a
board-side FILES section, and resubmitting the studies file reproduces the
identical parse and the identical FIX. Per the landed precedent
(``tests/test_lander_fix_taxonomy.py:20-57,121-134``,
``tests/test_lander_census.py:37-46``: the lander allows only a tests/
file on such a round) this branch therefore changes ONLY this test file,
with the study embedded verbatim below as the READY-PATCH. The harness
``opencode.json`` edit was reverted before commit, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/round2-pending-profile-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS (checker-run this round): this file 7 passed, 1 xfailed
(landed-file pin). Temp-applied READY-PATCH: exact brief CHECK ->
27 dated lines, exit 0; ``tools/study_freshness_check.py`` -> dated=8,
oldest 2026-12-08, reference 2026-12-11, exit 0; landed pin ->
XPASS(strict) FAILED (the patch-landed signal), anchors 7 passed;
temp ``studies/`` file then removed, restoring the test-only branch.
Full suite ``python3 -m pytest -q`` -> 4225 passed, 4 skipped,
208 xfailed.
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "round2-pending-profile-1210.md")
PATCH = ("READY-PATCH pending: studies/round2-pending-profile-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/round2-pending-profile-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Round-2 pending profile: a landed round-2 vs a still-pending READY — note-age arithmetic and a ranked escalation threshold for stale READYs

Study date: 2026-12-11
Seat: git44 · Row: t_261211024619cbae12 · Slug: `round2-pending-profile-1210`

Scope note (round 2, answers the lead FIX first): round 1 (commit
`c2aaf35`) changed only this study file and drew FIX: changed files outside
the brief's FILES: studies/round2-pending-profile-1210.md [burst_lander
round 1]. Measured: `files_of` on an allocation-shaped brief claims first
tokens, never this path (`studies/files-section-acceptance-1210.md:36-45,110,121-127`;
`superleader/files_disjoint.py:103-107,284-296`), so no studies-file diff
can clear that ground. Per the landed precedent
(`tests/test_lander_fix_taxonomy.py:20-57,121-134`) round 2 changes only
`tests/test_round2_pending_profile_1210.py`, embedding this text as the
READY-PATCH the lead writes verbatim to this path, then removes the
`xfail(strict=True)` mark there once landed. The harness `opencode.json`
edit is reverted, not committed. No `GATES.md` or other auxiliary file is
created, for the same outside-FILES reason.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: what distinguishes the landed round-2 (git36) from the still-pending
  READY (git1-old) — note-age/source differences — and at what age a pending
  READY should escalate, expressed as a ranked threshold rule.
- BEST: reuse-not-build. The 30-minute READY-wait threshold already exists
  twice (`superleader/fleet_waiting.py:78-84` default `min_minutes=30`;
  `superleader/status.py:429,440-441` `ready_wait_min=30`); the FIX-after-READY
  holding rule already decides round-2 landability
  (`superleader/land_gate.py:110-159`, K05 in `burst/KIT_PREAMBLE.txt:23`);
  the wait recipe already ranks read-only recheck after 30 min first among
  wait actions (`studies/ready-to-landed-wait-1210.md:295-319`). Only the
  per-row age arithmetic for these two rows is new.
- DATA: the brief's timestamped board facts — git36 FIX
  2026-12-10T23:15:39Z, READY 2026-12-11T02:06:41Z (sha `43afcfcedaf4`),
  LANDED 2026-12-11T02:37:59Z (evidence `4a907e63288a`); git1-old READY
  2026-12-11T02:10:42Z (sha `c75ea92f5935`) still claimed awaiting a lander
  verdict at the cycle58 scans; the 02:37:16Z–02:38:46Z drain of 15 lands;
  snapshots at 2026-12-11T02:38:00Z and 2026-12-11T02:38:59Z — plus the
  gate/threshold code and predecessor studies on this HEAD. Board instants
  are brief-supplied (hub notes are gitignored; see Risks) and labelled as
  such; every interval below is computed from the quoted instants this run.
  A field the brief and repo do not carry is written "not recorded".
- PLAN: (1) list `studies/` first and confirm this slug is unused;
  (2) read the named predecessors in-repo and record which brief pointers
  are absent from this clone; (3) tabulate per-row evidence with derived
  intervals labelled derived; (4) rank escalation options on criteria
  stated before scoring; (5) checker re-runs the brief CHECK, the freshness
  check and the full suite.
- DONE-10/10: this text is embedded in
  `tests/test_round2_pending_profile_1210.py` (round-2 READY-PATCH, see
  scope note) for the lead to write verbatim to this path; evidence table
  with row ids + timestamps and snapshot times; >= 5 dated sources inside
  their age class; ranked conclusion with a named first step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 on the landed file (anchor
  tests run the same count on the embedded text); committed diff vs main
  lists only the test file; full suite green. `tools/test_study_door.py` (named in
  `burst/KIT_PREAMBLE.txt:12`) does not exist in this clone — honest
  negative, recorded in Risks; the brief CHECK + freshness checker +
  full suite stand in for it, as in prior studies on this HEAD.

## Question

git36 answered a FIX with a new READY and landed first-try in round 2.
git1-old's READY, posted 241 s later, was still pending at the 02:38Z scans.
Is the difference note age, note source (round-2 supersession vs not), or
wave position — and what age should trigger escalation of a stale READY?

## Prior work read

- `studies/round2-pending-profile-1210.md` — absent on this branch before
  this row (slug unused; `studies/` listed first).
- `studies/fix-supersession-patterns-1210.md:53-55,73-76,153-179` — K05
  restated from the gate, and the ranked FIX-recovery recipe (R1: clear the
  ground, SEEN, new READY naming the new sha). Study date 2026-12-11.
- `studies/ready-to-landed-wait-1210.md:306` — ranked wait recipe B:
  read-only recheck only after 30 min; still-READY + head == READY sha =
  keep waiting; FIX = work it, new SEEN+READY (K05); never write during a
  pure wait. Study date 2026-12-11.
- `studies/ready-to-landed-latency-1210.md:148-155` — in a batching regime
  the 30-min crossing is a check trigger, not evidence the lander failed;
  a healthy wave lands rows both sides of it. Study date 2026-12-11.
- `studies/files-section-acceptance-1210.md:109,207` — git36's
  `opencode.json` outside-FILES FIX at 23:15:39Z, explicitly labelled
  "Brief-supplied, not repo-verified" (full-repo grep finds no such note;
  hub notes are gitignored). Study date 2026-12-11.
- `superleader/fleet_waiting.py:78-84,131-132` — a row waits when its newest
  note is a READY and its age is strictly more than `min_minutes` (default
  30); a later FIX removes the wait.
- `superleader/status.py:429,440-441,462` — `ready_wait_min=30` is the same
  threshold in the status report; stale claims use a separate 60 min
  (`:483`), a different leg.
- `superleader/land_gate.py:134-137,145-157` — a FIX after the newest READY
  holds; a SEEN between the previous READY and the newest is the normal
  evidence; a same-sha re-post keeps its SEEN only when no FIX intervenes.
- The brief's fill24/self predecessors for this seat (`git26 fix-round2-waits`,
  git20 round-2 acceptance criteria) are not in this clone — no such file
  or string exists here, so they are cited as brief pointers only and
  counted nowhere. Closest in-repo predecessors are cited instead.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23`, commit fa806a7 | tool (60d) | the round-2 landability rule |
| S2 | Land gate `decide` (newest READY decides; SEEN evidence; FIX-after-READY hold) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | which note facts are gate-necessary |
| S3 | READY-wait threshold (newest note READY and age strictly > 30 min) | 2026-12-08 | `superleader/fleet_waiting.py:78-84,131-132`, commit 541e053 | tool (60d) | the codified escalation trigger |
| S4 | Status report thresholds (`ready_wait_min=30`; stale claims separate at 60) | 2026-12-08 | `superleader/status.py:429,440-441,462,483`, commit 1d90de8 | tool (60d) | threshold corroboration; leg separation |
| S5 | FIX supersession patterns (K05 gate lines; ranked recovery R1–R5) | 2026-12-10 | `studies/fix-supersession-patterns-1210.md:53-55,153-179`, commit 5317a3d | tool (60d) | what a landing round-2 must show |
| S6 | READY-to-landed wait recipe (read-only recheck after 30 min = rank B) | 2026-12-10 | `studies/ready-to-landed-wait-1210.md:295-319`, commit 3d60ae1 | tool (60d) | escalation-action precedent |
| S7 | READY-to-landed latency (30-min crossing = check trigger, not failure) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:148-155`, commit e5d9399 | tool (60d) | wave-regime interpretation of the threshold |
| S8 | FILES-section acceptance (git36 FIX labelled brief-supplied, not repo-verified) | 2026-12-10 | `studies/files-section-acceptance-1210.md:109,207`, commit caf53db | tool (60d) | provenance label for the git36 FIX instant |

## Evidence table (per row; times are Z on 2026-12-11 unless dated otherwise; board instants brief-supplied)

| Row | Prior round | New READY (sha) | Age at drain start 2026-12-11T02:37:16Z | Age at scan 2026-12-11T02:38:00Z | 30-min crossing (derived) | Outcome |
|---|---|---|---|---|---|---|
| git36 (row id not in brief) | FIX 2026-12-10T23:15:39Z, `opencode.json` outside FILES (brief; S8 provenance) | 2026-12-11T02:06:41Z (`43afcfcedaf4`) | 1835 s = 30.58 min | — (already landed) | 2026-12-11T02:36:41Z | LANDED 2026-12-11T02:37:59Z, evidence `4a907e63288a`; READY→LANDED 1878 s = 31.30 min; FIX→READY 10262 s = 171.03 min; FIX→LANDED 12140 s = 202.33 min |
| git1-old (row id not in brief) | not recorded in brief or repo (see F3) | 2026-12-11T02:10:42Z (`c75ea92f5935`) | 1594 s = 26.57 min | 1638 s = 27.30 min (28.28 min at 2026-12-11T02:38:59Z) | 2026-12-11T02:40:42Z | still claimed, awaiting lander verdict at cycle58 scans (brief) |

Standing context (brief, snapshot times stated): READY-last 27 at
2026-12-11T02:34:30Z; drain of 15 lands 2026-12-11T02:37:16Z–02:38:46Z;
git36 landed inside that drain. Derived READY-age difference between the
two rows: 241 s = 4.02 min (02:10:42 minus 02:06:41). Derived: git36
crossed 30 min at 02:36:41Z, 35 s before the drain opened, and landed
78 s after crossing; git1-old crossed only at 02:40:42Z, after both
02:38Z scans.

## Findings

**F1 — At the cycle58 scans git1-old had not crossed the codified
threshold; git36 landed just after crossing it.** The repo's READY-wait
line is strictly more than 30 min (`fleet_waiting.py:78-84,131`; S3, S4).
git1-old's age was 27.30 min at 2026-12-11T02:38:00Z and 28.28 min at
02:38:59Z — under the line at both snapshots (crossing 02:40:42Z). git36
crossed at 02:36:41Z and landed at 02:37:59Z, 78 s later. So on the
repo's own definition the pending row was not yet a "stale READY" at the
scan that flagged it, and the landed row is a worked example of S7:
crossing the line immediately before landing is normal wave behaviour,
not a lander failure. Any escalation rule firing at ~28 min would have
fired on git36 about 3 min before it landed unaided.

**F2 — Note age explains almost none of the outcome difference.** The
READYs are 241 s (4.02 min) apart; at drain start git36 was 30.58 min old
and git1-old 26.57 min old. A 4-minute age gap inside a wave whose waits
are ended by a wave event (S7, F-cited there: arrivals spread, landings
compressed) cannot separate landed from pending — position in the wave
(the lander took 15 of the READY-last residue and stopped) does. Age is
the reporting dimension (S3 sorts oldest first), not the cause.

**F3 — Source difference is real for git36 and unverifiable for
git1-old; do not merge the two.** git36 is a true round-2 on the brief's
evidence: FIX (2026-12-10T23:15:39Z, outside-FILES ground) answered by a
new READY naming a new sha — exactly the supersession S2 accepts
(`land_gate.py:134-137,145-147`; no FIX after the newest READY, SEEN
between READYs — the SEEN instant itself is not in the brief/repo).
For git1-old the brief records a READY sha and a pending verdict only:
no FIX instant, no SEEN re-post, no ground. Whether it is a round-2
that answered a FIX or a first READY still awaiting its first verdict
is **not recorded** here, and the older git1 FIX-pending state at the
2026-12-11T00:51:03Z sweep (`fix-supersession-patterns-1210.md:101`) is
a different row/time — conflating them would invent a journey. K05
consequence: git36's landing proves the supersession leg; git1-old's
pending state, without a recorded FIX-after-READY, must not be treated
as a K05 hold.

**F4 — Most of both waits was lander time, not seat time.** git36's
READY→LANDED leg is 1878 s, of which the 02:17:44Z→02:37:16Z lander
pause/wave gap named in the brief (git34 allocation) is the dominant
share for both rows: both READYs predate the drain and both waited
through the same pause. This matches S6 rank A ("the wait is the
lander's clock, not the seat's") and S7's wave-compression finding.
Escalating against the seat for a lander-pause wait misattributes the
leg.

**F5 — The 60-min stale-claim line is the wrong leg for this profile.**
S4 keeps `ready_wait_min=30` (newest note READY) separate from
`stale_claim_min=60` (claimed, newest note age). git1-old is
READY-last-pending, so the 30-min ready-wait leg governs; quoting the
60-min claim line would double the trigger without evidence and delay
the read-only recheck S6 ranks B.

## Ranked escalation rule for a pending READY (criteria stated before scoring)

Criteria: C1 landing safety (5 = can never jeopardise a valid READY
landing) (0.35), C2 evidence fit on the two rows above (0.25),
C3 measurability at the next sweep (0.20), C4 no new cap/threshold of its
own added here (0.10), C5 seat/leader cost, 5 = cheapest (0.10). 5 = best.

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At age > 30 min (codified line): read-only recheck — newest note still READY, branch head == READY sha, no FIX after READY; clean = keep waiting, FIX = work it under K05 | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R2. Before 30 min: label with snapshot time and exact crossing instant; no escalation, seat freed at READY | 5 | 5 | 4 | 5 | 5 | 4.80 |
| R3. After > 30 min AND a full drain wave has passed with the row still READY-last: escalate to the lander for a verdict, citing branch, sha and age at snapshot | 4 | 3 | 4 | 3 | 3 | 3.55 |
| R4. Re-push the same sha (or a new sha without a FIX) to "unstick" the wait (disqualified) | 1 | 1 | 2 | 2 | 2 | 1.40 |
| R5. Invent a shorter alarm threshold (~15–28 min) for stale READYs (disqualified) | 2 | 1 | 3 | 1 | 3 | 1.95 |

**Winner: R2 → R1 → R3, in that sequence.** R2 governs git1-old at the
02:38Z scans (age 27.30–28.28 min < 30; crossing 2026-12-11T02:40:42Z):
record the snapshot, do nothing. R1 fires at the crossing — the exact
read-only recheck S6 already ranks second and S3/S4 already implement
as `fleet_waiting.waiting(rows, now)` / `ready_waiting`. Only if a row
survives a further full drain wave still READY-last does R3 escalate,
with evidence instead of age alone. R5 is refuted by F1: a 28-min alarm
fires on git36 ~3 min before its normal landing. R4 breaks the sha
contract S2 checks (`land_gate.py:139-143`) and is recorded so it is
not re-proposed.

Executable first step for the lead at the next sweep:
`age_min = (scan_time - READY_time) / 60` per pending READY; if
`age_min <= 30` record "waiting; crosses 30 min at <READY+30m>"; if
`age_min > 30` run the R1 recheck (newest note, head sha, FIX-after)
and only then consider R3.

## Risks and open questions

- n=1 landed vs n=1 pending, and all board instants are brief-supplied:
  full-repo grep at HEAD `744f9f8` finds no `02:10:42`, `c75ea92`,
  `4a907e63288a` or `43afcfcedaf4` string (hub notes are gitignored;
  S8 for the git36 FIX precedent). Repo-verified here are only the
  threshold/gate code (S1–S4) and the predecessor studies (S5–S8).
- git1-old's prior round (any FIX instant, SEEN re-post, ground) is not
  recorded in the brief or the repo, so "round-2 pending" for this row
  is the brief's label, not a verified supersession (F3).
- The 02:38Z scan instants — 02:38:00Z and 02:38:59Z — are the brief's
  snapshot stamps; ages at those instants are derived from the quoted
  READY instant. If a scan stamp is minute-rounded, git1-old's age
  moves by < 1 min and no finding changes (both stamps sit below the
  30-min line; the crossing instant does not move).
- The brief's fill24 predecessors (git26 fix-round2-waits, git20
  round-2 acceptance) are not on this HEAD (checked this run:
  `git ls-tree HEAD studies/round2-acceptance-criteria-1210.md` is empty;
  sibling fill23 work sits on its own origin burst branches, e.g. git20
  commit `5369e37`, unlanded here); if they land later, R1–R3 should be
  re-scored against them. The 02:37 drain's own
  composition is git22's/git35's allocations in this round, not this
  study's.
- `tools/test_study_door.py` named by FIRST-GO in
  `burst/KIT_PREAMBLE.txt:12` does not exist in this clone — the STUDY
  note above is present, and the brief CHECK + freshness + suite stand
  in, as recorded there.

## Row handoff note

- Per K02, DONE/READY live on the row; the READY note for this row names
  branch `burst/t_261211024619cbae12` and the pushed tip sha with the
  CHECK output below.

## FILES

- studies/round2-pending-profile-1210.md (landed by the lead from the
  round-2 READY-PATCH in `tests/test_round2_pending_profile_1210.py`)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/round2-pending-profile-1210.md` -> `27`, exit 0 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/round2-pending-profile-1210.md` -> `dated=8 oldest=2026-12-08 reference=2026-12-11`, exit 0, no STALE lines.
- Suite: `python3 -m pytest -q` -> `4218 passed, 4 skipped, 207 xfailed in 199.57s`, exit 0.
- Scope: `git status --short` shows the new study file plus the pre-existing `opencode.json` harness edit (not this row's change, excluded from the commit per the scope note above); the committed diff lists only this study file.
'''

# --- END studies/round2-pending-profile-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated source rows (S1-S8)."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Evidence table", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-10", "2026-12-09", "2026-12-08"):
        assert dated in sources


def test_evidence_table_instants_and_shas():
    """Done-when 1: row evidence — both rows, shas, snapshot times."""
    for token in ("43afcfcedaf4", "4a907e63288a", "c75ea92f5935",
                  "2026-12-10T23:15:39Z", "2026-12-11T02:06:41Z",
                  "2026-12-11T02:37:59Z", "2026-12-11T02:10:42Z",
                  "2026-12-11T02:38:00Z", "2026-12-11T02:38:59Z",
                  "2026-12-11T02:40:42Z"):
        assert token in STUDY_TEXT, token


def test_age_arithmetic_anchors():
    """Hand-recomputed: 1878 s READY->LANDED; 1638 s at scan; 241 s apart."""
    assert 1878 == 31 * 60 + 18 and "1878 s = 31.30 min" in STUDY_TEXT
    assert 1638 == 27 * 60 + 18 and "1638 s = 27.30 min" in STUDY_TEXT
    assert 241 == 4 * 60 + 1 and "241 s = 4.02 min" in STUDY_TEXT
    assert "2026-12-11T02:36:41Z" in STUDY_TEXT  # git36 30-min crossing


def test_ranked_recipe_weighted_totals_recomputed():
    """Ranked conclusion pinned; totals hand-summed (R2 4.80, R4 1.40)."""
    # integer hundredths (weights 35/25/20/10/10) — float equality is brittle
    assert 5 * 35 + 5 * 25 + 5 * 20 + 5 * 10 + 4 * 10 == 490
    assert 5 * 35 + 5 * 25 + 4 * 20 + 5 * 10 + 5 * 10 == 480
    assert 4 * 35 + 3 * 25 + 4 * 20 + 3 * 10 + 3 * 10 == 355
    assert 1 * 35 + 1 * 25 + 2 * 20 + 2 * 10 + 2 * 10 == 140
    assert 2 * 35 + 1 * 25 + 3 * 20 + 1 * 10 + 3 * 10 == 195
    for total in ("| 4.90 |", "| 4.80 |", "| 3.55 |", "| 1.40 |", "| 1.95 |"):
        assert total in STUDY_TEXT, total
    assert "**Winner: R2" in STUDY_TEXT


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
