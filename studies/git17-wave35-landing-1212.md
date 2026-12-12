# Wave-35 landing at 05:44:08Z: git17 wave31 study row — squash identity PASS-ID, READY-to-LANDED still NIC, both clocks agree on all 23 enumerated

Slug: `git17-wave35-landing-1212` · Date: 2026-12-12 · Seat: git17 · Row: t_261212054914d6cd21 (this fill23 study) · Subject row: t_2612120418372ef9cd
Study date: 2026-12-12

FILES: studies/git17-wave35-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git17, `git17-wave31-landing-1212`,
  t_2612120418372ef9cd, brief-stated LANDED 2026-12-12T05:44:08Z): its note
  chain claim/SEEN/mirror -> READY (at/by/sha) -> LANDED (sha/at), its
  READY->LANDED latency, whether it landed first-try or after FIX rounds,
  and whether any brief-404/mirror lag is named for it. Deliverable: this
  one file — evidence table with a tier per timestamp, >=5 dated sources,
  ranked conclusion (first = do first). The git15 row named in the brief
  is evidence only, never touched.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git17-wave31-landing-1212.md`, 2026-12-12) is this row's own
  predecessor in the same recursion and already settled the tier/NIC
  discipline for the wave35 subject, and `superleader/land_gate.py` is
  the in-tree rule a lander mirrors. This study adds only the subject
  row's own landing reconstruction in the 05:43-05:44Z wave: the landed
  commit replayed in git, its position in both clocks among the 23
  enumerated flips, and which note legs a clone can never supply.
  `tools/test_study_door.py` (the FIRST-GO check named in the kit) is
  absent from this clone at HEAD `7b37e40f2c6d` (`tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12), so per house
  precedent (`studies/git17-wave31-landing-1212.md:24-27`, 2026-12-12;
  `studies/git5-wave33-landing-1212.md:51-54`, 2026-12-12) the note
  lives in-file, before the edit it governs, and the door is not
  claimed to pass.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43`, replay freeze
  2026-12-12T05:56:21Z. Subject landed commit
  `e84fd845ea5fc5630d6302c82c1e9a9c36442326` resolves, is an ancestor
  of HEAD, names seat git17 + the subject row id in its subject, and
  adds exactly `studies/git17-wave31-landing-1212.md` (1 file, 259
  insertions; blob `54c4ba1952ce04ad56058d65671856b7dd2faec8` identical
  at the landed commit and at HEAD, absent at parent
  `8d7799b25314`). Brief-stated (tier B, hub): 25-row flip window
  2026-12-12T05:43:28Z-05:44:26Z and the subject's LANDED second
  2026-12-12T05:44:08Z. Board DB is not in clone (`.gitignore` excludes
  `.superleader/`), so per-note claim/SEEN/READY seconds for the
  subject row are absent unless git verifies them. Stand-down red
  check first: target absent, brief CHECK grep exits 2 (2026-12-12).
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD;
  (2) replay the subject landed commit in git (resolve, ancestor,
  subject, files, blob identity landed-vs-HEAD, absence at parent,
  committer UTC converted from -05:00, parent/child neighbours);
  (3) read `land_gate.decide()` as the lander-mirror proof set and grade
  each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone) vs
  D (row-id decode, inference only); (4) compare the 23 enumerated hub
  seconds with the filtered git first-parent order by executed sequence
  comparison; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave35-landing-1212.md`
  >= 5) passes; subject note chain tabulated with tier + freeze per
  timestamp; `git status` shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The subject row (`studies/git17-wave31-landing-1212.md`, 2026-12-12)
audited the previous git17 wave28 study row's landing and noted, as its
finding 5, that the study which prescribed capturing lander proof at
flip time still could not capture its own gate legs
(`studies/git17-wave31-landing-1212.md:197-204`, 2026-12-12). What can
now be said about that row's own landing in the 05:43-05:44Z wave — in
particular its READY->LANDED latency, whether it took FIX rounds, and
whether any brief-404/mirror lag touched it — without repeating the
fabrication it warned against? This study answers leg by leg, one wave
deeper in the same recursion.

