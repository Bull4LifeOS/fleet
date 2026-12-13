# git41 wave252 landing 1212: auditing my own fill20b row t_261213021043033308 (the wave249 study) — SEEN+READY 2026-12-13T02:30:02Z, squash `00e2b155` 02:41:09Z, done 02:44:01Z — READY->done 839 s as a point (667 s READY->squash + 172 s squash->done), 1 s above the 838 s core-14 median, position 7 of 15 in squash and done order (6 of 14 in READY order, git43 excluded), span differences -251 s (READY->done) and -22 s (squash->done), filed->done 1998 s with 58.0% pre-READY

Study date: 2026-12-13
Seat: git41 · Audited row: t_261213021043033308 (SL-GOAL fill20b study row, cycle249;
its payload is `studies/git41-wave249-landing-1212.md`) · This (fill15) row:
t_26121302524357d880
Slug: `git41-wave252-landing-1212.md` · File: `studies/git41-wave252-landing-1212.md`
Vehicle landed by the audited row: `studies/git41-wave249-landing-1212.md` (squash
`00e2b1555411a467cc786e060e85df87d79d53f6`, 1 file +327 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git41-wave252-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git41-wave252-landing-1212.md` -> 0 lines; no
`*wave252*` commit in `git log --all` (0 lines) and no `*wave252*` file in `studies/`.
No row landed this slug first, so nothing is stood down and this file is written. This
row's own brief was readable in the task text, so no BRIEF-MIRROR wait triggered for
this row. Stand-down check was also the red run of this row's CHECK: the brief's
`grep -cE` on the absent file exited 2 before the first write (measured this run).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15 brief (cycle252 replacements); the
  burst_lander landed git rows with done_at 02:43:41Z-02:44:22Z on 2026-12-13 (the
  sweep this row audits), leader probes 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z
  each OPEN=0 (identical zero-set), scoped landed >=1140 (cycle252); other open rows:
  BURST rows claimed/todo on the 404-mirror (fill20b/fill3g/fill22 briefs).
- Repo freeze (tier M): HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z — which is itself the last (15th)
  squash of the audited sweep, so every audited squash is an ancestor of HEAD
  (`git merge-base --is-ancestor 00e2b155 HEAD` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:53Z (`date -u`, read this session
  before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops the event `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in this clone.
**n/p** = not published in this clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git41-wave249-landing-1212.md:48-50`.

- ASKS: audit my own just-landed fill20b row t_261213021043033308 (brief: SEEN+READY
  02:30:02Z, done 02:44:01Z, [fill20b]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, its place in the cycle252 sweep of
  fifteen, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git41-wave241` -> `git41-wave249` -> this
  file) and its span-difference form, instead of rebuilding the method. What is new
  here, against wave249: (a) the fifteen allocated squashes this time are exactly
  consecutive (no interior ride-alongs) and bound the clone's HEAD; (b) git43's relayed
  READY clock is provably stale (filed->READY = -2426 s), so one seat must be excluded
  from every latency rank before ranking; (c) git41's READY->done 839 s sits 1 s above
  the core-14 median — the exact middle seat in every order.
