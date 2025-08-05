import sqlite3
import os
from config import DATABASE_PATH, BASE_DIR

SQL_FILE_PATH = os.path.join(BASE_DIR, 'database', 'schema.sql')

def initialize_db_from_file(db_path: str, sql_file_path: str):
    if os.path.exists(db_path): # Создаём папку для базы, если не существует
        os.remove(db_path)  # удаляем старую базу
    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    with open(sql_file_path, 'r', encoding='utf-8') as f:
        sql_script = f.read()

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.executescript(sql_script)
        conn.commit()

    print(f"Database initialized from {sql_file_path} at {db_path}")

if __name__ == "__main__":
    initialize_db_from_file(DATABASE_PATH, SQL_FILE_PATH)
