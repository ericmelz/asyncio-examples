import asyncio
from asyncio import wait_for
from asyncio.exceptions import TimeoutError

from util import delay


async def main():
    delay_task = asyncio.create_task(delay(2))
    try:
        await wait_for(delay_task, 1)
    except TimeoutError:
        print("Caught a timeout!")
        print(f"delay_task cancelled = {delay_task.cancelled()}")


asyncio.run(main())
