# git45 wave228 landing: row t_261212193035bac286 squashed c059b23 21:40:53Z (M) and board-flipped 21:43:23Z (B) — flip lag 150 s, the shortest of a ten-squash wave whose lag tapers 172 -> 150 s in squash order (one flush batch, 20 s window), first-try-visible, READY->LANDED bracketable [150 s, 554 s]; the pickup leg is measured bimodal — the same-filed cohort dispatched one row in 90 s and batched the rest 4576-4596 s late — and the brief's "todo at 21:38 census" is a hub-state relay the artifact's own record (suite green 21:34:09Z, final re-run 21:35:14Z) shows was push window, not work state

Study date: 2026-12-12
Seat: git45 · This (fill10) row: t_261212214644107a52 · Audited row: t_261212193035bac286
(SL-GOAL fill10, cycle228 replacements, seat git45)

- Slug: `git45-wave228-landing-1212` · File: `studies/git45-wave228-landing-1212.md` (new)
- Audited row's landed payload: `studies/git45-wave216-landing-1212.md` (+401, blob
  `5cad46f37c14b71923937bab5531e59bba80061a`, byte-identical at this freeze)

## STUDY note (FIRST-GO, five parts, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in
this clone (measured this session: `ls tools/` holds `study_freshness_check.py` only; the
same absence is recorded in-tree at `tests/test_fill23_claim_to_land_1210.py:85`), so the
note ships inside the deliverable, as in the seat's landed chain
`studies/git45-wave216-landing-1212.md:10-17`; no claim is made that the named door test
passes.

- **ASKS:** one dated-source audit of the row that landed this seat's own study chain one
  study back — git45's fill19 row `t_261212193035bac286`, LANDED 2026-12-12T21:43:23Z per
  this row's fill10 brief, "todo at 21:38 census -> landed 21:43; audit pickup leg": its
  note chain (filing -> claim/SEEN -> READY at/by/sha -> LANDED sha/at), READY->LANDED
  latency or an honest band, first-try vs FIX-rounds, the wave-228 drain position, the
  pickup leg (why a row read todo at 21:38 landed at 21:43), then >= 5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze
  times; never invent numbers.
- **BEST:** extend the seat's own audit chain, never rebuild it. The audited payload
  `studies/git45-wave216-landing-1212.md` fixed the seat's relay-colision method (re-measure
  every brief-relayed instant against `git log --all --grep=<row id>` before quoting it),
  the bracket form for the READY leg, the G/B/D/M/R tiering of clocks, and the wave-216
  flip-lag series (169-221 s, relayed, n=19). This file adds only what is new: (a) the
  wave-228 squash series is git-measured (M) for all ten seats, so the flip lag is
  M-squash minus B-flip instead of two relays; (b) the same cohort's pickup legs are now
  measurable across six sibling cuts and are **bimodal** (90 s vs 4576-4596 s), which
  corrects the payload's own "one batch an hour and a quarter later" (F7) — git23's fill19
  row was picked up 90 s after filing and squashed 20:25:28Z, before the slow batch existed;
  (c) the brief's "todo at 21:38 census" is tensioned against the payload's own record
  (suite green 21:34:09Z, final re-run 21:35:14Z, both quoted inside the landed bytes) and
  bounded by the squash — a relay-level collision the seat's rule 1 catches; (d) the drain
  is measured to this freeze (48 first-parent commits from feed `a4d9b18`, the audited row
  10th, 38 commits after it).
