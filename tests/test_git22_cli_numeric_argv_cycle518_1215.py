"""READY-PATCH carrier for the ``cli`` huge/wrong-type argv audit.

The study note below (``STUDY_TEXT``) is the row's FIRST-GO note; the tests
pin anchors, the ten crash paths and the note's own completeness.
"""

STUDY_TEXT = r'''READY-PATCH carrier: ``cli`` crashes on huge/foreign argv numbers.

Row t_2612150939560b483c (SL-GOAL study git22, fill2 cycle518, 2026-12-15).
This is a study carrier, the shape the wave already landed (see
``tests/test_git11_fleet_command_now_huge_int_cycle516_1215.py`` and
``tests/test_git39_fleet_markdown_huge_int_cycle516_1215.py``): the brief
allocates no FILES for a production edit, and ``superleader/cli.py`` is
CLI-row-only (``docs/MASTER_GOAL.md``), so the module fix rides below as
the READY-PATCH for a CLI row. DECIDED: land ONLY this test file; every
production file stays byte-unchanged on this branch, and no GATES.md is
committed (a local one was used during the run and deleted before commit).
``tools/test_study_door.py`` does not exist in this checkout (measured
2026-12-15), so no door pass is claimed; the STUDY note below is the
house substitute. The pre-existing unstaged ``opencode.json`` harness
edit is never staged.

STUDY (FIRST-GO, written before the first body line of the carrier):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, or
  one study question to dated sources and a ranked recipe; 15-60 min with
  sub-agents; row note with evidence and a stated CHECK result. The
  blocked HELP rows on other seats are lander-side escapes: not touched.
- BEST: reuse-after-audit, gap only. The wrong-type / huge-number argv
  class is already pinned for the sibling parser
  ``fleet_command._parse_args`` (tests/test_fleet_command_edge.py:
  133-167, read 2026-12-15) and five modules already catch
  ``OverflowError`` around ``float()`` (board.py:62, meter.py:37,
  pace.py:23, retry.py:24, effort_scale.py:68, all 2026-12-15).
  ``superleader/cli.py`` is the user-facing entry point and still has the
  narrow tuple: ``float()`` casts at cli.py:147, 236, 247, 352 guarded by
  ``except (TypeError, ValueError)`` at :148, :237, :248, :353, ``int()``
  at :366 guarded at :367, an unguarded ``--agents`` ``.split(",")`` at
  :157, and ``argv = list(argv)`` at :570. No test in
  tests/test_cli*.py passes a huge number, a Fraction/inf, a non-string
  ``--agents`` or a non-iterable argv (reader sub-agent, 2026-12-15), so
  the whole public surface is unguarded.
- DATA: measured live 2026-12-15 in this checkout (direct ``cli.main``):
  ``["status","--rows","x","--now",10**400]`` raises ``OverflowError``;
  ``-10**400`` and ``Fraction(10)**400`` raise the same; ``meter --now``
  and ``meter --hours`` huge raise; ``wake --every`` huge raises;
  ``wake --max-wakes float('inf')`` raises ``OverflowError: cannot
  convert float infinity to integer``; ``status --agents 123`` raises
  ``AttributeError: 'int' object has no attribute 'split'``;
  ``cli.main(123)`` raises ``TypeError: 'int' object is not iterable``.
  The error path compounds it: ``str(10**5000)`` raises ``ValueError``
  past the 4300-digit int-to-str limit (measured 2026-12-15, Python
  3.14.4), so a plain ``except OverflowError`` plus the existing ``%s``
  still crashes while reporting the bad value.
- PLAN: (1) this carrier first, watch the five anchors pass and the ten
  defect pins fail under ``--runxfail`` while anchors pass; (2) apply the
  READY-PATCH below temporarily, watch this file pass 20/20 under
  ``--runxfail``; (3) revert ``superleader/cli.py`` so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green
  (XPASS(strict) in normal mode is the signal it landed); (4) the checker
  sub-agent runs the full suite.
- DONE-10/10: 5 anchors pass now; 10 defect pins xfail(strict) now and
  pass green with the patch; ranked recipe with a named winner and
  deciding numbers; >= 5 dated lines above; production files
  byte-unchanged on this branch; full suite green with its pass count
  stated; committed diff is this carrier only.

READY-PATCH (apply to ``superleader/cli.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) in normal mode is the
signal it landed):

    --- a/superleader/cli.py
    +++ b/superleader/cli.py
    @@ after _err, cli.py:28-30
     def _err(message):
         """Write one line to stderr."""
         sys.stderr.write(str(message).rstrip("\n") + "\n")
    +
    +
    +def _bad_value(value):
    +    """A rejected argv value as one-line text, without ever raising.
    +
    +    A huge int past the int-to-str digit limit cannot be stringified,
    +    yet the error message must still reach the user with rc 2.
    +    """
    +    try:
    +        return str(value)
    +    except Exception:  # noqa: BLE001 - no text beats a crash here
    +        return "<unprintable>"
    @@ _cmd_status --now, cli.py:147-150
             try:
                 now = float(argv[i + 1])
    -        except (TypeError, ValueError):
    -            _err("error: bad now: %s" % argv[i + 1])
    +        except (TypeError, ValueError, OverflowError):
    +            _err("error: bad now: %s" % _bad_value(argv[i + 1]))
                 return 2
    @@ _cmd_status --agents, cli.py:157
    -        agents = [a.strip() for a in argv[i + 1].split(",") if a.strip()]
    +        if not isinstance(argv[i + 1], str):
    +            _err("error: bad agents: %s" % _bad_value(argv[i + 1]))
    +            return 2
    +        agents = [a.strip() for a in argv[i + 1].split(",") if a.strip()]
    @@ _cmd_meter --now and --hours, cli.py:236-238 and 247-249
             try:
                 now = float(argv[i + 1])
    -        except (TypeError, ValueError):
    -            _err("error: bad now: %s" % argv[i + 1])
    +        except (TypeError, ValueError, OverflowError):
    +            _err("error: bad now: %s" % _bad_value(argv[i + 1]))
                 return 2
    ...
             try:
                 hours = float(argv[i + 1])
    -        except (TypeError, ValueError):
    -            _err("error: bad hours: %s" % argv[i + 1])
    +        except (TypeError, ValueError, OverflowError):
    +            _err("error: bad hours: %s" % _bad_value(argv[i + 1]))
                 return 2
    @@ _cmd_wake --every, cli.py:352-358
             try:
                 every = float(argv[i + 1])
    -        except (TypeError, ValueError):
    -            _err("error: bad seconds: %s" % argv[i + 1])
    +        except (TypeError, ValueError, OverflowError):
    +            _err("error: bad seconds: %s" % _bad_value(argv[i + 1]))
                 return 2
             if every < 0:
    -            _err("error: bad seconds: %s" % argv[i + 1])
    +            _err("error: bad seconds: %s" % _bad_value(argv[i + 1]))
                 return 2
    @@ _cmd_wake --max-wakes, cli.py:366-372
             try:
                 max_wakes = int(argv[i + 1])
    -        except (TypeError, ValueError):
    -            _err("error: bad max-wakes: %s" % argv[i + 1])
    +        except (TypeError, ValueError, OverflowError):
    +            _err("error: bad max-wakes: %s" % _bad_value(argv[i + 1]))
                 return 2
             if max_wakes < 1:
    -            _err("error: bad max-wakes: %s" % argv[i + 1])
    +            _err("error: bad max-wakes: %s" % _bad_value(argv[i + 1]))
                 return 2
    @@ main, cli.py:570
         if argv is None:
             argv = sys.argv[1:]
    -    argv = list(argv)
    +    try:
    +        argv = list(argv)
    +    except TypeError:
    +        _err("error: argv must be a sequence of arguments")
    +        return 2

    Every accepted value keeps its exact old path: the three added
    exception families only cover input that crashed, ``_bad_value`` is
    used only in messages, the ``--agents`` guard rejects only a
    non-string (the same rule fleet_command.py:225-226 already pins), and
    ``main`` still accepts ``None`` and any iterable of arguments.

Ranked recipe (deciding numbers from the live probes 2026-12-15):
1. WINNER - the guard patch above. It closes all ten pinned cases over
   seven code paths (4 float sites, 1 int site, --agents, main) and the
   error-path ``str()`` failure, while every finite/valid case keeps its
   old result (status/meter rc 0, wake range checks unchanged). Verified
   by temporarily applying it: 20/20 pass under ``--runxfail``, then
   reverted.
2. REJECTED - catch ``OverflowError`` in ``main`` around each command
   call. It leaves ``_cmd_status``/``_cmd_meter``/``_cmd_wake`` raising
   for their direct callers and turns a bad flag into a generic crash
   message instead of the flag's own "bad now/hours/seconds" text.
3. REJECTED - coerce hostile numbers to 0 or a default. ``--now 0`` and
   ``--hours 0`` are different meanings (epoch 0, empty window), so a
   silent default would change a report instead of rejecting bad input;
   the CLI already rejects string bads with rc 2 (the pinned contract at
   tests/test_fleet_command_edge.py:151-167).
4. REJECTED - reject every non-string ``--now``/``--hours``/``--every``
   like ``--agents``. int/float argv are legitimate for a programmatic
   caller and stay accepted today; only the values ``float()``/``int()``
   cannot convert are errors (class 11: no rule the brief did not ask
   for).
5. REJECTED - reuse ``agent_prompt._text`` for the message. It is a
   private helper of another module and returns "" for a huge int, which
   would print "error: bad now: " with no value; the local four-line
   ``_bad_value`` says the value is unprintable and keeps the module
   dependency-free.

Sources (read/measured 2026-12-15):
| Source | What it proved |
|---|---|
| superleader/cli.py:147-157, 236-249, 352-368, 570 | the narrow except tuples, the --agents split, the list(argv) call |
| tests/test_fleet_command_edge.py:133-167 | the fixed sibling's contract: wrong-typed argv -> clean error, rc 2 |
| superleader/fleet_command.py:215-227 | sibling catches OverflowError and guards non-string --agents |
| tests/test_agent_prompt_edge.py:340-345 | ``str(10**5000)`` raises ValueError past 4300 digits |
| tests/test_cli.py, test_cli_meter.py, test_cli_wake.py, test_cli_status_board.py | zero huge/Fraction/inf/non-string argv coverage |
| live probes (this run) | ten crash paths measured; finite status/meter/wake paths green |

Limits / unscanned scope:
- Only argv parsing was probed; the behind-flag work (board I/O, report
  building, wake loop) is covered by the existing tests and was not
  re-audited.
- ``--rows``/``--events``/``--config`` path arguments and the ``board``
  subcommand were not probed this round.
- No fleet traffic was searched for huge argv values; this audit prices
  the code path, not usage.

CHECK: ``python3 -m pytest -q tests/test_git22_cli_numeric_argv_cycle518_1215.py``
plus the full-suite ``python3 -m pytest -q``; numbers are pasted on the row.

RESULTS (measured 2026-12-15, this run): normal mode on this branch
10 passed, 10 xfailed; ``--runxfail`` on the unpatched tree 10 failed
(OverflowError at cli.py:147/236/247/352/366, AttributeError at :157,
TypeError at :570) and 10 passed; with the READY-PATCH applied
temporarily 20/20 passed, then reverted; full suite
6013 passed, 4 skipped, 769 xfailed in 74.88s.

FILES:
- tests/test_git22_cli_numeric_argv_cycle518_1215.py (new; this carrier)
- superleader/cli.py (fix; READY-PATCH above, for a CLI row)
'''

