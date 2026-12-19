# E-model-score-retire: retire the model scoring pair nothing ranks with

Study date: 2026-12-19. Row: SL-E `E-model-score-retire.md`, seat git21, branch worktree `t_2612190658019c7868`.
Door-check note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; measured in this
checkout on 2026-12-19 it is absent (`ls tools/test_study_door.py` -> No such file or directory), the same
absence the landed rows record (`tests/test_git37_landed_batch_synchrony_wave4_1214.py:241`,
`tests/test_git19_dm_rules_topic_word_boundary_1215.py:45`). Per that precedent this note is the row's
FIRST-GO record and the operative checks are the row CHECK (`python3 -m pytest -q`), the freshness tool and
the brief's DONE-WHEN grep.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: retire `superleader/model_score.py` (scores models by score per cost, free above paid) and
  `superleader/models_dev.py` (flattens a models.dev api.json into flat records) because nothing in the live
  harness ranks with them, plus their five own test files; swap the guarded try-blocks in
  `superleader/model_filter.py:19-25` and `superleader/model_pick.py:6-12` for their `_model_score = None` /
  `_model_score_mod = None` fallback lines; inline the `models_dev` record fixture in
  `tests/test_model_filter.py`; `python3 -m pytest -q` green whole.
- BEST: follow the landed retire precedent (E-notify-retire, commits `c65ec4e7` + FIX `8e044b9e`): delete the
  modules and their own tests, answer every forced dependent with a minimal edit or deletion carrying its
  reason, and keep files other rows own as untouched as their DONE WHENs allow. Reuse-first: `model_pick`'s
  None-fallback functions (`is_free`, `cost`, `_cost_pair`, `raw_score`, `score_per_cost`) already implement
  the pair's surviving score-per-cost rule, so the pipeline's inlined score step delegates to them instead of
  rebuilding the rule; the brief's FILES stay disjoint from D-q12-harness-stamp's harness-stamping surface.
- DATA: measured in this checkout on 2026-12-19 before any edit. Baseline `python3 -m pytest -q` ->
  **6479 passed, 4 skipped, 862 xfailed in 111.51s** (this seat). Census (whole-repo grep, every string
  `model_score|models_dev`, classified by hand): the brief's importer claim is right for the live harness
  (`burst/`, `study/`, `tools/`: zero references) but incomplete for the repo -- measured importers of the
  pair: `superleader/model_filter.py:19-25` and `superleader/model_pick.py:6-12` (both guarded, named in the
  brief), `superleader/model_pipeline.py:25-45` (relative import at :32-33, UNGUARDED fallback imports at
  :44-45; call sites `models_dev.read` at :342, `model_score.score_models` at :432),
  `examples/howto_models.py:39-40`, `examples/howto_models_csv.py:30`, the brief's five test files, and
  `tests/test_model_filter.py:219`. Measured breakage when the pair vanishes: collection errors in
  `tests/test_model_pipeline.py:3`, `tests/test_model_pipeline_constraints.py:13`,
  `tests/test_model_pipeline_edge.py:13` (importing `superleader.model_pipeline` runs the unguarded fallback
  `import model_score` at `model_pipeline.py:44`), `tests/test_howto_models_csv.py:10` (imports
  `examples.howto_models_csv`, which imports the pair at :30), and subprocess failures in
  `tests/test_howto_models.py` / `tests/test_howto_models_filter.py` (they run the example, which imports the
  pair at :39-40). Delegation-attribute pins: `tests/test_model_filter_edge.py:433,438,443`
  `monkeypatch.setattr(model_filter._model_score, ...)` (the attribute is None after the swap, so setting an
  attribute on it raises) while :453 replaces the whole attribute (still valid);
  `tests/test_model_pick_edge.py:245-247` asserts `mp._model_score_mod is not None` (false after the swap).
  Surface docs: `docs/howto/models.md` teaches `models_dev.read` (:92) and `model_score.annotate` (:104) as
  kit modules; `skills/superleader/references/cost-routing.md:72` lists `model_score` and `models_dev` under
  "Enforced by". Measured constraints on the fix: no test enumerates `examples/` or `docs/howto/` (grep
  `iterdir|glob|listdir` over `tests/test_docs_*.py tests/test_example*.py tests/test_howto*.py` -> 0 hits);
  no test references `docs/howto/models.md`; `tests/test_exam_c12_free_model_price.py:60-118` pins only
  cost-routing rule 14, its marker and its checklist line, not the "Enforced by" bullet;
  `tests/test_docs.py:57-95` leak-checks `docs/next_rows` but never checks named-module existence.
  No external source is used: every claim here is read from this tree on the study date, so no FAST/methods
  window applies.
- PLAN: (1) census (done, above); (2) breakers probed by read, not assumed (done, above: every file:line);
  (3) write this study file; (4) edit per the brief's FILES; (5) edit per DECIDED below; (6) full suite +
  the brief's DONE-WHEN grep + the freshness tool; (7) checker sub-agent re-runs the checks and a reader
  sub-agent re-reads the diff against the brief; (8) hold every DONE WHEN line against measured output.
- DONE-10/10: baseline recorded above; every breaker named with file:line from a live read; each DECIDED
  names its reason; full suite green after with the count carried on the RESULT line; the brief's DONE-WHEN
  grep shown empty by its own command; freshness tool exit 0 on this file; nothing under `superleader/`
  outside `model_filter.py`, `model_pick.py` and `model_pipeline.py` edited (`model_match.py` stays per
  DONE WHEN 4).

## DECIDED (seven judgment calls the brief's FILES list does not name; each forced by a DONE WHEN line)

