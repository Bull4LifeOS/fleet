# Wave-176 landing at 11:58:17Z: git6 SL-X I-s03 — an unready brief is completed, linted, recorded and never routed as it stands; 3rd of 8, payload re-anchored again 45m later (transient), pin green

Slug: `git6-wave176-landing-1212` · Date: 2026-12-12 · Seat: git6 · Row: t_261212120209babea2 (this study) · Subject row: t_261212095436573e2a

FILES: studies/git6-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, re-read 2026-12-12; diff is the harness model/config
block, no secret literal — the apiKey line stays `{env:OC_KEY}`). It is neither this row's
work nor committed by it, per the in-tree precedent at
`studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git6, SL-X I-s03 "an unready brief must not be routed as
  it stands", t_261212095436573e2a, brief-stated done 2026-12-12T11:58:17Z) as part of
  fill8's eight studies for seats zeroed by the 2026-12-12T11:58:12Z-11:58:30Z landing wave
  (8 git rows in one linear chain, 8 enumerated `done_at` seconds): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, any brief-404/mirror lag, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Deliverable is this one file; nothing else changes. Done-when 0
  checked first: `studies/git6-wave176-landing-1212.md` was absent from `studies/` on
  2026-12-12 (brief CHECK red, grep exit 2) and no other row had landed it, so no
  stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the two-clock pairing
  by row id and the gate-leg evidence-table shape come from the landed same-wave audits
  `studies/git43-wave176-landing-1212.md`, `studies/git39-wave176-landing-1212.md` and
  `studies/git11-wave176-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gaps only this file fills: (a) the subject is
  the 3rd of 8 on both clocks, and its payload is not a new file and not a rule reword but
  a **STUDY-note re-anchor** — a 2 +/2 - row-id swap plus predecessor-chain extension in an
  already-landed reference; (b) unlike every sibling's payload, this one is **transient**:
  the landed blob was superseded in place 45m07s after landing by a later seat's commit,
  so the "cite the landed sha for transient files" rule is exercised here, not restated;
  (c) the reference's STUDY note is pinned by no test — measured below — so the lane can
  drift stale with the suite green. Hub note seconds (claim/SEEN/READY/FIX) stay NIC and
  are never upgraded by analogy.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T16:36:08Z (`date -u`),
  branch `burst/t_261212120209babea2`, HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`
  (committer 2026-12-12 10:40:04 -0500 = 2026-12-12T15:40:04Z, "SL-GOAL study
  git7-wave196-landing-1212 [fill1]"). Subject landed commit
  `73d08224e5c8f33cb033f657936db236e895033f` resolves, is an ancestor of HEAD, names seat
  git6 + row id t_261212095436573e2a in its subject, has parent
  `39f1f40bfd8e853adf4a35110e1c18c78e51194b` (the git39 wave-176 commit), tree
  `10c75d36c24e9fbda3181c03ed9285634db93dc9`, an empty body, and changes exactly one file
  `skills/superleader/references/delegation-briefs.md` (2 insertions / 2 deletions, blob
  `5a5757c` -> `9c775fb`): the STUDY-note header's row id (t_261212075312d919e8 ->
  t_261212095436573e2a) and the DATA line's predecessor chain (appending t_261212075312d919e8
  / commit `adfdd9e`). Exactly one commit in `git log --all` carries the subject row id, so
  no builder squash is reachable. The payload path still exists at HEAD but with blob
  `496b516b384d6e7a44dc3969cccdc4fa1d84ea13`, written by `43a2505` (git2, row
  t_261212123020b8b05e, 2026-12-12T12:40:05Z): the landed blob is **not** at HEAD. Pin test
  `tests/audit/test_delegation_briefs_s03.py` passes (5 passed, run this session), and the
  full suite passes (5093 passed, 4 skipped, 312 xfailed in 85.01s, this session).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T11:58:12Z-11:58:30Z (18 s
  enumerated span, 8 rows), subject flip 2026-12-12T11:58:17Z (3rd of 8), leader probe
  2026-12-12T11:59:46Z (OPEN=0 for the eight allocated seats). No board DB in clone
  (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py` named by the kit
  does not exist in this checkout (`tools/` holds only `study_freshness_check.py`, verified
  2026-12-12), so this STUDY note ships inside the deliverable per precedent
  (`studies/git11-wave28-firstflip-1212.md:26-55`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent file,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  tree, diff, blob transition, empty body, all-ref scan for a builder head) and decode the
  filing instant from the row-id digits; (3) replay all 8 commits of the wave chain and the
  8 enumerated hub seconds, compare order, compute lags/gaps with stdlib `datetime`;
  (4) test the payload's persistence claim (grep the path at HEAD, diff the successor
  commit) and the pin test; (5) grade each note-chain leg M / B / D / NIC; (6) ranked
  conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave176-landing-1212.md` >= 5)
  passes with its measured output in §CHECK; evidence table carries the subject row id, a
  tier per timestamp and the LANDED sha `73d0822`; >=5 dated sources inside their age
  thresholds; ranked conclusion first = do first; `git status` shows only this studies file
  added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note);
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a two-line re-anchor of a reference file's STUDY note — SL-X I-s03
"an unready brief must not be routed as it stands" kept word for word, with the note's row
id swapped to t_261212095436573e2a (`73d0822`, 2026-12-12T11:55:18Z, tier M) — and was
flipped done at the brief-stated second 2026-12-12T11:58:17Z (tier B, 3rd of 8). This study
audits that landing: what could a clone verify afterward (note chain, READY->LANDED latency,
first-try vs FIX-rounds, brief-404/mirror lag), what happened to the payload afterwards, and
what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T09:54:36Z (tier D, row-id
digits); landed squash committer stamp 2026-12-12T11:55:18Z (tier M); hub flip
2026-12-12T11:58:17Z (tier B); wave window 2026-12-12T11:58:12Z-11:58:30Z (tier B); leader
probe 2026-12-12T11:59:46Z (tier B); payload supersession commit 2026-12-12T12:40:05Z (tier
M); this replay freeze 2026-12-12T16:36:08Z at HEAD `a578f34` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, numstat, blob transition, diff text, empty body, ancestor check,
  payload path/blob at HEAD, successor diff, pin-test result, lane-commit census, and
  lag/gap arithmetic below (`git log --all`, `git show`, `git diff`, `git merge-base`,
  `git ls-tree`, `grep`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave window,
  the "3rd of 8" position label, the probe, and the other-open-rows context (including
  git6's separate HELP-blocked row). No board artefact in the clone carries them
  (`.gitignore:8`).
- **D (decoded/derived):** the filing instant from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the subject
  row, the builder's READY sha, any builder squash for this row (none reachable), any
  brief-404/mirror-lag artefact for it, and the row id of git6's separate blocked row.
  Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212095436573e2a` decodes to 2026-12-12T09:54:36Z | 2026-12-12T09:54:36Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git6 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder head reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash / builder head for this row | none reachable (`git log --all --grep=t_261212095436573e2a` = 1 commit) | NIC | The landed squash is the only commit in all refs carrying this row id, so there is no builder tree to diff against | Squash equivalence: neither PASS-EQUIV nor PASS-ID at builder level can be graded |