import re

import pytest

from superleader import cli

HUGE = 10 ** 400


# ---------------------------------------------------------------------------
# Anchors: valid flags keep their exact old result before and after the patch.
# ---------------------------------------------------------------------------

def _rows_file(tmp_path):
    path = tmp_path / "rows.json"
    path.write_text("[]", encoding="utf-8")
    return path


def test_anchor_finite_status_now_and_agents_still_work(tmp_path, capsys):
    """Pin: a finite --now and a normal --agents list still report, rc 0."""
    rc = cli.main(["status", "--rows", str(_rows_file(tmp_path)),
                   "--now", "1700000000", "--agents", "agent-a,agent-b"])
    out = capsys.readouterr()
    assert rc == 0, out.err
    assert "bad now" not in out.err
    assert "bad agents" not in out.err


def test_anchor_finite_meter_window_still_works(tmp_path, capsys):
    """Pin: a finite --now/--hours window still reads the log, rc 0."""
    events = tmp_path / "events.jsonl"
    events.write_text("", encoding="utf-8")
    rc = cli.main(["meter", "--events", str(events),
                   "--now", "1700000000", "--hours", "4"])
    out = capsys.readouterr()
    assert rc == 0, out.err
    assert "bad now" not in out.err
    assert "bad hours" not in out.err