- DATA: (a) brief clocks (B): SEEN+READY 02:30:02Z, done 02:44:01Z, probes
  02:47:23Z / 02:49:52Z OPEN=0, scoped landed >=1140 cycle252, fifteen allocations with
  READY seconds for all fifteen (git43's relayed second is the stale one named in
  Finding F4) and 12-char builder-sha prefixes for git32/git39/git40/git43 only;
  (b) measured in this clone (M): squash `00e2b155` (parent `fc3c9c83` git31, tree
  `c60e6094`, author == committer, both 2026-12-12T21:41:09-05:00 = 2026-12-13T02:41:09Z,
  1 file +327), blob `7911753a` at the squash == blob at HEAD, 0 refs for the row id,
  exactly 1 squash and 1 touched path per allocated row (swept over all fifteen),
  builder object named in the payload absent from this clone (`cat-file` exit 128);
  (c) the 15-commit consecutive segment `358144af^..fead2d08` (02:40:26Z-02:41:29Z)
  read the same way (table below), plus a producer-row sweep over the fifteen vehicles.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) sweep table for the 15 allocated seats in squash order; (4) latency decomposition
  (filed / READY / squash / done) with both span differences and the git43 exclusion;
  (5) first-try bounded negative with its relay caveat, strengthened by the git43
  stale-relay proof; (6) producer-row sweep; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha, sweep
  table (15 allocated, exactly consecutive), point latencies (1159 s + 667 s + 172 s;
  READY->done 839 s), span differences -251 s and -22 s, 8 dated counted sources,
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill20b row t_261213021043033308 (the wave249 study payload) posted SEEN+READY at
2026-12-13T02:30:02Z and landed in the cycle252 sweep at 02:44:01Z. What does its note
chain prove, how long was READY->LANDED, was it first-try, where did it sit in the
sweep, and what should the fleet do first?

Answer in its own terms: READY->done is 839 s as a *point value* (READY->squash 667 s
+ squash->done 172 s), 1 s above the 838 s median of the 14 seats with a usable READY
clock — the middle seat of the sweep in READY, squash and done order alike. 58.0% of
filed->done (1159 s of 1998 s) is the filed->READY leg. The two span differences are
-251 s (done span 41 s minus core READY span 292 s) and -22 s (done span 41 s minus
squash span 63 s), so both latency falls are span arithmetic, not seat speed. One
relay (git43) carries a READY clock from the previous cycle and is excluded before any
ranking (F4). No FIX round is in evidence, in the bounded sense of E11. The builder sha
behind the READY is still not replayable from this clone (E6).

