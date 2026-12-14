def test_no_email_duplicates(db):
    cursor = db.execute("""
        SELECT Email, COUNT(*)
        FROM Customer
        GROUP BY Email
        HAVING COUNT(*) > 1
    """)
    rows = cursor.fetchall()
    assert len(rows) == 0

def test_no_invalid_emails(db):
    cursor = db.execute("""
        SELECT COUNT(*)
        FROM Customer
        WHERE Email NOT LIKE '%@%'
    """)
    count = cursor.fetchone()[0]
    assert count == 0