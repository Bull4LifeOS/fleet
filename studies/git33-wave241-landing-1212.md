# git33 wave241 landing 1212: fill13 row t_261212220517ffe501 filed 2026-12-12T22:05:17Z -> SEEN+READY 2026-12-13T00:11:51Z -> squash a1a6199 00:26:09Z -> LANDED 00:30:06Z — READY->done 1095 s as a point (858 s to squash + 237 s flip), position 3 of 20 by squash and by flip, its payload's deferred READY sha and both builder shas still dead pointers, and this seat's refill leg regressing 62 s -> 360 s -> 481 s

Date:
2026-12-12

Slug: `git33-wave241-landing-1212` · Seat: git33 · Audited row:
t_261212220517ffe501 (SL-GOAL fill13, cycle230; payload
`studies/git33-wave230-landing-1212.md`, squash `a1a6199`, 1 file +449) ·
This row: t_261213003940f65e71 (SL-GOAL fill20, cycle241 replacements) ·
FILES: studies/git33-wave241-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_261212220517ffe501 (fill13,
  brief-relayed SEEN+READY 2026-12-13T00:11:51Z, done 00:30:06Z): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, placement in the wave241 drain, then >=5 dated sources + ranked
  fleet lesson (first = do first). One allocated file only; stand down first
  if the same slug landed from another row (done-when 0). The kit checker
  `tools/test_study_door.py` is absent in this clone (measured 2026-12-13;
  `tools/` holds `study_freshness_check.py` only), so per in-tree precedent
  this note ships inside the deliverable, as in
  `studies/git33-wave230-landing-1212.md:12-73`.
- **BEST:** extend this seat's own audit relay — the audited row's payload
  `studies/git33-wave230-landing-1212.md` (2026-12-12) is itself an audit of
  the wave216 drain and ranked "keep `at` in `notes_of`" first for the fourth
  consecutive generation of this seat; the sister
  `studies/git38-wave238-landing-1212.md` (2026-12-12) fixed the point-value
  form when a brief relays the READY second. New here, measurable nowhere
  earlier for this seat: (a) all twenty wave241 brief allocations relay a
  SEEN+READY second (5 of 14 at wave230), so READY->done is a point for the
  whole cohort — yet git33's allocation relays no READY sha and its payload
  still ships the deferred-sha READY form with both builder shas absent;
  (b) the full 20-row squash cluster is in this clone (00:25:43Z-00:27:48Z),
  so squash order == flip order 20/20 by direct measurement, not relay;
  (c) this seat's refill leg regressed again: 62 s (wave216 filing) ->
  360 s (wave230 filing) -> 481 s (this fill20 filing) after the last flip.
- **DATA:** (a) brief clocks (B): audited row SEEN+READY 00:11:51Z, done
  00:30:06Z; nineteen sibling allocation pairs (READY 00:10:04Z git49 ->
  00:24:34Z git41; done 00:29:57Z git49 -> 00:31:39Z git41); git23 full FIX
  chain (SEEN+READY 00:04:06Z -> FIX 00:11:28Z -> re-READY 00:16:36Z ->
  LANDED 00:31:36Z); leader probes 00:33:53Z + 00:36:34Z OPEN=0 identical;
  scoped landed >=1046 (cycle241); todo-READY pending lander git15/git42;
  git23 FIX round-2 LANDED note 00:31:36Z in brief's other-open rows.
  (b) measured in this clone (M): squash `a1a6199` (parent `e093986` = git17's
  wave230 squash, author == committer, 2026-12-13T00:26:09Z, 1 file +449,
  blob `a4686a5` at squash == at HEAD `515968e`, ancestor exit 0, exactly
  1 commit in `--all` names the audited row); the 20-row wave241 squash
  cluster 00:25:43Z-00:27:48Z with lags 231-254 s; builder shas quoted by the
  payload (`25db050`, `2bb86a6`) both fatal/absent; no branch ref for the
  audited row; 12 existing `studies/git33-*.md` files at HEAD.
  (c) code read at HEAD (M): `notes_of` still drops note `at`
  (`burst/supervisor.py:102-106`, last touch 2026-12-12T13:03:39-05:00 =
  18:03:39Z), push path posts `SEEN: pytest ...` then READY
  (`burst/supervisor.py:537-538`), land gate `superleader/land_gate.py`
  last touch 2026-12-09, READY grammar `superleader/ready_note.py`
  last touch 2026-12-08.