## Evidence table — audited row t_261213021043033308

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:43Z (row-id digits `261213021043`) | D | the row existed from that instant | when git41 claimed it |
| E2 | Claim / pickup | no carrier in this clone: 0 refs named `021043033308` (`for-each-ref`, measured), board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`) | n/p | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split of the 1159 s leg |
| E3 | BURST-404 / BRIEF-MIRROR wait | the vehicle's own stand-down line says this row's brief was readable, so no BRIEF-MIRROR wait triggered (`studies/git41-wave249-landing-1212.md:16-17` at its squash); the fill15 brief's 404-mirror note concerns other BURST rows, and the git41 allocation line relays no mirror leg | P + B | the row was not mirror-stuck | the hub-side claim status at filing |
| E4 | AGENT-PULSE / todo flip | no evidence in this row's chain in this clone or in its vehicle | n/p | nothing either way — refused, never filled | whether the row was ever pulse/todo-flipped |
| E5 | SEEN note | machine-written on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:538`); instance relayed jointly with READY at 02:30:02Z | M (code form) + B (instant) | a SEEN pytest line preceded the READY in the code's normal shape | the SEEN second, agent time or model string (n/p; `notes_of` drops `at`, `:102-106`) |
| E6 | READY note: at / by / sha | at 2026-12-13T02:30:02Z; by git41 (squash subject: "burst agent git41"); branch `burst/t_261213021043033308` and builder sha `4e73c4541301a2d0b8b897369c48b25ac3378607` named only in the vehicle's READY block (`studies/git41-wave249-landing-1212.md:289-291`) — this brief's git41 allocation relays no sha (siblings git32 `8051b83c575f`, git39 `d3836a0ec7c1`, git40 `c259aaab0c7e`, git43 `ad308ecca962` do), and the named object is absent from this clone (`git cat-file -t` exit 128, measured) | B (at) + M (subject/code `:539`) + P (sha string) | the gate was satisfied at 02:30:02Z with a READY naming branch + a 12-char sha (`burst/supervisor.py:539`) | the builder tip's bytes: no ref survives, the object is not in this clone, and no second reader can replay the sha-to-blob leg |
| E7 | Builder commits | exactly 1 commit on the vehicle path in `--all` (the squash E8); the row branch is gone (E2); the vehicle's READY block calls `4e73c4541301` the commit that first added the file alone (P, `:289-291`) | M + P | the seat committed before READY; the landed payload is one file, +327 | every pre-squash commit second or diff |
| E8 | Landed squash | `00e2b1555411a467cc786e060e85df87d79d53f6`, parent `fc3c9c83` (git31), tree `c60e6094`, author == committer = landing bot, both 2026-12-12T21:41:09-05:00 = 2026-12-13T02:41:09Z, 1 file `studies/git41-wave249-landing-1212.md` +327 -0, blob `7911753a` == blob at HEAD, diff 0 lines, ancestor-of-HEAD exit 0; 7th of the 15 allocated squashes in a consecutive chain (F3) | M | the row's payload, identity and single file | the builder head it squashed (lander-rewritten; branch copy gone) |
| E9 | LANDED note / done_at | sha `00e2b155`, at 2026-12-13T02:44:01Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 172 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload header (producer row) | vehicle producer row `t_261213021043033308` appears 3 times in the file at its squash, first at line 6 (header) | M (at `00e2b155`) | the payload signs its own row correctly, in the header | — |
| E11 | First-try / FIX | exactly 1 squash in `--all` names this row and 1 path is touched by it (E7/E8, swept over all fifteen allocations this run); no FIX is relayed for git41 in this brief — but F4 proves this brief's relay can carry a stale leg for git43, so the absence is graded in the weaker bounded form | M + B | a bounded negative: no FIX round in evidence after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace; that the brief's silence means none existed for any seat |
| E12 | Latencies (all point values) | filed->READY 1159 s (58.0%); READY->squash 667 s; squash->done 172 s; READY->done 839 s; filed->done 1998 s. Identity 667 + 172 = 839 closes exactly | D + B + M | every leg is single-clock; the split 1159 / 667 / 172 is the honest form (58.0% / 33.4% / 8.6% of filed->done) | the split of filed->READY into claim/work/restate |
| E13 | Refill leg (this fill15 row) | done 02:44:01Z -> probe 02:47:23Z (202 s, OPEN=0) -> probe 02:49:52Z (351 s after done; probe interval 149 s, OPEN=0) -> this row filed 2026-12-13T02:52:43Z (D, row-id digits `261213025243`) = 531 s after done, 171 s after probe 2 | B + D | the fill15 wave was filed 171 s after the second identical OPEN=0 probe (25 s sooner than wave249's 196 s refill lag) | the trigger instant inside the probe->file interval |

## Wave position — cycle252 sweep, fifteen allocated seats (exactly consecutive)

`git rev-list --reverse 358144af^..fead2d08` bounded by the brief's done window gives
**15** commits (tier M, this run): the fifteen allocated squashes below, consecutive
parents with no interior ride-alongs (each squash's parent is the previous allocated
squash, checked for all fifteen), and the last squash `fead2d08` is HEAD itself.
Tier M squash stamps (converted from `-05:00`), tier B `done_at` and READY seconds
from this brief. Times are 2026-12-13 UTC. Lags are stdlib `datetime` arithmetic
recomputed this run. git41 is 7th of 15 in squash order and done order, and 6th of 14
in READY order once git43 is excluded (F4).

| Pos | Seat | Squash | Squash (M) | READY (B) | done (B) | R->S s | S->D s | R->D s |
|---:|---|---|---|---|---|---:|---:|---:|
| 1 | git32 | `358144af` | 02:40:26 | 02:27:17 | 02:43:41 | 789 | 195 | 984 |
| 2 | git40 | `b628616e` | 02:40:32 | 02:27:39 | 02:43:45 | 773 | 193 | 966 |
| 3 | git39 | `cab2a425` | 02:40:37 | 02:28:06 | 02:43:50 | 751 | 193 | 944 |
| 4 | git37 | `f18e120a` | 02:40:46 | 02:29:14 | 02:43:53 | 692 | 187 | 879 |
| 5 | git43 | `01da13f9` | 02:41:00 | 01:30:19 † | 02:43:55 | n/p | 175 | n/p |
| 6 | git31 | `fc3c9c83` | 02:41:06 | 02:29:48 | 02:43:58 | 678 | 172 | 850 |
| **7** | **git41** | **`00e2b155`** | **02:41:09** | **02:30:02** | **02:44:01** | **667** | **172** | **839** |
| 8 | git47 | `c1b8516d` | 02:41:11 | 02:30:03 | 02:44:04 | 668 | 173 | 841 |
| 9 | git38 | `9bb3b6e7` | 02:41:13 | 02:30:09 | 02:44:06 | 664 | 173 | 837 |
| 10 | git44 | `1982a010` | 02:41:17 | 02:30:30 | 02:44:09 | 647 | 172 | 819 |
| 11 | git45 | `a7c4587a` | 02:41:19 | 02:30:37 | 02:44:11 | 642 | 172 | 814 |
| 12 | git36 | `c4e091a9` | 02:41:21 | 02:30:55 | 02:44:14 | 626 | 173 | 799 |
| 13 | git48 | `f6a58f52` | 02:41:23 | 02:31:08 | 02:44:16 | 615 | 173 | 788 |
| 14 | git46 | `fe98e10b` | 02:41:27 | 02:31:29 | 02:44:20 | 598 | 173 | 771 |
| 15 | git34 | `fead2d08` | 02:41:29 | 02:32:09 | 02:44:22 | 560 | 173 | 733 |

† git43's READY second is the stale relay disproved in F4: its relayed 01:30:19Z
pre-dates its own filing (02:10:45Z, tier D), so its READY->squash and READY->done
legs are n/p — refused, never shown as 4241 s / 4416 s latencies. Its usable legs are
squash->done 175 s (tier M+B) and its squash/done positions only.

Derived sweep numbers (all recomputed this run): squash span **63 s**
(02:40:26Z-02:41:29Z), done span **41 s** (02:43:41Z-02:44:22Z), squash->done span
difference **-22 s** (41 - 63: the first lag 195 s minus the last 173 s = 22 exactly).
READY span over the 14 usable clocks is **292 s** (02:27:17Z-02:32:09Z), so the
READY->done span difference is **-251 s** (41 - 292: the first core latency 984 s
minus the last 733 s = 251 exactly). READY order, squash order and done order are
identical for all 14 usable seats (0 inversions); git43's squash/done position (5th)
fits the same order once its READY second is refused. READY->done over the core 14:
minimum 733 s (git34), median 838 s, maximum 984 s (git32); git41's 839 s is 7th
longest and 8th shortest — the middle seat, 1 s above the median. READY->squash over
the core 14: 560 s (git34) to 789 s (git32), median 665.5 s; git41's 667 s is 1.5 s
above that median. Squash->done over all 15: 172 s to 195 s, median 173 s; git41's
172 s is tied minimum (git31, git44, git45 also 172 s).

## Findings

**F1 — Both span differences are negative and explain both latency falls; git41 is
the middle seat (839 s = median 838 s + 1 s), so there is no seat-speed reading.**
By construction, first latency minus last latency equals the span difference: for
READY->done, 984 - 733 = 251 s = 292 s READY span compressed to a 41 s done span; for
squash->done, 195 - 173 = 22 s = 63 s squash span compressed to 41 s. git41 sits 7th
of 15 in squash and done order and 6th of 14 in READY order, with READY->done 1 s
above the core median and READY->squash 1.5 s above its median. In wave249 this seat
was 5th longest (1810 s, 30 s above a 1780 s median); here every order agrees at the
exact middle. Quoting a rank without the span differences would still manufacture a
"fast"/"slow" seat out of drain position.

**F2 — FIFO held perfectly for the 14 usable READYs, and the squash->done tail is a
near-constant ~173 s flush, not seat time.** Done order equals squash order for all
15, and READY order equals both for all 14 seats whose relayed READY clock survives
the F4 check (0 inversions in either pairing). Squash->done spans only 172 s-195 s
(median 173 s, git41 tied at the 172 s minimum): after the lander squashes, the row
leaves the seat after a flush of about three minutes regardless of which seat built
it. Almost all of the READY->done spread (560 s-789 s READY->squash, core) is the
drain wait before the sweep starts at 02:40:26Z, compressed by the -251 s span
difference. The honest split for any seat is therefore READY->squash (drain wait)
versus squash->done (flush), never the pooled READY->done as a speed figure.

**F3 — This sweep's fifteen squashes are exactly consecutive and end at HEAD —
unlike wave249's segment with four ride-alongs.** Each of the fifteen squashes'
parent is the previous allocated squash (checked for all fifteen, tier M), the chain
`358144af`..`fead2d08` contains no other commit, and its last commit is this clone's
HEAD. Wave249's tranche-2 segment had four interior ride-alongs inside 24 commits
(`studies/git41-wave249-landing-1212.md:122-129`); here "15 consecutive" is true and
must still be stated with its bound, because the segment is defined by this brief's
done window cross-read against consecutive parents (Risks).

**F4 — The relay itself carries one provably stale leg: git43. Its READY clock
01:30:19Z precedes its filing, and its relayed sha is the previous cycle's.**
Disproof, three independent legs: (a) arithmetic — git43's row id decodes to filed
2026-12-13T02:10:45Z (tier D), so the relayed READY gives filed->READY = -2426 s,
impossible for a READY that must follow filing; (b) in-clone precedent — the same
01:30:19Z + `ad308ecca962` pair is git43's *subject* row's todo relay in the wave249
cycle (`studies/git43-wave249-landing-1212.md:24,36,55`, tier P), while that same
file's own READY block for the audited fill20b row names a different first-added sha,
`5800042604e5` (`studies/git43-wave249-landing-1212.md:363`, tier P) — the wave252
brief has re-relayed the subject-era pair for the carrier row; (c) object check —
`ad308ecca962` is absent from this clone (`cat-file` exit 128, measured), as are the
other three relayed prefixes and git41's payload sha. Consequences: git43's
READY->done is n/p and it is excluded from every latency rank and span above (the
core-14 figures); including its relayed 4416 s would crown it "slowest by 3432 s" for
a relay-copy reason. Relay completeness measured: usable READY second on 14/15,
builder-sha prefix on 4/15 (one of them stale), git41's sha payload-only (E6). The
relay habit exists seat-by-seat; it is not yet validated seat-by-seat.

**F5 — 58.0% of this row's age is seat-side; the squash->done flush is only 8.6%.**
Filed->READY is 1159 s of the 1998 s filed->done (58.0%); READY->squash is 667 s
(33.4%, drain wait); squash->done is 172 s (8.6%, flush). Quoting "33 minutes to
land" would charge git41's own 19 minutes of study work (filed 02:10:43Z to READY
02:30:02Z) to the landing system, and quoting READY->done 839 s as seat speed would
charge the 667 s drain wait to the seat. The split, never the pool, is the honest
form — the same rule wave249 needed at a different split (62.5% pre-READY there).

