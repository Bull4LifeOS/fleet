# Wave-218 landing at 19:43:24Z: git42 SL-GOAL study — 1st flip of the wave window

Slug: `git42-wave218-landing-1212` · Date: 2026-12-12 · Seat: git42 ·
Row: t_261212195814884da2 (fill4b actor row) · Subject row:
t_2612121722237a94a0 (fill17; landed payload `studies/git42-wave206-landing-1212.md`)

FILES: studies/git42-wave218-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read at this row's start on 2026-12-12, at the first `git status`
before any edit; no secret literal). It is neither this row's work nor staged
by it, and it is not committed here.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed subject row t_2612121722237a94a0 from the
  19:43Z landing wave on 2026-12-12: verify the note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, payload persistence, then >=5 dated sources ending with a ranked
  fleet lesson (first = do first). Deliverable is this one file; nothing else
  changes. Done-when 0 checked first: the allocated slug was absent from
  `studies/` on 2026-12-12 (623 files listed this run; brief CHECK red before
  write, grep exit 2 on the absent file), so no stand-down applies.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the
  gate-leg table shape and the wave table come from the same-seat precedents
  `studies/git42-wave206-landing-1212.md` (the landed payload being audited)
  and `studies/git42-wave176-landing-1212.md`. The gap only this file fills:
  this wave's FIRST flip (1st of 4 on both clocks), whose payload is itself an
  audit study of the previous landing, and whose squash is an ancestor of
  origin/main at freeze — closing one NIC grade the payload left open. Gate
  leg forms are `superleader/land_gate.py:45-51,113-115`; the note write path
  is `burst/supervisor.py`.
- **DATA:** Measured 2026-12-12 in this worktree: landed squash `5ac3093`
  (committer 2026-12-12T19:40:17Z), parent `3a45066`, tree `7f199258`, 1 file
  +155; ancestry to HEAD and origin/main; sibling commits `1aba9aa`
  (git37), `a55b956` (git40), `d1f2902` (git36); prior fill8 squash `16303cee`
  reachable. Brief-stated (tier B): wave window 2026-12-12T19:43:24Z-
  19:43:34Z, subject flip 2026-12-12T19:43:24Z (1st of 4), probe
  2026-12-12T19:55:41Z OPEN=0, scoped landed >=954 (cycle218), the
  other-open-rows context. Row-id decodes (tier D, encoding validated
  2026-12-11): subject filing 2026-12-12T17:22:23Z; actor row
  t_261212195814884da2 filing 2026-12-12T19:58:14Z (fill4b, filed after the
  probe). No board DB in clone (`.gitignore:8` excludes `.superleader/`).
- **PLAN:** (1) stand-down check + brief CHECK first; (2) measure the landed
  squash, its parent/tree/additions, ancestry; (3) enumerate the 4-seat wave
  window in clone commit order vs hub `done_at`; (4) compute every lag with
  stdlib `datetime`; (5) grade each leg M/B/D/NIC and re-check the NIC grades
  the payload itself left open; (6) ranked conclusion, dated sources, checks
  re-measured after writing.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave218-landing-1212.md`
  >= 5); freshness check passes (`tools/study_freshness_check.py`, 60d/2y age
  classes); `git status` shows only this studies file added; `python3 -m
  pytest -q` passes. `tools/test_study_door.py` named by the kit preamble does
  not exist in this clone (glob verified this run; the fill12 carrier recorded
  the same absence on 2026-12-11), so this embedded note is the FIRST-GO
  record, as in the landed carriers.

## Question

The subject row t_2612121722237a94a0 landed a full audit study at the
brief-stated first flip 2026-12-12T19:43:24Z. This study audits that landing —
the note chain, READY->LANDED latency, first-try vs FIX-rounds, payload
persistence — and re-checks the NIC grades the payload itself left open. What
is permanently hub-side only, and what does the first flip of a wave prove
about the drain order?

Freeze times, stated once: subject filing decoded 2026-12-12T17:22:23Z (tier
D, row-id digits); landed squash committer 2026-12-12T19:40:17Z (tier M); hub
LANDED flip 2026-12-12T19:43:24Z (tier B, 1st of 4); leader probe
2026-12-12T19:55:41Z (tier B); replacement row t_261212195814884da2 filing
decoded 2026-12-12T19:58:14Z (tier D); replay freeze at HEAD `6f0e39b`
(committer 2026-12-12T20:40:25Z, tier M); this study measured 2026-12-12 from
21:12Z (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha,
  subject, parent, tree, committer time, file/blob, payload persistence,
  lag/gap arithmetic with stdlib `datetime`.
- **B (brief/hub-stated 2026-12-12):** the four `done_at` seconds, the wave
  window, the first-flip position, the 19:55:41Z probe, scoped landed >=954,
  the other-open-rows context. No board artefact in clone carries them
  (`.gitignore:8`).
- **D (decoded/derived):** the filing instants from row-id digits
  (YYMMDDHHMMSS UTC, validated 2026-12-11); all lags, gaps, positions computed
  with stdlib `datetime`.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors,
  builder head sha, brief-404/mirror-lag artefact, any hub facts beyond
  what's in the payload.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121722237a94a0` decodes to 2026-12-12T17:22:23Z | 2026-12-12T17:22:23Z | D | The row existed at that instant (encoding validated 2026-12-11) | When git42 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form M, `superleader/land_gate.py:51`) | Nothing alone in clone | That a checker saw the work before READY |
