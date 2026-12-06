from superleader import land_gate


def _n(note, by='agent'):
    return {'by': by, 'note': note}


def test_no_ready():
    assert land_gate.decide([_n('SEEN: x')]) == ('hold', 'no READY')


def test_fix_after_ready():
    notes = [
        _n('SEEN: x'),
        _n('READY b sha1'),
        _n('FIX: broken test'),
    ]
    assert land_gate.decide(notes) == ('hold', 'FIX after READY')


def test_no_seen_before_ready():
    notes = [_n('READY b sha1')]
    assert land_gate.decide(notes) == ('hold', 'no SEEN before READY sha1')


def test_land_seen_between_previous_and_newest():
    notes = [
        _n('READY b sha1'),
        _n('SEEN: checked'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes)[0] == 'land'


def test_repost_same_sha_keeps_seen():
    notes = [
        _n('SEEN: checked'),
        _n('READY b sha1'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes)[0] == 'land'


def test_new_sha_needs_own_seen():
    notes = [
        _n('SEEN: checked'),
        _n('READY b sha1'),
        _n('READY b sha2'),
    ]
    assert land_gate.decide(notes) == ('hold', 'no SEEN before READY sha2')


def test_head_sha_mismatch():
    notes = [
        _n('SEEN: checked'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes, head_sha='sha2') == ('hold', 'READY names sha1, the branch head is sha2')


def test_head_sha_prefix_ok():
    notes = [
        _n('SEEN: checked'),
        _n('READY b abcdef1234567'),
    ]
    assert land_gate.decide(notes, head_sha='abcdef1234567890')[0] == 'land'


def test_newest_ready_decides():
    notes = [
        _n('SEEN: old'),
        _n('READY b sha1'),
        _n('SEEN: new'),
        _n('READY b sha2'),
    ]
    # newest sha2 has seen between -> land
    assert land_gate.decide(notes)[0] == 'land'
    # but if head mismatch etc not needed
