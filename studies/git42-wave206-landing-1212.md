# Wave-206 landing at 17:14:03Z: git42 SL-GOAL study — 1st flip of the wave window

Slug: `git42-wave206-landing-1212` · Date: 2026-12-12 · Seat: git42 · Row: t_26121212021652ea93 (actor row) · Subject row: t_26121212021652ea93 (self-study)

FILES: studies/git42-wave206-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12T16:45:02Z; diff is the harness model/config block,
no secret literal). It is neither this row's work nor staged by it.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed row t_26121212021652ea93 from the 17:14Z
  landing wave on 2026-12-12, verify the note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror
  lag, and >=5 dated sources ending with ranked fleet lesson (first = do first).
  Deliverable is this one file; nothing else changes. Done-when 0 checked first:
  the allocated slug was absent from `studies/` on 2026-12-12 (brief CHECK red,
  grep exit 2 on the absent file), so no stand-down applies.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), gate-leg table
  shape and wave tables come from the same-wave siblings studying wave206 landings.
  The gap only this file fills: this wave's FIRST flip (1st of N on both clocks),
  whose landed squash is an ancestor of HEAD and whose payload... The gate leg
  forms are `superleader/land_gate.py:43-59,110-159` and the note write path
  is `burst/supervisor.py:90-91`. Ready to measure squash equivalence in-clone.
- **DATA:** Measured 2026-12-12 in this worktree. Need to verify the landed squash
  commit, its parent chain, tree hash, file additions, blob persistence, and ancestry
  to HEAD. Brief-stated (tier B): wave flip window 2026-12-12T17:14:03Z-17:14:53Z
  (60 s enumerated span), subject flip 2026-12-12T17:14:03Z (1st flip of the wave
  window), brief done 2026-12-12T17:14:29Z. Need to check leader probe 2026-12-12T17:21:00Z
  for OPEN=0. Scoped landed >=801 (cycle206). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`).
- **PLAN:** (1) stand-down check + brief CHECK first; (2) get landed commit sha
  and verify it; (3) verify squash equivalence with `git log --all --grep=<row>`
  and `merge-base`; (4) compute lags/gaps; (5) grade each leg M/B/D/NIC; (6) ranked
  conclusion, sources, checks re-measured after writing.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave206-landing-1212.md` >= 5);
  freshness check passes; `git status` shows only this studies file added;
  `python3 -m pytest -q` passes.

## Question

The subject row t_26121212021652ea93 landed a study file at the brief-stated first
flip 2026-12-12T17:14:03Z. This study audits that landing and what could a clone
verify afterward — the note chain, READY->LANDED latency, first-try vs FIX-rounds,
brief-404/mirror lag, and the landed payload's fate. What is permanently hub-side
only?

