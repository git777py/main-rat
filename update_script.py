import decoder


def updater(conns):
    for conn in conns:
        command = {"id": 0, "cmd": "update"}
        json_command = decoder.encoden(command)
        conn.sendall(json_command)
    return "   [+] sent update command:"
