import psycopg2
import time

queries = [
    ("B-Tree Age Query", "SELECT * FROM employees WHERE age > 40;"),
    ("Hash Department Query", "SELECT * FROM employees WHERE department = 'IT';"),
    ("GIN Bio Search", "SELECT * FROM employees WHERE to_tsvector('english', bio) @@ to_tsquery('bio & employee');"),
    ("GiST Name Search", "SELECT * FROM employees WHERE name LIKE '%45%';"),
    ("BRIN Age Range", "SELECT * FROM employees WHERE age BETWEEN 25 AND 30;")
]

conn = psycopg2.connect("dbname=indexing_demo user=postgres password=1234 host=localhost")
cur = conn.cursor()

for name, query in queries:
    start = time.time()
    cur.execute(query)
    cur.fetchall()
    end = time.time()
    print(f"{name}: {end - start:.4f} sec")

cur.close()
conn.close()
