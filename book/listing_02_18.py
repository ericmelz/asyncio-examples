import asyncio

from util.delay_functions import async_timed


@async_timed()
async def cpu_bound_work() -> int:
    counter = 0
    for _ in range(100_000_000):
        counter += 1
    return counter


@async_timed()
async def main():
    t1 = asyncio.create_task(cpu_bound_work())
    t2 = asyncio.create_task(cpu_bound_work())
    await t1
    await t2


asyncio.run(main())



