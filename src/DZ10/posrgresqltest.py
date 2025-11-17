"""sdfsdfsdfsdfsdfsdfsdfsdf."""

import random

import psycopg2
from dotenv import dotenv_values

try:
    config   = dotenv_values('.env')

    conn = psycopg2.connect(
        host     = config['DB_HOST'],
        database = config['DB_DATABASE'],
        user     = config['DB_USER'],
        password = config['DB_PASSWORD'],
        port     = config['DB_PORT']
    )

    cur = conn.cursor()
    cur.execute('SELECT version();')
    db_version = cur.fetchone()
    print('Версия PostgreSQL:', db_version)


    for _ in range(6):
        val1 = random.uniform(0, 999)
        val2 = random.uniform(0, 999)
        cur.execute('INSERT INTO test (c2, c3) VALUES (%s, %s);', (val1, val2))

    conn.commit()  # Сохраняем изменения


    cur.execute('SELECT * FROM test;')
    rows = cur.fetchall()
    for row in rows:
        print(row)

except Exception as e:
    print('Ошибка PostgreSQL:', e)

finally:
    if cur:
        cur.close()
    if conn:
        conn.close()