- **PLAN:** (1) stand-down slug probe + brief CHECK RED first; (2) evidence
  table with a tier per cell; (3) squash/blob/parent replay for `a1a6199`;
  (4) READY->LANDED decomposed as READY->squash + squash->flip, both legs
  point-valued, beside the 20-row cohort series recomputed in stdlib
  `datetime` (git23 counted from its re-READY, git38's `~00:15:31Z` marked
  approximate); (5) first-try as a bounded negative for git33, FIX-round
  accounting for the cohort (git23 only, K05 re-READY check); (6) wave241
  table with squash order vs flip order; (7) refill legs across three
  generations of this seat; (8) findings; (9) >=5 dated sources;
  (10) ranked lessons with each wave230 winner re-checked for adoption;
  (11) brief CHECK, freshness tool and full suite via the checker
  sub-agent, output pasted below.
- **DONE-10/10:** stand-down measured before the first body line; evidence
  table with row id + timestamps and stated freezes; READY->LANDED a point
  (1095 s = 858 + 237) with every input tiered; >=5 dated sources inside
  their classes; ranked conclusion with a named first step; brief CHECK
  >=5 with its own output pasted; committed diff lists only this studies
  file (the pre-existing harness `opencode.json` edit, present at freeze,
  is excluded per seat precedent); suite green.

## Question

The 2026-12-13T00:29:57Z-00:31:39Z mass landing (cycle241) swept READY19 +
git41 and zeroed twenty seats, git33's among them, by landing fill13 row
t_261212220517ffe501 — the row whose payload audited the wave230 drain. What
does that row's note chain prove, what is the READY->LANDED latency, was it
first-try, where does it sit in the wave241 drain, and what should the fleet
do first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash
`a1a6199` 00:26:09Z, position 3 of 20 by squash and by flip, 1 file +449,
blob byte-identical at HEAD, exactly one commit names the row — first-try
in evidence), and unlike wave230 this row's READY->LANDED is a *point*,
**1095 s = 858 s (READY->squash) + 237 s (squash->flip)**, because the
wave241 brief relays the READY second for all twenty rows. The one rule
that decides what to do first is still **H01** through this seat's history:
`notes_of` still drops `at` (`burst/supervisor.py:102-106`, measured
2026-12-13), so the point exists only because a brief happened to relay it
in prose — keep `at` in `notes_of` (rank 1 below) so the next audit never
depends on a relay. The refill leg is lesson 2 again, and it regressed:
this fill20 row filed 481 s after wave241's last flip.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill20 brief for row t_261213003940f65e71
  (cycle241 replacements). It relays the twenty done seconds
  2026-12-13T00:29:57Z-00:31:39Z, twenty SEEN+READY seconds, git23's full
  FIX chain, two leader probes 00:33:53Z + 00:36:34Z OPEN=0 each identical,
  and scoped landed >=1046 (cycle241). This row was filed
  2026-12-13T00:39:40Z (tier D, row-id decode `261213003940`).
- Repo freeze (tier M): this worktree HEAD
  `515968e353b54325358e1757e39c21c7df61283f` (committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z). Every wave241 squash
  cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T01:18:49Z (`date -u`, read this
  session before the first body line). The Study Date line is 2026-12-12,
  the wave's local date matching the slug, as in the sibling studies.
- Wave241 clocks: squashes 00:25:43Z-00:27:48Z (M); flips 00:29:57Z-
  00:31:39Z (B); probes 00:33:53Z + 00:36:34Z (B).
- Payload freeze (tier P): `studies/git33-wave230-landing-1212.md` records
  its add-commit `25db050` (checker run 2026-12-13 in file), its final
  commit `2bb86a6` measured 2026-12-13T00:08:32Z, and its READY note
  deferring the sha to `<sha from git rev-parse HEAD>`.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: `.superleader/` is absent in this clone, as siblings record).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method in
