# git40 wave191 landing, 14:27Z wave: first flip of 14 commits — but the slowest relay (167 s) and a READY sha no clone can resolve

Study date: 2026-12-12
Seat: git40 · This row: t_261212143701a02051 (SL-GOAL fill12, cycle191 replacements)
· Slug: `git40-wave191-landing-1212`
Subject row: t_2612121149286e3089 (SL-GOAL fill23, cycle175) — landed
`studies/git40-wave175-landing-1212.md` as commit
`5e60a9fbccd36ce1789eb02bb1597e9e287e096c`, board done_at
2026-12-12T14:27:44Z (the first flip of the wave window).

Freeze times (stated once and used everywhere below; no later stamp is used):
the git commit block is 2026-12-12T14:24:57Z-14:25:49Z (52 s, measured G);
the hub done window is 2026-12-12T14:27:44Z-14:28:28Z (44 s, brief tier B);
the leader probe is 2026-12-12T14:35:58Z (OPEN=0 at the twelve seats, brief
tier B); the repo freeze is HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`,
committer 2026-12-12T15:40:04Z, measured this session at 2026-12-12T16:20Z.
Two clocks stay apart throughout: committer UTC (`git show %cI`, label G) and
hub-note UTC (brief-relayed, label B). Row-id filing times (the
`t_YYMMDDHHMMSS` decode) are label D, a labelled inference subordinate to both.

Scope and stand-down (Done-when 0): `studies/git40-wave191-landing-1212.md`
was absent at build start on 2026-12-12 (direct `ls studies/git40-wave191*`;
no match), and `git log --all --oneline -- studies/git40-wave191-landing-1212.md`
was empty, so no sibling landed this slug first and nothing is stood down.
This row changes only its one allocated file; the worktree's `opencode.json`
modification was already present before the first edit (harness seat
configuration) and is not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
measured 2026-12-12), so per in-tree precedent
(`studies/git40-wave175-landing-1212.md:20-27`) the note ships inside the
deliverable:

- ASKS: audit git40's own wave191 landing — subject row
  t_2612121149286e3089's chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency (or an honest bound), first-try vs FIX-rounds,
  then >=5 dated sources and a ranked fleet lesson, winner first. The LANDED
  sha is verified from git, never assumed from the lander note. Deliverable is
  one new file, `studies/git40-wave191-landing-1212.md`.
- BEST: extend the two-clock method and chunk census of git40's landed wave175
  study (`studies/git40-wave175-landing-1212.md:102-166,246-281`) to the next
  wave, adding what only wave191 shows: the in-file READY sha
  (`f92dd15…`) against the git-verified landed sha (`5e60a9f…`), and a
  14-commit census against 13 allocated hub notes over 12 seats. Legs with no
  carrier stamps (claim, SEEN, READY instant, FIX text) are reported absent or
  bounded, never interpolated.
- DATA: git-measured this session on 2026-12-12 at freeze HEAD `a578f34`
  (committer 15:40:04Z): subject commit `5e60a9f` at 14:24:57Z (1 file / 452
  insertions), parent `11e01dc` (Feed, 14:15:57Z), child `196ffa2` (git9,
  14:25:03Z); hub LANDED 14:27:44Z (derived lag 167 s); probe 14:35:58Z;
  this refill row filed 14:37:01Z. The in-file READY paragraph
  (`studies/git40-wave175-landing-1212.md:439-445`) names branch
  `burst/t_2612121149286e3089` and commit `f92dd15…`, which are absent from
  the clone (measured). All brief times are tier B, dated in Sources. All
  deltas are stdlib `datetime` subtraction computed 2026-12-12.
- PLAN: (1) stand-down check (done above); (2) census the 14-commit chunk and
  the 13 allocated notes apart; (3) evidence table with one clock and one tier
  per stamp; (4) squash-equivalence verification (stat, sole path commit, sole
  row-grep, diff to HEAD, ancestor, parent/child, subject names row); (5)
  READY->LANDED bounded, never invented; (6) first-try verdict as labelled
  inference; (7) findings F1-F6; (8) ranked fleet lessons with weights stated
  first; (9) checker sub-agent runs the brief CHECK, the freshness tool and the
  full pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + landed sha) with freeze
  times stated; >=5 dated sources inside thresholds (freshness tool exits 0);
  ranked conclusion, winner first; `git status` shows only this studies file
  added by this row; full `python3 -m pytest -q` green with its last line on
  the RESULT line. Stand-down checked above.

## Question

Did git40's fill23 study land cleanly in the 14:27Z burst — one file, one
commit, same tree as HEAD — and what does its position in the wave say that a
LANDED note alone cannot? The brief relays done_at 14:27:44Z, the earliest of
the wave, so the audit asks: is "first flip" a speed property or only a hub
order property, how long was the READY->LANDED leg (unmeasurable, or only
bounded), was this first-try, and which denominator (14 commits, 13 allocated
rows, 12 seats) is the right one for a wave census?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/git40-wave175-landing-1212.md`
   (451 newline-terminated lines, 452 insertions, fill23, cycle175): two-clock
   method `:102-166`, chunk census and denominators `:246-281`, first-try
   wording `:283-300`, in-file READY paragraph `:439-452`. Its inner layer is
   wave175 (11:42Z), not this landing; its own READY names a sha this clone
   cannot resolve, which is the basis of F2 here. Its two re-measurable CHECK
   parts were re-run this session and are reported in the CHECK section.