**F6 — Bounded first-try, with a relay caveat F4 itself created, plus a clean
producer-row sweep for the study vehicles.** Exactly one squash names each of the
fifteen allocated rows and each touches exactly one path (swept this run, tier M),
and no FIX is relayed for git41 — but F4 proves this brief's allocation relay can
carry a stale leg, so "no FIX relayed" is weaker evidence than the git trace. The
honest grade is "no FIX round in evidence, relay state weaker". Separately, the
producer-row sweep over the fifteen vehicles at HEAD (tier M): all 15 name their
producer row id somewhere in the file; 14 of 15 do so within the first 7 lines;
git31's first hit is line 16 (hits at lines 16, 74, 365, 367, 374 in wave249's sweep
of the same vehicle form — deep, not absent). git41's own vehicle is clean (E10:
header line 6, 3 hits).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or stop a false ranking), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/refusals where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote both span differences and exclude/name the stale relay before any comparison: READY->done span difference -251 s (done 41 s minus core READY 292 s, so the 984 s -> 733 s fall is arithmetic) and squash->done -22 s (41 s minus 63 s), and name git43's stale READY (filed->READY -2426 s, F4) as excluded — because including it manufactures a 4416 s "slowest" seat from a copied clock (F1, F4).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Sanity-validate every relayed allocation leg before use — filed < READY < done on the row's own clocks, and the relayed sha must belong to this row, not its subject: git43 fails both checks (01:30:19Z + `ad308ecca962` are its wave249 subject pair; its carrier sha in that file is `5800042604e5`), and only 4/15 allocations relay a sha at all (F4, E6).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split filed->READY from READY->squash from squash->done in every landing report, never a pooled time-to-land: this row is 1159 s / 667 s / 172 s (58.0% seat-side, 8.6% flush), and the pooled 1998 s misattributes both the seat's work and the drain wait (F2, F5).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Bound the chain segment before quoting positions: name the 15-commit consecutive segment `358144af`..`fead2d08` ending at HEAD, because git41 is 7 of 15 in squash/done order but 6 of 14 in READY order, and the population named decides the position (F3).** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade "first-try" only in the bounded form — squash count + touched paths + brief-relay state — and grep each study vehicle for its producer row before READY: this brief relays no FIX for any seat (weaker, per F4), while 15/15 study vehicles carry the producer id somewhere and git31's sits at line 16 (E11, F6).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -251 s and -22 s span differences
(and name git43's stale READY as excluded) before ranking any cycle252 seat by
READY->done or lag, because at -251 s the latency fall is span arithmetic and git43's
4416 s is a copied clock, not slowness.** Rule 2 lands next (tied 19 with rule 3,
ordered first because it closes the relay legs rule 1 just had to exclude): the check
is three labelled comparisons per allocation and would have caught git43 before the
brief shipped. Rule 3 keeps the 58.0% seat-side share and the 172 s flush from being
read as one pooled landing time. Rules 4-5 are the cheap hygiene pair (name the chain
segment; bounded grading + one grep).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15 brief (row t_26121302524357d880): fifteen allocations with done_at 02:43:41Z-02:44:22Z, READY seconds for all fifteen (git43's relayed second stale, F4), builder-sha prefixes for git32/git39/git40/git43 only, git41 SEEN+READY 02:30:02Z done 02:44:01Z; probes 02:47:23Z/02:49:52Z OPEN=0; scoped landed >=1140 (cycle252) | 2026-12-13 | tool (60d) | E3/E5/E6/E9/E11/E13; wave table; F1, F2, F4, F6 |
| S2 | git replay this session at HEAD `fead2d08`: 15-commit consecutive segment `358144af` -> ... -> `fead2d08` (02:40:26Z-02:41:29Z, parents consecutive, HEAD is the last squash), subject squash `00e2b1555411a467cc786e060e85df87d79d53f6` (parent `fc3c9c83`, tree `c60e6094`, 1 file +327, blob `7911753a` == HEAD, ancestor exit 0, 0 refs for the row, 1 squash / 1 path per allocated row, builder object `4e73c4541301...` absent exit 128) | 2026-12-13 | tool (60d) | E2/E6/E7/E8/E10/E11; wave table; F1, F2, F3, F6 |
| S3 | method: the audited row's own landed payload — `studies/git41-wave249-landing-1212.md` (squash `00e2b155`, study date 2026-12-13): brief-readable line 16-17, READY block line 289-291 naming builder sha `4e73c4541301a2d0b8b897369c48b25ac3378607`, filed decode line 118, span-difference and bounded-first-try forms reused here | 2026-12-13 | method (2y) | E3/E6/E7/E10; F1, F4, F5, F6 |
| S4 | tool: burst supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops event `at` `:102-106`, SEEN writer `:538`, READY writer `:539` (branch + 12-char sha from `git rev-parse HEAD`) | 2026-12-12 | tool (60d) | E2/E5/E6; F4 |
| S5 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after READY holds (`:134-137`), READY sha must match branch head when given (`:139-143`) | 2026-12-09 | tool (60d) | E11; F6 |
| S6 | method: stale-relay precedent in-clone — `studies/git43-wave249-landing-1212.md` (squash `01da13f9`, study date 2026-12-13): subject-era todo pair 01:30:19Z + `ad308ecca962` at lines 24/36/55 vs its own carrier READY first-added sha `5800042604e5` at line 363 — the pair this brief re-relays for git43 | 2026-12-13 | method (2y) | E6; F4 |
| S7 | method: span-difference and fused-second precedent — `studies/git35-wave247-landing-1212.md` (study date 2026-12-12): READY->done as a point value from a fused SEEN+READY second, span difference explaining a latency fall by construction, bounded first-try grading | 2026-12-12 | method (2y) | E12 form; F1, F2, F6 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 counted toward the 5 (S9 proven math not counted),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave252-landing-1212.md` -> **28** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave252-landing-1212.md` -> exit 0, `dated=16`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (measured this session by the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.
- CHECK output (measured, not claimed): `28` dated-pattern lines; freshness exit 0; suite summary above; HEAD commit stat = 1 file, this studies file only.

## READY

READY: branch `burst/t_26121302524357d880`; sha
`fa839093f85757158b1042897d0bb169492eac5a` — the commit that first added this file alone
(one file +333). CHECK output: brief CHECK **28** >= 5 required; freshness exit 0
`dated=16` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A
restating commit carries those outputs, so the first commit is not this row's tip. The audited row's own READY leg is E6/E12 above:
SEEN+READY 2026-12-13T02:30:02Z -> squash `00e2b155` 02:41:09Z -> LANDED 02:44:01Z,
839 s — which is why rule 1 ranks first: at the -251 s span difference (and with
git43's stale clock excluded) the sweep's latency fall is position arithmetic, and
this seat's builder sha is still n/p in this clone.

## FILES

- studies/git41-wave252-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the fourteen usable READY seconds, the fifteen `done_at` values, the
  probes, scoped landed >=1140) are brief-relayed, not read from a live board this
  run; the squash stamps are the only git-side instants in the wave table.
- SEEN and READY are relayed jointly at 02:30:02Z; if the hub stamped them at
  different seconds the 839 s leg inherits the relay's precision (second values
  assumed exact as relayed). The builder sha's object, claim second and AGENT-PULSE
  leg are n/p (E2/E4/E6).
- git43's true wave252 READY second is not in this clone and is refused (n/p), never
  interpolated from its squash position; its filed->READY leg is likewise refused.
  The stale-relay reading (F4) rests on the row-id decode (tier D) plus the wave249
  payload pair (tier P); if the hub holds a genuine 01:30:19Z READY note for git43's
  carrier row, the decode leg of the disproof would need the hub's filing record —
  the arithmetic impossibility stands on the relayed clocks alone.
- The segment bound `358144af^..fead2d08` is defined by this brief's done window
  (02:43:41Z-02:44:22Z) cross-read against consecutive parents; a ride-along whose
  `done_at` fell outside that window would not be in the allocated fifteen by
  construction, so the sweep is the brief's fifteen inside the measured segment, not
  a claimed complete census of everything the lander touched that night. (Measured:
  the segment contains no ride-along — F3.)
- The producer-row sweep keys on the exact producer row id string at each vehicle's
  HEAD blob; a vehicle naming its row only in a coded or abbreviated form would read
  as 0 hits (none did — F6).
- The pre-existing harness edit to `opencode.json` (present before this row's first
  edit, ` M opencode.json` in `git status --porcelain`) is not this row's work and is
  left unstaged; no key, token or account name is read, written or committed by this
  row.
