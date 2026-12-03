import asyncio

async def delay(seconds: int) -> int:
    print(f"delaying {seconds} seconds...")
    await asyncio.sleep(seconds)
    print(f"done sleeping {seconds} seconds")
    return seconds
