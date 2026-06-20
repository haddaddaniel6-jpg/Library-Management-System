import sqlite3
DB='library.db'
def get_connection():
    return sqlite3.connect(DB)
