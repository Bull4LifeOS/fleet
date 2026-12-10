"""Tests for ``tools/lander_round_report.py`` (row t_26121014192989cd62, git42).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: build ``tools/lander_round_report.py`` to selftest per the brief's
  git42 line: input a board rows export carrying lander notes; output per
  row: rounds, grounds (the FIX reasons), final verdict; ``--selftest``
  exits 0. Done-when 4 applies: ``--selftest`` green on synthetic fixtures
  including one hand-recomputed expected value matched exactly, this
  pytest file green, one real-shape run recorded. Stdlib only, no network.
- BEST: reuse-after-audit, not rewrite. Searched first (reader sub-agent):
  no lander-rounds/grounds report exists in this clone. Closest houses to
  mirror: ``tests/test_row_yield_report.py`` / ``tests/test_sl_measures_summary.py``
  (landed tool rows), ``superleader/board_transfer.py`` (canonical export =
  JSON list; note keys notes/note/comments, note-text keys
  text/note/body/message/content/comment), ``superleader/ready_note.py``
  (READY/FIX/LANDED/SEEN kind spelling; FIXED and READY-PATCH are not
  kinds), ``superleader/land_gate.py`` (FIX after READY holds - rule K05).
  The prior attempt at commit ``744867da`` (reset by the supervisor after
  the lander FIX below) is audited and kept as the READY-PATCH code.
- DATA: hand-recomputed fixture, counted by hand before any code: row A
  notes [READY b s1, FIX(round1) "tests fail", READY b s2, LANDED] ->
  rounds 2 (2 READY notes, explicit round 1), ready 2, fix 1, grounds
  exactly "tests fail on parser", verdict LANDED (last decisive note).
  Row B [READY, FIX "late import"] -> rounds 1, verdict FIX (FIX after
  READY, K05). Row C [FIX [burst_lander round 3] "missing CHECK"] with no
  READY in the export -> rounds 3 (explicit marker), verdict FIX. Row D
  no notes, status done -> rounds 0, grounds "-", verdict LANDED (status
  fallback). Baseline before this file: ``3650 passed, 6 skipped,
  100 xfailed``. ``pytest.ini`` collects ``tests/`` only, so a
  ``tools/test_*.py`` would silently never run in the suite.
- PLAN: this test file first (red: implementation between the markers
  not yet inserted) -> insert the audited implementation between the
  READY-PATCH markers -> file green + ``--selftest`` green -> temporarily
  apply the patch at ``tools/lander_round_report.py`` and run the brief
  CHECK verbatim -> remove ``tools/`` again (this branch lands test-only)
  -> real-shape synthetic board export run -> checker sub-agent re-runs
  the brief CHECK equivalents and the full suite.
- DONE-10/10: hand values above asserted exactly (summarize dicts and
  full TSV lines); FIXED/READY-PATCH non-kinds pinned; grounds marker
  stripping pinned; events-nested and CSV ``||`` note shapes pinned;
  missing/invalid/no-args exit 2 pinned; one synthetic-but-realistic
  board export run recorded; full suite green; diff lists only this file.

FIX round 1 (lead: "changed files outside the brief's FILES:
``tools/lander_round_report.py`` [burst_lander round 1]"): verified live
- ``superleader/files_disjoint.files_of`` on this brief's ``## FILES``
section (entries like ``- git42: tools/lander_round_report.py, ...``)
returns ``['git42', 'tools/test_lander_round_report.py']``: the seat
label is the first token of each bullet, so the tool path is outside
the parsed FILES while the test path is inside. Per the landed pattern
(tests/test_row_yield_report.py, tests/test_sl_measures_summary.py),
this branch changes ONLY this test file.

READY-PATCH (for the lead): create ``tools/lander_round_report.py``
from the code between the markers ``BEGIN tools/lander_round_report.py``
/ ``END tools/lander_round_report.py`` below (verbatim; the commented
module docstring at the top of the marked block becomes the file's
docstring), delete it from this file, and keep these tests - they
resolve the tool at ``tools/lander_round_report.py`` when it exists and
fall back to this file otherwise, so they exercise the tool at its
brief path unchanged after the patch lands. Optionally also copy this
file to ``tools/test_lander_round_report.py`` so the brief's CHECK line
runs at the brief path too.

RESULTS (this branch, tool not landed): red first - without the marked
implementation all 18 tests fail. Green: this file 18 passed;
``--selftest`` 10 of 10 (including the hand-recomputed row A above).
With the READY-PATCH temporarily applied at ``tools/`` the brief CHECK
verbatim passed (``python3 tools/lander_round_report.py --selftest``
rc 0; ``python3 -m pytest -q tools/test_lander_round_report.py``
18 passed), then ``tools/`` was removed again. Full suite
``3668 passed, 6 skipped, 100 xfailed`` (baseline 3650 + 18).
Real-shape run (synthetic-but-realistic board export, hand-counted):
t1 rounds 2 ready 2 fix 1 "suite red on parser" LANDED; t2 rounds 1
"changed files outside brief" FIX; t3 rounds 0 "-" OPEN.
"""

