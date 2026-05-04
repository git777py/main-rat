import os
import sys

import bluescreen_script
import online
import prompt
import update_script


def list(cmd, options):
    agents = online.print_all()
    return agents


def exit(cmd, options):
    online.close_conn()
    sys.exit()


def clear(cmd, options):
    os.system("cls" if os.name == "nt" else "clear")
    return ""


def disconnect(cmd, options):
    try:
        online.close_conn_by_hostname(options)
        return True
    except Exception as e:
        return f"Error {e}"


def start(cmd, options):
    hostname = options
    agents = online.print_all()
    for agent in agents:
        if agent == hostname:
            conn = online.find_conn(hostname)
            prompt.shell(conn, hostname)
            return "Exited"
    return f"[-] No agent called {hostname}"


def help(cmd, options):
    from router import COMMANDS

    keys = []
    for key, idk in COMMANDS.items():
        keys.append(key)
    return keys


def bluescreen(cmd, options):
    hostname = options
    conn = online.find_conn(hostname)
    success = bluescreen_script.bluescreen_conn(conn)
    return success


def update(cmd, options):
    conns = online.print_all_conn()
    success = update_script.updater(conns)
    print(success)
    return "  Received:"
