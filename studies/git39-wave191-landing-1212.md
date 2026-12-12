# Wave-191 landing at 14:28:01Z: git39 SL-GOAL fill12 study — 7th of 14, the READY line commits but its sha does not survive the squash

Slug: `git39-wave191-landing-1212` · Date: 2026-12-12 · Seat: git39 · Row: t_261212143700247367 (this study) · Subject row: t_261212120214b20484

FILES: studies/git39-wave191-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, re-read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12) and the same
scope note in `studies/git39-wave176-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git39, SL-GOAL fill8, payload
  `studies/git39-wave176-landing-1212.md`, row t_261212120214b20484, brief-stated done
  2026-12-12T14:28:01Z) as git39's replacement study for the seat zeroed by the 2026-12-12
  wave-191 landing (14 git rows, flips 2026-12-12T14:27:44Z-14:28:28Z): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED sha/at), READY->LANDED bounds, first-try vs
  FIX-rounds, payload persistence, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Deliverable is this one file; nothing else changes. Done-when 0
  checked first: `studies/git39-wave191-landing-1212.md` was absent on 2026-12-12 (brief
  CHECK red, `grep` exit 2) and no other row had landed it (all-refs path scan empty at
  freeze; the one sibling wave-191 commit, git40's 4b9254d, sits on branch
  `burst/t_261212143701a02051`, adds git40's own slug, and is not an ancestor of this
  row's HEAD), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the two-clock pairing
  by row id and the evidence-table shape come from the landed same-method audits
  `studies/git39-wave176-landing-1212.md` and `studies/git43-wave176-landing-1212.md`
  / `studies/git4-wave176-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (last touch 2026-12-09). The gaps only this file fills:
  (a) the subject is a study branch, so this is an audit of an audit of an audit — three
  distinct row ids (the wave-176 subject t_2612121034331f0a32, the wave-176 study row
  t_261212120214b20484, this fill12 row t_261212143700247367) that a seat-keyed tally
  would merge; (b) unlike the 11:58 wave, whose payload deferred its READY line to the
  hub, this payload *commits* its READY branch+sha — but the sha does not survive into a
  full-depth clone, which is measurable here for the first time; (c) the wave carried one
  non-study payload (the restart-midturn kit row), so flip cadence can be compared across
  payload classes; (d) git30's "READY awaits verdict" can be re-read at this freeze: its
  squash landed 178 s after this row's brief was filed. Hub note seconds
  (claim/SEEN/READY/FIX) stay NIC and are never upgraded by analogy.
