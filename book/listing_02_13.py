import asyncio
from asyncio import wait_for, shield
from asyncio.exceptions import TimeoutError

from util import delay


async def main():
    delay_task = asyncio.create_task(delay(10))
    try:
        await wait_for(shield(delay_task), 5)
    except TimeoutError:
        print("Caught a timeout after 5 seconds!")
        print(f"delay_task cancelled = {delay_task.cancelled()}")
        result = await delay_task
        print(result)


asyncio.run(main())
