import asyncio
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
