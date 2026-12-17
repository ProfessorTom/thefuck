import pytest
from thefuck.rules.su import match, get_new_command
from thefuck.types import Command


@pytest.mark.parametrize('script, output', [
    ('sudo apt update', 'command not found: sudo'),
    ('sudo apt update', 'zsh: command not found: sudo'),
    ('sudo apt update', 'bash: sudo: command not found')])
def test_match(script, output):
    assert match(Command(script, output))


@pytest.mark.parametrize('script, output', [
    ('', ''),
    ('sudo ls', 'Permission denied'),
    ('su -c ls', 'Permission denied'),
    ('ls', 'command not found: ls'),
    ('sudo foo && bar', 'command not found: sudo'),
    ('sudo foo and bar', 'command not found: sudo'),
])
def test_not_match(script, output):
    assert not match(Command(script, output))


@pytest.mark.parametrize('before, after', [
    ('sudo ls', 'su -c "ls"'),
    ('sudo echo a > b', 'su -c "echo a > b"'),
    ('sudo echo "a" >> b', 'su -c "echo \\"a\\" >> b"')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, '')) == after
