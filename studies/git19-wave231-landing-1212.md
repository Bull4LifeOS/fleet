# git19 wave231 landing audit: row `t_2612121933057c15d2` filed 19:33:05Z (BURST-404 origin) -> SEEN+READY todo 22:02:44Z -> squash `a117055` 22:11:08Z (pos 6/12, pass C) -> LANDED 22:15:01Z — flip lag 233 s; the brief-404 mirror stall is 8979 s = 92.41 % of the row's 9716 s age and 92.24 % of the eleven-row drain (11/11 rows price it); READY->LANDED is a [233 s, 9716 s] band because the row branch is pruned; first-try-in-evidence; the landed blob still carries three `PENDING` check values — 1 of 12 in this drain, 11 of 12 measured

Slug: `studies/git19-wave231-landing-1212.md` · Study date: 2026-12-12 · Seat: git19
This row: `t_2612122219327d87a3` (SL-GOAL fill11, cycle231 replacement; filed
2026-12-12T22:19:32Z by row-id decode). Subject row: `t_2612121933057c15d2`
(SL-GOAL fill6, cycle216b replacement; filed 2026-12-12T19:33:05Z by row-id
decode; done 2026-12-12T22:15:01Z per this brief), which delivered
`studies/git19-wave216b-landing-1212.md` and landed as squash `a117055`.

Date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days
before the study date); method sources after 2024-12-12 (2 years); proven math
flagged any age and not counted (bare years, never `YYYY-MM-DD`).

## Stand-down (Done-when 0) and the brief CHECK, red first

Stand-down measured before this write (M, this run): `git log --all --
studies/git19-wave231-landing-1212.md` returns 0 commits, `ls studies/ | grep -c
git19-wave231` = 0, and a repo-wide grep for `wave231` returns 0 files — the
nearest slug is this seat's own `git19-wave216b-landing-1212.md` (the subject
of this audit); `studies/git19-wave216-landing-1212.md` does not exist at HEAD
and its `git log --all` is empty. So this file is new and no
other row landed it first: **no stand-down**. git3's and git13's fill11 rows own
different slugs (`studies/git3-wave231-landing-1212.md`,
`studies/git13-wave231-landing-1212.md`), neither of which is in this clone
(`git log --all` = 0 for both paths) and no branch for either id exists, so no
collision — and the git3/git13 rows this drain did land are this brief's own
fill5b/fill1g allocations (E8), not their fill11 rows. This brief is readable
(no mirror-404 symptom), so no
BRIEF-MIRROR wait applies.

