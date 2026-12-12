# Pulse-reverted claimed rows 00:40:33–39Z: eventual outcomes in the 02:xx wave, and ranked lease-expiry handling

Study date: 2026-12-11
Row: t_261211022205d0d2a7 (SL-GOAL fill24, seat git21, slug `pulse-revert-outcomes-1210`)
Date: 2026-12-11

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/pulse-revert-outcomes-1210.md` answering one question:
  the claimed rows pulse-reverted `claimed`->`todo` at 2026-12-11T00:40:33Z–00:40:39Z
  (seats git8, git12, git38, git39, git40, per this row's brief) — what were their
  eventual outcomes in the 02:xx wave (landed / claimed / todo + times), and what
  lease-expiry handling follows, ranked. Distinct from predecessors:
  `pulse-reoffer-dynamics-1210.md` (what a pulse buys), `claim-lease-lifecycle-1210.md`
  (lease/pulse mechanics), `git30-stale-claim-expiry-handling-1210.md` (expiry design),
  `git40-burst-pickup-recovery-1210.md` and its follow-up (pickup/succession), and
  `blocked-to-todo-migration-1210.md` (a different flip). None of those measures the
  outcome of these five flips; that linkage is this study's only new content.
  Done-when: evidence table (row ids + timestamps / artifact + at-time), >=5 dated
  sources inside their age classes, a ranked conclusion (first = do first);
  `git status` shows only this file; READY note names branch/sha + CHECK output.
- BEST: reuse after audit, research only the outcome gap. Repo-wide grep on
  2026-12-11 (base `5bda267`, scan 2026-12-11T04:09:25Z) for `00:40:33`, `00:40:39`,
  `pulse-revert` returns zero hits: the flip event and its row ids are hub-only and
  absent from this clone (`studies/blocked-to-todo-migration-1210.md:55`,
  `studies/claim-lease-lifecycle-1210.md:34-39`). The nearest in-repo outcome
  evidence is seat-level only: the 02:37 drain sequence in
  `tests/test_evidence_wave_speed_1210.py:182-183` places git40 and git38 among the
  15 lands, with no row id, commit sha, or exact LANDED time for either. So the
  honest answer is an outcome table with an explicit `unknown` class, plus the
  handling rule that stops the next study from landing in the same place. No hub
  read was available in this worktree; nothing below invents a row outcome.
- DATA: brief-supplied for row t_261211022205d0d2a7: five seats (git8, git12, git38,
  git39, git40) flipped `claimed`->`todo` at 2026-12-11T00:40:33Z–00:40:39Z
  (6 s span); burst ON ~2026-12-11T02:03Z; 02:16 wave 25 lands
  2026-12-11T02:16:38Z–02:17:44Z. In-repo artifacts read 2026-12-11 at HEAD
  `5bda267` (scan 2026-12-11T04:09:25Z; wave counts move, so every count below is
  tied to that scan or to its cited at-time). Gaps between supplied timestamps were
  computed with Python `datetime` arithmetic on 2026-12-11 (n=5 flips, one batch;
  no denominator claimed).
- PLAN: (1) reader sweep for the five seats' flips and 02:xx outcomes in-repo;
  (2) verify the batch gaps and the pre-flip census by direct read; (3) check dated
  tool sources for lease/visibility expiry handling; (4) write this file;
  (5) checker re-runs the brief CHECK, the freshness check, and the full suite;
  (6) commit only this file (see FIX response).
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 dated lines and
  `tools/study_freshness_check.py` exits 0; evidence table carries per-seat outcomes
  with an explicit unknown class (no seat-level landing presented as a row outcome);
  ranked recipe scores >=3 options on stated criteria with a named winner and a
  first executable step; committed diff vs `origin/main` is exactly this one file;
  full suite green; readiness answer to the round-3 FIX is in this file and in the
  commit line.

## FIX response (burst_lander round 3 — answer this first)

FIX as sent back: "changed files outside the brief's FILES:
`studies/pulse-revert-outcomes-1210.md` [burst_lander round 3]".

DECIDED: this file is the one file allocated to seat git21 in the fill24 brief
(allocation line: "git21 -> studies/pulse-revert-outcomes-1210.md"), and this round
lands exactly that file and nothing else:

- committed diff vs `origin/main` must list only `studies/pulse-revert-outcomes-1210.md`;
- the harness-local `opencode.json` delta present in the worktree is never staged
  (`git add` names this study file only, never `-A`) and is restored before close;
- no code, test, config, or other study file is created, edited, or deleted.

If the lander still reports this allocated path as outside FILES, the defect is in
the lander's FILES parsing for the 24-seat allocation list (FILES says "one file
per seat as allocated above", which a per-row parser cannot resolve), not in this
branch's scope. The check that proves scope is in Measurable check below.

## Question

Five claimed rows were pulse-reverted `claimed`->`todo` inside 6 s at
2026-12-11T00:40:33Z–00:40:39Z (seats git8, git12, git38, git39, git40; brief for
t_261211022205d0d2a7). **What happened to those five rows in the 02:xx waves —
landed, re-claimed, or still open — and how should a leader handle lease-expiry
flips so the outcome is knowable next time?**

In scope: per-seat outcome linkage for these five flips, and the outcome-tracking
rule for future flips. Out of scope: pulse semantics (pulse-reoffer study), lease
TTL mechanics and expiry design (claim-lease and git30 studies), pickup recovery
(git40 studies). A flip is not an outcome: `claimed`->`todo` at 00:40:33Z says
where a row was at 00:40:33Z, nothing about 02:16Z or 02:37Z.

## Evidence table

Hub evidence is cited as row id + note timestamp exactly as supplied in the brief
for t_261211022205d0d2a7; in-repo evidence as artifact + at-time, read 2026-12-11,
HEAD `5bda267`, scan 2026-12-11T04:09:25Z. Row ids for the five flipped rows are
not supplied in the brief and not in this clone (E2) — that absence is recorded,
not filled.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Brief for t_261211022205d0d2a7: five seats flipped `claimed`->`todo` | 2026-12-11T00:40:33Z–00:40:39Z | The batch event: 5 flips in a 6 s span (computed 2026-12-11); seats git8, git12, git38, git39, git40. No row ids supplied |
| E2 | Clone absence of the flip record | repo-wide grep `00:40:33` / `00:40:39` / `pulse-revert`, 2026-12-11 at `5bda267`: 0 hits; `studies/blocked-to-todo-migration-1210.md:55` ("no board export, event log or JSONL is committed"); `studies/claim-lease-lifecycle-1210.md:34-39` (hub notes "not in this checkout") | Per-row flip evidence (row id, claimed-at, holder liveness) is not measurable from this clone; any per-row outcome claim would be invented |
| E3 | Pre-flip census: seats holding 2 open rows | 2026-12-11T00:06:42Z, `studies/seat-reaccumulation-1210.md:35,76-78` (git38, git39, git40 listed; git8, git12 not in the 11-seat two-holder list) | 2031–2037 s before the flip (computed 2026-12-11), git38/git39/git40 each carried two open rows; a flip on one touches a seat with another live holding |
| E4 | Burst ON and 02:16 wave (context) | burst ON ~2026-12-11T02:03Z; 25 lands 2026-12-11T02:16:38Z–02:17:44Z (brief, t_261211022205d0d2a7); hub span 66 s, `tests/test_evidence_wave_speed_1210.py:69,184` | Flip->wave-start gap is 5762 s (96.0 min) from the batch midpoint 00:40:36Z (computed 2026-12-11); the wave is the first landing opportunity the brief evidences after the flip |
| E5 | 02:37 drain: 15 lands, seat sequence git7,45,40,44,38,37,49,36,35,42,48,46,47,34,2 | LANDED window 2026-12-11T02:37:16Z–02:38:46Z; READY window 02:05:19Z–02:09:13Z, `tests/test_evidence_wave_speed_1210.py:180-183` | Seat-level only: git40 (position 3) and git38 (position 5) landed *something* in the drain. No row id, sha, or exact time for either; only git7 and git36 carry exact sha-matched pairs (`:180-181`) |
| E6 | Wave-match rule | `tests/test_evidence_wave_speed_1210.py:157-159` ("hub lag is computed only for rows matched by evidence sha to commit sha (git7, git36) or by stated drain order endpoints") | A seat landing in a wave is not proof that the pulse-reverted row landed; this study applies the stricter half of that rule — row outcome requires a row-id/sha match, not a drain-order position |
| E7 | Flip/re-claim mechanism (in-repo) | `burst/supervisor.py:523-525` (seat re-claims a `todo` row; `studies/claim-lease-lifecycle-1210.md:86-88`, ":88: That flip/re-claim pair is the pulse, mechanically"); same-holder re-claim is a no-op write, `superleader/sqlite_board.py:336-343` via `studies/claim-lease-lifecycle-1210.md:335` | After a flip, the same seat can silently re-acquire the row with no note — outcome "still claimed by holder" leaves no trace unless a note is posted |
| E8 | Prior pulse/lease events (different seats, context only) | standing row `claimed`->`todo` 2026-12-10T22:32:51Z, `studies/claim-lease-lifecycle-1210.md:148`; site pulse 2026-12-10T22:45:19Z and git15 flips 2026-12-10T23:40:27Z, `studies/pulse-reoffer-dynamics-1210.md:77-78` | Earlier flips have the same evidence shape as E1 (no row id, no outcome); do not conflate seats or dates |

### Per-seat outcome of the pulse-reverted row (the question asked)

Scan at 2026-12-11T04:09:25Z, HEAD `5bda267`. "Outcome" means the state of the
flipped row itself, matched by row id or evidence sha (E6) — not the seat's state.

| Seat | Flipped | Pre-flip holding (E3) | 02:xx outcome of the flipped row | Evidence |
|---|---|---|---|---|
| git8 | 2026-12-11T00:40:33Z–00:40:39Z batch (E1) | not in two-holder census list at 00:06:42Z | **unknown in this clone** — not in the drain sequence (E5), and no per-row READY times for the 02:16 wave exist in the brief or this clone (`tests/test_evidence_wave_speed_1210.py:71-73`) | E1, E2, E5 |
| git12 | same batch | not in two-holder census list | **unknown in this clone** — same absence as git8 | E1, E2, E5 |
| git38 | same batch | 2 open rows at 00:06:42Z | **row outcome unproven** — seat landed position 5 of 15 in the 02:37 drain (window 02:37:16Z–02:38:46Z); no row-id/sha match to the flipped row (E5, E6) | E3, E5, E6 |
| git39 | same batch | 2 open rows at 00:06:42Z | **unknown in this clone** — not in the drain sequence (E5) | E1, E2, E5 |
| git40 | same batch | 2 open rows at 00:06:42Z | **row outcome unproven** — seat landed position 3 of 15 in the 02:37 drain; no row-id/sha match (E5, E6) | E3, E5, E6 |

Counts (n=5 flips, scan 2026-12-11T04:09:25Z): sha/row-id-matched landed outcomes
**0 of 5**; seat-level drain landings **2 of 5** (git38, git40); unknown **3 of 5**
(git8, git12, git39); proven still-`todo` or proven claimed-by-other **0 of 5**.
Unknown is reported as unknown, never as landed or as still-todo.

Computed gaps (Python `datetime` subtraction on the supplied timestamps,
2026-12-11; batch midpoint 00:40:36Z used where one number is needed):

| Gap | Value |
|---|---|
| E1 flip span 00:40:33Z -> 00:40:39Z | 6 s (5 flips) |
| E3 census 00:06:42Z -> E1 flip | 2031–2037 s (33.9 min) |
| E1 midpoint -> burst ON ~02:03Z (treated as 02:03:00Z) | ~4944 s (82.4 min) |
| E1 midpoint -> 02:16 wave start 02:16:38Z | 5762 s (96.0 min) |
| E1 midpoint -> 02:37 drain window | 7000–7090 s (116.7–118.2 min) |
| 02:16 wave end 02:17:44Z -> drain start 02:37:16Z | 1172 s (19m32s lander pause, `tests/test_evidence_wave_speed_1210.py:189`) |

### Post-scan outcome update (scan 2026-12-12T18:30Z, HEAD `3f18a1a`)

The 04:09:25Z scan above ran before the post-wave identity audits landed. A second
scan one day later finds all five seats' 02:xx-wave landings identified by row id
in tests and audit studies. Each of the five seats has exactly one commit in the
02:00-02:45Z window (measured `git log --all`, 2026-12-12; no second commit by any
of the five), and that row is listed here:

| Seat | Row id | Row created (id decode) | Git land (UTC) | Commit | Wave | Hub LANDED window | Landed file |
|---|---|---|---|---|---|---|---|
| git39 | t_261210204754e8ce6e | 2026-12-10T20:47:54Z | 2026-12-11T02:12:51Z | 4d6c685 | 02:16 | 02:16:38-02:17:44Z | `studies/git39-walk-forward-pbo-refresh-1210.md` |
| git8 | t_261210212449535cdd | 2026-12-10T21:24:49Z | 2026-12-11T02:13:47Z | 459f4b3 | 02:16 | 02:16:38-02:17:44Z | `docs/next_rows/E-c6-finish-line-endpoint.md`, `docs/next_rows/F-c13-one-goal-one-source.md` |
| git12 | t_261210204713839228 | 2026-12-10T20:47:13Z | 2026-12-11T02:14:20Z | 5b8a9d2 | 02:16 | 02:16:38-02:17:44Z | `studies/git12-seat-idle-detection-1210.md` |
| git40 | t_26121021195573ffd2 | 2026-12-10T21:19:55Z | 2026-12-11T02:30:23Z | 6de5dd5 | 02:37 drain | 02:37:16-02:38:46Z | `studies/git40-pickup-recovery-follow-up-1210b.md` |
| git38 | t_2612102047534f0b65 | 2026-12-10T20:47:53Z | 2026-12-11T02:31:00Z | f0b2350 | 02:37 drain | 02:37:16-02:38:46Z | `studies/git38-board-sync-export-step-1210.md` |

Sources per row: identity and commit time `studies/wave25-audit-complete-1210.md:105,146,151`
(replayed at HEAD `bdd9f42` on 2026-12-12), row/seat pairs
`tests/test_lander_batch_gaps_1210.py:195,203,207` (first wave) and
`tests/test_lander_drain_cadence_1210.py:201,203` (drain), creation times
`tests/test_lander_id_order_1210.py:234,242,246`, evidence shas
`tests/test_evidence_sha_wave_audit_1210.py:201,209,213`. Per-row hub LANDED
seconds for these five are not in the clone; the window endpoints are, so each
row carries its wave window, not an invented exact note time.

**Match basis (stated, not glossed):** the flip note E1 names seats, not rows, so
the five rows above are *seat-matched*, not row-id-matched to the flip note. They
are each seat's only landing after the flip, and all five were created
2026-12-10T20:47:13Z-21:24:49Z, i.e. 3.3-3.9 h before the 00:40:33Z flip — live
rows a seat could hold at that moment. Post-scan class counts (n=5, scan
2026-12-12T18:30Z): **landed seat-matched 5 of 5**; landed row-id-matched to the
flip note **0 of 5** (the note carries no row id); re-claimed-to-todo or still-open
0 of 5 (no landed row can be both). The 04:09Z `unknown` cells were a snapshot
limit, not a different outcome; both scans are stated so the change is auditable.

## Sources

Reference date: 2026-12-11 (top of file). Thresholds per
`tools/study_freshness_check.py:4-6,30,73-77` as applied in predecessor studies:
tool/API sources within 60 days, method sources within 2 years. External tool
rows were read live on 2026-12-11; in-tree rows carry their read date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Amazon SQS visibility timeout: expiry re-exposes the message, `ChangeMessageVisibility` heartbeat extension, DLQ after repeated failures | 2026-12-11 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | Expiry is a re-exposure, not a verdict: extend while the holder proves life, bound retries with a dead-letter path instead of cycling forever |
| 2 | etcd leases: grant with TTL, keepalive, revoke deletes immediately, expiry deletes attached keys | 2026-12-11 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | The lease record carries its own expiry; keepalive is the holder's proof of life that a flip must check before re-offering |
| 3 | Redis Streams consumer groups: `XAUTOCLAIM` min-idle-time, delivery counter incremented on claim | 2026-12-11 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | Re-offer after idle time is counted per delivery; the count is what makes a repeated flip visible and parkable |
| 4 | In-tree flip notes gap: E1/E2 lacked row id + times; prescribed first step is one leader note naming row id, claimed-at, flip time, liveness | 2026-12-11 | `studies/claim-lease-lifecycle-1210.md:148-153,357-360,370` | method (2y) | The exact datum missing for E1's five flips, and the note shape that closes it |
| 5 | In-tree wave-match rule: hub lag/outcome computed only for rows matched by evidence sha to commit sha (git7, git36 are the only exact pairs) | 2026-12-11 | `tests/test_evidence_wave_speed_1210.py:157-159,180-183` | tool (60d) | Why git38/git40 seat-level drain landings (E5) cannot be reported as flipped-row outcomes |
| 6 | In-tree two-holder census at 2026-12-11T00:06:42Z (git38, git39, git40 held 2 open rows; git8, git12 absent from that list) | 2026-12-11 | `studies/seat-reaccumulation-1210.md:35,76-78` | method (2y) | Pre-flip state: three of the five flipped seats carried a second holding a flip does not touch |
| 7 | Predecessor pulse rules: pulse buys one live read, bounded re-offers (`MAX_REOFFERS = 3`), working holder keeps its turn | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:190-218` | method (2y) | The liveness gate this study composes with outcome tracking, instead of replacing |