`tests/test_fill23_claim_to_land_1210.py`, 2026-12-11). **P** = quoted by a
landed payload or sister study. **NIC** = not in clone, named and never
filled.

## Stand-down check (done-when 0)

Measured this session before the first body line: `studies/git33-wave241-
landing-1212.md` did not exist (`ls` exits 1), `grep -cE` on it exits 2
(the brief CHECK RED first, recorded below), and
`git log --all -- studies/git33-wave241-landing-1212.md` returns 0 lines, so
no row landed this slug first in any branch of this clone. No stand-down.
This row's brief is readable in full here, so the brief's "wait for
BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## Evidence table — audited row t_261212220517ffe501, git33 (fill13)

| # | Chain step | Value / instant (2026-12-13 UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:17Z (row-id digits `261212220517`), 375 s after this seat's wave230 flip 21:59:02Z (P) | D + P | the row existed from that instant as a fast refill of wave230 | when git33 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | none relayed for this row (the brief's BURST rows are the 404-mirror fill5e/fill1i/fill7d cohort; git33 is not named) | B (negative) | this row walked the plain claim -> push path, not the mirror leg | a hub event never relayed — bounded negative |
| E4 | SEEN line (pytest) | posted by the push path as `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`, M code); the brief relays this row's SEEN+READY instant jointly as 00:11:51Z | M (code) + B (second) | a SEEN preceded the READY at that second on the push path | the SEEN text or its separate second (none relayed) |
| E5 | READY at | 00:11:51Z | B | READY->LANDED is computable as a point (E12), the first point value in this seat's four-generation chain | hub-internal order beyond SEEN-then-READY (joint relay) |
| E6 | READY note + sha | payload defers it: `READY burst/t_261212220517ffe501 <sha from git rev-parse HEAD>` (P, wave230 file line 420); the brief allocation for git33 relays no sha (contrast git17 `61c9304fefaa`, git49 `63669c7362d6`, B); both builder shas the payload quotes (`25db050` add-commit, `2bb86a6` final) are fatal/absent objects in this clone (M); no branch ref for the row (M) | P + B + M | no resolved READY sha survives for this row in the clone holding its squash — the deferred-pointer form persisted into wave241 despite being this seat's rank-1 lesson at wave216 and wave230 | the pushed tip sha |
| E7 | Landed squash | `a1a619931dabb2f62da872b93cdf1113ebc73f0e`, parent `e093986` (git17's wave230 squash), author == committer = landing bot, 00:26:09Z, 1 file +449 (`studies/git33-wave230-landing-1212.md`) | M | the payload, identity and single file; position 3 of 20 on a linear chain | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `a4686a5e982f545af58701380bda2f2f803db9a9` at `a1a6199` == at HEAD `515968e`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (no builder object survives, E6) |
| E9 | LANDED note | sha `a1a6199`, at 00:30:06Z | M (sha) + B (at) | the row left the seat at this instant; squash->flip = 237 s | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (M); this brief relays no FIX for git33 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 3rd of 20 squashes and 3rd of 20 flips; squash order == flip order 20/20 (M+B, table below) | M + B | queue slot in a FIFO drain: relayed flip order is the measured squash order, all twenty | seat effort |
| E12 | READY->LANDED | **1095 s** point = 858 s READY->squash (B+M) + 237 s squash->flip (M+B) | B + M | this row's leg decomposes exactly and closes: 858 + 237 = 1095 | the split of the 858 s into queue wait vs lander pass time (NIC) |
| E13 | Cohort position of the leg | 1095 s is the 3rd-longest of 20 (median 1053 s, mean 1008.15 s, min 425 s git41, max 1193 s git49; git23 counted from its re-READY 00:16:36Z, git38's READY `~00:15:31Z` approximate) — recomputed this session | B | git33 waited at the long end of an ordinary cohort because its READY (00:11:51Z) was the 2nd-earliest of 20 while the drain compressed 870 s of READY spread into 102 s of flips | any seat-speed reading: position is queue arithmetic (F3) |
| E14 | Row service | filed->READY 7594 s (2h06m34s) = 87.4% of filed->done 8689 s (2h24m49s); filed->squash 8452 s; flip share 237/8689 = 2.73% | D + B + M | the long pole is pre-READY, as in every prior wave of this seat | the internal split of the 7594 s (claim/dispatch/work are NIC here) |
| E15 | Refill legs (three filings of this seat) | audited fill13 row: filed 375 s after git33's wave230 flip (21:59:02Z, P+D); this fill20 row: filed 574 s after git33's wave241 flip 00:30:06Z, 481 s after the last flip 00:31:39Z, 186 s after probe 2 (00:36:34Z) | D + B + P | the refill trailing the last flip regressed again across generations: 62 s (wave216, P) -> 360 s (wave230, P) -> 481 s (wave241, this row); both wave241 probes already read OPEN=0 after every flip | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | 12 existing `studies/git33-*.md` files at HEAD (counted M this session; this file is the 13th); the audited payload audits wave230, whose subject audited wave216, whose subject audited wave206 — a four-level audit relay for this seat | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-12T22:05:17Z) -> READY (B, 00:11:51Z) = **7594 s**; READY -> squash
(M, 00:26:09Z) = **858 s**; squash -> LANDED note (M+B) = **237 s**;
READY->LANDED = **1095 s (18m15s)**; filing -> LANDED = **8689 s**;
LANDED 00:30:06Z -> this fill20 row filed 00:39:40Z = **574 s**.

## The wave241 drain — 20 squashes, 20 flips, one FIFO order

Tier M squash stamps from this clone (committer `-05:00` converted to Z);
tier B READY seconds and `done_at` from this fill20 brief; tier D filing
from row-id digits. Lags and legs recomputed this session in stdlib
`datetime`. git23 is counted from its re-READY after the FIX round (K05:
a branch whose FIX came after READY is landable only on the new READY —
00:16:36Z, sha `11d5ce2b7de5` per brief — and it landed). git38's READY is
relayed approximate (`~00:15:31Z`), so its 957 s leg carries that `~`.
Squash order below is the measured committer order; flip order is the
brief's `done_at` order. They are identical, 20/20.

| # (squash/flip) | Seat | Fill | Squash (M, Z) | Squash sha | READY (B, Z) | done_at (B, Z) | READY->done (s) | Flip lag (s) |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | git49 | fill5d | 00:25:43 | `9f0d767` | 00:10:04 | 00:29:57 | 1193 | 254 |
| 2 | git17 | fill13 | 00:25:50 | `e093986` | 00:11:35 | 00:30:01 | 1106 | 251 |
| 3 | **git33 (audited)** | fill13 | 00:26:09 | `a1a6199` | 00:11:51 | 00:30:06 | **1095** | **237** |
| 4 | git9 | fill10 | 00:26:16 | `65f62a8` | 00:12:09 | 00:30:11 | 1082 | 235 |
| 5 | git10 | fill10 | 00:26:25 | `46266df` | 00:12:16 | 00:30:19 | 1083 | 234 |
| 6 | git39 | fill13 | 00:26:31 | `5cd7b1c` | 00:12:39 | 00:30:23 | 1064 | 232 |
| 7 | git36 | fill11 | 00:26:34 | `bffab25` | 00:12:54 | 00:30:28 | 1054 | 234 |
| 8 | git8 | fill3d | 00:26:39 | `fe54a02` | 00:12:59 | 00:30:35 | 1056 | 236 |
| 9 | git40 | fill11 | 00:26:42 | `be2afde` | 00:13:03 | 00:30:41 | 1058 | 239 |
| 10 | git5 | fill13 | 00:26:48 | `5015080` | 00:13:14 | 00:30:47 | 1053 | 239 |
| 11 | git35 | fill10 | 00:26:56 | `751a3a6` | 00:13:16 | 00:30:49 | 1053 | 233 |
| 12 | git7 | fill13 | 00:27:02 | `c6555f0` | 00:13:21 | 00:30:54 | 1053 | 232 |
| 13 | git32 | fill11 | 00:27:09 | `deb3ac4` | 00:13:41 | 00:31:05 | 1044 | 236 |
| 14 | git6 | fill13 | 00:27:16 | `e300976` | 00:14:14 | 00:31:10 | 1016 | 234 |
| 15 | git34 | fill2d | 00:27:23 | `200a47f` | 00:14:46 | 00:31:16 | 990 | 233 |
| 16 | git31 | fill11 | 00:27:27 | `8a046ff` | 00:15:07 | 00:31:23 | 976 | 236 |
| 17 | git38 | fill4d | 00:27:32 | `b91100e` | ~00:15:31 | 00:31:28 | ~957 | 236 |
| 18 | git37 | fill11 | 00:27:37 | `49e1b2f` | 00:16:29 | 00:31:34 | 905 | 237 |
| 19 | git23 | SL-F | 00:27:42 | `a7946bc` | 00:16:36 (re-READY) | 00:31:36 | 900 | 234 |
| 20 | git41 | fill13 | 00:27:48 | `a4e7b78` | 00:24:34 | 00:31:39 | 425 | 231 |

Cohort numbers (recomputed this run): READY span 870 s (00:10:04Z-00:24:34Z,
ex-git41: 00:10:04Z-00:16:36Z = 392 s); squash span 125 s
(00:25:43Z-00:27:48Z); flip span 102 s (00:29:57Z-00:31:39Z); span
difference flip-minus-squash = **-23 s**, and lags fall 254 -> 231 s
(first to last) by exactly that construction. READY->done series (n=20,
git23 from re-READY): min 425, median 1053, mean 1008.15, max 1193 s.
Excluding git41's late-READY outlier (READY 00:24:34Z, 194 s
READY->squash — it joined the same pass): n=19, median 1053, mean 1038.8,
range 900-1193 s. Cohort mix: fill13 x7, fill11 x5, fill10 x3, fill3d x1,
fill2d x1, fill4d x1, fill5d x1, SL-F x1 — twenty rows, nineteen of them
studies (M subjects; git23's squash is the SL-F code row, `a7946bc`).

git23's FIX accounting (B, brief-relayed chain): RED-push 22:56:15Z ->
pulse flip todo 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z
(`opencode.json` outside FILES) -> re-READY 00:16:36Z sha `11d5ce2b7de5` ->
LANDED `a7946bcb412f` 00:31:36Z. FIX->re-READY = 308 s; first-READY->done
= 1650 s; re-READY->done = 900 s. The K05 hold is satisfied by the
re-READY, and the squash in this clone (`a7946bc`, 00:27:42Z) confirms the
chain end-to-end (M).

## Findings

**F1 — READY->LANDED is a point for this row for the first time in the
seat's chain, and it decomposes exactly.** Wave206 and wave216 of this seat
could only publish bands; wave230 published [187, 1541] s unconditional /
[187, 1089] s pass-tightened because the READY second was NIC. Here the
brief relays 00:11:51Z (B) and the clone stamps the squash 00:26:09Z (M),
so 1095 s = 858 + 237 closes with no assumption (E12). The mechanism is
prose relay, not code: `notes_of` still drops `at` at
`burst/supervisor.py:102-106` (M, F5). A point that depends on the brief
writer relaying it is one omitted allocation away from a band again.

**F2 — The brief-relay adoption went 5/14 -> 20/20 in one wave; the sha did
not follow.** Wave230's brief relayed SEEN+READY instants for 5 of 14 rows.
Wave241's brief relays a READY second for all 20 allocations (B, table
above) — the hub-leg habit this seat ranked first at wave206 is now
fleet prose practice. But only two allocations carry a sha (git17
`61c9304fefaa`, git49 `63669c7362d6`); git33's carries none, and its
payload's READY note still defers the sha with both builder shas
(`25db050`, `2bb86a6`) absent objects here (E6, M). Seconds adopted,
shas not: the pushed tip is still unverifiable from the clone that holds
the squash.