Brief CHECK (Done-when 1 floor, this run): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave231-landing-1212.md` counted on
the final content of this file in the Check lines section below; the floor is
>= 5 and the Sources section carries S1-S15.

## Freeze times

Every number below is stamped with the clock it came from; the clocks are never
mixed.

- Subject row filed (D, row-id decode `t_2612121933057c15d2`; the landed payload
  names its own branch at `:405-411`, P): 2026-12-12T19:33:05Z.
- The zeroing that created the subject row (B via the landed payload `:41-44`
  and `:62-66`, P): leader recount 2026-12-12T17:01:00Z, OPEN=0 for each of five
  seats; wave-216b squashes 2026-12-12T19:25:24Z-19:25:35Z; `done_at`
  2026-12-12T19:28:43Z-19:29:07Z; the fill6 rows were filed 238 s after the
  last flip (D on P).
- The subject row's BURST-404 origin (B, this brief): the note chain began with
  a brief-404 claim; the seat did not work. Mechanism measured at this HEAD: on
  401/403/404 the seat notes `BURST ...: the brief <rel> is not readable by this
  seat (HTTP <code>); the row waits until its brief_rel names a brief the seat
  can read` and returns `nobrief` (`burst/supervisor.py:470-476`, M).
- SEEN+READY in todo (B, this brief): 2026-12-12T22:02:44Z. The BRIEF-MIRROR
  instant is not named by this brief, so the mirror leg is priced as ONE leg
  (filed -> SEEN) and cannot be split into placement vs cadence (NIC — the exact
  gap `studies/git17-pool-health-mirror-lag-1212.md` ranks first).
- Drain pass C (M, replay of `0ab3f99..3d33a76` = 33 first-parent commits, all
  `SL-GOAL` class by `%s`, 0 other): cluster A 21:40:24Z-21:40:53Z (7 commits,
  29 s span); cluster B 21:55:08Z-21:56:10Z (14 commits, 62 s); cluster C
  22:10:42Z-22:12:17Z (12 commits, 95 s). Inter-cluster gaps 875 s and 872 s;
  the whole pass runs 33 commits / 1913 s = 1.03 commits per minute.
- Subject landing squash (M): `a117055a9d624c2b37cbe0e8b5fd256eafa53236`,
  committer 2026-12-12T22:11:08Z (recorded `17:11:08 -0500`), parent `f7e9a0f`
  (git30's squash, 22:11:04Z), child `190c64a` (git36's squash, 22:11:13Z),
  1 file / +428.
- Subject LANDED note `done_at` (B, this brief): 2026-12-12T22:15:01Z; the
  note's own sha is hub-side NIC.
- Leader probes (B, this brief): 2026-12-12T22:14:18Z and 2026-12-12T22:16:43Z,
  OPEN=0 for each of the eleven seats at both probes.
- This row's own chain: filed 2026-12-12T22:19:32Z (D), 251 s after the wave's
  last flip (D); worktree branch `burst/t_2612122219327d87a3` created
  2026-12-12T22:32:38Z from `origin/main` `d419ab7` (R, `git reflog show
  --date=iso HEAD`), dispatch gap 786 s (D).
- Repo freeze for this study (M): HEAD `d419ab76626c1807884f75edb92e390739c2475a`
  (git44's fill19 wave-216 study), committer 2026-12-12T22:26:07Z; wall-clock
  freeze re-stamped in the READY line below.
- Board freeze: the board is not in this clone (`.gitignore:8` excludes
  `.superleader/`; `git ls-files .superleader` = 0) and `notes_of` drops the
  note `at` (`burst/supervisor.py:102-106`), so no hub second is recomputed here
  and none is invented.

Provenance key: **M** = measured in this clone this run (`git show`, `git log`,
`git cat-file`, `git rev-parse`, `git fsck`, `git reflog`, `date -u`, tool runs);
**B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = stdlib
arithmetic on labelled inputs, recomputed this run; **R** = reflog-measured;
**P** = quoted by a landed payload and re-resolved this run; **NIC** = not in
this clone, reported absent and never interpolated.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check
(`burst/KIT_PREAMBLE.txt:17`); measured this run, `tools/` holds only
`study_freshness_check.py`, and the same gap is ridden by the seat's
wave-204b/216b studies and the git17 pool-health study. The study door is
therefore satisfied by this in-file note, written before the first edit to this
file.

- **ASKS.** The brief's common audit for my own just-landed row: the note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at; READY->LANDED latency; first-try or
  FIX-rounds; then >= 5 dated sources and a ranked fleet lesson (first = do
  first). Constraints: cite row ids + note timestamps, state freeze times, never
  invent numbers; one file per seat; date sources 60 d / 2 y / proven math any
  age, named.
- **BEST.** Best available evidence, in order: the landing squash that names the
  row id (`git show -s a117055`, M), the 33-commit drain replay with all three
  cluster stamps (M), the landed blob itself and its quoted inner chain (P,
  re-resolved), the 11 sibling landed blobs' Check sections (M), `git branch` /
  `git fsck` for any recoverable pre-squash tip (M), the live SEEN/READY posting
  lines in the supervisor (M-mechanism), and the git17 mirror-lag study for the
  priced-mirror-leg precedent (M-text). The hub note seconds and the READY sha
  are NIC by construction, so those legs are graded absent, never guessed.
- **DATA.** The freeze table above: subject filed 19:33:05Z (D); BURST-404
  origin (B, mechanism M at `:470-476`); SEEN+READY 22:02:44Z (B); squash
  `a117055` 22:11:08Z (M); LANDED 22:15:01Z (B); probes 22:14:18Z / 22:16:43Z
  (B); this row filed 22:19:32Z (D), worktree created 22:32:38Z (R).
- **PLAN.** Write this one file on the seat's own template (the fill6 payload's
  section order, the freshest M/R/B/D/P/NIC tiers), grade every leg, publish
  READY->LANDED only as a band with floor and ceiling, measure the check-state
  of all 12 cluster-C blobs, run the brief CHECK, the freshness tool and the
  full suite through the checker, fill the measured outputs into this file, commit
  only this file, and restate the resolved READY sha in a follow-up commit.
- **DONE-10/10.** (1) Stand-down measured, no stand-down. (2) Evidence table
  covers claim/BURST-404 -> SEEN -> READY -> LANDED with per-leg tiers and the
  full 40-hex LANDED sha. (3) READY->LANDED published as a band with floor and
  ceiling reasons; no point value invented. (4) First-try verdict stated as
  first-try-in-evidence with the hub FIX history labelled NIC. (5) >= 5 dated
  sources, each inside its class, freshness exit 0. (6) Ranked conclusion with
  criteria stated before scoring, first = do first, plus a first executable
  step. (7) Every row id cited with its note timestamp or decode; freeze times
  stated per clock. (8) The brief CHECK's own output recorded, >= 5. (9)
  `git status` shows only this file added; the harness's own `opencode.json`
  rewrite never staged. (10) Full suite green with its last line recorded; READY
  note carries branch/sha + CHECK output.

## Question

For row `t_2612121933057c15d2` (git19, SL-GOAL study fill6, flipped at
22:15:01Z): what is the full claim/BURST-404 -> SEEN -> READY -> LANDED chain
with timestamps and the LANDED sha; where did the row's 9716 s actually go; was
the row first-try or did it take FIX rounds; and what ranked fleet lesson
follows for the next wave?

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave216b-landing-1212.md`
  at `a117055` (P, read in full this run): its freeze times (`:34-67`), its
  E9/E10 READY-NIC analysis, F1 (a landed blob with `PENDING` check values that
  no gate can see), F2 (the band), its ranked conclusion option A (land the
  measured CHECK outputs inside the pushed tip) and its first executable step (a
  drain-replay test that fails red on a `PENDING`/deferred Check section). This
  study tests both: the fault repeated on this row's own landing (E14), and the
  prescribed test is still absent (E15).
