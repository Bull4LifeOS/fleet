"""superleader.fleet_files - write the fleet markdown and HTML reports to a folder.

A lead publishes the fleet view with one call: hand this module a (normalized)
fleet report and a destination directory and it renders both views (using
``fleet_markdown`` and ``fleet_html`` when they are available, guarded imports)
and writes them as ``fleet.md`` and ``fleet.html`` inside that directory,
creating the folder first. Existing files are replaced via an atomic rename so a
reader never sees a half-written file. Both resulting paths are returned.
"""

import os
import re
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

_WINDOWS_DRIVE_RE = re.compile(r"^[A-Za-z]:[\\/]")


def _safe_str(value):
    """``str(value)`` that returns ``""`` instead of raising, for messy input."""
    try:
        return str(value)
    except Exception:
        return ""


def _coerce_override_text(value):
    """Coerce an explicit markdown/html override into text without crashing.

    Bytes-like values are decoded as UTF-8 with replacement, so invalid
    sequences become U+FFFD rather than raising ``UnicodeDecodeError``;
    other objects go through :func:`_safe_str`.
    """
    if isinstance(value, str):
        return value
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value).decode("utf-8", errors="replace")
    return _safe_str(value)


def _coerce_directory(value):
    """Coerce a destination argument into a :class:`pathlib.Path`.

    Accepts ``str``, ``bytes``/``bytearray`` and ``os.PathLike`` values
    (``_is_dirlike`` advertises all three, so all three must work).
    Raises ``ValueError`` for missing/empty/null-containing input and
    ``TypeError`` for values that are not paths at all. On POSIX a
    Windows-drive or UNC string (``C:\\...`` / ``\\\\server\\...``) has
    its backslashes treated as separators, matching what
    ``Path(PureWindowsPath(...))`` already does there.
    """
    if value is None:
        raise ValueError("a destination directory is required")
    if isinstance(value, (bytes, bytearray)):
        text = os.fsdecode(bytes(value))
    elif isinstance(value, str):
        text = value
    elif isinstance(value, os.PathLike):
        try:
            fs_value = os.fspath(value)
        except Exception as exc:
            raise TypeError(
                "destination directory must be a str, bytes or os.PathLike"
            ) from exc
        if isinstance(fs_value, (bytes, bytearray)):
            text = os.fsdecode(bytes(fs_value))
        elif isinstance(fs_value, str):
            text = fs_value
        else:
            raise TypeError(
                "destination directory must be a str, bytes or os.PathLike"
            )
    else:
        raise TypeError(
            "destination directory must be a str, bytes or os.PathLike, "
            "not %s" % type(value).__name__
        )
    if text == "":
        raise ValueError("a destination directory is required")
    if "\x00" in text:
        raise ValueError("destination directory contains a null character")
    if os.name != "nt":
        if text.startswith("\\\\"):
            text = text.replace("\\", "/").lstrip("/")
            if text == "":
                raise ValueError("a destination directory is required")
        elif _WINDOWS_DRIVE_RE.match(text):
            text = text.replace("\\", "/")
    return Path(text).expanduser()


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
    if isinstance(value, (bytes, bytearray, memoryview)):
        try:
            return bytes(value).decode("utf-8")
        except (UnicodeDecodeError, AttributeError):
            return None
    # Some renderers return an object exposing the text. A hostile or
    # broken object may raise something other than AttributeError from a
    # property or __getattr__; getattr's default only covers the latter's
    # absence, so guard each access instead of crashing the write.
    for attr in ("text", "content", "body", "markdown", "html"):
        try:
            attr_val = getattr(value, attr, None)
        except Exception:
            continue
        if isinstance(attr_val, str):
            return attr_val
        if isinstance(attr_val, (bytes, bytearray, memoryview)):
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
        # A module-like object may raise from __getattr__ for a missing
        # attribute; that must mean "not available", not a crashed write.
        try:
            fn = getattr(module, name, None)
        except Exception:
            continue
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
            try:
                text = _coerce_text(result)
            except Exception:
                continue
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


def _remove_quietly(tmp_name):
    """Remove a staged temp file, ignoring failures (already replaced/gone)."""
    try:
        os.remove(tmp_name)
    except OSError:
        pass