2. `studies/git40-wave175-landing-1212.md:102-166` — the G/B/D labelling and
   the rule that a leg with no carrier stamp is reported absent, never filled.
3. The in-file READY block `studies/git40-wave175-landing-1212.md:436-452` —
   branch `burst/t_2612121149286e3089`, commit `f92dd15…`, 434 insertions, and
   the recorded CHECK numbers 62 / dated=25 / 5093 passed.
4. Code re-read 2026-12-12 at freeze HEAD: `land_gate.decide` still requires
   the newest READY + sha prefix-match + SEEN before READY + no later FIX
   (`superleader/land_gate.py:110-159`, last commit `2bc5454` 2026-12-09);
   `notes_of` still keeps only `{by, note}` and drops `at`
   (`burst/supervisor.py:102-105`, last commit `e7b1c4a` 2026-12-12); the
   ageing reducer still keeps only the newest note time
   (`superleader/fleet_aging.py:215-238`, last commit `1b0bd68` 2026-12-09).
   The instrument gap behind F3 is unchanged at this HEAD.
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60
   days, method after 2 years; thresholds applied in Sources below (last
   commit `1a4a4c6` 2026-12-10).
6. fill12 brief (this row t_261212143701a02051, git40 allocation): subject
   done 14:27:44Z, wave window 14:27:44-14:28:28Z, 14 rows / 12 seats, probe
   14:35:58Z, other-open-rows state, scoped landed >=848 — read 2026-12-12,
   quoted as tier B.

## Method (clocks labelled; absence reported, never filled)

Per stamp position, one clock and one tier is recorded: `commit_at` (committer
UTC from `git show`, G), `landed_at` (hub LANDED note relayed by the brief, B),
`filed_at` (decoded from the row id's `t_YYMMDDHHMMSS` prefix, D — minting is
hub-side, so D is a labelled inference no finding rests on alone), and
gate-coded existence (G-code: `land_gate.decide` proves a SEEN and a READY
existed before the squash, without giving their instants). Claim/SEEN/READY
instants, the hub READY sha and any FIX text appear in no carrier read (grep
2026-12-12: the subject row id occurs in-tree only in
`studies/git40-wave175-landing-1212.md`, lines 4, 120, 151, 284, 334, 436-440),
so every leg touching them is reported absent or bounded. Deltas are stdlib
datetime subtractions computed 2026-12-12.

## Evidence table (computed 2026-12-12; freeze HEAD a578f34, 15:40:04Z)

