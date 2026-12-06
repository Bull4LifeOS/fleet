"""superleader.land_gate - the rule a lander applies to a READY note before landing.

A lander never lands on a bare READY: the builder must have left evidence (a SEEN note)
that the work was checked, and no FIX may have come in after that READY. This module turns
the note list of a row into a ("land" | "hold", why) verdict, so only checked work lands.
"""


def _note_text(note):
    if isinstance(note, dict):
        return str(note.get('note') or note.get('text') or '')
    return str(note)


def _is_ready(note):
    return _note_text(note).lstrip().startswith('READY ')


def _is_seen(note):
    return _note_text(note).lstrip().startswith('SEEN:')


def _is_fix(note):
    text = _note_text(note).lstrip()
    if not text.startswith('FIX'):
        return False
    # "FIXED" is not a FIX note: the kind must end at a word boundary.
    return len(text) == 3 or not text[3].isalnum()


def _parse_ready(note):
    parts = _note_text(note).split()
    # "READY <branch> <sha>"
    if len(parts) < 3:
        return None, ''
    return parts[1], parts[2]


def _ready_indices(notes):
    return [i for i, n in enumerate(notes) if _is_ready(n)]


def _had_seen(notes, ready_indices, pos):
    """Whether the READY at ready_indices[pos] had a SEEN after the previous READY."""
    prev = ready_indices[pos - 1] if pos > 0 else -1
    target = ready_indices[pos]
    for q in range(prev + 1, target):
        if _is_seen(notes[q]):
            return True
    return False


def _prefix_ok(a, b):
    """True when one sha is a prefix of the other and the shorter is at least 7 chars."""
    if not a or not b:
        return False
    short, long_ = (a, b) if len(a) <= len(b) else (b, a)
    if len(short) < 7:
        return False
    return long_.startswith(short)


def decide(notes, head_sha=None):
    """Return ("land" | "hold", why) for a row's note list (oldest first).

    The newest READY decides. Work lands only when a SEEN note sits between the
    previous READY and it (or an earlier READY of the same sha already had one),
    no FIX came after that READY, and (when head_sha is given) the READY's sha
    matches the branch head. Otherwise a specific hold reason is returned.
    """
    notes = list(notes or [])
    ris = _ready_indices(notes)
    if not ris:
        return ('hold', 'no READY')

    last_pos = len(ris) - 1
    newest_idx = ris[last_pos]
    _branch, sha = _parse_ready(notes[newest_idx])

    # A FIX after the newest READY means the builder must redo the work.
    for q in range(newest_idx + 1, len(notes)):
        if _is_fix(notes[q]):
            return ('hold', 'FIX after READY')

    # When the branch head is known, the READY must name it (prefix allowed).
    if head_sha is not None:
        if not _prefix_ok(sha, head_sha):
            return ('hold', 'READY names %s, the branch head is %s' % (sha, head_sha))

    # A SEEN between the previous READY and this one is the normal evidence.
    if _had_seen(notes, ris, last_pos):
        return ('land', 'SEEN before READY %s' % sha)

    # A re-post of one sha keeps the SEEN it earned earlier, but only when
    # no FIX invalidated the work in between.
    for pos in range(last_pos):
        _b, earlier_sha = _parse_ready(notes[ris[pos]])
        if earlier_sha != sha or not _had_seen(notes, ris, pos):
            continue
        if any(_is_fix(notes[q]) for q in range(ris[pos] + 1, newest_idx)):
            continue
        return ('land', 'SEEN before READY %s' % sha)

    return ('hold', 'no SEEN before READY %s' % sha)