Freeze times, stated once: hub flip window 2026-12-12T05:43:28Z-
2026-12-12T05:44:26Z (58 s, 25 flips brief-stated, tier B); enumerated
subset in this brief 2026-12-12T05:43:28Z-05:44:26Z (58 s, 23 flips,
tier B — the enumerated span is the whole quoted window here);
git committer window for the same 23 rows
2026-12-12T05:39:23Z-05:41:18Z (115 s, tier M); subject git committer
stamp 2026-12-12T05:40:26Z (tier M, converted from
2026-12-12T00:40:26-05:00); leader probe 2026-12-12T05:48:55Z with
OPEN=0 for the twenty-three allocated seats (tier B); this row filed
2026-12-12T05:49:14Z (tier D decode of t_261212054914d6cd21, 19 s
after the probe, tier B vs D); this replay at HEAD `7b37e40f2c6d`
executed 2026-12-12T05:56:21Z. Context stated in the brief at that
freeze (tier B, not re-measured here): ~10 READY rows still await
verdicts, the git15 row was re-offered todo with FIX closed (main
`3adb381`, sha resolves in git, tier M for existence only) and
orchestrator resume pending engine (evidence only, do not touch), and
7 HELP-blocked rows still blocked, with separate blocked rows flagged
for the git13/git21/git28/git29 seats in this allocation — not git17.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git17-wave31-landing-1212.md` (subject study, 2026-12-12) | Tier grading for the wave28 row; prescribed capturing lander proof at flip time (its lines 208-213); both clocks agree on all 16 enumerated, lags 176-185 s on the 04:12Z wave | Applies the same grading to the wave31 study's own row landing one wave-set later, in the 05:44Z wave |
| `superleader/land_gate.py` (`decide()`, lines 110-159) | Newest READY decides; hold on any FIX after it (line 137); READY sha must prefix-match head (lines 139-143); land only with a SEEN in window (lines 146-147) | The mirror, not the lander: no lander implementation in clone, so application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) | One sequential lander draining a backlog reads as a burst; hub clock shifted +284 s/+290 s from git clock on the 2026-12-10 wave | Tests the shift on this wave: enumerated lags 188-245 s falling across the wave (executed, below) |
| `studies/git5-wave33-landing-1212.md` (2026-12-12) | Latest cohort form: labelled G/B/D legs, cohort batch table, squash-equivalence section, separate-blocked-row section | The form this study follows for the 23-row cohort table |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded from
the row id's YYMMDDHHMMSS prefix, inference only, never sole support.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Replacement row opened for git17 after its wave31 predecessor work: row id `t_2612120418372ef9cd` decodes to 2026-12-12T04:18:37Z | claim second/by not in clone | D for the decode; NIC for claim note | A plausible opening window only | The claim second or claimer for this row — no claim note in clone |
| 2 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:146-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 3 | READY note (`READY burst/t_2612120418372ef9cd <sha>`, form per brief DONE-WHEN 3) | second/by/sha not in clone; the subject file contains no READY line naming a sha | NIC (form: B) | The required input shape only | Its occurrence, second, or the sha it named; the landed commit (row 5) corroborates that a matching sha existed, never when |
| 4 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:137`; K05 `burst/KIT_PREAMBLE.txt:28`) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row FIX-round count: "none stated" is a tier-B negative (this brief flags separate blocked rows for git13/git21/git28/git29 seats, not git17, 2026-12-12) |
| 5 | Landed commit `e84fd845ea5f`: subject names git17 + t_2612120418372ef9cd, 1 file (259 insertions), parent git3 `8d7799b25314`, child git27 `55a39e84d167`; commit subject labels the row `[fill16]` | committer 2026-12-12T05:40:26Z | M | Squash equivalence landed-vs-HEAD: blob `54c4ba1952ce` identical at `e84fd845` and HEAD `7b37e40f2c6d`, absent at parent, sole commit in the file's log; ancestor of HEAD | Patch equivalence to the original burst tip — that branch ref is absent from this clone, so landed-vs-original-tip stays NIC |
| 6 | Git-visible retry count: exactly 1 commit in `--all` naming the subject row id, and 1 commit introducing the subject file | logged 2026-12-12 | M | First-try in git-visible terms: no re-land, no second landed commit for this row | Hub FIX rounds before that READY — invisible in git (row 4) |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T05:44:08Z | B | Wave position (table below); commit->flip lag vs row 5 is 222 s (derived M+B, executed arithmetic 2026-12-12) | READY->LANDED latency — no READY second exists (row 3); 222 s must never be quoted as that wait |
| 8 | READY->LANDED latency W | unmeasurable from clone; bounded in Findings | NIC + B | The honest negative: W needs a READY second this clone does not carry | Any numeric wait for this row; the D-decode interval row-open->hub is 5131 s exactly (04:18:37Z decode to 05:44:08Z) but rests on row 1's inference and must not be quoted as a wait either |
| 9 | Brief-404 / mirror lag for this row | no mirror leg named for git17 in this allocation; commit subject is `[fill16]`, not the brief's fill16b stuck set | B negative; NIC for any lag | That this allocation labels other seats/rows with mirror trouble, not git17 | A mirror lag value — absence here is unmeasurable, never 0 |
| 10 | D-decode cross-check (label D only) | decode 2026-12-12T04:18:37Z -> commit 4909 s -> hub 5131 s | D (arithmetic: M) | Internal consistency of the decode with rows 5 and 7 orderings | Claim/READY seconds; a decode that agrees with two tiered stamps is still a decode |

