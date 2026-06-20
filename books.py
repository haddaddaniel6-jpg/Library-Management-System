from database import get_connection
def add_book(title,author,year):
    conn=get_connection()
    conn.execute('INSERT INTO books(title,author,year) VALUES(?,?,?)',(title,author,year))
    conn.commit(); conn.close()
