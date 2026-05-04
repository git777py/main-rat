import threading

import printer

online = {}

lock = threading.Lock()


def remove_hostname(hostname):
    with lock:
        online.pop(hostname)


def add_hostname(hostname, conn):
    with lock:
        online[hostname] = conn


def find_conn(hostname):
    with lock:
        conn = online.get(hostname)
        if conn is None:
            printer.safe_printer(f"{hostname} not found")
        return conn


def print_all():
    hostnames = []
    with lock:
        for hostname, conn in online.items():
            hostnames.append(hostname)
        return hostnames


def print_all_conn():
    conns = []
    with lock:
        for hostname, conn in online.items():
            conns.append(conn)
        return conns


def close_conn():
    with lock:
        items = list(online.items())

    for hostname, conn in items:
        try:
            conn.close()
        except Exception:
            pass

    with lock:
        online.clear()


def close_conn_by_hostname(hostname):
    with lock:
        conn = online.get(hostname)

        if not conn:
            return

        try:
            conn.close()
        except Exception:
            pass

        del online[hostname]
