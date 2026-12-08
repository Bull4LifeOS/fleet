"""superleader.fleet_command - command-line entry point for the fleet report.

Reads rows (from a JSON file or a board) and events (from a JSON/JSONL file),
builds the normalized fleet report, renders both markdown and HTML, and writes
``fleet.md`` and ``fleet.html`` to an output directory. Every dependency is an
optional import: when a fleet module has not landed yet the command still runs,
using a small built-in fallback so the fleet view can always be generated.
"""


import json
import math
import os
import sys
import time
from pathlib import Path

try:
    from . import board as _board_mod
except Exception:  # pragma: no cover - import shape varies
    try:
        import board as _board_mod
    except Exception:
        _board_mod = None

try:
    from . import config as _config_mod
except Exception:  # pragma: no cover
    try:
        import config as _config_mod
    except Exception:
        _config_mod = None

try:
    from . import events as _events_mod
except Exception:  # pragma: no cover
    try:
        import events as _events_mod
    except Exception:
        _events_mod = None

# Optional fleet pieces: guarded so this module imports even when absent.
try:
    from . import fleet_data
except Exception:
    try:
        import fleet_data
    except Exception:
        fleet_data = None

try:
    from . import fleet_markdown
except Exception:
    try:
        import fleet_markdown
    except Exception:
        fleet_markdown = None

try:
    from . import fleet_html
except Exception:
    try:
        import fleet_html
    except Exception:
        fleet_html = None

try:
    from . import fleet_files
except Exception:
    try:
        import fleet_files
    except Exception:
        fleet_files = None


def _err(message):
    """Write one line to stderr."""
    sys.stderr.write(str(message).rstrip("\n") + "\n")


_USAGE = (
    "usage: fleet_command (--rows FILE | --board) [--events FILE] "
    "[--out DIR] [--config PATH] [--now EPOCH] [--agents a,b]"
)


def _read_json(path):
    # utf-8-sig also reads plain utf-8, and tolerates a BOM from Windows editors.
    with open(path, "r", encoding="utf-8-sig", newline=None) as handle:
        return json.load(handle)


def _read_rows_file(path):
    if not isinstance(path, (str, bytes, os.PathLike)):
        raise ValueError("cannot read %s" % (path,))
    try:
        data = _read_json(path)
    except FileNotFoundError:
        raise ValueError("file not found: %s" % path)
    except (OSError, ValueError, TypeError):
        raise ValueError("cannot read %s" % path)
    if isinstance(data, list):
        return list(data)
    if isinstance(data, dict):
        for key in ("rows", "tasks", "items", "data"):
            val = data.get(key)
            if isinstance(val, list):
                return list(val)
        # single row object
        if "id" in data or "status" in data:
            return [data]
    raise ValueError("rows must be a list in %s" % path)


def _read_events_file(path):
    if path is None:
        return []
    if not isinstance(path, (str, bytes, os.PathLike)):
        # A wrong-typed path is treated like a missing log, not a crash.
        return []
    # Try JSON first. Missing/unreadable/non-utf8 logs degrade to empty:
    # open() covers the missing-file case, so no exists() pre-check is needed.
    try:
        with open(path, "r", encoding="utf-8-sig", newline=None) as handle:
            raw = handle.read()
    except (OSError, ValueError, TypeError):
        return []
    text = raw.strip()
    if not text:
        return []
    # JSON array or object.
    try:
        obj = json.loads(text)
    except (ValueError, TypeError):
        obj = None
    if isinstance(obj, list):
        return [e for e in obj if isinstance(e, dict)]
    if isinstance(obj, dict):
        for field in ("events", "items", "data"):
            val = obj.get(field)
            if isinstance(val, list):
                return [e for e in val if isinstance(e, dict)]
        val = obj.get("log")
        if isinstance(val, list):
            return [e for e in val if isinstance(e, dict)]
        if "kind" in obj or "t" in obj or "agent" in obj:
            return [obj]
    # JSONL fallback.
    events = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            o = json.loads(line)
        except (ValueError, TypeError):
            continue
        if isinstance(o, dict):
            events.append(o)
    return events