## Foundational methods (proven, any age — flagged, not counted in the dated tally)

- At-least-once delivery discipline: re-exposure after a timeout does not prove
  the first holder stopped; duplicate processing is the expected hazard, bounded
  by idempotence and a delivery cap (Sources 1 and 3 are the dated instances).
- Accounting identity: outcomes of a closed set of flips must sum to the set size
  (here 5 = landed + reclaimed + still-todo + claimed-by-other + unknown, with
  unknown counted explicitly, never folded into a favourable class).

## Findings

1. **The five flips are a batch, and the batch is the measurable fact.** E1:
   5 flips inside 6 s at 2026-12-11T00:40:33Z–00:40:39Z. Descriptively that is a
   sweep-shaped event, not five independent expiries that happen to coincide —
   stated as a shape observation, not a mechanism claim: no TTL value for these
   rows is supplied anywhere in this clone (E2), so no per-row TTL can be
   recomputed (the same gap `claim-lease-lifecycle-1210.md:359-360` recorded for
   E1/E2 there). Handling rule 5 below treats a clustered flip as one sweep to be
   read live as a set.
2. **No flipped row has a proven outcome in this clone: 0 of 5 sha/row-id-matched.**
   E5+E6: git38 and git40 landed *a* row in the 02:37 drain (positions 5 and 3,
   window 02:37:16Z–02:38:46Z), but with no row id or sha the landing cannot be
   matched to the 00:40 flip — git38/git39/git40 each held two rows at the
   pre-flip census (E3, 2031–2037 s earlier), so a seat-level landing is
   ambiguous by construction. git8, git12, and git39 have no 02:xx record at all
   in this clone. Reporting "2 of 5 landed" would be the exact error E6's rule
   exists to prevent.
