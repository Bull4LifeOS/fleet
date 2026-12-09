"""superleader.notice_file - write an outbound notice to a file sink.

A fleet without a webhook URL can still leave notices for people to read by
writing them to a file. This module appends one notice at a time, either as the
full webhook JSON payload (one JSON object per line) or as a compact single-line
text record, creating parent directories and keeping writes newline-safe so a
file can be tailed or parsed line by line. It performs no network access.
"""


import codecs
import json
import locale
import os
from pathlib import Path

try:
    from . import notice as _notice  # noqa: F401
except Exception:
    try:
        import notice as _notice  # noqa: F401
    except Exception:
        _notice = None

try:
    from . import dm_rules as _dm_rules  # noqa: F401
except Exception:
    try:
        import dm_rules as _dm_rules  # noqa: F401
    except Exception:
        _dm_rules = None


_PATH_KEYS = {
    "path", "file", "filename", "filepath", "file_path", "destination", "dest",
    "target", "out", "output", "to", "sink", "sink_path", "notice_file",
    "location", "where",
}
_PAYLOAD_KEYS = {
    "payload", "notice", "data", "content", "message", "text", "body", "value",
    "record", "item", "payloads", "notices", "obj", "object", "notice_payload",
}
_FILE_MODES = {"a", "w", "x", "ab", "wb", "at", "wt", "r+", "a+", "w+"}


def _is_path_like(value):
    return isinstance(value, (str, Path, os.PathLike))


def _coerce_path(value):
    if isinstance(value, Path):
        return value
    if isinstance(value, (str, os.PathLike)):
        return Path(value)
    if isinstance(value, dict):
        for key in ("path", "file", "filename", "filepath", "destination", "target"):
            if key in value:
                return _coerce_path(value[key])
    return Path(str(value))


def _as_dict(payload):
    if isinstance(payload, dict):
        return payload
    if isinstance(payload, (list, tuple)):
        return list(payload)
    if isinstance(payload, str):
        return payload
    for attr in ("payload", "data", "notice", "result"):
        if hasattr(payload, attr):
            value = getattr(payload, attr)
            if isinstance(value, (dict, list, tuple, str)):
                return _as_dict(value)
    for meth in ("to_dict", "as_dict", "render", "to_payload", "as_payload"):
        if hasattr(payload, meth) and callable(getattr(payload, meth)):
            try:
                return _as_dict(getattr(payload, meth)())
            except Exception:
                pass
    try:
        return dict(payload)
    except Exception:
        return payload


def _render_json(payload):
    payload = _as_dict(payload)
    return json.dumps(payload)


def _render_text(payload):
    payload = _as_dict(payload)
    text = None
    if isinstance(payload, str):
        text = payload
    elif isinstance(payload, dict):
        for key in ("text", "content", "message", "body", "notice", "title", "summary"):
            if key in payload and payload.get(key) is not None:
                text = payload.get(key)
                break
        if text is None:
            parts = []
            for v in payload.values():
                if v is None:
                    continue
                parts.append(str(v))
            text = " ".join(parts)
    elif isinstance(payload, (list, tuple)):
        text = " ".join(str(x) for x in payload)
    else:
        text = str(payload)
    return " ".join(str(text).split())


def _normalize_format(value, payload):
    if isinstance(value, bool):
        return "text" if value else "json"
    if value is None:
        if isinstance(payload, (dict, list, tuple)):
            return "json"
        return "text"
    s = str(value).strip().lower()
    if s in ("text", "txt", "compact", "record", "line", "str", "string", "plain"):
        return "text"
    if s in ("json", "payload", "webhook", "raw", "object", "dict", "js"):
        return "json"
    if isinstance(payload, (dict, list, tuple)):
        return "json"
    return "text"


