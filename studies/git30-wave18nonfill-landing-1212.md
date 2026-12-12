# git30 wave-18 non-fill landing audit: the LANDED sha is real, the studies path is not there

Slug: `git30-wave18nonfill-landing-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_261212015036d91763
Landed row audited: `t_2612120045381a6e6a` · LANDED sha `5cb2a0a11068` (hub note 2026-12-12T01:43:02Z, brief-supplied)

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-wave18nonfill-landing-1212.md` auditing
  this seat's landed row `t_2612120045381a6e6a`: full note chain
  (SEEN/BURST/mirror → READY → LANDED sha/at), READY→LANDED latency,
  first-try or not, then ≥5 dated sources and a ranked fleet lesson
  (first = do first). Verify squash equivalence of the LANDED sha myself;
  do not assume it. Stand-down first if the same file landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies: read the
  landing commit and its parent chain in this clone with `git show` /
  `git log --first-parent`, keep committer time, hub LANDED note time, and
  the row-id-derived clock in separate columns, and mark every hub figure
  brief-supplied (B) where the clone holds no board DB. Extend what exists:
  the landed carrier for this row, `tests/test_wave18_nonfill_rest_1210.py`,
  is read as the landed study text (embedded `STUDY_TEXT`), not re-derived.
- DATA: Measured in this clone 2026-12-12: `git show` for `5cb2a0a11068`
  (subject, committer time, parent, single added file), blob equality of
  that file at the landed commit and at HEAD, `git log --all --name-only`
  occurrence counts for both delivery paths, the 23-commit first-parent
  block on main for the whole cohort, and stand-down checks (target slug
  absent: glob and `git log --all -- studies/git30-wave18nonfill-landing-1212.md`
  both empty, 2026-12-12). Brief-supplied (B): hub LANDED instants and the
  01:49:57Z leader probe. No board DB in clone: no SEEN/BURST/mirror/READY
  timestamps for this row exist in-tree (repo grep for the row id hits only
  the carrier test), so READY→LANDED latency is reported as not computable,
  never proxied silently. Freeze times: cohort committer window
  2026-12-12T01:39:23Z–01:40:17Z, hub LANDED window
  2026-12-12T01:42:24Z–01:43:19Z, leader probe 2026-12-12T01:49:57Z (B).
- PLAN: (1) stand-down slug check; (2) verify the LANDED sha on main —
  ancestor, parent, files, blob at HEAD vs at landing; (3) rebuild the
  23-row cohort in both clocks and compare order, lags, and delivery paths;
  (4) tabulate this row's chain with unknowns stated; (5) rank the fleet
  lesson. DONE-10/10 decides.
- DONE-10/10: only `studies/git30-wave18nonfill-landing-1212.md` added
  (`git status` clean otherwise, harness config edit restored);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 on this file;
  ≥5 dated Sources inside threshold (freshness checker exit 0);
  evidence tables carry row ids, shas, and timestamps with freezes stated;
  ranked conclusion with rule 1 = do first; full suite
  `python3 -m pytest -q` green, pass count on the RESULT line;
  READY note (branch/sha + CHECK output) on the row.

## Question

