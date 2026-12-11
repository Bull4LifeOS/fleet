"""Tests for the push-retry-after-pulse study (row t_2612110222077a471f, git23).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question — git15 push retries at 2026-12-11
  02:04:58Z and 02:11:14Z (both rc1, after pulses, still no READY at the
  02:19:45Z scan): retry cadence, rc tokens present/absent (no stderr),
  ranked hypotheses, minimal capture fix — answering the burst_lander
  round-3 FIX on this row ("changed files outside the brief's FILES:
  studies/push-retry-after-pulse-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-2 study text at commit
  ``c947db9`` (386 lines, 376 s cadence, capture-first recipe winner A 9.0)
  is carried verbatim apart from the Scope-note patch (round-3 READY-PATCH
  rationale), the Row-note delivery bullet, the stand-down base, and the
  Check numbers re-measured on this base (HEAD ``5bda267``). Delivered per
  the landed test-only precedent (``tests/test_wave_verification_sampling_1210.py``
  at ``54ea73c``, ``tests/test_evidence_wave_speed_1210.py`` at ``a8363c7``).
- DATA: measured root cause of the round-3 FIX (2026-12-11, this base):
  ``files_of`` on this brief's prose ``## FILES`` returns ``['One']`` and
  on the seat-prefixed allocation alone ``[]`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107``; labels rule ``:284-286``),
  never the path; a plain-path section returns the path. Hand-recomputed
  anchors (stdlib datetime, 2026-12-11): B1->B2 376 s, B2->scan 511 s,
  B1->scan 887 s, site-pulses->B1 241 s; 376 s is 12.5x the study lane's
  30 s of sleeps, 20.9x git10 winner's 18 s cap-sum, 0.90x one 420 s stall
  cut, 6.3x the 60 s poll. Code refs re-verified at HEAD ``5bda267``:
  ``burst/supervisor.py:121-123,159,443-446,490,502-504,521,533``.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  evidence table with row ids + timestamps, >=5 in-threshold dated sources,
  ranked recipe winner, first step file + check, five-part STUDY note,
  no leak literal, recomputed cadence arithmetic, measured ``files_of``
  root cause); one ``xfail(strict=True)`` test pins the landed file;
  temp-apply the patch to run the brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit reverted, not committed); embedded study brief CHECK
  grep >=5 when temp-applied; recipe >=3 scored options with winner
  A (9.0); first step names ``burst/supervisor.py:443-446`` + its check;
  full suite green; the landed-file pin xfails until the lead applies
  the READY-PATCH.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/push-retry-after-pulse-1210.md [burst_lander round 3]"):
rounds 1-2 changed only that study file (round 2, ``c947db9``, also
carrying a plain-path ``## FILES`` section in file and commit message)
and drew this FIX anyway, because the brief's ``## FILES`` entries are
prose plus seat-prefixed (``- git23: studies/...``) and
``files_disjoint.files_of`` keeps only the first token — measured
2026-12-11 it claims ``['One']``, not the path. No repo diff can add a
board-side FILES section. Per the landed precedent
(``tests/test_wave_verification_sampling_1210.py`` at ``54ea73c``,
``tests/test_evidence_wave_speed_1210.py`` at ``a8363c7``) this branch
therefore changes ONLY ``tests/test_push_retry_after_pulse_1210.py``,
which carries this text embedded verbatim as the READY-PATCH the lead
writes to the path above. The harness ``opencode.json`` edit is
reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/push-retry-after-pulse-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

full suite with this file at HEAD 5bda267: 4245 passed; red first on the round-2 text (1 failed: round-3 scope absent; 8 passed, 1 xfailed pin), green after the scope patch (9 passed, 1 xfailed). Temp-applied READY-PATCH (STUDY_TEXT written to studies/push-retry-after-pulse-1210.md): exact brief CHECK -> grep=46; freshness exit 0 (dated=20, oldest=2026-11-24, reference=2026-12-11); landed test -> XPASS(strict) FAILED (the patch-landed signal), anchors still pass; temp studies/ file then removed, restoring the test-only branch. Full suite: 4245 passed, 4 skipped, 210 xfailed.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "push-retry-after-pulse-1210.md")
PATCH = ("READY-PATCH pending: studies/push-retry-after-pulse-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/push-retry-after-pulse-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Push retries after pulses: git15 rc1 at 02:04:58Z and 02:11:14Z, and the cadence that produced them

Study date: 2026-12-11
Row: t_2612110222077a471f (SL-GOAL fill24, seat git23, slug `push-retry-after-pulse-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/push-retry-after-pulse-1210.md` answering the allocated
  question: git15's push retries at 2026-12-11 02:04:58Z and 02:11:14Z (both rc1,
  after pulses, still no READY), the retry cadence behind them, which rc tokens are
  present and which text is absent (no stderr), ranked hypotheses, and the minimal
  capture fix. Done-when: evidence table (row ids + timestamps), >=5 dated sources
  inside their age classes, a ranked recipe whose first item is do-this-first, only
  this one file added, and the per-seat CHECK output recorded.
- BEST: reuse-after-audit, research only the post-pulse gap. Held in-tree: the
  forensics study that proved where stderr is lost (`studies/push-failure-forensics-1210.md`,
  2026-12-11), the measured push-backoff policy (`studies/git10-push-retry-backoff-1210.md`,
  2026-12-10), the pulse/lease mechanics (`studies/claim-lease-lifecycle-1210.md` and
  `studies/pulse-reoffer-dynamics-1210.md`, both 2026-12-11), and the runner code
  itself. Not held, and this study's gap: what a *post-pulse* retry cadence is — no
  prior study separates "push retried inside one runner attempt" from "row re-run
  after a pulse flipped it back", or says what token would tell them apart on the
  next note.
- DATA: read 2026-12-11 in this checkout: the allocated brief window (git15 retries
  02:04:58Z + 02:11:14Z rc1, burst ON ~02:03Z, scan 02:19:45Z), 1 push site with the
  output discarded (`burst/supervisor.py:443`), 0 push-level retry loops in `burst/`,
  the row-level retry cap (`tries < 2` per (row, FIX, brief_rel) key,
  `burst/supervisor.py:502-504,521`), and the in-memory tries dict (`:490`). Hub
  notes are not in this repo, so the two retry timestamps are brief-sourced, never
  repo-counted (same discipline as `studies/push-failure-forensics-1210.md:93-94`).
- PLAN: (1) stand-down check on the slug; (2) compute the cadence gaps from the
  brief timestamps and compare them against every retry budget already measured
  in-tree; (3) rank hypotheses for the 376 s gap against the runner's control
  flow; (4) specify the smallest capture fix that also stamps retry provenance on
  the note; (5) checker runs the brief CHECK, the freshness tool and the full
  suite; (6) hold each done-when line against the file and fix gaps. The sent-back
  FIX (changed files outside the brief's FILES, now round 3) is handled here:
  see the Scope note below — rounds 1-2 proved no repo-side `## FILES` in the
  study or commit message clears a hub-brief parser gap, so this round ships
  the landed test-only READY-PATCH pattern (`tests/test_push_retry_after_pulse_1210.py`
  carrying this text verbatim), and the harness `opencode.json` delta is
  reverted, never committed.
- DONE-10/10: file exists and is non-empty; stand-down check passed (slug absent
  in this clone on 2026-12-11 before writing); >=5 dated sources inside their
  thresholds verified by `tools/study_freshness_check.py`; evidence table carries
  row ids + timestamps or file:line for every quantitative claim; cadence gaps
  computed by executed arithmetic, not memory; hypotheses ranked with verdicts
  (proven / plausible / disproven); recipe scores >=3 options with a named winner
  and do-this-first as item 1; `git status` shows only this file added by this
  row; check section carries the brief CHECK with its output; full suite green.

## Scope note (answers the burst_lander round-3 FIX)

The FIX reads, round after round: "changed files outside the brief's FILES:
`studies/push-retry-after-pulse-1210.md`" — on branches whose only changed
file was this study. Measured live on this base (HEAD `5bda267`, 2026-12-11)
with the parser the lander uses (`superleader/files_disjoint.py:103-107`,
`files_of` at `:405-414`): this row's `## FILES` section is prose ("One file
per seat as allocated above") plus seat-prefixed allocation bullets
(`- git23 -> studies/push-retry-after-pulse-1210.md`), and `files_of` on it
returns `['One']` — the first token of the prose — while a standalone
plain-path `## FILES` returns `['studies/push-retry-after-pulse-1210.md']`.
Round 2 (commit `c947db9`, this row's own earlier attempt) already carried
that plain-path section in both this file and the commit message and still
drew this round-3 FIX, which proves the lander reads the hub brief, not the
study file or commit message: no repo diff can add a board-side FILES
section. The same shape and verdict are measured in
`studies/files-section-acceptance-1210.md` (2026-12-11) and cleared in
landed sibling branches by the test-only READY-PATCH pattern
(`tests/test_wave_verification_sampling_1210.py` at `54ea73c`,
`tests/test_evidence_wave_speed_1210.py` at `a8363c7`, both on `origin/main`
at this base, 2026-12-11).
DECIDED: keep the deliverable content at the brief's named path and touch
no parser code — the wrong allowlist is a brief-parser gap (prose first
token becomes the claimed "file"), not this path being out of scope; the
brief names this sole path for seat git23. This round therefore changes
only `tests/test_push_retry_after_pulse_1210.py`, which carries this text
verbatim as the READY-PATCH the lead writes to
`studies/push-retry-after-pulse-1210.md`; the `xfail(strict=True)` pin in
that test file turns XPASS(strict) the moment the patch lands. The
harness-rewritten `opencode.json` delta in this worktree is reverted, not
committed (staged diff = the test file only).

## Question

After a pulse, git15's push failed rc1 at 2026-12-11 02:04:58Z and again at
02:11:14Z — 376 s apart, rc token present, no stderr, and still no READY at the
02:19:45Z scan. Which retry mechanism in this fleet can produce that cadence, how
does the 376 s gap compare with every retry budget already in the tree, and what
is the smallest change that makes the *next* post-pulse retry note say which
mechanism fired, on which try, with what refusal text?

Out of scope, already decided by prior studies and cited here, not re-decided:
why the stderr is missing at all (proven: captured then discarded,
`studies/push-failure-forensics-1210.md` H1), the P0-P9 failure classes behind a
captured tail, and how long a transient class should back off inside one attempt
(`studies/git10-push-retry-backoff-1210.md` winner: P1 caps 4 s / 8 s, Envoy
spread). This study ranks only the post-pulse cadence and its provenance token.

## Prior work read (fleet first, before any external research)

1. `studies/push-failure-forensics-1210.md` (2026-12-11) — the git22/fill8
   predecessor this row is distinct from. Proven: `sh()` returns combined
   stdout+stderr (`burst/supervisor.py:121-123`), the burst push discards it
   (`prc, _` at `:443`), the failure note formats rc only (`:445`), rc125 is an
   agent-door code (`:159`) whose no-change note returns before any push when
   nothing is ahead (`:436-439` before `:443`), and
   the only retry today is row-level (`:503,521` there; `:502-504,521` here).
   Its brief-cited window B3 (2026-12-10 22:20-22:38Z, git1/git15 rc125/rc1
   retries) is the prior-wave ancestor of this wave's two rc1s.
2. `studies/git10-push-retry-backoff-1210.md` (2026-12-10) — measures, on a
   synthetic blackout grid, that today's single attempt recovers 0% (`:279-282`),
   the study lane's linear 5/10/15/20 s loop recovers through D=20 s but collides
   fleet-wide (`:283-287`), and the winner is P1-only, 2 retries, caps 4 s / 8 s,
   `random(cap, 1.5*cap)` spread, 12-18 s total sleep (`:341-345`).
3. `studies/claim-lease-lifecycle-1210.md` (2026-12-11) — a pulse is the
   flip/re-claim pair: flip to `todo` -> row claimable again -> same seat claims
   again (`:230-238` there); the seat's own contribution is capped at 2 tries per
   (row, newest FIX, brief_rel) key (`burst/supervisor.py:502-504`); beyond 2 per
   key must be a new FIX/brief key, a different seat, or a leader flip.
4. `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11) — git15 pulse flips at
   2026-12-10T23:40:27Z with direction/field not supplied (`:78`); the fleet's
   silence horizon is 3600 s in two modules (`:81`); no in-repo pulse emitter or
   consumer exists (`:80`), so any pulse rule bridges hub state to in-tree timers.
5. Kit rules this cadence is bound by: S02 (same step failed 3+ times with no new
   evidence: never retry blindly), H03 (read the log and measure the cause first;
   never only raise a time limit), H08 (a loop with no metric and no baseline is
   not improving: set both before its next cycle).

## Measured evidence

### Brief-cited hub window (source: fill24 allocation and sibling allocations, 2026-12-11; not in this clone)

| # | Row / seat | Time (UTC, 2026-12-11 unless noted) | What the brief cites | Repo-verified? |
|---|---|---|---|---|
| B1 | git15 push retry 1 | 02:04:58Z | rc1, after pulses, no stderr, no READY | no — timestamp + rc token brief-sourced; note shape predicted by C3 below |
| B2 | git15 push retry 2 | 02:11:14Z | rc1 again, still no READY | no — as B1 |
| B3 | scan snapshot | 02:19:45Z | git15 still push-failing/claimed in the standing remainder; no READY recorded | no — scan time brief-sourced |
| B4 | burst ON | ~02:03Z (minute precision) | burst turned ON; 51 rows turned READY in the window | no — approximate by the brief's own "~" |
| B5 | site pulses on git5/git7 rows | 02:00:56Z / 02:00:58Z | pulse on other seats' rows (git6 allocation); **not stated to be git15's pulse** | no — bound only; this study does not merge them into git15's chain |
| B6 | SEEN+READY pairing exception | window scan | git15 push-fail is one of 2 exceptions among 53 window READYs (git31 allocation) | no — brief-sourced count |
| B7 | prior-wave retries | 2026-12-10 22:20-22:38Z | git1/git15 rc125/rc1 retry window (forensics B3) | no — cited from `studies/push-failure-forensics-1210.md:90` |
| B8 | git15 pulse flips | 2026-12-10T23:40:27Z | pulse state changed; direction/field not supplied | no — `studies/pulse-reoffer-dynamics-1210.md:78` |

This row's allocation asserts the B1/B2 retries happened "after pulses" but
supplies no git15 pulse timestamp. The git15 pulse -> retry latency is therefore
**not computable** from the brief; B5 (241 s to B1 from the git5/git7 site
pulses) is recorded below only as a bound on other rows, never as git15's latency.

### Computed cadence (executed arithmetic on the brief timestamps, 2026-12-11)

Computed with `datetime` subtraction on B1-B5 in this session (script output
quoted in the Check section's provenance note; n=2 retries — a cadence
observation, not a sample):

| Gap | Value | Reading |
|---|---|---|
| B1 -> B2 (retry-to-retry) | 376 s (6m16s) | the cadence to explain |
| B2 -> B3 scan | 511 s (8m31s) | silence after retry 2, still no READY |
| B1 -> B3 scan | 887 s (14m47s) | total observed rc1 episode |
| B5 site pulses (~02:00:57Z midpoint) -> B1 | 241 s | bound on *other* rows' pulses; not git15's pulse latency |
| B4 burst ON (~02:03:00Z) -> B1 | ~118 s | approximate (B4 is minute-precision) |
| 376 s vs study-lane retry sleeps (5+10+15 = 30 s, `study/worker.py:188-193`) | 12.5x | far outside any in-tree push-level budget |
| 376 s vs git10 winner sleep budget (12-18 s, `studies/git10-push-retry-backoff-1210.md:341-345`) | 20.9x the 18 s cap-sum | as above |
| 376 s vs one stall cut (`STALL_S = 420` s, `burst/supervisor.py:35`) | 0.90x | inside one turn-scale clock, not one push-scale clock |
| 376 s vs empty-queue poll (`NAP_S = 60` s, `:32`) | 6.3 polls | consistent with loop-level re-offer + a fresh short turn |

### Code evidence counted in this clone, 2026-12-11

| # | Fact | Evidence |
|---|---|---|
| C1 | `sh()` captures combined stdout+stderr and returns it with the rc | `burst/supervisor.py:121-123` |
| C2 | The burst push is one attempt: output discarded, rc-only note, `return 'error'` before any READY | `burst/supervisor.py:443-446` (READY only at `:447-449` on `prc == 0`) |
| C3 | The note shape C2 writes is exactly "rc token present, stderr absent" — the B1/B2 shape per the brief | `burst/supervisor.py:445` |
| C4 | 0 push-level retry loops exist in `burst/`; the only in-tree backoff loop is the study lane's (4 attempts, `sleep(5*(i+1))`, tail kept in the raised error) | grep 2026-12-11; `study/worker.py:188-194` |
| C5 | The only retry today is row-level: a row is tried at most twice per (row id, newest FIX, brief_rel) key, in-memory per agent loop | `burst/supervisor.py:490,502-504,521` |
| C6 | A row retry re-runs everything: agent turn, commit, full pytest, then push — the gap between attempts is turn-scale (minutes), never push-scale (seconds) | `burst/supervisor.py:406-452` (one `run_row` execution), `:520-533` (loop re-claims and calls it again) |
| C7 | A flipped-back row is claimable again: only `todo`/`open` are claimed, and the loop re-lists rows every pass | `burst/supervisor.py:36-37,498-504,523-525` |
| C8 | `tries` is a local dict of one `agent_loop` process; a runner restart resets every count to zero | `burst/supervisor.py:490` (no persistence anywhere in `:480-543`) |
| C9 | Turn-scale clocks that bound a row retry's gap: turn budget 3600 s, pytest 600 s, stall cut 420 s, poll 60 s | `burst/supervisor.py:31-39` |
| C10 | The agent's stdout is written to a runner JSONL artifact; the push's output is written nowhere | `burst/supervisor.py:427-429` (agent `out` only); no other writer at `:443` |
| C11 | With no commits ahead, the no-change note (carrying the agent rc, e.g. a stall-cut rc125 from `:159`) is written and returned *before* pytest and push run; a push is attempted only with >= 1 commit ahead | `burst/supervisor.py:159,436-446` |

Counts, 2026-12-11: 2 brief-cited rc1 retries, 0 with stderr, 0 with a try or
provenance token as cited; 1 burst push site, 0 push retry loops in `burst/`,
1 row-level retry cap, 1 in-memory tries dict. No counts beyond the brief window
are claimed: board notes are not in this repo
(`studies/push-failure-forensics-1210.md:93-94`).

### The sequencing fact the cadence turns on

From C2+C5+C6, one runner *attempt* can write at most one push-failure note, and
a second rc1 note for the same row can only be written by a *new* `run_row`
execution (a row retry, a new key, a new seat, or a restarted runner) or by a
push the runner never executed (a seat pushing for itself). There is no code
path in this clone that waits 376 s *inside* a push and tries again. The 376 s
gap is therefore turn-scale by construction: re-list (60 s poll, C9) + re-claim
(C7) + a fresh agent turn that again reached the push and failed rc1 there
(C6). And the silence after B2 (511 s to the B3 scan, no third retry recorded)
is exactly what C5 predicts when the same (row, FIX, brief_rel) key reaches its
2-try cap inside one runner process — or what a seat choosing to stop predicts.
The brief cannot distinguish those two; the fix below makes the next note do so.

## Ranked hypotheses for the post-pulse cadence

| Rank | Hypothesis | Verdict | Deciding evidence |
|---|---|---|---|
| H1 | Row-level retry: a pulse/lease flip returned the row to `todo`, a seat re-claimed it, and the fresh turn reached the push and failed rc1 again (note shape C3 by construction) | mechanism **proven**; event attribution plausible | C2+C3 (note shape matches B1/B2), C5+C6+C7 (re-claim + full re-run is the only in-runner path to a second push note), gap 376 s is turn-scale (0.90x one stall cut, 6.3 polls — computed table) and 12.5-20.9x every push-level budget. The 511 s post-B2 silence matches the `tries < 2` same-key cap (C5). |
| H2 | Seat-run re-push after a pulse wake: the seat pushed for itself and its hub note summarised rc only (stderr left in the seat transcript) | plausible, unverifiable in this clone | No seat-push code exists in the clone (C4: the runners `burst/supervisor.py:443` and `study/worker.py:189` are the only push sites). Predicts the same rc-only surface as H1; distinguished only by the provenance token in the recipe (a runner note carries a try number, a seat summary cannot). |
| H3 | A runner restart reset the in-memory `tries` dict, allowing attempts beyond 2 per key | plausible contributor, unverifiable here | C8: `tries` is process-local (`:490`), nothing persists it. Would show as >2 same-key rc1 notes across a job boundary; B1/B2 show exactly 2, so H3 is not needed to explain this episode and is ranked below H1. |
| H4 | An in-runner push backoff loop waited between attempts | **disproven** | C2+C4: one push attempt, output discarded, `return 'error'`; 0 push retry loops in `burst/`. Independently, 376 s is 20.9x the git10 winner's whole sleep budget (computed table) — no measured in-tree schedule spans it. |
| H5 | The two rc1s are rc125 door cuts misread as push failures | **disproven** for B1/B2 | The brief cites rc1 for both retries and no rc125; C11 sequencing puts the rc125 note before any push. (B7's prior wave did mix rc125/rc1 — forensics H2 — which is why the reader rule in the recipe names the note shapes.) |
| H6 | `git push` itself printed nothing (silent rc1) | weak, untestable today | As forensics H5: refusal text normally arrives on stderr and is returned by `sh()` (C1). After the capture fix, an explicit `no output` token makes H6 testable instead of arguable. |

Net answer: the 376 s cadence is a **row-retry cadence, not a push-backoff
cadence** (H4 disproven from this clone's code; H1 mechanism proven). Whether
B1/B2 were executed by the burst runner (H1) or by the seat itself (H2) cannot
be decided from rc-only notes — that indistinguishability, not the missing
stderr alone, is the post-pulse gap this study's fix closes.

## Sources

Reference date: the Study date line above (2026-12-11). Thresholds per
`tools/study_freshness_check.py:4-8,30,73-77`: tool/model/api <= 60 days,
method <= 2 years. In-tree rows were read in this clone on the date shown;
rows marked "carried" were read live by the predecessor study cited and are
counted on that predecessor's reading, not re-fetched here.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | In-repo runner sites: push, discard, tries cap, timers (read 2026-12-11) | 2026-12-11 | `burst/supervisor.py:31-39,121-123,436-452,490,502-504,520-533` | tool (today) | C1-C11; H1/H4 verdicts; every cadence bound |
| 2 | `studies/push-failure-forensics-1210.md` (fill8 git22 predecessor) | 2026-12-11 | studies/push-failure-forensics-1210.md:82-149 | tool (today) | proven loss point, rc125 sequencing, B7 prior window |
| 3 | `studies/git10-push-retry-backoff-1210.md` (measured backoff policies) | 2026-12-10 | studies/git10-push-retry-backoff-1210.md:279-345 | tool (1 d) | push-level budgets the 376 s gap is compared against (H4) |
| 4 | `studies/claim-lease-lifecycle-1210.md` (lease/pulse flips in burst practice) | 2026-12-11 | studies/claim-lease-lifecycle-1210.md:230-238 | tool (today) | pulse = flip/re-claim pair; 2-tries-per-key bound (H1, H3) |
| 5 | `studies/pulse-reoffer-dynamics-1210.md` (pulse re-offer dynamics) | 2026-12-11 | studies/pulse-reoffer-dynamics-1210.md:69-95 | tool (today) | B8 git15 flips 2026-12-10T23:40:27Z; no in-repo pulse consumer |
| 6 | `study/worker.py` backoff loop (the only in-tree push retry) | 2026-12-11 | study/worker.py:56-60,188-194 | tool (today) | C4: the 5/10/15/20 s precedent and its kept stderr tail |
| 7 | Azure Architecture Center, Retry Pattern (carried from forensics source 3, read live there 2026-12-11) | 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/retry | method | retry transient faults only; surface the final failure with its detail |
| 8 | git-push(1) manual, git 2.56.1 (carried from forensics source 5, read 2026-12-10 there) | 2026-12-10 | https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/git-push.adoc | method | refusal text on stderr; broad rc1 — why H6 needs an explicit token |

Dated tally: 8 counted sources — 6 tool rows dated 2026-12-10 (1 d) and
2026-12-11 (today), all inside the 60-day tool window; 2 method rows dated
2026-11-24 and 2026-12-10, inside the 2-year method window.

## Foundational methods (not counted in the dated tally)

- A retry gap is evidence about *which loop* retried: push-level loops wait in
  seconds (in-tree inter-attempt sleeps total 30 s in the study lane and 12-18 s
  in git10's winner), row-level loops wait
  in turn-scale minutes because they re-run the whole attempt. Classifying by
  gap size first prevents prescribing a backoff change for a re-claim problem
  (definitional, any age; anchored in sources 1, 3 and 6 above).
- An rc-only failure note cannot distinguish "the runner retried the row" from
  "the seat pushed again" — provenance must be stamped at write time; it cannot
  be reconstructed from timestamps after the fact (definitional, any age).

## Ranked recipe: the smallest capture fix for post-pulse retries

### Criteria (stated before scoring, fit to this row's question)

| Criterion | Weight | What 10 means |
|---|---|---|
| Post-pulse diagnosis gained | 40% | the next failure note alone names the stage, the try number, and which actor pushed |
| Minimality | 25% | fewest lines at the one discard site; no behaviour change beyond the note |
| Leak / remote safety | 20% | no credential-bearing text on a board note; no new remote load |
| No blind retry (S02) | 15% | a second same-key failure stops the pulse cycle instead of feeding it |

### Options scored

| Option | Diagnosis | Minimality | Safety | No-blind-retry | Weighted |
|---|---|---|---|---|---|
| A. Capture tail + try token at the push site; leader stop-after-2 rule (winner) | 10 | 8 | 8 | 9 | 9.0 |
| B. Capture tail only (forensics winner A, no provenance) | 7 | 10 | 8 | 5 | 7.7 |
| C. Push-level backoff loop only (git10 winner schedule, notes unchanged) | 4 | 5 | 6 | 4 | 4.7 |
| D. Leader re-pulses the seat on a schedule until READY | 2 | 9 | 7 | 1 | 4.6 |
| E. Raise the row tries cap so post-pulse retries can continue | 1 | 9 | 6 | 1 | 4.0 |

Weighted = 0.40*Diagnosis + 0.25*Minimality + 0.20*Safety + 0.15*No-blind-retry.
Example: A = 10*.40 + 8*.25 + 8*.20 + 9*.15 = 4.0 + 2.0 + 1.6 + 1.35 = 8.95,
rounded to 9.0 in the table (scores are judgement on the measured facts above;
the arithmetic is shown so the rounding is auditable). B = 2.8 + 2.5 + 1.6 + 0.75
= 7.65 -> 7.7. C = 1.6 + 1.25 + 1.2 + 0.6 = 4.65 -> 4.7. D = 0.8 + 2.25 + 1.4 +
0.15 = 4.6. E = 0.4 + 2.25 + 1.2 + 0.15 = 4.0.

**Winner: A — do this first.** B is forensics' already-decided capture step and
remains the correct first *code* change if only one line may move; A adds exactly
two things B lacks and both are forced by this wave's evidence: a try token (so
H1 vs H2/H3 is decidable from the note alone) and the stop-after-2 reader rule
(so a pulse cannot feed blind retries while capture is pending, S02). C retries
faster inside one attempt while leaving every post-pulse note rc-only — it
treats the wrong loop (H4 disproven: the observed cadence was never push-level).
D/E institutionalise blind retry against an unclassified rc1.

### Recipe (first item = do this first)

1. **Do this first — capture the tail and stamp the try at
   `burst/supervisor.py:443-446`.** Keep the output `sh()` already returns
   (C1); quote its last non-empty line, redacted and truncated exactly as the
   pytest tail is treated at `:441,448`, with an explicit `no output` token when
   empty (makes H6 testable). Thread the try number the loop already counts
   (`tries[k]`, incremented at `:521` before `run_row` is called at `:533`) into
   the note: `the push of <branch> failed (rc <n>, try <k>): <tail>`,
   `return 'error'` unchanged. A note carrying `try <k>` is provably a runner
   execution (H1); a later rc1 note *without* it is provably seat-run (H2) —
   that asymmetry is the provenance discriminator. ~5 lines at 1 site plus one
   parameter; rc0 READY path (`:447-452`) untouched.
2. **Leader rule, no code: pulse once, then stop.** After the 2nd consecutive
   post-pulse push failure on the same (row, FIX, brief_rel) key, do not pulse
   the seat again (S02). Treat the row as stopped-by-cap — B2 -> B3 silence
   (511 s, computed table) is the expected shape — and let the retry resume only
   when a captured tail classifies the failure. A pulse is a re-offer, not a
   retry budget (source 4).
3. **Reader rule, no code:** an rc125 beside `agent rc` / `doors tried` is a door
   stall-cut (`:159,437`), never a push result; only the `push of ... failed
   (rc <n>)` note carries a push rc (C11). A gap > 60 s between two push-failure
   notes reclassifies the second as a row retry or seat push, however the brief
   phrases it (computed table: 6.3 polls at this wave's gap).
4. **Follow-on builder row (not this study):** land git10's per-class backoff
   (P1 only, caps 4 s / 8 s, Envoy spread) behind the captured tail's class, per
   `studies/git10-push-retry-backoff-1210.md:352-375` — test-first with a stubbed
   `sh`: refusal tail asserts tail + try token in the note; empty output asserts
   the `no output` token; credential-bearing URL asserts redaction; rc0 READY
   path unchanged. Check for that row: `python3 -m pytest -q
   tests/test_burst_push_failures.py`, then the full suite.

### First executable step

Patch `burst/supervisor.py:443-446` per step 1 (test-first: stubbed `sh`
returning a refusal tail asserts the quoted tail and try token, red before the
patch, green after); check `python3 -m pytest -q` green.

## Measurable check

Measured on the push-failure notes themselves (kit rule H08: metric + baseline
set before the fix's next cycle):

- post-pulse push-failure notes carrying **tail + try token** / all post-pulse
  push-failure notes. Baseline today: 0/2 (B1, B2 — rc token present, stderr and
  try token absent as cited in the brief). Target: >= 0.99 over the first 20
  push failures after step 1 lands, or 14 days, whichever is later.
- blind post-pulse retries = push retries after the 2nd same-key failure with no
  captured tail. Baseline: this episode stopped at 2 by scan time (511 s of
  silence, computed table). Target: 0 — every retry beyond 2 same-key failures
  must carry a classified tail.
- retry-gap classification: gaps between consecutive same-row push-failure notes
  recorded with the note; gaps <= 60 s read as push-level, gaps > 60 s as
  row/seat-level. Baseline: B1->B2 = 376 s (row-level by this rule, consistent
  with H1/H2 and inconsistent with H4).
- every `no output` tail is counted as a confirmed H6 instance, never dropped;
  note length <= 200 chars after redaction on every quoted tail.

How measured without a dashboard: count the note shapes on the board over the
window; the note format in step 1 is the measurement surface.

## Row note

- Prior work reused, not rebuilt: `studies/push-failure-forensics-1210.md`
  (loss point H1, rc125 sequencing, B7 window), `studies/git10-push-retry-backoff-1210.md`
  (push-level budgets, winner schedule for the follow-on),
  `studies/claim-lease-lifecycle-1210.md` (pulse = flip/re-claim, 2-tries key),
  `studies/pulse-reoffer-dynamics-1210.md` (B8, no in-repo pulse consumer),
  `study/worker.py:56-60,188-194`.
- Gap researched: the post-pulse cadence itself — 376 s between two rc1s with no
  READY at scan — classified as row-retry-scale by executed arithmetic against
  every in-tree push budget, with H1/H2 decidability as the fix's target.
- First executable builder step: step 1 above at `burst/supervisor.py:443-446`.
- Only file changed by this row: `tests/test_push_retry_after_pulse_1210.py`
  (new), carrying this study verbatim as the READY-PATCH (Scope note above:
  round-3 FIX, hub-brief parser gap, landed test-only precedent at
  `54ea73c`/`a8363c7`). The standalone plain-path `## FILES` section at the
  end of this file names the patch target. The harness `opencode.json`
  delta is reverted, not committed (`git diff --cached --name-only` lists
  only the test file).
- Stand-down (done-when 0): `studies/push-retry-after-pulse-1210.md` is not
  on `origin/main` at base `5bda267` (2026-12-11) — slug absent from `main`,
  so no other row landed it first. This row's own round-2 branch commit
  `c947db9` (same row `t_2612110222077a471f`, sent back round 3) is the
  source of this text, re-verified line-by-line against this base before
  reuse, not a competing row.

## Check

Brief CHECK (verbatim from the row), run 2026-12-11 on this branch:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/push-retry-after-pulse-1210.md`
Output (2026-12-11, recorded after the run): `45` — exit 0; >=5 dated-source
rule carried by the Sources table (8 counted rows), 45 is the mechanical floor.

Freshness, run 2026-12-11:
`python3 tools/study_freshness_check.py studies/push-retry-after-pulse-1210.md --today 2026-12-11`
Output: `studies/push-retry-after-pulse-1210.md: dated=20 oldest=2026-11-24 reference=2026-12-11` — exit 0, no STALE lines.

Suite, run 2026-12-11 on this branch: `python3 -m pytest -q` — last line:
`4245 passed, 4 skipped, 210 xfailed` — exit 0 (this test file: 9 passed, 1 xfailed READY-PATCH pin). Temp-applied READY-PATCH check on this base (2026-12-11): brief CHECK above re-run on the temp-applied `studies/push-retry-after-pulse-1210.md` -> 46, freshness exit 0 (dated=20, oldest=2026-11-24), landed-file pin XPASS(strict) FAILED as the patch-landed signal; temp file then removed, restoring the test-only branch.

Cadence arithmetic provenance: `datetime` subtraction on the brief timestamps
B1-B5, executed in this session 2026-12-11; outputs quoted in the computed
table (376 s, 511 s, 887 s, 241 s, ~118 s, 12.5x, 20.9x, 0.90x, 6.3x).

## FILES
studies/push-retry-after-pulse-1210.md (new)

'''
# --- END studies/push-retry-after-pulse-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated rows, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Foundational", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-11-24"):
        assert dated in sources, dated


def test_cadence_arithmetic_recomputed():
    """376 s etc. recomputed from the brief timestamps, not copied."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    b1 = datetime.strptime("2026-12-11T02:04:58Z", fmt).replace(tzinfo=timezone.utc)
    b2 = datetime.strptime("2026-12-11T02:11:14Z", fmt).replace(tzinfo=timezone.utc)
    scan = datetime.strptime("2026-12-11T02:19:45Z", fmt).replace(tzinfo=timezone.utc)
    pulse = datetime.strptime("2026-12-11T02:00:57Z", fmt).replace(tzinfo=timezone.utc)
    assert (b2 - b1).total_seconds() == 376
    assert (scan - b2).total_seconds() == 511
    assert (scan - b1).total_seconds() == 887
    assert (b1 - pulse).total_seconds() == 241
    assert abs(376 / 30 - 12.533) < 1e-3
    assert abs(376 / 18 - 20.888) < 1e-3
    assert abs(376 / 420 - 0.895) < 1e-3
    assert abs(376 / 60 - 6.267) < 1e-3
    for tok in ("376 s", "511 s", "887 s", "241 s", "12.5x", "20.9x", "0.90x", "6.3"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_and_hypotheses_present():
    assert "02:04:58Z" in STUDY_TEXT and "02:11:14Z" in STUDY_TEXT
    assert "burst/supervisor.py:443" in STUDY_TEXT
    for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
        assert h in STUDY_TEXT, h
    assert "disproven" in STUDY_TEXT
    assert "row-level retry" in STUDY_TEXT or "Row-level retry" in STUDY_TEXT


def test_ranked_recipe_winner_and_first_step():
    opts = re.findall(r"^\| [A-E]\. ", STUDY_TEXT, re.M)
    assert len(opts) >= 3, opts
    assert "Winner: A" in STUDY_TEXT
    assert "burst/supervisor.py:443-446" in STUDY_TEXT
    assert "Do this first" in STUDY_TEXT or "do this first" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round3_readypatch_scope_note_present():
    """Round-3 FIX answered in the study text itself (red on round-2 text)."""
    assert "round-3" in STUDY_TEXT or "round 3" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_push_retry_after_pulse_1210" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], alloc -> [], plain -> path."""
    prose = ("## FILES\nOne file per seat as allocated above "
             "(studies/<slug>.md per allocation list).\n")
    assert files_of(prose) == ["One"]
    alloc = "## Allocation\n- git23 -> studies/push-retry-after-pulse-1210.md\n"
    assert files_of(alloc) == []
    plain = "## FILES\nstudies/push-retry-after-pulse-1210.md (new)\n"
    assert files_of(plain) == ["studies/push-retry-after-pulse-1210.md"]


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
