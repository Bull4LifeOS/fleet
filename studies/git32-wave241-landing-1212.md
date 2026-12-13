# git32 wave241 landing 2026-12-13: this seat's own fill11 row `t_2612122219391ab039` landed 13th of 20 in the 00:29:57Z-00:31:39Z mass flip (commit `deb3ac4`, 00:27:09Z) with a measured READY->LANDED of 1044 s — 808 s READY->commit + 236 s commit->hub-note — near the cohort median (1053 s, n=20), because READY order, commit order and hub-flip order are the same 20/20 sequence: the landing leg is queue position, not seat speed, and 86.8% of the row's age still precedes READY

Slug: `git32-wave241-landing-1212` · Study date: 2026-12-13 · Seat: git32 ·
Subject row: `t_2612122219391ab039` (SL-GOAL study fill11, cycle231 replacements —
this seat's own just-landed row, hub done 2026-12-13T00:31:05Z) · This row:
`t_261213003939c31896` (SL-GOAL fill20, cycle241 replacements, filed
2026-12-13T00:39:39Z decoded).

FILES: studies/git32-wave241-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git32-wave241-landing-1212.md` was absent in this worktree
  (`ls` exit 2, this run) and
  `git log --all --oneline -- studies/git32-wave241-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat
  does not stand down.
- Brief CHECK red first (this run, before this write): `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave241-landing-1212.md` exits 2
  (no such file). The measured count on the READY note below is the green run.
- The subject's landing is clean: exactly one `--all --grep` hit for the
  subject row id (`deb3ac4`, this run), one file in that commit. This brief
  names a FIX round for git23 only (round-1 00:11:28Z, `opencode.json`
  outside FILES, re-READY 00:16:36Z) — none for git32. The brief's BURST
  404-mirror claimed rows (fill5e/fill1i/fill7d) are other rows, cited and
  not re-measured; no BRIEF-MIRROR wait applies to this seat.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit, never staged by
  this row (same exclusion as the seat's landed predecessors).

## Freezes (stated, never smoothed)

- Wave241 mass landing, git clock (tier M, this run): commits
  2026-12-13T00:25:43Z-00:27:48Z (125 s span), twenty commits, contiguous
  first-parent (first `9f0d767`, last `a4e7b78`, each commit's parent the
  previous row's commit); the subject `deb3ac4` is position 13 of 20.
- Wave241 mass landing, hub clock (tier B, this brief): hub done
  00:29:57Z-00:31:39Z (102 s span), twenty allocated seats, git49 first at
  00:29:57Z and git41 last at 00:31:39Z; the subject is 13th at 00:31:05Z.
  Hub-vs-git offset at the ends: first row 254 s, last row 231 s (D).
- Leader recount after the wave (tier B): probes 00:33:53Z + 00:36:34Z,
  OPEN=0 on each of the twenty seats.
- Clone HEAD freeze: `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-13T01:10:19Z (tier M); every M cell below was read at that HEAD.
- My own row filed 2026-12-13T00:39:39Z (row-id decode, tier D) — after the
  subject's flip, which is why this study exists. Audit freeze
  2026-12-13T01:19:18Z (`date -u`, this run).
- Everything below is true only at its stated freeze. The brief's other
  open-row context (todo-READY pending lander git15 00:28:06Z, git42
  00:30:20Z; git23 FIX round-2 LANDED 00:31:36Z; scoped landed >=1046
  cycle241; restore targets open >=50, every-seat >=1) is tier B, quoted
  and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that
path does not exist here (`ls tools/test_study_door.py` exit 2, this run;
`tools/` carries only `study_freshness_check.py`), so per the seat precedent
the note ships inside the deliverable. It is not claimed that the named door
test passes.

- **ASKS:** fill20 git32 allocation: audit this seat's own just-landed row
  `t_2612122219391ab039` (hub done 2026-12-13T00:31:05Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/BURST-404 -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated
  sources and a ranked fleet lesson (first = do first).
- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 -> this
  cut) instead of rebuilding the method. The subject's landed artefact
  `studies/git32-wave231-landing-1212.md` is the first link that ships
  readiness legs *without* copying a sha into its body — its READY paragraph
  (`:383-390`) states the push path reads the sha live and the note on the
  row carries it — so this cut can test whether omitting the sha from the
  payload removed the self-amendment tail wave231 measured (+11 lines) while
  the landed sha stays pinnable from the commit subject alone. New question
  the wave231 cut leaves open: with the subject READYing mid-pack (13th of
  20) instead of last, does the landing leg keep the near-symmetric
  185 s / 184 s split, or does queue position reassert itself?
- **DATA:** Measured this run at HEAD `515968e` (committer 01:10:19Z).
  Subject commit `deb3ac409268aa46671d41cd830c6ac4d58adfd2` (committer
  2026-12-13T00:27:09Z), parent `c6555f0` (git7, cluster position 12 of 20),
  one file `studies/git32-wave231-landing-1212.md` +394/-0, blob
  `5a43160e7b15d943b26b44f119be910c19d25c8b` identical at the sha and at
  HEAD, ancestor of HEAD (exit 0), exactly one `--all --grep` hit. Cluster
  replay this run: 20 commits 00:25:43Z-00:27:48Z, one file each, contiguous
  first-parent. Row-id decodes: first 12 digits as YYMMDDHHMMSS UTC (method
  `tests/test_fill23_claim_to_land_1210.py`, present this run). All leg
  arithmetic computed this run in stdlib `datetime` on labelled inputs.
  Hub seconds come from this brief only — tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) verify the landing
  five ways (grep count, stat, ancestor, blob-at-sha vs HEAD, parent);
  (3) grade the chain per leg with a tier per cell, using the landed
  payload's own READY/CHECK legs as tier P; (4) compute the legs and the
  twenty-row stated cohort distribution (READY->LANDED, filed->READY, and
  the READY/commit/hub position concordance); (5) findings, >=5 dated
  sources, ranked conclusion with the winner's first executable step;
  (6) brief CHECK + freshness + full suite via the checker sub-agent.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave241-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and LANDED sha `deb3ac4` (M); READY->LANDED stated as
  the measured 1044 s with both terms; cohort distribution over the twenty
  stated rows with positions; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion winner first; committed diff lists
  only this studies file; full suite green with its count on the READY note.

## Question

The subject row is this seat's own fill11 row, READY at 2026-12-13T00:13:41Z
(brief, combined SEEN+READY) and flipped done at 2026-12-13T00:31:05Z (brief)
as the 13th flip of a twenty-commit mass landing whose git clock ran
00:25:43Z-00:27:48Z and whose hub clock ran 00:29:57Z-00:31:39Z. What is its
true note chain, what is its honest READY->LANDED, was it first-try, and
where did its 7886 s of age actually go?

Answer, up front: the landing is on main and verified five ways (F1); the
chain is complete at the ends and combined in the middle — filed
2026-12-12T22:19:39Z, SEEN+READY 00:13:41Z, commit 00:27:09Z, LANDED
00:31:05Z, with the SEEN's own second NIC (F2); **READY->LANDED is a
measured 1044 s (17m24s), 8th-shortest of 20 against a median of 1053 s**,
split 808 s READY->commit + 236 s commit->note (F3); the row is
**first-try** (F4); **86.8% of its age precedes READY** (F5); and the
sha-free payload form landed with no amendment tail while the sha stays
pinnable from git alone (F6). The load-bearing gap is unchanged in kind
since wave216: the pre-READY interval is one combined second, so claim wait
and work interval cannot be told apart (F2/F5, lesson 3).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `515968e`),
**B** (brief-relayed: this row's fill20 brief; the hub board is not in this
clone), **D** (derived: row-id decode, or stdlib `datetime` subtraction on
labelled inputs), **P** (quoted by the landed payload itself) or **NIC**
(searched for, not found; never interpolated). Two clocks are kept apart:
`commit_at` (committer UTC, M) and `note_at` (hub note, B). Landing
equivalence is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612122219391ab039` (id digits `261212221939`) | 2026-12-12T22:19:39Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Seat branch `burst/t_2612122219391ab039` created | NIC in this clone (no reflog record read this run) | NIC | Nothing — stated, not interpolated | Seat start; the pre-READY split (F5) |
| 3 | SEEN note (pytest line, posted by the push path) | not separated from READY in this brief; one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 00:13:41Z; the push path posts `SEEN:` then `READY` itself (`burst/supervisor.py:537-538`, read this run) | The SEEN's own second, hence claim-wait vs work split |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git32-wave231-landing-1212.md:53-104`) | P (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent here |
| 5 | READY note (at/by/sha) | **at 2026-12-13T00:13:41Z** (B); by the git32 seat; payload READY paragraph names branch `burst/t_2612122219391ab039` and states the sha is read live at push time, never copied into the file (`studies/git32-wave231-landing-1212.md:381-390`); payload CHECK legs record suite tail `5093 passed, 4 skipped, 312 xfailed` (`:371-374`) | B (at) / P (legs) | The row self-flagged READY naming its branch, 808 s before its landed commit (D) | The sha from the payload — by design there; pinned by git instead (row 7) |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no second commit for the row id in the clone. The brief names exactly one cohort FIX: git23 round-1 00:11:28Z (`opencode.json` outside FILES) -> re-READY 00:16:36Z -> LANDED 00:31:36Z | B negative / M negative | No hold condition fired for this row at the 01:19:18Z freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed commit naming seat git32 + row id | **`deb3ac409268aa46671d41cd830c6ac4d58adfd2`**, exactly one `--all --grep` hit, committer 2026-12-13T00:27:09Z, parent `c6555f0` (git7, cluster position 12 of 20), one file `studies/git32-wave231-landing-1212.md` +394/-0 | M | This wave's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `5a43160e7b15d943b26b44f119be910c19d25c8b` identical at `deb3ac4:studies/git32-wave231-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | not read this run (no ref lookup performed); the subject's own branch name is carried in its payload READY paragraph (P) | NIC (M-side) | Only the P-tier branch name | Prune state — not load-bearing for any finding |
| 10 | Hub LANDED flip | 2026-12-13T00:31:05Z — **13th of 20** flips (git49 first 00:29:57Z, git41 last 00:31:39Z) | B (brief) | Position on the hub clock; commit->note 236 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `deb3ac4` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own CHECK output (`studies/git32-wave231-landing-1212.md:371-374`) | P (in blob) | The row landed green; a pre-land FIX round would have shown as a second commit or a hold — none exist | A count at an arbitrary later commit |
| 13 | Leader OPEN=0 probes | 00:33:53Z and 00:36:34Z, OPEN=0 on each of the twenty seats (both stated as seconds) | B | The seat was zeroed by this wave, hence this fill20 study exists | Scope beyond the twenty seats |
| 14 | Audit freeze for this study | HEAD `515968e` committer 01:10:19Z; audit freeze 2026-12-13T01:19:18Z | M | The state every M cell above was read at | Any hub-side state after 00:31:05Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's legs are tier
P — the payload quoting itself — with one deliberate omission: no sha in
the body (F6). Row 3 is the weak leg: one combined second for two distinct
notes the push path posts separately (`burst/supervisor.py:537-538`).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | **6842 s (1h54m02s)** | D -> B | D; the pre-READY interval, internally unsplit (row 3) |
| READY -> landed commit (5 -> 7) | **808 s (13m28s)** | B -> M | D; lander queue + apply wait for cluster position 13 of 20 |
| landed commit -> LANDED note (7 -> 10) | **236 s (3m56s)** | M -> B | D; the sweep leg |
| **READY -> LANDED (total, 5 -> 10)** | **1044 s (17m24s)** | B -> B | **measured** — both seconds stated (5, 10); 8th-shortest of 20, median 1053 s |
| filed -> LANDED note (1 -> 10) | 7886 s (2h11m26s) | D -> B | D; a total, not a work time |

The subject's two landing legs are asymmetric (808 s / 236 s, ratio 3.42),
unlike the wave231 subject's near-symmetric 185 s / 184 s: the wave231 row
READY'd last into its drain so its queue term collapsed, while this row
READY'd 13th of 20 and paid 808 s of queue before the lander reached it
(F3). The queue term is 77.4% of this row's READY->LANDED.

Pre-READY share: 6842 / 7886 = 86.8% of the subject's age precedes READY;
the landing leg is 13.2%. The share fell from the wave231 cut's 96.3% not
because the pre-READY interval vanished (6842 s vs 9532 s there) but
because the landing leg grew from 369 s to 1044 s on a mid-pack READY
position — the same two legs, reweighted by queue position (F3/F5).

## Cohort — the twenty stated rows of wave241 (hub seconds B; git seconds M; filed D)

Twenty rows carry both stated seconds in this brief (git38's READY second
is stated only as `~00:15:31Z`, approx — flagged, never smoothed; excluding
git38 leaves the median unchanged at 1053 s). READY->LANDED over the
twenty: min 425 s (git41, READY last at 00:24:34Z), median 1053 s, mean
1008.1 s, max 1193 s (git49, READY first at 00:10:04Z). Filed->READY over
the twenty (git23 measured to its re-READY 00:16:36Z): min 1064 s (git38),
median 7587.5 s, mean 7053.6 s, max 9638 s (git8). The subject's
filed->READY (6842 s) sits 7th-shortest of 20, below the median; its
pre-READY share (86.8%) is unremarkable once position is accounted for.

The load-bearing cohort fact: **READY order, commit order and hub-flip
order are the identical sequence for all twenty rows** (git49 first,
git41 last, subject 13th on all three clocks; verified cell-for-cell from
the brief's seconds and this run's `git log` of the 20-commit cluster).
READY->LANDED is therefore a deterministic function of READY position in a
FIFO drain: the earliest READY pays the longest queue (git49, 1193 s) and
the latest READY pays almost none (git41, 425 s). Any per-seat speed
reading of the raw leg, without the position, is the pacing identity
mistaken for performance.

| Seat | filed (D) | SEEN+READY (B) | commit (M) | LANDED (B) | filed->READY (D) | READY->LANDED (D) |
|---|---|---|---|---|---|---|
| git49 | 22:33:21Z | 00:10:04Z | 00:25:43Z | 00:29:57Z | 5803 s | 1193 s |
| git17 | 22:05:14Z | 00:11:35Z | 00:25:50Z | 00:30:01Z | 7581 s | 1106 s |
| git33 | 22:05:17Z | 00:11:51Z | 00:26:09Z | 00:30:06Z | 7594 s | 1095 s |
| git9 | 21:46:31Z | 00:12:09Z | 00:26:16Z | 00:30:11Z | 8738 s | 1082 s |
| git10 | 21:46:33Z | 00:12:16Z | 00:26:25Z | 00:30:19Z | 8743 s | 1083 s |
| git39 | 22:05:19Z | 00:12:39Z | 00:26:31Z | 00:30:23Z | 7640 s | 1064 s |
| git36 | 22:19:40Z | 00:12:54Z | 00:26:34Z | 00:30:28Z | 6794 s | 1054 s |
| git8 | 21:32:21Z | 00:12:59Z | 00:26:39Z | 00:30:35Z | 9638 s | 1056 s |
| git40 | 22:19:43Z | 00:13:03Z | 00:26:42Z | 00:30:41Z | 6800 s | 1058 s |
| git5 | 22:05:03Z | 00:13:14Z | 00:26:48Z | 00:30:47Z | 7691 s | 1053 s |
| git35 | 21:46:40Z | 00:13:16Z | 00:26:56Z | 00:30:49Z | 8796 s | 1053 s |
| git7 | 22:05:06Z | 00:13:21Z | 00:27:02Z | 00:30:54Z | 7695 s | 1053 s |
| **git32 (subject)** | **22:19:39Z** | **00:13:41Z** | **00:27:09Z** | **00:31:05Z** | **6842 s** | **1044 s** |
| git6 | 22:05:04Z | 00:14:14Z | 00:27:16Z | 00:31:10Z | 7750 s | 1016 s |
| git34 | 23:05:09Z | 00:14:46Z | 00:27:23Z | 00:31:16Z | 4177 s | 990 s |
| git31 | 22:19:37Z | 00:15:07Z | 00:27:27Z | 00:31:23Z | 6930 s | 976 s |
| git38 | 23:57:47Z | ~00:15:31Z | 00:27:32Z | 00:31:28Z | 1064 s | ~957 s |
| git37 | 22:19:42Z | 00:16:29Z | 00:27:37Z | 00:31:34Z | 7007 s | 905 s |
| git23 | 22:46:00Z | 00:16:36Z (re-READY) | 00:27:42Z | 00:31:36Z | 5436 s | 900 s |
| git41 | 22:05:21Z | 00:24:34Z | 00:27:48Z | 00:31:39Z | 8353 s | 425 s |

Filed dates are 2026-12-12 for every row except the READY/LANDED seconds,
which are 2026-12-13 (D decode for filed; B for the rest; M for commit).
Git column read this run from the cluster `git log` (20 commits,
00:25:43Z-00:27:48Z, contiguous first-parent).

## Findings

**F1 — The landing is verified five ways, and the subject sits 13th of 20
on both clocks.** One `--all --grep` hit (`deb3ac4`), one file +394/-0,
parent `c6555f0` (git7, position 12), blob `5a43160e` identical at the sha
and at HEAD `515968e`, ancestor of HEAD (exit 0). Hub flip 00:31:05Z is
13th of 20, commit 00:27:09Z is 13th of 20 — the pairing rests on the row
id in the commit subject, not on clock proximity.

**F2 — The chain is complete at the ends, combined in the middle.** Filed
2026-12-12T22:19:39Z (D), SEEN+READY one combined second 00:13:41Z (B),
commit 00:27:09Z (M), LANDED 00:31:05Z (B). The push path posts SEEN and
READY as two notes (`burst/supervisor.py:537-538`), so the combined second
is a relay loss, not a single event: the SEEN second is NIC and the
6842 s pre-READY interval cannot be split into claim wait vs seat work
from any record this seat can read. `notes_of` dropping the event `at`
(`burst/supervisor.py:102-106`) is the in-clone form of the same loss.
This is the third consecutive cut on this seat (wave216, wave231, this
one) reporting the identical gap.

**F3 — READY->LANDED is a measured 1044 s, split 808 s + 236 s, and the
split is position, not speed.** The cohort proves the identity three
ways: READY/commit/hub orders are the same sequence for all 20 rows; the
leg extremes are the position extremes (first READY git49 longest at
1193 s, last READY git41 shortest at 425 s); and the subject, 13th on
every clock, lands 9 s under the cohort median (1053 s). Against the
wave231 subject (READY last, 369 s = 185 + 184), this row shows the other
half of the same identity: mid-pack READY pays a real queue (808 s,
77.4% of its leg). Rewarding "shortest READY->LANDED" would reward
READYing last in a FIFO drain — git41's 425 s is that artefact at cohort
scale.

**F4 — First-try, on four independent legs.** (a) Exactly one mainline
commit names the row id; (b) the landed blob's own CHECK output records a
single suite tail (`5093 passed, 4 skipped, 312 xfailed`, P) with no FIX
restated; (c) this brief names a FIX round for git23 only, none for the
subject; (d) the payload records no self-amendment cycle — the landed blob
is 394 lines, the count its own CHECK section already stated at write time
(`studies/git32-wave231-landing-1212.md:377`), so no sha-restatement tail
was needed (F6). Caveat: a FIX that never reached a commit would leave no
git trace; the claim is "no FIX evidence on any store this seat can read",
which is the same standard the brief uses.

**F5 — 86.8% of the age is pre-READY, and its interior is still NIC.** Filed
->READY 6842 s vs READY->LANDED 1044 s (6.55x). Cohort median filed->READY
is 7587.5 s against median READY->LANDED 1053 s (7.2x) — the pre-READY leg
remains the cohort's time sink on stated seconds. But the one measurement
that would split the 6842 s into pickup wait vs seat work — the SEEN
second — is the combined relay of F2, unchanged for the third cut on this
seat. Optimising the 1044 s landing leg while the 6842 s leg is unsplit is
optimising the measured 13.2%.

**F6 — The sha-free payload form worked: legs rode in the blob, the sha
stayed out, and the landing needed no amendment tail.** The audited row's
READY paragraph (`studies/git32-wave231-landing-1212.md:381-390`) names the
branch and states the push path reads the sha live at push time, so the
file cannot carry a stale sha; its CHECK legs (`:363-379`) carried the
auditable numbers instead. Result: the landed blob is exactly 394 lines —
no +11-line landing tail of the kind the wave216 form required when its
sha/CHECK numbers were restated after landing. The sha remains pinnable
without the payload: the commit subject carries seat + row id, and the
five-way identity of F1 pins `deb3ac4` (M). Auditability survived the
omission; staleness risk did not survive it either — the omission removed
the failure mode where a copied sha goes stale between write and push.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (the seat's standing form): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence;
**M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 =
re-formed). Ties break on **G**. Scores are judgement on stated criteria,
not measurements; the measurements behind them are F1-F6.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Print READY position and both landing sub-legs in every refill/landing relay line — retire the raw READY->LANDED total as a per-seat number.** F3 shows the total is a pacing identity: 20/20 position concordance across READY/commit/hub orders makes the 425 s-1193 s spread a function of queue position. The two sub-legs (READY->commit, commit->note) and the rank `n/20` are already knowable at relay time from records that exist (hub READY seconds, `git log` committer stamps, hub flip seconds) — no hub code change is required to *print* them, only to relay them. With position printed, the next audit reads queue wait vs sweep wait directly instead of re-deriving the identity from twenty rows. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Keep the sha out of the study payload body; carry branch + suite legs in the blob and pin the sha from git.** F6: the sha-free form landed at exactly its written line count (394), no amendment tail, and `deb3ac4` is pinned five ways from the commit alone. The wave216 form (sha copied into the payload) bought the same auditability at the price of a restatement cycle and a stale-sha risk window. Standing form: READY paragraph names branch, states sha read live at push; CHECK legs carry the numbers. This file's own READY paragraph follows it. | 3 | 4 | 5 | 5 | 4 | **21** |
| 3 | **Export SEEN and READY as two stamped seconds in the relay — the wave231 lesson 1, still open on the third consecutive cut.** F2/F5: a 6842 s interval (86.8% of age) unsplittable into pickup wait vs seat work, for the third cut running on this seat. Scored with the repeat penalty stated: N=2 because the ask is unchanged, not because the value dropped — the value is proven by repetition. It carries the table's highest G (4); the repeat penalty, not the value, places it third. | 4 | 5 | 5 | 4 | 2 | **20** |
| 4 | **Report every drain as min/median/max with n and both clock spans — never a winner.** This wave: git 125 s span, hub 102 s span, hub-git offset 231-254 s (D). The min (425 s, git41) and max (1193 s, git49) are the same FIFO identity read from opposite ends (F3); a winner's podium on either number would be a rounding position dressed as performance. | 2 | 4 | 5 | 5 | 3 | **19** |
| 5 | **Work the pre-READY leg, not the landing leg: cohort median filed->READY 7587.5 s vs median READY->LANDED 1053 s (7.2x, n=20).** Any fleet change aimed at row age should be sized against the 7587 s leg first; the entire landing leg is 13.2% of the subject's age, so even halving it moves total age by under 7%. | 4 | 3 | 5 | 3 | 3 | **18** |

**Winner: lesson 1 first — position + sub-legs in the relay line.**
First executable step: in the writer that emits the per-seat allocation
lines of a refill brief, append two fields derivable from records that
already exist at write time — the seat's READY rank (`13/20`) and, once
landed, the split `READY->commit` / `commit->note` seconds — red first: a
synthesised twenty-row wave whose raw READY->LANDED totals crown the
last-READY seat must fail to read as a speed result once position is
printed beside each total. Lesson 3's two-stamped-seconds fix is the
remaining hub-side change and stays the highest-G ask; it ranks third only
on the stated repeat penalty (N=2). Lesson 2 is builder-side standing
form, effective on the next study this seat writes — including this one,
whose READY paragraph below follows it. This study itself is evidence, not
shipped gain (C14): the gain is the next wave measured with position and
split seconds, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (t_261213003939c31896): twenty allocations with SEEN+READY and hub done seconds; git32 done 2026-12-13T00:31:05Z, SEEN+READY 00:13:41Z; probes 2026-12-13T00:33:53Z + 00:36:34Z OPEN=0; git23 FIX chain; scoped landed >=1046 cycle241 | 2026-12-13 | data (0d) | Rows 3, 5, 6, 10, 13; cohort hub seconds; freezes |
| S2 | Landed squash `deb3ac409268aa46671d41cd830c6ac4d58adfd2` (git show / ls-tree / merge-base / --grep, this run): parent `c6555f0`, committer 2026-12-13T00:27:09Z, 1 file +394/-0, blob `5a43160e` == blob at HEAD `515968e`, ancestor exit 0 | 2026-12-13T00:27:09Z | tool/git (0d) | Rows 7-8, 11; F1, F3, F6 |
| S3 | Landed payload `studies/git32-wave231-landing-1212.md` (blob `5a43160e`, 394 lines): STUDY note (`:53-104`), CHECK output + suite tail (`:363-379`), READY paragraph with sha-read-live form (`:381-390`) | 2026-12-12 | tool (1d) | Rows 4, 5, 12; F4, F6 |
| S4 | Wave241 cluster replay this run: `git log` 2026-12-13T00:25:43Z-00:27:48Z = 20 commits, one file each, contiguous first-parent (first `9f0d767`, last `a4e7b78`); sibling subjects git49-wave232 through git41-wave230 | 2026-12-13 | tool/git (0d) | Freezes; cohort git seconds; F1, F3 |
| S5 | Push-path + listener code read this run: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); SEEN then READY posted by the push path (`:537-538`) | 2026-12-13 (read this run) | tool (0d) | Rows 3, 5; F2; lesson 3 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method in `tests/test_fill23_claim_to_land_1210.py` (present this run), validated 2026-12-10 | 2026-12-10 | method (2y) | Every filed instant (row 1); cohort filed column |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds), in tree at HEAD `515968e` | 2026-12-13 (in tree) | tool (0d) | Age classes; CHECK |
| S8 | Predecessor cut `studies/git32-wave231-landing-1212.md` cohort + F2/F5/F6 form (landed 2026-12-13T00:27:09Z, S2/S3) and its subject `studies/git32-wave216-landing-1212.md` (sha-in-payload form, landed 2026-12-12) | 2026-12-12 | data (1d) | F5 share comparison; F6 tail comparison; lesson 2 |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (freshness run this run,
CHECK output below). Proven math (not counted as a source): all durations,
shares (86.8%, 13.2%, 77.4%), ratios (6.55x, 3.42, 7.2x), and the cohort
min/median/mean/max over the twenty stated rows.

## Risks

- Hub instants (SEEN+READY, LANDED, probes, other-open-rows, scoped landed)
  are brief-relayed (tier B), never read from a live board this run; every
  hub leg inherits that tier.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second is NIC (combined relay, F2): the 6842 s pre-READY leg
  cannot be split into pickup wait vs seat work, and no branch-create
  marker was read this run (row 2) — the split stays NIC-interior.
- git38's READY second is stated approximate (`~00:15:31Z`); its
  READY->LANDED (~957 s) and filed->READY (1064 s) inherit the approx.
  Excluding git38 (n=19, recomputed this run) leaves the READY->LANDED
  median unchanged at 1053 s and moves the filed->READY median from
  7587.5 s to 7594 s — the approx cannot move any finding.
- The READY legs are tier P (payload quoting itself) and the payload
  deliberately omits the sha (F6); the landed sha rests on M-tier git
  identity instead. A commit-subject/row pairing error would falsify
  rows 7-11 together — the five-way identity is the mitigation.
- "First-try" (F4) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave241-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave241-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave241-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only
  this file added by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave241-landing-1212.md`
  -> **32**, exit 0 (floor >= 5 satisfied, Done-when 1; RED before the write:
  exit 2, file absent — measured this run, checker sub-agent run).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave241-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git32-wave241-landing-1212.md:
  dated=16 oldest=2026-12-10 reference=2026-12-13` (checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 236.17s (0:03:56)**, exit 0 (checker sub-agent run this run, verbatim;
  this study adds no code, so the result is the baseline suite, and no check
  was weakened, skipped or re-run to obtain it).
- `git status --porcelain` read beside those runs shows the pre-existing
  unstaged harness `opencode.json` edit (left unstaged, named in Risks) and
  this studies file as this row's only added file. This file is the only
  file this row adds; the authoritative artifact is the committed blob, to
  be verified equal at the squash and at HEAD after landing (the row-8
  check above).

## READY

READY: branch `burst/t_261213003939c31896`; the pushed sha is read live at
push time (`git rev-parse HEAD`, supervisor form `READY burst/<rid> <sha12>`,
`burst/supervisor.py:537-538`) and is never copied into this file, so this
note cannot carry a stale sha (lesson 2 standing form). The study file
`studies/git32-wave241-landing-1212.md` is the only file this row adds; the
brief CHECK, freshness and suite outputs above go on the row note with this
READY, per Done-when 3. Stand-down (Done-when 0): the slug did not exist on
any ref at claim time and no sibling row landed it first.

## FILES

studies/git32-wave241-landing-1212.md (new — this file only)