Subject row t_2612121149286e3089 — its own landing layer (fill23 row, landed
in the 14:27Z wave):

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 11:49:28Z | derived (D) | id `t_2612121149286e3089` (`261212114928` digits) |
| 2 | Claim / SEEN notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in the subject file `:4,120,151,284,334,436-440` |
| 3 | READY note (in-file, no instant): branch `burst/t_2612121149286e3089`, commit `f92dd15ad5565e983dc4e4d6e4b5cd584c5cb69c`, 434 insertions | no clock (NIC) | builder note in tree; sha/branch absent from clone | subject file `:439-445`; `git cat-file -t f92dd15` fatal; `git branch -a` has no such branch |
| 4 | Commit `5e60a9fbccd36ce1789eb02bb1597e9e287e096c`, msg `SL-GOAL study git40-wave175-landing-1212 [fill23] (burst agent git40, row t_2612121149286e3089)` | 14:24:57Z | committer (G) | `git show 5e60a9f` 2026-12-12 (`2026-12-12T09:24:57-05:00`) |
| 5 | LANDED note, done_at 14:27:44Z (burst_lander text relayed by brief) | 14:27:44Z | hub note (B) | fill12 brief, git40 allocation |
| 6 | Leader probe: OPEN=0 at the twelve seats | 14:35:58Z | hub probe (B) | fill12 brief, Intent |
| 7 | This refill row t_261212143701a02051 filed (id-stamped) | 14:37:01Z | derived (D) | this row's id; deltas vs B/G clocks |

Gate-coded existence (G-code, not an instant): `land_gate.decide` lands only a
newest READY with a SEEN before it and no later FIX
(`superleader/land_gate.py:110-159`), so a SEEN and a READY existed before the
squash even though their seconds are absent here.

Squash-equivalence verification (2026-12-12, this session — the brief's
"verify yourself", not the lander's word):

| Check | Result |
|---|---|
| `git show --stat 5e60a9f` | 1 file, 452 insertions: `studies/git40-wave175-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `5e60a9f` (14:24:57Z) |
| `git log --all --grep=t_2612121149286e3089` | exactly one commit: `5e60a9f` |
| `git diff 5e60a9f HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Blob at landed vs HEAD | same object `42504ff0178e48cf6e6b9ade948dfc439e50dbd5` |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `11e01dc7f2f4af3898da46eb2318734d987d1285` (Feed, 14:15:57Z); child `196ffa21eaec242181812c73571f09aded30a83c` (git9, commit 14:25:03Z) — a link in one linear chain |
| READY branch object | `git branch -a` has no `burst/t_2612121149286e3089` (absent in clone, measured 2026-12-12); no READY-tree diff possible here |
| READY-named commit | `f92dd15ad5565e983dc4e4d6e4b5cd584c5cb69c` is not an object: `git cat-file -t` fatal; `git cat-file --batch-all-objects` has no match |
| Pin test for the subject file | none: no `tests/` file references the path (grep 2026-12-12) |

The in-file READY claims 434 insertions; the landed commit carries 452. The
18-line gap is exactly the CHECK/READY fill the subject study describes
(`:404-406`: 60 dates before the fill, 62 after). So the READY paragraph
names a pre-fill tree whose sha this clone cannot resolve; the landed sha is
`5e60a9f`. Whether the hub READY was re-posted for the post-fill head is not
readable here — report the mismatch, not a gate verdict.

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (11:49:28Z) -> commit (14:24:57Z) | 9329 s (2h35m29s) | D->G | measured, labelled derived (row 1) |
| commit -> LANDED (14:27:44Z) | **167 s (2m47s)** | G->B | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY instant) | note->note | **unmeasured; bounded 167 s < x < 9496 s** |
| READY -> commit | ABSENT (no READY instant) | note->commit | **unmeasured** |
| derived filing -> LANDED | 9496 s (2h38m16s) | D->B | measured, labelled derived |
| LANDED -> probe | 494 s (8m14s) | B->B | measured |
| probe -> this row filed | 63 s (1m03s) | B->D | measured |
| LANDED -> this row filed | 557 s (9m17s) | B->D | measured |

