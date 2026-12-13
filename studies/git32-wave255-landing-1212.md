# git32 wave255 landing 2026-12-13: this seat's own fill15 row `t_2612130252325b7b8f` landed as commit `e54b0c1` (git 03:27:45Z, 10th of a 25-commit batch 03:25:37Z-03:29:21Z) and hub-done 03:32:24Z (9th of 23 allocated flips, 279 s commit->note, 2392 s filed->LANDED) — but the SEEN+READY second this brief relays for git32 (02:27:17Z, builder sha `8051b83c575f`) is its predecessor row's second, precedes this row's filing (02:52:32Z decoded) by 1515 s, and is excluded by name: the wave252 lesson 1 (validate relayed READY seconds against filing) was not applied to this seat's own next relay, its true READY->LANDED is NIC-bounded only, and the 21 valid cohort rows READY->LANDED in a 72 s spread (median 1219 s) under one batch start

Slug: `git32-wave255-landing-1212` · Study date: 2026-12-13 · Seat: git32 ·
Subject row: `t_2612130252325b7b8f` (SL-GOAL fill15, cycle252
replacements — this seat's own just-landed row, hub done
2026-12-13T03:32:24Z) · This row: `t_26121303422955e897` (SL-GOAL fill23,
cycle255 replacements, filed 2026-12-13T03:42:29Z decoded).

