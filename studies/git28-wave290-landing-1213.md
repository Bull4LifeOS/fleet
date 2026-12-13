# git28 wave290 landing 1213: subject row t_2612130954259bc363 flipped at 11:17:06Z in the 15-row 11:16:48-11:17:37Z sweep — READY->LANDED honest bound [248, 4883] s (19.7x wide), landed squash 8aa0038 at 11:12:58Z (blob 893c48b5 == HEAD's), flip second relayed for the first time (16/16 allocated rows), commit->flip an exact monotone 326->181 ramp across 16 pass positions, first-try bounded negative (exactly 1 commit names the row)

Study date: 2026-12-13

Slug: `git28-wave290-landing-1213` · Seat: git28 · This row: `t_261213112355ac6042` (SL-GOAL fill19i, cycle290 replacement; filed 2026-12-13T11:23:55Z by row-id decode) · Subject row: `t_2612130954259bc363` (SL-GOAL fill19e study row — the row that wrote `studies/git28-wave281-landing-1213.md`, 430 lines; hub flipped done at 2026-12-13T11:17:06Z per this row's brief allocation) · Landed commit in clone: `8aa00383ce56606fce97c0e297452a1be9db8888` (git-measured this run; ancestor of HEAD and of origin/main; blob `893c48b55018c89611b6401ccae1731e62222d5d` equals HEAD's blob for `studies/git28-wave281-landing-1213.md`)