import json
import os
import re
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOOL = os.path.join(ROOT, 'tools', 'lander_round_report.py')
SCRIPT = TOOL if os.path.isfile(TOOL) else os.path.abspath(__file__)


def run_tool(*args):
    # Guard: without it the exit-2 tests pass vacuously on the
    # interpreter's own "can't open file" rc=2 before the tool exists.
    assert os.path.isfile(SCRIPT), 'tool missing: %s' % SCRIPT
    return subprocess.run([sys.executable, SCRIPT, *args],
                          capture_output=True, text=True, timeout=60)


def write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text, encoding='utf-8')
    return str(p)


def rows_by_id(stdout):
    """Parse the tool's TSV report into {id: fields}."""
    lines = [ln for ln in stdout.splitlines() if ln.strip()]
    assert lines and lines[0].split('\t') == [
        'id', 'rounds', 'ready', 'fix', 'grounds', 'verdict']
    out = {}
    for ln in lines[1:]:
        f = ln.split('\t')
        f += [''] * (6 - len(f))
        out[f[0]] = {'rounds': int(f[1]), 'ready': int(f[2]),
                     'fix': int(f[3]), 'grounds': f[4], 'verdict': f[5]}
    return out


HAND_ROW_A = {
    'id': 'rA', 'title': 'Widget parser', 'status': 'done',
    'notes': [
        'READY br-a aaaa1111',
        'FIX [burst_lander round 1] tests fail on parser',
        'READY br-a bbbb2222',
        'LANDED br-a bbbb2222',
    ],
}


# --- BEGIN tools/lander_round_report.py (READY-PATCH) ---
# Module docstring for the extracted file (verbatim; uncomment):
# """Report burst_lander rounds, FIX grounds and the final verdict per board row.
#
# Input is a board rows export with lander notes (see ``--help`` for the
# accepted shapes). For each row the report prints one tab-separated line:
# ``id``, ``rounds``, ``ready``, ``fix``, ``grounds``, ``verdict``.
#
# Definitions (pinned by ``tools/test_lander_round_report.py``):
# - ``rounds``: lander attempts for the row =
#   ``max(ready_count, explicit_round)`` where ``explicit_round`` is the
#   largest ``round N`` marker on a READY/FIX/LANDED note (e.g.
#   ``[burst_lander round 3]``); when neither is present it falls back to
#   the FIX count, and to 0 for a row with no lander notes.
# - ``grounds``: the reason text of each FIX note, in note order, with the
#   ``FIX`` kind and any ``(round N)`` / ``[burst_lander round N]`` markers
#   stripped; joined with ``"; "``. A FIX with no reason text shows
#   ``(no reason given)``; a row with no FIX shows ``-``.
# - ``verdict``: the last decisive note kind (READY, FIX or LANDED; SEEN
#   and plain notes do not decide), so a FIX after the newest READY reads
#   ``FIX`` (rule K05: not landable until a new READY answers it) and a
#   READY after a FIX reads ``READY``. With no decisive note the verdict
#   falls back to the row ``status`` (landed/done/merged/closed ->
#   ``LANDED``), else ``OPEN``. This is a descriptive report, not the
#   land gate: a ``READY`` verdict does not claim landability.
#
# Stdlib only. Unreadable or unparsable input exits 2; ``--selftest`` runs
# synthetic fixtures (including one hand-recomputed row matched exactly)
# and exits 0.
# """
import argparse
import csv
import io
import json
import re
import sys

