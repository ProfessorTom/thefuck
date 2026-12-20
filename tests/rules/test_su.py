import pytest
from mock import patch
from thefuck.rules.su import match, get_new_command
from thefuck.types import Command


@pytest.mark.usefixtures('no_memoize')
@pytest.mark.parametrize('script, output', [
    ('sudo apt update', 'command not found: sudo'),
    ('sudo apt update', 'zsh: command not found: sudo'),
    ('sudo apt update', 'bash: sudo: command not found')])
@patch('thefuck.rules.su.su_available', return_value=True)
def test_match(mock_su, script, output):
    assert match(Command(script, output))


@pytest.mark.usefixtures('no_memoize')
@pytest.mark.parametrize('script, output', [
    ('', ''),
    ('sudo ls', 'Permission denied'),
    ('su -c ls', 'Permission denied'),
    ('ls', 'command not found: ls'),
    ('sudo foo && bar', 'command not found: sudo'),
    ('sudo foo and bar', 'command not found: sudo'),
])
@patch('thefuck.rules.su.su_available', return_value=True)
def test_not_match(mock_su, script, output):
    assert not match(Command(script, output))


@pytest.mark.usefixtures('no_memoize')
@patch('thefuck.rules.su.su_available', return_value=False)
def test_not_match_when_su_unavailable(mock_su):
    assert not match(Command('sudo apt update', 'command not found: sudo'))


@pytest.mark.parametrize('before, after', [
    ('sudo ls', 'su -c "ls"'),
    ('sudo echo a > b', 'su -c "echo a > b"'),
    ('sudo echo "a" >> b', 'su -c "echo \\"a\\" >> b"')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, '')) == after
