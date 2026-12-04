import asyncio
from asyncio import CancelledError
from util import delay


async def main():
    long_running_task = asyncio.create_task(delay(10))

    seconds_elapsed = 0

    while not long_running_task.done():
        print('Task not finished, checking again in one second.')
        await asyncio.sleep(1)
        seconds_elapsed += 1
        if seconds_elapsed == 5:
            long_running_task.cancel()

    try:
        await long_running_task
    except CancelledError:
        print("Long running task cancelled!")
        

asyncio.run(main())
