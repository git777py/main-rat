import asyncio
import json
import logging
import socket
import struct
from typing import Any

agents = {}

hostname = socket.gethostbyname("SPB2024-001728")

logging.basicConfig(
    level=logging.INFO, format='%(asctime)s [ %(level)s ] "%(message)s"'
)

logger = logging.getLogger("Server")


def make_msg(id: Any, type: str, message: Any) -> bytes:
    payload = {"id": id, "type": type, "message": message}
    jsonpayload = json.dumps(payload).encode("utf-8")
    length = struct.pack("!I", len(jsonpayload))
    return length + jsonpayload


def enc(obj: dict) -> bytes:
    payload = json.dumps(obj).encode("utf-8")
    header = struct.pack("!I", len(payload))
    return header + payload


async def read(reader: asyncio.StreamReader) -> dict:
    header = await reader.readexactly(4)
    length = struct.unpack("!I", header)[0]
    payload = await reader.readexactly(length)
    return json.loads(payload.decode("utf-8"))


async def send(writer: asyncio.StreamWriter, msg: bytes) -> None:
    writer.write(msg)
    await writer.drain()


async def ping(hostname: str):
    while hostname in agents:
        await asyncio.sleep(5)

        agent = agents.get(hostname)
        if not agent:
            break

        agent["alive"] = False

        try:
            await send(agent["writer"], make_msg(0, "ping", None))
        except Exception:
            logger.error(
                f"Sending ping to {hostname} FAILED.\nMarking him as disconnected"
            )
            agents.pop(hostname)
        await asyncio.sleep(5)

        if not agent["alive"]:
            agents.pop(hostname)


async def handle_connection(reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
    addr = writer.get_extra_info("peername")
    ip = addr[0]
    port = addr[1]
    hostname = socket.gethostbyaddr(ip)[0]
    logger.info(f"{hostname}, {ip} connected at port {port}")

    agents[hostname] = {"reader": reader, "writer": writer, "alive": True}

    await asyncio.create_task(ping(hostname))

async def console():
    while True:
