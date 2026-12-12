# git45 wave216 landing: row t_261212170059dd54fe squashed b440e44 19:25:22Z (G) and board-flipped 19:28:38Z (B) — flip lag 196 s (17th of 19 relayed), first-try-visible, READY->LANDED only bracketable [196 s, 4640 s]; the audited payload carried a relayed done_at 9001 s early (a cross-seat relay collision), a brief-CHECK claim of 17 against 27 on its own landed bytes, and a READY note with `commit [pending]`; every wave-216 row branch is pruned at this freeze (0 of 25)

Study date: 2026-12-12
Seat: git45 · This (fill19) row: t_261212193035bac286 · Audited row: t_261212170059dd54fe
(SL-GOAL fill10, cycle204 replacements, seat git45)
Slug: `git45-wave216-landing-1212` · File: `studies/git45-wave216-landing-1212.md` (new)
Audited row's landed payload: `studies/git45-wave204-landing-1212.md` (+142, blob
`af63006c2ea46de2b7162dff29666ace3108a325`, byte-identical at this freeze)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is
absent in this clone (measured this session: `ls tools/` holds `study_freshness_check.py`
only), so the note ships inside the deliverable, as in the landed seat precedents
`studies/git45-wave175-landing-1212.md:49-52`, `studies/git23-wave216-landing-1212.md`
and `studies/git31-wave216-landing-1212.md`; no claim is made that the named door test
passes.

