# git9 wave255 landing 1212: auditing my own fill21 row t_261213015145173538 (the wave247 study) — SEEN+READY 03:12:32Z, squash `aeb8f92` 03:28:24Z, done 03:32:43Z (READY->done 1211 s point = READY->squash 952 s + squash->done 259 s), position 17 of 23 in done order and valid READY rank 16 of 21, filed->done 6058 s with 80.0% pre-READY, squash==done order 23/23 on a -137 s span difference, refill filed 179 s after probe 2

Study date: 2026-12-13
Seat: git9 · Audited row: t_261213015145173538 (SL-GOAL study git9-wave247-landing-1212
[fill21], cycle247 replacement; its payload is `studies/git9-wave247-landing-1212.md`) ·
This (fill23) row: t_2612130342092809d4
Slug: `git9-wave255-landing-1212.md` · File: `studies/git9-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git9-wave247-landing-1212.md` (squash
`aeb8f92a41f5b7fb8fdb8c86720f74ef08460286`, 1 file +290 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git9-wave255-landing-1212.md` -> ABSENT before the first edit to
this file; the brief CHECK on the absent file ->
`grep ... studies/git9-wave255-landing-1212.md` exit 2, "No such file or
directory" — that is this row's red, before the file exists to turn it green.
`ls studies/*wave255-landing*` -> the 20 sibling wave255 studies, no git9 one.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements);
  burst_lander swept READY rows done 03:31:45Z-03:33:11Z on 2026-12-13, zeroing
  the 23 allocated seats; leader probes 2026-12-13T03:36:21Z and
  2026-12-13T03:39:10Z each OPEN=0, identical zero-set; scoped landed >=1167
  (cycle255); open >=50 and every-seat >=1 as the restore targets.
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`
  (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z, a wave256 study);
  the audited squash `aeb8f92` is an ancestor of HEAD (measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:14:26Z (`date -u`, read this session
  before the first edit to this file; the fleet study date stays 2026-12-13 per
  the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a
landed file in this clone (the audited payload's own READY stanza). **NIC** = not
in clone, named and never filled. **V** = validation of a B second against the D
filing instant of the same row (READY earlier than filing is impossible and is
excluded by name).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls`
exit 2; `tools/study_freshness_check.py` present), so this 5-part note ships
inside the row's only file, as in `studies/git9-wave247-landing-1212.md:41-45`.

- ASKS: audit my own just-landed row t_261213015145173538 (brief: SEEN+READY
  03:12:32Z, done 03:32:43Z [fill21]): its note chain claim/BURST -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git9-wave228` payload ->
  `git9-wave241` payload -> `git9-wave247` payload -> this file) instead of
  rebuilding it. What is new here: (a) the wave247 payload's READY stanza
  (`studies/git9-wave247-landing-1212.md:280-286`) punts both legs this audit
  needs — it names the branch but writes "sha to be recorded on the row note
  after the commit" and stamps no time at all, where its predecessor wave241
  stanza quoted a full builder sha (`9b5af81f...`, now fatal in this clone, E5);
  so the 1211 s point rests entirely on the brief tier; (b) git9's wave247
  subject sat inside the wave's only exact READY tie (01:26:09Z git9/git20) —
  in wave255 its READY 03:12:32Z is unique, so the tie caveat does not travel;
  (c) the relayed READY census is again not 23 clean values: git6 relays no
  READY second and git32 relays 02:27:17Z, 1515 s before its own filing, so
  the valid denominator is 21 (git9 validates: READY is 4847 s after filing);
  (d) git9's filed->READY leg (4847 s, 80.0% of filed->done) is far longer
  than its wave247 subject's 2799 s (71.9%) — the pre-READY share grew while
  READY->done stayed in the same narrow band.
- DATA: (a) brief clocks (B): subject SEEN+READY 03:12:32Z, done 03:32:43Z (no
  READY sha relayed on the git9 line; shas are relayed for git10 `b099be323ab1`
  and git32 `8051b83c575f`); 22 sibling allocations (20 further valid READYs,
  git6 done only, git32 invalid); sweep window 03:31:45Z-03:33:11Z; probes
  03:36:21Z/03:39:10Z OPEN=0; scoped landed >=1167 cycle255; (b) measured in
  this clone (M): subject squash `aeb8f92a41f5` (parent `087ed4d14ebc` git40,
  child `33bf11e2d14b` git6, committer 2026-12-12T22:28:24-05:00 =
  03:28:24Z, 1 file +290), blob `aceb60c82b99` at the squash == blob at HEAD,
  ancestor exit 0, exactly 1 `--all --grep` hit for the row, subject branch ref
  fatal, payload CHECK re-run 26 / dated 17 (E10); (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `notes_of` at :102,
  `superleader/land_gate.py:110` `decide()`.
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a
  tier per cell; (3) validate every relayed READY against its D filing before
  any cohort statistic; (4) wave255 table for the 23 allocated seats with
  squash stamps from git; (5) READY->squash / squash->done split and order
  comparisons on the valid set; (6) first-try bounded negative; (7) payload
  CHECK re-run; (8) sources; (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered,
  wave255 table (23 seats, git squash stamps), subject READY->done point
  1211 s split 952 s + 259 s, READY validation excluding git32 by name
  (denominator 21, git9 valid 16/21), drain order squash==done 23/23 and valid
  READY order 21/21, -137 s span difference, payload CHECK reproduced,
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill21 row t_261213015145173538 landed in the 03:31:45Z-03:33:11Z sweep at
03:32:43Z, carrying `studies/git9-wave247-landing-1212.md`. What note chain can
honestly be reconstructed for it, what is its READY->LANDED latency, was it
first-try, where does it sit in the wave255 drain, and what should the fleet do
first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4,
NIC) and measured at the artefact legs (E6-E8, P+M); READY->done is the point
1211 s because the brief relays the READY second (03:12:32Z) and it validates
against filing (E5/E11); the 1211 s splits into a 952 s lander queue
(READY->squash) and a 259 s hub flip (squash->done); first-try holds in the
bounded sense — exactly one commit names the row and no FIX is relayed for the
subject (E9); and the drain is FIFO by valid READY into a fixed sweep epoch:
squash order == done order 23/23, valid READY order preserved 21/21 once
git32's impossible READY is excluded by name (F2/F3). The largest leg is
pre-READY: 4847 s (80.0% of filed->done) whose internal split is NIC (F5).

## Evidence table — audited row t_261213015145173538

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:45Z (row-id digits `261213015145`); the wave247 payload header (`studies/git9-wave247-landing-1212.md:4-6`) states the same row id as its own (fill21) row | D + P | the row existed from that instant | when git9 claimed it |
| E2 | Brief allocation | the fill21 cycle247 replacement naming `studies/git9-wave247-landing-1212.md` as the audited payload (`studies/git9-wave247-landing-1212.md:8-9`); now the subject of this fill23 cycle255 allocation line (done 03:32:43Z, SEEN+READY 03:12:32Z, no sha relayed for git9) | P + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102`); this brief relays no seconds for these legs for git9 | any instant in this leg, or the split of the 4847 s pre-READY leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_261213015145173538`; the wave247 payload stanza (`studies/git9-wave247-landing-1212.md:280-286`) carries the branch and **no timestamp and no sha** ("sha to be recorded on the row note after the commit"); the READY second 2026-12-13T03:12:32Z is brief-relayed and validates: 4847 s after E1 filing (V) | P (stanza) + B (second) + M (code form) + V | a READY existed before the squash, naming this branch, at a second-precision instant | the builder tip's bytes: the subject branch ref is absent (`git rev-parse --verify` fatal exit 128) and no builder sha is quoted anywhere in the payload to re-resolve |
| E6 | Landed squash | `aeb8f92a41f5b7fb8fdb8c86720f74ef08460286`, parent `087ed4d14ebc33539bd967ae06b598d1d5c2af76` (git40), child `33bf11e2d14bb32462ab09c0e225ddc5b086d513` (git6, whose parent is `aeb8f92`), committer 2026-12-12T22:28:24-05:00 = 2026-12-13T03:28:24Z, 1 file +290 -0 (`studies/git9-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten; branch copy gone, E5) |
| E7 | LANDED note / done_at | at 2026-12-13T03:32:43Z (above the squash `aeb8f92`); squash->done lag = 259 s | B (+M for the sha) | the row left the seat at this instant; READY->done = 1211 s as a point value on named clocks | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `aceb60c82b99df4f49fecf5167372e37ffaa4d57` at `aeb8f92` == blob at HEAD for the wave247 file; `git log --all -- studies/git9-wave247-landing-1212.md` = the one squash; ancestor of HEAD exit 0 | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row (`git log --all --grep=t_261213015145173538` = 1 line); this brief relays no FIX for git9 (nor, by the same one-commit count measured on each sibling in peer wave255 studies, any allocated seat); the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`). Positive control: FIX cycles are relayed when present — the predecessor brief carried git23's full FIX chain in wave241 (`studies/git9-wave241-landing-1212.md:117` as quoted in the wave247 payload) | M + B | a bounded negative: zero FIX rounds in evidence for git9; first-try-in-evidence | a hub FIX note with no git trace (NIC) |
| E10 | Payload CHECK re-run | on the landed blob this session: brief CHECK `grep -cE` = 26 (wave247 payload claimed 26 at `studies/git9-wave247-landing-1212.md:276`); freshness `dated=17 oldest=2026-12-12 reference=2026-12-13` exit 0 (claimed 17 at :277) | M (re-run this session) | the payload's own numbers survive landing unchanged one cycle later | anything about the payload's content claims |
| E11 | Latencies | filing->READY 4847 s (80.0% of filed->done); READY->squash 952 s (78.6% of READY->done); squash->done 259 s; READY->done 1211 s (point, B+M, V-passed); filed->done 6058 s; filed->squash 5799 s | B + D + M + V | every leg is a point value on named clocks; 4847 + 1211 = 6058 exactly | the split of filed->READY into claim/mirror/work (NIC, E3) |

## Wave position — wave255 allocated seats (23 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B
`done_at` and SEEN+READY seconds from this brief (n/p for git6, invalid for
git32 — see note below), tier D filing from row-id digits. Lags and ages are
stdlib `datetime` arithmetic recomputed this run, never inherited. Rows are
ordered by done instant, which is also squash order (23/23, measured) and
follows one contiguous parent chain (`3eb76d1` git17 -> git10 -> ... -> git9
`aeb8f92` at position 17 -> git6 -> ... -> git46, with riders git1/git5
inserted, see F6). These 23 are the brief's allocated zeroed seats; the HEAD
log searched over 03:24:00Z-03:30:00Z on 2026-12-13 contains 25 commits —
these 23 plus git1 `34ddc681` (03:27:17Z) and git5 `d55de4eb` (03:29:21Z).

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git17 | `3eb76d1d51d2` | 03:25:37Z | 03:10:24Z | 03:31:45Z | 368 | 1281 |
| 2 | git10 | `edb311bf0cbd` | 03:25:54Z | 03:10:44Z | 03:31:48Z | 354 | 1264 |
| 3 | git50 | `637148c91854` | 03:26:03Z | 03:10:49Z | 03:31:51Z | 348 | 1262 |
| 4 | git47 | `60cdbf811bc9` | 03:26:34Z | 03:11:07Z | 03:31:55Z | 321 | 1248 |
| 5 | git33 | `96ff4f9a4a12` | 03:26:59Z | 03:11:22Z | 03:31:59Z | 300 | 1237 |
| 6 | git45 | `9d92690d139e` | 03:27:23Z | 03:11:33Z | 03:32:09Z | 286 | 1236 |
| 7 | git35 | `6d68496e24c3` | 03:27:33Z | 03:11:37Z | 03:32:12Z | 279 | 1235 |
| 8 | git12 | `2a6e468492c7` | 03:27:39Z | 03:11:39Z | 03:32:16Z | 277 | 1237 |
| 9 | git32 | `e54b0c127285` | 03:27:45Z | 02:27:17Z † | 03:32:24Z | 279 | 3907 † |
| 10 | git42 | `18d0a955b37e` | 03:27:52Z | 03:11:57Z | 03:32:26Z | 274 | 1229 |
| 11 | git19 | `888637865728` | 03:27:57Z | 03:12:10Z | 03:32:29Z | 272 | 1219 |
| 12 | git29 | `38e8a5b516e6` | 03:28:03Z | 03:12:17Z | 03:32:31Z | 268 | 1214 |
| 13 | git13 | `22c681c6838d` | 03:28:07Z | 03:12:21Z | 03:32:33Z | 266 | 1212 |
| 14 | git20 | `0dcf97b559be` | 03:28:11Z | 03:12:26Z | 03:32:35Z | 264 | 1209 |
| 15 | git16 | `ee25ab85e490` | 03:28:15Z | 03:12:29Z | 03:32:38Z | 263 | 1209 |
| 16 | git40 | `087ed4d14ebc` | 03:28:17Z | 03:12:30Z | 03:32:40Z | 263 | 1210 |
| 17 | git9 | `aeb8f92a41f5` | 03:28:24Z | 03:12:32Z | 03:32:43Z | 259 | 1211 |
| 18 | git6 | `33bf11e2d14b` | 03:28:35Z | n/p | 03:32:48Z | 253 | n/p |
| 19 | git27 | `121bf4472ae2` | 03:28:39Z | 03:12:36Z | 03:32:51Z | 252 | 1215 |
| 20 | git38 | `d006acb54c19` | 03:28:50Z | 03:12:37Z | 03:32:56Z | 246 | 1219 |
| 21 | git15 | `ca592ce56116` | 03:28:57Z | 03:12:41Z | 03:32:59Z | 242 | 1218 |
| 22 | git14 | `8cbbe92d14c4` | 03:29:07Z | 03:12:42Z | 03:33:02Z | 235 | 1220 |
| 23 | git46 | `d3a85a99818e` | 03:29:13Z | 03:12:49Z | 03:33:04Z | 231 | 1215 |

† git32 READY is **invalid and excluded from every READY statistic below** (V):
its D filing is 2026-12-13T02:52:32Z (`t_2612130252325b7b8f`), 1515 s *after*
the relayed READY 02:27:17Z — impossible. The same second and builder sha
`8051b83c575f` are named in `studies/git32-wave252-landing-1212.md:88,119-120`
as that seat's *prior* fill20b row's READY, so the fill23 relay for git32
reads as a stale copy of the prior row's leg, not this row's. No corrected
git32 READY second is invented here; its 3907 s is brief arithmetic on a
failed leg, printed only so the exclusion is auditable. The validation rule
itself is the one that payload states at
`studies/git32-wave252-landing-1212.md:151-153`.

Derived wave numbers (all stdlib, this run): allocated squash span **216 s**
(03:25:37Z-03:29:13Z), allocated done span **79 s** (03:31:45Z-03:33:04Z; the
brief sweep window is 86 s to 03:33:11Z), span difference **-137 s**; valid
READY span **145 s** over the 21 valid READYs (03:10:24Z-03:12:49Z). Lags fall
368 -> 231 s (endpoints, exactly the span difference) and are non-increasing
at every step except one: git12 277 s -> git32 279 s (+2 s). Squash order ==
done order 23/23 measured; valid READY order is preserved in squash/done
order 21/21 (git32 excluded by V, git6 n/p) — git9 is valid READY rank 16 of
21 and done position 17 of 23, with a unique READY second (no tie: neighbours
are git40 03:12:30Z before and git27 03:12:36Z after). Valid READY->done
ranges 1209 s (git20/git16) to 1281 s (git17); valid READY->squash ranges
910 s (git10) to 985 s (git14). Refill: last allocated done 03:33:04Z -> probe
1 03:36:21Z (197 s, OPEN=0) -> probe 2 03:39:10Z (169 s gap, OPEN=0; 366 s
after the last allocated done) -> this row filed 2026-12-13T03:42:09Z (D,
row-id digits `261213034209`) = 179 s after probe 2, 545 s after the last
allocated done, 566 s after the audited row's own done.

## Findings

**F1 — The subject's READY point comes from the brief, not the payload: the
wave247 stanza now punts both time and sha (E5/E11).** The stanza at
`studies/git9-wave247-landing-1212.md:280-286` names the branch, then defers
the sha ("to be recorded on the row note after the commit") and stamps no
time. Its predecessor wave241 stanza quoted a full builder sha
(`9b5af81f14d303c3ce48854e87e64ee1f2daf335`,
`studies/git9-wave241-landing-1212.md:297-304`) — itself fatal one cycle
later, but at least re-measurable as absent. The wave247 form leaves nothing
to re-measure: no sha to look up, no second in the landed file. The fill23
brief again relays a second-precision READY for git9 (03:12:32Z, no sha on
the git9 line), and it validates (4847 s after filing), so READY->done is
the point 1211 s (952 s + 259 s) — but a reader with only the landed payload
still cannot price or re-resolve the leg.

**F2 — Validate every relayed READY against filing before any cohort statistic
(V).** git32's relayed READY precedes its own filing by 1515 s and reuses its
prior row's second+sha (`8051b83c575f`). git9 is the control case: its relayed
READY validates cleanly (4847 s after filing), so its rank and legs stand.
Averaged in, git32 would stretch the valid READY->done range from 72 s
(1209-1281 s) to a false 2698 s (1209-3907 s). Excluded by name with git6
(n/p), the honest denominator for every READY series in this wave is 21, not
23 — and that denominator must travel with the number.

**F3 — READY->done prices the fixed sweep epoch and READY rank, not seat
speed.** Squash order equals done order 23/23 and follows valid READY order
21/21. Because every done lands in one 79 s allocated window while valid
READYs spread over only 145 s, valid READY->done is mostly (sweep epoch −
READY instant) and stays in a narrow 1209-1281 s band: git9's 1211 s at done
position 17/23 (valid READY rank 16/21, unique second — the 01:26:09Z tie
caveat from its wave247 subject does not recur here) is queue arithmetic,
not a seat-speed reading.

**F4 — The lag fall is exactly the span difference, with one +2 s uptick at
git32.** Done span 79 s minus squash span 216 s = -137 s, and endpoint lags
fall 368 -> 231 s = 137 s by construction. The sole rise is git12 277 s ->
git32 279 s, where the squash gap (6 s) is smaller than the done gap (8 s).
git9's 259 s lag sits on the strictly falling run between git40 (263 s) and
git6 (253 s) — a position in the plumbing, not a per-seat property. The
identical -137 s figure recurs from wave247 (198 s -> 61 s there); it is an
accounting identity of two spans, not evidence of a lander constant.

**F5 — Two different owners hide inside READY->done, the queue leg dominates,
and the largest leg is pre-READY and NIC-split.** READY->squash (lander
queue) is 952 s for git9 — 78.6% of its READY->done — against a 259 s
squash->done hub flip; quoting the 259 s tail as "the landing wait" would
understate READY->done 4.68x (1211/259). Valid READY->squash spans 910-985 s
wave-wide. Bigger still is filing->READY: 4847 s, 80.0% of filed->done
(6058 s), up from this seat's wave247 subject (2799 s, 71.9%). No claim,
BURST-404, BRIEF-MIRROR or AGENT-PULSE second is relayed for git9 in either
brief (E3), so that leg cannot be split into cohort-wait / mirror-wait /
work from evidence in this clone. (First-try, E9: exactly one commit names
the subject row and no FIX is relayed for it — bounded form only.)

**F6 — The payload's own CHECK block reproduces, the git segment carries
riders, and refill is 179 s (E10, wave table).** Re-running the landed
wave247 artefact's named commands on its landed blob: `grep -cE` = 26 =
claimed 26; freshness `dated=17 oldest=2026-12-12 reference=2026-12-13`
exit 0 = claimed 17. The 03:24:00Z-03:30:00Z HEAD window holds 25 commits:
the 23 allocated in one parent chain plus git1 `34ddc681` (03:27:17Z, parent
git33) and git5 `d55de4eb` (03:29:21Z, parent git46) — so a window census
and the brief's allocated census differ by 2 here. On refill: probe 2
(03:39:10Z, OPEN=0) -> this row filed (03:42:09Z, D) is 179 s, against this
seat's own predecessor refill of 170 s after probe 2 in wave247
(`studies/git9-wave247-landing-1212.md:121`) — same order of magnitude, with
the caveat that this file measures only its own row's filing instant.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule stop a stale/queue artefact being read as seat speed), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no invented
data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against the row-id filing decode (D) before any cohort use: a READY earlier than filing is impossible — exclude it by name, print the reason, and carry the smaller denominator (21, not 23, here). git32's 02:27:17Z precedes its filing by 1515 s and reuses its prior row's second+sha; including it falsifies the range by 2698 s. git9's own READY passes at +4847 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote drain order and the sweep epoch before any latency: valid READY rank (of the valid set), squash==done order (23/23 here), the -137 s span difference, and the fixed done window 03:31:45Z-03:33:04Z (allocated) — valid READY->done 1209-1281 s is then labelled sweep-position arithmetic, and git9's 1211 s at rank 16/21 reads as position, not speed.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **Write the builder sha and the READY second in the payload READY stanza before READY — never defer them to a row note: the wave247 stanza (`:280-286`) records neither, so this audit's 1211 s point and its tip re-resolution both rest on the brief tier alone; the wave241 form (full sha quoted) at least left a re-measurable pointer.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Split READY->done at the squash and state the pre-READY share beside it: report READY->squash (952 s here, lander queue) and squash->done (259 s, hub flip) separately, and name filed->READY (4847 s = 80.0%, split NIC) so the pooled number never poses as the whole life of the row.** | 5 | 4 | 4 | 5 | **18** |
| 5 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit names the subject (and each allocated sibling by the peer counts) and no FIX is relayed, with the hub-note qualifier stated; re-run the payload's CHECK block (26 / dated 17 here, reproduced) beside it.** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: validate the relayed READY second
against the D filing decode before computing any cohort latency, because one
recycled leg (git32's prior-row 02:27:17Z + `8051b83c575f`, 1515 s before its
own filing) silently poisons every mean, range and rank it joins — the
exclusion costs one subtraction the brief generator already has the inputs
for, and git9's clean +4847 s pass is the same subtraction on the happy path.**
Rule 2 lands next: it stops the valid 1209-1281 s band (git9: 1211 s) being
read as seat speed. Rule 3 is this seat's own recurring gap — the wave247
stanza deferred both the sha and (by omission) the second, and rules the
fleet quoted in wave247 rule 3 are now three successors old still open in
payload tier. Rule 4 assigns the 952 s queue leg, the 259 s flip leg and the
4847 s pre-READY leg to their different owners. Rule 5 keeps "first-try"
honest at git tier.

First executable step (rule 1, as its own builder row — no code in this study
row): in the allocation/brief generator, compare each relayed `SEEN+READY`
second to the row-id filing decode; on failure print the row with
`READY INVALID (precedes filing by N s)` and a corrected relay or explicit
NIC (the git6 shape), never the stale second. Check: the brief CHECK, the
freshness tool and `python3 -m pytest -q` green on that row, plus a fixture
row whose READY precedes filing. No new cap: a validation and a label, not a
limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_2612130342092809d4): sweep done 03:31:45Z-03:33:11Z, subject git9 SEEN+READY 03:12:32Z done 03:32:43Z (no sha relayed for git9; shas relayed for git10 `b099be323ab1`, git32 `8051b83c575f`), sibling allocations with SEEN+READY/done seconds (git6 done only), probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1-F3, F6 |
| S2 | git replay this session at HEAD `aa0879d1`: 23 allocated squashes 03:25:37Z-03:29:13Z in one parent chain with git1/git5 riders (subject `aeb8f92a`, parent `087ed4d1` git40, child `33bf11e2` git6, committer 03:28:24Z, 1 file +290), blob `aceb60c82b99` == HEAD blob, ancestor exit 0, subject branch fatal, exactly 1 commit names the subject row; HEAD log 03:24:00Z-03:30:00Z contains 25 commits | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F3-F6 |
| S3 | method: the audited row's own landed payload — `studies/git9-wave247-landing-1212.md` (squash `aeb8f92`, 2026-12-13): READY stanza lines 280-286 (branch, sha deferred to row note, no timestamp), its 1094 s subject leg and its ranked rule 3; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F6 |
| S4 | method: the seat chain before it — `studies/git9-wave241-landing-1212.md` (2026-12-13, landed `ba3552b`): READY stanza lines 297-304 quoting full builder sha `9b5af81f...`; and `studies/git9-wave228-landing-1212.md` (2026-12-13, landed `65f62a8`), the payload the wave241 row audited | 2026-12-13 | method (2y) | chain form; F1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` `:102`, SEEN `:537` / READY `:538` writers on green pytest only | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S7 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; refill filing instants; V (F2) |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |
| S9 | method: the validation precedent and the stale-leg identity — `studies/git32-wave252-landing-1212.md` (2026-12-13, landed `e54b0c1`): validates B READY against D filing at lines 151-153, names prior-row READY 02:27:17Z + sha `8051b83c575f` at lines 88, 119-120 | 2026-12-13 | method (2y) | F2; rule 1 |

Dated tally: S1-S9 = 9 dated sources, every tool source inside the 60-day
threshold at the 2026-12-13 reference date; interval, ordering, span and
share arithmetic over the labelled clocks is proven math (stdlib `datetime`,
2026-12-13), flagged here and excluded from that count. Hub claim/SEEN note
texts are n/p wherever graded above; no number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's
  n/p cells can be filled and the 4847 s pre-READY leg split; F1-F6 do not
  depend on them.
- If the brief's `SEEN+READY 03:12:32Z` instant is a todo-snapshot time
  rather than the hub READY note instant, E11's READY legs shift by the
  snapshot gap; the 1211 s point would become a bracket and F1's "brief tier
  saves the point" grade would soften — the M legs (squash, blob, order) do
  not move. This matters more here than for peers whose payload stanzas at
  least quote a builder sha: the wave247 stanza quotes neither (F1).
- If git32's true READY second for its fill15 row is later relayed and
  validates (after its 02:52:32Z filing), F2's exclusion of that one leg is
  replaced by the corrected value and the valid denominator becomes 22; the
  stale-copy reading would need re-examination against the corrected relay.
- If the builder commit for the audited row is recovered from a runner
  reflog or origin, E5's n/p tip leg can be re-measured for squash
  equivalence; nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found,
  it would appear as a second commit naming that row id — E9's one-commit
  count for the subject would be refuted and F5 would weaken.
- The 23 wave255 rows are the brief's allocated zeroed seats; the claim that
  the 03:24:00Z-03:30:00Z HEAD window carries exactly two riders is a
  searched-window claim (2026-12-13, this session), not a whole-day census:
  commits outside that window could widen spans on a fuller recount, and
  F4's -137 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at
  a later freeze supersedes the B cells and every derived value is then
  recomputed.
- This file audits one study row, not code behaviour: if a later audit lands
  a second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave255-landing-1212.md`
  -> **34** (>= 5 required, Done-when 1; measured this session on the written
  file).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave255-landing-1212.md`
  -> exit 0, no STALE line, dated=19 (measured this session).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 26
  = claimed 26; freshness `dated=17 oldest=2026-12-12 reference=2026-12-13` =
  claimed 17 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 4847/952/259/1211/6058 s
  and 80.0% / 20.0% shares; git32 validation failure -1515 s (READY before
  filing); allocated squash span 216 s; allocated done span 79 s; span
  difference -137 s; valid READY span 145 s over 21 valid READYs; lags
  368->231 s with the sole +2 s uptick at git32; valid READY->done
  1209-1281 s; valid READY->squash 910-985 s; squash==done order 23/23, valid
  READY order preserved 21/21; git9 valid READY rank 16/21, done position
  17/23; refill 197 s/169 s/179 s. All match the tables above.
- Identity probes (M): subject branch ref absent (`git rev-parse --verify`
  exit 128); exactly 1 commit names the subject row across all refs; all 23
  wave255 squashes ancestors of HEAD; HEAD log window 03:24:00Z-03:30:00Z on
  2026-12-13 contains the 23 allocated squashes plus git1/git5 riders.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line
  (checker-run this session).

## READY

READY: branch `burst/t_2612130342092809d4`; sha to be recorded on the row note
after the commit that adds this file alone (one file added; pre-existing
`opencode.json` harness edit left uncommitted and unstaged, transient
`GATES.md` removed before commit). CHECK output: brief CHECK
**34** >= 5 required; freshness exit 0 (measured this session); full suite
last line carried on the RESULT line, per Done-when 3.

## FILES

- studies/git9-wave255-landing-1212.md (new; the only file this row adds).