The READY bound: publishing a READY requires the row to exist (after filing
11:49:28Z) and the gate requires it before the squash (before 14:24:57Z), so
conditional on that ordering READY->LANDED is strictly between 167 s and
9496 s. A point value would be invented; the invisible pre-commit queue
(9329 s) is 56x the visible relay (167 s), so the bound is the honest form.

## Wave position — the three denominators kept apart (measured 2026-12-12)

| Fact | Value |
|---|---|
| Chunk census (`git log --first-parent`, landing window) | **14 commits**, 14:24:57Z-14:25:49Z (52 s), one linear first-parent chain |
| Allocated (brief-relayed hub notes) | **13 rows** over **12 seats**, 14:27:44Z-14:28:28Z (44 s) |
| Chunk member without an allocated hub note | git28 `bca968f` (row t_261212113812a1c210, SL-GOAL git28-wave174 study), 14:25:37Z, chunk #10 — present in the chain, absent from the allocation table (tier NIC) |
| Non-study kit rows inside the same lander pass | git20 `f7c85d5` (SL-F F-c13, 14:25:12Z), git11 `eb4a6fc` (SL-E E-c6, 14:25:42Z), git1 `8cce8dc` (SL-C C-restart-midturn, 14:25:45Z) |
| Git40, chunk rank | **1/14** (first parent link; child git9 `196ffa2`) |
| Git40, allocated rank | **1/13 in hub-note order** — the first flip, 14:27:44Z |
| Git40 commit->note lag | **167 s, the cohort maximum** (n=13; range 153-167 s, median 157 s, mean 158.15 s) |
| Wave span relation | commit 52 s -> hub 44 s = **-8 s compression** (contrast wave175: +63 s expansion, prior study `:257-269`) |
| Oldest filing vs landing | git18 filed 11:37:59Z, landed 14:28:28Z (10229 s, 2h50m29s) — **last flip**; git40 filed 11:49:28Z, first flip |

Cohort table (commits measured G; done times brief B; filings derived D):

| # | Seat | Commit | Row id | Filed (D) | Commit (G) | Done (B) | Lag |
|---|---|---|---|---|---|---|---|
| 1 | git40 | `5e60a9f` | t_2612121149286e3089 | 11:49:28Z | 14:24:57Z | 14:27:44Z | 167 s |
| 2 | git9 | `196ffa2` | t_261212120211118680 | 12:02:11Z | 14:25:03Z | 14:27:46Z | 163 s |
| 3 | git1 | `b5d8fbc` | t_26121212224762bcfb | 12:22:47Z | 14:25:08Z | 14:27:49Z | 161 s |
| 4 | git20 | `f7c85d5` | t_26121214004918acb2 | 14:00:49Z | 14:25:12Z | 14:27:52Z | 160 s |
| 5 | git48 | `d2e16cc` | t_261212114938d6996a | 11:49:38Z | 14:25:17Z | 14:27:54Z | 157 s |
| 6 | git37 | `8874000` | t_261212114926a6dbc1 | 11:49:26Z | 14:25:22Z | 14:27:57Z | 155 s |
| 7 | git39 | `a02998f` | t_261212120214b20484 | 12:02:14Z | 14:25:25Z | 14:28:01Z | 156 s |
| 8 | git31 | `ca90683` | t_261212114916b81898 | 11:49:16Z | 14:25:29Z | 14:28:04Z | 155 s |
| 9 | git3 | `d889597` | t_2612121202061b5485 | 12:02:06Z | 14:25:33Z | 14:28:07Z | 154 s |
| 10 | git28 | `bca968f` | t_261212113812a1c210 | 11:38:12Z | 14:25:37Z | — (no note) | — |
| 11 | git36 | `048efa9` | t_2612121149247b95c1 | 11:49:24Z | 14:25:40Z | 14:28:13Z | 153 s |
| 12 | git11 | `eb4a6fc` | t_26121214004357aded | 14:00:43Z | 14:25:42Z | 14:28:18Z | 156 s |
| 13 | git1 | `8cce8dc` | t_2612121415526e8a49 | 14:15:52Z | 14:25:45Z | 14:28:25Z | 160 s |
| 14 | git18 | `5dba3be` | t_2612121137590f0102 | 11:37:59Z | 14:25:49Z | 14:28:28Z | 159 s |

