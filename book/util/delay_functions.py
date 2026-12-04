import asyncio
import time
import functools
from typing import Callable, Any


def async_timed():
    def wrapper(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapped(*args, **kwargs) -> Any:
            print(f"Start {func} with args {args} {kwargs}")
            start = time.time()
            try:
                return await func(*args, **kwargs)
            finally:
                end = time.time()
                duration = end - start
                print(f"Finished {func} in {duration:.4f} seconds")
        return wrapped
    return wrapper
    

@async_timed()
async def delay(seconds: int) -> int:
    print(f"delaying {seconds} seconds...")
    await asyncio.sleep(seconds)
    print(f"done sleeping {seconds} seconds")
    return seconds
