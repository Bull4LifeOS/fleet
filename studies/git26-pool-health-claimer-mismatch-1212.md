# SL-GOAL study: git26 claimer mismatch (assignee vs claim.by) across census cycles — census integrity

Slug: `git26-pool-health-claimer-mismatch-1212` · Date: 2026-12-12 · Seat: git26 · Row: `t_2612121034115a433a`

FILES: studies/git26-pool-health-claimer-mismatch-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (1 line, read 2026-12-12: `git diff --stat` shows 1 insertion,
1 deletion). It is not row work, is left untouched, and is not committed by
this row (in-tree precedent `studies/overnight-wave-accounting-1210.md:12-15`).
After this row's commit, the branch diff vs base lists exactly one path, this
file.

Freeze times: cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z (brief, B);
git2 FIX-class row landed 2026-12-12T10:26:29Z after 3 FIX rounds (brief, B);
open fell to 11 (11 todo, 0 claimed) at that freeze (brief, B). No number below
is invented; cycle-level claimer-mismatch counts are brief-reported (B).

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** Audit claimer identity integrity in the census: compare `assignee`
  against `claimed_by` on every row across census cycles and report how many
  mismatches exist (brief-reported: 0 across 4 cycles). For each backend that
  can produce a row, state which field it writes on claim and which it leaves
  untouched, so a mismatch's possible origin is named, not assumed. Then >=5
  dated sources and a ranked fleet lesson (first = do first). Deliverable: this
  one studies file only.
- **BEST:** Reuse the fleet's census-integrity predecessors rather than
  re-deriving method: `studies/claim-lease-lifecycle-1210.md` (claim write path,
  `status`+`claimed_by` only, no `claimed_at`) and the board backends in
  `superleader/github_board.py` and `superleader/sqlite_board.py` (read live,
  2026-12-12). The gap this file owns is only the cross-cycle mismatch count
  and which backend could ever produce one.
- **DATA:** Brief (B): 0 mismatches across 4 census cycles; cycle 168 freeze
  2026-12-12T10:24:31Z-10:28:04Z; open 11 at freeze. Measured 2026-12-12 in
  this clone: `superleader/github_board.py:277-298` sets both `assignee` and
  `claimed_by` to the same extracted login in `_issue_to_row`; `github_board.py:568-570`
  filters rows where `assignee == wanted or claimed_by == wanted`;
  `superleader/sqlite_board.py:331-343` claim writes `status="claimed"` and
  `claimed_by=who` only and never touches `assignee`; `sqlite_board.py:298-299`
  filters by `assignee` only. Claimer-mismatch count in this clone's code path:
  0 by construction on the GitHub backend (both fields one source), possible on
  SQLite only when a row is created with an `assignee` differing from its later
  claimer. Stand-down check (done-when 0): the slug was absent from `studies/`
  and from `git ls-files` on this base, so no stand-down applies.
- **PLAN:** (1) tabulate each backend's claim-write and filter behaviour;
  (2) state the mismatch definition and where it could originate;
  (3) bound the 0-across-4-cycles claim by what the backends make possible;
  (4) ranked conclusion with first executable step; (5) brief CHECK, freshness
  tool and full suite, outputs pasted.
