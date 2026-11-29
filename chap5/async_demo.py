import asyncio
from dataclasses import dataclass
from typing import Optional

import psycopg
from psycopg_pool import AsyncConnectionPool

DSN = 'postgresql://postgres:postgres@localhost:5433/play'


@dataclass
class AsyncConnection:
    dsn: str
    conn: Optional[psycopg.AsyncConnection] = None

    async def __aenter__(self) -> psycopg.AsyncConnection:
        conn = await psycopg.AsyncConnection.connect(self.dsn)
        self.conn = conn
        return conn

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> bool:
        if self.conn is not None:
            await self.conn.close()
        return False


async def get_users():
    async with AsyncConnection(DSN) as conn:
        async with conn.cursor() as cursor:
            await cursor.execute('SELECT name, date_of_birth FROM users')
            return await cursor.fetchall()
    return None


asyncio.run(get_users())


async def entrypoint() -> None:
    print('Creating a connection pool...')
    async with AsyncConnectionPool(DSN) as pool:
        print('Running user code...')
        res = await my_app_code(pool)
        print(res)


async def my_app_code(db: AsyncConnectionPool) -> list[tuple]:
    print('Acquiring connection...')
    async with db.connection() as conn:
        async with conn.cursor() as cursor:
            await cursor.execute('SELECT date_of_birth, name FROM users')
            return await cursor.fetchall()


asyncio.run(entrypoint())
