from thefuck.utils import for_app


@for_app('sudo')
def match(command):
    # Avoid matching chained commands, as wrapping them entirely in su -c "..."
    # can alter execution scope and quoting unexpectedly. `&&` is for bash, zsh
    # `and` for fish
    if '&&' in command.script_parts or 'and' in command.script_parts:
        return False

    output = command.output.lower()
    # zsh prints "zsh: command not found: sudo"; bash prints
    # "bash: sudo: command not found"
    return ('command not found: sudo' in output
            or 'sudo: command not found' in output)


def get_new_command(command):
    return u'su -c "{}"'.format(command.script.replace('"', '\\"').replace('sudo ', ''))


priority = 1200