FILES: studies/git28-wave290-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git28-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git28-wave290-landing-1213.md` -> 0 lines (exit 0, no
output). No row landed this slug first, so this file is written. The subject payload
`studies/git28-wave281-landing-1213.md` (blob `893c48b5`) is the landed work being
audited, not a collision on this slug. A pre-existing `opencode.json` harness
modification was present in `git status` before this row's first edit
(` M opencode.json`); it is outside this row's brief and is left unstaged and
uncommitted, as the same condition was handled on `t_261213091435014d8e`.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-13) at HEAD `da0c705`: `ls tools/test_study_door.py` -> exit 2 (absent), and
`tools/` in this clone carries only `study_freshness_check.py`. The same absence is
recorded in-tree at `studies/burst-census-instruments-1210.md:36`,
`studies/drain20-audit-rest-1210.md:33` and `studies/exam-pattern-grading-1210.md:65`.
Per that precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that the named
door test passes.

- **ASKS:** One new file `studies/git28-wave290-landing-1213.md` auditing seat git28's
  just-swept row `t_2612130954259bc363` (the fill19e study row that landed
  `studies/git28-wave281-landing-1213.md`; hub done 2026-12-13T11:17:06Z, zeroing the
  seat in the 15-row sweep the brief relays as 11:16:54-11:17:37Z against a sixteen-seat
  allocation list spanning 11:16:48-11:17:37Z; leader probe stable zero-set OPEN=0 each,
  open total 34, quoted without a second): its note chain (claim/BURST-404 ->
  BRIEF-mirror/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, bound-not-point READY->LANDED and pass-position pricing come from the same-seat
  prior `studies/git28-wave281-landing-1213.md` (2026-12-13, landed as `8aa0038` — the
  subject payload of this row), its sources S4-S11 and the earlier
  `studies/git28-wave269-landing-1213.md` / `studies/git28-wave279-landing-1213.md`.
  Gaps only this file fills: (1) the flip second is relayed for the first time — the
  fill19i allocation quotes a done second for all sixteen swept rows
  (11:16:48-11:17:37Z), so the landed-commit->flip leg is exact here (248 s) where the
  fill19e parent generation carried only a minute window (60 s error) — wave281 lesson 4's
  half is measurably adopted; (2) with second precision the commit->flip leg across a
  full 16-row pass is an exactly monotone ramp (326->181 s, 15/15 steps down, flip order
  == commit order, flip gaps 2-6 s) — wave281 lesson 3 confirmed at full resolution;
  (3) the probe minute, which wave281 lesson 5 required, is NOT relayed this wave, so
  probe->refill is uncomputable from the brief and the one-row proxy leg is stated;
  (4) the note-chain autocheck family is now on its eighth wave with still zero tests
  opening a `studies/` file, so this row re-routes it with its red inputs named (S02)
  rather than ranking it a seventh time.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer 2026-12-13T11:31:35Z). Git
  (tier M): landed commit `8aa0038` (author == committer == `B4L Fleet`, committer
  2026-12-13T11:12:58Z; parent `50b3323`, git33's swept squash; 1 file +430
  `studies/git28-wave281-landing-1213.md`; blob `893c48b5` equals HEAD's blob for that
  path; ancestor of HEAD (exit 0) and of origin/main (exit 0); exactly one commit in
  `--all` names the subject row; no `burst/t_2612130954259bc363` ref survives —
  `git rev-parse --verify` fatal). Freeze sha `c1d3673a` recovered from the subject
  payload's READY stanza: resolves (commit, committer 2026-12-13T09:55:43Z), it is
  git27's fill19c landed squash on main, ancestor of the landed commit (exit 0) and of
  HEAD (exit 0), and its tree does not carry the payload path (`git ls-tree` empty).
  Brief relays (tier B): hub done 11:17:06Z at second precision; the other fifteen swept
  rows' done seconds (11:16:48-11:17:37Z); sweep prose 15 READY rows / 11:16:54-11:17:37Z
  / sixteen seats; leader probe stable zero-set OPEN=0 each, open total 34, no second;
  burst run 11:00-11:17Z; 22 BURST-404 mirror-pending (fill19g); git8 SL-PLAN landed
  08:58:52Z; 0 blocked git. Row-id decodes (tier D): subject filed 09:54:25Z, this row
  filed 11:23:55Z, method `tests/test_fill23_claim_to_land_1210.py:145-151`. No
  claim/BURST-404, BRIEF-mirror/AGENT-PULSE, SEEN or machine-READY second and no LANDED
  note sha are quoted for this row: NIC. Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the sweep
  (resolve, parent chain, diff, blob equality, single-commit negative for FIX on main,
  freeze-sha resolve + tree-path + ancestry tests, pruned-branch negative); (3) decode
  both row ids and compute every leg with stdlib `datetime`; (4) price sweep position
  across all sixteen swept commits and the flip burst; (5) measure wave281->wave290
  lesson adoption and the autocheck family's routability at this HEAD; (6) run the brief
  CHECK, the freshness tool and the full suite; (7) commit only this file by explicit
  path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED stated as
  a labelled bound split into its two legs and its upper-bound reading kept separate;
  ranked conclusion first = do first; wave-over-wave adoption measured per lesson; only
  this file added; full suite green.

## Question

Seat git28's subject row `t_2612130954259bc363` — the SL-GOAL fill19e row that landed the
landing study `studies/git28-wave281-landing-1213.md` (430 lines) — was flipped done on
the hub at 2026-12-13T11:17:06Z in the sweep that zeroed sixteen seats. What is its note
chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does
this land teach the fleet?

Answer: READY->LANDED for this row is a bound, not a point and not an unbounded
bracket, because the landed payload carries a READY stanza with a sha that resolves
(`c1d3673a`, 2026-12-13T09:55:43Z, the main tip the worktree was cut from — tier M for
the sha, A for the stanza text) while the machine-posted READY note's own sha is lost
(no burst branch survives, tier NIC) and the hub flip second is relayed only by the
brief. The honest interval is **[248, 4883] s**: its lower half is landed-commit->flip
[248] s (exact — the fill19i brief relays second precision for the first time), its upper
half is the freeze-sha->flip reading 4883 s (an upper-bound reading — the freeze sha
postdates the row filing by 78 s and is another seat's landed squash, not the READY
note's instant). The landed commit `8aa0038` (11:12:58Z) carries the bytes and is
blob-equal to HEAD; exactly one commit names the row, so first-try is a bounded negative
at row level on main with no FIX round relayed. 94.9% of the freeze->done span is
pre-commit (4635 s build leg) and its interior claim/mirror/SEEN legs are NIC, so no
split is invented. The lander flipped this row 6th in a sixteen-row pass at 2-6 s gaps,
and the per-row commit->flip leg (326->181 s) is exactly monotone in pass position: it
measures position, not lander speed.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:25Z (D, row-id decode `t_2612130954259bc363`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only; the burst
  window 11:00-11:17Z is relayed at minute precision)
- BRIEF-mirror / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`
  posts SEEN immediately before READY on a green pytest run, so same-second posting is
  the code's normal shape; the payload's CHECK block records the tail it saw but with no
  second)