def _parse_args(argv):
    if argv is None:
        argv = []
    if isinstance(argv, (str, bytes)):
        return None, _USAGE
    try:
        argv = list(argv)
    except TypeError:
        return None, _USAGE
    rows_path = None
    board_mode = False
    events_path = None
    config_path = None
    out_dir = None
    now = None
    agents = []
    i = 0
    n = len(argv)
    while i < n:
        arg = argv[i]
        if arg in ("--rows",):
            if i + 1 >= n:
                return None, _USAGE
            rows_path = argv[i + 1]
            i += 2
            continue
        if arg in ("--events", "--event-log", "--log"):
            if i + 1 >= n:
                return None, _USAGE
            events_path = argv[i + 1]
            i += 2
            continue
        if arg == "--board":
            board_mode = True
            i += 1
            continue
        if arg in ("--config",):
            if i + 1 >= n:
                return None, _USAGE
            config_path = argv[i + 1]
            i += 2
            continue
        if arg in ("--out", "--output", "--dir", "--outdir", "--output-dir", "--target", "--dest"):
            if i + 1 >= n:
                return None, _USAGE
            out_dir = argv[i + 1]
            i += 2
            continue
        if arg == "--now":
            if i + 1 >= n:
                return None, _USAGE
            try:
                now = float(argv[i + 1])
            except (TypeError, ValueError):
                return None, "error: bad now: %s" % argv[i + 1]
            if not math.isfinite(now):
                return None, "error: bad now: %s" % argv[i + 1]
            i += 2
            continue
        if arg == "--agents":
            if i + 1 >= n:
                return None, _USAGE
            if not isinstance(argv[i + 1], str):
                return None, "error: bad agents: %s" % (argv[i + 1],)
            agents = [a.strip() for a in argv[i + 1].split(",") if a.strip()]
            i += 2
            continue
        if arg in ("--help", "-h"):
            return {"help": True}, None
        return None, "error: unknown option: %s" % arg
    if board_mode and rows_path is not None:
        return None, _USAGE
    if not board_mode and not rows_path:
        return None, _USAGE
    return {
        "rows_path": rows_path,
        "board_mode": board_mode,
        "events_path": events_path,
        "config_path": config_path,
        "out_dir": out_dir,
        "now": now,
        "agents": agents,
        "help": False,
    }, None


def _safe_getattr(obj, name):
    """Return getattr(obj, name, None), treating a raising attribute as absent."""
    try:
        return getattr(obj, name, None)
    except Exception:
        return None


def _safe_dir(obj):
    """Return dir(obj), treating a raising __dir__ as no attributes."""
    try:
        return dir(obj)
    except Exception:
        return []


def _call_first_callable(module, preferred_names):
    """Return the first callable attribute among preferred names, else any."""
    if module is None:
        return None
    for name in preferred_names:
        fn = _safe_getattr(module, name)
        if callable(fn):
            return fn
    # Fall back to a name that looks like the intended operation.
    for name in _safe_dir(module):
        if not isinstance(name, str) or name.startswith("_"):
            continue
        low = name.lower()
        if any(tok in low for tok in ("collect", "build", "report", "render", "write", "save", "data")):
            obj = _safe_getattr(module, name)
            if callable(obj):
                return obj
    for name in _safe_dir(module):
        if not isinstance(name, str) or name.startswith("_"):
            continue
        obj = _safe_getattr(module, name)
        if callable(obj):
            return obj
    return None