**F3 — git33's long leg is queue position, proved by the span identities.**
READY spread 870 s collapses to squash spread 125 s and flip spread 102 s;
the -23 s span difference forces flip lags 254 -> 231 s across the drain
by construction (cf. wave238's -33 s, `studies/git38-wave238-landing-1212.md`
F3). git33 READY'd 2nd-earliest (00:11:51Z) and therefore waited nearly
the whole pass: 1095 s, 3rd-longest of 20, median 1053 s (E13). Its
237 s flip lag sits mid-band only because position 3's offsets nearly
cancel. No seat-speed reading survives the identities — early READY is
punished with a long READY->done by arithmetic, not by effort.

**F4 — First-try for git33 is a bounded negative; the cohort's only FIX
round is git23's, and it closed correctly.** Exactly one commit names
git33's row (M) and no FIX is relayed for it (B), so K05 never armed
(E10). The one FIX in evidence is git23's: FIX 00:11:28Z after READY
00:04:06Z, answered by re-READY 00:16:36Z (308 s later), then landed —
the exact K05-compliant chain, squash `a7946bc` in this clone (M+B).
git41 is the cohort's other shape: READY 00:24:34Z -> squash 00:27:48Z
(194 s) -> done 00:31:39Z, the shortest READY->done (425 s) — a late
READY joined the same pass. Both shapes belong in the drain report;
neither is a retry of anyone else's row.

