import psycopg
from datetime import date

DSN = 'postgresql://postgres:postgres@localhost:5432/play'

with psycopg.connect(DSN) as conn:
    with conn.cursor() as cur:
        cur.execute('''create table if not exists items (id serial primary key, name text)''')
        cur.execute('''insert into items (name) values (%s)''', ('apple',))
        cur.execute('select id, name from items')
        print(cur.fetchall())


con = psycopg.connect(DSN)

print(type(con))

con.execute('''
            create table if not exists users
            (
                id serial primary key,
                name text not null,
                date_of_birth DATE
            )
            ''')

con.execute(
    "INSERT INTO users (name, date_of_birth) VALUES (%s, %s)",
    ("Alice", date(1990, 5, 15)),
)

con.commit()

cur = con.cursor()

type(cur)

res = cur.execute("SELECT * FROM users")

type(res)

rows = cur.fetchall()

type(rows)

print(rows)

con.close()