#!/usr/bin/env python3
"""Check dated sources in study markdown files for staleness.

A dated source is a valid YYYY-MM-DD date on a non-heading line.
tool/model/API sources older than 60 days from the file's reference
date are STALE; method sources older than 2 years are STALE.
Reference date: the file's Date:/Study date:/Updated: line if any,
else --today, else today.
"""

import argparse
import datetime
import os
import re
import sys

DATE_RE = re.compile(r'(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)')
REF_RE = re.compile(
    r'(?i)^\s*(?:[-*+]\s*)?(?:#+\s*)?\*{0,2}\s*(?:date|study date|updated)'
    r'\s*\*{0,2}\s*:\s*\*{0,2}\s*(?<!\d)(\d{4}-\d{2}-\d{2})(?!\d)')
HEADING_RE = re.compile(r'^(#{1,6})\s+(.*)$')
SOURCES_RE = re.compile(r'\bsources?\b', re.IGNORECASE)
KEYWORDS = (
    (re.compile(r'\btools?\b', re.IGNORECASE), 'tool'),
    (re.compile(r'\bmodels?\b', re.IGNORECASE), 'model'),
    (re.compile(r'\bapis?\b', re.IGNORECASE), 'api'),
    (re.compile(r'\bmethods?\b', re.IGNORECASE), 'method'),
)

TOOL_LIMIT_DAYS = 60


class FreshnessError(Exception):
    """A file cannot be checked (bad date or unreadable encoding)."""


def parse_date(text):
    """Parse YYYY-MM-DD into a date (raises ValueError if invalid)."""
    return datetime.date(int(text[0:4]), int(text[5:7]), int(text[8:10]))


def heading_category(text):
    """Category from a heading's keywords, or None."""
    for kw, cat in KEYWORDS:
        if kw.search(text):
            return cat
    return None


def line_category(line, match_start, heading_cat):
    """Category for one date: keyword closest to it on the line."""
    best = None
    best_dist = None
    for kw, cat in KEYWORDS:
        m = kw.search(line)
        if m is None:
            continue
        dist = abs(m.start() - match_start)
        if best_dist is None or dist < best_dist:
            best = cat
            best_dist = dist
    return best if best is not None else (heading_cat or 'tool')


def two_years_before(reference):
    """The date exactly 2 calendar years before reference (Feb-29 clamps)."""
    try:
        return reference.replace(year=reference.year - 2)
    except ValueError:
        return reference.replace(year=reference.year - 2, day=28)


def is_stale(cat, when, reference):
    """True if a source of this category dated `when` is stale at reference."""
    if cat == 'method':
        return when < two_years_before(reference)
    return (reference - when).days > TOOL_LIMIT_DAYS


def find_reference(lines):
    """First stated reference date among the lines, or None.

    Raises FreshnessError if a reference line carries an invalid date:
    silently falling back would judge the file against the wrong date.
    """
    for line in lines:
        m = REF_RE.match(line)
        if m:
            try:
                return parse_date(m.group(1))
            except ValueError:
                raise FreshnessError('invalid reference date %s' % m.group(1))
    return None