**F5 — The export winner is adopted in prose (20/20), unadopted in code.**
Re-check at this freeze (M): `notes_of` at `burst/supervisor.py:102-106`
still returns only `by` + `note`, last touch 2026-12-12T18:03:39Z
(`d5cdeba`), while the push path already posts SEEN+READY
(`:537-538`) and this brief relays all twenty READY seconds. The field
the docstring promises (`at`, `:103`) is still discarded by the one
comprehension that every audit needs. This is the fourth consecutive
generation of this seat's chain (wave206 -> wave216 -> wave230 -> wave241)
ranking the same one-line fix first; the relay habit now covers the gap
in prose, which makes the code fix cheaper to land, not less needed.

**F6 — The refill regressed a third time on this seat's own clock:
62 s -> 360 s -> 481 s.** Wave216's filing trailed its wave's last flip by
62 s (P); the wave230 filing by 360 s (P); this fill20 row filed 481 s
after wave241's last flip 00:31:39Z (574 s after git33's own flip,
186 s after probe 2 at 00:36:34Z) (E15, D+B). Both wave241 probes read
OPEN=0 after every flip, so the supervisor's LANDED event was available
~8 min before this filing. Per wave the recoverable slack is
~8 min x 20 seats; the trigger is already posted, only the filing waits
for the probe tail.

