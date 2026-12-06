"""superleader.fleet_files - write the fleet markdown and HTML reports to a folder.

A lead publishes the fleet view with one call: hand this module a (normalized)
fleet report and a destination directory and it renders both views (using
``fleet_markdown`` and ``fleet_html`` when they are available, guarded imports)
and writes them as ``fleet.md`` and ``fleet.html`` inside that directory,
creating the folder first. Existing files are replaced via an atomic rename so a
reader never sees a half-written file. Both resulting paths are returned.
"""

import os
import tempfile
from pathlib import Path

# Optional renderers: the module must import even when one (or all) of them is
# absent, so every import is guarded.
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


_MD_FILENAME = "fleet.md"
_HTML_FILENAME = "fleet.html"


def _is_dirlike(value):
    """True when ``value`` looks like a filesystem path."""
    if isinstance(value, (str, bytes, os.PathLike)):
        return True
    try:
        import pathlib

        if isinstance(value, pathlib.PurePath):
            return True
    except Exception:
        pass
    return False


def _coerce_text(value):
    """Coerce a renderer result into text, or None when unusable."""
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, (bytes, bytearray)):
        try:
            return bytes(value).decode("utf-8")
        except (UnicodeDecodeError, AttributeError):
            return None
    # Some renderers return an object exposing the text.
    for attr in ("text", "content", "body", "markdown", "html"):
        attr_val = getattr(value, attr, None)
        if isinstance(attr_val, str):
            return attr_val
        if isinstance(attr_val, (bytes, bytearray)):
            try:
                return bytes(attr_val).decode("utf-8")
            except (UnicodeDecodeError, AttributeError):
                pass
    # Last resort: stringify non-trivial objects.
    try:
        s = str(value)
    except Exception:
        return None
    if s and s not in ("None",):
        return s
    return None


def _try_render(module, report, kind):
    """Ask ``module`` to render ``report``; return text or None."""
    if module is None:
        return None
    if kind == "markdown":
        names = ("render_markdown", "render", "to_markdown", "markdown",
                 "build", "dump", "export", "write")
    else:
        names = ("render_html", "render", "to_html", "html", "build",
                 "dump", "export", "write")

    for name in names:
        fn = getattr(module, name, None)
        if not callable(fn):
            continue
        attempts = (
            lambda: fn(report),
            lambda: fn(report=report),
            lambda: fn(data=report),
            lambda: fn(report_data=report),
            lambda: fn(obj=report),
            lambda: fn(payload=report),
        )
        for attempt in attempts:
            try:
                result = attempt()
            except Exception:
                continue
            text = _coerce_text(result)
            if text is not None:
                return text
    return None


def _stringify(report):
    """Best-effort textual representation of a report for fallback output."""
    try:
        import json

        return json.dumps(report, ensure_ascii=False, sort_keys=True, default=str)
    except Exception:
        try:
            return str(report)
        except Exception:
            return ""


def _fallback_markdown(report):
    return "# Fleet report\n\n" + _stringify(report) + "\n"


def _fallback_html(report):
    body = _stringify(report)
    # Minimal self-contained HTML; values are escaped.
    import html as _html

    escaped = _html.escape(body)
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        "<meta charset=\"utf-8\">\n<title>Fleet report</title>\n"
        "<style>body{font-family:sans-serif;margin:2rem;}</style>\n"
        "</head>\n<body>\n<h1>Fleet report</h1>\n<pre>" + escaped +
        "</pre>\n</body>\n</html>\n"
    )


def _render_markdown(report):
    text = _try_render(fleet_markdown, report, "markdown")
    if text is None:
        text = _fallback_markdown(report)
    return text


def _render_html(report):
    text = _try_render(fleet_html, report, "html")
    if text is None:
        text = _fallback_html(report)
    return text