- `studies/git17-pool-health-mirror-lag-1212.md` (M-text, read this run): git7's
  priced mirror leg 1771 s = 64.0 % of BURST->READY; ranked lesson 1 = stamp the
  mirror batch on the BRIEF-MIRROR note (batch id + mirror instant); finding 4 =
  the currency key conflates a location with a version. Its own honest negative
  was that only 1 of 3 seats priced a mirror leg; this drain prices 11 of 11
  (tier B on the SEEN stamp) and is the wave-scale case that study lacked.
- `studies/queue-drain-rate-1210.md` (M-text, named not re-done): the
  drain-rate-per-minute framework and the pass-gap measurement this row's cluster
  cadence extends.
- `studies/filing-claim-latency-1210.md` (M-text): E4 records the fill8
  BRIEF-MIRROR notes at +625 s to +627 s after filing — the mirror cadence
  precedent this wave's 8979 s leg dwarfs.
- `studies/git19-wave216b-landing-1212.md:210-226` (P): the wave-216b relayed
  cohort (n=19 lags 169-221 s, median 187 s; ages 3445-147079 s) used as the
  comparison class in the cross-checks below — never pooled with this cohort.

## Evidence table — subject row `t_2612121933057c15d2` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity | `t_2612121933057c15d2`, git19, SL-GOAL study fill6, cycle216b replacement; filed 19:33:05Z | D (+P `:405-411`) | the row and its filing second, from the id and the payload's own READY line | the claim second (hub, NIC) |
| E2 | The zeroing that created the row | recount 17:01:00Z OPEN=0 x5; wave-216b squashes 19:25:24Z-19:25:35Z; `done_at` 19:28:43Z-19:29:07Z; subject filed 238 s after the last flip | B (via payload) + D | the replacement was real, not a duplicate claim | which agent claimed the seat first (NIC) |
| E3 | BURST-404 origin | the note chain began with a brief-404 claim; the seat did not work. Mechanism at this HEAD: `burst/supervisor.py:470-476` notes `BURST ...: the brief <rel> is not readable by this seat (HTTP <code>)` and returns `nobrief`; `:626-627` sets `tries[k] = 2` so the row comes back only when `brief_rel` changes or a FIX comes | B (brief) + M (mechanism) | the stall's coded cause is the brief mirror, not seat failure | the 404 instant itself and the mirror instant (NIC) |
| E4 | SEEN+READY in todo | 2026-12-12T22:02:44Z. Live mechanism: the seat runs `python -m pytest -q -p no:cacheprovider` in its worktree and, when rc=0, posts `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:530,537-538`) | B (brief) + M (mechanism) | the SEEN and READY notes exist, carry the pytest line and the 12-hex sha, and coincide on one stamp here | the note texts, their `at`, and the 40-hex READY sha (NIC: `notes_of` drops `at`, `.gitignore:8`) |
| E5 | The payload | `studies/git19-wave216b-landing-1212.md` at `a117055`: 428 lines added / 0 deleted by `git show --numstat`, `wc -l` = 427 because the blob's last line carries no trailing newline; blob `b2bff096fc3e446f5c62d36a4e9b7ccaa9d53f52` equal at `a117055` and HEAD | M | byte-stability: the landed artifact is what this clone reads | any pre-squash draft state (branch pruned) |
| E6 | The payload's own Check lines | three `PENDING` values at its landed lines `:390`, `:393`, `:401` (brief CHECK, freshness, full suite) — the seat's own F1 from wave-216b, shipped again by this row | M | the checker's measured outputs never entered the pushed tip | whether the supervisor's branch pytest ran green — the SEEN note only (NIC) |
| E7 | Landing squash | `a117055a9d624c2b37cbe0e8b5fd256eafa53236`, committer 22:11:08Z, parent `f7e9a0f` (git30, 22:11:04Z), child `190c64a` (git36, 22:11:13Z) | M | the landing identity and its second; the row-id pairing | the push second and the READY sha (NIC) |
| E8 | Drain position | 6 of 12 in cluster C (22:10:42Z-22:12:17Z); the eleven brief rows sit at positions 1-9, 11 and 12 — git1's fill5b row occupies position 10 and is not allocated to this brief | M | batch position inside the wave-231 drain | the lander's scheduling intent |
| E9 | LANDED note `done_at` | 2026-12-12T22:15:01Z; the note's own sha is hub-side | B (this brief) | the flip second on the board clock | the LANDED note's text/sha in-clone (NIC) |
| E10 | Flip lag (commit -> LANDED) | 233 s (22:15:01Z - 22:11:08Z) | D on M+B | a point latency on two named clocks | nothing about READY |
| E11 | READY | the hub note `READY <branch> <sha12>` (`burst/supervisor.py:537-538` format); its `at` and full sha are NIC; the payload's READY line names only the branch (`:405-411`, P) | NIC (+P for the branch name) | the READY existed and preceded the squash (mechanism) | the READY second or sha |
| E12 | READY -> LANDED | band [233 s, 9716 s]: floor = flip lag (the READY precedes the squash the lander rewrites), ceiling = filed->LANDED (the READY cannot precede filing); width 9716 s | D on M+B (+P for the mechanism) | an honest bound with both reasons named | any point value; the kept-tip ceiling is unavailable (E13) |
| E13 | Tip recoverability | no ref for the row anywhere (`git branch -a --list '*t_2612121933057c15d2*'` = 0); `git fsck --unreachable --no-reflogs` empty; the squash has ONE parent, so the row's own commits are not in mainline | M | why E12's ceiling is the filing, not a kept tip | what the pre-READY amends were (NIC) |
| E14 | Check-state of the drain | 11 of 12 cluster-C blobs carry measured Check sections; only this subject's carries three `PENDING` (E6). Re-measured at HEAD: the subject content passes (brief CHECK 38 dated lines; freshness `dated=15 oldest=2026-12-12 reference=2026-12-12`, exit 0), and today's suite is green | M | the loss was the record, not the work | whether the seat's branch run recorded the same numbers (NIC) |
| E15 | Enforcement | `tools/` holds only `study_freshness_check.py` (measured, `ls tools/`); `tests/` holds 392 tracked `.py` tests (416 with `tests/audit/`), of which 18 assert an *embedded* STUDY_TEXT's Check-lines anchors and 2 assert a `SUITE_LINE_PENDING` placeholder is absent from a fixture text (`tests/test_landed_plus_blocked_seat_1210.py:319`, `tests/test_first_of_burst_profile_1210.py:524`) — none reads a landed blob; `tests/test_verify_burst_results.py` carries `tools/verify_burst_results.py`'s source between BEGIN/END markers with a per-branch `check_present` Y/N verdict, but neither the tool nor its snapshot `docs/burst_results_verified.md` is in this checkout | M | the prescribed drain-replay red test is still absent two waves on, and the one verifier that prices a missing check output is not in-tree | what a gate would have caught for the other eleven rows |
| E16 | First-try or FIX-rounds | exactly one mainline commit names the row (`git log --all --grep` = 1, `a117055`); this brief relays no FIX; the hub FIX history is NIC (E11) | M + B | first-try-in-evidence | a per-row PASS: K05 never engaged because no FIX note is evidenced |
| E17 | This row's own chain | fill11 row `t_2612122219327d87a3` filed 22:19:32Z (D), 251 s after the wave's last flip; worktree created 22:32:38Z from `d419ab7` (R) | D + R | the replacement lag and the dispatch gap for the handoff | this row's future landing (not yet at this freeze) |

