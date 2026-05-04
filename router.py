import commands
import printer

COMMANDS = {
    "list": commands.list,
    "exit": commands.exit,
    "clear": commands.clear,
    "disconnect": commands.disconnect,
    "start": commands.start,
    "help": commands.help,
    "bluescreen": commands.bluescreen,
    "update": commands.update,
}


def command_handler(cmd, option):
    if cmd in COMMANDS:
        result = COMMANDS[cmd](cmd, option)
        if cmd == "update":
            pass
        else:
            printer.safe_printer(str(result))

    else:
        printer.safe_printer(f'"{cmd}" is not a valid command')
