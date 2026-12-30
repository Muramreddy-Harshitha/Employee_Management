
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv(override=True)

print("USER:", os.getenv("DB_USER"))
print("HOST:", os.getenv("DB_HOST"))
print("PASSWORD LOADED:", bool(os.getenv("DB_PASSWORD")))

connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    sslmode="require"
)

print("Database connected successfully!")

cursor = connection.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS employees (
#     emp_id SERIAL PRIMARY KEY,
#     emp_name VARCHAR(100) NOT NULL,
#     age INT,
#     email VARCHAR(100),
#     department VARCHAR(100),
#     salary FLOAT
# )
# """)

# cursor.execute("alter table employees add column profile_pic varchar(200)")

cursor.execute("""
ALTER TABLE employees
ADD COLUMN IF NOT EXISTS profile_pic VARCHAR(200)
""")

connection.commit()

connection.commit()

print("Employees table created successfully!")