**F7 — The brief's census is exact this wave, and the wave carried
one code row among twenty.** Twenty allocations, twenty measured
squashes, twenty flips in identical order (M+B) — no unrelayed squash
such as wave230's git26. Nineteen payloads are `studies/*.md`; the
exception is git23's SL-F code squash `a7946bc` (M subjects). "Scoped
landed >=1046" (cycle241, B) is a land-rate meter, not gain — under C14
a study row is evidence, never a ship that beat live on unseen weeks.
This seat's chain is now thirteen `git33-*.md` studies counting this
file (M count of 12 at HEAD + this one): an audit relay, with one
code-row neighbour's FIX chain audited beside it.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave230 winner is
re-checked for adoption at this freeze (M): lesson 1 (keep `at` in
`notes_of`) — **adopted in prose 20/20, unadopted in code** (F5);
lesson 2 (file from the LANDED flip) — **unadopted**, regressed
62 s -> 360 s -> 481 s on this seat (F6); lesson 3 (publish the lag
ladder with both cadences) — **adopted in this and sister studies**,
never in code; lesson 4 (count seats from the M-tier cluster) —
**adopted**: the brief's 20 allocations match the 20 measured squashes
exactly (F7); lesson 5 (evidence vs gain, C14) — **adopted here** (F7).

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Keep `at` in `notes_of` (`burst/supervisor.py:102-106`) — red test first on a synthetic event, then keep the field the docstring at `:103` already promises.** F1/F5: this row's 1095 s point exists only because the brief relayed the READY second in prose; the code still drops it. With `at` kept, READY->LANDED is a point for every row hub-side and never needs a brief relay or a surviving branch. | 5 | 5 | 5 | **5.00** |
| 2 | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat's filing regressed 62 s -> 360 s -> 481 s after the last flip while both probes read OPEN=0 after the flips. ~8 min x 20 seats per wave recovered, zero new tool. | 5 | 5 | 4 | **4.70** |
| 3 | **Relay the READY sha beside the second on every allocation (as git17 `61c9304fefaa` / git49 `63669c7362d6` here), and never ship the deferred `<sha from git rev-parse HEAD>` READY form.** F2/E6: git33's second arrived but its sha did not, and both builder shas its payload quotes are absent here — the tip stays unverifiable. | 4 | 5 | 5 | **4.70** |
| 4 | **Quote the span difference (flip span minus squash span) before any lag or READY->done comparison: wave241 is -23 s (102 s - 125 s), so lags fall 254 -> 231 s and early-READY rows carry the longest legs by construction.** F3: git33's 1095 s (3rd-longest) is position arithmetic, not seat speed. | 5 | 5 | 4 | **4.70** |
| 5 | **Publish each drain's FIX accounting beside the first-try count (K05): wave241 has exactly one FIX round (git23, FIX->re-READY 308 s, landed) and one late-join READY (git41, 425 s).** F4: a bare "19 first-try" hides both shapes. | 4 | 4 | 5 | **4.10** |