FILES: studies/git32-wave255-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git32-wave255-landing-1212.md` was absent in this worktree
  (measured this run) and no `studies/*wave255*` file exists, so no sibling
  row landed this file first. This seat does not stand down.
- Brief CHECK red first (this run, before this write): the allocated file
  does not exist (`ls` exit 2, this run). The measured count on the READY
  note below is the green run.
- The subject's landing is clean: exactly one `--all --grep` hit for the
  subject row id (`e54b0c1`, this run), one file in that commit. This brief's
  other-open-rows context names READY remainder rows and BURST rows on the
  404-mirror — no FIX round and no BURST-404 / BRIEF-MIRROR wait is named
  for git32.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit, never staged by
  this row (same exclusion as the seat's landed predecessors).

## Freezes (stated, never smoothed)

- Sweep git clock (tier M, this run): first-parent batch of 25 commits
  2026-12-13T03:25:37Z-03:29:21Z (224 s span, max inter-commit gap 31 s),
  preceded by the Feed commit `f09ef1d` at 03:16:15Z (562 s gap); the
  subject `e54b0c1` is batch position 10 of 25 (128 s in-batch offset).
  The batch mixes fill tranches (fill15/fill21/fill22/fill4e/fill3g/fill20b
  subjects on consecutive commits).
- Hub clock (tier B, this brief): hub done 03:31:45Z-03:33:04Z over the
  23 allocated seats (79 s span); the subject is 9th of 23 at 03:32:24Z.
  Hub-vs-git offset for the subject: 279 s (D).
- Leader recount after the sweep (tier B): probes 03:36:21Z + 03:39:10Z,
  OPEN=0 on each of the twenty-three seats (identical zero-set on both
  probes).
- Clone HEAD freeze: `d55de4ebc2923effe8c36f67238142ab8e8892de`, committer
  2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z (tier M); every M cell
  below was read at that HEAD.
- My own row filed 2026-12-13T03:42:29Z (row-id decode, tier D) — after the
  subject's flip, which is why this study exists. Audit freeze
  2026-12-13T03:49:54Z (`date -u`, this run).
- Everything below is true only at its stated freeze. The brief's other
  open-row context (READY remainder pending lander; BURST rows on the
  404-mirror; scoped landed >=1167 cycle255; restore targets open >=50,
  every-seat >=1) is tier B, quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that
path does not exist here (`tools/` carries only `study_freshness_check.py`),
so per the seat precedent the note ships inside the deliverable. It is not
claimed that the named door test passes.

- **ASKS:** fill23 git32 allocation: audit this seat's own just-landed row
  `t_2612130252325b7b8f` (hub done 2026-12-13T03:32:24Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first).
- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 ->
  wave241 -> wave249 -> wave252 -> this cut) instead of rebuilding the
  method. The subject's landed artefact `studies/git32-wave252-landing-1212.md`
  is the previous cut of this same chain and measured the wave249 landing's
  batch-wait split (789 s wait + 0 s in-batch) and ranked "validate relayed
  READY seconds against filing" first (24/25). New questions this cut
  leaves open: did that validation happen in this cycle's relay — for this
  seat's own row — and with READY->LANDED still a function of READY instant
  vs one batch start across a 25-commit mixed-tranche batch?
- **DATA:** Measured this run at HEAD `d55de4e` (committer 03:29:21Z).
  Subject landed commit `e54b0c1272854bf6f1b98997171029d1c2601496`
  (committer 2026-12-13T03:27:45Z), parent `2a6e468` (git12-wave251), one
  file `studies/git32-wave252-landing-1212.md` +503/-0, blob
  `66afa3c2f871e508f8d76d071a89db0cbc4f9621` identical at the sha and at
  HEAD, ancestor of HEAD (exit 0), exactly one `--all --grep` hit. The
  builder sha named in the brief, `8051b83c575f`, is not an object in this
  clone (`git cat-file -t` exit 128, this run) — the landed sha is the
  squash `e54b0c1`, never the builder sha (S9). Batch replay this run:
  25 first-parent commits 03:25:37Z-03:29:21Z, one file each, subject at
  position 10 (128 s offset). Row-id decodes: first 12 digits as
  YYMMDDHHMMSS UTC (method `tests/test_fill23_claim_to_land_1210.py`,
  present this run). All leg arithmetic computed this run in stdlib
  `datetime` on labelled inputs. Hub seconds come from this brief only —
  tier B, never re-measured here, and validated against the filing decode
  before use (F1: the subject's own relayed second fails).
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) verify the landing
  five ways (grep count, stat, ancestor, blob-at-sha vs HEAD, parent);
  (3) grade the chain per leg with a tier per cell, using the landed
  payload's own READY/CHECK legs as tier P; (4) validate each relayed
  READY second against its decoded filing instant, compute the legs, split
  READY->commit into batch-wait + in-batch offset, and measure the stated
  cohort over the rows whose READY second survives validation; (5)
  findings, >=5 dated sources, ranked conclusion with the winner's first
  executable step; (6) brief CHECK + freshness + full suite via the checker
  sub-agent.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave255-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and LANDED sha `e54b0c1` (M); READY->LANDED stated
  honestly as NIC-bounded (the relayed second excluded by name, F1) with
  commit->note 279 s measured; cohort distribution with n, positions and
  both clock spans, invalid seconds excluded by name; >=5 dated sources
  inside thresholds (freshness exit 0); ranked conclusion winner first;
  committed diff lists only this studies file; full suite green with its
  count on the READY note.

## Question

The subject row is this seat's own fill15 row, hub-done at
2026-12-13T03:32:24Z (brief) as the 9th flip of 23 allocated seats in the
03:31:45Z-03:33:04Z sweep, whose git batch ran 03:25:37Z-03:29:21Z
(25 commits, mixed tranches) and whose allocation line in this brief
relays "SEEN+READY 02:27:17Z sha 8051b83c575f". What is its true note
chain, what is its honest READY->LANDED, was it first-try, where did its
2392 s of age actually go, and is every READY second this brief relays
itself valid?

Answer, up front: the landing is on main and verified five ways (F2); the
chain is complete at the ends and combined in the middle — filed
2026-12-13T02:52:32Z, landed commit 03:27:45Z, LANDED 03:32:24Z, with the
SEEN's own second, the true READY second, and any claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE legs NIC in this clone (F4); **the relayed
02:27:17Z is the predecessor row's second, precedes filing by 1515 s, and
is excluded by name (F1), so the subject's READY->LANDED is bounded only:
between 279 s and 2392 s (D)**; its split on the measurable side is
128 s in-batch offset + 279 s sweep, the batch-wait term NIC with the
READY second (F3); the row is **first-try** (F5); and the 21 valid cohort
rows READY->LANDED span just 72 s (1209 s-1281 s, median 1219 s) — the
batch-wait identity again, now with READY/commit/hub orders identical
across all three clocks (F3).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `d55de4e`),
**B** (brief-relayed: this row's fill23 brief; the hub board is not in this
clone), **D** (derived: row-id decode, or stdlib `datetime` subtraction on
labelled inputs), **P** (quoted by the landed payload itself) or **NIC**
(searched for, not found; never interpolated). Two clocks are kept apart:
`commit_at` (committer UTC, M) and `note_at` (hub note, B). Landing
equivalence is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, parent identity.
Before any B READY second is used, it is validated against the D filing
instant of the same row: a READY second earlier than filing is impossible
and is excluded by name, not averaged in (F1).

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612130252325b7b8f` (id digits `261213025232`) | 2026-12-13T02:52:32Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | NIC in this clone (board not in clone, no note text for this row readable this run) | NIC | Nothing — stated, not interpolated | Seat start; whether a 404-mirror wait occurred (F4) |
| 3 | SEEN note (pytest line, posted by the push path) | not separated from READY in this brief; one combined `SEEN+READY` second — and that second is invalid for this row (row 5) | B (combined, invalid) | A SEEN existed at or before the true READY second; the push path posts `SEEN:` then `READY` itself (`burst/supervisor.py:537-538`, read this run) | The SEEN's own second, hence claim-wait vs work split |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git32-wave252-landing-1212.md:56-115`) | P (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent here |
| 5 | READY note (at/by/sha) | **at: relayed 2026-12-13T02:27:17Z is INVALID for this row** (precedes filing 02:52:32Z by 1515 s, D; it is the predecessor row `t_261213021032a8729c`'s SEEN+READY second, `studies/git32-wave252-landing-1212.md:119-122`); by the git32 seat (true second NIC); builder sha `8051b83c575f` named in this brief is likewise the predecessor's; payload READY paragraph names branch `burst/t_2612130252325b7b8f` and states the sha is read live at push time, never copied into the file (`studies/git32-wave252-landing-1212.md:490-499`); payload CHECK legs record suite tail `5093 passed, 4 skipped, 312 xfailed` (`:479-482`) | B (invalid relay) / P (legs) | The row self-flagged READY naming its branch before its landed commit; the true READY second lies in [filed, commit] (D bound) | The true READY second or the builder sha from this clone — object absent here (row 7); any READY->LANDED point value |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row (its other-open-rows context names READY-remainder and 404-mirror BURST rows, different seats); exactly one mainline commit names the row id (M) | B negative / M negative | No hold condition fired for this row at the 03:49:54Z freeze | A first-try PASS by itself — see F5 for the full evidence set |
| 7 | Landed commit naming seat git32 + row id | **`e54b0c1272854bf6f1b98997171029d1c2601496`**, exactly one `--all --grep` hit, committer 2026-12-13T03:27:45Z, parent `2a6e468` (git12-wave251), one file `studies/git32-wave252-landing-1212.md` +503/-0 | M | This wave's landing commit for this row exists in the clone | Any note-leg second; the builder object `8051b83c575f` (absent in this clone: NIC) |
| 8 | Squash equivalence of the landed sha | blob `66afa3c2f871e508f8d76d071a89db0cbc4f9621` identical at `e54b0c1:studies/git32-wave252-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Batch membership of the landed commit | sweep batch 03:25:37Z-03:29:21Z, 25 first-parent commits, max gap 31 s, preceded by Feed `f09ef1d` at 03:16:15Z (562 s gap); subject is batch position 10 of 25 (in-batch offset 128 s, D) | M | The commit's lander sweep and its in-batch offset | Why one batch mixed six tranches, or which READYs its snapshot cut included (F3) |
| 10 | Hub LANDED flip | 2026-12-13T03:32:24Z — **9th of 23 allocated** flips | B (brief) | Position on the hub clock; commit->note 279 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `e54b0c1` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity; it is not the builder sha `8051b83c575f` (S9) | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own CHECK output (`studies/git32-wave252-landing-1212.md:471-482`) | P (in blob) | The row landed green; a pre-land FIX round would have shown as a second commit or a hold — none exist | A count at an arbitrary later commit |
| 13 | Leader OPEN=0 probes | 03:36:21Z and 03:39:10Z, OPEN=0 on each of the twenty-three seats (both stated as seconds) | B | The seat was zeroed by this sweep, hence this fill23 study exists | Scope beyond the twenty-three seats |
| 14 | Audit freeze for this study | HEAD `d55de4e` committer 03:29:21Z; audit freeze 2026-12-13T03:49:54Z | M | The state every M cell above was read at | Any hub-side state after 03:32:24Z |

Read strictly: rows 7-9 are the strongest facts (M). Row 5's legs are tier
P — the payload quoting itself — with one deliberate omission: no sha in
the body (F7). Row 3 is the weak leg: one combined second for two distinct
notes the push path posts separately (`burst/supervisor.py:537-538`), and
in this relay that combined second is not even this row's (F1).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> true READY (1 -> 5) | NIC-bounded: [0 s, 2113 s] | D -> B | D bound only; the relayed second is invalid (F1), so this leg has no point value |
| READY -> batch start (5 -> 9) | NIC-bounded: [-128 s, 1985 s] if READY in [filed, commit] | B -> M | D bound only (batch-wait term, F3) |
| batch start -> landed commit (9 -> 7) | **128 s** | M -> M | D; in-batch queue offset (position 10 of 25) |
| READY -> landed commit (5 -> 7) | NIC-bounded: [0 s, 2113 s] | B -> M | D bound only |
| landed commit -> LANDED note (7 -> 10) | **279 s (4m39s)** | M -> B | D; the sweep leg |
| **READY -> LANDED (total, 5 -> 10)** | **NIC-bounded: [279 s, 2392 s]** | B -> B | **no point value exists in this clone** — the relayed second is excluded (F1); naive relayed value 3907 s is wrong by construction |
| filed -> LANDED note (1 -> 10) | 2392 s (39m52s) | D -> B | D; a total, not a work time |

The subject's measurable landing leg is its sweep leg: 279 s of its
2392 s age (11.7%) is commit->note, 128 s (5.4%) is in-batch offset after
the 03:25:37Z batch start, and the remaining 1985 s (83.0%) is
filed->batch-start, inside which the true READY second — and therefore the
batch-wait split the previous cuts measured — is NIC (F1). This is the
wave252 split driven to its lossy limit: there the subject was batch
position 1 of 15 (0 s in-batch, 789 s wait, READY second valid); here it
is position 10 of 25 (128 s in-batch) with the wait term unmeasurable
because the relay carried its predecessor's READY second forward. Position
inside the batch is worth 128 s; the READY instant vs batch start was
worth everything — and that instant is exactly what the relay lost.

## Cohort — the twenty-three stated rows of cycle255 (hub seconds B; git seconds M; filed D)

Twenty-one rows carry a SEEN+READY second that validates against filing
(READY >= filed). The subject, git32, is stated as "SEEN+READY 02:27:17Z
sha 8051b83c575f" — a second that precedes its own filing
(2026-12-13T02:52:32Z, D) by 1515 s and is identical, second and sha alike,
to the predecessor row `t_261213021032a8729c`'s relayed SEEN+READY and
builder sha (`studies/git32-wave252-landing-1212.md:119-122,163`): a stale
relay across two generations, not a measurement. Git32 is therefore
excluded by name from every READY-leg statistic below (n=21 stated-valid)
and enters only the commit/hub positions and the commit->note leg, where
its seconds are valid. One further row, git6, carries no READY second in
this brief at all (NIC). Including git32's stale second would move the
READY->LANDED mean from 1228.6 s to 1350.3 s and filed->READY mean from
2258.9 s to 2087.3 s (D) — the validation is not cosmetic, and it is the
validation wave252 ranked first and this cycle's relay skipped for this
very seat.

Over the 21 valid rows: READY->LANDED min 1209 s (git16 and git20), median
1219 s, mean 1228.6 s, max 1281 s (git17, also the earliest READY at
03:10:24Z) — a 72 s spread. Filed->READY over the 21: min 1095 s (git47),
median 2144 s, mean 2258.9 s, max 4847 s (git9, filed 01:51:45Z). The
valid READYs cluster in 145 s (03:10:24Z-03:12:49Z) against a single batch
start 03:25:37Z, so READY->commit is READY-instant vs that one start plus
a 0 s-224 s in-batch offset, and the whole READY->LANDED spread is 72 s
because hub flips (79 s span) nearly cancel the READY cluster's width.
Commit->note over all 23 allocated rows: median 268 s, mean 278.3 s, range
231 s-368 s; the subject's 279 s sits at the mean.

The load-bearing cohort fact, fourth consecutive cut on this seat:
**READY order, commit order and hub-flip order are the same sequence for
every row that carries all three valid seconds** (21/21 valid; the subject,
excluded from READY legs, keeps allocated-commit/hub concordance at
position 10-of-25 / 9-of-23). The batch itself crosses in 224 s while
filed->READY spans 1095 s-4847 s, so no per-seat speed reading survives
without the READY instant and the batch start beside it. Two structural
changes this cut surfaces and cannot close: the batch is mixed-tranche
(six fill cycles land in one 25-commit run, and two of its commits — git1
and git5 — are not among the 23 allocated seats, NIC why), and no
snapshot/cutoff record is readable in this clone, so which READYs the
03:25:37Z snapshot included stays NIC; what is measured is only that
these READYs were in this batch.

| Seat | filed (D) | SEEN+READY (B) | commit (M) | LANDED (B) | filed->READY (D) | READY->LANDED (D) |
|---|---|---|---|---|---|---|
| git17 | 02:36:22Z | 03:10:24Z | 03:25:37Z | 03:31:45Z | 2042 s | 1281 s |
| git10 | 01:51:47Z | 03:10:44Z | 03:25:54Z | 03:31:48Z | 4737 s | 1264 s |
| git50 | 02:36:45Z | 03:10:49Z | 03:26:03Z | 03:31:51Z | 2044 s | 1262 s |
| git47 | 02:52:52Z | 03:11:07Z | 03:26:34Z | 03:31:55Z | 1095 s | 1248 s |
| git33 | 02:24:12Z | 03:11:22Z | 03:26:59Z | 03:31:59Z | 2830 s | 1237 s |
| git45 | 02:52:49Z | 03:11:33Z | 03:27:23Z | 03:32:09Z | 1124 s | 1236 s |
| git35 | 02:24:13Z | 03:11:37Z | 03:27:33Z | 03:32:12Z | 2844 s | 1235 s |
| git12 | 02:36:14Z | 03:11:39Z | 03:27:39Z | 03:32:16Z | 2125 s | 1237 s |
| **git32 (subject)** | **02:52:32Z** | **02:27:17Z (invalid, F1)** | **03:27:45Z** | **03:32:24Z** | **— (excluded)** | **— (excluded)** |
| git42 | 02:36:42Z | 03:11:57Z | 03:27:52Z | 03:32:26Z | 2115 s | 1229 s |
| git19 | 02:36:26Z | 03:12:10Z | 03:27:57Z | 03:32:29Z | 2144 s | 1219 s |
| git29 | 02:36:39Z | 03:12:17Z | 03:28:03Z | 03:32:31Z | 2138 s | 1214 s |
| git13 | 02:36:16Z | 03:12:21Z | 03:28:07Z | 03:32:33Z | 2165 s | 1212 s |
| git20 | 02:36:27Z | 03:12:26Z | 03:28:11Z | 03:32:35Z | 2159 s | 1209 s |
| git16 | 02:36:21Z | 03:12:29Z | 03:28:15Z | 03:32:38Z | 2168 s | 1209 s |
| git40 | 02:52:41Z | 03:12:30Z | 03:28:17Z | 03:32:40Z | 1189 s | 1210 s |
| git9 | 01:51:45Z | 03:12:32Z | 03:28:24Z | 03:32:43Z | 4847 s | 1211 s |
| git6 | 02:10:25Z | not relayed (NIC) | 03:28:35Z | 03:32:48Z | — (NIC) | — (NIC) |
| git27 | 02:24:10Z | 03:12:36Z | 03:28:39Z | 03:32:51Z | 2906 s | 1215 s |
| git38 | 02:52:38Z | 03:12:37Z | 03:28:50Z | 03:32:56Z | 1199 s | 1219 s |
| git15 | 02:36:19Z | 03:12:41Z | 03:28:57Z | 03:32:59Z | 2182 s | 1218 s |
| git14 | 02:36:18Z | 03:12:42Z | 03:29:07Z | 03:33:02Z | 2184 s | 1220 s |
| git46 | 02:52:50Z | 03:12:49Z | 03:29:13Z | 03:33:04Z | 1199 s | 1215 s |

All instants are 2026-12-13 (D decode for filed; B for READY/LANDED; M for
commit). Table order is hub-done order, which equals READY order (21 valid
rows) and allocated-commit order (23/23) — the concordance stated above.
Git column read this run from the batch `git log` (25 commits,
03:25:37Z-03:29:21Z, contiguous first-parent; git1 at 03:27:17Z and git5
at 03:29:21Z are in the batch but not in this brief's allocation).

## Findings

**F1 — The subject's own relayed READY second is its predecessor's, and
validating against filing is load-bearing a second time.** Git32's
brief-relayed SEEN+READY (02:27:17Z, sha `8051b83c575f`, B) precedes its
decoded filing (02:52:32Z, D) by 1515 s — impossible for a READY note on a
row not yet filed — and matches the predecessor row
`t_261213021032a8729c`'s SEEN+READY second and builder sha verbatim
(`studies/git32-wave252-landing-1212.md:119-122,163`). Read naively, it
would make git32 the cohort's longest READY->LANDED (3907 s, 3.0x the
valid maximum 1281 s) and shortest filed->READY (-1515 s), and would move
both cohort means (READY->LANDED +121.7 s, filed->READY -171.6 s, D).
Excluded by name, the remaining twenty-one validate cleanly and git6's
missing second is the only other relay gap. Wave252 ranked this exact
validation first (24/25) one cycle ago; this cycle's relay skipped it for
this very seat. A relay that carries a stale second forward is
indistinguishable from a real one until checked against an independent
clock — the filing decode is that clock, and it already exists in the
repository (S6).

**F2 — The landing is verified five ways, and the subject sits 10th of
25 in its batch / 9th of 23 allocated on the hub clock.** One `--all
--grep` hit (`e54b0c1`), one file +503/-0, parent `2a6e468` (git12-wave251),
blob `66afa3c2` identical at the sha and at HEAD `d55de4e`, ancestor of
HEAD (exit 0). Hub flip 03:32:24Z is 9th of 23 allocated, commit 03:27:45Z
is 10th of 25 in the batch (git1's unallocated commit precedes it) — the
pairing rests on the row id in the commit subject, not on clock proximity.
The builder sha `8051b83c575f` named in the brief is absent from this
clone (this run); the landed sha `e54b0c1` is a different object, and no
cell in this study treats the builder sha as the landed sha (S9).

**F3 — READY->LANDED is batch-wait in pure form for the cohort, and NIC
for the subject.** Over the 21 valid rows the leg spans just 1209 s-1281 s
(median 1219 s) because every READY fell in one 145 s cluster before one
batch start (03:25:37Z) and every flip fell in a 79 s hub window; READY,
commit and hub orders are the same sequence 21/21. The subject's own
split is measurable only at its tail: 128 s in-batch offset + 279 s sweep,
with the wait term NIC behind the invalid relay (F1). Rewarding "shortest
READY->LANDED" would reward READYing just before the batch snapshot —
git16/git20's 1209 s is that artefact — and would have punished the
subject for a relay error it did not make. Open sub-questions this cut
surfaces and cannot close: the batch mixed six tranches in one run, two
of its commits (git1, git5) are unallocated in this brief, and no
snapshot/cutoff record is readable in this clone.

**F4 — The chain is complete at the ends, combined in the middle, and its
front legs are NIC in this clone.** Filed 2026-12-13T02:52:32Z (D), true
READY second NIC (relay invalid, F1), landed commit 03:27:45Z (M), LANDED
03:32:24Z (B). The push path posts SEEN and READY as two notes
(`burst/supervisor.py:537-538`), so the combined second is a relay loss,
not a single event: the SEEN second is NIC and the pre-READY interval
cannot be split into claim wait vs seat work from any record this seat can
read. `notes_of` dropping the event `at` (`burst/supervisor.py:102-106`)
is the in-clone form of the same loss. The claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE legs are likewise NIC (row 2). This is the sixth
consecutive cut on this seat (wave216, wave231, wave241, wave249, wave252,
this one) reporting the identical SEEN gap.

**F5 — First-try, on four independent legs.** (a) Exactly one mainline
commit names the row id; (b) the landed blob's own CHECK output records a
single suite tail (`5093 passed, 4 skipped, 312 xfailed`, P) with no FIX
restated for this row anywhere in the payload; (c) this brief names no FIX
round for git32 — its only other-open-rows context is READY-remainder and
404-mirror BURST rows, different seats; (d) the payload carries its READY
paragraph in the sha-free standing form (`:490-499`) and landed as a
single 503-line blob with no second commit — no self-amendment tail was
needed (F7). Caveat: a FIX that never reached a commit would leave no git
trace; the claim is "no FIX evidence on any store this seat can read".

**F6 — The pre-READY share trend is unmeasurable this cut, because the
measurement broke.** Filed->LANDED is 2392 s against the predecessor's
1989 s, and the subject's sweep leg (279 s, 11.7% of age) plus in-batch
offset (128 s, 5.4%) leave 83.0% of age in filed->batch-start — but the
pre-READY share (50.5% for the wave252 subject) cannot be computed this
cut: its numerator is the invalid relay. Cohort context: median
filed->READY 2144 s vs median READY->LANDED 1219 s (1.76x, n=21) — the
pre-READY leg is the larger leg in median, and its interior (pickup wait
vs seat work) remains the combined relay of F4, unchanged for the sixth
cut on this seat. A trend line drawn through a broken relay would be
fiction; this cut records the break instead.

**F7 — The sha-free payload form worked a fourth time: legs rode in the
blob, the sha stayed out, and the landing needed no amendment tail.** The
audited row's READY paragraph (`studies/git32-wave252-landing-1212.md:490-499`)
names the branch and states the push path reads the sha live at push time,
so the file cannot carry a stale sha; its CHECK legs (`:471-482`) carried
the auditable numbers instead. Result: the landed blob is exactly the
single 503-line commit `e54b0c1` — no sha-restatement tail. The sha
remains pinnable without the payload: the commit subject carries seat +
row id, and the five-way identity of F2 pins `e54b0c1` (M). The builder
sha in the brief (`8051b83c575f`) is the companion rule's reminder (S9):
builder and landed are different objects, and this clone holds only the
latter. This file's own READY paragraph follows the same form.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (the seat's standing form): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence;
**M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 =
re-formed). Ties break on **G**. Scores are judgement on stated criteria,
not measurements; the measurements behind them are F1-F7.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Validate every relayed READY second against the decoded filing instant before it enters any statistic — exclude by name, never average in.** F1: git32's stale 02:27:17Z (its predecessor's second, sha and all) precedes its filing by 1515 s, would crown it the cohort's slowest landing at 3907 s, and moves both cohort means by 121.7 s-171.6 s. Wave252 ranked this first one cycle ago and the relay still skipped it — for that cut's own seat. The check needs no new record: filing decode (S6) and READY second are both in hand at relay time. | 4 | 5 | 5 | 5 | 2 | **21** |
| 2 | **Split READY->commit into batch-wait + in-batch offset in every landing relay line — retire the raw READY->LANDED total as a per-seat number.** F3, fourth consecutive cut: the cohort's whole 1209 s-1281 s READY->LANDED spread is READY-instant vs one batch start (145 s READY cluster, 224 s batch), and the subject's measurable tail is 128 s in-batch + 279 s sweep with the wait term behind its invalid relay. Standing substance from wave249/wave252, so it carries the repeat penalty (N=2). All three inputs exist at relay time — no hub code change is required to *print* them, only to relay them. | 3 | 5 | 5 | 5 | 2 | **20** |
| 3 | **Export SEEN and READY as two stamped seconds in the relay — the wave231 lesson 1, still open on the sixth consecutive cut.** F4/F6: a pre-READY leg (cohort median 2144 s) unsplittable into pickup wait vs seat work, sixth cut running on this seat, and this cut's subject cannot even bound its share past 83.0% pre-batch-start. Scored with the repeat penalty stated: N=1 because the ask is unchanged for the sixth time, not because the value dropped — the value is proven by repetition. It carries the table's joint-highest G (4); the repeat penalty, not the value, places it third. | 4 | 5 | 5 | 4 | 1 | **19** |
| 4 | **Record the sweep snapshot cutoff when a batch mixes tranches or splits.** F3: one 25-commit batch landed six fill tranches, two of its commits (git1, git5) are absent from this brief's 23-seat allocation, and no record this seat can read states the snapshot instant the batch was built from — so neither the mixed-tranche composition nor the unallocated commits can be attributed to snapshot timing vs queue overflow vs checker-close order. Printing one field — the snapshot instant beside each batch start — makes the next such batch decidable from records that exist today. | 3 | 4 | 3 | 4 | 4 | **18** |
| 5 | **Keep the sha out of the study payload body; carry branch + suite legs in the blob and pin the sha from git.** F7: fourth consecutive landing in this form (`e54b0c1`, single 503-line blob, no amendment tail), sha pinned five ways from the commit alone; the brief's builder sha `8051b83c575f` is absent from this clone and is not the landed sha (S9). Standing form: READY paragraph names branch, states sha read live at push; CHECK legs carry the numbers. This file's own READY paragraph below follows it. | 3 | 4 | 5 | 5 | 2 | **19** |

**Winner: lesson 1 first — validate relayed READY seconds against filing.**
First executable step: in the writer that emits the per-seat allocation /
landing lines of a refill brief, assert `READY >= filed` per row (filing
from the row-id decode, S6) and print `INVALID` beside any row that fails,
with the negative leg in seconds; red first: a synthesised cohort carrying
one prior-tranche READY second (this cut's git32 case: the predecessor
row's 02:27:17Z) must fail validation and be excluded by name from the
printed medians, not averaged in. Lesson 2's batch-wait split is the
standing form for the landing leg itself; lesson 3's two-stamped-seconds
fix is the remaining hub-side change and stays a joint-highest-G ask; it
ranks third only on the stated repeat penalty (N=1, sixth consecutive
cut). Lesson 5 is builder-side standing form, effective on the next study
this seat writes — including this one, whose READY paragraph below
follows it. This study itself is evidence, not shipped gain (C14): the
gain is the next wave measured with validated seconds and batch starts
printed, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill23 brief (t_26121303422955e897): twenty-three allocations with SEEN+READY and hub done seconds (git32 done 2026-12-13T03:32:24Z, SEEN+READY relayed as 02:27:17Z sha `8051b83c575f`); probes 2026-12-13T03:36:21Z + 03:39:10Z OPEN=0; scoped landed >=1167 cycle255 | 2026-12-13 | data (0d) | Rows 3, 5, 10, 13; cohort hub seconds; freezes; F1 |
| S2 | Landed squash `e54b0c1272854bf6f1b98997171029d1c2601496` (git show / ls-tree / merge-base / --grep, this run): parent `2a6e468`, committer 2026-12-13T03:27:45Z, 1 file +503/-0, blob `66afa3c2` == blob at HEAD `d55de4e`, ancestor exit 0 | 2026-12-13T03:27:45Z | tool/git (0d) | Rows 7-8, 11; F2, F3, F7 |
| S3 | Landed payload `studies/git32-wave252-landing-1212.md` (blob `66afa3c2`, 503 lines): STUDY note (`:56-115`), subject READY 02:27:17Z + builder sha (`:119-122,163`), CHECK output + suite tail (`:471-482`), READY paragraph with sha-read-live form (`:490-499`) | 2026-12-13 | tool (0d) | Rows 4, 5, 12; F1, F5, F7 |
| S4 | Batch replay this run: `git log --first-parent` sweep batch 2026-12-13T03:25:37Z-03:29:21Z = 25 commits, one file each, max gap 31 s (first `3eb76d1` git17-wave251, subject `e54b0c1` 10th, last `d55de4e` git5-wave251); Feed `f09ef1d` at 03:16:15Z, 562 s before batch start | 2026-12-13 | tool/git (0d) | Freezes; cohort git seconds; F2, F3 |
| S5 | Push-path + listener code read this run: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); SEEN then READY posted by the push path (`:537-538`) | 2026-12-13 (read this run) | tool (0d) | Rows 3, 5; F4; lesson 3 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method in `tests/test_fill23_claim_to_land_1210.py` (present this run; embedded study Date line 2026-12-11) | 2026-12-11 | method (2y) | Every filed instant (row 1); cohort filed column; F1 validation |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds), in tree at HEAD `d55de4e` | 2026-12-13 (in tree) | tool (0d) | Age classes; CHECK |
| S8 | Sibling wave252 cuts `studies/git38-wave252-landing-1212.md` and `studies/git46-wave252-landing-1212.md` (Study date 2026-12-13): same tiered-table form, sweep-window + probe freezes, ranked-lesson scoring | 2026-12-13 | data (0d) | Form precedent; F3 batch-window comparison |
| S9 | SHA discipline `studies/evidence-sha-discipline-1210.md`: a landed commit's SHA is never the READY/builder SHA; three-sha rule (builder / READY / landed kept apart) | 2026-12-11 | tool (60d) | Rows 5, 11; F2, F7; lesson 5 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (freshness run this run,
CHECK output below). Proven math (not counted as a source): all durations,
shares (11.7%, 5.4%, 83.0%), ratios (3.0x, 1.76x), and the cohort
min/median/mean/max over the twenty-one valid rows (twenty-three for
commit->note).

## Risks

- Hub instants (SEEN+READY, LANDED, probes, other-open-rows, scoped landed)
  are brief-relayed (tier B), never read from a live board this run; every
  hub leg inherits that tier. One brief-relayed second (the subject's own)
  was demonstrably its predecessor's (F1); the validation that caught it
  exists only because filing decode is independent — hub seconds with no
  independent clock keep their tier-B risk.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second, the true READY second, and the claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE legs are NIC (rows 2-3, 5): the subject's
  pre-READY leg and READY->LANDED total cannot be split or pointed, only
  bounded, and no branch-create marker was read this run.
- Git32's READY legs are excluded (n=21 valid), not interpolated; its
  true SEEN/READY seconds are NIC in this clone, so its filed->READY leg
  is unknown, not -1515 s. Its commit->note leg (279 s) is measured.
  Git6's READY second is likewise NIC (not relayed).
- The mixed-tranche batch and its two unallocated commits (git1, git5)
  have no readable cause: snapshot cutoff, queue overflow and
  checker-close order are all consistent with the records this seat can
  read, so none is asserted. Lesson 4 exists because of this gap.
- The READY legs are tier P (payload quoting itself) and the payload
  deliberately omits the sha (F7); the landed sha rests on M-tier git
  identity instead. A commit-subject/row pairing error would falsify
  rows 7-11 together — the five-way identity is the mitigation.
- "First-try" (F5) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave255-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave255-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave255-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only
  this file added by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave255-landing-1212.md`
  -> **32**, exit 0 (floor >= 5 satisfied, Done-when 1; RED before the
  write: exit 2, file absent — measured this run, checker sub-agent run).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave255-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git32-wave255-landing-1212.md:
  dated=16 oldest=2026-12-11 reference=2026-12-13` (checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 135.73s (0:02:15)**, exit 0 (checker sub-agent run this run, verbatim;
  this study adds no code, so the result is the baseline suite, and no check
  was weakened, skipped or re-run to obtain it).
- `git status --porcelain` read beside those runs shows the pre-existing
  unstaged harness `opencode.json` edit (left unstaged, named in Risks) and
  this studies file as this row's only added file. This file is the only
  file this row adds; the authoritative artifact is the committed blob, to
  be verified equal at the squash and at HEAD after landing (the row-8
  check above).

## READY

READY: branch `burst/t_26121303422955e897`; the pushed sha is read live at
push time (`git rev-parse HEAD`, supervisor form `READY burst/<rid> <sha12>`,
`burst/supervisor.py:537-538`) and is never copied into this file, so this
note cannot carry a stale sha (lesson 5 standing form). The study file
`studies/git32-wave255-landing-1212.md` is the only file this row adds; the
brief CHECK, freshness and suite outputs above go on the row note with this
READY, per Done-when 3. Stand-down (Done-when 0): the slug did not exist on
any ref at claim time and no sibling row landed it first.

## FILES

studies/git32-wave255-landing-1212.md (new — this file only)
