import asyncpg
from datetime import date

DSN = 'postgresql://postgres:postgres@localhost:5433/play'


async def entrypoint() -> None:
    async with asyncpg.create_pool(DSN) as db:
        await print_all_users(db)


async def print_all_users(db: asyncpg.pool.Pool) -> None:
    async with db.acquire() as conn:
        async with conn.transaction():
            async for record in conn.cursor('SELECT * FROM users'):
                print(record)


async def entrypoint2() -> None:
    async with asyncpg.create_pool(DSN) as db:
        await create_some_users(db)


async def create_some_users(db: asyncpg.pool.Pool) -> None:
    async with db.acquire() as conn:
        async with conn.transaction():
            data = [('Joe Mama', date(1992, 2, 4)),
                    ('John Doe', date(2000, 1, 1))]
            for row in data:
                await conn.execute('INSERT INTO users (name, date_of_birth) VALUES ($1, $2)', row[0], row[1])