Read strictly: rows 5-6 are PASS-ID for the subject (git identity plus
single-commit landing). Rows 2-4 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 7 is
the only landing-second evidence and it is tier B. A sentence of the form
"the lander saw READY at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Wave position — 23 hub seconds enumerated, 23 git commits filtered from a 25-commit first-parent window

All hub seconds tier B (brief, 2026-12-12); all git stamps tier M
(committer UTC, executed 2026-12-12); gaps computed 2026-12-12. The full
wave is brief-stated as 25 flips in 58 s; this brief's allocation
enumerates 23 LANDED seconds, so position is stated as 15 of 23
enumerated, never 15 of 25.

| Pos (of 23) | Seat | LANDED hub (B) | Gap hub (s) | Landed commit (M, UTC) | Gap git (s) | Commit->hub lag (s) |
|---|---|---|---|---|---|---|
| 1 | git34 | 2026-12-12T05:43:28Z | — | 2026-12-12T05:39:23Z `627154fdc740` | — | 245 |
| 2 | git18 | 2026-12-12T05:43:32Z | 4 | 2026-12-12T05:39:27Z `d090a739ef41` | 4 | 245 |
| 3 | git32 | 2026-12-12T05:43:34Z | 2 | 2026-12-12T05:39:36Z `75bc166a8a3b` | 9 | 238 |
| 4 | git13 | 2026-12-12T05:43:36Z | 2 | 2026-12-12T05:39:39Z `c4052dd5252f` | 3 | 237 |
| 5 | git20 | 2026-12-12T05:43:39Z | 3 | 2026-12-12T05:39:42Z `de7b06468641` | 3 | 237 |
| 6 | git35 | 2026-12-12T05:43:43Z | 4 | 2026-12-12T05:39:49Z `61db0babaceb` | 7 | 234 |
| 7 | git39 | 2026-12-12T05:43:46Z | 3 | 2026-12-12T05:39:51Z `126f406253da` | 2 | 235 |
| 8 | git26 | 2026-12-12T05:43:48Z | 2 | 2026-12-12T05:39:54Z `f2f0a796eb54` | 3 | 234 |
| 9 | git24 | 2026-12-12T05:43:51Z | 3 | 2026-12-12T05:39:58Z `4f2a28dd10ea` | 4 | 233 |
| 10 | git19 | 2026-12-12T05:43:56Z | 5 | 2026-12-12T05:40:06Z `7f60ab7a9311` | 8 | 230 |
| 11 | git31 | 2026-12-12T05:43:58Z | 2 | 2026-12-12T05:40:09Z `572c534e0e3d` | 3 | 229 |
| 12 | git12 | 2026-12-12T05:44:00Z | 2 | 2026-12-12T05:40:13Z `164373f1a9aa` | 4 | 227 |
| 13 | git40 | 2026-12-12T05:44:03Z | 3 | 2026-12-12T05:40:18Z `dd679f0957ef` | 5 | 225 |
| 14 | git3 | 2026-12-12T05:44:06Z | 3 | 2026-12-12T05:40:22Z `8d7799b25314` | 4 | 224 |
| 15 | **git17 (subject)** | **2026-12-12T05:44:08Z** | **2** | **2026-12-12T05:40:26Z `e84fd845ea5f`** | **4** | **222** |
| 16 | git27 | 2026-12-12T05:44:10Z | 2 | 2026-12-12T05:40:34Z `55a39e84d167` | 8 | 216 |
| 17 | git6 | 2026-12-12T05:44:12Z | 2 | 2026-12-12T05:40:41Z `4f75c7b01818` | 7 | 211 |
| 18 | git29 | 2026-12-12T05:44:15Z | 3 | 2026-12-12T05:40:49Z `7c4146401d92` | 8 | 206 |
| 19 | git30 | 2026-12-12T05:44:17Z | 2 | 2026-12-12T05:40:54Z `616c8241301d` | 5 | 203 |
| 20 | git21 | 2026-12-12T05:44:19Z | 2 | 2026-12-12T05:41:01Z `4bc3a2fbf7d4` | 7 | 198 |
| 21 | git22 | 2026-12-12T05:44:21Z | 2 | 2026-12-12T05:41:06Z `0dc8334c3318` | 5 | 195 |
| 22 | git23 | 2026-12-12T05:44:24Z | 3 | 2026-12-12T05:41:12Z `3f18963fcc3e` | 6 | 192 |
| 23 | git28 | 2026-12-12T05:44:26Z | 2 | 2026-12-12T05:41:18Z `e52887505a18` | 6 | 188 |