- READY freeze sha (recovered from the subject payload's READY stanza):
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` — a real main commit, git27's fill19c landed
  squash (`SL-GOAL study git27-wave279-landing-1213 [fill19c]`, another seat's landed
  study), committer 2026-12-13T09:55:43Z (M for the sha, A for the stanza text);
  ancestor of `8aa0038` (exit 0) and of HEAD (exit 0); its tree does not carry
  `studies/git28-wave281-landing-1213.md` (`git ls-tree` empty); its instant is 78 s
  AFTER the row's filing, so it stamps the seat's worktree cut, not the READY note
- Machine-posted READY note sha (the builder tip, `burst/supervisor.py:538`):
  NIC — no `burst/t_2612130954259bc363` ref survives in this clone (`git rev-parse
  --verify` fatal) and no commit other than the landed squash names the row
- Landed commit `8aa0038`: 2026-12-13T11:12:58Z (M, author == committer `B4L Fleet`,
  parent `50b3323`)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:17:06Z (B, second precision relayed
  by the fill19i allocation — the first wave this seat's chain carries it)
- Leader zero-open probe: relayed as "stable zero-set: OPEN=0 each, open total 34" with
  NO second and no probe count (B for the values; instant NIC — unlike the fill19e
  generation, which relayed 09:48Z with one probe)
- This study row filed: 2026-12-13T11:23:55Z (D, row-id decode `t_261213112355ac6042`)
- Sweep pass: sixteen swept commits, 2026-12-13T11:11:22Z-11:14:36Z (M); this row 6th in
  commit order at 11:12:58Z, 96 s into the pass; flips 11:16:48-11:17:37Z (B)
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer
  2026-12-13T11:31:35Z); wall freeze by `date -u` recorded in §CHECK output
- Scoped landed: brief-relayed only — "git8 SL-PLAN landed 08:58:52Z" and "0 blocked
  git" (B); no absolute board count beyond the probe's open total 34 is claimed

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filing -> READY freeze sha | 09:54:25Z -> 09:55:43Z | **78** (freeze sha is the main tip the worktree was cut from, 78 s after filing) |
| READY freeze sha -> landed commit | 09:55:43Z -> 11:12:58Z | **4635** |
| filed -> landed commit | 09:54:25Z -> 11:12:58Z | **4713** |
| landed commit -> hub LANDED | 11:12:58Z -> 11:17:06Z | **248** (exact: both seconds known) |
| READY freeze sha -> LANDED (upper-bound reading) | 09:55:43Z -> 11:17:06Z | **4883** |
| READY -> LANDED (honest bound) | (builder tip, pruned] -> 11:17:06Z | **[248, 4883]** |
| hub LANDED -> this row filed | 11:17:06Z -> 11:23:55Z | **409** |
| bound width | 4883 / 248 | **19.7x** |

READY-freeze-sha->commit is 4635 / 4883 = 94.9% of the upper-bound total;
commit->flip is 248 s (5.1%). The two figures must be quoted together: 4883 s is what a
payload-recovered freeze sha can prove, 248-4883 s is what the row can honestly claim
for the READY note itself, and the gap between them (4635 s) is the build leg that sits
between the freeze sha and the READY note. No pooling with wave281's subject figure
([105, 1894] s, `studies/git28-wave281-landing-1213.md`) and no borrowing of any
sibling's bracket.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** =
in-artefact text (M as text inside the landed blob; the instant/sha it claims is
agent-stated); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in
this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:25Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:145-151`) | Filing instant; the filed->landed 4713 s leg | When git28 claimed it; the claim second |
| E2 | Claim / BURST-404 | no seconds quoted for this row; burst run 11:00-11:17Z relayed at minute precision | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-mirror / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the payload's own CHECK block records the tail it saw but with no second |
| E5 | READY freeze sha (payload-recovered) | `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, committer 2026-12-13T09:55:43Z; ancestor of `8aa0038` (exit 0) and of HEAD (exit 0); `git ls-tree c1d3673a studies/git28-wave281-landing-1213.md` empty | A (sha from the landed payload's READY stanza) + M (resolves, ancestry) | The stanza names a real sha in this clone whose tree does not carry the payload and whose instant is 78 s after the row's filing: the main tip the worktree was cut from, not the READY note's tip | The READY note's own instant or sha (builder tip, pruned) |
| E6 | Machine-posted READY note sha | NIC — `git rev-parse --verify burst/t_2612130954259bc363` fatal; no commit other than `8aa0038` names the row in `--all` | B/NIC + M (absence) | A bounded negative: the builder tip is not recoverable in this clone, so the READY note's own latency cannot be measured here | A builder tip pruned before this clone's fetch (invisible) |
| E7 | Landed commit = pushed tip | `8aa00383ce56606fce97c0e297452a1be9db8888`, committer 2026-12-13T11:12:58Z, parent `50b3323d9476bbeed1913dbdd9ed1e26cbbad409`, author == committer (`B4L Fleet`), 1 file +430 -0, ancestor of HEAD and of origin/main, blob `893c48b5` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); the lower bound of the honest READY->LANDED bound | The push second itself; the builder's pre-squash bytes (no branch ref survives) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:06Z | B (second precision — first wave this seat's allocation relays it) | Flip second; landed-commit->flip 248 s exact; the upper half of the honest bound; the sweep window 11:16:48-11:17:37Z across sixteen seats | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `8aa0038`) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130954259bc363` = exactly 1 commit (`8aa0038` on main/HEAD); no FIX note relayed in the brief | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110-143`); the payload is a single 430-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | parent `50b3323` (git33, 11:12:48Z) -> `8aa0038` (git28, 11:12:58Z) -> `e305ca3` (git27, 11:13:05Z); sixteen swept commits 11:11:22Z-11:14:36Z (194 s), flips 11:16:48-11:17:37Z (49 s), flip order == commit order, commit->flip exactly monotone 326->181 s | M (commits) + B (flip seconds) | One lander pass landed sixteen rows in a consecutive parent chain and the hub flipped them all in one 49 s burst at the pass end, in commit order; this row 6th in commit order | The hub flip order's cause; any per-seat readiness (only per-row done seconds are relayed) |
| E11 | Non-swept traffic inside the pass window | `f225b03` (git1 SL-PLAN areas I, 11:11:12Z) and `c67b3fe` (git3 SL-PLAN areas C D, 11:12:32Z) landed on main inside the swept span and are not in the sixteen-seat allocation | M | The pass is main's shared traffic; the sweep picked READY rows out of it, it did not create the pass | Why those two rows were not swept (their rows' states are out of scope) |
| E12 | Zero-open probe + refill | probe relayed "stable zero-set: OPEN=0 each, open total 34" with no second and no count; this fill19i row filed 11:23:55Z, 409 s after the subject's flip | B (values) + D (decode) | Seat zeroed; probe values stable-zero; refill filed 409 s after the flip second | The probe instant (NIC) — so probe->refill, unlike the fill19e generation, cannot be computed from this brief; other seats' rows (out of scope) |
| E13 | Wave-over-wave lesson adoption | Flip second relayed for all sixteen allocated rows (this brief's own allocation); the payload's READY stanza grades its sha by provenance ("HEAD at this row's freeze ... the line and the sha it names are never the same object"); git48's and git43's in-flight fill19e branches carry commits literally titled "restate READY sha ... with measured CHECK outputs" | A + M | wave281 lessons 2 (provenance grading) and 4 (flip second) are adopted; the sweep prose's 15 rows vs the allocation's 16 seats is unreconciled in-brief | Fleet-wide adoption (only this seat's line, its payload and the in-flight refs are in scope) |
| E14 | Note-chain autocheck family, eighth wave | `git log --all --grep=ready.sha -i` = 2 in-flight restate commits (git48 `c400534` 11:13:13Z / `9642257` 11:15:26Z, git43 `3712871` 11:23:31Z), 0 on main at this HEAD; 0 files in `tests/` open a `studies/` file (`grep -rn "open(" tests/ | grep -i studies` = 0); no test extracts a READY stanza sha from a landed payload and resolves it | M | The family's red inputs are named and measurable (freeze sha resolves with a tree lacking the payload; the machine tip is fatal; the absent case); a build row is one step given them | Existence of a build row elsewhere (none landed in `--all` at this HEAD) |
| E15 | Fill19e rows in flight, not swept | git43 (row `t_261213095433e31b92`, branch commits `043daa6` 11:10:35Z, `3712871` 11:23:31Z) and git48 (row `t_261213095441727674`, `7b2a4eb` 11:09:09Z, `c400534` 11:13:13Z, `9642257` 11:15:26Z): `git merge-base --is-ancestor <each> HEAD` = exit 1 (not on main at this HEAD) | M | Two fill19e study rows were still building during the sweep and were not in it; the sweep took only rows that had posted READY | Their fate after this freeze (out of scope) |
| E16 | Cross-seat corroboration of the pass | The fifteen other allocated rows' landed squashes are on main at this HEAD (git9 `9c0e1ae`, git21 `0949480`, git30 `d6f5c84`, git22 `c244d6f`, git33 `50b3323`, git27 `e305ca3`, git5 `6fec698`, git31 `f76859f`, git12 `7135e27`, git24 `2a74a39`, git3 `035e128`, git7 `42e1c98`, git49 `706513b`, git25 `03f2342`, git46 `32b133b`) and each allocation line's done second orders exactly as the commit order | M (commits) + B (done seconds) | The pass/window reading is not this row's construction: sixteen commits and sixteen flip seconds agree on one sequence; no fill19i sibling study had landed at this freeze (`git log --all --grep=fill19i` = 0, `ls studies | grep wave290` = 0), so sibling corroboration for THIS generation is NIC | The fill19i siblings' own measurements (they were in flight) |

## Findings

1. **PASS-EQUIV holds for the landed squash: `8aa0038` blob == HEAD blob for
   `studies/git28-wave281-landing-1213.md` (`893c48b5` both sides) and `8aa0038` is an
   ancestor of HEAD and of origin/main.** One commit on main names the subject row; what
   HEAD carries is what this row landed (E7, E8).

2. **The flip second arrived, and it is the first wave it did.** The fill19i allocation
   relays a done second for all sixteen swept rows (11:16:48-11:17:37Z) against the
   fill19e generation's minute window (09:43-09:44Z, 60 s of error per row). The
   landed-commit->flip leg is therefore exact here (248 s, no bracket), and wave281
   lesson 4's zero-code half is measurably adopted — the relayed seconds for the other
   fifteen rows are the same evidence (E8, E10, E13).

3. **The flip is one 49 s burst at the pass end, in commit order, and commit->flip is an
   exactly monotone ramp.** The sixteen rows committed 11:11:22-11:14:36Z (194 s span),
   then flipped 11:16:48-11:17:37Z (49 s span, gaps 2,3,3,3,6,3,3,3,5,3,3,3,3,2,3,3 s)
   in exactly the lander's commit order. commit->flip falls monotonically with pass
   position: 326, 297, 281, 277, 255, 248, 244, 238, 234, 231, 221, 215, 198, 191, 187,
   181 s — 15 of 15 steps down, about -9.7 s per position. So the per-row leg encodes
   pass position until proven otherwise, and this row's 248 s is position 6's ramp value,
   not a lander-speed measurement (E10, see table below). The flip burst's 49 s is also
   why the sweep prose can quote a 49 s window at all: the hub flips a pass as one
   wave-wide event.

4. **The honest READY->LANDED bound is [248, 4883] s, 19.7x wide, and its width is the
   pruned builder tip.** The machine-posted READY note carries the builder head's sha12
   after the commit (`burst/supervisor.py:538`, form `superleader/ready_note.py:48-65`);
   that branch is gone, so the note's own instant is unknowable and the only measured
   anchors are the landed commit (11:12:58Z), the freeze sha (09:55:43Z) and the relayed
   flip second (11:17:06Z). Any narrower point figure for this row is not available in
   this clone (E5, E6, E8).

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612130954259bc363`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110-143`).
   A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be
   invisible here (E9).

6. **94.9% of the freeze->done span is pre-commit and still unstamped in its interior.**
   Freeze-sha->commit 4635 s against commit->flip 248 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4) and the build of the 430-line study plus
   its pytest run — none separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no second for them (E12).
   The 78 s filing->freeze leg shows the worktree was cut promptly; the remaining wait
   and build time cannot be split (the burst window 11:00-11:17Z is minute-precision, E2).

7. **The probe minute is not relayed this wave — a measured regression against wave281
   lesson 5.** The fill19i brief quotes the zero-set's values ("stable zero-set: OPEN=0
   each, open total 34") with no second and no probe count, while it does relay flip
   seconds. Probe->refill — the seat-recovery queue metric the zero-set restore
   (open >= 50, every-seat >= 1) depends on — is therefore uncomputable from this brief;
   the honest one-row proxy is flip->refill 409 s (D), stated as a substitute, not as the
   probe metric (E12).

8. **The build leg is 78.6 min (filed->landed 4713 s) against wave281's subject 26.7 min
   (1600 s), a single-pair difference, not a trend.** The payload grew 352 -> 430 lines
   and the sweep windows differ; the leg bundles wake wait, claim, mirror, build and
   pytest and cannot be split in-clone, so no cause is claimed under H03 — the measured
   inputs are the two spans and the line counts (E1, E7, S5, S6).

9. **Eighth wave of the note-chain autocheck family and still no build row.** 0 files in
   `tests/` open a `studies/` file; no test extracts a READY stanza sha from a landed
   payload and resolves it; `git log --all --grep=ready.sha -i` finds only two in-flight
   restate commits (git48, git43), 0 on main. The red inputs are measured and named:
   `c1d3673a` (resolves, tree lacks the payload path), the fatal `burst/t_...` tip, and
   the absent case, which must be reportable, not a pass. Per S02 this row re-routes it
   with its spec rather than ranking it a seventh time (E14, lesson 5 below).

10. **Adoption of the wave281 lessons split cleanly this wave: the two study-side
    disciplines landed, the two relay-side ones split.** Provenance grading (lesson 2)
    is inside the payload's READY stanza (E13); the flip second (lesson 4) is in the
    brief (E8); the READY sha + LANDED sha pair and the probe minute (lesson 5's
    requirement) are still missing (E8, E12). Pass-position pricing (lesson 3) is now
    confirmed at full 16-point monotone resolution, which is only readable because the
    flip second arrived (E10).

11. **The four SL-* build rows in the same pass landed after the subject commit, so this
    worktree's suite includes their tests.** git12 (`7135e27`, 11:13:29Z), git5
    (`6fec698`, 11:13:14Z), git3 (`035e128`, 11:13:51Z) and git7 (`42e1c98`, 11:14:11Z)
    all postdate `8aa0038` (11:12:58Z), so the subject's relayed suite number (5093
    passed, 4 skipped, 312 xfailed) is a floor for this clone, not its count — §CHECK
    re-measures it (E16, S3).

## Pass-position table (measured; the whole sixteen-commit swept pass, one 49 s flip burst)

| # | Seat | Row id | Commit | Commit instant (Z) | Flip second (Z, B) | commit -> flip |
|---|---|---|---|---|---|---:|
| 1 | git9 | `t_261213091914a9e71b` | `9c0e1ae` | 11:11:22 | 11:16:48 | 326 |
| 2 | git21 | `t_2612131007377ea1ea` | `0949480` | 11:11:54 | 11:16:51 | 297 |
| 3 | git30 | `t_261213095428f040c5` | `d6f5c84` | 11:12:13 | 11:16:54 | 281 |
| 4 | git22 | `t_261213100738100e5e` | `c244d6f` | 11:12:20 | 11:16:57 | 277 |
| 5 | git33 | `t_261213091932eb08a8` | `50b3323` | 11:12:48 | 11:17:03 | 255 |
| **6** | **git28** | **`t_2612130954259bc363`** | **`8aa0038`** | **11:12:58** | **11:17:06** | **248** |
| 7 | git27 | `t_261213100742afc201` | `e305ca3` | 11:13:05 | 11:17:09 | 244 |
| 8 | git5 | `t_261213104638117db4` | `6fec698` | 11:13:14 | 11:17:12 | 238 |
| 9 | git31 | `t_261213091928db352b` | `f76859f` | 11:13:23 | 11:17:17 | 234 |
| 10 | git12 | `t_26121309313184cde9` | `7135e27` | 11:13:29 | 11:17:20 | 231 |
| 11 | git24 | `t_261213100740ded474` | `2a74a39` | 11:13:42 | 11:17:23 | 221 |
| 12 | git3 | `t_2612130931256c539b` | `035e128` | 11:13:51 | 11:17:26 | 215 |
| 13 | git7 | `t_261213104640b65536` | `42e1c98` | 11:14:11 | 11:17:29 | 198 |
| 14 | git49 | `t_261213110006173a2b` | `706513b` | 11:14:20 | 11:17:31 | 191 |
| 15 | git25 | `t_2612130954228b470c` | `03f2342` | 11:14:27 | 11:17:34 | 187 |
| 16 | git46 | `t_261213110004a2e0af` | `32b133b` | 11:14:36 | 11:17:37 | 181 |

Every step down (15/15); flip order == commit order; the ramp is -9.7 s per position on
average; commit span 194 s, flip span 49 s, so the hub burns the queue about 4x faster
than the lander commits it.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Finish the relay: put the machine READY sha12 and the LANDED note sha beside the flip second in the brief allocation (zero-code).** Measured: the flip second landed for all sixteen rows this wave (the fill19e parent carried a minute window), and the two remaining NIC legs of the note chain are exactly the machine READY note's builder tip (pruned with `burst/t_2612130954259bc363`) and the sha the LANDED note quotes. With them relayed, the honest bound collapses from [248, 4883] s (19.7x wide) to a point for every future row, and the claim/mirror/SEEN legs stop being the only ungraded interior of the chain. The relay already exists for the flip second, so the cost is the template's two extra fields — and the payload-side READY stanza already carries the freeze sha, so provenance grading is safe. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Restore the probe minute and probe count in the zero-set relay (zero-code) — a measured regression against wave281 lesson 5.** This brief quotes "leader probe stable zero-set: OPEN=0 each, open total 34" with no second and no count, while relaying flip seconds. Probe->refill is the seat-recovery queue metric the zero-set restore (open >= 50, every-seat >= 1) is judged by, and it is uncomputable without the probe's instant; the only substitute available is flip->refill 409 s (D), a different quantity. One line in the same relay that now carries seconds. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Publish pass position beside every per-row leg, and treat the flip burst as one wave-wide event.** Now confirmed at full resolution: with second-precision flips, commit->flip across sixteen rows is exactly monotone (326->181 s, 15/15 steps down, ~-9.7 s/position) and the flip order equals the commit order, so a per-row commit->flip figure without its position is a ramp reading, not a speed. The flip burst (49 s) is also not the landing instant — rows committed 181-326 s earlier. Cost: two columns in the next study's evidence table. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Read a row's landed instant from the commit (M) and the flip (B) only as done_at.** The landed squash second (11:12:58Z here) is the hard anchor for land-rate and gain claims; the hub flip (11:17:06Z) is the completion second and arrives 181-326 s later as one wave-wide burst. A row claiming "landed 11:17Z" is claiming a flip, not a landing. Zero code; decidable from records today. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Re-route — do not re-rank — the note-chain autocheck to a build row, with its red inputs named (S02 split).** Eighth wave: measured here, 0 files in `tests/` open a `studies/` file and no test resolves a READY stanza sha from a landed payload; the two in-flight "restate READY sha" commits are payload-side discipline, not the check. The spec a build row needs, from this row: FILES = a resolver test (parses the READY stanza of a `studies/<slug>.md`, resolves each sha with `git cat-file`/`rev-parse`, red-fails on the fatal tip, the tree-lacks-payload class and the unquoted absent case) plus the `superleader/` scanner that walks `studies/`; red inputs measured here: `c1d3673a` (resolves, tree lacks the payload path), `burst/t_2612130954259bc363` (fatal — the machine tip), git48/git43's unquoted stanzas (absent case). A studies-only row cannot carry the test (the gate's out-of-FILES hold, `superleader/land_gate.py:110-143`), so it is re-routed, not ranked, and its C is a real build row, not a sentence. | 5 | 5 | 5 | 4 | 2 | **21** |

**Winner: lesson 1 first — relay the machine READY sha and the LANDED sha beside the
flip second.** The flip second arriving this wave proves the relay mechanism works; the
same two-field add collapses the 19.7x honest bound to a point for every future audit
and is the cheapest remaining gain in the note chain. Lesson 2 is the one-line repair of
a regression the same relay introduced (tie at 24, ranked second on G). Lessons 3-4 are
the reporting disciplines the second precision made readable; lesson 5 is the re-route
S02 requires, carried with its full spec so the build row is one step.

## Risks

- The flip seconds (11:16:48-11:17:37Z), the sweep prose (15 READY rows / 11:16:54 start)
  and the probe values (OPEN=0 each, open total 34) are brief-relayed (B-tier). If the
  relay misquotes a done second, that row's commit->flip leg and the monotone ramp
  inherit the bias; the landed commit seconds (M) are the only hard anchors.
- Sweep prose says 15 READY rows in 11:16:54-11:17:37Z while the allocation lists 16
  seats with done seconds starting at 11:16:48Z. The one-row / 6 s discrepancy is
  unreconciled in-brief and is reported, not resolved by assumption (E10, E16).
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:145-151`); the 78 s, 4713 s, 248 s and 409 s
  legs inherit that grade for their filing-side endpoints.
