import asyncio
import json
import logging
import socket
import struct
from typing import Any

hostname = socket.gethostbyname("SPB2024-001728")

logging.basicConfig(
    level=logging.INFO, format='%(asctime)s [ %(level)s ] "%(message)s"'
)

logger = logging.getLogger("Server")


def make_msg(id: Any, type: str, message: Any) -> dict:
    return {"id": id, "type": type, "message": message}


def enc(obj: dict) -> bytes:
    payload = json.dumps(obj).encode("utf-8")
    header = struct.pack("!I", len(payload))
    return header + payload


async def read(reader: asyncio.StreamReader) -> dict:
    header = await reader.readexactly(4)
    length = struct.unpack("!I", header)[0]
    payload = await reader.readexactly(length)
    return json.loads(payload.decode("utf-8"))


async def send(writer: asyncio.StreamWriter, obj: dict) -> None:
    writer.write(enc(obj))
    await writer.drain()


async def agent_handler(writer: asyncio.StreamWriter, reader: asyncio.StreamReader):
    addr = writer.get_extra_info("peername")
    ip = addr[0]
    port = addr[1]
    logger.info(f"{ip} connected at port {port}")

    while True:
        command = await asyncio.to_thread(input, "C2 > ")
        await send(writer, make_msg(0, "command", command))
