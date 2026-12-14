def test_every_invoice_has_customer(db):
    cursor = db.execute("""
        SELECT COUNT(*)
        FROM Invoice i
        LEFT JOIN Customer c ON i.CustomerId = c.CustomerId
        WHERE c.CustomerId IS NULL
    """)
    count = cursor.fetchone()[0]
    assert count == 0