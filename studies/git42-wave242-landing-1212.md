# Wave-242 landing at 00:42:26Z: git42 SL-GOAL study — the fill10 payload that zeroed its seat

Slug: `git42-wave242-landing-1212` · Date: 2026-12-13 · Seat: git42 ·
Row: t_261213004956b676e5 (fill2e actor row) · Subject row:
t_2612122146425ec989 (fill10; landed payload `studies/git42-wave228-landing-1212.md`)

FILES: studies/git42-wave242-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read at this row's start on 2026-12-13, at the first `git status`
before any edit; no secret literal). It is neither this row's work nor staged
by it, and it is not committed here.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed subject row t_2612122146425ec989 from the
  cycle242 todo-READY sweep (done 2026-12-13T00:42:26Z): verify the note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources ending with a ranked fleet lesson (first =
  do first). Deliverable is this one file; nothing else changes. Done-when 0
  checked first: the allocated slug was absent from `studies/` on 2026-12-13
  (`git log --all --oneline -- studies/git42-wave242-landing-1212.md` = 0 lines;
  brief CHECK red before write, grep exit 2 on the absent file), so no
  stand-down applies.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the
  evidence-table shape and the cohort table come from the same-seat precedents
  `studies/git42-wave218-landing-1212.md` and `studies/git42-wave206-landing-1212.md`,
  and the gold-standard sibling `studies/git15-wave230-landing-1212.md`. The gap
  only this file fills: this wave's subject payload is itself an audit study
  (`git42-wave228`) that landed carrying unverified placeholder legs ("need to
  find in git", "need to verify") — closing those open legs post-hoc from the
  clone, and measuring the 2-seat cycle242 sweep (git15+git42) against the
  30-minute READY-wait look threshold. Gate-leg forms are
  `superleader/land_gate.py:45-51,110-119`; the SEEN->READY write path is
  `burst/supervisor.py:530-538`.
- **DATA:** Measured 2026-12-13 in this worktree: landed squash `7018b61`
  (committer 2026-12-13T00:40:20Z), parent `196ca49` (the git15 sibling squash
  itself), tree `d340166f`, 1 file +101; sibling squash `196ca49` (committer
  2026-12-13T00:40:15Z, tree `86d857ac`, 1 file +503); exactly 1 commit in
  `--all` names the subject row; `7018b61` ancestor of HEAD `515968e` and of
  origin/main at freeze; READY sha `4c671965d222` is not an object in this clone
  (`git cat-file` fails) — the squash divergence, not a defect. Brief-stated
  (tier B): git42 SEEN+READY in todo 2026-12-13T00:30:20Z sha `4c671965d222`,
  done 2026-12-13T00:42:26Z; git15 READY 2026-12-13T00:28:06Z sha
  `504fe254a04e`, done 2026-12-13T00:42:19Z; leader probes 2026-12-13T00:45:30Z
  and 2026-12-13T00:47:37Z identical OPEN=0 each; scoped landed >=1048
  (cycle242). Row-id decodes (tier D): subject filing 2026-12-12T21:46:42Z;
  git15 filing 2026-12-12T22:05:10Z; actor row t_261213004956b676e5 filing
  2026-12-13T00:49:56Z. No board DB in clone (`.gitignore:8` excludes
  `.superleader/`).
- **PLAN:** (1) stand-down check + brief CHECK first (red recorded); (2) measure
  the landed squash + git15 sibling, ancestry, commit-name count; (3) compute
  every lag with stdlib `datetime`; (4) grade each leg M/B/D/NIC and re-check
  the payload's own open legs; (5) ranked conclusion, dated sources, checks
  re-measured after writing.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave242-landing-1212.md`
  >= 5); freshness check passes (`tools/study_freshness_check.py`, 60d/2y age
  classes); `git status` shows only this studies file added; `python3 -m
  pytest -q` passes. `tools/test_study_door.py` named by the kit preamble does
  not exist in this clone (glob verified this run), so this embedded note is
  the FIRST-GO record, as in the landed carriers.

## Question

The subject row t_2612122146425ec989 landed its audit study
(`studies/git42-wave228-landing-1212.md`) in the cycle242 sweep at the
brief-stated flip 2026-12-13T00:42:26Z, zeroing the git42 seat (probes
2026-12-13T00:45:30Z + 00:47:37Z OPEN=0). This study audits that landing — the
note chain, READY->LANDED latency, first-try vs FIX-rounds, payload
persistence — and closes the unverified legs the payload itself carried into
main. What is permanently hub-side only, and what does a 2-seat sweep prove
about READY waits?

Freeze times, stated once: subject filing decoded 2026-12-12T21:46:42Z (tier
D, row-id digits); SEEN+READY in todo 2026-12-13T00:30:20Z (tier B, sha
`4c671965d222`); landed squash committer 2026-12-13T00:40:20Z (tier M); hub
LANDED flip 2026-12-13T00:42:26Z (tier B); leader probes 2026-12-13T00:45:30Z
and 2026-12-13T00:47:37Z (tier B); actor row t_261213004956b676e5 filing
decoded 2026-12-13T00:49:56Z (tier D); replay freeze at HEAD `515968e`
(committer 2026-12-13T01:10:19Z, tier M); this study measured 2026-12-13 from
01:19Z (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-13):** every commit sha,
  subject, parent, tree, committer time, file stat, payload persistence,
  commit-name counts, lag arithmetic with stdlib `datetime`.
- **B (brief/hub-stated 2026-12-13):** the two `done_at` seconds, the todo
  READY seconds + shas, the two probes, scoped landed >=1048, the
  other-open-rows context. No board artefact in clone carries them
  (`.gitignore:8`).
- **D (decoded/derived):** the filing instants from row-id digits
  (YYMMDDHHMMSS UTC, validated 2026-12-11); all lags, gaps, percentages
  computed with stdlib `datetime`.
- **NIC (not in clone):** per-note claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE/
  SEEN seconds and authors, the SEEN pytest tail line, any FIX note, the hub
  LANDED note's sha/at. Interior legs are bounded, never pointed.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612122146425ec989` decodes to 2026-12-12T21:46:42Z | 2026-12-12T21:46:42Z | D | The row existed at that instant (encoding validated 2026-12-11) | When git42 claimed it |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | seconds not in clone | NIC (forms M, `burst/supervisor.py:469-476,530-538`) | Nothing alone in clone | Brief-mirror lag for this row |
| 3 | SEEN note (`SEEN: pytest on the branch: <tail>`) | in todo with READY 2026-12-13T00:30:20Z; tail line not in clone | B (form M, `superleader/land_gate.py:50-51`) | A checker saw green pytest before READY (supervisor writes SEEN only on `trc == 0`) | The pytest pass count for that branch head |
| 4 | READY note (`READY <branch> <sha>`, at/by) | 2026-12-13T00:30:20Z, sha `4c671965d222` | B (form M, `land_gate.py:45-47`) | READY->squash = 600s, READY->done = 726s (D on B) | By whom; whether sha equals any clone object (it does not — leg 6) |
| 5 | FIX round after READY | not in clone; exactly 1 landed commit names this row in `--all` | NIC, bounded negative (gate blocks land on FIX-after-READY, `land_gate.py:110-119`) | The landing carried no recorded FIX | A per-row FIX count; an affirmative first-try verdict |
| 6 | Landed squash commit `7018b61` | committer 2026-12-13T00:40:20Z, parent `196ca49`, tree `d340166f`, 1 file +101 (`studies/git42-wave228-landing-1212.md`) | M | Squash identity within clone reach; message names git42 + subject row `[fill10]` | Identity against the builder's original head `4c671965d222` (absent object, expected on squash path) |
| 7 | Hub LANDED flip (`done_at`) | 2026-12-13T00:42:26Z, 2nd of 2 in this sweep | B | Wave position; squash->done lag = 126s (D+M) | Git identity; the note's author |
| 8 | Payload persistence | `7018b61` ancestor of HEAD `515968e` and of origin/main at freeze | M | The study file reached the fleet repo and stayed | Content correctness (see Findings 4) |
| 9 | Payload's own open legs re-check | payload E4 "need to find in git" / E6 "need to verify" (2026-12-12) | M | Both legs now close: squash found (leg 6), commit-name count = 1 (leg 5) | Why the payload landed with them open |
| 10 | Post-land probes | 2026-12-13T00:45:30Z and 00:47:37Z, OPEN=0 each for the seat | B | The seat was zeroed and stayed zeroed across both probes | Per-row note state |
| 11 | Replacement row | t_261213004956b676e5 filing decoded 2026-12-13T00:49:56Z | D | Refill filed 450s after the flip, 139s after probe 2 | What the replacement brief contained beyond this file's brief |

## Cohort — cycle242 sweep, two seats, both clocks

| Pos (of 2) | Seat | Row | Squash | Git committer (M) | Hub `done_at` (B) | Squash->done (s) | READY->done (s) |
|---|---|---|---|---|---|---|---|
| 1 | git15 | t_261212220510c9e559 | `196ca49` | 2026-12-13T00:40:15Z | 2026-12-13T00:42:19Z | 124 | 853 |
| 2 | **git42 (subject)** | **t_2612122146425ec989** | **`7018b61`** | **2026-12-13T00:40:20Z** | **2026-12-13T00:42:26Z** | **126** | **726** |

`7018b61`'s parent is `196ca49` itself: the two squashes are consecutive on
main, committer gap 5s, `done_at` gap 7s, order preserved on both clocks.
Squash->done lags 124s -> 126s are near-constant (spread 2s, n=2) — the
lander-side tail, not a per-seat trait. READY seconds differ by 134s
(00:28:06Z vs 00:30:20Z) yet both waits ended in the same pass: the wait was
ended by the wave, not by per-row service.

## Findings

1. **Landed squash verified** — `7018b61`, committer 2026-12-13T00:40:20Z,
   parent `196ca49`, tree `d340166f`, one file +101, message names git42 +
   subject row. Ancestor of HEAD `515968e` and origin/main at freeze: the
   payload persisted (M).
2. **Time decomposition** — filing 2026-12-12T21:46:42Z -> done
   2026-12-13T00:42:26Z = 10544s total; filing->READY 9818s (93.1%),
   READY->squash 600s (5.7%), squash->done 126s (1.2%). The git15 sibling
   decomposes the same way (9429s total; 8576s / 729s / 124s). Seat-side build
   time is the whole interval; the lander tail is two orders smaller.
3. **First-try vs FIX-rounds** — bounded negative: exactly one landed commit
   names this row, and the gate refuses a land when a FIX follows the READY
   (`superleader/land_gate.py:110-119`). "Landed without a recorded FIX" is
   the strongest clone-reachable claim; "first try" stays NIC.
4. **Payload landed with open legs** — the wave228 payload carried "need to
   find in git" (E4) and "need to verify" (E6) placeholders into main on
   2026-12-12. Both legs close from this clone now (legs 6 and 5 above), but
   the placeholder text itself persisted: landing proves bytes, not verified
   content. A checker grep for unresolved placeholders before READY would
   have caught it (S07: build the check, red then green).
5. **READY waits under the look threshold** — READY->done 726s (git42) and
   853s (git15), both well under the 30-minute READY-age "look, not alarm"
   threshold (`studies/ready-to-landed-latency-1210.md`, 2026-12-10). No ping
   or re-push was warranted at any point in this sweep.
6. **Refill cadence** — flip 00:42:26Z -> probe 1 00:45:30Z = 184s; probe 1 ->
   probe 2 = 127s (identical OPEN=0); probe 2 -> replacement filing
   00:49:56Z = 139s. The zeroed seat was back at work 450s after the flip
   that zeroed it (B+D) — the zero-recovery loop is fast because the probe,
   not seat state, is the trigger.
7. **READY sha != landed sha, normal** — READY sha `4c671965d222` (B) is not
   an object in this clone; the landing squash is `7018b61` (M). On the
   squash path the rewritten commit carries the change under a new sha by
   construction (`studies/done-taxonomy-1210.md`, 2026-12-11): join on row
   id, never demand sha equality.

## Ranked conclusion (first = do first)

1. **Keep the probe->refill cadence; do not lengthen the probe interval** —
   measured 139s probe-to-filing and 450s flip-to-replacement on
   2026-12-13. The probe is the only live signal that a seat zeroed; saving
   API cost by probing less directly lengthens zero seats.
2. **Judge READY waits on the wave clock, not the stopwatch** — both seats
   waited 726s/853s READY->done and landed in one pass 5s apart on the git
   clock. Under the 30-minute look threshold (2026-12-10 latency study) the
   correct action is confirm-no-FIX-then-wait, never ping or re-push.
3. **Measure filing->READY for seat improvement, not squash->done** — 93.1% /
   91.0% of filing->done was pre-READY build time on 2026-12-13; the
   squash->done tail was 124s/126s, near-constant across both seats.
   Chasing lander latency moves ~1% of the interval.
4. **Gate study payloads on unresolved placeholders before READY** — the
   landed wave228 payload carried "need to verify" legs into main (M,
   2026-12-13). One checker grep (`need to|TODO-verify` in the payload,
   red-then-green test per S07) beats post-hoc audits closing legs a wave
   later.
5. **Join LANDED to READY on row id, never sha equality** — READY sha
   `4c671965d222` vs squash `7018b61` is the normal squash case
   (2026-12-11 taxonomy). Any audit demanding equality manufactures phantom
   defects.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_261213004956b676e5 (fill2e: done 2026-12-13T00:42:26Z, SEEN+READY todo 2026-12-13T00:30:20Z sha `4c671965d222`, probes 00:45:30Z/00:47:37Z OPEN=0, scoped landed >=1048 cycle242) | 2026-12-13 | tool, brief-stated (within 60d) |
| S2 | `studies/git42-wave228-landing-1212.md` — the landed payload of the subject row (squash `7018b61`, +101) | 2026-12-12 | tool, measured (within 60d) |
| S3 | `studies/git15-wave230-landing-1212.md` — sibling seat payload + method exemplar (squash `196ca49`, +503) | 2026-12-13 | tool, measured (within 60d) |
| S4 | `studies/git42-wave218-landing-1212.md` — same-seat template study | 2026-12-12 | tool, measured (within 60d) |
| S5 | `studies/ready-to-landed-latency-1210.md` — READY waits end at the wave; 30-min age = look not alarm | 2026-12-10 | tool (within 60d) |
| S6 | `studies/git12-zero-recovery-landing-1212.md` — landing waves manufacture OPEN=0 zeros | 2026-12-12 | tool (within 60d) |
| S7 | `studies/done-taxonomy-1210.md` — `LANDED.sha != READY.sha` is normal on the squash path | 2026-12-11 | tool (within 60d) |
| S8 | `studies/first-seen-duration-drivers-1210.md` — SEEN posted only on green pytest, immediately before READY | 2026-12-11 | tool (within 60d) |
| S9 | `superleader/land_gate.py` (SEEN-before-READY, no-FIX-after-READY gate) | 2026-12-09 | tool (within 60d) |
| S10 | `burst/supervisor.py` (SEEN->READY write path; BURST-404 on unreadable brief) | 2026-12-12 | tool (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-10 | tool (within 60d) |

## Risks

- Hub seconds are tier B: if the brief misstates a `done_at` or READY second,
  the lags derived from them shift with it (n=2 sweep, both clocks
  brief-enumerated).
- Filing instants are decoded D: the encoding was validated 2026-12-11 for
  this row-id family, not for these exact ids.
- Claim/SEEN-tail/FIX seconds are NIC: first-try stays bounded-negative; a
  hub note export could close it.
- Squash->done near-constancy rests on n=2 seats in one pass; do not
  generalise the 124s/126s tail to other waves.
- If the READY branch head `4c671965d222` later becomes reachable, the
  squash-equivalence leg should be re-run.

## FILES

One file: `studies/git42-wave242-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave242-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git42-wave242-landing-1212.md` must exit 0; `git status --porcelain
-- studies/` shows only this file added; `python3 -m pytest -q` passes.
Observed (checker sub-agent run): grep count = 60 (>= 5); freshness
dated=13 oldest=2026-12-09 reference=2026-12-13 exit 0; `git status
--porcelain -- studies/` shows only this file added; `python3 -m pytest -q`
5093 passed, 4 skipped, 312 xfailed.

## READY

READY: branch `burst/t_261213004956b676e5`; the sha of the commit landing
this file goes on the row note (supervisor pushes). One new file:
`studies/git42-wave242-landing-1212.md`. CHECK output recorded in the CHECK
section above.
