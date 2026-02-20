import sqlite3

def create_tables():
    conn = sqlite3.connect("library.db")
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS borrowed(
        user_id INTEGER,
        book_id INTEGER,
        due_date TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS holds(
        user_id INTEGER,
        book_id INTEGER
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS fines(
        user_id INTEGER,
        amount REAL
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        date TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS event_registration(
        user_id INTEGER,
        event_id INTEGER
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS feedback(
        rating INTEGER,
        comment TEXT
    )""")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("Database & tables created successfully!")