def test_anchor_wake_valid_numbers_reach_the_range_checks(capsys):
    """Pin: --every 0 parses, so the rejection is --max-wakes' own range rule."""
    rc = cli.main(["wake", "--every", "0", "--max-wakes", "0"])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad max-wakes" in err
    assert "bad seconds" not in err


def test_anchor_wake_negative_every_still_rejected(capsys):
    """Pin: a parsed but negative --every is still rc 2 bad seconds."""
    rc = cli.main(["wake", "--every", "-1", "--max-wakes", "1"])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad seconds" in err


def test_anchor_unknown_command_still_usage_error(capsys):
    """Pin: a plain unknown command is still rc 2, not a crash."""
    rc = cli.main(["frobnicate"])
    err = capsys.readouterr().err
    assert rc == 2
    assert "usage" in err


# ---------------------------------------------------------------------------
# Defect pins: desired behaviour, failing until the READY-PATCH lands.
# ---------------------------------------------------------------------------

xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH pending: cli.py numeric argv guards miss "
           "OverflowError/non-iterable input (fill2 cycle518 git22)",
)


@xfail_patch
def test_pin_status_huge_int_now_is_rc2(tmp_path, capsys):
    """FOUND BUG: status --now 10**400 raises OverflowError, not rc 2."""
    rc = cli.main(["status", "--rows", str(_rows_file(tmp_path)),
                   "--now", HUGE])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad now" in err


