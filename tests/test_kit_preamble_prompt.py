"""prompt_for puts burst/KIT_PREAMBLE.txt in front of the AGENT.md prompt; no file or an empty one leaves it unchanged."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SUP = os.path.join(HERE, '..', 'burst', 'supervisor.py')
ROW = {'id': 't_row_kit_1', 'title': 'a title'}


def load():
    spec = importlib.util.spec_from_file_location('burst_supervisor_kit', SUP)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_kit_comes_first(tmp_path):
    m = load()
    kit = tmp_path / 'KIT.txt'
    kit.write_text('KIT LINE ONE\nKIT LINE TWO\n', encoding='utf-8')
    p = m.prompt_for('agent7', ROW, 'the brief', kit_path=str(kit))
    base = m.prompt_for('agent7', ROW, 'the brief', kit_path=str(tmp_path / 'none.txt'))
    assert p.startswith('KIT LINE ONE\nKIT LINE TWO\n\n')
    assert p == 'KIT LINE ONE\nKIT LINE TWO\n\n' + base
    assert 't_row_kit_1' in p and 'the brief' in p


def test_empty_file_is_todays_prompt(tmp_path):
    m = load()
    kit = tmp_path / 'KIT.txt'
    kit.write_text('  \n\n', encoding='utf-8')
    assert m.prompt_for('a', ROW, 'b', kit_path=str(kit)) == m.prompt_for('a', ROW, 'b', kit_path=str(tmp_path / 'none.txt'))


def test_missing_file_is_todays_prompt(tmp_path):
    m = load()
    p = m.prompt_for('a', ROW, 'b', kit_path=str(tmp_path / 'none.txt'))
    with open(os.path.join(HERE, '..', 'burst', 'AGENT.md'), encoding='utf-8') as f:
        rules = f.read().replace('{name}', 'a')
    assert p.startswith(rules) and 't_row_kit_1' in p


def test_shipped_file_is_used_by_default():
    m = load()
    shipped = os.path.join(HERE, '..', 'burst', 'KIT_PREAMBLE.txt')
    kit = m.kit_text(shipped)
    assert kit
    assert m.prompt_for('a', ROW, 'b').startswith(kit)
