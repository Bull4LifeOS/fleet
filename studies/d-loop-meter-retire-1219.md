# D-loop-meter-retire: STUDY note (row t_261219144147aae7df, builder git26, 2026-12-19)

FIRST-GO note, written before the first code edit of this row. The kit names
``tools/test_study_door.py`` as the door check; it does not exist in this
checkout (measured 2026-12-19: ``tools/`` holds only ``study_freshness_check.py``),
so per the git22/git29/git49 carrier precedent this note lives here.

- ASKS: retire ``superleader/loop.py`` (one lead wake: read assigned/open
  rows, ``wake.plan``, claim, post one WAKE note) and ``superleader/meter.py``
  (waste meters over the kit's own events log: idle minutes, busy-with-no-gain,
  per-agent summary) and every import, call site, test, doc line and pin that
  exists only to feed them, keeping the fleet report shape and the whole suite
  green.
- BEST: reuse-after-audit, gap only. The live harness already does both jobs:
  each runner seat claims/works/posts in its own continuous loop
  (``burst/supervisor.py`` agent_loop reads the board, claims, runs each row)
  and the fleet's waste meters come from the supervisor's per-turn log lines
  that the engine's runner_goodput tool reads. The kit CLI's ``wake``/``meter``
  commands are the only callers of the two modules outside tests (read
  2026-12-19: ``superleader/cli.py:20-22`` imports, ``_cmd_meter`` :215-288,
  ``_cmd_wake`` :321-450 with helpers ``_format_wake_time`` :291-296 and
  ``_wake_error_text`` :299-318, dispatch :593-596; no workflow line runs that
  CLI - ``superleader_burst.yml`` runs ``python3 burst/supervisor.py``,
  ``study_workers.yml`` runs ``python3 study/worker.py``). The fleet renderers
  reach the meter through guarded imports that already fall back when it is
  absent (``fleet_data.py:28-34`` ``_meter_mod``, ``fleet_html.py:13-16`` and
  ``fleet_markdown.py:12-15`` ``_meter``, ``models_dev.py:23-29``), so the
  renderers keep working once the two sections are computed in-module.
