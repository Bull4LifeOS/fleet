"""One-page summary of leader numbers (sl_measures + free-leader notes) with before/after deltas.

A missing or stale source is flagged by name, never shown as 0.
Run as: python3 tools/sl_measures_summary.py [--measures PATH] [--free PATH] [--max-age-days N].
Exit 0 even when a source is absent: absence is reported in the output, not fatal.
"""

import argparse
import datetime
import json
import math
import os
from datetime import datetime, timezone


def _parse_ts(value):
    """Parse an ISO timestamp to an aware datetime, or None."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    # Handle both uppercase Z and lowercase z
    if text.endswith("Z") or text.endswith("z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def _stale_flag(name, data, now, max_age_days):
    """Return `STALE: <name> ...` when data's timestamp is too old."""
    if not data or now is None:
        return None
    if max_age_days is None:
        return None
    max_days = _num(max_age_days)
    if max_days is None:
        return None
    stamp = _parse_ts(data.get("generated_at"))
    if stamp is None:
        return None
    # Handle naive 'now' as UTC (like _parse_ts does)
    if stamp.tzinfo is None:
        from datetime import timezone
        stamp = stamp.replace(tzinfo=timezone.utc)
    if now.tzinfo is None:
        from datetime import timezone
        now = now.replace(tzinfo=timezone.utc)
    age_days = (now - stamp).total_seconds() / 86400.0
    if age_days > max_days:
        return f"STALE: {_one_line(name)} (age {age_days:.1f}d > {max_days:g}d)"
    return None


def _num(value):
    """Return a finite float, or None for None/bool/non-numeric/non-finite."""
    if value is None:
        return None
    if isinstance(value, bool):
        return None
    try:
        f = float(value)
    except (ValueError, TypeError):
        return None
    if not math.isfinite(f):
        return None
    return f


def _pct(part, total):
    """Return part/total as a percent float, or None when unknowable."""
    # Use _num to handle non-finite values and truthy zero-strings
    p = _num(part)
    t = _num(total)
    if p is None or t is None or t == 0:
        return None
    return 100.0 * p / t


def _as_pct(value):
    """Read a score stored as a fraction (0..1) or already as percent."""
    v = _num(value)
    if v is None:
        return None
    return v * 100.0 if v <= 1.0 else v


def _as_dict(value):
    """Return value as dict, or empty dict if not a dict."""
    if isinstance(value, dict):
        return value
    return {}


def _one_line(text):
    """Collapse CR/LF into space to prevent line forgery."""
    return text.replace("\r", " ").replace("\n", " ")


def _pct_line(label, current, prior):
    """One metric line: current percent, delta vs prior when present."""
    if current is None:
        return None
    if prior is None:
        return f"{label}: {current:.1f}% (no prior)"
    return f"{label}: {current:.1f}% ({current - prior:+.1f} vs prior {prior:.1f}%)"


def _delta_line(label, cur, prior):
    """One number line with delta: cur (+delta vs prior)."""
    if cur is None:
        return None
    if prior is None:
        return f"{label}: {cur} (no prior)"
    return f"{label}: {cur} ({cur - prior:+g} vs prior {prior})"


def _missing_line(label, name):
    """Metric line for an absent source/field: named, never a zero."""
    return f"{label}: MISSING ({name})"


def _stale_source_flag(name, data, now, max_age_days):
    """Return STALE source flag, or None if not stale."""
    if not data or now is None:
        return None
    if max_age_days is None:
        return None
    max_days = _num(max_age_days)
    if max_days is None:
        return None
    # Handle non-dict data (render as UNREADABLE, not crash)
    if not isinstance(data, dict):
        return None
    stamp = _parse_ts(data.get("generated_at"))
    if stamp is None:
        return None
    # Handle naive 'now' as UTC (like _parse_ts does)
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    age_days = (now - stamp).total_seconds() / 86400.0
    if age_days > max_days:
        return f"STALE: {_one_line(name)} (age {age_days:.1f}d > {max_days:g}d)"
    return None


def _empty_source_flag(name, data):
    """Return EMPTY flag for present-but-empty source."""
    if data == {}:
        return f"EMPTY: {name}"
    return None