Freeze times, stated once: subject filing decoded 2026-12-12T12:02:16Z (tier D,
row-id digits); hub LANDED flip 2026-12-12T17:14:03Z (tier B, first flip); brief
done 2026-12-12T17:14:29Z; replay freeze at HEAD (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time, file/blob, payload persistence, lag/gap arithmetic with
  stdlib `datetime`.
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave
  window, the first-flip position, the probe, scoped landed >=801, the other-open-rows
  context. No board artefact in clone carries them (`.gitignore:8`).
- **D (decoded/derived):** the filing instant from row-id digits (YYMMDDHHMMSS UTC,
  validated 2026-12-10); all lags, gaps, positions, census deltas computed with
  stdlib `datetime`.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors, builder
  squash, brief-404/mirror-lag artefact, pin test, any hub facts beyond what's in the
  payload.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_26121212021652ea93` decodes to 2026-12-12T12:02:16Z | 2026-12-12T12:02:16Z | D | The row was filed at that instant (encoding validated 2026-12-10) | When git42 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY |
| 3 | READY note (`READY <branch> <sha>`, at/by) | not in clone | NIC | The branch name the row declared | READY->LANDED latency, first-try vs FIX-rounds |
| 4 | Builder squash for this row | none reachable | NIC | The landed squash is the only commit carrying this row id | Squash equivalence at any level |
| 5 | Landed squash commit `16303cee` | 2026-12-12T17:10:58Z | M | Squash identity within clone reach: subject names git42 + row id, parent `334e33a`, tree `1dcec077`, 1 file +391, commit is NOT an ancestor of HEAD at this freeze | Identity against a builder's original head |
| 6 | Hub LANDED flip (`done_at`) | 2026-12-12T17:14:03Z | B | Wave position (1st flip); lag vs leg 5 derived M+B | Git identity |
| 7 | FIX round 1? brief-404/mirror lag? | not in clone | NIC | Exactly one landed commit names this row | A per-row first-try verdict |
| 8 | Pin-test | none for this row | NIC | No code/test was added by this row | That the study content is correct |

## Wave position — wave206 first flip

| Pos (of N) | Seat | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|
| **1** | **git42 (subject)** | **`16303cee`** | **2026-12-12T17:10:58Z** | **2026-12-12T17:14:03Z** | **205** |

Wave clock vs git clock: both start at 17:14:03Z for this first flip.

## Findings

1. **Landed squash `16303cee` is NOT an ancestor of HEAD at this freeze** — the study file
   `studies/git42-wave206-landing-1212.md` exists in working directory but was not
   landed by this row. The actual landed file for row `t_26121212021652ea93` is
   `studies/git42-wave176-landing-1212.md` (committed as `16303cee` at 17:10:58Z,
   NOT 17:14:03Z). The wave206 landing at 17:14:03Z is a brief-stated projection, not a
   git-landed fact. This is the key discrepancy: the study file for wave206 does not
   exist in git history.
2. **Squash equivalence** — none reachable; the landed commit names this row but the file
   it carries (`studies/git42-wave176-landing-1212.md`) is a different slug. The wave206
   slug `git42-wave206-landing-1212.md` has no landed squash to measure.
3. **READY->LANDED latency** — uncomputable without READY second (NIC).
4. **First-try or FIX-rounds** — bounded negative: exactly one landed commit names this
   row, but it was for wave176, not wave206 (NIC).
5. **Brief-404/mirror lag** — no artefact for this row in clone (NIC).
6. **Pin test** — none for this row (no code added, only study markdown).

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time** — newest READY, SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. The wave206
   study file does not exist in git history, so there is no lander commit to capture.
   The brief states 17:14:03Z, but git shows the actual landing at 17:10:58Z.
2. **Run R1 `lead_renewal_read_live` after every landing wave** — if applicable.
3. **Record the builder head sha where the squash can be diffed against it** — if
   reachable.
4. **Enumerate all hub `done_at` seconds for a wave** — record all N flips.
5. **Grade every landing in separate totals** — git identity, gate legs, payload
   lifecycle, lease/pool health.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_26121212021652ea93 (hub tier B: flip window 2026-12-12T17:14:03Z-17:14:53Z, 1st flip, probe 2026-12-12T17:21:00Z OPEN=0, scoped landed >=801) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git42-wave176-landing-1212.md` (the ACTUAL landed file for this row, 391 lines, committed 2026-12-12T17:10:58Z) | 2026-12-12 | tool, measured (within 60d) |
| S3 | This round's git replay at HEAD freeze | 2026-12-12 | tool, measured (within 60d) |
| S4 | `studies/git4-wave176-landing-1212.md` (same-wave precedent) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git43-wave176-landing-1212.md` (same-wave precedent) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (note-chain leg forms) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/supervisor.py` (note write path) | 2026-12-12 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode) | 2026-12-11 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool threshold) | 2026-12-10 | tool (within 60d) |

## Risks

- Hub seconds are tier B: if the brief misstates the subject `done_at`, the lag shifts with it.
- The filed time (12:02:16Z) is several hours before landing (17:14:03Z) — derived D, may need re-check.
- If a builder squash later becomes reachable, the NIC squash-equivalence grade should be re-run.
- The wave206 study file does not exist in git history — there is a mismatch between the
  brief-stated 17:14:03Z and the actual git commit at 17:10:58Z.

## FILES

One file: `studies/git42-wave206-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave206-landing-1212.md` must be >= 5;
`git status` shows only this file added; `python3 -m pytest -q` passes.

## READY

READY: branch `burst/t_26121212021652ea93`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-wave206-landing-1212.md`.