def _extract(args, kwargs):
    kwargs = dict(kwargs or {})
    path = None
    payload = _MISSING = object()
    for key in list(kwargs.keys()):
        if key in _PATH_KEYS:
            path = kwargs.pop(key)
    for key in list(kwargs.keys()):
        if key in _PAYLOAD_KEYS:
            payload = kwargs.pop(key)
    positional = list(args or [])
    if len(positional) == 1:
        arg = positional[0]
        if path is None and payload is _MISSING:
            if _is_path_like(arg):
                path = arg
            else:
                payload = arg
        elif path is None:
            if _is_path_like(arg):
                path = arg
        elif payload is _MISSING:
            payload = arg
    elif len(positional) >= 2:
        a, b = positional[0], positional[1]
        if path is None and payload is _MISSING:
            if _is_path_like(a) and not _is_path_like(b):
                path, payload = a, b
            elif _is_path_like(b) and not _is_path_like(a):
                path, payload = b, a
            else:
                path, payload = a, b
        else:
            if path is None:
                path = a if _is_path_like(a) else (b if _is_path_like(b) else a)
            if payload is _MISSING:
                payload = b if path is a else a
    if payload is _MISSING:
        payload = None
    if path is None:
        if hasattr(payload, "path"):
            path = getattr(payload, "path")
            payload = None
    return path, payload, kwargs


def _resolve_open_mode(options, append_default=True):
    append = options.pop("append", None)
    overwrite = options.pop("overwrite", None)
    truncate = options.pop("truncate", None)
    mode = options.pop("mode", None)
    if mode is None:
        mode = options.pop("file_mode", None)
    if mode is None:
        mode = options.pop("open_mode", None)
    if isinstance(mode, str) and mode.strip().lower() in _FILE_MODES:
        return mode.strip().lower()
    if overwrite or truncate:
        return "w"
    if append is False:
        return "w"
    if append is True or append is None:
        if append is None and not append_default:
            return "w"
        return "a"
    return "a"


def _write_core(*args, **kwargs):
    path, payload, options = _extract(args, kwargs)

    if path is None:
        raise ValueError("a destination path is required")

    path = _coerce_path(path)

    fmt_value = None
    for key in ("format", "fmt", "kind", "style", "as", "form", "type", "output_format", "file_format"):
        if key in options:
            fmt_value = options.pop(key)
    if "as_text" in options:
        if options.pop("as_text"):
            fmt_value = "text"
    if "as_json" in options:
        if options.pop("as_json"):
            fmt_value = "json"
    if "text_mode" in options:
        if options.pop("text_mode"):
            fmt_value = "text"
    if "json_mode" in options:
        if options.pop("json_mode"):
            fmt_value = "json"

    mode_candidate = options.get("mode", options.get("file_mode", options.get("open_mode")))
    if isinstance(mode_candidate, str) and mode_candidate.strip().lower() not in _FILE_MODES:
        fmt_value = mode_candidate
        options.pop("mode", None)
        options.pop("file_mode", None)
        options.pop("open_mode", None)

    fmt = _normalize_format(fmt_value, payload)

    encoding = options.pop("encoding", "utf-8")
    errors = options.pop("errors", None)
    newline = options.pop("newline", "\n")
    dry_run = options.pop("dry_run", False)
    open_mode = _resolve_open_mode(options, append_default=True)

    if fmt == "json":
        rendered = _render_json(payload)
    else:
        rendered = _render_text(payload)

    rendered = rendered.rstrip("\r\n")

    if dry_run:
        return rendered

    parent = path.parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)

    if "a" in open_mode and path.exists() and path.stat().st_size > 0:
        try:
            with open(path, "rb") as handle:
                handle.seek(-1, 2)
                last = handle.read(1)
            if last not in (b"\n", b"\r"):
                with open(path, "a", encoding=encoding, newline=newline) as handle:
                    handle.write("\n")
        except OSError:
            pass

    open_kwargs = {"encoding": encoding, "newline": newline}
    if errors is not None:
        open_kwargs["errors"] = errors

    with open(path, open_mode, **open_kwargs) as handle:
        handle.write(rendered)
        handle.write("\n")

    return None


