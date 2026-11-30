import asyncio
import sys
from typing import *


async def split_lines(reader: asyncio.StreamReader) -> AsyncGenerator[bytes, None]:
    data = b""
    # print(f"Entered split_lines function")
    try:
        while data := data + await reader.read(100):
            # print(f"split_lines data: {data}")
            if b'\n' in data:
                message, data = data.split(b'\n', 1)
                yield message
    except ConnectionResetError:
        pass  # Eat ^D from client
    if data:
        yield data


async def write(writer: asyncio.StreamWriter, message: bytes) -> None:
    # print("Sending bytes: ", end="")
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
