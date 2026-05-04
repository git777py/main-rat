import socket
import threading

import decoder
import online
import printer


def listener(port: int):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("192.168.2.77", port))
    s.listen()

    while True:
        conn, addr = s.accept()
        ip_addr = addr[0]
        try:
            hostname = socket.gethostbyaddr(ip_addr)[0]

        except Exception:
            hostname = ip_addr
        online.add_hostname(hostname, conn)
        print(
            f"\n   [=] {hostname} connected, waiting for comfirmation from {hostname}",
            end="",
        )
        threading.Thread(
            target=handle_client, args=(conn, hostname), daemon=True
        ).start()


def handle_client(conn, hostname):
    while True:
        try:
            msg = conn.recv(4000)
            if not msg:
                online.remove_hostname(hostname)
                break

            msg = decoder.decoden(msg)
            if msg.get("echo"):
                printer.safe_printer(f"\n   {hostname}: {msg['echo']}")
            if msg.get("type") == "output":
                indented = "\n".join(
                    "      " + line for line in msg["output"].splitlines()
                )
                print(indented)
                print(" >> ", end="", flush=True)
        except Exception as e:
            printer.safe_printer(f"ERROR with {hostname}: {e}")
            break
    printer.safe_printer(f"\n {hostname} disconnected")
    online.remove_hostname(hostname)
    conn.close()