## Chain arithmetic (D, computed this run — disjoint clock legs only)

| Leg (one named clock each) | Seconds | Share of filed->LANDED | What sits in it |
|---|---:|---:|---|
| filed (D) 19:33:05 -> SEEN+READY todo (B) 22:02:44 | 8979 | 92.41 % | the BURST-404 mirror stall: no worktree, no agent turn |
| SEEN+READY (B) 22:02:44 -> squash (M) 22:11:08 | 504 | 5.19 % | seat work, tests, push, queue |
| squash (M) 22:11:08 -> LANDED (B) 22:15:01 | 233 | 2.40 % | the lander's flip |
| filed -> LANDED total | 9716 | 100 % | 2 h 41 m 56 s |

The row is mirror-dominated, and so is its whole drain (wave shares below): the
flip is 2.40 % of this row's clock, so a tool that optimises the lander's flip
optimises 2.40 % of it. The seat-turnover legs are fast at both ends: the
subject was filed 238 s after the wave-216b last flip (E2), and this fill11 row
was filed 251 s after the wave-231 last flip (E17) — refill is not the
constraint either.

## Wave position — the eleven allocated rows, replayed from git this run

Squashes from the drain replay (M); `done_at` and the SEEN+READY stamps from
this brief (B); filed seconds are row-id decodes (D); lags, stalls and ages are
D on those labelled inputs.

| Pos | Seat | Row id | Fill | Squash (M, Z) | done_at (B, Z) | SEEN todo (B, Z) | stall (s) | work (s) | flip lag (s) | row age (s) |
|---:|---|---|---|---|---|---|---:|---:|---:|---:|
| 1 | git14 | `t_2612122000539ec22a` | fill2c | 22:10:42 | 22:14:44 | 21:56:24 | 6931 | 858 | 242 | 8031 |
| 2 | git13 | `t_261212201808471538` | fill1g | 22:10:46 | 22:14:47 | 21:56:41 | 5913 | 845 | 241 | 6999 |
| 3 | git25 | `t_2612121930168f24d9` | fill19 | 22:10:53 | 22:14:49 | 22:02:14 | 9118 | 519 | 236 | 9873 |
| 4 | git31 | `t_261212204406ee442e` | fill3b | 22:10:59 | 22:14:53 | 22:02:16 | 4690 | 523 | 234 | 5447 |
| 5 | git30 | `t_261212184922dddc35` | fill7 | 22:11:04 | 22:14:57 | 22:02:23 | 11581 | 521 | 233 | 12335 |
| 6 | git19 | `t_2612121933057c15d2` | fill6 | 22:11:08 | 22:15:01 | 22:02:44 | 8979 | 504 | 233 | 9716 |
| 7 | git36 | `t_261212195809230e78` | fill4b | 22:11:13 | 22:15:04 | 22:03:16 | 7507 | 477 | 231 | 8215 |
| 8 | git37 | `t_26121219581061e07b` | fill4b | 22:11:20 | 22:15:06 | 22:03:20 | 7510 | 480 | 226 | 8216 |
| 9 | git40 | `t_26121219581218e68d` | fill4b | 22:11:31 | 22:15:09 | 22:03:24 | 7512 | 487 | 218 | 8217 |
| 11 | git3 | `t_261212173414ba2553` | fill5b | 22:11:59 | 22:15:16 | 22:08:57 | 16483 | 182 | 197 | 16862 |
| 12 | git32 | `t_2612121930202eb6b1` | fill19 | 22:12:17 | 22:15:21 | 22:09:12 | 9532 | 185 | 184 | 9901 |

