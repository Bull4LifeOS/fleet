"""Rank rows by gain per cost; ties by age (older first). Input: JSON lines or a markdown table."""
import json


def _num(v, default=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def parse(text):
    rows = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("{"):
            try:
                rows.append(json.loads(s))
            except ValueError:
                pass
    if rows:
        return rows
    header = None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if header is None:
            header = [c.lower() for c in cells]
            continue
        rows.append(dict(zip(header, cells)))
    return [r for r in rows if "gain" in r and "cost" in r]


def score(row):
    return _num(row.get("gain")) / max(_num(row.get("cost")), 0.01)


def rank(rows):
    return sorted(rows, key=lambda r: (-score(r), -_num(r.get("age"))))
