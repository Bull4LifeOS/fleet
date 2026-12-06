"""superleader.ledger - a ledger of approaches that failed, so no agent tries them again.

An entry is one JSON line: {"t", "subject", "approach", "verdict", "why"}, where verdict is "refuted" or "kept".
The ledger appends entries to a file and reads them back; a broken line is skipped instead of aborting the read.
do_not_repeat finds the refuted entries whose approach overlaps a given text, best first.
"""


import json
import re
import time
from pathlib import Path


_VALID_VERDICTS = ("refuted", "kept")


def _words(text):
    """Lowercase words of 3+ letters in text, as a set."""
    if not isinstance(text, str):
        text = "" if text is None else str(text)
    return {w for w in re.findall(r"[^\W\d_]+", text.lower(), re.UNICODE) if len(w) >= 3}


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
        folder = Path(self.path).expanduser().parent
        if str(folder) not in ("", "."):
            folder.mkdir(parents=True, exist_ok=True)
        with open(self.path, "a", encoding="utf-8", newline=None) as handle:
            handle.write(json.dumps(entry) + "\n")

    def entries(self):
        """Read all entries back in file order, skipping broken lines."""
        if not Path(self.path).exists():
            return []
        out = []
        with open(self.path, "r", encoding="utf-8", errors="replace", newline=None) as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except (ValueError, TypeError):
                    continue
                if not isinstance(obj, dict):
                    continue
                out.append(obj)
        return out

    def do_not_repeat(self, text, min_overlap=0.5):
        """Refuted entries whose approach shares at least min_overlap of its words with text.

        Overlap is |approach words ∩ text words| / |approach words| (words of 3+ letters,
        lowercased). Results are sorted with the best overlap first.
        """
        text_words = _words(text)
        scored = []
        for index, entry in enumerate(self.entries()):
            if entry.get("verdict") != "refuted":
                continue
            approach_words = _words(entry.get("approach", ""))
            if approach_words:
                overlap = len(approach_words & text_words) / len(approach_words)
            else:
                overlap = 0.0
            if overlap >= min_overlap:
                scored.append((overlap, index, entry))
        scored.sort(key=lambda item: (-item[0], item[1]))
        return [entry for _, _, entry in scored]