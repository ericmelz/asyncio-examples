import asyncio
import asyncpg
from util import async_timed

product_query = """
                SELECT p.product_id,
                       p.product_name,
                       p.brand_id,
                       s.sku_id,
                       pc.product_color_name,
                       ps.product_size_name
                FROM product as p
                         JOIN sku as s ON s.product_id = p.product_id
                         JOIN product_color as pc on pc.product_color_id = s.product_color_id
                         JOIN product_size as ps ON ps.product_size_id = s.product_size_id
                WHERE p.product_id = 100 \
                """


async def query_product(pool):
    async with pool.acquire() as connection:
        return await connection.fetchrow(product_query)


@async_timed()
async def query_products_synchronously(pool, queries):
    return [await query_product(pool) for _ in range(queries)]


@async_timed()
async def query_products_concurrently(pool, queries):
    queries = [query_product(pool) for _ in range(queries)]
    return await asyncio.gather(*queries)


async def main():
    for pool_size in [1, 2, 4, 8, 16, 32, 64]:
        print(f'\nPool size: {pool_size}')
        async with asyncpg.create_pool(host='127.0.0.1', port=5433, user='postgres', password='postgres',
                                       database='products', min_size=pool_size, max_size=pool_size) as pool:
            await query_products_synchronously(pool, 10_000)
            await query_products_concurrently(pool, 10_000)


asyncio.run(main())
