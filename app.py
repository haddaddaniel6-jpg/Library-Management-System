import sqlite3

DB = "library.db"

def connect():
    return sqlite3.connect(DB)

def initialize_database():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER)""")

    cur.execute("""CREATE TABLE IF NOT EXISTS members(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE)""")

    cur.execute("""CREATE TABLE IF NOT EXISTS loans(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        member_id INTEGER,
        loan_date TEXT,
        return_date TEXT,
        FOREIGN KEY(book_id) REFERENCES books(id),
        FOREIGN KEY(member_id) REFERENCES members(id))""")
    conn.commit()
    conn.close()

def add_book():
    title=input("Title: ")
    author=input("Author: ")
    year=int(input("Year: "))
    conn=connect()
    conn.execute("INSERT INTO books(title,author,year) VALUES(?,?,?)",(title,author,year))
    conn.commit()
    conn.close()
    print("Book added.")

def list_books():
    conn=connect()
    rows=conn.execute("SELECT * FROM books").fetchall()
    if not rows:
        print("No books found.")
    for r in rows:
        print(r)
    conn.close()

def update_book():
    book_id=input("Book ID: ")
    title=input("New title: ")
    author=input("New author: ")
    year=int(input("New year: "))
    conn=connect()
    conn.execute("UPDATE books SET title=?,author=?,year=? WHERE id=?",
                 (title,author,year,book_id))
    conn.commit()
    conn.close()
    print("Book updated.")

def delete_book():
    book_id=input("Book ID: ")
    conn=connect()
    conn.execute("DELETE FROM books WHERE id=?",(book_id,))
    conn.commit()
    conn.close()
    print("Book deleted.")

def menu():
    initialize_database()
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. List Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Exit")
        choice=input("Choose: ")

        if choice=="1":
            add_book()
        elif choice=="2":
            list_books()
        elif choice=="3":
            update_book()
        elif choice=="4":
            delete_book()
        elif choice=="5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
