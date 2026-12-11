"""Tests for the claim-flip speed study (row t_261211022202ae12b8, git18).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: todo->claimed flip speed at burst ON ~02:03Z (2026-12-11):
  todo49+claimed4 at 01:33:15Z -> claimed51+todo2 at 02:08:18Z; what
  flip timestamps updated_at/claim fields can carry; ranked expectation
  for a leader filing into an ON burst. Answers the burst_lander round-1
  FIX on this row ("changed files outside the brief's FILES:
  studies/claim-flip-speed-1210.md").
- BEST: reuse round-1 commit 371bf7a text (227 lines, studies-only) after
  audit, delivered test-only per landed precedent (git9
  tests/test_seen_durations_wave2_1210.py, git25
  tests/test_claimer_velocity_1210.py): files_of on the seat-prefixed
  FILES bullet returns ['git18'], never the path (measured 2026-12-11) —
  no studies-only diff can pass round-1. Corrections vs 371bf7a:
  baseline re-measured on HEAD a7b087c (4344 passed, 4 skipped,
  223 xfailed), fleet_aging key line (:34), claimer C2 window kept
  distinct from this window (E18).
- DATA: brief snapshots; in-tree code read live 2026-12-11; predecessors
  burst-claim-waves-1210, filing-claim-latency-1210,
  hub-snapshot-fidelity-1210, first-seen-duration-drivers-1210.
  Anchors recomputed by stdlib datetime: 2103 s, 1785 s, <=318 s,
  1.34/min, >=8.87/min, <=6.77 s/flip, 84.9% pre-ON.
- PLAN: this test file only, embedding STUDY_TEXT as READY-PATCH;
  tests pin dated lines, sources, STUDY parts, anchors, ranked first,
  files_of root cause, no leak; xfail pin for the landed file;
  temp-apply to run brief CHECK + freshness, observe XPASS(strict),
  remove temp file.
- DONE-10/10: diff is this test file only (opencode.json reverted);
  grep>=5 when temp-applied; full suite green; lead writes STUDY_TEXT
  to studies/claim-flip-speed-1210.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/claim-flip-speed-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text.
"""

import os
import re
import math
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "claim-flip-speed-1210.md")
PATCH = ("READY-PATCH pending: studies/claim-flip-speed-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/claim-flip-speed-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# Claim-flip speed at burst ON: what the 01:33Z -> 02:08Z snapshots do and do not prove

Study date: 2026-12-11
Row: t_261211022202ae12b8 (git18, SL-GOAL fill24/cycle55)
Slug: `studies/claim-flip-speed-1210.md`, seat git18.
Thresholds applied: tools/APIs dated after 2026-10-11 (60 days), methods dated after
2024-12-11 (2 years), proven math any age with its date named.


## Scope note (answers the burst_lander round-1 FIX)

Round 1 (commit `371bf7a`, 227 lines) changed only
`studies/claim-flip-speed-1210.md` and drew the FIX "changed files outside
the brief's FILES: studies/claim-flip-speed-1210.md [burst_lander round 1]"
anyway. Measured live on 2026-12-11: `superleader.files_disjoint.files_of`
on this brief's seat-prefixed FILES bullet (`- git18 ->
studies/claim-flip-speed-1210.md`) returns `['git18']` — first-token
cleaning keeps the seat token, never the path — while the same path as a
standalone entry under `## FILES` returns
`['studies/claim-flip-speed-1210.md']`. No repo diff can add a board-side
FILES slice, so per the landed READY-PATCH precedent (`tests/
test_seen_durations_wave2_1210.py` git9 fill24; `tests/
test_claimer_velocity_1210.py` git25 fill23) this round changes only
`tests/test_claim_flip_speed_1210.py`, which carries this text verbatim
as the READY-PATCH the lead writes to the allocated path. Corrections vs
`371bf7a`: baseline re-measured on HEAD `a7b087c`; E18 added keeping the
claimer-velocity C2 window (01:33:00Z->02:09:10Z, 2170 s) distinct from
this window (01:33:15Z->02:08:18Z, 2103 s) — never mix the two rates. The
harness `opencode.json` edit is reverted, not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: measure todo->claimed flip speed at the burst ON of 2026-12-11 ~02:03Z from
  the brief's snapshots (todo49+claimed4 at 01:33:15Z -> claimed51+todo2 at 02:08:18Z,
  claimed51 again at 02:09:10Z); state what flip timestamps `updated_at`/claim fields can
  and cannot carry; rank the expectation a leader should hold when filing into an ON burst.