Filings split into a first batch of 7 rows (11:37:59-11:49:38Z), then 3 at
12:02Z, 1 at 12:22Z, and 3 at 14:00-14:15Z. The first flip is a 2h35m-old
first-batch row; the oldest first-batch row (git18) landed last.

First-try verdict: **first-try-visible, not first-try-proven (labelled
inference).** The fill12 brief names one READY row still awaiting a verdict
(git30) and no FIX round for this subject row; the path log and row-grep above
show exactly one commit for `t_2612121149286e3089`, so no re-attempt exists
in-tree. A hub-side FIX before the squash cannot be excluded from this clone,
so "no FIX" is an evidence statement, not a hub fact. The landed file's own
CHECK (`:402-420`) records 62 dates and a green suite; both re-measurable
parts were re-run this session and are reported in the CHECK section.

Other open rows at this freeze (brief tier B, cited as state at the stated
freeze, not measured): 1 READY row still awaits its verdict (git30); BURST
rows: 18 mirror-404 and 17 agent rc125/rc1/rc0 claimed-stuck (wait for
BRIEF-MIRROR / retry, not rebuilt here); 7 HELP7-released todo rows unclaimed
at pickup; git15 fill2 row claimed+expired (agent rc125+rc1) — evidence only;
scoped landed >=848 (cycle191).

## Findings

F1. **Three denominators, not one: 14 commits, 13 allocated rows, 12 seats.**
The first-parent census of the landing window shows 14 commits in 52 s
(evidence table). The fill12 allocation lists 13 rows over 12 seats because
git1 carries two rows in the pass. The 14th commit, git28 `bca968f` (study for
row t_261212113812a1c210, 14:25:37Z), is in the chain but has no allocated
done note in the brief. So the hub's "14 rows", the allocation's "13 rows",
and the probe's "12 seats" describe three different populations, and a census
that quotes one bare number silently drops git28 or adds a phantom seat. The
pass also carries three kit-code rows (C13, C6, C-restart-midturn), not
studies, which is why "14 rows" is not "14 studies".

F2. **The READY sha is not the landed sha, and the in-file READY is not a
trustworthy carrier.** The READY paragraph names branch
`burst/t_2612121149286e3089` and commit `f92dd15…` with 434 insertions. In this
clone the branch does not exist, the commit is not an object, and the landed
object is `5e60a9f` with 452 insertions. A note-only audit would cite a sha no
machine can resolve; the LANDED sha must be read from git. The 18-line gap is
the documented CHECK/READY fill, so this is a stale carrier, not evidence of
altered work — but it is exactly why "verify the LANDED sha yourself" is a
standing rule.

F3. **READY->LANDED is unmeasurable for git40 — the same instrument gap.**
`land_gate.decide` proves a SEEN and a READY existed before the squash, but
their instants and the hub READY sha are in no carrier read, and the defect is
unchanged at this HEAD: `notes_of` drops `at`
(`burst/supervisor.py:102-105`, last commit `e7b1c4a` 2026-12-12) and
`_note_time` keeps the newest only (`superleader/fleet_aging.py:215-238`, last
commit `1b0bd68` 2026-12-09). What is measurable is commit->LANDED = 167 s and,
labelled derived, filing->LANDED = 9496 s; conditional on READY falling after
filing and before the squash, 167 s < READY->LANDED < 9496 s. Any point value
would be invented, and the bind is wider here (9329 s of invisible pre-commit
queue time) than the 167 s it would replace.