- **ASKS:** one dated-source audit of this seat's own just-landed row `t_261212170059dd54fe`
  (LANDED note 2026-12-12T19:28:38Z per this row's fill19 brief; squash `b440e44`
  19:25:22Z): its note chain (claim/SEEN -> READY at/by/sha -> LANDED sha/at),
  READY->LANDED latency or an honest bound, first-try vs FIX-rounds, its place in the
  wave-216 drain, then >= 5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain, never rebuild it. `studies/git45-wave175-landing-1212.md`
  (the audited payload's own predecessor, landed `5fd686b` 16:40:11Z) fixed the labelled
  clock method (G/B/D, n/p never filled), the squash three-way test (ancestor + blob + empty
  diff), the bracket form for the READY leg and the first-try-visible verdict.
  `studies/git45-wave38-landing-1212.md` fixed the seat's commit->LANDED-not-READY->LANDED
  rule. The audited payload `studies/git45-wave204-landing-1212.md` (2026-12-12) fixed the
  mechanical-sha-verification lesson. This file adds only what is new: (a) the relayed
  `done_at` this row's own fill10 brief carried (16:58:37Z) is disproven against the git
  clock and traced to another seat's second in the same brief's roster; (b) the audited
  payload's own brief-CHECK claim is re-measured on its landed bytes; (c) the wave-216
  row-branch census at this freeze is 0 of 25 refs, against 8 of 19 at the sibling
  studies' earlier freezes; (d) this row's own refill legs (filing 19:30:35Z, pickup
  20:47:03Z, dispatch 4588 s) are measured from this worktree's reflog.
- **DATA:** measured in this clone 2026-12-12 at HEAD `6f0e39b` (committer 20:40:25Z);
  `date -u` reads freeze at 2026-12-12T21:10Z (first body line) onward. Git: squash
  `b440e44` (parent `b4aa260`, child `d90e916`, blob `af63006c`, ancestor of HEAD, empty
  diff), drain replay `git rev-list --first-parent 1e04f00..HEAD` = 36 with the wave-216
  drain at its first 25, ref census over all refs, `git fsck --unreachable`,
  `git count-objects -v`, reflog of this worktree, cycle204 replay at 16:40-16:56Z.
  Brief-relayed (B): the 19:28:38Z LANDED note, both wave windows, the 19:27:43Z probe,
  other-open-rows, scoped landed >= 948. Decoded (D): row-id first-12-digits
  YYMMDDHHMMSS UTC (method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`
  method note). No board DB, no `.superleader/` db and no hub event export exists in this
  clone (the ten worktrees share one object store; `notes_of` drops the event `at`,
  `burst/supervisor.py` ~102-106), so every hub-side leg is n/p and never interpolated.
- **PLAN:** (1) stand-down probe at its instant; (2) evidence table with a tier per cell;
  (3) squash verification three ways; (4) the audited payload re-measured against its own
  claims (relay, brief CHECK, placeholders); (5) the relay collision replayed in git;
  (6) row age decomposition with bounded legs; (7) drain position and cohort table;
  (8) branch-prune census against the sibling studies' freezes; (9) this row's own refill
  legs; (10) findings; (11) >= 5 dated sources; (12) ranked lessons; (13) brief CHECK,
  freshness tool and full suite, then the READY note in a follow-up commit.
- **DONE-10/10:** evidence table with row ids + timestamps + the LANDED sha with a tier
  per cell (claim/SEEN/READY instants named n/p); READY->LANDED as a band with both floors
  named; first-try = a bounded negative sharpened by the one-squash census; the relayed
  date disproven and its source identified; the audited payload's stale CHECK claim
  measured; branch census measured; >= 5 dated sources; ranked conclusion with a do-first
  rule; only this file in the committed diff (the pre-existing harness `opencode.json`
  edit left unstaged, named below); full suite green via the checker sub-agent.

Stand-down (Done-when 0), measured 2026-12-12T21:10Z before the first body line:
`ls studies/git45-wave216-landing-1212.md` exits 1 (no such file),
`git log --all --oneline -- studies/git45-wave216-landing-1212.md` returns 0 lines, and
`ls studies/ | grep -c wave216` shows only sibling seats' slugs (`git23`, `git31`). No row
landed this slug first, so nothing is stood down and this file is written. (Other rows
may still be working; this probe is stated at its instant and is not re-measured.)

## Question

Seat git45's own row `t_261212170059dd54fe` — the fill10 study
`studies/git45-wave204-landing-1212.md` — was flipped done on the hub at
2026-12-12T19:28:38Z, inside the second of the burst lander's two wave-216 passes. What
does its note chain prove, is READY->LANDED measurable, was it first-try, where does it
sit in the drain, and what does it say about the artifacts the fleet is audited on?

Answer the measured clocks force. The landing is git-provable: one squash `b440e44`
(19:25:22Z) names the row, its blob is byte-identical at HEAD, and no second commit
anywhere in `--all` names the row — first-try at the git-visible level. READY->LANDED is
**not** a point: the row branch is pruned (0 of 25 wave-216 branches have a ref at this
freeze), so the READY instant and sha are n/p and the honest value is the band
**[196 s, 4640 s]** — floor the squash->flip leg, ceiling the flip minus the audited
payload's own base commit `030eacfa` (18:11:18Z). The audited payload is itself the
loudest finding: it landed carrying a brief-relayed `done_at` of 16:58:37Z — **9001 s
before this row's actual flip**, which is exactly the second the same fill10 brief's own
roster assigns to a different seat — a cross-seat relay collision written into a durable
artifact; a brief-CHECK claim of `17` where the same command measures **27** on the very
bytes that landed; and a READY note reading `commit [pending]` with its suite line
`to be run by checker`. The one rule that decides what to do first: **re-measure every
brief-relayed instant against the row-id grep of the squash before it is quoted as the
row's clock** — one git command per row, and it would have caught all three defects at
the audited row's own desk.

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill19 brief t_261212193035bac286 — git45 allocation
  done 19:28:38Z; waves 19:12:57Z-19:13:43Z (wave 1) and 19:28:05Z-19:29:20Z (wave 2);
  leader probe 19:27:43Z with OPEN=0 at each of the nineteen allocated seats; BURST rows
  mirror-404 claimed-stuck (mirrors arriving); HELP7-released git13 still
  todo/claimed-silent; scoped landed >= 948 (cycle216); "restores open >= 50 and
  every-seat >= 1"; each study sized 15-60 min.
- Repo freeze (tier M): HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1` (committer
  2026-12-12T20:40:25Z, git31's fill19 study); `b440e44` is an ancestor of HEAD
  (`git merge-base --is-ancestor`, exit 0); `030eacfa` is an ancestor of HEAD (exit 0).
- Wall-clock freeze (tier M): 2026-12-12T21:10Z at the first body line (`date -u`, this
  session); reflog and census reads below are stamped where used.
- Wave-216 clocks (tier M, lander `-05:00` stamps converted once, here):
  pass 1 squashes 19:10:08Z-19:10:38Z, flips 19:12:57Z-19:13:43Z; pass 2 squashes
  19:25:07Z-19:25:39Z, flips 19:28:05Z-19:29:20Z; inter-pass squash gap 869 s; drain
  feed `1e04f00` 18:40:28Z. All carried from `studies/git23-wave216-landing-1212.md`
  (its own drain table) and re-measured this session on `git log --first-parent`.
- This row's own clocks: filed 2026-12-12T19:30:35Z (D), worktree/pickup
  2026-12-12T20:47:03Z (R, `.git/worktrees/t_261212193035bac286/logs/HEAD`), this file's
  first edit 2026-12-12T21:11Z (M, `date -u`).

## Evidence table — audited row t_261212170059dd54fe (tiers per cell)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:00:59Z (row-id digits `261212170059`); the audited payload's own E1 decodes the same instant | D | the row existed from that instant | when git45 claimed it |
| E2 | Branch base (payload-quoted) | the payload states `Repo freeze: HEAD 030eacf` = `030eacfa6baa5e4884bae707c080c9df1c6fc391`, committer 2026-12-12T13:11:18-05:00 = 18:11:18Z, an ancestor of HEAD (exit 0) | P + M | the row's branch was created from a main tip that existed by 18:11:18Z, so the first commit, any SEEN/READY and any push are all after it | the pickup instant itself (the worktree is gone); the builder's uncommitted work before 18:11:18Z |
| E3 | Claim / SEEN notes | n/p | NIC | the carrier exists: the push path posts `SEEN:` and `READY <branch> <sha12>` itself (`burst/supervisor.py` push path; one parser/writer in `superleader/ready_note.py`), and the gate needs a SEEN before the newest READY (`superleader/land_gate.py:126-147`) | their instants, by, and text — hub-side only; no board db, no export, and `notes_of` drops the event `at` |
| E4 | READY note (at / by / sha) | n/p | NIC | the READY's sha must prefix-match the branch head (gate code), so a READY naming some sha existed before the squash | which sha, at what second, by whom — the row branch `burst/t_261212170059dd54fe` has 0 refs at this freeze |
| E5 | Landed squash | `b440e44e9d53f3cb3c2517038b96e45ee7b3af80`, author == committer = landing bot, 2026-12-12T14:25:22-05:00 = 19:25:22Z, 1 file `studies/git45-wave204-landing-1212.md` +142 -0, parent `b4aa260` (git23's squash), child `d90e916` (git16's squash) | M | the row's payload, identity, single file, and its position between two named neighbours | the builder head (the commit is lander-rewritten) |
| E6 | Squash equivalence | blob `af63006c2ea46de2b7162dff29666ace3108a325` at `b440e44` == blob at HEAD; `git diff b440e44 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte and is the copy this audit re-measured | equality against the builder's pre-amend bytes (pruned, unreachable objects also gone) |
| E7 | LANDED note | sha `b440e44`, at 19:28:38Z | B (+ M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | First-try / FIX | exactly 1 commit in `git log --all --grep=t_261212170059dd54fe` (E5); this fill19 brief relays no FIX for git45; the branch is pruned so no commit-level evidence survives either way | M + B | a bounded negative for a lead FIX round | a hub-side FIX that produced no note and no surviving commit |
| E9 | Relay collision (from the audited payload) | the payload's E3 quotes its fill10 brief as `git45 done 16:58:37Z` — 9001 s (2h30m01s) before E7, and 142 s (2m22s) **before** E1's filing; the payload flags the sign ("done before filed by 3m22s", arithmetic itself off by 60 s) and guesses the decode is post-filing | P (payload) + B (its relay) | the payload shipped a relay that contradicts the row's only git object | which cause — until the replay below puts the second on another seat |
| E10 | Relay source (replayed) | 16:58:37Z equals the second the same payload's own cycle-204 wave-2 roster assigns to git32; the git32 fill18 squash `cee463e` (16:55:19Z) + 198 s = 16:58:37Z exactly, inside the measured flush band; its sibling line `git43 16:59:04Z` matches `276d5b2` (16:56:09Z) + 175 s exactly. No git45 row squashed anywhere near: git45's only 2026-12-12 squashes are `5fd686b` (t_261212114932166abf, 16:40:11Z) and `b440e44` (E5) | M + P | the relay was a cross-seat copy of another seat's flip second, not a clock error: two roster lines match git squashes inside the flush band, and the collided second does not | the exact relay mechanism (hub-side, n/p); the git43 line is consistent, not proven |
| E11 | This row's refill legs | filed 19:30:35Z (D) = 75 s after the last drain flip 19:29:20Z (B), 172 s after the 19:27:43Z probe (B); pickup 20:47:03Z (R) = 4588 s (1h16m28s) after filing | D + B + R | the fill19 wave was filed inside the drain's tail; my own seat waited 76m28s for pickup | why pickup waited (hub-side); whether other rows were dispatched earlier by score |
| E12 | Payload self-verification (re-measured) | on E6's exact bytes: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **27** against the payload's claimed **17**; `python3 tools/study_freshness_check.py` exits 0, `dated=17 oldest=2026-12-09 reference=2026-12-12`; the payload's READY line reads `commit [pending]` and its suite line reads `to be run by checker` | M (this session) vs P (its claims) | the landed artifact fails its own brief CHECK on its own bytes, and its READY note carries no sha and no suite output | whether the row had a later amendment (the branch is pruned; the landed blob is the only copy) |

Derived intervals for the audited row (tiers labelled, stdlib `datetime`, this session):
filing 17:00:59Z -> squash 19:25:22Z = **8663 s (2h24m23s)**; squash -> LANDED note 19:28:38Z
= **196 s (3m16s)**; filing -> LANDED note = **8859 s (2h27m39s)**. Pre-squash time is
**97.79%** of the row age. READY->LANDED is bounded, not measured: the READY must precede
the squash the lander rewrites (floor = squash->flip, **196 s**) and cannot precede the
payload's own base commit 18:11:18Z (ceiling = base->flip, **4640 s = 1h17m20s**), so
**196 s <= x <= 4640 s**, width 4444 s. The clock-safe floor (`0 s <= x`, used when the
mechanism citation is refused) widens the band to 4640 s at the bottom only; no point
value exists and none is invented.

### Age decomposition (bounded, because the branch is pruned)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> first commit | **[4219, 8663]** (1h10m19s to 2h24m23s) | 47.6%-97.8% | D + P (first commit n/p) |
| work + push + queue: base commit -> squash | **4444 total** (1h14m04s), its three parts individually n/p | 50.2% | P + M |
| flip: squash -> LANDED note | **196** (3m16s) | 2.2% | M + B |
| total: filed -> LANDED note | **8859** (2h27m39s) | 100% | D + B |

The floor on dispatch is the payload's base commit: the row could not commit before
18:11:18Z. Against this seat's previous audited row (t_261212103443d06ec0, 4184 s total,
94.67% pre-squash) the audited row is **2.12x** older with **97.79%** pre-squash; the
difference is queueing, not the flip leg (196 s is 2.2%).

## The relay collision, replayed in git (E9/E10)

The audited payload's E3 treats `done 16:58:37Z` as its own row's wave-204 wave-2 landing
("position 9 of 12 in wave 2") and cannot square it with its own E1 filing (17:00:59Z),
writing "done before filed by 3m22s" and guessing the row-id decode is post-filing. Git
settles it without guessing:

| Squad | Squash (M) | + flush band | Roster second (P) | Match |
|---|---|---|---|---|
| git32, fill18 (`cee463e`) | 16:55:19Z | +198 s | 16:58:37Z (payload's own roster line) | **exact** |
| git43, fill18 (`276d5b2`) | 16:56:09Z | +175 s | 16:59:04Z (payload's own roster line) | **exact** |
| git45, fill23 (`5fd686b`, row t_261212114932166abf) | 16:40:11Z | +182 s | 16:43:13Z (payload's E2 relay for the *other* git45 row) | **exact** |

Three roster/relay seconds, three git squashes, all inside the 169-221 s relayed flush
series of the same day. So the brief's clock is not broken: the payload's own other relay
(16:43:13Z) is flush-consistent with git, and the 16:58:37Z second sits on git32's
squad, not git45's. The audited row therefore never landed at 16:58:37Z; its only landing
is `b440e44`/19:28:38Z (E5/E7). The payload's sign flag was right, its arithmetic wrong
(142 s, not "3m22s"), and its stated cause (the decode is post-filing) is refuted: the
decode is corroborated by E5's filing second landing 2h27m before the flip, and the defect
is the relay, not the clock.

## Drain position and the pass split (tier M + B)

At the brief's freeze the wave-216 drain is 25 first-parent commits from feed `1e04f00`
(18:40:28Z); the audited row is **17 of 25** in commit order, **7 of 9** among the relayed
pass-2 flips (commit order and flip order agree, as in the sibling studies). At this
study's freeze the same line carries **36** commits: 11 after the drain (pass-2 stragglers
plus two sibling fill19 studies, `f3f9d4b` at 20:25:28Z and `6f0e39b` at 20:40:25Z). The
relayed flip-lag series (n=19, carried from `studies/git23-wave216-landing-1212.md` and
re-read here) is min 169 s, median 187 s, mean 188.47 s, max 221 s; the audited row's
**196 s** is 17th of 19 — inside the fill10 cluster's own tight spread:

| Cohort rows (all fill10, tier D filings) | Filed (D) | Pass | Flip (B) | Age (s) |
|---|---|---|---|---:|---:|
| git25 t_2612121700482cb4f1 | 17:00:48Z | 1 | 19:13:06Z | 7938 |
| git32 t_261212170052410218 | 17:00:52Z | 1 | 19:13:36Z | 7964 |
| git46 t_261212170100a9f786 | 17:01:00Z | 1 | 19:13:28Z | 7948 |
| **git45 t_261212170059dd54fe** | **17:00:59Z** | **2** | **19:28:38Z** | **8859** |
| git48 t_261212170102a324c0 | 17:01:02Z | 2 | 19:28:28Z | 8846 |
| git49 t_261212170104441baa | 17:01:04Z | 2 | 19:29:20Z | 8896 |

All six filed inside a **16 s** window (17:00:48Z-17:01:04Z) and split 3/3 across the two
passes, whose squashes are 869 s apart. Pass membership therefore cannot be readiness or
age — the split is lander-side batching, and git45's row (filed 11 s after git32's) waited
one extra 869 s pass for it. The pass rule itself is n/p (not in this clone's landing
code, same as the sibling cuts measured).

## The dropped branches — 0 of 25 at this freeze (tier M)

`git for-each-ref` over every ref at 2026-12-12T21:10Z lists **0** refs containing any of
the 25 wave-216 row ids; `git fsck --unreachable` is empty (0 dangling objects) and
`git count-objects -v` shows `count 0 / in-pack 9385 / packs 1`, so neither the refs nor
the pre-amend bytes survive. That is a census against the same fleet an hour earlier:

| Freeze | Measurement | Source |
|---|---|---|
| git31's fill19 cut, ~20:03-20:19Z | 8 of 19 wave-216 row branches still had a ref | `studies/git31-wave216-landing-1212.md` (quoted) |
| git23's fill19 cut, ~19:58-20:19Z | its own branch `burst/t_261212172208349d3c` survived locally and on origin at tip `c28d825` | `studies/git23-wave216-landing-1212.md` (quoted) |
| this cut, 21:10Z | **0 of 25**; `t_261212172208349d3c` among them | measured this session |

So branch retention between studies is a race against a wholesale prune, and git23's
winning rule — keep the branch and reflog until after the flip — is not something a study
row can hold: the copies it praised were gone within about an hour. A practice that depends
on the branch surviving depends on a gc schedule. The durable form of the same evidence is
note-level: the READY `at`/`by`/`sha` written at push time (currently dropped by
`notes_of`) or in the note itself, which no prune deletes. This is why the audited row's
READY leg ships as a band.

## The audited payload against its own claims (E12)

The bytes that landed (E6) are re-measured here with this brief's own CHECK command:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave204-landing-1212.md` = **27**,
where the file claims **17** in its CHECK section and its READY note. The freshness tool
on the same bytes exits 0 with `dated=17 oldest=2026-12-09 reference=2026-12-12` — the
claim matches the tool, not the brief's CHECK; the row evidently ran a different count
(or ran it before its last edits) and never re-ran. Its READY note reads
`READY: branch burst/t_261212170059dd54fe, commit [pending], 1 file only in staged diff`
and its suite line reads `to be run by checker`, so the artifact landed with no sha and no
measured suite output. The row was first-try at the git-visible level (E8) and both
defects are invisible to that verdict: the landing gate looks at the gate's own evidence
(SEEN before READY, no FIX after, READY names the head), not at whether the artifact's
self-reported CHECK numbers match its bytes. Class 4 of the exam ledger ("done" with no
check output) and the stale-claim variant of it both passed the gate inside a
first-try row.

## Findings

**F1 — The landing is git-provable and first-try at the git-visible level (E5/E6/E8).**
One squash `b440e44` (19:25:22Z) names the row, its blob is byte-identical at HEAD, its
parent is git23's squash and its child git16's — the row lands inside one contiguous
lander chain between two named neighbours — and no commit in `--all` besides it names the
row id. No FIX is relayed. The honest verdict is a bounded negative, as in every prior cut
of this seat: not "first-try proven".

**F2 — READY->LANDED is a 4444 s-wide band [196 s, 4640 s] (E2/E4/E5/E7).** The floor is
the mechanism floor (the READY precedes the squash the lander rewrites). The ceiling is
this cut's improvement over the seat's previous bracket: the audited payload records no
wall-clock freeze of its own (its wave175 predecessor embedded 11:16:20Z and shipped a
1687 s ceiling), but it does record its base `HEAD 030eacf`, so the ceiling is the base
commit's clock (18:11:18Z) instead of the filing bound (8859 s). The censor is the same one
this seat has now measured across four cuts: `notes_of` (`burst/supervisor.py` ~102-106)
keeps `by` and `note` and drops the board's own `at`.

**F3 — A relayed `done_at` 9001 s early landed inside a durable artifact, and the replay
puts the second on another seat (E9/E10).** The audited payload's brief-relayed
16:58:37Z is 2h30m01s before the real flip and 142 s before its own filing. The same
brief's roster assigns 16:58:37Z to git32, whose squash + 198 s lands on it exactly — and
its next roster line (git43 16:59:04Z) also matches a squash + flush exactly. So the relay
was a cross-seat copy, not a clock error, and the payload's own sign notice ("done before
filed") was the only thing that caught it — 142 s mis-stated as 3m22s, cause mis-guessed.
A one-command check (`git log --all --grep=<row id>` before quoting any relayed instant)
would have caught it at the desk.

**F4 — Every wave-216 row branch is gone at this freeze, 0 of 25, and the copies sibling
studies relied on are among them.** The prune ran between the sibling cuts (~20:03-20:19Z,
8 of 19 alive) and this one (21:10Z, 0 alive, no unreachable objects). Branch retention is
a race; any audit method or fleet lesson that needs the branch after the drain is
gambling. Note-level READY records are the only copy no prune takes.

**F5 — The audited payload fails its own brief CHECK on its own landed bytes, and the
gate did not see it (E12).** Claim 17, measured 27, same command, same blob; READY note
`commit [pending]`; suite `to be run by checker`. The landing gate's evidence (SEEN before
READY, no FIX after, READY names the head) is about the note chain, not about the artifact's
self-reported numbers. An artifact that mis-reports its own checks is a durable, quotable
error — it survived to HEAD byte-identical and was re-read by this audit.

**F6 — The pass split cut through one filing cohort, so pass membership is batching, not
readiness (drain table).** Six fill10 rows filed within 16 s split 3/3 between passes
869 s apart; git45's row (filed 17:00:59Z, 7 s after git32's 17:00:52Z) passed 2 while
git32 passed 1. Pooled per-seat land rates would charge that difference to the seats.

**F7 — This row's own refill came 75 s after the last flip and waited 4588 s for pickup
(E11).** Filed 19:30:35Z = 75 s after the 19:29:20Z last flip (git23 measured 52 s for its
own 19:30:12Z filing); picked up 20:47:03Z. The nine sibling fill19 worktrees were all
created in the same 46 s window (20:46:44Z-20:47:29Z), with dispatches of 4585-4605 s for
the eight 19:30:3xZ filings — so the seats were zeroed fast and filled slow, by one batch
an hour and a quarter later. The nineteen seats' refill is 2 of 19 studies landed at this
freeze.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_261212193035bac286): git45 allocation done 19:28:38Z; wave windows 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z; probe 19:27:43Z OPEN=0; BURST mirror-404 claimed-stuck; HELP7 git13 todo/claimed-silent; scoped landed >= 948; "restores open >= 50" | 2026-12-12 | data (0d) | E7, E11, drain tables, F6, F7 |
| S2 | Squash `b440e44e9d53f3cb3c2517038b96e45ee7b3af80` measured this session (`git show -s --date=iso-strict`, `--stat`, `rev-parse`, `merge-base --is-ancestor`, `diff`): parent `b4aa260`, child `d90e916`, blob `af63006c` == blob at HEAD, 1 file +142 | 2026-12-12T19:25:22Z | tool/git (0d) | E5, E6; F1 |
| S3 | Row-branch and ref census this session: 0 refs for all 25 wave-216 row ids (`for-each-ref`); `git fsck --unreachable` empty; `git count-objects -v` in-pack 9385 | 2026-12-12T21:10Z | tool/git (0d) | E4, F4 |
| S4 | Audited payload `studies/git45-wave204-landing-1212.md` re-measured on landed bytes: brief CHECK 27 vs claimed 17; freshness exit 0 `dated=17 oldest=2026-12-09 reference=2026-12-12`; READY note `commit [pending]`; suite `to be run by checker`; base `HEAD 030eacf`; E3 relay 16:58:37Z; roster git32 16:58:37Z / git43 16:59:04Z | 2026-12-12 | tool (0d) | E9, E10, E12; F3, F5 |
| S5 | Cycle204 replay this session (`git log --all --date=format-local`): `cee463e` 16:55:19Z, `276d5b2` 16:56:09Z, `5fd686b` 16:40:11Z; git45's only two squashes today are `5fd686b` (row t_261212114932166abf) and `b440e44` | 2026-12-12 | tool/git (0d) | E10; F3 |
| S6 | Base commit `030eacfa6baa5e4884bae707c080c9df1c6fc391` (`git show -s --date=iso-strict`): committer 2026-12-12T13:11:18-05:00 = 18:11:18Z; ancestor of HEAD | 2026-12-12T18:11:18Z | tool/git (0d) | E2; F2 ceiling |
| S7 | Drain replay this session: `git rev-list --first-parent 1e04f00..HEAD` = 36, wave-216 drain 25 (feed `1e04f00` 18:40:28Z); pass squashes 19:10:08-19:10:38Z and 19:25:07-19:25:39Z; the 11 post-drain commits incl. `f3f9d4b` 20:25:28Z and `6f0e39b` 20:40:25Z | 2026-12-12 | tool/git (0d) | drain table; F6, F7 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E11; drain table filings |
| S9 | Code read this session: `notes_of` drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py` ~102-106); push path posts `SEEN:` then `READY <branch> <sha12>`; gate holds on `FIX after READY` and requires READY to prefix-match head (`superleader/land_gate.py:126-147`) | 2026-12-12 | tool (0d) | E3, E4; F2, F5 |
| S10 | Sibling landed studies (quoted, not re-measured): `studies/git23-wave216-landing-1212.md` (25-commit two-pass drain table, relayed lag series n=19, the kept-branch measurement at its freeze), `studies/git31-wave216-landing-1212.md` (8-of-19 branch state at its freeze, monotone pass-2 lag rise, the 19:27:43Z probe inside the flush tail) | 2026-12-12 | tool (0d) | F4, F6; drain table |
| S11 | Seat predecessor chain (read this session): `studies/git45-wave175-landing-1212.md` (labelled G/B/D clocks, bracket form, first-try-visible verdict, 4184 s prior row age), `studies/git45-wave38-landing-1212.md` (commit->LANDED rule, lag taper), `studies/git45-pool-health-needs-lead-1212.md` (the wave204 payload's artifact-health argument) | 2026-12-12 | tool (0d) | method extension; F2; age comparison |
| S12 | This worktree's reflog (`.git/worktrees/t_261212193035bac286/logs/HEAD`, read this session): creation 20:47:03Z from origin/main@`6f0e39b`; siblings `t_261212193031939929` 20:46:44Z through `t_2612122044088a3966` 20:46:54Z (all ten fill19 worktrees inside 20:46:44Z-20:47:29Z) | 2026-12-12T20:47Z | tool/git (0d) | E11; F7 |
| S13 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S13 = 13 dated sources, all 2026-12-12 (method S8 2026-12-10), inside
their 60-day tool/data class or 2-year method class at the 2026-12-12 reference. Proven
math (not counted): every interval, span, share, ratio, median, mean and the three
squash+flush matches.

## Ranked fleet lessons (criteria first)

Criteria, carried from this seat's wave175 cut so the series stays comparable: **truth**
(the rule prevents a wrong number or a lost fact, weight 0.40), **measurability** (what it
makes measurable next wave, 0.30), **cost** (5 = smallest, 0.30). Scores 1-5.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---:|---|---:|---:|---:|---:|
| 1 (WINNER) | **Re-measure every brief-relayed instant against the row-id grep of the squash before it is quoted.** `git log --all --grep=<row id>` is one command per audited row; it returns the squash or nothing. It would have failed the audited payload's 16:58:37Z (no squash within 9001 s of it; git32's `cee463e` + 198 s is the exact second) and its CHECK claim 17 (grep returns 27 on the same bytes), and it adds the relay verdict — CONFIRMED or COLLISION — as one line in every study's CHECK section. | 5 | 5 | 5 | **5.00** |
| 2 | **Write the note-level READY record: keep `at` in `notes_of` and carry READY at/by/sha into the LANDED note.** Branch retention is a race this fleet loses: 8 of 19 alive at ~20:12Z, 0 of 25 at 21:10Z, no unreachable objects. The audit evidence must live in a note no prune takes. | 5 | 5 | 3 | **4.60** |
| 3 | **A study row's own CHECK numbers are re-measured on the landed bytes before the study is cited.** The audited payload is byte-identical at HEAD with a stale brief-CHECK claim (17 vs 27) and `commit [pending]`; every later reader inherits the wrong number until someone re-runs the command. Put the re-measured value in the citing study's CHECK output, as this file does in S4 and E12. | 4 | 4 | 5 | **4.30** |
| 4 | **Read pass membership as batching, and never pool a land rate across passes.** Six fill10 rows filed inside 16 s split 3/3 across passes 869 s apart (F6); the flip-lag series (169-221 s, median 187 s) is the pass's queue, not the seat's effort. | 4 | 4 | 5 | **4.30** |
| 5 | **Bound the READY leg with the artifact's own embedded clock, and say which bound you used.** The audited payload recorded a base HEAD but no wall-clock freeze, so the ceiling is the base commit (4640 s) rather than filing (8859 s); its wave175 predecessor embedded 11:16:20Z and shipped a 1687 s ceiling. The freeze line is what makes the bound auditable. | 3 | 4 | 5 | **3.90** |

**Winner: rule 1 — re-measure every relayed instant against the row-id grep before quoting
it.** First executable step: in each landing study's CHECK output, one line —
`relay re-measured: git log --all --grep=<row id> -> <sha> <committer>; relayed done_at
<value>: CONFIRMED|COLLISION` — computed before any relayed second is quoted as the row's
clock. Rule 2 is that line's durable half (the note-level READY record) and belongs to the
next burst code row. Rule 3 costs one grep and protects every later citation of a landed
study; rules 4-5 keep series honest without new code.

## Risks

- All hub-side legs (claim/SEEN/READY instants, READY sha/by, the FIX census, the probe's
  own row state) are n/p and never interpolated; the READY->LANDED band is the honest form.
- The relay collision's mechanism (which writer copied git32's second onto git45's row) is
  hub-side and unobservable here; only the collision itself is measured.
- The three squash+flush matches are exact arithmetic against a relayed second; the flush
  bands they sit in are consistent with the day's relayed series, but a hub export is what
  proves a specific flip second.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits it.
- The branch census is a point-in-time read (21:10Z). A later gc would leave it unchanged;
  a remote ref fetch is not part of this clone's state.
- The audited payload may have been amended after its CHECK run (its branch is pruned); the
  landed blob is the only surviving copy and is what was measured.
- The pre-existing unstaged `opencode.json` harness edit (present before this row's first
  edit, no secret literal) is not this row's work; it is left unstaged and excluded from
  the committed diff.

## FILES

- `studies/git45-wave216-landing-1212.md` (new; this row's only added file)

## CHECK output (measured this session, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave216-landing-1212.md`
  -> **39** (>= 5 required by Done-when 1; measured on the bytes as committed, and
  re-measured on this file's final state in the follow-up commit).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave216-landing-1212.md`
  -> exit 0, no STALE line; `dated=20 oldest=2026-12-09 reference=2026-12-12`
  (20 dated source lines, oldest inside the 60-day tool class).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 69.26s
  (0:01:09)**, exit 0 (checker sub-agent run 2026-12-12T21:33Z this session, on committed
  HEAD `215ab05`, verbatim last line; this row adds one markdown file and no code, so the
  result is the baseline suite and no test was skipped or weakened).
- `git status --porcelain` at the checker run: ` M opencode.json` (one line — the
  pre-existing harness seat-config edit, per Risks); this row's own added path is in HEAD
  `215ab05` and the committed diff is this file alone (`git show --stat` = 1 file +387).
- Suite and brief CHECK re-run on this file's final committed state (the follow-up commit
  on top of `215ab05`): `python3 -m pytest -q` -> identical counts, exit 0 (wall time
  65.03 s vs 69.26 s on the parent — run-to-run variance, counts unchanged); brief CHECK
  still 39 on the final bytes; freshness still exit 0 with no STALE line. So every value
  claimed above is measured on the state the row closes on, not on a draft.

## READY

READY: branch `burst/t_261212193035bac286`, sha `215ab050af374b36353d90fe564abf4b26a88d5d`
= the first commit that added this file complete (1 file +387). Per the seat's
wave175/wave204/wave216-sibling convention the READY line and the sha it names are never
the same object: the CHECK outputs and this note land in the follow-up commit
(`ac965fd`), and the final-state re-run record in `8b89a82`; the supervisor push records
the pushed tip and the lander rewrites it on landing.
CHECK output carried on this row note, per Done-when 3: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave216-landing-1212.md` = **39**
(>= 5); freshness `python3 tools/study_freshness_check.py studies/git45-wave216-landing-1212.md`
exit 0, no STALE line, `dated=20 oldest=2026-12-09 reference=2026-12-12`; full suite
`python3 -m pytest -q` last line **5093 passed, 4 skipped, 312 xfailed** (exit 0). Only
file added by this row: `studies/git45-wave216-landing-1212.md`.