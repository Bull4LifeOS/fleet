from superleader import effort_scale


def test_fact_is_one_agent():
    assert effort_scale.agents_for('fact') == 1


def test_compare_is_two_to_four_agents():
    count = effort_scale.agents_for('compare')
    assert 2 <= count <= 4, count


def test_research_is_more_than_compare():
    assert effort_scale.agents_for('research') > effort_scale.agents_for('compare')


def test_research_is_more_than_ten_by_default():
    assert effort_scale.agents_for('research') > 10


def test_unknown_kind_is_one_agent():
    assert effort_scale.agents_for('banana') == 1
    assert effort_scale.agents_for(None) == 1
    assert effort_scale.agents_for('') == 1
    assert effort_scale.agents_for('   ') == 1


def test_spelling_of_a_kind_is_normalised():
    assert effort_scale.agents_for('FACT') == 1
    assert effort_scale.agents_for(' Compare ') == effort_scale.agents_for('compare')
    assert effort_scale.agents_for('deep-dive') == effort_scale.agents_for('research')


def test_kinds_are_the_known_three_lightest_first():
    assert effort_scale.kinds() == ('fact', 'compare', 'research')


def test_base_for_an_unknown_kind_is_one():
    assert effort_scale.base_for('nonsense') == 1
    assert effort_scale.base_for('research') == effort_scale.BASE['research']


def test_cap_limits_research():
    assert effort_scale.agents_for('research', cap=4) == 4


def test_cap_of_one_gives_one_agent_to_every_kind():
    for kind in effort_scale.kinds():
        assert effort_scale.agents_for(kind, cap=1) == 1, kind


def test_the_cap_is_a_parameter_with_a_default():
    assert effort_scale.agents_for('research') == effort_scale.agents_for(
        'research', cap=effort_scale.DEFAULT_CAP)
    # a cap below the kind's own count bites, one above it does not
    assert effort_scale.agents_for('compare', cap=2) == 2
    assert effort_scale.agents_for('compare', cap=9) == effort_scale.BASE['compare']


def test_cap_none_uses_the_default():
    assert effort_scale.agents_for('research', cap=None) == effort_scale.agents_for('research')


def test_a_bad_cap_falls_back_to_the_default():
    assert effort_scale.agents_for('research', cap='lots') == effort_scale.agents_for('research')
    assert effort_scale.agents_for('research', cap=0) == 1
    assert effort_scale.agents_for('research', cap=-3) == 1


def test_a_row_dict_is_read_for_its_kind():
    row = {'id': 'r1', 'kind': 'research'}
    assert effort_scale.agents_for(row, cap=5) == 5
    assert effort_scale.agents_for({'id': 'r2'}) == 1


def test_plan_maps_row_ids_to_counts():
    rows = [
        {'id': 'a', 'kind': 'fact'},
        {'id': 'b', 'kind': 'compare'},
        {'id': 'c', 'kind': 'research'},
        {'id': 'd'},
    ]
    plan = effort_scale.plan(rows)
    assert plan['a'] == 1
    assert 2 <= plan['b'] <= 4
    assert plan['c'] == effort_scale.agents_for('research')
    assert plan['d'] == 1


def test_plan_is_capped_and_never_below_one():
    rows = [{'id': 'a', 'kind': 'research'}, {'id': 'b', 'kind': 'compare'}]
    plan = effort_scale.plan(rows, cap=3)
    assert plan == {'a': 3, 'b': 3}


def test_plan_of_nothing_is_empty():
    assert effort_scale.plan([]) == {}