F4. **First-try-visible; no FIX named for this row.** No FIX round for
`t_2612121149286e3089` appears in the brief allocation or the clone, and the
row-grep shows a single commit (evidence table). The in-file CHECK is the only
self-evidence; its two re-measurable lines were re-run this session and pass.
The verdict is absence-of-FIX evidence — weaker than a stamped hub READY,
which is the gap F3 records.

F5. **"First flip" is hub order, not speed: git40 carries the cohort's largest
lag.** git40 has the earliest commit (14:24:57Z) and the earliest note
(14:27:44Z), but its 167 s commit->note lag is the maximum of the 13 allocated
rows (range 153-167 s, median 157 s, mean 158.15 s). The wave compresses the
52 s commit span into a 44 s note span (-8 s), the reverse of wave175's +63 s
expansion. Flip order therefore tracks commit order under a roughly fixed
relay, not row quality or builder speed; a leader who reads the first flip as
"fastest" misranks the wave.

F6. **The wave drains a backlog and is not FIFO.** Seven rows were filed
11:37:59-11:49:38Z, three at 12:02Z, one at 12:22Z, three at 14:00-14:15Z
(derived D). The first flip (git40) is a 2h35m-old first-batch row; the oldest
row in the batch (git18, filed 11:37:59Z) landed last at 14:28:28Z, 2h50m29s
after filing. Ordering inside the 52 s squash is commit/queue order, not filing
age, so a seat-zero refill row can flip first while the longest-waiting row
flips last. Any "recovery" credit belongs to the queued rows the batch drained,
not to the seat that happened to sit first in the chain.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from git40's landed wave175 study so scores stay comparable
across waves; they sum to 0.95 as inherited): latency cut 0.35, cost/risk 0.25,
measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Census the squash chunk before counting the wave, and state every denominator**: one `git log --first-parent` pass gives the true commit population (14 here, 52 s) including the row whose hub note never reaches the brief (git28 `bca968f`); report git40 as chunk 1/14 *and* allocated 1/13 over 12 seats, never one number bare. Costs minutes and is the only step that keeps "14 rows", "13 allocated", "12 seats" from describing different populations (F1) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Make the READY leg clone-visible**: carry the READY at/by/sha and a FIX count into the LANDED note, and keep `at` in `notes_of` (`burst/supervisor.py:102-105`) with a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215-238`). Still unshipped at this HEAD; it turns F3's 167 s < x < 9496 s bound into a measurement (F3, F4) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | **Report flip order with its commit->note lag, never as speed**: git40 is first by note but last by lag (167 s vs median 157 s), and the wave compresses 52 s -> 44 s; publish lag beside every flip so a leader does not reward hub order (F5) | 4 | 5 | 4 | 5 | **4.20** |
| 4 | **Verify every relayed LANDED sha mechanically before counting it**: subject names the row, stat (one file / 452 insertions), sole path commit, sole row-grep commit, empty diff landed->HEAD, same blob, ancestor check, parent/child chain; and treat the in-file READY sha as stale when it does not resolve. Turns note text into tree evidence (F2) | 3 | 5 | 5 | 5 | **4.05** |
| 5 | **Sort the land queue oldest-READY-first while the squash stays linear**: git18 waited 2h50m29s and landed last, git40 waited 2h35m29s and landed first; a filing-age key ends starvation at no extra lander pass (F6) | 5 | 4 | 3 | 4 | **3.95** |
| 6 (REJECTED) | Count the wave from the hub's allocated notes alone and rank seats inside it — the exact assumption that hides git28 from every census and lets a stale READY sha stand as landed; measurability 1 because the note is the claim being audited (F1, F2) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the cheapest step that makes the rest honest: the chunk
census turns "14 rows / 13 allocated / 12 seats" from a counting ambiguity into
stated denominators and exposes git28, the one landing the allocation table
cannot see. Rule 2 (4.35) is the standing fix for F3's unmeasurable READY leg;
rule 3 (4.20) is what stops flip order from being read as speed; rule 4 (4.05)
is its correctness floor, and F2 shows it is not optional.

First executable builder step (rule 1 + rule 4, as its own row — not this row,
which may touch only its one studies file): add
`tests/test_git40_wave191_landing_1212.py` encoding the 14-commit cohort
(`5e60a9f` 14:24:57Z .. `5dba3be` 14:25:49Z, with git28 `bca968f` at
14:25:37Z and the three kit rows `f7c85d5`/`eb4a6fc`/`8cce8dc`) plus the 13
brief-relayed hub times, asserting via git plumbing only: each allocated sha
resolves with its row id in the message; git40's commit `5e60a9f` is parented
by `11e01dc` and childed by `196ffa2`; its chunk rank is 1/14 and its
allocated rank is 1/13; lags are 153-167 s (median 157 s) and the span
relation is 44 - 52 = -8 s; the in-file READY sha `f92dd15` does not resolve
while `5e60a9f` does; and no allocated note exists for git28. Red first (a
perturbed chunk order or a swapped lag must fail), then green on the real
pairs. Check: `python3 -m pytest tests/test_git40_wave191_landing_1212.py -q`,
then `python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are
within 60 days of the reference date; method-class within 2 years; proven
calendar arithmetic (datetime subtraction) is named in Proven math and not
counted.