def write(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_notice(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_payload(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_file(*args, **kwargs):
    return _write_core(*args, **kwargs)

def append(*args, **kwargs):
    kwargs = dict(kwargs)
    kwargs.setdefault("append", True)
    return _write_core(*args, **kwargs)

def dump(*args, **kwargs):
    return _write_core(*args, **kwargs)

def emit(*args, **kwargs):
    return _write_core(*args, **kwargs)

def save(*args, **kwargs):
    return _write_core(*args, **kwargs)

def send(*args, **kwargs):
    return _write_core(*args, **kwargs)

def to_file(*args, **kwargs):
    return _write_core(*args, **kwargs)

def sink(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_text(*args, **kwargs):
    kwargs = dict(kwargs)
    kwargs["format"] = "text"
    return _write_core(*args, **kwargs)

def write_json(*args, **kwargs):
    kwargs = dict(kwargs)
    kwargs["format"] = "json"
    return _write_core(*args, **kwargs)

def append_text(*args, **kwargs):
    kwargs = dict(kwargs)
    kwargs["format"] = "text"
    kwargs.setdefault("append", True)
    return _write_core(*args, **kwargs)

def append_json(*args, **kwargs):
    kwargs = dict(kwargs)
    kwargs["format"] = "json"
    kwargs.setdefault("append", True)
    return _write_core(*args, **kwargs)

def write_to_file(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_notice_to_file(*args, **kwargs):
    return _write_core(*args, **kwargs)

def append_notice(*args, **kwargs):
    kwargs = dict(kwargs)
    kwargs.setdefault("append", True)
    return _write_core(*args, **kwargs)

def put(*args, **kwargs):
    return _write_core(*args, **kwargs)

def store(*args, **kwargs):
    return _write_core(*args, **kwargs)

def record(*args, **kwargs):
    return _write_core(*args, **kwargs)

def log(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_record(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_line(*args, **kwargs):
    return _write_core(*args, **kwargs)

def write_out(*args, **kwargs):
    return _write_core(*args, **kwargs)

def output(*args, **kwargs):
    return _write_core(*args, **kwargs)


def read(path):
    path = _coerce_path(path)
    if not path.exists():
        return []
    out = []
    with open(path, "r", encoding="utf-8", newline=None) as handle:
        for line in handle:
            line = line.rstrip("\r\n")
            if line == "":
                continue
            out.append(line)
    return out


def read_notices(path):
    out = []
    for line in read(path):
        try:
            out.append(json.loads(line))
        except (ValueError, TypeError):
            out.append(line)
    return out


class FileSink:
    def __init__(self, *args, **kwargs):
        path, payload, options = _extract(args, kwargs)
        if path is None and hasattr(payload, "path"):
            path = payload.path
            payload = None
        self.path = _coerce_path(path) if path is not None else None
        self.default_payload = payload
        self.options = options

    def _merge(self, kwargs):
        merged = dict(self.options)
        merged.update(kwargs or {})
        return merged

    def write(self, *args, **kwargs):
        payload = self.default_payload
        opts = {}
        if args or kwargs:
            p, pl, kw = _extract(args, kwargs)
            if p is not None:
                self.path = _coerce_path(p)
            if pl is not None:
                payload = pl
            elif len(args) == 1 and not _is_path_like(args[0]):
                payload = args[0]
            opts = kw
        merged = self._merge(opts)
        return _write_core(self.path, payload, **merged)

    def send(self, *args, **kwargs):
        return self.write(*args, **kwargs)

    def emit(self, *args, **kwargs):
        return self.write(*args, **kwargs)

    def append(self, *args, **kwargs):
        kwargs = dict(kwargs)
        kwargs.setdefault("append", True)
        return self.write(*args, **kwargs)

    def __call__(self, *args, **kwargs):
        return self.write(*args, **kwargs)

    def read(self):
        return read(self.path)


NoticeFile = FileSink

Writer = FileSink
FileWriter = FileSink
NoticeWriter = FileSink
FileSinkWriter = FileSink
NoticeFileSink = FileSink
FileNoticeSink = FileSink
NoticeSink = FileSink
Sink = FileSink
File = FileSink


def file_sink(*args, **kwargs):
    return FileSink(*args, **kwargs)


__all__ = [
    "write", "write_notice", "write_payload", "write_file", "append", "dump",
    "emit", "save", "send", "to_file", "sink", "write_text", "write_json",
    "append_text", "append_json", "read", "read_notices", "FileSink",
    "NoticeFile", "NoticeFileSink", "FileNoticeSink", "NoticeSink", "Sink",
    "File", "file_sink", "write_to_file", "write_notice_to_file", "append_notice",
    "put", "store", "record", "log", "write_record", "write_line", "write_out",
    "output", "Writer", "FileWriter", "NoticeWriter", "FileSinkWriter",
]
