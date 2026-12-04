import asyncio
from util import delay


async def hello_every_second():
    for i in range(2):
        await asyncio.sleep(1)
        print(f"{i} I'm running other code while I'm waiting!")
    


async def main():
    sleep_for_three = asyncio.create_task(delay(3))
    sleep_again = asyncio.create_task(delay(3))
    await hello_every_second()
    await sleep_for_three
    await sleep_again



asyncio.run(main())
