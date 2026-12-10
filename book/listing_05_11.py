import asyncio
import asyncpg
import logging

from asyncpg import IntegrityConstraintViolationError


async def main():
    connection = await asyncpg.connect(host='127.0.0.1', port=5433, user='postgres', password='postgres',
                                       database='products')
    async with connection.transaction():
        await connection.execute("INSERT INTO brand VALUES(DEFAULT, 'my_new_brand')")
        try:
            async with connection.transaction():
                await connection.execute("INSERT INTO product_color VALUES(1, 'black')")
        except IntegrityConstraintViolationError as ex:
            logging.warning('Ignoring integrity error inserting product color', exc_info=True)
    await connection.close()


asyncio.run(main())
