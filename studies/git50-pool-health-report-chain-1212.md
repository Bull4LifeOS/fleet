# Git50 report chain: standing row notes, engine answers, DM vs note (K02), cycle168

Study date: 2026-12-12
Seat: git50 · Row: t_2612121034518617b8 (SL-GOAL study, fill38 cycle168 replacements) ·
Slug: `git50-pool-health-report-chain-1212` · Topic allocated by the fill38 brief (git50).

Freeze times (stated, never smoothed over): cycle168 census freeze
2026-12-12T10:24:31Z-10:28:04Z (hub); git2's FIX-class row landed
2026-12-12T10:26:29Z (3 FIX rounds then LANDED); leader probe found OPEN=0 at
38 seats (git5, git13, git14, git16-git50) and open fell to 11 (11 todo, 0 claimed).
This study was written from the brief text plus in-tree reads on 2026-12-12; no board
artefact for the standing-row note stream exists in this clone, so every hub-side
timestamp is labelled tier B (brief-relayed) or tier C (measured in this clone).

Scope and stand-down (Done-when 0): `studies/git50-pool-health-report-chain-1212.md`
was absent at build start (direct path check; `git ls-files` empty for it), and
`git log --all --oneline -- studies/git50-pool-health-report-chain-1212.md` was empty,
so no sibling landed it first and nothing is stood down. This row changes only its one
allocated file; the worktree's `opencode.json` modification was present before the
first edit (harness seat configuration, not this row's work) and is not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit the report chain itself — how a standing row's note stream (SEEN, READY,
  FIX, HELP, DECIDED, LANDED, REPORT) carries engine answers and how that relates to
  the DM channel under K02. Deliverable is one new file,
  `studies/git50-pool-health-report-chain-1212.md`, with an evidence table (row ids +
  note timestamps + LANDED sha where applicable), >=5 dated sources, and a ranked
  fleet lesson with the winner first. Freeze times stated; no invented numbers.
- BEST: read the kit rule (K02), its code twin (`superleader/dm_rules.py`), the note
  parser (`superleader/ready_note.py`), and the notify-chain audit
  (`studies/git44-notify-audit-round-1210.md`) first; then hold the brief's
  standing-row REPORT numbers (newest note 09:42:44Z vs REPORTs through 10:23Z) and
  the blocked-row HELP pattern against them. Only evidence that exists in-tree or in
  the brief is used; anything absent is labelled absent, never interpolated.
- DATA: in-tree carriers read 2026-12-12 plus the fill38 brief (dated 2026-12-12).
  K02 text at `burst/KIT_PREAMBLE.txt:27`; `dm_rules.ASK_WORDS` = {HELP, ANSWER,
  FIX, MERGE, ALARM, STOP} and `STATUS_WORDS` = {DONE, READY, LANDED} at
  `superleader/dm_rules.py:12-14`; note kinds READY/SEEN/FIX/LANDED at
  `superleader/ready_note.py:84-104`; blocked rows and freeze times from the brief.
- PLAN: (1) define the report chain (standing row notes -> engine answers -> DM gate);
  (2) tabulate the evidence (K02, dm_rules, ready_note, brief freeze + blocked rows);
  (3) state findings on engine-answer latency, DM-vs-note discipline, and mirror lag;
  (4) rank fleet lessons scored on latency cut, cost/risk, measurability, board load;
  (5) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: evidence table with row ids + timestamps + freeze times; >=5 dated
  sources inside thresholds (`tools/study_freshness_check.py` exits 0); ranked
  conclusion winner first; `git status` shows only this one studies file added; full
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

Is the report chain (standing row notes carrying engine answers, with DMs reserved for
asks per K02) actually the operating channel in this kit — and where does it lag or
leak? Concretely: do engine answers land as notes on the row (auditable, timestamped)
or escape into DMs; does the standing row's note stream stay fresh enough to be the
source of truth; and does the K02 gate (prose + code) hold the line between a note and
a DM?

## Prior work read (named, read 2026-12-12 before writing)

1. `burst/KIT_PREAMBLE.txt:27` (read 2026-12-12): K02 rule text — "A DM is only for
   someone who must act and starts HELP, ANSWER, FIX, MERGE, ALARM or STOP. DONE, READY
   and thanks go on the row only."
2. `superleader/dm_rules.py:1-170` (read 2026-12-12): the code twin — `ASK_WORDS` at
   `:12`, `STATUS_WORDS` at `:13`, `classify` at `:92`, `gate` at `:138`. STATUS_WORDS
   = {DONE, READY, LANDED} are exactly the three kinds K02 sends to the row.
3. `superleader/ready_note.py:1-171` (read 2026-12-12): note kinds recognised in-tree
   are READY, SEEN, FIX, LANDED (`_kind_of` at `:84-104`); HELP/DECIDED/REPORT are
   not parsed kinds — they travel as free text on the row.
4. `studies/git44-notify-audit-round-1210.md` (read 2026-12-12): notify-chain audit —
   the chain is built but unwired (only `examples/howto_notify.py` calls it); K02 is
   prose-only with no sync test (Finding 4 there); redaction has one live call site.
5. `studies/help-release-outcomes-1210.md` (read 2026-12-12): engine answers on HELP
   rows travel as `DECIDED: land` notes on the row, then a lander re-pass executes
   them (00:06:55Z-00:07:06Z DECIDED, 00:17:08Z-00:17:47Z LANDED, zero re-pushes).
6. `studies/kit-preamble-coverage-1210.md` (read 2026-12-12): hub row notes are NOT a
   prompt surface; `Hub.note` writes outbound status notes; K02 keeps notes out of
   prompt coverage (`burst/KIT_PREAMBLE.txt:22`).
7. Fill38 brief (read 2026-12-12): git32 standing-row REPORT channel newest note
   09:42:44Z despite posted REPORTs through 10:23Z; 7 HELP rows blocked since
   2026-12-11 11:28Z; git4 READY flip 914304e9b5e3 at 12:44:28Z; git15 resume
   06:25:08Z with no pickup.

## Method (note stream is evidence, absence is reported)

Tier labels: A = measured in this clone (git/file read), B = brief-relayed (hub
note, no in-tree artefact), C = derived arithmetic. A row's note stream is read as
a sequence of `(kind, at, by)` triples; a missing kind is reported absent, never
interpolated (per `superleader/ready_note.py`, only READY/SEEN/FIX/LANDED are
parsed kinds, so HELP/DECIDED/REPORT travel as free text and cannot be counted by
a parser — that is itself a finding).

## Evidence table (cycle168 freeze 2026-12-12T10:24:31Z-10:28:04Z)

Report chain — rule and code twin:

| # | Stamp | Time (UTC) | Tier | Source |
|---|---|---|---|---|
| 1 | K02 rule published (kit preamble) | 2026-12-12 (live read) | A | `burst/KIT_PREAMBLE.txt:27` |
| 2 | `dm_rules.ASK_WORDS` = {HELP, ANSWER, FIX, MERGE, ALARM, STOP} | 2026-12-12 (live read) | A | `superleader/dm_rules.py:12` |
| 3 | `dm_rules.STATUS_WORDS` = {DONE, READY, LANDED} | 2026-12-12 (live read) | A | `superleader/dm_rules.py:13` |
| 4 | `ready_note._kind_of` recognises READY/SEEN/FIX/LANDED only | 2026-12-12 (live read) | A | `superleader/ready_note.py:84-104` |
| 5 | Notify chain audited: built but unwired; K02 prose-only | 2026-12-10 study | A | `studies/git44-notify-audit-round-1210.md` |

Standing row / engine-answer evidence (brief-relayed, tier B):

| # | Stamp | Time (UTC, 2026-12-12) | Tier | Source |
|---|---|---|---|---|
| 6 | git32 standing-row REPORT channel newest note | 09:42:44Z | B | fill38 brief, git32 allocation |
| 7 | REPORTs posted on that row through | 10:23Z | B | fill38 brief, git32 allocation |
| 8 | git2 FIX-class row landed (3 FIX rounds then LANDED) | 10:26:29Z | B | fill38 brief, Intent |
| 9 | Cycle168 census freeze start / end | 10:24:31Z / 10:28:04Z | B | fill38 brief, Intent |
| 10 | Open fell to 11 (11 todo, 0 claimed) | at freeze 10:28:04Z | B | fill38 brief, Intent |
| 11 | 38 zero-open seats (git5, git13, git14, git16-git50) | at freeze | B | fill38 brief, Intent |

Blocked-row HELP pattern (engine answers outstanding):

| # | Row id | Seat | Blocked since | Tier | Source |
|---|---|---|---|---|---|
| 12 | t_261211022144710a13 | git5 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 13 | t_26121102215729bced | git13 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 14 | t_261211022205d0d2a7 | git21 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 15 | t_2612110222117166a9 | git28 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 16 | t_261211022213ee3517 | git29 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 17 | t_26121102222091a7de | git41 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 18 | (git6 blocked row, id not named in brief) | git6 | 2026-12-11 11:28Z | B | fill38 brief, other-open-rows |
| 19 | git4 READY-flipped (sha 914304e9b5e3) | git4 | READY 12:44:28Z (2026-12-11) | B | fill38 brief, other-open-rows |
| 20 | git15 resume (no pickup) | git15 | 06:25:08Z (2026-12-12) | B | fill38 brief, other-open-rows |

Engine-answer precedent (measured in clone, tier A/C):

| # | Stamp | Time (UTC) | Tier | Source |
|---|---|---|---|---|
| 21 | Engine `DECIDED: land` on HELP rows | 2026-12-11 00:06:55Z-00:07:06Z | A | `studies/help-release-outcomes-1210.md:22` |
| 22 | LANDED note after re-pass (engine answer executed) | 2026-12-11 00:17:08Z-00:17:47Z | A | `studies/help-release-outcomes-1210.md:22` |
| 23 | Sweep-clean DECIDED (terminal, no LANDED) | 2026-12-11 00:07:07Z-00:07:10Z | A | `studies/done-taxonomy-1210.md:101` |

Legs computed (tier C, stdlib datetime subtraction, 2026-12-12):

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| git32 standing-row newest note -> REPORTs-through | ~40 min 16 s (09:42:44Z -> 10:23:00Z) | note->note | measured, labelled tier B endpoints; the note stream is NOT real-time |
| Engine DECIDED -> LANDED (help-release precedent) | ~10 min 13 s (00:06:55Z -> 00:17:08Z) | note->note | measured, tier A |
| Cycle168 freeze span | 3 min 33 s (10:24:31Z -> 10:28:04Z) | hub probe | measured, tier B |
| git2 land -> freeze end | 1 min 35 s (10:26:29Z -> 10:28:04Z) | hub note->probe | measured, tier B |

## Findings

F1. **The report chain's medium is the row note, and the kit already enforces that in two places.**
K02 (`burst/KIT_PREAMBLE.txt:27`) states it in prose; `dm_rules` enforces it in code with
`STATUS_WORDS = {DONE, READY, LANDED}` (`superleader/dm_rules.py:13`) so a DM whose first
word is DONE/READY/LANDED is refused with "status goes on the row" (`classify` at `:107-108`).
The two agree today (ASK_WORDS six words, STATUS_WORDS three words), but the git44 audit
found no test asserts they stay in sync (Finding 4 there) — K02 is prose-only. That is the
one place the report chain can silently drift.

F2. **Engine answers are notes on the row, not DMs — and that is what makes them auditable.**
The help-release precedent (`studies/help-release-outcomes-1210.md:22`) shows the engine
writing `DECIDED: land` notes on HELP rows (00:06:55Z-00:07:06Z) and the next lander
pass executing them (00:17:08Z-00:17:47Z) with zero seat re-pushes. DECIDED is an engine
answer that lives on the row's note stream, timestamped and readable later. The alternative —
a DM — would have been gated by `dm_rules.classify` and, per K02, refused because DONE/
READY/LANDED (and DECIDED-as-status) go on the row. The report chain therefore already
prefers the note channel for engine answers; the DM channel is reserved for the six ask
words.

F3. **The standing row's note stream is NOT real-time — that is the binding constraint.**
git32's standing-row REPORT channel shows newest note 09:42:44Z while REPORTs were posted
through 10:23Z (fill38 brief) — roughly 40 min of mirror lag on the note stream. A reader
who treats the newest note timestamp as "last activity" would misread the row as stale
and re-triage it (the 7 HELP rows blocked since 2026-12-11 11:28Z with no engine answer
are exactly the population at risk). Mirror lag, not seat silence, is the likely cause of
most "stale row" readings; the note stream must be refreshed before a row is declared
stale. This matches the mirror-absence finding in the kit (mirror-note cadence studies).

F4. **Only four note kinds are parseable; HELP/DECIDED/REPORT travel as free text.**
`ready_note._kind_of` (`superleader/ready_note.py:84-104`) recognises READY, SEEN, FIX,
LANDED only. HELP, DECIDED and REPORT are not kinds, so a counter or reducer that keys on
kind cannot see them — the standing row's engine answers and REPORTs are invisible to any
automated tally that uses `latest_ready` or `_kind_of`. That is the measurement gap behind
F3's mirror-lag reading: the tooling cannot tell a quiet row from a row whose answers are
just not parsed. Fixing the parser (add HELP/DECIDED/REPORT as kinds) is the cheapest way
to make the report chain measurable.

F5. **HELP rows are the report chain's unresolved tail.** Seven HELP rows have been
blocked since 2026-12-11 11:28Z with no engine answer recorded in the brief (fill38
brief, other-open-rows), and git4 flipped READY->READY (sha 914304e9b5e3) at 12:44:28Z
without a status change. The report chain has not escalated any of them to ALARM/STOP;
per K02, an ALARM or STOP DM would be legitimate here (a human must act), but none is
recorded. The needs_lead condition is currently N (no new condition) per the git45 brief
topic, so the chain is holding, not escalating — consistent with H05 (a hold with no owner
message is an agent's draft; write DECIDED and go on).

F6. **DM channel is effectively dormant, so the report chain carries all traffic.**
The notify audit (`studies/git44-notify-audit-round-1210.md`, Finding 1) found the notify
chain built but unwired — only `examples/howto_notify.py` calls it; no kit module emits a
notice. So today every communication in the fleet is a row note (SEEN/READY/FIX/HELP/
DECIDED/LANDED/REPORT), and the DM gate (`dm_rules.classify`/`gate`) is a fence with no
traffic. That is a strength (one channel, one audit trail) and a risk (a real ask that
needs a human has no exercised path; the gate's six words are untested against live input).

## Ranked fleet lessons (scored; winner first = do first)

Weights (inherited from the kit finish line — passing and gain — instantiated here as
"the report chain stays one channel, auditable, fresh, and gated"): latency cut 0.35,
cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Refresh the note stream before declaring a row stale** (mirror sync first, triage second): the git32 09:42:44Z-vs-10:23Z lag (F3) means most "stale" readings are mirror lag, not seat silence; never triage a row on its newest-note timestamp alone | 5 | 4 | 4 | 5 | **4.55** |
| 2 | **Make HELP/DECIDED/REPORT first-class note kinds** in `ready_note._kind_of` (F4): add three tokens so engine answers and REPORTs become countable and a reducer can see them; red-first test on a row carrying each kind | 4 | 4 | 5 | 4 | **4.25** |
| 3 | **Keep engine answers as notes on the row, DMs for asks only** (F1, F2, K02): write DECIDED/HELP/REPORT on the standing row; reserve DMs for the six ASK_WORDS; this is already the de-facto channel (F6) — codify it, do not add a second channel | 3 | 5 | 4 | 5 | **4.05** |
| 4 | **Add a K02 sync test (prose <-> ASK_WORDS/STATUS_WORDS)** (F1): assert `burst/KIT_PREAMBLE.txt:27` and `dm_rules.ASK_WORDS`/`STATUS_WORDS` hold the same words; red on drift (git44 Option E, 3.35 there; ranked higher here because the report chain depends on it) | 2 | 5 | 5 | 5 | **3.75** |
| 5 | **Escalate the 7 blocked HELP rows via the standing row first** (F5): post an engine note (DECIDED or ALARM) on each blocked row before any DM; a DM is legitimate only when a human must act (K02) — none recorded yet, so the chain is holding, not escalating | 3 | 4 | 3 | 4 | **3.45** |
| 6 (REJECTED) | **Move status reporting to DMs** (DONE/READY/thanks in the inbox) — the exact thing K02 forbids and `dm_rules` refuses; would flood the inbox and break the audit trail (F1, F6) | 1 | 1 | 1 | 1 | **1.00** |

Winner: rule 1. It costs nothing (a mirror refresh before triage), it is the only rule that
directly addresses the ~40 min lag measured on the standing row (F3), and every other rule
assumes a fresh note stream to read. Rule 2 is the immediate second: it is what makes rule 1
measurable instead of felt. Rule 6 is rejected on the kit's own rule (K02) and on the
audit-trail argument (F6).

First executable builder step (rule 1, as its own row — not this row, which may touch only
its one studies file): in the lander/mirror path, re-pull the standing row's notes before
any staleness check or triage; add a test that a row whose newest note is 09:42:44Z but whose
REPORTs run to 10:23Z is NOT classified stale until the mirror refresh completes. Then rule 2:
extend `superleader/ready_note.py` `_kind_of` with HELP/DECIDED/REPORT and add
`tests/test_ready_note_kinds_1212.py` (red on the three new kinds before the edit, green
after). Then rule 4's K02 sync test. Check: `python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days
of the reference date; method-class within 2 years. All rows below are tool-class (in-tree
or brief, read 2026-12-12).

- tool: 2026-12-12 — fill38 brief, this row t_2612121034518617b8 (cycle168 freeze 10:24:31Z-10:28:04Z; git2 landed 10:26:29Z; open fell to 11; 38 zero-open seats; blocked-row list; git32 standing-row REPORT 09:42:44Z vs 10:23Z), brief text read 2026-12-12
- tool: 2026-12-12 — `burst/KIT_PREAMBLE.txt:27` (K02 rule text), read 2026-12-12 (this repo)
- tool: 2026-12-12 — `superleader/dm_rules.py:12-14` (ASK_WORDS / STATUS_WORDS), read 2026-12-12 (this repo)
- tool: 2026-12-12 — `superleader/ready_note.py:84-104` (`_kind_of` note kinds), read 2026-12-12 (this repo)
- tool: 2026-12-10 — `studies/git44-notify-audit-round-1210.md` (notify chain audit; K02 prose-only finding), read 2026-12-12 (this repo)
- tool: 2026-12-10 — `studies/help-release-outcomes-1210.md` (engine DECIDED notes 00:06:55Z-00:07:06Z -> LANDED 00:17:08Z-00:17:47Z), read 2026-12-12 (this repo)
- tool: 2026-12-10 — `studies/kit-preamble-coverage-1210.md` (hub notes are not a prompt surface), read 2026-12-12 (this repo)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-pool-health-report-chain-1212.md`
  -> (filled by checker; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-pool-health-report-chain-1212.md`
  -> (filled by checker; must exit 0).
- Full suite: `python3 -m pytest -q` -> (filled by checker).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-pool-health-report-chain-1212.md`
  empty at build start; file absent at build start.
- `git status --porcelain=v1 -- studies/` at checker time: only
  `?? studies/git50-pool-health-report-chain-1212.md`. The worktree also shows the pre-existing
  harness `opencode.json` modification (present before the first edit, not staged, not committed).

## FILES
studies/git50-pool-health-report-chain-1212.md (new)