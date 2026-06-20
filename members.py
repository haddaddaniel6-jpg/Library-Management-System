from database import get_connection
def add_member(name,email):
    conn=get_connection()
    conn.execute('INSERT INTO members(name,email) VALUES(?,?)',(name,email))
    conn.commit(); conn.close()