For git30's landed row `t_2612120045381a6e6a` (LANDED `5cb2a0a11068`,
2026-12-12T01:43:02Z B): what does the in-clone evidence actually prove —
note chain, READY→LANDED latency, first-try status, and squash equivalence
— and what is the one fleet check that would have caught this wave's
delivery anomaly before the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_2612120045381a6e6a` | brief allocation 2026-12-12 (B); carrier `STUDY_TEXT` header (`tests/test_wave18_nonfill_rest_1210.py:66`) |
| Row-id-derived instant | 2026-12-12T00:45:38Z | derived from the id digits (`261212`+`004538`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | repo grep for the row id: 3 hits, all in the carrier test (lines 66, 294, 414); no board DB in clone |
| READY at/by | not in clone | carrier records no READY instant for this row; hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | `5cb2a0a110685f7aa5f52b01b8a735e1b10df3dd` | measured `git show` 2026-12-12: subject `SL-GOAL study wave18-nonfill-rest-1210 [fill27] (burst agent git30, row t_2612120045381a6e6a)` |
| Committer time | 2026-12-12T01:40:00Z | measured (`2026-12-11T20:40:00-05:00`); git-push clock, kept separate |
| Parent | `d4f9f656ecd4` (git24's landing) | measured `git show`; linear first-parent chain, no merge commit |
| Files in landing commit | `A tests/test_wave18_nonfill_rest_1210.py` only (481 insertions) | measured `git show --name-status` |
| Hub LANDED note | 2026-12-12T01:43:02Z, position 16 of 23 | brief-supplied (B); committer→hub lag **182s** recomputed this run |
| Squash equivalence | verified, not assumed | commit is an ancestor of `main` and of HEAD; carrier blob at landing `afe5265cb83afce1fba16656859136ad6bcb2745` == blob at HEAD (measured 2026-12-12) |
| Allocated studies path | `studies/wave18-nonfill-rest-1210.md` **absent** | measured: 0 occurrences in `git log --all --name-only`; file not on disk. The study landed **only embedded** as `STUDY_TEXT` in the carrier (lines 63–383), pinned by an `xfail(strict=True)` test (lines 477–481) that XPASSes if the file is ever materialised verbatim |
| Proxy clocks (derived, not READY latency) | row-id→committer 3262s; row-id→hub LANDED 3444s | recomputed 2026-12-12 from the derived instant above; never quoted as READY→LANDED |
| First-try? | no in-repo FIX commit; hub state unknown | `git log --all -- tests/test_wave18_nonfill_rest_1210.py` = exactly 1 commit; carrier RESULTS (lines 41–45) record its own red→green self-test before landing. The brief names git5/git14/git41 as the FIX→todo context rows, not git30 (B) — but a hub FIX note, if any, is not in this clone, so "first-try on the hub axis" is **unproven**, stated plainly |

The delivery-form anomaly is documented by the carrier itself, before any
FIX (`tests/test_wave18_nonfill_rest_1210.py:31-39`): the earlier brief's
prose FILES section made `files_of` return `["One"]` / `["git30"]`, never
the study path (measured there against `superleader/files_disjoint.py`),
so the seat delivered a READY-PATCH carrier for the lead to write to the
studies path. That write never happened in git history: the studies path
has 0 occurrences in all history (measured above), while every other
SL-GOAL study in this cohort landed its `studies/*.md` directly (E2).

### E2 — The 23-row cohort in both clocks (hub B, committer measured 2026-12-12)

All 23 brief-listed LANDED shas exist on `main`, in first-parent order
identical to hub LANDED order (23/23 concordant, recomputed 2026-12-12).
Committer window 2026-12-12T01:39:23Z–01:40:17Z (54s); hub window
2026-12-12T01:42:24Z–01:43:19Z (55s). Lag (hub − committer): min 177s,
max 182s, median 180s, mean 180.04s — essentially flat, unlike the
2026-12-11 wave-18 sweep (317s→189s) the landed study itself audited.

| Pos | Seat | LANDED sha | Hub LANDED 2026-12-12 (B) | Committer UTC (measured) | Lag | Landed path(s) |
|---|---|---|---|---|---|---|
| 1 | git9 | `6e1880cfd509` | 01:42:24Z | 01:39:23Z | 181s | docs/… |
| 2 | git49 | `98f054574295` | 01:42:26Z | 01:39:25Z | 181s | studies/throughput-1818-update-1210.md |
| 3 | git38 | `8be1396346d5` | 01:42:29Z | 01:39:27Z | 182s | studies/own-claim-land-wave18-1210.md |
| 4 | git22 | `f7a66787a5b7` | 01:42:31Z | 01:39:30Z | 181s | studies/own-wave18-other-rows-1210.md |
| 5 | git2 | `159dda8d6eb3` | 01:42:34Z | 01:39:33Z | 181s | studies/claim-expiry-todo-flips-1210.md |
| 6 | git28 | `5b8b09c47b64` | 01:42:36Z | 01:39:36Z | 180s | studies/own-two-row-update-1210.md |
| 7 | git27 | `a5d18746708a` | 01:42:39Z | 01:39:39Z | 180s | studies/… + tests/… |
| 8 | git25 | `87faff5f5fa3` | 01:42:41Z | 01:39:41Z | 180s | studies/own-fill12-burst-mid-1210.md |
| 9 | git26 | `21ebbb8d138f` | 01:42:44Z | 01:39:45Z | 179s | studies/own-r3-full-journey-update-1210.md |
| 10 | git12 | `be3d159d8780` | 01:42:47Z | 01:39:48Z | 179s | studies/zero-seat-recovery-1210.md |
| 11 | git1 | `e3486638b0cb` | 01:42:49Z | 01:39:50Z | 179s | studies/overnight-wave-accounting-1210.md |
| 12 | git23 | `3c742d487693` | 01:42:51Z | 01:39:52Z | 179s | studies/own-r3-to-wave18-1210.md |
| 13 | git7 | `fd738b38feb9` | 01:42:54Z | 01:39:54Z | 180s | studies/overnight-feeder-lands-1210.md |
| 14 | git50 | `36fcd0ae3e73` | 01:42:57Z | 01:39:56Z | 181s | studies/own-mirror-chain-wave18-1210.md |
| 15 | git24 | `d4f9f656ecd4` | 01:42:59Z | 01:39:58Z | 181s | studies/own-fill12-burst-first-1210.md |
| 16 | **git30** | **`5cb2a0a11068`** | **01:43:02Z** | **01:40:00Z** | **182s** | **tests/test_wave18_nonfill_rest_1210.py (carrier only)** |
| 17 | git29 | `adfdcc628796` | 01:43:04Z | 01:40:07Z | 177s | studies/mirror-absence-cohort-1210.md |
| 18 | git10 | `ea076dbd4182` | 01:43:07Z | 01:40:09Z | 178s | studies/own-planr27-landing-1210.md |
| 19 | git4 | `f6a726079911` | 01:43:09Z | 01:40:11Z | 178s | studies/own-help-to-ready-1210.md |
| 20 | git3 | `dd02060e10a7` | 01:43:11Z | 01:40:12Z | 179s | skills/…/verification-landing.md |
| 21 | git8 | `e3fb2b3b81f5` | 01:43:14Z | 01:40:14Z | 180s | studies/own-r27-landing-1210.md |
| 22 | git1 | `03c3e1340312` | 01:43:17Z | 01:40:16Z | 181s | skills/…/memory-playbook.md |
| 23 | git2 | `b2ce2e3a36b6` | 01:43:19Z | 01:40:17Z | 182s | skills/…/cost-routing.md |

Delivery census over the 23 (measured 2026-12-12): direct `studies/*.md`
×18 (git27 also adds its test), carrier-only study ×1 (git30, row 16),
non-study docs/skills ×4 (git9, git3, git1 second row, git2 second row).
Git30 is the **only** SL-GOAL study in the wave whose landed commit does
not create its allocated `studies/*.md` path — and the only one whose
allocated path still does not exist afterwards (E1). One timing anomaly,
reported without a trend claim: the git30→git29 committer gap is 7s
(cohort gaps otherwise 1–4s, median 2s) while the hub gap is 2s, so the
lag dips 182s→177s at position 17 and climbs back to 182s by position 23.

Same-seat precedent, measured: git30's previous wave study also landed
carrier-only — commit `02aa311d6ef1`, committer 2026-12-11T11:45:02Z,
adding only `tests/test_wave18_nonfill_composition_1210.py`. The carrier
form is this seat's habit across both waves, which is exactly why the
path check (rule 1) must not be seat-relative.

### E3 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for `t_2612120045381a6e6a`: **not computable**
  (0 publishable READY instants in clone; E1). The computable clocks are
  committer→hub = 182s (position 16, cohort range 177–182s) and the two
  derived row-id proxies (3262s / 3444s). Quoting any proxy as READY
  latency would manufacture a number the notes do not contain — the same
  clock-pooling failure the landed study's own rule 4 (carrier lines
  327–332) warns against.
- First-try: in-repo evidence is a single landing commit with a recorded
  red→green self-test (carrier lines 41–45) and no FIX-context naming in
  the brief (B). Hub-axis first-try (no FIX note ever posted) cannot be
  proven from this clone. Both halves are reported; neither is rounded up.

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill21, git30): allocation, cohort shas/hub instants, freeze probe | 2026-12-12 | row `t_261212015036d91763` brief (hub) | Question, E2 hub column (B), freezes |
| S2 | Landed commit for `t_2612120045381a6e6a`, measured with `git show` | 2026-12-12 | `5cb2a0a110685f7aa5f52b01b8a735e1b10df3dd` (committer 2026-12-12T01:40:00Z) | E1 chain, parent, files, blob |
| S3 | Landed carrier embedding the study text, with DECIDED/RESULTS and xfail pin | 2026-12-12 | `tests/test_wave18_nonfill_rest_1210.py:31-45,63-383,477-481` | Delivery-form rationale, embedded study, first-try self-test record |
| S4 | Cohort landing block, first-parent on main, measured with `git log`/`git show` | 2026-12-12 | 23 shas in E2 (window 2026-12-12T01:39:23Z–01:40:17Z) | E2 order concordance, lags, delivery census |
| S5 | Same-seat predecessor carrier (wave-18 composition, fill17) | 2026-12-11 | commit `02aa311d6ef12041b6548ab9c22bb73a85fde6e8` (committer 2026-12-11T11:45:02Z), `tests/test_wave18_nonfill_composition_1210.py` | Seat-habit precedent (E2) |
| S6 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py:4-8,30` | Thresholds, GATES/check discipline |
| S7 | Landing-recovery study format precedent (git41) | 2026-12-10 | commit `1f6d05ececd68c98bf404de86d2a8ecd5f7289b7`, `studies/git41-landing-recovery-recipe-1210.md` | STUDY-note + evidence-table form reused |

Seven dated sources, 2026-12-10 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Hub LANDED instants are brief-supplied
(B) in the tables, not in-tree sources; committer times, shas, paths, and
blob equality are measured in this clone on 2026-12-12.

## Findings: ranked fleet lesson (first = do first)

1. **Verify the deliverable at its allocated path, not by sha, subject, or
   row flip — do this first.** Row `t_2612120045381a6e6a` flipped LANDED
   with a real, main-ancestor, blob-stable commit (`5cb2a0a11068`), yet
   its allocated `studies/wave18-nonfill-rest-1210.md` never entered git
   history (0 occurrences, E1) because the study rode embedded in a test
   carrier awaiting a lead write that no check enforced. The lander-side
   check is one line at flip time: the allocated path exists in the
   landed tree (or, for a carrier, the embedded text byte-equals the
   file — the carrier's own xfail pin already encodes exactly this).
   A LANDED note without that path check certifies the wrong artifact.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E3); only
   committer→hub (182s) and derived row-id proxies (3262s/3444s) exist,
   on different clocks. One `READY <at>` field in the lander note makes
   (the kit's FIRST-GO/S01) latency an evidence table instead of a
   reconstruction per seat.
3. **Cross-check hub order against first-parent order at freeze.** Here
   they agree 23/23 and place git30 at position 16 in both clocks (E2) —
   a cheap concordance that would flag a misattributed sha or a
   mis-ordered note batch instantly. Report the lag distribution
   (177–182s, median 180s), not a sweep story: this wave's lag is flat,
   and the single 7s committer gap at git30→git29 is an anomaly to note,
   not a trend to fit.
4. **Treat delivery form as a measured decision, never a seat habit.**
   Git30 landed carrier-only in two consecutive waves (E2 precedent);
   18 of 19 studies in this wave landed direct `studies/*.md`. The
   carrier was justified when `files_of` measurably could not return the
   path (carrier DECIDED, lines 31–39) — that justification must be
   re-measured per brief (`files_of` on the actual FILES text), because
   a prose FILES section and a path FILES section need opposite forms.
   DECIDED for this row: this brief's CHANGE ONLY names the studies file
   directly, so this study lands as the file itself, no carrier.
5. **State first-try at its proven coverage.** Single in-repo commit +
   recorded red→green self-test proves no in-repo FIX round; it does not
   prove no hub FIX note (E3). Quote both halves or neither — "landed
   first-try in git; hub note chain not in clone" is the honest form.

**Winner: rule 1 first** — it is the only step that would have caught
this wave's one real defect (a LANDED study whose file does not exist)
at flip time, and it costs one path-existence check in the lander
instead of one audit per seat afterwards.

Honest negatives: SEEN/BURST/mirror/READY instants and any hub FIX state
for `t_2612120045381a6e6a` are absent from this clone (E1/E3); the
row-id-derived instant is labelled derived wherever used. Hub LANDED
instants are brief-supplied (B) and were cross-checked only for order
and lag consistency against measured committer times (E2), not against
a hub DB. Whether the lead materialised the embedded study outside git
is unknowable from this clone and is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave18nonfill-landing-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave18nonfill-landing-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-wave18nonfill-landing-1212.md` (harness config edit
  restored before commit, never committed; local gates file kept
  outside the repo and removed from the tree).

## FILES

studies/git30-wave18nonfill-landing-1212.md (new)

## READY line

READY burst/t_261212015036d91763 — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.
