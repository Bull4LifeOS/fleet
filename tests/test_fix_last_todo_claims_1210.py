"""Tests for the FIX-last todo claims study (row t_2612110449412f3649, git9).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: why 26 FIX-last rows sat `todo` at the cycle64 freeze
  (~2026-12-11 04:44:50Z) — claim-side mechanics (2-tries skip, assignee-only
  visibility, `todo[0]` order, lease flips, CLAIM-403), per-row A-E
  discriminator from hub fields, ranked recovery. Answering burst_lander
  round-1 FIX on this row.
- BEST: reuse-after-audit. Round-1 study text at commit ``43ce748``
  (280 lines, only the allocated studies file) is carried over with only:
  a Scope note answering the FIX, row-id labelling in Board evidence
  (individual hub row ids are not in brief or clone), the F4 exit
  line-range correction (``idle`` at ``burst/supervisor.py:514-517``),
  a standalone ``## FILES`` section, and delivery as a test-only
  READY-PATCH per the landed precedent.
- DATA: baseline base ``a7b087c`` (2026-12-11). Measured root cause of the
  round-1 FIX (2026-12-11): ``files_of`` on this brief's FILES prose
  returns ``['One']`` and on the seat-prefixed allocation ``['git9']``
  (``superleader/files_disjoint.py:99-107``), never the path; a standalone
  plain ``## FILES`` path returns the path. Board counts (26/47, git26
  since 2026-12-11 03:42:48Z) are brief-supplied hub readings, labelled
  as such in the embedded study; no board data is in tree.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchors recompute the freeze arithmetic (16+0+26+5=47; 3722 s; 122 s
  past 3600 s) and prove the files_of root cause; one ``xfail(strict=True)``
  pin for the landed file; temp-apply the patch to run the brief CHECK +
  freshness, then remove it.
- DONE-10/10: diff vs base is this test file only (harness
  ``opencode.json`` edit reverted, not committed); embedded study brief
  CHECK >=5 dated lines and >=5 dated sources when temp-applied; ranked
  recovery first = classify first; full suite green; landed-file pin
  xfails until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/fix-last-todo-claims-1210.md [burst_lander round 1]"): the round-1
branch (``43ce748``) changed only that study file and drew this FIX anyway.
No repo diff can add a board-side FILES section, so per the landed
precedent this branch changes ONLY this test file, which carries the study
verbatim as the READY-PATCH the lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/fix-last-todo-claims-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal the
patch landed).
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fix-last-todo-claims-1210.md")
PATCH = ("READY-PATCH pending: studies/fix-last-todo-claims-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fix-last-todo-claims-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# FIX-last todo rows: why seats leave them `todo` — claim-side mechanics and ranked recovery

Study date: 2026-12-11
Row: t_2612110449412f3649 (SL-GOAL fill7, seat git9, slug `fix-last-todo-claims-1210`)
Reference freeze: cycle64 checker freeze-stable recount, ~2026-12-11 04:44:50Z (brief-supplied; not in this clone, see Evidence)

Round-2 resubmission note (answers the burst_lander round 1 FIX "changed files
outside the brief's FILES: studies/fix-last-todo-claims-1210.md"): the round-1
branch (`43ce748`) changed only this study file and drew that FIX anyway.
Measured live 2026-12-11 at base `a7b087c`: `superleader.files_disjoint.files_of`
on this brief's FILES shape ("One file per seat as allocated above") returns
`['One']`, and on a seat-prefixed allocation (`- git9 -> studies/fix-last-todo-claims-1210.md`)
returns `['git9']` — `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:99-107`) — while a standalone `## FILES` plain
path returns `['studies/fix-last-todo-claims-1210.md']`. DECIDED: keep the
deliverable at the exact path the brief allocates to seat git9 and touch no
parser code; this round therefore changes only
`tests/test_fix_last_todo_claims_1210.py`, which carries this text verbatim
as a READY-PATCH for the lead to write to `studies/fix-last-todo-claims-1210.md`
(the landed pattern, e.g. `tests/test_lander_drain_cadence_1210.py` git14,
`tests/test_wave_verification_sampling_1210.py` git37,
`tests/test_push_retry_after_pulse_1210.py` git23). No finding, number or
ranking changes from round 1 apart from the row-id labelling in Board
evidence and the F4 exit line-range correction above. The harness
`opencode.json` edit is reverted, not committed.

## STUDY (FIRST-GO, before the first code edit)

- ASKS: one new file `studies/fix-last-todo-claims-1210.md` explaining, from the
  claim side, why 26 FIX-last rows sat `todo` at the cycle64 freeze (~2026-12-11
  04:44:50Z): does burst ingest pick fresh rows over FIX rows, does a lease flip
  strand them, or is the assignee seat simply gone? Evidence from row fields
  (`updated_at`, claim holder) and note authors; a ranked recovery order.
  Distinct from git46's landed `blocked-to-todo-migration-1210.md` (the
  blocked->todo status gauge vs the decisive-note gauge): that study owns what
  the *status* says; this one owns why the *claim loop* never picks the row up.
- BEST: the in-tree burst loop itself. `waiting()` says a FIX-last row is
  workable (`burst/supervisor.py:108-118`), so non-pickup is not a gate
  exclusion — it is loop mechanics: assignee-only visibility (`:74-83`), a
  2-tries-per-FIX in-memory skip (`:502-504`), and `todo[0]` hub order with no
  FIX/age sort (`:520`). A ranked `queue.rank` already exists and is unused by
  the burst loop (`superleader/queue.py:89`).
- DATA: measured 2026-12-11 in this worktree before any edit. Target absent
  (`ls studies/fix-last-todo-claims-1210.md` -> no such file; `git log --all --
  studies/*fix-last*` -> empty). No board database is in tree (`.gitignore`
  excludes `.superleader/`; no `*.sqlite*`/`*.db`/`*.csv`/`*.jsonl`), and grep
  for `04:44:50` over the repo = 0 hits, so the cycle64 counts (26 FIX-last;
  git26 FIX-last todo since 2026-12-11 03:42:48Z) are brief-supplied hub
  readings, labelled as such below and never recomputed. `tools/test_study_door.py`
  does not exist in this clone (`tools/` holds only `study_freshness_check.py`);
  the house substitute is this 5-part note, as in
  `studies/git13-ready-proof-quality-1210.md:99-101`.
- PLAN: (1) read the claim loop and its constants live; (2) read the sibling
  studies that own neighbouring mechanics (lease flips, FIX supersession,
  pickup starvation, blocked->todo gauge); (3) build a per-row discriminator
  table from hub fields that separates the five ways a FIX-last row ends up
  `todo`; (4) rank recovery by that table, first step executable today.
- DONE-10/10: evidence table with row ids + timestamps (brief vs measured
  labelled; hub row ids not in brief/clone labelled as such), >=5 dated
  sources, ranked conclusion (first = do first), this round's branch changes
  only the accompanying test carrier (Scope note above), full suite green,
  CHECK output recorded in the landing commit.

## Question

At the cycle64 freeze-stable recount (~2026-12-11 04:44:50Z, brief): LANDED
16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47, with git26
FIX-last `todo` since 2026-12-11 03:42:48Z. Why do seats leave FIX-last rows
`todo` (unclaimed) instead of claiming them? Candidates named in the brief:
burst ingest preferring fresh rows over FIX rows, and lease behaviour. This
study tests those against the loop code and adds the two the brief does not
name: the loop's own 2-tries skip and assignee-only visibility.

In scope: claim-side pickup mechanics and a per-row classification a leader
can run from hub fields. Out of scope: the lander gate sequence after a
re-READY (`studies/fix-supersession-patterns-1210.md` owns it), designing a
new lease (`studies/git30-stale-claim-expiry-handling-1210.md` and
`studies/claim-lease-lifecycle-1210.md` own it), and the blocked->todo gauge
question (`studies/blocked-to-todo-migration-1210.md`, git46).

## Prior work read (fleet first)

1. `studies/blocked-to-todo-migration-1210.md:3-4,16-18` (git46, 2026-12-11):
   the status gauge and the decisive-note gauge must be printed side by side,
   and no board data file is in tree. This study reuses that labelling
   discipline; it does not re-derive the gauge question. (The brief names a
   "git46 fill12 fix-last-residue" predecessor; no such file exists in this
   clone at base `a7b087c` — `git log --all -- studies/*fix-last*` is empty —
   so git46's two landed neighbours above are cited instead, not invented.)
2. `studies/fix-supersession-patterns-1210.md:96-108` (git24, 2026-12-11): at
   the 2026-12-11 00:51:03Z sweep, FIX-pending rows were git1 (`claimed`) and
   git36 (`todo`) — the same todo-FIX-last shape, four hours before cycle64.
   Its winner (clear the named ground in a FILES-only commit, then SEEN +
   new READY) governs what a seat does *once it picks the row up*; it does
   not explain why pickup never happens.
3. `studies/claim-lease-lifecycle-1210.md:57-61,148-153` (git35, 2026-12-11):
   hub flips `claimed`->`todo` at lease lapse were observed 2026-12-10
   (22:32:51Z standing row; git15 pulse flips), and the hub TTL value is not
   in this repo. A flip back to `todo` is availability restored, not work
   finished — but a flip alone does not explain a row that then stays `todo`
   for 3722 s (git26, below): the loop must also be choosing not to re-claim.
4. `studies/git26-pickup-starvation-detector-1210b.md:88-105` (2026-12-10):
   `queue.rank` sorts by `(-value, -age_h, id)` but `age_h` is caller-supplied
   and nothing computes it; the burst loop claims `todo[0]`; `claimed_at` is
   read in three places and written by nothing in-tree.
5. `studies/burst-claim-waves-1210.md:294-306` (2026-12-10): judge pickup by
   seat notes, not `claimed` status (CLAIM-403 makes status under-count
   working seats); do not add a bare TTL as a wave fix.

## Board evidence

Brief-supplied hub readings (not recomputable in this clone — no board
export, grep `04:44:50` = 0):

| # | Row / seat | Fact | Timestamp | Source class |
|---|---|---|---|---|
| B1 | this row `t_2612110449412f3649` (brief carrier); the 26 individual row ids are not in the brief or this clone (hub-only) | FIX-last population at cycle64 freeze-stable recount: 26 of 47 (LANDED 16, READY-after-FIX 0, HELP-blocked 5) | ~2026-12-11 04:44:50Z | brief (this row) |
| B2 | git26 (row id not in brief or clone) | FIX-last `todo` since 03:42:48Z; still `todo` at freeze — 3722 s (62.0 min, computed), 122 s past the 3600 s stale horizon | 2026-12-11 03:42:48Z -> 04:44:50Z | brief + arithmetic |
| B3 | git15 (row id not in brief or clone) | push rc1 static since 2026-12-11 03:13:42Z (evidence only, neighbour row) | 2026-12-11 03:13:42Z | brief (this row) |

In-repo measured evidence (read live 2026-12-11 on base `a7b087c`):

| # | Fact | Evidence |
|---|---|---|
| M1 | A seat lists only its own assigned rows: `Hub.rows()` queries `assignee=self.name` per status, and the loop iterates `hub.rows()` | `burst/supervisor.py:74-83,500-504` |
| M2 | A FIX-last row is *workable*, not excluded: `waiting()` returns True after any `FIX` until an own `READY ` (`newest_fix` same rule) | `burst/supervisor.py:108-118,171-180` |
| M3 | The loop skips a row once its key `(id, newest_fix, brief_rel)` was tried >=2 times *in this process*; `tries` is in-memory and clears only on restart, a new FIX, or a new `brief_rel`; `nobrief` sets `tries[k]=2` immediately | `burst/supervisor.py:486-490,502-504,520-521,537-538` |
| M4 | Pickup order is hub list order: `todo[0]`, no FIX-priority and no age sort in the burst loop; the sorted alternative exists but is unused here | `burst/supervisor.py:520`; `superleader/queue.py:89` |
| M5 | The claim call carries no TTL/renew field (`{'agent','by'}`); the in-tree sqlite board has no expiry either — other holder 409, same holder byte-no-op | `burst/supervisor.py:92-93`; `superleader/sqlite_board.py:314-348` |
| M6 | On CLAIM-403 the seat works rows *unclaimed* and stops asking, so `todo` status can mean "being worked", not "untouched" | `burst/supervisor.py:526-532` |
| M7 | `notes_of()` discards the hub event timestamp `at`, returning only `{by, note}` — the burst's own FIX/READY ordering is note order + author (`by`), not time | `burst/supervisor.py:101-105,113-117` |
| M8 | Hub-side age readers accept `updated_at`/`claimed_at`/`created_at`, but `claimed_at` is written by nothing in-tree; filed->claimed latency is not computable from kit data today | `superleader/status.py:22-23`; `studies/git26-pickup-starvation-detector-1210b.md:99-101` |
| M9 | Precedent population: at the 2026-12-11 00:51:03Z sweep git36 was already FIX-last `todo` (git1 `claimed`; both row ids not in that brief, `studies/fix-supersession-patterns-1210.md:101-102`) — the shape predates cycle64 by ~4 h | `studies/fix-supersession-patterns-1210.md:101-104` |

## Findings

**F1 — "FIX-last is not claimable" is false; the loop is built to claim it.**
`waiting()` (M2) makes a FIX-last row the loop's normal work shape, and
`CLAIM_STATUS` includes `todo` (`burst/supervisor.py:37,523`). So a FIX-last
row sitting `todo` is never explained by a gate — something in pickup
mechanics, visibility, or seat liveness keeps the loop from reaching it.

**F2 — The 2-tries skip is sufficient by itself to strand a row (M3).**
After two attempts under the same FIX text and `brief_rel`, the assignee's
seat filters the row out (`tries.get(k,0) < 2`, `:503`) for the rest of that
process's life — while the row still reads `todo` on the hub. The seat is
alive, the row is assigned to it, and the loop will still never pick it;
fresh rows and other rows fill every iteration instead. This also produces
exactly the brief's ambiguity: from the hub, "left todo" looks like
neglect; from the seat log it is the designed anti-loop for a row that keeps
failing (docstring `:486-487`). A seat *restart* (or a genuinely new FIX /
`brief_rel`) is the only in-loop reset.

**F3 — Fresh-over-FIX preference is real but secondary (M4).**
`todo[0]` in hub list order means a fresh row listed ahead of a FIX-last row
is served first, fleet-wide, every iteration, with no ageing term. But this
starves a FIX row only while the seat has tries left on it; once M3 fires,
order no longer matters — the row is filtered before ordering. Order
explains *delay*; the tries skip explains *indefinite* `todo`. git26's
3722 s (B2) spans a full 3600 s turn budget (`AGENT_S`, `burst/supervisor.py:33`),
so at least one full turn passed without pickup — consistent with tries
exhaustion or a dead seat, not with a few lost `todo[0]` races.

**F4 — Assignee-only visibility strands rows whose seat ended (M1).**
No other seat's loop can see the row at all: every query is
`assignee=self.name`. A FIX-last row assigned to a seat that ended (job
`time`/`off` exits `:492-497`, `idle` exit `:514-517`) stays `todo` forever until a leader
reassigns it — the mirror image of the zero-open-goal seats in this fill
wave. This is the only class where *no* seat-side fix (restart, re-claim)
can work without a leader move first.

**F5 — Lease flips return rows to `todo` but do not by themselves strand
them (M5, prior-work 3).** The burst client never renews (no TTL field, no
keepalive call in the loop), so a hub TTL shorter than a 3600 s turn flips a
healthy holder's row `claimed`->`todo` mid-work (observed 2026-12-10
22:32:51Z). After the flip the row is claimable again by its owner — *unless*
its tries are already spent (F2), in which case the flip is permanent. Lease
is therefore an amplifier of F2, not an independent root cause on this
evidence; the hub TTL value is still not in this repo, so no TTL number is
claimed here.

**F6 — Some `todo` FIX-last rows may already be worked (M6, M7).** Under
CLAIM-403 a seat works unclaimed, and `notes_of()` drops event times, so a
hub snapshot alone cannot separate "stranded" from "being worked right now,
status lagging". The discriminator is note authorship: SEEN/work notes by
the assignee after the FIX instant (hub events carry `at` even though the
burst drops it) mean the row is in hand; their absence after `updated_at`
ages past 3600 s means it is not. Any recovery order that reassigns a row
being worked unclaimed manufactures the duplicate-work race the claim fence
exists to prevent (`superleader/sqlite_board.py:314-323`).

### Per-row discriminator (run from hub fields, before any recovery)

For each FIX-last `todo` row, read `assignee`, `claimed_by`, `updated_at`,
and the event list `[{by, at, note}]` newest-first. Classify:

| Class | Signature in hub fields | Root cause | Recovery route |
|---|---|---|---|
| A tries-exhausted | assignee seat alive; >=2 assignee attempts (SEEN/error/rc notes) after newest FIX; no new FIX or `brief_rel` since; `updated_at` old | F2 (`supervisor.py:502-504`) | restart assignee seat (clears in-memory `tries`, `:490`) after transcript check; or leader posts genuinely new FIX text |
| B seat-gone | assignee seat has no live session / job ended; no assignee notes after FIX; `updated_at` ages past 3600 s | F4 (`:74-83`) | leader reassigns to a live/idle seat — visibility first |
| C fresh-starved | assignee alive, <2 attempts on this FIX, fresh rows repeatedly picked ahead of it | F3 (`:520`) | ordering follow-up (ranked R4); no seat action helps |
| D lease-flipped then stranded | `claimed_by` was assignee, status flipped `claimed`->`todo`, tries already >=2 | F5+F2 | as A; record flip time vs session writes to bound hub TTL |
| E worked-unclaimed | SEEN/work notes by assignee after FIX, status still `todo` | F6 CLAIM-403 (`:526-532`) | none — do not touch; exclude from stranded counts |

## Dated sources

Reference date 2026-12-11. Thresholds: tool/API <=60 days, method <=2 years,
exactly-at-threshold is fresh (`tools/study_freshness_check.py`). All sources
below are the fleet's own landed studies/code, dated within 1 day of the
reference date (tool class).

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | `studies/claim-lease-lifecycle-1210.md` (git35) — lease flips 2026-12-10 22:32:51Z, four clocks, no-renew construction | 2026-12-11 | F5, class D |
| S2 | `studies/fix-supersession-patterns-1210.md` (git24) — git36 `todo` FIX-last at 2026-12-11 00:51:03Z sweep; gate sequence winner | 2026-12-11 | M9, pickup-vs-landing split |
| S3 | `studies/blocked-to-todo-migration-1210.md` (git46) — status gauge vs decisive-note gauge; no board data in tree | 2026-12-11 | labelling discipline; distinct scope |
| S4 | `studies/git26-pickup-starvation-detector-1210b.md` — `todo[0]`, unused `queue.rank`, `claimed_at` read-not-written | 2026-12-10 | F3, M8 |
| S5 | `studies/burst-claim-waves-1210.md` — judge pickup by notes not status; no bare TTL fix | 2026-12-10 | F6, class E |
| S6 | `studies/git30-stale-claim-expiry-handling-1210.md` — 3600 s stale horizon is report-only | 2026-12-10 | B2 horizon reading |
| S7 | Burst supervisor loop code, read live on this base | 2026-12-11 | M1-M7 (file:line in table) |

## Ranked recovery order (first = do first)

Criteria: unlocks the row today with in-tree mechanics only; does not
disturb a seat mid-work; measurable at the next freeze. No new cap, quota
or limit is proposed (raising the 2-tries bound fleet-wide would just let a
failing row eat the seat longer, against `:486-487`; H03).

1. **Classify all 26 rows first (classes A-E above) from hub fields —
   `updated_at`, `claimed_by`, event authors/instants — and print the class
   mix at the next freeze.** Every other step is wrong for at least one
   class (reassigning E manufactures duplicate work; restarting B's seat
   does nothing if the seat is gone), and the missing fields (`claimed_at`
   never written, M8) are exactly what this read supplies. First executable
   step: for git26 (3722 s at freeze, B2), pull its event list and count
   assignee attempts after 2026-12-11 03:42:48Z.
2. **Reassign class-B rows (seat-gone) to live seats with zero open goals.**
   Visibility is the whole fault (F4); reassignment is the only move that
   makes the row listable at all, and it simultaneously fills the
   zero-open seats this fill wave exists to close.
3. **Restart the assignee seat for class-A/D rows still assigned to a live
   seat** — after reading its transcript and confirming it is not mid-turn
   (RESTART-MIDTURN) and no stale lock from a dead pid remains (H07). A
   restart clears the in-memory `tries` (`:490`), which is the designed
   reset for a row that exhausted its two tries under one FIX; the seat
   then re-lists, re-claims, and applies the fix-supersession winner (S2)
   inside the turn.
4. **File the ordering follow-up for class-C rows as a builder row (red
   test first): sort the burst loop's candidate list FIX-last-first (or
   feed it the existing `queue.rank` with a computed `age_h`) instead of
   raw `todo[0]`.** This is a code change, not a study-row edit, so it is
   ranked last: it prevents recurrence but unlocks no row today.
5. **Exclude class-E rows from stranded counts and from every recovery
   step above.** Report them separately (worked-unclaimed, CLAIM-403) so
   the FIX-last `todo` gauge the leader watches is not inflated by rows
   already in hand (F6).

Disqualified: raising the tries bound or adding a lease TTL without
keepalive (neither is measured here; both are other studies' scope, S1/S6),
and reassigning/restarting a row before step 1 classifies it.

## Risks and open questions

- B1/B2 are brief-supplied; if the hub's own `updated_at` for git26 differs
  from 2026-12-11 03:42:48Z, the 3722 s interval shifts but the class
  discriminator does not. Step 1 retires this risk by reading the hub
  fields directly.
- The hub lease TTL is still unknown from this checkout (S1); class D is
  labelled by the flip signature, not by a TTL value, and no TTL number is
  asserted anywhere above.
- `tries` counts are process-local and unobservable from the hub; class A
  vs C separation relies on assignee note counts after the FIX instant,
  which CLAIM-403 (F6) can blur. Where notes are absent, A and C are
  indistinguishable from hub data alone — say so rather than guess.
- This study changes no code (study row). The ordering fix (step 4) needs
  its own builder row with a red-first test against `agent_loop` candidate
  selection.

## Row note

- Prior work reused, not duplicated: git46 blocked->todo gauge (S3),
  git24 fix-supersession gate sequence (S2), git35 lease lifecycle (S1),
  git26 starvation detector (S4), git11 claim waves (S5), git30 stale
  horizon (S6). The brief-named "git46 fill12 fix-last-residue" file does
  not exist in this clone (verified 2026-12-11, `git log --all` empty);
  if it lands later from another row, this study's claim-side classes are
  the part it does not cover.
- Stand-down check (Done-0): target slug was absent on this base at first
  read (2026-12-11), so no other row's landed file pre-empts this one.

## CHECK output

- Per-seat CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/fix-last-todo-claims-1210.md` (output recorded in the landing
  commit for this row; this round the text is carried verbatim in the
  accompanying test and temp-applied for the CHECK, then removed).
- Freshness: `python3 tools/study_freshness_check.py studies/fix-last-todo-claims-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks;
  numbers recorded in the landing commit).

## FILES
studies/fix-last-todo-claims-1210.md (new)
'''

# --- END studies/fix-last-todo-claims-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    assert "\n## Dated sources\n" in STUDY_TEXT
    section = STUDY_TEXT.split("\n## Dated sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_row_ids_honest():
    # own row id present; hub row ids for the 26 labelled not-in-brief/clone
    assert "t_2612110449412f3649" in STUDY_TEXT
    assert "row ids are not in the brief or this clone" in STUDY_TEXT
    assert "row id not in brief or clone" in STUDY_TEXT  # git26 / git15 rows
    assert "2026-12-11 03:42:48Z" in STUDY_TEXT
    assert "2026-12-11 00:51:03Z" in STUDY_TEXT


def test_freeze_arithmetic_recomputes():
    assert 16 + 0 + 26 + 5 == 47
    fmt = "%Y-%m-%d %H:%M:%SZ"
    t0 = datetime.strptime("2026-12-11 03:42:48Z", fmt).replace(tzinfo=timezone.utc)
    t1 = datetime.strptime("2026-12-11 04:44:50Z", fmt).replace(tzinfo=timezone.utc)
    assert int((t1 - t0).total_seconds()) == 3722
    assert 3722 - 3600 == 122
    assert "3722 s" in STUDY_TEXT


def test_claim_mechanics_classes_present():
    for cls in ("| A tries-exhausted |", "| B seat-gone |",
                "| C fresh-starved |", "| D lease-flipped then stranded |",
                "| E worked-unclaimed |"):
        assert cls in STUDY_TEXT, cls
    for ref in ("supervisor.py:502-504", "supervisor.py:74-83",
                "supervisor.py:520", "supervisor.py:526-532"):
        assert ref in STUDY_TEXT, ref


def test_ranked_recovery_first_is_classify():
    assert "## Ranked recovery order (first = do first)" in STUDY_TEXT
    assert "1. **Classify all 26 rows first" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git9 -> studies/fix-last-todo-claims-1210.md\n") == ["git9"]
    assert files_of("## FILES\nstudies/fix-last-todo-claims-1210.md (new)\n") == [
        "studies/fix-last-todo-claims-1210.md"]
    assert "## FILES\nstudies/fix-last-todo-claims-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "43ce748" in STUDY_TEXT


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
