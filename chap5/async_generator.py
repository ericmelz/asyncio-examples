from typing import Callable, AsyncIterator, Awaitable


async def read(readline: Callable[[], Awaitable[bytes]]) -> AsyncIterator[bytes]:
    while (val := await readline()) != b'':
        yield val


# Equivalent to
# async def read(readline: Callable[[], Awaitable[bytes]]) -> AsyncGenerator[bytes, None]:
#     while (val := await readline()) != b'':
#         yield val

type(read)
# <class 'function'>

type(read(...))
# <class 'async_generator'>

dir(read(...))
# ['__aiter__', '__anext__', 'aclose', ...]

