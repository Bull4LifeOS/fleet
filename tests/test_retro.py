from superleader import retro


def test_groups_by_rule_summing_minutes_and_count():
    records = [
        {'rule': 'r1', 'minutes_lost': 5, 'ignored': False, 'check': ''},
        {'rule': 'r1', 'minutes_lost': 3, 'ignored': False, 'check': ''},
        {'rule': 'r2', 'minutes_lost': 2, 'ignored': False, 'check': ''},
    ]
    c = retro.candidates(records)
    r1 = [x for x in c if x['rule'] == 'r1'][0]
    assert r1['minutes'] == 8 and r1['count'] == 2


def test_action_hook_when_any_ignored():
    records = [
        {'rule': 'r1', 'minutes_lost': 1, 'ignored': True, 'check': 'c'},
        {'rule': 'r1', 'minutes_lost': 1, 'ignored': False, 'check': ''},
    ]
    assert retro.candidates(records)[0]['action'] == 'hook'


def test_action_check_when_no_record_names_check():
    records = [{'rule': 'r1', 'minutes_lost': 1, 'ignored': False, 'check': ''}]
    assert retro.candidates(records)[0]['action'] == 'check'


def test_action_pointer_when_check_named_and_not_ignored():
    records = [{'rule': 'r1', 'minutes_lost': 1, 'ignored': False, 'check': 'lint'}]
    assert retro.candidates(records)[0]['action'] == 'pointer'


def test_ranking_minutes_then_count_then_rule():
    records = [
        {'rule': 'a', 'minutes_lost': 5, 'ignored': False, 'check': ''},
        {'rule': 'b', 'minutes_lost': 5, 'ignored': False, 'check': ''},
        {'rule': 'b', 'minutes_lost': 1, 'ignored': False, 'check': ''},
        {'rule': 'c', 'minutes_lost': 10, 'ignored': False, 'check': ''},
    ]
    # c 10; b 6 count2; a 5
    assert [x['rule'] for x in retro.candidates(records)] == ['c', 'b', 'a']


def test_tie_minutes_count_desc_then_rule():
    records = [
        {'rule': 'b', 'minutes_lost': 5, 'ignored': False, 'check': ''},
        {'rule': 'a', 'minutes_lost': 5, 'ignored': False, 'check': ''},
    ]
    # same minutes 5 count1 each; rule asc a,b
    assert [x['rule'] for x in retro.candidates(records)] == ['a', 'b']


def test_top_default_and_custom():
    records = [
        {'rule': 'a', 'minutes_lost': 3, 'ignored': False, 'check': ''},
        {'rule': 'b', 'minutes_lost': 2, 'ignored': False, 'check': ''},
        {'rule': 'c', 'minutes_lost': 1, 'ignored': False, 'check': ''},
        {'rule': 'd', 'minutes_lost': 0, 'ignored': False, 'check': ''},
    ]
    assert [x['rule'] for x in retro.top(records)] == ['a', 'b', 'c']
    assert [x['rule'] for x in retro.top(records, 2)] == ['a', 'b']
