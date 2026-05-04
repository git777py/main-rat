import os
import threading

import formatter
import listener
import printer
import router

os.system("cls")


threading.Thread(target=listener.listener, args=(777,), daemon=True).start()

print(" > ", end="", flush=True)

while True:
    command = input()

    if command != "":
        cmd, options = formatter.format_cmd(command)
        router.command_handler(cmd, options)
    else:
        continue
