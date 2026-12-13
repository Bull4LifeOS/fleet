# git28 wave281 landing 1213: subject row t_261213091435014d8e flipped in the 09:43-09:44Z wave — READY->LANDED upper-bound [1834, 1894] s from a payload-recovered freeze sha (3ab064f, 09:12:26Z), honest bound [105, 1894] s, commit fd5af9b at 09:41:15Z, position 14 of 16 in the 43 s pass, fill19c payload 352 lines

Study date: 2026-12-13

Slug: `git28-wave281-landing-1213` · Seat: git28 · This row: `t_2612130954259bc363` (SL-GOAL fill19e, cycle281 replacement; filed 2026-12-13T09:54:25Z by row-id decode) · Subject row: `t_261213091435014d8e` (SL-GOAL landing study fill19c — the row that wrote `studies/git28-wave279-landing-1213.md`; hub flipped in the 09:43-09:44Z wave per this row's brief allocation) · Landed commit in clone: `fd5af9b65d3a011b8e88aa35a8af120d28b7f350` (git-measured this run; ancestor of HEAD/origin/main; blob `15eef55fbba1fcbbadd90c6f8a6dd985c8fe26e2` equals HEAD's blob for `studies/git28-wave279-landing-1213.md`)

FILES: studies/git28-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git28-wave281-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git28-wave281-landing-1213.md` -> 0 lines (exit 0, no
output). No row landed this slug first, so this file is written. The subject payload
`studies/git28-wave279-landing-1213.md` (blob `15eef55f`) is the landed work being
audited, not a collision on this slug. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this row's brief
and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), and
`tools/` in this clone carries only `study_freshness_check.py`. The same absence is
recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git28-wave281-landing-1213.md` auditing seat git28's
  just-landed row `t_261213091435014d8e` (flipped in the 09:43-09:44Z landing wave,
  zeroing the seat; leader probe 09:48Z stable zero-set OPEN=0 each, open total 26):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED
  sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come from the
  same-seat prior `studies/git28-wave279-landing-1213.md` (2026-12-13, landed as
  `fd5af9b` — the subject payload of this row) and `studies/git28-wave269-landing-1213.md`
  (2026-12-13), plus this wave's landed siblings `studies/git23-wave281-landing-1213.md`
  (`6e460f1`), `studies/git26-wave281-landing-1213.md` (`9d04a80`),
  `studies/git29-wave281-landing-1213.md` (`4b3c32e`) and
  `studies/git44-wave281-landing-1213.md` (`6fb373a`). Gaps only this file fills:
  (1) git28 is the only one of the five landed wave281 seats whose subject payload's
  READY stanza carries a sha at all — `3ab064f` — and it resolves in this clone, so the
  READY leg is measured here where the four siblings are NIC or unbounded, and the two
  grades must not be pooled; (2) that sha is a *pre-row main commit* whose tree does not
  carry the payload, so it stamps the row start, not the READY note — the READY->LANDED
  figure it yields is an upper bound, and this file states the honest bound beside it;
  (3) the six-wave "READY-sha red test" lesson is re-routed, not re-ranked: measured
  here, 28 other studies carry it and 28 rank it winner-first, and 0 tests in `tests/`
  parse a READY stanza out of a `studies/` file and resolve the sha it names, while the
  brief's CHANGE ONLY line allows exactly one new `studies/<slug>.md` — a study row
  cannot build it.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T09:55:43Z). Git
  (tier M): landing commit `fd5af9b` (author == committer == `B4L Fleet`,
  2026-12-13T09:41:15Z; parent `0f0ae44`; 1 file, +352,
  `studies/git28-wave279-landing-1213.md`; blob `15eef55f` equals HEAD's blob for that
  path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names the
  subject row id; no `burst/t_261213091435014d8e` ref survives). READY freeze sha
  `3ab064fe872e41e08d0103517c9f25ce1c3247c9` recovered from the subject payload's READY
  stanza: resolves (commit, tier M for the sha; tier A for the stanza's own text),
  committer 2026-12-13T09:12:26Z, ancestor of `fd5af9b` (exit 0), its tree does not
  carry the payload path (`git ls-tree` empty). Brief relays (tier B): subject flipped
  in the 09:43-09:44Z wave; leader zero-open probe 09:48Z, OPEN=0 each, open total 26;
  burst recovered, 23 landed since 09:27 (cycle280 BASE); scoped landed 26 open total.
  No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or machine-READY second and no
  LANDED sha are quoted for this row: NIC. Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the sweep
  (resolve, parent chain, diff, blob equality, single-commit negative for FIX on main,
  READY-sha resolve + tree-path + ancestry tests); (3) decode both row ids and compute
  every leg with stdlib `datetime`; (4) price sweep position across all sixteen commits
  of the pass and the cycle281 zero->refill cadence; (5) measure the six-wave
  READY-sha lesson's routability and score the ranked lessons; (6) run the brief CHECK,
  the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED stated as
  a labelled bound split into its two legs and its upper-bound reading kept separate;
  ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git28's subject row `t_261213091435014d8e` — the SL-GOAL fill19c row that landed the
landing study `studies/git28-wave279-landing-1213.md` (352 lines) — was flipped done on
the hub in the 09:43-09:44Z wave, zeroing the seat (leader probe 09:48Z, OPEN=0 each,
open total 26). What is its note chain, what is its READY->LANDED latency, was it
first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bound, not a point and not an unbounded bracket, because this
row's landed payload carries a READY stanza with a sha that resolves
(`3ab064f`, 2026-12-13T09:12:26Z, tier M for the sha) while the machine-posted READY
note's own sha is lost (no burst branch survives, tier NIC). The honest interval is
**[105, 1894] s**: its lower half is landed-commit->flip [105, 165] s (measured on main),
its upper half is the payload freeze sha->flip [1834, 1894] s (an upper-bound reading —
the freeze sha is a pre-row main commit, not the READY note's instant). The landed
commit `fd5af9b` (09:41:15Z) carries the bytes and is blob-equal to HEAD; exactly one
commit names the row, so first-try is a bounded negative at row level on main with no
FIX round relayed. 91.3% of row life is pre-commit and its interior claim/mirror/SEEN
legs are NIC, so no split is invented from neighbours. The lander took this row 14th in
a sixteen-commit pass spanning 43 s and flipped the whole pass inside one minute.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:14:35Z (D, row-id decode `t_261213091435014d8e`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:529-538`
  posts SEEN immediately before READY on a green pytest run, so same-second posting is
  the code's normal shape)
- READY freeze sha (recovered from the subject payload's READY stanza):
  `3ab064fe872e41e08d0103517c9f25ce1c3247c9` — a real main commit
  (`SL-GOAL study git33-wave268-landing-1212 [fill15b]`, a different seat's landed
  study), committer 2026-12-13T09:12:26Z (M for the sha, A for the stanza text);
  ancestor of `fd5af9b` (exit 0); its tree does not carry
  `studies/git28-wave279-landing-1213.md` (`git ls-tree` empty — the payload landed
  later); its instant **precedes** the row's filing by 129 s, so it stamps the seat's
  worktree cut, not the READY note
- Machine-posted READY note sha (the builder's tip, `burst/supervisor.py:532-538`):
  NIC — no `burst/t_261213091435014d8e` ref survives in this clone and no commit other
  than the landed squash names the row
- Landed commit `fd5af9b`: 2026-12-13T09:41:15Z (M, author == committer `B4L Fleet`,
  parent `0f0ae44`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43-09:44Z (B, minute-precision wave
  window; no per-row second relayed)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B)
- This study row filed: 2026-12-13T09:54:25Z (D, row-id decode `t_2612130954259bc363`)
- Sweep pass: sixteen commits, 2026-12-13T09:40:36Z-09:41:19Z (M); this row 14th in
  commit order at 09:41:15Z, 39 s into the pass
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer
  2026-12-13T09:55:43Z); wall freeze by `date -u` recorded in §CHECK output
- Scoped landed: brief-relayed only — "23 landed since 09:27 (cycle280 BASE)" (B); no
  per-seat scoped number beyond that is claimed

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filing -> READY freeze sha | 09:14:35Z -> 09:12:26Z | **-129** (freeze sha precedes filing: it is the main tip the worktree was cut from, not a READY instant) |
| READY freeze sha -> landed commit | 09:12:26Z -> 09:41:15Z | **1729** |
| landed commit -> hub LANDED (lower) | 09:41:15Z -> 09:43:00Z | **105** |
| landed commit -> hub LANDED (upper) | 09:41:15Z -> 09:44:00Z | **165** |
| READY freeze sha -> LANDED (upper-bound reading) | 09:12:26Z -> 09:43-09:44Z | **[1834, 1894]** |
| READY -> LANDED (honest bound) | (builder tip, pruned] -> 09:43-09:44Z | **[105, 1894]** |
| filed -> landed commit | 09:14:35Z -> 09:41:15Z | **1600** |
| filed -> LANDED (bracket) | 09:14:35Z -> 09:43-09:44Z | **[1705, 1765]** |
| pass span: first -> last commit | 09:40:36Z -> 09:41:19Z | **43** |
| pass offset of this row | 09:40:36Z -> 09:41:15Z | **39** (14th of 16) |
| neighbour gap: git42 -> this row | 09:41:13Z -> 09:41:15Z | **2** |
| hub LANDED -> this row filed | 09:43-09:44Z -> 09:54:25Z | **[625, 685]** |
| probe (minute) -> this row filed | 09:48:00Z -> 09:54:25Z | **385** |

READY-freeze-sha->commit is 1729 / 1894 = 91.3% of the upper-bound total; commit->flip is
105-165 s (5.5-8.7%). The two figures must be quoted together: 1834-1894 s is what a
payload-recovered freeze sha can prove, 105-1894 s is what the row can honestly claim
for the READY note itself, and the gap between them (1729 s) is the build leg that sits
between the freeze sha and the READY note. No pooling with the wave279 figure (a point
5610 s from the same class of sha) and no borrowing of the siblings' unbounded brackets.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** =
in-artefact text (M as text inside the landed blob; the instant/sha it claims is
agent-stated); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in
this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:35Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done brackets | When git28 claimed it; the claim second |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:529-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY freeze sha (payload-recovered) | `3ab064fe872e41e08d0103517c9f25ce1c3247c9`, committer 2026-12-13T09:12:26Z; ancestor of `fd5af9b` (exit 0); `git ls-tree 3ab064f studies/git28-wave279-landing-1213.md` empty | A (sha from the landed payload's READY stanza) + M (resolves, ancestry) | The stanza names a real sha in this clone whose tree does not carry the payload, so it is the main tip the worktree was cut from, not the READY note's tip | The READY note's own instant or sha (builder tip, pruned); whether the hub READY named the branch head (`superleader/land_gate.py:140-143` would have held it) |
| E6 | Machine-posted READY note sha | NIC — no `burst/t_261213091435014d8e` ref survives; no commit other than `fd5af9b` names the row in `--all` | B/NIC + M (absence) | A bounded negative: the builder tip is not recoverable in this clone, so the READY note's own latency cannot be measured here | A builder tip that was pruned before this clone's fetch (invisible) |
| E7 | Landed commit = pushed tip | `fd5af9b65d3a011b8e88aa35a8af120d28b7f350`, committer 2026-12-13T09:41:15Z, parent `0f0ae44`, author == committer (`B4L Fleet`), 1 file +352 -0, ancestor of HEAD and of origin/main, blob `15eef55f` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); the lower bound of the honest READY->LANDED bound | The push second itself; the builder's pre-squash bytes (no branch ref survives) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T09:43-09:44Z (minute window, one wave) | B | Flip window; filed->done [1705, 1765] s; commit->flip [105, 165] s; the upper half of the honest bound | The per-row second; the sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `fd5af9b`) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213091435014d8e` = exactly 1 commit (`fd5af9b` on main/HEAD); no FIX note relayed in the brief | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 352-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | parent `0f0ae44` (git42, 09:41:13Z) -> `fd5af9b` (git28, 09:41:15Z) -> `7dbb6aa` (git29, 09:41:17Z); pass first `1f8a07b` (git45, 09:40:36Z), pass last `fdf552f` (git30, 09:41:19Z); sixteen commits, 43 s | M | One lander pass landed sixteen rows in a consecutive parent chain; this row 14th in commit order; the pass is the same sixteen seats this fill19e brief lists as zeroed | The hub flip order for the other fifteen (only the wave window is quoted); any per-seat speed (only this row's filing instant is known) |
| E11 | Zero-open probe + refill | probe 09:48Z OPEN=0 each, open total 26; this row filed 09:54:25Z | B + D | Seat zeroed; probe minute stable (OPEN=0); refill filed 385 s after the probe minute and [625, 685] s after the flip window | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; no per-probe second is quoted |
| E12 | Wave281 rule-1 adoption check | This allocation quotes the wave window (09:43-09:44Z), the probe (09:48Z, OPEN=0, open total 26) and the sixteen-seat list; it quotes no done second, no claim/mirror/SEEN/READY second and no LANDED sha | B + A + M | The flip window and the sha-free chain; the payload-recovered freeze sha is the only READY-leg evidence this seat has | Whether adoption improved over wave279 (same legs missing then, `studies/git28-wave279-landing-1213.md` E11); fleet-wide adoption (only this seat's line is in scope) |
| E13 | Cross-seat corroboration of the pass | git23 `6e460f1`, git26 `9d04a80`, git29 `4b3c32e`, git44 `6fb373a` — four other fill19e rows already landed their wave281 studies naming the same sixteen-commit pass and the same 09:43-09:44Z window | M (commits) + A (their text) | Three independent rows identify the same pass and the same window from their own seat's line, so the pass/window reading is not this row's construction | Their per-row seconds (each row measured its own seat only) |

## Findings

1. **PASS-EQUIV holds for the landed squash: `fd5af9b` blob == HEAD blob for
   `studies/git28-wave279-landing-1213.md` (`15eef55f` both sides) and `fd5af9b` is an
   ancestor of HEAD and of origin/main.** One commit on main names the subject row; what
   HEAD carries is what this row landed (E7, E8).

2. **The READY leg is measured here where the four landed siblings are NIC or unbounded,
   and the measurement says the sha is not the READY note.** The payload's READY stanza
   names `3ab064f` (09:12:26Z), which resolves in this clone and is an ancestor of
   `fd5af9b`; its tree does not carry the payload, so it is the main tip the worktree was
   cut from — the payload cannot contain its own commit sha (E5). git23, git26 and git29
   quote no READY sha and no surviving branch; git44's stanza is branch-only. Pooling
   this seat's [1834, 1894] s with their unbounded brackets, or with wave279's point
   5610 s from the same class of sha, would invent a number (E5, E8, E13).

3. **The honest READY->LANDED bound is [105, 1894] s, and its width is the pruned builder
   tip.** The machine-posted READY note carries the builder head's sha12 after the
   commit (`burst/supervisor.py:532-538`); that branch is gone, so the note's own instant
   is unknowable and the only measured anchors are the landed commit (09:41:15Z) and the
   flip window (09:43-09:44Z). Any narrower point figure for this row is not available
   in this clone (E6, E7).

4. **No renewal commit exists for this row: `git log --all --grep=t_261213091435014d8e`
   returns exactly one commit and no `burst/t_...` ref survives.** The lander took
   `fd5af9b` with no sibling to compare, so the readiness half cannot be re-derived from
   git at all (E6, E7).

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213091435014d8e`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be
   invisible here (E9).

6. **91.3% of row life is pre-commit and still unstamped in its interior.**
   READY-freeze-sha->commit 1729 s against commit->flip 105-165 s. Inside it sit claim
   (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4) and the build of the 352-line
   study plus its pytest run — none separable in this clone, because `notes_of` drops the
   event `at` (`burst/supervisor.py:102-106`) and this allocation relays no second for
   them (E12).

7. **The lander landed this row 14th in a sixteen-commit pass spanning 43 s, and flipped
   the whole pass inside one minute.** Per-row commit->flip declines monotonically with
   pass position: `1f8a07b` (git45, 09:40:36Z) [144, 204] s down to `fdf552f` (git30,
   09:41:19Z) [101, 161] s; the 43 s spread of the first bound equals the pass span
   exactly. In a sweep, the commit->flip leg measures pass position, not lander speed, and
   the flip minute is one wave-wide event, not sixteen (E10, see table below).

8. **Zero->refill measured again at the cycle281 cadence.** Flip window 09:43-09:44Z ->
   probe 09:48Z (OPEN=0, open total 26) -> this fill19e row filed 09:54:25Z, 385 s after
   the probe minute. The landed siblings measure the same leg at ~380 s (git23, 09:54:20Z)
   and 394 s (git44), so ~385 s is this cycle's seat-recovery baseline, not a per-seat
   anomaly (E11, E13).

9. **Adoption of the wave240 rule-1 evidence set did not improve for this seat.** The
   landed commit, blob and flip window are carried for git28; claim/mirror/SEEN/READY
   seconds and the LANDED sha are still missing, exactly as on wave279. The only new
   evidence class in this wave is the payload-recovered freeze sha, which is recoverable
   only by reading the landed blob, never from the allocation line (E12).

10. **The subject payload is a landing study, not a kit build.** `+352` on landing, a
    markdown file, whose own subject was the fill19b row `t_26121307175349548b` (blob
    `6cdaae11`) — a third-order audit chain. Its CHECK output is re-measurable in this
    clone and still passes: freshness exit 0, `dated=20 oldest=2026-12-08`, brief CHECK
    41 on that file (E7, §CHECK of this file re-measures it).

## Pass-position table (measured; the whole sixteen-commit pass, one flip window)

| # | Seat | Commit | Commit instant (Z) | commit -> flip lower | commit -> flip upper |
|---|---|---|---|---:|---:|
| 1 | git45 | `1f8a07b` | 09:40:36 | 144 | 204 |
| 2 | git50 | `abbf03c` | 09:40:40 | 140 | 200 |
| 3 | git49 | `62c869f` | 09:40:42 | 138 | 198 |
| 4 | git47 | `cea11fb` | 09:40:44 | 136 | 196 |
| 5 | git46 | `7647cf1` | 09:40:47 | 133 | 193 |
| 6 | git48 | `afafb83` | 09:40:51 | 129 | 189 |
| 7 | git43 | `450efcd` | 09:40:55 | 125 | 185 |
| 8 | git41 | `444fb42` | 09:40:57 | 123 | 183 |
| 9 | git44 | `216b788` | 09:41:00 | 120 | 180 |
| 10 | git26 | `fd663db` | 09:41:04 | 116 | 176 |
| 11 | git23 | `6bbf0f9` | 09:41:07 | 113 | 173 |
| 12 | git25 | `e1eb1a5` | 09:41:09 | 111 | 171 |
| 13 | git42 | `0f0ae44` | 09:41:13 | 107 | 167 |
| **14** | **git28** | **`fd5af9b`** | **09:41:15** | **105** | **165** |
| 15 | git29 | `7dbb6aa` | 09:41:17 | 103 | 163 |
| 16 | git30 | `fdf552f` | 09:41:19 | 101 | 161 |

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Split and re-route the six-wave "READY-sha red test" instead of ranking it a seventh time: file a build row (FILES = `tests/test_ready_sha_resolves_<wave>.py` + the scanner in `superleader/`) and have the study rows hand it the red inputs.** Measured here, on the 28 other studies in tree (this file excluded): 28 carry the lesson and 28 rank it winner-first (thirteen at "three measured waves", nine at "four", four at "five", one at "two", one at "eight"), yet 0 files in `tests/` parse a READY line out of a `studies/` file and resolve the sha it names (this run: `grep -rnE` for a `READY ... \s` regex literal over `tests/` = 0 matches; no `[0-9a-f]{7,12}` sha regex in `tests/`; no `superleader/` module walks `studies/`), and this brief's CHANGE ONLY line allows exactly one new `studies/<slug>.md` — a study row that added a test would draw the out-of-FILES hold the gate already enforces (`superleader/land_gate.py:134-137`; precedent: the FIX recorded in `tests/test_evidence_sha_wave_audit_1210.py`'s docstring, "changed files outside the brief's FILES"). The red inputs are measured and named: `37e6340d9a5d` (relayed on wave269, `git cat-file` fatal in this clone), `3ab064fe...` and `097b4e7a...` (resolve, tree lacks the payload path), and the absent state (git23/git26 unquoted, git44 branch-only) which must be reportable, not a pass. S02's split-owner reform, not a retry. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Grade a READY sha by provenance and never call a payload-recovered freeze sha the READY note's instant.** Measured here: the payload sha `3ab064f` is another seat's landed main commit (09:12:26Z) whose tree lacks the payload, 129 s *before* the row was filed; on wave279 the same class of sha (`097b4e7`, git2's SL-F commit, 07:26:05Z) was reported as a point 5610 s. Both are row-start markers; the READY note's own sha is the builder tip (`burst/supervisor.py:532-538`) and is pruned with the branch. Report both figures — upper-bound reading [1834, 1894] s and honest bound [105, 1894] s — and label which is which. Zero code, available on the next brief. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Publish pass position beside every per-row leg, and treat the flip minute as one wave-wide event.** Measured here: commit->flip falls monotonically 144-204 s -> 101-161 s across sixteen rows whose 43 s spread equals the pass span exactly, so the leg is pass offset until proven otherwise; the same conclusion held on wave279's three-commit micro-sweep. A per-row lander-latency claim without a position is not a claim. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Relay the flip second at second precision in the brief template (zero-code).** The 09:43-09:44Z minute window costs every row in this pass a 60 s lower-bound error and a 60 s spread on commit->flip ([105, 165] s here); the landed commit second is already on main, so the relay is the only missing input. Pair it with the READY sha and the LANDED sha, which are the other three NIC legs of the same chain. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Keep probe->refill as the seat-recovery queue metric with the probe count stated.** 385 s here (probe 09:48Z, one probe) against ~380 s (git23) and 394 s (git44) in the same wave: a stable ~385 s baseline for cycle281. A growing refill lag is a queue alarm even when landings look instant, but only when the probe count and the probe minute are quoted with it. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — split the READY-sha check out to a build row with the red
inputs named.** Ranking it a seventh time inside a studies-only brief is the repeat S02
forbids: measured, 28 studies carry it, 28 rank it first, and no test exists, because the
row shape that carries the lesson cannot carry the test. Lesson 2 is the zero-code half
of the same split and should ship with the next brief regardless; lessons 3-5 are the
reporting disciplines that make the next wave's numbers comparable.

## Risks

- The flip window (09:43-09:44Z), the probe minute and the open total are brief-relayed
  (B-tier). If the relay names a different wave, every bracket in this file inherits that
  bias; the landed commit second (09:41:15Z, M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); the 1600 s, [1705, 1765] s and
  385 s legs inherit that grade.
- The READY freeze sha's commit instant (09:12:26Z, M) is not the READY note's posting
  second (A for the stanza text): the honest bound [105, 1894] s is stated for that
  reason, and no narrower point is claimed for this row.
- No branch ref or renewal commit survives for the subject row in-clone; a builder
  pre-squash sha, if it existed, is invisible here. No universal claim is made that any
  candidate resolves a particular READY note.
- The 1729 s READY-freeze-sha->commit leg bundles claim, mirror recovery, build of the
  352-line study and pytest; the split among those is not observable in-clone and is not
  guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (single probe quoted at 09:48Z, OPEN=0, open total 26); no
  absolute board count beyond that is claimed, and scoped landed counts are brief-tier
  and are cited, not measured.
- The subject payload is a study markdown (a wording/rule claim, not a dated fact), so no
  freshness window applies to it; the freshness check on this file still applies to this
  study's own dated sources.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: lander swept 09:43-09:44Z zeroing sixteen seats; leader probe 09:48Z OPEN=0 each, open total 26; burst recovered, 23 landed since 09:27 (cycle280 BASE); the sixteen-seat allocation list | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `fd5af9b65d3a011b8e88aa35a8af120d28b7f350` and the fifteen sweep neighbours; `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5-E10, pass table, F1, F7 |
| S3 | Subject payload `studies/git28-wave279-landing-1213.md` (blob `15eef55fbba1fcbbadd90c6f8a6dd985c8fe26e2`, 352 lines, +352 on landing) — the landed fill19c study, carrying its own READY stanza | 2026-12-13 | tool (0d) | E5, E7, F2, F10 |
| S4 | Same-seat prior `studies/git28-wave269-landing-1213.md` (2026-12-13) — point-vs-bracket discipline, probe->refill, wave240 rule-1 adoption | 2026-12-13 | tool (0d) | F2, F9, lessons 2, 4 |
| S5 | Same-seat earlier `studies/git28-wave267-landing-1212.md` (2026-12-12) — READY-point vs bracket discipline | 2026-12-12 | tool (1d) | structure, lesson 2 |
| S6 | This wave's landed siblings: `studies/git23-wave281-landing-1213.md` (`6e460f1`), `studies/git26-wave281-landing-1213.md` (`9d04a80`), `studies/git29-wave281-landing-1213.md` (`4b3c32e`), `studies/git44-wave281-landing-1213.md` (`6fb373a`) | 2026-12-13 | tool (0d) | E13, F2, F8, lesson 1 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:529-538` (SEEN then READY machine writers, READY sha = worktree HEAD after commit); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E6 tiering, F6, lesson 2 |
| S8 | `superleader/land_gate.py:110-143` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY names the branch head; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9, lesson 1 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form, sha cut to 12 hex chars; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5, E6 form |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and pass-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git28-wave281-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave281-landing-1213.md`
  -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213091435014d8e --oneline` (1 line, `fd5af9b`);
  `git rev-parse fd5af9b:studies/git28-wave279-landing-1213.md` ==
  `git rev-parse HEAD:studies/git28-wave279-landing-1213.md` (both `15eef55f...`);
  `git merge-base --is-ancestor fd5af9b HEAD` (exit 0) and `... origin/main` (exit 0);
  `git cat-file -t fd5af9b` (commit, exit 0);
  `git cat-file -t 3ab064fe872e41e08d0103517c9f25ce1c3247c9` (commit, exit 0);
  `git merge-base --is-ancestor 3ab064f... fd5af9b` (exit 0);
  `git ls-tree 3ab064f... studies/git28-wave279-landing-1213.md` (absent, as expected — the
  payload landed later);
  `git cat-file -t 37e6340d9a5d` (fatal — the wave269 relayed sha, the red input for lesson 1)
- Stand-down: `test -e studies/git28-wave281-landing-1213.md` before this write (exit 1);
  `git log --all --oneline -- studies/git28-wave281-landing-1213.md` (0 lines)

## CHECK output (measured, not claimed; wall freeze `date -u` recorded first line below)

```
$ date -u
Sun Dec 13 10:55:25 UTC 2026          # wall freeze before the commit (this row's session)

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave281-landing-1213.md
41                                    # >= 5 dated sources verified on this final file state

$ python3 tools/study_freshness_check.py studies/git28-wave281-landing-1213.md
studies/git28-wave281-landing-1213.md: dated=21 oldest=2026-12-08 reference=2026-12-13
# exit 0 expected, no STALE

$ git log --all --grep=t_261213091435014d8e --oneline
fd5af9b SL-GOAL study git28-wave279-landing-1213 [fill19c] (burst agent git28, row t_261213091435014d8e)
# exactly one commit names the subject row -> bounded first-try (E9)

$ git rev-parse fd5af9b:studies/git28-wave279-landing-1213.md ; git rev-parse HEAD:studies/git28-wave279-landing-1213.md
15eef55fbba1fcbbadd90c6f8a6dd985c8fe26e2
15eef55fbba1fcbbadd90c6f8a6dd985c8fe26e2
# PASS-EQUIV: landed blob == HEAD blob (E7)

$ git merge-base --is-ancestor fd5af9b HEAD ; echo exit=$? ; git merge-base --is-ancestor fd5af9b origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main (E7)

$ git cat-file -t fd5af9b ; git cat-file -t 3ab064fe872e41e08d0103517c9f25ce1c3247c9
commit
commit
# both the landed commit and the payload-recovered freeze sha resolve (E5, E7)

$ git merge-base --is-ancestor 3ab064fe872e41e08d0103517c9f25ce1c3247c9 fd5af9b65d3a011b8e88aa35a8af120d28b7f350 ; echo exit=$?
exit=0
# the freeze sha is an ancestor of the landed commit, and its tree lacks the payload path (E5)

$ git ls-tree 3ab064fe872e41e08d0103517c9f25ce1c3247c9 studies/git28-wave279-landing-1213.md ; echo "ls-tree exit=$?"
ls-tree exit=0
# empty output: the payload path is absent at the freeze sha (E5)

$ git cat-file -t 37e6340d9a5d 2>&1 | head -1
fatal: Not a valid object name 37e6340d9a5d
# the wave269 relayed READY sha is fatal in this clone: the red input for ranked lesson 1

$ python3 tools/study_freshness_check.py studies/git28-wave279-landing-1213.md
studies/git28-wave279-landing-1213.md: dated=20 oldest=2026-12-08 reference=2026-12-13
# the subject payload's own check still passes (F10)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 73.36s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130954259bc363` at freeze `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the commit that carries this file,
so the line and the sha it names are never the same object — the structural pattern
stated rather than hidden, per `studies/git44-wave281-landing-1213.md`'s branch-only
stanza). CHECK output: brief CHECK **41** >= 5 required on this final file; freshness
exit 0 `dated=21`, no STALE on this final file; full suite
**5093 passed, 4 skipped, 312 xfailed in 73.36s** (exit 0). The pre-existing `opencode.json` harness edit present before this row's first
edit is left uncommitted and unstaged. Subject landed commit
`fd5af9b65d3a011b8e88aa35a8af120d28b7f350` (git-measured, blob-equal `15eef55f`, ancestor
of HEAD and origin/main); payload-recovered READY freeze sha
`3ab064fe872e41e08d0103517c9f25ce1c3247c9` (resolves, ancestor of the landed commit, tree
lacks the payload); machine-posted READY sha NIC (no burst branch survives).