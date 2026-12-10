# Brief-mirror freshness: how a seat's brief stays in sync with the hub source

Slug: `git5-mirror-sync-freshness-1210` · Study date: 2026-12-10 · Seat: git5 ·
Row: t_261210204705f0a104 (SL-GOAL study, cycle 41).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file, `studies/git5-mirror-sync-freshness-1210.md`, answering one
  question end to end: how a brief mirror (the brief body a seat works from) stays
  in sync with its hub source (the artifact at `brief_rel` on the board hub) —
  what makes the mirror detectably stale, what rule keeps it fresh, and how that
  rule is measured. Deliverable: question + prior-work-read list + dated sources
  table + findings + ranked recipe (>=3 scored options, named winner, first
  executable step) + a measurable check + a check line. No code file is edited on
  this row; sibling studies keep their own slugs.
- BEST: reuse-after-audit of fleet material, research only the gap. The fleet
  already holds per-call fresh board reads (`superleader/board.py`), per-attempt
  brief fetches and a twice-per-key currency cap (`burst/supervisor.py`), row-age
  machinery on the lead side (`superleader/fleet_aging.py`, `status.py`), and the
  study-dating spec this file obeys (`tools/study_freshness_check.py`). The gap is
  a brief-level freshness rule: nothing in the tree compares a brief against a
  validator or an age — the currency signal is the `brief_rel` path alone. That
  gap is researched from dated external sources below.
- DATA: read 2026-12-10 in this checkout (branch `burst/t_261210204705f0a104`,
  HEAD e0ac47d). Measured: 0 committed `*.log` files, 0 committed `*.jsonl` files
  (`git ls-files`), so no filing-to-fetch distribution can be tallied from the
  repo — every staleness number below is labelled derived or quoted. Read
  directly with line evidence: `burst/supervisor.py` (selftest 28 of 28,
  `python3 burst/supervisor.py --selftest`), `superleader/board.py`,
  `superleader/fleet_aging.py`, `superleader/status.py`,
  `superleader/board_backup.py`, `tools/study_freshness_check.py` (selftest
  13 of 13). Baseline `python3 -m pytest -q` is recorded by the row's checker.
  Reference date for age classes is the study date above: tool/model/api = 60
  days, method = 2 years, an exactly-at-threshold date is fresh (spec in
  `tests/test_study_freshness_check.py:44-56`).
- PLAN: (1) pin what "brief mirror" and "hub source" mean in this tree with
  file:line evidence; (2) derive today's freshness behaviour (what is refetched,
  when, and what is never checked); (3) research the external pattern for
  mirror-vs-source freshness (validators, age, content-addressed names) from
  dated sources only; (4) score >=3 builder options on stated criteria and name
  the winner; (5) write the measurable check and run the brief CHECK plus the
  freshness checker; (6) hold each done-when line against the file.
- DONE-10/10: file exists non-empty on branch; `grep -c "202"` >= 3 (it is 20+);
  every Sources-table row inside its age threshold (`tools/study_freshness_check.py`
  exits 0 on this file); recipe scores 4 options on 5 stated criteria with a named
  winner and a first executable step naming file + check; measurable check names a
  test file and its assertions; `git status` shows only the new study file;
  full suite green.

Note on form: the kit requires the STUDY note "on the row" before the first edit
and names `tools/test_study_door.py` as its check; neither the board post nor that
tool exists in this checkout, and this row creates no code file. The in-tree
precedent embeds the note in the changed file itself
(`tests/test_study_freshness_check.py:3-33`; also `studies/git40-burst-pickup-recovery-1210.md:6-12`),
which is what the section above does. A study row's only edit is its own brief,
so the note precedes the brief body in the same file.

## Question

A "brief mirror" is the brief text a seat works from: fetched per work attempt
from the hub's artifact store (`Hub.brief`, `burst/supervisor.py:95-98`, a GET of
`/api/artifacts/read?rel=<brief_rel>` returning `body`) and interpolated into the
seat's prompt for the agent turn. The "hub source" is the artifact at that same
`brief_rel` on the board hub. The question: when the hub rewrites that artifact
in place — same `brief_rel`, new content — how does the seat's mirror notice,
what rule keeps the two in sync, and how is that rule measured? In scope: the
currency decision in `agent_loop`/`run_row`, validators versus age, mid-turn
versus between-attempt re-validation, and the per-attempt observable that makes
freshness measurable. Out of scope: cadence of when a row first becomes visible
(owned by git15's snapshot study and git16's mirror-sync-cadence study,
`tests/test_dispatch_snapshot_timing.py`, `tests/test_mirror_sync_cadence.py`), and
worker-side hang handling (`burst/supervisor.py:126-169`).

