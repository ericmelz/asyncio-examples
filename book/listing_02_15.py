import asyncio
from asyncio import Future


async def set_future_value(f: Future) -> None:
    await asyncio.sleep(1)
    f.set_result(42)


def make_request() -> Future:
    f = Future()
    asyncio.create_task(set_future_value(f))
    return f


async def main():
    f = make_request()
    print(f"{f.done()=}")
    await f
    print(f"{f.done()=}")
    print(f"{f.result()=}")


asyncio.run(main())