- The READY freeze sha's commit instant (09:55:43Z, M) is not the READY note's posting
  second (A for the stanza text): the honest bound [248, 4883] s is stated for that
  reason, and no narrower point is claimed for this row.
- No branch ref or renewal commit survives for the subject row in-clone; a builder
  pre-squash sha, if it existed, is invisible here. No universal claim is made that any
  candidate resolves a particular READY note.
- The 4635 s freeze->commit leg bundles claim, mirror recovery, build of the 430-line
  study and pytest; the split among those is not observable in-clone and is not guessed
  (H03: the measured inputs are stated, no cause is invented).
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (E9).
- Open counts are B-tier and the probe's instant is NIC, so no probe->refill figure is
  asserted for this wave; the 409 s flip->refill proxy is labelled D and is a different
  quantity.
- The subject payload is a study markdown (a wording/rule claim, not a dated fact), so no
  freshness window applies to it; the freshness check in §CHECK applies to this study's
  own dated sources.
- wave281 figures ([105, 1894] s, the 43 s pass, the 09:43-09:44Z minute window, the
  1600 s filed->landed leg) are quoted from the subject payload (tier A) as the parent
  generation's baseline; the two generations' bounds are never pooled.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: sweep 11:16:54-11:17:37Z over fifteen READY rows zeroing sixteen seats; per-row done seconds 11:16:48-11:17:37Z for all sixteen seats (subject 11:17:06Z); leader probe stable zero-set OPEN=0 each, open total 34; burst run 11:00-11:17Z; 22 BURST-404 mirror-pending (fill19g); git8 SL-PLAN landed 08:58:52Z; 0 blocked git | 2026-12-13 | data (0d) | E8, E10, E12, E13, E16 |