Enumerated hub span 58 s (gaps 4,2,2,3,4,3,2,3,5,2,2,3,3,2,2,2,3,2,2,2,3,2;
median 2 s); enumerated git span 115 s (gaps 4,9,3,3,7,2,3,4,8,3,4,5,4,4,8,7,
8,5,7,5,6,6; median 5 s); both computed 2026-12-12. Executed sequence
comparison (2026-12-12): filtering the first-parent chain
`627154fdc740..e52887505a18` (25 commits, 2026-12-12T05:39:23Z-
2026-12-12T05:41:18Z) to the 23 allocated row ids yields exactly the hub
order above — same sequence, no reordering — with 2 other first-parent
commits interleaved in the window (git4 wave33 fill11 `1ef064a27f6a`
2026-12-12T05:39:45Z, git9 SL-PLAN round 31 `5cdc6a264657`
2026-12-12T05:40:02Z). Hence the git span is 23 allocated commits inside
a 25-commit window, matching the brief-stated 25 flips in count without
supplying hub seconds for the 2 interleaved rows. The subject's own
neighbours are its allocation neighbours in both clocks: git3 -> git17 ->
git27 (git gaps 4 s, 8 s; hub gaps 2 s, 2 s). Commit->hub lags across the
23 enumerated rows run 188-245 s (executed, median 227 s, 57 s spread):
not a near-constant shift like the 176-185 s (9 s spread) on the
2026-12-12T04:12Z wave (`studies/git17-wave31-landing-1212.md:157-161`,
2026-12-12), but a falling trend — 245 s at the head of the wave to
188 s at the tail — because the hub flips compress the wave into 58 s
while the git squashes span 115 s (115 - 58 = 57, exactly the lag
spread). The lag trend is batch compression, not per-row lander speed.

## Findings

1. **Squash identity is clean; original-tip equivalence is the NIC leg.**
   Commit `e84fd845ea5f` (2026-12-12T05:40:26Z, tier M) is an ancestor
   of HEAD, names the row id, adds only the subject study, and its blob
   is byte-identical at HEAD — PASS-ID landed-vs-HEAD. The burst branch
   ref for the subject row is absent locally (`git branch -a` count 0
   for `burst/t_2612120418372ef9cd`, measured 2026-12-12), and the only
   tracked-tree hits for the full row id are the subject study itself
   (`studies/git17-wave31-landing-1212.md:3,246`), so patch equivalence
   against the builder's original tip cannot be checked from this
   clone; claiming it would exceed the evidence.
2. **First-try-visible, mirror-unlabelled; neither is proven hub-side.**
   One commit names the row, one commit introduces the file (tier M),
   the brief flags separate blocked rows for git13/git21/git28/git29
   seats but not git17 (tier B negative, 2026-12-12), and the commit
   subject labels the row `[fill16]` — not the brief's fill16b
   claimed-stuck BURST brief-404 set (tier B/M, 2026-12-12). Hub FIX
   rounds before the landed READY, and any mirror wait, remain NIC;
   the correct verdicts are `git-visible first-try` and `mirror lag
   unmeasurable (never 0 by default)`, never `no FIX ever` / `lag 0`
   (definition per `studies/git48-lander-first-try-rate-1210.md`,
   2026-12-10).
3. **READY->LANDED latency for this row is bounded, not measured —
   fourth wave in a row on this seat.** G-code
   (`superleader/land_gate.py:110-159`, 2026-12-12) proves a SEEN+READY
   existed before the squash; neither instant nor the READY sha is in
   the clone, so conditional on READY falling after filing (D) and
   at/before the squash (G-code): 222 s < READY->LANDED <= 5131 s. The
   only exact derivable interval is commit->flip: file decode
   2026-12-12T04:18:37Z (D) -> git 2026-12-12T05:40:26Z (M), 4909 s ->
   hub 2026-12-12T05:44:08Z (B), 5131 s from filing, 222 s git->hub
   across tiers. Quoting 222 s (or the D-decode 5131 s) as a READY wait
   would repeat exactly the fabrication the subject study's censoring
   method exists to prevent.
