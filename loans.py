from database import get_connection
def issue_loan(book_id,member_id,date):
    conn=get_connection()
    conn.execute('INSERT INTO loans(book_id,member_id,loan_date) VALUES(?,?,?)',(book_id,member_id,date))
    conn.commit(); conn.close()