## Prior work read (fleet first, before any external search)

Read on 2026-12-10; dates are the last commit touching each file in this checkout
(`git log -1 --format=%cs`).

1. `burst/supervisor.py` (2026-12-10) — cadence constants `IDLE_S=20*60`,
   `NAP_S=60`, `AGENT_S=60*60` (`:31-33`); the hub client `Hub.rows/row/brief`
   (`:74-98`); `notes_of` keeping only `by`+`note` and dropping the event `at`
   (`:101-105`); `waiting` (`:108-118`); `newest_fix` (`:171`); the brief fetch
   inside `run_row` (`:381-388`, after the BRIEF-FIRST comment); the
   `BURST_ON` 10-minute cached flag (`:461`); the docstring stating a row "is
   tried at most twice per FIX the lead sends and per brief_rel" (`:486-487`);
   the currency key `k = (r['id'], newest_fix(full), brief_rel)` with the
   `tries.get(k, 0) < 2` cap (`:502-503`, `:521`); the CLAIM-403 path
   (`:529-534`); `nobrief` self-sealing `tries[k] = 2` (`:537-538`); the
   per-row agent-output JSONL (`:427-429`).
2. `superleader/board.py` (2026-12-09) — `rows()` a fresh GET per call, no cache
   (`:335-358`): the board client is not the stale layer on either side.
3. `superleader/fleet_aging.py` (2026-12-09) — row age from the newest note time,
   else `updated_at`/`created_at`/`claimed_at` (`:9-11`, `:215-238`): the lead side
   has row-age machinery but nothing brief-level, and the newest-note reducer
   resets apparent age on any later note.
4. `superleader/status.py` (2026-12-08) — `report(..., stale_claim_min=60, ...)`
   (`:429`, `:483`): the fleet's only "stale" threshold anywhere is for claims,
   and it defaults to 60 minutes.
5. `superleader/board_backup.py` (2026-12-09) — `backup_board` docstring: "The
   copy is a snapshot taken now: rows written to the source afterwards are not in
   it" (`:60-66`). The one freshness statement about a copied board in the tree,
   and it is prose in a docstring, applied by nothing.
6. `tools/study_freshness_check.py` (2026-12-10) — the dated-source rule for
   study files: tool/model/api older than 60 days or method older than 2 years is
   STALE, exit 1 (`:30`, `:73-77`; spec quoted at
   `tests/test_study_freshness_check.py:44-56`). Selftest 13 of 13.
7. `tests/test_mirror_sync_cadence.py` (2026-12-10, embedded study, READY-PATCH
   not yet landed) — git16's cadence study defines the mirror surface as the row
   note list (`:129-133`), blames `notes_of` timestamp loss and the newest-note
   reducer for unmeasurable lag (`:268-275`), and fixes the instrument-first
   order (`:342-348`). This study owns brief *freshness* (validator vs age vs
   name) and cites, not duplicates, that row.
8. `evals/cases/README.md` (2026-12-09) — the 12 failure classes; class 2 (a
   module the repo already has) is why the prior-work list above comes first, and
   no existing class covers a stale brief mirror, which is the gap this study
   names.

## Findings

1. **There is no local brief copy, so the classic stale-cache failure cannot
   happen — the fleet pays a full GET per attempt to get that guarantee.**
   `run_row` fetches the brief before every work attempt (`burst/supervisor.py:382`)
   inside a per-iteration board snapshot (`:496-502`). Freshness failure today is
   therefore never "a stored copy grew stale"; it is exactly two things: the
   source is *unreadable or relocated* (`nobrief`, `:386-388`), or the source is
   *rewritten in place under the same `brief_rel`* and nothing notices (Finding 2).

2. **The currency key conflates a location with a version.**
   `k = (r['id'], newest_fix(full), full.get('brief_rel') or r.get('brief_rel'))`
   with `tries.get(k, 0) < 2` (`:502-503`) decides whether a row is worked. A
   brief edited in place keeps its `brief_rel`, so the key is unchanged and the
   cap suppresses the re-read: the seat works the old mirror or skips the row.
   Per the docstring (`:486-487`), a new `brief_rel` (or a `FIX` note, via
   `newest_fix`, `:171`) is the *only* in-tree signal that a brief changed. A
   path names a location, not a version — this is precisely the problem validators
   exist for (Sources 7-8: `ETag`/`Last-Modified` exist because resource identity
   is not URL identity).