| S2 | Landed commit `8aa00383ce56606fce97c0e297452a1be9db8888` and the fifteen sweep neighbours plus two non-swept window commits and the in-flight git43/git48 branch commits; `git show`/`cat-file`/blob replay this run at HEAD `da0c705` | 2026-12-13 | tool/git (0d) | E5-E11, E14-E16, pass table, F1, F3 |
| S3 | Subject payload `studies/git28-wave281-landing-1213.md` (blob `893c48b55018c89611b6401ccae1731e62222d5d`, +430 on landing) — the landed fill19e study, carrying its own READY stanza naming branch `burst/t_2612130954259bc363` and freeze sha `c1d3673a` | 2026-12-13 | tool (0d) | E5, E7, F2, F11 |
| S4 | Freeze sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` = git27's fill19c landed squash on main (another seat's landed work); resolves, ancestor, tree lacks the payload path | 2026-12-13 | tool/git (0d) | E5, F4 |
| S5 | Same-seat prior `studies/git28-wave281-landing-1213.md` (2026-12-13) — bound-vs-point discipline, pass-position pricing, probe->refill, wave281 lesson set and its adoption baseline | 2026-12-13 | tool (0d) | F2, F3, F7, F10, lessons 1-5 |
| S6 | Same-seat earlier `studies/git28-wave279-landing-1213.md` / `studies/git28-wave269-landing-1213.md` (2026-12-13) — READY-point vs bracket discipline, the 5610 s same-class-sha precedent | 2026-12-13 | tool (0d) | F4, lesson 5 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers, READY sha = branch head after commit); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E6 tiering, F6, lesson 1 |
| S8 | `superleader/land_gate.py:110-143` `decide()` — newest READY decides, FIX-after-READY holds, READY names the branch head; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E9, lesson 5 |
| S9 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form, sha cut to 12 hex chars; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5, E6 form, lesson 1 |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes; last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `tests/test_fill23_claim_to_land_1210.py:145-151` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S12 | `datetime` stdlib — leg decomposition, bound and pass-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git28-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave290-landing-1213.md`
  -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130954259bc363 --oneline` (1 line, `8aa0038`);
  `git rev-parse 8aa0038:studies/git28-wave281-landing-1213.md` ==
  `git rev-parse HEAD:studies/git28-wave281-landing-1213.md` (both `893c48b5...`);
  `git merge-base --is-ancestor 8aa0038 HEAD` (exit 0) and `... origin/main` (exit 0);
  `git cat-file -t 8aa0038` (commit, exit 0);
  `git cat-file -t c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (commit, exit 0);
  `git merge-base --is-ancestor c1d3673a... 8aa0038` (exit 0);
  `git ls-tree c1d3673a... studies/git28-wave281-landing-1213.md` (absent, as expected — the
  payload landed later);
  `git rev-parse --verify burst/t_2612130954259bc363` (fatal — the machine READY tip);
  for each of git43/git48's branch commits `git merge-base --is-ancestor <c> HEAD` (exit 1)