def _stage_temp(folder, path, content):
    """Write ``content`` to a temp file in ``folder``; return its name.

    The temp file is flushed (fsync is best-effort) and left for the
    caller to ``os.replace`` onto ``path`` or remove. ``errors="replace"``
    keeps lone surrogates in rendered text from crashing the write with
    ``UnicodeEncodeError``. On any failure the temp file is removed and
    the descriptor closed before re-raising.
    """
    fd, tmp_name = tempfile.mkstemp(prefix="." + path.name + ".", dir=str(folder))
    try:
        handle = os.fdopen(fd, "w", encoding="utf-8", errors="replace", newline="")
    except Exception:
        try:
            os.close(fd)
        except OSError:
            pass
        _remove_quietly(tmp_name)
        raise
    try:
        with handle:
            if isinstance(content, str):
                handle.write(content)
            else:
                handle.write(_coerce_override_text(content))
            handle.flush()
            try:
                os.fsync(handle.fileno())
            except OSError:
                pass
    except Exception:
        _remove_quietly(tmp_name)
        raise
    return tmp_name


def _atomic_write(path, content):
    """Write ``content`` to ``path`` atomically enough for concurrent readers."""
    path = Path(path)
    folder = path.parent
    folder.mkdir(parents=True, exist_ok=True)

    tmp_name = _stage_temp(folder, path, content)
    try:
        os.replace(tmp_name, path)
    except Exception:
        _remove_quietly(tmp_name)
        raise


def _atomic_write_both(md_path, md_text, html_path, html_text):
    """Write the markdown and HTML reports as one staged pair.

    Both contents are staged to temp files before either destination is
    replaced, so a failure while writing the second file (disk full,
    injected I/O error) leaves the first destination untouched instead
    of publishing a new markdown alongside a stale HTML.
    """
    staged = []
    try:
        for dest, content in ((Path(md_path), md_text), (Path(html_path), html_text)):
            dest.parent.mkdir(parents=True, exist_ok=True)
            staged.append((_stage_temp(dest.parent, dest, content), dest))
    except Exception:
        for tmp_name, _dest in staged:
            _remove_quietly(tmp_name)
        raise
    try:
        for tmp_name, dest in staged:
            os.replace(tmp_name, dest)
    except Exception:
        for tmp_name, _dest in staged:
            _remove_quietly(tmp_name)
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

    # _coerce_directory raises ValueError for a missing/empty directory
    # (an empty string used to mean "write into the current directory")
    # and TypeError for a non-path value.
    directory = _coerce_directory(directory)
    directory.mkdir(parents=True, exist_ok=True)

    if md_override is not None:
        md_text = _coerce_override_text(md_override)
    else:
        md_text = _render_markdown(report)

    if html_override is not None:
        html_text = _coerce_override_text(html_override)
    else:
        html_text = _render_html(report)

    md_path = directory / _MD_FILENAME
    html_path = directory / _HTML_FILENAME

    _atomic_write_both(md_path, md_text, html_path, html_text)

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
    """Tiny CLI: ``fleet_files <directory>`` is not a full CLI; kept for compat.

    Returns 0 when the directory was created, 2 for missing or unusable
    input. A single string/bytes/path argument is one directory, not an
    iterable of characters (``main("abc")`` creates ``abc``, not ``a``).
    """
    import sys

    if argv is None:
        argv = sys.argv[1:]
    if isinstance(argv, (str, bytes, bytearray, os.PathLike)):
        argv = [argv]
    else:
        try:
            argv = list(argv)
        except TypeError:
            return 2
    if not argv:
        return 2
    # Without a report we cannot do much; return 0 if dir created.
    try:
        directory = _coerce_directory(argv[0])
        directory.mkdir(parents=True, exist_ok=True)
    except (TypeError, ValueError, OSError):
        return 2
    return 0


__all__ = [
    "write", "write_files", "write_file", "write_report", "write_reports",
    "write_fleet", "write_all", "dump", "save", "export", "render_files",
    "render", "create", "publish", "generate", "generate_files", "make",
    "make_files", "main", "fleet_data", "fleet_markdown", "fleet_html",
]