def render_summary(measures, free, *, now=None, max_age_days=7,
                   measures_name="sl_measures.json", free_name="free-leaders.txt",
                   measures_flag=None, free_flag=None):
    """Render the one-page summary from parsed source dicts (or None)."""
    # Sanitize names to prevent line forgery
    measures_name = _one_line(measures_name)
    free_name = _one_line(free_name)
    if measures_flag is None:
        if measures is None:
            measures_flag = f"MISSING: {measures_name}"
        elif not isinstance(measures, dict):
            measures_flag = f"UNREADABLE: {measures_name}"
        else:
            measures_flag = _empty_source_flag(measures_name, measures) or \
                           _stale_source_flag(measures_name, measures, now, max_age_days) or "OK"
    if free_flag is None:
        if free is None:
            free_flag = f"MISSING: {free_name}"
        elif not isinstance(free, dict):
            free_flag = f"UNREADABLE: {free_name}"
        else:
            free_flag = _empty_source_flag(free_name, free) or \
                       _stale_source_flag(free_name, free, now, max_age_days) or "OK"
    lines = [
        "Leader numbers summary",
        f"Source {measures_name}: {measures_flag or 'OK'}",
        f"Source {free_name}: {free_flag or 'OK'}",
    ]
    stale_suffix = " [STALE]" if (measures_flag or "").startswith("STALE") else ""

    queued = _as_dict((measures if isinstance(measures, dict) else {}).get("queued_goals"))
    queued_line = _pct_line("queued-goal %",
                             _pct(queued.get("queued"), queued.get("total")),
                             _pct(queued.get("prior_queued"), queued.get("prior_total")))
    lines.append((queued_line or _missing_line("queued-goal %", measures_name)) + stale_suffix)

    exam = _as_dict((measures if isinstance(measures, dict) else {}).get("kit_exam_score"))
    exam_line = _pct_line("kit exam score",
                           _as_pct(exam.get("current")), _as_pct(exam.get("prior")))
    lines.append((exam_line or _missing_line("kit exam score", measures_name)) + stale_suffix)

    gain = _as_dict((measures if isinstance(measures, dict) else {}).get("gain_delta"))
    if gain.get("current") is None:
        lines.append(_missing_line("gain_delta", measures_name) + stale_suffix)
    else:
        cur = _num(gain.get("current"))
        prior = _num(gain.get("prior"))
        if cur is None:
            lines.append(_missing_line("gain_delta", measures_name) + stale_suffix)
        elif prior is None:
            lines.append(f"gain_delta: {cur:+.3f} (no prior)")
        else:
            lines.append(f"gain_delta: {cur:+.3f} ({cur - prior:+.3f} vs prior {prior:+.3f})")

    replans = _as_dict((measures if isinstance(measures, dict) else {}).get("replans"))
    if replans.get("current") is None:
        lines.append(_missing_line("replans", measures_name) + stale_suffix)
    else:
        cur_val = replans.get("current")
        prior_val = replans.get("prior")
        if cur_val is None:
            lines.append(_missing_line("replans", measures_name) + stale_suffix)
        elif prior_val is None:
            cur = _num(cur_val)
            if cur is None:
                lines.append(_missing_line("replans", measures_name) + stale_suffix)
            else:
                lines.append(f"replans: {cur:g} (no prior)")
        else:
            cur = _num(cur_val)
            prior = _num(prior_val)
            if cur is None:
                lines.append(_missing_line("replans", measures_name) + stale_suffix)
            elif prior is None:
                lines.append(f"replans: {cur:g} (no prior)")
            else:
                lines.append(f"replans: {cur:g} ({cur - prior:+g} vs prior {prior:g})")

    free_stale = " [STALE]" if (free_flag or "").startswith("STALE") else ""
    first_line = _pct_line("first-try %",
                           _pct((free if isinstance(free, dict) else {}).get("first_try"), (free if isinstance(free, dict) else {}).get("landed")),
                           _pct((free if isinstance(free, dict) else {}).get("prior_first_try"), (free if isinstance(free, dict) else {}).get("prior_landed")))
    lines.append((first_line or _missing_line("first-try %", free_name)) + free_stale)
    return "\n".join(lines) + "\n"


def _load_json(path):
    """Load a JSON object file; return (data, flag) with name in flag."""
    # Decode path to handle Path objects
    path_str = os.fsdecode(path)
    name = os.path.basename(path_str)
    if not os.path.exists(path_str):
        return None, f"MISSING: {name}"
    try:
        with open(path_str, encoding="utf-8-sig") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return None, f"UNREADABLE: {name}"
    if not isinstance(data, dict):
        return None, f"UNREADABLE: {name}"
    return data, None


def _load_free_notes(path):
    """Load free-leader notes: JSON counts, or `key: value` text lines."""
    # Decode path to handle Path objects
    path_str = os.fsdecode(path)
    name = os.path.basename(path_str)
    # Match .json suffix case-insensitively
    if path_str.lower().endswith(".json"):
        return _load_json(path_str)
    if not os.path.exists(path_str):
        return None, f"MISSING: {name}"
    try:
        with open(path_str, encoding="utf-8-sig") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError):
        return None, f"UNREADABLE: {name}"
    data = {}
    for raw in text.splitlines():
        key, sep, value = raw.partition(":")
        if not sep:
            continue
        key, value = key.strip(), value.strip()
        if key == "generated_at":
            data[key] = value
            continue
        try:
            data[key] = int(value)
        except ValueError:
            try:
                data[key] = float(value)
            except ValueError:
                continue
    return data, None


def build_summary(measures_path="sl_measures.json", free_path="free-leaders.txt",
                  now=None, max_age_days=7):
    """Read both sources and render the summary; absent files are named."""
    if now is None:
        now = datetime.now(timezone.utc)
    measures, measures_flag = _load_json(measures_path)
    free, free_flag = _load_free_notes(free_path)
    if measures is not None and measures_flag is None:
        measures_flag = _stale_source_flag(
            os.path.basename(os.fsdecode(measures_path)), measures, now, max_age_days)
    if free is not None and free_flag is None:
        free_flag = _stale_source_flag(
            os.path.basename(os.fsdecode(free_path)), free, now, max_age_days)
    return render_summary(measures, free, now=now, max_age_days=max_age_days,
                          measures_name=os.path.basename(os.fsdecode(measures_path)) if measures_path else "sl_measures.json",
                          free_name=os.path.basename(os.fsdecode(free_path)) if free_path else "free-leaders.txt",
                          measures_flag=measures_flag, free_flag=free_flag)


def main(argv=None):
    """Print the leader-numbers summary; return 0 (absence is reported)."""
    parser = argparse.ArgumentParser(
        description="One-page summary of leader numbers with deltas.")
    parser.add_argument("--measures", default="sl_measures.json")
    parser.add_argument("--free", default="free-leaders.txt")
    parser.add_argument("--max-age-days", type=float, default=7)
    args = parser.parse_args(argv)
    print(build_summary(args.measures, args.free, max_age_days=args.max_age_days), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())