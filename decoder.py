import json


def encoden(msg: dict) -> bytes:
    return (json.dumps(msg) + "\n").encode()


def decoden(msg: bytes) -> dict:
    return json.loads(msg.decode().strip())