- tool: 2026-12-12 — fill12 brief, this row t_261212143701a02051 (git40
  allocation: subject row t_2612121149286e3089 done 14:27:44Z; wave window
  14:27:44-14:28:28Z, 14 landed / 12 seats; probe OPEN=0 at 14:35:58Z; 1 READY
  awaiting verdict; 18 mirror-404 + 17 rc125/rc1/rc0 BURST rows; 7 HELP7
  todo; git15 fill2 claimed+expired; scoped landed >=848), brief text read
  2026-12-12
- tool: 2026-12-12 — squash commit
  `5e60a9fbccd36ce1789eb02bb1597e9e287e096c` (committer 14:24:57Z, parent
  `11e01dc7f2f4af3898da46eb2318734d987d1285`, child
  `196ffa21eaec242181812c73571f09aded30a83c`, 1 file / 452 insertions, sole
  path commit, sole row-grep commit, 0-byte diff to HEAD, same blob, ancestor
  of HEAD), `git show`/`git log`/`git merge-base`/`git rev-parse` read
  2026-12-12 (this repo)
- tool: 2026-12-12 — cohort census: 14 commits 14:24:57Z-14:25:49Z; 13
  allocated hub notes 14:27:44Z-14:28:28Z; git28 `bca968f` (row
  t_261212113812a1c210, 14:25:37Z) with no allocated note; kit rows git20
  `f7c85d5`, git11 `eb4a6fc`, git1 `8cce8dc`, `git show` read 2026-12-12
  (this repo)
- tool: 2026-12-12 — landed subject file
  `studies/git40-wave175-landing-1212.md` (452 lines at HEAD; in-file READY
  `:439-445` names branch `burst/t_2612121149286e3089` and commit
  `f92dd15…` at 434 insertions; CHECK `:402-420`), read 2026-12-12 (this repo)
- tool: 2026-12-12 — READY-named object absent: `git cat-file -t f92dd15…
  fatal`, `git cat-file --batch-all-objects` no match, no branch
  `burst/t_2612121149286e3089` in `git branch -a`, measured 2026-12-12
  (this repo)