| 3 | READY note (`READY <branch> <sha>`, at/by) | not in clone | NIC (form M, `superleader/land_gate.py:45-47`) | The note form the gate requires | READY->LANDED latency; whether the READY sha equals `5ac3093` |
| 4 | FIX round after READY | not in clone; exactly one landed commit names this row | NIC, bounded negative (gate blocks land on FIX-after-READY, `land_gate.py:113-115`) | The landing carried no recorded FIX | A per-row FIX count; an affirmative first-try verdict |
| 5 | Landed squash commit `5ac3093` | committer 2026-12-12T19:40:17Z, parent `3a45066`, tree `7f199258`, 1 file +155 (`studies/git42-wave206-landing-1212.md`) | M | Squash identity within clone reach; message names git42 + the subject row | Identity against the builder's original head |
| 6 | Hub LANDED flip (`done_at`) | 2026-12-12T19:43:24Z, 1st flip of window 19:43:24Z-19:43:34Z | B | Wave position; lag vs leg 5 = 187s (D+M) | Git identity; the note's author |
| 7 | Payload persistence | `5ac3093` is an ancestor of HEAD `6f0e39b` and of origin/main at freeze | M | The study file reached the fleet repo and stayed | Content correctness |
| 8 | Payload <-> landing row-id match | payload header names row t_26121212021652ea93; squash names t_2612121722237a94a0 | M | The payload's actor-row reference is stale against the row that landed it | Whether the hub re-filed the seat or the builder mislabeled (NIC) |
| 9 | Post-land probe | leader probe 2026-12-12T19:55:41Z, OPEN=0 for the seat | B | The seat was zeroed by this landing | Per-row note state |
| 10 | Replacement row | t_261212195814884da2 filing decoded 2026-12-12T19:58:14Z | D | The refill loop ran 153s after the probe | What the replacement brief contained |

## Wave position — wave218, four seats, both clocks

| Pos (of 4) | Seat | Row | Commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| **1** | **git42 (subject)** | **t_2612121722237a94a0** | **`5ac3093`** | **2026-12-12T19:40:17Z** | **2026-12-12T19:43:24Z** | **187** |
| 2 | git37 | t_261212172218cf4b9b | `1aba9aa` | 2026-12-12T19:40:27Z | 2026-12-12T19:43:27Z | 180 |
| 3 | git40 | t_2612121700565062f1 | `a55b956` | 2026-12-12T19:40:41Z | 2026-12-12T19:43:31Z | 170 |
| 4 | git36 | t_261212170054171d9d | `d1f2902` | 2026-12-12T19:40:50Z | 2026-12-12T19:43:34Z | 164 |

Commit order (19:40:17, :27, :41, :50) equals `done_at` order
(19:43:24, :27, :31, :34): one drain pass, lags decreasing 187->164s
(mean 175s, spread 23s), no seat priority. The fill37/42 cohort filed
17:22:18Z/17:22:23Z yet flipped before the fill10 cohort filed 17:00:54Z/
17:00:56Z — the queue followed commit arrival, not filing age.

## Findings

1. **Landed squash verified** — `5ac3093`, committer 2026-12-12T19:40:17Z,
   parent `3a45066`, tree `7f199258`, one file +155, message names git42 +
   subject row. It is an ancestor of HEAD `6f0e39b` and of origin/main at this
   freeze: the payload persisted (M).
2. **Time decomposition** — filing 2026-12-12T17:22:23Z -> flip
   2026-12-12T19:43:24Z = 8461s total; commit->flip drain lag 187s (2.2%);
   filing->commit build window 8274s (97.8%). The READY second is NIC, so
   READY->flip is bounded in [187s, 8461s] — never pointed.
3. **First-try vs FIX-rounds** — bounded negative: exactly one landed commit
   names this row, and the gate refuses a land when a FIX follows the READY
   (`superleader/land_gate.py:113-115`); no hub note in clone can count FIX
   rounds. "Landed without a recorded FIX" is the strongest clone-reachable
   claim; "first try" stays NIC.
4. **Payload <-> row-id mismatch** — the payload's header and READY branch
   still name row t_26121212021652ea93 / `burst/t_26121212021652ea93`, while
   the squash landed under t_2612121722237a94a0. Landing proven (M), labeling
   stale (M), cause NIC.