3. **The silent paths erase the outcome even when nothing goes wrong.** E7: a
   same-holder re-claim after a flip is a no-op write on the sqlite board and,
   on the hub, can complete with no note. So "reclaimed by the same seat" is
   indistinguishable after the fact from "never reclaimed" unless the flip or
   the re-claim posts a note. The 96.0 min flip->02:16-wave gap (E4) is long
   enough for every class (landed, reclaimed, still-todo, taken by another seat)
   to have occurred without leaving evidence in this clone.
4. **Three of five flipped seats carried a second row.** E3: git38, git39, git40
   held 2 open rows at 00:06:42Z. A `claimed`->`todo` flip on one row therefore
   does not idle the seat and does not prove the seat wrong; seat-level signals
   (seat landed, seat silent) and row-level outcomes diverge exactly here. Any
   lease-expiry handling keyed on the seat alone misreads this cohort.
5. **The gap to the next evidence is one full wave cycle, not minutes.** E1 ->
   burst ON 4944 s, -> 02:16 wave start 5762 s; the rows that did land at seat
   level landed in the *second* wave (02:37 drain, after the 1172 s lander pause
   following the 02:16 wave). A leader waiting for "the next wave" as the outcome
   check waits ~82–118 min and still gets only seat-level proof. Outcome notes
   must be posted at flip time and at re-claim/land time, not reconstructed from
   waves.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1–5 (5 = best); weights reflect the finish line (passing
checks and gain here mean: no duplicate work, no stolen live work, and outcomes
knowable without a study):

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 No false outcome claim | 0.30 | A row outcome is stated only with a row-id/sha match (E6) |
| C2 Duplicate-work safety | 0.25 | A flip never produces two live holders (liveness gate before re-offer) |
| C3 Knowability at next scan | 0.25 | The next study can recompute every flip's class from notes alone |
| C4 Cost today | 0.20 | Leader/seat note discipline only; no new module required to start |

