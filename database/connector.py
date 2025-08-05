import sqlite3
from config import DATABASE_PATH

class Database:
    def __init__(self, db_path=DATABASE_PATH):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row

    def cursor(self):
        return self.conn.cursor()

    def execute(self, query, params=None):
        cur = self.cursor()
        cur.execute(query, params or ())
        return cur.fetchall()

    def execute_one(self, query, params=None):
        cur = self.cursor()
        cur.execute(query, params or ())
        return cur.fetchone()

    def commit(self):
        self.conn.commit()

    def close(self):
        self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.commit()
        self.close()

def get_db_connection():
    return Database()
