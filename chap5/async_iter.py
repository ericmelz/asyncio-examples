from typing import AsyncIterator


class Reader:
    async def readline(self) -> bytes:
        ...

    def __aiter__(self) -> AsyncIterator[bytes]:
        return self

    async def __anext__(self) -> bytes:
        val = await self.readline()
        if val == b'':
            raise StopAsyncIteration
        return val