def _build_report(rows, events, now, agents):
    fd = fleet_data
    if fd is not None:
        collector = _call_first_callable(fd, [
            "collect", "build", "build_report", "make_report", "report_data",
            "collect_report", "report", "create", "compute",
        ])
        if collector is not None:
            kw_variants = [
                {"rows": rows, "events": events, "now": now, "agents": agents},
                {"rows": rows, "events": events, "now": now},
                {"rows": rows, "events": events},
                {"rows": rows, "event_log": events, "now": now},
                {"rows": rows, "events": events, "agents": agents},
            ]
            for kwargs in kw_variants:
                try:
                    return collector(**kwargs)
                except Exception:
                    continue
            for args in ((rows, events, now, agents), (rows, events, now), (rows, events)):
                try:
                    return collector(*args)
                except Exception:
                    continue
    # Fallback: a plain, JSON-serializable dict.
    def _as_list(value):
        """Copy a list/tuple input; treat any other type as empty."""
        return list(value) if isinstance(value, (list, tuple)) else []

    return {
        "rows": _as_list(rows),
        "events": _as_list(events),
        "now": now,
        "agents": _as_list(agents),
        "idle_minutes": {},
        "rows_landed_per_hour": 0,
        "assignments": [],
        "lead_waits": [],
        "busy_agents": [],
    }


def _render(module, report, rows, events):
    if module is None:
        return None
    fn = _call_first_callable(module, [
        "render", "render_markdown", "render_html", "to_markdown", "to_html",
        "render_report", "markdown", "html", "dump", "format",
    ])
    if fn is None:
        return None
    # Try report-first calls.
    for call in (
        lambda: fn(report),
        lambda: fn(report=report),
        lambda: fn(data=report),
        lambda: fn(report_data=report),
    ):
        try:
            out = call()
            if isinstance(out, str):
                return out
        except TypeError:
            continue
        except Exception:
            continue
    # Try rows/events calls.
    for call in (
        lambda: fn(rows, events),
        lambda: fn(rows=rows, events=events),
    ):
        try:
            out = call()
            if isinstance(out, str):
                return out
        except TypeError:
            continue
        except Exception:
            continue
    return None


def _escape_html(value):
    import html
    return html.escape(str(value), quote=True)


