import asyncio
import sys
from typing import *


async def split_lines(reader: asyncio.StreamReader) -> AsyncGenerator[bytes, None]:
    data = b""
    try:
        while data := data + await reader.read(100):
            if b'\n' in data:
                message, data = data.split(b'\n', 1)
                yield message
    except ConnectionResetError:
        pass  # Eat ^D from client
    if data:
        yield data


async def write(writer: asyncio.StreamWriter, message: bytes) -> None:
    print("Sending bytes: ", end="")
    if not message.endswith(b"\n"):
        message += b"\n"
    # simulate network slowness
    for ch in message:
        await asyncio.sleep(0.1)
        writer.write(bytes([ch]))
        print(f"{ch:02X}", end="")
        sys.stdout.flush()
        if ch == 10:
            print()
        await writer.drain()


async def handle_writes(writer: asyncio.StreamWriter, queue: asyncio.Queue[bytes]) -> None:
    try:
        while (message := await queue.get()) != b"":
            await write(writer, message)
    finally:
        await writer.drain()
        writer.close()