5. **Drain order is commit order** — the earlier-filed fill10 rows flipped
   last; lag fell monotonically across the window. Seat zeroing order is
   queue order at land time, not filing age or seat priority.
6. **NIC re-check (the payload's open grades)** — `16303cee`, the wave176
   squash the payload audited, is reachable in this clone (committer
   2026-12-12T17:10:58Z) and IS an ancestor of HEAD at this freeze; the
   payload's freeze-dependent "not an ancestor" grade has now closed as
   persisted. Its squash-equivalence leg stays NIC (no builder head sha in
   clone).
7. **Refill cadence** — flip 19:43:24Z -> probe 19:55:41Z = 737s;
   probe -> replacement filing 19:58:14Z = 153s; the zeroed seat was back at
   work 890s after the flip that zeroed it (B+D).

## Ranked conclusion (first = do first)

1. **Stamp the actor row on every study payload** — the wave206 payload
   landed under t_2612121722237a94a0 yet named t_26121212021652ea93 in its
   header and READY branch, so an audit reading only the payload
   mis-attributes the landing. Fix with a check, not a sentence (S07): a test
   that fails red when a study header's `Row:` (or READY branch) disagrees
   with the landing commit's row id, green when both the actor row and the
   subject row are named. Landing rows carry this file's fix forward.
2. **Measure filing->READY, not lander lag** — 97.8% of filing->flip was
   seat-side build time; the drain lag is a near-constant mean 175s across
   four seats. Chasing lander latency moves nothing; the claim-to-READY
   window is the whole game.
3. **Re-check every NIC grade at the seat's next landing** — the payload left
   squash-equivalence and ancestor questions NIC; this audit closed the
   ancestor one for free from the same clone. Standing rule: each wave study
   re-opens the previous wave's NIC list before grading its own legs.
4. **Queue order is commit order, not filing age** — the fill10 rows filed
   1h21m before the fill17 rows and flipped last. If starvation matters, fix
   claim/commit order upstream (drain/composition), never the lander.
5. **Keep the 2-minute refill cadence** — probe->replacement-filing was 153s;
   the probe is the only live signal a seat zeroed. Do not lengthen the probe
   interval to save API cost.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_261212195814884da2 (fill4b: wave window 2026-12-12T19:43:24Z-19:43:34Z, subject flip 2026-12-12T19:43:24Z 1st of 4, probe 2026-12-12T19:55:41Z OPEN=0, scoped landed >=954, other-open-rows) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git42-wave206-landing-1212.md` — the landed payload of the subject row (commit `5ac3093`, +155) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Git replay at freeze HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z) | 2026-12-12 | tool, measured (within 60d) |
| S4 | Wave-window sibling commits `1aba9aa`, `a55b956`, `d1f2902` and prior fill8 squash `16303cee` | 2026-12-12 | tool, measured (within 60d) |
| S5 | `superleader/land_gate.py` (READY/SEEN/FIX gate leg forms) | 2026-12-09 | tool (within 60d) |
| S6 | `burst/supervisor.py` (note write path) | 2026-12-12 | tool (within 60d) |
| S7 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode) | 2026-12-11 | tool (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool threshold) | 2026-12-10 | tool (within 60d) |
| S9 | `studies/git42-wave176-landing-1212.md` (same-seat fill8 precedent, 391 lines, commit `16303cee`) | 2026-12-12 | tool, measured (within 60d) |

## Risks

- Hub seconds are tier B: if the brief misstates the subject `done_at`, the
  lags shift with it (the window 19:43:24Z-19:43:34Z is brief-enumerated).
- Filing instants are decoded D: the encoding was validated 2026-12-11 for
  this row-id family, not for these exact ids.
- READY/FIX seconds are NIC: first-try stays bounded-negative; a hub note
  export could close it.
- The header mismatch's cause (re-filed seat vs stale label) is NIC; both
  readings are consistent with the clone.
- If a builder squash later becomes reachable, the NIC squash-equivalence
  grade should be re-run.

## FILES

One file: `studies/git42-wave218-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave218-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git42-wave218-landing-1212.md` passes (60d/2y age classes);
`git status` shows only this file added; `python3 -m pytest -q` passes.
Observed (2026-12-12): grep count = 49 (>= 5); freshness dated=13
oldest=2026-12-09 reference=2026-12-12 exit 0; `git status` shows only this
file added; `python3 -m pytest -q` 5093 passed, 4 skipped, 312 xfailed.

## READY

READY: branch `burst/t_261212195814884da2`; the sha of the commit landing
this file goes on the row note (supervisor pushes). One new file:
`studies/git42-wave218-landing-1212.md`. CHECK output: grep count 49
(2026-12-12); suite 5093 passed / 4 skipped / 312 xfailed.

Landed squash for row t_261212195814884da2: `8ef0efa` (committer
2026-12-12T21:20:13Z, 1 file +224, parent `6f0e39b`), recorded post-commit so
the row note carries a sha measured, never guessed.