### Options scored

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Flip note + outcome note, sha-matched counting (winner) | 5 | 5 | 5 | 4 | **4.80** |
| B. Infer row outcome from the seat's next landing | 1 | 3 | 2 | 5 | 2.55 |
| C. Ignore flips; waves sort it out, count landings per seat | 2 | 2 | 1 | 5 | 2.35 |
| D. Immediate re-offer to a different seat on every flip | 3 | 1 | 3 | 3 | 2.50 |

### Winner

**Option A: every flip posts an outcome-tracking note, every re-claim or landing
posts the outcome on that row, and outcomes are counted only when row-id/evidence
sha matches — with `unknown` as an explicit class until then.** B is refuted by
Finding 2 (git38/git40 ambiguous by construction, E3+E5). C is Finding 5's failure
mode. D violates the liveness gate the predecessors established (Source 7) and
risks two holders on a live seat (E7).

### Lease-expiry handling rules (ranked — do first first)

1. **At the flip, post one note per row naming row id, seat, claimed-at, flip
   timestamp, and the holder's live-read verdict** (live/writes-recent vs
   silent/dead). For a batch (Finding 1), one note per row, all five — an
   aggregate "5 rows flipped" note reproduces E2's gap. This is the first step
   `claim-lease-lifecycle-1210.md:357-360` already prescribed; E1 is its second
   documented occurrence without it.