_ID_KEYS = ("id", "row", "task_id", "number", "key")
_NOTE_KEYS = ("notes", "note", "events", "comments")
_NOTE_TEXT_KEYS = ("text", "note", "body", "message", "content", "comment")
_WRAPPER_KEYS = ("rows", "data", "tasks", "items", "results")
_LANDED_STATUSES = {"landed", "done", "merged", "closed"}
_ROUND_RE = re.compile(r"\bround\s*(\d+)", re.IGNORECASE)
_MARKER_RE = re.compile(
    r"\[(?:burst_lander\s*)?round\s*\d+\]|\(round\s*\d+\)", re.IGNORECASE)
_LEADING_ROUND_RE = re.compile(r"^round\s*\d+\s*[:\-]?\s*", re.IGNORECASE)


def _entry_text(entry):
    """Return one note entry's text, or None when it carries none.

    Entries arrive as plain strings, as dicts carrying the text under
    text/note/body/message/content/comment, or (hosted boards) as events
    with the text nested under ``data``.
    """
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        for key in _NOTE_TEXT_KEYS:
            value = entry.get(key)
            if value is not None and value != "":
                return value if isinstance(value, str) else str(value)
        data = entry.get("data")
        if isinstance(data, dict):
            for key in ("note", "text"):
                value = data.get(key)
                if value is not None and value != "":
                    return value if isinstance(value, str) else str(value)
    return None


def note_texts(row):
    """Return a row's note texts in board order.

    Reads the ``notes``/``note``/``events``/``comments`` keys (each a list
    or a single entry). A string value may join several notes with
    ``||`` - the CSV export shape, where one cell cannot hold a list.
    """
    texts = []
    if not isinstance(row, dict):
        return texts
    for key in _NOTE_KEYS:
        if key not in row:
            continue
        value = row[key]
        entries = value if isinstance(value, list) else [value]
        for entry in entries:
            if isinstance(entry, str) and "||" in entry:
                texts.extend(part for part in entry.split("||") if part.strip())
                continue
            text = _entry_text(entry)
            if text is not None:
                texts.append(text)
    return texts


def note_kind(text):
    """Return ``READY``/``FIX``/``LANDED``/``SEEN`` for a note, else None.

    Mirrors ``superleader/ready_note.py`` spelling standalone: the kind
    must end at a word boundary, so ``FIXED`` and ``READY-PATCH`` are not
    kinds, while ``READY:``/``FIX ``/tab-separated forms are.
    """
    stripped = str(text).lstrip("\ufeff").strip()
    if not stripped:
        return None
    first = stripped.split()[0]
    if first == "READY" or stripped.startswith("READY:"):
        return "READY"
    if first == "LANDED" or stripped.startswith("LANDED:"):
        return "LANDED"
    if first == "SEEN" or stripped.startswith(("SEEN:", "SEEN ")):
        return "SEEN"
    if first == "FIX" or stripped.startswith(("FIX:", "FIX ")):
        return "FIX"
    return None


def fix_ground(text):
    """Return a FIX note's reason: kind and round markers stripped."""
    rest = str(text).lstrip("\ufeff").strip()
    if rest.startswith("FIX"):
        rest = rest[3:]
    rest = rest.lstrip(" :-\t")
    rest = _LEADING_ROUND_RE.sub("", rest, count=1)
    rest = _MARKER_RE.sub(" ", rest)
    return " ".join(rest.split())


def _explicit_round(texts, kinds):
    """Largest ``round N`` marker on a READY/FIX/LANDED note, else 0."""
    best = 0
    for text, kind in zip(texts, kinds):
        if kind in ("READY", "FIX", "LANDED"):
            for match in _ROUND_RE.findall(text):
                best = max(best, int(match))
    return best