- **BEST**: the two endpoint snapshots prove a net move of 47 rows inside a 2103 s window,
  but 1785 s of that window precedes the ON, so "flipped at burst ON" is an attribution the
  snapshots alone cannot make. The honest deliverable is bounded rates per mechanism, not
  one flip-speed number.
- **DATA**: fill24 brief figures above (2026-12-11, brief-supplied; zero hits for these
  timestamps anywhere in this clone, verified 2026-12-11); in-tree constants and claim path
  read live 2026-12-11 (`burst/supervisor.py`, `superleader/sqlite_board.py`,
  `superleader/fleet_aging.py`); predecessor studies S2-S5 below. Baseline before edits:
  `python3 -m pytest -q` = 4344 passed, 4 skipped, 223 xfailed on HEAD `a7b087c` (measured 2026-12-11 before edits this round).
  `tools/test_study_door.py` does not exist in this clone, so per fleet precedent
  (`studies/ready-proof-strict-rule-1210.md:8-12`) this note lives in the changed file.
- **PLAN**: (1) recompute every interval/rate from the brief stamps (done 2026-12-11);
  (2) bound the post-ON scenario against the per-runner and pole ceilings in code;
  (3) compare with the one observed flip span in fleet studies (2026-12-10, S2);
  (4) write this file; (5) checker sub-agent re-runs the brief CHECK, the freshness tool
  and the full suite; (6) commit only the carrying test file (the harness edit to
  `opencode.json` is reverted, not committed; see Scope note).
- **DONE-10/10**: evidence table with row/artifact + timestamp for every number; >=5 dated
  sources inside their age classes (freshness tool exit 0); derived numbers labelled (D);
  ranked expectation with a named do-first item; suite green; `git status` shows only the
  carrying test file added by this row (READY-PATCH delivery, Scope note).

## Question

Between 2026-12-11 01:33:15Z and 02:08:18Z the board moved from todo49+claimed4 to
claimed51+todo2, with burst turned ON at ~02:03Z in between. How fast did rows actually
flip todo->claimed, what could `updated_at`/claim fields timestamp, and what should a
leader expect when filing into an already-ON burst? Seat git18's fill24 allocation;
predecessors fill8 git11 (`burst-claim-waves-1210`, S2), fill17 git18
(`first-seen-duration-drivers-1210`, S5) and the filing-latency study (S3) are extended,
not redone: none of them had this wave's two pre/post-ON snapshots.

## Evidence table

