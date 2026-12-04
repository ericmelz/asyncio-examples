import asyncio

from util import delay, async_timed


@async_timed()
async def main():
    t1 = asyncio.create_task(delay(1))
    t2 = asyncio.create_task(delay(2))

    await t1
    await t2


asyncio.run(main())