Position 10 (git1, `t_2612121734128bdb7c`, fill5b, squash `5ce9b4c` 22:11:46Z) is
in the same cluster but is not allocated to this brief, so its `done_at` and
SEEN stamp are NIC and it is excluded from every series below.

Wave arithmetic (D): flip lags 184-242 s, median 233 s, mean 225.0 s; stalls
(filed -> SEEN) 4690-16483 s, median 7512 s, every one of the eleven inside the
class; work (SEEN -> squash) 182-858 s, median 504 s; ages 5447-16862 s, median
8217 s, spread 3.10x because the drain mixed old rows (git3 filed 17:34:14Z,
4 h 41 m old) with fresh ones (git31 filed 20:44:06Z, 1 h 30 m old). Wave
clock shares: stall 92.24 %, work 5.38 %, flip 2.38 %. Squash span 95 s against
flip span 37 s (ratio 0.39) with 0 order inversions across the eleven; flip gaps
run 2-7 s (mean 3.7 s). Cluster cadence across the whole pass: 875 s and 872 s
gaps between three bursts, 33 commits in 1913 s = 1.03 commits per minute.

## Cross-checks (two cohorts, never pooled)

- Flip lags 184-242 s here against the wave-216b relayed cohort's 169-221 s
  (median 187 s, B via `studies/git19-wave216b-landing-1212.md:210-226`): the two
  bands overlap, 10 of 11 of this wave's lags sit above that median (only the
  184 s tail does not) and 8 of 11 above the cohort's 221 s maximum, and no
  pooled mean is computed.
- Ages 5447-16862 s here against the wave-216b six's 7613-8720 s (spread 1.15x):
  this drain is older and 2.7x wider because it flushed a backlog that included
  rows filed before 18:00Z; the wave-216b six were all filed inside 19 minutes.
- Span ratio 0.39 here against 2.18 there: the flip span is not a fixed multiple
  of the squash span, so neither number may be read as the lander's per-flip cost
  (F3).
- The seat's mirror precedent: `studies/filing-claim-latency-1210.md` E4 prices
  the fill8 BRIEF-MIRROR cadence at +625 s to +627 s after filing, and
  `studies/git17-pool-health-mirror-lag-1212.md` prices git7's mirror leg at
  1771 s. This wave's per-row stall (median 7512 s) is 4.2x that worst priced
  leg, so the mirror leg is not one seat's bad luck at this depth.

## Findings (first = do first)

**F1 (5). The brief-404 mirror stall is 92.24 % of a whole drain's clock, and
this is the first wave where every row prices it (11 of 11).** Every one of the
eleven rows carries a filed->SEEN stall of 4690-16483 s (median 7512 s) against
a seat-work leg of 182-858 s; the coded cause is measured at this HEAD, not
inferred: on 401/403/404 the seat notes BURST with "the brief <rel> is not
readable by this seat", returns `nobrief` with no worktree and no agent turn, and
`tries[k] = 2` keeps it out until `brief_rel` changes or a FIX comes
(`burst/supervisor.py:470-476,591-592,626-627`). The cap key is
`(row id, newest_fix, brief_rel)`, so a brief rewritten in place under the same
rel stays invisible — the same defect shape as `notes_of` dropping `at`
(`:102-106`) and `Hub.brief` keeping only `body` (`:96-99`). git17's study could
price 1 of 3 seats (1771 s, 64 % of its BURST->READY); this drain prices 11 of 11
and is the wave-scale case that study asked for. Score 5/5/5/4.

**F2 (5). The check-state leg improved to 11 of 12 measured, and the one deferred
blob is the row that prescribed the fix.** At this HEAD the twelve cluster-C
blobs carry measured Check sections for git14, git13, git25, git31, git30,
git36, git37, git40, git1, git3 and git32 — and three `PENDING` values for this
subject (`:390`, `:393`, `:401`: brief CHECK, freshness, full suite). The
wave-216b cut was 2 of 6 deferred, so the cohort is improving, but no gate can
see the remaining one: the land gate reads notes only
(`superleader/land_gate.py:110-159`), the red drain-replay test this seat
prescribed two waves ago does not exist (E15), and `tools/` still holds only
`study_freshness_check.py`. The content was fine when re-measured today (E14), so
the fleet lost a record, not a result. Score 5/5/4/5.