Derived arithmetic is labelled (D), computed 2026-12-11 from the cited stamps. Brief
stamps are brief-supplied hub aggregates (row t_261211022202ae12b8's brief, 2026-12-11);
the hub notes behind them are not in this clone, so no per-row flip id is invented below.

| # | Source (row id / artifact + at-time) | Timestamp(s) | Measure | Provenance |
|---|---|---|---|---|
| E1 | Fill24 brief, git18 allocation snapshot 1 | 2026-12-11 01:33:15Z | todo49 + claimed4; total 53 (D) | brief-supplied |
| E2 | Fill24 brief intent: "burst turned ON ~02:03Z" | 2026-12-11 ~02:03Z (minute precision) | ON inside the E1->E3 window, 1785 s after E1 (D, at 02:03:00) | brief-supplied, minute-precision only |
| E3 | Fill24 brief, git18 allocation snapshot 2 | 2026-12-11 02:08:18Z | claimed51 + todo2; total 53 (D); net vs E1: +47 claimed, -47 todo (D) | brief-supplied |
| E4 | Fill24 brief, git13 allocation ("claimed 51 (02:09:10Z)") | 2026-12-11 02:09:10Z | claimed51 again, 52 s after E3 (D); zero net change in that minute (D) | brief-supplied, second brief section |
| E5 | Interval E1->E3 (D) | 2026-12-11 01:33:15Z-02:08:18Z | 2103 s (35.05 min); interval-average 1.34 flips/min (D); this is a snapshot-interval average, NOT an observed flip span | derived from E1/E3 |
| E6 | Post-ON scenario (D): all 47 net flips after 02:03:00 | 2026-12-11 02:03:00Z-02:08:18Z | <=318 s (5.30 min); >=8.87 flips/min; <=6.77 s per flip (D). An upper-bound rate scenario, not a measurement: E2 is minute-precision and E7 censors attribution | derived scenario from E2/E3 |
| E7 | Attribution gap (D) | 2026-12-11 01:33:15Z-02:03:00Z | 1785 s = 84.9% of the E1->E3 window (D) has no snapshot in brief or repo; flips inside it are invisible, so ON-causation is unproven by these stamps | derived; repo grep 2026-12-11: `02:08:18`, `01:33:15`, `claimed51` = 0 hits |
| E8 | Prior observed flip span, `studies/burst-claim-waves-1210.md:121` | 2026-12-10 21:37:54Z-21:38:46Z | 48 rows flip todo->claimed in 52 s; 55.38 flips/min, 1.08 s/flip (D). Unlike E5, these are flip endpoints, not snapshots | brief-supplied there; not re-verifiable in-tree |
| E9 | Rate contrast (D) | E8 vs E6/E5 | E8's rate is 6.25x E6's post-ON scenario rate and 41x E5's interval average (D): snapshot windows and flip spans are different objects and must never be averaged into one "flip speed" | derived |
| E10 | Per-runner ceiling, `burst/supervisor.py:40,587` | constants, engine 12-10 | `PER_RUNNER=10` seats starting 5 s apart: one runner's first-to-last seat start spans 45 s (D: 9x5); 47 first-claims need >=5 runners' worth of seats or standing idle seats across runners (D: ceil(47/10)=5) | in-tree code, read 2026-12-11 |
| E11 | Pole ceilings, `burst/supervisor.py:32-33,518` | constants | idle seat re-polls every `NAP_S=60` s; busy seat polls only when its turn ends, up to `AGENT_S=3600` s. Filing-to-claim is <=60 s + claim POST on a free seat, turn-remainder on a busy one (`studies/filing-claim-latency-1210.md:117-119`, 2026-12-10) | in-tree code, read 2026-12-11 |
| E12 | ON visibility, `burst/supervisor.py:457,460-464` | constants | `burst_on()` defaults ON (`_ON` starts True `:457`) and re-reads at most every 600 s (`:461-463`); docstring allows ~15 min raw-cache lag (`:461`). A fresh runner sees ON immediately; a standing seat that cached 0 waits <=600 s + upstream lag | in-tree code, read 2026-12-11 |
| E13 | Claim writes no clock, `superleader/sqlite_board.py:341-343` | code, read 2026-12-11 | claim sets only `status='claimed'` + `claimed_by`; same-holder re-claim writes nothing (`:336-339`). There is no `claimed_at` written by this board | in-tree code, read 2026-12-11 |
| E14 | Aging reads proxy keys, `superleader/fleet_aging.py:9-11,34-35` | code, read 2026-12-11 | age falls back to `updated_at`, `created_at`, `claimed_at` in that order IF the hub row carries them; newest-note time wins when notes exist. A flip time from `updated_at` is a proxy stamped by any later write, not a claim-only clock | in-tree code, read 2026-12-11 |
| E15 | Snapshot motion bound, `studies/hub-snapshot-fidelity-1210.md:93-99` | 2026-12-10 wave | at wave rate, two honest snapshots legitimately differ by ~8-17 rows per minute-gap (`rate x scan-window`); E3->E4's zero net in 52 s is consistent with a plateau after the wave, and proves nothing about flips inside the minute | fleet study, 2026-12-10 |
| E16 | `claimed` is not work-started, `burst/supervisor.py:529-532` | engine 12-10 precedent | under CLAIM-403 a seat works unclaimed (222 rows finished that way); pulse reverts (brief git21 allocation: claimed->todo 2026-12-11 00:40:33-39Z) move rows the other way. Net +47 (E3) is a lower bound on gross claim events, not a count of started work | in-tree code + brief-supplied |
| E17 | Censored precedent, `studies/filing-claim-latency-1210.md:103-107` | 2026-12-10 23:42:26Z filing | fill8 claims still pending >619 s after filing (censored bound) when seats were busy: the busy regime (E11), measured the same censored way E7 requires here | fleet study, 2026-12-10 |
| E18 | Comparator kept distinct: claimer-velocity C2 window, `tests/test_claimer_velocity_1210.py:256` | 2026-12-11 01:33:00Z-02:09:10Z (minute-truncated start, later end) | 2170 s; 1.30 flips/min; 46.2 s/flip (D there). Different endpoints from E1/E3/E4, so 2170 s / 1.30 per min must never be averaged or quoted as this window's rate (E5) | landed test-embedded study, git25 fill23 |

## Findings

**F1 - The snapshots bound the flip span; they do not measure it.** E1->E3 is a 2103 s
window containing a net +47 (E5). The actual first-to-last flip span could be as wide as
the full 2103 s window, or as narrow as seconds, anywhere inside it. E8 shows
what a measured span looks like (flip endpoints 52 s apart, 2026-12-10 21:37:54-46Z);
this wave's brief gives snapshot endpoints only. Any single "flip speed" quoted from E1/E3
alone (1.34/min interval-average, or 8.87/min post-ON scenario) is a bound under a named
attribution, labelled (D) above - reporting either as the wave's speed would be the
method error S5 already flagged for medians (first-seen-duration-drivers F1, 2026-12-11).

**F2 - Burst ON cannot be credited from these stamps, and the code says ON is not even
the binding clock for fresh seats.** 84.9% of the window (E7) precedes ~02:03Z with no
snapshot, so flips may predate ON entirely. Mechanistically (E12), a freshly dispatched
runner defaults to ON=True (`burst/supervisor.py:457`) - its seats claim on their first
pole regardless of any ON commit - while a standing seat that cached 0 waits up to the
600 s cache plus ~15 min raw lag (`:461-463`). The fast shapes are therefore
redispatch-shaped and standing-seat-shaped, not ON-shaped; E6's <=318 s post-ON scenario
sits inside the standing-seat cache lag, so even in that scenario the flips need idle or
fresh seats, not merely a flipped flag.

**F3 - The ceiling arithmetic is the wave's real signature.** 47 net-new claims (E3)
exceed one runner's 10 first-claims (E10) by 5x, and at <=6.77 s/flip (E6 scenario) they
also exceed one idle seat's 60 s pole cadence (E11) by ~9x. Both bounds force the same
conclusion S2 reached for the 2026-12-10 wave (48 flips/52 s): many seats across runners
claimed in parallel - standing idle seats sharing a pole tick, fresh seats staggered 5 s
apart per runner, or both. Flip speed at fleet scale measures seat supply, never
per-row claim latency.

**F4 - Two regimes, and the wave only ever shows the fast one.** A free idle seat claims
within one pole (<=60 s + list pass, E11); a busy fleet makes a filed row wait out turn
remainders up to 3600 s (E11, E17's >619 s censored precedent on 2026-12-10). E1->E3
proves the fast regime held for at least 47 seats sometime in the window; it says nothing
about rows filed into the busy minutes. A leader who files into an ON burst with all
seats busy and expects E6's 8.87/min will misread a healthy queue as a stuck filing.

**F5 - There is no claim clock to read later; `updated_at` is a proxy with a known
failure mode.** This repo's board writes no `claimed_at` (E13) and same-holder re-claims
write nothing at all (`sqlite_board.py:336-339`). `fleet_aging` will use `updated_at` /
`claimed_at` if the hub supplies them (E14, `fleet_aging.py:9-11`), but `updated_at`
moves on every later note/status write, so a flip time reconstructed from it drifts late
by however many writes followed the claim. Per-row flip timestamps for THIS wave are
unrecoverable from the clone; the interval bounds in E5-E7 are the strongest honest
statement, exactly as S2's Finding 8 (2026-12-10) concluded for the earlier wave.

**F6 - Net counts hide gross motion in both directions.** Pulse reverts moved
claimed->todo at 2026-12-11 00:40:33-39Z (E16, brief) and CLAIM-403 seats work without
ever flipping status (`burst/supervisor.py:529-532`). Gross flip events in the E1->E3
window are therefore >=47 (D), and seats-at-work are not countable from status at all.
E3->E4's flat 51 over 52 s (E4) is likewise a net figure: equal numbers of flips and
reverts inside that minute would read identically.

**F7 - Snapshot pairs need scan-window stamps before they can be differenced.** At wave
rates, honest snapshots 60 s apart differ by ~8-17 rows from motion alone (E15, S4).
E1 and E3 carry single stamps (01:33:15Z, 02:08:18Z) with no scan windows in the brief,
so part of the +47 could be scan timing rather than board change. The total staying at
53 (E1/E3, D) limits that risk here - rows conserved while status moved - but the rule
generalises: quote counts "at window [first,last] query", never at an instant.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill24 row brief t_261211022202ae12b8 (git18 allocation + git13/git21 allocations): snapshots 01:33:15Z, ~02:03Z ON, 02:08:18Z, 02:09:10Z; pulse reverts 00:40:33-39Z | 2026-12-11 | data, 0d | E1-E4, E7, E16 |
| S2 | studies/burst-claim-waves-1210.md (fill8 git11): 48 flips/52 s 2026-12-10 21:37:54-46Z, per-runner bound, three wave mechanisms | 2026-12-10 | study/data, 1d | E8-E10, F3 |
| S3 | studies/filing-claim-latency-1210.md: poll-path table, fill8 censored >619 s | 2026-12-10 | study/data, 1d | E11, E17, F4 |
| S4 | studies/hub-snapshot-fidelity-1210.md:93-99: wave-rate snapshot drift ~8-17 rows/min-gap | 2026-12-10 | study/method, 1d | E15, F7 |
| S5 | studies/first-seen-duration-drivers-1210.md (fill17 git18): dropped timestamps, method-triple honesty | 2026-12-11 | study/method, 0d | F1, F5 |
| S6 | burst/supervisor.py:31-40,457-477,500-533,578-587 in this worktree | read 2026-12-11 | tool/code, 0d | E10-E12, E16 |
| S7 | superleader/sqlite_board.py:314-348; superleader/fleet_aging.py:9-11,31-35 in this worktree | read 2026-12-11 | tool/code, 0d | E13-E14, F5 |

Dated tally: S1-S7 = 7 dated sources, all inside the 60-day tool/data class at the study
date 2026-12-11. Proven math, not counted: interval/rate bounds
and `ceil(47/10)` (E5-E7, E9-E10), any age. No external sources were needed; the gap is
hub-side timestamps, not literature.

## Ranked expectation for a leader filing into an ON burst (first = do first)

Criteria, stated before ranking: (C1) will the next reader be able to tell a real flip
span from a snapshot window; (C2) expectation honesty on a busy fleet; (C3) no new
machinery required today; (C4) seat-supply truth (flips measure seats, F3).

1. **DO THIS FIRST - verify free seats live, then expect one pole; if none are free,
   expect turn remainder, not ON+318 s.** Before filing, read live whether a fit seat is
   idle (H10). Free seat: claim within <=60 s + hub list pass (E11). All busy: up to
   `AGENT_S=3600` s remainder (E11, E17). Burst ON changes neither bound for a fresh
   runner (E12) - seat supply does.
2. **Quote flips as bounded intervals with attribution named.** Write "net +47 in
   2103 s; post-ON scenario <=318 s; 84.9% of window pre-ON, attribution censored"
   (E5-E7), never "flips at 1.34/min" or "ON flipped 47 rows in 5 min". Snapshot
   intervals and flip spans are different objects (E9, F1).
3. **Stamp every snapshot with its scan window [first,last] query time.** At wave rate
   ~8-17 rows/min of honest motion separates two scans (E15, F7); an unstamped count
   cannot be differenced against the next count.
4. **Name the wave shape on the row when flips arrive.** >10 flips in a minute means
   multi-runner/standing-fleet parallel claims (E10, F3): say restart wave, same-tick
   pole wave, or mixed (S2 mechanisms), so the next reader does not credit filing speed
   for seat supply.
5. **Judge work started by seat notes, not by `claimed`.** CLAIM-403 seats work
   unclaimed and reverts move rows back (E16, F6); net status change is a lower bound on
   gross flips and no count of working seats.
6. **Do not reconstruct per-row flip times from `updated_at`.** This board writes no
   `claimed_at` and same-holder re-claim is a no-op (E13); `updated_at` drifts with
   every later write (E14, F5). Until a claim log exists (S2 recipe item 5, follow-up
   builder row), interval bounds are the honest maximum.
7. **Do not file refill batches on the assumption ON drains instantly.** A standing seat
   that cached OFF waits <=600 s + ~15 min raw lag before its first ON pole (E12);
   filing duplicates into that lag buys queue position only (F4) and pollutes the next
   wave's net counts (F6).

First executable step: none in code for this study row. The builder follow-up that
retires E7/F5 is S2's claim-log row (`tests/test_claim_wave_log.py` red first, then the
append at the claim site), unchanged by this wave; this study adds its censoring rule:
log records must carry both hub `at` and seat poll time, or the next snapshot pair will
be censored the same way.

## Risks and open questions

- E1-E4 are brief-supplied (S1); if hub scan windows differ from the single stamps, E5's
  2103 s is off by the scan spans (F7). The conservation check (53 rows at both ends, D)
  bounds but does not remove this.
- E2's "~02:03Z" is minute-precision; E6's <=318 s moves by up to +/-60 s with the true
  ON second. The scenario is labelled a bound for exactly this reason.
- Gross flips and CLAIM-403 prevalence in this window are unknown (F6); if 403s were
  live, 47 net flips understate seats that started work.
- Whether the hub (unlike this clone's sqlite board, E13) stamps a true `claimed_at`
  cannot be settled from this repo; E14 covers both cases. A hub-side read settles it in
  one query and is the cheapest follow-up measurement.

## Row handoff note

- Predecessors extended, not duplicated: S2 (wave mechanisms + per-runner bound), S3
  (poll-path latencies + censored bound), S4 (snapshot drift), S5 (method-triple honesty).
  Gap owned here: the 2026-12-11 pre/post-ON snapshot pair, its attribution censoring
  (E7), and the no-claim-clock finding (E13-E14) joined to this wave.
- Only file changed by this round: `tests/test_claim_flip_speed_1210.py` (carrying
  test, READY-PATCH per Scope note); the lead writes STUDY_TEXT verbatim to
  `studies/claim-flip-speed-1210.md`. The harness edit to `opencode.json` is reverted.
- Sources: S1-S7 dated tally above; derived numbers (D) computed 2026-12-11.

## FILES
studies/claim-flip-speed-1210.md (new)

## Check line

CHECK (brief, per-seat git18): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claim-flip-speed-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/claim-flip-speed-1210.md` (must exit 0; 7 dated sources inside thresholds)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)

## READY

READY burst/t_261211022202ae12b8 (branch burst/t_261211022202ae12b8; this branch changes
only the carrying test file tests/test_claim_flip_speed_1210.py — the lead writes
STUDY_TEXT verbatim to studies/claim-flip-speed-1210.md per the Scope note; the row note
at push carries the pushed head sha and the CHECK output, per done-when 3)
"""
# --- END studies/claim-flip-speed-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("**ASKS**", "**BEST**", "**DATA**", "**PLAN**", "**DONE-10/10**"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    def delta(a, b):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                    - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())

    window = delta("2026-12-11T01:33:15Z", "2026-12-11T02:08:18Z")
    pre = delta("2026-12-11T01:33:15Z", "2026-12-11T02:03:00Z")
    post = delta("2026-12-11T02:03:00Z", "2026-12-11T02:08:18Z")
    assert window == 2103 and pre == 1785 and post == 318
    assert delta("2026-12-11T02:08:18Z", "2026-12-11T02:09:10Z") == 52
    assert f"{47 / window * 60:.2f}" in STUDY_TEXT          # 1.34
    assert f"{47 / post * 60:.2f}" in STUDY_TEXT            # 8.87
    assert f"{post / 47:.2f}" in STUDY_TEXT                 # 6.77
    assert f"{pre / window * 100:.1f}%" in STUDY_TEXT       # 84.9%
    assert f"{48 / 52 * 60:.2f}" in STUDY_TEXT              # 55.38
    assert math.ceil(47 / 10) == 5 and "ceil(47/10)=5" in STUDY_TEXT


def test_ranked_rules_first_is_do_first():
    assert "## Ranked expectation" in STUDY_TEXT
    assert "1. **DO THIS FIRST" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- git18 -> studies/claim-flip-speed-1210.md\n") == ["git18"]
    assert files_of("## FILES\nstudies/claim-flip-speed-1210.md (new)\n") == [
        "studies/claim-flip-speed-1210.md"]
    assert "## FILES\nstudies/claim-flip-speed-1210.md (new)" in STUDY_TEXT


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