@xfail_patch
def test_pin_status_negative_huge_int_now_is_rc2(tmp_path, capsys):
    """FOUND BUG: status --now -10**400 raises OverflowError."""
    rc = cli.main(["status", "--rows", str(_rows_file(tmp_path)),
                   "--now", -HUGE])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad now" in err


@xfail_patch
def test_pin_status_huge_fraction_now_is_rc2(tmp_path, capsys):
    """FOUND BUG: a huge Fraction --now raises OverflowError (same class)."""
    from fractions import Fraction
    rc = cli.main(["status", "--rows", str(_rows_file(tmp_path)),
                   "--now", Fraction(10) ** 400])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad now" in err


@xfail_patch
def test_pin_status_unprintable_now_still_reports(tmp_path, capsys):
    """FOUND BUG: the error message itself calls str(10**5000) -> ValueError."""
    rc = cli.main(["status", "--rows", str(_rows_file(tmp_path)),
                   "--now", 10 ** 5000])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad now" in err


@xfail_patch
def test_pin_meter_huge_int_now_is_rc2(tmp_path, capsys):
    """FOUND BUG: meter --now 10**400 raises OverflowError, not rc 2."""
    events = tmp_path / "events.jsonl"
    events.write_text("", encoding="utf-8")
    rc = cli.main(["meter", "--events", str(events), "--now", HUGE])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad now" in err


@xfail_patch
def test_pin_meter_huge_int_hours_is_rc2(tmp_path, capsys):
    """FOUND BUG: meter --hours 10**400 raises OverflowError, not rc 2."""
    events = tmp_path / "events.jsonl"
    events.write_text("", encoding="utf-8")
    rc = cli.main(["meter", "--events", str(events), "--hours", HUGE])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad hours" in err


@xfail_patch
def test_pin_wake_huge_int_every_is_rc2(capsys):
    """FOUND BUG: wake --every 10**400 raises OverflowError, not rc 2."""
    rc = cli.main(["wake", "--every", HUGE])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad seconds" in err


@xfail_patch
def test_pin_wake_infinite_max_wakes_is_rc2(capsys):
    """FOUND BUG: wake --max-wakes inf raises OverflowError from int()."""
    rc = cli.main(["wake", "--max-wakes", float("inf")])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad max-wakes" in err


@xfail_patch
def test_pin_non_string_agents_is_rc2(tmp_path, capsys):
    """FOUND BUG: status --agents 123 raises AttributeError on .split."""
    rc = cli.main(["status", "--rows", str(_rows_file(tmp_path)),
                   "--agents", 123])
    err = capsys.readouterr().err
    assert rc == 2
    assert "bad agents" in err


@xfail_patch
def test_pin_main_non_iterable_argv_is_rc2(capsys):
    """FOUND BUG: cli.main(123) raises TypeError instead of returning rc 2."""
    rc = cli.main(123)
    err = capsys.readouterr().err
    assert rc == 2
    assert "argv" in err


# ---------------------------------------------------------------------------
# Self-checks on the embedded study note.
# ---------------------------------------------------------------------------

def test_study_note_five_parts_present():
    """The FIRST-GO note must carry all five parts."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_study_note_has_at_least_five_dated_lines():
    """The brief asks for dated evidence."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_study_note_names_the_evidence_and_the_recipe():
    """The note must name the fix, the sibling contract and its recipe."""
    for token in ("READY-PATCH", "OverflowError", "Ranked recipe",
                  "superleader/cli.py:147", "bad now", "10**5000"):
        assert token in STUDY_TEXT, token


def test_study_note_has_no_leak_literal():
    """No e-mail, home path or key-shaped text in the committed note."""
    at = chr(64)
    email_re = re.compile(
        r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


def test_class_claim_float_of_huge_int_raises_overflow():
    """Why the pins exist, independent of cli: float() has a range limit."""
    with pytest.raises(OverflowError):
        float(HUGE)