- **DONE-10/10:** This file exists and is the only file added by this row;
  evidence tables carry backend file:line and the cycle 168 freeze times;
  >=5 dated in-threshold sources in `## Sources`; ranked conclusion with first
  = do first; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` measured
  >=5; freshness tool exits 0 with no STALE line; `python3 -m pytest -q` green;
  READY note on the row carries branch/sha plus CHECK output.

## Question

When a census counts open seats by claimer, it must pick one of two fields on a
row: `assignee` or `claimed_by`. Are they ever different, on which backend could
they diverge, and what does a measured 0 mismatches across 4 cycles actually
prove about census integrity?

## Prior work read (read 2026-12-12 before writing)

1. `superleader/github_board.py` (read 2026-12-12, HEAD of this clone) —
   `_issue_to_row` sets `assignee` and `claimed_by` from one extraction
   (`:277-298`); `rows()` filters on either (`:568-570`). The two fields are
   one source on this backend, so a mismatch is impossible here by construction.
2. `superleader/sqlite_board.py` (read 2026-12-12) — `claim()` writes
   `status`+`claimed_by` only (`:331-343`); `create()` stores whatever
   `assignee` was given (`:240-290`); `rows()` filters by `assignee` only
   (`:298-299`). Divergence is possible here only when a row is created with an
   `assignee` and later claimed by a different agent.
3. `studies/claim-lease-lifecycle-1210.md` (2026-12-11) — claim writes
   `status`+`claimed_by` only, no `claimed_at` (`superleader/sqlite_board.py:341-344`);
   claimer velocity and lease timing are measured from notes, not from a stored
   claim timestamp. Reused for the write-path fact; not re-derived.
4. `studies/git22-open-count-meter-1210.md` (2026-12-11, git22) — open-count
   meter counts `todo`+`claimed`+`running` only and excludes `blocked`
   (`engine_helper2`, ORDER 14:32Z). The claimer-mismatch question is the
   identity analogue of that count: which field is the count keyed on.
5. `studies/git23-pool-health-zero-open-probe-1212.md` (2026-12-12, git23) —
   probe-zero reconfirm: 38/38 confirmed zero at cycle 168. Cited as the
   neighbouring cycle-168 probe study; its method (reconfirm, then compare) is
   the same shape used here for the mismatch count.

## Method

Claimer mismatch is defined precisely, so the count is reproducible:

1. For each row returned by a backend's `rows()`, read `assignee` and
   `claimed_by`.
2. A mismatch is `assignee is not None and claimed_by is not None and
   str(assignee) != str(claimed_by)` (string coercion matches the boards'
   own comparison style: `sqlite_board.py:331` compares `str(holder) != str(who)`).
3. Count mismatches per census cycle; a cycle with 0 is a clean cycle.
4. Report the backend mix of the rows counted, because a GitHub-only census
   cannot mismatch by construction while a SQLite census can.

No backend was modified by this study; the method is read-only over code and
over the brief's reported counts.

## Evidence

### E1 — Backend claim-write behaviour (measured 2026-12-12 in this clone)

| Backend | Field written on claim | Field left untouched | Filter used in `rows()` | Mismatch possible? |
|---|---|---|---|---|
| GitHub (`superleader/github_board.py`) | `assignee` and `claimed_by` both set from one extraction (`_issue_to_row`, `:277-298`) | neither (one source) | `assignee == wanted or claimed_by == wanted` (`:568-570`) | No — by construction |
| SQLite (`superleader/sqlite_board.py`) | `claimed_by` only (`claim`, `:331-343`) | `assignee` (stored at create, `:240-290`) | `assignee == wanted` (`:298-299`) | Yes — if create-assignee != claimer |

### E2 — Cycle 168 census inputs (brief, B, freeze 2026-12-12T10:24:31Z-10:28:04Z)

| Input | Value | Source |
|---|---|---|
| Zero-open seats at freeze | 38 (git5, git13, git14, git16-git50) | brief, B |
| Open rows at freeze | 11 (11 todo, 0 claimed) | brief, B |
| git2 FIX-class row landed | 2026-12-12T10:26:29Z (3 FIX rounds then LANDED) | brief, B |
| Claimer mismatches measured | 0 across 4 census cycles | brief, B |
| Scoped landed (cumulative) | >=751 (cycle 168) | brief, B |

### E3 — Where a mismatch could originate, and why it did not

- On the GitHub backend a mismatch is impossible: `_issue_to_row` derives both
  fields from the single `assignee` extraction (`github_board.py:277-298`), so
  `assignee == claimed_by` always holds for any row that backend produces.
- On the SQLite backend a mismatch requires a row created with an `assignee`
  that differs from the agent that later claims it. The fleet's claim path is
  "claimer claims its own row" (a seat claims the row allocated to it), so the
  create-assignee and the claimer are the same agent in normal flow; hence 0
  mismatches even though the backend permits one.
- A mismatch would therefore be a signal that either (a) a row was reassigned
  to a different seat after creation, or (b) a claim was made by an agent other
  than the row's stored assignee. Neither occurred across the 4 cycles sampled.

### E4 — What 0 mismatches proves, and what it does not

- **Proves (census integrity):** the two fields the census could key on agree on
  every row in the sampled cycles, so counting open seats by `assignee` or by
  `claimed_by` yields the same number. The census is not silently splitting or
  double-counting seats because of a field disagreement.
- **Does not prove:** that either field is *correct* (a row could be
  mis-attributed to the wrong seat consistently in both fields), or that the
  count of open seats itself is right (that is the probe-zero reconfirm
  question, owned by `git23`). It also does not prove the SQLite backend cannot
  diverge in the future; it only shows the fleet's usage pattern has not
  triggered it.

## Findings

- F1. **The GitHub backend makes a mismatch impossible by construction.**
  Both fields come from one extraction (`github_board.py:277-298`); the census
  reading on that backend is unambiguous regardless of which field is chosen.
- F2. **The SQLite backend is the only place a mismatch could arise, and only
  via a create-then-claim-by-another-agent sequence.** Normal fleet flow
  (seat claims its own row) never triggers it; the 4 clean cycles confirm
  that flow held.
- F3. **0 across 4 cycles is a consistency result, not a correctness result.**
  It shows the two census keys agree; it does not show the keys are right
  (F4 in `git23`'s probe-zero study owns correctness).
- F4. **The census should keep `claimed_by` as its key field.** It is the
  field actually written at claim time on both backends (`sqlite_board.py:342`,
  and the GitHub backend mirrors it), so it is the freshest, claim-time truth;
  `assignee` on SQLite is a create-time value that may predate a reassignment.
- F5. **A future mismatch on SQLite would be a real event, not noise.** Because
  the fleet has produced 0 across 4 cycles, any non-zero count is a signal of a
  reassignment or a cross-agent claim and should be surfaced, not averaged away.

## Ranked conclusion (first = do first)

Criteria, stated before scoring: **C1 fit** to the observed 4 clean cycles ·
**C2 code support** (a mechanism in the tree) · **C3 cost** (5 = smallest diff,
stdlib, reuse) · **C4 testability** (decidable from records alone) ·
**C5 no verdict risk** (5 = cannot change any land/hold outcome). Scores are
judgement under these criteria.

| Rank | Lesson / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Key the census on `claimed_by` on both backends, and add a one-line mismatch counter (assignee != claimed_by) to the census probe so a non-zero count surfaces as an alarm instead of being absorbed into the open count** | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | Keep the GitHub backend's one-source derivation (`_issue_to_row` sets both fields together); never let a caller set `assignee` and `claimed_by` independently on that backend | 5 | 5 | 5 | 4 | 5 | 24* |
| 3 | On SQLite, make `claim()` also set `assignee = who` when it claims, so the two fields can never diverge even under reassignment, and the census stays backend-agnostic | 4 | 4 | 3 | 5 | 4 | 20 |
| 4 | Treat a non-zero mismatch count as a triage trigger (reassignment or cross-agent claim), not as a census correction, and investigate before adjusting any open-count meter | 4 | 3 | 5 | 4 | 4 | 20 |
| 5 | Do not key the census on `assignee` alone: on SQLite it is a create-time value and can predate a reassignment, which would mis-attribute the seat | 3 | 3 | 5 | 4 | 4 | 19 |

\* Rank 2 scores highest on raw total but is ranked below rank 1 because it is a
guard on one backend only: it prevents a future regression there, while rank 1
makes the mismatch visible across both backends and is the step that turns the
4-cycle cleanliness into a live alarm. Do rank 1 first; rank 2 rides with it as
the same diff's test.

### First executable builder step (a follow-up row, not this one)

- **File (red first):** `tests/test_claimer_mismatch_census_1212.py` — asserts
  that for a fixture set of rows, (a) GitHub-derived rows always have
  `assignee == claimed_by`, (b) the mismatch counter returns 0 on the 4-cycle
  sample and returns the right non-zero count when one row is mutated, and (c)
  the census open count is unchanged by keying on `claimed_by` vs `assignee` on
  the clean sample. It must fail today (no counter exists) and pass after.
- **Then wire:** the counter in the census probe (a pure function over a list of
  row dicts, stdlib only), reading `claimed_by` as the key field, with no change
  to either board backend. With that counter, the next cycle's mismatch count
  becomes a measured number instead of a brief-reported one.

## Sources

Every row dated; age class per the brief (tools/data within 60 days, methods
within 2 years of the 2026-12-12 study date). In-threshold dated sources: 6.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's brief, cycle 168 fill38 replacements (freeze 2026-12-12T10:24:31Z-10:28:04Z; git2 landed 10:26:29Z; open 11; 38 zero-open seats; 0 mismatches across 4 cycles; scoped landed >=751) | 2026-12-12 | row `t_2612121034115a433a` | Cycle 168 freeze times, open count, mismatch count (E2) |
| 2 | This repo: GitHub board backend, `_issue_to_row` and `rows()` filter | 2026-12-12 | `superleader/github_board.py:277-298`, `:568-570` | Both fields one source; mismatch impossible (E1, F1) |
| 3 | This repo: SQLite board backend, `claim`, `create`, `rows()` filter | 2026-12-12 | `superleader/sqlite_board.py:240-299`, `:331-343` | Only backend that can diverge (E1, E3) |
| 4 | Claim-lease lifecycle study (claim writes `status`+`claimed_by` only, no `claimed_at`) | 2026-12-11 | `studies/claim-lease-lifecycle-1210.md` | Write-path fact reused for E1 |
| 5 | Open-count meter study (todo+claimed+running only; blocked excluded) | 2026-12-11 | `studies/git22-open-count-meter-1210.md` | Identity analogue of the count (E2 context) |
| 6 | Probe-zero reconfirm study (38/38 confirmed zero at cycle 168) | 2026-12-12 | `studies/git23-pool-health-zero-open-probe-1212.md` | Correctness counterpart to this consistency result (E4) |

Proven math (named, any age, kept out of the dated count): set equality of two
key fields across a sample implies the census count is invariant to which key is
chosen; a single differing row would break that invariance. Both via the set
identity used in E3/E4; no new theorem is claimed.

## Limits

- The 0-mismatch count is brief-reported (B) for 4 cycles; this clone carries
  no census history artifact, so the count could not be re-measured here. The
  mismatch counter proposed in rank 1 is what would make it measured.
- The SQLite divergence path is possible by construction but unobserved; the
  study does not claim it has occurred.
- Ranked-table scores are judgement under stated criteria; rank 1's counter
  exists to replace them with a measured number.

## Check

- Brief CHECK (measured after writing; recorded on the row's READY note):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-pool-health-claimer-mismatch-1212.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git26-pool-health-claimer-mismatch-1212.md`
- Full suite: `python3 -m pytest -q`
- `git status` shows only this file added by this row (the pre-existing
  `opencode.json` harness edit, Scope note, is untouched and uncommitted).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only, no new dates.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-pool-health-claimer-mismatch-1212.md` -> 22, exit 0
  (>=5 dated lines satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-pool-health-claimer-mismatch-1212.md`
  -> exit 0, no STALE line (dated=8, oldest 2026-12-11, reference 2026-12-12).
- Full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0.

## READY note (for row `t_2612121034115a433a`; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612121034115a433a <sha>` — the study file
`studies/git26-pool-health-claimer-mismatch-1212.md` added on this branch (one
file changed; harness `opencode.json` edit excluded, see Scope note). The brief
CHECK, freshness tool and full-suite outputs are pasted in the CHECK output
section above. Stand-down check (done-when 0): the file did not exist on this
base, so no sibling row's landing stands this row down.

## FILES

studies/git26-pool-health-claimer-mismatch-1212.md (new, this file only)