| 5 | Landed squash `73d08224e5c8` — subject names git6 + t_261212095436573e2a, parent `39f1f40bfd8e` (git39 wave commit), tree `10c75d36c24e`, 1 file changed (`skills/superleader/references/delegation-briefs.md`, 2 +/2 -, blob `5a5757c` -> `9c775fb`), body empty | committer 2026-12-12T11:55:18Z | M | Squash identity within clone reach: the parent->commit diff is exactly the STUDY-note row-id swap plus the predecessor-chain line, the commit is an ancestor of HEAD, and exactly one commit in all refs carries this row id | Identity against the builder's original head — none exists in clone reach, so the replay is unverified beyond "the landed diff is the allocated re-anchor" |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:17Z | B | Wave position (table below); apparent lag vs leg 5 is 179 s (derived M+B); 3rd of 8 | Git identity — pairing rests on the row id in the commit subject, never on the 179 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; this study row's own brief was readable (no 404 on t_261212120209babea2) | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only: exactly one landed commit names the row, no FIX commit names it, and no brief-404/mirror-lag artefact for this row is in the clone. The brief-stated brief-404 wave (fill16/fill23 rows, mirror lag) covers other seats | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-NIC negative, never printed as PASS |
| 8 | Payload lifecycle after landing | blob `9c775fb` superseded in place at 2026-12-12T12:40:05Z by `43a2505` (git2, row t_261212123020b8b05e); path persists at HEAD with blob `496b516b` | M | The landed payload is transient: the file survives but the landed blob does not. `git log --all -- <path>` then reaches 9 commits, 8 of them on 2026-12-12 | That the payload was deleted — it was re-anchored, not removed; and no evidence about what any note said at flip time |
| 9 | Pin-test green on the landed rule | 5 passed (2026-12-12) | M | `tests/audit/test_delegation_briefs_s03.py` (rules 1-14 in order, `<!-- exam-case: S03 -->` marker alone directly above rule 15, rule 15's four-part/routing action, exactly one matching `- [ ] ...?` checklist line, situation is the trigger) passes against the landed reference — rule 15 kept word for word, no second rule, no renumbering | That the payload's STUDY note is checked — no assertion in that test (or in the other three tests naming the path) reads the note's row id (measured, see finding 3) |
| 10 | Committed READY line | absent — commit body is empty; no second commit for the row | M/NIC | Nothing READY-shaped reached git for this row | That no READY was posted hub-side — the READY may exist (NIC); only that it was not committed |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 09:54:36Z) -> landed squash (M, 11:55:18Z) = 3642 s (1h00m42s);
filing -> hub flip (B, 11:58:17Z) = 7421 s (2h03m41s);
landed squash -> hub flip = 179 s (2m59s, M+B);
landed squash -> payload supersession (`43a2505`, M) = 2687 s (44m47s, M only).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. The only clock the clone can
subtract is the committer one, and 179 s is explicitly not a READY latency.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
this session at HEAD `a578f34`; lags/gaps are derived (M+B). The 8 commits form one linear
parent chain (each parent is the previous chain commit, tier M, confirmed by
`git rev-list --first-parent` from `1198c3a`), first parent `ff764c8528bf21e9f89d4f30d3a26c072d59aa18`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111f` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| 2 | git39 | 2 | `39f1f40` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | **git6 (subject)** | **3** | **`73d0822`** | **2026-12-12T11:55:18Z** | **2026-12-12T11:58:17Z** | **179** |
| 4 | git3 | 4 | `ed41d45` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| 5 | git42 | 5 | `cfda753` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | git11 | 6 | `db1589a` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| 7 | git9 | 7 | `576da3c` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | git4 | 8 | `1198c3a` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 enumerated seats (M+B, 2026-12-12): the
subject is 3rd of 8 on both clocks, 6 s after the previous chain commit (git39) on the git
clock (M) and 2 s after the previous enumerated flip on the hub clock (derived B). Lags run
138-185 s (median 174 s, derived M+B); the subject's 179 s is 5 s above the median. Git
span 65 s (11:55:07Z-11:56:12Z, M); hub span 18 s (11:58:12Z-11:58:30Z, B) — the 18 s
reading, not the "33 s enumerated span" in two sibling audits, per the correction at
`studies/git39-wave176-landing-1212.md:160-164` (2026-12-12). Git-clock gaps: median 6 s,
min 4 s, max 31 s, the 31 s gap sitting between git9 (11:55:41Z) and git4 (11:56:12Z);
hub gaps: median 2 s, min 2 s, max 4 s. Lags shrink monotonically across the wave because
the git clock runs at a median 6 s/commit while the hub clock runs at a median 2 s/flip — a
cadence description, labelled inference, not a measured cause and never a per-row latency.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212120209babea2 (2026-12-12, tier B): the burst_lander landed
8 git rows at 2026-12-12T11:58:12Z-11:58:30Z, zeroing the eight allocated seats (leader
probe 11:59:46Z, OPEN=0 each). The same brief reports: fill16 + fill23 rows — 35 claimed
BURST brief-404 (mirror lag) — for other seats; if a claimed row shows the same, wait for
BRIEF-MIRROR and do not rebuild the brief (this study row's own brief was readable, so the
condition does not apply here); git15 + git2 rows: FIX round-1 in flight — evidence only;
7 HELP-blocked rows still stood blocked as separate rows — **git6's blocked row is one of
them and is separate from the landed row** — and git4 carries a separate READY-flipped
blocked row not cleared by this landing; scoped landed >=801 (cycle176). One landing frees
one row, not a seat's history: this study keys by row id throughout and touches no other
row.

## Findings

1. **Squash identity is clean and chain-linked; the payload is a STUDY-note re-anchor, not
   new content.** Commit `73d0822` (2026-12-12T11:55:18Z, tier M) names git6 +
   t_261212095436573e2a, its parent is the immediately preceding wave commit (`39f1f40`,
   git39), and the parent diff is exactly two lines in
   `skills/superleader/references/delegation-briefs.md`: the STUDY-note header's row id
   (t_261212075312d919e8 -> t_261212095436573e2a) and the DATA line appending predecessor
   t_261212075312d919e8 / commit `adfdd9e` to its chain. Rule 15 ("When a brief is about to
   be handed over -> refuse to route it as it stands...", marker `<!-- exam-case: S03 -->`
   alone directly above it at line 51, one matching checklist line at line 98 ending in
   `?`) stands word for word before and after; no second rule, no renumbering. The pin test
   `tests/audit/test_delegation_briefs_s03.py` passes (5 passed, 2026-12-12). The row's
   content delta is the note's own row id: this is the same shape as the sibling git11
   landing (3 +/3 - reword in `fleet-health-doctor.md`, `studies/git11-wave176-landing-1212.md:183-196`,
   2026-12-12), two lines smaller.
2. **This payload is transient — the first transient payload in the wave-176 family, so the
   "cite the landed sha" rule is exercised, not restated.** The path still exists at HEAD
   but with blob `496b516b`, written 44m47s after the subject landed by `43a2505` (git2,
   row t_261212123020b8b05e, 2026-12-12T12:40:05Z): the same re-anchor shape, with the
   header row id moved to git2's row and the chain extended to include t_261212095436573e2a /
   `73d0822`. The landed blob `9c775fb` is reachable only through the landed commit. The
   siblings' payloads persisted unchanged at HEAD (git11's file, git39's new study file,
   `studies/git39-wave176-landing-1212.md:180-187`, 2026-12-12), so their audits could only
   restate the citation rule; any audit that reads this family's note from HEAD after
   2026-12-12T12:40:05Z attributes git2's row id to git6's landing unless it cites
   `73d0822` (blob `9c775fb`) by sha.
3. **No test pins the re-anchor lane's own claim.** `tests/audit/test_delegation_briefs_s03.py`
   asserts rule shape (rules 1-14 in order, marker placement, four-part action, checklist
   line, situation-as-trigger); the other three tests naming the path
   (`tests/test_reference_conflicts_1210.py`, `tests/test_help_blocked_taxonomy_1210.py`,
   `tests/test_evidence_sha_wave_audit_1210.py`) embed their own study text and never open
   the reference (measured 2026-12-12: grep of their assertions finds no read of
   `delegation-briefs.md`). So a lane whose entire content is the STUDY note can drift
   stale — a header row id lagging the newest landed row, or a DATA chain missing a
   predecessor — with the suite green. The note is load-bearing provenance, and currently
   nothing guards it.
4. **The lane is deep, and its commits are the honest clock.** 25 commits touch the payload
   path in `git log --all`; 9 of them carry an SL-X I-s03 or SL-X CHECK subject, 8 on
   2026-12-12 alone: `be6d135` (git1, t_2612120253202a63c4, 03:09:35Z), `eda106d` (git6,
   t_261212035309bd8349, 04:09:36Z), `4f75c7b` (git6 CHECK, t_261212045305afbb35,
   05:40:41Z), `efb463e` (git2 CHECK, t_261212055254c35898, 06:09:55Z), `2c661f4` (git6,
    t_261212065318c9d809, 07:41:03Z), `adfdd9e` (git6, t_261212075312d919e8, 09:43:09Z),
   `73d0822` (subject, 11:55:18Z), `43a2505` (git2, t_261212123020b8b05e, 12:40:05Z);
   older lane commits include `0987129` (git1, t_26121100533762da9f, 2026-12-11T02:11:44Z)
   and `b4adac0` (git11, t_261210142212e1df2f, 2026-12-10T14:54:29Z). The subject's DATA
   line names its 6 immediate predecessors, all reachable (M, verified this session). A
   seat-keyed tally would merge git1's, git2's and five git6 re-anchors into one "git6
   story"; every number here is keyed by row id.
5. **READY->LANDED latency and first-try are unmeasurable for this row** — legs 2-4 are
   NIC, the commit body is empty, and no commit besides the landed squash names the row
   (M negative). The computable intervals are filing->landed 3642 s, filing->flip 7421 s,
   landed->flip 179 s (derived M/M+B/D). Any sentence of the form "git6 landed first-try
   after a N-minute READY wait" would invent a READY second; this study writes none.
6. **The 179 s lag is cadence, not seat delay.** The git chain commits 8 rows in 65 s
   (median 6 s apart), the hub flips them in 18 s (median 2 s apart), and the lag shrinks
   monotonically 185 -> 138 s from head to tail. Quoting 179 s as a per-row READY latency
   would be the category error the sibling audits already flagged; it is a lander-cadence
   description.
7. **git6's landing does not clear git6's other rows.** The brief names git6's HELP-blocked
   row as one of the 7 still blocked (tier B, separate row, no id in clone — NIC). Seat
   landing is row-scoped: an audit keyed by seat would mark the blocked row cleared. The
   same recursion applies to this study family — this file will itself be a landing whose
   audit is honest only if keyed by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result, builder
   head sha — before the burst branch dies. For the subject row every gate-leg second is
   NIC forever from clone evidence: the commit body is empty, exactly one commit names the
   row, and no builder head is reachable, so equivalence stops at PASS-ID at tree level
   (one step below the prior wave's git4 seat, where the builder squash was reachable and
   diff byte-identical, `studies/git4-wave176-landing-1212.md`, 2026-12-12). First
   executable step: record the READY line (branch/sha/at/by) in the LANDED note or the
   landed commit body.
2. **Cite the landed sha for transient payloads — now with a live case.** The subject's
   blob `9c775fb` was superseded in place 44m47s after landing by `43a2505`, so HEAD reads
   of `delegation-briefs.md` after 2026-12-12T12:40:05Z are evidence about git2's row, not
   git6's. This family is now the canonical example (replacing restatement): cite
   `73d0822` / blob `9c775fb` whenever landing-time content of the note is claimed.
3. **Guard the re-anchor lane with a test that reads the note.** No current test opens the
   reference's STUDY note (finding 3), so its row id and DATA chain can drift with the
   suite green. Add a test asserting the note names the newest landed SL-X row id and that
   its DATA chain is a prefix-closed list of reachable commits — red on a stale header,
   green on the landed lane — before the next re-anchor wave lands.
4. **Keep the payload's own chain out of the row's gate verdict.** The payload names 6
   predecessor rows (M); those landings are evidence about their own rows, never FIX-round
   or first-try evidence for t_261212095436573e2a. This is the audit-of-an-audit trap in
   its tightest form: the payload is provenance about other rows, and the audit must not
   re-attribute it.
5. **Enumerate both clocks and report the span you actually measured.** Hub span 18 s, git
   span 65 s, lags 138-185 s (median 174 s) describing lander cadence; use the 18 s figure,
   not the 33 s in two siblings. A wave audit quoting a wrong span misprices the next wave's
   expected latency.
6. **Grade each landing in separate totals and never merge them into one "verified".**
   Subject verdict: PASS-ID at tree level (M, ancestor of HEAD, one file, row id in
   subject), payload **transient-superseded** (M — persistence graded FAIL by supersession,
   citation rule exercised), squash equivalence NIC (no builder head), READY second and
   first-try NIC, pin test green (M), no committed READY line (M).
7. **Keep seat and row apart in every fleet count.** git6 landed this row (tier B+M,
   2026-12-12) and still carries a separately blocked row (tier B); seat-keyed tallies
   would clear or double-count it — and would double-count this nine-deep re-anchor lane
   every time the same seat re-anchors.

**Winner: rule 1 first — capture the gate legs in git.** First executable step: on the next
landed wave, write a `studies/<slug>.notes` (or a section in the landed study) carrying the
READY branch/sha/at/by, the SEEN second, the FIX-check result and the builder head sha, and
commit it in the same branch the lander squashes; verify by `git log --all --grep=<row id>`
returning a second, builder-side commit whose READY sha the landed commit's body repeats.
That makes READY->LANDED a subtraction instead of a NIC.

## Sources

Reference date: the `Date:` line above (2026-12-12). Tool sources are dated within 60 days;
no proven-math class is needed here.

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_261212120209babea2 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:17Z as 3rd of 8, probe 2026-12-12T11:59:46Z OPEN=0, git6's separate blocked row, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git43-wave176-landing-1212.md` (same-wave first-flip audit: tier discipline, two-clock table shape) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git39-wave176-landing-1212.md` (same-wave mid-chain audit: persistence grading, 18 s span correction at lines 160-164, audit-of-an-audit warning) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git11-wave176-landing-1212.md` (same-wave mid-chain audit: in-place reword payload, PASS-ID discipline, `opencode.json` scope-note precedent, 368 s prior-wave median) | 2026-12-12 | tool (within 60d) |
| S5 | `superleader/land_gate.py` (`decide()`: SEEN-before-READY, no-FIX-after-READY, READY-sha legs; last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (within 60d) |
| S6 | `skills/superleader/references/delegation-briefs.md` (rule 15 at lines 51-54, marker `<!-- exam-case: S03 -->`, checklist line 98; landed state = blob `9c775fb` at `73d0822`, HEAD state = blob `496b516b`) | 2026-12-12 | tool (within 60d) |
| S7 | `tests/audit/test_delegation_briefs_s03.py` (pin test: rules 1-14 order, marker alone above rule 15, four-part action, one checklist line, situation-as-trigger; 5 passed, 2026-12-12) | 2026-12-12 | tool (within 60d) |
| S8 | `tests/test_reference_conflicts_1210.py`, `tests/test_help_blocked_taxonomy_1210.py`, `tests/test_evidence_sha_wave_audit_1210.py` (name the payload path but embed their own study text; no assertion opens the reference, measured 2026-12-12) | 2026-12-12 | tool (within 60d) |
| S9 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30) | 2026-12-10 | tool (within 60d) |
| S11 | Lane commits measured 2026-12-12 (`be6d135`, `eda106d`, `4f75c7b`, `efb463e`, `2c661f4`, `adfdd9e`, `73d0822`, `43a2505`, plus older `0987129`, `b4adac0`; 25 commits touch the path in `git log --all`) | 2026-12-12 | tool, measured (within 60d) |
| S12 | This round's git replay at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`, freeze 2026-12-12T16:36:08Z (subject commit/parent/tree/diff/blob transition/empty body/ancestor, successor diff, builder-head scan, 8-commit chain, lag/gap arithmetic, pin-test and full-suite runs) | 2026-12-12 | tool, measured (within 60d) |

12 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave176-landing-1212.md` must be >= 5;
`git status` shows only this file added by this row (pre-existing `opencode.json` edit
excluded, Scope note).

Measured 2026-12-12 by builder after this line was written:
- Brief CHECK: grep count = 76 (exit 0; >= 5 required).
- Freshness `python3 tools/study_freshness_check.py studies/git6-wave176-landing-1212.md`:
  exit 0 (dated sources all within 60 days of the 2026-12-12 reference date).
- Full suite `python3 -m pytest -q`: `5093 passed, 4 skipped, 312 xfailed in 85.01s`
  (exit 0, 2026-12-12).
- `git status --porcelain`: only ` M opencode.json` (pre-existing) plus this committed file;
  no other tracked change from this row.

## READY

READY: branch `burst/t_261212120209babea2`; sha `876a2e4` names the commit carrying this
study's body and CHECK lines above; the final commit adds only this READY line. One new file:
`studies/git6-wave176-landing-1212.md`. CHECK output (grep count 76, exit 0; freshness
exit 0; full suite `5093 passed, 4 skipped, 312 xfailed in 85.01s`) and the sha go on the
row note with the READY, per Done-when 3.

## FILES

studies/git6-wave176-landing-1212.md (new, this file only)