**F3 (4). The flip is fast and its lag is poll delay; the burst cadence is the
real rhythm.** Flip gaps run 2-7 s and the flip span (37 s) is smaller than the
squash span (95 s), so per-flip handling is not the cost — the 233 s median lag
is the lander's delay between the push burst and the board flip. The decreasing
lag ramp across the burst (242 s at position 1 to 184 s at position 12) is the
arithmetic consequence of 0 order inversions plus that compression (95 s of
squashing compressed into 37 s of flipping over 10 gaps = 5.8 s per gap), not a
scheduler signal, and it is reported as arithmetic only. The bursts themselves sit
875 s and 872 s apart with 1.03 commits per minute across the pass. Score 4/5/4/4.

**F4 (4). Refill stayed at 251 s and the probes agree with git within a
minute.** This fill11 row was filed 251 s after the wave's last flip, the same
class as the seat's own priced refills — 238 s after the wave-216b last flip
(`studies/git19-wave216b-landing-1212.md:57`) and 277 s after the wave-204b last
flip (`studies/git19-wave204b-landing-1212.md:308-310`); the leader
probes at 22:14:18Z and 22:16:43Z read OPEN=0 at both, and the first probe sat 26 s
before the flip batch began — the board lags git by roughly two to four minutes at
the flip, which is the flip leg, not a seat-idle gap. Any fleet theory that treats
refill as the bottleneck is measuring the wrong leg, as in the seat's wave-204b
and 216b cuts. Score 4/5/4/5.

**F5 (4). The artifact resolved its own deferred landing sha, and the blob is
byte-stable.** The payload's READY line names only the branch and defers the sha
(`:405-411`, P); the row-id -> squash pairing resolves it to the full 40-hex
`a117055a9d624c2b37cbe0e8b5fd256eafa53236` with blob `b2bff096fc3e...` equal at
the commit and HEAD (E5, E7; M). Quoting the payload's own older HEAD would have
been wrong for the same reason the seat's F3 named last wave. Score 5/5/4/5.

**F6 (3). First-try-in-evidence, and the missed amendment is not a FIX round.**
One mainline commit names the row and no FIX is relayed, but the hub FIX history
is NIC (E11) and the pre-READY amends are unrecoverable (E13), so this is not a
per-row PASS. The unmeasured Check section is a missed amendment, not a send-back:
no FIX note exists, so K05 never engaged. Score 4/4/4/4.

**F7 (3). The READY band's width is a statement about the stall, not about the
lander.** The band is [233 s, 9716 s] and 8979 s of that width is the mirror
stall, so publishing the band without the stall split would mis-attribute 92.4 %
of the row's age to the landing path — the same mis-attribution the git17 study
warned about when it ranked the mirror stamp first. The band stays honest here
because every leg carries its own tier and the stall leg is named separately
(E3-E4, E12). Score 4/5/4/5.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best; the seat's wave-216b shape):
CLOCK — keeps git and hub clocks separate and named; EVID — decidable from
row-id-keyed stamps and files already in the repo; COST — cycles/rows saved on
the next study; REUSE — uses existing gates, blobs, notes and tools, builds no new
module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Stamp the mirror batch on the BRIEF-MIRROR note (batch id + mirror instant) and digest the brief into the retry key.** The stall is 92.24 % of this drain and 11 of 11 rows price it (F1); without the stamp the 8979 s leg cannot be split into placement vs cadence and the cause cannot be attributed (git17 lesson 1). The digest (`sha256(body)`, stdlib `hashlib`) added to the key at `burst/supervisor.py:591-592` re-arms the cap exactly once on an in-place rewrite, as a new `brief_rel` does today (winner) | 5 | 5 | 5 | 4 | **19** |
| 2 | B. **Land the measured CHECK outputs inside the pushed tip — a `PENDING` in a landed blob is a failed Done-when 3 that no gate can see.** Enforce it with the drain-replay test that fails red on a landed studies blob whose Check section is `PENDING`/deferred (red today on `a117055`, green on the other eleven cluster-C blobs) (F2, E15) | 5 | 5 | 4 | 4 | **18** |
| 3 | C. **Keep the row branch and reflog until after the flip, and publish READY->LANDED only as a band with its floor and ceiling named** (F7: the prune costs the 9716 s-wide ceiling, and 8979 s of it is stall) | 5 | 5 | 4 | 4 | **18** |
| 4 | D. REJECTED: quote a point READY->LANDED from a gitignored board; treat the `PENDING` blob as a pass; count the missed amendment as a FIX round; pool this cohort with the relayed n=19 cohort; or attribute the 242->184 s lag ramp to the lander's scheduler | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** F1 decides it: every other leg is already provable from row-id
stamps, the squash and the byte-stable blob (E5, E7), the READY leg is honestly a
band (E12) and the check-state leg costs evidence rather than clock (F2) — but the
mirror stall is 92.24 % of the drain's time, it is the one leg whose second is
not recorded anywhere in the fleet, and its coded cause is already localised to
three measurable lines (`burst/supervisor.py:95-99`, `:591-592`, `:626-627`). B
follows because A's saving is only visible on rows that also land their evidence;
C keeps the remaining latency honest; D is refuted by E11-E16 and by F3's
arithmetic.

### First executable step (follow-up builder row)

