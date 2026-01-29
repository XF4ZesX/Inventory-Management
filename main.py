import sqlite3

#create function to create database
def create_database():
    conn = sqlite3.connect("inventory")
    cursor = conn.cursor()

    sql_command = """
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        quantity INTEGER NOT NULL
        )
    """

    cursor.execute(sql_command)

    conn.commit()
    conn.close()
    print("created inventory.db")

