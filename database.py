import sqlite3

class Database:
    def __init__(self):
        self.conn=sqlite3.connect("expense.db")
        self.conn.execute('PRAGMA foreign_keys=ON')
        self.cursor=self.conn.cursor()
    def create_tables(self):
        self.cursor.execute("CREATE TABLE IF NOT EXISTS users(user_id INTEGER PRIMARY KEY, user_name TEXT UNIQUE NOT NULL)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS expense(id INTEGER PRIMARY KEY, user_id INTEGER, amount INTEGER, category TEXT,FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE)")
        self.conn.commit()