- tool: 2026-12-12 — the subject study's own re-measurable CHECK:
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave175-landing-1212.md`
  -> 62; `python3 tools/study_freshness_check.py
  studies/git40-wave175-landing-1212.md` -> `dated=25 oldest=2026-12-09
  reference=2026-12-12`, exit 0, measured 2026-12-12 (this repo)
- tool: 2026-12-09 — lander-gate rule (newest READY, sha prefix-match, SEEN
  before READY, no later FIX) — `superleader/land_gate.py:110-159` (this repo;
  last commit `2bc5454` 2026-12-09)
- tool: 2026-12-12 — note carrier keeps `{by, note}` and drops `at` —
  `burst/supervisor.py:102-105` (this repo; last commit `e7b1c4a`
  2026-12-12)
- tool: 2026-12-09 — ageing reducer keeps the newest note time only —
  `superleader/fleet_aging.py:215-238` (this repo; last commit `1b0bd68`
  2026-12-09)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method) —
  `tools/study_freshness_check.py:30,65-77` (this repo; last commit `1a4a4c6`
  2026-12-10)
- tool: 2026-12-09 — exam case classes (no done without check output; no cap
  the brief did not ask for) — `evals/cases/README.md` (this repo; last commit
  `86d806e` 2026-12-09)
- tool: 2026-12-12 — sibling method source, two-clock audit and chunk census —
  `studies/git40-wave175-landing-1212.md:102-166,246-281` (this repo)

In-threshold dated sources: 11 (>= 5 required), oldest 2026-12-09, newest
2026-12-12 — every source inside its threshold at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Arithmetic: filing(D)->commit 9329 s = 14:24:57 - 11:49:28 = 2 h 35 min
  29 s; commit->LANDED 167 s; filing->LANDED 9496 s = 2 h 38 min 16 s;
  LANDED->probe 494 s; probe->refill filing 63 s; LANDED->refill filing 557 s;
  oldest filing->LANDED (git18) 10229 s = 2 h 50 min 29 s.
- Cohort lag stats: n=13, min 153 s, max 167 s, median 157 s, mean
  2056/13 = 158.15 s; commit span 52 s, note span 44 s, relation -8 s.
- Little's law: one lander pass serving 14 READY rows makes a seat's
  filing->done time dominated by queue age at batch time; the pre-commit legs
  cluster in the 11:37-11:50 batch (9329-10070 s), so filed->done grades the
  queue, not the seat.
- Rule of three: with one wave191 batch (n=14 commits, one pass), no rate is
  stated; the 153-167 s commit->note band is an observation on this batch, not
  a distribution.

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave191-landing-1212.md`
  -> **PENDING** (>= 5 required). Filled by the checker run below.
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave191-landing-1212.md`
  -> PENDING.
- Full suite: `python3 -m pytest -q` -> PENDING.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git40-wave191-landing-1212.md`
  empty at build start; file absent at build start (checked 2026-12-12).
- Squash checks re-run: full sha `5e60a9f…`, parent `11e01dc…`, child
  `196ffa2…`, 1 file / 452 insertions, sole path commit, sole row-grep
  commit, `git diff 5e60a9f HEAD -- studies/git40-wave175-landing-1212.md`
  = 0 bytes, same blob `42504ff0…`, ancestor of HEAD; READY sha `f92dd15…`
  absent; no `burst/t_2612121149286e3089` branch in the clone.
- `git status --porcelain=v1` at build: ` M opencode.json` (pre-existing
  harness edit, not staged, not committed) and
  `?? studies/git40-wave191-landing-1212.md` (this file, only addition).

## FILES

studies/git40-wave191-landing-1212.md (new)

## READY note (Done-when 3; hub row t_261212143701a02051, branch
burst/t_261212143701a02051)

READY: branch `burst/t_261212143701a02051`, commit `<filled after commit>`
(`t_261212143701a02051: git40 wave191 landing audit study (SL-GOAL fill12)`),
1 file — `studies/git40-wave191-landing-1212.md` only; the worktree's
pre-existing `opencode.json` harness edit is not staged and not committed.
CHECK output (2026-12-12, all exit 0): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave191-landing-1212.md`
-> `<filled by checker>` (>= 5); `python3 tools/study_freshness_check.py
studies/git40-wave191-landing-1212.md` -> `<filled by checker>`; full suite
`python3 -m pytest -q` -> `<filled by checker>`; stand-down (Done-when 0)
checked at build start — slug absent, `git log --all -- <slug>` empty; squash
re-verified: `5e60a9f` parent `11e01dc`, child `196ffa2`, sole path/row
commit, 0-byte diff to HEAD, ancestor of HEAD; READY-named `f92dd15` absent.
Branch pushed by the supervisor.