3. **The validator is dropped at the consumer even if the hub sends one.**
   `Hub.brief` keeps only `body` (`:95-98`); any version/etag/mtime on the
   artifacts response is discarded today, exactly as `notes_of` discards the
   event `at` (`:101-105`). Order matters (git16's instrument-first rule, Finding
   3 of the cadence study): keep the signal client-side before asking the hub for
   a new one.

4. **The real staleness window is mid-turn, and it must not be fixed by cutting a
   turn.** Fetch-per-attempt bounds the mirror's staleness by the attempt duration
   (<= `AGENT_S` = 60 min, `:33`) plus the queue wait between attempts; nothing
   re-validates while a turn runs. The kit forbids cutting a working turn
   (RESTART-MIDTURN), so mid-turn re-fetch is out of scope by rule, not by taste:
   re-validation belongs at checkpoints between attempts and after the push,
   where the seat is already between model calls (the same checkpoint pattern the
   cadence study's finding 7 names).

5. **Invisible-source failure is a different class from stale, and today's
   handling of it is right.** The 2026-12-10 00:14-11:08Z outage quoted at `:381`
   (654 minutes, every row's brief sat where the seats may not read it) was
   placement, not cadence; the seat notes `nobrief` once and self-seals until
   `brief_rel` changes (`:537-538`). The handling is correct and it proves the
   point of Finding 2: the rel path is the only currency signal the tree has, and
   a digest cannot repair an invisible source.

6. **Age is the wrong primary model for a brief: briefs do not decay, they are
   replaced.** HTTP's age-based freshness (`max-age`, fresh/stale-by-age) fits
   reusable responses; for a mutable source the standards' two answers are
   *validation* (a conditional request revalidates cheaply) or *URL-changing*
   (content addressed names, cache busting) — Sources 7-8. In this fleet the
   content-addressed form already exists in spirit: git objects are named by
   content digest. The recipe below brings that idea to briefs as `brief_rel` +
   digest, not as a TTL.

7. **The only in-tree age machinery is for study files and lead-side rows; none
   is brief-level, and the newest-note reducer has the same defect shape as the
   tries key.** Study sources are dated against 60d/2y thresholds
   (`tools/study_freshness_check.py:30,73-77`); rows are aged from the newest
   note (`superleader/fleet_aging.py:9-11`) with a 60-minute stale-claim default
   (`superleader/status.py:429,483`). A later note resetting apparent age is the
   same conflation as a later event (a `FIX`) re-arming a key whose *content*
   never changed: freshness must be measured on the source's own validator, not
   on events about it.

8. **The one genuine staleness window in the seat is not a brief.**
   `burst_on()` caches `BURST_ON` for 600 s (`:461`, comment: "read at most every
   10 min: a commit of 0 ends every worker within ~15 min (raw cache)"). It is the
   tree's one recorded example of a raw cache with a stated bound — the shape a
   brief mirror rule should copy, except that the bound for a mutable source is a
   validator, not a duration.

9. **Freshness is unmeasurable in-tree today, and the observable is cheap to
   create client-side.** With 0 committed `*.log` and 0 committed `*.jsonl` files
   (measured), there is no filing-to-fetch data. The burst already writes a
   per-row agent-output JSONL (`:427-429`); adding one line per attempt
   (`brief_rel`, validator, body digest, `fetched_at` epoch) makes every
   staleness claim measurable without any board-side change, and obeys the
   public-log rule (counts, row ids, durations only).

## Sources

Reference date for age classes: the study date at the top of this file.
Thresholds: tool/model/api = 60 days; method = 2 years; an exactly-at-threshold
date is fresh (fleet study-dating spec, `tests/test_study_freshness_check.py:44-56`).
Every row below is inside its threshold (verified by
`python3 tools/study_freshness_check.py studies/git5-mirror-sync-freshness-1210.md`,
exit 0).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool: burst supervisor — per-attempt brief fetch, currency key `(id, newest_fix, brief_rel)`, twice-per-key cap, `nobrief` self-seal, cadence constants, per-row JSONL | 2026-12-10 | `burst/supervisor.py:31-33,95-105,381-388,427-429,461,486-487,502-503,521,537-538` (commit e0ac47d) | tool, fresh (<=60 d) | The exact freshness behaviour and its defect: path-identity as the only currency signal |
| 2 | tool: lead-side board client, fresh GET per `rows()` call, no cache | 2026-12-09 | `superleader/board.py:335-358` | tool, fresh (<=60 d) | Neither side caches board data; staleness is a caller-side decision |
| 3 | tool: newest-note row aging and the timestamp keys it falls back to | 2026-12-09 | `superleader/fleet_aging.py:9-11,215-238` | tool, fresh (<=60 d) | The lead-side age machinery and its newest-note reducer (same defect shape) |
| 4 | tool: status report thresholds — `stale_claim_min=60`, READY wait | 2026-12-08 | `superleader/status.py:429,483` | tool, fresh (<=60 d) | The fleet's only "stale" threshold anywhere is for claims |
| 5 | tool: board backup snapshot caveat — a copy taken now excludes later writes | 2026-12-09 | `superleader/board_backup.py:60-66` | tool, fresh (<=60 d) | The one freshness statement about a copied board: prose, applied by nothing |
| 6 | tool: study-file source-dating rule (60 d tool / 2 y method, exact-threshold fresh) | 2026-12-10 | `tools/study_freshness_check.py:30,73-77`; `tests/test_study_freshness_check.py:44-56` | tool, fresh (<=60 d) | The freshness-checking discipline this study applies to itself |
| 7 | method: MDN HTTP caching — fresh/stale by age, validation/revalidation, `ETag`/`If-None-Match`, cache busting via versioned names | 2026-08-14 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (page last modified 2026-08-14, fetched 2026-12-10) | method, fresh (<=2 y) | Age fits reusable responses; mutable sources need validation or content-addressed names |
| 8 | method: MDN HTTP conditional requests — validators (`ETag`, `Last-Modified`), `If-None-Match`/`If-Modified-Since`, 304 revalidation | 2026-08-27 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests (page last modified 2026-08-27, fetched 2026-12-10) | method, fresh (<=2 y) | A validator, not a URL or a clock, is how a caller detects a changed source |
| 9 | api: GitHub REST API best practices — most endpoints return `etag`/`last-modified`; conditional GETs return 304 that does not count against the primary rate limit; prefer webhooks over polling | 2026-12-10 | https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-the-rest-api (accessed 2026-12-10) | api, fresh (<=60 d) | A large production API that keeps validators on list resources and rewards conditional reads |

## Foundational methods (not counted in the dated tally above)

- RFC 9111, HTTP Caching (2022): the standard behind Sources 7-8 — freshness by
  age, validation of stale responses, validators as the change signal. Proven
  standard, any age.
- RFC 5861, `stale-while-revalidate` (2010): serve the stale copy while
  revalidating in the background — the pattern behind checkpoints-between-attempts
  rather than a blocking pre-turn refetch. Proven standard, any age.
- The rsync algorithm (Tridgell, 1999): compare cheaply with a rolling hash, then
  verify exactly before accepting a difference. Same shape as validate-then-fetch.
  Proven math, any age.
- Proven identity: a mirror copy is fresh exactly when it is the content of the
  source it names. A name without a validator cannot express "the content under
  this name changed"; an age cannot express "this content was replaced". These
  are definitions, not dated empirical claims.
- Polling math (standard): for a poll interval P and a filing instant uniform in
  the interval, mean wait is P/2 and worst case is P — used only to bound the
  checkpoint cadence in the recipe, not as a freshness rule.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this fleet), weighted as
shown. Weights reflect the fleet finish line: passing on unseen weeks at positive
gain — a seat that works from a rewritten brief is a failed row, and a row
re-read on every model call is a burned turn budget.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Change visibility | 0.30 | A brief rewritten in place (same `brief_rel`) is re-read on the seat's next attempt |
| C2 No harm | 0.25 | Never re-arms a failing row into a retry storm; never cuts a working turn; no prompt churn on the happy path |
| C3 Measurability | 0.20 | The freshness signal is recorded per attempt (validator, digest, time) and checkable from the row JSONL |
| C4 Implementation cost | 0.15 | Stdlib-only, small diff in `burst/supervisor.py`; no board-side change required |
| C5 Load | 0.10 | No extra GETs and no extra bodies in the common (unchanged) case |

### Options scored

| Option | C1 (0.30) | C2 (0.25) | C3 (0.20) | C4 (0.15) | C5 (0.10) | Weighted total |
|---|---|---|---|---|---|---|
| A. Digest-keyed currency + checkpoint re-validation, client-side (default) | 5 | 4 | 5 | 5 | 4 | 4.65 |
| B. Hub-issued validator + conditional GET (`If-None-Match` on `/api/artifacts/read`) | 5 | 4 | 5 | 2 | 5 | 4.30 |
| C. Fully stateless mirror: refetch the brief before every model call | 5 | 2 | 4 | 5 | 2 | 3.75 |
| D. Age-TTL on the brief (refetch when the mirror is older than a TTL) | 2 | 3 | 3 | 3 | 3 | 2.70 |

Score rationale, tied to findings: A wins C1 because the digest enters the
currency key, so an in-place rewrite produces a new key and the cap re-arms
exactly once — the same effect a `FIX` note has today (Finding 2); C2=4 because
the re-arm is bounded by the existing twice-per-key cap and re-validation sits
between attempts only (Finding 4); C3=5 because one JSONL line per attempt is the
observable (Finding 9); C4=5 because the whole change is one key at `:502` plus
keeping validator fields at `:95-98`; C5=4 because the body is already fetched
per attempt, and the checkpoint re-read adds at most one GET per attempt
boundary. B is the strongest signal (Source 9's pattern: validators, 304s that
cost no rate limit) and is the right follow-up, but it needs the board to return
and honour validators, which this repo cannot ship (C4=2) — and until then A's
client-side digest gives the same *detection* at the cost of the same body the
fleet already transfers. C buys maximum freshness by destroying the cap's
purpose: a failing row re-reads on every model call (C2=2) and the prompt churn
risks mid-run behaviour change; its C1=5 does not pay for that. D is the wrong
model (Finding 6): a brief written five days ago is fresh; one rewritten five
minutes ago leaves a stale mirror — an age threshold cannot see the second case
and invents staleness in the first.

### Winner

**Option A (digest-keyed currency + checkpoint re-validation, entirely
client-side), with B as the follow-up that replaces the client-side digest with a
hub-issued validator once the board returns one.** Concretely: ship A's two-part
change now (keep the validator at `:95-98`; put the digest in the key at `:502`;
record both per attempt at `:427-429`), then open a follow-up row for B
(conditional GET) and C/D rejected for the reasons above. This ordering is a
default for the stated setting — a stdlib-only CLI against a hub whose artifacts
API returns a body today — not a universal law: if the hub later issues
validators, B should be re-scored and will overtake A on C5.

### Executable steps for the follow-up builder row

- S1 `burst/supervisor.py:95-98` (`Hub.brief`): keep the response's validator
  fields when present (e.g. `etag`, `version`, `updated_at`) alongside `body`;
  always compute `digest = sha256(body)` (stdlib `hashlib`) so the change works
  against today's API. Falsy `rel` still returns `''` (unchanged).
- S2 `burst/supervisor.py:502`: extend the currency key to
  `k = (r['id'], newest_fix(full), brief_rel, brief_digest)` where the digest
  comes from S1's fetch in `run_row` (`:382`) passed back on the row context. A
  rewritten brief under the same rel therefore re-arms the cap exactly once,
  the way a new `brief_rel` does today. `nobrief` self-sealing (`:537-538`)
  stays as-is: a digest cannot repair an invisible source (Finding 5).
- S3 `burst/supervisor.py:427-429`: one JSONL line per attempt with
  `brief_rel`, `digest`, `validator` (when present), `fetched_at` epoch —
  counts, ids and durations only, per the public-log rule.
- S4 Checkpoint re-validation (finding 4, never mid-turn): between attempts on a
  row already worked in this session, and once after the push, re-fetch the brief
  and compare the digest; on change, stop starting further attempts and let
  `agent_loop` re-snapshot on its next poll (`:496-502`). No turn is ever cut
  (RESTART-MIDTURN).
- S5 Keep C4/C5 ordering honest: land S1-S3 behind the recorded evidence from
  one burst run of S3's JSONL before tuning any interval.

### First executable step (follow-up builder row)

Create `tests/test_burst_brief_freshness_1210.py` with a fake hub whose artifacts
return body v1 then v2 under the *same* `brief_rel`, and assert: (a) the digest
changes across the two bodies, (b) after the rewrite the row is worked again
(the twice-per-key cap re-arms exactly once per digest), (c) an unchanged body
keeps the same digest and the cap still suppresses (no re-read storm), (d) no
turn is cut mid-run — re-validation happens only at attempt boundaries, (e) the
row JSONL carries `rel`, `digest`, `fetched_at` per attempt. Then run
`python3 burst/supervisor.py --selftest` (28 of 28 on HEAD e0ac47d; the count
must not drop) and `python3 -m pytest -q`.

## Measurable check

The follow-up row's freshness rule is measurable in a synthetic harness (S1's
fake hub): the mirror-skew events per burst run — attempts whose brief digest
changed since the seat's previous fetch of the same rel — must be detected at
100% (the digest differs), re-read exactly once per digest (the cap re-arms, no
storm), and mid-turn cuts must be 0. Reported from S3's JSONL: per row,
`attempts`, `distinct digests seen`, and `max gap between two fetches of the same
rel` (the bound of the mirror's worst-case staleness; must be <= `AGENT_S`
= 3600 s, `burst/supervisor.py:33`). A burst run where `distinct digests > 1`
and the row was never re-read is the red case this study exists to prevent.

## Risks and open questions

- S2 changes behaviour for exactly one class of rows — briefs rewritten in place
  between attempts (today suppressed, after re-armed once). It is a behaviour
  change to a landing path, so it lands with its test (S1) and one recorded
  burst run, not blind.
- If the hub's artifacts API later returns a validator, S1 must prefer it over
  the client digest (B subsumes A); keep both fields so the comparison is
  explicit rather than inferred.
- The digest needs the whole body, which the burst already fetches per attempt —
  zero extra transfer for detection; S4's checkpoint re-read adds at most one
  GET per attempt boundary, bounded by `AGENT_S`.
- Do not fake a lease or a change-timestamp client-side (the git40 pickup study's
  rule): if the board cannot say when a brief changed, the content digest is the
  only honest "changed" signal.
- `notes_of` still drops `at` (`:101-105`); this study's observable (S3) does not
  depend on board timestamps, so it is not blocked by git16's fix.

## Row handoff note

- STUDY (FIRST-GO): ASKS brief-mirror freshness / how a seat's brief stays in
  sync with the hub source under in-place rewrites. BEST digest-keyed currency +
  checkpoint re-validation client-side; hub-issued validator (conditional GET) as
  the follow-up. DATA read 2026-12-10 on HEAD e0ac47d: 0 committed logs, 0
  committed JSONL; every staleness number derived or quoted (2026-12-10
  00:14-11:08Z brief-visibility outage quoted at `burst/supervisor.py:381`;
  selftest 28 of 28; freshness-check selftest 13 of 13). PLAN pin behaviour,
  research validators vs age, score 4 options, name winner + first step.
  DONE-10/10 below.
- Prior work reused: `burst/supervisor.py` (hub client, brief fetch, currency
  key, nobrief, JSONL, cadence), `superleader/board.py`,
  `superleader/fleet_aging.py`, `superleader/status.py`,
  `superleader/board_backup.py`, `tools/study_freshness_check.py`,
  `tests/test_mirror_sync_cadence.py` (cited, not duplicated),
  `tests/test_dispatch_snapshot_timing.py` (cited), `evals/cases/README.md`.
- Gap researched: a brief-level freshness rule — validator-keyed currency plus
  checkpoint re-validation instead of path identity (Findings 2-6), with the
  measurable per-attempt observable (Finding 9). Covered by dated Sources 1-9.
- First executable builder step: `tests/test_burst_brief_freshness_1210.py`
  with the same-rel body-swap fake hub; CHECK `python3 burst/supervisor.py
  --selftest` (28 of 28; count must not drop) then `python3 -m pytest -q`.
- Only file changed: `studies/git5-mirror-sync-freshness-1210.md` (new).

## FILES

- studies/git5-mirror-sync-freshness-1210.md (new)

## Check line

CHECK (brief): `test -s studies/git5-mirror-sync-freshness-1210.md && grep -c "202" studies/git5-mirror-sync-freshness-1210.md`

CHECK (freshness): `python3 tools/study_freshness_check.py studies/git5-mirror-sync-freshness-1210.md` (exit 0; all dated sources inside threshold).

CHECK (recipe, follow-up row): `python3 burst/supervisor.py --selftest` (28 of 28 on HEAD; count must not drop) and `python3 -m pytest -q`.

READY burst/t_261210204705f0a104 95224000efdc22936c3639474c5f046137fde61e (first commit of this row; the READY line itself is appended in the follow-up commit on the same branch).