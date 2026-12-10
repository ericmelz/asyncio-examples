import asyncpg
import asyncio


async def main():
    connection = await asyncpg.connect(host='127.0.0.1', port=5433, user='postgres', password='postgres',
                                       database='play')
    version = connection.get_server_version()
    print(f'Connected! Postgres version is {version}')
    await connection.close()


asyncio.run(main())
