import asyncio

async def delay(seconds: int) ->:
    print(f"delaying {seconds} seconds...")
    asyncio.sleep(seconds)
    print(f"done sleeping {seconds} seconds")
    return seconds
