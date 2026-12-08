"""superleader.ledger - a ledger of approaches that failed, so no agent tries them again.

An entry is one JSON line: {"t", "subject", "approach", "verdict", "why"}, where verdict is "refuted" or "kept".
The ledger appends entries to a file and reads them back; a broken line is skipped instead of aborting the read.
do_not_repeat finds the refuted entries whose approach overlaps a given text, best first.
"""


import json
import math
import os
import re
import time
from pathlib import Path


_VALID_VERDICTS = ("refuted", "kept")


def _words(text):
    """Lowercase words of 3+ letters in text, as a set."""
    if isinstance(text, (bytes, bytearray)):
        text = bytes(text).decode("utf-8", "replace")
    elif not isinstance(text, str):
        text = "" if text is None else str(text)
    return {w for w in re.findall(r"[^\W\d_]+", text.lower(), re.UNICODE) if len(w) >= 3}


def _resolved_path(path):
    """Path to use for all ledger I/O.

    Expands ``~`` and treats backslashes as separators, so a path written
    the way a Windows user would write it resolves the same way in add()
    and in entries(). Raises TypeError for a non-string/non-path-like path
    (or one whose fspath is bytes) and ValueError for an empty path.
    """
    if isinstance(path, bytes) or not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be a string or path-like object")
    try:
        text = os.fspath(path)
    except TypeError as exc:
        raise TypeError("path must be a string or path-like object") from exc
    if isinstance(text, bytes):
        raise TypeError("path must be a string or path-like object")
    if not text:
        raise ValueError("path must be non-empty")
    if "\\" in text:
        text = text.replace("\\", "/")
    return Path(text).expanduser()


class Ledger:
    """Append-only ledger of approaches, stored as one JSON object per line."""

    def __init__(self, path):
        self.path = path

    def add(self, subject, approach, verdict, why):
        """Append one entry after validating verdict and non-empty fields.

        Raises ValueError naming the field that failed validation.
        """
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("subject must be non-empty")
        if not isinstance(approach, str) or not approach.strip():
            raise ValueError("approach must be non-empty")
        if verdict not in _VALID_VERDICTS:
            raise ValueError("verdict must be 'refuted' or 'kept'")
        if not isinstance(why, str) or not why.strip():
            raise ValueError("why must be non-empty")

        entry = {
            "t": time.time(),
            "subject": subject,
            "approach": approach,
            "verdict": verdict,
            "why": why,
        }
        path = _resolved_path(self.path)
        folder = path.parent
        if str(folder) not in ("", "."):
            folder.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8", newline=None) as handle:
            handle.write(json.dumps(entry) + "\n")

    def entries(self):
        """Read all entries back in file order, skipping broken lines."""
        try:
            path = _resolved_path(self.path)
        except (TypeError, ValueError, RuntimeError):
            return []
        out = []
        try:
            # utf-8-sig reads plain utf-8 unchanged and also drops a BOM,
            # which Windows editors often prepend to the first entry.
            with open(path, "r", encoding="utf-8-sig", errors="replace", newline=None) as handle:
                for line in handle:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except (ValueError, TypeError, RecursionError):
                        continue
                    if not isinstance(obj, dict):
                        continue
                    out.append(obj)
        except (OSError, ValueError, RuntimeError):
            # Missing, unreadable or otherwise unopenable ledger (including
            # a directory, a permission error, or a path with a null byte):
            # a lead reading history must not crash on it. Whatever was
            # read before a mid-read failure is still returned.
            return out
        return out

    def do_not_repeat(self, text, min_overlap=0.5):
        """Refuted entries whose approach shares at least min_overlap of its words with text.

        Overlap is |approach words ∩ text words| / |approach words| (words of 3+ letters,
        lowercased). Results are sorted with the best overlap first.
        """
        if isinstance(min_overlap, bool) or not isinstance(min_overlap, (int, float)):
            raise ValueError("min_overlap must be a number between 0 and 1")
        min_overlap = float(min_overlap)
        if not math.isfinite(min_overlap) or not 0.0 <= min_overlap <= 1.0:
            raise ValueError("min_overlap must be a number between 0 and 1")
        text_words = _words(text)
        scored = []
        for index, entry in enumerate(self.entries()):
            if entry.get("verdict") != "refuted":
                continue
            approach_words = _words(entry.get("approach", ""))
            if not approach_words:
                # No comparable words (missing/numeric/punctuation-only
                # approach): there is nothing to warn against, even at a
                # zero threshold.
                continue
            overlap = len(approach_words & text_words) / len(approach_words)
            if overlap >= min_overlap:
                scored.append((overlap, index, entry))
        scored.sort(key=lambda item: (-item[0], item[1]))
        return [entry for _, _, entry in scored]