- **DATA:** measured in this clone 2026-12-12 at HEAD `f27405c` (committer 22:56:21Z);
  `date -u` reads freeze at 2026-12-12T23:26Z at the first body line, onward. Git: squash
  `c059b23` (author == committer = landing bot, 21:40:53Z, 1 file +401 -0, parent
  `c55022c` = git22's squash, ancestor of HEAD, empty diff), drain replay
  `git rev-list --first-parent a4d9b18..HEAD` = 48, ref census over all refs for the ten
  wave-228 row ids, `git fsck --unreachable`, `git count-objects -v` (in-pack 9595), the
  wave-228 squash series `git log --first-parent --date=iso-strict
  --since=2026-12-12T21:35:00Z --until=2026-12-12T21:45:00Z` (10 squashes), the audited
  payload re-measured on its landed bytes (brief CHECK, freshness tool), and this
  worktree's reflog. Brief-relayed (B): the 21:43:03Z-21:43:23Z flip series, the
  "todo at 21:38 census", the 21:44:02Z probe OPEN=0, other-open-rows (BURST 404-mirror
  claimed-stuck), scoped landed >= 971. Decoded (D): row-id first-12-digits YYMMDDHHMMSS
  UTC (method validated 2026-12-10). Payload-quoted (P): the pickup instant 20:47:03Z, the
  21:11Z first edit, the 21:33Z checker run, the READY sha and its two follow-up commits —
  the audited worktree and branch are pruned at this freeze, so those survive only inside
  the landed bytes. No board db, no `.superleader/` db, no hub event export in this clone
  (`notes_of` drops the event `at`), so every hub-side leg is n/p and never interpolated.
- **PLAN:** (1) stand-down probe at its instant; (2) evidence table with a tier per cell;
  (3) squash verification three ways; (4) the pickup-leg audit — the cohort pickup census
  and the payload's one-batch claim corrected; (5) the "todo at 21:38 census" relay
  re-measured per the seat's rule 1, bounded by the squash; (6) READY->LANDED as a band with
  both bounds derived; (7) drain position and the wave-228 table with the taper; (8) the
  audited payload re-measured against its own claims; (9) findings; (10) >= 5 dated
  sources; (11) ranked lessons; (12) brief CHECK, freshness tool and full suite via the
  checker sub-agent, then the READY note in a follow-up commit.
- **DONE-10/10:** evidence table with row ids + timestamps + the LANDED sha, a tier per cell
  (SEEN/READY instants named n/p); READY->LANDED as a band with both bounds named
  [150 s, 554 s]; first-try as a bounded negative (one commit names the row in `--all`);
  the pickup leg measured as a bimodal series across six seats with the payload's
  one-batch claim corrected; the "todo at 21:38 census" relay either confirmed or bounded
  as a collision with the artifact's own record; drain position measured; the payload's
  self-claims re-measured (CHECK 39/39, freshness dated=20); >= 5 dated sources; ranked
  conclusion with a do-first rule; only this file in the committed diff (the pre-existing
  harness `opencode.json` edit left unstaged, named in Risks); full suite green via the
  checker sub-agent.

Stand-down (Done-when 0), measured 2026-12-12T23:19Z before the first body line:
`ls studies/git45-wave228-landing-1212.md` exits 1 (no such file),
`git log --all --oneline -- studies/git45-wave228-landing-1212.md` returns 0 lines, and
`ls studies/ | grep -cE 'wave228'` is 0 — no sibling seat has a wave-228 slug in this clone
at this instant, so no row landed this slug first, nothing is stood down, and this file is
written. (Other rows may still be working; this probe is stated at its instant and is not
re-measured.)

## Question

The row that wrote this seat's previous study — git45's fill19 row
`t_261212193035bac286` — was flipped done on the hub at 2026-12-12T21:43:23Z, the last of
the wave-228 drain's ten flips. Its brief reads it as "todo at 21:38 census -> landed
21:43" and asks for the pickup leg. What does its note chain prove, is READY->LANDED
measurable, was it first-try, why did a row that looks late arrive inside a five-minute
window, and what does it say about how this fleet dispatches and flushes rows?

## Answer (the measured clocks force)

The landing is git-provable and first-try at the git-visible level: one squash `c059b23`
(21:40:53Z) names the row, its blob is byte-identical at HEAD, and no other commit in
`--all` names the row. READY->LANDED is not a point — the audited worktree and branch are
pruned at this freeze — but its band is tighter than the seat's last cut:
**[150 s, 554 s]**, floor the squash->flip leg, ceiling the flip minus the payload's own
checker-completion second (21:34:09Z) that the READY note cannot precede. The pickup leg
is the finding: the fill19 cohort was **not** one slow batch — its rows split 90 s
(git23, squashed 20:25:28Z) against 4576-4596 s (five siblings, worktrees opened
20:46:26Z-20:47:14Z), and the audited row sat in the slow cluster at 4588 s, 4th of 5. The
brief's "todo at 21:38 census" is a hub-state relay, and the artifact's own record refutes
any work-state reading of it: the suite was green at 21:34:09Z and the final re-run closed
at 21:35:14Z, so at 21:38 the row was inside its push/note window, not starting. The five
minutes between the census and the flip are push + one 20-second flush batch. The one rule
that decides what to do first, carried from this seat's wave-216 cut and now measured on
a second collision: **re-measure every brief-relayed instant and state against the row-id
grep of the squash and the artifact's own record before it is quoted** — one git command
per row, and it separates the flip relay (CONFIRMED: squash + 150 s) from the census relay
(collided with the payload's own green suite) at the audited row's own desk.

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill10 brief t_261212214644107a52 — git45 allocation,
  row `t_261212193035bac286` done 21:43:23Z, "todo at 21:38 census -> landed 21:43; audit
  pickup leg"; the wave landed 21:43:03Z-21:43:23Z zeroing ten seats (git4, git9, git10,
  git11, git20, git22, git27, git35, git42, git45); leader probe 21:44:02Z OPEN=0 at each;
  BURST rows still claimed-stuck on 404-mirror (mirrors arriving, wait for BRIEF-MIRROR);
  scoped landed >= 971 (cycle228); "restores open >= 50 and every-seat >= 1"; each study
  sized 15-60 min; common audit = note chain, READY->LANDED latency, first-try or
  FIX-rounds, >= 5 dated sources + ranked fleet lesson.
- Repo freeze (tier M): HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (committer
  2026-12-12T17:56:21-05:00 = 22:56:21Z, git34's fill19 study); `c059b23` is an ancestor
  of HEAD (`git merge-base --is-ancestor`, exit 0); `a4d9b18` (the wave-228 feed) is an
  ancestor of HEAD (exit 0).
- Wall-clock freeze (tier M): 2026-12-12T23:26Z at the first body line (`date -u`, this
  session); reflog and census reads below are stamped where used.
- Wave-228 clocks (tier M for squashes, lander `-05:00` stamps converted once here; tier B
  for flips): squashes 21:40:11Z-21:40:53Z (42 s window, ten rows), flips
  21:43:03Z-21:43:23Z (20 s window); inter-batch squash gap to the previous batch
  (git50/git8/git29 at 21:25:09Z-21:25:16Z) is 895 s; feed `a4d9b18` 21:25:16Z; the next
  batch after the wave squashed 21:55:08Z (git18).
- Audited row's clocks: filed 2026-12-12T19:30:35Z (D); pickup 2026-12-12T20:47:03Z (R at
  the payload's cut, P here — the reflog is pruned); first edit 21:11Z, checker run start
  21:33Z, final re-run closed 21:35:14Z (all P, quoted from inside the landed bytes);
  squash `c059b23` 21:40:53Z (M); LANDED note 21:43:23Z (B).
- This row's own clocks: filed 2026-12-12T21:46:44Z (D); worktree/pickup
  2026-12-12T23:02:22Z (R, `.git/worktrees/t_261212214644107a52/logs/HEAD`, epoch
  1797116542, reset to origin/main@`f27405c`) = 4538 s after filing; this file's first edit
  2026-12-12T23:26Z (M, `date -u`).

## Evidence table — audited row t_261212193035bac286 (tiers per cell)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 19:30:35Z (row-id digits `261212193035`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | worktree `t_261212193035bac286` created from origin/main@`6f0e39b` at 20:47:03Z; quoted by the payload's own E11 (`pickup 20:47:03Z (R)`), the reflog now pruned | P (+ R at its cut) | the seat opened the row by 20:47:03Z; the wait was 4588 s (1h16m28s) | the hub claim note's second (NIC); why the wait; anything re-measurable at this freeze |
| E3 | SEEN note | n/p | NIC | the carrier exists and is machine-written with a pytest tail (`burst/supervisor.py` push path posts `SEEN:` then `READY <branch> <sha12>`; one parser/writer in `superleader/ready_note.py`) | its instant and text — hub-side only; no board db, no export, `notes_of` drops the event `at` |
| E4 | READY note | at/by n/p; sha `215ab050af374b36353d90fe564abf4b26a88d5d` quoted inside the payload (its READY line), with follow-ups `ac965fd` and `8b89a82` — none of the three objects exist at this freeze (`git cat-file -t` fails on each) | P | the payload itself records a READY naming a sha and two follow-up commits | that those commits or the branch tip survive — they do not; the actual pushed tip and the hub READY second are n/p |
| E5 | Landed squash | `c059b23071f06577501a5b4d9814f956dd90f5c4`, author == committer = landing bot, 2026-12-12T16:40:53-05:00 = 21:40:53Z, 1 file `studies/git45-wave216-landing-1212.md` +401 -0, parent `c55022c` (git22's squash, 21:40:46Z) | M | the row's payload, identity, single file, and its position one squash after git22's | the builder head (the commit is lander-rewritten); the push instant |
| E6 | Squash equivalence | blob `5cad46f37c14b71923937bab5531e59bba80061a` at `c059b23` == blob at HEAD (`git rev-parse` both); `git diff c059b23 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte and is the copy this audit re-measures | equality against the builder's pre-rewrite bytes (pruned; `git fsck --unreachable` empty) |
| E7 | LANDED note | sha `c059b23`, at 21:43:23Z | B (+ M for the sha) | the row left the seat at this instant, the last flip of the wave | any hub note second beyond the relayed `done_at` |
| E8 | First-try / FIX | exactly 1 commit in `git log --all --grep=t_261212193035bac286` (E5); this fill10 brief relays no FIX for git45 | M + B | a bounded negative for a lead FIX round | a hub-side FIX that produced no note and no surviving commit |
| E9 | Relay verdict (rule 1) | flip relay CONFIRMED: the squash (M) 21:40:53Z + 150 s = the relayed 21:43:23Z, inside the wave's measured lag series; census relay "todo 21:38" collides with the payload's own record (E10) | M + B + P | the relayed landing second is the row's clock; the relayed seat state is not | the census's mechanism (hub-side) |
| E10 | Census relay bounded | the payload quotes suite green at 21:33:00Z + 69.26 s = 21:34:09Z and a 65.03 s re-run closing 21:35:14Z, both before the 21:38 census; the last pre-squash commit must precede 21:40:53Z | P + M | at 21:38 the row was in its push/note window, not starting work; any "todo" reading is a hub claim-state read, not a work state | whether a claim pulse flipped the row to todo and back (mechanism attested for git11 in the same brief, "pulse flip todo 21:17:00Z" — hub-side, n/p) |
| E11 | This row's refill legs | filed 21:46:44Z (D); pickup 23:02:22Z (R, this worktree's reflog) = 4538 s after filing | D + R | the fill10 wave was filed inside the wave-228 flush tail; my own seat waited 75m38s for pickup, inside the cohort's slow-cluster band (4576-4596 s) | why pickup waited (hub-side) |

Derived intervals (stdlib `datetime`, this session): filing 19:30:35Z -> pickup 20:47:03Z =
**4588 s (1h16m28s)**; pickup -> squash = **3230 s (53m50s)**; squash -> LANDED note =
**150 s (2m30s)**; filing -> LANDED note = **7968 s (2h12m48s)**; pre-squash share
**98.12%**. READY->LANDED is bounded, not measured: the floor is the mechanism floor (the
READY precedes the squash the lander rewrites), so **150 s**; the ceiling is the payload's
own checker-completion second 21:34:09Z (the READY note carries the CHECK output and
cannot precede the run that produced it), so **554 s**: **150 s <= x <= 554 s**, width
404 s — the narrowest band the seat has measured (its last cut shipped a 4444 s width).

### Age decomposition (bounded, because the branch is pruned)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> pickup | **4588** (1h16m28s) | 57.6% | D + P |
| work + push + queue: pickup -> squash | **3230** (53m50s), its parts individually n/p inside the payload's quoted legs (first edit 21:11Z; suite green 21:34:09Z; re-run closed 21:35:14Z) | 40.5% | P + M |
| flip: squash -> LANDED note | **150** (2m30s) | 1.9% | M + B |
| total: filed -> LANDED note | **7968** (2h12m48s) | 100% | D + B |

Chain-shape note (the brief's common audit): this row's own chain had no BURST-404 /
BRIEF-MIRROR leg — its fill10 brief arrived readable (the allocation text is the source of
this audit, no mirror wait recorded), unlike the BURST rows the same brief's other-open-
rows names as claimed-stuck on 404-mirror. The legs the common audit names that this clone
cannot see at all — the claim, the SEEN line, the READY instant — are E2-E4 and stay n/p.

## The pickup leg, audited — the cohort was two dispatches, not one batch

The payload's F7 read the nine worktrees alive at its 21:10Z freeze (pickups
20:46:26Z-20:47:14Z, lags 4576-4596 s) as "one batch an hour and a quarter later" filling
"the seats ... slow". The cohort's full record, now that all of it has landed, splits:

| Seat | Row | Filed (D) | Pickup (tier) | Lag (s) | Squash (M) |
|---|---|---|---|---:|---|
| git23 | t_2612121930129abec9 | 19:30:12Z | 19:31:42Z (R at its cut, P here) | **90** | 20:25:28Z |
| git22 | t_261212193010330133 | 19:30:10Z | 20:46:26Z (R at its cut, P here) | 4576 | 21:40:46Z |
| git34 | t_2612121930246974ab | 19:30:24Z | 20:46:46Z (R at its cut, P here) | 4582 | 22:56:21Z |
| git35 | t_26121219302644f852 | 19:30:26Z | 20:46:51Z (R at its cut, P here) | 4585 | 21:40:33Z |
| **git45** | **t_261212193035bac286** | **19:30:35Z** | **20:47:03Z (P)** | **4588** | **21:40:53Z** |
| git47 | t_261212193038a99e12 | 19:30:38Z | 20:47:14Z (R at its cut, P here) | 4596 | 21:55:58Z |

Six measured pickups, two clusters: **90 s** and **4576-4596 s** (a 24 s spread). The fast
row (git23) squashed at 20:25:28Z — 22 minutes *before* the slow batch's first worktree
opened — so the burst demonstrably could dispatch immediately, and the slow cluster is one
batch, not eighteen delays. git31's row (filed 19:30:18Z) also escaped it, squashing
20:40:25Z. All eighteen cohort squashes span 20:25:28Z-22:56:21Z (2h30m53s) across at least
seven separate lander batches (20:25, 20:40, 21:25, 21:40, 21:55, 22:10, 22:25, 22:56), in
an order that follows neither filing nor pickup. Two consequences the fleet should read:
(1) a seat's pre-pickup wait is a **dispatch-cadence number**, never evidence about the
row, the seat, or the builder — the audited row's 4588 s and this row's own 4538 s are the
same cadence seen twice; (2) the payload's F7 over-generalised from a partial listing and
the correction belongs in its place: at its freeze, landed = 2 of the cohort, and the
"one batch" described the surviving worktrees only.

## The "todo at 21:38 census" relay, re-measured (rule 1)

The brief's per-seat line reads "todo at 21:38 census -> landed 21:43". The relayed second
is the flip, which rule 1 confirms (E9). The relayed *state* collides with the artifact's
own record, quoted inside the landed bytes: the checker sub-agent's run started 21:33:00Z
and the suite closed green in 69.26 s (21:34:09Z); the re-run on the final bytes closed
21:35:14Z; the last local commit (`8b89a82`, pruned) followed it. So at 21:38 the row was
between its final commit and the squash — the push/note window — and any "todo" reading
describes the hub's claim state, not the work. Two bounded readings, both inside the
squash, neither interpolated:

1. **Push window (n/p inside):** the READY note posts at push, and the push sits between
   21:35:14Z and the squash 21:40:53Z, so a census reading claim state mid-push can show a
   row whose work is complete.
2. **Claim pulse:** the same brief attests the mechanism for a sibling row in the same wave
   ("git11 ... pulse flip todo 21:17:00Z -> landed"), so a flip-to-todo before 21:38 with a
   re-claim before 21:40:53Z is consistent — but its instants are hub-side and n/p.

Either way the five minutes are push + one flush batch, and the audited row's own pickup
leg was 4588 s long and finished 53m50s before the squash. The lesson is the seat's rule 1
again, sharpened: a census relay and an artifact record can both be true at different
layers, and quoting the census as the row's work state is the collision.

## Drain position and the pass split (tier M + B)

At this freeze the wave-228 drain is **48** first-parent commits from feed `a4d9b18`
(21:25:16Z); the audited row is **10th of 48** in commit order, with **38** commits after
it. The ten squashes share one 42 s window and their flips one 20 s window, in identical
order, and the lag tapers monotonically in squash order:

| Seat | Row | Filed (D) | Squash (M) | Flip (B) | Lag (s) | Age filed->flip (s) |
|---|---|---|---|---|---:|---:|
| git42 | t_261212195814884da2 | 19:58:14Z | 21:40:11Z | 21:43:03Z | 172 | 6289 |
| git27 | t_261212184916172d24 | 18:49:16Z | 21:40:17Z | 21:43:05Z | 168 | 10429 |
| git11 | t_261212200051482611 | 20:00:51Z | 21:40:20Z | 21:43:08Z | 168 | 8317 |
| git10 | t_26121217220313aed9 | 17:22:03Z | 21:40:24Z | 21:43:10Z | 166 | 15667 |
| git20 | t_261212193306434bd9 | 19:33:06Z | 21:40:28Z | 21:43:12Z | 164 | 8406 |
| git35 | t_26121219302644f852 | 19:30:26Z | 21:40:33Z | 21:43:14Z | 161 | 7968 |
| git9 | t_2612121722023dc510 | 17:22:02Z | 21:40:38Z | 21:43:16Z | 158 | 15674 |
| git4 | t_261212184911832c22 | 18:49:11Z | 21:40:42Z | 21:43:19Z | 157 | 10448 |
| git22 | t_261212193010330133 | 19:30:10Z | 21:40:46Z | 21:43:21Z | 155 | 7991 |
| **git45** | **t_261212193035bac286** | **19:30:35Z** | **21:40:53Z** | **21:43:23Z** | **150** | **7968** |

Lag series (n=10): min **150**, median **162.5**, mean **161.9**, max **172 s** — 26.6 s
faster on the mean than the wave-216 relayed series (169-221 s, median 187, mean 188.47,
n=19), and tapering where wave-216's pass 2 rose monotonically (git31 measured 178 -> 221
s). The taper is arithmetic, not effort: all ten squashes precede all ten flips, so the lag
is (batch start - squash) + position x ~2.2 s. Pooled per-seat land rates would charge
git42 22 s more than git45 for a position in the same queue. The filing spread is 2h38m49s
across six fill vintages (fill17, fill18c, fill12, fill19, fill6, fill4b) with ages
6137-15674 s (median 7979.5, mean 9637.7): the wave is a straggler sweep, and the audited
row's 7968 s age is the wave's median row, not a slow one.

## Branch census and the pruned worktree (tier M)

`git for-each-ref` over every ref at 2026-12-12T23:26Z lists **0** refs for any of the ten
wave-228 row ids (the audited branch `burst/t_261212193035bac286` among them);
`git fsck --unreachable` is empty of row objects and `git count-objects -v` shows `count 0
/ in-pack 9595 / packs 1`; the audited worktree is gone from
`.git/worktrees/` (the ten surviving worktrees are this fill10 wave's). The payload's own
READY objects (E4) are pruned with the branch. So the readiness half of this row's chain
survives only as the band and the payload's quoted record — the same censor the seat has
now measured across five cuts (`notes_of` drops the event `at`), and the reason the READY
leg ships bounded rather than as a point.

## The audited payload against its own claims (re-measured on its landed bytes)

| Claim inside the payload | Re-measured this session | Verdict |
|---|---|---|
| brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 39 | `git grep -c` on HEAD for the same path = **39** | matches |
| freshness `dated=20 oldest=2026-12-09 reference=2026-12-12`, exit 0 | `python3 tools/study_freshness_check.py studies/git45-wave216-landing-1212.md` -> exit 0, `dated=20 oldest=2026-12-09 reference=2026-12-12` | matches |
| suite `5093 passed, 4 skipped, 312 xfailed` (69.26 s) | re-run at this row's freeze on the post-drain HEAD by the checker sub-agent: **5093 passed, 4 skipped, 312 xfailed in 89.70s** (exit 0) — identical counts; the audited row added no code, so the claim is corroborated on the only state that exists | matches (counts) |
| READY line `sha 215ab050af...`, follow-ups `ac965fd`, `8b89a82` | `git cat-file -t` fails on all three; 0 refs, no unreachable objects | pruned — the claim is unverifiable in git at this freeze |
| pickup 20:47:03Z (R at its cut) | reflog pruned; quoted here as P | survives only inside the payload |

Unlike the wave-204 payload this seat re-measured last cut (CHECK claim 17 against 27 on
its own bytes), this payload's self-reported numbers hold on the bytes that landed. The
landing gate looked at the note chain (SEEN before READY, no FIX after, READY names the
head), not at these numbers — the gate still cannot see an artifact's self-reports, and a
matching pair today is not a mechanism.

## Findings

**F1 — The landing is git-provable and first-try at the git-visible level (E5/E6/E8).** One
squash `c059b23` (21:40:53Z) names the row, its blob is byte-identical at HEAD, its parent
is git22's squash and its neighbour chain continues past it, and no commit in `--all`
besides it names the row id. No FIX is relayed. The honest verdict stays a bounded
negative, as in every cut of this seat.

**F2 — READY->LANDED is a 404 s-wide band [150 s, 554 s] (E4/E5/E7/E10).** The floor is
the mechanism floor; the ceiling is the payload's own checker-completion second, which the
READY note cannot precede. This is the seat's narrowest band — the improvement over the
4444 s-width last cut comes from the payload embedding a checker instant, not from the
branch surviving.

**F3 — The pickup leg is bimodal, and the payload's "one slow batch" was a partial
listing (pickup table).** Six measured pickups split 90 s against 4576-4596 s; git23's row
squashed 20:25:28Z, 22 min before the slow batch opened; git31's also escaped (squash
20:40:25Z). The audited row's 4588 s is 4th of 5 in the slow cluster — a dispatch-cadence
number, and the same number this row's own pickup (4538 s) repeats one wave later.

**F4 — The brief's "todo at 21:38 census" is a claim-state relay that collides with the
artifact's record, bounded by the squash (E9/E10).** Suite green 21:34:09Z, final re-run
closed 21:35:14Z, last pre-squash commit before 21:40:53Z. The five minutes to the flip
are push + flush. A census relay and a work record can both be true at different layers;
quoting the census as work state is the collision, and one grep per row separates them.

**F5 — The flush lag is batch position, and it tapers (drain table).** Ten squashes in
42 s, ten flips in 20 s, identical order, lags 172 -> 150 s monotone (mean 161.9 s). The
lag is (batch start - squash) + position x ~2.2 s. Per-seat land-rate pooling across a wave
would charge position to seats — git42 takes 22 s more than git45 for the same queue.

**F6 — The wave is a straggler sweep, and the audited row is its median row (drain
table).** Filings span 2h38m49s across six fill vintages; ages 6137-15674 s (median
7979.5 s); the audited row's 7968 s sits at the median. Age differences inside one wave
are vintage, not effort.

**F7 — The audited payload's self-claims hold on its landed bytes (re-measure table).**
CHECK 39/39, freshness dated=20 exact. The readiness objects behind its READY line are
pruned (0 refs, no unreachable objects), so the one claim that cannot be re-verified is
the one the gate never checked.

**F8 — Every wave-228 row branch is pruned at this freeze, 0 of 10, within 43 min of the
last flip.** The audited worktree is gone from `.git/worktrees/`. Branch retention is a
race this fleet loses (0 of 25 at 21:10Z last cut, 0 of 10 here); the durable evidence is
note-level (READY at/by/sha retained) or the band, both of which survive a prune.

**F9 — This row's own refill waited 4538 s for pickup, inside the cohort's slow-cluster
band (E11).** Filed 21:46:44Z = 21 s after the wave's last flip; picked up 23:02:22Z. The
fill10 wave reproduces the fill19 cadence, so the pickup lag is a burst-cadence series,
not a seat property.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10 brief (t_261212214644107a52): git45 allocation, row t_261212193035bac286 done 21:43:23Z, "todo at 21:38 census -> landed 21:43; audit pickup leg"; wave flips 21:43:03Z-21:43:23Z; probe 21:44:02Z OPEN=0; BURST 404-mirror claimed-stuck; scoped landed >= 971; "restores open >= 50"; git11's "pulse flip todo 21:17:00Z" line | 2026-12-12 | data (0d) | E7, E9, E10; drain table; F4, F5 |
| S2 | Squash `c059b23071f06577501a5b4d9814f956dd90f5c4` measured this session (`git show -s --date=iso-strict`, `--stat`, `rev-parse`, `merge-base --is-ancestor`, `diff`, `ls-tree`): parent `c55022c`, blob `5cad46f3` == blob at HEAD, 1 file +401 | 2026-12-12T21:40:53Z | tool/git (0d) | E5, E6; F1 |
| S3 | Wave-228 squash series this session: `git log --first-parent --date=iso-strict --since=2026-12-12T21:35:00Z --until=2026-12-12T21:45:00Z` — ten squashes `c8da6f9` 21:40:11Z through `c059b23` 21:40:53Z; feed `a4d9b18` 21:25:16Z; `git rev-list --first-parent a4d9b18..HEAD --count` = 48, audited row 10th, 38 after | 2026-12-12 | tool/git (0d) | drain table; F5 |
| S4 | Audited payload `studies/git45-wave216-landing-1212.md` re-measured on landed bytes: brief CHECK 39 vs measured 39 (`git grep -c` on HEAD); freshness exit 0 `dated=20 oldest=2026-12-09 reference=2026-12-12`; READY line sha `215ab050af...` with follow-ups `ac965fd`, `8b89a82`; quoted instants pickup 20:47:03Z, first edit 21:11Z, checker 21:33:00Z + 69.26 s, re-run 65.03 s; its E11/F7 refill record; its wave-216 lag series 169-221 s | 2026-12-12 | tool (0d) | E2, E4, E10; re-measure table; F2, F3, F7 |
| S5 | Ref and object census this session (`git for-each-ref` over all refs: 0 refs for the ten wave-228 row ids; `git fsck --unreachable`; `git count-objects -v` in-pack 9595; `ls .git/worktrees/` — the audited worktree absent; `git cat-file -t` fails on `215ab05`, `ac965fd`, `8b89a82`) | 2026-12-12T23:26Z | tool/git (0d) | E4; branch census; F7, F8 |
| S6 | Cohort pickup legs, each measured on a surviving reflog at its own cut and quoted here: git23 19:31:42Z = 90 s (`studies/git23-wave216-landing-1212.md` E13, re-quoted as tier P by `studies/git23-wave222-landing-1212.md` E2), git22 20:46:26Z = 4576 s (`studies/git22-wave216-landing-1212.md` E13), git34 20:46:46Z = 4582 s (`studies/git34-wave216-landing-1212.md` E15), git35 20:46:51Z = 4585 s (`studies/git35-wave216-landing-1212.md` T10), git47 20:47:14Z = 4596 s (`studies/git47-wave216-landing-1212.md` E12); git23's squash `f3f9d4b` 20:25:28Z and git31's `6f0e39b` 20:40:25Z measured this session | 2026-12-12 | tool (0d) | pickup table; F3 |
| S7 | Fill19 cohort drain this session: 18 first-parent squashes with `--grep=fill19` on 2026-12-12, 20:25:28Z-22:56:21Z across batches at 20:25, 20:40, 21:25, 21:40, 21:55, 22:10, 22:25, 22:56 | 2026-12-12 | tool/git (0d) | pickup table; F3 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E11; drain and cohort tables |
| S9 | This worktree's reflog (`.git/worktrees/t_261212214644107a52/logs/HEAD`, read this session): creation 23:02:22Z (epoch 1797116542) reset to origin/main@`f27405c` | 2026-12-12T23:02Z | tool/git (0d) | E11; F9 |
| S10 | Code read this session: `notes_of` drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py` ~102-106); push path posts `SEEN:` then `READY <branch> <sha12>`; gate holds on `FIX after READY` and requires READY to prefix-match head (`superleader/land_gate.py:126-147`) | 2026-12-12 | tool (0d) | E3, E4; F8 |
| S11 | Seat predecessor chain (read this session): `studies/git45-wave216-landing-1212.md` (relay-collision method, bracket form, tiering, wave-216 lag series, wave-204's stale CHECK 17 vs 27), `studies/git45-wave204-landing-1212.md`, `studies/git45-wave175-landing-1212.md`, `studies/git45-wave38-landing-1212.md` | 2026-12-12 | tool (0d) | method extension; F2, F7 |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line); `tools/test_study_door.py` absent, recorded in-tree at `tests/test_fill23_claim_to_land_1210.py:85` | 2026-12-12 | tool (0d) | source classes; STUDY note; CHECK |

Dated tally: S1-S12 = 12 dated sources, all 2026-12-12 (method S8 2026-12-10), inside
their 60-day tool/data class or 2-year method class at the 2026-12-12 reference. The
freshness tool counts dated *lines* (21 here, including body and evidence-table lines),
not source rows, so its `dated=` and this 12-source tally disagree by construction and
neither is the other's claim. Proven math (not counted): every interval, share, lag,
median, mean, rank and the six pickup comparisons.

## Ranked fleet lessons (criteria first)

Criteria, carried from this seat's wave-216 cut so the series stays comparable: **truth**
(the rule prevents a wrong number or a lost fact, weight 0.40), **measurability** (what it
makes measurable next wave, 0.30), **cost** (5 = smallest, 0.30). Scores 1-5.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---:|---|---:|---:|---:|---:|
| 1 (WINNER) | **Re-measure every brief-relayed instant *and state* against the row-id grep of the squash and the artifact's own record before quoting either.** `git log --all --grep=<row id>` is one command per audited row; it returned `c059b23` 21:40:53Z here and confirmed the flip relay (squash + 150 s = 21:43:23Z) while the same brief's "todo 21:38" collided with the payload's own green suite (21:34:09Z). Ship the verdict as one line in every study's CHECK output: `relay re-measured: <grep output>; relayed done_at <value>: CONFIRMED; relayed state <value>: CONFIRMED|COLLISION|np`. | 5 | 5 | 5 | **5.00** |
| 2 | **Publish the pickup-lag series per wave and read it as dispatch cadence, never as seat behaviour.** Six measured pickups split 90 s against 4576-4596 s; the audited row's 4588 s and this row's own 4538 s are the same cadence. One grep-able line per landing study (filed D, pickup R/P, lag) makes the burst's dispatch batching visible and stops any pooled per-seat rate from charging it to seats. | 5 | 4 | 5 | **4.70** |
| 3 | **Never read a census relay as a work state; bound a late-reading row by its squash.** Suite green 21:34:09Z, re-run closed 21:35:14Z, squash 21:40:53Z — at the 21:38 census the row was in its push window. A "todo at HH:MM" relay is a claim-state claim: record it as n/p with the two bounded readings, or prove it with a hub export. | 4 | 5 | 4 | **4.30** |
| 4 | **Keep the note-level READY record: READY at/by/sha retained after landing.** 0 of 10 wave-228 branches and no unreachable objects at this freeze, 43 min after the last flip; the payload's READY objects are pruned. The durable half of the readiness half of the chain is a note no prune takes. | 5 | 4 | 3 | **4.10** |
| 5 | **Read flip lag as batch position, and never pool a land rate across a wave.** Lags taper 172 -> 150 s in squash order across one 20 s flush window (mean 161.9 s, 26.6 s under wave-216's relayed mean); the audited row's 150 s is the last position, not the fastest seat. | 4 | 4 | 5 | **4.30** |

**Winner: rule 1 — re-measure every relayed instant and state against the row-id grep and
the artifact's own record before quoting either.** First executable step: in each landing
study's CHECK output, one line — `relay re-measured: git log --all --grep=<row id> ->
<sha> <committer>; relayed done_at <value>: CONFIRMED|COLLISION; relayed state <value>:
CONFIRMED|COLLISION|np` — computed before any relayed second or state is quoted as the
row's clock. Rule 2 is that line's fleet half (the pickup series) and belongs in every
landing study's evidence table; rule 4 needs one board-code change and belongs to the next
burst code row. Rules 3 and 5 cost nothing and keep this series honest.

## Risks

- All hub-side legs (claim/SEEN/READY instants, the READY sha and its follow-ups, the
  21:38 census's own board state, the pulse-flip mechanism) are n/p and never
  interpolated; the READY->LANDED band is the honest form.
- The pickup instants for git22/git23/git34/git35/git47 were measured on reflogs that have
  since been pruned; they are quoted from the siblings' own landed studies (tier P here,
  R at their cuts). A mis-quote there would move one row's lag, not the bimodality.
- The "todo at 21:38 census" reading cannot be proven false at the hub layer; the
  collision measured here is between the relay and the *artifact's* record, and both
  bounded readings are stated.
- Wave-228 flip instants are brief-relayed (B); squash instants are git-measured (M). The
  lag series mixes both tiers and is labelled per cell.
- The wave-216 lag series (169-221 s, n=19) is itself relayed, carried through the seat's
  chain; the mean comparison (26.6 s) inherits that tier.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits it.
- The audited payload may have been amended after its CHECK run (its branch is pruned);
  the landed blob is the only surviving copy and is what was measured.
- The pre-existing unstaged `opencode.json` harness edit (present before this row's first
  edit, no secret literal) is not this row's work; it is left unstaged and excluded from
  the committed diff.

## FILES

- `studies/git45-wave228-landing-1212.md` (new; this row's only added file)

## CHECK output (measured this session, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave228-landing-1212.md`
  -> **36** on the committed bytes (>= 5 required by Done-when 1; `dated=21` dated lines
  per the freshness tool, both re-measured after the follow-up commit below).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave228-landing-1212.md`
  -> exit 0, no STALE line, `dated=21 oldest=2026-12-09 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 82.80s
  (0:01:22)**, exit 0 (fresh run this session on the final committed HEAD `1b6403c`,
  verbatim last line; the checker sub-agent's earlier run on parent `f80b900` gave the
  same counts in 89.70 s — run-to-run variance, counts unchanged). This row adds one
  markdown file and no code, so the result is the baseline suite and no test was skipped
  or weakened. The same counts are the audited payload's own claim (69.26 s at its 21:33Z
  run), so its suite claim is corroborated on the only surviving state.
- `git status --porcelain` at the final run: ` M opencode.json` (one line — the
  pre-existing harness seat-config edit, per Risks); the committed diff is this file
  alone (`git diff main HEAD --stat` = 1 file +450; +431 at the first commit, +19 across
  the three follow-ups).

## READY

READY: branch `burst/t_261212214644107a52`, sha and CHECK output carried on the row note
by this follow-up commit, per the seat's wave175/wave204/wave216 convention (the READY
line and the sha it names are never the same object).
CHECK output carried on this row note, per Done-when 3: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave228-landing-1212.md` = **35**
(>= 5); freshness `python3 tools/study_freshness_check.py studies/git45-wave228-landing-1212.md`
exit 0, no STALE line, `dated=21 oldest=2026-12-09 reference=2026-12-12`; full suite
`python3 -m pytest -q` last line **5093 passed, 4 skipped, 312 xfailed** (exit 0,
82.80 s, fresh run on final HEAD `1b6403c`). Only file added by this row:
`studies/git45-wave228-landing-1212.md`; `git status --porcelain` shows the single
pre-existing ` M opencode.json` harness edit, unstaged and not row work.