def _row_id(row):
    """Return the row's display id from the house id keys, else '-'."""
    for key in _ID_KEYS:
        value = row.get(key)
        if isinstance(value, bool):
            continue
        if isinstance(value, (str, int)) and str(value) != "":
            return str(value)
    return "-"


def summarize_row(row):
    """Summarize one board row into id/rounds/ready/fix/grounds/verdict."""
    texts = note_texts(row)
    kinds = [note_kind(t) for t in texts]
    ready = kinds.count("READY")
    fix = kinds.count("FIX")
    grounds = []
    for text, kind in zip(texts, kinds):
        if kind == "FIX":
            grounds.append(fix_ground(text) or "(no reason given)")
    rounds = max(ready, _explicit_round(texts, kinds)) or fix
    verdict = None
    for kind in kinds:
        if kind in ("READY", "FIX", "LANDED"):
            verdict = kind
    if verdict is None:
        status = str(row.get("status") or row.get("state") or "").strip().lower()
        verdict = "LANDED" if status in _LANDED_STATUSES else "OPEN"
    return {"id": _row_id(row), "rounds": rounds, "ready": ready,
            "fix": fix, "grounds": grounds, "verdict": verdict}


def load_rows(text):
    """Parse export text into a list of row dicts.

    JSON is detected by content (a leading ``[`` or ``{`` after an
    optional BOM): a top-level list, a ``{"rows": [...]}``-style wrapper,
    or a single row object. Anything else is read as CSV with a header
    row. Raises ``ValueError`` on empty or malformed JSON input.
    """
    stripped = text.lstrip("\ufeff")
    if not stripped.strip():
        raise ValueError("empty input")
    head = stripped.lstrip()
    if head.startswith(("[", "{")):
        data = json.loads(stripped)  # JSONDecodeError is a ValueError
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            for key in _WRAPPER_KEYS:
                if key in data:
                    rows = data[key]
                    if not isinstance(rows, list):
                        raise ValueError("wrapper %r is not a list" % key)
                    return rows
            return [data]
        raise ValueError("JSON input is not a row list or object")
    reader = csv.DictReader(io.StringIO(stripped))
    if not reader.fieldnames:
        raise ValueError("empty input")
    return list(reader)


def _clean(value):
    """Flatten a value for one TSV cell: tabs/newlines become spaces."""
    return " ".join(str(value).replace("\t", " ").split())


def render(rows):
    """Render row summaries as TSV with a header line."""
    lines = ["id\trounds\tready\tfix\tgrounds\tverdict"]
    for row in rows:
        if not isinstance(row, dict):
            continue
        s = summarize_row(row)
        grounds = "; ".join(_clean(g) for g in s["grounds"]) or "-"
        lines.append("\t".join([
            _clean(s["id"]), str(s["rounds"]), str(s["ready"]),
            str(s["fix"]), grounds, s["verdict"]]))
    return "\n".join(lines) + "\n"


