import asyncio
import logging
import asyncpg


async def main():
    connection: asyncpg.Connection | None = None
    try:
        connection = await asyncpg.connect(host='127.0.0.1', port=5433, user='postgres', password='postgres',
                                           database='products')
        try:
            async with connection.transaction():
                insert_brand = "INSERT INTO brand VALUES(9999, 'big_brand')"
                await connection.execute(insert_brand)
                await connection.execute(insert_brand)
        except asyncpg.UniqueViolationError:
            logging.exception("Brand insert violated a unique constraint")
        query = """SELECT brand_name
                   FROM brand
                   WHERE brand_name LIKE 'big%'"""
        brands = await connection.fetch(query)
        print(f'Query result: {brands}')
    except asyncpg.PostgresError:
        logging.exception("Error while using database")
    except ConnectionRefusedError:
        logging.exception("Error while connecting to database")

    finally:
        if connection is not None:
            await connection.close()


asyncio.run(main())