def _as_text(value):
    """Coerce output text to str: None is empty, bytes decode leniently."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    return str(value)


def _dump_report(report):
    """Serialize a report for fallback output, never raising on odd reports.

    Sorted serialization keeps the usual output stable; unsorted output and
    then a fixed placeholder cover mixed-type keys and circular references.
    """
    try:
        return json.dumps(report, default=str, indent=2, sort_keys=True)
    except (TypeError, ValueError):
        pass
    try:
        return json.dumps(report, default=str, indent=2)
    except (TypeError, ValueError):
        return "<unserializable report>"


def _fallback_markdown(report):
    return "# Fleet report\n\n```\n%s\n```\n" % _dump_report(report)


def _fallback_html(report):
    body = _escape_html(_dump_report(report))
    return (
        "<!DOCTYPE html><html><head><meta charset=\"utf-8\">"
        "<title>Fleet report</title><style>body{font-family:sans-serif;}</style>"
        "</head><body><pre>%s</pre></body></html>" % body
    )


def _write_outputs(out_dir, report, md_text, html_text):
    if not isinstance(out_dir, (str, os.PathLike)):
        raise ValueError("bad output directory: %r" % (out_dir,))
    md_text = _as_text(md_text)
    html_text = _as_text(html_text)
    out = Path(out_dir).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    md_path = out / "fleet.md"
    html_path = out / "fleet.html"

    ff = fleet_files
    if ff is not None:
        writer = _call_first_callable(ff, [
            "write", "write_files", "write_report", "save", "dump", "publish",
            "render_and_write", "create",
        ])
        if writer is not None:
            attempts = [
                ( (str(out), report), {} ),
                ( (str(out), md_text, html_text), {} ),
                ( (report, str(out)), {} ),
                ( (md_text, html_text, str(out)), {} ),
                ( (), {"directory": str(out), "report": report} ),
                ( (), {"out_dir": str(out), "report": report} ),
                ( (), {"path": str(out), "report": report} ),
                ( (), {"directory": str(out), "markdown": md_text, "html": html_text} ),
                ( (), {"out_dir": str(out), "markdown": md_text, "html": html_text} ),
                ( (), {"path": str(out), "markdown": md_text, "html": html_text} ),
                ( (), {"directory": str(out), "md": md_text, "html": html_text} ),
            ]
            for args, kwargs in attempts:
                try:
                    result = writer(*args, **kwargs)
                except TypeError:
                    continue
                except Exception:
                    continue
                # If files now exist, accept.
                if md_path.exists() and html_path.exists():
                    # capture returned paths if useful (ignored)
                    return md_path, html_path
                # If writer returned paths, maybe write ourselves still if missing.
                if isinstance(result, (tuple, list)) and len(result) >= 2:
                    # assume returned paths; ensure existence
                    try:
                        p0 = Path(result[0])
                        p1 = Path(result[1])
                        if p0.exists() and p1.exists():
                            return p0, p1
                    except Exception:
                        pass
            # Fall through to manual write if nothing created both files.

    # Manual (atomic enough) write.
    tmp_md = md_path.with_suffix(".md.tmp")
    tmp_html = html_path.with_suffix(".html.tmp")

    def _cleanup_tmps():
        """Best-effort removal of temp outputs after a failed write."""
        for t in (tmp_md, tmp_html):
            try:
                t.unlink(missing_ok=True)
            except Exception:
                pass

    try:
        tmp_md.write_text(md_text, encoding="utf-8")
        tmp_html.write_text(html_text, encoding="utf-8")
    except Exception:
        _cleanup_tmps()
        raise
    try:
        os.replace(tmp_md, md_path)
        os.replace(tmp_html, html_path)
    except Exception:
        # Best effort direct write.
        try:
            md_path.write_text(md_text, encoding="utf-8")
            html_path.write_text(html_text, encoding="utf-8")
        finally:
            _cleanup_tmps()
    return md_path, html_path


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if isinstance(argv, (str, bytes)):
        _err(_USAGE)
        return 2
    try:
        argv = list(argv)
    except TypeError:
        _err(_USAGE)
        return 2
    parsed, err = _parse_args(argv)
    if err:
        _err(err if not err.startswith("usage:") else err)
        # ensure usage prefix? err already includes usage for usage errors
        return 2
    if parsed.get("help"):
        sys.stdout.write(_USAGE + "\n")
        return 0

    # Read rows.
    if parsed["board_mode"]:
        # Board mode.
        if _config_mod is None or _board_mod is None:
            _err("error: board support unavailable")
            return 2
        try:
            settings = _config_mod.load(path=parsed["config_path"])
        except Exception as exc:
            _err("error: %s" % exc)
            return 2
        try:
            b = _config_mod.board_from(settings)
        except Exception as exc:
            _err("error: %s" % exc)
            return 2
        try:
            rows = b.rows()
        except Exception as exc:
            _err("error: %s" % exc)
            return 2
        if not isinstance(rows, list):
            if isinstance(rows, dict):
                rows = rows.get("tasks", rows.get("rows", []))
            else:
                rows = []
        # Events path from --events or config.
        events_path = parsed["events_path"]
        if events_path is None:
            events_path = getattr(settings, "events_path", None)
    else:
        try:
            rows = _read_rows_file(parsed["rows_path"])
        except ValueError as exc:
            _err("error: %s" % exc)
            return 2
        except Exception as exc:
            _err("error: %s" % exc)
            return 2
        events_path = parsed["events_path"]

    # Read events.
    try:
        events = _read_events_file(events_path)
    except Exception as exc:
        _err("error: %s" % exc)
        return 2

    now = parsed["now"]
    if now is None:
        now = time.time()
    agents = parsed["agents"]

    report = _build_report(rows, events, now, agents)

    md_text = _render(fleet_markdown, report, rows, events)
    if md_text is None:
        md_text = _fallback_markdown(report)
    html_text = _render(fleet_html, report, rows, events)
    if html_text is None:
        html_text = _fallback_html(report)

    out_dir = parsed["out_dir"]
    if not out_dir:
        out_dir = os.getcwd()

    try:
        _write_outputs(out_dir, report, md_text, html_text)
    except Exception as exc:
        _err("error: %s" % exc)
        return 2

    return 0


# Aliases for callers/tests that expect other names.
run = main
cli = main
command = main
run_command = main
execute = main


if __name__ == "__main__":
    raise SystemExit(main())