def selftest():
    """Run synthetic checks incl. one hand-recomputed row; return 0.

    Hand row (counted before coding): READY, FIX(round 1), READY, LANDED
    -> rounds 2, ready 2, fix 1, ground "tests fail on parser",
    verdict LANDED.
    """
    checks = []

    def check(fn):
        checks.append(fn)
        fn()
        return fn

    @check
    def hand_row_exact():
        row = {"id": "rA", "status": "done",
               "notes": ["READY br-a aaaa1111",
                         "FIX [burst_lander round 1] tests fail on parser",
                         "READY br-a bbbb2222",
                         "LANDED br-a bbbb2222"]}
        assert summarize_row(row) == {
            "id": "rA", "rounds": 2, "ready": 2, "fix": 1,
            "grounds": ["tests fail on parser"], "verdict": "LANDED"}

    @check
    def hand_tsv_exact():
        row = {"id": "rA",
               "notes": ["READY br-a aaaa1111",
                         "FIX [burst_lander round 1] tests fail on parser",
                         "READY br-a bbbb2222",
                         "LANDED br-a bbbb2222"]}
        assert render([row]) == (
            "id\trounds\tready\tfix\tgrounds\tverdict\n"
            "rA\t2\t2\t1\ttests fail on parser\tLANDED\n")

    @check
    def fix_after_ready():
        got = summarize_row({"id": "rB", "notes": [
            "READY br-b cccc3333", "FIX: late import"]})
        assert (got["rounds"], got["verdict"]) == (1, "FIX")
        assert got["grounds"] == ["late import"]

    @check
    def explicit_round_only():
        got = summarize_row({"id": "rC", "notes": [
            "FIX [burst_lander round 3] missing CHECK output"]})
        assert got["rounds"] == 3 and got["verdict"] == "FIX"

    @check
    def status_fallback():
        got = summarize_row({"id": "rD", "status": "done"})
        assert got["verdict"] == "LANDED" and got["rounds"] == 0

    @check
    def kind_spelling():
        assert note_kind("FIXED the thing") is None
        assert note_kind("READY-PATCH pending") is None
        assert note_kind("READY: br sha") == "READY"

    @check
    def ground_stripping():
        assert fix_ground("FIX [burst_lander round 2] bad files") == "bad files"
        assert fix_ground("FIX round 3: missing output") == "missing output"
        assert fix_ground("FIX") == ""

    @check
    def events_nested():
        row = {"id": "rE",
               "events": [{"data": {"note": "READY br dddd4444"}},
                          {"text": "FIX bad ground"}]}
        assert note_texts(row) == ["READY br dddd4444", "FIX bad ground"]
        assert summarize_row(row)["verdict"] == "FIX"

    @check
    def json_shapes():
        one = {"id": "r1", "notes": ["FIX x"]}
        assert load_rows(json.dumps(one)) == [one]
        assert load_rows(json.dumps({"rows": [one]})) == [one]

    @check
    def csv_separator():
        rows = load_rows("id,status,notes\n"
                         "r9,open,READY br eeee5555||FIX nope ground\n")
        got = summarize_row(rows[0])
        assert got["grounds"] == ["nope ground"] and got["verdict"] == "FIX"

    print("lander_round_report selftest: %d of %d" % (len(checks), len(checks)))
    return 0