- DATA: measured live 2026-12-19 in this checkout (reads and greps, stdlib):
  - ``fleet_data.collect`` (:421-601) builds ``idle_minutes`` (:534-550) and
    ``busy_agents``/``busy_no_gain`` (:552-568, :577-579) from ``_meter_mod``;
    its linear-time twin ``_idle_minutes_fast`` (:391-418) already computes
    idle in O(n) and is used above ``_IDLE_FAST_THRESHOLD`` = 1000 events
    (:388, :537). ``meter.idle_minutes`` (meter.py:140-196) is the quadratic
    oracle; ``meter.busy_no_gain`` (meter.py:199-244) is a window scan:
    cutoff ``now - hours*3600``, ``start``/``end`` inside the window with no
    ``row_done`` in it, sorted by name, damaged records skipped.
  - Test oracle values (computed from meter.py semantics, cross-checked
    against the git5 carrier's measured note, tests/test_git5...:16-23):
    two-agent log (a idle t=0 -> start t=600; b idle t=100 -> start t=400) at
    now=2000 gives idle ``{'a': 10.0, 'b': 5.0}``; a one-agent log (a idle
    t=0 -> start t=600) at now=1000 gives ``{'a': 10.0}``; empty inputs give
    ``{}`` and ``[]``.
  - ``tests/test_fleet_data_edge.py:269-289`` monkeypatches
    ``fleet_data._meter_mod`` (not in the brief's FILES, but it breaks when
    the import block goes - the whole-suite-pass requirement decides it);
    ``tests/test_fleet_html_edge.py:10`` imports ``superleader.meter`` at
    module level and :282-319 are the two meter-monkeypatch tests;
    ``tests/test_fleet_markdown_edge.py:147-157`` is the meter part of
    ``test_injected_failures_do_not_crash``; ``examples/walkthrough.py:22``
    imports loop and only ``tests/test_walkthrough.py`` runs it (deleted with
    the row; examples/ is not a feeder-admitted path, so the demo stays an
    orphan per the brief).
  - ``git grep -nE "import (loop|meter)\b" -- superleader`` on the pre-edit
    tree prints 8 lines: cli.py:21-22, fleet_data.py:29/32, fleet_html.py:14,
    fleet_markdown.py:13, models_dev.py:24/27. The brief forbids touching
    models_dev.py (the fed E-model-score-retire row, round 70, deletes it and
    its guarded block already ends in the ``_meter = None`` fallback), so
    after this row the grep can only still print those two models_dev.py
    lines; every line from the files this row owns is gone (DECIDED, see
    below).
- PLAN: (1) this note; (2) cli.py: drop the events/loop/meter imports
  (:20-22), ``_cmd_meter``, ``_cmd_wake`` and its two wake-only helpers, the
  two dispatch lines, and the now-unused ``import os``; verify
  ``c.main(['--version']) == 0``; (3) fleet_data.py: drop the ``_meter_mod``
  block, compute idle from ``_idle_minutes_fast`` at every log size (drop the
  now-meaningless threshold), add a local ``_busy_no_gain`` window scan with
  the same semantics as the meter's, keep the report dict shape; (4)
  fleet_html.py / fleet_markdown.py: drop the guarded meter imports and the
  idle-from-events fallback blocks (the primary ``idle``-key path stays);
  (5) delete loop.py, meter.py and the eight named test files; edit
  test_events.py (import + four tests), test_fleet_data.py (import + two
  oracle asserts inline + one new busy-window test for the new function),
  test_git5 (import + oracle values inline), test_git22 (seven meter/wake
  test functions), test_fleet_html_edge.py (import + two tests),
  test_fleet_markdown_edge.py (meter part of one test),
  test_fleet_data_edge.py (the two ``_meter_mod`` monkeypatch lines -
  necessary consequence, see DATA); (6) docs/howto/landing-events.md: drop
  every loop.py/meter.py mention (writer bullet, readers line, the two loop
  table rows become reserved like the end row, the meter example lines, the
  ``superleader meter`` command line, the checklist reader line) and
  test_docs_landing_events.py: EXPECTED start/idle -> (None, ()), readers
  assertion drops "meter.py"; (7) full suite green; (8) checker runs the row's
  checks, reader re-reads the diff against the brief.
- DONE-10/10: (1) loop.py and meter.py deleted and the version check passes;
  (2) ``git grep -nE "import (loop|meter)\b" -- superleader`` prints nothing
  from the files this row owns (models_dev.py's two guarded lines are the fed
  E row's to delete - brief forbids touching it); (3) fleet_data keeps its
  report shape with idle from its own twin at every size and busy from its own
  window scan, the new function tested; (4) the two renderers keep their
  primary idle path and lose the meter fallback; (5) the doc keeps its
  landing_events sections and names no retired module, its tests stay green;
  (6) every named test file deleted or edited exactly as briefed, the
  consequential test_fleet_data_edge.py edit minimal; (7) ``python -m pytest
  -q`` passes whole with its count; (8) every added function has a test;
  (9) no key/token/password, no names of people/accounts/companies in the
  diff; (10) models_dev.py, examples/walkthrough.py and every unnamed file
  byte-unchanged.

DECIDED: the grep DONE WHEN line vs "models_dev.py is untouched" cannot both
hold byte-for-byte on this branch, because the fed E row (round 70) has not
landed here yet (models_dev.py exists at HEAD, measured 2026-12-19). The
brief names the no-touch rule twice and gives the reason (the guarded block
already falls back to ``_meter = None``), so the no-touch rule decides: the
row removes every import/call/test/doc mention it owns and leaves the two
models_dev.py guarded lines for the E row; the residual grep output is
reported with its exact lines rather than hidden or "fixed" by touching a
file the brief forbids.

DECIDED (consequential test edits outside the brief's FILES, forced by the
whole-suite-pass requirement once the modules are gone; each keeps the
test's own intent and was found by the suite, not guessed):
1. ``tests/test_fleet_data_edge.py`` monkeypatched ``fleet_data._meter_mod``
   in ``test_injected_meter_and_status_failures_are_swallowed``; the meter
   half of that test is retired (the status half stays, the test is renamed
   ``test_injected_status_failure_is_swallowed``).
2. ``tests/test_fleet_markdown_edge.py::test_nan_inf_and_bool_timestamps_do_not_poison_rate``
   had a second render pinning the removed idle-from-events meter fallback
   (``- agent-a: 0 minutes`` from an events log with NaN ``now``); that
   block is removed, the test keeps its rate-path bug and name.
3. ``tests/test_landing_events.py`` imported ``meter`` in a multi-line
   ``from superleader import (...)`` block (missed by single-line greps; an
   AST scan of every ``*.py`` found exactly three remaining import sites:
   this one, ``examples/walkthrough.py:22`` - the brief's kept orphan - and
   ``models_dev.py:27`` - the E row's); ``test_fleet_views_read_the_recorded_log``
   now pins the same facts (agent rostered, no idle minutes, one row landed)
   through ``fleet_data.collect``, the surviving reader, instead of the
   removed ``meter.summary``.
4. ``tests/test_git22_fleet_data_idle_minutes_huge_int_cycle495.py`` (the
   huge-int idle-conversion carrier) monkeypatched ``fleet_data._meter_mod``
   in its three anchors and three xfail pins; the six targets are retargeted
   to ``fleet_data._idle_minutes_fast`` (the surviving injection point for
   the idle dict). The audited defect - ``float(10**400)`` raising
   OverflowError in the coercion loop, whose except clause is
   ``(TypeError, ValueError)`` - is unchanged, so the pins still fail red
   and the READY-PATCH (add OverflowError to that clause) still applies.
5. ``skills/superleader/SKILL.md`` named ``superleader wake`` and
   ``superleader meter`` in its command-line paragraph;
   ``tests/test_skill.py::test_skill_commands_are_cli_commands`` enforces
   that every backticked command is a real ``if cmd ==`` dispatch in
   cli.py, so both mentions are removed (``status`` stays, rephrased as
   "for the fleet's state"); the front-matter description keeps the word
   "wake" (``test_description_names_the_four_uses`` requires it) and the
   skill's own ``references/loop.md`` table row is untouched (it is the
   skill's reference page, not ``superleader/loop.py``).
6. ``tests/test_validate_next_rows.py``'s embedded MANIFEST_TEXT still
   listed ``superleader/loop.py`` and ``superleader/meter.py`` as FILES
   entries; the test's own codified retirement precedent (``retired =
   {"superleader/pace.py"}`` for F-pace-retire, same date) decides it: the
   two dead paths join the ``retired`` set (asserted absent), the 98-entry
   count and the historical prose lines inside the embedded artifacts stay.
