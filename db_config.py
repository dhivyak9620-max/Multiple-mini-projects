import mysql.connector

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "DhivyaK@2026"
DB_NAME = "training_tasks"

def get_connection():
    return mysql.connector.connect(
        host=DB_HOST, user=DB_USER,
        password=DB_PASSWORD, database=DB_NAME
    )

def print_rows(rows, headers):
    if not rows:
        print("No records found.")
        return
    print("\n" + " | ".join(headers))
    print("-" * 100)
    for row in rows:
        print(" | ".join(str(x) if x is not None else "NULL" for x in row))