Row 1: add the BRIEF-MIRROR stamp to the seat's note path in `burst/supervisor.py`
— when a brief that 404'd becomes readable, note `BRIEF-MIRROR <batch> <at>` next
to the existing BURST note at `:470-476` — plus `tests/test_brief_mirror_stamp_1212.py`
(no trading import) that drives a stub hub through 404 -> mirror -> readable and
asserts the note carries both the batch id and the instant, failing red without
them; green after the writer lands. This is the cheapest primitive that makes every
future mirror-lag claim decidable, it costs one note field and no board-side change,
and it converts this wave's 11 tier-B stalls into tier-M splits.
Row 2: add `digest = sha256(body)` (stdlib `hashlib`) to the currency key at
`:591-592` so a brief rewritten in place re-arms the cap exactly once, with the
same test extended to the in-place-rewrite case.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30,73-77,152-155`, reference 2026-12-12)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill11 brief | 2026-12-12 | row `t_2612122219327d87a3` brief | data (0 d) | the eleven `done_at` and SEEN+READY stamps, the 404-origin labels, the two leader probes, other open rows; E3/E4/E9, wave table |
| S2 | Landing squash, measured | 2026-12-12 | `a117055a9d624c2b37cbe0e8b5fd256eafa53236` (`git show -s --numstat`) | tool (60 d) | E5/E7/E8/E10: identity, 22:11:08Z committer, parent `f7e9a0f`, 428/0 lines |
| S3 | Wave-231 drain replay | 2026-12-12 | `git log --first-parent --reverse 0ab3f99..3d33a76` = 33 commits; all `SL-GOAL` by `%s`; three cluster stamps | tool (60 d) | E8, cluster spans 29 s / 62 s / 95 s, gaps 875 s and 872 s, 1.03 commits per minute |
| S4 | The landed artifact (the audit subject's payload) | 2026-12-12 | `studies/git19-wave216b-landing-1212.md` at `a117055` (blob `b2bff096fc3e...`) | tool (60 d) | E5/E6/E11/E12/E14: `:34-67` freeze times, `:390-401` `PENDING`, `:405-411` READY line, `:210-226` cohort bounds |
| S5 | Sibling landed blobs' Check sections | 2026-12-12 | `3a08b5a`, `629e4e1`, `0340e38`, `6e65602`, `f7e9a0f`, `190c64a`, `60b43ae`, `bbda4ad`, `5ce9b4c`, `91db2a8`, `3d33a76` | tool (60 d) | E14/F2: eleven measured Check sections against the subject's three `PENDING` |
| S6 | Re-measurement of the subject content at HEAD | 2026-12-12 | `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on `studies/git19-wave216b-landing-1212.md`; `python3 tools/study_freshness_check.py ... --today 2026-12-12` | tool (60 d) | E14: the content was checkable; only the record was lost |
| S7 | Row-id decode convention | 2026-12-12 | `t_<yymmdd><hhmmss><suffix>` filed-second decode | method (2 y) | E1/E2/E17 and every filed second in the wave table, labelled D, never a board claim |
| S8 | This row's reflog | 2026-12-12 | `git reflog show --date=iso HEAD` | tool (60 d) | E17: worktree branch created 22:32:38Z from `d419ab7`, dispatch gap 786 s |
| S9 | Tip-recoverability search | 2026-12-12 | `git branch -a --list '*t_2612121933057c15d2*'` = 0; `git fsck --unreachable --no-reflogs` empty; one-parent squash | tool (60 d) | E13: why the READY ceiling is the filing |
| S10 | Push-path and stall code | 2026-12-12 | `burst/supervisor.py:96-99` (`Hub.brief` keeps `body`); `:102-106` (`notes_of` drops `at`); `:470-476` (BURST 404 -> `nobrief`); `:526-529` (the `BURST ... no change after N s` stall-cut); `:530,537-538` (pytest then SEEN/READY); `:591-592,610,626-627` (retry key, `tries[k] = 2`) | method (2 y) | E3/E4/E11/F1 mechanisms, each read at this HEAD this run |
| S11 | Land gate and prune code | 2026-12-12 | `superleader/land_gate.py:110-159` (notes only, no tests); `superleader/branch_prune.py:317-367` (safe `git branch -d` sweep) | method (2 y) | E13/F2 mechanisms: why nothing between worktree and squash sees the check state |
| S12 | Freshness tool | 2026-12-12 | `tools/study_freshness_check.py:4-9,30,73-77,152-155` | tool (60 d) | the age-class rule and output format applied to this file |
| S13 | The seat's wave-216b study | 2026-12-12 | `studies/git19-wave216b-landing-1212.md:210-226` (relayed cohort), `:227-290` (F1-F7), `:291-328` (ranked conclusion) | tool (60 d) | the relayed n=19 cohort (never pooled), the F1-F7 findings and ranked conclusion this study tests |
| S14 | The mirror-lag pool-health study | 2026-12-12 | `studies/git17-pool-health-mirror-lag-1212.md` (git7's 1771 s leg = 64.0 %; ranked lesson 1) | tool (60 d) | F1/F7: the priced-mirror-leg precedent and the stamp primitive this wave extends |
| S15 | Drain-rate and filing-latency studies | 2026-12-12 | `studies/queue-drain-rate-1210.md`; `studies/filing-claim-latency-1210.md` (E4, fill8 mirror notes +625 s to +627 s) | tool (60 d) | the drain-rate framework and the mirror-cadence comparator for F1/F3 |

Dated tally: S1-S15 = 15 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg-share = leg / age; mean and
median of eleven labelled lags, stalls and ages; the order-inversion test; bounds
containment; the 5.8 s per gap compression identity 95 - 37 over 10 gaps; the
3.10x and 4.2x ratios of labelled spans; row-id decode by fixed field offsets.

## Risks and open questions

- The hub's claim/BURST-404/SEEN/READY/LANDED note seconds and the READY sha are
  NIC in this clone (`.gitignore:8`; `notes_of` drops `at`). If the board is ever
  exported, E11/E12 tighten from a band to a point; until then no point is
  written.
- The mirror leg is priced as ONE leg (filed -> SEEN, tier D on B) because this
  brief names no BRIEF-MIRROR instant. Its split into placement vs cadence is the
  follow-up row's Row 1, not a guess made here.
- The eleven `done_at` and SEEN stamps come from this brief (B) while the drain
  replay supplies the squashes (M); a later re-relay would supersede the B cells.
- git1's position-10 row is excluded from every series because this brief does
  not allocate it; its `done_at` is NIC, not interpolated.
- Whether the supervisor's branch pytest ran green for the subject is evidenced
  only by the hub SEEN note (NIC); the row's reaching verdict `ready` and the land
  require it mechanically (`burst/supervisor.py:530-538`), but the note text is
  not in the clone and is not quoted.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`, named at
  `burst/KIT_PREAMBLE.txt:17`) does not exist in this checkout (measured:
  `ls tools/` shows only `study_freshness_check.py`); this row rides the in-file
  STUDY note, the same ride as the seat's wave-216b, 216b-sibling and git17
  precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- BURST rows still claimed on brief-404 mirror (fill10 / fill3d / fill13
  briefs): this brief is readable, so no BRIEF-MIRROR wait was taken; nothing
  rebuilt.
- git26 fill7 row `t_261212184914dc27ee`: the BURST rc0 "no change after N s"
  stall-cut (`burst/supervisor.py:526-529`) stays open for the lead. Its own
  squash `ba2021b` landed 22:25:33Z, after this brief's freeze, so the lead's row
  is evidence only here.
- Scoped landed >= 997 (cycle231) — context only; this study adds no count of its
  own.

## FILES

`studies/git19-wave231-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave231-landing-1212.md` -> `45` (exit 0; floor >= 5 met,
  Sources S1-S15).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave231-landing-1212.md --today 2026-12-12` ->
  `studies/git19-wave231-landing-1212.md: dated=17 oldest=2026-12-12
  reference=2026-12-12` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave231-landing-1212.md` -> 0
  commits before this write.
- Subject identity: `git show -s a117055` -> committer 2026-12-12T22:11:08Z,
  parent `f7e9a0f`, 1 file / +428; `git merge-base --is-ancestor a117055 HEAD`
  rc=0; `git rev-parse a117055:studies/git19-wave216b-landing-1212.md` =
  `git rev-parse HEAD:studies/git19-wave216b-landing-1212.md` =
  `b2bff096fc3e...`.
- Check-state of the drain: of the twelve cluster-C blobs, eleven carry measured
  Check sections and one (`a117055`, this subject) carries three `PENDING` values
  at its `:390`, `:393`, `:401`.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  95.19s (0:01:35)` as the last independent re-run of the final content (exit 0);
  the row's own first run recorded identical counts in 93.10s (0:01:33), so the
  pass/skip/xfail numbers are stable across runs and only the wall-clock
  duration differs.
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite is never staged — the `.gitignore:5`
  `opencode.json` rule is inert for it because the file is tracked
  (`git ls-files opencode.json` = 1 path), it was already modified before this
  row's first edit, and the harness re-wrote it at 22:46:42Z during this turn.

## READY line

READY burst/t_2612122219327d87a3 — branch `burst/t_2612122219327d87a3`; the
commit that added this file's complete content is
`5df9e95c9c1ec242e6f5447fe2689b7a69a204f1` (12-hex `5df9e95c9c1e`, 1 file / +481
/-0, verified with `git show --stat`), and the branch head the supervisor pushes
is the last commit on this row, resolvable in-clone at any later freeze with
`git rev-parse HEAD`. The follow-up commits on this row touch only this READY
section and nothing else in the tree (verified: `git log --stat
5df9e95c9c1e..HEAD` lists this file only), so the content sha and the pushed tip
sha are both recoverable without a board lookup. The supervisor posts it as
`READY burst/t_2612122219327d87a3 <sha12>` (`burst/supervisor.py:538`). The
CHECK outputs above go on the row note with the READY, per Done-when 3, and the
suite pass count travels on the closing RESULT line.

## Row handoff note (for row `t_2612122219327d87a3`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the fill11 wave's git19 landing
  from git and the byte-stable landed blob (hub NIC by construction), publish the
  chain with per-leg tiers and READY->LANDED as a band, price the mirror stall
  against the whole drain, rank the lesson with criteria first, and land one file
  with measured checks.
- First executable step (ranked option A, Row 1): the BRIEF-MIRROR stamp on the
  seat's note path plus a red-first test that fails without the batch id and the
  instant; Row 2: `sha256(body)` in the retry key at `burst/supervisor.py:591-592`.
- Only file changed by this row: `studies/git19-wave231-landing-1212.md` (new).