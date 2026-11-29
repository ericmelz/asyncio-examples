from typing import AsyncGenerator

import asyncpg

DSN = 'postgresql://postgres:postgres@localhost:5433/play'


async def gen_all_users(db: asyncpg.pool.Pool) -> AsyncGenerator[asyncpg.Record, None]:
    async with db.acquire() as conn:
        async with conn.transaction():
            async for record in conn.cursor('SELECT * FROM users'):
                yield record


async def entrypoint() -> None:
    async with asyncpg.create_pool(DSN) as db:
        async for record in gen_all_users(db):
            print(record)
            if record['name'] == 'Joe Mama':
                break