Winner, the first executable step: red-first test
`tests/test_notes_of_keeps_at.py` — a fake-board fixture with events
carrying `by`, `at`, `data.note`, asserting `notes_of` returns each
note's `at` unchanged (red today: dropped at `burst/supervisor.py:104-105`);
then keep `at` in the comprehension (green). Proof at the next wave
freeze: a sibling study quotes READY->LANDED as a point for a pruned row
from hub notes alone, with no brief relay and no surviving branch. It
ranks above lesson 2 because lesson 2 recovers minutes per wave while
lesson 1 is why four consecutive audits of this seat could only get
points by relay luck — wave230's row got a band, wave241's row got a
point, and the difference was the brief writer, not the system.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (t_261213003940f65e71, cycle241 replacements): twenty allocations with SEEN+READY seconds and done seconds 00:29:57Z-00:31:39Z (git33 READY 00:11:51Z, done 00:30:06Z; shas for git17/git49 only), git23 FIX chain (FIX 00:11:28Z -> re-READY 00:16:36Z sha `11d5ce2b7de5`), probes 00:33:53Z + 00:36:34Z OPEN=0 identical, scoped landed >=1046 (cycle241), todo-READY git15/git42 | 2026-12-12 | B (0d) | E3-E5/E9/E11-E13/E15, cohort table, F2-F4/F6/F7 |
| S2 | Git replay in this clone (this session, HEAD `515968e`): squash `a1a6199` (full sha above; parent `e093986`, author == committer, 00:26:09Z, 1 file +449, blob `a4686a5` at squash == at HEAD, ancestor exit 0, row-id grep 1 hit); 20-squash wave241 cluster 00:25:43Z-00:27:48Z with per-row shas/times in the table; builder objects `25db050`/`2bb86a6` fatal; 12 `studies/git33-*.md` at HEAD | 2026-12-13 | M (0d) | E6-E8/E10/E16, cohort table, F3/F4/F7 |
| S3 | Landed payload `studies/git33-wave230-landing-1212.md` (quoted): deferred READY line (line 420), builder shas `25db050`/`2bb86a6` with their measured instants, its [187, 1541] s band (F2), ranked lessons 1-5, refill filings 62 s (wave216) and 360 s (wave230) after the last flip | 2026-12-12 | P (0d) | E1/E6/E15/E16, F1/F5/F6; adoption column |
| S4 | Sister wave238 audit `studies/git38-wave238-landing-1212.md` (quoted): point-value READY->done 684 s from a relayed READY second (F2), span-difference -33 s construction (F3), evidence-table form reused here | 2026-12-12 | P (0d) | F1/F3; cohort identities |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, docstring promises `at` at `:103`, last touch `d5cdeba` 2026-12-12); push path posts `SEEN: pytest ...` (`:537`) and `READY <branch> <sha12>` (`:538`); gate `superleader/land_gate.py` last touch `2bc5454` 2026-12-09; READY grammar `superleader/ready_note.py` last touch `8d95d45` 2026-12-08 | 2026-12-12 | M (0d), method | E2/E4, F1/F5; lesson 1 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method in `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E14/E15 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (2d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven
math (not counted as sources): interval, span, span-difference, lag,
median, mean, ratio and percentage arithmetic, 1095 = 858 + 237, all with
inputs shown above.

## Risks and what would refute this study

- All READY and `done_at` seconds are brief-relayed (B) from a single
  seat's copy of this fill20 brief; a relay slip moves git33's 1095 s leg
  and the cohort median by the same delta, never a squash stamp (M).
- git38's READY is relayed approximate (`~00:15:31Z`); its ~957 s leg and
  the cohort mean carry that `~`. The median (1053 s) and every M-tier
  identity are untouched by it: git38 sits adjacent to the median either
  way, and git33's point does not involve git38's clock at all.
- git23's cohort leg uses its re-READY (00:16:36Z) per K05; from its
  first READY the leg is 1650 s. Both numbers are published (F4) and the
  choice is named, never blended.
- The READY sha for git33 is not relayed (B) and the payload's two quoted
  builder shas are absent here (M) — the pushed tip is unknown in this
  clone. If the tip surfaces in another clone, E6 upgrades; no M-tier
  leg moves.
- First-try is a bounded negative for git33 (M+B) and for the cohort
  minus git23 (brief relays no other FIX). A FIX with no new commit is
  invisible to git; if a hub FIX note existed for git33, E10 flips
  without touching any M-tier leg.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 8689 s age, the 87.4% pre-READY
  share and the 481 s refill leg, not any squash stamp.
- Freeze 2026-12-13T01:18:49Z at HEAD `515968e`: a post-freeze commit
  touching `studies/git33-wave230-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git33-wave241-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this
  session): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git33-wave241-landing-1212.md` ->
  `grep: ... No such file or directory`, exit 2 (the file is the thing
  being built).
- Stand-down (done-when 0), measured this session:
  `git log --all --oneline -- studies/git33-wave241-landing-1212.md`
  -> 0 lines before the first write.
- Brief CHECK, freshness tool and full suite on the final state: see the
  READY section below (measured by the checker sub-agent and re-measured
  by this seat on the committed state; outputs pasted there verbatim).

## READY note (for row t_261213003940f65e71)

Branch: `burst/t_261213003940f65e71`. The study file
`studies/git33-wave241-landing-1212.md` is added on this branch (one file;
the harness `opencode.json` edit excluded, see FILES). Note text to post
on the hub after push, with the pushed tip sha from `git rev-parse HEAD`
(the predecessor form deferred its own sha the same way — lesson 3 above
names the cost, and this seat does not repeat it silently):
`READY burst/t_261213003940f65e71 <sha from git rev-parse HEAD>`.
Brief CHECK count, freshness output and full-suite last line are pasted
in the committed-state section of the final commit of this row.

## Committed-state re-verification (checker sub-agent, on add-commit)

Add-commit (measured from `git rev-parse HEAD` after the study commit;
immutable, the commit that added this file):
`4af641a2e8a14c00e1e385816d8f2e591709aac4` (1 file, 410 insertions).
This follow-up commit records the checker outputs below and states that
sha, so it is the row's tip, not the add-commit.

Checker sub-agent run on that committed state, verbatim:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git33-wave241-landing-1212.md` -> `35`, exit 0 (>= 5,
  Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git33-wave241-landing-1212.md` -> exit 0, no STALE line,
  `studies/git33-wave241-landing-1212.md: dated=13 oldest=2026-12-08
  reference=2026-12-13`.
- Full suite: `python3 -m pytest -q` -> last line verbatim
  `5093 passed, 4 skipped, 312 xfailed in 248.06s (0:04:08)`, exit 0.
  This row adds one markdown file and changes no code, no test and no
  module, so the suite is the baseline suite.
- `git status --short` on that state -> ` M opencode.json` only (the
  pre-existing harness edit, excluded per FILES); `git show --stat HEAD`
  -> `1 file changed, 410 insertions(+)`.
- Spot-verification: STUDY note ASKS/BEST/DATA/PLAN/DONE-10/10 present,
  evidence rows E1-E16 present, rank 1 = keep `at` in `notes_of`,
  sources S1-S7 present.

The follow-up commit touches only this markdown file, so the suite line
above still holds on its state; the brief CHECK and freshness outputs
were re-measured on the final committed state by this seat (see RESULT
line on the row).