4. **The two clocks agree exactly on the enumerated order, and disagree
   by a falling lag that is pure span compression.** Executed comparison
   (2026-12-12): filtered git order = hub order for all 23, medians
   2 s (hub) and 5 s (git), lags 188-245 s falling 245 -> 188 across the
   wave. Position claims must carry their denominator (15/23 enumerated
   here); the other 2 flips of the brief-stated 25 are present as
   interleaved git commits (git4, git9) with no hub seconds in this
   brief, and no finding uses them.
5. **The recursion is now four deep, and that is still the finding.**
   The wave31 subject prescribed capturing lander proof at flip time
   (`studies/git17-wave31-landing-1212.md:208-213`, 2026-12-12); its own
   row's gate legs and W are still NIC one wave-set later, and this
   study — auditing it — inherits the same NIC legs. Identity survives
   every wave (blob replay is always possible); latency dies at every
   flip whose READY note is not captured row-keyed. The gap is not
   analytical, it is archival.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost four
   times over: for the subject row on 2026-12-12 the gate legs and W are
   NIC forever from clone evidence, and the study that prescribed the
   capture could not capture its own.
2. **Grade every landing in three separate totals** — git identity (M:
   PASS-ID here), hub flip (B: 2026-12-12T05:44:08Z), gate legs/latency
   (NIC) — and never merge them into one "verified". Derived intervals
   across tiers (222 s commit->flip; 188-245 s across the 23) carry
   both tiers in the sentence.
3. **Verify squash equivalence at blob level, and name the unchecked
   leg.** Landed-vs-HEAD blob identity plus single-file log is checkable
   in clone (subject: `54c4ba1952ce`, 1 file, 259 insertions);
   landed-vs-original-tip is not, when the burst ref is gone. State both.
4. **Enumerate the whole wave before ranking positions, with the
   denominator attached, and compare sequences by execution.** Hub
   15/23 enumerated vs the brief-stated 25 flips differ by 2
   unenumerated seconds; executed filtering of the 25-commit
   first-parent window (23 allocated + 2 interleaved) is the check that
   licenses the equal-order claim here. Read falling lags as span
   compression (115 s git vs 58 s hub), never as accelerating lander work.
5. **Keep latency censored until the join exists, and label absence as
   absence.** Report W only when a READY second is captured; until then
   publish the labelled bound (here 222 s < W <= 5131 s, conditional on
   D filing + G-code), the cross-tier commit->flip lag labelled as such,
   `first-try-visible` never `first-try proven`, and mirror lag
   `unmeasurable` never `0` — the method the subject study itself used
   at its 2026-12-12T04:57:14Z replay freeze, repeated here at the
   2026-12-12T05:56:21Z replay freeze.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git17-wave31-landing-1212.md` (subject study: tier/NIC discipline, prescribed flip-time capture at lines 208-213) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159, read at HEAD `7b37e40f2c6d`) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git17-wave28-landing-1212.md` (same-seat predecessor: tier grading, squash PASS-ID form) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/ready-to-landed-latency-1210.md` (censored-wait method, `W = LANDED - READY`) | 2026-12-10 | tool (within 60d) |
| S5 | `studies/git48-lander-first-try-rate-1210.md` (first-try = READY lands with no later FIX) | 2026-12-10 | tool (within 60d) |
| S6 | `studies/lander-wave-batching-1210.md` (hub-vs-git clock shift +284 s/+290 s on the 2026-12-10 wave) | 2026-12-11 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` K05 line 28 (FIX after READY voids landability until a new READY answers it) | 2026-12-12 | method (within 2y) |
| S8 | Brief for this row t_261212054914d6cd21 (hub tier B: 58 s flip window 2026-12-12T05:43:28Z-05:44:26Z, 23 enumerated LANDED seconds incl. subject 05:44:08Z, leader probe 2026-12-12T05:48:55Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S9 | Brief for subject row t_2612120418372ef9cd via S1 (hub tier B: wave31 flip window 2026-12-12T04:12:13Z-04:13:10Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | This round's git replay at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (subject commit `e84fd845ea5f` resolve/ancestor/blob/files/log/branch-absence; 23-row order comparison; executed gap/lag arithmetic 2026-12-12) | 2026-12-12 | tool, measured (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S10, read at HEAD) | 2026-12-12 | tool (within 60d) |
| S12 | `studies/git5-wave33-landing-1212.md` (latest cohort form: labelled clocks, cohort table, squash-equivalence and blocked-row sections) | 2026-12-12 | tool (within 60d) |

12 dated sources; tool sources S1-S6, S8-S12 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave35-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
