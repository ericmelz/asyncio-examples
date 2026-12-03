import asyncio

async def coroutine_add_one(n: int) -> int:
    return n + 1


result = asyncio.run(coroutine_add_one(1))
print(result)