- Stand-down: `test -e studies/git28-wave290-landing-1213.md` before this write (exit 1);
  `git log --all --oneline -- studies/git28-wave290-landing-1213.md` (0 lines)

## CHECK output (measured, not claimed; wall freeze `date -u` recorded first line below)

```
$ date -u
Sun Dec 13 12:07:18 UTC 2026          # wall freeze before the commit (this row's session)

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave290-landing-1213.md
43                                    # >= 5 dated sources verified on this final file state

$ python3 tools/study_freshness_check.py studies/git28-wave290-landing-1213.md
studies/git28-wave290-landing-1213.md: dated=21 oldest=2026-12-08 reference=2026-12-13
# exit 0 expected, no STALE

$ git log --all --grep=t_2612130954259bc363 --oneline
8aa0038 SL-GOAL study git28-wave281-landing-1213 [fill19e] (burst agent git28, row t_2612130954259bc363)
# exactly one commit names the subject row -> bounded first-try (E9)

$ git rev-parse 8aa0038:studies/git28-wave281-landing-1213.md ; git rev-parse HEAD:studies/git28-wave281-landing-1213.md
893c48b55018c89611b6401ccae1731e62222d5d
893c48b55018c89611b6401ccae1731e62222d5d
# PASS-EQUIV: landed blob == HEAD blob (E7)

$ git merge-base --is-ancestor 8aa0038 HEAD ; echo exit=$? ; git merge-base --is-ancestor 8aa0038 origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main (E7)

$ git merge-base --is-ancestor c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 8aa00383ce56606fce97c0e297452a1be9db8888 ; echo exit=$? ; git ls-tree c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 studies/git28-wave281-landing-1213.md ; echo "ls-tree exit=$?"
exit=0
ls-tree exit=0
# the freeze sha is an ancestor of the landed commit, and its tree lacks the payload path (E5)

$ git rev-parse --verify burst/t_2612130954259bc363 2>&1 | head -1
fatal: Needed a single revision
# the machine READY note's builder tip is fatal in this clone: the width of the honest bound (E6)

$ for c in 3712871 c400534 9642257 7b2a4eb 043daa6; do git merge-base --is-ancestor $c HEAD; echo "$c on-main=$?"; done
3712871 on-main=1
c400534 on-main=1
9642257 on-main=1
7b2a4eb on-main=1
043daa6 on-main=1
# git43/git48 in-flight fill19e branches: exit 1 each, not swept, not landed at this HEAD (E15)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 93.29s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213112355ac6042` at freeze
`da0c7057e8baef218dbe4e8aec230041b5c2785d` (HEAD at this row's freeze; this READY line
lands in the commit that carries this file, so the line and the sha it names are never
the same object — the structural pattern stated rather than hidden, per the subject
payload's own stanza at `studies/git28-wave281-landing-1213.md`'s §READY). CHECK output:
brief CHECK **43** >= 5 required on this final file; freshness
exit 0 `dated=21 oldest=2026-12-08`, no STALE on this final file; full suite
**5094 passed, 4 skipped, 312 xfailed in 93.29s** (exit 0). The
pre-existing `opencode.json` harness edit present before this row's first edit is left
uncommitted and unstaged. Subject landed commit
`8aa00383ce56606fce97c0e297452a1be9db8888` (git-measured, blob-equal `893c48b5`, ancestor
of HEAD and origin/main, committer 2026-12-13T11:12:58Z); payload-recovered READY freeze
sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (resolves, ancestor of the landed commit,
tree lacks the payload, committer 2026-12-13T09:55:43Z); machine-posted READY sha NIC (no
burst branch survives); hub LANDED second 2026-12-13T11:17:06Z relayed by the fill19i
brief at second precision; honest READY->LANDED bound [248, 4883] s.