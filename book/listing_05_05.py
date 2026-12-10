import asyncpg
import asyncio
from pathlib import Path
from typing import List, Tuple, Union
from random import sample


def load_common_words() -> List[str]:
    with open(Path('data') / 'common_words.txt') as common_words:
        return common_words.readlines()


def generate_brand_names(words: List[str]) -> List[Tuple[Union[str, ]]]:
    return [(words[index],) for index in sample(range(100), 100)]


async def insert_brands(common_words: List[str], connection) -> List[str]:
    brands = generate_brand_names(common_words)
    statements = "INSERT INTO brand VALUES(DEFAULT, $1)"
    return await connection.executemany(statements, brands)


async def main():
    common_words = load_common_words()
    connection = await asyncpg.connect(host='127.0.0.1', port=5433, user='postgres', password='postgres',
                                       database='products')
    await insert_brands(common_words, connection)


asyncio.run(main())
