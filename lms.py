import sqlite3

def place_hold(user_id, book_id):
    conn = sqlite3.connect("library.db")
    c = conn.cursor()
    c.execute("INSERT INTO holds VALUES (?,?)", (user_id, book_id))
    conn.commit()
    conn.close()

def renew_book(user_id, book_id):
    conn = sqlite3.connect("library.db")
    c = conn.cursor()
    c.execute("UPDATE borrowed SET due_date='30-days-later' WHERE user_id=? AND book_id=?",
              (user_id, book_id))
    conn.commit()
    conn.close()

def register_event(user_id, event_id):
    conn = sqlite3.connect("library.db")
    c = conn.cursor()
    c.execute("INSERT INTO event_registration VALUES (?,?)",
              (user_id, event_id))
    conn.commit()
    conn.close()

def pay_fine(user_id):
    conn = sqlite3.connect("library.db")
    c = conn.cursor()
    c.execute("UPDATE fines SET amount=0 WHERE user_id=?",
              (user_id,))
    conn.commit()
    conn.close()