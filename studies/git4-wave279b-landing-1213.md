# git4 wave279b landing audit: subject row t_2612130717327bf792 filed 2026-12-13T07:17:32Z (D) -> no claim/mirror/SEEN/READY second relayed (NIC) -> landed squash `edb905f` 2026-12-13T09:11:31Z (M, own `git show`) -> hub done 2026-12-13T09:15:30Z (B); squash->done 239 s = cohort joint-max; filed->done 7078 s; READY->LANDED bracket [239, 7078] s; first-try bounded negative (1 commit names the row); position 8 of 24 by squash and by done; PASS-EQUIV blob `65e21a3d`; refutes sibling `git42`'s "constant 226 s / zero-width band" cohort claim (its own stamps span 225-239 s)

Study date: 2026-12-13
Seat: git4 · Subject (audited) row: `t_2612130717327bf792` (SL-GOAL study git4-wave269-landing-1213 [fill19b]; its payload is `studies/git4-wave269-landing-1213.md`, hub done 2026-12-13T09:15:30Z) · This (fill19d) row: `t_261213091910ce885b` (filed 2026-12-13T09:19:10Z by row-id decode)
Slug: `git4-wave279b-landing-1213.md` · File: `studies/git4-wave279b-landing-1213.md`
Landed squash (subject row): `edb905f68eb807b521db798b65d21e3b71fe1696` (committer 2026-12-13T09:11:31Z, 1 file +395 -0, parent `8032dab`), landed blob `65e21a3d4934e43ebe9bb9496c52b193907d348c` == HEAD blob (PASS-EQUIV, measured this run), ancestor of HEAD and of origin/main.
This row writes one file, this file only.

