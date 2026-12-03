import asyncio

async def coroutine_add_one(n: int) -> int:
    return n + 1


async def main():
    one_plus_one = await coroutine_add_one(1)
    two_plus_one = await coroutine_add_one(2)
    print(one_plus_one)
    print(two_plus_one)
    

if __name__ == "__main__":
    asyncio.run(main())

