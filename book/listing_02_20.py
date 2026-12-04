import asyncio
import requests

from util import async_timed


@async_timed()
async def get_status() -> int:
    return requests.get('https://www.example.com').status_code


@async_timed()
async def main():
    t1 = asyncio.create_task(get_status())
    t2 = asyncio.create_task(get_status())
    t3 = asyncio.create_task(get_status())
    await t1
    await t2
    await t3


asyncio.run(main())