The brief's census ("Their only importers are the guarded try/except blocks in
superleader/model_filter.py:19-25 and superleader/model_pick.py:6-12") is measured incomplete (DATA above):
`model_pipeline.py`, the two examples and the five test files the brief names are the other importers. Its
DONE WHEN lines ("no other superleader/ module imports the pair" + "`python3 -m pytest -q` passes whole" +
"every other test in the suite is untouched") therefore cannot all hold with the FILES list alone: deleting
the pair breaks the three pipeline test files and the three how-to test files by import chain. Each decision
below takes the minimal action that keeps every DONE WHEN line true, following the landed E-notify-retire
precedent (its DECIDED: "edit three files outside FILES, each forced by DONE WHEN 3 (suite passes whole)
and minimally").

- DECIDED: edit `superleader/model_pipeline.py` (outside FILES) -- remove `model_score`/`models_dev` from
  the import block (:26-45) and keep the two attribute names as this module's own step objects:
  `models_dev.read` flattens a models.dev api.json source into flat records, and
  `model_score.score_models`/`annotate` value each matched model per task kind by score per cost, delegating
  the rule to `model_pick`'s surviving None-fallback functions plus one local unsaturated cost check that
  keeps the huge-int-cost drop (`test_model_pipeline_edge.py:150-156` pins it). Forced by DONE WHEN 1's grep
  ("no other superleader/ module imports the pair") and DONE WHEN 4 ("pytest passes whole"): the three
  pipeline test files monkeypatch `model_pipeline.models_dev.read`
  (`test_model_pipeline_edge.py:133`) and `model_pipeline.model_score.score_models` (:222-229) and pin
  `assign()`'s results, so main's bytes cannot pass once DONE WHEN 1 deletes the modules. Minimal: the call
  sites (:342, :432) keep their shape, the module docstring names the steps as this module's, and D-q12's
  harness-stamping surface inside `assign()` is untouched.
- DECIDED: edit `tests/test_model_filter_edge.py` -- remove only the three
  `monkeypatch.setattr(model_filter._model_score, ...)` blocks (:433, :438, :443), whose subject is the
  delegation to the retired module (unreachable once the None swap lands: the attribute is None); the
  `FailingScore` block (:453-462) stays byte-identical -- it replaces the whole attribute and still pins
  that a failing scoring delegate falls back to the local fields. Forced by DONE WHEN 4.
- DECIDED: edit `tests/test_model_pick_edge.py` -- `test_model_score_failure_falls_back` loses its
  delegate-is-not-None assert and method patches (:245-248, subject retired; the assert is false the moment
  the swap lands); its fallback pick assertions stay byte-identical (they pin the surviving behaviour).
  Forced by DONE WHEN 4.
- DECIDED: delete `examples/howto_models.py`, `examples/howto_models_csv.py`, `tests/test_howto_models.py`,
  `tests/test_howto_models_csv.py`, `tests/test_howto_models_filter.py` -- the pair's how-to surface: both
  examples import the pair at module level (`howto_models.py:39-40`, `howto_models_csv.py:30`) and call
  `models_dev.read`/`model_score.annotate`, so they cannot run after DONE WHEN 1, and their tests exist only
  to run them. Precedent: E-notify-retire's DECIDED deleted the chain's how-to surface for the same reason
  ("keeping them would leave an untested example importing a deleted module ... stale info the row's INTENT
  retires"). Rewriting the examples instead would keep `test_shows_all_five_steps`
  (`test_howto_models.py:56-66`) demanding the printed step names "models_dev"/"model_score" -- the names of
  modules this row deletes -- which is the stale info the INTENT exists to remove.
- DECIDED: edit `docs/howto/models.md` (keep, not delete) -- the page also documents the surviving modules
  (`leaderboard.parse`, `model_match.match`, `model_filter`, `model_pick`, `model_pipeline.assign`), so it
  is the landing-events case (a page documenting a live module is edited, per E-notify-retire), not the
  notify case (a page documenting only the dead chain is deleted). Drop the `models_dev`/`model_score`
  steps and the example references (the example is deleted), inline the fixtures, and attribute the
  free-first rule to `model_pick`, which applies the same rule in its own fallback. No test pins the page
  (DATA above).
- DECIDED: edit `skills/superleader/references/cost-routing.md:72` as a one-line delta -- drop `model_score`
  and `models_dev` from the "Enforced by" module list: a kit skill reference (loaded into every seat's
  prompt) must not name modules the row retires. `tests/test_exam_c12_free_model_price.py` pins only rule
  14, its marker and its checklist line (:60-118), not this bullet (measured).
- DECIDED: leave prose mentions in surviving files untouched -- `superleader/model_match.py:3` docstring
  (an area D file the brief keeps; E-notify-retire left prose in `webhook.py`/`outbox.py` for the same
  reason), the `tests/test_git*_*.py` docstrings (dated study prose), `docs/next_rows/E-model-score-retire.md`
  (the row's own brief), `studies/*.md` (dated records) and `cost-routing.md:5` (a dated DATA measurement).
  The brief's DONE-WHEN grep covers imports, and none of these is an import.

## Open rows left green

- D-q12-harness-stamp: `superleader/model_pipeline.py`'s harness-stamping surface inside `assign()` (the
  `_hp()`/profile/key logic) is untouched; this row's edits are confined to the import block and the two
  step objects its own DONE WHEN forces. `superleader/harness_profile.py` untouched.
- Area D (`model_match.py`): untouched (empty diff), per DONE WHEN 4 ("model_match.py stays").
- `leaderboard.py`, `leaderboard_csv.py`, `model_filter.py`'s and `model_pick.py`'s logic beyond the two
  import swaps: untouched.