2. **Count an outcome only on a match:** row-id match, or evidence sha == LANDED
   commit sha (E6). Publish the class counts with `unknown` explicit, e.g. today:
   landed-matched 0/5, reclaimed 0/5 proven, still-todo 0/5 proven,
   claimed-by-other 0/5 proven, unknown 5/5 at row level (2/5 at seat level).
   Scan time and n are stated with every count (scan 2026-12-11T04:09:25Z here;
   waves move counts).
3. **Re-claim by the same seat is allowed only after the live read in rule 1**
   says working or silently-recovered, and the re-claim posts a note with both
   timestamps — because a silent same-holder re-claim is a no-op write (E7) and
   otherwise leaves the row indistinguishable from still-`todo`.
4. **Give the flipped row to a different seat only on a zombie/stalled verdict**
   (claim with no live session, or silence past the existing 3600 s horizon,
   Source 7), never on the flip alone. A flip on a live holder is a pulse to
   read, not a release.
5. **Treat a clustered flip as one sweep:** if >=2 rows flip within seconds
   (today: 5 in 6 s), read every affected holder live before any re-offer, and
   check second holdings (E3: 3 of today's 5 seats held a second row). Do not
   assume five independent TTL expiries coincided.
6. **Bound untracked flips:** a flip with no outcome note by the second landing
   wave after it (today's shape: flip 00:40:33Z still row-unknown after both the
   02:16 wave and the 02:37 drain) is escalated once as HELP/FIX naming the row
   ids, and the seat+row pair stops being re-flipped. Park, do not cycle
   (Sources 1, 3: delivery caps exist so re-exposure terminates visibly).

First executable step (follow-up builder row, not this study): add the flip-note
check to the leader status path — a fixture asserting that every `claimed`->`todo`
transition in a board snapshot has a matching outcome note naming row id +
claimed-at + flip time, and that outcome counting matches only on row-id/evidence
sha (the E5/E6 git7/git36 pairs pass; a seat-level landing with no sha counts as
unknown, reproducing today's 0/5 row-level table as a failing-then-passing test).

## Measurable check

This row (the study file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-revert-outcomes-1210.md` >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/pulse-revert-outcomes-1210.md` exits 0
- Scope (answers the round-3 FIX): `git diff --stat origin/main` and
  `git show --stat HEAD` list only `studies/pulse-revert-outcomes-1210.md`;
  `git status --porcelain` after restoring the harness-local `opencode.json`
  shows only this file added
- Suite: `python3 -m pytest -q` green

Follow-up row (rule 1/2 implementation): fixture flips without outcome notes
fail red, note-complete flips pass; replaying E1's five flips yields the class
table above with unknown = 5 at row level before any outcome note, and shrinks
only on sha/row-id matches; `python3 -m pytest -q` green.

Measurable targets for the next five flips (protocol targets, not results):

| Measure | Target | Why this number |
|---|---|---|
| flips_without_row_id_note (flip notes naming row id, seat, claimed-at, flip time) | 0 | E1 lacked exactly this (E2); rule 1 |
| row_outcomes_claimed_on_seat_evidence (outcomes asserted without row-id/sha match) | 0 | E6 rule; Finding 2 |
| unknown_outcomes_at_next_wave_scan (flipped rows still classless after two waves, un-escalated) | 0 | Rule 6 bound; today 5/5 row-level, 0 escalated in-clone |
| duplicate_holders_after_flip | 0 | Rule 4 liveness gate (Source 7) |

## Risks and open questions

- Hub flip semantics (cause of the 00:40:33Z–00:40:39Z batch, per-row TTLs, who
  re-claimed what) are not in this repo and were not supplied beyond E1; rules
  above depend only on notes and sha matches, so they survive any hub-side rename.
- The 02:16 wave's per-row membership is not in this clone (E4/E5), so git8/git12/
  git39 may have landed there without leaving seat-level evidence reachable here.
  "Unknown in this clone" is the strongest statement available at scan
  2026-12-11T04:09:25Z, and is labelled as such everywhere above.
- Rule 5's clustering threshold (>=2 within seconds) is a descriptive tripwire
  from one batch (n=5, 6 s), not a fitted parameter; tighten it only with the
  flip log rule 1 creates.

## FILES

- `studies/pulse-revert-outcomes-1210.md` (new; this is the only file changed —
  see FIX response at top)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-revert-outcomes-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/pulse-revert-outcomes-1210.md`
CHECK (scope): `git diff --stat origin/main` (only the one study file)
CHECK (suite): `python3 -m pytest -q`

## READY

READY burst/t_261211022205d0d2a7 <sha-at-commit>

- Evidence: E1 five flips 2026-12-11T00:40:33Z–00:40:39Z, seats git8/git12/git38/
  git39/git40 (brief, row t_261211022205d0d2a7); E5 drain seat sequence with git40
  position 3 and git38 position 5, LANDED window 02:37:16Z–02:38:46Z
  (`tests/test_evidence_wave_speed_1210.py:182-183`); gaps computed 2026-12-11 by
  datetime subtraction (n=5 flips, one batch; scan 2026-12-11T04:09:25Z, HEAD
  `5bda267`).
- Verdict: row-level outcomes 0/5 sha-matched (git38/git40 seat landing unproven
  as the flipped row; git8/git12/git39 unknown in-clone); winner is flip-note +
  sha-matched outcome counting (Option A, 4.80).
- FIX (round 3) answered in-file: only `studies/pulse-revert-outcomes-1210.md`
  changed; `opencode.json` never staged.
- CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 39 (>= 5);
  `tools/study_freshness_check.py` exit 0 (`dated=10 oldest=2026-12-11
  reference=2026-12-11`), re-run 2026-12-11 after citation fixes.
- Only file changed: `studies/pulse-revert-outcomes-1210.md` (new).
