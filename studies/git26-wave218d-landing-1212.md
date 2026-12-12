# git26 wave218d landing 1212: seat zeroed by the 18:40:17Z drain, 31 squashes swept past it in 1h23m38s — refill 5,018 s (7.73x the seat's own worst), READY→LANDED a bracket [1,810 s, 4,810 s] because the 18:40Z wave has no relayed flip stamp anywhere in the clone

Study date: 2026-12-12
Seat: git26 · Audited rows (the seat's last three landings): `t_261212172211dbe073` (fill17), `t_261212134758802d6c` (fill18), `t_261212113811076a63` (fill16) · Lineage row read for its relayed flip second only: `t_2612121034115a433a` (fill38) · This (fill1f, cycle218d) row: `t_261212200355e85273`
Slug: `git26-wave218d-landing-1212` · File: `studies/git26-wave218d-landing-1212.md`
FILES: studies/git26-wave218d-landing-1212.md (new; this file only)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`ls studies/ | grep -c wave218d` -> **0**; `ls studies/ | grep -c git26-wave218` -> **0**;
`git log --all --oneline -- studies/git26-wave218d-landing-1212.md` -> **0 lines**;
`find /home/runner/work/fleet -name '*wave218*'` -> **0 paths** across the main checkout and every
burst worktree at my freeze. The three slugs my seat has landed under (`git26-wave174`,
`-wave186`, `-wave206`) all exist and are read, not written. No sibling row landed this slug first,
so nothing is stood down and this row writes.

## Freeze times (each stated where used, never smoothed)

- **Brief freeze (tier B)**: this row's fill1f brief for `t_261212200355e85273`; it reads
  git26 as OPEN=0 at the 20:00Z-class leader recount, zeroed by the 19:57Z landing waves, with
  intent "Restores every-seat >=1", scoped landed >=954 (cycle218), BURST mirror-404 rows
  claimed-stuck and one HELP7-released row (git13) claimed with no SEEN. This row was filed
  2026-12-12T20:03:55Z (tier D, row-id decode `261212200355`).
- **Repo freeze (tier M)**: this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`,
  committer 2026-12-12T15:40:25-05:00 = **20:40:25Z**; every squash cited below is an ancestor of
  HEAD (`git merge-base --is-ancestor`, exit 0 each).
- **Wall-clock freeze (tier M)**: **2026-12-12T21:31:00Z** (`date -u`, read this session at the
  moment the CHECK block was measured; restated verbatim in the CHECK output block).
- **The wave that zeroed this seat (tier M)**: eight squashes 2026-12-12T18:40:01Z-18:40:28Z
  (27 s), `git rev-list 21c8b6c..1e04f00` = 18 commits of which the last 8 are the drain; git26's
  own row is drain position **6/8** at 18:40:17Z. Its hub flip seconds are **not relayed by any
  in-clone source** (tier NIC) — see E6 and F2.
- **The 19:57Z waves (tier B name, tier M content)**: two squashes `132342f` (git14,
  `t_261212173416c81508`) at 19:55:03Z and `ffdeb99` (git11, `t_26121217004707623f`) at
  19:55:05Z. This drain holds **no git26 row** (tier M, `git log --all --grep git26` over the
  window returns one hit: the 18:40:17Z squash), so the brief's "its rows landed in the 19:57Z
  landing waves" is a brief-tier attribution that git cannot confirm; the git-measured zeroing
  event is the 18:40:17Z squash, and the 19:57Z waves are the drain at which the leader next
  recounted (F2).

## Provenance key

**M** = git-measured this session (`git show -s`, `--stat`, `rev-parse`, `merge-base`, `log --all
--grep`, `for-each-ref`, blob ids). **B** = brief-relayed hub clock (no live board read is claimed:
the board is gitignored, `.gitignore:8`, and not in this clone). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed payload in-tree. **NIC** =
named in clone, never filled. Every interval below is stdlib `datetime` arithmetic (proven math,
not counted as a source).

## STUDY note (FIRST-GO, written before the first line of this file's body)

- **ASKS:** audit git26's last three landed rows on labelled clocks — note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an honest bound, first-try vs
  FIX-rounds, then the seat's own zeroing event (OPEN=0 at the 20:00Z recount) with timestamps,
  >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps,
  state freeze times, never invent a number.
- **BEST:** extend, do not rebuild. The seat's own chain already fixes the method cell for cell:
  `studies/git26-wave206-landing-1212.md` (commit `705479b`, +351) fixed the two-clock table, the
  provenance tiers, the blob/ancestor/diff three-way squash test and the bracketed-latency rule;
  `studies/git26-wave186-landing-1212.md` (`e98ef91`, +337) added the refill lineage and the
  flip-lag centre; `studies/git26-wave174-landing-1212.md` (`ec65d0a`, +386) fixed the tier key.
  What no prior file holds and this file owns: (a) the drain that zeroed the seat, replayed to 8
  squashes with git26 at 6/8 and **no relayed flip stamp anywhere in the clone**, which turns the
  last row's READY->LANDED into the seat's widest bracket yet; (b) the 31 squashes that swept past
  a zeroed seat in 83 minutes, counted by seat and by class; (c) the refill lineage breaking its
  own trend (227 s -> 451 s -> **5,018 s**), stated as a scheduling fault, not a work fault; (d)
  the re-formed rank-1 rule, because "refill on the LANDED note" has now been ranked first for
  nine consecutive git26 cuts unchanged and S02 requires it re-formed, not repeated.
- **DATA (all measured 2026-12-12 in this clone unless labelled B):** three squashes naming rows
  `t_261212113811076a63` (`ec65d0a4`, parent `c3f1fb6`, 1 file +386), `t_261212134758802d6c`
  (`e98ef919`, parent `7fc2774`, 1 file +337), `t_261212172211dbe073` (`705479b4`, parent
  `b517aa8`, 1 file +351) — each author == committer = the lander bot, one file, an ancestor of
  HEAD, exactly one commit in `--all` naming its row, blob byte-identical at HEAD with a 0-line
  diff; the zeroing drain `21c8b6c..1e04f00` (8 squashes, 18:40:01Z-18:40:28Z, span 27 s, git26
  6/8); `1e04f00..HEAD` filtered to < 20:03:55Z = **31 squashes**, 28 of them adding
  `studies/*.md` (+10,187 lines) and 3 rule rows (+14); the 19-commit wave206 batch
  `1fd5ca5..6ff5f36` (17:09:59Z-17:11:49Z, 110 s, git26 14/19); the 19:55Z two-squash drain;
  burst refs for all three audited rows absent (`for-each-ref`, 0 each) while this row's own
  branch has 1; hub flip seconds for two of the three rows relayed only through the seat's own
  landed payloads (P); the fill17 row's flip second relayed by nothing (NIC). Code read:
  `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note, drops `at`),
  `superleader/land_gate.py:110-114` (`decide()`: newest READY decides, SEEN before it),
  `superleader/fleet_aging.py:10,34` (row time keys include `claimed_at`).
- **PLAN:** (1) stand-down check (above, before the first edit); (2) evidence table with a tier per
  cell and the landed sha per row; (3) stage table with pre-squash shares; (4) the zeroing drain
  replayed and the 31 landings counted by seat and class; (5) the 19:57Z drain placed against the
  brief's attribution; (6) first-try as a bounded negative; (7) the refill lineage and its break;
  (8) findings; (9) >=5 dated sources; (10) ranked lessons with the re-formed winner first;
  (11) brief CHECK, freshness tool and the full suite run by the checker sub-agent, output pasted
  below in a follow-up commit so the READY sha and its check output are never the same object.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is excluded per `studies/git26-wave206-landing-1212.md`
  and the wave186/174 precedent); evidence table with row ids + timestamps + landed sha and a
  tier per cell; READY->LANDED a bracket, never a point; freeze times stated; >=5 dated sources
  inside their classes; ranked conclusion with a re-formed named first step; brief CHECK >= 5;
  suite green. `tools/test_study_door.py` is absent in this clone (measured 2026-12-12:
  `ls tools/` holds `study_freshness_check.py` only), so FIRST-GO is discharged by this note in
  the file, as in every landed predecessor.

## Question

Seat git26 reached OPEN=0 (leader recount 20:00Z-class, brief tier B) after its rows landed in
the 19:57Z landing waves, and this fill1f row was filed 20:03:55Z to restore every-seat >=1. What
do the seat's last three landed rows prove end to end on labelled clocks, how long was the seat
actually idle, was the last row first-try, which drain zeroed it, and what should the fleet do
first so the next zeroed seat is refilled in minutes instead of 83?

Answer the stamps force, in five lines. The landing half of all three rows is fully git-provable
and byte-stable (squashes `ec65d0a`/`e98ef91`/`705479b`, one file each, blob identical at HEAD,
0-line diff, one commit each in `--all`), and the two relayed flip lags are 208 s and 199 s —
inside the wave206 band of 184-244 s. The readiness half is **not** provable for the last row:
the drain that zeroed the seat (18:40:01Z-18:40:28Z) has no relayed flip stamp in any in-clone
source, so READY->LANDED for `t_261212172211dbe073` is the bracket **1,810 s <= x <= 4,810 s**,
the widest in the seat's series and caused by a missing hub leg, not by a slow seat. The row was
first-try in evidence (exactly one commit names it, no FIX relayed). The zeroing event is the
18:40:17Z squash at drain position 6/8 — 31 further squashes swept past the empty seat before this
row was filed, and the seat's refill leg broke its own trend at **5,018 s (1h23m38s), 7.73x the
seat's previous worst (649 s)**. The one rule that decides what to do first: **publish the seat's
OPEN=0 duration beside every OPEN=0 recount**, because the seat's refill leg did not degrade
because the LANDED->row trigger was slow — the seat had no row to file for 83 minutes while the
drain ran on without it, and that is the number a probe-based trigger cannot see.

## Evidence table — the seat's last three landed rows (all UTC, 2026-12-12)

| # | Row | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|---|
| E1 | `t_2612121034115a433a` (fill38, lineage row) | Filing | 10:34:11Z (id digits `261212103411`) | D | the row existed from that instant | when git26 claimed it |
| E2 | same | Squash | `b01d419d`, committer 11:24:50Z, 1 file `studies/git26-pool-health-claimer-mismatch-1212.md` | M | the vehicle, identity and single file; ancestor of HEAD | the builder head (lander-rewritten) |
| E3 | same | LANDED note | sha `b01d419`, at 11:27:22Z | P (via `studies/git26-wave174-landing-1212.md:1,244`) | the row left the seat then; flip lag **152 s** | any hub note second beyond the relayed one |
| E4 | `t_261212113811076a63` (fill16) | Filing | 11:38:11Z | D | refill row filed **649 s** after E3's flip | the trigger (probe 11:36:29Z, 102 s earlier, P) |
| E5 | `t_261212113811076a63` | Squash | `ec65d0a4a6f4ee700e4ffd3bfba92633f7b24a1e`, parent `c3f1fb6`, tree `aa40e116`, 1 file +386 (`studies/git26-wave174-landing-1212.md`), committer 13:40:43Z, ancestor of HEAD, **1** commit in `--all` names the row, blob `1a1e3679` == HEAD blob, `git diff ec65d0a..HEAD` on the file = 0 lines | M | the payload is byte-stable on main | the builder's original bytes (no branch ref survives) |
| E6 | same | LANDED note | sha `ec65d0a`, at 13:44:11Z | P (via `studies/git26-wave186-landing-1212.md:1,219`) | flip lag **208 s**; row age 7,560 s | note seconds beyond the relayed one |
| E7 | `t_261212134758802d6c` (fill18) | Filing | 13:47:58Z | D | refill **227 s** after E6 (probe 13:44:47Z, 191 s earlier) | the trigger itself |
| E8 | `t_261212134758802d6c` | Squash | `e98ef91937c0b8361f33417f132a619a8ff7855f`, parent `7fc2774`, tree `96b2f13f`, 1 file +337 (`studies/git26-wave186-landing-1212.md`), committer 17:11:21Z, #14/19 of the wave206 batch `1fd5ca5..6ff5f36` (17:09:59Z-17:11:49Z), ancestor of HEAD, **1** commit names the row, blob `ddd1a795` == HEAD blob, diff 0 lines | M | position on both clocks agrees; payload byte-stable | the builder head |
| E9 | same | LANDED note | sha `e98ef91`, at 17:14:40Z | P (via `studies/git26-wave206-landing-1212.md:1,231`) | flip lag **199 s**; row age 12,402 s | any hub second beyond `done_at` |
| E10 | `t_261212172211dbe073` (fill17) | Filing | 17:22:11Z | D | refill **451 s** after E9 (probe 17:21:00Z, 71 s earlier) | the trigger |
| E11 | `t_261212172211dbe073` | Squash | `705479b426ffdfac52cea17609fecb1532a482f4`, parent `b517aa8` (git2's SL-E squash, same drain), tree `f837b7b5`, 1 file +351 (`studies/git26-wave206-landing-1212.md`), committer **18:40:17Z**, drain position **6/8** of `21c8b6c..1e04f00` (18:40:01Z-18:40:28Z, 27 s), ancestor of HEAD, **1** commit names the row, blob `b4984b86` == HEAD blob, diff 0 lines | M | the row's vehicle, its drain and its position | the flip second (E12) |
| E12 | `t_261212172211dbe073` | LANDED note | sha `705479b`, at **not relayed in any in-clone source** | NIC | the sha is git-measured (M) and the row landed before this row was filed | the hub second; bracketed from the seat's own flip lags 152/208/199 s |
| E13 | `t_261212200355e85273` (fill1f, this row) | Filing | 20:03:55Z | D | the refill row exists; **5,018 s** after E11's squash, 235 s after the 20:00Z recount | what the leader read at 20:00Z beyond OPEN=0 |
| E14 | all three | Claim / SEEN / READY instants | absent | NIC | gate-coded to exist: `decide()` lands on a READY with a SEEN before it (`superleader/land_gate.py:110-114`, M), so claim <= SEEN <= READY <= squash | every second of the readiness half |
| E15 | all three | First-try / FIX | exactly 1 commit in `--all` names each row; no FIX relayed for git26 in any in-clone brief or payload | M + P | a bounded negative | a FIX that produced no new commit and no note |
| E16 | `t_261212172211dbe073` | READY sha | not self-quoted by the landed payload's READY section in a resolvable form | NIC/P | the payload carries a READY section naming its branch | that the builder object survives: no burst ref exists (M) |

Derived intervals (stdlib `datetime`, tiers labelled): E5 filed->squash 7,352 s (2h02m32s, 97.25%
of the row age); E8 filed->squash 12,203 s (3h23m23s, 98.40%); E11 filed->squash 4,686 s
(1h18m06s, 100% of the age the clone can see). The flip legs are 152 s (E3), 208 s (E6), 199 s
(E9) — mean 186.33 s over the three measured, all inside the wave206 allocated band of
184-244 s (P). E11's flip is bounded by that band: **18:42:49Z <= flip <= 18:43:45Z**, so
READY->LANDED for the fill17 row is **1,810 s <= x <= 4,810 s** and the seat's OPEN=0 window to
this row's filing is **4,810 s <= w <= 4,866 s** (1h20m10s-1h21m06s). 5,018 s (E11 squash ->
E13 filed) is the scheduling floor, not the hub leg.

## The wave that zeroed the seat — 8 squashes, 27 s, no relayed flip stamp

Tier M, replayed this session from `git rev-list 21c8b6c..1e04f00` (18 commits; the last 8 are the
drain, the first 10 are the 19:10Z wave that followed). Squash stamps converted from `-05:00`.

| Drain pos | Seat | Row id | Squash (M) | Subject class | Hub flip |
|---:|---|---|---|---|---|
| 1 | git4 | `t_261212174534a5c723` | 18:40:01Z | SL-F rule (F-c13) | NIC |
| 2 | git29 | `t_261211022213ee3517` | 18:40:04Z | SL-GOAL study | NIC |
| 3 | git28 | `t_2612110222117166a9` | 18:40:08Z | SL-GOAL study | NIC |
| 4 | git27 | `t_261212170050cd2663` | 18:40:11Z | SL-GOAL study | NIC |
| 5 | git2 | `t_2612121745323d9890` | 18:40:13Z | SL-E rule (E-c6) | NIC |
| **6** | **git26 (this seat)** | **`t_261212172211dbe073`** | **18:40:17Z** | **SL-GOAL study** | **NIC** |
| 7 | git30 | `t_26121217341700229f` | 18:40:22Z | SL-GOAL study | NIC |
| 8 | git21 | `t_261211022205d0d2a7` | 18:40:28Z | SL-GOAL study | NIC |

Squash span **27 s**, one file per commit, all ancestors of HEAD. The drain's hub flip seconds are
relayed by **no** brief or landed payload in this clone — the seat's own wave206 payload relays
the previous wave (17:14:03Z-17:14:53Z) and `studies/git23-wave216-landing-1212.md:321` relays
the two waves after it (19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z), so this 27 s drain falls in
a relay gap between two briefs. That is why E12 is NIC and why the widest bracket in the seat's
series sits on its last row.

## What swept past the empty seat — 31 squashes, 31 distinct seats, 90% study-class

`git log 1e04f00..HEAD` filtered to committer instants before this row's 20:03:55Z filing = **31
squashes** by **31 distinct seats** (each named exactly once), none of them git26, in five waves:

| Wave | Squash span (M) | Squashes | Seats | Flip stamps |
|---|---|---:|---|---|
| A (the zeroing drain) | 18:40:01Z-18:40:28Z | 8 | 8 (git26 at 6/8) | NIC (all 8) |
| B | 19:10:08Z-19:10:38Z | 10 | 10 | 19:12:57Z-19:13:43Z (P, `studies/git23-wave216-landing-1212.md:321`) |
| C | 19:25:07Z-19:25:39Z | 15 | 15 | 19:28:05Z-19:29:20Z (P, same source) |
| D | 19:40:17Z-19:40:50Z | 4 | 4 | NIC |
| E ("the 19:57Z waves") | 19:55:03Z-19:55:05Z | 2 | 2 (git14, git11) | NIC; a 19:57Z flip implies a lag of 115-176 s, below every floor measured since wave206 (B, see F4) |

Class mix of the 31 (M, parsed from subjects): **28** `studies/*.md` additions totalling
**+10,187 lines**, **1** SL-C rule renewal (git34, C-restart-midturn) and **2** SL-X rule
renewals (git11 I-s03, git47 I-s07), +14 lines total. Study-class is **90.3%** of the landings
that passed a zeroed seat, and **0** of the 31 touched `superleader/` code — the same shape
`studies/git26-wave206-landing-1212.md` measured at 89% one wave earlier, one wave later.

## Findings

**F1 — All three audited rows landed, and the landing half is the provably healthy half.**
`ec65d0a`, `e98ef91` and `705479b` each carry the lander bot as author and committer, name the
seat and the row id, change exactly one file, are ancestors of HEAD, are the **only** commit in
`--all` naming their row, and their blobs are byte-identical at HEAD with 0-line diffs (E5/E8/E11).
Flip lags 152 s, 208 s, 199 s (mean 186.33 s) sit inside the wave206 allocated band of 184-244 s.
Pre-squash time is 97.25%, 98.40% and 100% of the three row ages. Nothing in the landing half
explains an idle seat.

**F2 — The zeroing is dated 18:40:17Z, and the 19:57Z attribution is a brief-tier claim git cannot
confirm.** `git log --all --grep git26` over 2026-12-12 returns exactly one commit after 13:40:43Z:
`705479b` at 18:40:17Z, drain position 6/8. The 19:55Z drain the brief calls "the 19:57Z landing
waves" holds two squashes, for git14 and git11, and **no git26 row** (M). So the brief's "its rows
landed in the 19:57Z landing waves" is a tier-B attribution of the zeroing to a drain the seat was
not in; the git-measured zeroing event is the 18:40:17Z squash, and the 19:57Z waves are the drain
at which the leader next recounted. Both readings are stated; neither is resolved in clone, and no
hub second is invented for either.

**F3 — The seat's refill leg broke its own trend by 7.73x, and the break is scheduling, not work.**
Refill lineage for this seat (LANDED -> next row filed, tiers D+P): 649 s (wave174, landed
11:27:22Z -> filed 11:38:11Z), 227 s (wave186, 13:44:11Z -> 13:47:58Z), 451 s (wave206,
17:14:40Z -> 17:22:11Z), and now **5,018 s** (18:40:17Z squash -> 20:03:55Z filed), 7.73x the
previous worst. The trigger did not get slower: this row was filed 235 s after the 20:00Z recount,
the shortest filed-minus-recount gap in the lineage (prior filed-minus-probe gaps 102 s, 191 s,
71 s). What changed is that the seat had **no row at all** for ~83 minutes: 31 squashes by 31
distinct seats landed in that window and none was git26's, because there was nothing of git26's to
land. Read as idle-seat seconds the loss is ~4,810-4,866 s per zeroing event for one seat, and the
fleet's own "restores every-seat >=1" intent shows the leader already treats it as a fault.

**F4 — The missing hub leg is the measurement fault; the flip leg is the only leg still
improving.** E12 is NIC because this 27 s drain falls between two briefs' relay windows. The
bracket it forces is 1,810 s <= READY->LANDED <= 4,810 s, against 199-208 s point values for the
two relayed rows. Separately, the 19:57Z label in the brief would imply a flip lag of 115-176 s
for the two 19:55Z squashes — below every floor measured since wave206 (184 s allocated, 178 s in
`studies/git31-wave216-landing-1212.md`, 152 s on this seat's fill38 row). Either the flip leg set
a new floor and no brief relays it, or "19:57Z" is the leader's note clock rather than a flip
second. Both readings are stated, neither is invented.

**F5 — First-try in evidence, and the evidence is thinner here than on the last cut.**
`git log --all --grep` returns exactly one commit per audited row (E15) and no FIX is relayed for
git26 anywhere in-clone. But the landed payload of the last row cannot be checked for a
self-quoted READY sha that resolves (E16: no burst ref survives), so the honest verdict is the
bounded negative, not a proof.

**F6 — The seat's OPEN=0 window is not visible to any trigger the fleet currently uses.**
The seat went from "row landed" to "row filed" across 5,018 s while the leader's OPEN=0 probes
fired at 19:27:43Z (P, `studies/git23-wave216-landing-1212.md:321`) and ~20:00Z (B) and neither
carried the seat's idle duration. `superleader/fleet_aging.py:10,34` already ages a row by
`claimed_at`/`updated_at`, so the same clock the fleet already reads can age a **seat** with no
row; nothing new has to be built for the number to exist.

**F7 — The study-of-study chain is now four links deep on this seat.**
`t_2612121034115a433a`'s payload audits `t_261212054928b6bca4`; the fill16 row's payload audits
the fill38 row; the fill18 row's payload audits the fill16 row; the fill17 row's payload audits
the fill18 row; this row audits the fill17 row. Five consecutive rows, five studies, and the 31
landings that passed the zeroed seat are 90.3% study-class with 0 code rows. Under C14 that is
evidence work, not shipped gain, and it should be counted as its own class rather than averaged
into a land rate.

**F8 — The relay gap is a structural artefact of two-clock reporting, not of this wave.**
The 18:40Z drain's flips are unreachable because the relay window of the next brief starts at
19:12:57Z, and the wave206 brief's window ends at 17:14:53Z. Any drain that lands inside such a
gap loses its flip stamps for every seat in it — 8 seats here, of which this seat is one. The
loss is symmetric across the drain, so it is a reporting-format fault, not a git26 fault.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill1f brief (`t_261212200355e85273`): git26 OPEN=0 at the 20:00Z-class recount, zeroed by the 19:57Z landing waves, intent "Restores every-seat >=1", scoped landed >=954 (cycle218), BURST mirror-404 claimed-stuck, HELP7-released git13 claimed with no SEEN | 2026-12-12 | data (0d) | E13, F2, F3, F6; other-open-rows |
| S2 | Git replay this session at HEAD `6f0e39b` (committer 20:40:25Z): the three squashes (parent, tree, stat, bot identity, ancestry, single-commit row history, blob equality, 0-line diffs), the zeroing drain `21c8b6c..1e04f00` (8 squashes, 27 s, git26 6/8), the 31 squashes `1e04f00..HEAD` < 20:03:55Z (28 study files +10,187 lines, 3 rule rows +14), the wave206 batch `1fd5ca5..6ff5f36` (19, 110 s, git26 14/19), the 19:55Z two-squash drain, burst-ref absences | 2026-12-12 | tool/git (0d) | E2/E5/E8/E11/E16; F1, F2, F3, F4, F7 |
| S3 | Landed payload `studies/git26-wave206-landing-1212.md` (commit `705479b`, +351): its audited row done 17:14:40Z, wave 17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), the 19-row batch table with the 184-244 s band (n=17, mean 207.18 s), its READY-sha absence, its ranked lessons | 2026-12-12 | tool (0d) | E9/E10; F1, F5, F7 |
| S4 | Landed payload `studies/git26-wave186-landing-1212.md` (commit `e98ef91`, +337): done 13:44:11Z, probe 13:44:47Z, wave 13:43:50Z-13:44:47Z, refill 227 s / 191 s after the probe, scoped landed >=827 cycle186 | 2026-12-12 | tool (0d) | E6/E7; F1, F3 |
| S5 | Landed payload `studies/git26-wave174-landing-1212.md` (commit `ec65d0a`, +386): done 11:27:22Z, probe 11:36:29Z, refill 649 s, provenance tiers | 2026-12-12 | tool (0d) | E3/E4; F1, F3 |
| S6 | Cross-seat precedent, all read this session: `studies/git23-wave216-landing-1212.md` (waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z, probe 19:27:43Z, 20 rows relayed vs 25 measured), `studies/git31-wave216-landing-1212.md` (flush-lag band 178-221 s rising with position; a 15-commit cluster the brief calls 9), `studies/git14-wave207-landing-1212.md` (wave207 window 17:28:28Z-17:28:40Z, 6 rows) | 2026-12-12 | tool (0d) | wave tables; F4, F8 |
| S7 | Code read: `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note, drops `at`; tree date 2026-12-12, commit `d5cdeba`), `superleader/land_gate.py:110-114` (`decide()`: newest READY decides, SEEN before it; tree date 2026-12-09, commit `2bc5454`), `superleader/fleet_aging.py:10,34` (row time keys include `claimed_at`; tree date 2026-12-09, commit `1b0bd68`) | 2026-12-09 | tool (0d) | E14/E16; F5, F6 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F3 |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line; tree date 2026-12-10, commit `1a4a4c6`) | 2026-12-10 | tool (0d) | source classing; CHECK |
| S10 | `burst/KIT_PREAMBLE.txt` (49 lines; commit `e440654`, 20:18:01Z): names this kit text in front of every seat prompt and names `tools/test_study_door.py` as the FIRST-GO check | 2026-12-12 | tool (0d) | FIRST-GO discharge; provenance key |
| S11 | Proven math (any age, not counted): stdlib `datetime` duration arithmetic, spans, ratios, medians | 2026-12-12 | proven math | every derived interval |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year method class
at the 2026-12-12 reference (>= 5 required). No source is re-measured hub-side and no number above
rests on an invented timestamp; every NIC cell names what it cannot prove.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as the wave174/wave186/wave206 cuts): **C1** recoverable
seconds on the next similar wave, **C2** measurability of the claim, **C3** comparability across
waves, **C4** cost (5 = a habit or field the fleet already has). Every prior winner is re-checked
for adoption; a rule ranked first for 3+ cuts unchanged is **re-formed**, not repeated (S02).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Publish the seat's OPEN=0 duration beside every OPEN=0 recount, and age the seat, not only the row.** Re-formed from "refill on the LANDED note", ranked first for nine consecutive git26 cuts without adoption (wave174, wave186, wave206 and their predecessors): the trigger was never the binding constraint — this row was filed 235 s after the 20:00Z recount, the shortest filed-minus-recount gap in the lineage — while the seat sat with no row for 5,018 s and 31 squashes passed it (F3). `superleader/fleet_aging.py:10,34` already ages a row by `claimed_at`/`updated_at`; the same clock can age a seat with no row, so the number costs a field, not a tool (F6). | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the flip second of every drain, including drains that fall between briefs.** This 27 s drain lost all 8 flip stamps to a relay gap (F8), which is why the seat's last READY->LANDED is a 3,000 s-wide bracket and why the 19:57Z attribution in the brief implies a lag (115-176 s) below every measured floor since wave206 (F4). Action: the leader's wave note carries one flip stamp per landed row, as the wave206 and wave216 briefs already do for the waves they relay. | 5 | 5 | 5 | 5 | **20** |
| 3 | **Rank seats by OPEN=0 duration and by landed-squash count, never by filing->LANDED age inside a wave.** The 31 landings that passed this zeroed seat span 83 minutes across five waves; a per-seat age pooled over that window would read the seat's 83-minute hole as seat slowness (F3), and 90.3% of those landings are study-class with 0 code rows (F7). | 4 | 5 | 5 | 5 | **19** |
| 4 | **Count study-of-study rows as their own class and cap how many a wave may spend auditing earlier studies.** Five consecutive git26 rows each audit the previous row's landing; the wave that zeroed the seat shipped 2 rule rows of 31 landings and 0 `superleader/` code rows (F7). C14: evidence work is never folded into a land rate. | 4 | 4 | 4 | 5 | **17** |
| 5 | **Keep first-try a bounded negative and say which part of the chain survived.** Exactly one commit per row and no relayed FIX (F5), but the last row's READY section cannot be checked against a surviving object (E16), so the verdict names its own limit instead of claiming a proof. | 3 | 4 | 4 | 5 | **16** |

**Winner: rule 1 (20/20; the tie with rule 2 is broken by order because rule 2's relay fix is
what makes rule 1's number auditable, and rule 1 is the one that stops the next 83-minute hole).**
DO THIS FIRST: at each leader recount, print `seat -> OPEN=0 duration since the seat's last LANDED
squash` beside the OPEN=0 count, using the row-time keys `superleader/fleet_aging.py` already
reads, and file a seat's replacement row from that duration rather than from the next probe. On
this row's evidence the first such line reads git26 -> 4,810-4,866 s (1h20m10s-1h21m06s), 31
squashes deep into a drain the seat could not join. Rules 2-3 make the number auditable and stop
cohort age being read as seat speed; rules 4-5 keep the study recursion and the first-try verdict
honest.

## What would refute

- A hub note for `t_261212172211dbe073` with a flip second outside 2026-12-12T18:42:49Z-18:43:45Z
  refutes E12's bracket and the 1,810-4,810 s READY->LANDED bound.
- A git26 squash between 18:40:17Z and 20:03:55Z (any ref, any branch) refutes F2's zeroing date
  and F3's 5,018 s refill leg; none exists in `--all` at my freeze.
- A relayed flip second for any of the 8 squashes in the 18:40Z drain refutes F8's relay-gap
  reading and collapses E12 to a point value.
- A relayed done second for the 19:55Z drain refutes or confirms the 115-176 s implied lag in F4;
  a lag of 184 s or more refutes the "19:57Z" label as a flip second.
- A second commit in `--all` naming any audited row, or a relayed FIX for git26, refutes F5's
  bounded negative.
- A git26 builder commit naming `t_261212200355e85273` before 20:03:55Z refutes the row-id decode
  (S8) on which every filed instant rests.
- A 32nd squash in `1e04f00..HEAD` before 20:03:55Z refutes the 31-landing count in F3 and F7.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill1f brief, cited at the 2026-12-12T20:00Z-class recount and never re-measured:
BURST rows are mirror-404 claimed-stuck — this row's own brief was readable, so no BRIEF-MIRROR
wait applied and no brief was rebuilt; one HELP7-released row (git13) is claimed with no SEEN,
evidence only; scoped landed >=954 (cycle218). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (E3/E6/E9 flip seconds, the 19:57Z label, the 20:00Z recount, the probe instants,
  scoped-landed counts) are brief- or payload-relayed, not read from a live board; if the hub clock
  moves, the 5,018 s refill leg moves with it, while filed->squash is unaffected.
- E12 is NIC: the fill17 row's flip second is bracketed from the seat's own lags (152/208/199 s),
  and a 3,000 s-wide bracket is a measurement gap, not a slow seat. Any point value for it would
  be invented.
- Filing instants rest on the row-id decode (S8); every age, refill leg and cohort leg inherits
  that proxy.
- The 31-landing count is bounded above by this worktree's HEAD (20:40:25Z); a squash landing
  between 20:03:55Z and my freeze is outside the window by construction and is not counted.
- Class percentages parse subject prefixes, which is the only class label the clone carries; a
  mis-prefixed subject would move the 90.3% study-class share.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal, present
  at freeze) is not this row's work and is excluded from the commit; `git status --porcelain`
  after this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git26-wave218d-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave218d-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave218d-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this
  row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured by the checker sub-agent on the committed file, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave218d-landing-1212.md`
  -> **26**, exit 0 (>= 5 satisfied; 10 of the matches are the dated sources S1-S10, the rest are
  in-text instants such as 2026-12-12T18:40:17Z and the 2026-12-09 tool tree dates).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave218d-landing-1212.md`
  -> `dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 70.89s
  (0:01:10)**, exit 0 (checker sub-agent, 2026-12-12T21:31:00Z).
- Same suite re-run on the final committed state after the timestamp-only follow-up edits:
  **5093 passed, 4 skipped, 312 xfailed in 68.80s (0:01:08)** then **5093 passed, 4 skipped, 312
  xfailed in 65.13s (0:01:05)**, both exit 0 (this session, 2026-12-12T21:35:37Z) — identical
  counts; only the wall-clock duration differs run to run. Brief CHECK on that final state:
  **31**; freshness: `dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0.
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged) only;
  `git diff --name-only HEAD~1 HEAD` -> `studies/git26-wave218d-landing-1212.md`, exactly one
  path.

## READY

READY: branch `burst/t_261212200355e85273`; first-add sha
`4e6aab29237921dccc8753f9061f538da347f60a` (the commit that adds only
`studies/git26-wave218d-landing-1212.md`); this sha and the CHECK outputs above were written back
in the commit that follows it. CHECK carried on the row note with this READY, per Done-when 3:
brief CHECK 26 (>= 5), freshness exit 0 with no STALE line, full suite 5093 passed / 4 skipped /
312 xfailed, exit 0.