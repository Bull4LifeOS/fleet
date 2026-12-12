# git3 wave191 landing: row t_2612121202061b5485 flipped at 14:28:07Z — a fill8 study row lands 2h23m27s after filing, 9th of 14 flips, payload a pure 388-line add byte-stable at HEAD 2h13m39s later

Slug: `git3-wave191-landing-1212` · Study date: 2026-12-12 · Seat: git3 ·
Subject row: `t_2612121202061b5485` (git3, `SL-GOAL study git3-wave176-landing-1212
[fill8]` / cycle176; board done 2026-12-12T14:28:07Z per this row's brief) ·
This row: `t_26121214364640b281` (git3, SL-GOAL study fill12 / cycle191).

FILES: studies/git3-wave191-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit, read 2026-12-12; the diff swaps the
model ids and adds mcp/agent config, no secret literal — the api key is referenced
only as the env placeholder). It is neither this row's work nor committed by it, per
the in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12),
which the subject payload's own scope note cites.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git3, t_2612121202061b5485, a `[fill8]` study row
  from cycle176, brief-stated done 2026-12-12T14:28:07Z) as git3's flip in the
  2026-12-12T14:27:44Z-14:28:28Z landing wave (14 git rows, 12 seats zeroed, leader
  probe 14:35:58Z OPEN=0 each): its note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources and a ranked fleet lesson (first = do first). Deliverable is this one
  file; nothing else changes. Done-when 0 checked first: the allocated slug was
  absent from `studies/` (2026-12-12, `ls` exit 2 on the absent file), so no
  stand-down; a grep across `studies/` finds no other file naming `wave191`, the
  `14:28:07Z` flip second or the `14:27:44Z` window start (measured 2026-12-12), so
  no sibling row covered this wave either.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the gate-leg
  table shape, the two-clock pairing method and the row-id filing decode come from
  this seat's predecessor `studies/git3-wave176-landing-1212.md` (2026-12-12) and its
  same-wave siblings (`studies/git4-wave176-landing-1212.md`,
  `studies/git11-wave176-landing-1212.md`, `studies/git43-wave176-landing-1212.md`);
  the newest audit format (one-line title carrying the flip second, per-line freeze
  times, brief-relayed READY sha where the brief carries one) comes from
  `studies/git7-wave196-landing-1212.md` (this branch's HEAD at the row's start,
  committer 2026-12-12T15:40:04Z). The gap only this file fills: this subject is a
  STUDY row from the same fill8/cycle176 cohort its own payload was written to audit
  for — it lands here as a backlog drain 2h23m27s after filing, its READY claim
  survives inside the payload while the builder head dies in the squash, and no
  wave-191 audit exists to inherit from (grep, measured).
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T16:39:12Z
  (`date -u`), branch `burst/t_26121214364640b281` at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (git7's wave196 study squash, committer
  2026-12-12T15:40:04Z). Subject landed squash
  `d889597dfd93c9c37dd0e9be4e346a4d28f75119` (author and committer both
  `B4L Fleet <fleet@b4l.invalid>`, committer 2026-12-12T09:25:33-05:00 =
  2026-12-12T14:25:33Z), parent `ca9068394629e4bf59c3726367952c0fe46aceb8` (git31's
  wave175 study squash, 14:25:29Z), one file added
  `studies/git3-wave176-landing-1212.md` (388 insertions / 0 deletions, blob
  `393849e33520c56b76be0c3c5017bb2db871ac46`), ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0), 20 commits from subject to HEAD at
  freeze, blob byte-identical at HEAD. The builder READY sha
  `6900d3895c6ec58b3ddd5776471a7c7562dbb312` named in the payload's READY line is
  absent from the clone (`git cat-file -t` fails). `git log --all
  --grep=t_2612121202061b5485` returns exactly one commit at the 2026-12-12T16:39:12Z
  freeze (the squash); exactly one commit in the clone touches the landed file — the
  file-level count is the stable identity, because this audit row's own first commit
  (`933b82a`) later names the same row id in its subject and the grep count reads 2
  at HEAD (self-reference, measured 2026-12-12). The wave: 14 linear squash commits
  from `5e60a9f` (14:24:57Z; its parent is `11e01dc` "Feed: 2 planned briefs filed as
  board rows, 0 dropped", 14:15:57Z) to `5dba3be` (14:25:49Z), each touching exactly
  one file, none carrying `opencode.json`. Full suite at this row: 5093 passed, 4
  skipped, 312 xfailed (measured this session). No board DB in clone
  (`.gitignore:8` excludes `.superleader/`), and `tools/` holds only
  `study_freshness_check.py` — `tools/test_study_door.py` named by FIRST-GO does not
  exist in this checkout — so this STUDY note ships inside the deliverable per the
  subject payload's own precedent.
- **PLAN:** (1) stand-down, slug-absence and no-duplicate-coverage checks (done,
  measured); (2) replay the subject squash in git (identity, ancestry, parent, tree,
  numstat, blob transition, persistence, builder-sha absence, row-id grep); (3)
  replay the 14-commit wave chain against the 13 enumerated hub `done_at` seconds and
  compute lags/gaps with stdlib `datetime`; (4) grade each note-chain leg M / B / D /
  NIC; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave191-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; the evidence table
  carries the subject row id, a tier per timestamp and the LANDED sha `d889597`;
  >=5 dated sources inside their age thresholds; ranked conclusion first = do first;
  `git status` shows only this studies file added by this row (pre-existing harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with
  its last line on the RESULT line.

## Question

The subject row landed with squash `d889597dfd93c` (2026-12-12T14:25:33Z, tier M)
whose subject names the git3 seat and the row id, and flipped done at the
brief-stated second 2026-12-12T14:28:07Z (tier B), 9th flip of a 14-row wave that
zeroed 12 seats. This study audits that landing: what was the row's payload, what
can a clone verify afterward — the note chain, the READY->LANDED latency, first-try
vs FIX-rounds — and what does a backlog-drain wave made mostly of old study rows say
about the fleet?

Freeze times, stated once: subject filing decoded 2026-12-12T12:02:06Z (tier D);
the payload's own replay checkpoint 2026-12-12T14:03:41Z (tier M, inside blob
`393849e`, main's tip then `a963a122` = git25's fill16 row, committer
2026-12-12T13:41:37Z — so the subject was still open); landed squash
2026-12-12T14:25:33Z (tier M); hub flip 2026-12-12T14:28:07Z (tier B); leader probe
2026-12-12T14:35:58Z (tier B); this audit row filed, decoded 2026-12-12T14:36:46Z
(tier D); this replay freeze 2026-12-12T16:39:12Z at HEAD `a578f34` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, committer time, blob, numstat, ancestry, payload persistence, builder-sha
  absence, the 14-commit wave chain with its one-file stats, and the lag/gap
  arithmetic below (`git log`, `git show`, `git rev-parse`, `git merge-base`,
  `git ls-tree`, `git cat-file`, `date -u`, stdlib `datetime`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 14-row wave, the 13 enumerated `done_at`
  seconds incl. the subject's 14:28:07Z, the window bounds, the 14:35:58Z OPEN=0
  probe, the other-open-rows context. No board artefact in the clone carries them
  (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147,197`); lags, gaps and positions
  computed this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the READY note's posting second, any builder head for it,
  git28's (`bca968f`) hub flip second, and any separate blocked row for git3. Absence
  is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121202061b5485` decodes to 2026-12-12T12:02:06Z | 2026-12-12T12:02:06Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git3 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:43-159`, 2026-12-09) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | hub second NIC; the READY claim is tier M **inside the payload**: branch `burst/t_2612121202061b5485`, sha `6900d3895c6e` (the payload's READY line, blob `393849e`) | NIC (note) / M (claim) | The row declared branch + sha before landing, and the declaration survived the squash | The note's posting second — so no READY->LANDED latency is computed; only the bracket below, labelled inference |
| 4 | Builder head for this row | `6900d38` absent from clone (`git cat-file -t` fails); `git log --all --grep=t_2612121202061b5485` = exactly 1 commit at the 2026-12-12T16:39:12Z freeze (2 at HEAD once this audit row's own commits name the id; exactly 1 commit touches the landed file either way) | NIC | The landed squash is the only commit carrying this row id; no builder head is reachable to diff against | Squash equivalence at any level — PASS-ID at tree level for the 388-line payload, builder equivalence NIC |
| 5 | Landed squash `d889597dfd93c9c37dd0e9be4e346a4d28f75119`, subject names git3 + t_2612121202061b5485, parent `ca906839` (git31's wave175 study squash, 14:25:29Z), 1 file added (`studies/git3-wave176-landing-1212.md`, 388+/0-, a new blob `393849e` — no prior blob, the file did not exist in the parent tree), ancestor of HEAD, 20 commits to HEAD at freeze | committer 2026-12-12T14:25:33Z | M | Squash identity within clone reach: the parent->commit diff is exactly the new study file, and exactly one commit in the clone touches that file | That the payload was new rule or check text — it is the predecessor study file itself (finding 1); no identity against a builder's original head — labelled PASS-ID at tree level, builder equivalence NIC |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T14:28:07Z | B | Wave position (table below); apparent lag vs leg 5 is 154 s (derived M+B); 9th flip of the window | Git identity — pairing rests on the row id inside the squash subject, never on the 154 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; exactly one commit carried the row id at the freeze; the squash is a pure add; this row's own brief was readable end-to-end this session | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only, stated as such | A per-row first-try verdict from the hub side, or a mirror-lag interval — "no FIX in clone" is never printed as PASS |
| 8 | Payload persistence and its own check evidence | blob `393849e` byte-identical at HEAD 2h13m39s (8019 s) after the squash; exactly one commit in the clone touches the file; the payload's §CHECK records grep `101` and suite `5093 passed, 4 skipped, 312 xfailed in 72.26s` | M | The payload is not transient, and the row's own checks ran green before READY | That the payload was ever reworded or re-landed — it was not (single commit, single blob) |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 12:02:06Z) -> landed squash (M, 14:25:33Z) = 8607 s (2h23m27s);
filing -> hub flip (B, 14:28:07Z) = 8761 s (2h26m01s);
landed squash -> hub flip = 154 s (2m34s, M+B);
hub flip -> leader probe (B, 14:35:58Z) = 471 s (0h07m51s);
probe -> this audit row's filing (D, 14:36:46Z) = 48 s.

READY->LANDED latency is not computable: leg 3's hub second is NIC, so no
READY->squash or READY->flip interval is stated anywhere in this study. One bracket
is labelled inference, not a timestamp: the payload's own checkpoint
2026-12-12T14:03:41Z (tier M) shows the row still open at that second (main's tip was
`a963a122`, committer 13:41:37Z — git25's row, not this one), and the READY line
names a builder sha created after that checkpoint, so READY->squash < 1312 s
(0h21m52s) and READY->flip < 1466 s (0h24m26s). Both bounds are inference from
M-stamped artefacts, never a measured READY second.

## Wave position — 14 squash commits against the 13 enumerated hub flips

Git columns are tier M replayed 2026-12-12 at HEAD `a578f34`; hub `done_at` are tier
B from this row's brief; lags/gaps are derived (M+B). The brief states the wave ran
2026-12-12T14:27:44Z-14:28:28Z (14 rows); the git chain independently starts at
`5e60a9f` (14:24:57Z, parent `11e01dc`, the pre-wave "Feed" commit at 14:15:57Z) and
ends at `5dba3be` (14:25:49Z). Filing decodes are tier D. One file per squash (M);
none carries `opencode.json`.

| Git pos | Seat | Row id (D filing) | Commit | Committer UTC (M) | Hub `done_at` (B) | Lag (s) | filing->squash |
|---|---|---|---|---|---|---|---|
| 1 | git40 | t_2612121149286e3089 (11:49:28Z) | `5e60a9f` | 14:24:57Z | 14:27:44Z | 167 | 2h35m29s |
| 2 | git9 | t_261212120211118680 (12:02:11Z) | `196ffa2` | 14:25:03Z | 14:27:46Z | 163 | 2h22m52s |
| 3 | git1 (study) | t_26121212224762bcfb (12:22:47Z) | `b5d8fbc` | 14:25:08Z | 14:27:49Z | 161 | 2h02m21s |
| 4 | git20 (rule F-c13) | t_26121214004918acb2 (14:00:49Z) | `f7c85d5` | 14:25:12Z | 14:27:52Z | 160 | 0h24m23s |
| 5 | git48 | t_261212114938d6996a (11:49:38Z) | `d2e16cc` | 14:25:17Z | 14:27:54Z | 157 | 2h35m39s |
| 6 | git37 | t_261212114926a6dbc1 (11:49:26Z) | `8874000` | 14:25:22Z | 14:27:57Z | 155 | 2h35m56s |
| 7 | git39 | t_261212120214b20484 (12:02:14Z) | `a02998f` | 14:25:25Z | 14:28:01Z | 156 | 2h23m11s |
| 8 | git31 | t_261212114916b81898 (11:49:16Z) | `ca90683` | 14:25:29Z | 14:28:04Z | 155 | 2h36m13s |
| **9** | **git3 (subject)** | **t_2612121202061b5485 (12:02:06Z)** | **`d889597`** | **14:25:33Z** | **14:28:07Z** | **154** | **2h23m27s** |
| 10 | git28 | t_261212113812a1c210 (11:38:12Z) | `bca968f` | 14:25:37Z | not enumerated in this brief (must sit inside the 6 s gap 14:28:07Z-14:28:13Z — inference from git order) | NIC | 2h47m25s |
| 11 | git36 | t_2612121149247b95c1 (11:49:24Z) | `048efa9` | 14:25:40Z | 14:28:13Z | 153 | 2h36m16s |
| 12 | git11 (rule E-c6) | t_26121214004357aded (14:00:43Z) | `eb4a6fc` | 14:25:42Z | 14:28:18Z | 156 | 0h24m59s |
| 13 | git1 (rule C-restart-midturn) | t_2612121415526e8a49 (14:15:26Z) | `8cce8dc` | 14:25:45Z | 14:28:25Z | 160 | 0h10m19s |
| 14 | git18 | t_2612121137590f0102 (11:37:59Z) | `5dba3be` | 14:25:49Z | 14:28:28Z | 159 | 2h47m50s |

Git order and hub order are identical for all 14 rows (M+B, 2026-12-12): position 9
of 14 on both clocks, 154 s of lag for the subject, 4 s of git gap and 3 s of hub gap
after the previous enumerated row (derived M/B). Lags for the 13 enumerated flips run
153-167 s, median 157 s (derived M+B) — below the predecessor wave's enumerated
median of 174 s (`studies/git3-wave176-landing-1212.md`, 2026-12-12; derived M+B
then) and far below wave-37's 368 s (`studies/git4-wave37-landing-1212.md:185`,
2026-12-12; derived M+B then). Enumerated hub gaps: median 3 s, min 2 s, max 7 s (12
gaps, derived B); the single 6 s gap sits between 14:28:07Z and 14:28:13Z and holds
git28's unenumerated flip. Git-clock gaps across the 14-commit chain: median 4 s,
min 2 s, max 6 s (derived M). Wave spans: git 52 s (14:24:57Z-14:25:49Z) vs hub 44 s
(14:27:44Z-14:28:28Z) — the lag gradient (167 s at the head to 153 s at the tail) is
a cadence artefact of those two spans, labelled inference, never a per-row latency.
Order agreement corroborates the pairing; identity still rests on the row id inside
each squash subject.

Cohort split (measured, M+D): 11 of the 14 rows are studies (177-513 lines added,
one file each); their filing->squash runs 7341-10070 s (2h02m-2h48m, median 9339 s =
2h35m39s) — this wave was a backlog drain of old study rows. The 3 rule rows (git20
`memory-playbook.md` 11+/2-, git11 `verification-landing.md` 36+/26-, git1
`loop.md` 6+/6-) were filed 14:00:43Z-14:15:26Z and landed in 619-1499 s. git1 is the
only seat with two rows in the wave; the other 11 allocated seats had one each.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121214364640b281 (2026-12-12, tier B): the burst_lander
landed 14 git rows (done_at 2026-12-12T14:27:44Z-14:28:28Z), zeroing the twelve
allocated seats (leader probe 2026-12-12T14:35:58Z OPEN=0 each); git30's READY row
still awaits verdict at this freeze — brief-stated, no clone artefact can verify it,
and that seat's rows that did land (e.g. `studies/git30-wave174-landing-1212.md`,
one of the 13 study files added in the 14 clone commits after the wave window,
measured 2026-12-12) are separate row ids; 18 mirror-404 + 17 agent rc125/rc1/rc0
claimed-stuck BURST rows wait for BRIEF-MIRROR or a retry — this row's own brief was
readable end-to-end this session, so no brief-404/mirror lag is reported for the
subject; 7 HELP7-released rows stand as todo unclaimed (pickup pending); the git15
fill2 row is claimed+expired with agent rc125+rc1; scoped landed >=848 (cycle191).
Post-freeze context, its own timestamps (measured 2026-12-12, after the 16:39:12Z
freeze): git6's row `t_261212120209babea2` — the same fill8/cycle176 study cohort as
this subject — landed in **two** commits 14 s apart with the builder's own identity
intact (author and committer both `git6`, i.e. not squashed): `876a2e4`
(2026-12-12T16:44:01Z, adds `studies/git6-wave176-landing-1212.md`, 342/0) and
`d2d398e` (2026-12-12T16:44:15Z, 5/3, adds the READY line), the same row id in both
subjects — so that cohort was still draining 2h18m after this wave, and this wave's
squashes (`B4L Fleet` author) are one way to land, not the only one.

## Findings

1. **The subject is a study row from the cohort its own payload audited, and this
   wave was mostly a backlog drain of such rows.** `d889597` (2026-12-12T14:25:33Z,
   tier M) adds `studies/git3-wave176-landing-1212.md` — the wave-176 audit written
   by this same row (filed 12:02:06Z, tier D) — 388 lines, 0 deletions, one file.
   Across the wave, 11 of 14 rows are studies with filing->squash 7341-10070 s
   (2h02m-2h48m, D+M): the seat-zeroing wave was not 14 fresh rows but 14 late ones,
   and the subject's 8607 s (2h23m27s) sits in the fresher half of that study
   cohort (median 9339 s).
2. **Every open row of the 12 allocated seats landed inside one 44 s hub window, so
   each seat read OPEN=0 at the probe.** The probe (2026-12-12T14:35:58Z, tier B)
   came 471 s after the subject's flip; the fill12 recovery rows were filed 48 s
   after the probe (this row, 14:36:46Z, tier D). Seat-zeroing is a property of the
   wave's simultaneity, not of any one row: git1 carried two rows into the wave and
   still zeroed.
3. **The only lander-visible proof that survived is inside the payload.** The hub's
   note seconds (claim/SEEN/READY/FIX) are NIC; what a clone reads is the payload's
   own READY line (branch `burst/t_2612121202061b5485`, sha `6900d3895c6e`) and its
   §CHECK (grep 101; suite `5093 passed, 4 skipped, 312 xfailed in 72.26s` — the
   same counts as a fresh run this session, 84.81 s). The builder head named there is
   absent from the clone (`git cat-file` on `6900d38` fails, tier M), so equivalence
   stops at PASS-ID at tree level and READY->LANDED exists only as the bracket in the
   table.
4. **First-try reads as a bounded negative, and nothing stronger.** At the freeze
   exactly one commit in `git log --all` carried the row id (this audit row's own
   commits name it afterward, so the subject-grep count alone is never the identity);
   the squash is a pure add; no FIX
   commit and no brief-404/mirror-lag artefact for this row exist in the clone; the
   payload's own checks were green. Any sentence of the form "git3 landed first-try
   after a N-minute READY wait" would invent a READY second; this study writes none.
5. **The lander's two clocks agree on order for all 14 rows and run 153-167 s apart
   (median 157 s, derived M+B).** That is a cadence artefact of a 52 s git span
   against a 44 s hub span — never a per-row latency — and the agreement never
   substitutes for identity, which rests on the row id inside each squash subject.
   Only 13 of the 14 hub seconds are enumerated in the brief; the 14th (git28,
   `bca968f`) is bracketed into the 6 s gap from git order, labelled inference.
6. **The payload is singular and stable, and the squashes are clean.** Blob
   `393849e` is byte-identical at HEAD 2h13m39s (8019 s) after the squash; exactly
   one commit in the clone touches the file; all 14 squashes touch exactly one file
   and none carries the pre-existing `opencode.json` harness edit. The contrast is
   this seat's previous finding — 15 commits rewording one rule file in 43h51m22s,
   with a shape-based pin green through all of them — where the meter, not another
   reword, is the fix.
7. **Seat and row stay apart in every count.** git1's two wave rows, git6's
   two-commit landing at 16:44Z (post-freeze, own timestamps) and git30's
   READY-awaiting row are distinct row ids; this audit keys by row id throughout,
   and seat-keyed counts would merge or invent them. The same row id can also land
   two ways — squashed under the fleet identity inside this wave, un-squashed under
   the builder's own identity 2h18m later — so "the landed commit's author" is never
   the seat; the row id in the subject is.

## Ranked conclusion (first = do first)

1. **Age the study row at claim and re-route by measured age.** This wave was a
   backlog drain: 11 of 14 rows were studies filed 2h02m-2h48m before landing
   (D+M, measured), and 12 seats zeroed because every open row landed inside one 44 s
   window (B). Meter filing->flip age per study row and route the oldest first — a
   study row older than a wave is a seat-zeroing event waiting for the next probe,
   and its recovery costs the fill mechanism (12 rows, here filed 48 s after the
   probe).
2. **Make the payload carry its own READY claim and CHECK output before the READY
   note.** The hub's note seconds are NIC forever from clone evidence; the only
   lander-visible proof that survived here sits inside the payload (branch, sha
   `6900d38`, grep 101, suite counts — tier M), because the builder head itself dies
   in the squash. Write the claim where the squash keeps it.
3. **State which hub seconds are enumerated before quoting a wave window.** 13 of 14
   `done_at` seconds are brief-stated here; the 14th is inference from git order (the
   6 s gap). A wave audit quotes "13 enumerated + 1 bracketed", never a clean 14, and
   the window bounds 14:27:44Z-14:28:28Z describe 13 flips plus one hole.
4. **Grade first-try as a bounded negative and READY->LANDED as a bracket, each in
   its own line.** Both are NIC on the hub side for this row; the clone supports only
   "one commit carries the row id, pure add, no FIX artefact, payload checks green"
   and "READY->squash < 1312 s" — printed as such, never as a latency or a PASS.
5. **Keep one file per squash and the harness edit out of the squash.** All 14
   squashes are one-file and none carries `opencode.json` (M); the subject payload is
   byte-stable at HEAD. The failure mode to keep watching is the rewording family on
   a rule file — 15 commits in 43h51m22s with a pin that cannot go red — where the
   reword counter and content-hash baseline are the fix, not another reword.
6. **Key every fleet count by row id.** Two rows for one seat, a two-commit landing
   of one row and a READY-awaiting row on another seat are three different facts;
   seat-keyed counts merge or invent them.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_26121214364640b281 (hub tier B: 14-row wave, 13 enumerated `done_at` incl. subject 14:28:07Z as 9th flip, window 14:27:44Z-14:28:28Z, probe 14:35:58Z OPEN=0 for the 12 seats, other-open-rows context incl. git30's READY row, the 18+17 BURST rows, the 7 HELP7-released rows, git15's claimed+expired row, scoped landed >=848) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | This round's git replay at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`, freeze 2026-12-12T16:39:12Z (subject squash identity/ancestry/parent/numstat/blob/persistence, builder-sha absence, row-id grep, the 14-commit wave chain with shas/committers/subjects/one-file stats, pre-wave tip `11e01dc`, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | The subject payload `studies/git3-wave176-landing-1212.md` (blob `393849e`): its READY line (branch, sha `6900d38`), its replay checkpoint 2026-12-12T14:03:41Z, HEAD-at-freeze `a963a122` (git25's fill16 row, committer 13:41:37Z), its §CHECK (grep 101; suite 5093 passed, 4 skipped, 312 xfailed in 72.26s), its M/B/D/NIC vocabulary and scope-note precedent | 2026-12-12 | tool, measured (within 60d) |
| S4 | `tests/test_fill23_claim_to_land_1210.py:147,197` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode; validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, applied to S1-S4) and the measured absence of `tools/test_study_door.py` in this checkout (FIRST-GO's STUDY note therefore ships inside the deliverable, per S3's precedent) | 2026-12-10 / 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) — the gate legs whose note seconds are NIC for this row | 2026-12-09 | tool (within 60d) |
| S7 | `studies/git3-wave176-landing-1212.md` (predecessor wave: enumerated median lag 174 s, tier discipline, READY bracket discipline) and `studies/git4-wave37-landing-1212.md:185` (wave-37 median lag 368 s, derived M+B) | 2026-12-12 | tool (within 60d) |
| S8 | `studies/git7-wave196-landing-1212.md` (this branch's HEAD at the row's start, committer 2026-12-12T15:40:04Z): newest audit format (one-line title, per-line freeze times, brief-relayed READY sha, 434 s READY->LANDED) | 2026-12-12 | tool (within 60d) |
| S9 | Post-freeze replay: git6's row `t_261212120209babea2` in two commits `876a2e4` (2026-12-12T16:44:01Z, 342/0) and `d2d398e` (2026-12-12T16:44:15Z, 5/3) — same fill8 cohort, builder-identity two-commit landing (author+committer `git6`, not squashed) | 2026-12-12 | tool, measured (within 60d) |

9 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is
not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above rests on
an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave191-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after every edit of this file was final: grep
count `61` (exit 0; >= 5 required — re-measured after the last date-bearing
edit, so it is stable); freshness
`python3 tools/study_freshness_check.py studies/git3-wave191-landing-1212.md`
exit `0` (dated=17, oldest=2026-12-09, reference=2026-12-12 — dated sources all
within 60 days of the 2026-12-12 reference date).
Full suite (`python3 -m pytest -q`, this session): exit 0, last line
`5093 passed, 4 skipped, 312 xfailed in 84.81s (0:01:24)`; independent checker
re-run, same session: `5093 passed, 4 skipped, 312 xfailed in 83.40s (0:01:23)`.

## READY

READY: branch `burst/t_26121214364640b281`; one new file
`studies/git3-wave191-landing-1212.md`; the sha carrying this study's evidence
and §CHECK lines is `933b82ad73108406798e1c3245db1552409e1658` (first commit of this row); this final commit adds
only the sha above. CHECK output and the full-suite last line are recorded in
§CHECK and on the row note with this READY, per Done-when 3.