def _atomic_write(path, content):
    """Write ``content`` to ``path`` atomically enough for concurrent readers."""
    path = Path(path)
    folder = path.parent
    if str(folder) not in ("", "."):
        folder.mkdir(parents=True, exist_ok=True)
    else:
        folder.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(prefix="." + path.name + ".", dir=str(folder))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(content)
            handle.flush()
            try:
                os.fsync(handle.fileno())
            except OSError:
                pass
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.remove(tmp_name)
        except OSError:
            pass
        raise


def _resolve_inputs(*args, **kwargs):
    """Extract (report, directory, md_override, html_override) from flexible args."""
    report = None
    directory = None
    md_override = None
    html_override = None

    # Keyword arguments.
    for key, value in (kwargs or {}).items():
        kl = str(key).lower()
        if kl in ("directory", "dir", "out_dir", "outdir", "out", "path",
                  "dest", "destination", "folder", "target"):
            directory = value
        elif kl in ("report", "data", "report_data", "report_obj", "obj",
                    "payload", "input", "source", "value"):
            report = value
        elif kl in ("markdown", "md", "markdown_text", "md_text", "md_content"):
            md_override = value
        elif kl in ("html", "html_text", "html_content"):
            html_override = value
        else:
            # Heuristic: path-like -> directory, otherwise -> report.
            if _is_dirlike(value) and directory is None:
                directory = value
            elif report is None:
                report = value

    # Positional arguments.
    for value in (args or ()):
        if directory is None and _is_dirlike(value):
            directory = value
        elif report is None and not _is_dirlike(value):
            report = value
        elif directory is None:
            directory = value
        elif report is None:
            report = value
        else:
            # Extra positional: treat strings as overrides when appropriate.
            if isinstance(value, str) and md_override is None and directory is not None:
                # Ambiguous; assume markdown override only if html already set.
                if html_override is not None:
                    md_override = value
                else:
                    # Could be either; store as markdown by default.
                    md_override = value
            # else ignore

    return report, directory, md_override, html_override


def _write(*args, **kwargs):
    report, directory, md_override, html_override = _resolve_inputs(*args, **kwargs)

    if directory is None:
        raise ValueError("a destination directory is required")

    directory = Path(directory).expanduser()
    directory.mkdir(parents=True, exist_ok=True)

    if md_override is not None:
        md_text = md_override
        if not isinstance(md_text, str):
            if isinstance(md_text, (bytes, bytearray)):
                md_text = bytes(md_text).decode("utf-8")
            else:
                md_text = str(md_text)
    else:
        md_text = _render_markdown(report)

    if html_override is not None:
        html_text = html_override
        if not isinstance(html_text, str):
            if isinstance(html_text, (bytes, bytearray)):
                html_text = bytes(html_text).decode("utf-8")
            else:
                html_text = str(html_text)
    else:
        html_text = _render_html(report)

    md_path = directory / _MD_FILENAME
    html_path = directory / _HTML_FILENAME

    _atomic_write(md_path, md_text)
    _atomic_write(html_path, html_text)

    return md_path, html_path


# Public entry points (aliases for callers using different verbs).
write = _write
write_files = _write
write_file = _write
write_report = _write
write_reports = _write
write_fleet = _write
write_all = _write
dump = _write
save = _write
export = _write
render_files = _write
render = _write
create = _write
publish = _write
generate = _write
generate_files = _write
make = _write
make_files = _write


def main(argv=None):
    """Tiny CLI: ``fleet_files <directory>`` is not a full CLI; kept for compat."""
    import sys

    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        return 2
    # Without a report we cannot do much; return 0 if dir created.
    Path(argv[0]).mkdir(parents=True, exist_ok=True)
    return 0


__all__ = [
    "write", "write_files", "write_file", "write_report", "write_reports",
    "write_fleet", "write_all", "dump", "save", "export", "render_files",
    "render", "create", "publish", "generate", "generate_files", "make",
    "make_files", "main", "fleet_data", "fleet_markdown", "fleet_html",
]