def check_file(path, today):
    """Return (stale_lines, summary_line) for one file."""
    try:
        with open(path, encoding='utf-8-sig') as f:
            lines = f.read().splitlines()
    except UnicodeDecodeError:
        raise FreshnessError('file is not valid UTF-8')
    reference = find_reference(lines) or today or datetime.date.today()
    has_sources = any(
        SOURCES_RE.search(HEADING_RE.match(line).group(2))
        for line in lines if HEADING_RE.match(line))
    by_level = {}
    in_sources = False
    sources_level = None
    dated = []
    stale = []
    for line in lines:
        hm = HEADING_RE.match(line)
        if hm:
            level = len(hm.group(1))
            text = hm.group(2)
            own = heading_category(text)
            for lv in [k for k in by_level if k >= level]:
                del by_level[lv]
            if own is not None:
                by_level[level] = own
                heading_cat = own
            elif by_level:
                heading_cat = by_level[max(by_level)]
            else:
                heading_cat = None
            if SOURCES_RE.search(text):
                in_sources = True
                sources_level = level
            elif in_sources and level <= sources_level:
                in_sources = False
                sources_level = None
            continue
        if REF_RE.match(line):
            continue
        if has_sources and not in_sources:
            continue
        if by_level:
            heading_cat = by_level[max(by_level)]
        else:
            heading_cat = None
        for m in DATE_RE.finditer(line):
            try:
                d = parse_date(m.group(0))
            except ValueError:
                raise FreshnessError('invalid date %s' % m.group(0))
            cat = line_category(line, m.start(), heading_cat)
            dated.append(d)
            if is_stale(cat, d, reference):
                age = (reference - d).days
                stale.append('STALE %s %s age=%dd' % (cat, d.isoformat(), age))
    oldest = min(dated).isoformat() if dated else '-'
    summary = '%s: dated=%d oldest=%s reference=%s' % (
        path, len(dated), oldest, reference.isoformat())
    return stale, summary


def expand(paths):
    """Expand directories to their .md files."""
    out = []
    for p in paths:
        if os.path.isdir(p):
            names = sorted(n for n in os.listdir(p) if n.endswith('.md'))
            out.extend(os.path.join(p, n) for n in names)
        else:
            out.append(p)
    return out


def selftest():
    """Run internal checks; return 0 if all pass."""
    checks = []
    checks.append((datetime.date(2026, 6, 1) - datetime.date(2026, 4, 1)).days == 61)
    checks.append((datetime.date(2026, 6, 1) - datetime.date(2026, 4, 2)).days == 60)
    checks.append(parse_date('2024-02-29') == datetime.date(2024, 2, 29))
    checks.append(heading_category('Methods') == 'method')
    checks.append(heading_category('Tools') == 'tool')
    checks.append(heading_category('Findings') is None)
    checks.append(line_category('- tool: Foo, 2026-04-01', 15, None) == 'tool')
    checks.append(line_category('- method: M, 2024-01-01', 16, None) == 'method')
    checks.append(line_category('- Foo, 2026-04-01', 7, 'method') == 'method')
    checks.append(line_category('- Foo, 2026-04-01', 7, None) == 'tool')
    checks.append(find_reference(['Date: 2026-06-01']) == datetime.date(2026, 6, 1))
    checks.append(find_reference(['Study date: 2026-01-01.']) == datetime.date(2026, 1, 1))
    checks.append(find_reference(['# S']) is None)
    passed = sum(1 for c in checks if c)
    print('selftest: %d of %d' % (passed, len(checks)))
    return 0 if passed == len(checks) else 1


def main(argv=None):
    """CLI entry point."""
    ap = argparse.ArgumentParser(description='Check study source freshness.')
    ap.add_argument('paths', nargs='*', help='study .md files or directories')
    ap.add_argument('--today', help='reference date YYYY-MM-DD')
    ap.add_argument('--selftest', action='store_true', help='run internal checks')
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    today = None
    if args.today:
        try:
            today = parse_date(args.today)
        except ValueError:
            ap.error('--today must be a valid YYYY-MM-DD date: %s' % args.today)
    if not args.paths:
        ap.error('at least one file or directory is required')
    files = expand(args.paths)
    if not files:
        print('error: no input files', file=sys.stderr)
        return 2
    any_stale = False
    for path in files:
        if not os.path.isfile(path):
            print('error: no such file: %s' % path, file=sys.stderr)
            return 2
        try:
            stale, summary = check_file(path, today)
        except FreshnessError as exc:
            print('error: %s: %s' % (path, exc), file=sys.stderr)
            return 2
        print(summary)
        for line in stale:
            print(line)
        any_stale = any_stale or bool(stale)
    return 1 if any_stale else 0


if __name__ == '__main__':
    raise SystemExit(main())
