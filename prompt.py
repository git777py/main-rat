import json
import os

import decoder


def shell(conn, hostname: str):
    os.system("cls")
    print(f"entered session with {hostname}")
    print(" >> ", end="", flush=True)

    while True:
        command = input()
        if command == "clear" or command == "cls":
            os.system("cls")
            print(" >> ", end="", flush=True)
        else:
            command = command.strip()
            if command == "exit":
                conn.close()
                break
            json_command = {"id": 0, "cmd": command}
            cmd = decoder.encoden(json_command)
            conn.sendall(cmd)
    return


def listener(conn, event):
    while not event.is_set():
        response = conn.recv(4000)
        response = json.loads(response.decode().strip())
        output = response.get("output")
        print(output)