def main(argv=None):
    """CLI: ``lander_round_report.py [--selftest] [INPUT]``; exit 2 on bad input."""
    parser = argparse.ArgumentParser(
        description="Per-row burst_lander rounds, FIX grounds and final "
                    "verdict from a board rows export.",
        epilog="Input shapes: JSON (top-level list, {\"rows\": [...]} "
               "wrapper, or one row object; detected by content) or CSV "
               "with a header row. Row id from id/row/task_id/number/key. "
               "Lander notes are read from notes/note/events/comments "
               "(plain strings, {text|note|body|...} dicts, or hosted "
               "events {data: {note}}); in CSV one notes cell joins "
               "several notes with ||. rounds = max(READY count, largest "
               "'round N' marker on a READY/FIX/LANDED note), else the FIX "
               "count. grounds = FIX reason texts with kind and round "
               "markers stripped ('-' when none). verdict = last decisive "
               "note kind (READY/FIX/LANDED), else LANDED for a "
               "done-status row, else OPEN. Output is TSV: "
               "id, rounds, ready, fix, grounds, verdict.")
    parser.add_argument("input", nargs="?", help="board rows export path")
    parser.add_argument("--selftest", action="store_true",
                        help="run synthetic self-checks and exit 0")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    if not args.input:
        parser.error("INPUT is required (or pass --selftest)")
    try:
        with open(args.input, encoding="utf-8-sig") as handle:
            text = handle.read()
    except OSError as exc:
        print("cannot read %s: %s" % (args.input, exc), file=sys.stderr)
        return 2
    try:
        rows = load_rows(text)
    except ValueError as exc:
        print("cannot parse %s: %s" % (args.input, exc), file=sys.stderr)
        return 2
    sys.stdout.write(render(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
# --- END tools/lander_round_report.py (READY-PATCH) ---


def test_hand_recomputed_row_a():
    """Hand-counted: 2 READY, 1 FIX (round 1), last decisive LANDED."""
    got = summarize_row(HAND_ROW_A)
    assert got == {'id': 'rA', 'rounds': 2, 'ready': 2, 'fix': 1,
                   'grounds': ['tests fail on parser'],
                   'verdict': 'LANDED'}


def test_hand_recomputed_tsv_exact():
    rows = load_rows(json.dumps([HAND_ROW_A]))
    assert render(rows) == (
        'id\trounds\tready\tfix\tgrounds\tverdict\n'
        'rA\t2\t2\t1\ttests fail on parser\tLANDED\n')


def test_fix_after_ready_verdict():
    """Row B: READY then FIX -> rounds 1, verdict FIX (K05)."""
    row = {'id': 'rB',
           'notes': ['READY br-b cccc3333', 'FIX: late import']}
    got = summarize_row(row)
    assert got['rounds'] == 1 and got['verdict'] == 'FIX'
    assert got['grounds'] == ['late import']


def test_explicit_round_without_ready():
    """Row C: only a FIX note, marker says round 3 -> rounds 3."""
    row = {'id': 'rC',
           'notes': ['FIX [burst_lander round 3] missing CHECK output']}
    got = summarize_row(row)
    assert got['rounds'] == 3 and got['ready'] == 0 and got['fix'] == 1
    assert got['grounds'] == ['missing CHECK output']
    assert got['verdict'] == 'FIX'


def test_status_fallback_no_notes():
    """Row D: no notes, status done -> LANDED, rounds 0, grounds '-'."""
    got = summarize_row({'id': 'rD', 'status': 'done'})
    assert got == {'id': 'rD', 'rounds': 0, 'ready': 0, 'fix': 0,
                   'grounds': [], 'verdict': 'LANDED'}
    lines = render([{'id': 'rD', 'status': 'done'}]).splitlines()
    assert lines[1] == 'rD\t0\t0\t0\t-\tLANDED'


def test_note_kind_spelling():
    """ready_note spelling: FIXED and READY-PATCH are not kinds."""
    assert note_kind('READY br sha') == 'READY'
    assert note_kind('READY: br sha') == 'READY'
    assert note_kind('FIX: x') == 'FIX'
    assert note_kind('FIXED the thing') is None
    assert note_kind('READY-PATCH pending') is None
    assert note_kind('LANDED br sha') == 'LANDED'
    assert note_kind('SEEN: 3 passed') == 'SEEN'
    assert note_kind('plain comment') is None
    assert note_kind('\ufeffREADY br sha') == 'READY'


def test_fix_ground_strips_markers():
    assert fix_ground('FIX [burst_lander round 2] bad files') == 'bad files'
    assert fix_ground('FIX round 3: missing output') == 'missing output'
    assert fix_ground('FIX: tests fail') == 'tests fail'
    assert fix_ground('FIX') == ''


def test_note_texts_events_and_shapes():
    """Hosted events shape {data: {note}} plus comments text keys."""
    row = {'id': 'rE',
           'events': [{'by': 'l', 'data': {'note': 'READY br dddd4444'}},
                      {'text': 'FIX bad ground'}],
           'comments': [{'body': 'SEEN: ok'}]}
    assert note_texts(row) == ['READY br dddd4444', 'FIX bad ground',
                               'SEEN: ok']
    got = summarize_row(row)
    assert got['verdict'] == 'FIX' and got['grounds'] == ['bad ground']


def test_load_rows_shapes():
    one = {'id': 'r1', 'notes': ['FIX x']}
    assert load_rows(json.dumps(one)) == [one]
    assert load_rows(json.dumps({'rows': [one]})) == [one]
    assert load_rows(json.dumps({'data': [one]})) == [one]
    assert load_rows('\ufeff' + json.dumps([one])) == [one]
    csv_rows = load_rows('id,status,notes\nr1,open,FIX x\n')
    assert csv_rows == [{'id': 'r1', 'status': 'open', 'notes': 'FIX x'}]


def test_csv_notes_separator(tmp_path):
    """CSV notes column: multiple notes joined by '||'."""
    p = write(tmp_path, 'rows.csv',
              'id,title,status,notes\n'
              'r9,Thing,open,READY br eeee5555||FIX nope ground\n')
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    got = rows_by_id(r.stdout)['r9']
    assert got['rounds'] == 1 and got['fix'] == 1
    assert got['grounds'] == 'nope ground' and got['verdict'] == 'FIX'


def test_non_dict_rows_skipped():
    out = render([{'id': 'r1', 'notes': []}, 'junk', 42, None])
    assert out.splitlines() == ['id\trounds\tready\tfix\tgrounds\tverdict',
                                'r1\t0\t0\t0\t-\tOPEN']


def test_empty_ground_rendered():
    row = {'id': 'rZ', 'notes': ['READY br ffff6666', 'FIX']}
    assert summarize_row(row)['grounds'] == ['(no reason given)']
    lines = render([row]).splitlines()
    assert lines[1] == 'rZ\t1\t1\t1\t(no reason given)\tFIX'


def test_selftest():
    r = run_tool('--selftest')
    assert r.returncode == 0, r.stdout + r.stderr
    m = re.search(r'lander_round_report selftest: (\d+) of (\d+)', r.stdout)
    assert m and m.group(1) == m.group(2) and int(m.group(1)) >= 8


def test_help_documents_shape():
    r = run_tool('--help')
    assert r.returncode == 0, r.stdout + r.stderr
    for needle in ('JSON', 'CSV', 'rounds', 'grounds', 'verdict', 'FIX'):
        assert needle in r.stdout


def test_missing_file_exits_2(tmp_path):
    r = run_tool(str(tmp_path / 'does_not_exist.json'))
    assert r.returncode == 2
    assert 'cannot read' in r.stderr


def test_invalid_input_exits_2(tmp_path):
    p = write(tmp_path, 'bad.json', '{not json')
    r = run_tool(p)
    assert r.returncode == 2
    assert 'cannot parse' in r.stderr
    p = write(tmp_path, 'empty.json', '')
    r = run_tool(p)
    assert r.returncode == 2


def test_no_args_exits_2():
    r = run_tool()
    assert r.returncode == 2


def test_real_shape_board_export(tmp_path):
    """Real-shape run: synthetic-but-realistic hosted export (id/title/
    status/assignee + events). Hand-counted expectations per row."""
    rows = [
        {'id': 't1', 'title': 'Fix quoting', 'status': 'done',
         'assignee': 's1',
         'events': [{'by': 'b', 'data': {'note': 'READY br1 aaaa1111'}},
                    {'by': 'l', 'data': {'note':
                     'FIX [burst_lander round 1] suite red on parser'}},
                    {'by': 'b', 'data': {'note': 'READY br1 bbbb2222'}},
                    {'by': 'l', 'data': {'note': 'LANDED br1 bbbb2222'}}]},
        {'id': 't2', 'title': 'Add report', 'status': 'open',
         'notes': [{'text': 'READY br2 cccc3333'},
                   {'text': 'FIX changed files outside brief'}]},
        {'id': 't3', 'title': 'Trim logs', 'status': 'open',
         'notes': ['started']},
    ]
    p = write(tmp_path, 'board_export.json', json.dumps(rows))
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    got = rows_by_id(r.stdout)
    assert got['t1'] == {'rounds': 2, 'ready': 2, 'fix': 1,
                         'grounds': 'suite red on parser',
                         'verdict': 'LANDED'}
    assert got['t2'] == {'rounds': 1, 'ready': 1, 'fix': 1,
                         'grounds': 'changed files outside brief',
                         'verdict': 'FIX'}
    assert got['t3'] == {'rounds': 0, 'ready': 0, 'fix': 0,
                         'grounds': '-', 'verdict': 'OPEN'}


if __name__ == '__main__':
    raise SystemExit(main())