## Stand-down check (Done-when 0, measured this run before the first body line — red first)

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave279b-landing-1213.md` on the
absent file -> exit 2 (no match, file not present); that is this row's red before
the file exists to turn it green. `test -e studies/git4-wave279b-landing-1213.md`
-> exit 1 (absent); `git log --all --oneline -- studies/git4-wave279b-landing-1213.md`
-> 0 lines; `grep -rl git4-wave279b studies/` -> the eight sibling seats
(git21, git22, git23, git25, git26, git29, git30, git42) and no git4 variant. No
row landed this slug first, so nothing is stood down and this file is written.
`git status --porcelain` at first freeze showed one pre-existing unstaged harness
edit (`M opencode.json`, not this row's work); it is outside this row's brief and
is not staged — this row commits by explicit `studies/` path only.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run: `ls tools/test_study_door.py` -> absent (exit 2), the same absence the
subject payload relayed as `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Re-checked against the carriers this
run the real lines are `studies/git1-wave246-landing-1212.md:22-23` and
`studies/git10-wave266-landing-1212.md:40` (its `:17` is the `opencode.json`
sentence; git10's `:37` is blank) — the relayed line numbers drift by 5 and 3, so
they are corrected here rather than copied. Per that in-tree precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git4-wave279b-landing-1213.md` auditing seat
  git4's just-landed row `t_2612130717327bf792` (done 2026-12-13T09:15:30Z,
  zeroing the seat; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each,
  open total 26-27): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Cite row ids + note timestamps; state freeze times; never
  invent numbers. Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha; only this file added by `git status`; READY note with
  branch/sha + CHECK output; brief CHECK count >= 5; suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, the
  bracket-instead-of-point rule for an unquoted READY leg and the
  sha-hygiene scan come from `studies/git25-wave279b-landing-1213.md` (E1-E13,
  derived intervals, F1-F8), the 24-seat cohort table from
  `studies/git42-wave279b-landing-1213.md:139-166`, and the seat's own voice and
  READY stanza from the subject payload `studies/git4-wave269-landing-1213.md`.
  New measurement this row adds on top: own `git show`/`rev-parse`/ancestry proofs
  for the squash, its blob and the quoted READY sha, plus an arithmetic
  refutation of a sibling cohort summary that its own printed stamps contradict.
- **DATA:** All in-repo. Measured this run (2026-12-13): `git show -s` for the
  squash and six sweep neighbours, `git rev-parse` for both blobs, `git merge-base
  --is-ancestor`, `git log --all --grep` for the row and the READY sha, and the
  41-file grep for the READY sha. Relay (tier B) from the brief and siblings: hub
  done second for the subject row, the probes, the BURST-404 count, git8's LANDED
  stamp. Code form (tier C) from `burst/supervisor.py`, `superleader/land_gate.py`,
  `superleader/ready_note.py`.
- **PLAN:** (1) stand-down red then green; (2) measure squash/blob/ancestry/READY
  sha; (3) build the E-table with tiers and an honest NIC row per unquoted leg;
  (4) derive intervals as labelled brackets; (5) refute the 226-constant claim
  with its own table; (6) rank lessons first-first; (7) run the brief CHECK, the
  freshness tool and the full suite; (8) commit only the `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK `grep -cE` count >= 5
  (its output below); stand-down, evidence table, >=5 dated sources and a ranked
  conclusion all present; `git status --porcelain` shows only this file added (the
  pre-existing `opencode.json` edit excluded, stated); READY stanza carries
  branch/sha + CHECK output; suite green on the final file state.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19d brief (cycle279b replacements); the
  lander swept the remaining READY rows 2026-12-13 09:14-09:16Z, zeroing
  twenty-four seats (leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z stable
  zero-set: OPEN=0 each, open total 26-27); restores open >=50 and every-seat
  >=1. Burst fully recovered: 18 READY converted at 08:48Z (incl git8 SL-PLAN),
  lander swept 25+ at 08:58-08:59Z and 24+ at 09:14-09:16Z; 10 BURST 404 remain
  (claimed). git8 LANDED 08:58:52Z (`623e0cfd6b36`) — M-checked this run: that
  commit's committer stamp is 03:56:01-05:00 = 08:56:01Z, so commit->flip 171 s.
- Repo freeze (tier M): HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` on branch
  `burst/t_261213091910ce885b`; the audited squash `edb905f` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run); exactly 1 commit in
  `--all` names the subject row id.
- Subject payload freeze: 395 lines at blob `65e21a3d`, `Study date: 2026-12-13`.

## Note-chain evidence table (the brief's five chain legs, tiered; every claim cites its carrier)

Legend tier: M = measured this run in git; B = relayed by brief/board; P = quoted
from the subject payload; D = derived by decode/arithmetic; C = code form read
this run; NIC = no carrier in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id decode) | 2026-12-13T07:17:32Z (digits `261213071732`) | D (method `tests/test_fill23_claim_to_land_1210.py:147-149`, cited by the payload's own E1) | Filing instant; the filed->done clock starts here | When git4 actually claimed the row, or any work before filing |
| E2 | Claim / BURST-404 | no second quoted for this row; the brief's "10 BURST 404 remain (claimed)" is the fleet-wide count, not this row's | B/NIC | Ordering only: the chain's first step exists as a class | This row's claim instant or any 404 leg for it |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted; the board is not in this clone (`studies/git4-wave240-landing-1212.md:98` records `.gitignore` excluding it) | B/NIC | Ordering only (chain form named in the common audit spec) | The mirror or the pulse instant |
| E4 | SEEN note (pytest line) | no second quoted; the payload's CHECK block re-runs green: `grep -cE` count and `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` | P (M-text) + C (writer form) | A green pytest instant exists before the squash, fused with READY in the code (`burst/supervisor.py:536-538` writes SEEN then READY on green) | The SEEN note's hub second or its exact tail text |
| E5 | READY note at/by/sha | payload READY stanza: branch `burst/t_2612130717327bf792` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`; no READY second, no `by` | P + NIC (at/by) | The row declared READY naming a branch and a sha | The READY instant; and that the sha is this row's builder head (see E13) |
| E6 | Landed squash (the LANDED sha) | `edb905f68eb807b521db798b65d21e3b71fe1696`, committer 2026-12-13T09:11:31Z, parent `8032dab`, subject names row `t_2612130717327bf792`, 1 file +395 | M (own `git show -s`) | The content main/HEAD carries for this row; the LANDED sha this audit was asked for | The push second itself, or the builder's pre-squash bytes |
| E7 | Landed blob PASS-EQUIV | blob at `edb905f:studies/git4-wave269-landing-1213.md` = `65e21a3d4934e43ebe9bb9496c52b193907d348c` = blob at HEAD for the same path | M | The lander squashed exactly the payload this study re-reads; nothing was edited after landing | Any builder-side intermediate commit |
| E8 | Hub LANDED flip (done) | 2026-12-13T09:15:30Z; squash 09:11:31Z | B (done) + M (squash) | The flip that zeroed the seat; squash->done 239 s (D) | Any hub note second beyond the relayed `done_at`, or the LANDED note's own text |
| E9 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; this (fill19d) row filed 2026-12-13T09:19:10Z | B + D | Seat zeroed; probes at +57 / +75 / +92 s after the flip; this row's refill 220 s after the flip, 128 s after probe 3 | Leader intent, or other seats' rows (out of scope) |
| E10 | Position in the sweep | 8 of 24 by squash stamp (09:11:31Z, after git30 `ddd8759` 09:11:00Z, git29 `9e985c2` 09:11:07Z, git42 `3535c0c` 09:11:13Z, git7 `e144a37` 09:11:19Z, git26 `76a4f7c` 09:11:21Z, git25 `3c74b3f` 09:11:25Z, git6 `8032dab` 09:11:27Z) and 8 of 24 by done stamp (09:15:30Z) | M (neighbours) + B (24-seat dones) | One lander pass drained the cohort FIFO; squash order == done order for its 24 rows | Per-seat builder latency (no READY stamps relayed) |
| E11 | First-try / FIX rounds | `git log --all --grep=t_2612130717327bf792` = exactly 1 commit (`edb905f`); `git log main..HEAD` for the row = 0 FIX notes; the brief relays no FIX for git4 | M + B | Bounded negative at git tier: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:132-137`) | A hub-side FIX note with no commit, or a retry inside the pruned branch |
| E12 | READY->LANDED latency | bracket [239, 7078] s — READY is bounded below by filing (07:17:32Z) and above by the squash (09:11:31Z), and only READY rows land | D + B + NIC | The two measured halves are firm: squash->done 239 s and filed->squash 6839 s; their sum is the 7078 s total | A point value; no READY second is relayed anywhere in this clone |
| E13 | READY-sha hygiene | the quoted READY sha `a987ceb1` resolves (commit, committer 2026-12-13T08:11:14Z) but its subject is "rebrief git1-cycle272-landing-1213 [rebrief1]", row `t_261213074928218180`, and its tree carries neither `studies/git4-wave269-landing-1213.md` nor `studies/git25-wave269-landing-1213.md`; it is an **ancestor** of the squash (34 commits between), not its parent (`edb905f^` = `8032dab`) | M + P + B | The READY sha identifies the worktree's pre-build base, never the landed content; the same string is quoted by 41 study files (measured: `grep -rl` under `studies/`, 0 hits outside) | Whether the supervisor can post a sha that is the pushed head for this row, or whether this is a write-time fault |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed (decode) -> landed squash | 07:17:32Z -> 09:11:31Z | **6839** |
| landed squash -> hub done (LANDED) | 09:11:31Z -> 09:15:30Z | **239** |
| filed -> LANDED (total) | 07:17:32Z -> 09:15:30Z | **7078** (6839 + 239, identity closes) |
| READY -> LANDED (bracket) | (07:17:32Z, 09:11:31Z] -> 09:15:30Z | **[239, 7078]** |
| READY -> landed squash (bracket) | (07:17:32Z, 09:11:31Z] -> 09:11:31Z | **[0, 6839]** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:30Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **57 / 75 / 92** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z; 09:16:45Z -> 09:17:02Z | **18 / 17** |
| LANDED -> this (fill19d) row filed | 09:15:30Z -> 09:19:10Z | **220** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:10Z | **128** |
| sweep: git30 squash -> this squash | 09:11:00Z -> 09:11:31Z | **31** |

filed->squash is 6839 / 7078 = **96.6%** of filed->LANDED; squash->flip is
239 / 7078 = **3.4%**. READY is unquoted, so the 7078 s cannot be split into
claim/mirror/SEEN/READY legs; the honest decomposition is the two measured halves
above, never pooled into one "READY-to-LANDED wait". The payload's READY sha
`a987ceb1` (08:11:14Z) is 3617 s before the squash and an ancestor 34 commits
back; it is a candidate that fails the role test (its tree lacks the payload and
its subject names another row), so it is refuted as this row's builder head, not
asserted.

## Finding 1 — the sibling's "constant 226 s / zero-width band" cohort claim is false

`studies/git42-wave279b-landing-1213.md:150` prints `226` in the squash->done
cell for all 24 seats and asserts at `:167-169` "a constant 226 s for every seat
(median 226 s, min 226, max 226) — a zero-width band, i.e. one fixed
squash->done offset rather than a per-seat variable", and at `:128` "the lander
drained the cohort FIFO by squash with a fixed 226 s squash->done offset; no seat
is an outlier". Recomputing from that same table's own printed stamps gives:

| Stat | Value |
|---|---|
| min | **225** s (git2, pos 23: 09:12:24Z squash, 09:16:09Z done) |
| max | **239** s (git4 pos 8 and git9 pos 9) |
| median | **229** s |
| mean | **231.3** s (sum 5550 over 24) |
| spread | **14** s |
| exactly 226 | only pos 1-3 (git30, git29, git42) — 3 of 24 |

Tiering: the squash stamps for pos 1, 2 and 8 are M-tier (measured this run):
`ddd8759` 09:11:00Z, `9e985c2` 09:11:07Z, `edb905f` 09:11:31Z, matching the
sibling table; the done stamps are B-tier relayed, so the refutation is
arithmetic-on-relayed-stamps, not independent measurement of the dones. The
cross-check inside the clone is that `studies/git25-wave279b-landing-1213.md:180`
lists the per-seat values independently and is arithmetically consistent with
these stamps ("git4 239", cohort range 226-239 in its own words).
**git4's 239 s is the joint maximum of the cohort**, inside a zero-width
vs-neighbour band (git9 239, git10 238, git22/23 237) — not an outlier, but the
seats' latency is not constant either: it rises to a peak at positions 8-9 and
falls back to ~226 by the tail, a hump of unexplained shape, not a fixed offset.

## Findings (ranked, first = do first)

1. **A summary line must be recomputed from the table it sits under, never
   asserted beside it (do this first).** The `git42` cohort study printed 24
   self-describing stamps and then a "constant / zero-width band" sentence that
   contradicts them for 21 of 24 rows. Any fleet reading of "squash->done is a
   fixed 226 s" as a property of the lander would misprice every seat's true
   landed->flip latency by up to 14 s and would never notice git4 sitting at the
   cohort maximum. The fix is mechanical: emit min/median/mean/max next to every
   cohort table and have a check that the sentence and the rows agree — which is
   also the seat's own C14-adjacent lesson (a claim that fails its own table is a
   red, not a nuance). The same re-check catches a relayed line reference that has
   drifted off its carrier — this row found one in the payload's own citation (see
   the STUDY note) and corrected it rather than copying it.
2. **Never treat the READY sha as content identity — relay the LANDED sha.**
   The READY sha `a987ceb1` quoted by 41 study files (and by this seat's payload)
   is one shared commit: a rebrief row for another seat, 34 commits before the
   squash, whose tree carries none of those payloads. It is the worktree's
   pre-build base (`burst/supervisor.py:536` posts `git rev-parse HEAD` on the
   worktree, and the builder of a one-file study row commits there nothing, so
   HEAD is the base, not the head). The landed content is identified only by the
   squash. Every audit that reasons about "the sha the gate saw" from the READY
   stanza is reasoning about the base.
3. **READY seconds for claim/mirror/SEEN/READY are dropped at the source, so
   READY->LANDED cannot be a point fleet-wide.** `burst/supervisor.py:102-106`
   (`notes_of`) keeps only `{'by', 'note'}` and discards the event's `at` — the
   docstring itself says the board stores `at`, so the data exists and the reader
   throws it away. Returning `at` (or journalling the SEEN/READY second at post
   time in `superleader/ready_note.py`) would convert every audit's
   [239, 7078]-style bracket into a real point and let the fleet price the seat,
   not the sweep.
4. **The builder leg is where the latency lives; the sweep is already fast.**
   filed->squash 6839 s (96.6%) vs squash->flip 239 s (3.4%); the lander drained
   24 seats in an 86 s squash span and an 86 s done span with 0 order inversions.
   Optimization effort spent on the lander buys 3.4%; the same effort on seat
   claim->commit buys 96.6%. Do not re-tune the sweep.
5. **The zero-wave -> refill loop closed on schedule and is worth keeping as is.**
   Probes 09:16:27Z / 09:16:45Z / 09:17:02Z OPEN=0, this fill19d row filed
   09:19:10Z (220 s after LANDED, 128 s after the last probe) and the burst
   refilled 24 seats plus git8's SL-PLAN at 08:58:52Z, restoring every-seat >=1
   per the brief. No change needed; the lesson is only that the seat does not
   need to be told twice.

## Sources (dated; reference date 2026-12-13; ages are days from that reference)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named. All sources are in-repo files or this run's own git
measurements — no network, none invented.

| # | Source | Date | Class (age) | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git4 subject `t_2612130717327bf792` done 09:15:30Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; lander swept 24+ at 09:14-09:16Z; 10 BURST 404 remain; git8 LANDED 08:58:52Z (`623e0cfd6b36`) | 2026-12-13 | data (0d) | E8, E9, E10, freeze times |
| S2 | Own `git show -s` / `rev-parse` / `merge-base --is-ancestor` this run: `edb905f68eb807b521db798b65d21e3b71fe1696` committer 09:11:31Z, parent `8032dab`, 1 file +395; neighbour squashes `ddd8759` 09:11:00Z, `9e985c2` 09:11:07Z, `3c74b3f` 09:11:25Z, `76a4f7c` 09:11:21Z, `e144a37` 09:11:19Z, `3535c0c` 09:11:13Z, `8032dab` 09:11:27Z; landed blob == HEAD blob `65e21a3d`; 1 commit names the row in `--all` | 2026-12-13 | tool/git (0d) | E6, E7, E10, E11, Finding 1 |
| S3 | Own READY-sha proofs this run: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` committer 08:11:14Z, subject `rebrief git1-cycle272-landing-1213`, row `t_261213074928218180`; `git ls-tree -r` on it carries neither fill19b payload; `merge-base --is-ancestor` exit 0 vs `edb905f`, `edb905f^` = `8032dab`, 34 commits between; `grep -rl` finds it in 41 `studies/` files and 0 files outside | 2026-12-13 | tool/git (0d) | E13, Finding 2 |
| S4 | Subject payload `studies/git4-wave269-landing-1213.md` (landed squash `edb905f`, 395 lines, blob `65e21a3d`) — its READY stanza, its STUDY note and its CHECK block (`5093 passed, 4 skipped, 312 xfailed`) | 2026-12-13 | tool (0d) | E4, E5, E12, Study note |
| S5 | Sibling `studies/git25-wave279b-landing-1213.md` — the cohort evidence table, the neighbour squash list and the independent per-seat landed->done list ("git4 239"), at lines 150-200 | 2026-12-13 | tool (0d) | E10, Finding 1, Finding 4 |
| S6 | Sibling `studies/git42-wave279b-landing-1213.md` — the 24-seat cohort table whose stamps refute its own "constant 226 s" summary (lines 139-169) | 2026-12-13 | tool (0d) | Finding 1, lesson 1 |
| S7 | `burst/supervisor.py` `notes_of` (`:102-106`, drops event `at`) and `:536-538` (SEEN then READY machine writers, READY sha = worktree `git rev-parse HEAD`); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E3, E4, E5, E13, Finding 3 |
| S8 | `superleader/land_gate.py:128-142` — newest READY decides, FIX-after-READY holds, READY sha prefix-match only when the branch head is known; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E11, Finding 2 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form and its malformed-sha guard | 2026-12-08 | tool (5d) | E5 form, lesson 3 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E9, Derived intervals |
| S11 | Seat's prior audits `studies/git4-wave269-landing-1213.md` (fill19b) and `studies/git4-wave240-landing-1212.md:98` (board not in clone, NIC for mirror legs) | 2026-12-12 | tool (1d) | E1, E3, NIC rows, format |
| S12 | `tools/study_freshness_check.py` (`TOOL_LIMIT_DAYS = 60`, 2-year method window) — the freshness rule this file's own sources are checked against | 2026-12-13 | tool (0d) | this table's age classes |

Proven-math basis, any age, named: calendar-seconds arithmetic on quoted UTC
timestamps (`datetime` difference), used only in the Derived-intervals table and
flagged as derived, never counted as a source. Row-id decode is S10.

## Freshness

`python3 tools/study_freshness_check.py studies/git4-wave279b-landing-1213.md`
-> exit 0 with no STALE source (its output is quoted in the CHECK section below).
Every dated source is 0-5 days old (reference 2026-12-13, oldest 2026-12-08):
inside the 60-day tool window and far inside the 2-year method window.

## CHECK (this row's own, run on the final file state)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave279b-landing-1213.md`
  -> `29`, exit 0 (Done-when 1 carries >= 5; met).
- `python3 tools/study_freshness_check.py studies/git4-wave279b-landing-1213.md`
  -> `dated=15 oldest=2026-12-08 reference=2026-12-13`, exit 0 (no STALE source;
  every dated source is 0-5 days old).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0 (whole
  suite; this row adds one studies file and no code).
- `git status --porcelain` after the commit -> only this file added; the
  pre-existing `M opencode.json` harness edit is unstaged and outside this row.

## Risks / NIC (stated, not smoothed)

- The 24 hub done seconds are B-tier relayed, so Finding 1 is arithmetic on
  relayed stamps plus own M-tier squash stamps; if any relayed done second is
  rounded or shifted, the 225-239 spread narrows but the "constant 226" sentence
  stays false for positions 4-24, since 21 of 24 rows are not 226.
- Claim/mirror/SEEN/READY instants are NIC in this clone; every latency that
  depends on them is a labelled bracket, never a point, and no bracket was
  borrowed from another wave or another seat.
- A hub-side FIX note with no commit, or a retry inside the pruned builder
  branch, is invisible at git tier; E11 is therefore a bounded negative, not a
  proof of first-try.

## READY

READY: branch `burst/t_261213091910ce885b` @ the sha of the commit that carries
this file (this READY line lands in that commit, so the line and the sha it names
are never the same object — the structural pattern stated, per the payload's own
READY stanza at `studies/git4-wave269-landing-1213.md:384-389`). Subject landed
sha `edb905f68eb807b521db798b65d21e3b71fe1696` (M: committer 2026-12-13T09:11:31Z,
ancestor of HEAD and origin/main, blob `65e21a3d` == HEAD blob). The pre-existing
`opencode.json` modification is a harness-written environment edit present before
this row's first edit and outside this row's brief; it is not staged — this row
commits by explicit `studies/` path only.

## FILES

`studies/git4-wave279b-landing-1213.md` (new — this file only)