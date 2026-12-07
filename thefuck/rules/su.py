from thefuck.utils import for_app


@for_app('sudo')
def match(command):
    # Avoid matching chained commands, as wrapping them entirely in su -c "..."
    # can alter execution scope and quoting unexpectedly. `&&` is for bash, zsh
    # `and` for fish
    if '&&' in command.script_parts or 'and' in command.script_parts:
        return False

    return 'command not found: sudo' in command.output.lower()


def get_new_command(command):
    return u'su -c "{}"'.format(command.script.replace('"', '\\"').replace('sudo ', ''))


priority = 1200