- **DATA:** Measured 2026-12-12 in this full-depth worktree (`git rev-parse
  --is-shallow-repository` = false) at freeze 2026-12-12T16:31:51Z, HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77`. Landed squash
  `a02998f4bb3f49bdc3f22367a6b018b3ad1dffee` resolves, is an ancestor of HEAD, names seat
  git39 + row id t_261212120214b20484 in its subject, has parent
  `8874000456db5a4cd6bd807aebe93a90e6af9f63` (git37's wave-175 study), and adds exactly
  one file `studies/git39-wave176-landing-1212.md` (323 insertions, 0 deletions, blob
  `977e9addb2351fb846299e92b186712c44973664`), still at HEAD with the identical blob
  (persistence; only one commit in `git log --all` touches that path). The payload's READY
  sha `c0b3b6fe29716aa2c6159776add37e0286150e9d` is absent (`git cat-file -t` fails) — a
  full-depth clone, so this is a real absence, not a shallow artefact. The wave's 14
  commits form one linear first-parent chain in committer-time order (measured). Brief-stated
  (tier B, hub): flip window 2026-12-12T14:27:44Z-14:28:28Z (44 s), 14 rows, 12 enumerated
  `done_at` for the twelve zeroed seats plus git1's second row, leader probe
  2026-12-12T14:35:58Z (OPEN=0 each). No board DB in clone (`.gitignore:8` excludes
  `.superleader/`), and `tools/test_study_door.py` named by the kit does not exist in this
  checkout (`tools/` holds only `study_freshness_check.py`, verified 2026-12-12), so this
  STUDY note ships inside the deliverable per precedent
  (`studies/git4-wave37-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (`grep` exit 2 on the absent
  file, 2026-12-12); (2) decode filing instants from row-id digits; (3) replay the
  wave-191 squash: resolve, ancestor, subject, parent, numstat, blob persistence,
  all-refs path scan, builder-head absence in a full-depth clone; (4) replay all 14
  commits of the chain, verify the linear order and pair the 13 enumerated hub flips;
  (5) grade each note-chain leg M / B / D / NIC and bound READY->LANDED instead of
  inventing its second; (6) re-read the "other open rows" at this freeze (git30's squash,
  the sibling wave-191 commit, git15's silence); (7) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave191-landing-1212.md` >= 5)
  passes with its measured output in §CHECK; evidence table carries the subject row id, a
  tier per timestamp and the LANDED sha `a02998f`; >=5 dated sources inside their age
  thresholds; ranked conclusion first = do first; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded, see Scope
  note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a 323-line study — an audit of the wave-176 landing, itself a study
of a pool-health landing — and was flipped done at the brief-stated
2026-12-12T14:28:01Z (tier B), 7th of 14 in the wave-191 window. This study audits that
landing: the note chain and what a clone can still verify afterward (READY->LANDED
bounds, first-try vs FIX-rounds, payload persistence), how the wave's two clocks line up
against the 11:58 wave, and what is permanently hub-side.

Freeze times, stated once: subject filing decoded 2026-12-12T12:02:14Z (tier D, row-id
digits); builder freeze 2026-12-12T14:06:32Z (tier B, payload §DATA; HEAD `0e3896c`
corroborated present in clone, tier M); landed squash committer 2026-12-12T14:25:25Z
(tier M); hub flip 2026-12-12T14:28:01Z (tier B); wave window
2026-12-12T14:27:44Z-14:28:28Z (tier B); leader probe 2026-12-12T14:35:58Z (tier B); this
row's brief filing decoded 2026-12-12T14:37:00Z (tier D); git30's squash committer
2026-12-12T14:39:58Z (tier M); this replay freeze 2026-12-12T16:31:51Z at HEAD `a578f34`
(tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  committer time, numstat, blob persistence, all-refs scans, builder-head absence, the
  14-commit chain and its order, and the lag/gap arithmetic below (`git log`, `git show`,
  `git rev-parse`, `git cat-file`, `git merge-base`, `grep`, `python3`).
- **B (brief/hub-stated 2026-12-12):** the 14 flipped rows, the flip window, the 13
  enumerated `done_at` seconds, the "OPEN=0" probe, the other-open-rows context, and the
  payload's own in-file freeze (14:06:32Z) and READY line. No board artefact in the clone
  carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits YYMMDDHHMMSS
  UTC; encoding validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`);
  lags, gaps and bounds computed with stdlib `datetime` this session, tiers labelled per
  value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors, the READY
  note's own second, git30's hub verdict second, git28's hub flip second, any hub-side
  FIX note for the subject row. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212120214b20484` decodes to 2026-12-12T12:02:14Z | 2026-12-12T12:02:14Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git39 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51,124-131`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed |
| 3 | Builder work freeze (payload §DATA: "freeze 2026-12-12T14:06:32Z, HEAD `0e3896c`") | 2026-12-12T14:06:32Z | B (payload-stated) | The body and CHECK lines existed by then; HEAD `0e3896ca3b4c4450ae3f3ec60ce5957ca40af4bc` is present in clone and an ancestor of this HEAD (M corroboration) | When the READY note was posted — only that it is after this instant |
| 4 | READY note (`READY burst/t_261212120214b20484 c0b3b6fe29716aa2c6159776add37e0286150e9d`, payload §READY) | at/by seconds not in clone; builder head `c0b3b6fe` absent from a full-depth clone (`git cat-file -t` fails; `is-shallow` = false) | M (form, committed in payload) + NIC (seconds, head) | The branch and sha were committed in the landed body — progress over the 11:58 wave, whose payload deferred READY to the hub | READY->LANDED exactly: without the head's commit time and the note second, only bounds exist (below) |
| 5 | Builder FIX rounds / first-try | no FIX-class commit in clone reach; exactly one commit in all refs carries the row id (`git log --all --grep=t_261212120214b20484` = 1) | NIC (rule: M, `superleader/land_gate.py:54-59,134-140`) | A bounded negative: the landed squash is the only commit carrying this row id, so no FIX re-landing is visible here | A per-row first-try verdict — FIX notes are hub-side and may exist invisibly |
| 6 | Landed squash `a02998f` — subject names git39 + t_261212120214b20484, parent `88740004` (git37's wave-175 study), 1 file added `studies/git39-wave176-landing-1212.md`, 323 insertions / 0 deletions, blob `977e9add` | committer 2026-12-12T14:25:25Z | M | Squash identity within clone reach: parent->commit diff is exactly the one allocated new study, the commit is an ancestor of HEAD, and the blob is still at HEAD with the identical hash (persistence, no deletion) | Identity against the builder's head — none exists in clone reach, so PASS-EQUIV is NIC, PASS-ID holds |
| 7 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T14:28:01Z | B | Wave position (table below); apparent lag vs leg 6 is 156 s (derived M+B); 7th of the 12 allocated seats | Git identity — pairing rests on the row id in the commit subject, never on the 156 s proximity |
| 8 | Brief readable at fill8 time (no brief-404 / mirror lag) | payload quotes its brief in full (payload lines 166-176) | M (payload text) | The brief was readable when the study branch was built | That no other row of this wave hit mirror-404 — hub-side (the brief reports 18 such rows, tier B) |
| 9 | Committed READY line in the payload | present (payload §READY) | M | This wave's payloads carry branch+sha in the landed body, unlike the 11:58 wave's payload which deferred it | That the sha is resolvable — it is not (leg 4); commitment is not resolvability |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 12:02:14Z) -> builder freeze (B, 14:06:32Z) = 7458 s (2h04m18s);
filing -> hub flip (B, 14:28:01Z) = 8747 s (2h25m47s);
builder freeze -> landed squash (M, 14:25:25Z) = 1133 s (18m53s);
landed squash -> hub flip = 156 s (M+B).
READY->LANDED latency is not exactly computable: the READY note is posted at/after the
builder's final commit, which is after the 14:06:32Z freeze and at/before the 14:25:25Z
squash, so the latency is bounded to (156 s, 1289 s) — the low end being the
squash->flip cadence gap if the note was posted at the squash instant, the high end being
flip minus the freeze. No number in between is invented. As in the 11:58 wave, the
squash->flip 156 s is lander cadence, explicitly not a READY latency.

## Wave position — 14 landed commits against the 13 enumerated hub flips

Tier B seconds are this row's brief allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `a578f34`; lags/gaps are derived (M+B). The 14 commits form
one linear first-parent chain in committer-time order (each commit's first parent is the
previous one, tier M, `git log --format=%H/%cI/%P` replay). Times are UTC.

| Git pos (of 14) | Seat | Row id | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git40 | t_2612121149286e3089 | `5e60a9fb` | 2026-12-12T14:24:57Z | 2026-12-12T14:27:44Z | 167 |
| 2 | git9 | t_261212120211118680 | `196ffa21` | 2026-12-12T14:25:03Z | 2026-12-12T14:27:46Z | 163 |
| 3 | git1 | t_26121212224762bcfb | `b5d8fbce` | 2026-12-12T14:25:08Z | 2026-12-12T14:27:49Z | 161 |
| 4 | git20 | t_26121214004918acb2 | `f7c85d53` | 2026-12-12T14:25:12Z | 2026-12-12T14:27:52Z | 160 |
| 5 | git48 | t_261212114938d6996a | `d2e16cc0` | 2026-12-12T14:25:17Z | 2026-12-12T14:27:54Z | 157 |
| 6 | git37 | t_261212114926a6dbc1 | `88740004` | 2026-12-12T14:25:22Z | 2026-12-12T14:27:57Z | 155 |
| **7** | **git39 (subject)** | **t_261212120214b20484** | **`a02998f4`** | **2026-12-12T14:25:25Z** | **2026-12-12T14:28:01Z** | **156** |
| 8 | git31 | t_261212114916b81898 | `ca906839` | 2026-12-12T14:25:29Z | 2026-12-12T14:28:04Z | 155 |
| 9 | git3 | t_2612121202061b5485 | `d889597d` | 2026-12-12T14:25:33Z | 2026-12-12T14:28:07Z | 154 |
| 10 | git28 | t_261212113812a1c210 | `bca968f2` | 2026-12-12T14:25:37Z | not enumerated in this brief (NIC) | not computable (NIC) |
| 11 | git36 | t_2612121149247b95c1 | `048efa94` | 2026-12-12T14:25:40Z | 2026-12-12T14:28:13Z | 153 |
| 12 | git11 | t_26121214004357aded | `eb4a6fcf` | 2026-12-12T14:25:42Z | 2026-12-12T14:28:18Z | 156 |
| 13 | git1 (2nd row) | t_2612121415526e8a49 | `8cce8dce` | 2026-12-12T14:25:45Z | 2026-12-12T14:28:25Z | 160 |
| 14 | git18 | t_2612121137590f0102 | `5dba3bed` | 2026-12-12T14:25:49Z | 2026-12-12T14:28:28Z | 159 |

Git order and hub order are identical for all 13 rows enumerated on both clocks (M+B,
2026-12-12). The subject is 7th on both clocks, 3 s after the 6th git commit (M) and 4 s
after the 6th hub flip (derived B). Lags run 153-167 s over the 13 enumerated flips
(median 157 s, derived M+B); the subject's 156 s sits 1 s below the median. Git-clock
span is 52 s with gaps median 4 s (min 2, max 6); the hub clock spans the brief-stated
44 s with gaps median 3 s (min 2, max 7, the 7 s gap sitting before git1's second row).
The lag shrinks from 167 s at the head to 153-159 s at the tail because the flip cadence
(3 s/flip) is faster than the commit cadence (4 s/commit), not because later seats worked
faster. Quoting 156 s as a per-row READY latency would be a category error — the same
lesson the 11:58 wave audit recorded at n=8, now confirmed at n=13.

## Other open rows at this freeze (tier B evidence only — not touched)

From this row's brief (t_261212143700247367, filed 2026-12-12T14:37:00Z, tier B): the
burst_lander landed 14 git rows zeroing the twelve allocated seats (probe
2026-12-12T14:35:58Z, OPEN=0 each); 1 READY row still awaited verdict (git30); 18 BURST
rows claimed as brief-404 (mirror lag) and 17 claimed-stuck with agent rc125/rc1/rc0; 7
HELP7-released rows todo unclaimed; git15's fill2 row claimed+expired with agent rc125+rc1;
scoped landed >= 848 at cycle 191. Re-read at this freeze 2026-12-12T16:31:51Z:

- **git30 (row t_261212113814205b6e):** the brief said READY-awaits-verdict. Measured
  (tier M): its landed squash `1f52054046b2006931eaa7aee98115c40bdf7810` ("SL-GOAL study
  git30-wave174-landing-1212 [fill16]") has committer 2026-12-12T14:39:58Z — 178 s after
  this row's brief was filed — and is an ancestor of this HEAD. The lander swept a
  standing READY row within about three minutes; the hub verdict/flip second stays NIC.
- **Sibling wave-191 commit:** git40's fill12 study `4b9254dc66ba8a6c2cd06e03eba6dae3715f45ac`
  (committer 2026-12-12T16:24:23Z) exists on branch `burst/t_261212143701a02051`, adds
  git40's own slug, is not an ancestor of this HEAD, and no commit in all refs touches
  this row's slug at freeze. One landing frees one row, not a seat's history: this study
  keys by row id and touches no other row.

## Findings

1. **The READY line survives the squash; the READY sha does not.** This wave's payload
   commits `READY burst/t_261212120214b20484 c0b3b6fe...` in its body (tier M, payload
   §READY) — progress over the 11:58 wave, whose payload deferred the READY line to the
   hub and whose landed file carried none. But the sha itself is absent from a
   *full-depth* clone (`git cat-file -t c0b3b6fe` fails; `is-shallow` = false, both
   measured), so the one leg the lander acts on still evaporates. Committing the line
   without a resolvable witness turns the gate leg into prose: READY->LANDED stays a
   bounded interval (156 s, 1289 s) instead of a subtraction.
2. **156 s is cadence, not seat delay — now at n=13.** The 14-commit chain spans 52 s
   (commits 4 s apart, median), the hub flips span 44 s (3 s apart, median) and lags sit
   in a 14 s band (153-167 s, median 157 s) with identical order on both clocks. The
   subject's 156 s is unremarkable by design: any quote of it as git39's latency
   misprices the wave.
3. **The wave's only non-study payload lands in the same cadence class.** Commit
   `8cce8dce` (row t_2612121415526e8a49, git1's second row) edits
   `skills/superleader/references/loop.md` (6 insertions, 6 deletions — the
   restart-midturn STUDY note), flipping at 2026-12-12T14:28:25Z with a 160 s lag, inside
   the study rows' 153-167 s band. On this evidence no separate kit-row pass is needed;
   whether one exists hub-side is NIC. Its flip follows the wave's largest hub gap
   (7 s after git11) — observed, cause not inferred.
4. **Standing-READY sweep is fast, and the clone can see it.** git30's READY row was
   squashed 178 s after this row's brief was filed (tier M). The verdict second is NIC,
   but the "awaiting verdict" wait is demonstrably minutes, not a stalled seat — S06-style
   zombie worry is not indicated for this row.
5. **This is an audit of an audit of an audit; row identity is the only thing that keeps
   it honest.** The payload studies the wave-176 landing of t_2612121034331f0a32; the
   subject row t_261212120214b20484 is that study's own branch; this file is a third
   layer about the wave-191 landing of the subject. A seat-keyed tally would merge three
   rows and two waves into one "git39 story" — every number above is keyed by a row id or
   a payload path, never by seat alone.
6. **Persistence holds; equivalence does not.** The payload blob `977e9add` is still at
   HEAD with the identical hash and exactly one commit in all refs touches its path
   (tier M), so the landed study is not transient. With no builder head reachable, neither
   PASS-EQUIV nor file-level equivalence can be graded (NIC); the lander's replay is
   unverified beyond "the landed diff is the allocated prose" — the same limit the 11:58
   wave audit reported, unchanged one wave later.

## Ranked conclusion (first = do first)

1. **Make the READY leg a resolvable witness, not prose.** Committing
   `READY <branch> <sha>` is the progress this wave made, but the sha is gone from a
   full-depth clone (finding 1), so the gate leg still cannot be replayed. The first
   executable step: on the next landed study row, carry the READY **at-second** and a
   resolvable identity of the builder head in the landed body — either land the builder
   head reachable (a tag or a second, builder-side commit in the same branch the lander
   squashes, verified by `git log --all --grep=<row id>` returning two commits whose
   READY shas match) or record the builder head's commit time beside the sha. That turns
   READY->LANDED from (156 s, 1289 s) bounds into one subtraction, which is the only way
   the next wave audit can grade the lander instead of re-reporting NIC.
2. **Keep quoting wave lags as lander cadence with both spans on the record** (git 52 s /
   4 s median gap, hub 44 s / 3 s median gap, lags 153-167 s median 157 s, order
   identical). The 11:58 wave audit's finding 8 is confirmed at n=13; the audit that
   quotes a per-row lag as latency misprices the next wave.
3. **Key every audit by row id across audit layers.** Three layers, three row ids
   (t_2612121034331f0a32, t_261212120214b20484, t_261212143700247367); never sum FIX
   rounds, latencies or "verified" labels by seat (finding 5).
4. **Treat a standing READY row as swept within minutes, and leave the verdict second
   NIC.** git30's squash came 178 s after this brief (finding 4): cite the squash, never
   an estimated flip.
5. **Do not split a kit-row pass on this evidence.** The wave's one kit payload landed
   inside the study rows' cadence band (156-160 s, finding 3); a separate pass is an
   unproven cost until a wave shows a bimodal lag distribution.

**Winner: rule 1 first — make the READY leg resolvable.** First executable step: the next
landed study row appends to its body `READY <branch> <sha> at <YYYY-MM-DDTHH:MM:SSZ>` plus
the builder head's commit time, or lands the builder head itself; the check is
`git log --all --grep=<row id>` returning a second, builder-side commit whose sha the
landed body repeats. That makes READY->LANDED a subtraction the next audit can grade.

## Sources

Reference date: the `Date:` line above (2026-12-12). Tool sources are dated within 60 days;
no proven-math class is needed here.

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_261212143700247367 (hub tier B: flip window 2026-12-12T14:27:44Z-14:28:28Z, 14 landed rows, 12 enumerated `done_at` incl. subject 14:28:01Z plus git1's second row 14:28:25Z, probe 2026-12-12T14:35:58Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Subject payload `studies/git39-wave176-landing-1212.md` (323 lines, blob `977e9add`; §DATA freeze 2026-12-12T14:06:32Z at HEAD `0e3896c`; §READY branch+sha `c0b3b6fe`; brief quoted at lines 166-176) | 2026-12-12 | tool (within 60d) |
| S3 | This round's git replay at HEAD `a578f34`, freeze 2026-12-12T16:31:51Z (subject commit/parent/numstat/blob persistence, all-refs scans, builder-head absence in a full-depth clone, 14-commit chain and order, lag/gap arithmetic, row-id decode) | 2026-12-12 | tool, measured (within 60d) |
| S4 | The wave's 13 sibling landed commits (`5e60a9fb` `196ffa21` `b5d8fbce` `f7c85d53` `d2e16cc0` `88740004` `ca906839` `d889597d` `bca968f2` `048efa94` `eb4a6fcf` `8cce8dce` `5dba3bed`), replayed 2026-12-12 | 2026-12-12 | tool, measured (within 60d) |
| S5 | `1f52054046b2006931eaa7aee98115c40bdf7810` (git30 row t_261212113814205b6e, committer 2026-12-12T14:39:58Z, in this HEAD's history) | 2026-12-12 | tool, measured (within 60d) |
| S6 | `4b9254dc66ba8a6c2cd06e03eba6dae3715f45ac` (sibling git40 wave-191 study on `burst/t_261212143701a02051`, committer 2026-12-12T16:24:23Z; not an ancestor of this HEAD) | 2026-12-12 | tool, measured (within 60d) |
| S7 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149; last touch `ba08c52`, 2026-12-11) | 2026-12-11 | tool (within 60d) |
| S8 | `superleader/land_gate.py` (`decide()`: SEEN-before-READY, no-FIX-after-READY, READY-sha legs; last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (within 60d) |
| S9 | `superleader/landing_decide.py` (lands on `land_gate` + test results; last touch `5ee8499`, 2026-12-08) | 2026-12-08 | tool (within 60d) |
| S10 | `superleader/files_disjoint.py` (`files_of` first-token rule; last touch `34de7b2`, 2026-12-08) | 2026-12-08 | tool (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; last touch `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S12 | `studies/git39-wave176-landing-1212.md` §Sources and `studies/git4-wave176-landing-1212.md` / `studies/git43-wave176-landing-1212.md` (same-method tier discipline and two-clock table shape, 2026-12-12) | 2026-12-12 | tool (within 60d) |
| S13 | `studies/git19-wave35-landing-1212.md` (pre-existing `opencode.json` harness-edit scope-note precedent, 2026-12-12) | 2026-12-12 | tool (within 60d) |

13 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave191-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row (pre-existing
`opencode.json` edit excluded, Scope note).

Measured 2026-12-12 by builder after this line was written:
- Brief CHECK: grep count = 74 (exit 0; >= 5 required).
- Freshness `python3 tools/study_freshness_check.py studies/git39-wave191-landing-1212.md`:
  exit 0 (`dated=29 oldest=2026-12-08 reference=2026-12-12`, so all dated sources are
  within 60 days of 2026-12-12).
- Full suite `python3 -m pytest -q`: `5093 passed, 4 skipped, 312 xfailed` (exit 0,
  2026-12-12).
- `git status --porcelain`: only ` M opencode.json` (pre-existing) plus this committed file;
  no other tracked change from this row.

## READY

READY burst/t_261212143700247367 d202b0b61a207c29b5fb7a0e9d750fdd1f89fe11

(The sha names the commit carrying this study's body and check lines above; the final commit
adds only this READY line. Branch/sha per Done-when 3, with CHECK output recorded in §CHECK.)

## FILES

studies/git39-wave191-landing-1212.md (new, this file only)